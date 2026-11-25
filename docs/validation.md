# Website refresh validation — November 22, 2026

## Source and scope

Refreshed the existing static marketing repository, preserving its page URLs, hosting/data-ownership positioning, contact destination and Strata/Garden Gate attribution. New pages are `register.html`, `wire-services.html` and `manual.html`. Product claims and task instructions were checked against the POS feature, retail-register, payroll, printing, installation and FSN guides at build `2e2d0deaa7ec2953fba8c8feecb90a2087492d62`, and the live demo Settings build. No POS application code or production data was changed.

## Automated checks

- Python stdlib build: 14 pages, 10 feature tours, 43 manual tasks in 13 chapters.
- Page checker: every local link, asset and cross-page task fragment resolves; no duplicate IDs; one title/h1 per page; image alt attributes; required attribution present.
- Browser JavaScript passes `node --check`.
- Rebuild determinism checked before commit; workflow verifies generated HTML stays synchronized with the source.
- Screenshot dimensions match the saved original JPEG bytes; all captures are attributed in `docs/screenshots.md`.

## Browser review

- Desktop homepage and manual reviewed in the managed browser at approximately 1363px. Real screenshots load and expand via original-image links.
- Feature search finds barcode/register and floral-recipe/FSN content. Category filtering finds Payments & accounts under Track the money.
- Manual search for “floral recipe” finds and opens exactly the FSN recipe task. An unmatched query shows the empty state; Clear restores all 43 tasks and chapter links.
- Expand all opens 43 tasks; Collapse all closes them. A direct `manual.html#house-accounts` link opens and scrolls to the correct task. Search and fragment navigation remain local to the static page.
- With scripts disabled in a sandboxed frame, all 43 task guides remain present and native disclosures open their instructions.
- Mobile review used a real 390px iframe viewport (375px layout area after its scrollbar): no horizontal document overflow. Menu opens and Escape closes it; manual search returns the same task result. This is responsive-layout review, not a physical-device or every-browser certification.
- Print manual prepares all 43 task bodies independently of the current search. Returning from the browser print call preserves the previous query, visible task and open states. The remote browser did not expose a native print-preview/PDF output; physical printing and final PDF pagination were not certified here.

Screenshots of the reviewed website and manual were captured separately for the requester; these development review images are not product screenshots and are not shipped as product UI examples. Browser-extension metadata errors were visible in the remote browser log; they originate from the browser extension, not the site bundle.

## Release notes

Merge/deployment are separate from preparing this change. The repository’s static host must publish the checked-in `dist/` files after merge. The added Website checks workflow validates build/link integrity and JavaScript syntax; live SMTP, hardware printing, card terminals and FSN sends are outside this marketing-site validation. Keep manual task IDs stable when updating instructions so feature-page and support links continue to work.

## Website review images

These show the marketing site, rather than product mockups. The screens inside the pages come from the live demo captures documented above.

![Refreshed desktop homepage](previews/home.jpg)

![Browsable product manual](previews/manual.jpg)

## November 25 marketing and SEO refresh

See [SEO and deployment validation](seo-and-deployment.md) for the canonical domain, new crawl metadata, asset-size comparison, browser checks and verification limits. The current guidance is reviewed against the maintained product documentation; the screenshot capture date remains November 22.
