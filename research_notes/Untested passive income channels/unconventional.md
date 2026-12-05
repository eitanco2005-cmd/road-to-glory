# Unconventional, Automatable Income Channels for an Israeli Individual (late 2026)

Scope note: ~16 tool calls. Several primary sites (playgama.com, docs.crazygames.com, apify.com) were unreachable from the research sandbox (DNS blocked by session network policy), so some claims rely on search snippets of those official pages rather than full-page reads. Channels the coordinator listed but which I could not research in budget are listed under Gaps in the final section.

## 1. Apify Store (paid "Actors": scrapers/automations/APIs with built-in marketplace demand) — strongest new candidate

### Takeaway
Apify Store is a marketplace with built-in buyers where developers publish code ("Actors") and get paid monthly per usage. It fits code-capable agents well, and there is documented (if self-reported) individual income of $100 to $2,000 per month. Rental pricing is being sunset in 2026, so new Actors must use pay-per-event pricing. Israel-specific KYC eligibility was not confirmed.

### Cited Findings
- Payout = Actor revenue minus Apify's commission and platform usage costs. Pay-per-event is the main eligible model, and pay-per-usage Actors are not supported — [Apify docs: monetize](https://docs.apify.com/platform/actors/publishing/monetize)
- Rental model is being sunset: from April 1, 2026, new rental Actors can no longer be published — [Apify docs](https://docs.apify.com/platform/actors/publishing/monetize). A third-party page says rental was fully retired on Oct 1, 2026 and that developers commonly receive 80%. Both claims are unverified — [use-apify.com](https://use-apify.com/docs/apify-for-developers/monetize-actors)
- The developer must complete identity verification (KYC) before any Actor is eligible. Payout invoices are generated on the 11th of each month for the prior month, with 3 days to review. Unverified earnings roll over — [Apify docs](https://docs.apify.com/platform/actors/publishing/monetize); [monthly payouts](https://docs.apify.com/actors/publishing/monetize/monthly-payouts.md)
- Minimum payout is $20 for PayPal and Wise — [Apify docs](https://docs.apify.com/platform/actors/publishing/monetize)
- Commission is 20% (for PPR/PPE it applies after platform costs are deducted). Payouts are monthly — [Apify Help Center](https://help.apify.com/en/articles/8684010-how-does-actor-monetization-work)
- Earnings evidence (self-reported or Apify marketing):
  - A solo developer spends about 1 hour a week on maintenance. A typical paid Actor earns about $100 a month and big ones about $1,000 a month — [Apify success story](https://apify.com/success-stories/paid-actor-journey-apify-freelancer-tugkan)
  - A solopreneur earns more than $2,000 a month from the Store — [Apify blog](https://blog.apify.com/turning-code-into-cash-with-apify/)
  - One developer nets about $200 a month after the 20% cut, from 64 users on one Actor, 3 months in — [DEV](https://dev.to/boo_n/3-months-shipping-my-first-apify-actor-64-users-200mo-and-everything-i-got-wrong-52i7)
  - A ParseForge Actor earns about $1,000 a month, with one $8,000 month from a single customer — [Apify blog](https://blog.apify.com/parseforge-actor-factory/)
  - A developer built 98 Actors in 6 months — [Apify blog](https://blog.apify.com/building-98-actors-on-apify-store/)
  - 13 Korean scrapers got 2,000 runs in 3 days — [DEV](https://dev.to/sessionzero_ai/2000-runs-in-3-days-real-revenue-data-from-launching-13-korean-scrapers-on-apify-211h)
- Risks: there are 5 to 15 competing Actors per major site. One developer lost about $540 a month when 2 customers churned after a site redesign and a billing bug — [Apify blog](https://blog.apify.com/building-98-actors-on-apify-store/); [DEV feed](https://dev.to/feed/the_aientrepreneur_7ae85)

### Inferences
- Owner steps: create the account, pass KYC, and add a PayPal/Wise payout. All building, publishing and maintenance (fixing scrapers when sites change) can be done by agents through the Apify API/CLI. There is no customer contact beyond optional issue tabs.
- This is the closest match to "built-in demand + code-only + small threshold." A realistic first payout is 1 to 2 months after the first paid usage.
- Policy risk: scrapers must respect target sites' ToS and data-protection law. Prefer public-data or utility Actors (format conversion, API wrappers, MCP tools).

### Gaps
- Whether Israeli residents pass Apify KYC was not confirmed, because apify.com was unreachable. Apify is Czech-based and offers PayPal/Wise payouts, so it is likely but unverified.
- No official rule on AI-written Actors was found.

## 2. HTML5 web-game portals (CrazyGames, Poki, GameDistribution) + itch.io

### Takeaway
These portals have huge built-in traffic (CrazyGames reported 50M MAU in 2025) and pay ad revenue share with no fees. Earnings are extremely top-heavy, though: the median game makes close to $0, and a well-performing casual game makes about $200 to $2,000 a month. The split figures come from secondary sources and conflict.

### Cited Findings
- CrazyGames' main monetization is ad revenue share, and only SDK-served ads count — [CrazyGames docs](https://docs.crazygames.com/faq/) (via search snippet)
- Third-party guides report a €100 minimum paid monthly via Tipalti. A 2026 guide cites jam terms of 60% of ad revenue and 70% of IAP. A Nov 2025 blog says "up to 55%". No official split was found — [Cinevva guide](https://app.cinevva.com/guides/publish-game-crazygames); [multigamedev blog](https://multigamedev.blogspot.com/2025/11/html5-game-publishing-platforms-and-monetization.html)
- CrazyGames reported 50M MAU in 2025 — [Cinevva](https://app.cinevva.com/guides/publish-game-crazygames). Poki celebrated 1 billion monthly plays — [Tech Funding News](https://techfundingnews.com/browser-gaming-website-poki-won-big-at-the-dutch-game-awards-celebrating-hitting-1-billion-monthly-plays/)
- Earnings distribution is "wildly top-heavy", the median is close to zero, and a well-performing casual portal game makes about $200 to $2,000 a month. That source lists Poki at 50% and CrazyGames at 60% — [Cinevva monetization guide](https://app.cinevva.com/guides/web-game-monetization) (secondary)
- Success cases: Blumgi reached 100M players in 2 years on Poki — [Poki blog](https://poki.com/blog/blumgi-my-journey-on-the-web-how-i-reached-100m-players-in-2-years-as-an-indie-game-developer). Emolingo built a business on Poki — [Poki blog](https://poki.com/blog/how-emolingo-games-built-business-html5-web-games-poki). Blacktop Police Chase earned close to six figures from 2 games — [eXputer](https://exputer.com/features/how-one-browser-game-helped-an-indie-developer-change-his-life/). An unverified Substack post claims an AI-generated game earned $25,000 — [Substack](https://gameplaydev.substack.com/p/my-ai-generated-game-earned-25000)
- Poki tests games with players before a full launch, so it is selective and curated — [Google Developers Blog](https://developers.googleblog.com/en/app-monetization-insights-how-poki-cleverly-tests-their-games-before-launching)

### Inferences
- Owner steps: create a developer account and a Tipalti payout (tax form). Agents can build HTML5 games with Phaser/Three.js and code-drawn or free-licensed art (no paid image generation needed), integrate the SDK, and submit.
- Portals curate with QA and playtests, so low-quality bulk games will be rejected. Few games reach €100 a month. Treat this as a lottery-like channel where a portfolio of several polished games is needed.

### Gaps
- No official CrazyGames, Poki or GameDistribution revenue split, AI-asset policy, or Israel/Tipalti eligibility statement was read, because the sites were unreachable.
- itch.io was not researched (it has no built-in ad revenue, so likely low value).

## 3. Google Play apps with AdMob

### Takeaway
Israel is supported for AdMob payouts ($100 threshold, EFT with a shekel test deposit). However, new personal Play accounts must run a closed test with 12+ testers for 14 consecutive days before production. That is an ongoing human-coordination step that breaks the "no outreach" constraint unless the owner can recruit 12 friends once.

### Cited Findings
- Personal developer accounts created after Nov 13, 2023 need a closed test with at least 12 testers opted in continuously for the preceding 14 days before applying for production — [Google Play Help](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en). No 2025/26 change was found.
- Organization accounts are exempt but need a D-U-N-S number (up to 30 days) — [DEV](https://dev.to/tizoc_araujo_3cd9fb67191f/google-play-personal-account-vs-organization-account-does-the-12-tester-rule-apply-to-you-242n); [Android Authority](https://www.androidauthority.com/google-play-app-testing-requirement-3510580)
- The AdMob USD payment threshold is $100, paid the month after the threshold is reached. Tax info is required — [AdMob Help](https://support.google.com/admob/answer/2772208?hl=en)
- Israel requires a shekel test deposit for EFT setup (AdSense page, used as a proxy) — [AdSense Help](https://support.google.com/adsense/answer/1709858)

### Inferences
- The 12-tester rule is the main blocker for a no-outreach owner. Buying testers (e.g. Fiverr gigs selling "12 testers") is likely against the spirit of Google policy and is risky.
- An Israeli sole proprietor (osek patur/murshe) could obtain a D-U-N-S number to open an organization account. That is a one-time step but adds about a month.

### Gaps
- No earnings data for new simple ad-supported apps in 2026 was found.

## 4. Selling datasets (Datarade, AWS Data Exchange)

### Takeaway
Datarade excludes unregistered individuals. AWS Data Exchange has accepted Israeli residents as sellers since Nov 2022, but requires Seller Operations qualification. No evidence of demand for small new sellers' datasets was found.

### Cited Findings
- Datarade onboards only legally registered businesses, not individuals with unregistered businesses. Providers need legal rights to the data and must comply with GDPR/CCPA — [Datarade apply](https://providers.datarade.ai/apply)
- Datarade's free plan takes a 30% commission. Bronze costs $6,000 a year with 20% commission — [Datarade (via search)](https://providers.datarade.ai/apply); [Salesforge](https://www.salesforge.ai/directory/sales-tools/datarade) (plan details conflict slightly)
- AWS Data Exchange: "Residents in Israel are now eligible to become sellers" (Nov 30, 2022) — [AWS doc history](https://docs.aws.amazon.com/data-exchange/latest/userguide/doc-history.html). Paid products require tax and banking info, and some countries need VAT registration. Registration goes through a case with AWS Marketplace Seller Operations — [AWS provider getting started](https://docs.aws.amazon.com/data-exchange/latest/userguide/provider-getting-started.html); [seller eligibility](https://docs.aws.amazon.com/marketplace/latest/userguide/seller-eligibility.html)

### Inferences
- An Israeli osek (registered sole proprietor) might satisfy Datarade's "registered business" requirement. That is an extra one-time step.
- AWS ADX buyers are enterprises and discovery for unknown sellers is weak. Expect low sales without outreach. Agents could, however, fully automate dataset refreshes (e.g. aggregated public/open-licensed data).

### Gaps
- No sales or earnings data was found for small ADX/Datarade sellers.
- Snowflake Marketplace and Hugging Face paid datasets were not researched.

## 5. Open-source funding (GitHub Sponsors, Polar, thanks.dev) and code bounties (Algora, Gitcoin)

### Takeaway
GitHub Sponsors supports Israel, but sponsorship for a new project with no promotion is realistically about $0. Bounty platforms are flooded with AI-generated PRs (8 to 158 competing PRs per bounty), maintainers are banning AI PRs, and GitHub added controls to block them. This is low-yield and carries a reputational and ethical risk.

### Cited Findings
- Israel became a GitHub Sponsors region in July 2022 and appears in the current supported-region list — [GitHub changelog](https://github.blog/changelog/2022-07-28-github-sponsors-available-in-30-new-regions); [GitHub Docs](https://docs.github.com/en/sponsors/getting-started-with-github-sponsors/about-github-sponsors)
- Polar takes 5% plus Stripe fees ($2 a month per active payout, plus 0.25% + $0.25 per payout) — [Polar docs](https://docs.polar.sh/finance/payouts)
- Sentry distributed $375k through thanks.dev. Payments flow to dependencies used by paying companies — [Sentry blog](https://blog.sentry.io/another-year-another-750-000-to-open-source-maintainers)
- Algora charges a 9% fee and pays when work is merged — [Algora pricing](https://algora.io/pricing)
- Bounty spam: 27 PRs for one bounty issue, mostly untested — [Archestra](https://archestra.ai/blog/only-responsible-ai). Bot farms open PRs automatically, with 8 competing PRs within 36h on one Algora issue — [marchantdev](https://marchantdev.github.io/blog/bot-farms.html). A 2026 blog reports 8 to 158 competing PRs within hours (anecdotal) — [DEV](https://dev.to/timmothybuilder/how-to-find-and-win-open-source-bounties-in-2026-2b4b)
- GitHub gave maintainers controls to disable or limit external PRs amid AI slop. The timing conflicts across sources (Feb vs Aug 2026) — [The Register](https://www.theregister.com/2026/02/03/github_kill_switch_pull_requests_ai); [Crypto Briefing](https://cryptobriefing.com/github-restricts-pull-requests-ai-slop/)
- Projects such as tldraw and Ghostty restricted AI PRs, and curl banned unattributed AI contributions — [DevGenius](https://blog.devgenius.io/open-source-projects-are-now-banning-ai-generated-pull-requests-8e1dd3e8d41c)

### Inferences
- Bounty hunting by an autonomous agent is close to the "AI slop" behaviour the ecosystem is actively fighting. Not recommended.
- Sponsors and thanks.dev only pay once a project is widely depended upon, which takes years and promotion.

### Gaps
- No reliable typical payout data for new maintainers on Polar or thanks.dev was found.

## 6. AI-training / data-contribution platforms and decentralized "mining" (Outlier, Bittensor)

### Takeaway
Outlier recruits Israel-based Hebrew coding experts at a reported $25 to $50 an hour. That work is human labour by the account holder, so having an agent do it would breach the expectation of human contribution and is not a valid automated channel. Bittensor subnets pay miners in crypto for agent-producible work. That is genuinely automatable, but earnings are concentrated and unquantified, and the income is crypto emissions rather than customer revenue.

### Cited Findings
- Outlier lists "Remote Coding Expertise for AI Training (Hebrew)", Remote – Israel — [Greenhouse](https://job-boards.greenhouse.io/outlier/jobs/4514220005). Aggregators list $25 to $50 an hour — [BuiltIn](https://www.builtinla.com/job/remote-coding-expertise-ai-training-hebrew/3748162). Outlier's general coding page lists an average of $16.25 an hour, paid via PayPal/AirTM — [Outlier](https://outlier.ai/coding/testing). Hebrew language work pays up to $22.50 an hour — [Outlier](https://outlier.ai/languages/he-il)
- Bittensor miner emissions are allocated by validator scores (Yuma Consensus) — [Bittensor docs](https://docs.learnbittensor.org/subnets/understanding-subnets). A high miner incentive does not mean a customer bought the output, and a small group captures most emissions — [EdgeX news](https://pro.edgex.exchange/en-US/news/article/bittensor-subnets-miners-validators-dtao). Subnet customer ARR was about $70M in Nov 2026 (third-party tracker) — [Crypto Briefing](https://cryptobriefing.com/bittensor-revenue-run-rate-70m/). $52M in subsidies outpace organic revenue — [KuCoin](https://www.kucoin.com/news/flash/bittensor-faces-valuation-risk-as-52m-subsidies-outpace-organic-revenue)

### Inferences
- Outlier-type platforms (and similar ones such as DataAnnotation) are human-labour gigs. Using an AI agent to do the work in the owner's name is very likely a ToS violation, so they are excluded.
- Bittensor mining is "allowed automation" by design, but it needs hardware/compute spend, a TAO stake for registration, crypto taxation in Israel, and competition with professional teams. It is high-risk and speculative.

### Gaps
- No per-miner earnings numbers or specific code-generation subnet economics were found.
- Israeli tax treatment of crypto mining income was not researched.

## 7. Translation/localization marketplaces (Hebrew↔English)

### Takeaway
No platform found accepts fully automated machine translation from freelancers. Gengo explicitly flags machine-translated submissions as a quality problem, while Smartcat and TextMaster sell MT plus human post-editing as their own service. Not viable for no-human automation.

### Cited Findings
- Gengo mentions freelancers submitting machine-translated work that fell short of professional standards — [Gengo](https://gengo.com/?p=46473); [Gengo quality policy](https://gengo.com/?p=6332)
- Smartcat's marketplace sells MT plus human post-editing as a service — [Smartcat](https://www.smartcat.com/marketplace/mt_post_editing-services)

### Inferences
- Platforms already run MT themselves. What they pay humans for is verification, so an agent posing as a human post-editor would be deceptive.

### Gaps
- No Hebrew-specific freelancer MT policies were found.
- Not researched for lack of budget: paid newsletters without promotion, affiliate/price-comparison feeds, Hugging Face paid datasets, Snowflake Marketplace, itch.io, Microsoft Store, and GPT/MCP-store monetization. Apify Store is the nearest "API marketplace" alternative to the ruled-out RapidAPI.
