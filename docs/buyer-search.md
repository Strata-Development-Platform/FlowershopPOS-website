# Florist buyer search and launch checklist

Prepared December 19, 2026 for the Flower Shop POS marketing site. This document is outside the public web root.

## Deployment and measurement

1. Build the entire site as described in the README. Deploy the contents of `dist/` at the domain root, including the fillable PDF. Preserve the real 404 response. The demo and customer portal are separate applications.
2. For nginx, use the existing [example](../deploy/nginx-marketing.conf.example) with your actual server root and certificates. For a Cloudflare deployment, the optional [Worker](../deploy/marketing-redirects.mjs) can instead run on the proxied marketing routes `flowershop-pos.com/*`, `www.flowershop-pos.com/*` and `flower-shop-pos.stratadevplatform.com/*` in their respective zones. Use full TLS to the origin and remove competing forwarding rules on those routes, particularly the old HTTP redirect to Strata. Confirm domain ownership and TLS before enabling aliases. The Worker only normalizes GET and HEAD on these three hosts. It leaves the demo, portal and client applications alone. Keep the previous configuration available for rollback.
3. Run `node scripts/test_redirects.mjs` before rollout and `python3 -B scripts/check_live.py` after rollout. The second command checks the public site against the local build, including direct 301 destinations, query preservation, the sitemap, HTML metadata, asset versions, the PDF and 404 status. If a staging URL or an asset challenge appears, check the edge configuration before requesting indexing.
4. In the domain’s verified Search Console property submit [the sitemap](https://flowershop-pos.com/sitemap.xml). Inspect the homepage, pricing, comparison, migration, checklist, workflow and workshop URLs after the release. Check the Google-selected canonical. Keep the old sitemap location, public feature URLs and root homepage.
5. Record two non-overlapping 28-day periods with the same country, device and Web search filters. Choose the last complete 28 days before release and a complete period after indexing. Export each Performance report as English CSV, unpack into separate private directories and run `python3 -B scripts/search_report.py /path/to/before /path/to/after`. The command uses Queries.csv and Pages.csv. Store raw exports outside the repository. The groups are heuristics. “Flower shop POS” can be either a generic search or a brand query. Competitor terms take precedence. Export limits and anonymized queries can make the two dimensions differ. Never add those dimensions together. Flag holiday effects including Valentine’s Day.

The pre-release read on December 19 found 18 sitemap pages returning 200, 97 links to the index alias and HTTP forwarding to the older Strata hostname. The public migration page still had its earlier title. This is a technical baseline, not a traffic or rank measurement.

## Action events

The site emits a local `flowershop:action` event and pushes the same two fields (`event`, `page`) to an existing data layer when available. No analytics vendor, storage, cookie, profile identifier or network tracker is installed. Configure your approved collector separately. Avoid collecting entered text, full URLs or query strings. The marketing pages never receive POS account or order data.

| Event | Interpretation |
| --- | --- |
| florist_demo_click | Outbound demo link selected. Track successful demo starts separately in the demo application. |
| florist_tour_open, florist_tour_finish_click | Local screenshot tour opened or Finish selected. Visitors can jump between steps. |
| florist_worksheet_click, florist_worksheet_column_complete | PDF link selected or all six choices marked in a vendor column, including skips. Neither proves live task completion. |
| florist_estimate_change | A pricing control changed. |
| florist_quote_click, florist_migration_click, florist_email_click, florist_phone_click | A contact link was selected. Compare with actual inquiries and qualified shops in the sales log. |
| florist_referral_g2, florist_referral_capterra, florist_referral_association, florist_referral_educator | A tagged resource opened. No credit follows a visitor between pages. |
| florist_workshop_link_copied | The browser confirmed a copy of the canonical workshop link. |

## Directory and educator materials

A public search on December 19 did not identify a verified listing for Flower Shop POS by Strata Development Platform. Check [G2](https://sell.g2.com/claim-your-profile) and [Capterra](https://www.capterra.com/vendors/) by company, product and domain before creating a new entry. Use the account controlled by the business. Do not claim another provider’s similarly named product.

**Product name**  Flower Shop POS

**Publisher**  Strata Development Platform

**Short description**  Flower Shop POS helps independent florists manage phone and counter orders, design tickets, house accounts, delivery proof and wedding proposals. Shops can add an online storefront, use managed hosting or run their own installation. The team quotes Floranext migration separately based on how much history the shop wants to keep. With permission, a technician can review the Floranext account to verify the export size. Live Flower Shop Network access requires FSN approval. The software is in alpha.

**Pricing**  Use the [published rates](https://flowershop-pos.com/pricing.html) after launch. Both managed plans include support. The storefront plan includes a standard storefront. Quote custom designs separately based on requested features beyond that storefront. The self-hosted support contract is a separate service. Avoid presenting it as the managed POS price. Use fictional demo captures and the flower mark in the marketing repository. Do not upload customer data.

| Audience | Suggested destination |
| --- | --- |
| G2 | https://flowershop-pos.com/?utm_source=g2&utm_medium=referral&utm_campaign=florist_guide |
| Capterra | https://flowershop-pos.com/?utm_source=capterra&utm_medium=referral&utm_campaign=florist_guide |
| Association newsletter | https://flowershop-pos.com/florist-pos-workshop.html?utm_source=association&utm_medium=referral&utm_campaign=florist_guide |
| Instructor | https://flowershop-pos.com/florist-pos-checklist.html?utm_source=educator&utm_medium=referral&utm_campaign=florist_guide |

### Draft for florist educators

Subject — A 15-minute software buying exercise for your florists

We developed Flower Shop POS with The Garden Gate Florist in Orangeburg, South Carolina. We’ve put together a free hands-on exercise for comparing software. Participants can test a funeral delivery deadline, a partial payment, a wedding deposit and three other tasks using the same fictional orders with any vendor. Could this be useful in an upcoming class or member newsletter?

The [facilitator guide](https://flowershop-pos.com/florist-pos-workshop.html) includes a fillable worksheet and needs no registration.

Jonathan Covington
Flower Shop POS Team

Consider the [Society of American Florists education program](https://safnow.org/events-education/) as a prospective audience. No endorsement or partnership is implied. Use the tagged link for the intended audience once the pages are live.

### Draft for existing users

Once a real review profile is verified, use the platform’s own review link and send the same invitation to eligible users regardless of their feedback.

> Would you share your experience with Flower Shop POS? A specific example of what worked well and what you’d change would help other florists compare systems. Please leave out customer names, account details and order information. A review is optional and has no effect on support.

Before expanding to Hana or OneStem, compare impressions, clicks, qualified inquiries and requests from shop owners. Only add another comparison when there is demand and verifiable information.
