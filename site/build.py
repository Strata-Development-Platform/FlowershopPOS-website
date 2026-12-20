"""Render the marketing pages and searchable user guide (stdlib only)."""
from html import escape as esc
from pathlib import Path
import json
import re
from string import Template
from datetime import date
from changes import CHANGES
from checklist import checklist
from features import FEATURES
from pricing import pricing_data
from manual import MANUAL
from questions import QUESTIONS
from seo import metadata, crawler_files, asset_version

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
DEMO = 'https://demo-shop.stratadevplatform.com/'
CONTACT = 'mailto:hello@stratadevplatform.com?subject=Flower%20Shop%20POS%20inquiry'
PORTAL_LINKS = (
    '<a href="https://portal.stratadevplatform.com/login" target="_blank" rel="noopener noreferrer">Log in</a>'
    '<a href="https://portal.stratadevplatform.com/register" target="_blank" rel="noopener noreferrer">Create account</a>'
)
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

TASK_COUNT = sum(len(tasks) for _, _, _, tasks in MANUAL)

COUNTER = [
('register','Retail register','Ring up a walk-in sale','Scan a barcode or type a custom arrangement. Check the receipt as you add a card or a plant. The register shows tax, delivery and the card total before checkout.','counter-sales'),
('ticket','Orders & design','Take a phone order','Keep the buyer and recipient separate. Reuse a previous address, read the card back and add private design notes for the person making the arrangement.','take-order'),
('accounts','House accounts','Collect a partial payment','Find the buyer, check the open invoices and preview which balances a payment will reduce. Email a statement with the unpaid invoices attached.','house-accounts'),
('events','Events & proposals','Plan a wedding','Build an estimate by section, attach inspiration photos and send a customer-ready proposal. Track deposits and print a shopping list for the studio.','event-proposals'),
('customers','Customer history','Remember the regulars','Find the last bouquet by phone number or recipient. Review previous tickets and set up a recurring order for a weekly lobby arrangement.','customers'),
('accounting','Accounting','Close the register','Compare sales with money collected by date, store and register. Check refunds, look up an invoice and review spending by supplier.','daily-close'),
('timesheet-grid','Timeclock','Review the working week','See shifts, breaks and paid hours Monday through Sunday. Review missing time, document corrections and export approved hours.','weekly-timesheets'),
('printing','Printing','Give everyone the right copy','Print the enclosure card and driver slip on a florist ticket. With the Windows connector, route receipts and tickets to different printers at the same station.','printing'),
('settings','Hosting & setup','Keep control of your records','Choose managed cloud hosting or run the system yourself. Set shop defaults and location overrides, back up your data and check every open balance during migration.','migration')]

def shot(name, caption=None, eager=False):
    alt = SHOTS[name]
    width, height = SIZES[name]
    image = f'''<img src="assets/demo/pos-demo-{name}.jpg" width="{width}" height="{height}" alt="{esc(alt,quote=True)}" decoding="async" loading="{'eager' if eager else 'lazy'}" {'fetchpriority="high"' if eager else ''}>'''
    if name in OPTIMIZED:
        image = f'<picture><source type="image/webp" srcset="assets/demo/pos-demo-{name}-640.webp 640w, assets/demo/pos-demo-{name}-1280.webp 1280w" sizes="(max-width: 800px) 94vw, 60vw">{image}</picture>'
    return f'''<figure class="product-shot"><a class="shot-link zoom" data-full="assets/demo/pos-demo-{name}.jpg" href="assets/demo/pos-demo-{name}.jpg" aria-label="Enlarge screenshot: {esc(alt,quote=True)}">{image}</a><figcaption>Actual demo POS <span class="caption-text">{esc(caption or alt)}</span></figcaption></figure>'''


def read(name):
    return (ROOT / 'site' / (name + '.html')).read_text(encoding='utf-8').strip()


def render(name, **values):
    return Template(read(name)).substitute(demo=DEMO, **values)


def button(label, href, secondary=False):
    style = 'link' if secondary else 'btn'
    external = ' target="_blank" rel="noopener noreferrer"' if href == DEMO else ''
    return f'<a class="{style}" href="{esc(href, quote=True)}"{external}>{esc(label)}</a>'


