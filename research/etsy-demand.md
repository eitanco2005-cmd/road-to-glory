# Etsy demand research: what a 2-review digital shop can sell, Dec 2026 – Feb 2027 (R9)

Written 2026-12-05 for shop **TheDigitalArtIL** (5★, 2 reviews, 2 past sales, currency ILS, in Developer Mode).

## How this was measured, and the limits

- **Live Etsy data was not reachable.** Our Etsy API app is still pending (every call returns 403 "API key not found or not
  active"). This container's network blocks `www.etsy.com` and `reddit.com`. eRank, EverBee and Marmalead don't publish
  numbers without a login. So the evidence below comes from **web-search extracts of Etsy's own search/market pages**
  (`etsy.com/market/...`, listing pages), plus third-party seller blogs. Each claim names its source type.
- **What the numbers mean.** The count in brackets on an Etsy result card, e.g. "(6.3k)", is the **shop's** total review count,
  not that listing's sales. It still shows that strong shops are making real sales in that niche. Review counts on a
  listing page are per listing. Typically about 1 buyer in 10–20 leaves a review, so 600 reviews means roughly 6k–12k sales.
  Treat this as an order-of-magnitude estimate.
- **Seller blogs** (SellerApp, Listify, CraftPilot, InsightAgent and similar) are SEO marketing. I used them only for broad
  patterns that several of them repeat, never for numbers.
- **Re-check once the API is live.** A planned check: call `findAllListingsActive?keywords=…` for every target term and record
  result counts and the prices of the top 48 listings. This replaces the estimates with measured competition (see PLAN.md §6).

## Market facts that shape the choice

1. **Broad terms are saturated.** Sources agree that "budget planner", generic planners, generic wall art and Canva
   templates are the most crowded categories. Specific variants win, for example "ADHD daily planner" instead of
   "planner". *(listifyai.net, trendlytic.io, draftmill.co, sidequeststack.com — consistent across sources)*
2. **Seasonality runs in our favor right now.** Planners and budgeting printables spike in a "January reset". About 37–43%
   of US engagements happen between November and February, with December alone around 19–21%. That matters because
   wedding planning starts right after the engagement. *(insightagent.app, accio.com; theknot.com, OSU Extension, CBS)*
3. **Prices are low and discounts are everywhere.** Most digital items show a "sale" price between $1 and $5. Top
   spreadsheets list at $5–15 before discount. Buyers expect a low entry price. *(Etsy market pages below)*
4. **Etsy AI rules (Oct 2026, reported by third-party blogs).** Etsy now bans AI-generated "functional instructions"
   (patterns, recipes) and prompt bundles. Other AI-assisted work is allowed **with disclosure** and must show a real
   preview. Our products are code-built spreadsheets and hand-coded SVG printables, and every listing carries an
   AI-assisted line, so they comply. *(inkfluenceai.com, ardentseller.app, mikellane.com — not yet confirmed in Etsy's handbook)*
5. **New-shop conversion.** The guides repeat four things: a low first price, bundles, niche-specific titles and 7–10
   strong photos. They estimate the first sale at 2–8 weeks, but that figure is weak evidence.
6. **Shop adjacency.** I could not see TheDigitalArtIL's 9 digital-art listings: Developer Mode hides the shop, and
   etsy.com is blocked here. A web search for the shop name returned nothing. Etsy's Judaica print and calendar pages do
   show demand: a Shalom print shop has about 3.2k reviews, and 5787 Hebrew calendars have up to ~700 reviews. So the
   Judaica items (calendar, Passover pack) are the closest fit to the shop's existing art buyers.
   **Owner to confirm what the 9 listings are.**

## Ranked shortlist: 10 products

Scale for Win odds: High = clear demand and a gap we can fill; Med = demand is clear but we must out-execute; Low = niche or late season.
"Built" = included in this round's kit.

| # | Product (listing) | Target search terms | Evidence of demand | Competition & price band | Our price | Why we can win | Window | Odds |
|---|---|---|---|---|---|---|---|---|
| 1 | **2027 Budget Spreadsheet** (`12`, built) | budget spreadsheet, 2027 budget, google sheets budget, monthly budget, paycheck budget, debt payoff tracker, sinking funds | Several top annual budget workbooks show **~11k–12k** reviews (shop-level). Listings already titled "2027" (e.g. No-Spend January Challenge 2027). January reset spike | Very crowded. Sale prices $1–4; top workbooks $10–25 before discount | ₪12 (~$4) | Puts "2027" in the title and covers budget, bills, debt and sinking funds in one file, with a filled-in example. Priced at the bottom of the "complete" band | Now → Feb | Med |
| 2 | **Wedding Budget Planner** (`06`, kept) | wedding budget, wedding budget spreadsheet, wedding planner google sheets | Budget-focused listings with 21 (5.0★) and 242 (4.9★) reviews; one all-in-one advertises 1,000+ 5★. Engagement season peaks now | Sale prices $0.50–5 for budget-only sheets | ₪15 (~$5) | Real formulas: payment due dates, vendor-quote comparison, dashboard. Many cheap competitors are static | Dec → Mar | Med-High |
| 3 | **Valentine Cards for Kids** (`14`, built) | kids valentines, classroom valentine, printable valentine, coloring valentine | Top shops show **3.3k–7.2k** reviews. A coloring-card pack has 6.1k (shop). Many puns and coloring sets on page 1 | $0.83–5.80 | ₪9 (~$3) | Includes both color and coloring versions, blank cards and a class list. Low impulse price, short decision time | List by mid-Dec; peak Jan 10 – Feb 13 | Med-High |
| 4 | **Bridal Shower Games Bundle** (`15`, built) | bridal shower games, bridal shower bingo, he said she said, would she rather | A bundle shop shows **34.3k** reviews. Many editable bundles on page 1 | Singles $1.70–2.50; bundles $4–12 | ₪12 (~$4) | 11 games, 24 different bingo cards and host keys, print-ready with no app. The shower season (spring) follows engagement season | Jan → May | Med |
| 5 | **Self-Employed Tax Tracker 2027** (`13`, built) | tax deduction tracker, self employed tax spreadsheet, small business bookkeeping, 1099, mileage log, etsy seller | One tracker has **662 reviews, 5.0★**; a Sheets version has 40. Tax season runs Jan–Apr | $2.50–17.99; main trackers $4.49–12.99. Less saturated than budgets | ₪15 (~$5) | Fees column for Etsy/Shopify sellers, business-use %, missing-receipt counter, quarterly set-aside, accountant page | Jan → Apr | Med-High |
| 6 | **2027 Calendar with Jewish Holidays** (`17`, built) | jewish calendar 2027, hebrew calendar, 5787/5788 calendar, printable calendar | 5787 Hebrew calendar listings have hundreds of reviews (one ~700). Generic 2027 calendars: 962 and ~5k ratings | Generic $0.70–4.38. Fewer Jewish-specific listings | ₪9 (~$3) | Fits the shop's Judaica art buyers. Diaspora dates with both seders and erev days, all computed and checked | Now → Jan | Med |
| 7 | **Passover Activity Pack for Kids** (`16`, built) | passover printable, passover coloring, afikoman hunt, seder activities, pesach printable | Passover coloring set 1.3k reviews ($3); activity book 441 ($5.30); word game 536 ($2.49) | $2.49–12 | ₪15 (~$5) | 16 pages covering coloring, puzzles, the Four Questions, afikoman clues and 4 seder-bingo cards. Our Hanukkah pack format, already proven to build | List ~Feb 1; peak Mar 15 – Apr 20 | Med |
| 8 | **Wedding Seating Chart** (`07`, kept) | wedding seating chart template, seating plan, table numbers, find your seat | Canva-sign shops show 2.5k–17k reviews; one seating set has 4.5★ | $1.25–16; mostly Canva signs | ₪15 (~$5) | The only kind that plans seats: a spreadsheet that builds the plan, plus 26 printable pages. Differentiated but niche | Planning starts ~2 months before spring weddings | Med-Low now |
| 9 | **Jewish Wedding Planner + Wedding Bundle** (`05`, `11`, kept) | jewish wedding, wedding planner spreadsheet, chuppah, ketubah | All-in-one wedding sheets with 155–242 reviews; a seller guide claims $15–35 for top planners | Few Jewish-specific spreadsheets | ₪29 (~$10) / ₪45 (~$15) | Niche specificity: Jewish ceremony honors and a full timeline. Higher order value | Dec → Mar | Low-Med |
| 10 | **Purim printables** (not built; next round) | purim printable, purim scavenger hunt, mishloach manot tags | Scavenger hunt 1.4k reviews ($5.45); greeting card template 1.1k; 11 masks + coloring 848 ($4.99) | $2–12 | ~₪12 | Same art engine as the Passover pack. Purim 2027 is Mar 23 | List by ~Feb 10 | Med |

Considered and **not** chosen:
- Generic printable wall art and AI art: oversaturated, and AI art carries policy risk.
- Canva templates: guides advise waiting until a shop has 10+ reviews, and we can't produce or test Canva links from here.
- Notion templates: they need a Notion account to deliver, which we can't do from here.
- Cross-stitch patterns: AI-generated patterns are banned.

## Existing kit (R7): keep / adapt / drop

| R7 listing | Decision | Reason |
|---|---|---|
| 01 Hanukkah Activity Pack | **Drop now → archive** (`etsy/archive/`) | Hanukkah 2026 runs Dec 4–12. With the API pending and new listings taking 1–2 weeks to index, it would go live after the holiday. Revive in Oct 2027 with 2027 dates |
| 02 Hanukkah Party Planner | **Drop now → archive** | Same reason; party-planner spreadsheets are also a weak search term |
| 03 Hanukkah Bundle | **Drop now → archive** | Depends on 01 and 02 |
| 04 Bar/Bat Mitzvah Planner | **Keep (low priority)** | Real but small niche; evergreen. Price ₪29 |
| 05 Jewish Wedding Planner | **Keep** | Engagement season + niche. Price cut from $14 to ₪29 (~$10) |
| 06 Wedding Budget Planner | **Keep, re-priced** | Rank #2. ₪15 (~$5), down from $7 |
| 07 Wedding Seating Chart | **Keep** | Differentiated; ₪15 |
| 08 Passover Seder Planner | **Keep, list in February** | Pairs with the new Passover kids pack (#7); ₪19 |
| 09 Jewish Holiday Hosting Planner | **Drop → archive** | No search term with visible demand; Rosh Hashanah season is 9 months away |
| 10 Jewish Life Bundle | **Drop → archive** | $29 bundle of niche planners, too expensive for a 2-review shop; contains 09 |
| 11 Wedding Planning Bundle | **Keep, re-priced** | ₪45 (~$15) vs ₪59 separately; higher order value for wedding buyers |

## Sources (search extracts, Dec 4–5, 2026)
- Etsy market and listing pages: budget_google_sheets_template, budget_spreadsheet_google_sheets, budget_printables, 2026_budget_planner, january_tracker,
  wedding_budget, wedding_budget_excel, wedding_planner_google_sheets, listings 1428207099 / 4318599434 / 1805471090, editable_seating_chart_for_wedding,
  wedding_seating_chart_template, kids_printable_valentines_cards, classroom_valentines, valentine_printable_for_classroom, bridal_shower_games_printable,
  printable_bridal_shower_games, self_employed_tax_tracker, listings 1153816410 / 1832554436, tax_deduction_tracker, purim_printables, purim_download,
  listing 1848163654 (Passover coloring), shabbat_activity_sheets_and_games, hebrew_jewish_art, printable_jewish_art, jewish_wall_art, 2027_printable_calendar,
  listing 4552011509, debt_payoff_printable, sinking_funds_tracker (all under https://www.etsy.com/).
- Seasonality: theknot.com (proposal survey), cbsnews.com (December engagements), livesmartohio.osu.edu, easyweddings.com.au (January boom),
  insightagent.app/digital-trends, accio.com (Etsy digital downloads 2026).
- Saturation and new-shop advice: listifyai.net, trendlytic.io, draftmill.co, sidequeststack.com, merchtitans.com, community.etsy.com ("Shops waiting on first sale").
- AI policy: inkfluenceai.com (Etsy AI rules Oct 2026), ardentseller.app, mikellane.com, bulkmockup.com.
- Exchange rate: OFX 2.978 ILS/USD (June 25, 2026); Wise ~2.95. **We use 3.0 ILS = $1.** The owner can check the live rate.
