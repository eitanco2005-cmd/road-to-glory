#!/usr/bin/env python3
"""R10 Hebrew lettering wall printables (listings 24-26):  python3 etsy/_build/r10_printables.py
Each product: 3 designs x 5 sizes. Files: 5x7.pdf, 8x10.pdf, 11x14.pdf, A4-A3.pdf, JPG-300dpi.zip.
Texts and their sources: etsy/listings/<slug>/SOURCES.md (written by this script). Niqqud is shaped by Chromium
(HarfBuzz) with Frank Ruhl Libre; every PDF is text-checked: the Hebrew words read back from the PDF must match the
source text letter for letter."""
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
FONTS = (HERE / "cut" / "fonts").as_uri()
LISTINGS = HERE.parent / "listings"
CACHE = HERE / "_cache" / "r10p"
FIXED_TIME = (2026, 12, 5, 12, 0, 0)

SIZES = [("5x7", 5, 7), ("8x10", 8, 10), ("11x14", 11, 14), ("A4", 8.2677, 11.6929), ("A3", 11.6929, 16.5354)]

# ----------------------------------------------------------------------------- texts (see SOURCES.md)
SHALOM = {
    "slug": "24-shalom-aleichem-print", "file": "Shalom-Aleichem-Print",
    "title_he": "שָׁלוֹם עֲלֵיכֶם", "title_en": "Shalom Aleichem",
    "lines": [  # Koren Shalem Siddur (Ashkenaz) via the Sefaria public export; meteg removed for display
        ("שָׁלוֹם עֲלֵיכֶם מַלְאֲכֵי הַשָּׁרֵת, מַלְאֲכֵי עֶלְיוֹן", "מִמֶּלֶךְ מַלְכֵי הַמְּלָכִים, הַקָּדוֹשׁ בָּרוּךְ הוּא"),
        ("בּוֹאֲכֶם לְשָׁלוֹם מַלְאֲכֵי הַשָּׁלוֹם, מַלְאֲכֵי עֶלְיוֹן", "מִמֶּלֶךְ מַלְכֵי הַמְּלָכִים, הַקָּדוֹשׁ בָּרוּךְ הוּא"),
        ("בָּרְכוּנִי לְשָׁלוֹם מַלְאֲכֵי הַשָּׁלוֹם, מַלְאֲכֵי עֶלְיוֹן", "מִמֶּלֶךְ מַלְכֵי הַמְּלָכִים, הַקָּדוֹשׁ בָּרוּךְ הוּא"),
        ("צֵאתְכֶם לְשָׁלוֹם מַלְאֲכֵי הַשָּׁלוֹם, מַלְאֲכֵי עֶלְיוֹן", "מִמֶּלֶךְ מַלְכֵי הַמְּלָכִים, הַקָּדוֹשׁ בָּרוּךְ הוּא"),
    ],
    "english": ["Peace be with you, ministering angels, angels of the Most High,",
                "from the King of kings, the Holy One, blessed be He."],
    "caption": "SHALOM ALEICHEM · PEACE BE WITH YOU",
}
BAYIT = {
    "slug": "25-birkat-habayit-print", "file": "Birkat-HaBayit-Home-Blessing-Print",
    "title_he": "ברכת הבית", "title_en": "Birkat HaBayit",
    "lines": [(x, None) for x in [  # the common five-line plaque text (unpointed, as it is traditionally written)
        "בזה השער לא יבוא צער", "בזאת הדירה לא תבוא צרה", "בזאת הדלת לא תבוא בהלה",
        "בזאת המחלקה לא תבוא מחלוקת", "בזה המקום תהיה ברכה ושלום"]],
    "english": ["Through this gate let no sorrow come. To this home let no trouble come.",
                "Through this door let no fear come. To this place let no strife come.",
                "In this place let there be blessing and peace."],
    "caption": "BIRKAT HABAYIT · BLESSING FOR THE HOME",
}
ESHET = {
    "slug": "26-eshet-chayil-print", "file": "Eshet-Chayil-Print",
    "title_he": "אֵשֶׁת־חַיִל מִי יִמְצָא", "title_en": "Eshet Chayil",
    "lines": [  # Westminster Leningrad Codex (Open Scriptures Hebrew Bible), cantillation and meteg removed
        ("וְרָחֹק מִפְּנִינִים מִכְרָהּ", None),
        ("רַבּוֹת בָּנוֹת עָשׂוּ חָיִל", "וְאַתְּ עָלִית עַל־כֻּלָּנָה"),
    ],
    "ref_he": "משלי לא, י · כט",
    "english": ["A woman of valour who can find? For her price is far above rubies.",
                "Many daughters have done valiantly, but thou excellest them all.", "Proverbs 31:10, 29"],
    "caption": "ESHET CHAYIL · A WOMAN OF VALOR",
}
PRODUCTS = [SHALOM, BAYIT, ESHET]