def page(title, description, active, content, filename):
    home = active == 'home'
    feature = LOOKUP.get(filename.removesuffix('.html'), {})
    image = feature.get('image', 'today' if home or active in ('demo', 'compare') else 'register')
    image = {'migration': 'accounts', 'checklist': 'ticket', 'shop-examples': 'delivery-log'}.get(active, image)
    if filename == '404.html':
        head = '<meta name="robots" content="noindex,follow"><title>Page not found | Flower Shop POS</title>'
    else:
        head = metadata(filename, title, description, image, SIZES[image], feature.get('name'))
    brand = '<a href="/" class="brand"><img src="assets/flower.svg" width="40" height="62" alt="">Flower Shop POS</a>'
    preload = '<link rel="preload" href="assets/counter.webp" as="image" fetchpriority="high">' if home else ''
    # Deferred photos get a native fallback if scripting is disabled.
    content = re.sub(
        r'<img data-lazy="([^"]+)"([^>]+)>',
        r'<img loading="lazy" decoding="async" data-lazy="\1"\2><noscript><img loading="lazy" src="\1"\2></noscript>',
        content,
    )
    return render(
        'page', page_id=filename.removesuffix('.html'), metadata=head, brand=brand, active=active, content=content, portal_links=PORTAL_LINKS,
        main_class='manual' if active == 'manual' else 'product' if not home else 'landing',
        mark=asset_version('assets/flower.svg'), css=asset_version('assets/site.css'),
        js=asset_version('assets/site.js'), preload=preload, prefix='' if home else '/',
        features='#features' if home else 'features.html',
        tour=render('tour') if 'data-tour=' in content else '',
        symbols=read('icons') if home or 'id="delivery"' in content else '',
    ) + '\n'


def cta():
    return f'''<section class="guide-banner"><div class="bound guide-call">
    <div><p class="eyebrow">The sample shop</p><h2>Try a practice order.</h2></div>
    <div class="actions"><a class="btn honey" href="{DEMO}" target="_blank" rel="noopener noreferrer">Open live demo</a>
    <a class="link" href="demo.html" data-tour="0">Take the guided tour</a></div>
    </div></section>'''


def faq_rows(questions):
    rows = []
    for question, answer, *links in questions:
        related = ''.join(button(label, target, True) for label, target in links)
        rows.append(f'<details class="faq-answer"><summary>{esc(question)}</summary>'
                    f'<p>{esc(answer)}</p>{related}</details>')
    return '\n'.join(rows)


def counter():
    rows = []
    # These anchors were published on the former shop-day tour.
    bookmarks = {'register': 'flow-counter', 'ticket': 'flow-ticket', 'accounts': 'flow-office'}
    for index, (image, title, action, desc, task) in enumerate(COUNTER):
        bookmark = f' id="{bookmarks[image]}"' if image in bookmarks else ''
        rows.append(f'''<details name="features" id="show-{image}" data-image="{image}"{' open' if index == 0 else ''}>
        <summary{bookmark}>{esc(title)}</summary><p>{esc(desc)}</p>
        <a class="link" href="manual.html#{task}">{esc(action)}</a></details>''')
    return '\n'.join(rows)


def home():
    return render('home', latest=display_date(CHANGES[0][0]), counter=counter(), count=TASK_COUNT, wire=read('wire'), delivery=read('delivery'),
                  faq=faq_rows(QUESTIONS[1:4]))


def display_date(iso):
    day = date.fromisoformat(iso)
    return f'{day:%B} {day.day}, {day.year}'


