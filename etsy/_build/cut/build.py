#!/usr/bin/env python3
"""Build the R10 SVG bundles:  python3 etsy/_build/cut/build.py [20 21 22 23] [--preview]
For every design: weld + trace + fit -> quality checks -> SVG, DXF, EPS, PDF, PNG(300 dpi, transparent).
Then per bundle: 4 zips + a Start-Here PDF (catalog, how to upload, license, font credits) in etsy/listings/<slug>/files/.
A design that fails a check stops the build."""
import io
import json
import pathlib
import sys
import zipfile

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import designs  # noqa: E402
import geom  # noqa: E402
from layout import PPI  # noqa: E402

LISTINGS = HERE.parents[1] / "listings"
CACHE = HERE.parent / "_cache" / "cut"
SLUGS = {"20": "20-hebrew-lettering-svg", "21": "21-wedding-signs-svg", "22": "22-jewish-holidays-svg",
         "23": "23-valentine-kids-svg"}
TITLES = {"20": "Hebrew Lettering SVG Bundle", "21": "Wedding Signs SVG Bundle", "22": "Jewish Holidays SVG Bundle",
          "23": "Kids Valentine SVG Bundle"}
FIXED_TIME = (2026, 12, 5, 12, 0, 0)

LICENSE_TXT = """LICENSE (short version)
=======================
You MAY: use these designs for personal projects, gifts and your own events, and make and sell up to 250 finished
PHYSICAL items per design (shirts, mugs, signs, decals, cards, cake toppers...) as a small business.
You may NOT: resell, share, give away or upload the files themselves (SVG, DXF, PNG, EPS, PDF) or edited versions of
them, use them in print-on-demand shops, or sell digital products made from them.
Fonts: the lettering was made with fonts under the SIL Open Font License 1.1, which allows this use. The files
contain outlines only, no font software.
Thank you for supporting a small shop!
"""


def check_ok(r, d):
    errs = []
    if r["tiny"]:
        errs.append(f"tiny pieces/holes {r['tiny'][:4]}")
    if r["too_thin"]:
        errs.append(f"{r['too_thin']} pieces thinner than 0.5 mm at {d['min_w']} in")
    if r["crossing_px"]:
        errs.append(f"contours cross each other ({r['crossing_px']} px)")
    if r["dev_mm"] > 0.03:   # mean distance between the fitted curves and the welded source outline
        errs.append(f"fitted outline deviates {r['dev_mm']} mm")
    return errs


def build(key, preview=False):
    name, fn = designs.BUNDLES[key]
    ds = fn()
    out = CACHE / key
    import shutil
    shutil.rmtree(out, ignore_errors=True)
    for sub in ["svg", "dxf", "png", "eps", "pdf", "thumb"]:
        (out / sub).mkdir(parents=True, exist_ok=True)
    report = []
    bad = []
    for d in ds:
        polys = [p * PPI for p in d["item"].polys]
        s = geom.Shape(polys, ppi=PPI, name=d["stem"])
        r = s.checks(min_piece_mm=1.5, min_stroke_mm=0.5, use_width_in=d["min_w"])
        errs = check_ok(r, d)
        r.update(stem=d["stem"], label=d["label"], min_w=d["min_w"], errors=errs)
        report.append(r)
        print(f"  {d['stem']:<40} {r['size_in'][0] * s.W / s.W:>5} pieces {r['pieces']:>3} holes {r['holes']:>3} "
              f"nodes {r['nodes']:>5} dev {r['dev_mm']}mm {'FAIL ' + '; '.join(errs) if errs else 'ok'}")
        if errs:
            bad.append(d["stem"])
        title = d["label"]
        (out / "svg" / f"{d['stem']}.svg").write_text(geom.svg(s, title.replace("&", "and")), encoding="utf-8")
        # thumbnail for mockups / catalog (from the fitted outline)
        geom.png(s, out / "thumb" / f"{d['stem']}.png", dpi=60)
        if not preview:
            (out / "dxf" / f"{d['stem']}.dxf").write_text(geom.dxf(s), encoding="ascii")
            (out / "eps" / f"{d['stem']}.eps").write_text(geom.eps(s, d["stem"]), encoding="ascii")
            geom.pdf(s, out / "pdf" / f"{d['stem']}.pdf", d["stem"])
            geom.png(s, out / "png" / f"{d['stem']}.png", dpi=300)
    (out / "report.json").write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    if bad:
        raise SystemExit(f"{key}: {len(bad)} designs failed checks: {bad}")
    if preview:
        return report
    files = LISTINGS / SLUGS[key] / "files"
    files.mkdir(parents=True, exist_ok=True)
    for f in files.iterdir():
        f.unlink()
    lic = LICENSE_TXT
    fonts_txt = font_credits(key)
    for fmt, label in [("svg", "SVG"), ("dxf", "DXF"), ("png", "PNG-300dpi")]:
        zip_dir(files / f"{name}-{label}.zip", [(out / fmt, fmt)], lic, fonts_txt)
    zip_dir(files / f"{name}-EPS-PDF.zip", [(out / "eps", "eps"), (out / "pdf", "pdf")], lic, fonts_txt)
    guide_pdf(key, ds, report, files / f"{name}-START-HERE.pdf")
    fonts_md(key)
    return report