STYLES = {
    "cream": dict(name="Cream & Gold", bg="#F7F2E6", ink="#1F2A44", accent="#A8832F", english=True),
    "modern": dict(name="Modern Black & White", bg="#FFFFFF", ink="#111111", accent="#111111", english=False),
    "sage": dict(name="Sage Botanical", bg="#F2F4EC", ink="#2E3B2F", accent="#6F8467", english=False),
}

MARKS = re.compile("[֑-ׇ]")


def sprig(color, flip=False):
    """olive sprig: a gently curved stem with staggered, pointed leaves angled forward (SVG, 300x60 user units)."""
    import math
    leaves = []
    for i in range(7):
        x = 40 + i * 34
        y = 30 + 7 * ((x - 150) / 150) ** 2
        s = 1 if i % 2 else -1
        ang = -38 * s
        cx, cy = x + 9, y + s * 7
        leaves.append(f'<path d="M{cx - 15} {cy} Q{cx} {cy - 6.5} {cx + 15} {cy} Q{cx} {cy + 6.5} {cx - 15} {cy}Z" '
                      f'transform="rotate({ang} {cx - 12} {cy})"/>')
    tr = ' transform="scale(-1,1) translate(-300,0)"' if flip else ""
    return (f'<svg viewBox="0 0 300 60" class="sprig"><g fill="{color}"{tr}>'
            f'<path d="M25 33 Q150 44 290 30" stroke="{color}" stroke-width="2" fill="none"/>{"".join(leaves)}'
            f'<ellipse cx="292" cy="30" rx="5" ry="3.6"/></g></svg>')


def page_html(p, style, w, h):
    st = STYLES[style]
    u = min(w, h) / 8.0          # 1u = 1 in on 8x10; everything scales with the short side
    tall = h / w
    title_sz = 0.78 * u if p is not ESHET else 0.86 * u
    line_sz = (0.33 if p is SHALOM else 0.40 if p is BAYIT else 0.44) * u
    gap = (0.16 if p is SHALOM else 0.2) * u * (1 + (tall - 1.25) * 0.8)
    blocks = []
    for a, b in p["lines"]:
        inner = f"<div>{a}</div>" + (f"<div>{b}</div>" if b else "")
        blocks.append(f'<div class="st">{inner}</div>')
    eng = ""
    if st["english"]:
        eng = '<div class="en">' + "".join(f"<div>{x}</div>" for x in p["english"]) + "</div>"
    ref = f'<div class="ref">{p["ref_he"]}</div>' if p.get("ref_he") else ""
    border = ""
    if style == "cream":
        border = '<div class="b1"></div><div class="b2"></div>'
    deco_top = sprig(st["accent"]) if style == "sage" else ""
    deco_bot = sprig(st["accent"], flip=True) if style == "sage" else ""
    orn = ('<svg viewBox="0 0 200 20" class="orn"><g fill="%s"><rect x="0" y="9.3" width="86" height="1.4"/>'
           '<rect x="114" y="9.3" width="86" height="1.4"/><path d="M100 2 L108 10 L100 18 L92 10Z"/></g></svg>') % st["accent"]
    css = f"""
@font-face{{font-family:FRL;src:url({FONTS}/FrankRuhlLibre-Medium.ttf);font-weight:500}}
@font-face{{font-family:FRL;src:url({FONTS}/FrankRuhlLibre-Bold.ttf);font-weight:700}}
@font-face{{font-family:PSC;src:url({FONTS}/PlayfairDisplaySC-Regular.ttf)}}
@font-face{{font-family:DL;src:url({FONTS}/DavidLibre-Medium.ttf)}}
@page{{size:{w}in {h}in;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{w}in;height:{h}in}}
body{{background:{st['bg']};color:{st['ink']};position:relative;overflow:hidden;-webkit-print-color-adjust:exact}}
.wrap{{position:absolute;inset:{0.9 * u}in {0.85 * u}in;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.he{{font-family:FRL;direction:rtl}}
.t{{font-size:{title_sz}in;font-weight:700;line-height:1.25;margin-bottom:{0.12 * u}in}}
.st{{font-size:{line_sz}in;font-weight:500;line-height:1.5;margin:{gap / 2}in 0}}
.orn{{width:{2.3 * u}in;margin:{0.18 * u}in 0}}
.sprig{{width:{2.6 * u}in;margin:{0.1 * u}in 0}}
.en{{font-family:DL;font-size:{0.165 * u}in;line-height:1.55;margin-top:{0.22 * u}in;opacity:.9}}
.ref{{font-family:FRL;direction:rtl;font-size:{0.2 * u}in;margin-top:{0.14 * u}in;letter-spacing:.02em}}
.cap{{position:absolute;left:0;right:0;bottom:{0.5 * u}in;text-align:center;font-family:PSC;font-size:{0.13 * u}in;letter-spacing:.22em;color:{st['accent']}}}
.b1{{position:absolute;inset:{0.32 * u}in;border:{0.028 * u}in solid {st['accent']}}}
.b2{{position:absolute;inset:{0.42 * u}in;border:{0.008 * u}in solid {st['accent']}}}
"""
    body = (f'{border}<div class="wrap">{deco_top}<div class="he t">{p["title_he"]}</div>{orn}'
            f'<div class="he">{"".join(blocks)}</div>{ref}{eng}{deco_bot}</div>'
            f'<div class="cap">{p["caption"]}</div>')
    return f'<!doctype html><html lang="he"><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'


