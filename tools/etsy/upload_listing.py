"""Upload one etsy/listings/<dir> as an Etsy digital listing via the relay. Usage: python3 upload_listing.py <dir> [--activate]
Writes the created listing_id into etsy/listings/<dir>/etsy_id.txt so re-runs skip it."""
import json, mimetypes, os, re, sys
import yaml
sys.path.insert(0, os.path.dirname(__file__))
from etsy_api import api

SHOP = 48775334
ROOT = os.path.join(os.path.dirname(__file__), "../../etsy/listings")


def section(md, name):
    m = re.search(r"^## " + re.escape(name) + r".*?\n```\n(.*?)\n```", md, re.S | re.M)
    return m.group(1).strip() if m else None


def taxonomy_id(md, nodes_cache={}):
    if "flat" not in nodes_cache:
        flat = []
        def walk(n, path):
            p = path + [n["name"]]; flat.append((n["id"], " > ".join(p))); [walk(c, p) for c in n.get("children", [])]
        for n in api("GET", "/application/seller-taxonomy/nodes")["results"]:
            walk(n, [])
        nodes_cache["flat"] = flat
    m = re.search(r"^## Category\n(.*?)\n\n", md, re.S | re.M)
    want = (m.group(1) if m else "")
    m2 = re.search(r"pick:\s*([^(.\n]+)", want)
    target = (m2.group(1) if m2 else want).strip().rstrip(".")
    leaf = target.split(">")[-1].strip().lower()
    cands = [i for i, p in nodes_cache["flat"] if p.lower().endswith(leaf)]
    full = [i for i, p in nodes_cache["flat"] if p.lower() == target.lower()]
    return (full or cands or [None])[0], target


def front(md):
    m = re.match(r"^---\n(.*?)\n---\n", md, re.S)
    return yaml.safe_load(m.group(1)) if m else {}


def tax_exact(path):
    taxonomy_id("")  # fills cache
    hits = [i for i, p in taxonomy_id.__defaults__[0]["flat"] if p == path]
    return hits[0] if hits else None


def main(d, activate):
    base = os.path.join(ROOT, d)
    md = open(os.path.join(base, "listing.md")).read()
    fm = front(md)
    idf = os.path.join(base, "etsy_id.txt")
    title = section(md, "Title"); price = float(section(md, "Price"))
    tags = [t.strip() for t in section(md, "Tags").splitlines() if t.strip()][:13]
    desc = section(md, "Description")
    if fm.get("taxonomy_hint"):
        tax, cat = tax_exact(fm["taxonomy_hint"]), fm["taxonomy_hint"]
    else:
        tax, cat = taxonomy_id(md)
    is_supply = "true" if fm.get("is_supply") else "false"
    if not tax: raise SystemExit(f"no taxonomy match for {cat!r}")
    if os.path.exists(idf):
        lid = int(open(idf).read().strip()); print("exists", lid)
    else:
        form = {"quantity": 999, "title": title, "description": desc, "price": f"{price:.2f}", "who_made": "i_did",
                "when_made": "made_to_order", "taxonomy_id": tax, "type": "download", "is_supply": is_supply, "tags": ",".join(tags)}
        r = api("POST", f"/application/shops/{SHOP}/listings", form=form)
        lid = r["listing_id"]; open(idf, "w").write(str(lid)); print("created draft", lid, "tax", tax, cat)
        for i, f in enumerate(sorted(os.listdir(os.path.join(base, "images"))), 1):
            data = open(os.path.join(base, "images", f), "rb").read()
            api("POST", f"/application/shops/{SHOP}/listings/{lid}/images", files={"image": (f, data, "image/jpeg")}, form={"rank": i})
            print(" image", i, f)
        for i, f in enumerate(sorted(os.listdir(os.path.join(base, "files"))), 1):
            data = open(os.path.join(base, "files", f), "rb").read()
            ct = mimetypes.guess_type(f)[0] or "application/octet-stream"
            api("POST", f"/application/shops/{SHOP}/listings/{lid}/files", files={"file": (f, data, ct)}, form={"name": f, "rank": i})
            print(" file", i, f)
    if activate:
        api("PATCH", f"/application/shops/{SHOP}/listings/{lid}", form={"state": "active"}); print("activated", lid)
    return lid


if __name__ == "__main__":
    main(sys.argv[1], "--activate" in sys.argv)
