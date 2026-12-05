"""Tiny layout kit for cut designs. Everything is in inches until Shape() converts to px (PPI)."""
import math
import pathlib

import numpy as np

import ttf

FONTS = pathlib.Path(__file__).resolve().parent / "fonts"
PPI = 400

F = {
    "suez": "SuezOne-Regular.ttf",          # Hebrew + Latin, heavy serif
    "secular": "SecularOne-Regular.ttf",    # Hebrew + Latin, bold sans
    "david": "DavidLibre-Bold.ttf",         # Hebrew + Latin, classic serif
    "vibes": "GreatVibes-Regular.ttf",      # Latin script (welded)
    "pacifico": "Pacifico-Regular.ttf",     # Latin brush script (welded)
    "playfair": "PlayfairDisplaySC-Bold.ttf",
    "playfair_r": "PlayfairDisplaySC-Regular.ttf",
    "fredoka": "Fredoka-700.ttf",           # Hebrew + Latin, rounded kids
}


class Item:
    def __init__(self, polys):
        self.polys = [np.asarray(p, dtype=np.float64) for p in polys if len(p) >= 3]

    @property
    def bbox(self):
        a = np.concatenate(self.polys)
        return (*a.min(axis=0), *a.max(axis=0))

    @property
    def w(self):
        b = self.bbox
        return b[2] - b[0]

    @property
    def h(self):
        b = self.bbox
        return b[3] - b[1]

    def moved(self, dx, dy):
        return Item([p + (dx, dy) for p in self.polys])

    def scaled(self, k, cx=0, cy=0):
        return Item([(p - (cx, cy)) * k + (cx, cy) for p in self.polys])

    def to_origin(self):
        b = self.bbox
        return self.moved(-b[0], -b[1])

    def fit_width(self, w):
        it = self.to_origin()
        return it.scaled(w / it.w)

    def fit_height(self, h):
        it = self.to_origin()
        return it.scaled(h / it.h)

    def __add__(self, o):
        return Item(self.polys + o.polys)


def text(s, font, size, tracking=0):
    """size = em size in inches."""
    polys, _ = ttf.text_polys(ttf.font(FONTS / F[font]), s, size, tracking)
    return Item(polys).to_origin()


def vcat(items, gap=0.12, align="center"):
    out = Item([])
    y = 0
    W = max(i.w for i in items)
    for it in items:
        it = it.to_origin()
        x = {"center": (W - it.w) / 2, "left": 0, "right": W - it.w}[align]
        out = out + it.moved(x, y)
        y += it.h + gap
    return out


def hcat(items, gap=0.12, valign="center"):
    out = Item([])
    x = 0
    H = max(i.h for i in items)
    for it in items:
        it = it.to_origin()
        y = {"center": (H - it.h) / 2, "top": 0, "bottom": H - it.h}[valign]
        out = out + it.moved(x, y)
        x += it.w + gap
    return out


# ------------------------------------------------------------------ shapes (nonzero fill; holes = reversed inner loops)
def _circle(cx, cy, r, n=96):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.column_stack([cx + r * np.cos(t), cy + r * np.sin(t)])


def circle(r):
    return Item([_circle(r, r, r)])


def ring(r, w):
    return Item([_circle(r, r, r), _circle(r, r, r - w)[::-1]])


def _heart(w, n=240):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    x = 16 * np.sin(t) ** 3
    y = -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))
    p = np.column_stack([x, y])
    p -= p.min(axis=0)
    return p * (w / 32.0)


def heart(w):
    return Item([_heart(w)])


def heart_outline(w, stroke):
    o = _heart(w)
    c = o.mean(axis=0)
    # inner heart: offset approximated by scaling around a point a bit below the centroid
    k = (w - 2.6 * stroke) / w
    inner = (o - c) * k + c + (0, stroke * 0.25)
    return Item([o, inner[::-1]])


