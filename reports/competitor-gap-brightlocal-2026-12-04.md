# Competitor Gap: BrightLocal.com vs Own Search — 2026-12-04

Source: Ubersuggest `domain_overview`, `domain_keywords` (first 100 rows returned) and `domain_top_pages` (top 30), UK location 2826. Volumes are Ubersuggest monthly UK estimates. Own Search is a GitHub Pages site with 7 content pages.

## Snapshot

| Metric | BrightLocal | Own Search |
|---|---:|---:|
| Organic keywords (UK) | 3,686 | Unavailable: Ubersuggest returned `noData` |
| Est. organic traffic (UK) | 28,661 | Unavailable |
| Domain authority | 71 | Unavailable |
| Backlinks / ref. domains | 870,967 / 43,189 | Unavailable |

Own Search's only ranking evidence is the 2026-12-04 GSC gap report. It shows 1–7 impressions per query, mostly at positions 50–97, so it is not yet on page 1.

Data limits:
- The keyword rows do not show ranking positions for BrightLocal.
- Own Search traffic cannot be estimated.
- Per-keyword difficulty for the UK is not shown.
- The 100 keywords and 30 pages sampled are a subset of BrightLocal's 3,686 keywords.
- The "pd" values in the rows are not interpreted as UK difficulty, so I have not used them to rank opportunities.

## Positioning

BrightLocal is a software and tools brand. Its UK traffic comes from:
- brand terms
- broad Google Business Profile (GBP) how-tos
- reviews
- citations
- white-label reporting
- trade-specific guides

Own Search sells done-for-you local SEO to UK tradespeople. Competing on tools, brand terms or white-label is not worth the effort. Own Search should compete on **UK trades, plain-English GBP help, and pricing transparency**.

## 10 content gaps

Priority is a judgement based on volume, intent fit and the effort needed. It is not a forecast. Traffic is a ceiling: total monthly UK search volume for the term cluster, not expected visits.

| # | Gap and BrightLocal page | Own Search status | Cluster demand (UK/mo) | Priority | Why Own Search can compete |
|---|---|---|---|---|---|
| 1 | **GBP reviews guide** — `/learn/google-business-reviews/`. Terms: "business google reviews" 1,600, "review google my business" 1,000, "google business review" 1,600, "writing reviews on google" 2,900. | No reviews page. | About 1,000–2,900 per term; the terms overlap. | **High** | Own Search can write a UK-trades guide on getting more reviews, with a script and a review-request text. Customer-review intent matches its audience. |
| 2 | **Remove, report or dispute Google reviews** — `/learn/how-to-remove-google-reviews/`. "google reviews removal" 1,600. | None. | 1,600 | **High** | Trades get unfair reviews. A UK, plain-English appeal guide would be more practical than BrightLocal's. |
| 3 | **Verify your business** — `/learn/verifying-google-business-profile/`. "verify my business in google" 720, "verification google my business" 720, "google verified" 590. | The GBP optimisation guide does not cover verification in depth. | About 720 and about 590 per cluster. | **High** | A step-by-step guide for video, phone and postcard verification. Fits the audit and onboarding funnel. |
| 4 | **Suspended GBP fix** — `/learn/google-business-profile-suspensions/`. "google business profile suspension" 1,300, "fix suspended business profiles" 110. | None. | About 1,300 | **High** | High urgency and buying intent. Own Search can offer help with reinstatement. Do not claim reinstatement rates without evidence. |
| 5 | **Edit your GBP** — `/learn/editing-google-business-profile/`. "edit my business on google" 210, "google business profile editor" 260, "google my business edit" 210. | None. | About 200–260 per term. | **Medium** | An easy supporting page that can link to the optimisation and audit pages. |
| 6 | **Google Posts** — `/learn/google-business-profile-google-posts-updates/`. "google posts" 210, "google business posts" 110. | None. | About 210 | **Medium** | A short UK trades guide with post ideas for plumbers, electricians and builders. |
| 7 | **Local pack / map pack explainer** — `/learn/google-local-pack/`. "local pack" 110, "google local map pack" 90. | The Maps ranking guide partly covers it. | About 110 | **Medium** | The audience-fit is strong, but the volume is small. Strengthen the existing page's local-pack section and links before adding a new page. |
| 8 | **What is local SEO** — `/learn/what-is-local-seo/`. "what is local seo" 170, "what is a local seo" 170. | None. | About 170 | **Medium** | A UK pillar page for owner-operators. Link it to the cost and trades pages. |
| 9 | **Trade and industry local SEO pages** — BrightLocal has dentists (210) and moving companies (90). | Plumbers and tradesmen exist; no electricians, roofers, builders or similar pages. | Small per trade. Unavailable for the trades not yet checked. | **Medium** | The existing plumber and tradesman pages are proof of the pattern. Pull volumes for each trade through Ubersuggest `keyword_metrics` before building. |
| 10 | **BrightLocal alternatives and citations** — `/about-us/how-we-compare/` ("brightlocal alternative" 110, "brightlocal alternatives" 110), plus the citation cluster ("local citations" 90). | None. | About 110 for the alternatives page. Citation terms are about 70–90 each. | **Low** | An "alternative" page targets people shopping for tools, which is a poor fit. Citations are a supporting topic only. Add a UK citations checklist inside an existing GBP guide. |

## Skipped on purpose

- **Brand terms** ("brightlocal", "brightlocal uk", "bright newsletter"): not contestable.
- **"reviewer" (49,500) and "google business" (27,100):** BrightLocal ranks for them, but the intent is broad and mismatched, and ranking is unknown here.
- **White-label reporting and local rank tracker:** these are agency and tool intents, which does not fit Own Search's customers.
- **Pointy, Cylex, Just Landed:** niche listing and product terms with little UK trades intent.

## Recommended order

1. Create the suspension, verification, reviews and review-removal pages (gaps 1–4). Each follows the existing `PAGES` pattern in `tools/sitegen.py`.
2. Add short supporting pages or sections for GBP editing, Posts, the local pack and "what is local SEO" (gaps 5–8).
3. Run keyword metrics per trade before creating any new trade pages (gap 9).
4. Link every new page from the home page, the GBP guide and the audit page, and keep the existing cost page as the commercial destination.

## Guardrails

- Use UK English and follow `brand-voice.md`.
- Do not claim rankings, customer results or reinstatement success without evidence.
- Add pages through `tools/sitegen.py` so the sitemap is regenerated.
