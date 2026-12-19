"""Selected POS changes, newest first. Use the main branch commit date in America/New_York.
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
    # 178, 179
    ('2026-12-14', 'Keep the cart total in view', 'See the shopping experience', 'storefront.html#walkthrough', [
        ('Online checkout', 'Shoppers can see product photos, choose extras and keep track of the total as they scroll. Florists choose which products to offer as extras.'),
        ('Counter display', 'The Clover display app shows the florist’s name and logo between sales on supported devices.'),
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
    # 161–163
    ('2026-12-11', 'Choose which locations take web orders', 'Set up checkout locations', 'manual.html#locations', [
        ('Storefront', 'Offer pickup at one location or let shoppers choose among several. Checkout uses the selling location’s POS prices.'),
        ('Register', 'Staff can send a sale to a configured Clover terminal and keep the approved payment reference with the receipt.'),
    ]),
    # 148, 150, 152, 153, 157–159
    ('2026-12-09', 'Set delivery fees by ZIP code', 'Review delivery settings', 'manual.html#delivery-settings', [
        ('Delivery', 'Set a flat fee for a ZIP code or offer free delivery there. Other addresses use the shop’s mileage rules.'),
        ('Locations', 'Manage store contact details together and organize delivery lists by the shop filling each order. Assign refund approval by employee and store.'),
        ('Web Orders', 'Review a paid online order before posting it to the POS. Staff can check the original payment when the result is unclear.'),
        ('Migration', 'Repeat imports can bring over newer records while preserving original order numbers for lookup.'),
    ]),
    # 139, 142–145
    ('2026-12-08', 'Plan routes and recurring work', 'Plan a delivery run', 'manual.html#dispatch', [
        ('Deliveries', 'Split a store’s master list into driver routes and check timing before assigning the stops.'),
        ('Standing orders', 'Schedule recurring deliveries or pickups, revise future pricing and restart a previous schedule.'),
        ('Wire orders', 'The ticket preview opens expanded on the terminal that accepted the wire, ready for staff to print.'),
    ]),
    # 134, 138
    ('2026-12-07', 'Start the day with orders due and routes to plan', 'Explore the Today screen', 'manual.html#getting-started', [
        ('Today', 'The POS now opens on the day’s work. Check orders due and upcoming deliveries before taking the next call.'),
        ('Master Delivery List', 'Group nearby stops, check timing and make a route available for a driver to claim. Drivers can return unsuccessful stops to dispatch with a reason.'),
    ]),
    # 132, 133
    ('2026-12-06', 'Edit the storefront and show customers where to visit', 'Preview website changes', 'manual.html#website', [
        ('Shop pages', 'The Bloom layout adds editable homepage sections, catalog search and a cart count. Shops can change footer links and hours.'),
        ('Location maps', 'Choose which branches show a map and adjust the pin and zoom for each location.'),
    ]),
    # 115, 129, 131
    ('2026-12-05', 'Manage products for the counter and website', 'Prepare a storefront', 'manual.html#website', [
        ('Catalog', 'Maintain products for the POS and website together. Add multiple photos, offer arrangement sizes and suggest extras for online shoppers.'),
    ]),
    # 108–111
    ('2026-12-04', 'Choose a storefront design and test card checkout', 'Explore the storefront', 'storefront.html', [
        ('Website design', 'Six storefront designs can carry the shop’s own logo. Florists can change the logo separately from the main photograph.'),
        ('Payment setup', 'Settings show the selected provider’s options. The first CardPointe and Stripe integrations supported testing only.'),
    ]),
    # 103, 104, 107
    ('2026-12-02', 'Open an optional online storefront', 'Follow a website order', 'storefront.html#walkthrough', [
        ('Online ordering', 'Shops can publish a website from the POS and receive orders in Web Orders. Shops with an existing website can leave this feature off.'),
        ('Product catalog', 'Use a phone or tablet camera to scan a barcode when adding a product.'),
    ]),
    # 98–102
    ('2026-12-01', 'Resume statement batches after an email limit', 'Prepare statements', 'manual.html#statements', [
        ('Outgoing mail', 'Approved messages wait when a mail provider reaches its limit and resume when sending is available again. Staff can review uncertain results before sending another copy.'),
        ('House Accounts', 'Check the current billing contact in House Accounts Due. Several customers can use the same accounts payable inbox.'),
    ]),
    # 92–94
    ('2026-11-30', 'Guide a wedding inquiry through to a proposal', 'Start an event estimate', 'manual.html#event-proposals', [
        ('Events', 'Build a proposal step by step, match the client to an existing customer and review the contract before emailing a PDF.'),
        ('Invoices', 'Open an order to review the invoice and recipient before sending a copy.'),
    ]),
    # 87, 90, 91
    ('2026-11-25', 'Enter a stack of paper tickets', 'Use Quick Ticket Entry', 'manual.html#quick-ticket', [
        ('Quick Ticket Entry', 'Copy the paper order into a compact form, enter the original delivery charge and choose Save & Next to move straight to the next ticket.'),
        ('Printed cards', 'Branded ticket cards show the shop’s website beneath its name and omit the shop email address.'),
    ]),
    # 82–86
    ('2026-11-24', 'Open the ticket after accepting a wire order', 'Review an incoming order', 'manual.html#fsn-inbox', [
        ('Wire services', 'After Flower Shop Network confirms acceptance, the POS opens the saved order for printing. Staff can also confirm a House Account wire-out before sending it.'),
        ('Alerts', 'Choose spoken announcements and adjust the volume so the team can hear new orders from the design bench.'),
    ]),
    # 74–77, 80
    ('2026-11-23', 'Bring duplicate customer accounts together', 'Explore customer records', 'customers.html', [
        ('Customers', 'Administrators can compare duplicate profiles, choose the account to keep and merge the customer history.'),
        ('Delivery tickets', 'The delivery date appears beside the ticket number and the recipient’s phone number appears on the address card.'),
        ('Order entry', 'Delivery dates start on the current day. Authorized staff can enter a different delivery charge when needed.'),
    ]),
    # 71–73
    ('2026-11-22', 'See the flowers behind a wire order', 'Compare two floral recipes', 'wire-services.html#wire', [
        ('Design bench', 'When FSN supplies the details, staff can see the arrangement photo, recipe, product reference and prices by size inside the order.'),
        ('Orders', 'Select individual tickets or all matching orders and update their status together.'),
    ]),
    # 65–68, 70
    ('2026-11-21', 'Ring up a sale on a touchscreen', 'See the retail register', 'register.html', [
        ('Register', 'Scan a SKU, browse the catalog or type a custom arrangement on the touch keyboard. Review the itemized receipt and compare cash and card totals.'),
        ('Delivery reports', 'Open a branded report with the proof collected at the door and move between deliveries in the shared history.'),
        ('Timeclock', 'Review punches and breaks on a Monday–Sunday grid and compare weekly hours with the full pay period.'),
    ]),
    # 49, 50, 54–58, 61
    ('2026-11-20', 'Include unpaid invoices with a statement', 'Review House Accounts', 'accounting.html', [
        ('Billing', 'Attach outstanding invoices to a statement, set up late fees and see each fee separately from purchases.'),
        ('Payments', 'Record a check number and confirm with the customer before keeping an overpayment as store credit.'),
        ('Repeat orders', 'Reuse a previous card message with its formatting intact. Set a fulfillment date and correct it if the customer changes plans.'),
        ('Expenses', 'Record supplier invoices and review spending by vendor.'),
    ]),
    # 43, 45, 46, 48
    ('2026-11-19', 'Find a ticket from a detail the caller remembers', 'Search the shop', 'manual.html#search-shop', [
        ('Search', 'Search across customer and order text in one place. Results group related records so staff can open the right ticket.'),
        ('Order history', 'Choose which columns appear in Orders and correct details on an existing ticket.'),
        ('Wire-outs', 'Eligible paid orders can go to the filling florist automatically. Staff can check the wire status from the POS.'),
    ]),
    # 20, 31–33, 36, 38, 40–42
    ('2026-11-18', 'Receive and send Flower Shop Network orders', 'Explore wire services', 'wire-services.html', [
        ('FSN', 'Review incoming orders, keep a history of declined orders and route an out-of-town order to another florist from checkout.'),
        ('Notifications', 'Adjust the alert volume and opt in to phone notifications on supported devices.'),
        ('Customer documents', 'Email an account ledger or paid invoice. The attached documents match the versions staff can print in the shop.'),
        ('Reporting', 'Review shop activity in standard reports and print a receipt for a ticket payment.'),
    ]),
    # 13–16, 18, 19, 21
    ('2026-11-17', 'Make balances and open orders easier to find', 'Apply an account payment', 'manual.html#house-accounts', [
        ('House Accounts', 'Find balances and payment actions on the customer record and prepare statements for a group of accounts.'),
        ('Orders and products', 'Filter the order list and narrow catalog searches before choosing an item. Printed card messages keep the sender’s line breaks.'),
        ('Wire services', 'Administrators can set up the FSN connection and practice with a development inbox.'),
    ]),
    # 2–5, 7, 8, 10–12
    ('2026-11-16', 'Log deliveries even when the order is on paper', 'Record a paper delivery', 'manual.html#paper-deliveries', [
        ('Drivers', 'Use a shared schedule and collect a photo or signature before the office enters a paper ticket. An administrator can link the order later.'),
        ('Delivery fees', 'Choose one-way or round-trip mileage for delivery pricing.'),
        ('Printing', 'Connect a Windows printer, center enclosure messages and print acknowledgments with the sender’s information.'),
        ('Staff', 'Employees can review their own timecards. Authorized staff can review pay periods and export approved hours. Refunds and order removal require administrator approval.'),
    ]),
    # Initial product commits 5bbac23, 92b6863, 5404ceb, 445d0ea
    ('2026-11-15', 'Flower Shop POS begins', 'Meet the people behind the POS', 'index.html#story', [
        ('First build', 'Strata Development Platform built Flower Shop POS with The Garden Gate Florist in Orangeburg, South Carolina. The first product build brought order entry, design work, pickup and delivery into one browser-based system.'),
        ('Shop office', 'The original tools included customer accounts, event planning, accounting, ticket printing and employee timekeeping.'),
        ('Installation', 'Shops could start with an empty installation or practice with sample records. Administrators could choose which records to back up and restore.'),
    ]),
]
