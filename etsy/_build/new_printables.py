#!/usr/bin/env python3
"""R9 new printable PDFs (original hand-written SVG art, no third-party artwork), US Letter + A4:
    14-valentine-classroom-cards   24 Valentine cards for kids' class exchange (12 color + 12 color-your-own) + extras
    15-bridal-shower-games         11 bridal shower games, 24 unique bingo cards, answer keys
    16-passover-kids-activity-pack 16-page Passover activity pack for kids
    17-jewish-holiday-calendar-2027 2027 monthly calendar with Jewish holidays (diaspora dates) + year at a glance
python3 etsy/_build/new_printables.py [14 15 16 17]"""
import calendar
import datetime as dt
import html
import importlib.util
import math
import pathlib
import random
import subprocess
import sys

B = pathlib.Path(__file__).resolve().parent
REPO = B.parents[1]
HK = REPO / "products" / "hanukkah"
sys.path.insert(0, str(HK))
import puzzles  # noqa: E402

sys.path.insert(0, str(B))
from clean import offending  # noqa: E402

FONTS = (HK / "fonts").as_uri()
L = REPO / "etsy" / "listings"
INK = "#1b1b1b"
SHOP = "TheDigitalArtIL"
PAPER = {"Letter": ("8.5in", "11in"), "A4": ("210mm", "297mm")}
e = lambda s: html.escape(str(s), quote=True)  # noqa: E731


def svg(inner, vb, style="width:100%;height:100%"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" style="{style}" preserveAspectRatio="xMidYMid meet">{inner}</svg>'


BASE = """
@font-face{font-family:Fredoka;src:url(F/Fredoka-600.ttf);font-weight:600}
@font-face{font-family:Fredoka;src:url(F/Fredoka-700.ttf);font-weight:700}
@font-face{font-family:Nunito;src:url(F/Nunito-400.ttf);font-weight:400}
@font-face{font-family:Nunito;src:url(F/Nunito-700.ttf);font-weight:700}
@font-face{font-family:Nunito;src:url(F/Nunito-800.ttf);font-weight:800}
@page{size:PW PH;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Nunito,sans-serif;color:#1b1b1b}
.page{width:PW;height:PH;padding:12mm 13mm 10mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden;position:relative}
.ph{text-align:center;margin-bottom:5mm}
.ph h1{font-family:Fredoka;font-weight:700;font-size:25pt;line-height:1.1}
.ph p{font-size:12pt;margin-top:2mm}
.pb{flex:1;display:flex;flex-direction:column;min-height:0}
.pf{display:flex;justify-content:space-between;font-size:8pt;color:#777;margin-top:3mm}
.art{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}
.art svg{max-height:100%}
ul.lines{list-style:none}
.line{border-bottom:1.4px solid #999;height:9mm}
.cut{border:1.4px dashed #aaa}
"""


def css(paper, extra=""):
    pw, ph = PAPER[paper]
    return (BASE + extra).replace("F/", FONTS + "/").replace("PW", pw).replace("PH", ph)


def page(body, n, title=None, sub=None, foot="", cls=""):
    head = f'<header class="ph"><h1>{e(title)}</h1>{f"<p>{e(sub)}</p>" if sub else ""}</header>' if title else ""
    return (f'<section class="page {cls}">{head}<div class="pb">{body}</div>'
            f'<footer class="pf"><span>{e(foot)}</span><span>{n}</span></footer></section>')


def doc(title, pages, style):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{e(title)}</title><style>{style}</style></head><body>{"".join(pages)}</body></html>'


def print_pdfs(slug, stem, build):
    out = L / slug / "files"
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.pdf"):
        f.unlink()
    tmp = B / "_cache"
    tmp.mkdir(exist_ok=True)
    jobs = []
    for paper, suffix in [("Letter", "US-Letter"), ("A4", "A4")]:
        h = tmp / f"{stem}-{suffix}.html"
        h.write_text(build(paper), encoding="utf-8")
        jobs.append(f"{h}={out / f'{stem}-{suffix}.pdf'}")
    subprocess.run(["node", str(HK / "print_pdf.js"), *jobs], check=True, capture_output=True)
    for j in jobs:
        p = pathlib.Path(j.split("=")[1])
        txt = subprocess.run(["pdftotext", str(p), "-"], capture_output=True, text=True, check=True).stdout
        bad = offending(txt)
        if bad:
            raise SystemExit(f"{p}: link {bad[:2]}")
        pages = subprocess.run(["pdfinfo", str(p)], capture_output=True, text=True).stdout.split("Pages:")[1].split()[0]
        print(p.name, pages, "pages")


# ====================================================================== shared art
def heart(cx, cy, s, fill, sw=3):
    d = (f"M{cx},{cy + s * .9} C{cx - s * 1.3},{cy + s * .1} {cx - s * 1.1},{cy - s * .95} {cx},{cy - s * .35} "
         f"C{cx + s * 1.1},{cy - s * .95} {cx + s * 1.3},{cy + s * .1} {cx},{cy + s * .9}Z")
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'


def star(cx, cy, r, fill, sw=3, pts=5, inner=.45, rot=-90):
    p = []
    for i in range(pts * 2):
        rr = r if i % 2 == 0 else r * inner
        a = math.radians(rot + i * 180 / pts)
        p.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(p)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'


def face(cx, cy, s=1, sw=3):
    return (f'<circle cx="{cx - 9 * s}" cy="{cy}" r="{3.2 * s}" fill="{INK}"/><circle cx="{cx + 9 * s}" cy="{cy}" r="{3.2 * s}" fill="{INK}"/>'
            f'<path d="M{cx - 8 * s},{cy + 8 * s} Q{cx},{cy + 15 * s} {cx + 8 * s},{cy + 8 * s}" fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round"/>')


# --- Valentine designs: each draws in a 200x200 box; c=True color, False = outline for coloring
def V(c, col):
    return col if c else "#fff"


def v_heart(c):
    return heart(100, 108, 62, V(c, "#e5484d")) + heart(150, 52, 20, V(c, "#ff8fa3")) + heart(48, 60, 14, V(c, "#ffb3c1")) + face(100, 100, 1.4)


def v_rocket(c):
    return (f'<path d="M100,18 C135,45 140,95 128,140 L72,140 C60,95 65,45 100,18Z" fill="{V(c, "#f1f5f9")}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M72,112 L48,150 L74,140Z M128,112 L152,150 L126,140Z" fill="{V(c, "#e5484d")}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<circle cx="100" cy="78" r="17" fill="{V(c, "#7dd3fc")}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M84,142 Q100,195 116,142Z" fill="{V(c, "#fbbf24")}" stroke="{INK}" stroke-width="3"/>'
            + star(38, 40, 11, V(c, "#fde68a"), 2.4) + star(165, 90, 9, V(c, "#fde68a"), 2.4) + heart(160, 32, 11, V(c, "#ff8fa3"), 2.4))


def v_robot(c):
    return (f'<line x1="100" y1="22" x2="100" y2="42" stroke="{INK}" stroke-width="3"/><circle cx="100" cy="18" r="7" fill="{V(c, "#e5484d")}" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="58" y="42" width="84" height="62" rx="14" fill="{V(c, "#a5b4fc")}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="82" cy="68" r="9" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="118" cy="68" r="9" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="82" cy="68" r="3.5" fill="{INK}"/><circle cx="118" cy="68" r="3.5" fill="{INK}"/>'
            f'<rect x="84" y="86" width="32" height="8" rx="4" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
            f'<rect x="50" y="112" width="100" height="70" rx="14" fill="{V(c, "#c7d2fe")}" stroke="{INK}" stroke-width="3"/>'
            + heart(100, 146, 20, V(c, "#e5484d")) +
            f'<rect x="28" y="120" width="20" height="44" rx="9" fill="{V(c, "#a5b4fc")}" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="152" y="120" width="20" height="44" rx="9" fill="{V(c, "#a5b4fc")}" stroke="{INK}" stroke-width="3"/>')


def v_cookie(c):
    chips = "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5.5" fill="{V(c, "#5b3a1e")}" stroke="{INK}" stroke-width="2"/>'
                    for x, y in [(70, 72), (128, 70), (60, 120), (140, 128), (100, 150), (108, 58), (150, 100)])
    return (f'<circle cx="100" cy="104" r="78" fill="{V(c, "#e0a96d")}" stroke="{INK}" stroke-width="3"/>' + chips +
            face(100, 102, 1.4) + heart(160, 30, 13, V(c, "#ff8fa3"), 2.4))


