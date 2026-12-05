#!/usr/bin/env python3
"""Validate the Etsy kit:  python3 etsy/validate.py [--no-recalc]
Checks per listing: title <=140, exactly 13 tags each <=20 chars (letters, numbers, spaces), price, description,
1-5 files each <=20MB, every file opens (xlsx: LibreOffice recalc -> 0 formula errors; pdf: renders; zip: contents ok),
no website/PayPal links inside files or images' source text, 7-10 images, each exactly 3000x2250 JPG, files/images listed
in listing.md exist.
R9: prices in ILS (5-200) with a USD-equivalent line, no stale 2026 in titles, AI disclosure present, PLAN.md +
research/etsy-demand.md exist. Archived listings (etsy/archive/) are not checked.
R10: taxonomy_hint must be an EXACT path of Etsy's seller taxonomy (snapshot: _build/etsy_taxonomy.json). Cut-file zips:
every SVG is paths only (no <text>, <image>, <style>, <use>, scripts or fonts), sized in inches, single layer; DXF/EPS
well-formed; PNG transparent at 300 dpi; JPG prints >= 1500 px. Cutting-machine listings need FONTS.md (font licences),
Digital Prints listings need SOURCES.md (text sources)."""
import pathlib
import re
import subprocess
import sys
import tempfile
import json
import xml.etree.ElementTree as ET
import zipfile

from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "_build"))
from clean import offending  # noqa: E402

ERR_RE = re.compile(r"#(REF!|VALUE!|DIV/0!|NAME\?|N/A|NUM!|NULL!)|Err:\d+")
TAG_RE = re.compile(r"^[A-Za-z0-9 ]+$")
problems = []
TAXONOMY = set(json.loads((HERE / "_build" / "etsy_taxonomy.json").read_text(encoding="utf-8"))["paths"])
SVG_OK_TAGS = {"svg", "title", "desc", "path", "g"}


def bad(msg):
    problems.append(msg)
    print("  ✗", msg)


def block(md, heading):
    m = re.search(rf"## {re.escape(heading)}[^\n]*\n```\n(.*?)\n```", md, re.S)
    return m.group(1) if m else None


def check_xlsx_text(path, z=None):
    z = z or zipfile.ZipFile(path)
    for n in z.namelist():
        if n.endswith((".xml", ".rels")):
            o = offending(z.read(n).decode("utf-8", "ignore"))
            if o:
                bad(f"{path.name}: link in {n}: {o[0]!r}")


def recalc(path, tmp):
    """LibreOffice converts to csv per sheet would be slow; convert to xlsx (recalculates) and scan cached values."""
    out = pathlib.Path(tmp)
    subprocess.run(["soffice", "--headless", "--calc", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", str(out),
                    str(path)], check=True, capture_output=True, timeout=300)
    import openpyxl
    wb = openpyxl.load_workbook(out / path.name, data_only=True)
    errs = 0
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and ERR_RE.search(c.value):
                    errs += 1
                    if errs <= 3:
                        bad(f"{path.name}: {ws.title}!{c.coordinate} = {c.value}")
    return errs


def check_pdf(path):
    r = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True)
    pages = re.search(r"Pages:\s+(\d+)", r.stdout)
    if r.returncode or not pages:
        bad(f"{path.name}: pdf does not open")
        return 0
    with tempfile.TemporaryDirectory() as t:
        n = int(pages.group(1))
        for p in sorted({1, n}):
            subprocess.run(["pdftoppm", "-r", "20", "-png", "-f", str(p), "-l", str(p), str(path), f"{t}/x"], check=True)
        if len(list(pathlib.Path(t).glob("*.png"))) < 1:
            bad(f"{path.name}: pdf does not render")
    txt = subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True).stdout
    o = offending(txt)
    if o:
        bad(f"{path.name}: link in pdf text {o[0]!r}")
    return int(pages.group(1))


