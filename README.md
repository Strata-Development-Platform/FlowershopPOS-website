# Flower Shop POS website

The product site and searchable Product Manual for Flower Shop POS, maintained by Strata Development Platform in conjunction with The Garden Gate Florist. The [POS application](https://github.com/Strata-Development-Platform/Flower-Shop-POS) lives separately. This website is a static site: no server application or JavaScript dependencies are required in production.

## Build, check and preview

```sh
python3 -B site/build.py
python3 -B scripts/check_site.py
node --check dist/assets/site.js
python3 -m http.server 8080 --directory dist
```

Open http://localhost:8080. Deploy the contents of `dist/` to the static host’s document root. Relative page, asset and task links also work under a path prefix. Existing feature-page URLs are preserved. The optional `npm run dev` command starts a development-only Python server and accepts `--host`, `--port` and `--strictPort` for managed previews.

## Editing

- `site/build.py`: page layouts, homepage, demo guide and shared navigation/footer.
- `site/features.py`: feature tour content and configuration requirements.
- `site/manual.py`: manual chapters and task guides with stable individual IDs. Each task has its menu path, access guidance, steps, relevant limitations and optional screenshot.
- `site/screenshots.json`: intrinsic JPEG dimensions; update when replacing a capture.
- `dist/assets/site.css` and `site.js`: responsive presentation, feature filtering, manual search, deep links, expansion and print behavior.
- `dist/assets/demo/pos-demo-*.jpg`: original screenshots from the actual demo POS. Open an image link from a page for its full resolution.

Run the build after editing Python sources and commit generated HTML alongside the sources. The GitHub workflow checks deterministic generation, all local page/asset/fragment links, required attribution and JavaScript syntax. Search is entirely client-side and works without a service or search account. Without JavaScript, readers can still browse all chapters and open native task disclosures. Printing includes the complete manual, even when search is active, then restores the reader’s previous state.

Check claims and instructions against the current POS documentation before editing. The manual identifies the reviewed POS build/date. It distinguishes offline payment recording from card processing, provider reference information from saved ticket amounts, and invoice-date sales from collection-date money received. Do not publish real shop data, credentials or customer records in screenshots. See [screenshot provenance](docs/screenshots.md) and [validation notes](docs/validation.md).
