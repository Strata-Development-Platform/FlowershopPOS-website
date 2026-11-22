"""Render the static marketing website and task-based product manual (stdlib only)."""
from html import escape as esc
from pathlib import Path
import json
from features import FEATURES
from manual import MANUAL

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
DEMO = 'https://demo-shop.stratadevplatform.com/'
REPO = 'https://github.com/Strata-Development-Platform/Flower-Shop-POS'
CONTACT = 'mailto:hello@stratadevplatform.com?subject=Flower%20Shop%20POS%20inquiry'
LOOKUP = {f['slug']: f for f in FEATURES}
SIZES = json.loads((ROOT/'site/screenshots.json').read_text())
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
    return '<a class="brand" href="index.html"><img src="assets/flower.svg" alt="" width="32" height="32"><span>Flower Shop <b>POS</b></span></a>'

def shot(name, caption=None, eager=False):
    alt = SHOTS[name]
    width, height = SIZES[name]
    return f'''<figure class="product-shot"><a class="shot-link" href="assets/demo/pos-demo-{name}.jpg" aria-label="Enlarge screenshot: {esc(alt,quote=True)}"><img src="assets/demo/pos-demo-{name}.jpg" width="{width}" height="{height}" alt="{esc(alt,quote=True)}" loading="{'eager' if eager else 'lazy'}" {'fetchpriority="high"' if eager else ''}></a><figcaption><span class="live-dot" aria-hidden="true"></span>Actual demo POS <span class="caption-text">{esc(caption or alt)}</span></figcaption></figure>'''

def page(title, description, active, content):
    def nav(label, href, key):
        return f'<a href="{href}"'+(' aria-current="page"' if key == active else '')+f'>{label}</a>'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#142348"><meta name="description" content="{esc(description,quote=True)}"><title>{esc(title)} | Flower Shop POS</title><link rel="icon" href="assets/flower.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/site.css"><script src="assets/site.js" defer></script></head>
<body><a class="skip" href="#content">Skip to content</a><header class="site-header"><div class="wrap header-inner">{brand()}<button class="menu-toggle" type="button" aria-controls="site-nav" aria-expanded="false" hidden>Menu</button><nav id="site-nav" aria-label="Main navigation">{nav('Features','features.html','features')}{nav('Product manual','manual.html','manual')}{nav('Hosting &amp; data','hosting.html','hosting')}{nav('Demo guide','demo.html','demo')}{button('Try the demo',DEMO)}</nav></div></header>
<main id="content">{content}</main>
<footer class="footer"><div class="wrap"><div class="footer-top"><div>{brand()}<p>Built alongside the people who use it.<br>Designed by <a href="https://stratadevplatform.com/">Strata Development Platform</a> in conjunction with <a href="https://www.thegardengateflowershop.com/">The Garden Gate Florist</a>.</p></div><nav aria-label="Footer navigation"><a href="features.html">Explore features</a><a href="manual.html">Product manual</a><a href="hosting.html">Hosting &amp; data</a><a href="demo.html">Demo guide</a><a href="{REPO}">Product source</a><a href="{CONTACT}">Contact us</a></nav></div><div class="footer-bottom"><span>Your shop. Your data. Your choice.</span><span>Screenshots: fictional demo records · November 22, 2026</span></div></div></footer></body></html>'''

def cta():
    return f'<section class="closing"><div class="wrap closing-inner"><div><p class="eyebrow">See how it fits your shop</p><h2>Take it for a test run.</h2><p>Explore the sample shop, then talk through your hosting and migration needs.</p></div><div class="actions">{button("Open live demo",DEMO)}{button("Talk to us",CONTACT,True)}</div></div></section>'

def cards(features=FEATURES):
    return ''.join(f'''<article class="feature-card" data-feature data-group="{esc(f['group'],quote=True)}" data-keywords="{esc(' '.join(t+' '+p for t,p in f['capabilities'])+' '+f['setup'],quote=True)}"><p class="eyebrow">{esc(f['tag'])}</p><h3><a href="{f['slug']}.html">{esc(f['name'])}</a></h3><p>{esc(f['desc'])}</p><a class="text-link" href="{f['slug']}.html">Explore {esc(f['name'].lower())}</a></article>''' for f in features)

def home():
    ribbon = ''.join(f'<a href="{slug}.html">{label}</a>' for slug,label in [('register','Counter sales'),('orders','Orders & design'),('deliveries','Delivery proof'),('accounting','House accounts'),('staff','Timeclock & payroll')])
    return f'''<section class="hero"><div class="wrap hero-grid"><div class="hero-copy"><p class="eyebrow">Built with a working flower shop</p><h1>A florist’s day.<br><em>All together.</em></h1><p class="lede">From the first call to the final delivery, keep your counter, design bench, accounts and team working from the same information.</p><div class="actions">{button('Explore the live demo',DEMO)}{button('See what’s built in','features.html',True)}</div><p class="hero-note">Self-hosted or cloud hosted. Your shop owns its data.</p></div><div class="hero-product"><div class="window-label"><span aria-hidden="true">● ● ●</span><span>The counter, ready for the next customer</span></div>{shot('register','A real register session with fictional purchases.',True)}</div></div><nav class="wrap workflow-strip" aria-label="Explore everyday work">{ribbon}</nav></section>
