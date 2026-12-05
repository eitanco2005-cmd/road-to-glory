"""R10 listing images (SVG bundles 20-23, Hebrew prints 24-26): product mockups drawn in code + info cards.
Uses images.doc() (1500x1125 CSS px, rendered at 2x = 3000x2250) like every other listing."""
import html
import pathlib
import re

from PIL import Image

import images as I

HERE = pathlib.Path(__file__).resolve().parent
CUT = HERE / "_cache" / "cut"
PR = HERE / "_cache" / "r10p"
FONTS = (HERE / "cut" / "fonts").as_uri()
e = html.escape

I.THEMES.update({
    "judaica": dict(bg="#EEF1F6", ink="#1F2A44", accent="#2F4C8A", gold="#B08D3C", soft="#FFFFFF", chip="#FFFFFF"),
    "craft": dict(bg="#F4EFE8", ink="#2B2A33", accent="#7A4E3A", gold="#C08A3E", soft="#FFFFFF", chip="#FFFFFF"),
    "print": dict(bg="#EFEAE2", ink="#2A2622", accent="#7D6234", gold="#B08D3C", soft="#FFFFFF", chip="#FFFFFF"),
})
EXTRA_CSS = (f"@font-face{{font-family:FRL;src:url({FONTS}/FrankRuhlLibre-Bold.ttf);font-weight:700}}"
             f"@font-face{{font-family:FRL;src:url({FONTS}/FrankRuhlLibre-Medium.ttf);font-weight:500}}")


def doc(theme, body):
    return I.doc(theme, body, EXTRA_CSS)


# ------------------------------------------------------------------ design paths
def design(key, stem):
    s = (CUT / key / "svg" / f"{stem}.svg").read_text()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    d = re.search(r' d="([^"]+)"', s).group(1)
    w, h = [float(v) for v in vb.split()[2:]]
    return vb, d, w, h


def dsvg(key, stem, color, w=None, h=None, style=""):
    """inline <svg> of a design, fit into w x h px box (aspect kept)."""
    vb, d, dw, dh = design(key, stem)
    if w and h:
        k = min(w / dw, h / dh)
    else:
        k = (w / dw) if w else (h / dh)
    return (f'<svg viewBox="{vb}" width="{dw * k:.1f}" height="{dh * k:.1f}" style="display:block;{style}">'
            f'<path fill="{color}" fill-rule="evenodd" d="{d}"/></svg>')


def placed(svg_html, cx, cy):
    return f'<div style="position:absolute;left:{cx}px;top:{cy}px;transform:translate(-50%,-50%)">{svg_html}</div>'


# ------------------------------------------------------------------ objects drawn in SVG/CSS
def tee(x, y, w, color, inner):
    h = w * 1.06
    path = (f"M{w*.32} 0 Q{w*.5} {w*.09} {w*.68} 0 L{w*.98} {w*.13} L{w} {w*.36} L{w*.83} {w*.39} L{w*.83} {h} L{w*.17} {h} "
            f"L{w*.17} {w*.39} L0 {w*.36} L{w*.02} {w*.13} Z")
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;filter:drop-shadow(0 18px 30px rgba(0,0,0,.18))">'
            f'<svg width="{w}" height="{h}" style="position:absolute"><path d="{path}" fill="{color}"/>'
            f'<path d="M{w*.36} {w*.01} Q{w*.5} {w*.11} {w*.64} {w*.01}" stroke="rgba(0,0,0,.12)" stroke-width="{w*.018}" fill="none"/>'
            f'<path d="M{w*.17} {w*.39} L{w*.17} {h}" stroke="rgba(0,0,0,.06)" stroke-width="3"/></svg>'
            f'<div style="position:absolute;left:{w*.5}px;top:{w*.5}px;transform:translate(-50%,-50%)">{inner}</div></div>')


def mug(x, y, w, color, inner):
    h = w * 1.05
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w * 1.32}px;height:{h}px">'
            f'<div style="position:absolute;right:0;top:{h*.2}px;width:{w*.45}px;height:{h*.52}px;border:{w*.075}px solid {color};'
            f'border-radius:0 46% 46% 0;border-left:none;filter:brightness(.96)"></div>'
            f'<div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;border-radius:{w*.05}px {w*.05}px {w*.1}px {w*.1}px;'
            f'background:linear-gradient(90deg,rgba(0,0,0,.10),rgba(255,255,255,.35) 22%,rgba(0,0,0,0) 45%,rgba(0,0,0,.12)),{color};'
            f'box-shadow:0 26px 40px rgba(0,0,0,.18)"></div>'
            f'<div style="position:absolute;left:{w*.5}px;top:{h*.5}px;transform:translate(-50%,-50%)">{inner}</div></div>')


