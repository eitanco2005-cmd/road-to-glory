"""Cut-file geometry: weld everything into ONE clean single-layer outline, then export.

Pipeline (no external geometry libs are available here):
  1. rasterize all polygons with the nonzero rule at R px/inch, 4x4 supersampled  -> welded coverage map
     (overlapping letters of script fonts, hearts touching words etc. become one shape: "weld")
  2. marching squares at 50% coverage -> closed, non-intersecting sub-pixel contours
  3. corner detection + Schneider least-squares cubic Bezier fitting (max error 0.8 px = 0.002 in (0.05 mm) at 400 px/in)
  4. orient contours (outer CCW-on-screen-positive, holes opposite) so nonzero == evenodd in every program
Then quality checks (islands, thin strokes, fidelity vs the source raster) and exports (SVG, DXF R12, EPS, PDF, PNG)."""
import math

import numpy as np

SS = 4  # supersampling per axis


# ============================================================================ rasterizer
def rasterize(polys, W, H, evenodd=False):
    """polys: list of [(x,y),...] in px (y down). Nonzero winding (or even-odd). Returns float32 coverage HxW in [0,1]."""
    xs0, ys0, xs1, ys1 = [], [], [], []
    for p in polys:
        a = np.asarray(p, dtype=np.float64)
        b = np.roll(a, -1, axis=0)
        xs0.append(a[:, 0]); ys0.append(a[:, 1]); xs1.append(b[:, 0]); ys1.append(b[:, 1])
    if not xs0:
        return np.zeros((H, W), np.float32)
    x0, y0, x1, y1 = (np.concatenate(v) * SS for v in (xs0, ys0, xs1, ys1))
    keep = y0 != y1
    x0, y0, x1, y1 = x0[keep], y0[keep], x1[keep], y1[keep]
    d = np.where(y1 > y0, 1, -1).astype(np.int16)
    ylo, yhi = np.minimum(y0, y1), np.maximum(y0, y1)
    # sample rows r (center r+0.5) with ylo <= r+0.5 < yhi
    r0 = np.ceil(ylo - 0.5).astype(np.int64)
    r1 = np.ceil(yhi - 0.5).astype(np.int64)  # exclusive
    cnt = np.clip(r1 - r0, 0, None)
    tot = int(cnt.sum())
    idx = np.repeat(np.arange(len(cnt)), cnt)
    off = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    rows = r0[idx] + off
    yc = rows + 0.5
    t = (yc - y0[idx]) / (y1[idx] - y0[idx])
    xc = x0[idx] + t * (x1[idx] - x0[idx])
    col = np.clip(np.ceil(xc - 0.5).astype(np.int64), 0, W * SS)
    dirs = d[idx]
    ok = (rows >= 0) & (rows < H * SS)
    rows, col, dirs = rows[ok], col[ok], dirs[ok]
    out = np.zeros((H, W), np.float32)
    order = np.argsort(rows, kind="stable")
    rows, col, dirs = rows[order], col[order], dirs[order]
    strip = 64
    for sy in range(0, H, strip):
        ey = min(H, sy + strip)
        a, b = np.searchsorted(rows, [sy * SS, ey * SS])
        if a == b:
            continue
        g = np.zeros(((ey - sy) * SS, W * SS + 1), np.int16)
        np.add.at(g, (rows[a:b] - sy * SS, col[a:b]), dirs[a:b])
        cs = np.cumsum(g, axis=1)[:, :W * SS]
        wind = (cs & 1).astype(bool) if evenodd else cs != 0
        out[sy:ey] = wind.reshape(ey - sy, SS, W, SS).mean(axis=(1, 3))
    return out


