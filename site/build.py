"""Render the static marketing website and task-based product manual (stdlib only)."""
from html import escape as esc
from pathlib import Path
import json
from features import FEATURES
from manual import MANUAL
from questions import QUESTIONS
from seo import metadata, crawler_files, asset_version

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
DEMO = 'https://demo-shop.stratadevplatform.com/'
REPO = 'https://github.com/Strata-Development-Platform/Flower-Shop-POS'
CONTACT = 'mailto:hello@stratadevplatform.com?subject=Flower%20Shop%20POS%20inquiry'
LOOKUP = {f['slug']: f for f in FEATURES}
SIZES = json.loads((ROOT/'site/screenshots.json').read_text())
OPTIMIZED = set(json.loads((ROOT/'site/optimized-screenshots.json').read_text()))
SHOTS = {
 'register':'Touchscreen register with manual arrangements, a catalog item and an itemized receipt.',
 'today':'Today dashboard showing the sample shop’s due orders and delivery work.',
 'orders':'Searchable order history with recipient, fulfillment, total and print status.',
 'ticket':'Sample seasonal order with sender, recipient, fulfillment and ticket details.',
 'catalog':'Scrollable product catalog inside the live retail register.',
 'deliveries':'Delivery board separating preparing, ready-for-driver and out-for-delivery work.',
 'customers':'Customer directory with contact details, invoices and known house-account balances.',
 'accounts':'All open sample house accounts sorted by amount due, with payment and statement actions.',
 'accounting':'POS sales summary with invoice totals and collected tender broken out by payment type.',
 'events':'Event pipeline with status counts and upcoming sample proposals.',
 'staff':'Timeclock Dashboard filtered to a sample worker, with weekly and pay-period totals.',
 'timesheet-grid':'Monday–Sunday timecard grid showing recorded punches, breaks and daily paid time.',
 'settings':'Shop branding and configuration panels in the administrator’s Settings workspace.',
 'printing':'Terminal printer setup, thermal receipt options and florist ticket settings.',
 'wire-services':'Development FSN inbox expanded to show a fictional incoming order.',
 'delivery-log':'Shared Delivery Log with an office-entered fictional paper-ticket delivery.',
 'delivery-report':'Branded report for the fictional paper-ticket delivery; uncollected proof is labeled.',
 'delivery-proof':'Existing sample delivery report with a ticket link and the demo’s collected proof image.',
}

def button(label, href, secondary=False):
    return f'<a class="button{" secondary" if secondary else ""}" href="{esc(href,quote=True)}">{esc(label)}</a>'

def brand():
    return f'<a class="brand" href="index.html"><img src="assets/flower.svg?v={asset_version("assets/flower.svg")}" alt="" width="42" height="48"><span>Flower Shop <b>POS</b></span></a>'

def shop_sketch(name):
    paths = {
        'counter': '<path d="M14 21c2-8 34-8 36 0l-2 8-10-3v-7H26v7l-10 3zM22 29l-8 20h36l-8-20M26 35h2m8 0h2m-14 7h2m9 0h2M9 12l-3-4m14 2-1-6m31 8 5-4"/>',
        'ticket': '<path d="M19 31l12 25 14-25M22 38l21 8M28 45l12-5M31 49l-2 8m8-9 3 9M31 19c-12-13-17 1-9 6-15 5-3 16 5 5 1 16 16 10 12 1 13 3 17-12 4-12 5-12-8-17-12 0z"/><circle cx="33" cy="25" r="4"/>',
        'delivery': '<path d="M7 22h29v28H7zM36 31h12l9 10v9H36M40 34v9h13M7 31H2m5 8H1M12 50a6 6 0 1 0 12 0m18 0a6 6 0 1 0 12 0M20 32v10m-5-5h10"/><path d="M16 16c-6-8 3-11 5-5 2-6 11-3 5 5l-5 4z"/>',
        'office': '<path d="M12 10h35v45H12zM18 10V6h35v43M20 23h19m-19 8h19m-19 8h8m7 0h4m-19 8h8m7 0h4M20 16h10"/>',
    }
    return f'<svg class="shop-sketch" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>'

