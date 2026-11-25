# Marketing refresh and SEO handoff

Reviewed November 25, 2026. Primary domain selected by the owner: **https://flowershop-pos.com/**.

## What changed

The previous site already had 14 static pages, actual demo screenshots, unique basic descriptions and a searchable manual. It lacked canonical URLs, sharing metadata, structured page/breadcrumb metadata, a sitemap, robots guidance and a not-found page. Multiple reachable domains could compete as copies of the same site. A CSS font import added an external request before font loading, and screenshots used original JPEGs at every display size.

The refresh adds a clearer florist POS homepage and keyboard-accessible workflow tabs, useful FAQ and migration pages, updated Wire-Out/House Account guidance and an order-removal task. The manual retains existing task IDs. The credit-card workflow is explicitly manual/external; Stripe, standalone reader payments and payment links remain future work. The site does not advertise an implemented Stripe connection or invent prices, customer counts, reviews or performance scores.

All 16 indexable pages have unique titles/descriptions, canonical URLs on the selected domain, matching Open Graph/Twitter cards and JSON-LD WebSite/Organization/WebPage metadata. Feature pages have hierarchical breadcrumbs. This is descriptive structured data, not a claim of eligibility for Google's software-app rich results; there are no fabricated reviews, ratings or offers. The dated screenshot provenance remains accurate.

The sitemap contains the 16 canonical pages, uses `/` for the home URL and excludes 404. `robots.txt` allows crawling and points to that sitemap. The 404 page is noindex. HTML content, manual steps and FAQ answers are present without JavaScript. Tabs progressively enhance ordinary links; manual search and feature filters remain client-side conveniences.

Thirteen real demo captures now have 640px and 1280px WebP alternatives; the other five keep their existing original images, intrinsic dimensions, useful alt text and lazy loading below the first screen. The hero is prioritized and originals remain linked. The optimized 1280px set is 698,448 bytes versus 1,370,106 bytes for its corresponding original JPEGs, about 49% smaller in aggregate. This is an asset-size comparison, not a measured speed or Core Web Vitals score. System fonts remove the external CSS font import. CSS/JS references include content version hashes.

## Deploy the complete site

1. Build from reviewed source with `python3 -B site/build.py`, then run `python3 -B scripts/check_site.py`, `python3 -B scripts/check_seo.py` and `node --check dist/assets/site.js`.
2. Deploy **all contents of `dist/`**, including the responsive images, sitemap, robots file and 404 page. Existing `.html` feature/manual URLs are preserved. The canonical deployment is the domain root; do not copy the site into a subdirectory while retaining root-domain canonicals.
3. Serve the canonical domain over valid HTTPS with a successful response for each page and its assets. Give nonexistent routes an actual 404 response; do not rewrite every URL to the homepage. The included not-found document alone does not set the HTTP status on arbitrary hosts.
4. Adapt `deploy/nginx-marketing.conf.example` to the server's existing virtual hosts, root and TLS certificate paths. It is a reference configuration, not something applied by the static build. TLS certificates must cover alias hostnames before HTTPS can redirect them. Validate the installed config with `nginx -t` before reloading. Do not replace unrelated virtual hosts.
5. Redirect `flowershoppos.com`, applicable `www` aliases and the older marketing host `flower-shop-pos.stratadevplatform.com` permanently to `https://flowershop-pos.com`, preserving page paths and query strings. Normalize `/index.html` to `/`. Do not redirect the production POS at `gardengate.stratadevplatform.com` or the public sample POS at `demo-shop.stratadevplatform.com`.

| Request | Expected result after server configuration |
| --- | --- |
| `https://flowershop-pos.com/` | 200; canonical points to itself |
| `https://flowershop-pos.com/manual.html#wire-out` | 200; existing task remains accessible |
| `https://flowershoppos.com/orders.html?ref=shop` | 301 to `https://flowershop-pos.com/orders.html?ref=shop` |
| `https://www.flowershop-pos.com/features.html` | 301 to the same path on the non-www primary domain |
| `https://flower-shop-pos.stratadevplatform.com/manual.html` | 301 to the primary domain's manual |
| `/index.html` | 301 to `/` |
| `/not-a-real-page` | HTTP 404 with the helpful not-found page |
| `/robots.txt`, `/sitemap.xml` | 200 and the primary domain's crawl configuration |

Fragments such as `#wire-out` are handled by the browser, not sent to the web server. Preserve existing anchor IDs in the generated pages. Do not use robots blocking or browser-only redirects to consolidate aliases, and do not point every feature canonical at the homepage.

## Search Console and follow-up

After deployment, the domain owner should verify the canonical property in Google Search Console, submit `https://flowershop-pos.com/sitemap.xml`, inspect the home/manual/representative feature URLs and check indexing/redirect coverage. Use URL Inspection and the Rich Results Test for appropriate checks; structured metadata does not guarantee ranking or special search presentation. If the old host has an established Search Console property, review Google's site-move procedure before a production hostname consolidation. No Search Console account, verification token, analytics service or DNS configuration has been changed by this PR.

Track search queries, clicks, demo visits and contact inquiries after the new pages are indexed. Measure actual mobile/desktop performance on the deployed host before claiming a score or traffic improvement. Cache and compression behavior depend on the host; Brotli/gzip can be enabled there without recompressing WebP/JPEG assets.

## Validation and limits

Local static checks cover page/asset/task links, source sets, attribution, one h1/title per page, unique SEO metadata, canonical consistency, sitemap parity, valid JSON-LD and sharing-image existence. Browser checks verified the rendered homepage, workflow selection with mouse and arrow keys, manual search returning the revised House Account Wire-Out task, and the visible FAQ explaining Stripe's future status. Dedicated phone viewport testing and live-host performance measurement were not completed in this environment; responsive CSS and accessible navigation are retained but should receive a real phone check at rollout.

The web research fetch could not retrieve the live marketing domains during this task, so their current redirects, indexing, TLS and runtime headers are unverified. No production webserver or DNS changes were applied. Canonical metadata is ready in the source; aliases require the deployment configuration above. Keep the actual-demo screenshot dates and original captures; these WebP variants are format/size optimizations, not newly captured UI.

## Primary guidance

- [Google SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide).
- [Canonical URLs and duplicate consolidation](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls).
- [Site moves and URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes).
- [Software app structured data requirements](https://developers.google.com/search/docs/appearance/structured-data/software-app).