# ============================================================================ marching squares
def trace(cov, iso=0.5):
    """Closed contours (list of Nx2 float arrays, px, pixel-center coords + 0.5) of cov >= iso."""
    A = np.pad(cov, 1).astype(np.float64)
    H, W = A.shape
    tl, tr, br, bl = A[:-1, :-1], A[:-1, 1:], A[1:, 1:], A[1:, :-1]
    case = ((tl >= iso) * 8 + (tr >= iso) * 4 + (br >= iso) * 2 + (bl >= iso) * 1).astype(np.int8)
    ii, jj = np.nonzero((case != 0) & (case != 15))
    # edge ids: horizontal edge between (i,j)-(i,j+1): ('h',i,j); vertical between (i,j)-(i+1,j): ('v',i,j)
    # encode as ints: h -> 2*(i*W+j), v -> 2*(i*W+j)+1
    def eT(i, j): return 2 * (i * W + j)
    def eB(i, j): return 2 * ((i + 1) * W + j)
    def eL(i, j): return 2 * (i * W + j) + 1
    def eR(i, j): return 2 * (i * W + j + 1) + 1
    segs = {  # case -> list of (edge, edge) pairs; orientation: inside on the right when walking (y down)
        1: [("L", "B")], 2: [("B", "R")], 3: [("L", "R")], 4: [("R", "T")], 6: [("B", "T")], 7: [("L", "T")],
        8: [("T", "L")], 9: [("T", "B")], 11: [("T", "R")], 12: [("R", "L")], 13: [("R", "B")], 14: [("B", "L")],
    }
    nxt = {}
    pos = {}

    def point(ed, i, j):
        if ed == "T":
            a, b = A[i, j], A[i, j + 1]; t = (iso - a) / (b - a); return eT(i, j), (j + t, i)
        if ed == "B":
            a, b = A[i + 1, j], A[i + 1, j + 1]; t = (iso - a) / (b - a); return eB(i, j), (j + t, i + 1)
        if ed == "L":
            a, b = A[i, j], A[i + 1, j]; t = (iso - a) / (b - a); return eL(i, j), (j, i + t)
        a, b = A[i, j + 1], A[i + 1, j + 1]; t = (iso - a) / (b - a); return eR(i, j), (j + 1, i + t)

    for i, j in zip(ii.tolist(), jj.tolist()):
        c = int(case[i, j])
        if c in (5, 10):
            center = (A[i, j] + A[i, j + 1] + A[i + 1, j + 1] + A[i + 1, j]) / 4
            if c == 5:   # tr & bl inside
                pairs = [("R", "T"), ("L", "B")] if center < iso else [("L", "T"), ("R", "B")]
            else:        # tl & br inside
                pairs = [("T", "L"), ("B", "R")] if center < iso else [("T", "R"), ("B", "L")]
        else:
            pairs = segs[c]
        for a, b in pairs:
            ka, pa = point(a, i, j)
            kb, pb = point(b, i, j)
            nxt[ka] = kb
            pos[ka] = pa
            pos[kb] = pb
    contours = []
    seen = set()
    for k0 in list(nxt):
        if k0 in seen:
            continue
        loop = []
        k = k0
        while k not in seen:
            seen.add(k)
            loop.append(pos[k])
            k = nxt.get(k)
            if k is None:
                raise RuntimeError("open contour in marching squares")
        if len(loop) >= 3:
            # padded coords -> original pixel coords; pixel centers are at +0.5
            contours.append(np.asarray(loop) - 1 + 0.5)
    return contours


def area(c):
    x, y = c[:, 0], c[:, 1]
    return 0.5 * float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


# ============================================================================ Bezier fitting (Schneider, Graphics Gems 1990)
def _bez(ctrl, t):
    t = t[:, None]
    mt = 1 - t
    return mt ** 3 * ctrl[0] + 3 * mt * mt * t * ctrl[1] + 3 * mt * t * t * ctrl[2] + t ** 3 * ctrl[3]


def _bez_d(ctrl, t):
    t = t[:, None]
    mt = 1 - t
    return 3 * mt * mt * (ctrl[1] - ctrl[0]) + 6 * mt * t * (ctrl[2] - ctrl[1]) + 3 * t * t * (ctrl[3] - ctrl[2])