def shot(name, caption=None, eager=False):
    alt = SHOTS[name]
    width, height = SIZES[name]
    image = f'''<img src="assets/demo/pos-demo-{name}.jpg" width="{width}" height="{height}" alt="{esc(alt,quote=True)}" decoding="async" loading="{'eager' if eager else 'lazy'}" {'fetchpriority="high"' if eager else ''}>'''
    if name in OPTIMIZED:
        image = f'<picture><source type="image/webp" srcset="assets/demo/pos-demo-{name}-640.webp 640w, assets/demo/pos-demo-{name}-1280.webp 1280w" sizes="(max-width: 800px) 94vw, 60vw">{image}</picture>'
    return f'''<figure class="product-shot"><a class="shot-link" href="assets/demo/pos-demo-{name}.jpg" aria-label="Enlarge screenshot: {esc(alt,quote=True)}">{image}</a><figcaption>Actual demo POS <span class="caption-text">{esc(caption or alt)}</span></figcaption></figure>'''

def page(title, description, active, content, filename):
    def nav(label, href, key):
        return f'<a href="{href}"'+(' aria-current="page"' if key == active else '')+f'>{label}</a>'
    image = LOOKUP.get(filename.removesuffix('.html'), {}).get('image', 'register')
    head = metadata(filename, title, description, image, SIZES[image], LOOKUP.get(filename.removesuffix('.html'), {}).get('name'))
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#244534">{head}<link rel="icon" href="assets/flower.svg?v={asset_version('assets/flower.svg')}" type="image/svg+xml"><link rel="stylesheet" href="assets/site.css?v={asset_version('assets/site.css')}"><script src="assets/site.js?v={asset_version('assets/site.js')}" defer></script></head>
<body><a class="skip" href="#content">Skip to content</a><header class="site-header"><div class="wrap header-inner">{brand()}<button class="menu-toggle" type="button" aria-controls="site-nav" aria-expanded="false" hidden>Menu</button><nav id="site-nav" aria-label="Main navigation">{nav('Around the shop','features.html','features')}{nav('Product manual','manual.html','manual')}{nav('Hosting &amp; data','hosting.html','hosting')}<a href="index.html#our-story">Our story</a>{button('Try the demo',DEMO)}</nav></div></header>
<main id="content">{content}</main>
<footer class="footer"><div class="wrap"><div class="footer-top"><div>{brand()}<p>Built alongside the people who use it.<br> Designed by <a href="https://stratadevplatform.com/">Strata Development Platform</a> in conjunction with <a href="https://www.thegardengateflowershop.com/">The Garden Gate Florist</a>.</p></div><nav aria-label="Footer navigation"><a href="features.html">Explore features</a><a href="manual.html">Product manual</a><a href="hosting.html">Hosting &amp; data</a><a href="migration.html">Moving your shop</a><a href="faq.html">Questions &amp; answers</a><a href="demo.html">Demo guide</a><a href="{REPO}">Product source</a><a href="{CONTACT}">Contact us</a></nav></div><div class="footer-bottom"><span>Browser-based alpha · Your shop. Your data. Your choice.</span><span>Demo screenshots captured November 22, 2026</span></div></div></footer></body></html>'''

def cta():
    return f'<section class="closing"><div class="wrap closing-inner"><div><p class="eyebrow">Come on in</p><h2>Take a look behind the counter.</h2><p>Try an order in the sample shop. See how it feels, then talk with us about your own.</p></div><div class="actions">{button("Try the live demo",DEMO)}{button("Talk to us",CONTACT,True)}</div></div></section>'

def cards(features=FEATURES):
    return ''.join(f'''<article class="feature-card" data-feature data-group="{esc(f['group'],quote=True)}" data-keywords="{esc(' '.join(t+' '+p for t,p in f['capabilities'])+' '+f['setup'],quote=True)}"><p class="eyebrow">{esc(f['tag'])}</p><h3><a href="{f['slug']}.html">{esc(f['name'])}</a></h3><p>{esc(f['desc'])}</p><a class="text-link" href="{f['slug']}.html">Explore {esc(f['name'].lower())}</a></article>''' for f in features)

def home():
    flows = [
        ('counter', 'At the counter', 'A quick sale. A clear receipt.', 'Type an arrangement, scan a SKU or browse the catalog. Keep the items, discounts and totals beside the checkout controls, with a keyboard made for touch.', 'register', 'register.html'),
        ('ticket', 'At the design bench', 'Keep the message with the work.', 'Carry the sender, recipient, card message and delivery date into the current ticket. Find saved recipients and previous messages for repeat customers.', 'ticket', 'orders.html'),
        ('delivery', 'On the road', 'A shared record of the doorstep.', 'Record paper-ticket deliveries, notes and the proof actually collected. Return to a branded delivery report and the linked order when the shop needs it.', 'delivery-proof', 'deliveries.html'),
        ('office', 'In the office', 'Know what is still due.', 'Find House Accounts, apply partial payments and send statements with unpaid invoice copies. Review collection activity separately from invoice-date sales.', 'accounts', 'accounting.html'),
    ]
    tabs = ''.join(f'<a class="workflow-tab" href="#flow-{key}" data-workflow-tab="flow-{key}">{shop_sketch(key)}<span>{label}</span></a>' for key,label,*_ in flows)
    panels = ''.join(f'<section class="workflow-panel" id="flow-{key}" data-workflow-panel><div><p class="eyebrow">{label}</p><h3>{title}</h3><p>{desc}</p><a class="text-link" href="{href}">Explore this workflow</a></div>{shot(image)}</section>' for key,label,title,desc,image,href in flows)
    faq = ''.join(f'<details class="faq-answer"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in QUESTIONS[1:4])
    return f'''<section class="workbench-hero" aria-labelledby="workbench-heading"><div class="workbench-image"><picture><source type="image/webp" srcset="assets/workbench-640.webp 640w, assets/workbench-960.webp 960w, assets/workbench-1600.webp 1600w" sizes="(max-width: 800px) 100vw, 65vw"><img src="assets/workbench-1600.webp" width="1600" height="1067" alt="Garden flowers, snips, kraft paper and ribbon on a warmly lit florist’s workbench." fetchpriority="high" decoding="async"></picture><p class="workbench-tag">Made for the<br> everyday flower shop.</p></div><div class="wrap workbench-inner"><div class="workbench-copy"><p class="eyebrow"><span>Built alongside working florists</span></p><h1 id="workbench-heading">More time<br> for flowers.<br> <em>Less time chasing<br> paperwork.</em></h1><p class="lede">Florist point of sale for orders, deliveries and House Accounts, all together.</p><div class="actions">{button('Take a look inside',DEMO)}<a class="text-link" href="#shop-day">See how it works</a></div><p class="hero-note">A browser-based alpha. Self-hosted or cloud hosted.</p></div></div></section>
