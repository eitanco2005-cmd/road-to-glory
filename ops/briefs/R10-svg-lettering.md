# Round 10: Test batch — SVG cut files + Hebrew lettering printables for Etsy (branch ws/svg)
Owner approved (Dec 5). Shop TichnunPlus (Etsy shop_id 48775334, ILS, en-US). 10 planner/printable listings already live
(etsy/listings/04..17). Goal: test non-spreadsheet categories that we can make WELL in code, then let Etsy view data decide.

Build 6–8 listings in etsy/listings/2N-slug/ (continue numbering from 20), SAME format as R9 (YAML front matter: title ≤140,
13 tags ≤20 chars, price_ils, quantity 999, who_made i_did, when_made made_to_order, is_supply false, type download,
taxonomy_hint = an EXACT Etsy seller-taxonomy path, files ≤5 × 20MB, images 7–10 at 3000x2250 JPG, description incl. AI-assisted
disclosure; human-readable doc below). Update etsy/validate.py if needed; ALL PASSED required.

A) SVG cut-file bundles (Cricut/Silhouette). Research first (web search) which phrases/themes sell; candidates:
   1. Hebrew "Shalom / Ahava / Mazel Tov / Chai" lettering SVG bundle (+ English transliteration variants)
   2. Wedding signs SVG bundle (Welcome to our wedding, Cards & Gifts, Unplugged ceremony, Find your seat, table numbers 1–30)
   3. Passover / Purim / Jewish holidays SVG bundle (seder plate labels, Happy Purim, Shabbat Shalom, Chag Sameach)
   4. Valentine's SVG bundle (kid-friendly phrases, hearts) — season now
   Deliver per bundle: SVG (clean single-layer cut paths: convert all text to outlined paths, no fills that break cutting,
   no tiny islands), plus DXF, PNG (300dpi, transparent), EPS or PDF; zipped per format if needed to stay ≤5 files.
   Fonts: only OFL/free-for-commercial fonts (document licence in the listing folder). Verify each SVG renders and has no
   unconverted <text>. Mockup images: render designs on realistic backgrounds (mug/shirt/sign drawn in code — tasteful, simple).
B) Hebrew lettering wall printables (2–3 listings): e.g. "Shalom Aleichem", "Birkat HaBayit" (Home Blessing; verify the exact
   traditional text), "Eshet Chayil" excerpt — elegant typographic designs in several sizes (8x10, 11x14, A4, A3, 5x7) as
   high-res PDF/JPG. Verify Hebrew spelling and niqqud carefully; cite text sources in the folder.
Prices: research typical (SVG bundles often $2–6). No links to any website inside files. Push ws/svg. No PR. Report ops/reports/R10.md,
then send_message the manager (@parent).