def _bez_dd(ctrl, t):
    t = t[:, None]
    return 6 * (1 - t) * (ctrl[2] - 2 * ctrl[1] + ctrl[0]) + 6 * t * (ctrl[3] - 2 * ctrl[2] + ctrl[1])


def _unit(v):
    n = np.linalg.norm(v)
    return v / n if n > 1e-12 else v


def _chord_params(P):
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    return d / d[-1] if d[-1] > 0 else d


def _gen(P, u, t1, t2):
    p0, p3 = P[0], P[-1]
    A1 = t1[None, :] * (3 * (1 - u) ** 2 * u)[:, None]
    A2 = t2[None, :] * (3 * (1 - u) * u ** 2)[:, None]
    C00 = float(np.sum(A1 * A1)); C01 = float(np.sum(A1 * A2)); C11 = float(np.sum(A2 * A2))
    base = _bez(np.array([p0, p0, p3, p3]), u)
    tmp = P - base
    X0 = float(np.sum(A1 * tmp)); X1 = float(np.sum(A2 * tmp))
    det = C00 * C11 - C01 * C01
    seg = np.linalg.norm(p3 - p0)
    if abs(det) > 1e-12:
        a1 = (X0 * C11 - X1 * C01) / det
        a2 = (C00 * X1 - C01 * X0) / det
    else:
        a1 = a2 = -1
    eps = 1e-6 * seg
    if a1 < eps or a2 < eps or a1 > 3 * seg or a2 > 3 * seg:
        a1 = a2 = seg / 3
    return np.array([p0, p0 + t1 * a1, p3 + t2 * a2, p3])


def _maxerr(P, ctrl, u):
    d = np.linalg.norm(_bez(ctrl, u) - P, axis=1)
    i = int(np.argmax(d))
    return float(d[i]), i


def _reparam(P, ctrl, u):
    q = _bez(ctrl, u) - P
    q1 = _bez_d(ctrl, u)
    q2 = _bez_dd(ctrl, u)
    num = np.sum(q * q1, axis=1)
    den = np.sum(q1 * q1, axis=1) + np.sum(q * q2, axis=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        nu = np.where(np.abs(den) > 1e-12, u - num / den, u)
    nu = np.clip(nu, 0, 1)
    nu[0], nu[-1] = 0, 1
    return nu if np.all(np.diff(nu) >= 0) else u


def _tangent(P, i, k, forward):
    """robust end tangent from up to k points."""
    if forward:
        q = P[min(len(P) - 1, k)] - P[0]
    else:
        q = P[max(0, len(P) - 1 - k)] - P[-1]
    return _unit(q)


def fit_cubic(P, t1, t2, err, depth=0):
    if len(P) == 2:
        dist = np.linalg.norm(P[1] - P[0]) / 3
        return [np.array([P[0], P[0] + t1 * dist, P[1] + t2 * dist, P[1]])]
    u = _chord_params(P)
    ctrl = _gen(P, u, t1, t2)
    e, split = _maxerr(P, ctrl, u)
    if e < err:
        return [ctrl]
    if e < err * 4:
        for _ in range(6):
            u = _reparam(P, ctrl, u)
            ctrl = _gen(P, u, t1, t2)
            e, split = _maxerr(P, ctrl, u)
            if e < err:
                return [ctrl]
    split = min(max(split, 1), len(P) - 2)
    tc = _unit(P[split - 1] - P[split + 1]) if depth < 40 else _unit(P[split - 1] - P[split])
    return fit_cubic(P[:split + 1], t1, tc, err, depth + 1) + fit_cubic(P[split:], -tc, t2, err, depth + 1)


def resample(c, step=0.7):
    """uniform-ish resampling of a closed contour (removes marching-squares point clustering)."""
    P = np.vstack([c, c[:1]])
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    n = max(8, int(d[-1] / step))
    s = np.linspace(0, d[-1], n, endpoint=False)
    return np.column_stack([np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1])])