def board(x, y, w, h, bg, inner, frame=None, radius=10):
    fr = f"border:{frame[0]}px solid {frame[1]};" if frame else ""
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};{fr}border-radius:{radius}px;'
            f'box-shadow:0 26px 50px rgba(0,0,0,.22);display:flex;align-items:center;justify-content:center">{inner}</div>')


WOOD = ("repeating-linear-gradient(92deg,rgba(255,255,255,.05) 0 7px,rgba(0,0,0,.05) 7px 11px,rgba(255,255,255,.03) 11px 23px),"
        "linear-gradient(180deg,#8B5E3C,#7A5032 50%,#6E4529)")
ACRYLIC = "linear-gradient(135deg,rgba(255,255,255,.75),rgba(255,255,255,.35) 40%,rgba(255,255,255,.6))"


def easel(x, y, w, h):
    return (f'<div style="position:absolute;left:{x + w*.18}px;top:{y + h*.6}px;width:14px;height:{h*.62}px;background:#5B3B23;transform:rotate(9deg)"></div>'
            f'<div style="position:absolute;left:{x + w*.8}px;top:{y + h*.6}px;width:14px;height:{h*.62}px;background:#5B3B23;transform:rotate(-9deg)"></div>')


def tote(x, y, w, color, inner):
    h = w * 1.08
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h + w*.35}px">'
            f'<div style="position:absolute;left:{w*.24}px;top:0;width:{w*.52}px;height:{w*.5}px;border:{w*.035}px solid {color};'
            f'border-bottom:none;border-radius:{w*.3}px {w*.3}px 0 0;filter:brightness(.92)"></div>'
            f'<div style="position:absolute;left:0;top:{w*.35}px;width:{w}px;height:{h}px;background:{color};border-radius:6px;'
            f'box-shadow:0 26px 40px rgba(0,0,0,.18)"></div>'
            f'<div style="position:absolute;left:{w*.5}px;top:{w*.35 + h*.5}px;transform:translate(-50%,-50%)">{inner}</div></div>')


def chips(items, theme):
    return "".join(f'<span class=chip style="box-shadow:0 4px 14px rgba(0,0,0,.06)">{e(c)}</span>' for c in items)


def title_block(theme, kicker, title, sub, chip_items, left=80, width=560, top=None):
    t = I.THEMES[theme]
    pos = f"top:{top}px" if top is not None else "top:0;bottom:0;justify-content:center"
    return (f'<div style="position:absolute;left:{left}px;{pos};width:{width}px;display:flex;flex-direction:column">'
            f'<div style="font-size:28px;font-weight:800;letter-spacing:3px;color:{t["gold"]};text-transform:uppercase;margin-bottom:20px">{e(kicker)}</div>'
            f'<h1 style="font-size:80px;color:{t["accent"]}">{e(title)}</h1>'
            f'<p style="font-size:32px;margin:26px 0 34px;font-weight:700;line-height:1.3">{e(sub)}</p><div>{chips(chip_items, theme)}</div></div>')


# ------------------------------------------------------------------ generic SVG-bundle cards
def designs_grid(theme, key, stems, title, sub, cols=6, color=None, label=True):
    t = I.THEMES[theme]
    color = color or t["ink"]
    rows = (len(stems) + cols - 1) // cols
    cw = (1500 - 140 - (cols - 1) * 22) / cols
    chh = min(cw * 0.72, (1125 - 250 - 50 - (rows - 1) * 22) / rows)
    cells = ""
    for s in stems:
        lab = f'<div style="font-size:17px;font-weight:800;opacity:.55;margin-top:6px;white-space:nowrap;overflow:hidden">{e(s.split("-", 1)[1].replace("-", " "))}</div>' if label else ""
        cells += (f'<div style="width:{cw}px;height:{chh}px;background:#fff;border-radius:16px;box-shadow:0 6px 20px rgba(0,0,0,.07);'
                  f'display:flex;flex-direction:column;align-items:center;justify-content:center;padding:12px">'
                  f'{dsvg(key, s, color, cw - 40, chh - (52 if label else 30))}{lab}</div>')
    body = (f'<div class=cap><h2>{e(title)}</h2><p>{e(sub)}</p></div>'
            f'<div style="position:absolute;left:70px;right:70px;top:230px;display:flex;flex-wrap:wrap;gap:22px;justify-content:center">{cells}</div>')
    return doc(theme, body)