PRINT_JS = r"""
const { chromium } = require("playwright");
const fs = require("fs");
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
  const b = await chromium.launch();
  const pg = await b.newPage();
  for (const [h, out, w, hh] of jobs) {
    await pg.goto("file://" + h, { waitUntil: "load" });
    await pg.evaluate(() => document.fonts.ready);
    await pg.pdf({ path: out, width: w + "in", height: hh + "in", printBackground: true, preferCSSPageSize: true });
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def strip(s):
    return MARKS.sub("", unicodedata.normalize("NFC", s).replace("\u05BE", " "))


def letters(s):
    return re.sub(r"[^\u05D0-\u05EA]", "", strip(s))


def expected_lines(p):
    return [x for x in [p["title_he"], p.get("ref_he", "")] + [y for ab in p["lines"] for y in ab if y] if x]


def expected_words(p):
    return [w for w in re.split(r"[\s,·]+", strip(" ".join(expected_lines(p)))) if w]


def check_pdf_text(pdf, p):
    """Read each page back with pdftotext: every source line (letters only, niqqud stripped, spaces ignored because
    pdftotext splits marked clusters) must appear in order on every page, in logical or visual order."""
    from pypdf import PdfReader
    missing = []
    for i in range(len(PdfReader(str(pdf)).pages)):
        out = subprocess.run(["pdftotext", "-f", str(i + 1), "-l", str(i + 1), str(pdf), "-"], capture_output=True, text=True).stdout
        page = "".join(letters(ln) for ln in out.splitlines())
        for ln in expected_lines(p):
            # the short reference line mixes RTL words with punctuation; bidi runs may come back in any order
            parts = ln.split() if ln == p.get("ref_he") else [ln]
            for part in parts:
                want = letters(part)
                if want and want not in page and want[::-1] not in page:
                    missing.append(f"p{i + 1}: {part}")
    return missing


def build():
    tmp = CACHE / "html"
    shutil.rmtree(CACHE, ignore_errors=True)
    tmp.mkdir(parents=True)
    jobs = []
    plan = []
    for p in PRODUCTS:
        for sz, w, h in SIZES:
            for style in STYLES:
                hp = tmp / f"{p['file']}-{sz}-{style}.html"
                hp.write_text(page_html(p, style, w, h), encoding="utf-8")
                pdf = tmp / f"{p['file']}-{sz}-{style}.pdf"
                jobs.append([str(hp), str(pdf), w, h])
                plan.append((p, sz, style, pdf))
    js = CACHE / "print.js"
    js.write_text(PRINT_JS)
    (CACHE / "jobs.json").write_text(json.dumps(jobs))
    subprocess.run(["node", str(js), str(CACHE / "jobs.json")], check=True, cwd=str(HERE))
    from pypdf import PdfReader, PdfWriter
    problems = []
    for p in PRODUCTS:
        files = LISTINGS / p["slug"] / "files"
        shutil.rmtree(files, ignore_errors=True)
        files.mkdir(parents=True)
        groups = [("5x7", ["5x7"]), ("8x10", ["8x10"]), ("11x14", ["11x14"]), ("A4-A3", ["A4", "A3"])]
        for gname, szs in groups:
            wr = PdfWriter()
            for sz in szs:
                for style in STYLES:
                    pdf = tmp / f"{p['file']}-{sz}-{style}.pdf"
                    r = PdfReader(str(pdf))
                    if len(r.pages) != 1:
                        problems.append(f"{pdf.name}: {len(r.pages)} pages (layout overflow)")
                    wr.add_page(r.pages[0])
            wr.add_metadata({"/Title": f"{p['title_en']} print {gname}", "/Author": "", "/Creator": "", "/Producer": ""})
            out = files / f"{p['file']}-{gname}.pdf"
            with open(out, "wb") as fh:
                wr.write(fh)
            miss = check_pdf_text(out, p)
            if miss:
                problems.append(f"{out.name}: Hebrew words not found in PDF text: {miss}")
            print(f"  {out.name}: {len(szs) * len(STYLES)} pages, Hebrew text check {'OK' if not miss else 'FAIL'}")
        # JPGs at 300 dpi
        jdir = CACHE / "jpg" / p["file"]
        jdir.mkdir(parents=True, exist_ok=True)
        for sz, w, h in SIZES:
            for i, style in enumerate(STYLES, 1):
                pdf = tmp / f"{p['file']}-{sz}-{style}.pdf"
                stem = jdir / f"{p['file']}-{sz}-{i}-{style}"
                subprocess.run(["pdftoppm", "-r", "300", "-jpeg", "-jpegopt", "quality=92", "-singlefile", str(pdf), str(stem)], check=True)
        with zipfile.ZipFile(files / f"{p['file']}-JPG-300dpi.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(jdir.glob("*.jpg")):
                zi = zipfile.ZipInfo(f.name, FIXED_TIME)
                zi.compress_type = zipfile.ZIP_STORED
                z.writestr(zi, f.read_bytes())
        for f in files.iterdir():
            mb = f.stat().st_size / 1e6
            if mb > 20:
                problems.append(f"{f.name}: {mb:.1f} MB > 20 MB")
        write_sources(p)
    if problems:
        raise SystemExit("PROBLEMS:\n" + "\n".join(problems))


def write_sources(p):
    src = {
        "24": """## Text