def check_cut_file(name, data, tmp):
    """returns a short type label; reports problems with bad()."""
    ext = pathlib.Path(name).suffix.lower()
    if ext == ".svg":
        txt = data.decode("utf-8")
        try:
            root = ET.fromstring(txt)
        except ET.ParseError as ex:
            bad(f"{name}: SVG does not parse ({ex})")
            return "svg"
        tags = {el.tag.split("}")[-1] for el in root.iter()}
        if tags - SVG_OK_TAGS:
            bad(f"{name}: SVG has {sorted(tags - SVG_OK_TAGS)} (must be outlined paths only)")
        paths = [el for el in root.iter() if el.tag.endswith("path")]
        if len(paths) != 1 or not paths[0].get("d"):
            bad(f"{name}: expected exactly one (single-layer) path, found {len(paths)}")
        if not (root.get("width", "").endswith("in") and root.get("height", "").endswith("in") and root.get("viewBox")):
            bad(f"{name}: SVG lacks a physical size (width/height in inches + viewBox)")
        if paths and paths[0].get("fill-rule") != "evenodd":
            bad(f"{name}: path must use fill-rule evenodd")
        if offending(txt):
            bad(f"{name}: link inside SVG")
        return "svg"
    if ext == ".dxf":
        txt = data.decode("ascii", "replace")
        if not txt.startswith("0\nSECTION") or "POLYLINE" not in txt or not txt.rstrip().endswith("EOF"):
            bad(f"{name}: malformed DXF")
        return "dxf"
    if ext == ".eps":
        txt = data.decode("ascii", "replace")
        if not txt.startswith("%!PS-Adobe-3.0 EPSF-3.0") or "%%BoundingBox:" not in txt or "curveto" not in txt:
            bad(f"{name}: malformed EPS")
        if offending(txt):
            bad(f"{name}: link inside EPS")
        return "eps"
    if ext == ".png":
        import io
        with Image.open(io.BytesIO(data)) as im:
            dpi = im.info.get("dpi", (0, 0))[0]
            if im.mode != "RGBA" or abs(dpi - 300) > 1:
                bad(f"{name}: PNG must be RGBA at 300 dpi (got {im.mode}, {dpi})")
            elif im.getchannel("A").getextrema()[0] != 0:
                bad(f"{name}: PNG background is not transparent")
        return "png"
    if ext in (".jpg", ".jpeg"):
        import io
        with Image.open(io.BytesIO(data)) as im:
            if min(im.size) < 1500:
                bad(f"{name}: JPG too small for printing {im.size}")
        return "jpg"
    if ext == ".txt":
        if offending(data.decode("utf-8", "ignore")):
            bad(f"{name}: link inside text file")
        return "txt"
    return None


