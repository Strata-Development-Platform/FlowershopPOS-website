# Screenshot provenance

Captured November 22, 2026 from **https://demo-shop.stratadevplatform.com/** using its signed-in sample owner account. The Settings screen visibly identified build **2e2d0deaa7ec2953fba8c8feecb90a2087492d62**. Original screenshots are retained as browser JPEG captures; responsive WebP derivatives are generated only for display size and compression; no product UI has been composited, relabeled or generated. The website scales the images and links to the original full-resolution capture.

The user explicitly authorized enriching the fictional, hourly-reset demo. We created a seasonal House Account order (sample order 1069), added a design note and marked it Ready for Delivery, and created a fictional paper-ticket delivery (DEMO-PAPER-104). The register screenshot contains an unsaved arrangement/card/plant cart; it does not represent a real completed payment. No production integration credentials, live card charges, outgoing wire orders or customer emails were created for these images. Existing sample data supplies the other screens.

| File suffix (all `dist/assets/demo/pos-demo-*.jpg`) | Capture |
| --- | --- |
| register | Actual full-window register with three fictional cart items and receipt totals |
| catalog | Scrollable product picker in that register |
| today | Today after saving the seasonal sample order |
| orders | Searchable sample order history |
| ticket | Seasonal sample ticket with sender, recipient and fulfillment information |
| deliveries | Day dispatch board with preparing and ready-for-driver work |
| customers | Sample customer list and known house balances |
| accounts | All open sample house accounts; includes the demo’s visible historical verification notice |
| accounting | Actual POS sales summary and tender breakdown |
| events | Populated event pipeline and upcoming proposals |
| staff | Weekly totals filtered to sample worker Dana Murph |
| timesheet-grid | Monday–Sunday grid with punches, unpaid breaks and paid time |
| settings | Administrator shop configuration, including Running build |
| printing | Actual station, receipt and ticket configuration controls |
| wire-services | Expanded Development FSN inbox entry; no acceptance/refusal performed |
| delivery-log | Office-entered fictional paper delivery with recipient, notes and mileage |
| delivery-report | Branded paper-delivery report showing uncollected proof honestly |
| delivery-proof | Existing order 1007 demo report with a collected sample image; signature/location absent as labeled by the app |

Some captures deliberately show missing evidence or verification requirements. Do not describe those examples as verified balances, captured GPS or collected signatures. The latest FSN photo/recipe reference functionality is grounded in the product source guide; an inbox screenshot does not claim all optional provider metadata was supplied in the demo. The earlier `*.webp` assets on main may remain for compatibility; refreshed pages reference the new JPEG set.

When refreshing: use the sample environment, check the Running build, collect sufficiently detailed fictional records through the UI, capture original browser bytes, update intrinsic dimensions in `site/screenshots.json`, review the complete image for private information, and rebuild/check the site. Never use a real shop screenshot or add private API credentials to the public sample shop.

## Responsive variants — November 25, 2026

The refresh retains every original JPEG and generates 640px/1280px WebP versions for the thirteen captures listed in `site/optimized-screenshots.json` using `scripts/optimize_screenshots.py`. These are resized/encoded copies of the same capture, not new screenshots or redesigned interfaces. Image links still open the original JPEG. The original capture date and fictional-record provenance above remain unchanged.