def _poly_ring(pts, stroke):
    """closed polygon outline of width `stroke` (miter offset inward)."""
    pts = np.asarray(pts, dtype=np.float64)
    n = len(pts)
    inner = []
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        d1 = (p1 - p0) / np.linalg.norm(p1 - p0)
        d2 = (p2 - p1) / np.linalg.norm(p2 - p1)
        n1 = np.array([-d1[1], d1[0]])
        n2 = np.array([-d2[1], d2[0]])
        bis = n1 + n2
        bis /= np.linalg.norm(bis)
        k = stroke / max(0.2, float(np.dot(bis, n1)))
        inner.append(p1 + bis * k)
    inner = np.array(inner)
    # make sure inner is inside (if signed area grows, flip normal)
    def ar(q): return 0.5 * np.sum(q[:, 0] * np.roll(q[:, 1], -1) - q[:, 1] * np.roll(q[:, 0], -1))
    if abs(ar(inner)) > abs(ar(pts)):
        inner = 2 * pts - inner
    return [pts, inner[::-1]]


def star_of_david(size, stroke):
    """Interlocking-outline hexagram (two triangle rings welded). size = point-to-point height."""
    r = size / 2
    tri = lambda a0: [(r + r * math.sin(a0 + k * 2 * math.pi / 3), r - r * math.cos(a0 + k * 2 * math.pi / 3)) for k in range(3)]  # noqa: E731
    return Item(_poly_ring(tri(0), stroke) + _poly_ring(tri(math.pi), stroke))


def star_solid(size):
    r = size / 2
    tri = lambda a0: [(r + r * math.sin(a0 + k * 2 * math.pi / 3), r - r * math.cos(a0 + k * 2 * math.pi / 3)) for k in range(3)]  # noqa: E731
    return Item([np.array(tri(0)), np.array(tri(math.pi))])


def rect(w, h, r=0.0):
    if r <= 0:
        return Item([np.array([(0, 0), (w, 0), (w, h), (0, h)])])
    pts = []
    for cx, cy, a0 in [(w - r, r, -90), (w - r, h - r, 0), (r, h - r, 90), (r, r, 180)]:
        for a in np.linspace(a0, a0 + 90, 12):
            pts.append((cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))))
    return Item([np.array(pts)])


def diamond(w, h):
    return Item([np.array([(w / 2, 0), (w, h / 2), (w / 2, h), (0, h / 2)])])


def divider(w, h=0.05, gem=0.16):
    """thin line — diamond — thin line, tapered ends."""
    side = (w - gem * 1.6) / 2
    left = Item([np.array([(0, gem / 2), (side, gem / 2 - h / 2), (side, gem / 2 + h / 2)])])
    right = Item([np.array([(w, gem / 2), (w - side, gem / 2 + h / 2), (w - side, gem / 2 - h / 2)])])
    return left + right + diamond(gem, gem).moved(w / 2 - gem / 2, 0)


def arrow_heart(w):
    """heart pierced by an arrow (welded)."""
    hrt = heart(w * 0.62).moved(w * 0.19, w * 0.08)
    L = w
    shaft = 0.035 * w
    a = math.radians(-18)
    def rot(p):
        p = np.asarray(p, float)
        c, s = math.cos(a), math.sin(a)
        return np.column_stack([p[:, 0] * c - p[:, 1] * s, p[:, 0] * s + p[:, 1] * c])
    body = rot([(0, -shaft / 2), (L * 0.86, -shaft / 2), (L * 0.86, shaft / 2), (0, shaft / 2)])
    tip = rot([(L * 0.84, -0.06 * w), (L, 0), (L * 0.84, 0.06 * w)])
    fl1 = rot([(0.02 * w, 0), (0.12 * w, -0.07 * w), (0.18 * w, -0.07 * w), (0.08 * w, 0)])
    fl2 = rot([(0.02 * w, 0), (0.12 * w, 0.07 * w), (0.18 * w, 0.07 * w), (0.08 * w, 0)])
    arrow = Item([body, tip, fl1, fl2])
    b = arrow.bbox
    arrow = arrow.moved(-b[0], -b[1] + (hrt.bbox[1] + hrt.h * 0.42) - (b[3] - b[1]) / 2)
    return hrt + arrow