FONT_FILES = {"Suez One": "suezone", "Playfair Display SC": "playfairdisplaysc", "Great Vibes": "greatvibes",
              "Pacifico": "pacifico", "Fredoka": "fredoka"}


def fonts_md(key):
    """FONTS.md in the listing folder: which fonts, their copyright line and licence (all SIL OFL 1.1)."""
    names = font_credits(key).split(": ", 1)[1].split(";")[0].rstrip(".\n").split(", ")
    rows = []
    for n in names:
        lic = HERE / "fonts" / f"OFL-{FONT_FILES[n]}.txt"
        first = lic.read_text(encoding="utf-8").splitlines()[0].strip()
        rows.append(f"| {n} | {first} | SIL Open Font License 1.1 | `etsy/_build/cut/fonts/{lic.name}` |")
    txt = ("# Fonts used in this bundle\n\nThe lettering was set in these fonts and converted to outlines (cut paths). "
           "The SIL Open Font License 1.1 allows using the fonts for commercial artwork, including selling designs and "
           "products made with them; the only restriction is on selling the font software itself, which these files do "
           "not contain (outlines only).\n\n| Font | Copyright | Licence | Licence text |\n|---|---|---|---|\n" + "\n".join(rows) +
           "\n\nSource: Google Fonts repository (github.com/google/fonts, ofl/ folder); Fredoka from the shop's existing font set.\n")
    (LISTINGS / SLUGS[key] / "FONTS.md").write_text(txt, encoding="utf-8")


def font_credits(key):
    fonts = {"20": ["Suez One", "Playfair Display SC"], "21": ["Great Vibes", "Playfair Display SC"],
             "22": ["Pacifico", "Suez One", "Playfair Display SC"], "23": ["Fredoka", "Pacifico"]}[key]
    return ("Fonts used for the lettering (all SIL Open Font License 1.1, commercial use allowed; outlines only, no font "
            "files included): " + ", ".join(fonts) + ".\n")


def zip_dir(path, dirs, lic, fonts_txt):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for d, sub in dirs:
            for f in sorted(d.iterdir()):
                zi = zipfile.ZipInfo(f"{sub.upper()}/{f.name}" if len(dirs) > 1 else f.name, FIXED_TIME)
                zi.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(zi, f.read_bytes())
        for nm, txt in [("LICENSE.txt", lic), ("FONTS.txt", fonts_txt)]:
            zi = zipfile.ZipInfo(nm, FIXED_TIME)
            zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, txt)


