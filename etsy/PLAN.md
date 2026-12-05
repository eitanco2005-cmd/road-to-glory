# Etsy plan: TheDigitalArtIL (R9, Dec 2026)

The evidence and ranking are in `research/etsy-demand.md`. The 12 listings are in `etsy/listings/`; dropped ones are in
`etsy/archive/`. Everything is listed through the API once our Etsy app is approved. After that the owner emails Etsy to
switch off Developer Mode. Until then nothing is visible in search.

## 1. Launch order
Etsy gives new listings a short boost while it learns them, and seasonal listings need 2–6 weeks to index before the
peak. So list in two waves.

**Wave 1: as soon as the API works (target: by Dec 15).** Paste or upload in this order. The first ones get the shop's attention and its thumbnails.
1. `12-budget-spreadsheet-2027`: ₪12. January-reset demand, the biggest market.
2. `14-valentine-classroom-cards`: ₪9. Must be indexed before the Jan 10 – Feb 13 peak.
3. `06-wedding-budget-planner`: ₪15. Engagement season is peaking now.
4. `17-jewish-holiday-calendar-2027`: ₪9. Calendar buyers shop Dec–Jan. Fits the shop's art buyers.
5. `13-self-employed-tax-tracker`: ₪15. Tax season starts in January.
6. `15-bridal-shower-games`: ₪12. Engaged now means a shower in spring.
7. `07-wedding-seating-chart`: ₪15.
8. `05-jewish-wedding-planner`: ₪29.
9. `11-wedding-planning-bundle`: ₪45. Bundles convert better once singles exist to compare against.

**Wave 2: around Feb 1, 2027.** `16-passover-kids-activity-pack` (₪15) and `08-passover-seder-planner` (₪19). Passover 2027 starts the evening of Apr 21.
**Any time later:** `04-bar-bat-mitzvah-planner` (₪29). Low priority.
**Next build (R10 candidate):** Purim printables (Purim is Mar 23, 2027), to be listed by ~Feb 10. Revive the Hanukkah pack from `archive/` in Oct 2027 with 2027 dates.

Cost: 12 listings × $0.20 = $2.40 in listing fees, plus Etsy's transaction and payment fees on each sale.

## 2. Price strategy for a shop with 2 reviews
- **Price for the first reviews, not for margin.** Entry items cost ₪9–15 (~$3–5), at the low-middle of each niche's
  price band. The higher-priced items (₪29 planners, ₪45 bundle) are there as anchors and for buyers ready to spend more.
- **No fake discounts.** Don't inflate a price to show a "sale". Once a listing has **3+ reviews**, raise its price by
  ~25% (e.g. ₪12 → ₪15). After that, an occasional genuine Etsy sale of 20–25% is fine, ideally around Jan 1–15 and Feb 1–10.
- **Bundles at about 25% off the sum** (₪45 vs ₪59) so each bundle is a visible deal next to its singles.
- **Currency.** The shop is in ILS; Etsy shows each buyer their own currency. Prices assume 3.0 ILS = $1. If the
  shekel moves more than 10%, round the ILS prices again.
- **Etsy Ads: off** (the budget is ₪0). Optional test only: ₪5/day for 7 days on the single best-converting listing,
  and only after it has a sale.

## 3. How to read Etsy Stats after launch
Look in Shop Manager → Stats once a week, at the **last 7 days** and **last 30 days**, per listing:
- **Views**: how often people open the listing. Near zero means Etsy search isn't showing it. That's an SEO problem:
  fix the title and tags.
- **Visits / traffic sources**: "Etsy search" is what we want. "Direct" or "Other" means the owner or bots.
- **Search terms** (bottom of Stats): the exact words buyers used. Copy winning words into the titles and first tags of
  the other listings.
- **Favorites and "in carts"**: interest. Views with no favorites means the **thumbnail or price** is wrong.
- **Orders and conversion rate** (orders ÷ visits): 1–3% is normal for digital downloads. 0% after 50+ visits is a
  problem with the product or its photos.
- **Reviews**: answer every message within 24 hours. That counts toward Star Seller.

## 4. Two-week kill/keep rule (per listing)
The clock starts on the day the listing is **visible in search**, after Developer Mode is off. Judge seasonal listings
inside their season only: Valentine by Feb 1, Passover by Mar 25.

| After 14 days | Diagnosis | Action |
|---|---|---|
| < 10 views | Not found in search | Rewrite the title's first 40 characters and the first 5 tags to match `research/etsy-demand.md` terms or Stats search terms. Give it 14 more days. Still < 10 views → **deactivate** (kill) |
| ≥ 10 views, 0 favorites/carts | Thumbnail or price | Swap photo #1 for the clearest "what you get" image, or cut the price by ~20%. One change at a time, 14 more days |
| ≥ 40 visits, favorites but 0 orders | Conversion | Improve photos 2–4 (show real pages), add a FAQ line, check the price against page 1. 14 more days, then **kill** if still 0 |
| ≥ 1 order | Working | **Keep**. Don't change the title. Ask nothing (Etsy forbids review-begging); the thank-you note is enough |
| ≥ 3 orders in 30 days | Winner | Raise the price ~25%. Build 1–2 close variants (another theme or year, a bundle) and list them next |

Kill means **deactivate**, not delete, so the stats are kept. Record every change in a one-line log (`ops/STATUS.md`) so we know which change caused what.

## 5. After 6 weeks (mid-Jan to end of Jan): portfolio review
- Keep the top 3 by visits and orders, and cut what the rules above flagged.
- Put the next round's work into the niche that sold first: more variants and bundles there, rather than new niches.
- If **nothing** has over 10 views after 4 weeks in search, the problem is the shop rather than the products: Developer
  Mode is probably still on, or Etsy hasn't indexed the shop yet. Check with Etsy support before building anything new.

## 6. When the API is live (manager)
1. Record evidence first. For each target term in `research/etsy-demand.md`, call
   `GET /v3/application/listings/active?keywords=<term>&limit=100&sort_on=score`. Save the result `count` and the
   median/quartile prices into `research/etsy-demand.md`. This replaces the snippet estimates with measured numbers.
2. Create the listings as drafts:
   - `createDraftListing` with title, description, price, `who_made=i_did`, `when_made=2020_2026` (or newest),
     `is_supply=false`, `type=download`, and the taxonomy id found by searching the category name.
   - Upload images in order, then upload files.
   - Activate in the wave order above.

## 7. R10 category test (SVG cut files + Hebrew prints), added Dec 5
Goal: find out whether non-spreadsheet categories pull views for this shop. 7 listings (20–26), all built and checked in
code. Judge them with §4, plus one category-level rule after 21 days in search:

| Category | Listings | Signal that it works | If it works | If it doesn't |
|---|---|---|---|---|
| SVG cut files | 20, 21, 22, 23 | ≥ 2 of the 4 get ≥ 25 views, or any order | Build the next 3–4 bundles (Bar/Bat Mitzvah, Hanukkah 2027 in Oct, baby/Hebrew names) | Keep the best one, deactivate the rest |
| Hebrew wall prints | 24, 25, 26 | favorites ≥ 3 on any print, or any order | Add 3–4 texts (Modeh Ani, Tefilat HaDerech, Priestly Blessing, Hebrew name prints) | Keep Birkat HaBayit (gift demand), deactivate the rest |

Notes: SVG buyers sort by price and bundle size, so these are priced low (₪9–15 ≈ $3–5) with a small-business licence
(up to 250 items per design), which is the norm in this category. Prints are ₪15 ≈ $5, the bottom of the $5–10 band
for Judaica printables.
