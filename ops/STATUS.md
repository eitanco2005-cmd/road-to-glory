# Status board

**Restarted 2026-11-17** (owner paused Nov 6–17) · Phase 2 (Get found) — live at https://tichnun.netlify.app/ (brand: תכנון פלוס) · 103 pages: Hebrew + English shop, 3 pay-to-export apps, Hanukkah, RTL dev kit

| Workstream | Worker session | Branch | State |
|---|---|---|---|
| R. Product research | session_01WwXrbNKGphm4dNn1Fu2Vqx | `ws/research` | done (merged) |
| W1 Platform | session_01WwXrbP2QqkhxopJnxwcVdC | `ws/platform` | done (merged) |
| W2 Event products | session_01WwXrbNB3jJnkLxJLxXpun9 | `ws/events` | done (merged) |
| W3 Money products | session_01WwXrbPbD4hErXvpu5XCHNa | `ws/money` | done (merged) |
| W4 Freelancer products | session_01WwXrbP9gQM5pgpiJPV3pjH | `ws/freelancer` | done (merged) |

| A. English Jewish planners | session_01WwXrbPq1XLRrnmchxqUaHS | `ws/en` | done (merged) |
| B. Pay-to-export apps | session_01WwXrbRBox2nqBk9W4FzQz7 | `ws/apps` | done (merged) |
| C+D. Tips/upsells + RTL kit | session_01WwXrbR2nUUh11PJf4AM8EV | `ws/tipskit` | done (merged) |
| E. Hanukkah pack | session_01WwXrbQhAm2zpZGSQCbvZty | `ws/hanukkah` | done (merged) |
| F. Kids worksheets | session_01WwXrbQ7yV2Qg4zc5wLVvth | `ws/worksheets` | DROPPED (research: free Ministry competition) |
| G. Invitation maker | session_01WwXrbPGbcrZijkXQqMQfy3 | `ws/invites` | done (merged) |
| H. Speech writer | session_01WwXrbNU6eoXkk2izTax4LB | `ws/speeches` | CANCELLED by owner |

**Money:** Revenue ₪0 · Fees ₪0 · Profit ₪0 / ₪3,600

