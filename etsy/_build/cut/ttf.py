"""Minimal TrueType reader for lettering: glyph outlines (glyf, incl. composites), cmap, advances and GPOS pair kerning.
No dependencies (fontTools is not installed here). Outlines come out as flattened polylines in font units, y up.

Hebrew is laid out right-to-left by reversing the (mark-free) string: cut-file lettering never carries niqqud
(tiny islands), and Hebrew final forms are separate code points, so no shaping engine is needed."""
import struct
from functools import lru_cache


class Font:
    def __init__(self, path):
        self.path = str(path)
        self.b = open(path, "rb").read()
        n = struct.unpack(">H", self.b[4:6])[0]
        self.t = {}
        for i in range(n):
            tag, _, off, ln = struct.unpack(">4sIII", self.b[12 + 16 * i: 28 + 16 * i])
            self.t[tag.decode("latin1")] = (off, ln)
        h = self.t["head"][0]
        self.upm = self.u16(h + 18)
        self.loca_long = self.s16(h + 50) == 1
        self.num_glyphs = self.u16(self.t["maxp"][0] + 4)
        hh = self.t["hhea"][0]
        self.ascender, self.descender = self.s16(hh + 4), self.s16(hh + 6)
        self.n_hmetrics = self.u16(hh + 34)
        self._cmap()
        self._loca()
        self.kern = self._gpos_kern() if "GPOS" in self.t else {}

    # ------------------------------------------------------------------ low level
    def u16(self, o): return struct.unpack(">H", self.b[o:o + 2])[0]
    def s16(self, o): return struct.unpack(">h", self.b[o:o + 2])[0]
    def u32(self, o): return struct.unpack(">I", self.b[o:o + 4])[0]

    def _cmap(self):
        base = self.t["cmap"][0]
        n = self.u16(base + 2)
        subs = {}
        for i in range(n):
            pid, eid, off = struct.unpack(">HHI", self.b[base + 4 + 8 * i: base + 12 + 8 * i])
            subs[(pid, eid)] = base + off
        self.cmap = {}
        for key in [(3, 10), (0, 4), (3, 1), (0, 3)]:
            if key not in subs:
                continue
            o = subs[key]
            fmt = self.u16(o)
            if fmt == 12:
                ng = self.u32(o + 12)
                for i in range(ng):
                    s, e, g = struct.unpack(">III", self.b[o + 16 + 12 * i: o + 28 + 12 * i])
                    for c in range(s, e + 1):
                        self.cmap[c] = g + c - s
                return
            if fmt == 4:
                segx2 = self.u16(o + 6)
                ends = o + 14
                starts = ends + segx2 + 2
                deltas = starts + segx2
                ranges = deltas + segx2
                for i in range(segx2 // 2):
                    e, s = self.u16(ends + 2 * i), self.u16(starts + 2 * i)
                    d, ro = self.s16(deltas + 2 * i), self.u16(ranges + 2 * i)
                    for c in range(s, e + 1):
                        if c == 0xFFFF:
                            continue
                        if ro == 0:
                            g = (c + d) & 0xFFFF
                        else:
                            ga = ranges + 2 * i + ro + 2 * (c - s)
                            g = self.u16(ga)
                            g = (g + d) & 0xFFFF if g else 0
                        if g:
                            self.cmap[c] = g
                return
        raise ValueError("no usable cmap")

    def _loca(self):
        o = self.t["loca"][0]
        if self.loca_long:
            self.loca = [self.u32(o + 4 * i) for i in range(self.num_glyphs + 1)]
        else:
            self.loca = [2 * self.u16(o + 2 * i) for i in range(self.num_glyphs + 1)]

    def advance(self, g):
        o = self.t["hmtx"][0]
        i = min(g, self.n_hmetrics - 1)
        return self.u16(o + 4 * i)

    def has(self, ch):
        return ord(ch) in self.cmap

    # ------------------------------------------------------------------ outlines
    @lru_cache(maxsize=None)
    def glyph_points(self, g):
        """list of contours; each contour = list of (x, y, on_curve)."""
        start, end = self.loca[g], self.loca[g + 1]
        if start == end:
            return []
        o = self.t["glyf"][0] + start
        nc = self.s16(o)
        if nc >= 0:
            ends = [self.u16(o + 10 + 2 * i) for i in range(nc)]
            npts = ends[-1] + 1 if ends else 0
            p = o + 10 + 2 * nc
            ilen = self.u16(p)
            p += 2 + ilen
            flags = []
            while len(flags) < npts:
                f = self.b[p]; p += 1
                flags.append(f)
                if f & 8:
                    r = self.b[p]; p += 1
                    flags += [f] * r
            xs, ys = [], []
            v = 0
            for f in flags:
                if f & 2:
                    d = self.b[p]; p += 1
                    v += d if f & 16 else -d
                elif not f & 16:
                    v += self.s16(p); p += 2
                xs.append(v)
            v = 0
            for f in flags:
                if f & 4:
                    d = self.b[p]; p += 1
                    v += d if f & 32 else -d
                elif not f & 32:
                    v += self.s16(p); p += 2
                ys.append(v)
            out, s = [], 0
            for e in ends:
                out.append([(xs[i], ys[i], bool(flags[i] & 1)) for i in range(s, e + 1)])
                s = e + 1
            return out
        # composite
        p = o + 10
        out = []
        while True:
            flags, gi = self.u16(p), self.u16(p + 2)
            p += 4
            if flags & 1:
                a1, a2 = self.s16(p), self.s16(p + 2); p += 4
            else:
                a1, a2 = struct.unpack(">bb", self.b[p:p + 2]); p += 2
            a, b, c, d = 1.0, 0.0, 0.0, 1.0
            f214 = lambda q: self.s16(q) / 16384.0  # noqa: E731
            if flags & 8:
                a = d = f214(p); p += 2
            elif flags & 0x40:
                a, d = f214(p), f214(p + 2); p += 4
            elif flags & 0x80:
                a, b, c, d = f214(p), f214(p + 2), f214(p + 4), f214(p + 6); p += 8
            if not flags & 2:
                raise ValueError("point-matched composites not supported")
            for cont in self.glyph_points(gi):
                out.append([(a * x + c * y + a1, b * x + d * y + a2, on) for x, y, on in cont])
            if not flags & 0x20:
                break
        return out

    def glyph_polys(self, g, tol=2.0):
        """Flattened contours (font units, y up). tol = max chord deviation in font units."""
        polys = []
        for cont in self.glyph_points(g):
            if not cont:
                continue
            # expand implied on-curve points
            pts = []
            n = len(cont)
            for i in range(n):
                x, y, on = cont[i]
                pts.append((x, y, on))
                nx, ny, non = cont[(i + 1) % n]
                if not on and not non:
                    pts.append(((x + nx) / 2, (y + ny) / 2, True))
            k = next((i for i, q in enumerate(pts) if q[2]), None)
            if k is None:  # all off-curve: start at a midpoint
                x0, y0, _ = pts[0]
                x1, y1, _ = pts[1]
                pts.insert(1, ((x0 + x1) / 2, (y0 + y1) / 2, True))
                k = 1
            pts = pts[k:] + pts[:k]
            pts.append(pts[0])
            poly = [(pts[0][0], pts[0][1])]
            i = 1
            while i < len(pts):
                x, y, on = pts[i]
                if on:
                    poly.append((x, y)); i += 1
                else:
                    x0, y0 = poly[-1]
                    x2, y2, _ = pts[i + 1]
                    dev = abs(x0 - 2 * x + x2) + abs(y0 - 2 * y + y2)
                    steps = max(2, min(64, int((dev / tol) ** 0.5 * 1.5) + 1))
                    for s in range(1, steps + 1):
                        t = s / steps
                        mt = 1 - t
                        poly.append((mt * mt * x0 + 2 * mt * t * x + t * t * x2, mt * mt * y0 + 2 * mt * t * y + t * t * y2))
                    i += 2
            if len(poly) > 3:
                polys.append(poly[:-1])
        return polys

    # ------------------------------------------------------------------ GPOS pair kerning (lookup type 2, + extension 9)
    def _gpos_kern(self):
        base = self.t["GPOS"][0]
        fl = base + self.u16(base + 6)
        ll = base + self.u16(base + 8)
        lookups = set()
        for i in range(self.u16(fl)):
            tag = self.b[fl + 2 + 6 * i: fl + 6 + 6 * i]
            if tag == b"kern":
                fo = fl + self.u16(fl + 6 + 6 * i)
                for j in range(self.u16(fo + 2)):
                    lookups.add(self.u16(fo + 4 + 2 * j))
        kern = {}
        for li in sorted(lookups):
            lo = ll + self.u16(ll + 2 + 2 * li)
            ltype = self.u16(lo)
            for s in range(self.u16(lo + 4)):
                so = lo + self.u16(lo + 6 + 2 * s)
                t = ltype
                if t == 9:
                    t = self.u16(so + 2)
                    so = so + self.u32(so + 4)
                if t == 2:
                    self._pairpos(so, kern)
        return kern

    def _coverage(self, o):
        fmt = self.u16(o)
        if fmt == 1:
            return [self.u16(o + 4 + 2 * i) for i in range(self.u16(o + 2))]
        out = []
        for i in range(self.u16(o + 2)):
            s, e = self.u16(o + 4 + 6 * i), self.u16(o + 6 + 6 * i)
            out += list(range(s, e + 1))
        return out

    def _classdef(self, o):
        fmt = self.u16(o)
        m = {}
        if fmt == 1:
            s = self.u16(o + 2)
            for i in range(self.u16(o + 4)):
                m[s + i] = self.u16(o + 6 + 2 * i)
        else:
            for i in range(self.u16(o + 2)):
                s, e, c = self.u16(o + 4 + 6 * i), self.u16(o + 6 + 6 * i), self.u16(o + 8 + 6 * i)
                for g in range(s, e + 1):
                    m[g] = c
        return m

    @staticmethod
    def _vsize(vf):
        return 2 * bin(vf & 0xFF).count("1")

    def _xadv(self, o, vf):
        """x-advance (or x-placement as fallback) from a ValueRecord."""
        p, xp, xa = o, 0, 0
        if vf & 1: xp = self.s16(p); p += 2
        if vf & 2: p += 2
        if vf & 4: xa = self.s16(p); p += 2
        return xa or xp

    def _pairpos(self, so, kern):
        fmt = self.u16(so)
        cov = self._coverage(so + self.u16(so + 2))
        vf1, vf2 = self.u16(so + 4), self.u16(so + 6)
        s1, s2 = self._vsize(vf1), self._vsize(vf2)
        if fmt == 1:
            for i, g1 in enumerate(cov):
                ps = so + self.u16(so + 10 + 2 * i)
                for j in range(self.u16(ps)):
                    rec = ps + 2 + j * (2 + s1 + s2)
                    g2 = self.u16(rec)
                    v = self._xadv(rec + 2, vf1)
                    if v and (g1, g2) not in kern:
                        kern[(g1, g2)] = v
        elif fmt == 2:
            cd1 = self._classdef(so + self.u16(so + 8))
            cd2 = self._classdef(so + self.u16(so + 10))
            n1, n2 = self.u16(so + 12), self.u16(so + 14)
            rows = so + 16
            by2 = {}
            for g, c in cd2.items():
                by2.setdefault(c, []).append(g)
            g2_all = None
            for g1 in cov:
                c1 = cd1.get(g1, 0)
                if c1 >= n1:
                    continue
                for c2 in range(n2):
                    rec = rows + (c1 * n2 + c2) * (s1 + s2)
                    v = self._xadv(rec, vf1)
                    if not v:
                        continue
                    if c2 == 0:
                        if g2_all is None:
                            g2_all = set(range(self.num_glyphs)) - set(cd2)
                        targets = g2_all
                    else:
                        targets = by2.get(c2, [])
                    for g2 in targets:
                        kern.setdefault((g1, g2), v)


# ---------------------------------------------------------------------- layout
_FONTS = {}


def font(path):
    p = str(path)
    if p not in _FONTS:
        _FONTS[p] = Font(p)
    return _FONTS[p]


HEB = range(0x0590, 0x0600)


def is_hebrew(s):
    return any(ord(c) in HEB for c in s)


def text_polys(f, text, size, tracking=0.0, kerning=True):
    """Lay out one line. Returns (polys in units of `size`-scaled px, y down, baseline at y=0, x from 0), advance width.
    tracking is in em/1000. Hebrew strings are reversed (RTL, mark-free)."""
    if any(0x0591 <= ord(c) <= 0x05C7 for c in text):
        raise ValueError(f"niqqud/cantillation not allowed in cut lettering: {text!r}")
    s = text[::-1] if is_hebrew(text) else text
    sc = size / f.upm
    x = 0.0
    out = []
    prev = None
    for ch in s:
        g = f.cmap.get(ord(ch))
        if g is None:
            raise ValueError(f"{f.path}: no glyph for {ch!r} (U+{ord(ch):04X})")
        if kerning and prev is not None:
            x += f.kern.get((prev, g), 0) * sc
        for poly in f.glyph_polys(g):
            out.append([(x + px * sc, -py * sc) for px, py in poly])
        x += f.advance(g) * sc + tracking / 1000 * size
        prev = g
    return out, x - tracking / 1000 * size