def changelog():
    rows = []
    months = {}
    first = CHANGES[-1][0]
    for iso, title, label, href, notes in CHANGES:
        month = iso[:7]
        if month not in months:
            months[month] = date.fromisoformat(iso).strftime('%B %Y')
            rows.append(f'<header class="section-head" id="month-{month}">'
                        f'<h2>{months[month]}</h2><a class="link" href="#top">Back to top</a></header>')
        items = ''.join(f'<li><strong>{esc(topic)}</strong> {esc(note)}</li>' for topic, note in notes)
        rows.append(f"""<article class="update" id="update-{iso}">
          <a class="dateline" href="#update-{iso}"><time datetime="{iso}">{display_date(iso)}</time></a>
          <div><h3>{esc(title)}</h3><ul>{items}</ul>
          <a class="text-link" href="{esc(href)}">{esc(label)}</a></div>
        </article>""")
    jumps = ''.join(f'<a class="link" href="#month-{key}">{label}</a>'
                    for key, label in months.items())
    return f"""<section class="cover"><div class="wrap page-intro">
        <p class="eyebrow">Product changelog</p><h1>What’s new in Flower Shop POS</h1>
        <p class="lede">Follow the changes since the first build on {display_date(first)}. Dates show when updates entered the main product build in Eastern time. Individual shops may receive them later.</p>
        <nav class="actions" aria-label="Browse changelog">{jumps}
          <a class="btn" href="#update-{first}">Jump to the first build</a>
        </nav></div></section>
        <div class="wrap updates">{''.join(rows)}</div>{cta()}"""


def questions():
    return f'''<section class="page-intro wrap"><p class="eyebrow">Before you choose</p>
    <h1>Questions from flower shops</h1>
    <p class="lede">Look up hosting, payments, storefronts and what it takes to bring your records with you.</p></section>
    <div class="section"><div class="wrap readable">{faq_rows(QUESTIONS)}
    <div class="actions">{button("Ask Strata",CONTACT)}{button("Request a custom integration","/#integrations",True)}</div>
    </div></div>{cta()}'''


def task(a):
    key = a['id']
    image = a['image']
    example = image in ('drop', 'grand')
    src = f'assets/{image}.webp' if example else f'assets/demo/pos-demo-{image}.jpg'
    examples = {
        'drop': ('Sample delivery', 'Illustrated example of a hotel delivery'),
        'grand': ('Grand Expression', 'Grand Expression, FSN product VA0110723'),
    }
    label, alt = examples[image] if example else ('Demo screen · ' + image.replace('-', ' ').title(), SHOTS[image])
    more = ''
    if key in ('wire-out', 'take-payment', 'vendor-invoices'):
        more = '<a class="link" href="/#integrations">Ask about another provider</a>'
    elif key in ('fsn-inbox', 'email-notifications'):
        more = '<a class="link" href="wire-services.html#fsn-access">Check FSN API access</a>'
    elif key == 'migration':
        more = '<a class="link" href="migration.html">Floranext migration services</a>'
    elif key == 'fsn-recipe':
        more = '<a class="link" href="wire-services.html#wire">Compare two FSN recipes</a>'
    elif key == 'mobile-delivery':
        more = '<a class="link" href="deliveries.html#delivery">View the signed example</a>'
    steps = '\n'.join(f'<li>{esc(step)}</li>' for step in a['steps'])
    return f'''<details class="task" id="{key}" data-role="{esc(a['role'])}" data-keywords="{esc(a['keywords'])}">
      <summary>{esc(a['title'])}</summary>
      <div class="task-body">
        <div class="task-path">{esc(a['where'])}</div><p>{esc(a['lead'])}</p>
        <ol>{steps}</ol><p class="hint">{esc(a['note'])}</p>
        <div class="task-bottom">
          <a class="link" href="{src}" data-full="{src}" data-alt="{esc(alt)}">{esc(label)}</a>
          {more}<a class="link" href="#{key}">Link to task</a><button class="link" data-print-task>Print this task</button>
        </div>
      </div>
    </details>'''


def manual():
    nav, chapters = [], []
    roles = set()
    for slug, name, description, tasks in MANUAL:
        roles.update(a['role'] for a in tasks)
        nav.append(f'<a href="#{slug}">{esc(name)}</a>')
        rows = '\n'.join(task(a) for a in tasks)
        chapters.append(f'''<section class="chapter" id="{slug}">
          <h2>{esc(name)}</h2><p>{esc(description)}</p>
          {rows}
        </section>''')
    return render('guide', navigation='\n'.join(nav), chapters='\n'.join(chapters),
                  total=len(MANUAL), count=TASK_COUNT,
                  roles=''.join(f'<option>{esc(role)}</option>' for role in sorted(roles - {'All staff'})))