def corners(c, k=4, thresh_deg=38):
    """indices of corner points on a closed, evenly sampled contour."""
    n = len(c)
    if n < 4 * k:
        return []
    a = np.roll(c, k, axis=0) - c
    b = np.roll(c, -k, axis=0) - c
    cosang = np.sum(a * b, axis=1) / (np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1) + 1e-12)
    turn = 180 - np.degrees(np.arccos(np.clip(cosang, -1, 1)))  # 0 = straight
    cand = np.nonzero(turn > thresh_deg)[0]
    out = []
    for i in cand:  # local maxima only, min spacing k
        lo, hi = i - k, i + k + 1
        win = turn[np.arange(lo, hi) % n]
        if turn[i] >= win.max() and (not out or (i - out[-1]) > k):
            out.append(int(i))
    if len(out) > 1 and (out[0] + n - out[-1]) <= k:
        out.pop()
    return out


def fit_contour(c, err=0.8):
    """closed polyline -> list of cubic segments (4x2 arrays)."""
    c = resample(c)
    n = len(c)
    cs = corners(c)
    if not cs:
        # smooth closed curve: split at the point of max curvature-free spot (index 0) with a shared tangent
        P = np.vstack([c, c[:1]])
        t = _unit(c[1] - c[-1])
        return fit_cubic(P, t, -t, err)
    segs = []
    for a, b in zip(cs, cs[1:] + [cs[0] + n]):
        idx = np.arange(a, b + 1) % n
        P = c[idx]
        if len(P) < 2:
            continue
        segs += fit_cubic(P, _tangent(P, 0, 3, True), _tangent(P, 0, 3, False), err)
    return segs


def flatten(segs, tol=0.25):
    pts = [segs[0][0]]
    for s in segs:
        L = np.linalg.norm(s[1] - s[0]) + np.linalg.norm(s[2] - s[1]) + np.linalg.norm(s[3] - s[2])
        n = max(2, int(math.sqrt(L / tol) * 1.2) + 1)
        t = np.linspace(0, 1, n)[1:]
        pts.extend(_bez(s, t))
    return np.asarray(pts[:-1])


# ============================================================================ nesting / orientation
def _inside(pt, poly):
    x, y = pt
    xs, ys = poly[:, 0], poly[:, 1]
    xn, yn = np.roll(xs, -1), np.roll(ys, -1)
    cond = (ys > y) != (yn > y)
    with np.errstate(divide="ignore", invalid="ignore"):
        xi = xs + (y - ys) * (xn - xs) / (yn - ys)
    return int(np.count_nonzero(cond & (x < xi))) % 2 == 1


def depths(contours):
    out = []
    for i, c in enumerate(contours):
        p = c[0]
        out.append(sum(1 for j, o in enumerate(contours) if j != i and _inside(p, o)))
    return out