def clean_cut_card(theme, key, stem, bullets):
    t = I.THEMES[theme]
    vb, d, dw, dh = design(key, stem)
    k = min(820 / dw, 330 / dh)
    outline = (f'<svg viewBox="{vb}" width="{dw*k}" height="{dh*k}"><path d="{d}" fill="none" stroke="{t["accent"]}" '
               f'stroke-width="{1.6 / k}"/></svg>')
    filled = dsvg(key, stem, t["ink"], 820, 330)
    bl = "".join(f'<div style="font-size:30px;font-weight:700;margin-bottom:24px;padding-left:46px;position:relative">'
                 f'<span style="position:absolute;left:0;color:{t["accent"]};font-size:34px">✓</span>{e(b)}</div>' for b in bullets)
    body = (f'<div class=cap><h2>Clean, single-layer cut files</h2><p>What your machine sees: one welded outline, nothing hidden</p></div>'
            f'<div style="position:absolute;left:70px;top:240px;width:880px;height:380px;background:#fff;border-radius:22px;display:flex;'
            f'align-items:center;justify-content:center;box-shadow:0 10px 30px rgba(0,0,0,.08)">{outline}'
            f'<div style="position:absolute;left:22px;top:16px;font-size:22px;font-weight:800;opacity:.5">CUT PATH VIEW</div></div>'
            f'<div style="position:absolute;left:70px;top:650px;width:880px;height:380px;background:#fff;border-radius:22px;display:flex;'
            f'align-items:center;justify-content:center;box-shadow:0 10px 30px rgba(0,0,0,.08)">{filled}'
            f'<div style="position:absolute;left:22px;top:16px;font-size:22px;font-weight:800;opacity:.5">FILLED VIEW</div></div>'
            f'<div style="position:absolute;left:1000px;right:60px;top:260px">{bl}</div>')
    return doc(theme, body)


def formats_card(theme, n, name):
    t = I.THEMES[theme]
    rows = [("SVG", "Cricut Design Space, Silhouette Designer Ed., ScanNCut, Inkscape"),
            ("DXF", "Silhouette Studio Basic (free), laser & CNC software"),
            ("PNG", "300 dpi, transparent background: print then cut, sublimation, stickers"),
            ("EPS + PDF", "Illustrator, Affinity, CorelDRAW, LightBurn"),
            ("START HERE PDF", "Catalog of all designs, how to upload, license")]
    cards = "".join(
        f'<div style="display:flex;align-items:center;gap:30px;background:#fff;border-radius:22px;padding:26px 34px;margin-bottom:20px;'
        f'box-shadow:0 8px 24px rgba(0,0,0,.06)"><div style="min-width:250px;font-family:Fredoka;font-weight:700;font-size:44px;'
        f'color:{t["accent"]}">{e(a)}</div><div style="font-size:29px;font-weight:700">{e(b)}</div></div>' for a, b in rows)
    body = (f'<div class=cap><h2>What you get</h2><p>{n} designs in every format · 5 downloads · instant</p></div>'
            f'<div style="position:absolute;left:70px;right:70px;top:230px">{cards}</div>')
    return doc(theme, body)


CUT_STEPS = [("Download", "5 files from your Etsy Purchases page. Unzip the one for your software."),
             ("Upload", "Cricut: Upload > Upload Image > pick the SVG. Silhouette Basic: open the DXF."),
             ("Cut", "Size it, cut it, weed it. One layer, already welded. Mirror for iron-on.")]


def license_card(theme):
    t = I.THEMES[theme]
    yes = ["Personal projects, gifts, your own events", "Sell up to 250 finished physical items per design",
           "Shirts, mugs, signs, decals, cards, toppers"]
    no = ["Reselling or sharing the files", "Print-on-demand shops", "Digital products made from the files"]
    col = lambda h, xs, c, m: (f'<div style="flex:1;background:#fff;border-radius:28px;padding:40px 44px;box-shadow:0 10px 30px rgba(0,0,0,.08)">'  # noqa: E731
                               f'<h3 style="font-size:44px;color:{c};margin-bottom:28px">{h}</h3>' +
                               "".join(f'<div style="font-size:30px;font-weight:700;margin-bottom:22px;padding-left:46px;position:relative">'
                                       f'<span style="position:absolute;left:0;color:{c}">{m}</span>{e(x)}</div>' for x in xs) + "</div>")
    body = (f'<div class=cap><h2>Small-business friendly</h2><p>Personal + small commercial use included · fonts are open-licensed (SIL OFL)</p></div>'
            f'<div style="position:absolute;left:70px;right:70px;top:250px;display:flex;gap:40px">'
            f'{col("You can", yes, t["accent"], "✓")}{col("Please don’t", no, "#A23B3B", "✕")}</div>'
            f'<div style="position:absolute;left:70px;right:70px;bottom:60px;text-align:center;font-size:30px;font-weight:800;'
            f'background:#fff;border-radius:20px;padding:24px">Digital download · no physical item is shipped</div>')
    return doc(theme, body)