def cards(features=FEATURES):
    return ''.join(f'''<article class="feature-card" data-feature data-group="{esc(f['group'],quote=True)}" data-keywords="{esc(' '.join(t+' '+p for t,p in f['capabilities'])+' '+f['setup'],quote=True)}"><p class="eyebrow">{esc(f['tag'])}</p><h3><a href="{f['slug']}.html">{esc(f['name'])}</a></h3><p>{esc(f['desc'])}</p><a class="text-link" href="{f['slug']}.html">Explore {esc(f['name'].lower())}</a></article>''' for f in features)

def directory():
    groups = list(dict.fromkeys(f['group'] for f in FEATURES))
    filters = ''.join(f'<button type="button" data-filter="{g}" aria-pressed="false">{g}</button>' for g in groups)
    return f'''<section class="page-intro wrap"><p class="eyebrow">The feature tour</p><h1>Built for the whole flower shop.</h1><p class="lede">Explore the tools behind the counter, on the bench, out on the road and in the office. Every tour connects to the step-by-step manual.</p></section><section class="section directory"><div class="wrap"><div class="filter-toolbar" data-enhance hidden><div><label for="feature-search">Find a feature</label><input id="feature-search" type="search" placeholder="Try barcode, statement, recipe or payroll"></div><div class="filter-buttons" aria-label="Feature categories"><button type="button" data-filter="all" aria-pressed="true">All features</button>{filters}</div></div><p id="feature-status" class="result-status" aria-live="polite"></p><div class="feature-grid">{cards()}</div><p id="feature-empty" hidden>No features match. Try another term or choose All features.</p><div class="notice"><h2>Built in, with the right setup.</h2><p>Core order, register and account workflows live in the POS. Set up the services you use for email, address suggestions, mileage and printing. Live FSN orders require <a class="link" href="wire-services.html#fsn-access">FSN approval and API access</a>. Strata can also build connections for other wire-out networks, credit card processors and vendors.</p><div class="actions"><a class="link" href="/#integrations">Discuss an integration</a><a class="link" href="/#storefronts">See the storefronts</a></div></div></div></section>{cta()}'''

def feature(f):
    sections = ''.join(f'<article class="capability"><span class="step-num">0{i}</span><div><h2>{esc(t)}</h2><p>{esc(p)}</p></div></article>' for i,(t,p) in enumerate(f['capabilities'],1))
    extra = ''
    access = ''
    guide = button('Read the instructions', 'manual.html#' + f['manual'], True)
    if f['slug']=='hosting':
        extra = '''<section class="section tinted" data-reveal><div class="wrap"><div class="section-heading"><p class="eyebrow">Move with evidence</p><h2>Keep the balance. Keep the history.</h2><p>We quote Floranext migration separately based on how much history you want to keep. Our team helps you verify the records you need on opening day.</p><a class="text-link" href="migration.html">Plan a move from Floranext</a> <a class="text-link" href="pricing.html">Compare pricing</a></div><div class="three-columns"><article><h3>Preserve</h3><p>Customers, recipients, invoices, payment detail, credits, fees, products and original documents. Archive source-only information when it has no target field.</p></article><article><h3>Reconcile</h3><p>Compare every open account in exact cents to source evidence at the agreed cutoff. Report exceptions explicitly and automate comparison wherever possible.</p></article><article><h3>Rehearse</h3><p>Validate an isolated import and cutover plan. Review the remaining exceptions and retain the source mapping, backups and acceptance record.</p></article></div></div></section>'''
    elif f['slug']=='deliveries':
        extra = f'<section class="section tinted" data-reveal><div class="wrap split"><div><p class="eyebrow">After the doorstep</p><h2>A report you can come back to.</h2><p>The sample below is an actual demo report. It shows a linked ticket and collected proof. Missing signature or location information is labeled honestly.</p><a class="text-link" href="manual.html#delivery-reports">How delivery reports work</a> <a class="text-link" href="florist-workflows.html#garden-gate">See how paper tickets fit in</a></div>{shot("delivery-proof")}</div></section>'
    elif f['slug']=='register':
        extra = f'<section class="section tinted" data-reveal><div class="wrap split"><div><p class="eyebrow">Manual entry or catalog</p><h2>Find the item without leaving the sale.</h2><p>Search and scroll the catalog, then return to the receipt. Account payments and Wire Out open within the register workflow.</p><a class="text-link" href="manual.html#barcode-catalog">Catalog and barcode instructions</a></div>{shot("catalog")}</div></section>'
    elif f['slug']=='accounting':
        extra = f'<section class="section tinted" data-reveal><div class="wrap split"><div><p class="eyebrow">From balance to payment</p><h2>See every open account.</h2><p>Sort by amount or name, inspect invoices and start a payment from the account row. The live demo also shows how historical verification exceptions remain visible.</p><a class="text-link" href="manual.html#statements">Statements and customer documents</a></div>{shot("accounts")}</div></section>'
    if f['slug'] == 'deliveries':
        extra = read('delivery') + extra
    if f['slug'] == 'wire-services':
        access = read('fsn-access')
        guide = button('Check FSN access', '#fsn-access', True)
        extra = read('wire')
    if f['slug'] in ('wire-services', 'accounting', 'register'):
        extra += """<section class="section answers"><div class="wrap readable">
        <h2>Have a provider you want to keep?</h2>
        <p>Ask Strata about custom connections to other wire-out services, credit card processors and vendor systems.</p>
        <a class="link" href="/#integrations">Request an integration</a></div></section>"""
    return f'''<div class="cover"><div class="wrap feature-cover"><section class="page-intro"><a class="breadcrumb" href="features.html">All features / {esc(f['name'])}</a><p class="eyebrow">{esc(f['tag'])}</p><h1>{esc(f['title'])}</h1><p class="lede">{esc(f['desc'])}</p><div class="actions">{button('Try the live demo',DEMO)}{guide}</div></section>{shot(f['image'],eager=True)}</div></div><section class="section"><div class="wrap capability-list">{access}{sections}<aside class="notice"><h2>What to know before you start</h2><p>{esc(f['setup'])}</p><a class="text-link" href="manual.html#{f['manual']}">Follow this workflow in the product manual</a></aside></div></section>{extra}{cta()}'''

