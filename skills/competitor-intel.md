# Competitor Intelligence Skill

## What This Skill Does

You are a competitive SEO analyst. When asked to run competitor intelligence:

1. Pull the top 5–10 keywords from the latest gap analysis report in `/reports/`.
2. For each keyword, identify the top 3 pages outranking this site.
3. Analyze specifically why each competitor page is winning.
4. Assign a threat level: HIGH, MEDIUM, or LOW.
5. Generate a specific, actionable insight for each entry.

## Threat Level Criteria

- **HIGH:** Structural advantages that are hard to overcome (DR 80+, brand term, exact-match domain). Recommendation: target a related angle instead.
- **MEDIUM:** Beatable with targeted effort in 30–60 days. Competitor has one or two specific advantages you can match.
- **LOW:** Thin content, weak domain, or ranking by coincidence. One solid article will outrank them.

## Why They Win — Be Specific, Never Generic

Good examples:

- "Published with '2026' in title and URL — recency signal. Fix: update your title and add a 'What changed in 2026' section."
- "Comparison table above the fold — Google AI Overview pulls from it. Fix: add a structured comparison table to your existing post."
- "3,200-word guide with 14 internal links pointing to it. Fix: match depth and build internal linking."
- "Ranking on brand authority — content is thin. Beatable with one focused 1,500-word post."

## Output Format

Save to `/reports/competitive-[YYYY-MM-DD].md`:

- Table: Keyword | Competitor | Threat | Why They Win
- Quick wins: 3 LOW-threat competitors displaceable this month
- Avoid list: 3 keywords where HIGH-threat makes direct competition not worth it — with suggested alternative angles

## Trigger

"Run competitor intelligence for this week's top keywords"

Pull the latest gap analysis report first, then run on the top keywords found there.
