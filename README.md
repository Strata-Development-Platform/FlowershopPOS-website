# Flower Shop POS website

The product site and searchable Product Manual for Flower Shop POS, maintained by Strata Development Platform in conjunction with The Garden Gate Florist. The [POS application](https://github.com/Strata-Development-Platform/Flower-Shop-POS) lives separately. This website is a static site: no server application or JavaScript dependencies are required in production.

## Build, check and preview

```sh
python3 -B site/build.py
python3 -B scripts/check_site.py
python3 -B scripts/check_seo.py
node --check dist/assets/site.js
python3 -m http.server 8080 --directory dist
```

Open http://localhost:8080. Deploy the contents of `dist/` to the static host’s document root. The canonical public origin is **https://flowershop-pos.com/**, selected by the owner. Existing feature-page URLs are preserved. See [SEO and domain deployment](docs/seo-and-deployment.md) for alias redirects, TLS, sitemap submission and verification. The optional `npm run dev` command starts a development-only Python server and accepts `--host`, `--port` and `--strictPort` for managed previews.

## Editing

The **In Perfect Order** design combines an illustrated shop counter with the real Today screen, a guided tour, wire-in recipes, delivery proof, storefronts and the searchable guide. See [design, image sources and release checks](docs/in-perfect-order.md).

- `site/build.py` renders pages from the templates in `site/`. The customer portal and public demo URLs live here.
- `site/page.html` defines navigation and the footer. The homepage, guide, tour, icons, wire-in tickets and signed delivery example have separate HTML templates.
- `site/changes.py` feeds the public changelog and homepage date. Prepend a dated entry using the date the change reached the main product branch in Eastern time. The timeline starts with commit `5bbac23` on November 15, 2026. Month links and the first-build shortcut are generated from the entries. Combine changes on the same day and include the product PR numbers in a source comment for verification.
- `site/storefront.html` follows a fictional online order through the POS and delivery. Its live example links to King William Florist’s public site. Keep staff links and real order details out of this example.
- `site/features.py`: feature tour content and configuration requirements.
- `site/manual.py`: manual chapters and task guides with stable individual IDs. Each task has its menu path, access guidance, steps, relevant limitations and optional screenshot.
- `site/screenshots.json`: intrinsic JPEG dimensions; update when replacing a capture.
- `site/seo.py`: canonical origin, page titles, structured metadata and crawler files.
- `site/questions.py`: FAQ answers shared with the homepage.
- `dist/assets/site.css` and `site.js`: responsive presentation, feature filtering, manual search, deep links, expansion and print behavior.
- `dist/assets/demo/pos-demo-*.jpg`: original screenshots from the actual demo POS. Open an image link from a page for its full resolution.
- `site/optimized-screenshots.json`: the captures with published responsive alternatives; other images use the existing originals.
- `scripts/optimize_screenshots.py`: regenerate checked-in WebP variants from the original JPEGs (Pillow required only for this optional asset step, not site builds).

Run the build after editing Python sources and commit generated HTML alongside the sources. The GitHub workflow checks deterministic generation, all local page/asset/fragment links, required attribution and JavaScript syntax. Search is entirely client-side and works without a service or search account. Without JavaScript, readers can still browse all chapters and open native task disclosures. Printing includes the complete manual, even when search is active, then restores the reader’s previous state.

Check claims and instructions against the current POS documentation before editing. The demo page identifies the sample screen build and capture date. It distinguishes offline payment recording from card processing, provider reference information from saved ticket amounts, and invoice-date sales from collection-date money received. Do not publish real shop data, credentials or customer records in screenshots. See [screenshot provenance](docs/screenshots.md) and [validation notes](docs/validation.md).

## Buyer pages and release verification

The [buyer search guide](docs/buyer-search.md) covers domain setup, deployment checks, directory copy and the 28-day Search Console comparison. Edit USD amounts in `site/pricing.py` and the corresponding rate assertions in `scripts/check_seo.py`. Review vendor links and the dated comparison in `site/compare.html` together. Keep the six exercises in `site/checklist.py` aligned with the blank PDF under `dist/assets/`.

In addition to the build and checks above, run the following checks.

```sh
node scripts/test_redirects.mjs
python3 -B scripts/test_search_report.py
```

For optional browser tests, make Playwright and Chromium available in your development environment. Serve `dist/` at http://127.0.0.1:8691/ and run `node scripts/test_buyers.cjs`. Set POS_TEST_CHROMIUM to a local Chromium executable when needed. The suite blocks third-party requests. After deployment run `python3 -B scripts/check_live.py` from the exact revision served.