# ------------------------------------------------------------------ 20 Hebrew lettering
def spec_hebrew(x):
    t, k = "judaica", "20"
    T = I.THEMES[t]
    hero_body = (title_block(t, "SVG · Cricut · Silhouette", "Hebrew Lettering SVG Bundle",
                             "12 Hebrew words, each also with English transliteration. Spelled right, cut clean.",
                             ["24 designs", "SVG DXF PNG EPS PDF", "Single layer", "Commercial use"], width=600) +
                 board(720, 120, 700, 420, "#fff", dsvg(k, "01b-Shalom-Hebrew-English", T["accent"], 560, 330), radius=22) +
                 board(720, 580, 335, 240, "#fff", dsvg(k, "04a-Chai-Hebrew", T["ink"], 240, 170), radius=22) +
                 board(1085, 580, 335, 240, "#fff", dsvg(k, "02a-Ahava-Hebrew", "#B0413E", 270, 170), radius=22) +
                 board(720, 850, 700, 200, "#fff", dsvg(k, "06a-Shabbat-Shalom-Hebrew", T["ink"], 560, 140), radius=22))
    mock1 = (f'<div class=cap><h2>Made for shirts, mugs and gifts</h2><p>Iron-on vinyl, permanent vinyl, print then cut</p></div>'
             + tee(90, 250, 660, "#2F4C8A", dsvg(k, "01b-Shalom-Hebrew-English", "#FFFFFF", 300, 200))
             + mug(860, 420, 420, "#FFFFFF", dsvg(k, "07b-Toda-Hebrew-English", "#1F2A44", 300, 200)))
    mock2 = (f'<div class=cap><h2>Home signs in Hebrew</h2><p>Wood, acrylic, doormats, wall decals</p></div>'
             + board(80, 250, 760, 470, WOOD, dsvg(k, "08b-Bruchim-HaBaim-Hebrew-English", "#FFFFFF", 640, 360), radius=8)
             + board(900, 250, 520, 330, "#FFFFFF", dsvg(k, "09b-Bayit-Hebrew-English", "#1F2A44", 380, 250), frame=(16, "#C9B79C"), radius=4)
             + tote(960, 610, 400, "#E9DFCC", dsvg(k, "11a-Am-Yisrael-Chai-Hebrew", "#1F2A44", 320, 120)))
    words = (f'<div class=cap><h2>12 words, spelled right</h2><p>Hebrew · transliteration · meaning (all read right to left, ready to cut)</p></div>'
             '<div style="position:absolute;left:70px;right:70px;top:230px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px">'
             + "".join(f'<div style="background:#fff;border-radius:18px;padding:18px 26px;box-shadow:0 6px 20px rgba(0,0,0,.06)">'
                       f'<div style="font-family:FRL;font-weight:700;font-size:52px;direction:rtl;text-align:right;color:{T["accent"]}">{he}</div>'
                       f'<div style="font-size:26px;font-weight:800">{e(tr)}</div><div style="font-size:22px;font-weight:700;opacity:.6">{e(en)}</div></div>'
                       for he, tr, en in WORDS()) + "</div>")
    stems = sorted(p.stem for p in (CUT / k / "svg").glob("*.svg"))
    return [doc(t, hero_body), doc(t, mock1), designs_grid(t, k, stems, "All 24 designs", "Hebrew only + Hebrew with English", cols=6, label=False),
            doc(t, words), doc(t, mock2),
            clean_cut_card(t, k, "06b-Shabbat-Shalom-Hebrew-English",
                           ["Every letter is a path: no fonts needed", "Welded into one layer", "Counters are true holes",
                            "No loose tiny pieces", "Checked down to 3 in (7.5 cm) wide"]),
            formats_card(t, 24, "Hebrew"), I.steps(t, "How to use", CUT_STEPS, footer="Digital download · no physical item is shipped"),
            license_card(t)]


def WORDS():
    import sys
    sys.path.insert(0, str(HERE / "cut"))
    import designs
    return designs.WORDS