def demo():
    return f'''<section class="page-intro wrap"><p class="eyebrow">Try a working shop</p><h1>Take a look behind the counter.</h1><p class="lede">The public demo is a real POS with fictional customers, arrangements, invoices, event proposals and timecards. Follow one sample order from the first call to the delivery report.</p><div class="actions">{button('Open live demo',DEMO)}<a class="link" data-tour="0" href="manual.html#first-day">Take the guided tour</a><a class="link" href="florist-pos-checklist.html">Run six demo tests</a></div></section><section class="section"><div class="wrap split"><div><h2>A useful first visit</h2><ol class="demo-steps"><li><strong>Choose a sample role.</strong> Use the owner, staff, driver or timeclock account shown on the demo sign-in page. Menus vary by access.</li><li><strong>Open the register.</strong> Type an arrangement, browse products and inspect the receipt. Try a customer/recipient lookup and the touch keyboard.</li><li><strong>Follow a ticket.</strong> Browse Orders, open a sample ticket, inspect its details and look at the Delivery board.</li><li><strong>Visit the office.</strong> Explore open accounts, reports, event proposals and the weekly timeclock grid.</li></ol><aside class="notice"><h3>It resets every hour.</h3><p>Use fictional information for practice. Your changes may disappear at the next reset. Keep real contacts, payment-card details, credentials and external sends out of the public demo.</p></aside></div>{shot('today',eager=True)}</div></section><section class="section tinted" data-reveal><div class="wrap"><h2>What the screenshots show</h2><p>Captured directly from this demo on November 22, 2026. We added a fictional seasonal order and paper delivery, and filled an unsaved register cart. Existing sample records supply customers, accounts, events, FSN test orders and timecards. Screens are not redesigned mockups.</p><p>These captures show POS build <code>2e2d0de</code>; the live demo may have a newer build. Integrations, missing proof and unverified historical examples are shown as the application reports them; a screenshot is not evidence of a completed external payment or live provider send.</p><a class="text-link" href="features.html">Explore the full feature tour</a></div></section>{cta()}'''