def crown(w):
    h = w * 0.62
    pts = [(0, h), (0.04 * w, 0.3 * h), (0.27 * w, 0.58 * h), (0.5 * w, 0.12 * h), (0.73 * w, 0.58 * h), (0.96 * w, 0.3 * h), (w, h)]
    band = rect(w, 0.16 * h).moved(0, h * 1.04)
    balls = [circle(0.055 * w).moved(x - 0.055 * w, y - 0.1 * w) for x, y in [(0.04 * w, 0.3 * h), (0.5 * w, 0.12 * h), (0.96 * w, 0.3 * h)]]
    it = Item([np.array(pts)]) + band
    for b in balls:
        it = it + b
    return it


def cup(w):
    """kiddush cup / Elijah's cup silhouette."""
    h = w * 1.25
    bowl = [(0, 0), (w, 0), (w * 0.93, h * 0.28), (w * 0.62, h * 0.48), (w * 0.38, h * 0.48), (w * 0.07, h * 0.28)]
    stem = rect(w * 0.12, h * 0.34).moved(w * 0.44, h * 0.46)
    knob = Item([_circle(w * 0.5, h * 0.62, w * 0.1)])
    base = Item([np.array([(w * 0.2, h), (w * 0.35, h * 0.86), (w * 0.65, h * 0.86), (w * 0.8, h)])])
    return Item([np.array(bowl)]) + stem + knob + base


def menorah(w, candles=True):
    """9-branch hanukkiah: base, stem, 4 + 4 arms (stepped), shamash taller."""
    it = rect(w * 0.5, w * 0.05, w * 0.02).moved(w * 0.25, w * 0.78)
    it = it + rect(w * 0.06, w * 0.42).moved(w * 0.47, w * 0.38)
    xs = [w * (0.06 + 0.11 * i) for i in range(9)]
    for i, x in enumerate(xs):
        if i == 4:
            continue
        it = it + rect(w * 0.035, w * 0.12).moved(x - w * 0.0175, w * 0.30)
    it = it + rect(w * 0.92, w * 0.045, w * 0.02).moved(w * 0.04, w * 0.40)
    for i, x in enumerate(xs):
        top = 0.12 if i == 4 else 0.20
        if candles:
            it = it + rect(w * 0.05, w * 0.12).moved(x - w * 0.025, w * top)
            fl = np.array([(x, w * (top - 0.1)), (x + w * 0.028, w * (top - 0.035)), (x, w * (top - 0.015)), (x - w * 0.028, w * (top - 0.035))])
            it = it + Item([fl])
    return it


def matzah(w):
    h = w * 0.8
    holes = []
    for i in range(4):
        for j in range(3):
            holes.append(_circle(w * (0.2 + 0.2 * i), h * (0.25 + 0.25 * j), w * 0.025, 24)[::-1])
    return Item([np.array([(0, 0), (w, 0.03 * h), (w * 0.98, h), (0.02 * w, 0.97 * h)])] + holes)


def hamantasch(w):
    """rounded triangle cookie with filling: ring triangle + center dot."""
    r = w / 2
    pts = [(r + r * math.sin(k * 2 * math.pi / 3), r * 1.1 - r * math.cos(k * 2 * math.pi / 3) * 1.05) for k in range(3)]
    outer = Item(_poly_ring(pts, w * 0.12))
    dot = circle(w * 0.15).moved(r - w * 0.15, r * 0.95)
    return outer + dot


def apple(w):
    """apple for Rosh Hashanah: two overlapping lobes, stem and leaf (welded)."""
    body = Item([_circle(w * 0.36, w * 0.62, w * 0.34), _circle(w * 0.64, w * 0.62, w * 0.34), _circle(w * 0.5, w * 0.75, w * 0.36)])
    stem = Item([np.array([(w * 0.47, w * 0.32), (w * 0.53, w * 0.04), (w * 0.58, w * 0.05), (w * 0.53, w * 0.33)])])
    t = np.linspace(0, math.pi, 30)
    top = np.column_stack([w * 0.56 + w * 0.3 * t / math.pi, w * 0.12 - w * 0.11 * np.sin(t)])
    bot = np.column_stack([w * 0.86 - w * 0.3 * t / math.pi, w * 0.12 + w * 0.05 * np.sin(t)])
    leaf = Item([np.vstack([top, bot])])
    return body + stem + leaf