# ------------------------------------------------------------------ 21 Wedding
def spec_wedding(x):
    t, k = "wedding", "21"
    T = I.THEMES[t]
    stems = sorted(p.stem for p in (CUT / k / "svg").glob("*.svg"))
    signs = [s for s in stems if not s.startswith("T")]
    tables = [s for s in stems if s.startswith("T")]
    hero_body = (title_block(t, "SVG · Cricut · Silhouette", "Wedding Signs SVG Bundle",
                             "14 classic wedding signs + table numbers 1 to 30. Elegant script, welded and ready to cut.",
                             ["44 designs", "Table numbers 1–30", "SVG DXF PNG EPS PDF", "Commercial use"], width=600) +
                 board(730, 110, 690, 520, ACRYLIC, dsvg(k, "01-Welcome-to-our-Wedding", "#FFFFFF", 560, 330, "filter:drop-shadow(0 2px 2px rgba(0,0,0,.35))"),
                       frame=(4, "rgba(255,255,255,.9)"), radius=6).replace("background:", "backdrop-filter:blur(2px);background:#C9B5A5;background-image:") +
                 easel(730, 110, 690, 520) +
                 board(760, 760, 300, 260, "#FFFFFF", dsvg(k, "T07-Table-Number-7", T["ink"], 150, 190), radius=4) +
                 board(1100, 760, 300, 260, "#FFFFFF", dsvg(k, "02-Cards-and-Gifts", T["ink"], 230, 210), radius=4))
    mock = (f'<div class=cap><h2>Signs your guests will notice</h2><p>White vinyl on acrylic, black on wood or a mirror, gold foil on cardstock</p></div>'
            + board(80, 240, 640, 820, WOOD, dsvg(k, "03-Unplugged-Ceremony", "#FFFFFF", 520, 640), radius=6)
            + board(780, 240, 640, 380, "#1D1D1F", dsvg(k, "05-Choose-a-Seat-Not-a-Side", "#E9D7A5", 520, 300), frame=(14, "#B8975A"), radius=4)
            + board(780, 660, 300, 400, "#FFFFFF", dsvg(k, "06-Please-Sign-Our-Guestbook", T["ink"], 240, 300), radius=4)
            + board(1120, 660, 300, 400, "#F3E9DE", dsvg(k, "09-Love-is-Sweet", T["ink"], 240, 300), radius=4))
    tn = (f'<div class=cap><h2>Table numbers 1 to 30</h2><p>Each number is its own file. Cut them in vinyl or as card toppers.</p></div>'
          '<div style="position:absolute;left:70px;right:70px;top:240px;display:flex;flex-wrap:wrap;gap:16px;justify-content:center">'
          + "".join(f'<div style="width:122px;height:150px;background:#fff;border-radius:10px;box-shadow:0 6px 16px rgba(0,0,0,.08);'
                    f'display:flex;align-items:center;justify-content:center">{dsvg(k, s, T["ink"], 90, 118)}</div>' for s in tables) + "</div>")
    return [doc(t, hero_body), doc(t, mock), designs_grid(t, k, signs, "14 wedding signs", "Welcome, cards & gifts, unplugged, find your seat and more", cols=5),
            doc(t, tn),
            clean_cut_card(t, k, "01-Welcome-to-our-Wedding",
                           ["Script letters welded together: no overlaps to cut through", "One layer per sign", "No fonts needed",
                            "Checked for hairlines at sign size", "Resize freely, stays sharp"]),
            formats_card(t, 44, "Wedding"), I.steps(t, "How to use", CUT_STEPS, footer="Digital download · no physical item is shipped"),
            license_card(t)]


