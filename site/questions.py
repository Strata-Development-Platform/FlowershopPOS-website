"""Visible answers for prospective florist customers; no invented prices or reviews."""
QUESTIONS = [
    ('What does Flower Shop POS cover?', 'An optional online storefront, counter sales, phone and delivery orders, production, customer records, House Accounts, delivery logs, printed tickets, event proposals and staff timekeeping are part of the product. Explore the feature tour for setup requirements and the manual for individual tasks.'),
    ('Can we run it ourselves or choose cloud hosting?', 'Both deployment approaches are offered. Self-hosting puts the environment, updates and backups in your hands; managed hosting provides infrastructure support. Contact Strata Development Platform to discuss the shop’s setup and current hosting and support options.'),
    ('Do you offer Floranext migration?',
     'Yes. We review the records available from Floranext, run a practice import and reconcile open house accounts. We agree with you on which records to import, archive or investigate before switching.',
     ('What can move from Floranext?', 'migration.html#records')),
    ('Can my shop use the Flower Shop Network integration?',
     'Flower Shop POS supports incoming and outgoing FSN orders. Live API access requires FSN approval and may depend on the services you already buy from FSN. Ask FSN whether the reported pause on new API integrations affects your planned connection.',
     ('Read the FSN access update', 'wire-services.html#fsn-access')),
    ('How much does Flower Shop POS cost?', 'Compare managed POS, managed POS with a website and a separate support contract for self-hosted shops. Ask us to price setup, migration and any additional locations for your shop.', ('View monthly rates and year-one costs', 'pricing.html')),
    ('Can we send monthly House Account statements?', 'Yes. Review current balances and email single, selected or all eligible account statements after configuring SMTP. You can include verified unpaid invoice PDFs. Cash, check and externally processed card collections use the existing payment workflow.'),
    ('How do we take card payments?', 'For an offline sale, use Credit after confirming the payment on your external terminal. An assigned Clover terminal can take payment from the register. Shops can enable CardPointe separately for online orders and in-store checkout. The options your staff see depend on the services you have enabled.'),
    ('Can we keep our wire-out network or processor?', 'Tell Strata which floral network, credit card processor or other vendor you use. We can review its supported connections and scope a custom integration for your shop. Include the tasks you want connected and leave out passwords, keys and account information.'),
    ('Can we keep our current website?', 'Yes. The integrated storefront is optional. If you enable it, you can choose products from the POS catalog, offer sizes and add-ons, and review paid web orders before sending them to the design bench.'),
    ('Which locations can customers select online?', 'You can offer one or more locations at checkout. A location set to POS only remains available to authorized shop staff. Website orders are paid online, then reviewed by the shop.'),
    ('Can drivers record deliveries from paper tickets?', 'Yes. Drivers or authorized staff can create a delivery log entry without a saved POS order. Collected notes, proof and location remain with the delivery, and an order entered later can be linked.'),
    ('How can we try it before deciding?', 'Open the public sample shop using the sample roles on its sign-in page. It resets every hour and contains fictional records. The product is in alpha. Try your workflows in the sample shop and a practice installation before going live.'),
]
