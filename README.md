# Own Search — landing page

Static landing page for **ownsearch.co.uk**, originally exported from Claude Design and now edited in this repository. Served with GitHub Pages.

## Publish

```bash
gh repo create ChrisGrigg/own-patch --public --source=. --push
gh api -X POST repos/ChrisGrigg/own-patch/pages -f "source[branch]=main" -f "source[path]=/"
```

Live in a minute or two at https://ownsearch.co.uk/

## Custom domain

The site is served at https://ownsearch.co.uk (set by the `CNAME` file). DNS at the registrar:

- `A` records for the apex (`@`) to 185.199.108.153, 185.199.109.153, 185.199.110.153 and 185.199.111.153
- a `CNAME` record for `www` to `chrisgrigg.github.io`

Then in the repo: Settings, Pages, tick **Enforce HTTPS** once the certificate is issued.

## Files

- `index.html` — the page (both the Home and Free video audit views). Edit it directly; it is the source
- `seo-for-tradesmen.html`, `google-business-profile-optimisation.html`, `free-local-seo-audit.html`, `how-to-rank-higher-on-google-maps.html`, `local-seo-cost.html`, `best-value-local-seo-services.html`, `google-my-business-is-now-google-business-profile.html` — guide and blog pages, served without the `.html` (e.g. `/local-seo-cost`)
- `google-review-calculator.html` — free tool, served at `/google-review-calculator`; its markup and logic live in `tools/sitegen.py` (`review_calculator`, `CALC_SCRIPT`)
- `google-business-profile-suspended.html` — free suspension checklist, served at `/google-business-profile-suspended`; built from `SUSP_ITEMS`, `suspension_checklist` and `SUSP_SCRIPT` in `tools/sitegen.py`
- `google-review-qr-code-generator.html` — free QR code and printable card tool, served at `/google-review-qr-code-generator`; built from `QR_TOOL`, `review_qr_tool` and `QR_SCRIPT` in `tools/sitegen.py`, and uses `vendor/qrcode.js` (qrcode-generator 2.0.4, MIT)
- `google-review-removal.html` — free review removal checker, served at `/google-review-removal`; built from `RR_ITEMS`, `review_removal_checker` and `RR_SCRIPT` in `tools/sitegen.py`. The three review tools link to each other through `REVIEW_TOOLS`
- `customer-lifetime-value-calculator.html` — free customer value calculator, served at `/customer-lifetime-value-calculator`; built from `CLV_FIELDS`, `customer_value_tool` and `CLV_SCRIPT` in `tools/sitegen.py`. Its form is a video audit request
- `privacy-policy.html`, `terms.html` — legal pages
- `seo-services.html` — SEO services page (standard, non-local SEO)
- `sitemap.xml`, `robots.txt` — for Google Search Console and crawlers
- `CNAME` — the custom domain
- `og-image.png`, `og-image-seo-services.png` — social share images, drawn by `tools/og_image.py`
- `tools/sitegen.py` — builds the guide, tool and legal pages, the home footer links and `sitemap.xml`. Run `python3 tools/sitegen.py` from the repository root
- `chris-grigg.jpg` — About section photo
- `support.js`, `image-slot.js` — page runtime
- `vendor/` — React 18.3.1 served locally (same files the runtime would fetch from unpkg)
- `_ds/` — design-system styles
- `.nojekyll` — serve files as-is (needed for the `_ds` folder)