# ------------------------------------------------------------------ 22 Jewish holidays
def spec_holidays(x):
    t, k = "mitzvah", "22"
    T = I.THEMES[t]
    stems = sorted(p.stem for p in (CUT / k / "svg").glob("*.svg"))
    hero_body = (title_block(t, "SVG · Cricut · Silhouette", "Jewish Holidays SVG Bundle",
                             "Shabbat, Passover, Purim, Hanukkah and Rosh Hashanah, in English and Hebrew, plus seder plate labels.",
                             [f"{len(stems)} designs", "English + Hebrew", "SVG DXF PNG EPS PDF", "Commercial use"], width=600) +
                 board(720, 110, 700, 430, "#fff", dsvg(k, "01-Shabbat-Shalom", T["accent"], 560, 330), radius=22) +
                 board(720, 570, 335, 230, "#fff", dsvg(k, "05-Happy-Passover", "#7A2E2E", 250, 190), radius=22) +
                 board(1085, 570, 335, 230, "#fff", dsvg(k, "07-Happy-Purim", "#6B3FA0", 270, 190), radius=22) +
                 board(720, 830, 700, 210, "#fff", dsvg(k, "10-Chanukah-Sameach-Hebrew", "#1E5AA8", 560, 150), radius=22))
    seder = [s for s in stems if "Seder-Label" in s]
    order = ["Zeroa", "Beitzah", "Karpas", "Maror", "Charoset", "Chazeret"]
    seder = sorted(seder, key=lambda s: order.index(s.rsplit("-", 1)[1]))
    import math
    plate = ""
    for i, s in enumerate(seder):
        a = math.radians(-90 + i * 60)
        plate += placed(dsvg(k, s, "#3D2B1F", 150, 95), 430 + 255 * math.cos(a), 650 + 255 * math.sin(a))
    plate_html = (f'<div class=cap><h2>Seder plate labels, Hebrew + English</h2><p>Zeroa · Beitzah · Karpas · Maror · Charoset · Chazeret</p></div>'
                  f'<div style="position:absolute;left:{430 - 380}px;top:{650 - 380}px;width:760px;height:760px;border-radius:50%;'
                  f'background:radial-gradient(circle,#FFFFFF 0 55%,#F1EADF 56% 64%,#FFFFFF 65%);box-shadow:0 26px 60px rgba(0,0,0,.2)"></div>'
                  + plate + placed(dsvg(k, "16-Matzah", "#3D2B1F", 170, 200), 430, 650)
                  + board(900, 300, 520, 330, "#FFFFFF", dsvg(k, "14-Elijahs-Cup", "#7A2E2E", 300, 280), radius=18)
                  + board(900, 680, 520, 330, "#FFFFFF", dsvg(k, "15-Afikoman", "#3D2B1F", 360, 240), radius=18))
    mock = (f'<div class=cap><h2>Mugs, totes and Shabbat gifts</h2><p>Iron-on and permanent vinyl, or print the PNGs</p></div>'
            + mug(110, 330, 430, "#FFFFFF", dsvg(k, "02-Shabbat-Shalom-Hebrew", "#2F4C8A", 300, 230))
            + tote(760, 250, 560, "#E9DFCC", dsvg(k, "09-Happy-Hanukkah", "#1E5AA8", 400, 330)))
    return [doc(t, hero_body), doc(t, plate_html), designs_grid(t, k, stems, f"All {len(stems)} designs", "English, Hebrew and seder labels", cols=6),
            doc(t, mock),
            clean_cut_card(t, k, "02-Shabbat-Shalom-Hebrew",
                           ["Hebrew spelled correctly, right to left", "Star of David welded into the design", "One layer, no overlaps",
                            "No loose tiny pieces", "Checked at the smallest size listed"]),
            formats_card(t, len(stems), "Holidays"), I.steps(t, "How to use", CUT_STEPS, footer="Digital download · no physical item is shipped"),
            license_card(t)]


# ------------------------------------------------------------------ 23 Valentine kids
def spec_valentine(x):
    t, k = "valentine", "23"
    T = I.THEMES[t]
    stems = sorted(p.stem for p in (CUT / k / "svg").glob("*.svg"))
    hero_body = (title_block(t, "SVG · Cricut · Silhouette", "Kids Valentine SVG Bundle",
                             "14 sweet phrases + 4 heart shapes for kids' shirts, class gifts and treat bags.",
                             [f"{len(stems)} designs", "SVG DXF PNG EPS PDF", "Single layer", "Commercial use"], width=600) +
                 tee(720, 120, 420, "#F7C6D3", dsvg(k, "01-Little-Love-Bug", "#C81E4B", 230, 190)) +
                 tee(1040, 380, 400, "#FFFFFF", dsvg(k, "10-Classroom-Cutie", "#C81E4B", 220, 170)) +
                 board(740, 700, 300, 300, "#fff", dsvg(k, "17-Arrow-Heart", "#C81E4B", 220, 200), radius=22))
    mock = (f'<div class=cap><h2>Shirts, treat bags and cards</h2><p>Iron-on vinyl for tees, adhesive vinyl for cups and bags</p></div>'
            + tee(80, 240, 560, "#FFFFFF", dsvg(k, "07-Happy-Valentines-Day", "#C81E4B", 300, 250))
            + tote(700, 300, 330, "#FBE3EA", dsvg(k, "05-XOXO", "#C81E4B", 260, 140))
            + mug(1070, 420, 300, "#FFFFFF", dsvg(k, "11-Love-You-More", "#C81E4B", 220, 190)))
    return [doc(t, hero_body), doc(t, mock), designs_grid(t, k, stems, f"All {len(stems)} designs", "Phrases + hearts", cols=6, color=T["accent"]),
            clean_cut_card(t, k, "04-Little-Heartbreaker",
                           ["Rounded, kid-friendly letters", "Welded into one layer", "Easy to weed", "No loose tiny pieces",
                            "Checked at the smallest size listed"]),
            formats_card(t, len(stems), "Valentine"), I.steps(t, "How to use", CUT_STEPS, footer="Digital download · no physical item is shipped"),
            license_card(t)]


