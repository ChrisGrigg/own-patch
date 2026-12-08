# Copilot Repository Instructions

## Project model

Own Search is a static UK local-SEO marketing site served by GitHub Pages at `https://ownsearch.co.uk/`. The repository does not use npm, a framework build, or a test runner.

- `index.html` and the guide `*.html` files are deployable static pages.
- `_ds/modernist-abbf273d-f924-4d00-8533-49cf0260f37c/` contains the design-system assets loaded by the pages.
- `support.js` adapts the design document runtime to the exported HTML.
- `image-slot.js` provides the editable image-slot web component.
- `tools/sitegen.py` is the source generator for the home page and guide pages.
- `vendor/` contains the locally served React and React DOM bundles used instead of CDN imports.
- `CNAME` contains the custom-domain configuration.
- `.nojekyll` is required so GitHub Pages serves the `_ds/` assets.

## Build and validation

Use Python 3 directly; no dependency installation or package manifest is required.

The generator usage is:

```bash
python3 tools/sitegen.py <home.dc.html> <design-output-directory> <repository-directory>
```

For example, from the repository root:

```bash
python3 tools/sitegen.py "Own Patch Landing.dc.html" ../design-output .
```

The generator:

- Rebuilds `index.html`.
- Rebuilds each entry in `PAGES`.
- Rewrites `.dc.html` navigation links to public site paths.
- Rebuilds `sitemap.xml`.

Validate the Python source by compiling it without generating output:

```bash
python3 -m compileall -q tools
```

Check individual JavaScript files directly:

```bash
node --check support.js
node --check image-slot.js
```

To preview the static site, serve the repository root:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000/`. This repository has no test suite or linter configuration.

## Page and SEO conventions

- Keep canonical URLs under `https://ownsearch.co.uk/`.
- Public guide URLs omit `.html` and correspond to the slugs in `tools/sitegen.py`.
- Preserve the `<meta name="viewport">`, canonical, robots, Open Graph, Twitter, and JSON-LD metadata in the page head.
- Use UK English and British pound formatting in customer-facing copy.
- Keep the existing inline visual and design-system patterns rather than introducing a separate CSS build or framework.
- Update `sitemap.xml` through `tools/sitegen.py` rather than editing its URLs manually.
- Preserve `.nojekyll` and `CNAME` when changing deployment structure.

## Generator boundaries

Guides are generated from the `PAGES` dictionary in `tools/sitegen.py`. Add or change guide content there, not only in the generated `*.html` file.

The home page body is taken from the supplied design HTML; `tools/sitegen.py` merges it with existing SEO metadata and consent tracking. The generator deliberately preserves the existing index head and replaces or regenerates page bodies.

Before accepting generated output, check:

- Guide links use public slugs without `.dc.html`.
- JSON-LD remains valid and uses `https://ownsearch.co.uk/`.
- The sitemap includes all published guide paths.
- Gojiberry and Microsoft Clarity remain behind the existing analytics consent flow.

## Brand and analytics behavior

Read `brand-voice.md` before SEO or content work. Follow its language and positioning conventions and do not claim customer results or rankings that are not evidenced.

Visitor analytics are opt-in. `CONSENT` in `tools/sitegen.py` stores the choice in `localStorage` and only starts Gojiberry and Microsoft Clarity after acceptance. Any consent, privacy, or analytics change must preserve the no-tracking-before-consent behavior.

# SEO Agent — ownsearch.co.uk

## Skills Available
- /skills/gap-finder.md — keyword discovery and monitoring
- /skills/opportunities-finder.md — new keyword discovery and monitoring
- /skills/competitor-intel.md — competitive intelligence
- /skills/brand-writer.md — content planning and article writing
- /skills/audit-content.md — police for duplication that google won't like

## Session Start Protocol
1. Confirm which skill(s) are being used today
2. Read the relevant skill file(s) before any action
3. Read brand-voice.md before any content task
4. Check /reports/ for the most recent gap analysis before running downstream skills

## File Structure
/skills/          — skill instruction files
/reports/         — weekly outputs (gap analysis, competitive intel, content plans, summaries)
/drafts/          — article drafts pending review and publish
brand-voice.md    — brand voice profile (updated weekly)
.env              — API credentials (GSC, Ubersuggest)