def build():
    DIST.mkdir(exist_ok=True)
    pages={
        'florist-pos-workshop.html':(
            'Florist POS Buying Workshop & Free Worksheet', 'Lead a 15-minute florist software workshop with a printable scorecard. Check delivery deadlines, deposits and account balances using fictional orders.',
            'buyer-workshop', render('workshop') + cta(),
        ),
        'florist-workflows.html':(
            'Florist POS Examples from Two Flower Shops', 'See how paper delivery logs work at the counter and how a product size on the King William Florist storefront carries through to a sample design ticket.',
            'shop-examples', render('shops', log=shot('delivery-log')) + cta(),
        ),
        'florist-pos-checklist.html':(
            'Florist POS Demo Checklist & Free Scorecard', 'Compare three florist POS systems using six practical demo tasks. Test orders, accounts, events, delivery proof and exports online or download the fillable PDF.',
            'checklist', render('checklist', exercises=checklist(), ticket=shot('ticket', eager=True)) + cta(),
        ),
        'pricing.html':(
            'Florist POS Pricing & Hosting Plans', 'Compare monthly prices for managed florist POS, a hosted flower shop website and self-hosted POS support. Estimate your first year and ask for an itemized quote.',
            'pricing', render('pricing', **pricing_data()) + cta(),
        ),
        'floranext-alternative.html':(
            'Floranext Alternative for Independent Florists', 'Compare Flower Shop POS vs. Floranext for online orders, deliveries, wedding deposits, house accounts and migration. Try a sample balance check.',
            'compare', render('compare', today=shot('today', eager=True), accounts=shot('accounts')) + cta(),
        ),
        'index.html':('Florist POS software','Florist POS software for counter sales, online orders, deliveries and house accounts. Try a working demo or ask about migration from Floranext.','home',home()),
        'changelog.html':('Product changelog','Browse dated Flower Shop POS updates for storefronts, payments, tickets, delivery, event proposals and employee timekeeping.','changelog',changelog()),
        'features.html':('Explore the features','Explore florist POS features for online orders, delivery proof, house accounts, events and printing. Check FSN eligibility before connecting wire orders.','features',directory()),
        'manual.html':('Product manual','Search step-by-step Flower Shop POS instructions for counter sales, orders, delivery, accounts, events, printing, timeclock and administration.','manual',manual()),
        'demo.html':('Live demo guide','Try the Flower Shop POS demo with fictional customers, arrangements, accounts, delivery logs and timecards. Follow a guided first visit.','demo',demo()),
        'faq.html':('Questions and answers','Find answers about Floranext migration, FSN API eligibility, hosting, house accounts, card processing and the Flower Shop POS demo.','faq',questions()),
        'migration.html':(
            'Floranext migration',
            'Request a Floranext migration quote based on the history you want to keep. With your permission, a technician can check how much data needs to be exported.',
            'migration', render('migration', accounts=shot('accounts', eager=True)) + cta(),
        ),
    }
    for f in FEATURES:
        slug = f['slug']
        active = slug if slug in ('hosting', 'storefront') else 'features'
        body = render('storefront', today=shot('today')) + cta() if slug == 'storefront' else feature(f)
        pages[slug+'.html'] = (f['name'], f['desc'], active, body)
    for name,(title,desc,active,body) in pages.items():
        (DIST/name).write_text(page(title,desc,active,body,name),encoding='utf-8')
    crawler_files(pages)
    body = """<section class="wrap page-intro">
        <p class="eyebrow">Flower Shop POS</p><h1>That page is not here.</h1>
        <p class="lede">Browse the feature tour or find the task in the user guide.</p>
        <div class="actions"><a class="btn" href="/">Home</a><a class="link" href="manual.html">User guide</a></div>
    </section>"""
    missing = page("Page not found", "", "missing", body, "404.html")
    # The server may deliver this page for a missing URL at any directory depth.
    missing = re.sub(r'((?:href|src)=")(?=assets/|[a-z-]+\.html)', r'\1/', missing)
    (DIST / '404.html').write_text(missing, encoding='utf-8')
    print(f'Built {len(pages)} pages, {len(FEATURES)} feature tours, {sum(len(x[3]) for x in MANUAL)} manual tasks.')

if __name__=='__main__':
    build()
