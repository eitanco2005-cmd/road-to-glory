# Web-game portals and app stores as a passive income channel (Israel-based owner, late 2026)

Method note: research date 2026-12-05. The session's network blocked direct page fetches (docs.crazygames.com, app.cinevva.com, dev.to, substack and others did not resolve), so every finding below comes from search-result snippets of the cited pages, not from reading the full pages. Treat exact wording as close but unverified, and re-check official pages before acting. Earnings figures from developers are anecdotal and labelled as such.

## 1. Web game portals (CrazyGames, Poki, GameDistribution, GameMonetize, Y8, Newgrounds, itch.io): terms, Israel eligibility, earnings, AI acceptance

### Takeaway
CrazyGames is the only major portal with open self-serve submission. It accepts developers from anywhere and pays monthly through Tipalti above EUR 100. But new games start in a "Basic Launch" with ads off and earn nothing until they pass performance gates and a second review. Poki is curated and invite-only in practice. Reported per-play earnings are small (about EUR 1.20 per 1,000 plays in one anecdote), and earnings are heavily top-skewed with a near-zero median. Meaningful revenue within 30 to 90 days is possible only for a game that breaks out. For a portfolio of small AI-built games, expect roughly EUR 0 to low hundreds in that window.

### Cited Findings
**CrazyGames**
- Accepts submissions from developers anywhere with no location restrictions. Games are judged on quality, not developer location. — [CrazyGames FAQ](https://docs.crazygames.com/faq/)
- Payouts run monthly through Tipalti. Developers must onboard via the Developer Portal before payment. The payouts page has an FAQ entry for countries Tipalti cannot pay, but the answer was not visible. — [CrazyGames Payouts docs](https://docs.crazygames.com/payouts/); [Tipalti customer story: CrazyGames](https://tipalti.com/resources/customer-stories/crazygames/)
- EUR 100 minimum payout. Smaller balances roll over. Payment goes out monthly, typically by the 10th of the following month (per third-party guide). — [CrazyGames Payouts docs](https://docs.crazygames.com/payouts/); [portalready.world summary](https://portalready.world/portals/crazygames/); [Cinevva guide](https://app.cinevva.com/guides/publish-game-crazygames)
- Payment methods depend on the country: wire, ACH, eCheck, PayPal (third-party). — [Cinevva guide](https://app.cinevva.com/guides/publish-game-crazygames)
- Tipalti claims payments to 200+ countries and territories with sanctions screening (marketing claim). Israel is not explicitly confirmed in any source I could see. — [Tipalti global payments](https://tipalti.com/en-eu/mass-payments/global-payments/)
- The revenue split is not published in the main docs. Terms for a 2026 GameMaker web jam gave developers 60% of ad revenue and 70% of in-game purchase revenue. Another third-party table says 70%/80%, so the figures conflict. — [Cinevva guide](https://app.cinevva.com/guides/publish-game-crazygames); [Playgama comparison](https://playgama.com/blog/business-faqs/poki-vs-crazygames-vs-gamedistribution-revenue-share/)
- Developer terms (Aug 2025) say compensation is calculated monthly from traffic and in-game ad performance. Opting into time-based exclusivity adds 50% to compensation for two months after Full Launch. — [CrazyGames developer terms 2025-08-18](https://files.crazygames.com/documents/developer_terms_20250818.pdf), as summarized in [Contra post](https://contra.com/community/2BRsL3Yo-estimating-crazy-games-revenue-with-a-web-first)
- Games start in a limited "Basic Launch" with ads off. They move to "Full Launch" (SDK required, ads on) only if they perform well and pass another review. — [Contra post citing developer FAQ](https://contra.com/community/2BRsL3Yo-estimating-crazy-games-revenue-with-a-web-first); [Playgama FAQ](https://playgama.com/blog/business-faqs/what-is-the-crazygames-policy-on-publishing-ai-generated-gam/)
- Gameplay requirements include a ban on cross-promotion of external or internal games/platforms. — [CrazyGames gameplay requirements](https://docs.crazygames.com/requirements/gameplay/)
- AI content: CrazyGames' public docs list no specific rule on AI-generated content and no disclosure requirement (third-party reading). AI games must pass the same QA and Basic Launch performance gates. — [Playgama: CrazyGames AI policy](https://playgama.com/blog/business-faqs/what-is-the-crazygames-policy-on-publishing-ai-generated-gam/); [Playgama](https://playgama.com/blog/?p=15221)
- ANECDOTAL: one developer reported about EUR 1.20 per 1,000 plays across eight older CrazyGames games. — [Contra post](https://contra.com/community/2BRsL3Yo-estimating-crazy-games-revenue-with-a-web-first)
- Third-party estimate: a well-performing casual game on a major portal clears about $200 to $2,000/month through revenue share. The earnings distribution is "wildly top-heavy" and "the median is close to zero." — [Cinevva web game monetization guide](https://app.cinevva.com/guides/web-game-monetization)
- ANECDOTAL (unverified headline): a post titled "my AI-generated game earned $25,000" exists. Full content could not be fetched, so platform and timeline are unknown. — [gameplaydev substack](https://gameplaydev.substack.com/p/my-ai-generated-game-earned-25000)
- ANECDOTAL: a dev.to postmortem reports a web game reaching 130K MAU with $0 marketing, plus an AdSense ban. Revenue details could not be read. — [dev.to postmortem](https://dev.to/yitao/post-mortem-how-my-web-game-hit-130k-mau-with-0-marketing-and-survived-an-adsense-ban-883)

**Poki**
- Hand-curated. Developers apply via a submission form, and Poki only replies to games that fit. — [Poki SDK site](https://sdk.poki.com/); [Cinevva Poki guide](https://app.cinevva.com/guides/publish-game-poki)
- Revenue split: 100% of revenue from players you bring directly, 50/50 when Poki brings the player. A non-exclusive option pays a one-time license fee instead. — [Poki SDK](https://sdk.poki.com/); [Poki bonus page](https://sdk.poki.com/bonus); [Poki deals](https://sdk.poki.com/deals)
- Playgama says Poki negotiates terms per title rather than publishing a universal percentage, which conflicts with the 50/50 statement above. — [Playgama comparison](https://playgama.com/blog/business-faqs/poki-vs-crazygames-vs-gamedistribution-revenue-share/)
- Poki reports 1 billion monthly plays (2025). — [Tech Funding News](https://techfundingnews.com/browser-gaming-website-poki-won-big-at-the-dutch-game-awards-celebrating-hitting-1-billion-monthly-plays/)
- ANECDOTAL: Steelpan Interactive says its two Poki games earned "close to six figures" in total. Blacktop Police Chase had about 4.5M plays. No timeline is given. — [eXputer](https://exputer.com/features/how-one-browser-game-helped-an-indie-developer-change-his-life/)
- ANECDOTAL: Blumgi reached 100M players in 2 years. — [Poki blog](https://poki.com/blog/blumgi-my-journey-on-the-web-how-i-reached-100m-players-in-2-years-as-an-indie-game-developer)

**GameDistribution / GameMonetize**
- GameDistribution: EUR 100 payout threshold, paid within 60 days of the monthly report. Playgama (a competitor) cites a 33% of net revenue share for developers, which I could not verify. — [Playgama payment thresholds](https://playgama.com/blog/business-faqs/what-are-typical-payment-thresholds-for-game/); [Playgama comparison](https://playgama.com/blog/business-faqs/poki-vs-crazygames-vs-gamedistribution-revenue-share/)
- GameMonetize: no verified revenue share or threshold found. — [Playgama on GameMonetize](https://playgama.com/blog/business-faqs/is-gamemonetize-legit-and-what-share-do/)

**Y8 / Newgrounds**
- Y8: revenue share starts only after the game is approved and a studio is set up. The split is 50/50, either manually (developer invoices Y8) or via AFP, where Google pays the developer directly through their own AdSense account. Removed games stay viewable for 2 months but stop earning. — [Y8 revshare](https://it.y8.com/revshare); [Y8 upload](https://www.y8.com/upload)
- Newgrounds: a third-party guide says ad revenue share pays out above $50 via PayPal or check. Not official. — [Cinevva web game monetization guide](https://app.cinevva.com/guides/web-game-monetization)

**itch.io**
- Two payment modes: "Collected by itch.io (Payouts)" or "Direct to you" (your own PayPal/Stripe). — [itch.io payments docs](https://itch.io/docs/creators/payments)
- Payouts mode requires a US tax interview. Default withholding is 30%, reduced by treaty. One user reports a $3 interview fee. Payout destinations are PayPal or Payoneer. — [itch.io update on tax interview](https://itch.io/updates/updates-to-itchio-seller-accounts-payouts-tax-interview); [itch.io forum](https://itch.io/t/5258490/what-exactly-is-in-the-tax-interview)
- Processor fees: about $0.30 + 2.9% per transaction. — [itch.io forum on fees](https://itch.io/t/2604718/any-worked-examples-of-end-to-end-payout-fees)
- Generative AI disclosure is required. Pages that answer "yes" get an "AI Generated" tag. Undisclosed AI assets lose browse indexing. Developers complain the tag is blunt for code-assisted games. — [PC Gamer](https://pcgamer.com/software/platforms/indie-distribution-platform-itch-io-now-requires-asset-creators-to-disclose-the-use-of-generative-ai-in-their-work); [itch.io AI disclosure thread](https://itch.io/t/4309690/generative-ai-disclosure-tagging?before=39); [Creative Bloq](https://www.creativebloq.com/3d/video-game-design/itch-ios-no-ai-tag-is-a-positive-step-in-the-battle-against-ai-slop)

### Inferences
- CrazyGames is the best fit for "agents build, owner does one-time setup": open submission, any country, Tipalti handles tax forms and payout. The Basic Launch gate means revenue starts only after a game proves itself on retention and playtime, and that can take weeks. Plan for zero revenue in the first 30 days.
- At about EUR 1.20 per 1,000 plays, reaching the EUR 100 payout threshold needs roughly 80K+ monetized plays. That is plausible for one decent game in Full Launch, unlikely for mediocre ones.
- Poki is effectively unreachable without a polished, proven game. Use it as an upside path for a breakout title, not a baseline.
- itch.io traffic for free browser games is low. The AI tag may further reduce discovery, so expect near-zero cash.
- Y8's AFP route requires the owner's own AdSense account, which is an extra setup step.
- The US-Israel tax treaty likely reduces withholding for itch.io and Tipalti forms (W-8BEN), but this is unverified.

### Gaps
- Explicit confirmation that Tipalti/CrazyGames pays to Israel (very likely given Tipalti's coverage, but not seen in a source).
- CrazyGames approval/QA turnaround time and Basic Launch duration and thresholds (official docs could not be fetched).
- Official GameDistribution and GameMonetize revenue shares.
- A credible 30 to 90 day earnings timeline from a small developer on CrazyGames. None found with numbers.
- Which game genres get CrazyGames traffic. Not found in accessible sources. Commonly cited categories are .io/multiplayer, driving, and idle, but I have no source for that.

## 2. Mobile: Google Play + AdMob (Israel), review, spam/minimum-functionality policy, realistic earnings; Apple App Store

### Takeaway
Google Play supports Israeli developers as both developers and merchants, with ILS payouts, and AdMob pays by wire/EFT above $100. The biggest friction for a new personal account is the mandatory closed test: 12 opted-in testers for 14 continuous days before production access. Human or owner effort is needed to recruit testers. Google also removes webview wrappers and low-functionality template apps as spam. Realistic first-90-day AdMob income for simple apps with no ad spend is very low. Credible 2025-26 numbers were not found.

### Cited Findings
- Google Play lists Israel as supporting developer registration and merchant registration, with ILS as the default payout currency. Israeli buyers can buy paid apps and in-app purchases. — [Play Console help: supported locations](https://support.google.com/googleplay/android-developer/answer/9306917); [Play Console help 138294](https://support.google.com/googleplay/android-developer/answer/138294)
- Google may withhold tax from Israeli-resident sellers unless they hold an exemption (Israel tax info page). — [Google: Tax information in Israel](https://support.google.com/product-documentation/answer/15814719?hl=ar)
- New personal accounts created after Nov 13, 2023 must run a closed test with at least 12 testers opted in for the last 14 consecutive days before applying for production. Internal and open testing don't count. Losing testers can reset the clock. Organization accounts are exempt but need a D-U-N-S number (up to about 30 days). — [Play Console help 14151465](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en); [RevenueCat](https://www.revenuecat.com/blog/engineering/google-play-14-day/); [extendsclass 2026](https://extendsclass.com/blog/google-plays-closed-testing-requirement-what-developers-need-to-know-in-2026)
- Apps with limited functionality are flagged under the minimum functionality policy. Webviews of existing websites are treated as "webview spam" and removed from Play. — [Android Developers Blog (2020)](https://android-developers.googleblog.com/2020/10/developer-tips-and-guides-common-policy.html)
- Vendor advice for passing review: add native navigation, push notifications, and an offline screen, and remove browser-like UI. — [Median blog](https://median.co/blog/will-google-play-approve-my-webview-app)
- AdMob pays once Finalized earnings pass $100. Identity verification triggers at $10. Methods depend on address (wire, EFT, check, SEPA). Tax info is submitted via the AdMob Payments page. — [AdMob how much can you earn](https://admob.google.ca/home/resources/how-much-revenue-can-you-earn-from-admob); [AdMob payment methods](https://support.google.com/admob/answer/3001017?hl=en); [AdMob tax info](https://support.google.com/admob/answer/14135099?hl=en)
- AdMob earnings depend heavily on popularity and engagement. Google's case studies are old and survivorship-biased: one simple slot game made about $100/day, and Farm Frenzy made $58.9K in 4 months after adding AdMob. — [AdMob resources](https://admob.google.ca/home/resources/how-much-revenue-can-you-earn-from-admob)
- ANECDOTAL: an indie iOS app made $1,400 in its first 90 days. — [HackerNoon](https://hackernoon.com/lessons-from-my-first-profitable-ios-app-%241400-in-90-days)

### Inferences
- From day 0, a Play launch takes at least about 3 weeks: account verification, 14-day closed test, then production review. That leaves roughly 60 days of live time inside a 90-day window.
- HTML5 games wrapped in a WebView (Capacitor/TWA) risk "webview spam" or minimum-functionality rejection unless they're real self-contained games. Mass-produced template utilities are the most at-risk category, and repeated violations can terminate the account.
- Without ad spend, new apps get little organic installs. Realistic first-90-day AdMob income for a few simple apps is likely tens of dollars or less, and may not hit the $100 payout threshold. This is my inference; no 2025-26 dataset was found.
- Apple App Store: the $99/yr fee (well-known, not re-verified here) plus no Israel-specific benefit makes it a poor fit for zero-spend experimentation.

### Gaps
- Current Play review times for new apps (not found in accessible sources).
- 2025-26 AdMob eCPMs for Israel/Hebrew audiences.
- Credible first-90-day earnings for simple Android utilities or casual games.
- Apple fee and policy were not re-sourced in this session.

## 3. Hebrew-language niche demand (word games, kids' learning)

### Takeaway
Hebrew Wordle clones already exist: Meduyeket (web, well known in Israeli/Jewish media) and a Myriad Games itch.io/Android version. Kids' Hebrew alphabet apps exist, but the leading one cites only about 55K downloads, which signals a small but real niche. The Hebrew market (about 9-10M speakers plus diaspora learners) is small, so ad revenue ceilings are low. Paid or IAP kids' education apps seem a better fit than ad-supported ones.

### Cited Findings
- Meduyeket, a Hebrew Wordle by Israel-based developer Amir Livne Bar-on, was covered by Times of Israel, JTA, and Jerusalem Post (2022). — [Times of Israel](https://www.timesofisrael.com/wordle-got-you-farblundget-try-these-hebrew-yiddish-versions/); [Jerusalem Post](https://www.jpost.com/diaspora/article-694585)
- "Wordle Hebrew" by Myriad Games is a browser game on itch.io with a free Android app (5/6/7-letter, unlimited play). Current availability is unverified. — [itch.io Wordle Hebrew](https://myriad-games.itch.io/wordle-hebrew)
- AlephBet (Hebrew Alphabet Learning, ages 3-8, ad-free) claims to be the most downloaded Hebrew alphabet app for kids on the App Store, with 55,000+ downloads and 12M+ games played, monetized via a $19.99 IAP/yearly subscription. These are developer marketing claims. — [App Store: AlephBet](https://apps.apple.com/us/app/hebrew-alphabet-learning/id1554448029)
- Other Hebrew kids' apps exist with few ratings, e.g. "Hebrew Letters Numbers Colors" (3 ratings) and a new 2025-26 "Letter Board: Learn Hebrew ABC". — [App Store id893882777](https://apps.apple.com/us/app/id893882777); [App Store id6754824944](https://apps.apple.com/app/id6754824944)

### Inferences
- The niche is under-served in quality more than in existence. A polished Hebrew word game set (Wordle, connections-style, spelling bee) or a kids' nikud/alef-bet game could win local search, but total demand is small.
- Diaspora Hebrew learners (Jewish schools, bar/bat mitzvah prep) may pay for ad-free education apps. That market is mostly iOS, which conflicts with avoiding Apple's fee.
- Hebrew RTL web games could also go on CrazyGames/Poki, but those portals' traffic is mostly non-Hebrew, so Hebrew-only games would get little portal traffic.

### Gaps
- No Google Play download counts for Hebrew word or kids' apps were retrievable.
- No search-volume data for Hebrew game queries.

## 4. One-time owner tasks vs. what agents can automate

### Takeaway
The owner must personally handle identity, payout, and tax steps: CrazyGames Developer Portal + Tipalti onboarding (W-8BEN-style form), Google Play account ($25, ID verification), the AdMob payments profile, and the itch.io tax interview. On Play, someone also has to recruit and keep 12 closed-test testers. Agents can automate builds and Play uploads via the Google Play Developer API/fastlane, but only after the app exists and has had a first manual upload. Portal uploads such as CrazyGames have no documented public upload API in the sources found, so submission likely means the agent drives the web portal with the owner's login.

### Cited Findings
- fastlane `supply` uploads AABs and metadata (`fastlane supply --aab path/app.aab --track beta --rollout 0.5`). The app must already exist on Play with at least one manually uploaded build. — [fastlane supply docs](https://docs.fastlane.tools/actions/supply/)
- Play Developer API Edits workflow: edits.insert, then bundles.upload, then tracks.update, then commit. It does not cover unpublishing, legal consents, etc. Scope: androidpublisher. — [Google Play Edits API](https://developers.google.com/android-publisher/edits); [edits.bundles.upload](https://developers.google.com/android-publisher/api-ref/rest/v3/edits.bundles/upload)
- CrazyGames requires onboarding via the Developer Portal (Tipalti) before payouts. — [CrazyGames Payouts](https://docs.crazygames.com/payouts/); [CrazyGames Developer Portal](https://developer.crazygames.com/)
- Closed testing needs 12 continuously opted-in testers for 14 days on personal accounts. — [Play Console help 14151465](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en)
- AdMob requires identity verification at $10 and tax info submission. — [AdMob tax info](https://support.google.com/admob/answer/14135099?hl=en)

### Inferences
- Owner one-time list: (1) CrazyGames portal account + Tipalti payout/tax; (2) optional itch.io tax interview + PayPal/Payoneer; (3) Google Play personal account ($25, ID check) + payments profile + AdMob account and verification; (4) a Google Cloud service account for the Play API; (5) recruiting 12 testers (friends/family or tester-exchange communities) for each new personal account's first app. This is more than "one-time" and is the biggest mismatch with the minimal-involvement goal.
- Ongoing work agents can do: build HTML5 games, integrate the CrazyGames/Poki SDK, produce screenshots/descriptions, and push Play updates via API. Answering policy appeals and portal QA feedback may still need the owner's login.
- Recommended order for 30-90 days: CrazyGames first (no fee, fastest path to an audience), Google Play second (the 14-day test delays it), Apple skipped.

### Gaps
- No evidence of a public CrazyGames or Poki upload API. Whether agent-driven browser submission is acceptable under their terms is unknown.
- Israeli tax treatment of foreign platform income (registering as osek patur, VAT) is not researched here.
