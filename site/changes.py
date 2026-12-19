"""Selected POS changes, newest first. Use the merge date in America/New_York.
Each entry has an ISO date, headline, link label, relative URL and shop-facing notes.
PR numbers in comments refer to Flower-Shop-POS, not the marketing repository.
"""

CHANGES = [
    # 209, 212–220
    ('2026-12-18', 'Find an order by the last four digits', 'Look up a payment', 'manual.html#card-search', [
        ('Order search', 'Owners and administrators can narrow results to saved card endings. Customer receipts can show the last four digits when available. Expiration dates stay off customer copies.'),
        ('Quick Ticket Entry', 'Copy the subtotal, delivery charge, tax, card fee and final total from paper. The amount you enter as the final total determines the payment or balance.'),
        ('Delivery', 'Drivers can call a recipient, attach a photo from their gallery and confirm a handoff without GPS if the phone can’t get a location.'),
        ('Event proposals', 'Build a recipe from searchable flower and supply lists. The shopping list combines quantities across arrangements while costs stay on the shop’s worksheet.'),
        ('Timeclock', 'Employees can install a separate Timeclock app and use a clock password that gives them no access to the POS.'),
        ('Today', 'Delivered, taken and cancelled orders move to the bottom so staff can see the work still due.'),
    ]),
    # 203, 208
    ('2026-12-17', 'Save unfinished orders and direct payments', 'Review payment options', 'accounting.html', [
        ('Order entry', 'Save a draft when a caller needs to check a detail. Resume it later, confirm the route and enter payment details at checkout.'),
        ('Payments', 'Track a COD balance until collection. Authorized staff can record internal write-offs separately from money received.'),
        ('House Accounts', 'Apply a new payment to the invoices a customer specifies, or keep the usual oldest-first allocation.'),
        ('Storefront', 'Public shop pages and product images can appear in search results. Staff screens, previews and checkout pages ask search engines to leave them out.'),
    ]),
    # 195–202
    ('2026-12-16', 'Share delivery lists and follow the run', 'Explore delivery tools', 'deliveries.html', [
        ('Dispatch', 'Create named lists by shop and date. Owners and administrators can see the last update from drivers who share their location while the app is open.'),
        ('Delivery History', 'Browse a month of deliveries, inspect the recorded handoff on a map when available and print or email a PDF report.'),
        ('Email', 'Send an itemized receipt from a sale or turn on automatic payment receipts. Event proposals now arrive as a formatted PDF attachment.'),
        ('Take Order', 'Check the buyer’s tax exemption and ID in the order summary and make a sale-specific change when needed.'),
        ('Printing', 'Enter a custom sympathy acknowledgment when the family needs specific wording.'),
    ]),
    # 180, 181, 183, 185–187, 191, 193
    ('2026-12-15', 'Carry online order details to the design bench', 'Follow a web order', 'storefront.html', [
        ('Checkout', 'Shoppers can choose an occasion and print or email a receipt after payment. Staff see the selected options and any private recipe when reviewing the order.'),
        ('Register', 'Shops can enable CardPointe in the POS separately from online checkout. Staff can also record a payment already processed on an external terminal.'),
        ('Today', 'Move between dates and change the status of one order or a selected group.'),
        ('Tickets', 'Adjust card fonts and print a pickup ticket with just the sender when there’s no separate recipient.'),
    ]),
    # 176
    ('2026-12-13', 'Manage incoming order alerts together', 'See an incoming wire', 'wire-services.html#wire', [
        ('Notifications', 'Choose alert settings and sounds for website and Flower Shop Network orders in one place under Shop settings.'),
    ]),
    # 164, 165, 167, 170, 173
    ('2026-12-12', 'Check delivery costs before payment', 'Review web checkout', 'manual.html#web-checkout', [
        ('Storefront', 'Calculate delivery from the recipient’s address before online payment. Keep a branch available to staff even when it doesn’t take online orders.'),
        ('Wire orders', 'Review the item total, delivery fee and florist split before accepting an incoming FSN order.'),
        ('Register', 'Connect a supported Clover Mini through the Windows USB connector for counter payments.'),
    ]),
    # 139, 142–145
    ('2026-12-08', 'Plan routes and recurring work', 'Plan a delivery run', 'manual.html#dispatch', [
        ('Deliveries', 'Split a store’s master list into driver routes and check timing before assigning the stops.'),
        ('Standing orders', 'Schedule recurring deliveries or pickups, revise future pricing and restart a previous schedule.'),
        ('Wire orders', 'Open the printable ticket as soon as FSN confirms acceptance.'),
    ]),
    # 115, 129, 131
    ('2026-12-05', 'Manage products for the counter and website', 'Prepare a storefront', 'manual.html#website', [
        ('Catalog', 'Maintain products for the POS and website together. Add multiple photos, offer arrangement sizes and suggest extras for online shoppers.'),
    ]),
]