# ------------------------------------------------------------------ 24-26 Hebrew prints
def print_jpg(file, sz, style, maxw=1400):
    """downscaled copy of a 300 dpi page for mockups."""
    idx = {"cream": 1, "modern": 2, "sage": 3}[style]
    src = PR / "jpg" / file / f"{file}-{sz}-{idx}-{style}.jpg"
    out = PR / "thumbs" / f"{file}-{sz}-{style}-{maxw}.jpg"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(src)
        im.thumbnail((maxw, maxw * 2))
        im.save(out, quality=90)
    return out


def frame(x, y, w, h, src, color="#1E1B18", mat=0.08):
    m = w * mat
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{color};padding:{w*.035}px;'
            f'box-shadow:0 30px 60px rgba(0,0,0,.28),inset 0 0 0 2px rgba(255,255,255,.08)">'
            f'<div style="width:100%;height:100%;background:#FBFAF7;padding:{m}px;box-shadow:inset 0 2px 6px rgba(0,0,0,.25)">'
            f'<img src="{I.img(src)}" style="width:100%;height:100%;object-fit:cover;display:block"></div></div>')


def room(theme, inner, wall="#E9E3D8"):
    return doc(theme, f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,{wall} 0 78%,#C7B9A6 78% 100%)"></div>'
                      f'<div style="position:absolute;left:0;right:0;top:78%;height:8px;background:rgba(0,0,0,.08)"></div>{inner}')


def console(x, y, w, plant_at=None):
    px = x + w - 190 if plant_at is None else plant_at
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:34px;background:#6E4C33;border-radius:4px;'
            f'box-shadow:0 14px 26px rgba(0,0,0,.25)"></div>'
            f'<div style="position:absolute;left:{x + 30}px;top:{y + 34}px;width:22px;height:200px;background:#5E3F2A"></div>'
            f'<div style="position:absolute;left:{x + w - 52}px;top:{y + 34}px;width:22px;height:200px;background:#5E3F2A"></div>'
            f'<div style="position:absolute;left:{px}px;top:{y - 150}px;width:90px;height:150px;border-radius:40px 40px 14px 14px;'
            f'background:linear-gradient(90deg,#D9D2C5,#F4F0E8 40%,#CFC6B6)"></div>'
            + "".join(f'<div style="position:absolute;left:{px + 40 + dx}px;top:{y - 260 + dy}px;width:16px;height:120px;'
                      f'background:#6F8467;border-radius:50%;transform:rotate({r}deg)"></div>' for dx, dy, r in [(-30, 10, -25), (0, -10, 0), (30, 12, 25), (-14, 20, -12), (16, 22, 12)]))


