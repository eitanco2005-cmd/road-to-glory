# Other Evidence-Backed Models for a First $1,000 Profit (Beyond Templates, Shopify/POD/KDP)

Research notes, December 2026. Context: an owner in Israel who does one-time setup only, with no outreach, social media, ads or ongoing customer communication. Research limits: dev.to, help.fiverr.com and docs.lemonsqueezy.com could not be fetched in this session (network-blocked), so claims from those sites come from search-result snippets only and are marked that way. Most revenue figures below are self-reported by sellers or published by vendors.

## 1. Personalized digital products on Etsy, with AI doing the customization

### Takeaway
This is the strongest fit for "something buyers can't easily get free," and Etsy is open to Israeli sellers. The evidence on demand is thin, though. The one concrete revenue story (personalized picture books, $12K/month) was driven by Facebook ads, not Etsy's own search traffic. Personalization also creates proofing and messaging work, which clashes with the "no customer communication" constraint.

### Cited Findings
- **Israel eligibility:** Etsy's help center lists Israel as a country where Etsy Payments is available. Israeli sellers don't need Payoneer (Israel has no asterisk). PayPal is not available to Israeli sellers enrolled in Etsy Payments. One help table lists Israel's processing fee as 4.5% + 2 ILS. — [Etsy Help: Countries Eligible for Etsy Payments](https://help.etsy.com/hc/articles/115015710408)
- **Reading personalization by API:** Buyer personalization comes back inside each order transaction's variations array. Orders are read through receipts and their transactions (e.g. GET /shops/{shop_id}/receipts/{receipt_id}/transactions), which needs the `transactions_r` OAuth scope. — [Etsy developer tutorial: personalization endpoint migration](https://developer.etsy.com/documentation/tutorials/personalization/endpoint-migration); [Google Groups Etsy API thread](https://groups.google.com/g/etsy-api-v2/c/GC3SBeN2bds); [packagist Etsy SDK endpoint list](https://packagist.org/packages/christianjbrown/etsy-open-api-sdk)
- **Recent API changes:** Etsy added multiple personalization questions per listing and new question types, plus a listing-level endpoint (GET /v3/application/listings/{listing_id}/personalization). The legacy personalization fields were scheduled for deprecation on April 9, 2026, and integrations shouldn't assume a single "Personalization" property (property_id 54). — [Etsy: Multiple + New Question Type Support](https://developer.etsy.com/documentation/tutorials/personalization/multiple-and-new-question-type-support); [Etsy: Endpoint Migration](https://developer.etsy.com/documentation/tutorials/personalization/endpoint-migration)
- **AI policy:** AI-generated items made from the seller's own prompts are allowed but must be labeled "designed by." AI prompt bundles are banned. — [TechCrunch, July 2024](https://techcrunch.com/2024/07/09/etsy-new-seller-policy-2024-generative-ai); [Etsy Creativity Standards](https://etsy.com/legal/creativity)
- **October 22, 2026 update:** Etsy banned AI-generated functional guides (patterns, recipes, instructions). AI disclosure is still required, and Etsy says it will flag AI-generated images it detects during listing. — [Digital Commerce 360, Oct 26, 2026](https://digitalcommerce360.com/2026/10/26/etsy-ai-policy)
- **Hebrew/Judaica market signals:** TheVerseShop (Judaica instant downloads) shows about 2,373 sales since 2019. StudioShoshan shows 147 sales since 2022, and LindiDesigns 18 sales since 2016. Custom ketubah sellers usually send a digital proof before production, and one recommends the couple's rabbi or officiant check it for accuracy. — [Etsy: TheVerseShop](https://www.etsy.com/shop/TheVerseShop); [Etsy: StudioShoshan](https://www.etsy.com/shop/StudioShoshan); [Etsy: LindiDesigns](https://www.etsy.com/shop/LindiDesigns); [Etsy: jerise](https://www.etsy.com/shop/jerise); [Ketubah.com ordering](https://ketubah.com/ordering)
- **Personalized kids' books:** Selfarama, a personalized picture-book business selling mainly to American grandparents, reported $12K revenue in one month (Starter Story, Nov 2024). It used Facebook ads and a custom web app, not Etsy organic traffic. — [Starter Story: Selfarama](https://www.starterstory.com/stories/selfarama)
- **Kids' book pricing:** One Etsy listing for a custom AI photo storybook was priced at $44.99 (marked down from $59.99), and some shops require a photo of the child. A Product Hunt maker described personalized books as typically $30+ and slow to ship. — [Etsy listing](https://www.etsy.com/listing/1802166866); [Product Hunt: aistorybookmaker](https://www.producthunt.com/posts/aistorybookmaker)
- **Earnings claims to discount:** Course sellers' revenue claims (e.g. "5,000 books/year for £125,000") are marketing copy, not evidence. — [Stan Store course page](https://stan.store/iamjoannem/p/the-ai-storybook-business)

### Inferences
- **What to automate:** The technical loop can be automated: poll receipts, read the personalization text, generate the file, and deliver it.
- **Digital delivery is the weak point:** Etsy's instant-download files are the same for every buyer. A personalized digital item has to be sent afterwards as a file attached to the Etsy conversation or via a link, and that step may need manual action or a tool outside the public API. This needs checking.
- **Hebrew spelling is a risk:** Errors on names and ketubah text are serious, and sellers normally proof with buyers. Removing the proof step raises the risk of refunds and bad reviews.
- **Best fits:** Lower-stakes items suit this model better, e.g. Hebrew name art for nurseries, bar/bat mitzvah signs and custom maps.
- **Messages are hard to avoid:** Etsy buyers expect replies, so "no customer communication" probably isn't achievable. An AI could draft or answer messages if a messaging route exists, but the public Etsy API's messaging support is unconfirmed.
- **Rough math:** At about $15–45 per order, $1,000 profit needs roughly 30–80 orders. That is plausible in 90 days only if listings rank in Etsy search, and new shops usually rank slowly.

### Gaps
- No Etsy-wide demand data, such as search volume for "Hebrew name art" or "custom ketubah printable" (would need eRank/Marmalead).
- Unconfirmed whether the Etsy v3 API can deliver a per-buyer digital file or send buyer messages.
- No source on buyers' turnaround expectations for personalized digital items. Listings commonly state 1–3 days, but I couldn't verify that.
- No verified revenue for an Etsy-native AI-personalized shop.

## 2. Selling software (browser extensions, WordPress plugins, Framer/Figma/Notion templates, Shopify apps, Gumroad/Lemon Squeezy)

### Takeaway
Software marketplaces do bring built-in traffic, but documented results for small developers are mostly tens to low hundreds of dollars a month. Reaching $1,000 profit in 90 days is an outlier result. Framer's marketplace (100% of template revenue goes to the creator) is the most generous outlet in this group. Lemon Squeezy is shutting down, so it shouldn't be used as the payment processor.

### Cited Findings
- **Chrome Web Store eligibility and fee:** Israel is on Google's list of countries where Chrome Web Store developer registration is available. The registration fee is one-time; $5 was the last confirmed amount (2020). — [Chrome developer docs: Register](https://developer.chrome.com/docs/webstore/register); [Chromium Blog 2020](https://blog.chromium.org/2020/03/new-developer-dashboard-and.html?m=0)
- **ExtensionPay (payments for extensions):** The founder's updates put platform-wide totals at about $12K, then over $20K, in cumulative developer payments, with platform revenue around $150–220/month. That implies modest earnings per developer. — [Indie Hackers: ExtensionPay](https://www.indiehackers.com/product/extensionpay); [IH: 25,000 payments](https://www.indiehackers.com/product/extensionpay/25000-payments-in-browser-extensions--MvJwDXPIrwfoFTC2Az4)
- **Real-numbers report (snippet only, page blocked):** A developer with a portfolio of 38 extensions, 5 of them freemium on ExtensionPay, reported $31.03 MRR and $165.47 lifetime net revenue as of July 2026. — [dev.to: Real numbers freemium Chrome extension](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga)
- **Outlier claim (snippet only, unverified):** One dev.to post claims $4,200/month from 8,000 paying users at $4.99. — [dev.to 2026 guide](https://dev.to/_6638a39c349d7e9c85ee20/how-to-make-money-with-chrome-extensions-in-2026-complete-guide-3ae3)
- **Framer:** Creators keep 100% of paid template sales on the Marketplace. Template remix links earn a 50% commission for 12 months on paid Framer subscriptions; plugins, components and vectors don't earn affiliate income. Framer says it paid creators $537K in one month and $6.5M in 2025 (unverified). — [Framer Help: How the Creator Program works](https://www.framer.com/help/articles/how-the-creator-program-works/); [Framer Creators](https://framer.com/creators)
- **Framer creator experience:** One creator's diary of their first three months on the Framer Marketplace exists; I didn't verify its figures. — [Framer community post](https://www.framer.com/community/posts/K43h1XBVuYQ3pCnpYpQFcN/)
- **WordPress plugins:** Freemius says makers on its platform average $43K/year (2024; a vendor average, not a first-year figure). Its curated case studies include $7K/month and $9K in a first month, but these are cherry-picked. — [Freemius 2024 year in review](https://freemius.com/blog/?p=21505); [Freemius customers](https://freemius.com/wordpress/customers/); [Freemius tag page (Pootle)](https://freemius.com/blog/tag/wordpress-plugin/page/2)
- **Shopify App Store payouts:** Partner payouts are monthly, in USD (conversion fees are the partner's responsibility), and methods vary by region (PayPal, local bank, wire). Shopify has a Hebrew-language Partner help center, but I found no Israel-specific rule. — [Shopify: Getting paid](https://help.shopify.com/en/partners/partner-program/getting-paid); [Shopify payout methods](https://www.shopify.com/partners/blog/payout-methods); [Hebrew help](https://help.shopify.com/he/partners/partner-program/getting-paid)
- **Lemon Squeezy is shutting down:** New store sign-ups closed in November 2026, and payment processing stops March 31, 2027. Stripe Managed Payments is the migration path, but it is only available in some countries. One commentary says 82 of Lemon Squeezy's 119 bank-payout countries aren't covered by Managed Payments. — [checkoutpage.com](https://checkoutpage.com/blog/lemon-squeezy-shutting-down); [mjtsai.com, Nov 19 2026](https://mjtsai.com/blog/2026/11/19/lemon-squeezy-shutting-down/); [Lemon Squeezy 2026 update](https://www.lemonsqueezy.com/blog/2026-update); [devtoolpicks](https://devtoolpicks.com/blog/lemon-squeezy-to-stripe-managed-payments-what-you-lose)
- **Gumroad:** Its payouts help page exists, but I couldn't confirm Israel coverage. A third-party source says Gumroad doesn't pay out to Payoneer or Wise. — [Gumroad: Getting paid](https://gumroad.com/help/article/13-getting-paid); [Gumroad: Payoneer](https://gumroad.com/help/article/223-payoneer-and-gumroad)

### Inferences
- **Shopify apps don't fit:** Merchants expect support, reviews depend on responsiveness, and Shopify's app review process is demanding.
- **Chrome extensions:** Technically feasible for an AI team, but the evidence points to small revenue in the first 90 days.
- **Framer templates:** Likely the best software-marketplace bet for built-in traffic with zero support. It is still a "template" business, which overlaps with a model covered elsewhere.
- **WordPress plugins:** WordPress.org review and support forums create an expectation of ongoing support. Freemium plugins usually need months to build up installs.

### Gaps
- Israel payout coverage for Gumroad, Framer, Figma Community paid files and Notion Marketplace is unconfirmed; the official pages weren't reachable or didn't say.
- Stripe Managed Payments' country list wasn't checked.
- No independent first-90-days revenue data for Framer templates or Shopify apps.

## 3. Micro-SaaS / APIs on RapidAPI and similar marketplaces

### Takeaway
RapidAPI's official fee is 20%, with monthly payouts via PayPal. Reported small-provider income is roughly $0 for the first weeks, then about $200–300/month at best, so $1,000 profit in 30–90 days is unlikely.

### Cited Findings
- **Fees and payouts:** RapidAPI takes a flat 20% marketplace fee (a $10 plan pays the provider $8), and pays providers via PayPal after a 30-day period. — [RapidAPI docs: Payouts and Finance](https://docs.rapidapi.com/docs/payouts-and-finance)
- **Conflicting fee claims:** Third-party sources cite 25%, and one provider says they effectively receive about 75%. — [Geekflare](https://geekflare.com/guides/sell-apis/); [dev.to: honest economics (snippet)](https://dev.to/donnyautomation/the-honest-economics-of-selling-apis-on-rapidapi-from-a-live-portfolio-13k0)
- **Small-provider anecdotes:** One provider reports $200–300/month. Another had $0 for 8 weeks before eventually getting "consistent" revenue from 51 APIs (no dollar figure given). — [Latenode community](https://community.latenode.com/t/individual-developers-earning-revenue-through-rapidapi-platform/26534); [dev.to: 51 RapidAPI listings (snippet)](https://dev.to/miccho27/from-0-to-consistent-api-revenue-what-actually-changed-after-51-rapidapi-listings-nii)
- **Selected success story:** RapidAPI's own showcase features a developer who made "five figures" (time frame unspecified). — [RapidAPI story: Aimad](https://rapidapi.com/developers/stories/aimad)
- **Not passive:** Community commentary says APIs need ongoing maintenance in response to user feedback. — [Latenode community](https://community.latenode.com/t/individual-developers-earning-revenue-through-rapidapi-marketplace/36813)

### Inferences
- **Fit with constraints:** Few customer interactions and fully automated delivery match the constraints well, but income is slow and small. PayPal payout works for Israeli residents in general, but confirm it for RapidAPI.

### Gaps
- No aggregate data on provider earnings.
- Israel-specific provider eligibility on RapidAPI is unverified.

## 4. AI-delivered productized services on Fiverr/Upwork

### Takeaway
Fiverr allows AI-assisted work, but its rules assume a seller who communicates with buyers and refines output for each client. Mass-producing the same AI deliverable is discouraged. Fiverr is the most open of these platforms, but the order-messaging workload conflicts directly with the owner's constraints.

### Cited Findings
- **Fiverr AI rules (from help-center snippets; page blocked):** Sellers don't have to disclose AI tools in gig descriptions, but buyers who object to AI should say so. AI output must be meaningfully refined for the client. Reusing or mass-producing the same AI deliverable for multiple buyers is not acceptable. Deepfakes and impersonation are prohibited. Sellers must own the rights to what they deliver. — [Fiverr: Using AI on Fiverr](https://help.fiverr.com/hc/en-us/articles/37333301560593-Using-AI-on-Fiverr-Guidelines-for-freelancers-and-clients); [Fiverr: Community Standards – AI-generated content](https://help.fiverr.com/hc/en-us/articles/37333179414289-Community-Standards-AI-generated-content)
- **Existing supply:** Fiverr already has gigs for AI-illustrated personalized children's books, which suggests competition. — [Fiverr gig example](https://fiverr.com/jerryad2supply/create-a-personalized-ai-illustrated-children-storybook)

### Inferences
- **Mostly blocked:** Fiverr and Upwork are effectively blocked by the "no ongoing customer communication" rule. Buyers message, request revisions, and ratings depend on response time.
- **Identity checks:** An AI agent running the account also raises Terms-of-Service and identity-verification problems; account holders are expected to be the person doing the work.
- **Location:** Fiverr is an Israeli company, so Israel itself is not a barrier.

### Gaps
- I found no official Upwork policy on fully AI-delivered work.
- Fiverr's response-rate requirements for 2026 weren't found.

## 5. Other ideas, and what's blocked

### Takeaway
I found no high-evidence model that reaches $1,000 profit in 30–90 days with zero communication. Affiliate and SEO content sites are slow (typically 6–12+ months to rank). That general knowledge is not sourced in this round, so treat it as an inference. The constraints rule out most service and support-heavy software models.

### Cited Findings
- **Ads drove the best result:** The best-documented personalized-product business (Selfarama, $12K/month) relied on paid Facebook ads plus a custom web app, which this owner's "no ads" constraint excludes. — [Starter Story: Selfarama](https://www.starterstory.com/stories/selfarama)

### Inferences
- **Fit with the constraints, best to worst:**
  - **(a) Etsy AI-personalized digital art (Hebrew/Judaica niche):** best traffic and willingness to pay. The open risks are message and delivery handling plus Hebrew accuracy.
  - **(b) Framer marketplace templates:** zero support, 100% revenue share.
  - **(c) RapidAPI / Chrome extensions:** automated, but income is small and slow.
  - **Blocked or poor fit:** Fiverr/Upwork services, Shopify apps and WordPress plugins (support expectations), and Lemon Squeezy (shutting down).
- **One-time owner steps:**
  - **Etsy:** open the shop with ID and bank details, then create an Etsy developer app with OAuth consent.
  - **Chrome:** register a Chrome Web Store developer account and pay the fee.
  - **RapidAPI:** set up a PayPal account.
  - **Framer:** create the creator account and payout setup.
  - **Taxes:** Israeli tax registration (osek patur/murshe) is likely needed but wasn't researched here.

### Gaps
- Not researched: affiliate-site timelines, Israeli tax registration needs, and newer agent marketplaces (e.g. GPT stores, MCP marketplaces) with monetization data.
