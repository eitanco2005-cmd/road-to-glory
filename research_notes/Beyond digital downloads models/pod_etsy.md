# Print-on-Demand (Printify / Printful / Gelato) on Etsy for an Israel-based seller (TichnunPlus), late 2026

Research method note: web search worked, but direct page fetches were blocked by this session's network allowlist (printful.com, help.printify.com, developers.printify.com, digitalcommerce360.com and valueaddedresource.net all failed DNS). Most findings below therefore come from search-result excerpts of the cited pages, not full-page reads. Anything marked "excerpt" should be checked against the live page before acting. Several sources are POD vendors (Printify, Printful, Gelato, PrintKK) with a commercial interest in making POD look easy, so treat their timelines and margins as optimistic.

## 1. Provider eligibility for an Israel-based seller, billing, money flow, upfront cost

### Takeaway
None of the sources says an Israel-based seller is barred from using a POD provider's Etsy integration. Billing works the same everywhere: the buyer pays Etsy, Etsy pays the seller (in ILS for Israel, with no PayPal option), and the POD provider charges the seller's linked card (or prepaid balance) for each order. The free plans cost nothing upfront. The only Israel-specific restriction found is on Printify's separate Pop-Up Store product, which pays out through Stripe, and that product is not needed for Etsy.

### Cited Findings
- Printify: "Printify doesn't receive your store's sales money; you must link a payment method (card or PayPal, etc.) so production can begin. Each sales channel (Etsy, Shopify, WooCommerce, etc.) has its own payment system and controls the payouts" (excerpt). — [Printify Help: How does the payment process work?](https://help.printify.com/hc/en-us/articles/4483601124113-How-does-the-payment-process-work)
- Printify draws from the Printify Balance first. "If these funds don't cover the total order cost, the remaining amount will be charged to your linked card" (excerpt). Charges appear under Orders → Billing and Transactions. — [Printify Help: How will Printify charge me?](https://help.printify.com/hc/en-us/articles/4483626302609-How-will-Printify-charge-me)
- If the card fails, the order sits in "Payment Not Received" until the merchant presses "Retry" (anecdotal, from a community forum). — [Shopify Community: Paying Printify](https://community.shopify.com/t/paying-printify/348576)
- Printify ships to every country except Cuba, Iran and North Korea, so Israel is not excluded as a destination. — [Printify Help: What countries does Printify ship to?](https://help.printify.com/hc/en-us/articles/4483638004369-What-countries-does-Printify-ship-to)
- Printify Pop-Up Store (its own hosted storefront) has a separate eligible-merchant list and pays out through Stripe with local-bank verification. Israel's status on that list could not be confirmed. This does not apply to Etsy-connected stores. — [Printify Help: Am I an eligible merchant for Printify Pop-Up Store?](https://help.printify.com/hc/en-us/articles/19768094570385-Am-I-an-eligible-merchant-for-Printify-Pop-Up-Store); [podvector (third-party)](https://podvector.ai/articles/print-on-demand/costs-and-suppliers/printify-pop-up-store-available-countries)
- A third-party analytics site reports Printify installed on 244 stores in Israel, which suggests Israeli merchants do use it. — [StoreLeads: Printify in Israel](https://storeleads.app/reports/technology/Printify/country/IL)
- Printful: no monthly fee on the Free plan, and it charges only when an order arrives. Optional extras include a Growth plan of about $24.99/mo and custom labels. — [Printful Etsy integration (JP page)](https://www.printful.com/jp/integrations/etsy); [third-party guide](https://realwaystoearnmoneyonline.com/printful-for-etsy-sellers/). For the billing model see [Printful Help: billing system](https://help.printful.com/hc/en-us/articles/360014007680).
- Printful–Etsy connection: in the Printful dashboard, open Stores → Etsy → Connect and grant access in Etsy (a one-time OAuth step). — [Printful Help: How do I connect Etsy with Printful](https://help.printful.com/hc/en-us/articles/360014008560-How-do-I-connect-Etsy-with-Printful-)
- Gelato: free to use with no minimum orders. It claims 130+ production partners in 32 countries, none in Israel. No Israel-specific seller restriction was found. — [Gelato partners](https://www.gelato.com/de/partners); [Gelato print on demand](https://www.gelato.com/print-on-demand)
- Fourthwall (another POD platform) lists Israel as "not currently supported" at checkout. This shows some POD platforms do exclude Israel. — [Fourthwall help: POD shipping destination countries](https://help.fourthwall.com/frequently-asked-questions/shipping-and-orders/pod-shipping-destination-countries)
- Etsy Payments in Israel: "PayPal is not available to Etsy sellers located in Israel and enrolled in Etsy Payments." Deposits for Israel: 7 ILS minimum, 350 ILS fee threshold, 7 ILS deposit fee. — [Etsy Help: Etsy Payments / fees table](https://help.etsy.com/hc/articles/115015628847); [Etsy Payments policy](https://www.etsy.com/legal/etsy-payments/)

### Inferences
- Money flow: buyer → Etsy (holds funds, deducts fees) → seller's Israeli bank account in ILS. Separately, the provider charges the owner's card in USD as soon as each order is imported. The owner therefore fronts production cost (about $10–17 per item) for days to weeks before the Etsy payout arrives. An Israeli card will likely add an FX or foreign-transaction fee, typically 1–3% at Israeli banks (not sourced here).
- Printify is the most API-friendly choice and nothing found blocks an Israel-based merchant. Printful works too but is weaker on API (see section 2). Gelato's API needs dashboard-made templates.
- Upfront cost is roughly $0 for the provider. Etsy listing fees are about $0.20 per listing (section 3), so 50 listings cost about $10 per 4-month cycle. Ordering a sample costs extra and is optional.

### Gaps
- No official Printify, Printful or Gelato page explicitly says "merchants residing in Israel are supported" for Etsy integrations. Help-center fetches were blocked, so this could not be checked directly.
- Whether Printify or Printful charge Israeli VAT/tax on their invoices to an Israel-based merchant was not found.
- Whether Etsy charges VAT on seller fees for Israeli sellers was not found.

## 2. Can products be created and published to Etsy entirely via API? Rate limits and the owner's one-time steps

### Takeaway
Printify is the clearest fully-API path. The owner creates the account, connects the Etsy shop through OAuth in the Printify UI, adds a card and generates a Personal Access Token. After that, an agent can upload images, create products and call the publish endpoint, which pushes listings to Etsy. Printful's API does not reliably support creating products in Etsy-synced stores (the documented route is the dashboard). Gelato's API can create products from templates, but the templates must be built in the dashboard. A new Etsy policy (Oct 22, 2026) bans mass-automated listing generation "without individualized human oversight", which directly limits a fully agent-run pipeline (see section 4).

### Cited Findings
- Printify publish endpoint: "limit of 200 requests per 30 minutes"; global limit 600 requests/minute; Catalog API 100 requests/minute per integration; over-limit returns 429 (excerpt). — [Printify API docs](https://developers.printify.com/); [Printify Help: Too many requests per minute](https://help.printify.com/hc/en-us/articles/29424311736465-Why-am-I-getting-a-Too-many-requests-per-minute-error)
- Printify publishing "sends a product to the sales channel of the shop, such as Shopify or Etsy, and locks it in Printify until the channel confirms" (third-party connector docs). — [Reportei: Printify publish product](https://reportei.com/connect/en/toolkit/printify/tool/publish-product)
- Etsy publishing can fail on retail-price errors and other listing issues. Printify has help articles on these. — [Printify Help: Why can't I publish to Etsy?](https://help.printify.com/hc/en-us/articles/4483617102097-Why-can-t-I-publish-my-products-to-Etsy); [retail price error](https://help.printify.com/hc/en-us/articles/4483607336849-Why-can-t-my-products-be-published-to-Etsy-with-a-retail-price-error)
- Etsy Open API rate limits: historically 10,000 requests per 24 h and 10 QPS, now described as a sliding window, "subject to change." — [Etsy Developers: Rate Limits](https://developer.etsy.com/documentation/essentials/rate-limits/)
- Printful: a developer reported being unable to "create a product on my Printful Sync store via API because Printful doesn't allow this for Sync stores" (anecdotal). Printful v2 docs: product management via sync products or templates "is not available in version 2 of the API yet." The official Etsy routes are adding products from the Printful dashboard, or creating listings on Etsy and syncing them manually. — [Shopify Community](https://community.shopify.com/t/push-products-to-printful-syc-store-from-shopify-api/211116); [Printful API v2 docs](https://developers.printful.com/docs/v2-api); [Printful Help: add products to Etsy](https://help.printful.com/hc/en-us/articles/25186194818204-How-do-I-add-products-to-my-Etsy-store)
- Etsy caps listings at 100 variants, so products with more variants fail to sync. — [Printful Help: Why don't all my Etsy products show up](https://help.printful.com/hc/en-us/articles/360014010900-Why-don-t-all-of-my-Etsy-products-show-up-on-Printful)
- Gelato API: build a template in the dashboard, then call Create Product with the Template ID, Store ID and image placeholders. Gelato then creates and publishes variants and mockups in the background. Placeholder layer names must be unique. — [Gelato Developers: Create product from template](https://developers.gelato.com/docs/guides/create-product-from-template/); [Gelato Support](https://support.gelato.com/en/articles/8996064-creating-products-via-api-from-template)
- Gelato products pushed to Etsy can land as Drafts that the seller then publishes (third-party guide, possibly outdated). — [ecommerce-platforms: Gelato to Etsy](https://ecommerce-platforms.com/articles/how-to-upload-products-from-gelato-to-etsy)

### Inferences
- Owner's one-time steps for the Printify route: (1) create a Printify account; (2) add a payment card; (3) connect the Etsy shop "TichnunPlus" in Printify (OAuth approval inside Etsy); (4) generate a Printify Personal Access Token and give it to the agent; (5) in Etsy Shop Manager, check that the production partner is listed (Printify normally sets this up, but the owner should confirm); (6) set shop return/shipping policies. After that, agents can handle design → upload → product → publish, and also order monitoring via webhooks or polling. The existing Etsy Open API v3 key can then be used to edit tags, titles and descriptions after publishing.
- The rate limits are far above what a small shop needs (200 publishes per 30 min).
- Because of Etsy's Oct 2026 rule, each listing should carry real per-item human input. For example, the owner briefly approves each design batch. The pipeline should not mass-generate hundreds of listings.

### Gaps
- Printify token expiry and scopes were not verified (docs fetch blocked). Personal access tokens are generally long-lived, but this is unverified.
- Whether Printful's v1 sync API can create products in an Etsy-connected store was not confirmed.

## 3. Unit economics: base costs, shipping, Etsy fees, margins

### Takeaway
At realistic Etsy prices with free shipping built in, net profit is about $4–7 per tee and $3–6 per mug, with posters and totes in a similar range. Reaching $1,000 profit therefore takes roughly 150–250 orders. For a new 2-review shop with no ads or social, 30–90 days is very unlikely to produce that volume.

### Cited Findings
- Printify base prices: Gildan 5000 $8.80 (from $5.92 with Premium); Bella+Canvas 3001 $10.98 ($8.77 Premium). — [Printify blog: cheap custom shirts / best POD tees](https://printify.com/blog/best-print-on-demand-t-shirts); [Printify catalog page](https://printify.com/dad-shirts). Third-party 2026: BC 3001 $11.69 Free / $9.34 Premium. — [ecommerceceo Printify pricing 2026](https://www.ecommerceceo.com/printify-pricing/)
- 11oz mug: from $4.93 ($3.68 Premium) on the Printify catalog. US shipping under Printify Choice: $5.49 first item, $2.99 each additional. — [Printify Choice shipping rates](https://printify.com/shipping-rates/printify-choice/); [podvector mug breakdown](https://podvector.ai/articles/printify/costs-and-charges/printify-mug-base-cost-full-breakdown-for-pod-sellers)
- Third-party US shipping range: shirts about $3.99–7.99 for the first item. — [podvector (third-party)](https://podvector.ai/articles/other/uncategorized/printify-prices-full-breakdown-for-pod-sellers)
- Etsy fees: $0.20 listing fee (4-month renewal), 6.5% transaction fee on the full order total including shipping. — [Etsy Help: fees](https://help.etsy.com/hc/en-us/articles/115014483627-); [crosslist 2026](https://crosslist.com/blog/etsy-review)
- Etsy Payments processing fee for Israel: 4.5% + 2 ILS per order. — [Etsy Help fee table](https://help.etsy.com/hc/articles/115015628847)
- Printful's Etsy examples: about $3.65 net on a $20 Gildan 5000 and about $5.73 net on a $25 BC 3001, after production, shipping and Etsy fees. "Typical net profits ranging from $3 to $8 per shirt"; realistic margin 20–30%. — [Printful: is Etsy POD profitable](https://www.printful.com/ca/blog/is-etsy-print-on-demand-profitable); [Printful: how much money can custom t-shirts make](https://www.printful.com/blog/how-much-money-can-custom-t-shirts-make)
- Printify unit economics: about $12.12 contribution on a $25 shirt before shipping. "Once you absorb even a modest $5 to $7 shipping charge, you're often sitting under $5 in real profit." — [Printify knowledge hub: POD unit economics](https://printify.com/knowledge-hub/pod-product-unit-economics/)
- PrintKK: $7.17 profit on a $24.99 shirt, falling to $4.67 with ad cost per sale. — [PrintKK Etsy profit calculator](https://www.printkk.com/blog/articles/etsy-profit-calculator)
- Etsy Offsite Ads are mandatory for shops above $10k/year and otherwise opt-in. A 12–15% fee on attributed sales (not verified in this session; from general knowledge, flagged).

### Inferences (worked example, US buyer, Printify, free-shipping pricing)
- Tee at $27 with free shipping: base about $11 + shipping about $4.75 = $15.75. Etsy fees: 6.5% ($1.76) + 4.5% ($1.22) + 2 ILS (about $0.55) + listing ($0.20) = about $3.73. Net is about **$7.50**, or about $5 before card-FX costs if the base cost is higher.
- Mug at $19 with free shipping: about $4.93 + $5.49 = $10.42. Fees about $2.85. Net about **$5.70**.
- **$1,000 profit needs about 150–200 orders.** Over 30 days that is 5–7 orders per day; over 90 days, about 2 per day.
- Shipping to Israel or elsewhere outside the US/EU costs more and is slower, so set shipping profiles per region or limit listings to US/EU/UK.

### Gaps
- Exact live Printify shipping rates for tees and posters, and worldwide (non-US) rates, were not fetched.
- Tote-bag and poster base prices were not retrieved with sources. From general knowledge, totes run about $10–15 and posters about $6–12 base, but these figures are unsourced.

## 4. Etsy policy: production partners, AI, creativity standards, IP

### Takeaway
Etsy permits POD when the seller designs the item and lists the production partner. However, the Oct 22, 2026 Creativity Standards / AI update explicitly bans "mass-automated generation of listings or products through scripts or other automated processes without individualized human oversight." Listings also need a "human involvement" label, AI disclosure where AI was used, and either one real unedited photo or the POD mockup exception. An unattended agent pipeline is a real policy risk. Trademark and IP takedowns are a further risk in Jewish, holiday and occupation niches.

### Cited Findings
- Etsy Seller Handbook (Oct 2026): every item must reflect "direct, individual human prompting, curation, and creative input." "Mass-automated generation of listings or products through scripts or other automated processes without individualized human oversight is prohibited." — [Etsy Seller Handbook: What is Etsy's stance on AI creations?](https://www.etsy.com/seller-handbook/article/1275449912004); [listinglab (Oct 2026)](https://listinglab.pro/blog/etsy-ai-rules-october-2026); [podbul AI update 2026](https://podbul.com/en/etsy-ai-update-2026-what-changed-for-print-on-demand-sellers/)
- Digital Commerce 360 (Oct 26, 2026): Etsy "explicitly prohibiting entirely bot-generated content and mass-automated creation of products or listings without individual human creative input and oversight." AI-generated functional guides (patterns, recipes) are banned outright (excerpt). — [Digital Commerce 360](https://digitalcommerce360.com/2026/10/26/etsy-ai-policy)
- The update requires at least one unedited photo of the real item. Etsy has a POD exception that lets an authorized mockup replace it, under two conditions. — [valueaddedresource](https://www.valueaddedresource.net/etsy-bans-ai-patterns/); [Printful blog: Etsy AI policy](https://www.printful.com/blog/etsy-ai-policy)
- Removed listings can be appealed via Shop Manager → Policy Violations. Repeat violations can lead to shop removal. — [listez (Oct 2026)](https://listez.app/blog/etsy-ai-rules-october-2026)
- Creativity Standards: sellers must classify items with labels showing the level of "human involvement." The 2024 categories were made by seller / designed by seller / handpicked / sourced by seller, and the wording was later revised. — [Etsy Creativity Standards](https://etsy.com/legal/creativity); [TechCrunch Jul 2024](https://techcrunch.com/2024/07/09/etsy-new-seller-policy-2024-generative-ai); [Tom's Hardware](https://www.tomshardware.com/3d-printing/etsy-cracks-down-on-3d-printed-products-new-rules-exclude-many-3d-printed-items-from-listings)
- Production partners must be listed in shop settings and linked to listings. The partner cannot be the creator of the item. Printify allows a generic buyer-facing name such as "A print shop." Undisclosed partners or designs not your own can lead to removal or suspension. — [Etsy Help: production partners](https://help.etsy.com/hc/articles/360000336547); [Printify Help: Etsy Creative Standards](https://help.printify.com/hc/en-us/articles/4578896595345-What-should-I-keep-in-mind-when-selling-on-Etsy); [FinerWorks](https://support.finerworks.com/news/understanding-etsys-rules-for-print-on-demand-sellers/)
- Traditional dropshipping is generally not allowed. POD with a production partner is allowed when the artwork is the seller's own. — [Gelato Etsy POD guide 2026](https://www.gelato.com/blog/etsy-print-on-demand-guide-2026); [listadum](https://www.listadum.com/blog/understanding-etsys-rules-for-print-on-demand-sellers)

### Inferences
- Typographic designs made from code/vector (not generative-AI images) are arguably "designed by seller" with tool assistance. Whether this counts as "AI use" requiring disclosure is ambiguous. The safe course is to disclose "designed with digital/AI-assisted tools" and keep the owner in a per-listing approval loop, for example a weekly batch review.
- Volume should stay modest (for example, 1–3 listings per day, each with distinct design input) to avoid looking like mass automation.
- IP: avoid trademarked phrases, brand names, sports teams and song lyrics. Generic Hebrew words such as "Shalom" are not trademarks, but specific phrases may be. Agents should check the USPTO (TESS) for every slogan. Trademark/IP takedowns are a known POD shop-killer, but no 2026 Etsy statistic was found.

### Gaps
- The exact two conditions of the POD mockup exception were not retrieved (Printful page fetch blocked).
- Etsy's current enforcement rate for IP or automation violations was not found.

## 5. Demand evidence for typographic niches (Hebrew/Jewish/Israel, occupation/funny), and realistic first-sale timelines

### Takeaway
Hebrew and Jewish apparel and gifts is a real but modest, crowded niche. Established specialist shops show only about 250–2,400 lifetime sales over 5–12 years. Some of the strongest sellers personalize or embroider, not just print plain typography. No 2025–2026 data shows a new no-ads POD shop reaching 150+ orders in 90 days. Vendor guidance itself recommends 50–100 listings in the first 90 days to find one "winner."

### Cited Findings
- Jewears (personalized Hebrew/Jewish print and embroidery apparel): about 1,481 sales since 2016. — [Etsy: Jewears](https://www.etsy.com/shop/Jewears)
- TheVerseShop (Jewish wall art/gifts): about 2,373 sales since 2019. — [Etsy: TheVerseShop](https://www.etsy.com/shop/TheVerseShop)
- ModJewishPrintables: about 1,652 sales since 2014. HappyHebrewGirl (holiday gifts/apparel): about 250 sales since 2021. — [Etsy: ModJewishPrintables](https://www.etsy.com/shop/ModJewishPrintables)
- Other Jewish typography shops exist (Chagify, JewishTogether, SimchaShop, threadsofjudaism, InkTimeDesign, WordplayGraphics), which signals competition. — [Etsy: Chagify](https://www.etsy.com/uk/shop/Chagify); [Etsy: JewishTogether](https://www.etsy.com/shop/JewishTogether); [Etsy: threadsofjudaism](https://www.etsy.com/shop/threadsofjudaism/)
- Hey Alma (Jewish media brand) sells a Hebrew Name Tee at $31.99 and Hebrew Name / holiday mugs at $21.99, a useful price anchor. — [Bonfire: Hey Alma merch](https://www.bonfire.com/store/hey-almas-merch-store/)
- Vendor guidance: "50 to 100 listings in their first 90 days to find their 'winner'"; 1–3 focused listings per day. — [Printify: 90-day Etsy profit sprint](https://printify.com/knowledge-hub/the-90-day-etsy-profit-sprint/); [Printify: first 30 days as an Etsy POD seller](https://printify.com/blog/first-30-days-as-an-etsy-pod-seller/)
- First-sale timing: vendor guides say anywhere from days to months. Gelato claims new POD sellers "often report a first sale within days" (vendor, optimistic). An old (2013) Etsy forum comment says the average first sale takes 3 months (outdated, anecdotal). — [Gelato Etsy POD guide](https://www.gelato.com/blog/etsy-print-on-demand-guide-2026); [PrintKK: first sale](https://www.printkk.com/blog/articles/how-to-get-your-first-sale-on-etsy); [Etsy Community thread](https://community.etsy.com/t5/New-On-Etsy/First-Sale/td-p/54555573)
- A Dec 2025 YouTube case (mugs, new shop) claims about £1,581 revenue in 30 days, or "just over $2,000" in 90 days. The numbers are internally inconsistent and the case is anecdotal, and this is revenue, not profit. — [lilys.ai transcript summary](https://lilys.ai/ja/notes/etsy-print-on-demand-20251207/etsy-mugs-90-day-hustle)
- Promotional success stories (for example, an Etsy POD shop at $560K, Printify seller stories) are survivor-biased multi-year cases. — [DollarSprout](https://dollarsprout.com/?p=74284); [Printify success stories](https://printify.com/blog/how-terra-dime-found-success-on-etsy/)
- Ads are optional, but vendors suggest $1–2/day Etsy Ads to speed up early visibility. — [PrintKK](https://www.printkk.com/blog/articles/how-to-get-your-first-sale-on-etsy)

### Inferences
- If the anecdotal Dec 2025 case is taken at face value (about $2,000 revenue in 90 days), a 25–30% margin implies only about $500–600 profit. Even that outlier case would miss a $1,000 profit target.
- The base case for a new POD shop with no ads, no social and only 2 reviews is about 0–20 orders in the first 90 days, or roughly $0–150 profit. That is an inference from the low lifetime sales of niche incumbents and vendor advice to expect a long "find the winner" phase; no rigorous failure-rate statistic was found.
- Seasonality helps: Hanukkah (Dec 2026) is already underway or imminent, and Q4 shipping cutoffs are close, so it is too late for the 2026 holiday wave. Passover (spring 2027) and Rosh Hashanah (Sep 2027) are the next windows, and listings need weeks to months of indexing beforehand.
- Hebrew personalization ("your name in Hebrew") is the best-differentiated typographic angle, but it requires per-order personalization handling (manual or agent-driven order editing before production). That adds operational load and Printify order-API work.

### Gaps
- No Etsy search-volume data (eRank/Marmalead) was retrieved for "hebrew name shirt", "shalom mug", "jewish teacher shirt" and similar terms.
- No credible failure-rate statistic for new POD shops was found. Figures like "90% fail" circulate without sources.
- Reddit r/EtsySellers and r/printondemand threads did not surface in search, so no Reddit numbers are included.

## 6. Customer service burden: returns, misprints, delays

### Takeaway
Printify and Printful reprint or refund for production or shipping faults when the seller files a claim with photo proof within about 30 days of delivery. Buyer "change of mind" returns and wrong addresses are at the seller's cost. All buyer contact still goes through the seller's Etsy inbox, so "minimal messages" is achievable only if an agent drafts replies and files claims, or the owner accepts a few interactions per month.

### Cited Findings
- Printify: a free reprint or refund for production or fulfillment faults reported within 30 days of delivery, with photo proof, filed from the Orders page. The seller covers wrong-address and change-of-mind cases. Undelivered items must be reported within 1 week after the 30-day (US/EU) or 45-day (international) delivery window. — [Printify Help: refunds and returns](https://help.printify.com/hc/en-us/articles/4483630299025); [Printify Help: when is a product eligible for a reprint](https://help.printify.com/hc/en-us/articles/4483625769105); [Printify Merchant Protection](https://printify.com/merchant-protection/)
- Printful runs a similar quality-issue vs change-of-mind policy, plus a separate damaged-in-mail process. — [Printful Help: returns for quality issues vs change of mind](https://help.printful.com/hc/en-us/articles/360014006840-How-are-returns-handled-for-quality-issues-vs-customer-change-of-mind); [Printful Help: damaged in the mail](https://help.printful.com/hc/en-us/articles/360014006800-What-if-the-order-gets-damaged-in-the-mail)
- Printify publishes reprint/refund reason codes for providers. — [Printify reason codes](https://printify.com/print-providers/reason-codes/)

### Inferences
- Set the Etsy shop policy to "no returns/exchanges except defects", which is common for POD. An agent can watch Etsy conversations and Printify orders through the APIs, draft replies and file Printify claims. Etsy messages may still need human sending, since Etsy Open API v3 has no public endpoint for buyer messaging (from general knowledge; unverified here).
- Etsy case or dispute handling and processing-time expectations stay with the seller account. Late shipments hurt the shop's star-seller and search standing.

### Gaps
- How Etsy buyer cases interact with Printify's 30-day claim window was not documented in any source found.
- Defect or misprint rates by provider were not found.
