"""Task-based product manual. Update with the product docs, not marketing guesses."""
def article(id, title, where, role, steps, note='', image=None, keywords=''):
    return dict(id=id, title=title, where=where, role=role, steps=steps, note=note, image=image, keywords=keywords)

MANUAL = [
('start', 'Start here', 'Get oriented and complete a first-day walkthrough.', [
 article('getting-started', 'Find your way around the POS', 'Sign in → Today', 'All staff', [
 'Sign in with your own staff account. Choose the active location and register before recording sales or collections. Available menu items follow your access.',
 'Open Today for orders due, delivery and pickup counts, and details needing attention. Select a count or order number to open the relevant work.',
 'Use the header search to find a customer or order by name, reference, phone, address or item text. Open the matching record; the result respects your location and role.',
 'Use Take Order for detailed phone/delivery work or Retail register for counter sales. Production, Deliveries and Accounting continue those workflows.'
 ], 'In the public demo, use the sample accounts shown on the sign-in page. Fictional records reset every hour. Keep real customer details and external credentials out of the demo.', 'today'),
 article('first-day', 'Practice a complete first order', 'Sample shop → Take Order', 'Selling staff', [
 'In the demo, select an existing sample buyer. Choose In-Store Pickup and enter a fulfillment date and pickup time.',
 'Add a catalog item or custom arrangement, then enter an occasion, card message and designer. Check the total and payment type.',
 'Save the sample order using the intended demo workflow. Open it in Orders and inspect the current ticket, payment summary and saved message.',
 'Find the order in Today or Production for its fulfillment date. Practice the appropriate readiness and pickup status changes.'
 ], 'A production shop records only tender actually received. Credit in this POS records a payment handled on an external terminal; clicking save does not charge a card.'),
]),
('counter', 'Counter register', 'Quick sales, barcode entry and touch controls.', [
 article('counter-sales', 'Build and complete a counter sale', 'Daily work → Retail register', 'Selling staff', [
 'Open Retail register. Use Full screen when supported. The dedicated screen keeps sale entry and receipt together; on a narrow phone, switch between Sale entry and Receipt and payment.',
 'Enter Item name, Quantity, Unit price and a dollar Discount, then Add item. Edit or remove lines directly in the receipt. Discount limits still follow your role.',
 'For a known customer, search by name, email or phone. Select the buyer; add a recipient where needed. Use Details to review the full contact fields.',
 'Choose Pickup or Delivery and review the fulfillment date/time. Delivery requires complete contacts and the configured delivery checks. Pickup omits the delivery fee.',
 'Review tax, delivery, total and the separate red Credit card total. Choose the tender. Record a check number for Check; verify externally completed payment for Credit. Complete sale, then use the saved receipt or ticket.'
 ], 'Cash received above the exact sale total displays change. House Account requires a selected registered customer and creates a receivable. It does not count as cash received.', 'register', 'pos touchscreen cash checkout receipt barcode'),
 article('barcode-catalog', 'Scan a SKU or browse products', 'Retail register → Products / SKU field', 'Selling staff', [
 'Focus Scan barcode or enter SKU. Scan the code and send Enter, or type it and choose Add SKU. Exact matching preserves leading zeroes.',
 'If a SKU is unknown or ambiguous, resolve the catalog record or enter the item manually. An unsuccessful lookup does not add a guessed item.',
 'Use Products or Browse products to open the scrollable catalog. Search, select products, then Close to return to the cart. A product without a saved price needs an explicit price.',
 'Review quantities, prices and discounts in the receipt before checkout.'
 ], 'A scanner normally behaves like a keyboard. Configure its Enter suffix when appropriate for your scanner.', 'catalog'),
 article('touch-keyboard', 'Use and dismiss the touch keyboard', 'Retail register → editable fields', 'Selling staff', [
 'Tap an editable text or numeric field. The built-in keyboard opens with letters or a number pad for that field.',
 'Use Hide keyboard, Done or Escape to dismiss it. The header Keyboard control opens it again.',
 'Use the same controls in catalog search, customer/recipient details, account payment and the embedded Wire Out workflow. Long content scrolls inside the screen.'
 ], 'Physical keyboards and barcode scanners continue to work. Unsaved carts do not survive a reload. If a save result is unknown, use Retry same sale or check Orders before creating another sale.'),
 article('register-handoffs', 'Collect an account payment or start a wire-out', 'Retail register → Account payment / Wire out', 'Collection / selling access', [
 'Choose Account payment for the searchable list of customers with positive open balances. Sort by name or amount, refresh if needed and select the correct account.',
 'Review open invoices and record the collection using the ordinary fee, reference and payment-allocation rules. Returning preserves the unsaved retail cart.',
 'Choose Wire out to transfer the current cart and contacts into Take Order. Complete Order, Customer, Recipient, Items and Message. On narrow screens, switch between Order details and Payment.',
 'Review the normal provider and checkout requirements. The transferred cart clears only after the wire-out is saved successfully.'
 ], 'Wire out is an order relay workflow, not a bank wire transfer. Provider sending requires enabled integration settings.'),
]),
('orders', 'Orders & production', 'Take detailed orders and keep the bench informed.', [
 article('take-order', 'Take a delivery, pickup or taken order', 'Header → Take Order', 'Selling staff', [
 'Choose Order source and Fulfillment method. Enter the required Fulfillment date; pickup also requires a time. Confirm Order taken by and the intended location.',
 'Use Find buyer account to select an existing customer. Sender details belong to the buyer; Recipient details describe the destination. Resolve possible matches before deliberately creating a new buyer.',
 'For delivery, choose a previous recipient, find a recipient customer, use a saved venue or enter the address fields. Check street, city, state, postal code, phone and any unit. Pickup/taken orders omit the recipient contact requirements.',
 'Add custom arrangement or Open catalog. Enter item descriptions, quantities, prices and permitted discounts. Choose the occasion and designer; add instructions and the exact card message.',
 'Review delivery or wire charges, tax, tips and any card fee. Resolve the missing-fields checklist and routing requirements. Choose the payment or supported unpaid workflow, then complete the order.'
 ], 'Maps suggestions are optional configuration. A partial address match must be reviewed; it is not proof that a route or destination is correct. Delivery overrides require appropriate permission.', 'ticket'),
 article('repeat-order', 'Reuse a recipient or a card message', 'Take Order → selected buyer', 'Selling staff', [
 'Select the buyer account first. Previous recipients lists that buyer’s earlier eligible delivery destinations, most recent first.',
 'Choose the correct recipient and address. Check the copied contact details; they remain editable. Address changes trigger new routing or florist-eligibility checks.',
 'Under Card message and instructions, choose Previous card messages or a shop shortcut. Selecting a previous message explicitly replaces the current text and retains line breaks and spacing.',
 'Review the occasion and message aloud or against the customer’s request before saving.'
 ], 'Changing the selected customer does not silently overwrite an existing card message. Different delivery addresses remain separate recipient choices.'),
 article('order-corrections', 'Find an order and correct its details', 'Orders → open ticket', 'Authorized staff / managers', [
 'Open Orders. Use Find orders and filters, sorting and Choose columns to find the ticket. Order numbers and supported history references open the actual record.',
 'Use the ticket’s dedicated editors for sender, recipient, occasion, instructions or card message. Save fulfillment-date or pickup-schedule corrections with the relevant control.',
 'Managers and administrators can use Edit items and pricing. Review the preview and record the reason. Financial changes on paid non-house tickets are protected; permitted descriptive corrections remain available.',
 'House Account pricing edits update the invoice and current account balance while preserving existing collections. Review any resulting account credit and reprint the changed ticket.'
 ], 'Imported unknown balances require Accounting verification. Changed ticket text/items reset its print indicator. Archived original files remain separate from the current ticket.'),
 article('production', 'Move work through the design bench', 'Today / Production → order', 'Production staff', [
 'Review fulfillment dates, assigned designer and the order’s instructions. Open the ticket for buyer/recipient context and card text.',
 'Record Design notes with materials or assembly instructions and save. For linked FSN orders, inspect the available photo and recipe as a reference.',
 'Update the eligible status as work progresses, such as In Progress and Ready for Delivery. Check the correct fulfillment location before transferring work or handing it to dispatch.',
 'Print the current ticket when required and confirm it physically printed. Keep design notes separate from the customer card message.'
 ], 'Changing a local production status does not prove that a provider has accepted, sent or settled a wire order.'),
]),
('delivery', 'Delivery & reports', 'Dispatch, mobile completion and a useful history.', [
 article('dispatch', 'Assign stops and prepare a route', 'Deliveries → Delivery board', 'Dispatch staff', [
 'Choose the delivery date. Review Preparing, Ready for driver and Out for delivery on the day board, or switch to Calendar.',
 'Select a stop. Check the address, instructions and current status. Use Directions to open a map or Open order to inspect the ticket.',
 'Choose an eligible driver and Assign stop. Save any instruction changes. Transfer fulfillment only when authorized and supported for the order.',
 'Use Route sheets or Print route sheet to prepare the run. Review estimated miles separately from actual miles reported later.'
 ], 'Mileage pricing and delivery cutoffs depend on configured routing services. A direction link alone does not validate a partial address.', 'deliveries'),
 article('mobile-delivery', 'Record delivery from a driver’s phone', 'Shared Delivery Log / delivery web app', 'Assigned driver', [
 'Open the delivery web app over HTTPS using the driver access supplied by the shop. Review your assignments and open the correct stop.',
 'Choose Enable location sharing and allow location access on the device. A current position and active connection are required before submitting mobile delivery/proof.',
 'Record the received-by name, notes and actual miles as appropriate. Add a photo and signature when collected. Review the stop before submitting the delivery or attempt.',
 'Return to the schedule for the next stop. Stop sharing when appropriate. The saved delivery retains the device-position snapshot from submission.'
 ], 'Browser permission, connectivity and an active session are required for live sharing. Coordinates represent the device’s reported position, with accuracy and timestamp where captured; they are not independent proof of address.'),
 article('delivery-reports', 'Browse and print delivery reports', 'Deliveries → Delivery Log', 'All signed-in POS users', [
 'Open Delivery Log for the combined history across drivers and shop locations. Choose Delivered on; use day arrows to move backward or forward, or search for a record.',
 'Open Delivery report. Review driver, destination, recorded/delivered times, received-by, notes, reported miles and any captured device location.',
 'Inspect the collected photo and signature where present. Open the actual linked ticket. Users without sales access receive a fulfillment view without protected sales/account details.',
 'Use previous/next report links to browse history. Print or save as PDF for the compact one-page layout with shop logo and contact information.'
 ], 'Missing proof is labeled rather than invented. Historical and office-entered deliveries may have no location snapshot. Navigation/admin controls do not print.', 'delivery-proof'),
 article('paper-deliveries', 'Log a paper ticket and link it later', 'Delivery Log → Log paper-ticket delivery', 'Authorized staff / administrators', [
 'Choose the driver, fulfillment location and delivery date. Enter the recipient/destination and the paper ticket reference.',
 'Record available address, received-by, notes, actual miles and optional proof, then Save delivery. The report is marked unlinked until a POS order is matched.',
 'Once the order exists, an administrator uses Link order from Delivery Log and verifies the intended ticket. The original delivery evidence stays with the linked record.',
 'Administrators can edit authorized details or Delete report after confirmation. Review the report identifier before confirming.'
 ], 'Deleting a report hides it and its proof from report/history views while retaining original evidence for audit. It does not delete the order, completed delivery or financial records.', 'delivery-log'),
]),
('customers-catalog', 'Customers, catalog & recurring work', 'Maintain reusable shop records.', [
 article('customers', 'Review a customer account and order history', 'Customers → account', 'Authorized staff', [
 'Search the customer list by name or contact information. Check contact fields, invoices and known house-account due before opening the account.',
 'Open the account’s order history and select a referenced invoice to inspect the actual ticket. Review saved recipients and account activity where available.',
 'Choose Edit profile to correct contact information, including home/cell numbers and saved addresses. Link an unassigned order only after checking its buyer. Administrators review and merge verified duplicate profiles while retaining order and payment history.',
 'For money owed, open the account’s statement or collection workflow. Resolve unverified historical balances before using them for billing.'
 ], 'A customer and a recipient can be different people. Avoid creating a duplicate buyer just to enter a new delivery destination.', 'customers'),
 article('maintain-catalog', 'Maintain products, categories and SKUs', 'Catalog', 'Catalog access', [
 'Search by name or SKU and browse categories. Open a product to review its name, code, category, selling price and cost.',
 'Add or update the permitted fields and save. Use distinct SKUs so scanner lookup has one exact match. Preserve leading zeroes.',
 'Check the product in order entry or the register. Existing order lines retain their saved order pricing.',
 'Use permitted deletion or bulk selection carefully, after verifying the intended products and your role.'
 ], 'Catalog pricing is a starting point for new orders. It does not rewrite historical ticket prices.'),
 article('standing-orders', 'Generate a recurring order draft', 'Standing orders', 'Authorized staff', [
 'Create or open a schedule with the customer, arrangement details, frequency, next date, price and notes.',
 'Review due schedules and generate the next draft. The schedule advances once for that generation.',
 'Open the draft to confirm customer, recipient, fulfillment date, items, message and charges. Publish and collect payment using the usual order workflow.'
 ], 'A recurring schedule is not an automatic card charge or an automatically completed delivery.'),
 article('gift-cards-reference', 'Use gift-card and reference records', 'Accounting → Gift cards / shop reference workspaces', 'Authorized staff', [
 'For a local gift card, inspect its code and current balance before issuing or recording redemption. Record the separate sale tender according to shop procedure.',
 'Manage saved venues, addresses and message shortcuts in the relevant Settings reference panels. Check imported addresses before using them for delivery.',
 'Use available galleries, CMS pages and feedback screens for local content and reference records. Review visibility and image ordering before presenting an event gallery.'
 ], 'The local gift-card register is not a payment network. Campaign/reference records do not imply campaign sending or a public online storefront.'),
]),
('accounts', 'House accounts & customer documents', 'Collect accurately and explain the balance.', [
 article('house-accounts', 'Collect a full or partial house payment', 'House accounts due → Apply payment', 'Collection access', [
 'Browse all matching open accounts. Sort by name or amount due, or search for the customer. Use Apply payment on the correct account.',
 'Confirm collecting location/register. Expand the open invoices to review recipient, items and balance. Select the amount to apply before fees; account payments allocate oldest eligible invoices first.',
 'Choose the actual tender. For Credit, review the full card total with any fee and fee tax, after handling the card externally. For Check, enter the reference number exactly.',
 'Confirm the preview and record the payment. Review the receipt and updated account balance. Open invoice references to inspect the affected tickets.'
 ], 'Unverified invoices cannot be collected until reviewed. A receivable charge is different from a payment received. Store-credit redemption is not new cash.', 'accounts', 'ar receivables net 30 partial payment balances'),
 article('store-credit', 'Handle an overpayment and use store credit', 'Checkout / account or proposal payment', 'Payment access', [
 'If the entered payment exceeds the known balance, read the overpayment warning and exact excess.',
 'Correct the amount, or explicitly confirm retaining the excess as store credit for the registered customer. Review the receipt and customer activity.',
 'For a later purchase using that credit, charge the order to the customer’s house account, then select Store credit in House accounts due → Apply payment.',
 'Check the remaining credit and invoice balance. A refund funded by store credit restores credit according to the recorded allocation.'
 ], 'The overpayment confirmation is required before credit is retained. Redeeming credit must not be counted as new money received.'),
 article('statements', 'Print or email statements and unpaid invoices', 'Accounting → House accounts due', 'Statement access', [
 'Review the current verified account balance and eligible email address. Print a statement or save its PDF for a single account.',
 'After SMTP is configured, choose one, selected or all eligible accounts for email. Review recipient addresses, totals and attachment counts in the preview.',
 'Select Include unpaid invoices when customers need PDF copies of verified unpaid/partially paid invoices alongside the statement.',
 'Confirm the reviewed send. Resolve called-out addresses or balances before retrying. A document-rendering failure prevents that customer’s email being sent.'
 ], 'The formatted email and PDF use the same branded document as print. Selecting all still requires review; a report’s printed page is not necessarily a complete data export.'),
 article('ledgers-paid-invoices', 'Provide a ledger or a paid invoice', 'Customer account / invoice document actions', 'Document access', [
 'Open the customer account and choose its account-ledger document. Review charges, payments, current invoice balances and the current verified account balance in the header.',
 'Use Save ledger PDF, print or the reviewed email action. Confirm the recipient and desired history before sending.',
 'For a past paid invoice, open the ticket and its paid-invoice document. Review the recorded paid-on date, then save, print or email the matching copy.'
 ], 'The ledger’s last column is the current balance for that invoice, not a running account balance. Paid-on dates appear when known.'),
 article('late-fees', 'Configure, review or remove late fees', 'Accounting → Late fees', 'Administrators', [
 'Review the rule before enabling it: fixed or percentage fee, days after due date, optional recurrence and taxation. A zero repeat interval means once per invoice.',
 'Saving an enabled rule assesses eligible verified balances; the service checks daily afterwards. Review separate Late-Fee records and their original invoice references.',
 'Remove one, selected or all outstanding eligible fees with a reason and reviewed count/amount. Only unpaid fee balances are removed; payments remain recorded.',
 'Preview Send notice for the intended account(s). Check the email addresses and updated statement before sending the notice.'
 ], 'Rules start disabled. Fees do not compound on fees; unverified invoices are skipped. Removing a fee prevents its return in the same cycle. Disable the rule to stop future recurring assessments.'),
]),
('finance', 'Accounting & corrections', 'Keep sales, cash movement and expenses distinct.', [
 article('daily-close', 'Review a day and compare payment types', 'Accounting → Daily review / Reports', 'Reporting access', [
 'Choose the Business date in Daily review. Compare recorded money received, returned money, separate store-credit use and any reconciliation exceptions.',
 'Open Reports for POS sales summary, Payment types, Sales tax, products/categories, employees and receivables. Apply Today, Yesterday, This week, This month, This year or custom dates as needed.',
 'Drill into supported invoice references. Use register/location collection reporting to reconcile the actual counter and external terminal.',
 'Download the available CSV for the report scope. Check the selected dates, location and page shown on a printed report.'
 ], 'Sales and invoice tax use invoice dates; collections and refunds use the date money moved. Provider-paid wire orders and imported payment headers are not ordinary POS cash receipts. Aging uses current balances against the chosen cutoff, not a reconstructed historical balance.', 'accounting'),
 article('refunds', 'Record a refund or correct payment classification', 'Order → More actions / payment actions', 'Administrator approval', [
 'Open the exact ticket and review its recorded payment/collection. Choose Issue refund and select the applicable tender record.',
 'Review the amount, fees and tax; handle the actual return through the original tender. Record the reason and refund. Staff receive an owner/administrator sign-in approval prompt without changing their own session.',
 'For a payment-type correction, use the dedicated ticket action and review the financial effect. A House Account correction must identify the buyer and verify the unpaid invoice on that account.',
 'Check the resulting ticket, account and collection report. Use the protected order-removal action only when the record is eligible and the intended effect is understood.'
 ], 'A cancellation, credit memo or follow-up note does not itself return money. Recorded payments remain in the accounting history; unpaid administrative deletion has separate restrictions.'),
 article('delete-order', 'Remove an order with the correct payment reversal', 'Order → Delete order…', 'Administrator approval', [
 'Open the exact ticket and review the server-calculated payment and balance preview. Confirm the reason with the required administrator approval.',
 'Record each completed original-tender return or restored store credit. Card money is returned on the external processor first; recording it here does not charge or refund a card automatically.',
 'Review the current balance and choose Reverse charge and delete order only after the required returns are complete. An unpaid House Account charge is reversed without a cash refund.',
 'If work is interrupted, resume Removal pending. Already recorded returns remain recorded and must not be repeated. Posted history stays available in Accounting.'
 ], 'Imported or provider-paid evidence, unsupported cross-branch activity and unresolved charges may require Accounting review. A canceled status does not itself return money.'),
 article('vendor-invoices', 'Track vendor invoices and spending', 'Accounting → Vendor invoices', 'Administrators', [
 'Create or choose a vendor. Enter invoice number, invoice date, optional due date, full total including tax/shipping, paid amount, location and notes.',
 'Save and review Unpaid, Part paid or Paid status. Use a documented correction or void when needed; duplicate active numbers for the same vendor are rejected.',
 'Choose Daily, Monthly, Quarterly or Yearly and a date in the intended period. Compare invoiced, paid and outstanding values for each vendor.',
 'Download the CSV for all matching invoices. Include voided records only when reviewing history; they are excluded from spending totals.'
 ], 'Spending periods use invoice date. Paid/outstanding values describe those invoices; this is not a payment-date cash-out report. Imported service-billing records remain separate.'),
]),
('events', 'Events & proposals', 'Plan, present and prepare larger jobs.', [
 article('event-proposals', 'Build and present an event proposal', 'Events → Pipeline / Proposals → New proposal', 'Event access', [
 'Select or create the buyer, choose the proposal type/layout and enter event date, venue, description and scope.',
 'Add ordered sections, item descriptions, quantities and pricing. Review tax, markups and the complete estimate.',
 'Attach reference images and captions. Choose which are client-visible. Review the configured contract wording and templates.',
 'Print the appropriate client contract or itemized detail. Move the status through consultation, estimate, confirmed and completion stages as the event progresses.'
 ], 'Check the selected print variant before sharing: internal worksheets and shopping lists may expose different information from the client contract.', 'events'),
 article('proposal-payments', 'Record deposits and prepare the event', 'Events → open proposal', 'Event payment access', [
 'Review whether the deposit or retainer is applied to the proposal balance or is a reference-only entry, according to the agreed terms.',
 'Handle the actual tender externally, then record the deposit or subsequent payment with the correct amount, method and reference.',
 'Verify the remaining balance after every payment or adjustment. An overpayment requires explicit store-credit review for the registered customer.',
 'Print the internal worksheet or shopping list for production. Use the event calendar and pipeline to review upcoming commitments.'
 ], 'Recording a proposal payment does not itself charge a payment card or execute the event contract.'),
]),
('wire', 'FSN & wire-outs', 'Review incoming work and relay outgoing arrangements.', [
 article('fsn-inbox', 'Review incoming FSN orders and alerts', 'Wire Services → Flower Shop Network → Inbox', 'FSN access', [
 'Review the persistent new-order banner and sound. Acknowledge the alert when it has the shop’s attention; acknowledgement alone does not accept an order.',
 'Open the inbox entry. Check sender, recipient, delivery date, products, message, fill value and available provider notes.',
 'Accept at the intended location or refuse with the required identity/reason, only after the shop has decided. Open the resulting POS ticket for accepted work.',
 'Use Order history and the separate Wire Service ledger to review provider references and amounts.'
 ], 'An administrator must configure the correct FSN environment and token. Development/test orders are labeled. No production credentials or live sending are needed for public-demo browsing.', 'wire-services'),
 article('fsn-recipe', 'View an arrangement photo and floral recipe', 'Linked order → FSN reference → Refresh FSN details', 'Authorized order access', [
 'Open an order with a known FSN reference. Review the arrangement image, product ID, description and recipe where the provider supplied them.',
 'Use Refresh FSN details for a supported existing reference. An exact product ID can fill missing metadata; custom/unsupported products may have none.',
 'Review provider status/completion, alternate consumer phone, filling-florist details, split and provider amounts as reference information.',
 'Keep the saved ticket price and original designer reference in view. Investigate a changed product or amount notice rather than treating refreshed website prices as agreed order prices.'
 ], 'Refreshing enriches the reference only; it does not change ticket totals, payments, account balances, local delivery status or decisions. Photos already loaded are included with business-record backups. No extra delivery-confirmation details are sent.', keywords='fsn web picture flower recipe arrangement enrichment'),
 article('wire-out', 'Send an outgoing arrangement through FSN', 'Take Order → Fulfillment method: Wire Out', 'Authorized selling / FSN access', [
 'Enter complete recipient name, structured address, ten-digit phone and a delivery date of today or later. Add and price the products before choosing routing.',
 'Open Wire-Out routing after Order items. It becomes available when current totals show positive merchandise after discounts. Choose automatic provider routing or Choose a florist; review eligible delivery-area matches for the current amount.',
 'Review product after discounts plus delivery plus tax as the FSN relay amount. Local wire-service fees, tips and card fees remain separate customer charges.',
 'Record the actual payment, or choose House Account and accept the popup confirming the named account, charge and send. Confirmed House Account Wire-Outs queue automatically while the account remains due; no second send button is needed on the saved order. Eligible fully paid orders also queue when live sending is enabled.',
 'If the result says Verify send, verify with the provider before attempting another send. Amount or address changes require fresh florist eligibility.'
 ], 'Directory matches are not guaranteed street/date availability. Uncertain sends are not automatically resent. Provider cancellation does not create a customer refund. Existing delivery synchronization remains unchanged.'),
]),
('print', 'Printing & documents', 'Set up the station and check the finished paper.', [
 article('printing', 'Print a ticket, invoice, work order or receipt', 'Order → Print ticket / Print options', 'Document access', [
 'Open the current order and choose the document you need. Review current saved details instead of assuming an archived print matches later corrections.',
 'For tickets, use the intended Legal landscape stock and 100% scale. Card messages preserve entered line breaks; fit depends on the configured font and content.',
 'Print with the station’s configured method. For browser printing, confirm the physical output with Mark printed. A connector confirmation reflects acceptance by the Windows queue.',
 'If output is uncertain, inspect the actual printer and queue before sending another copy. Reprint updated orders after correcting ticket details.'
 ], 'Skip future confirmations on this browser also records a print when a print dialog closes after cancellation. Turn print confirmation back on from a current ticket preview to restore the prompt.'),
 article('printer-setup', 'Assign terminal printers and align ticket stock', 'Administration → Settings → Printing', 'Administrators', [
 'Use standard browser printing or download and pair the optional Windows connector on the intended computer. Select/add its terminal profile.',
 'Assign the appropriate printer for each document type. Staff using this POS browser share the station assignments. Review available overrides before testing.',
 'Adjust ticket horizontal/vertical shift, fonts, card-message size/weight and driver-slip size. Save, then print the alignment test on plain Legal paper before ticket stock.',
 'For supported thermal printing, set 58 mm or 80 mm, the network/CUPS connection and optional cutter/drawer pin for the actual model. Save before a test receipt.'
 ], 'The Windows connector requires HTTPS, WebView2 and an installed driver. Copies and test receipts do not open the drawer. Keep normal printing available if the connector is unavailable.', 'printing'),
]),
('time', 'Timeclock & payroll', 'Review a real week, correct punches and prepare exports.', [
 article('my-timeclock', 'Clock in, take a break and review your week', 'Timeclock / My Timeclock', 'Worker', [
 'Use Timeclock to record your actual clock-in, break and clock-out actions using the configured access. Choose the correct location.',
 'Open My Timeclock and choose Week or Pay period. Use Previous, Next, Current or Jump to date to review historical records.',
 'Read the Monday–Sunday grid for clock-in/out times, paid/unpaid breaks, overnight continuations and open punches. Compare daily, weekly and dated pay-period totals.',
 'Request a correction for a problem and review History. Use Flag for payroll review for a closed card that needs attention, and Print week for the displayed comparison.'
 ], 'Employees see their own records. An open shift runs through the last refresh; its displayed time is not a final closed timecard.'),
 article('weekly-timesheets', 'Compare weekly timecards as an administrator', 'Administration → Timeclock Dashboard → Weekly timesheets', 'Time reviewers', [
 'Use Previous week, Next week, Current week or Week containing to select a Monday–Sunday week.',
 'Choose worker, authorized location, worker type or pay schedule, then Review week. Compare the visual grid’s clock-in/out times and paid/unpaid breaks.',
 'Read Week and pay-period totals in hours/minutes and decimal hours. Full-period totals include time outside the visible week; a boundary-crossing week lists both full periods.',
 'Review corrections, approvals and History below the grid. Needs review has its own filters. Use Print week to print the same comparison.'
 ], 'The grid adds no punch rounding. It respects time zones and continued overnight shifts. Payroll workday/workweek/overtime boundaries retain their separate configured rules.', 'timesheet-grid'),
 article('payroll', 'Prepare and export a payroll period', 'Administration → Payroll', 'Explicit payroll access', [
 'Choose the schedule and period. Review hours worked, paid time, estimated employee gross wages and contractor fees.',
 'Open Review & process and resolve requests or missing inputs. Add documented PTO, bonus, confirmed-zero-hours or contractor-job entries as applicable.',
 'Prepare the latest revision and obtain approval. Use Hours-only handoff with a reason when the provider must calculate an unresolved amount.',
 'Download employee CSV and the separate contractor export. Submit them through the provider, then record its reference and confirmed outcome. Review revision History for changes.'
 ], 'The payroll provider performs final payroll calculations, payments, pay statements and tax filings. Set payroll permissions explicitly and verify employer/workweek settings with your payroll process. Closed timecards remain locked.'),
]),
('admin', 'Administration, hosting & migration', 'Configure the business and protect the data.', [
 article('shop-setup', 'Configure a new shop', 'Administration → Settings / Staff & locations', 'Owner / administrators', [
 'Complete installation and change the initial account credential through the secure first-login process. Enter shop name, logo and contact details.',
 'Set locations, registers, staff identities and role/location permissions. Assign separate collection, discount, payroll and administrator access as appropriate.',
 'Review Checkout tax/card-fee settings, Payment types, designers, reference shortcuts, proposal templates and printer settings. Configure each location’s overrides deliberately.',
 'Use Login screen for the warm workshop appearance, seasonal/holiday rotation or a chosen theme. Review the available preview before saving.',
 'Rehearse a complete sale, house payment, ticket print, delivery and closeout in an isolated sample installation before the first live day.'
 ], 'Menus depend on staff access. A demo is for fictional practice and resets hourly; use the shop’s private installation for real records.', 'settings'),
 article('delivery-settings', 'Set delivery charges and mileage rules', 'Settings → Delivery / Location settings', 'Administrators', [
 'Set the standard delivery charge and any ZIP rules. When using driving-distance pricing, configure the included miles, per-started-mile amount and outbound cutoff.',
 'Choose One way (outbound) or Round trip (outbound and return) for mileage to charge for. Locations can override the shop default.',
 'Configure routing service access. Test complete representative addresses and review partial matches or unavailable routes.',
 'Confirm tax-on-delivery and the permitted override workflow, then check a sample quoted total before relying on the rule.'
 ], 'Delivery eligibility uses outbound distance even when the charge uses round-trip miles. Google service access and correct addresses are prerequisites for driving-distance quotes.'),
 article('email-notifications', 'Set up email, phone access and integrations', 'Settings → Network & email / Wire Service settings', 'Administrators', [
 'Configure the shop’s SMTP relay privately. Preview a test customer document and verify delivery before sending batches of statements.',
 'Serve phone workflows over HTTPS. Add the POS to the Home Screen where supported; iPhone notification permission requires the installed Home Screen app.',
 'Enable notifications on the intended device and test them. Device permissions, active authorization and external browser push connectivity still apply.',
 'Configure optional FSN access separately in Wire Service settings, selecting Development or Production deliberately. Test connection and alert sound before enabling live operations.'
 ], 'Do not paste live credentials into a public demo. Notifications and location permissions are per device. FSN recipe/photo coverage depends on the provider’s optional metadata.'),
 article('backup-restore', 'Back up, restore or move an installation', 'Settings → Backup & restore', 'Administrators / installation operator', [
 'Choose the supported categories required for the move and download a backup. Protect it as private shop data and keep a verified recovery copy.',
 'Rehearse restoration into a separate installation. Verify customer/order counts, documents, catalog, account balances and the selected settings before changing the live shop.',
 'Configure receiving staff access, integration credentials and terminal pairing as required. Test sign-in, sales, collections, delivery, printing and closeout.',
 'Pause live writers for the final backup/cutover and reconcile anything recorded afterwards before switching traffic or rolling back.'
 ], 'A full database backup can contain private keys and endpoints. Historical restore cannot prove what was sent to a provider after the backup; unsent relays are held for verification. Device subscriptions and access may need setup again.'),
 article('migration', 'Migrate history with exact account balances', 'Migration planning → isolated import and reconciliation', 'Migration operator / shop owner', [
 'Agree the source scope and cutoff: buyers, recipients, orders, invoices, payment details, credits, fees, product data, original documents and source-only information the shop wants to retain.',
 'Preserve the source evidence and mapping. Import into an isolated copy using the supported tools; retain source identifiers so records can be matched and retries do not create duplicates.',
 'Reconcile every open account to the source in exact cents at the agreed cutoff, including credits, partial payments and late fees. Keep missing or ambiguous evidence flagged rather than treating it as zero.',
 'Generate an exception list and summary of reconciled counts/balances. Resolve exceptions, rehearse the cutover and obtain the shop’s reviewed acceptance before live use.'
 ], 'The goal is automated comparison with minimal manual verification, not sampling balances. Keep non-POS source information in a documented archive when there is no target field. Source availability determines what can be transferred.'),
]),
('help', 'Troubleshooting & terminology', 'Resolve common questions without guessing.', [
 article('troubleshooting', 'Check a problem before repeating an action', 'Relevant workspace → saved record', 'All staff', [
 'Missing feature: confirm your role, active location and whether the optional integration is enabled.',
 'Sale result unknown: use Retry same sale where offered. Review Orders before recreating a transaction after a reload. An unsaved cart is not a durable draft.',
 'Address or mileage problem: check separate street, city, state and postal fields, then retry routing. A partial match requires review; an authorized override is a deliberate decision.',
 'Balance does not match: inspect the account ledger, allocations, credits and flagged records. Do not create an adjusting payment to hide missing evidence.',
 'Print/email problem: check the physical queue or reviewed recipient. Review the saved send/print result before retrying. Missing recipe/photo: confirm FSN linkage and optional provider data.'
 ], 'Keep the order/account reference, action, displayed message and time available for support. Never include passwords or full payment-card information.'),
 article('glossary', 'Understand the main records', 'Reference', 'All staff', [
 'Sender / buyer: the customer placing the order. Recipient: the person or destination receiving the arrangement.',
 'House Account charge: an invoice owed by a registered customer. Collection: tender received and allocated to eligible invoices. Store credit: retained value separate from a new invoice or new cash.',
 'Fulfillment date: when pickup, delivery or other fulfillment is expected. Order date and payment date describe different events.',
 'Current ticket: the saved POS version generated now. Archived print: an earlier preserved source document. Delivery report: collected delivery evidence, linked to a ticket where available.',
 'Wire Out: an arrangement relayed to a filling florist/provider. Wire Service ledger: provider amounts and settlement records, separate from ordinary POS cash receipts.'
 ]),
]),
]
