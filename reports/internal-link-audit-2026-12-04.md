# Internal Link Audit - 2026-12-04

## Page Audited

`https://ownsearch.co.uk/seo-for-plumbers`

Source file: `seo-for-plumbers.html`

## Summary

- Contextual internal links in the article body: 1
- Inbound contextual/site-link targets found: 1
- Broken internal article links found: 0
- Main issue: the page is isolated from most relevant guide pages despite discussing categories, reviews, pricing, service pages and Map Pack measurement.

## Live Link Graph

### Outbound links from the article

| Target | Link type | Audit |
|---|---|---|
| `https://ownsearch.co.uk/free-local-seo-audit` | Contextual | Useful, relevant and reachable |
| `./#book` | Site CTA | Useful conversion path |
| `./#pricing` | Site CTA | Useful conversion path |
| `/` | Breadcrumb/navigation | Valid |
| `seo-for-tradesmen` | Footer | Valid but weakly contextual |
| `google-business-profile-optimisation` | Footer | Valid but weakly contextual |
| `free-local-seo-audit` | Footer | Valid and relevant |
| `how-to-rank-higher-on-google-maps` | Footer | Valid and relevant |
| `local-seo-cost` | Footer | Valid and relevant |
| `best-value-local-seo-services` | Footer | Valid |
| `google-my-business-is-now-google-business-profile` | Footer | Valid |

The footer provides broad site coverage but only the “Where to start” paragraph gives the plumber page a meaningful editorial link to one related guide.

### Inbound links

| Source | Target | Link type | Assessment |
|---|---|---|---|
| `index.html` | `/seo-for-plumbers` | Homepage guide footer | Good discovery link |
| `tools/sitegen.py` | `/seo-for-plumbers` | Generator guide list | Keeps source navigation aligned |
| `sitemap.xml` | `/seo-for-plumbers` | Sitemap | Good crawl discovery |
| Existing SEO pages | `/seo-for-plumbers` | Contextual | Missing |

No existing guide currently links contextually from a sentence or section to `/seo-for-plumbers`.

## Missing Contextual Links

### 1. Google Business Profile optimisation

Add a link near the category and profile sections:

“For a field-by-field setup, use the [Google Business Profile optimisation guide](google-business-profile-optimisation).”

**Why:** The target has strong topical relevance and can pass authority to the broad GBP ranking topic.

### 2. How to rank higher on Google Maps

Add a link near the review, service-page and call-measurement sections:

“The [Google Maps ranking guide](how-to-rank-higher-on-google-maps) explains the relevance, distance and prominence signals in the wider Map Pack strategy.”

**Why:** It connects the plumber-specific implementation advice to the central Map Pack guide.

### 3. Local SEO for tradesmen

Link the generic trade process back to the stronger trade overview:

“This page applies the wider [local SEO for tradesmen process](seo-for-tradesmen) to plumbing businesses.”

**Why:** It creates a natural trade pillar-to-trade-specific spoke relationship.

### 4. Local SEO cost

Add a link in the “right order of work” section:

“If you are deciding how much an agency or audit should cost, compare it with [local SEO costs in the UK](local-seo-cost).”

**Why:** It captures commercial intent and helps users choose between DIY, setup and ongoing support.

### 5. Free local SEO audit

The existing contextual link is useful, but strengthen it with a direct next-step statement:

“A [free local SEO audit](free-local-seo-audit) can show whether your categories, reviews or service pages need attention first.”

**Why:** It keeps the audit as the strongest conversion action.

## Recommended Internal Link Additions

Priority 1 — within this article:

- Add 1 link to `/google-business-profile-optimisation` in the category/profile section.
- Add 1 link to `/how-to-rank-higher-on-google-maps` in the review or measurement section.
- Add 1 link to `/seo-for-tradesmen` in the introduction or implementation section.
- Add 1 link to `/local-seo-cost` near the priority-work section.
- Strengthen the existing `/free-local-seo-audit` link.

Priority 2 — into this article:

- Add a contextual link from `/seo-for-tradesmen` to `/seo-for-plumbers`.
- Add a contextual link from `/google-business-profile-optimisation` to `/seo-for-plumbers`.
- Add a contextual link from `/how-to-rank-higher-on-google-maps` to `/seo-for-plumbers`.
- Add `/seo-for-plumbers` to the homepage’s guide list if it is not already present through the generated footer.

## Broken Links

No broken internal links were found on the live page.

One routing note: the live URL is extensionless. GitHub Pages serves `/seo-for-plumbers`; generated HTML source may remain named `/seo-for-plumbers.html`, but both links and sitemap use the canonical extensionless route.
