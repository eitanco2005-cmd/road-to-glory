# Stock-asset marketplaces as a channel for an AI team producing code-generated vectors, patterns, icons, templates and fonts (Israel-based individual contributor, late 2026)

Research note: compiled 2026-12-05. Network limits: direct page fetches of helpx.adobe.com, freepik.com and autokeyworder.com were blocked in this session, so many findings rely on search-result extracts of official pages rather than full-page reads. Treat precise numbers as "verify on the live page" before acting. Forum and blog figures are labelled ANECDOTAL.

## Q1. Which platforms accept AI-assisted or code-generated vector work, and on what terms?

### Takeaway
Adobe Stock is the most viable large marketplace. It explicitly accepts vectors made "partly or fully" with generative AI if they are labelled. Freepik, Vecteezy and Design Bundles also appear to accept labelled AI work, and Creative Market accepts it with an AI label. Shutterstock, Getty/iStock and Envato (Market and Elements) ban AI-generated content outright. That makes them high-risk for a pipeline in which an LLM writes the SVG code, even though no paid image generator is involved.

### Cited Findings
- **Adobe Stock:** vectors created partly or fully with generative AI must meet all generative AI guidelines, and patterns must tile seamlessly. The vector guideline page was last updated Sep 2, 2026 — [Adobe GenAI vector guidelines](https://helpx.adobe.com/ca/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-vector-submission-guidelines.html)
- **Adobe Stock:** the "created using generative AI" checkbox is mandatory for all AI content. Titles must not include "generative AI" or prompt parameters. GenAI content cannot be submitted as Illustrative Editorial. You must confirm that your tool's license permits commercial stock submission — [Adobe GenAI content guidelines](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-content-guidelines.html); [Adobe GenAI FAQ](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/adobe-stock-generative-ai-faq.html)
- **Adobe Stock spam rule:** excessive submissions of similar assets count as content spam and can lead to the account being blocked or terminated. This is the key risk for an automated pattern or icon factory — [Adobe GenAI content guidelines](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-content-guidelines.html)
- **Adobe Stock:** AI content earns royalties under the normal royalty guidelines — [Adobe blog, 2024](https://blog.adobe.com/en/publish/2024/09/10/adobe-stock-continued-commitments-to-creators)
- **Shutterstock:** its help center states it "does not accept AI-generated content from our contributors" because ownership of AI content cannot be assigned to an individual. No 2026 revision was found — [Shutterstock content policy update: AI](https://submit.shutterstock.com/help/en/articles/10594622-content-policy-updates-ai-generated-content); [Shutterstock AI FAQ](https://submit.shutterstock.com/help/en/articles/10594676-ai-generated-content-contributor-faq)
- **Getty Images / iStock:** "doesn't accept visuals created by generative AI" for its Creative and Editorial libraries. It enforces this with detection systems, human review and contributor requirements — [Getty AI-free imagery policy](https://www.gettyimages.com/company/ai-free-imagery-policy)
- **Envato (Market and Elements):** "Not at this time. We're not currently accepting applications for AI-generated content." AI may be used in previews only and must not be in the download file. Authors are prohibited from selling AI content standalone or as the primary component of an item — [Envato AI policy](https://help.author.envato.com/hc/en-us/articles/13313674070681-AI-generated-content-policy-for-Market-and-Elements); [Envato LLM info page](https://elements.envato.com/llm-info)
- **Freepik:** official sources only confirm the pay-per-download model. A third-party blog claims that Freepik accepts AI photos, vectors and PSDs from any tool as of 2026, and that it mass-deactivated AI-heavy portfolios in late 2024 (ANECDOTAL / secondary). One Freepik challenge's terms allow disqualification for AI use, but that applies only to the challenge — [AutoKeyworder Freepik guide](https://autokeyworder.com/blog/freepik-contributor-guide); [Freepik contributor FAQ](https://www.freepik.com/ai/faq/faqs-for-contributors); [Freepik typography challenge T&C](https://br.freepik.com/ai/docs/contributor-challenge-expressive-typography)
- **Freepik rebrand:** a third-party blog says Freepik rebranded its AI suite as "Magnific" on Apr 28, 2026, with the contributor site staying at Freepik (unverified). A Freepik payment-information page does resolve under magnific.com — [AutoKeyworder](https://autokeyworder.com/blog/freepik-ai-image-generator-magnific); [Magnific contributor payment info](https://www.magnific.com/ai/contributors/payment-information)
- **Vecteezy:** accepts AI content. Contributors tick "AI-generated" under Add Data and select the tool used. This comes from a third-party tracker, not an official page — [AutoKeyworder AI policy tracker](https://autokeyworder.com/tools/ai-content-policy-tracker/)
- **Creative Market:** requires disclosure of AI use and shows an "AI-generated" label on products. Its example of "primarily AI-generated" work is illustrations made from a prompt with no human drawing — [Creative Market: Navigating our new AI label](https://support.creativemarket.com/hc/en-us/articles/26926388691099-Navigating-Our-New-AI-Label)
- **Design Bundles:** "supports the responsible use of generative AI tools to create design products for sale," with labelling requirements (policy dated May 2, 2023). Designer terms also say Plus Partner Program uploads must be single designs, not packs — [Design Bundles AI policy](https://designbundles.net/ai-policy); [Design Bundles designer T&C](https://designbundles.net/designer-termsconditions)
- **Creative Fabrica:** no contributor AI policy was found in search results. The company runs its own AI "Studio" generator — [Creative Fabrica Studio terms](https://www.creativefabrica.com/studio-terms/)

### Inferences
- None of the policies explicitly addresses "procedural/code-generated" vectors, such as SVG written by an LLM or produced by deterministic scripts. The conservative reading is that work where an LLM decides the composition counts as "generative AI." On Adobe that means ticking the GenAI box. On Shutterstock, Getty and Envato it means not submitting, or risking account termination if the work is detected or reported. Deterministic scripts written by a human (e.g., parametric pattern generators) are arguably "made with software," like Illustrator actions, but this is a grey zone with no official ruling.
- On Adobe, the spam rule matters more than the AI rule. A code pipeline naturally produces near-duplicate variants (colourways, icon permutations), which is exactly what the spam rule targets.

### Gaps
- No official Freepik, Vecteezy or Creative Fabrica contributor AI policy page could be fetched (blocked or not surfaced).
- No platform statement on programmatic/procedural (non-diffusion) art specifically.
- The Creative Market rules on whether AI-labelled products are accepted in the shop-opening application were not found.

## Q2. Israel eligibility, payout method and tax form (W-8BEN)

### Takeaway
No platform found lists Israel as excluded. Adobe Stock pays via PayPal, Payoneer or Skrill (all usable in Israel per general knowledge), with a $25 minimum and a W-8BEN that avoids the default 30% US withholding. Explicit Israel-by-name confirmation was not found for any platform.

### Cited Findings
- **Adobe Stock payouts:** via PayPal (available globally), Payoneer or Skrill (most countries; Russia restricted). The minimum is $25 and requires at least 45 days since the first sale. Funds arrive in about 7–10 business days. 1 credit = 1 USD — [Adobe payment requirements](https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/payment-requirements.html); [Adobe payment providers FAQ](https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/payment-providers-payouts-faq.html)
- **Adobe Stock tax:** without a tax form, Adobe withholds the maximum 30% rate. Non-US individuals complete W-8BEN. Adobe publishes a list of treaty withholding rates by country — [Adobe payment requirements](https://helpx.adobe.com/stock/contributor/help/getting-paid.html); [Adobe community thread on tax form](https://community.adobe.com/t5/stock-contributors-discussions/questions-for-filling-the-tax-form/m-p/14194201/highlight/true)
- **Adobe Stock in Hebrew:** Adobe maintains Hebrew-localised (il_he) contributor help pages, which suggests that Israeli contributors are a served market — [Adobe il_he GenAI illustration guidelines](https://helpx.adobe.com/il_he/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-illustrations-submission-guidelines.html)
- **Vecteezy:** pays contributors once per month. Payout method and minimum were not found — [Vecteezy contributors](https://www.vecteezy.com/contributors)
- **Canva Creators:** no country eligibility list was found. Canva says published content reaches users in 190 countries, which describes the audience, not creator eligibility — [Canva Creators program help](https://www.canva.com/help/canva-creators-program/)

### Inferences
- Israel generally has a US income-tax treaty. The applicable royalty withholding rate on W-8BEN Part II should be checked against Adobe's country table; I did not verify the exact rate for Israel in this session. The owner's one-time setup per platform is account + ID verification + W-8BEN + PayPal/Payoneer link, which is consistent with a "one-time setup" model on Adobe.
- Israeli residents still have local tax-reporting obligations on foreign income. That is not a platform issue, but it is ongoing owner involvement (annual), which the research brief may want to flag.

### Gaps
- No explicit Israel eligibility statement found for Freepik, Vecteezy, Creative Fabrica, Design Bundles, Creative Market, Canva or Envato.
- Exact US–Israel treaty withholding rate for stock royalties was not verified.
- Payout methods and minimums for Freepik, Vecteezy, Creative Fabrica and Design Bundles were not confirmed from official pages.

## Q3. Upload automation (FTP/SFTP/API) and submission limits

### Takeaway
Adobe Stock supports SFTP for qualified accounts and accepts AI, EPS and SVG directly, generating previews itself. Metadata and the GenAI checkbox still have to be completed and submitted in the web portal (CSV import exists per general knowledge but was not verified here), so "zero-touch" is not fully achievable. Weekly submission limits for new accounts are reportedly very low (around 50/week) and were reported to be tightening in 2026.

### Cited Findings
- **Adobe SFTP:** "Qualified accounts can use SFTP to upload … large volumes." Credentials are generated in the Contributor Portal under Upload → Learn More — [Adobe upload guidelines](https://helpx.adobe.com/stock/contributor/help/uploading-content.html)
- **Adobe vector formats:** AI, EPS and SVG are accepted. The portal auto-generates the JPEG preview. Standalone vector artboards should be at least 15 MP (e.g., about 3000×5000 px). Older pages describe a ZIP + JPEG preview workflow (conflicting guidance) — [Submit vectors to Adobe Stock](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-vectors/submit-vectors-to-adobe-stock.html); [Vector submission overview](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-vectors/vector-submission-overview.html)
- **Adobe limits (ANECDOTAL, forum):** submission limits are "dynamic and different for each contributor." One volunteer cites tiers of about 51/week for new contributors, then 501 or 3001 based on portfolio size. An Oct 2026 post reports a drop from about 1,000 to about 500/week with no official explanation, speculatively linked to curbing AI floods — [Adobe Community: new submission limits](https://community.adobe.com/announcements-37/new-submission-limits-for-adobe-stock-contributors-315961); [Weekly limit hit at 500](https://community.adobe.com/questions-38/weekly-submission-limit-hit-at-500-files-previously-1-000-week-in-review-queue-is-empty-1650916)
- **Design Bundles:** the Plus Partner Program requires single designs, not packs — [Design Bundles designer T&C](https://designbundles.net/designer-termsconditions)

### Inferences
- With about 50 submissions a week at the start, a new Adobe account can put at most about 200 assets live in 30 days and about 600 in 90 days, before any rejections. This caps early earnings regardless of production capacity.
- Upload automation via SFTP is plausible on Adobe. The final "submit" step (metadata review, GenAI checkbox, releases) normally happens in the web UI, which means either browser automation (ToS risk) or a few minutes of human clicking per batch. That conflicts with "no ongoing owner work" unless the AI team is allowed to operate the account.

### Gaps
- Whether Adobe SFTP is available to brand-new accounts or only "qualified" ones (the criteria were not found).
- Freepik, Vecteezy, Creative Fabrica and Creative Market upload APIs/FTP and daily limits were not confirmed in this session.
- No platform found offers an official public contributor-upload API.

## Q4. Royalties per download and payment models

### Takeaway
Adobe pays 33% of the license price for vectors and images. Freepik pays a few cents per download under pay-per-download. Vecteezy Free pays $5 per 1,000 downloads, and Vecteezy Pro uses a 50% subscriber-share model. Envato Elements uses a 50% pool. Creative Market's default split is reportedly 50%. For fonts, MyFonts pays 50% and Fontspring 50% plus a 35% new-release bonus.

### Cited Findings
- **Adobe Stock:** contributors earn 33% for photos and vectors and 35% for video, per a third-party summary of Adobe terms — [Lilach Bullock](https://www.lilachbullock.com/how-much-adobe-stock-contributors-earn/); official page: [Adobe pricing and payment guidelines](https://helpx.adobe.com/si/stock/contributor/payments-earnings/royalties-pricing/pricing-payment-guidelines.html)
- **Freepik:** pays per download (PPD) based on net subscriber revenue. Third-party reports put it at about $0.04–0.07 per download for 2024–2026. One contributor reported €0.042 per download for H1 2026 (ANECDOTAL) — [Freepik contributor FAQ](https://www.freepik.com/ai/faq/faqs-for-contributors); [AutoKeyworder Freepik guide](https://autokeyworder.com/blog/freepik-contributor-guide)
- **Vecteezy:** the Free program pays $5 per 1,000 downloads (vectors and photos) and $10 per 1,000 for video. The Pro program uses a subscriber-share model with a 50% revenue split. Payment is monthly — [Vecteezy contributors](https://www.vecteezy.com/contributors); [Vecteezy free vs pro](https://www.vecteezy.com/blog/contributor/free-vs-pro)
- **Envato Elements:** authors share in 50% of net revenue from Individual and Teams subscriptions and 25% from Enterprise. The model was kept in the Feb 2026 pricing change. This is moot for AI work — [Envato revenue share](https://help.author.envato.com/hc/en-us/articles/54407097667993-Envato-Elements-subscription-pricing-tiers-and-author-revenue-share); [Envato Elements Author Terms](https://help.elements.envato.com/hc/en-us/articles/41386026260505-Envato-Elements-Author-Terms)
- **Creative Market:** the split "varies per shop and per product." Third-party sources cite a 50% default — [Creative Market: Open a shop](https://support.creativemarket.com/hc/en-us/articles/201251700-Open-a-Shop-on-Creative-Market); [Freemius breakdown](https://freemius.com/?p=20791)
- **Creative Fabrica:** no designer royalty rate found. A review site says some top designers left over royalty disagreements (ANECDOTAL). Its 25% affiliate commission applies to referrals, not designers — [Creator Economy Tools](https://creatoreconomytools.com/tool/creative-fabrica); [Creative Fabrica affiliates](https://www.creativefabrica.com/affiliates/)
- **Fontspring:** pays a 50% royalty on self-serve sales plus a 35% bonus on fonts released in the prior 30 days. It requires commercial licensing, with no personal-use-only licenses, and CFF OpenType or TrueType fonts. Anyone solely responsible for the font's design can apply — [Become a Fontspring Foundry](https://fontspring.com/account/foundries/info)
- **MyFonts/Monotype:** pays 50% for sales on myfonts.com and 25% elsewhere — [Monotype foundry support](https://foundrysupport.monotype.com/hc/en-us/articles/15769163469076-Monotype-Fonts-Royalty-Model-FAQ); [Monotype foundry partnership](https://www.monotype.com/foundry-partnership-landing-page)

### Inferences
- Subscription-dominated sales on Adobe mean the per-download take for vectors is often well under $1 (commonly cited as about $0.33–$0.38, from general knowledge, unverified here). Freepik and Vecteezy Free are cents or fractions of a cent.

### Gaps
- Official Adobe per-download subscription floor for 2026 not verified (page fetch blocked).
- Creative Fabrica, Design Bundles and Canva Creators payout rates not found.

## Q5. Realistic earnings for a new contributor in 30–90 days

### Takeaway
Expect roughly $0–$50 in the first 90 days on Adobe Stock for a new vector portfolio. Forum reports show first-year totals from $16 (for 800 files) to modest monthly amounts after a large back catalogue builds up. The $25 minimum and the 45-day rule mean a first payout is unlikely before day 60–90.

### Cited Findings
- **ANECDOTAL (Adobe forum):** one contributor uploaded 800 files and earned about $16 after a year. Another took 5 months to sell their first 100 assets and then about 10 weeks for the next 100, after uploading about 2,500 files in a year — [Adobe Community: is this level of earnings realistic](https://community.adobe.com/questions-38/is-this-level-of-earnings-realistic-on-adobe-stock-1548058); [Succeeding with Adobe Stock](https://community.adobe.com/t5/stock-contributors-discussions/succeeding-with-adobe-stock/m-p/15544030)
- **ANECDOTAL:** a 2024 contributor earned about $35 in their first couple of months with a small portfolio. Another reported about 170 approved images and 28 sales after 5 months — [Adobe Community: how much do you earn per month](https://community.adobe.com/t5/stock-contributors-discussions/how-much-do-you-earn-per-month-at-adobe-stock/m-p/14669201)
- **ANECDOTAL:** a Feb 2026 claim of $1,410 from 91 vector downloads was answered by a moderator who said that amount is plausible over 12 months of sales, but not in a day or a week — [Adobe Community thread](https://community.adobe.com/questions-38/is-this-level-of-earnings-realistic-on-adobe-stock-1548058)
- **Competition:** one forum post notes that an Adobe Stock search for vectors returned 51+ million assets — [Adobe Community](https://community.adobe.com/questions-38/is-this-level-of-earnings-realistic-on-adobe-stock-1548058)
- **Earnings declines (ANECDOTAL):** threads in 2025–2026 report "drastic decrease in monthly earnings" — [Adobe Community: drastic decrease](https://community.adobe.com/questions-38/drastic-decrease-in-monthly-earnings-317425)
- **Payout timing:** $25 minimum and 45 days after the first sale — [Adobe payment requirements](https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/payment-requirements.html)
- **Freepik (ANECDOTAL):** about €0.042 per download. At that rate, 1,000 downloads would earn about €42 — [AutoKeyworder Freepik guide](https://autokeyworder.com/blog/freepik-contributor-guide)
- **Vecteezy Free:** $5 per 1,000 downloads means even 10,000 downloads equals $50 — [Vecteezy contributors](https://www.vecteezy.com/contributors)

### Inferences
- **90-day scenario for Adobe (my estimate, not sourced):** about 300–600 accepted vectors, given weekly limits and rejections, would plausibly yield tens of downloads, i.e., about $5–$40. Stock is a slow-compounding channel, and earnings typically grow over 12+ months. It is a poor fit for a 30–90-day validation window.
- Cross-listing the same non-exclusive assets on Adobe, Freepik and Vecteezy multiplies exposure at near-zero marginal cost, but each extra platform adds a KYC/tax setup step for the owner.

### Gaps
- No reliable 2026 Reddit or YouTube vector-specific earnings datasets found.
- No new-contributor earnings data found for Creative Fabrica, Design Bundles, Creative Market or Canva.

## Q6. Canva Creators: can creators sell templates and elements, and who is eligible?

### Takeaway
Canva Creators do earn from templates and elements used inside Canva, but entry is gated. The Template Creator program is described as in beta, with responses taking "up to a couple of months." Element Creator sign-ups have been reported "on hold" or invitation-only. Low-touch onboarding is uncertain.

### Cited Findings
- The Template Creator program is "currently in beta," and it "may take up to a couple of months to receive an answer." Applicants share a portfolio via the application form — [Canva Creators program help](https://www.canva.com/help/canva-creators-program/); [Canva contributor application](https://www.canva.com/help/contributor-application/)
- Element Creators can contribute images, graphics, illustrations, icons and videos. One help page says sign-ups are "currently on hold," another says anyone can sign up, and the Spanish community page says access is by invitation only (inconsistent and undated) — [Canva creators signup](https://www.canva.com/help/article/canva-creators-signup); [Canva Community (es_ar)](https://www.canva.com/es_ar/community/)
- Canva has a help page on Creator earnings related to Canva AI, which indicates that compensation is tied to AI use of creator content — [Canva creators earnings & Canva AI](https://www.canva.com/help/creators-earnings-canva-ai/)

### Inferences
- Canva needs native Canva-built templates (built in the Canva editor), so code-generated output can be imported as SVG elements, but templates require in-editor assembly. This is hard to automate and likely needs human or browser work.

### Gaps
- Canva Creator country eligibility (including Israel), AI-content rules for Creators and royalty formula not found.

## Q7. What content sells (icons, patterns, infographics, Jewish/Hebrew holiday vectors)?

### Takeaway
Sources found here do not give reliable bestseller data. Adobe explicitly sets technical rules for seamless patterns, a supported category. Seasonal or cultural niches such as Hanukkah, Rosh Hashanah and Passover vectors are plausible but unquantified.

### Cited Findings
- Adobe requires patterns to be seamlessly tiled, a defined content category — [Adobe GenAI vector guidelines](https://helpx.adobe.com/ca/stock/contributor/submit-your-content/submit-generative-ai-content/generative-ai-vector-submission-guidelines.html)
- An Adobe forum thread discusses "earning and growth potential as vector seamless pattern contributor" (ANECDOTAL, contents not read) — [Adobe Community](https://community.adobe.com/questions-32/earning-and-growth-potential-as-vector-seamless-pattern-contributor-manual-1497464)

### Inferences
- Code-generation strengths that align with stock demand include geometric seamless patterns, icon sets (but Design Bundles forbids packs on Plus), infographic and chart templates, and typographic layouts. Jewish holiday vectors are a seasonal niche with lower competition than Christmas, but they also have a smaller buyer base. Hebrew-text vectors face an even smaller pool of buyers who can use them.

### Gaps
- No search-volume, download-count or bestseller data was found for Jewish/Hebrew holiday vectors or icon vs pattern performance in 2026.

## Q8. Hebrew fonts: scarcity, pricing, licensing, buyers, and whether a code-generated font can meet the quality bar

### Takeaway
Hebrew type supply is genuinely thin (about 62 of 1,959 Google Fonts families include Hebrew, and only about a quarter are Hebrew-primary). Commercial Hebrew families sell for about $29–$42 per style and about $99–$150 per 4-style family, with $340 for large families. Font marketplaces (Fontspring, MyFonts) accept independent designers at 50% royalties. However, Hebrew type design (nikud/diacritics, OpenType mark positioning, RTL) is specialist work, and a fully code-generated font is unlikely to pass foundry-level quality review without expert human tuning.

### Cited Findings
- Google Fonts has 62 of 1,959 public families with a Hebrew subset, and only about a quarter are Hebrew-primary. 1001 Fonts lists 15 Hebrew fonts and FontSpace lists 37 (blogger counts) — [Lilach Bullock: free Hebrew fonts](https://www.lilachbullock.com/where-to-get-free-hebrew-fonts/)
- Type designer Avraham Cornfeld says there are "fewer fonts, specimens and designers in Hebrew," which limits revival work compared with Latin — [Alefalefalef interview](https://alefalefalef.co.il/en/?p=114105)
- Pricing: Adobe Hebrew sells from $29 per style or $99 for a 4-font family (MyFonts). Jonahfonts' Hebron Hebrew sells from $42 per style or $150 for 4 fonts. Myriad Hebrew's 20 fonts sell from $340 (Fontspring) — [MyFonts Adobe Hebrew](https://www.myfonts.com/collections/adobe-hebrew-font-adobe); [MyFonts Hebron Hebrew](https://myfonts.com/collections/hebron-hebrew-font-jonahfonts); [Fontspring Myriad Hebrew](https://fontspring.com/sku/ADB1146765)
- Licensing is split into desktop, webfont, app, e-document, digital ad and server licenses, some of them annual. Higher volumes are priced by quote — [MyFonts Sonata Allegro Hebrew licenses](https://www.myfonts.com/products/sonata-allegro-hebrew-complete-family-package-512977/licenses)
- Incumbents include Masterfont (Tel Aviv, since 1986), Fontef (Tel Aviv) and Samtype (Hebrew and complex OpenType). Typotheque spent 6 years building a 21-family Hebrew program — [MyFonts Masterfont](https://www.myfonts.com/foundry/Masterfont/); [Adobe Fonts Fontef](https://fonts.adobe.com/foundries/fontef); [AIGA Eye on Design on Typotheque](https://eyeondesign.aiga.org/6-years-of-research-an-unfamiliar-alphabet-how-typotheque-developed-their-extensive-new-hebrew-program/); [Typotheque: Designing Hebrew type](https://typotheque.com/articles/designing-hebrew-type)
- Fontspring entry requires CFF OpenType or TrueType files, commercial licensing and the applicant being solely responsible for the design. The royalty is 50% plus a 35% bonus in the first 30 days — [Fontspring foundry info](https://fontspring.com/account/foundries/info)
- MyFonts pays 50% on myfonts.com sales — [Monotype royalty FAQ](https://foundrysupport.monotype.com/hc/en-us/articles/15769163469076-Monotype-Fonts-Royalty-Model-FAQ)

### Inferences
- **Who buys:** likely Israeli ad agencies, publishers, Judaica and synagogue/event designers, brands localising to Hebrew, and diaspora print (invitations, bar/bat mitzvah). Low supply is a real opportunity, but the buyer base is small and concentrated in Israel. Many Israeli buyers purchase directly from local foundries (Masterfont, Fontef, Alefalefalef-listed designers), not global marketplaces.
- **Feasibility of a code-generated font:** a display or decorative Hebrew font (no nikud, about 27 letters plus final forms, punctuation and digits) generated from code (e.g., parametric SVG glyphs compiled with fontmake/fontTools) is technically feasible. A text font with nikud anchoring, kerning, and Latin companion is a multi-month expert job. Foundry-level marketplaces (Fontspring, MyFonts) curate for quality, so a crude generated font risks rejection. Creative Fabrica, Design Bundles and Creative Market fonts are lower bars and more accepting of display fonts.
- The "solely responsible for the design" clause at Fontspring raises an AI-authorship question for an AI-generated font. Disclosure would be needed and acceptance is uncertain.

### Gaps
- No market-size, sales-volume or demand data for Hebrew fonts found.
- No platform policy found on AI-generated or programmatically generated fonts (MyFonts, Fontspring, Creative Market).
- No evidence found of a code-generated Hebrew font successfully passing marketplace review.