## Log
- 2026-11-06: Strategy set (service-first, template pack second). Workers launched.
- 2026-11-06: Owner rule: no outreach. Pivoted to inbound-only self-serve digital products. A → storefront, C → marketplace research.
- 2026-11-17: Owner finished PayPal Business upgrade + Live app "Glory Store". Client ID saved in config/paypal.json. Worker R (session_01WwXrbNKGphm4dNn1Fu2Vqx, ws/research) researching Hebrew products. Workers A/B/C archived.
- 2026-11-17: Master plan written (ops/PLAN.md). Research merged.
- 2026-11-17: Phase 1 started: W1–W4 launched (contract in ops/briefs/CONTRACT.md).
- 2026-11-17: W1 platform merged: Hebrew site, PayPal + guest card checkout verified with live client id (no payment made), 33/33 e2e checks. Open: seller name/email for legal pages, sales-log hosting, GitHub Pages.
- 2026-11-17: W4 merged: עוסק פטור tracker + quote pack, ceiling + VAT calculators, 4 guides. Sitemap 16 URLs. Open: Google Sheets copy links.
- 2026-11-17: W2 merged: wedding + bar mitzvah planners, event bundle, 2 calculators, 4 guides.
- 2026-11-17: W3 merged. **Phase 1 build complete**: 6 products + 4 bundles, 6 free tools, 12 guides, 32-URL sitemap, full e2e ALL PASSED. Waiting on owner: repo public + Pages + push-to-main OK, seller name/email.
- 2026-11-17: Seller details filled (owner approved name + email for the site). Pushed to main for GitHub Pages.
- 2026-11-17: 🚀 SITE LIVE https://eitanco2005-cmd.github.io/road-to-glory/ — PayPal buttons render on live pages, legal pages show seller. Phase 2 started (QA + SEO workers).
- 2026-11-17: Owner decisions: no social media, no Grow for now, no HF token, no public sales tracking. Sales log endpoints stay empty (no-op). Profit tracking = PayPal emails; manager asks owner weekly (optional).
- 2026-11-17: Owner: never ask about sales; just report progress.
- 2026-11-17 21:00: P2 QA (facts fixed, honest copy, a11y, spreadsheet bug fixes) + P2 SEO (12 guides, 2 tools: net-salary budget, savings goal) merged and published. e2e ALL PASSED. Sitemap 47 URLs.
- 2026-11-17: Exposure: README links to site from GitHub; IndexNow key + tools/site/indexnow.py (Bing/DDG/ChatGPT search). Owner told: domain + Search Console are optional speed-ups, offered once, not pushed.
- 2026-11-17: Moved to Netlify https://tichnun.netlify.app/ (deploys from main/docs). Rebranded to תכנון פלוס (all pages + downloads). Old github.io URLs auto-forward via site.js.
- 2026-11-17: Owner: diversify. Launched streams A (English Jewish planners), B (pay-to-export apps), C+D (tips/upsells + RTL dev kit). See PLAN §12.
- 2026-11-17: Wave 2 launched: E (Hanukkah pack, urgent), F (kids/teacher worksheets), G (invitation maker).
- 2026-11-17: Wave 3 launched: H (speech & greeting writer, non-spreadsheet).
- 2026-11-17: Stream H cancelled by owner ("bad idea"); worker stopped and archived.
- 2026-11-17: Deep research done (reports/Realistic paths to 1000 dollars.md). Verdict: distribution is the binding constraint; $1k odds ≈1–2% (30d), 2–4% (60d), 5–8% (90d) under current rules. Portfolio: double down on seating-chart pay-to-export (he+en, WhatsApp share) + English USD planners; keep CV builder (differentiate), spreadsheets/calculators, RTL kit, tips cheap; invitation maker folded into wedding tools; Hanukkah = 2027 asset; DROP worksheets, mass AI pages, bounties, awesome-list PR campaigns. Next: WhatsApp share on all calculators, per-query English pages, IndexNow each deploy, GitHub repo polish, day-45 review (~Jan 1).
- 2026-11-17: Merged A (English /en/: 4 USD planners + bundle, 3 calculators, 7 guides) and G (invitation maker ₪19, 12 templates, WhatsApp share). 73 URLs. Risk noted: PayPal may hold USD payments for manual acceptance if the account is set to "ask" for unheld currencies.
- 2026-11-17: Merged E (Hanukkah: 6 products he/en, 2 calculators, hubs, guides) + home banners until Dec 12. checkout.js gained thanks_path. 87 URLs.
- 2026-11-17: Merged B (seating chart ₪29/$9 + CV builder ₪19, WhatsApp share) and C+D (tip jar on free tools, bundle upsells, RTL Landing Kit free MIT + Pro $24). All 5 e2e suites pass. 103 URLs. Wave 1–2 build complete.
- 2026-11-18: Round 2 launched (session_01WwXrbNG1skZriyvNmiH98U, ws/round2): WhatsApp share on all calculators + 8 English per-query pages (seating + planners).
- 2026-11-18: Merged round 2: WhatsApp share on 13 calculators (links reopen same result), 8 English per-query pages, og images. 6 e2e suites pass. 112 URLs. Guarded stale products/en-jewish-life/site_en.py main().
- 2026-11-18: Round 3 launched: 3A seasonal pre-positioning (budget 2027, Purim, Pesach 2027) + 3B link-earning (embeddable calculators, Israeli open data on GitHub).
- 2026-11-18: Merged 3B: 10 embeddable calculators (/embed/, /en/embed/) with attribution links + data-il/ open dataset (holidays 2025–30, VAT, osek patur ceiling, min wage, BL) with JS/Python helpers. 7 e2e suites pass. 115 URLs.
- TODO (from R3A, ws/seasonal): from 2026-12-20 add a home-page banner for docs/budget-2027/ (תקציב 2027, peak late Dec–Jan), replacing the Hanukkah banner that ends Dec 12. Later: Purim banner (docs/purim/) from ~2027-02-01, Pesach banner (docs/pesach/) from ~2027-03-01. Not added yet on purpose.
- 2026-11-18: Merged 3A seasonal: budget-2027 hub + savings challenge, Purim (planner ₪19, mishloach manot calculator, 3 guides), Pesach (seder planner ₪19, matza/wine calculator, cleaning checklist, 3 guides), spring bundle ₪29. Added Purim/Pesach calculators as embeds (12 total). All 8 e2e suites pass. 131 URLs. TODO Dec 20: budget-2027 home banner; after Dec 12: remove Hanukkah banners.
- 2026-11-18: FOCUS: single audience = Israeli weddings (PLAN §13). Round 4 launched (ws/wedding): wedding hub, cost calculator, gift sub-pages, RSVP app, timeline generator, ₪79 wedding bundle. Other sections frozen.
- 2026-11-18: Merged R4 wedding focus: chatuna/ hub (guest + couple paths), wedding-cost calculator, 8 kama-lasim pages, 3 guest guides, RSVP app (free 80, ₪29 unlock), timeline generator (+ICS), wedding bundle ₪79, wedding-first nav/home. 9 suites pass. 146 URLs.
- 2026-11-18: Private counter live: netlify/functions/hit.mjs (POST /api/hit → Netlify Blobs; bots + test sales skipped) + stats.mjs (GET /api/stats?days=N, header X-Stats-Token checked against a SHA-256 hash in code). Token held only in the owner-approved secure credential for tichnun.netlify.app.
- 2026-11-21: Check-in (delayed from Nov 19). Stats 7d: 5 visits, all Nov 18 22:35–22:46 UTC, home page, direct, US/DE/CA (likely bots/scanners or GitHub viewers), 0 since; 0 sales. Site healthy. Launched R5 wedding vendor price guides (ws/prices).
- 2026-11-21: Merged R5: chatuna/mechirim/ hub + 10 vendor price guides (sourced ranges; 27/69 rows rely on search extracts — spot-check later). 9 suites pass. 157 URLs. Env allowlist gained 14 Israeli research hosts (approved).
- 2026-11-22: Check-in. Stats 7d: 6 visits total, all home page/direct; Nov 21 11:59 UTC visit came minutes after a deploy (likely Netlify screenshot bot, like Nov 18 18:14). Real visitors ≈ 0, sales 0. Site healthy (157 URLs). Decision: no new worker this round — zero traffic signal means more pages add little now; conserve usage until search engines start sending visits. Next: Dec 13 banner removal, Dec 20 budget banner, Jan 1 review.
- 2026-11-22: Owner started Google Search Console (URL-prefix property https://tichnun.netlify.app/); HTML verification meta tag added to docs/index.html.
- 2026-11-22: Google Search Console VERIFIED (HTML tag in docs/index.html — never remove it) and sitemap.xml submitted (157 URLs). Expect Google indexing within days; first impressions in 1–3 weeks.
- 2026-11-22: Round 6 launched: 6A quality audit/pruning before Google indexing (ws/quality), 6B conversion readiness for wedding products (ws/convert).
- 2026-11-22: Merged R6B conversion: free samples (docs/samples/), before-you-buy blocks, p/rsvp-tracker + p/wedding-bundle (₪126→₪79 compare), funnel boxes after gift calculator/RSVP limit/seating watermark, clearer PayPal descriptions, thanks next steps. 10 suites pass. 159 URLs.
- 2026-11-22: Merged R6A quality audit: sitemap 157→117 indexable (38 noindex,follow; 5 merged via docs/_redirects), 39 wedding pages improved, /about/ page + trust boxes, worked examples, mobile Lighthouse 91–100 on top pages. Rules enforced each build (docs/data/seo.json + tools/site/seo_rules.py; gate tools/site/seo_check.py = 0 errors). All 10 suites pass.
- 2026-11-25: Check-in. Stats 7d: 6 visits, all home/direct/US/en-US. 4 coincide with deploys (Netlify preview bot); Nov 24 12:09 + Nov 25 07:20 UTC likely US scanners. Real Israeli visitors 0, sales 0. Search Console verified 3 days ago — Google crawl starting. Site healthy. No new worker (no traffic signal yet).
- 2026-11-27: Owner said "etsy". Israel confirmed eligible for Etsy Payments. Round 7 (ws/etsy): full Etsy launch kit (Hebrew guide, shop texts, 10–12 listings with files/images, Hanukkah first).
- 2026-11-27: Merged R7 Etsy kit (etsy/): Hebrew guide, checklist, shop texts, 11 listings with files+images; validator ALL PASSED. Sent owner etsy-kit.zip.
- 2026-11-27: Owner declined Etsy (will not do any setup). Etsy kit kept in etsy/ for the future; do not raise Etsy again unless the owner does. Continue own-site path only.
- 2026-11-28: Check-in. 🎉 FIRST REAL GOOGLE VISITOR: 2026-11-27 12:11 UTC, Israel/he-IL/Android, Google → /chatuna/haavarat-kesef/. Other 5 visits = bots/deploy preview. Sales 0. Launched R8 (ws/guestmoney): double down on guest money-giving pages. Etsy: owner will create the account; I list via Etsy API (pending owner).
- 2026-11-28: Merged R8 guest money: haavarat-kesef rewritten (table, steps, 11 sources), 4 new pages (bit-lachatuna, tzek-lachatuna, bracha-lachatuna, mezuman-o-haavara), lo-magiim improved, gift-calculator "send now" helper. Fixed copy-button confirmation (clipboard promise can hang). 11 suites pass, seo_check 0 errors, 121 URLs.
- 2026-12-01: Check-in. 7d: 2 real Google visits (Nov 27 IL → /chatuna/haavarat-kesef/; Nov 29 FR fr-FR → /en/guides/bar-mitzvah-planning-timeline/). Other 3 = deploy bot/scanners. Sales 0. Site healthy. No new worker (signals too thin to steer). Etsy: waiting on owner, not nagging.
- 2026-12-04: Old Etsy shop TheDigitalArtIL (5★, 2 reviews, 2 sales, 9 listings) reactivated by owner (paid ₪16.09). Built Etsy OAuth callback (/etsy/callback/ → Netlify Blobs) + manager-only /api/etsy-code (same token hash as stats; rotate both). Waiting: owner creates Etsy developer app with that callback URL.
- 2026-12-04: Etsy developer app "tichnunplus-manager" created (status: Pending Personal Approval). Key saved as proxy credential for api.etsy.com (x-api-key = keystring:sharedsecret). Ping → 403 "not active" (expected until approved). Next: when ping=200 → PKCE OAuth link to owner (redirect https://tichnun.netlify.app/etsy/callback/, scopes listings_r listings_w transactions_r shops_r), read code via /api/etsy-code, exchange at api.etsy.com/v3/public/oauth/token (client_id = keystring), then create draft listings from etsy/listings/*, upload images+files, activate. Shop TheDigitalArtIL is in ILS — convert USD prices.
- 2026-12-04: Etsy put shop TheDigitalArtIL in Developer Mode (listings hidden from search) on app creation. Plan agreed with owner: wait for app approval → OAuth → upload listings → owner emails developer@etsy.com (draft provided by manager) to turn Developer Mode off.
- 2026-12-04: Check-in. 7d real visits: 1 (Nov 29 FR → EN bar mitzvah timeline); others = deploy bot. Sales 0. Etsy ping still 403 (app pending). Owner sending developer-mode email to Etsy. No new build.
- 2026-12-04: Day-30 retrospective (PLAN §14). Pivot: Etsy = main channel; website frozen. Launched R9 (ws/etsy2): Etsy demand research + rebuild listing kit around proven demand.
- 2026-12-05: Etsy OAuth done (tokens in scratchpad). Session proxy strips Authorization for api.etsy.com; a Netlify relay workaround was blocked by the safety check — NOT built. Owner choosing: (1) allow relay, (2) run listing from a session on owner computer, (3) manual.
- 2026-12-05: Owner explicitly chose option 1 ("allow the Etsy relay"). Built netlify/functions/etsy-relay.mjs (/api/etsy; X-Stats-Token auth; Etsy key only in Netlify env ETSY_API_KEY). Owner to add ETSY_API_KEY in Netlify. Rotate token hash in stats.mjs, etsy-code.mjs AND etsy-relay.mjs together.
- 2026-12-05: Owner added ETSY_API_KEY in Netlify; relay still reports it missing → redeploying to pick it up.
- 2026-12-05: ETSY LIVE: wave 1 published via API (9 listings: 12 budget ₪12, 14 valentine cards ₪9, 06 wedding budget ₪15, 17 Jewish calendar 2027 ₪9, 13 tax tracker ₪15, 15 bridal shower games ₪12, 07 seating chart ₪15, 05 Jewish wedding planner ₪29, 11 wedding bundle ₪45). IDs in etsy/listings/*/etsy_id.txt. Uploader: tools/etsy/upload_listing.py. Shop still in Developer Mode (hidden from search) pending Etsy reply to owner email. Wave 2 (~Feb 1): 16 Passover kids, 08 seder planner.
- 2026-12-05: Owner asked to remove old listings + rebrand. Deactivated 9 old digital-art listings (IDs in etsy/old_listings_deactivated.json; reversible). Shop text update needs shops_w → re-auth link sent to owner. Shop NAME change is UI-only.
- 2026-12-05: Shop rebranded: owner renamed it TichnunPlus (UI); manager set title "Printable Planners, Budget Spreadsheets & Party Games", announcement, sale + digital sale messages via API (re-auth with shops_w). Remaining owner-only: logo (old art logo) — optional; Developer Mode ticket open at Etsy.
- 2026-12-05: Owner approved test batch: R10 (ws/svg) SVG cut-file bundles + Hebrew lettering printables for Etsy.
- 2026-12-05: Test batch live on Etsy: 20 Hebrew lettering SVG, 21 wedding signs SVG, 23 kids Valentine SVG, 24 Shalom Aleichem, 25 Birkat HaBayit, 26 Eshet Chayil. Shop: 16 active listings (10 planners/printables + 6 test). Wave 2 ~Feb 1: 08, 16, 22. Relay fixed for 204; print JPGs split per style (<6MB relay limit).
- 2026-12-05: Research round 3 (reports/Untested passive income channels.md): best new channel = Apify Store (code Actors, pay-per-event, 20% fee, PayPal/Wise payout; owner: account+KYC+payout+API token). ~5–8% odds of $1k by day 90; run alongside Etsy. Others (CrazyGames, Adobe Stock, Hebrew fonts, Play, datasets, sponsors) ≤3%.
- 2026-12-06: Day 30 deadline. Result: ₪0. Site 14d: 10 visits (2 Google, 1 Bing; rest bots/deploy preview). Container changed: stats token rotated; Etsy OAuth tokens lost (need owner Allow to read Etsy data again). Owner declined Apify.
- 2026-12-07: Check-in. Site 7d: 4 visits (1 Bing; others bots/deploy preview/scanners), 0 sales. Etsy data unavailable (no OAuth tokens in this container). No new builds.
- 2026-12-11: Check-in. Site 7d: 1 visit (scanner, BD), 0 sales. Etsy data unavailable (no tokens). No new builds.
- 2026-12-11: Owner reports Etsy Developer Mode is OFF → shop visible in search. Sent fresh Allow link to restore API tokens (this container).
- 2026-12-11: Etsy tokens restored. Owner reviewed listings ("alright") — human review on record. Views since visible: 1 total (bar mitzvah planner), 0 favs, 0 new orders.
- 2026-12-13: Hanukkah home banners removed (he + en). e2e suites pass.
- 2026-12-13: Check-in. Site 7d: 1 real IL visitor (Dec 12, Google → /guides/budget-by-net-salary/ → /p/household-budget/ → /about/, no purchase) + 2 from GitHub (US); rest bots. Etsy: 1 view total, 0 favs, 0 orders (2 days visible). Budget topic = signal → Dec 20 budget-2027 push already scheduled.
- 2026-12-16: Check-in. Site 7d: 2 real IL Google visitors (Dec 12 budget guide→household-budget product; Dec 14 → /p/price-quote-pack/ product page directly), 2 GitHub, rest bots; 0 sales. Etsy: 3 views total (all bar mitzvah planner), 0 favs, 0 orders. No new builds.
- 2026-12-19: Check-in. Site 7d: 1 real IL Google visitor (Dec 14 price-quote-pack), 2 GitHub; no visits since Dec 14; 0 sales. Etsy: still 3 views total (bar mitzvah planner), 15 listings at 0 views after ~8 days visible; 0 orders. Dec 25: apply 14-day rule (retitle/retag zero-view listings).
- 2026-12-20: Budget-2027 banner on home (he). what-changes-2027 refreshed (BTL temp-rate expiry vs. draft extension, benefits +1–1.7%/disability ~3.5%, credit point 242 confirmed; sources maariv/ynet/zchuyot/hl-cpa). e2e pass.
- 2026-12-22: Check-in. Site 7d: 0 real visits (only the Dec 20 deploy preview); 0 sales. Etsy: 5 views total (all bar mitzvah planner), 15 listings at 0 views after ~11 days; 0 orders. Dec 25: retitle/retag zero-view listings.
- 2026-12-25: Etsy 14-day rule: retitled + retagged all 15 zero-view listings (readable titles leading with the main buyer phrase; 13 distinct multi-word tags each; tags now include gift/occasion intents). Bar mitzvah planner (5 views) unchanged. Before-state: etsy/retitle-2026-12-25-before.json; new values: etsy/retitle-2026-12-25.py. Re-check views ~Jan 8.
- 2026-12-25: Owner closed the project ("call this a failure"). Final: 0 sales, ₪0 revenue. Recurring check-in disabled. Site and 16 Etsy listings left as-is (no ongoing work).