<section class="section"><div class="wrap"><div class="section-heading"><p class="eyebrow">Built around the work</p><h2>More than a place to ring up flowers.</h2><p>One connected workflow for everyday orders, special occasions and the details that happen in between.</p></div><div class="feature-grid home-features">{cards([LOOKUP[x] for x in ['orders','deliveries','accounting','events','wire-services','staff']])}</div><a class="text-link" href="features.html">Browse all features and configuration options</a></div></section>
<section class="section tinted"><div class="wrap split"><div><p class="eyebrow">A handoff everyone can follow</p><h2>Keep the details with the delivery.</h2><p>Assign the driver, record the stop and come back to a shared history. A one-page report brings together the information actually collected.</p><ul class="check-list"><li>Received-by details, notes and reported miles</li><li>Photos, signatures and device position when captured</li><li>A direct link to the current ticket</li><li>Paper-ticket deliveries that can be linked later</li></ul>{button('Explore delivery workflows','deliveries.html',True)}</div>{shot('deliveries')}</div></section>
<section class="section"><div class="wrap split reverse"><div><p class="eyebrow">Ready for the whole team</p><h2>A clear week. An understandable balance.</h2><p>Give staff a Monday–Sunday timesheet they can review. Give the office current house-account balances, useful customer documents and reports that distinguish sales from collections.</p><div class="inline-links"><a href="staff.html">Timeclock &amp; payroll</a><a href="accounting.html">Payments &amp; accounts</a></div></div>{shot('timesheet-grid')}</div></section>
<section class="ownership"><div class="wrap ownership-grid"><div><p class="eyebrow">Independence is part of the product</p><h2>Your shop.<br>Your data.<br><em>Your choice.</em></h2></div><div><p class="large-copy">We won’t remove features your shop depends on to push you into another product.</p><p>Choose managed cloud hosting or run on your own infrastructure. Keep your records, configure the workflows and plan migrations with balance reconciliation at the center.</p>{button('Hosting, ownership & migration','hosting.html',True)}</div></div></section>
<section class="section"><div class="wrap manual-callout"><div class="book-mark" aria-hidden="true">Aa</div><div><p class="eyebrow">Learn it by doing it</p><h2>A product manual, built into the site.</h2><p>Find a task, follow the steps, and see the actual POS screen. Search by feature or browse from order entry through administration.</p></div>{button('Open the product manual','manual.html')}</div></section>{cta()}'''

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
    return f'''<section class="manual-intro wrap"><p class="eyebrow">The product manual</p><h1>What would you like to do?</h1><p class="lede">Browse the way a florist’s day unfolds, or find a specific task. Clear steps, real screens and the setup details that matter.</p><p class="version-note">{count} task guides · Reviewed against POS build <code>2e2d0de</code> · November 22, 2026</p></section><div class="wrap manual-layout"><aside class="manual-sidebar"><p class="eyebrow">Browse the manual</p><nav aria-label="Manual chapters">{toc}</nav><a class="sidebar-demo" href="{DEMO}">Practice in the sample shop</a></aside><div class="manual-main"><div class="manual-tools" data-enhance hidden><label for="manual-search">Search tasks, features and instructions</label><div class="search-row"><input id="manual-search" type="search" placeholder="Try house payment, barcode, break or recipe"><button type="button" id="clear-search">Clear</button></div><div class="manual-controls"><span id="manual-status" aria-live="polite">{count} tasks available</span><button type="button" id="expand-all">Expand all</button><button type="button" id="collapse-all">Collapse all</button><button type="button" id="print-manual">Print manual</button></div></div><noscript><p class="notice">Browse chapters and open a task for its instructions. Search and bulk controls are available with JavaScript enabled.</p></noscript><p class="manual-context">Menus depend on your role and active location. Optional integrations require configuration. Screenshots contain fictional demo records; some sample records intentionally show missing or unverified information.</p><div id="manual-empty" class="notice" hidden><h2>No matching tasks</h2><p>Try a shorter term, such as “payment”, “print” or “delivery”, or clear the search to browse all chapters.</p></div>{''.join(groups)}<div class="manual-end"><h2>Still need a hand?</h2><p>Keep the order/account reference and the displayed message ready. Share credentials only through your normal secure support process.</p>{button('Contact Strata Development Platform',CONTACT,True)}</div></div></div>'''

def demo():
    return f'''<section class="page-intro wrap"><p class="eyebrow">Try a working shop</p><h1>Take a look behind the counter.</h1><p class="lede">The public demo is a real POS with fictional customers, arrangements, invoices, event proposals and timecards. Explore it as a customer of the product would.</p><div class="actions">{button('Open sample shop',DEMO)}{button('Start with the manual','manual.html#first-day',True)}</div></section><section class="section"><div class="wrap split"><div><h2>A useful first visit</h2><ol class="demo-steps"><li><strong>Choose a sample role.</strong> Use the owner, staff, driver or timeclock account shown on the demo sign-in page. Menus vary by access.</li><li><strong>Open the register.</strong> Type an arrangement, browse products and inspect the receipt. Try a customer/recipient lookup and the touch keyboard.</li><li><strong>Follow a ticket.</strong> Browse Orders, open a sample ticket, inspect its details and look at the Delivery board.</li><li><strong>Visit the office.</strong> Explore open accounts, reports, event proposals and the weekly timeclock grid.</li></ol><aside class="notice"><h3>It resets every hour.</h3><p>Use fictional information for practice. Your changes may disappear at the next reset. Keep real contacts, payment-card details, credentials and external sends out of the public demo.</p></aside></div>{shot('today',eager=True)}</div></section><section class="section tinted"><div class="wrap"><h2>What the screenshots show</h2><p>Captured directly from this demo on November 22, 2026. We added a fictional seasonal order and paper delivery, and filled an unsaved register cart. Existing sample records supply customers, accounts, events, FSN test orders and timecards. Screens are not redesigned mockups.</p><p>The demo is running POS build <code>2e2d0de</code>. Integrations, missing proof and unverified historical examples are shown as the application reports them; a screenshot is not evidence of a completed external payment or live provider send.</p><a class="text-link" href="features.html">Explore the full feature tour</a></div></section>{cta()}'''

def build():
    DIST.mkdir(exist_ok=True)
    pages={'index.html':('A florist’s day, all together','Flower Shop POS connects touchscreen sales, orders, delivery, house accounts, events, printing and your team.','home',home()),'features.html':('Explore the features','Explore the built-in tools and optional integrations in Flower Shop POS.','features',directory()),'manual.html':('Product manual','Search step-by-step Flower Shop POS instructions for counter sales, orders, delivery, accounts, events, printing, timeclock and administration.','manual',manual()),'demo.html':('Live demo guide','Explore fictional records and everyday workflows in the real Flower Shop POS demo.','demo',demo())}
    for f in FEATURES:
        pages[f['slug']+'.html']=(f['name'],f['desc'],'hosting' if f['slug']=='hosting' else 'features',feature(f))
    for name,(title,desc,active,body) in pages.items():
        (DIST/name).write_text(page(title,desc,active,body),encoding='utf-8')
    print(f'Built {len(pages)} pages, {len(FEATURES)} feature tours, {sum(len(x[3]) for x in MANUAL)} manual tasks.')

if __name__=='__main__':
    build()