Shalom Aleichem (Friday-night hymn, 17th-century kabbalistic origin; public domain). Four stanzas, Ashkenazi wording
("בָּרְכוּנִי לְשָׁלוֹם"; Sefard siddurim have "בָּרְכוּנוּ").

## Source
- Hebrew with niqqud: *The Koren Shalem Siddur; Ashkenaz*, Hebrew Edition, Koren Publishers Jerusalem 2017, as published
  in the Sefaria public data export (Liturgy/Siddur, lines "שלום עליכם"). Cross-checked word for word against the
  *Siddur Sefard, Torat Emet* text in the same export (identical except the Sefard "בָּרְכוּנוּ" and a missing dagesh
  in "מִמֶלֶךְ" there; we follow Koren "מִמֶּלֶךְ").
- Only change for display: the meteg (U+05BD) Koren prints in "מִמֶּֽלֶךְ" and "בָּרְכֽוּנִי" is removed (it is a
  reading aid, not part of the vowel pointing). Commas follow Koren.
- English line on the Cream design is our own translation.
""",
        "25": """## Text
Birkat HaBayit (blessing for the home), the common five-line plaque version, unpointed as traditionally written:

בזה השער לא יבוא צער
בזאת הדירה לא תבוא צרה
בזאת הדלת לא תבוא בהלה
בזאת המחלקה לא תבוא מחלוקת
בזה המקום תהיה ברכה ושלום

## Source
- Wording checked against the Sefaria source sheet "Birkat Habayit - Home Blessings" (sheet 459815), the English
  Wikipedia article "Birkat HaBayit", and Israel Post's 2021 "Birkat HaBayit" souvenir-sheet leaflet (which also shows
  the last line). Some plaques print the last line as "תהי"; we use the more common "תהיה".
- Origin: traditional folk text (attributed in some sources to a 1925 amulet); no single canonical author, there are
  several versions. Public domain.
- English translation on the Cream design is our own.
""",
        "26": """## Text
Proverbs 31:10 and 31:29 (Eshet Chayil, "A Woman of Valor").

## Source
- Hebrew: Westminster Leningrad Codex 4.18 as published by the Open Scriptures Hebrew Bible project (wlc/Prov.xml,
  verses Prov.31.10 and Prov.31.29). Cantillation marks (U+0591–U+05AF) and meteg (U+05BD) removed for display; vowel
  points, dagesh, shin/sin dots and maqaf (־) kept exactly as in the codex (note the pausal "חָיִל" in v. 29).
- English: JPS Tanakh 1917 (public domain): "A woman of valour who can find? For her price is far above rubies." /
  "Many daughters have done valiantly, But thou excellest them all."
- Verse 30 is intentionally not included because it contains the Divine Name (prints may be discarded).
- Reference line in Hebrew: משלי לא, י · כט (Proverbs 31, 10 · 29).
""",
    }[p["slug"][:2]]
    words = " ".join(expected_words(p))
    (LISTINGS / p["slug"] / "SOURCES.md").write_text(
        f"# {p['title_en']}: text sources and checks\n\n{src}\n## Automated check\n"
        "Every PDF is read back with pdftotext; each Hebrew word below (letters only, niqqud stripped) must appear:\n\n"
        f"{words}\n\n## Fonts\nFrank Ruhl Libre (Hebrew + niqqud), David Libre (English), Playfair Display SC (caption): "
        "all SIL Open Font License 1.1, embedded as subsets. Licence texts: etsy/_build/cut/fonts/OFL-*.txt\n",
        encoding="utf-8")


if __name__ == "__main__":
    build()
    _ = (sys, tempfile)