# ============================================================================ the shape object
class Shape:
    """A welded single-layer design. All coordinates in px at `ppi` px per inch."""

    def __init__(self, polys, ppi=400, margin_in=0.06, name=""):
        self.name = name
        self.ppi = ppi
        allp = np.concatenate([np.asarray(p) for p in polys])
        mn, mx = allp.min(axis=0), allp.max(axis=0)
        m = margin_in * ppi
        self.W = int(math.ceil(mx[0] - mn[0] + 2 * m))
        self.H = int(math.ceil(mx[1] - mn[1] + 2 * m))
        shift = m - mn
        self.src = [np.asarray(p, dtype=np.float64) + shift for p in polys]
        self.cov = rasterize(self.src, self.W, self.H)
        raw = [c for c in trace(self.cov) if abs(area(c)) > 2.0]
        dep = depths(raw)
        self.contours = []
        self.segs = []
        for c, dpt in zip(raw, dep):
            outer = dpt % 2 == 0
            if (area(c) > 0) != outer:   # outer: positive area in y-down coords (clockwise on screen)
                c = c[::-1]
            self.contours.append((c, outer))
            self.segs.append((fit_contour(c), outer))

    # ------------------------------------------------------------------ measurements
    @property
    def size_in(self):
        return self.W / self.ppi, self.H / self.ppi

    def path_d(self, scale=1.0, dx=0.0, dy=0.0, prec=2):
        out = []
        f = lambda v: f"{v:.{prec}f}".rstrip("0").rstrip(".")  # noqa: E731
        for segs, _ in self.segs:
            p0 = segs[0][0]
            out.append(f"M{f(p0[0] * scale + dx)} {f(p0[1] * scale + dy)}")
            for s in segs:
                out.append("C" + " ".join(f"{f(q[0] * scale + dx)} {f(q[1] * scale + dy)}" for q in s[1:]))
            out.append("Z")
        return "".join(out)

    def flat(self, tol=0.25):
        return [(flatten(s, tol), outer) for s, outer in self.segs]

    def fitted_coverage(self, evenodd=False):
        return rasterize([p for p, _ in self.flat()], self.W, self.H, evenodd)

    def checks(self, min_piece_mm=1.2, min_stroke_mm=0.5, use_width_in=None):
        """Quality report at a recommended cut width (default: native size)."""
        k = (use_width_in / (self.W / self.ppi)) if use_width_in else 1.0
        px_per_mm = self.ppi * k / 25.4
        pieces = [(c, o) for c, o in self.contours if o]
        holes = [(c, o) for c, o in self.contours if not o]
        small = []
        for c, o in self.contours:
            w, h = (c.max(axis=0) - c.min(axis=0)) / px_per_mm
            if max(w, h) < min_piece_mm:
                small.append((round(w, 2), round(h, 2), "piece" if o else "hole"))
        fit = self.fitted_coverage()
        # contours that cross each other (or themselves) make nonzero and even-odd fills disagree
        crossing_px = int(np.count_nonzero(np.abs(fit - self.fitted_coverage(evenodd=True)) > 0.5))
        a, b = self.cov >= 0.5, fit >= 0.5
        iou = float(np.logical_and(a, b).sum() / max(1, np.logical_or(a, b).sum()))
        perim = sum(float(np.sum(np.linalg.norm(np.diff(np.vstack([c, c[:1]]), axis=0), axis=1))) for c, _ in self.contours)
        dev_px = float(np.logical_xor(a, b).sum()) / max(1.0, perim)   # mean boundary displacement
        # thin strokes: erode by r px (r = half the min stroke) — a piece that vanishes completely is too thin
        r = max(1, int(round(min_stroke_mm / 2 * px_per_mm / k)))
        er = b.copy()
        for _ in range(r):
            e2 = er.copy()
            e2[1:] &= er[:-1]; e2[:-1] &= er[1:]; e2[:, 1:] &= er[:, :-1]; e2[:, :-1] &= er[:, 1:]
            er = e2
        vanished = 0
        for c, o in pieces:
            x0, y0 = np.floor(c.min(axis=0)).astype(int)
            x1, y1 = np.ceil(c.max(axis=0)).astype(int)
            if not er[max(0, y0):y1 + 1, max(0, x0):x1 + 1].any():
                vanished += 1
        nodes = sum(len(s) for s, _ in self.segs)
        return dict(pieces=len(pieces), holes=len(holes), tiny=small, iou=round(iou, 5), dev_mm=round(dev_px / (self.ppi / 25.4), 4), too_thin=vanished, crossing_px=crossing_px, nodes=nodes,
                    size_in=tuple(round(v * k, 2) for v in self.size_in))


# ============================================================================ exporters
def svg(shape, title):
    w, h = shape.size_in
    d = shape.path_d(scale=100 / shape.ppi)  # user units = 1/100 inch
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.3f}in" height="{h:.3f}in" '
            f'viewBox="0 0 {w * 100:.2f} {h * 100:.2f}">\n<title>{title}</title>\n'
            f'<path fill="#000000" fill-rule="evenodd" d="{d}"/>\n</svg>\n')