def v_donut(c):
    spr = "".join(f'<rect x="{x}" y="{y}" width="12" height="4.5" rx="2.2" transform="rotate({a} {x + 6} {y + 2})" fill="{V(c, col)}" stroke="{INK}" stroke-width="1.4"/>'
                  for (x, y, a), col in zip([(55, 70, 30), (90, 46, -20), (130, 60, 60), (148, 100, -40), (125, 145, 15), (62, 132, -60), (40, 104, 80)],
                                            ["#60a5fa", "#fbbf24", "#34d399", "#a78bfa", "#60a5fa", "#fbbf24", "#34d399"]))
    return (f'<circle cx="100" cy="104" r="80" fill="{V(c, "#e9b872")}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M30,95 C40,40 160,35 172,95 C178,120 160,118 150,130 C140,150 120,138 105,160 C88,150 70,160 55,140 C40,128 26,120 30,95Z" fill="{V(c, "#f9a8d4")}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="100" cy="102" r="22" fill="#fff" stroke="{INK}" stroke-width="3"/>' + spr)


def v_rainbow(c):
    cols = ["#ef4444", "#f59e0b", "#facc15", "#22c55e", "#3b82f6", "#a855f7"]
    arcs = "".join(f'<path d="M{20 + i * 11},140 A{80 - i * 11},{80 - i * 11} 0 0 1 {180 - i * 11},140" fill="none" stroke="{V(c, col)}" stroke-width="11"/>'
                   f'<path d="M{14.5 + i * 11},140 A{85.5 - i * 11},{85.5 - i * 11} 0 0 1 {185.5 - i * 11},140" fill="none" stroke="{INK}" stroke-width="1.6"/>'
                   for i, col in enumerate(cols))
    cloud = lambda x: (f'<path d="M{x - 32},160 a16,16 0 0 1 8,-28 a20,20 0 0 1 36,-4 a16,16 0 0 1 22,18 a12,12 0 0 1 -6,14Z" '  # noqa: E731
                       f'fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    return arcs + f'<path d="M80.5,140 A19.5,19.5 0 0 1 119.5,140" fill="none" stroke="{INK}" stroke-width="1.6"/>' + cloud(40) + cloud(170) + heart(100, 40, 0, "none", 0)


def v_star(c):
    return star(100, 106, 84, V(c, "#facc15"), 3.2, inner=.5) + face(100, 112, 1.3) + star(168, 32, 12, V(c, "#fde68a"), 2.2) + star(30, 36, 9, V(c, "#fde68a"), 2.2)


def v_bee(c):
    return (f'<ellipse cx="72" cy="68" rx="26" ry="34" transform="rotate(-25 72 68)" fill="{V(c, "#e0f2fe")}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="124" cy="64" rx="26" ry="34" transform="rotate(25 124 64)" fill="{V(c, "#e0f2fe")}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="100" cy="122" rx="66" ry="50" fill="{V(c, "#facc15")}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M72,78 Q64,122 74,166 M104,72 Q96,122 106,172 M134,80 Q126,122 136,164" fill="none" stroke="{INK}" stroke-width="9"/>'
            f'<circle cx="52" cy="112" r="5" fill="{INK}"/><path d="M40,128 Q48,136 58,130" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M166,122 L184,122" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' + heart(165, 30, 14, V(c, "#ff8fa3"), 2.4))


def v_cupcake(c):
    return (f'<path d="M50,110 L66,182 L134,182 L150,110Z" fill="{V(c, "#93c5fd")}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            + "".join(f'<line x1="{x}" y1="112" x2="{x + (100 - x) * .2:.0f}" y2="180" stroke="{INK}" stroke-width="2"/>' for x in (75, 100, 125)) +
            f'<path d="M42,112 C30,80 62,64 74,72 C78,44 122,40 128,70 C146,62 172,82 158,112Z" fill="{V(c, "#fbcfe8")}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            + heart(100, 40, 16, V(c, "#e5484d"), 2.6) + face(100, 146, 1.1))


def v_sun(c):
    rays = "".join(f'<line x1="{100 + 66 * math.cos(math.radians(a)):.1f}" y1="{104 + 66 * math.sin(math.radians(a)):.1f}" '
                   f'x2="{100 + 92 * math.cos(math.radians(a)):.1f}" y2="{104 + 92 * math.sin(math.radians(a)):.1f}" stroke="{V(c, "#f59e0b") if c else INK}" stroke-width="7" stroke-linecap="round"/>'
                   for a in range(0, 360, 30))
    return rays + f'<circle cx="100" cy="104" r="56" fill="{V(c, "#fde047")}" stroke="{INK}" stroke-width="3"/>' + face(100, 100, 1.5) + \
        f'<circle cx="74" cy="114" r="7" fill="{V(c, "#fda4af")}"/><circle cx="126" cy="114" r="7" fill="{V(c, "#fda4af")}"/>'


def v_ladybug(c):
    spots = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/>' for x, y in [(70, 110), (80, 150), (130, 110), (120, 150), (100, 175)])
    return (f'<circle cx="100" cy="60" r="28" fill="{INK}"/><path d="M88,36 Q78,14 66,16 M112,36 Q122,14 134,16" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="64" cy="16" r="5" fill="{INK}"/><circle cx="136" cy="16" r="5" fill="{INK}"/>'
            f'<circle cx="90" cy="56" r="5" fill="#fff"/><circle cx="110" cy="56" r="5" fill="#fff"/>'
            f'<ellipse cx="100" cy="128" rx="62" ry="64" fill="{V(c, "#ef4444")}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="100" y1="66" x2="100" y2="190" stroke="{INK}" stroke-width="3"/>' + spots + heart(168, 50, 14, V(c, "#ff8fa3"), 2.4))


def v_rock(c):
    return (f'<path d="M36,160 C20,120 40,70 80,58 C112,48 150,60 166,94 C182,128 172,160 150,170 C110,184 60,182 36,160Z" fill="{V(c, "#a8a29e")}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M70,90 q10,-8 22,-4 M130,140 q8,6 16,2 M58,140 q6,8 14,6" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
            + face(104, 116, 1.4) +
            f'<path d="M60,50 L50,30 M140,46 L150,26 M100,40 L100,18" stroke="{V(c, "#f59e0b") if c else INK}" stroke-width="5" stroke-linecap="round"/>')


def v_cat(c):
    return (f'<path d="M48,70 L56,20 L86,52 Z M152,70 L144,20 L114,52Z" fill="{V(c, "#fdba74")}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<ellipse cx="100" cy="100" rx="64" ry="56" fill="{V(c, "#fdba74")}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="78" cy="92" r="6" fill="{INK}"/><circle cx="122" cy="92" r="6" fill="{INK}"/>'
            + heart(100, 112, 7, V(c, "#e5484d"), 2) +
            f'<path d="M100,118 q-8,10 -16,4 M100,118 q8,10 16,4 M36,108 l30,2 M36,122 l30,-4 M164,108 l-30,2 M164,122 l-30,-4" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
            + heart(100, 178, 18, V(c, "#e5484d"), 2.6))


VALS = [(v_heart, "So glad we're friends!"), (v_rocket, "You're out of this world!"), (v_robot, "You make my heart go beep!"),
        (v_cookie, "You're one smart cookie!"), (v_donut, "Donut forget you're awesome!"), (v_rainbow, "You make my day brighter!"),
        (v_star, "You're a superstar!"), (v_bee, "Bee my Valentine!"), (v_cupcake, "Have a sweet Valentine's Day!"),
        (v_sun, "You light up our class!"), (v_ladybug, "Have a bug-tastic Valentine's Day!"), (v_rock, "You rock!"),
        (v_cat, "You're purr-fect, Valentine!")]


# ====================================================================== 14 Valentine cards
VCSS = """
.cards{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:0;min-height:0}
.card{border:1.4px dashed #aaa;margin:-0.7px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:6mm 6mm 5mm;min-height:0;position:relative}
.card .a{flex:1;min-height:0;width:100%;display:flex;align-items:center;justify-content:center}
.card h2{font-family:Fredoka;font-weight:700;font-size:19pt;text-align:center;line-height:1.1;margin:2mm 0 3mm}
.card.c h2{color:#c81e4b}
.tf{width:100%;font-weight:800;font-size:12pt}
.tf div{display:flex;gap:2mm;margin-top:2mm}.tf span{flex:1;border-bottom:1.4px solid #888}
.cover h1{font-family:Fredoka;font-size:40pt;color:#c81e4b;text-align:center;line-height:1.05;margin-top:6mm}
.cover p{text-align:center;font-size:15pt;margin-top:4mm;font-weight:700}
.thumbs{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm;margin-top:8mm;flex:1;min-height:0}
.thumbs div{border:2px solid #f3c1cf;border-radius:10px;padding:2mm;display:flex;align-items:center;justify-content:center;background:#fff5f8}
.tips{font-size:13pt;line-height:1.7;margin-top:3mm}
.tips li{margin-left:6mm}
table.cl{width:100%;border-collapse:collapse;font-size:12pt}
table.cl td{border:1.2px solid #bbb;height:8.6mm;padding:0 2mm}
table.cl th{background:#ffe4ec;border:1.2px solid #bbb;height:9mm}
"""


def vcard(fn, text, color, blank=False):
    art = "" if blank else svg(fn(color), "0 0 200 200")
    if blank:
        art = svg(heart(100, 100, 70, "#fff", 2.5) + '<text x="100" y="112" text-anchor="middle" font-family="Fredoka" font-size="15" fill="#999">draw here</text>', "0 0 200 200")
        h2 = '<div style="width:100%;border-bottom:1.4px solid #888;height:9mm;margin:2mm 0 3mm"></div>'
    else:
        h2 = f"<h2>{e(text)}</h2>"
    return (f'<div class="card {"c" if color else ""}"><div class="a">{art}</div>{h2}'
            f'<div class="tf"><div>To: <span></span></div><div>From: <span></span></div></div></div>')


def build_valentine(paper):
    foot = f"© {SHOP} · Personal & classroom use"
    designs = VALS[:12]
    pages = []
    thumbs = "".join(f"<div>{svg(fn(True), '0 0 200 200')}</div>" for fn, _ in designs[:8])
    pages.append(page(f'<div class="cover"><h1>Valentine Cards<br>for the Whole Class</h1>'
                      f'<p>24 printable cards · 12 in color + 12 to color yourself · To/From lines</p>'
                      f'<div class="thumbs">{thumbs}</div><p>Print · Cut · Write names · Share</p></div>', 1, foot=foot))
    pages.append(page('<ol class="tips">'
                      '<li>Print the color pages (3–5) and/or the color-your-own pages (6–8) at 100% / “Actual size”.</li>'
                      '<li>Card stock (65–110 lb / 176–300 gsm) makes sturdier cards; plain paper works too.</li>'
                      '<li>Cut along the dashed lines: 4 cards per page.</li>'
                      '<li>Write To and From. Tape on a lollipop, pencil, sticker or small treat if you like.</li>'
                      '<li>Page 9 has blank “draw your own” cards. Page 10 is a class list so nobody is left out.</li>'
                      '<li>Print as many as you need for your own class or family. Please don’t resell or share the file.</li></ol>'
                      f'<div class="art" style="margin-top:6mm">{svg(v_heart(True) , "0 0 200 200", "height:70mm")}</div>',
                      2, "How to use", "A quick guide for parents and teachers", foot))
    n = 3
    for color in (True, False):
        for k in range(3):
            cards = "".join(vcard(fn, t, color) for fn, t in designs[k * 4:(k + 1) * 4])
            pages.append(page(f'<div class="cards">{cards}</div>', n, foot=foot))
            n += 1
    blank = "".join(vcard(None, "", False, blank=True) for _ in range(4))
    pages.append(page(f'<div class="cards">{blank}</div>', n, foot=foot))
    n += 1
    rows = "".join(f"<tr><td style='width:8mm;text-align:center'>{i}</td><td></td><td style='width:18mm'></td></tr>" for i in range(1, 27))
    pages.append(page(f'<table class="cl"><tr><th>#</th><th>Name</th><th>Card done ✓</th></tr>{rows}</table>', n,
                      "My Class List", "Write every name, then tick each card as you finish it", foot))
    # reorder: cover, how-to, then color, coloring, blank, list (tips text refers to pages)
    return doc("Valentine Cards for Kids", pages, css(paper, VCSS))


# ====================================================================== 15 Bridal shower games
SAGE, BLUSH, GOLD = "#7c9a7e", "#e8b4b8", "#b8954a"
BCSS = """
@font-face{font-family:Caladea;src:local('Caladea')}
body{font-family:'Liberation Serif',Caladea,serif}
.page{padding:14mm 16mm 11mm}
.ph h1{font-family:Caladea,'Liberation Serif',serif;font-weight:700;font-style:italic;font-size:30pt;color:#4a5f4c;letter-spacing:.5px}
.ph p{font-family:Nunito;font-size:11pt;color:#555;text-transform:uppercase;letter-spacing:2px}
.deco{height:13mm;display:flex;justify-content:center;margin-bottom:2mm}
.name{font-family:Nunito;font-size:12pt;margin-bottom:4mm;display:flex;gap:2mm}.name span{flex:1;border-bottom:1.3px solid #999}
ol.q{font-size:13pt;line-height:1.35;padding-left:8mm}
ol.q li{padding:1.4mm 0;border-bottom:1px solid #ddd;display:flex;justify-content:space-between;gap:4mm}
ol.q li b{font-weight:400}
.hs{font-family:Nunito;font-weight:800;font-size:10pt;color:#4a5f4c;white-space:nowrap}
.bingo{display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:auto repeat(5,1fr);border:2px solid #4a5f4c;flex:1;min-height:0}
.bingo div{border:1px solid #9fb3a0;display:flex;align-items:center;justify-content:center;text-align:center;font-family:Nunito;font-size:10.5pt;font-weight:700;padding:1mm;line-height:1.15}
.bingo .h{background:#4a5f4c;color:#fff;font-family:Caladea,serif;font-size:20pt;font-style:italic;padding:1.5mm}
.bingo .free{background:#f6e3e4;font-size:9pt}
.half{flex:1;display:flex;flex-direction:column;min-height:0;padding:3mm 0}
.half+.half{border-top:1.4px dashed #aaa;padding-top:6mm}
.hb{font-family:Caladea,serif;font-style:italic;font-size:20pt;text-align:center;color:#4a5f4c}
.wr{display:grid;grid-template-columns:1fr auto 1fr;font-size:13pt;align-items:center}
.wr div{padding:2.2mm 2mm;border-bottom:1px solid #ddd}.wr .or{font-family:Nunito;font-weight:800;font-size:9pt;color:#b8954a}
.sc{display:grid;grid-template-columns:1fr 1fr;gap:3mm 10mm;font-size:13pt}
.sc div{display:flex;gap:3mm;align-items:flex-end;padding:1mm 0}.sc b{font-family:Nunito;letter-spacing:3px;min-width:34mm}.sc span{flex:1;border-bottom:1.3px solid #999;height:7mm}
.ws{display:flex;gap:8mm;flex:1;min-height:0;align-items:center}.ws .art{flex:1.6}
.ws ul{list-style:none;font-family:Nunito;font-size:12pt;line-height:1.8;columns:1}
.cards4{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;min-height:0}
.c4{border:1.4px dashed #aaa;margin:-.7px;padding:7mm;display:flex;flex-direction:column}
.c4 h3{font-family:Caladea,serif;font-style:italic;font-size:19pt;color:#4a5f4c;text-align:center;margin-bottom:3mm}
.c4 .ln{border-bottom:1.2px solid #bbb;height:8.5mm}
.c4 small{font-family:Nunito;font-size:9pt;color:#666;text-align:center;display:block;margin-bottom:2mm}
.tags{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);min-height:0}
.tags div{border:1.4px dashed #aaa;margin:-.7px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:Caladea,serif;font-style:italic;font-size:22pt;color:#4a5f4c}
.tags small{font-family:Nunito;font-style:normal;font-size:10pt;color:#777;margin-top:2mm}
.guide{font-family:Nunito;font-size:11.5pt;line-height:1.55}
.guide h3{font-family:Caladea,serif;font-style:italic;font-size:16pt;color:#4a5f4c;margin:3mm 0 1mm}
.guide td{padding:1mm 2mm;vertical-align:top;border-bottom:1px solid #eee}
.fg{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(4,1fr);flex:1;min-height:0;border:2px solid #4a5f4c}
.fg div{border:1px solid #9fb3a0;padding:2mm;font-family:Nunito;font-size:10pt;display:flex;flex-direction:column;justify-content:space-between}
.fg span{border-bottom:1.2px solid #bbb;height:6mm}
.key{font-family:Nunito;font-size:12pt;line-height:1.6}
"""


def sprig(w=260):
    leaves = ""
    for i in range(7):
        x = 20 + i * 18
        leaves += (f'<ellipse cx="{x}" cy="{22 - (i % 2) * 10}" rx="9" ry="4.5" transform="rotate({-30 if i % 2 else 30} {x} {22 - (i % 2) * 10})" fill="{SAGE}" opacity=".85"/>')
    right = leaves.replace('cx="', 'data-x="')  # placeholder not used
    left = f'<g>{leaves}</g><path d="M10,22 Q75,14 140,22" fill="none" stroke="{SAGE}" stroke-width="1.6"/>'
    return svg(left + f'<g transform="translate({w},0) scale(-1,1)">{left}</g>' + heart(w / 2, 20, 9, BLUSH, 1.2), f"0 0 {w} 40", "height:13mm") if right else ""


BINGO_POOL = ["Towels", "Wine glasses", "Blender", "Candles", "Cookbook", "Gift card", "Bed sheets", "Stand mixer", "Picture frame",
              "Knife set", "Toaster", "Coffee maker", "Dinner plates", "Mixing bowls", "Throw blanket", "Pillows", "Bath robe",
              "Cutting board", "Air fryer", "Vase", "Pots & pans", "Baking pans", "Champagne flutes", "Food storage", "Serving tray",
              "Doormat", "Spa basket", "Tea kettle", "Utensils", "Measuring cups", "Bottle of wine", "Pajamas", "Cheese board",
              "Slow cooker", "Mugs", "Laundry basket", "Photo album", "Recipe box", "Bath towels set", "Something blue"]
KNOW = ["Where did the couple meet?", "How long have they been together?", "Where was their first date?", "Who said “I love you” first?",
        "What is the bride’s favorite food?", "What is the bride’s go-to drink?", "What is the bride’s favorite movie?",
        "What is her favorite flower?", "Where was she born?", "What was her first job?", "What is her dream vacation?",
        "What is her favorite season?", "What is her hidden talent?", "Coffee or tea?", "What is her favorite song right now?",
        "How did the proposal happen?", "What is her favorite dessert?", "What is her middle name?", "Which pet does she love most: cats or dogs?",
        "Where are they going on the honeymoon?"]
HESHE = ["Who is the better cook?", "Who is always late?", "Who said “I love you” first?", "Who spends more money?", "Who is the better driver?",
         "Who hogs the blanket?", "Who falls asleep first?", "Who is messier?", "Who apologizes first after a fight?", "Who takes longer to get ready?",
         "Who is the better dancer?", "Who is more romantic?", "Who has more shoes?", "Who controls the TV remote?", "Who is the early bird?",
         "Who is funnier?", "Who would get lost without GPS?", "Who plans the dates?", "Who cries at movies?", "Who will do the dishes?"]
RATHER = [("Beach honeymoon", "Mountain cabin"), ("Big wedding", "Tiny elopement"), ("Breakfast in bed", "Dinner out"),
          ("Dance all night", "Sit and chat"), ("Read the book", "Watch the movie"), ("Cake", "Pie"), ("Sunrise", "Sunset"),
          ("City trip", "Road trip"), ("Cook at home", "Order takeout"), ("Flowers", "Chocolates"), ("Rom-com", "Thriller"),
          ("Cats", "Dogs"), ("Heels", "Flats"), ("Coffee date", "Wine date"), ("Plan everything", "Go with the flow")]
SCRAMBLE = ["BOUQUET", "VEIL", "HONEYMOON", "ENGAGED", "CHAMPAGNE", "RING", "BRIDESMAID", "TUXEDO", "RECEPTION", "VOWS", "GARTER",
            "TOAST", "FIRST DANCE", "WEDDING CAKE", "GROOM"]
WS_WORDS = ["BRIDE", "GROOM", "VOWS", "RING", "VEIL", "CAKE", "TOAST", "DANCE", "KISS", "LOVE", "FLOWERS", "GOWN", "BOUQUET", "HONEYMOON", "SHOWER"]
FIND = ["Has known the bride 10+ years", "Was born in another country", "Has been a bridesmaid 3+ times", "Traveled by plane this year",
        "Has the same birth month as the bride", "Can speak two languages", "Has met the groom’s parents", "Drove more than 1 hour today",
        "Has been married 20+ years", "Has a dog", "Got engaged on a holiday", "Can name the bride’s favorite food",
        "Is wearing something blue", "Has been to a wedding this year", "Was at the proposal", "Brought a homemade gift"]


def scramble(w, rnd):
    parts = []
    for word in w.split():
        letters = list(word)
        for _ in range(20):
            rnd.shuffle(letters)
            if "".join(letters) != word:
                break
        parts.append("".join(letters))
    return " ".join(parts)


def build_shower(paper):
    foot = f"© {SHOP} · Personal use"
    D = f'<div class="deco">{sprig()}</div>'
    pages = []
    n = [0]

    def P(body, title, sub=None):
        n[0] += 1
        pages.append(page(D + body if title else body, n[0], title, sub, foot))

    games = [("Bridal Shower Bingo", "Cards are pre-filled with gifts. Guests mark each gift as the bride opens it. First full row wins.", "2–14"),
             ("How Well Do You Know the Bride?", "Guests answer; the host reads the bride's answers from the host key. Most right wins.", "15–16"),
             ("He Said, She Said", "Guests guess who is more likely: HE (groom) or SHE (bride). Ask the couple beforehand.", "17–18"),
             ("Would She Rather", "Circle what the bride would choose. She reveals her picks.", "19"),
             ("Word Scramble", "Unscramble wedding words. Fastest correct sheet wins. Key on page 29.", "20"),
             ("Word Search", "Find 15 wedding words. First to finish wins. Key on page 29.", "21"),
             ("Find the Guest", "Mingle and find a guest for each square. First full sheet wins.", "22"),
             ("Advice for the Bride", "Guests write advice cards for the bride to keep.", "23"),
             ("Date Night Ideas", "Guests write a date idea for the couple's first year.", "24"),
             ("Wishes for the Couple", "Guests write wishes and predictions.", "25"),
             ("Prize tags", "Cut out and attach to prizes.", "26"),
             ("Host answer sheets & keys", "Fill in before the shower.", "27–29")]
    guide = ('<table class="guide"><tr><td><b>Game</b></td><td><b>How to play</b></td><td><b>Pages</b></td></tr>'
             + "".join(f"<tr><td>{a}</td><td>{e(b)}</td><td>{c}</td></tr>" for a, b, c in games) + "</table>")
    P(f'<div class="guide">{guide}<h3>Tips</h3>Print at 100% (“Actual size”) on Letter or A4. Print one game sheet per guest. '
      f'Use a pen and a timer (5 minutes per game works well). Small prizes: candles, chocolate, hand cream, mini prosecco.</div>',
      "Bridal Shower Games", "11 printable games · host guide")
    # Bingo: 24 unique cards, 2 per page = 12 pages + 1 blank half
    rnd = random.Random(2027)
    cards = []
    for i in range(24):
        items = rnd.sample(BINGO_POOL, 24)
        cards.append(items)

    def bingo(items, k):
        cells = "".join(f'<div class="h">{ch}</div>' for ch in "BRIDE")
        for j in range(25):
            if j == 12:
                cells += '<div class="free">♥<br>FREE</div>'
            else:
                cells += f"<div>{e(items[j if j < 12 else j - 1]) if items else ''}</div>"
        return (f'<div class="half"><div class="hb">Bridal Shower Bingo <span style="font-size:10pt;font-family:Nunito;font-style:normal;color:#999">#{k}</span></div>'
                f'<div class="name" style="margin:2mm 0">Name: <span></span></div><div class="bingo">{cells}</div></div>')
    for p in range(12):
        n[0] += 1
        pages.append(page(bingo(cards[2 * p], 2 * p + 1) + bingo(cards[2 * p + 1], 2 * p + 2), n[0], foot=foot))
    n[0] += 1
    pages.append(page(bingo([], "blank") + '<div class="half"><div class="hb">Gift words used on the cards</div><div class="key" style="columns:3;margin-top:4mm">'
                      + "".join(f"{e(w)}<br>" for w in BINGO_POOL) + "</div></div>", n[0], foot=foot))

    nm = '<div class="name">Name: <span></span></div>'
    P(nm + '<ol class="q">' + "".join(f"<li><b>{e(q)}</b><span style='flex:0 0 40%;border-bottom:1.2px solid #bbb'></span></li>" for q in KNOW[:12]) + "</ol>",
      "How Well Do You Know the Bride?", "Part 1 of 2")
    P(nm + f'<ol class="q" start="13">' + "".join(f"<li><b>{e(q)}</b><span style='flex:0 0 40%;border-bottom:1.2px solid #bbb'></span></li>" for q in KNOW[12:]) +
      '</ol><p style="font-family:Nunito;font-size:11pt;margin-top:5mm;text-align:center">Score: ____ / 20</p>', "How Well Do You Know the Bride?", "Part 2 of 2")
    for part, qs, st in [(1, HESHE[:10], 1), (2, HESHE[10:], 11)]:
        P(nm + f'<p style="font-family:Nunito;font-size:11pt;margin-bottom:3mm">Circle <b>HE</b> (the groom) or <b>SHE</b> (the bride).</p><ol class="q" start="{st}">' +
          "".join(f"<li><b>{e(q)}</b><span class='hs'>HE &nbsp;/&nbsp; SHE</span></li>" for q in qs) + "</ol>", "He Said, She Said", f"Part {part} of 2")
    P(nm + '<p style="font-family:Nunito;font-size:11pt;margin-bottom:2mm">Circle what you think the bride would choose.</p><div class="wr">' +
      "".join(f"<div style='text-align:right'>{e(a)}</div><div class='or'>OR</div><div>{e(b)}</div>" for a, b in RATHER) + "</div>", "Would She Rather?")
    rnd = random.Random(14)
    scr = [scramble(w, rnd) for w in SCRAMBLE]
    P(nm + '<div class="sc">' + "".join(f"<div><b>{i + 1}. {e(s)}</b><span></span></div>" for i, s in enumerate(scr)) + "</div>", "Wedding Word Scramble",
      "Unscramble the wedding words")
    grid, placed = puzzles.word_search([list(w) for w in WS_WORDS], 14, 77, [(1, 0), (0, 1), (1, 1)], "ABCDEFGHIJKLMNOPRSTUVWY")
    frag, size = puzzles.word_search_svg(grid, placed, cell=34, font="Nunito")
    P(nm + f'<div class="ws"><div class="art">{svg(frag, f"-2 -2 {size + 4} {size + 4}")}</div><ul>' + "".join(f"<li>☐ {w}</li>" for w in WS_WORDS) + "</ul></div>",
      "Wedding Word Search", "Across, down and diagonal")
    P(nm + '<div class="fg">' + "".join(f"<div>{e(f)}<span></span></div>" for f in FIND) + "</div>", "Find the Guest",
      "Find someone who… and write their name")
    for title, small, rows in [("Advice for the Bride", "My best advice for a happy marriage", 6), ("Date Night Ideas", "A date idea for your first year", 6),
                               ("Wishes for the Couple", "My wish for you two", 6)]:
        c = "".join(f'<div class="c4"><h3>{title}</h3><small>{small}</small>' + '<div class="ln"></div>' * rows +
                    '<small style="margin-top:3mm">From: ____________________</small></div>' for _ in range(4))
        n[0] += 1
        pages.append(page(f'<div class="cards4">{c}</div>', n[0], foot=foot))
    n[0] += 1
    pages.append(page('<div class="tags">' + "".join(f"<div>{t}<small>Bridal Shower Prize</small></div>" for t in ["You’re a winner!", "Well played!"] * 4) + "</div>",
                      n[0], foot=foot))
    P('<div class="name">Bride’s answers (fill in before the shower)</div><ol class="q">' + "".join(
        f"<li><b>{e(q)}</b><span style='flex:0 0 40%;border-bottom:1.2px solid #bbb'></span></li>" for q in KNOW) + "</ol>", "Host Key: Know the Bride")
    P('<div class="name">Ask the couple before the shower and circle the answers</div><ol class="q">' + "".join(
        f"<li><b>{e(q)}</b><span class='hs'>HE / SHE</span></li>" for q in HESHE) + "</ol>", "Host Key: He Said, She Said")
    fragk, sizek = puzzles.word_search_svg(grid, placed, cell=34, font="Nunito", answers=True)
    P(f'<div style="display:flex;gap:8mm;flex:1;min-height:0"><div class="key" style="flex:1"><b>Word Scramble</b><br>' +
      "".join(f"{i + 1}. {e(w)}<br>" for i, w in enumerate(SCRAMBLE)) +
      f'</div><div class="art" style="flex:1.4">{svg(fragk, f"-2 -2 {sizek + 4} {sizek + 4}")}</div></div>', "Answer Keys")
    return doc("Bridal Shower Games", pages, css(paper, BCSS))


# ====================================================================== 16 Passover kids pack
def seder_plate(c=False):
    items = [("Zeroa", "shank bone", 100, 52), ("Beitzah", "egg", 150, 85), ("Maror", "bitter herb", 150, 145),
             ("Charoset", "apple &amp; nuts", 100, 178), ("Karpas", "greens", 50, 145), ("Chazeret", "lettuce", 50, 85)]
    out = f'<circle cx="100" cy="115" r="96" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="100" cy="115" r="84" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    for name, sub, x, y in items:
        out += (f'<circle cx="{x}" cy="{y}" r="25" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
                f'<text x="{x}" y="{y + 1}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="9.5">{name}</text>'
                f'<text x="{x}" y="{y + 11}" text-anchor="middle" font-family="Nunito" font-size="6.5">{sub}</text>')
    out += star(100, 115, 16, "#fff", 2, pts=6, inner=.58)
    return out


def matzah(x=0, y=0, w=150, h=120, rot=0):
    dots = "".join(f'<circle cx="{x + 14 + i * 16}" cy="{y + 16 + j * 18}" r="2.2" fill="{INK}"/>' for i in range(int((w - 20) / 16)) for j in range(int((h - 20) / 18)))
    lines = "".join(f'<line x1="{x + 8}" y1="{y + 25 + j * 18}" x2="{x + w - 8}" y2="{y + 25 + j * 18}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="2 5"/>' for j in range(int((h - 30) / 18)))
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><path d="M{x},{y + 4} Q{x + w / 2},{y - 4} {x + w},{y + 3} L{x + w - 3},{y + h} Q{x + w / 2},{y + h + 5} {x + 2},{y + h - 2}Z" '
            f'fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>{lines}{dots}</g>')


def cup(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 L80,0 Q78,55 40,62 Q2,55 0,0Z" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M36,62 L36,100 M44,62 L44,100" stroke="{INK}" stroke-width="3"/><path d="M14,108 Q40,94 66,108Z" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            + star(40, 26, 13, "#fff", 2, pts=6, inner=.58) + "</g>")


def frog(x=0, y=0, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="100" cy="120" rx="70" ry="52" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="68" cy="66" r="22" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="132" cy="66" r="22" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="68" cy="66" r="9" fill="{INK}"/><circle cx="132" cy="66" r="9" fill="{INK}"/>'
            f'<path d="M64,118 Q100,146 136,118" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/>'
            f'<path d="M40,160 Q20,176 30,186 L66,186 Q60,172 70,164 M160,160 Q180,176 170,186 L134,186 Q140,172 130,164" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<ellipse cx="100" cy="140" rx="30" ry="18" fill="none" stroke="{INK}" stroke-width="2"/></g>')


def pyramids():
    return (f'<circle cx="300" cy="70" r="36" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            + "".join(f'<line x1="{300 + 46 * math.cos(math.radians(a)):.0f}" y1="{70 + 46 * math.sin(math.radians(a)):.0f}" x2="{300 + 60 * math.cos(math.radians(a)):.0f}" y2="{70 + 60 * math.sin(math.radians(a)):.0f}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for a in range(0, 360, 45)) +
            f'<path d="M30,250 L130,110 L230,250Z M150,250 L230,140 L310,250Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M130,110 L150,250 M230,140 L245,250" stroke="{INK}" stroke-width="2"/>'
            + "".join(f'<line x1="{60 + i * 2}" y1="{208 - i * 28 + 0}" x2="{200 - i * 2}" y2="{208 - i * 28}" stroke="{INK}" stroke-width="1.3"/>' for i in range(0, 1)) +
            f'<path d="M0,250 Q90,236 180,250 T360,250 L360,280 L0,280Z" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M20,268 q10,-6 20,0 q10,6 20,0 M220,266 q10,-6 20,0 q10,6 20,0" fill="none" stroke="{INK}" stroke-width="2"/>'
            f'<g transform="translate(250,170)"><path d="M0,80 L10,40 Q20,20 30,40 L40,80Z" fill="#fff" stroke="{INK}" stroke-width="2.4"/><circle cx="20" cy="22" r="11" fill="#fff" stroke="{INK}" stroke-width="2.4"/></g>')


PLAGUES = ["Blood", "Frogs", "Lice", "Wild animals", "Sick animals", "Boils", "Hail", "Locusts", "Darkness", "Firstborn"]
PWORDS = ["PASSOVER", "MATZAH", "SEDER", "MOSES", "EGYPT", "FROGS", "AFIKOMAN", "HAGGADAH", "ELIJAH", "CHAROSET", "FREEDOM", "WINE", "KARPAS", "PHARAOH"]
CLUES = ["I’m soft and you rest your head on me at night.", "Cold inside, I keep the milk and juice.", "You sit on me to eat your dinner.",
         "Open me and you’ll find shirts and socks.", "I have pages and stories inside.", "I keep you clean in the bath.",
         "I’m by the door: shoes go on me.", "Last clue! Look where the grown-up who hid me sits."]
SB_WORDS = ["Matzah", "Grape juice", "Egg", "Bitter herbs", "Charoset", "Parsley", "Salt water", "Elijah’s cup", "Afikoman", "Four questions",
            "Pillow", "Candles", "Haggadah", "Shank bone", "Dayenu song", "Frog", "Seder plate", "Washing hands", "Open the door", "Ten plagues",
            "Miriam’s cup", "Karpas", "Hide & seek", "Chicken soup"]

PCSS = """
.ph h1{color:#1e4b8f}
.cover{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center;border:3px solid #1e4b8f;border-radius:14px;padding:10mm}
.cover h1{font-family:Fredoka;font-size:42pt;color:#1e4b8f;line-height:1}
.cover p{font-size:15pt;font-weight:700}
.box{border:2.5px solid #1e4b8f;border-radius:12px;padding:5mm 7mm;font-size:13pt;line-height:1.55;margin-bottom:5mm}
.box h3{font-family:Fredoka;color:#1e4b8f;font-size:15pt;margin-bottom:1mm}
.match{display:grid;grid-template-columns:1fr 1fr;gap:4mm 30mm;font-size:15pt;font-weight:700;margin-top:4mm}
.match div{display:flex;align-items:center;gap:3mm;padding:2mm 0}
.dot{width:5mm;height:5mm;border-radius:50%;border:2px solid #1b1b1b;display:inline-block}
.fq{font-size:15pt;line-height:1.6}.fq li{margin:0 0 3.5mm 7mm}.fq b{color:#1e4b8f}
.clues{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);min-height:0}
.clues div{border:1.4px dashed #999;margin:-.7px;padding:4mm 6mm;display:flex;flex-direction:column;justify-content:center;font-size:13pt;font-weight:700}
.clues b{font-family:Fredoka;color:#1e4b8f;font-size:12pt}
.sb{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(4,1fr);border:2.5px solid #1e4b8f;flex:1;min-height:0}
.sb div{border:1px solid #9bb3d6;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;font-size:12pt;padding:1mm}
.half{flex:1;display:flex;flex-direction:column;min-height:0;padding:2mm 0 4mm}.half+.half{border-top:1.4px dashed #999;padding-top:5mm}
.hb{font-family:Fredoka;font-size:17pt;color:#1e4b8f;text-align:center;margin-bottom:2mm}
.ws{display:flex;gap:6mm;flex:1;min-height:0;align-items:center}.ws .art{flex:1.7}.ws ul{list-style:none;font-size:13pt;line-height:1.75}
.count{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:6mm;flex:1;min-height:0}
.count>div{border:2px solid #1e4b8f;border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:3mm}
.count .nb{width:16mm;height:14mm;border:2.5px solid #1b1b1b;border-radius:6px}
.toc{columns:2;font-size:12.5pt;line-height:1.7;margin-bottom:4mm}
.ans{display:grid;grid-template-columns:1fr 1fr;gap:6mm;flex:1;min-height:0}.ans>div{display:flex;flex-direction:column;min-height:0}.ans h3{font-family:Fredoka;text-align:center}
.ans svg{flex:1;min-height:0}
"""


def build_passover(paper):
    foot = f"© {SHOP} · Personal, family & classroom use"
    pages, n = [], [0]

    def P(body, title=None, sub=None):
        n[0] += 1
        pages.append(page(body, n[0], title, sub, foot))

    P(f'<div class="cover"><div><p style="letter-spacing:3px;color:#b8954a">PASSOVER 2027 · PESACH</p><h1>Passover Activity Pack</h1>'
      f'<p>Coloring · puzzles · seder games · afikoman hunt</p></div><div class="art" style="width:100%">{svg(seder_plate(), "0 15 200 200", "height:95mm")}</div>'
      f'<div style="display:flex;gap:10mm;height:34mm">{svg(matzah(5, 5, 150, 110), "0 0 160 125")}{svg(cup(10, 5), "0 0 100 120")}{svg(frog(), "0 30 200 165")}</div>'
      f'<p>Ages 4–10 · first seder: Wednesday evening, April 21, 2027</p></div>')
    toc = ["Contents & the Passover story", "Color the seder plate", "Hop! Color the frog", "Matzah & Elijah’s cup", "The pyramids of Egypt",
           "The ten plagues: match them", "Maze: find the afikoman", "Passover word search", "The Four Questions", "Afikoman hunt clue cards",
           "Seder bingo (2 cards)", "Seder bingo (2 more cards)", "Count & write", "Draw your seder table", "Answer key"]
    P('<ol class="toc">' + "".join(f"<li>{e(t)} <i style='color:#888'>p.{i + 2}</i></li>" for i, t in enumerate(toc)) + "</ol>"
      '<div class="box"><h3>The Passover story in a nutshell</h3>Long ago the Israelites were slaves in Egypt. Moses asked Pharaoh again and again: '
      '“Let my people go!” After ten plagues, Pharaoh let them leave. They left in such a hurry that their bread had no time to rise, so it became '
      'flat matzah. At the seder we tell the story, eat matzah, ask the Four Questions and celebrate freedom.</div>'
      '<div class="box"><h3>Printing tips</h3>Print at 100% (“Actual size”) on Letter or A4. Coloring pages look great on plain paper. '
      'Print the bingo and clue cards on card stock if you can. Print as many copies as you need for your family or class.</div>', "What’s inside")
    P(f'<div class="art">{svg(seder_plate(), "0 15 200 200")}</div>', "Color the Seder Plate", "Each food on the plate helps tell the Passover story")
    P(f'<div class="art">{svg(frog() + star(30, 30, 0, "none", 0), "0 30 200 165")}</div>', "Hop! Color the Frog", "Frogs were the second plague. Draw a lily pad under the frog!")
    P(f'<div class="art">{svg(matzah(10, 40, 210, 170, -6) + cup(250, 60, 1.5), "0 0 380 260")}</div>', "Matzah & Elijah’s Cup",
      "Color the matzah and decorate the cup we fill for Elijah")
    P(f'<div class="art">{svg(pyramids(), "0 0 360 285")}</div>', "The Pyramids of Egypt", "Color the scene. Can you draw Moses’ staff?")
    order = [3, 8, 1, 6, 10, 2, 5, 9, 4, 7]
    left = "".join(f"<div>{i}. <span class='dot'></span></div>" for i in range(1, 11))
    right = "".join(f"<div><span class='dot'></span> {PLAGUES[k - 1]}</div>" for k in order)
    P(f'<div class="match"><div style="flex-direction:column;align-items:flex-start;gap:6mm">{left}</div><div style="flex-direction:column;align-items:flex-start;gap:6mm">{right}</div></div>'
      '<p style="margin-top:8mm;font-size:12pt">Draw a line from each number to the plague that came in that order. Answers on the last page.</p>',
      "The Ten Plagues", "Match each plague to its number (1 = first)")
    frag, W, H, _ = puzzles.maze_svg(12, 15, 4545, cell=26)
    mz = (frag + f'<g transform="translate({W - 60},{H + 6}) scale(.42)">{matzah(0, 0, 130, 100)}</g>'
          f'<text x="13" y="-12" font-family="Fredoka" font-weight="700" font-size="16">START ↓</text>'
          f'<text x="{W - 140}" y="{H + 34}" font-family="Fredoka" font-weight="700" font-size="16">AFIKOMAN →</text>')
    P(f'<div class="art">{svg(mz, f"-10 -34 {W + 20} {H + 90}")}</div>', "Maze: Find the Afikoman", "Help the kids find the hidden matzah")
    grid, placed = puzzles.word_search([list(w) for w in PWORDS], 14, 5787, [(1, 0), (0, 1), (1, 1)], "ABCDEFGHIJKLMNOPRSTUVWY")
    fr, size = puzzles.word_search_svg(grid, placed, cell=34)
    P(f'<div class="ws"><div class="art">{svg(fr, f"-2 -2 {size + 4} {size + 4}")}</div><ul>' + "".join(f"<li>☐ {w}</li>" for w in PWORDS) + "</ul></div>",
      "Passover Word Search", "Words go across, down and diagonally")
    P('<div class="box" style="font-size:16pt;text-align:center"><b>Why is this night different from all other nights?</b></div><ol class="fq">'
      '<li>On all other nights we eat bread or matzah. <b>Tonight we eat only matzah.</b></li>'
      '<li>On all other nights we eat all kinds of vegetables. <b>Tonight we eat bitter herbs (maror).</b></li>'
      '<li>On all other nights we don’t dip our food even once. <b>Tonight we dip twice.</b></li>'
      '<li>On all other nights we eat sitting up or leaning. <b>Tonight we all lean (recline).</b></li></ol>'
      '<p style="font-size:12.5pt;margin-top:3mm">The youngest at the table usually asks. Practice reading them out loud, then color the border!</p>'
      f'<div class="art">{svg("".join(star(30 + i * 60, 20, 14, "#fff", 2.2, pts=6, inner=.58) for i in range(10)), "0 0 600 40", "width:100%")}</div>',
      "The Four Questions", "Ma Nishtana, in English")
    P('<div class="clues">' + "".join(f"<div><b>Clue {i + 1}</b>{e(c)}</div>" for i, c in enumerate(CLUES)) + "</div>", "Afikoman Hunt Clue Cards",
      "Grown-ups: cut out, hide each clue where the one before points, and hide the afikoman at the end")
    rnd = random.Random(21)

    def sbcard(k):
        w = rnd.sample(SB_WORDS, 16)
        return f'<div class="half"><div class="hb">Seder Bingo #{k}</div><div class="sb">' + "".join(f"<div>{e(x)}</div>" for x in w) + "</div></div>"
    P(sbcard(1) + sbcard(2), None)
    P(sbcard(3) + sbcard(4), None)
    things = [(frog, 3, "frogs"), (lambda x, y, s: f'<g transform="translate({x},{y}) scale({s})">{matzah(0, 0, 150, 120)}</g>', 5, "matzahs"),
              (lambda x, y, s: f'<g transform="translate({x},{y}) scale({s * 1.4})">{cup(0, 0)}</g>', 2, "cups"),
              (lambda x, y, s: star(x + 100 * s, y + 100 * s, 90 * s, "#fff", 3, pts=6, inner=.58), 4, "stars")]
    boxes = ""
    for fn, k, name in things:
        items = "".join(fn(10 + (i % 3) * 130, 10 + (i // 3) * 130, .55) for i in range(k))
        boxes += f'<div><div class="art" style="width:100%">{svg(items, "0 0 400 270")}</div><div style="font-weight:800">How many {name}? <span class="nb" style="display:inline-block;vertical-align:middle"></span></div></div>'
    P(f'<div class="count">{boxes}</div>', "Count & Write", "Count each group and write the number in the box")
    P(f'<div class="art" style="border:3px dashed #9bb3d6;border-radius:14px">{svg(seder_plate(), "-300 -60 800 350", "height:30mm;opacity:.25")}</div>',
      "Draw Your Seder Table", "Who is coming? What is on the table? Draw it here!")
    fk, Wk, Hk, _ = puzzles.maze_svg(12, 15, 4545, cell=26, solution=True)
    frk, sizek = puzzles.word_search_svg(grid, placed, cell=34, answers=True)
    P(f'<div class="ans"><div><h3>Maze</h3>{svg(fk, f"-10 -10 {Wk + 20} {Hk + 20}")}</div><div><h3>Word search</h3>{svg(frk, f"-2 -2 {sizek + 4} {sizek + 4}")}</div></div>'
      '<div class="box" style="margin-top:4mm"><h3>Ten plagues in order</h3>' + ", ".join(f"{i + 1}. {p}" for i, p in enumerate(PLAGUES)) +
      '<br><h3 style="margin-top:2mm">Count & write</h3>frogs 3 · matzahs 5 · cups 2 · stars 4</div>', "Answer Key", "For grown-ups")
    return doc("Passover Activity Pack", pages, css(paper, PCSS))


# ====================================================================== 17 Jewish holiday calendar 2027
def _vd():
    spec = importlib.util.spec_from_file_location("vd", REPO / "products" / "seasonal-2027" / "verify_dates.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


D = dt.date
# Diaspora schedule (outside Israel). (date, label, kind) kind: major / minor / fast / modern
HOL = [(D(2027, 1, 23), "Tu BiShvat", "minor"), (D(2027, 3, 22), "Fast of Esther", "fast"), (D(2027, 3, 23), "Purim", "minor"),
       (D(2027, 3, 24), "Shushan Purim", "minor"), (D(2027, 4, 21), "Erev Pesach · 1st Seder", "eve"),
       (D(2027, 4, 22), "Passover day 1 · 2nd Seder", "major"), (D(2027, 4, 23), "Passover day 2", "major")] + \
      [(D(2027, 4, d), "Chol HaMoed Pesach", "minor") for d in range(24, 28)] + \
      [(D(2027, 4, 28), "Passover day 7", "major"), (D(2027, 4, 29), "Passover day 8", "major"),
       (D(2027, 5, 4), "Yom HaShoah", "modern"), (D(2027, 5, 11), "Yom HaZikaron", "modern"), (D(2027, 5, 12), "Yom HaAtzmaut", "modern"),
       (D(2027, 5, 25), "Lag BaOmer", "minor"), (D(2027, 6, 4), "Yom Yerushalayim", "modern"), (D(2027, 6, 10), "Erev Shavuot", "eve"),
       (D(2027, 6, 11), "Shavuot day 1", "major"), (D(2027, 6, 12), "Shavuot day 2", "major"), (D(2027, 7, 22), "Fast of 17 Tammuz", "fast"),
       (D(2027, 8, 11), "Erev Tisha B'Av", "eve"), (D(2027, 8, 12), "Tisha B'Av", "fast"), (D(2027, 8, 18), "Tu B'Av", "minor"),
       (D(2027, 10, 1), "Erev Rosh Hashanah", "eve"), (D(2027, 10, 2), "Rosh Hashanah 5788", "major"), (D(2027, 10, 3), "Rosh Hashanah day 2", "major"),
       (D(2027, 10, 4), "Fast of Gedaliah", "fast"), (D(2027, 10, 10), "Kol Nidre", "eve"), (D(2027, 10, 11), "Yom Kippur", "major"),
       (D(2027, 10, 15), "Erev Sukkot", "eve"), (D(2027, 10, 16), "Sukkot day 1", "major"), (D(2027, 10, 17), "Sukkot day 2", "major")] + \
      [(D(2027, 10, d), "Chol HaMoed Sukkot", "minor") for d in range(18, 22)] + \
      [(D(2027, 10, 22), "Hoshana Raba", "minor"), (D(2027, 10, 23), "Shemini Atzeret", "major"), (D(2027, 10, 24), "Simchat Torah", "major"),
       (D(2027, 12, 24), "Hanukkah: 1st candle", "eve")] + \
      [(D(2027, 12, d), f"Hanukkah day {d - 24}", "minor") for d in range(25, 32)]
HCHECK = [  # (date, hebrew year, month, day) checked with the arithmetic calendar
    (D(2027, 1, 23), 5787, 11, 15), (D(2027, 3, 23), 5787, 13, 14), (D(2027, 4, 22), 5787, 1, 15), (D(2027, 4, 28), 5787, 1, 21),
    (D(2027, 5, 25), 5787, 2, 18), (D(2027, 6, 11), 5787, 3, 6), (D(2027, 7, 22), 5787, 4, 17), (D(2027, 8, 12), 5787, 5, 9),
    (D(2027, 8, 18), 5787, 5, 15), (D(2027, 10, 2), 5788, 7, 1), (D(2027, 10, 11), 5788, 7, 10), (D(2027, 10, 16), 5788, 7, 15),
    (D(2027, 10, 22), 5788, 7, 21), (D(2027, 10, 23), 5788, 7, 22), (D(2027, 12, 25), 5788, 9, 25)]
KCOL = {"major": "#1e4b8f", "eve": "#7a5c1e", "minor": "#2e7d4f", "fast": "#6b6b6b", "modern": "#8a2c4b"}
MNAMES = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
CCSS = """
.page{padding:11mm 12mm 9mm}
.mh{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:3mm;border-bottom:3px solid #1e4b8f;padding-bottom:2mm}
.mh h1{font-family:Fredoka;font-size:34pt;color:#1e4b8f;line-height:1}.mh span{font-family:Fredoka;font-size:20pt;color:#b8954a}
table.m{width:100%;flex:1;border-collapse:collapse;table-layout:fixed}
table.m th{font-family:Nunito;font-weight:800;font-size:10pt;color:#555;padding:1.5mm;border-bottom:2px solid #ccc}
table.m td{border:1px solid #c9d3df;vertical-align:top;padding:1.2mm 1.5mm;font-size:8pt;line-height:1.15}
table.m td .d{font-family:Fredoka;font-weight:700;font-size:13pt}
table.m td.o{background:#f6f7f9}
table.m td .h{font-weight:800;margin-top:.6mm}
.notes{display:flex;gap:4mm;margin-top:3mm;font-size:9pt}.notes div{flex:1;border:1px solid #c9d3df;border-radius:6px;padding:2mm;height:22mm}
.yr{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm 6mm;flex:1}
.ym h3{font-family:Fredoka;color:#1e4b8f;font-size:12pt;text-align:center}
.ym table{width:100%;border-collapse:collapse;font-size:8.5pt;text-align:center}.ym td,.ym th{padding:.5mm}
.ym th{color:#888}
.hl{columns:2;font-size:10pt;line-height:1.5}.hl div{break-inside:avoid}
.legend{font-size:9pt;margin-top:2mm;display:flex;gap:5mm;flex-wrap:wrap}.legend b{display:inline-block;width:3mm;height:3mm;border-radius:50%;margin-right:1mm}
.cv{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:3px solid #1e4b8f;border-radius:14px}
.cv h1{font-family:Fredoka;font-size:72pt;color:#1e4b8f;line-height:1}.cv h2{font-family:Fredoka;font-size:26pt;color:#b8954a}
.cv p{font-size:13pt;font-weight:700;margin-top:3mm}
"""


def build_calendar(paper):
    vd = _vd()
    for d, y, m, dd in HCHECK:
        got = vd.greg(vd.fixed(y, m, dd))
        assert got == d, (d, y, m, dd, got)
    hol = {}
    for d, lbl, k in HOL:
        hol.setdefault(d, []).append((lbl, k))
    foot = f"© {SHOP} · Holiday dates for outside Israel; holidays begin at sundown the evening before"
    pages = []
    cal = calendar.Calendar(firstweekday=6)
    big = "".join(star(60 + i * 90, 30, 18, "#fff", 2, pts=6, inner=.58) for i in range(5))
    legend = '<div class="legend">' + "".join(f'<span><b style="background:{c}"></b>{t}</span>' for t, c in
                                               [("Major holiday", KCOL["major"]), ("Evening before / candles", KCOL["eve"]), ("Minor holiday", KCOL["minor"]),
                                                ("Fast day", KCOL["fast"]), ("Israeli national day", KCOL["modern"])]) + "</div>"
    pages.append(page(f'<div class="cv"><h2>CALENDAR</h2><h1>2027</h1><h2>with Jewish Holidays</h2><div style="height:30mm;width:80%;margin:6mm 0">{svg(big, "0 0 450 60")}</div>'
                      '<p>12 monthly pages · year at a glance · holiday list</p><p>5787–5788 · dates for the USA, Canada, UK, Europe, Australia</p></div>', 1, foot=foot))
    yr = ""
    for m in range(1, 13):
        rows = ""
        for wk in cal.monthdatescalendar(2027, m):
            rows += "<tr>" + "".join(
                (f'<td style="color:{KCOL[hol[d][0][1]]};font-weight:800">{d.day}</td>' if d in hol else f"<td>{d.day}</td>") if d.month == m else "<td></td>"
                for d in wk) + "</tr>"
        yr += f'<div class="ym"><h3>{MNAMES[m - 1]}</h3><table><tr>' + "".join(f"<th>{x}</th>" for x in "SMTWTFS") + f"</tr>{rows}</table></div>"
    pages.append(page(f'<div class="yr">{yr}</div>{legend}', 2, "2027 at a Glance", None, foot))
    for m in range(1, 13):
        weeks = cal.monthdatescalendar(2027, m)
        rows = ""
        for wk in weeks:
            cells = ""
            for d in wk:
                hs = "".join(f'<div class="h" style="color:{KCOL[k]}">{e(lbl)}</div>' for lbl, k in hol.get(d, []))
                cells += f'<td class="{"" if d.month == m else "o"}"><div class="d" style="{"" if d.month == m else "color:#bbb"}">{d.day}</div>{hs if d.month == m else ""}</td>'
            rows += f"<tr>{cells}</tr>"
        body = (f'<div class="mh"><h1>{MNAMES[m - 1]}</h1><span>2027</span></div><table class="m"><tr>' +
                "".join(f"<th>{x}</th>" for x in ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]) + f"</tr>{rows}</table>"
                '<div class="notes"><div>Notes</div><div>To do</div><div>Birthdays & anniversaries</div></div>')
        pages.append(page(body, m + 2, foot=foot))
    lst = "".join(f'<div><b style="color:{KCOL[k]}">{d.strftime("%a, %b %-d")}</b> · {e(lbl)}</div>' for d, lbl, k in HOL)
    pages.append(page(f'<div class="hl">{lst}</div>{legend}<p style="font-size:9pt;margin-top:3mm">Jewish holidays begin at sundown on the evening before the date shown '
                      f'and end at nightfall. In Israel, Passover, Shavuot and Sukkot have one festival day instead of two (Passover day 8 and Shavuot day 2 are not observed there). '
                      f'Customs vary; check with your community for candle-lighting times.</p>', 15, "2027 Jewish Holidays", "Outside Israel (diaspora) dates", foot))
    return doc("2027 Calendar with Jewish Holidays", pages, css(paper, CCSS))


JOBS = {"14": ("14-valentine-classroom-cards", "Valentine-Cards-for-Kids", build_valentine),
        "15": ("15-bridal-shower-games", "Bridal-Shower-Games", build_shower),
        "16": ("16-passover-kids-activity-pack", "Passover-Activity-Pack-2027", build_passover),
        "17": ("17-jewish-holiday-calendar-2027", "2027-Calendar-Jewish-Holidays", build_calendar)}

if __name__ == "__main__":
    for k in sys.argv[1:] or list(JOBS):
        print_pdfs(*JOBS[k])
