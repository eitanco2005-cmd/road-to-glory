# Round 8: Double down on the first Google landing page (branch ws/guestmoney)
SIGNAL (first real visitor, 2026-11-27): Google → /chatuna/haavarat-kesef/ ("how to give money at a wedding"), Israel, he-IL, Android.
Guests giving money is our winning intent. Read ops/PLAN.md §13, ops/STATUS.md, docs/data/seo.json + tools/site/seo_rules.py (noindex rules).

1. Make /chatuna/haavarat-kesef/ the best Hebrew page for its query: answer in the first lines (Bit/PayBox/check/cash/apps),
   a clear comparison table (fees, limits, speed, etiquette), step-by-step for each method, what to write in the greeting,
   common mistakes, FAQ. Cite dated sources (bank/app official pages) for limits/fees; say when unverified. Keep the trust box.
2. New supporting guest-side pages (each genuinely distinct, each linking to the gift calculator + this page):
   - "ביט לחתונה" — sending a wedding gift by Bit/PayBox: limits, how couples receive it, QR at the event, etiquette.
   - "צ'ק לחתונה איך כותבים" — how to write a wedding check (with an annotated example image), to whom, dates, common errors.
   - "מה כותבים בברכה לחתונה" — short ready wordings for the card/Bit note (by closeness), not a "speech writer".
   - "כמה לשים בחתונה אם לא מגיעים" — giving when not attending.
   - "מתנה לחתונה במזומן או בהעברה" — pros/cons.
3. Gift calculator: add a one-click "send via Bit / write a check" helper after the result (amount rounded to common values,
   the greeting text copyable), and link to the new pages.
4. Internal links: chatuna hub guest path, kama-lasim pages, wedding-gift tool → the money pages. WhatsApp share on the new pages.
5. python3 tools/site/build_site.py (seo rules), python3 tools/site/seo_check.py (0 errors), ALL e2e suites (tools/site/e2e_test.js,
   tools/apps/e2e_apps.js, tools/site/e2e_tipskit.js, products/en-jewish-life/e2e_en.js, products/hanukkah/test_e2e.js,
   tools/site/e2e_share.js, tools/site/e2e_embed.js, products/seasonal-2027/e2e_seasonal.js, tools/site/e2e_wedding.js,
   tools/convert/e2e_convert.js) + checks for the new pages. Push ws/guestmoney. No PR. Report ops/reports/R8.md, then send_message the manager (@parent).
