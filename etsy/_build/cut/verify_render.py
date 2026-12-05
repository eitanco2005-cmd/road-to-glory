#!/usr/bin/env python3
"""Render-check every SVG inside the bundles' SVG zips in Chromium (as a browser/Cricut would load an <img>):
each must decode, have a non-zero intrinsic size, and draw ink covering 3-90% of its box.
python3 etsy/_build/cut/verify_render.py  -> writes etsy/_build/_cache/cut/render_check.json, exits 1 on failure."""
import json
import pathlib
import subprocess
import sys
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
LISTINGS = HERE.parents[1] / "listings"
OUT = HERE.parent / "_cache" / "cut" / "render_check"

JS = r"""
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
(async () => {
  const files = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
  const b = await chromium.launch();
  const pg = await b.newPage();
  await pg.setContent("<html><body></body></html>");
  const res = {};
  for (const f of files) {
    const svg = fs.readFileSync(f, "utf8");
    res[path.basename(f)] = await pg.evaluate(async (svg) => {
      const img = new Image();
      const url = "data:image/svg+xml;base64," + btoa(unescape(encodeURIComponent(svg)));
      try { img.src = url; await img.decode(); } catch (e) { return { ok: false, err: String(e) }; }
      const w = img.naturalWidth, h = img.naturalHeight;
      const s = Math.min(1, 600 / Math.max(w, h));
      const c = document.createElement("canvas"); c.width = Math.max(1, Math.round(w * s)); c.height = Math.max(1, Math.round(h * s));
      const ctx = c.getContext("2d"); ctx.drawImage(img, 0, 0, c.width, c.height);
      const d = ctx.getImageData(0, 0, c.width, c.height).data;
      let ink = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 127) ink++;
      return { ok: true, w, h, ink: ink / (c.width * c.height) };
    }, svg);
  }
  fs.writeFileSync(process.argv[3], JSON.stringify(res, null, 1));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    files = []
    for z in sorted(LISTINGS.glob("2*-*-svg/files/*-SVG.zip")):
        d = OUT / z.parent.parent.name
        d.mkdir(exist_ok=True)
        with zipfile.ZipFile(z) as zz:
            for n in zz.namelist():
                if n.endswith(".svg"):
                    (d / n).write_bytes(zz.read(n))
                    files.append(str(d / n))
    (OUT / "files.json").write_text(json.dumps(files))
    (OUT / "check.js").write_text(JS)
    subprocess.run(["node", str(OUT / "check.js"), str(OUT / "files.json"), str(OUT / "result.json")], check=True, cwd=str(HERE.parent))
    res = json.loads((OUT / "result.json").read_text())
    fails = {k: v for k, v in res.items() if not v.get("ok") or v["w"] <= 0 or not 0.03 <= v["ink"] <= 0.9}
    summary = dict(checked=len(res), failed=len(fails), failures=fails,
                   ink_range=[round(min(v["ink"] for v in res.values()), 3), round(max(v["ink"] for v in res.values()), 3)])
    (HERE.parent / "_cache" / "cut" / "render_check.json").write_text(json.dumps(summary, indent=1))
    print(f"render check: {len(res)} SVGs, {len(fails)} failed, ink coverage {summary['ink_range']}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