def main(do_recalc=True):
    listings = sorted(p for p in (HERE / "listings").iterdir() if p.is_dir())
    for d in listings:
        print(f"[{d.name}]")
        md_p = d / "listing.md"
        if not md_p.exists():
            bad(f"{d.name}: listing.md missing")
            continue
        md = md_p.read_text(encoding="utf-8")
        title = block(md, "Title")
        fm_m = re.match(r"---\n(.*?)\n---\n", md, re.S)
        if not fm_m:
            bad("YAML front matter missing")
        else:
            import yaml
            fm = yaml.safe_load(fm_m.group(1))
            for k in ["title", "tags", "price_ils", "quantity", "who_made", "when_made", "is_supply", "taxonomy_hint", "files", "images", "description"]:
                if k not in fm:
                    bad(f"front matter lacks {k}")
            if fm.get("title") != title or fm.get("tags") != (block(md, "Tags") or "").splitlines():
                bad("front matter title/tags differ from the listing text")
            if fm.get("price_ils") != float(block(md, "Price (ILS)") or 0) or fm.get("description") != block(md, "Description"):
                bad("front matter price/description differ from the listing text")
            if fm.get("taxonomy_hint") not in TAXONOMY:
                bad(f"taxonomy_hint is not an exact Etsy taxonomy path: {fm.get('taxonomy_hint')!r}")
            if "Cutting Machine Files" in str(fm.get("taxonomy_hint")) and not (d / "FONTS.md").exists():
                bad("cut-file listing needs FONTS.md (font licences)")
            if "Digital Prints" in str(fm.get("taxonomy_hint")) and not (d / "SOURCES.md").exists():
                bad("print listing needs SOURCES.md (text sources)")
            for rel in fm.get("files", []) + fm.get("images", []):
                if not (d / rel).exists():
                    bad(f"front matter path missing: {rel}")
        if not title or len(title) > 140:
            bad(f"title length {len(title or '')}")
        for ch in "%:&":
            if title and title.count(ch) > 1:
                bad(f"title: Etsy allows {ch!r} only once")
        tags = (block(md, "Tags") or "").splitlines()
        if len(tags) != 13:
            bad(f"{len(tags)} tags (need 13)")
        if len(set(t.lower() for t in tags)) != len(tags):
            bad("duplicate tags")
        for t in tags:
            if len(t) > 20 or not TAG_RE.match(t):
                bad(f"tag {t!r} ({len(t)} chars)")
        price = block(md, "Price (ILS)")
        try:
            assert 5 <= float(price) <= 200
        except Exception:
            bad(f"price (ILS) {price!r}")
        if not re.search(r"≈ \$\d+\.\d\d USD", md):
            bad("USD equivalent line missing under the ILS price")
        if title and re.search(r"\b2026\b", title):
            bad("stale year 2026 in title")
        if "WHO MADE IT" not in md or "AI tools" not in md:
            bad("AI-assisted disclosure (WHO MADE IT ... AI tools) missing")
        desc = block(md, "Description") or ""
        for need in ["WHAT YOU GET", "HOW IT WORKS", "INSTANT DOWNLOAD", "No physical item", "AI"]:
            if need.lower() not in desc.lower():
                bad(f"description lacks {need!r}")
        o = offending(md)
        if o:
            bad(f"listing.md has link: {o[0]!r}")
        files = sorted((d / "files").iterdir()) if (d / "files").exists() else []
        if not 1 <= len(files) <= 5:
            bad(f"{len(files)} files (Etsy: 1-5)")
        for f in files:
            if f.stat().st_size > 20 * 1024 * 1024:
                bad(f"{f.name} > 20MB")
            if f"files/{f.name}" not in md:
                bad(f"{f.name} not listed in listing.md")
        with tempfile.TemporaryDirectory() as tmp:
            for f in files:
                if f.suffix == ".xlsx":
                    check_xlsx_text(f)
                    e = recalc(f, tmp) if do_recalc else 0
                    print(f"  {f.name}: {'recalc ' + str(e) + ' errors' if do_recalc else 'text ok'}")
                elif f.suffix == ".pdf":
                    print(f"  {f.name}: {check_pdf(f)} pages")
                elif f.suffix == ".zip":
                    z = zipfile.ZipFile(f)
                    if z.testzip():
                        bad(f"{f.name}: corrupt zip")
                    kinds = {}
                    for n in z.namelist():
                        if n.endswith("/"):
                            continue
                        k = check_cut_file(n, z.read(n), tmp)
                        if k:
                            kinds[k] = kinds.get(k, 0) + 1
                        sub = pathlib.Path(tmp) / pathlib.Path(n).name
                        sub.write_bytes(z.read(n))
                        if sub.suffix == ".xlsx":
                            check_xlsx_text(sub)
                            e = recalc(sub, pathlib.Path(tmp) / "r") if do_recalc else 0
                            print(f"  {f.name}/{n}: recalc {e} errors")
                        elif sub.suffix == ".pdf":
                            check_pdf(sub)
                    if kinds:
                        print(f"  {f.name}: " + ", ".join(f"{v} {k}" for k, v in sorted(kinds.items())) + " checked")
                else:
                    bad(f"{f.name}: unexpected type")
        imgs = sorted((d / "images").glob("*.jpg"))
        if not 7 <= len(imgs) <= 10:
            bad(f"{len(imgs)} images (need 7-10)")
        for im in imgs:
            with Image.open(im) as I:
                if I.size != (3000, 2250) or I.format != "JPEG":
                    bad(f"{im.name}: {I.format} {I.size}")
            if im.stat().st_size > 20 * 1024 * 1024:
                bad(f"{im.name} too big")
            if f"images/{im.name}" not in md:
                bad(f"{im.name} not listed in listing.md")
        print(f"  title {len(title or '')}/140 · {len(tags)} tags · ILS {price} · {len(files)} files · {len(imgs)} images")
    for p in ["GUIDE-he.md", "CHECKLIST.md", "PLAN.md", "shop/shop.md", "shop/faq.md", "shop/reply-templates.md", "../research/etsy-demand.md"]:
        if not (HERE / p).exists():
            bad(f"missing {p}")
    print("\nRESULT:", "ALL PASSED" if not problems else f"{len(problems)} PROBLEMS")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main("--no-recalc" not in sys.argv))