def spec_print(x, P, name, words_he, ref):
    t = "print"
    T = I.THEMES[t]
    f = P["file"]
    a = print_jpg(f, "8x10", "cream")
    b = print_jpg(f, "8x10", "modern")
    c = print_jpg(f, "8x10", "sage")
    hero = room(t, frame(120, 120, 500, 625, a) + console(60, 820, 680, plant_at=650) +
                title_block(t, "Hebrew printable wall art", name, P["hero_sub"], ["3 designs", "5 sizes", "Verified Hebrew", "Instant download"],
                            left=790, width=640))
    three = doc(t, f'<div class=cap><h2>3 designs included</h2><p>Cream & Gold (with English) · Modern Black & White · Sage Botanical</p></div>'
                   + frame(80, 260, 400, 500, a) + frame(550, 260, 400, 500, b, color="#FFFFFF") + frame(1020, 260, 400, 500, c, color="#C8A96E")
                   + "".join(f'<div style="position:absolute;left:{x0}px;width:400px;top:800px;text-align:center;font-size:28px;font-weight:800">{lbl}</div>'
                             for x0, lbl in [(80, "Cream & Gold"), (550, "Modern"), (1020, "Sage Botanical")]))
    # close-up of the text (crop of the 300 dpi page)
    big = PR / "jpg" / f / f"{f}-8x10-2-modern.jpg"
    im = Image.open(big)
    W_, H_ = im.size
    import numpy as np
    g = np.asarray(im.convert("L"))[: int(H_ * .86)]
    ys, xs = np.nonzero(g < 128)
    pad = int(W_ * .03)
    crop = im.crop((max(0, xs.min() - pad), max(0, ys.min() - pad), min(W_, xs.max() + pad), min(H_, ys.max() + pad)))
    cp = PR / "thumbs" / f"{f}-closeup.jpg"
    crop.save(cp, quality=92)
    close = doc(t, f'<div class=cap><h2>Every letter and vowel checked</h2><p>{e(P["close_sub"])}</p></div>'
                   f'<div class=page style="position:absolute;left:70px;right:70px;top:230px;bottom:70px;background:#fff">'
                   f'<img src="{I.img(cp)}" style="object-fit:contain;background:#fff"></div>')
    room2 = room(t, frame(560, 110, 380, 532, print_jpg(f, "11x14", "sage"), color="#EDE6D8", mat=0.06)
                 + frame(990, 190, 300, 420, print_jpg(f, "5x7", "modern"), color="#2B2724")
                 + frame(210, 190, 300, 420, print_jpg(f, "A4", "cream"), color="#B8975A")
                 + console(380, 820, 760), wall="#DCE3DA")
    sizes = [("5x7 in", 5, 7), ("8x10 in", 8, 10), ("11x14 in", 11, 14), ("A4", 8.27, 11.69), ("A3", 11.69, 16.54)]
    sc = 27
    sz_html = ""
    x0 = (1500 - sum(w for _, w, _ in sizes) * 27 - 4 * 30) / 2
    for lbl, w, h in sizes:
        sz_html += (f'<div style="position:absolute;left:{x0}px;top:{1020 - h * sc}px;width:{w * sc}px;height:{h * sc}px;background:#fff;'
                    f'border:3px solid {T["accent"]};display:flex;align-items:flex-end;justify-content:center;padding-bottom:14px;'
                    f'font-size:26px;font-weight:800">{lbl}</div>')
        x0 += w * sc + 30
    size_card = doc(t, f'<div class=cap><h2>5 sizes, to scale</h2><p>Each size in all 3 designs · PDF + 300 dpi JPG · fits standard frames</p></div>{sz_html}')
    txt = doc(t, f'<div class=cap><h2>The text</h2><p>{e(P["src_line"])}</p></div>'
                 f'<div style="position:absolute;left:70px;right:70px;top:230px;bottom:60px;background:#fff;border-radius:24px;padding:40px 60px;'
                 f'box-shadow:0 10px 30px rgba(0,0,0,.08);display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center">'
                 f'<div style="font-family:FRL;font-weight:700;direction:rtl;font-size:{P["txt_he_size"]}px;line-height:1.55;color:{T["ink"]}">{words_he}</div>'
                 f'<div style="margin-top:30px;font-size:27px;font-weight:700;line-height:1.5;opacity:.8">{"<br>".join(e(s) for s in P["english"])}</div>'
                 + (f'<div style="margin-top:20px;font-size:22px;font-weight:800;color:{T["accent"]}">{e(ref)}</div>' if ref not in P["english"] else "") + '</div>')
    steps = I.steps(t, "How it works", [("Download", "5 files from your Etsy Purchases page: 4 PDFs + a JPG zip."),
                                        ("Print", "At home, at a print shop or online. Choose “actual size”."),
                                        ("Frame", "Standard frame sizes. Card stock or matte photo paper.")],
                    footer="Digital download · no physical item is shipped · no frame included")
    return [hero, three, close, room2, size_card, txt, steps]


PRINT_INFO = {
    "24": dict(hero_sub="The Friday-night Shabbat song, all four verses with full niqqud.",
               close_sub="Full niqqud from the Koren Siddur text, shaped by a proper Hebrew font engine",
               src_line="Shalom Aleichem · four stanzas, Ashkenazi wording (Koren Siddur)", txt_he_size=29, ref="Shalom Aleichem"),
    "25": dict(hero_sub="The traditional five-line Jewish home blessing for your entryway.",
               close_sub="The common five-line plaque text, checked against several published versions",
               src_line="Birkat HaBayit · the common five-line version, as traditionally written (without vowels)", txt_he_size=50,
               ref="Birkat HaBayit · Blessing for the Home"),
    "26": dict(hero_sub="Proverbs 31 with full niqqud: a gift for a mother, bride or wife.",
               close_sub="Vowels from the Leningrad Codex text of Proverbs 31:10, 29",
               src_line="Proverbs 31:10, 29 · Hebrew from the Leningrad Codex, English from JPS 1917", txt_he_size=56,
               ref="Proverbs 31:10, 29"),
}


def spec_prints(key):
    import r10_printables as RP
    P = {"24": RP.SHALOM, "25": RP.BAYIT, "26": RP.ESHET}[key]
    info = PRINT_INFO[key]
    P = dict(P, **info)
    lines = [P["title_he"]] + [" ".join(y for y in ab if y) for ab in P["lines"]]
    if key == "24":
        lines = [f'{a}<br>{b}<div style="height:14px"></div>' for a, b in P["lines"]]
    words_he = "<br>".join(lines)
    name = {"24": "Shalom Aleichem Print", "25": "Birkat HaBayit Print", "26": "Eshet Chayil Print"}[key]
    return lambda x: spec_print(x, P, name, words_he, info["ref"])


SPECS = {"20": spec_hebrew, "21": spec_wedding, "22": spec_holidays, "23": spec_valentine,
         "24": spec_prints("24"), "25": spec_prints("25"), "26": spec_prints("26")}