def dxf(shape):
    """AutoCAD R12 ASCII DXF, inches, closed POLYLINEs (opens in Silhouette Studio Basic, Cricut, Inkscape, LightBurn)."""
    w, h = shape.size_in
    L = ["0", "SECTION", "2", "HEADER", "9", "$ACADVER", "1", "AC1009", "9", "$INSUNITS", "70", "1",
         "9", "$EXTMIN", "10", "0.0", "20", "0.0", "9", "$EXTMAX", "10", f"{w:.4f}", "20", f"{h:.4f}",
         "0", "ENDSEC", "0", "SECTION", "2", "TABLES", "0", "TABLE", "2", "LAYER", "70", "1",
         "0", "LAYER", "2", "CUT", "70", "0", "62", "7", "6", "CONTINUOUS", "0", "ENDTAB", "0", "ENDSEC",
         "0", "SECTION", "2", "ENTITIES"]
    s = 1 / shape.ppi
    for pts, _ in shape.flat(tol=0.2):
        L += ["0", "POLYLINE", "8", "CUT", "66", "1", "70", "1"]
        for x, y in pts:
            L += ["0", "VERTEX", "8", "CUT", "10", f"{x * s:.5f}", "20", f"{h - y * s:.5f}"]
        L += ["0", "SEQEND", "8", "CUT"]
    L += ["0", "ENDSEC", "0", "EOF"]
    return "\n".join(L) + "\n"


def eps(shape, title):
    w, h = shape.size_in
    s = 72 / shape.ppi
    H = h * 72
    out = ["%!PS-Adobe-3.0 EPSF-3.0", f"%%BoundingBox: 0 0 {math.ceil(w * 72)} {math.ceil(H)}",
           f"%%HiResBoundingBox: 0 0 {w * 72:.3f} {H:.3f}", f"%%Title: {title}", "%%Creator: shop build script",
           "%%Pages: 1", "%%EndComments", "newpath"]
    for segs, _ in shape.segs:
        p0 = segs[0][0]
        out.append(f"{p0[0] * s:.3f} {H - p0[1] * s:.3f} moveto")
        for q in segs:
            out.append(" ".join(f"{x * s:.3f} {H - y * s:.3f}" for x, y in q[1:]) + " curveto")
        out.append("closepath")
    out += ["0 0 0 setrgbcolor", "eofill", "showpage", "%%EOF"]
    return "\n".join(out) + "\n"


def pdf(shape, path, title):
    from reportlab.pdfgen import canvas
    w, h = shape.size_in
    c = canvas.Canvas(str(path), pagesize=(w * 72, h * 72))
    c.setTitle(title)
    c.setAuthor("")
    c.setCreator("")
    c.setProducer("")
    s = 72 / shape.ppi
    H = h * 72
    p = c.beginPath()
    for segs, _ in shape.segs:
        p0 = segs[0][0]
        p.moveTo(p0[0] * s, H - p0[1] * s)
        for q in segs:
            p.curveTo(q[1][0] * s, H - q[1][1] * s, q[2][0] * s, H - q[2][1] * s, q[3][0] * s, H - q[3][1] * s)
        p.close()
    c.setFillColorRGB(0, 0, 0)
    c.drawPath(p, stroke=0, fill=1, fillMode=0)  # 0 = even-odd
    c.showPage()
    c.save()


def png(shape, path, dpi=300, rgb=(0, 0, 0)):
    from PIL import Image
    k = dpi / shape.ppi
    W, H = int(round(shape.W * k)), int(round(shape.H * k))
    polys = [p * k for p, _ in shape.flat(tol=0.3)]
    cov = rasterize(polys, W, H)
    a = (np.clip(cov, 0, 1) * 255 + 0.5).astype(np.uint8)
    rgba = np.zeros((H, W, 4), np.uint8)
    rgba[..., 0], rgba[..., 1], rgba[..., 2] = rgb
    rgba[..., 3] = a
    Image.fromarray(rgba, "RGBA").save(path, dpi=(dpi, dpi), optimize=True)
