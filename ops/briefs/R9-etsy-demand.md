# Round 9: Etsy demand research → rebuild the listing kit around proven demand (branch ws/etsy2)
Owner (Dec 4, day 30, ₪0): "rethink from the beginning, this content is maybe not it."
Manager diagnosis: the site got ~5 real visitors in 30 days → reach is the problem, product fit untested. Pivot: Etsy is the main
channel. Owner's existing shop TheDigitalArtIL: 5★ (2 reviews), 2 past sales, 9 active digital-art listings, currency ILS, currently
in Developer Mode (owner emailed Etsy). Our API app is pending approval; listing will be done via API.

1. Research Etsy demand with evidence (research/etsy-demand.md). Use web search + any public data (Etsy search results pages,
   eRank/Marmalead/EverBee public blog data, Alura reports, Reddit r/EtsySellers threads, YouTube transcripts summaries) to find
   DIGITAL DOWNLOAD niches where a small shop with few reviews can realistically sell in Dec–Feb:
   - demand signals (# results vs bestseller/"in N carts" signals, review counts of top listings as a sales proxy, seasonality:
     New Year 2027 planners/budgets, Valentine's, wedding season, tax season),
   - competition (# listings, price bands), saturation warnings (generic planners/Canva templates are oversaturated?),
   - what converts for new shops (low price entry items $2–6, bundles, niche specificity, mockup quality).
   - Also: what TheDigitalArtIL already sells (digital art) — check thedigitalartil.etsy.com if reachable; adjacent products to its
     existing buyers may convert best.
   Deliver a ranked shortlist of 10 products with: target search terms, evidence, competition, price, why we can win.
2. Compare with our existing kit (etsy/listings/*): keep / adapt / drop each listing, with reasons.
3. Build the new/adapted listings in etsy/listings/ (same format as R7: listing.md with title ≤140, 13 tags ≤20, description,
   price in ILS for this shop (state USD equivalent), files/ ≤5 × 20MB, images/ 7–10 at 3000x2250), and update etsy/validate.py
   checks; prices in ILS. No links to our website/PayPal inside files. AI-assisted disclosure line in each listing.
4. Write etsy/PLAN.md: launch order (what to list first), price strategy for a shop with 2 reviews, how to read Etsy stats after
   launch, and a 2-week kill/keep rule per listing.
Run etsy/validate.py (ALL PASSED). Push ws/etsy2. No PR. Report ops/reports/R9.md, then send_message the manager (@parent).