<div class="hero-footnote wrap"><span>Developed with <a href="https://www.thegardengateflowershop.com/">The Garden Gate Florist</a></span><a href="hosting.html">Your shop. Your data. Your choice.</a></div>
<section class="section workflow-section" id="shop-day"><div class="wrap"><div class="section-heading"><p class="eyebrow">One connected working day</p><h2>From your first phone call<br> to your last delivery.</h2><p>A familiar rhythm, with the details kept together. Take a tour of the real POS screens behind the work.</p></div><div data-workflow-showcase><nav class="workflow-tabs" aria-label="Explore a florist workflow">{tabs}</nav>{panels}</div></div></section>
<section class="section tinted"><div class="wrap"><div class="section-heading"><p class="eyebrow">Beyond the sale</p><h2>The tools around every order.</h2><p>Keep the office, shop floor and team working from the same information.</p></div><div class="feature-grid">{cards([LOOKUP[x] for x in ['wire-services','events','staff']])}</div><div class="actions section-actions">{button('See all built-in features','features.html',True)}</div></div></section>
<section class="section"><div class="wrap split"><div><p class="eyebrow">Time your team can review</p><h2>A week everyone<br> can make sense of.</h2><p>Monday–Sunday grids show recorded clock-in/out times, breaks, weekly hours and pay-period totals. Employees review their own time; authorized staff follow up on corrections.</p><a class="text-link" href="staff.html">Explore timeclock and payroll preparation</a></div>{shot('timesheet-grid')}</div></section>
<section class="section shop-story" id="our-story"><div class="wrap story-grid"><div><p class="eyebrow">Why we built it</p><h2>It started with<br> a working flower shop.</h2><p>At The Garden Gate Florist in Orangeburg, South Carolina, the work is personal. So are the tools a shop comes to rely on.</p><p>We wanted a POS that kept up with the counter, the design bench and the office, without taking useful features away to sell another product. Flower Shop POS grew out of that everyday work.</p><p>Developed by <a href="https://stratadevplatform.com/">Strata Development Platform</a> in conjunction with <a href="https://www.thegardengateflowershop.com/">The Garden Gate Florist</a>.</p></div><aside class="story-note"><img src="assets/flower.svg" width="60" height="72" alt="" loading="lazy"><p class="story-principle">Useful tools<br> should stay useful.</p><p>Your customer history, your familiar workflows and your shop’s records deserve a lasting place.</p><a class="text-link" href="hosting.html">Read about hosting and data ownership</a></aside></div></section>
<section class="ownership"><div class="wrap ownership-grid"><div><p class="eyebrow">A promise to your shop</p><h2>Your shop.<br> Your records.<br> <em>Your choice.</em></h2></div><div><p class="large-copy">Keep the history your customers count on.</p><p>Choose self-hosting or cloud hosting. Plan your move around your customers, orders and payments, with account balances reconciled before cutover.</p><p>We won’t remove features your shop depends on to push you into another product.</p><div class="actions">{button('Plan a move','migration.html',True)}{button('Compare hosting','hosting.html',True)}</div></div></div></section>
<section class="section"><div class="wrap faq-home"><div><p class="eyebrow">Before you try it</p><h2>A few practical questions.</h2><a class="text-link" href="faq.html">Read all questions and answers</a></div><div>{faq}</div></div></section>
<section class="section tinted"><div class="wrap manual-callout"><div class="book-mark" aria-hidden="true">Aa</div><div><p class="eyebrow">A little help, right when you need it</p><h2>A manual that follows your day.</h2><p>Look up a payment, a print setting or a delivery task. Clear steps and real screens, ready when someone at the shop needs a hand.</p></div>{button('Open the product manual','manual.html')}</div></section>{cta()}'''

def questions():
    answers = ''.join(f'<details class="faq-answer" open><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in QUESTIONS)
    return f'<section class="page-intro wrap"><p class="eyebrow">Before the next step</p><h1>Flower Shop POS questions, answered.</h1><p class="lede">Practical answers about the demo, hosting, House Accounts, payments and moving your records.</p></section><section class="section"><div class="wrap readable">{answers}<div class="actions">{button("Read the product manual","manual.html",True)}{button("Talk through your shop",CONTACT)}</div></div></section>{cta()}'

def migration():
    steps = [('Inventory what matters.', 'Customers, orders, invoices, payments, credits, open account balances, delivery proof and source documents can all matter. Include records the new POS may not use every day, so the shop can still refer to them.'), ('Preserve the evidence.', 'Use the exports and authorized source access available to the shop. Retain source identifiers and documents, then map records into a separate practice installation before a production import.'), ('Prove the balances.', 'Compare source and destination account by account. Check invoice/payment links, partial collections, refunds and credits. Keep exceptions visible; a finished import is not the same as a reconciled account.'), ('Rehearse the cutover.', 'Review sample tickets, statements, reports and customer history. Agree the final snapshot, backup, remaining changes and rollback plan before moving daily work.')]
    body = ''.join(f'<article class="migration-step"><h2>{title}</h2><p>{desc}</p></article>' for title,desc in steps)
    return f'<section class="page-intro wrap"><p class="eyebrow">Moving to a new florist POS</p><h1>Bring the history.<br> Match the balances.</h1><p class="lede">Switching systems should preserve the records your customers and office rely on. Plan the evidence, mappings and checks before the move.</p></section><section class="section"><div class="wrap split"><div>{body}<aside class="notice"><h2>Plan around the source you have.</h2><p>Access, exports and record quality vary by provider. We do not promise a universal automatic import. Keep a source archive and agree how to handle unresolved records before cutover.</p></aside></div>{shot("accounts")}</div></section><section class="section tinted"><div class="wrap readable"><h2>One shop. A considered deployment.</h2><p>Choose managed hosting or self-hosting, then configure roles, registers, printers and delivery pricing in a practice shop. Keep real credentials and customer data out of the public demo.</p><div class="actions">{button("Discuss your migration",CONTACT)}{button("Review hosting choices","hosting.html",True)}</div></div></section>{cta()}'

def directory():
    groups = list(dict.fromkeys(f['group'] for f in FEATURES))
    filters = ''.join(f'<button type="button" data-filter="{g}" aria-pressed="false">{g}</button>' for g in groups)
    return f'''<section class="page-intro wrap"><p class="eyebrow">The feature tour</p><h1>Built for the whole flower shop.</h1><p class="lede">Explore the tools behind the counter, on the bench, out on the road and in the office. Every tour connects to the step-by-step manual.</p></section><section class="section directory"><div class="wrap"><div class="filter-toolbar" data-enhance hidden><div><label for="feature-search">Find a feature</label><input id="feature-search" type="search" placeholder="Try barcode, statement, recipe or payroll"></div><div class="filter-buttons" aria-label="Feature categories"><button type="button" data-filter="all" aria-pressed="true">All features</button>{filters}</div></div><p id="feature-status" class="result-status" aria-live="polite"></p><div class="feature-grid">{cards()}</div><p id="feature-empty" hidden>No features match. Try another term or choose All features.</p><div class="notice"><h2>Built in, with the right setup.</h2><p>Core order, register and account workflows live in the POS. Optional services need their own configuration: SMTP for email, Google services for address suggestions and mileage, an FSN account for wire services, and compatible hardware for direct printing. Each feature page explains its requirements.</p></div></div></section>{cta()}'''

def feature(f):
    sections = ''.join(f'<article class="capability"><span class="step-num">0{i}</span><div><h2>{esc(t)}</h2><p>{esc(p)}</p></div></article>' for i,(t,p) in enumerate(f['capabilities'],1))
    extra = ''
    if f['slug']=='hosting':
        extra = '''<section class="section tinted"><div class="wrap"><div class="section-heading"><p class="eyebrow">Move with evidence</p><h2>Keep the balance. Keep the history.</h2><p>A useful migration preserves more than the fields on today’s order screen.</p></div><div class="three-columns"><article><h3>Preserve</h3><p>Customers, recipients, invoices, payment detail, credits, fees, products and original documents. Archive source-only information when it has no target field.</p></article><article><h3>Reconcile</h3><p>Compare every open account in exact cents to source evidence at the agreed cutoff. Report exceptions explicitly and automate comparison wherever possible.</p></article><article><h3>Rehearse</h3><p>Validate an isolated import and cutover plan. Review the remaining exceptions and retain the source mapping, backups and acceptance record.</p></article></div></div></section>'''
    elif f['slug']=='deliveries':
        extra = f'<section class="section tinted"><div class="wrap split"><div><p class="eyebrow">After the doorstep</p><h2>A report you can come back to.</h2><p>The sample below is an actual demo report. It shows a linked ticket and collected proof. Missing signature or location information is labeled honestly.</p><a class="text-link" href="manual.html#delivery-reports">How delivery reports work</a></div>{shot("delivery-proof")}</div></section>'
    elif f['slug']=='register':
        extra = f'<section class="section tinted"><div class="wrap split"><div><p class="eyebrow">Manual entry or catalog</p><h2>Find the item without leaving the sale.</h2><p>Search and scroll the catalog, then return to the receipt. Account payments and Wire Out open within the register workflow.</p><a class="text-link" href="manual.html#barcode-catalog">Catalog and barcode instructions</a></div>{shot("catalog")}</div></section>'
    elif f['slug']=='accounting':
        extra = f'<section class="section tinted"><div class="wrap split"><div><p class="eyebrow">From balance to payment</p><h2>See every open account.</h2><p>Sort by amount or name, inspect invoices and start a payment from the account row. The live demo also shows how historical verification exceptions remain visible.</p><a class="text-link" href="manual.html#statements">Statements and customer documents</a></div>{shot("accounts")}</div></section>'
    return f'''<section class="page-intro wrap"><a class="breadcrumb" href="features.html">All features / {esc(f['name'])}</a><p class="eyebrow">{esc(f['tag'])}</p><h1>{esc(f['title'])}</h1><p class="lede">{esc(f['desc'])}</p><div class="actions">{button('Try the live demo',DEMO)}{button('Read the instructions','manual.html#'+f['manual'],True)}</div></section><section class="feature-visual wrap">{shot(f['image'],eager=True)}</section><section class="section"><div class="wrap capability-list">{sections}<aside class="notice"><h2>What to know before you start</h2><p>{esc(f['setup'])}</p><a class="text-link" href="manual.html#{f['manual']}">Follow this workflow in the product manual</a></aside></div></section>{extra}{cta()}'''

def manual():
    count = sum(len(articles) for _,_,_,articles in MANUAL)
    toc = ''.join(f'<a href="#{id}" data-toc="{id}">{title}<span>{len(articles)}</span></a>' for id,title,_,articles in MANUAL)
    groups=[]
    for id,title,desc,articles in MANUAL:
        body=[]
        for a in articles:
            steps=''.join(f'<li>{esc(step)}</li>' for step in a['steps'])
            note=f'<aside class="article-note">{esc(a["note"])}</aside>' if a['note'] else ''
            image=shot(a['image']) if a['image'] else ''
            body.append(f'''<article class="manual-article" id="{a['id']}" data-article data-keywords="{esc(a['keywords'],quote=True)}"><details><summary><span><span class="article-role">{esc(a['role'])}</span><span class="article-title">{esc(a['title'])}</span><span class="article-path">{esc(a['where'])}</span></span><span class="expand-mark" aria-hidden="true">+</span></summary><div class="article-body"><a class="permalink" href="#{a['id']}">Link to this task</a><ol>{steps}</ol>{note}{image}</div></details></article>''')
        groups.append(f'<section class="manual-group" id="{id}" data-manual-group><div class="manual-group-heading"><h2>{title}</h2><p>{desc}</p></div>{"".join(body)}</section>')
    return f'''<section class="manual-intro wrap"><p class="eyebrow">The product manual</p><h1>What would you like to do?</h1><p class="lede">Browse the way a florist’s day unfolds, or find a specific task. Clear steps, real screens and the setup details that matter.</p><p class="version-note">{count} task guides · Guidance reviewed November 25, 2026 · Demo screenshots November 22, 2026</p></section><div class="wrap manual-layout"><aside class="manual-sidebar"><p class="eyebrow">Browse the manual</p><nav aria-label="Manual chapters">{toc}</nav><a class="sidebar-demo" href="{DEMO}">Practice in the sample shop</a></aside><div class="manual-main"><div class="manual-tools" data-enhance hidden><label for="manual-search">Search tasks, features and instructions</label><div class="search-row"><input id="manual-search" type="search" placeholder="Try house payment, barcode, break or recipe"><button type="button" id="clear-search">Clear</button></div><div class="manual-controls"><span id="manual-status" aria-live="polite">{count} tasks available</span><button type="button" id="expand-all">Expand all</button><button type="button" id="collapse-all">Collapse all</button><button type="button" id="print-manual">Print manual</button></div></div><noscript><p class="notice">Browse chapters and open a task for its instructions. Search and bulk controls are available with JavaScript enabled.</p></noscript><p class="manual-context">Menus depend on your role and active location. Optional integrations require configuration. Screenshots contain fictional demo records; some sample records intentionally show missing or unverified information.</p><div id="manual-empty" class="notice" hidden><h2>No matching tasks</h2><p>Try a shorter term, such as “payment”, “print” or “delivery”, or clear the search to browse all chapters.</p></div>{''.join(groups)}<div class="manual-end"><h2>Still need a hand?</h2><p>Keep the order/account reference and the displayed message ready. Share credentials only through your normal secure support process.</p>{button('Contact Strata Development Platform',CONTACT,True)}</div></div></div>'''

def demo():
    return f'''<section class="page-intro wrap"><p class="eyebrow">Try a working shop</p><h1>Take a look behind the counter.</h1><p class="lede">The public demo is a real POS with fictional customers, arrangements, invoices, event proposals and timecards. Explore it as a customer of the product would.</p><div class="actions">{button('Open sample shop',DEMO)}{button('Start with the manual','manual.html#first-day',True)}</div></section><section class="section"><div class="wrap split"><div><h2>A useful first visit</h2><ol class="demo-steps"><li><strong>Choose a sample role.</strong> Use the owner, staff, driver or timeclock account shown on the demo sign-in page. Menus vary by access.</li><li><strong>Open the register.</strong> Type an arrangement, browse products and inspect the receipt. Try a customer/recipient lookup and the touch keyboard.</li><li><strong>Follow a ticket.</strong> Browse Orders, open a sample ticket, inspect its details and look at the Delivery board.</li><li><strong>Visit the office.</strong> Explore open accounts, reports, event proposals and the weekly timeclock grid.</li></ol><aside class="notice"><h3>It resets every hour.</h3><p>Use fictional information for practice. Your changes may disappear at the next reset. Keep real contacts, payment-card details, credentials and external sends out of the public demo.</p></aside></div>{shot('today',eager=True)}</div></section><section class="section tinted"><div class="wrap"><h2>What the screenshots show</h2><p>Captured directly from this demo on November 22, 2026. We added a fictional seasonal order and paper delivery, and filled an unsaved register cart. Existing sample records supply customers, accounts, events, FSN test orders and timecards. Screens are not redesigned mockups.</p><p>These captures show POS build <code>2e2d0de</code>; the live demo may have a newer build. Integrations, missing proof and unverified historical examples are shown as the application reports them; a screenshot is not evidence of a completed external payment or live provider send.</p><a class="text-link" href="features.html">Explore the full feature tour</a></div></section>{cta()}'''

def build():
    DIST.mkdir(exist_ok=True)
    pages={'index.html':('Florist POS software','Flower shop POS software for counter sales, orders, delivery, House Accounts and staff timekeeping. Explore the real demo, user manual and hosting choices.','home',home()),'features.html':('Explore the features','Explore florist POS features for touchscreen checkout, orders, delivery proof, House Accounts, FSN, printing, events and timekeeping.','features',directory()),'manual.html':('Product manual','Search step-by-step Flower Shop POS instructions for counter sales, orders, delivery, accounts, events, printing, timeclock and administration.','manual',manual()),'demo.html':('Live demo guide','Try the Flower Shop POS demo with fictional customers, arrangements, accounts, delivery logs and timecards. Follow a guided first visit.','demo',demo()),'faq.html':('Questions and answers','Find answers about Flower Shop POS hosting, migrations, House Accounts, FSN, external card payments, planned Stripe support and the public alpha demo.','faq',questions()),'migration.html':('Moving your flower shop','Plan a florist POS migration that preserves customer history, invoices and payments. Reconcile House Account balances before moving daily work.','migration',migration())}
    for f in FEATURES:
        pages[f['slug']+'.html']=(f['name'],f['desc'],'hosting' if f['slug']=='hosting' else 'features',feature(f))
    for name,(title,desc,active,body) in pages.items():
        (DIST/name).write_text(page(title,desc,active,body,name),encoding='utf-8')
    crawler_files(pages)
    (DIST/'404.html').write_text('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Page not found | Flower Shop POS</title><link rel="stylesheet" href="/assets/site.css"></head><body><main class="wrap page-intro"><p class="eyebrow">Flower Shop POS</p><h1>That page is not here.</h1><p>Browse the feature tour or find the task in the manual.</p><div class="actions"><a class="button" href="/">Home</a><a class="button secondary" href="/manual.html">Product manual</a></div></main></body></html>''')
    print(f'Built {len(pages)} pages, {len(FEATURES)} feature tours, {sum(len(x[3]) for x in MANUAL)} manual tasks.')

if __name__=='__main__':
    build()
