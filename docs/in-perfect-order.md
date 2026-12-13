# In Perfect Order

The December 2026 design keeps the existing page URLs and the original 44 task IDs. The guide now includes 60 tasks in 15 chapters. The design uses the original flower mark, live HTML and a sample Today screen over a separate shop-counter image. Text, navigation and buttons remain accessible when the photo is unavailable.

## Where links lead

- **Explore the demo** opens the public, hourly-reset sample shop. The monitor and guided tour use local images. The tour never submits an order.
- **Customer Portal** has direct **Log in** and **Create account** links in the main menu and footer. Both lead to the Strata portal in a separate tab. The marketing website never collects credentials.
- **Showcase clients** link only to the public roots of King William Florist and Audrey’s Florist. Do not substitute client staff URLs or a POS path.
- **Request an integration** starts a draft to Strata. The sender describes their vendor and workflow before sending it. No credentials, customer records or card information are needed.
- The footer retains the existing Garden Gate storefront credit.

## Images and data

The [demo images](screenshots.md) remain unchanged. The guide reflects the workflow documentation and product screens reviewed in December 2026. Some November screenshots show an earlier menu or an empty field. Screenshots are examples, and optional integrations depend on setup.

The hero and Today image load immediately. An intersection observer loads the remaining homepage images shortly before they enter view. The HTML reserves their space. Other feature pages keep the existing responsive screenshot files and native lazy loading. Guide and tour enlargements load when requested. Motion respects the visitor’s reduced-motion preference.

- `counter.webp` and `florist.webp` are illustrative flower shop scenes. The screen on the counter uses the original demo JPEG.
- `drop.webp` depicts a fictional hotel delivery. The example name, time, receiver and drawn signature in the illustrated report are fictional. The separate report capture on the deliveries page shows exactly what the sample app recorded.
- `grand.webp` and `ruby.webp` use the corresponding Flower Shop Network catalog photos from the public product listings for [Grand Expression](https://www.audreysflorist.com/product/va0110723/grand-expression) and [Robust Ruby](https://www.audreysflorist.com/product/ch0110123/robust-ruby). The listings supply the product codes and ingredients. The example charges, split and payout are illustrative. These are local examples with no live wire connection.
- `bloom.webp` and `audrey-shop.jpg` illustrate the featured [King William](https://king-william.stratadevplatform.com/) and [Audrey’s](https://www.audreysflorist.com/) storefronts. Catalog and storefront images belong to their respective owners.
- DM Sans and Cormorant Garamond are served locally. Their Open Font Licenses are included in the assets folder.

## Release checks

Run the [repository checks](../README.md) and rebuild twice to check reproducibility. Test the mobile menu and keyboard dismissal, a portal link in each navigation area, the guided tour and enlarged screens, both wire examples, and a direct task link such as `manual.html#fsn-inbox`. A search followed by Clear should restore the prior open tasks. Check the printed guide and sample handoff on the shop's intended paper size before distributing printed copies.

This static site has no customer database, API keys, account forms or payment submission endpoints. Publishing the marketing host is separate from the source change.
