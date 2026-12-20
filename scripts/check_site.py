"""Validate generated pages, local assets and cross-page fragment references."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys
ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT/'dist'
sys.path.insert(0, str(ROOT/'site'))
from features import FEATURES
from changes import CHANGES
from datetime import date
from manual import MANUAL
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path=path; self.ids=set(); self.refs=[]; self.errors=[]; self.h1=0; self.title=0
        self.links=[]; self.stores=[]; self.tasks=set()
        self.in_main = False
        self.main_links = []
        self.main_text = []
    def handle_data(self, data):
        if self.in_main:
            self.main_text.append(data)
    def handle_endtag(self, tag):
        if tag == 'main':
            self.in_main = False
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag == 'main':
            self.in_main = True
        if 'id' in a:
            if a['id'] in self.ids: self.errors.append(f'duplicate id {a["id"]}')
            self.ids.add(a['id'])
        if tag=='h1': self.h1+=1
        if tag=='title': self.title+=1
        if tag=='img' and 'alt' not in a: self.errors.append('image missing alt')
        if tag=='html' and a.get('lang')!='en': self.errors.append('missing language')
        classes = a.get('class', '').split()
        if tag == 'details' and 'task' in classes:
            self.tasks.add(a.get('id'))
        if tag == 'a' and a.get('href'):
            self.links.append(a['href'])
            if self.in_main:
                self.main_links.append(a['href'])
            if 'store' in classes:
                self.stores.append(a['href'])
        if a.get('data-image'):
            self.refs.append('assets/demo/pos-demo-' + a['data-image'] + '.jpg')
        if a.get('data-product'):
            self.refs.append('assets/' + a['data-product'] + '.webp')
        if a.get('data-lazy') and ('width' not in a or 'height' not in a or a.get('loading') != 'lazy'):
            self.errors.append('deferred image must reserve space and use lazy loading')
        for attr in ('href','src','data-full','data-lazy','action'):
            if a.get(attr): self.refs.append(a[attr])
        if a.get('srcset'):
            self.refs.extend(part.strip().split()[0] for part in a['srcset'].split(','))
pages={}
for path in sorted(DIST.glob('*.html')):
    parsed=Page(path); parsed.feed(path.read_text()); pages[path.resolve()]=parsed
errors=[]
for path,p in pages.items():
    errors.extend(f'{path.name}: {e}' for e in p.errors)
    if p.h1!=1 or p.title!=1: errors.append(f'{path.name}: expected one h1 and title')
    for ref in p.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc: continue
        target=((DIST/unquote(u.path).lstrip('/')) if u.path.startswith('/') else path.parent/unquote(u.path)).resolve() if u.path else path
        if target.is_dir(): target = target/'index.html'
        if not target.is_relative_to(DIST.resolve()): errors.append(f'{path.name}: escaping path {ref}'); continue
        if not target.is_file(): errors.append(f'{path.name}: missing local reference {ref}')
        elif u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids: errors.append(f'{path.name}: missing anchor {ref}')
expected={'index.html','florist-pos-workshop.html','florist-workflows.html','florist-pos-checklist.html','pricing.html','floranext-alternative.html','features.html','manual.html','demo.html','faq.html','migration.html','changelog.html','404.html'}|{f['slug']+'.html' for f in FEATURES}
if expected!={p.name for p in pages}: errors.append('generated page set differs from source')
manual_ids=[a['id'] for _,_,_,articles in MANUAL for a in articles]
if len(manual_ids)!=len(set(manual_ids)): errors.append('duplicate manual article ids')
guide = pages[(DIST/'manual.html').resolve()]
if set(manual_ids) != guide.tasks:
    errors.append('guide must publish a task disclosure for every source article')
for chapter, _, _, _ in MANUAL:
    if chapter not in guide.ids:
        errors.append(f'missing manual chapter anchor {chapter}')
storefronts = {'https://kingwilliamflorist.com/', 'https://www.audreysflorist.com/'}
client_hosts = {urlsplit(u).hostname for u in storefronts}
home = pages[(DIST / 'index.html').resolve()]
for route in ('florist-pos-checklist.html', 'florist-workflows.html', 'floranext-alternative.html'):
    if route not in home.main_links:
        errors.append(f'index.html: missing buyer link to {route}')
worksheet = 'assets/Florist-POS-Demo-Scorecard.pdf'
for name in ('florist-pos-checklist.html', 'florist-pos-workshop.html'):
    if worksheet not in pages[(DIST / name).resolve()].main_links:
        errors.append(f'{name}: missing scorecard link')
if not (DIST / worksheet).is_file() or not (DIST / worksheet).read_bytes().startswith(b'%PDF-'):
    errors.append('scorecard must be provided as a PDF')
# Check buyer-facing content separately from shared navigation and search metadata.
for filename in ('index.html', 'faq.html', 'manual.html', 'migration.html', 'features.html', 'wire-services.html'):
    page = pages[(DIST / filename).resolve()]
    copy = ' '.join(page.main_text).lower()
    if filename == 'wire-services.html':
        if not {'fsn-access', 'wire'} <= page.ids or '#fsn-access' not in page.main_links:
            errors.append('wire-services.html: missing FSN eligibility notice or sample')
        if not all(term in copy for term in ('fsn', 'approval', 'api', 'services')):
            errors.append('wire-services.html: explain the provider requirements for live access')
    elif 'wire-services.html#fsn-access' not in page.main_links:
        errors.append(f'{filename}: missing link to FSN eligibility')
    if filename in ('index.html', 'faq.html', 'manual.html', 'migration.html'):
        if 'floranext' not in copy:
            errors.append(f'{filename}: missing Floranext migration information')
        if filename != 'migration.html' and not any(urlsplit(h).path == 'migration.html' for h in page.main_links):
            errors.append(f'{filename}: missing migration service link')
for filename in ('pricing.html', 'migration.html', 'faq.html', 'floranext-alternative.html'):
    page = pages[(DIST / filename).resolve()]
    copy = ' '.join(page.main_text).lower()
    if not all(term in copy for term in ('floranext migration', 'quote', 'history')):
        errors.append(f'{filename}: explain how retained history affects the migration quote')
    if filename in ('pricing.html', 'migration.html', 'faq.html'):
        if not all(term in copy for term in ('with your permission', 'technician', 'sign in', 'export')):
            errors.append(f'{filename}: explain the optional account review')
    if filename in ('pricing.html', 'floranext-alternative.html') and 'migration.html#review' not in page.main_links:
        errors.append(f'{filename}: missing migration quote link')
prices = pages[(DIST / 'pricing.html').resolve()]
rates = ' '.join(' '.join(prices.main_text).split())
for monthly, yearly in [(80, 960), (175, 2100), (50, 600)]:
    if f'${monthly} / month' not in rates or f'${yearly:,} for 12 months' not in rates:
        errors.append(f'pricing.html: check the published rate and yearly total for ${monthly}/month')
if rates.count('Support included') != 2 or '10 hours of POS support per month' not in rates:
    errors.append('pricing.html: check the managed and self-hosted support descriptions')
if 'beyond the standard storefront' not in rates or 'custom storefront design' not in rates.lower():
    errors.append('pricing.html: explain the custom storefront design quote')
if len(home.stores) != len(storefronts) or set(home.stores) != storefronts:
    errors.append('showcase must link only to the two public storefronts')
showcase = pages[(DIST / 'storefront.html').resolve()]
if 'https://kingwilliamflorist.com/' not in showcase.links:
    errors.append('missing live storefront example')
dates = [date.fromisoformat(entry[0]) for entry in CHANGES]
log = pages[(DIST / 'changelog.html').resolve()]
if not dates or dates != sorted(set(dates), reverse=True):
    errors.append('changelog dates must be unique and newest first')
if not dates or dates[-1] != date(2026, 11, 15) or '#update-2026-11-15' not in log.links:
    errors.append('changelog must include a shortcut to the first product build')
for month in {day.strftime('%Y-%m') for day in dates}:
    if f'#month-{month}' not in log.links:
        errors.append(f'missing changelog navigation for {month}')
for day in dates:
    if f'update-{day}' not in log.ids:
        errors.append(f'missing changelog entry for {day}')
for path, p in pages.items():
    for route in ('storefront.html', 'changelog.html', 'pricing.html', 'florist-pos-workshop.html'):
        if not any(href.lstrip('/') == route for href in p.links):
            errors.append(f'{path.name}: missing link to {route}')
    # Only the designated sample shop can link to a POS. Client links stay on public roots.
    for ref in p.links:
        url = urlsplit(ref)
        if not url.netloc and url.path.lstrip('/') == 'index.html':
            errors.append(f'{path.name}: link directly to the canonical homepage instead of {ref}')
        if 'pos' in url.path.lower().split('/') or (url.hostname in client_hosts and ref not in storefronts):
            errors.append(f'{path.name}: unexpected staff or client link {ref}')
    for route in ('register', 'login'):
        target = f'https://portal.stratadevplatform.com/{route}'
        if p.links.count(target) < 2:
            errors.append(f'{path.name}: missing header or footer portal {route} link')
    if 'https://demo-shop.stratadevplatform.com/' not in p.links:
        errors.append(f'{path.name}: missing public demo link')
for image in (DIST/'assets/demo').glob('*.jpg'):
    if not image.read_bytes().startswith(b'\xff\xd8\xff'): errors.append(f'{image.name}: not a JPEG')
for path,p in pages.items():
    if path.name == '404.html': continue
    text=path.read_text()
    for needed in ('The Garden Gate Florist','https://www.thegardengateflowershop.com/','manual.html'):
        if needed not in text: errors.append(f'{path.name}: missing required attribution/navigation {needed}')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print(f'PASS: {len(pages)} pages, {len(manual_ids)} task anchors, all local references, portal, public demo, storefronts and attribution.')