# ---------------------------------------------------------------- Start-Here PDF (reportlab)
def guide_pdf(key, ds, report, path):
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.utils import ImageReader
    from reportlab.pdfgen import canvas
    W, H = letter
    c = canvas.Canvas(str(path), pagesize=letter)
    c.setTitle(TITLES[key])
    c.setAuthor("")
    c.setCreator("")
    c.setProducer("")
    ink, accent = (0.12, 0.16, 0.29), (0.23, 0.31, 0.55)

    def head(t, sub=None):
        c.setFillColorRGB(*accent)
        c.rect(0, H - 10, W, 10, stroke=0, fill=1)
        c.setFillColorRGB(*ink)
        c.setFont("Helvetica-Bold", 22)
        c.drawString(54, H - 64, t)
        if sub:
            c.setFont("Helvetica", 11)
            c.drawString(54, H - 84, sub)

    def para(lines, y, size=11, lead=15, x=54):
        c.setFont("Helvetica", size)
        c.setFillColorRGB(*ink)
        for ln in lines:
            if ln.startswith("# "):
                c.setFont("Helvetica-Bold", size + 2)
                y -= 6
                c.drawString(x, y, ln[2:])
                c.setFont("Helvetica", size)
            else:
                c.drawString(x, y, ln)
            y -= lead
        return y

    n = len(ds)
    head(TITLES[key] + " — START HERE", f"{n} designs · SVG · DXF · PNG 300 dpi · EPS · PDF · single-layer, ready to cut")
    y = para([
        "# What is in your download",
        f"{TITLES[key].replace(' ', '-')}-SVG.zip  ->  Cricut Design Space, Silhouette Studio (Designer Ed.), Brother ScanNCut, Inkscape",
        "...-DXF.zip  ->  Silhouette Studio Basic Edition (free version), laser and CNC software",
        "...-PNG-300dpi.zip  ->  transparent background: printable vinyl, sublimation, print then cut, stickers",
        "...-EPS-PDF.zip  ->  Adobe Illustrator, Affinity, CorelDRAW, laser software",
        "",
        "# Unzip first",
        "Windows: right-click the zip > Extract All.  Mac: double-click the zip.  iPhone/iPad: Files app, tap the zip.",
        "Upload the single files (not the zip) to your machine software.",
        "",
        "# Cricut Design Space",
        "1. New Project > Upload > Upload Image > Browse > pick an .svg file > Upload.",
        "2. Select the image and click Add to Canvas. It arrives as ONE layer, already welded: nothing to fix.",
        "3. Set the size you want (keep the lock closed), then Make It. Mirror for iron-on (HTV).",
        "",
        "# Silhouette Studio",
        "Designer Edition: File > Open > .svg.  Basic Edition: File > Open > .dxf (DXF imports as cut lines).",
        "Select all > Send > choose your material. Mirror for heat-transfer vinyl.",
        "",
        "# Built to cut cleanly",
        "Every design is one welded outline: no overlapping letters, no hidden shapes, no unconverted text.",
        "Holes (the inside of an O, the counters of Hebrew letters) are true holes. We checked every design",
        "for loose tiny pieces and hairlines at its smallest recommended width (listed on the next pages).",
        "",
        "# Tips",
        "Vinyl: weed with a hook, start at a corner. Small text: use the recommended minimum width or larger.",
        "Hebrew designs read right to left and are already in the correct order: just upload and cut.",
    ], H - 120, size=10.5, lead=14.5)
    c.showPage()
    # catalog pages: 4 x 5 grid
    thumbs = sorted((CACHE / key / "thumb").glob("*.png"))
    by = {r["stem"]: r for r in report}
    per = 20
    for pg in range(0, len(ds), per):
        head(f"Design catalog ({pg + 1}–{min(len(ds), pg + per)} of {len(ds)})", "File name · smallest recommended width")
        for k, d in enumerate(ds[pg:pg + per]):
            col, row = k % 4, k // 4
            x0, y0 = 54 + col * 128, H - 130 - row * 128
            im = Image.open(CACHE / key / "thumb" / f"{d['stem']}.png")
            bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
            bg.alpha_composite(im)
            iw, ih = im.size
            sc = min(110 / iw, 78 / ih)
            c.drawImage(ImageReader(bg.convert("RGB")), x0 + (116 - iw * sc) / 2, y0 - 82 + (80 - ih * sc) / 2, iw * sc, ih * sc)
            c.setFont("Helvetica", 6.6)
            c.setFillColorRGB(*ink)
            c.drawString(x0, y0 - 94, d["stem"][:30])
            c.setFont("Helvetica", 6.6)
            c.drawString(x0, y0 - 103, f"min. width {by[d['stem']]['min_w']} in ({by[d['stem']]['min_w'] * 2.54:.0f} cm)")
        c.showPage()
    head("License & credits")
    para(LICENSE_TXT.splitlines()[2:] + ["", font_credits(key).strip()[:110], font_credits(key).strip()[110:],
                                          "", "Questions? Send us a message on Etsy. We answer within a day."], H - 110, size=10.5)
    c.showPage()
    c.save()
    _ = (thumbs, io, np)


if __name__ == "__main__":
    keys = [a for a in sys.argv[1:] if not a.startswith("--")] or list(designs.BUNDLES)
    for k in keys:
        print(f"[{k}] {designs.BUNDLES[k][0]}")
        build(k, preview="--preview" in sys.argv)
