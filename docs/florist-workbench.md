# Florist’s Workbench marketing direction

Selected by the shop owner on November 25, 2026 from three visual concepts. This implements concept 1 in the existing static marketing repository; no POS application code, production records, DNS or hosting configuration is changed.

## Presentation

- Cream paper, evergreen text and buttons, restrained terracotta details, warm editorial serif headings and readable system body fonts.
- A photographic workshop hero with live HTML text and links. The photograph is not a flattened website screenshot.
- Counter, design bench, delivery and office tabs with small line sketches, paired with the existing actual demo screenshots.
- An origin story grounded in the Garden Gate / Strata collaboration, and the existing data ownership and feature-retention commitments.
- Shared navigation, feature tours, migration pages and searchable product manual follow the same style. Existing URLs, canonical domain (`https://flowershop-pos.com/`), metadata, task anchors and footer attribution are preserved.
- Main navigation collapses at 1000px. The hero stacks below 800px; tour tabs form a two-column grid on phones. Motion follows the reduced-motion preference. No external font request is needed.

## Asset provenance

`dist/assets/workbench-{640,960,1600}.webp` are responsive encodings of a new image generated with the built-in image generation tool for this design. They depict an illustrative florist workspace, not an actual photograph of The Garden Gate Florist. They do not contain product UI, a computer screen, text or private shop records. At widths 640, 960 and 1600 the files are approximately 58, 104 and 212 kB respectively. Only the original generated photo is resized and encoded; the whole concept mockup is never used as the website.

Generation prompt:

> Create a photorealistic editorial photograph to use as the hero background for the Florist’s Workbench website design. Only a photographic asset: no typography, labels, logos, UI, screens, computers or watermarks. Wide landscape, around 3:2. An independent neighborhood flower shop design bench in warm afternoon window light. Concentrate a loose mix of peach dahlias, soft pink garden roses, white filler flowers and foliage in a clear glass vase on the right half. Walnut bench, one pair of snips, rolled kraft paper and dusty rose ribbon; blurred galvanized flower buckets and wood shelves behind. Rich wood grain, deep evergreen shadows, amber window light and restrained pastel flowers. Keep the left third quiet and low-detail to meet a cream HTML text panel. No people or hands. Natural photographic detail, believable working-shop imperfection rather than bridal luxury.

The flower mark extends the existing petal SVG with a stem, leaves and the new palette. Shop-day sketches and paper grain are native SVG/CSS. No generated screenshot replaces any `assets/demo/pos-demo-*.jpg` or its existing WebP derivatives. See [screenshot provenance](screenshots.md).

## Validation

- Static build: 16 public pages, 10 feature tours and 44 task guides; custom 404 checked separately.
- Local page, image, srcset and fragment references resolve; one title/h1 and required Garden Gate attribution on each applicable page.
- Canonicals, unique metadata, real demo sharing images, JSON-LD, sitemap and robots remain valid.
- JavaScript syntax and deterministic rebuild checked.
- Browser review: desktop at roughly 1348px, a real 390px iframe viewport (375px layout area after its scrollbar), and an 820px iframe viewport (805px layout area). Tour clicks and keyboard End navigation, feature search, manual search/Clear, phone menu open/Escape, visible image loading and horizontal overflow were reviewed. Temporary responsive-review frames are not shipped.
- Manual search for “floral recipe” opens the one matching task on the phone layout. The original 44 task IDs and their print behavior remain in place. No physical-device, every-browser or physical-print certification is implied.

The source PR and deployment remain separate. Publish the checked-in `dist/` directory on the existing marketing host after merge; do not substitute the Garden Gate production POS URL for the marketing site or its public demo.
