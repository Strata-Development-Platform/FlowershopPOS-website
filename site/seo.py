"""Search and sharing metadata for the static, canonical marketing site."""
from html import escape
from pathlib import Path
from pricing import service_catalog
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'https://flowershop-pos.com'
TITLES = {
    'florist-pos-workshop.html': 'Florist POS Buying Workshop & Free Worksheet',
    'florist-workflows.html': 'Florist POS Examples from Two Flower Shops',
    'florist-pos-checklist.html': 'Florist POS Demo Checklist & Free Scorecard',
    'pricing.html': 'Florist POS Pricing & Hosting Plans',
    'floranext-alternative.html': 'Floranext Alternative for Independent Florists',
    'index.html': 'Florist POS Software for Orders, Delivery & Accounts',
    'storefront.html': 'Online Florist Storefront & POS Walkthrough',
    'changelog.html': 'Product Changelog & Feature Updates',
    'features.html': 'Flower Shop POS Features',
    'manual.html': 'Flower Shop POS User Manual',
    'demo.html': 'Try the Flower Shop POS Demo',
    'register.html': 'Touchscreen Florist POS Register',
    'orders.html': 'Florist Order Management & Production',
    'deliveries.html': 'Florist Delivery Management & Delivery Proof',
    'customers.html': 'Florist Customers & Product Catalog',
    'accounting.html': 'Florist House Accounts & Payment Reports',
    'events.html': 'Florist Event Proposals & Wedding Estimates',
    'wire-services.html': 'FSN Integration, API Access & Wire Orders',
    'printing.html': 'Flower Shop Tickets, Receipts & Printing',
    'staff.html': 'Florist Timeclock & Payroll Preparation',
    'hosting.html': 'Self-Hosted & Cloud Flower Shop POS',
    'migration.html': 'Floranext Migration for Florists',
    'faq.html': 'Flower Shop POS Questions & Answers',
}

def url_for(filename):
    return ORIGIN + ('/' if filename == 'index.html' else '/' + filename)

def asset_version(name):
    return hashlib.sha256((ROOT / 'dist' / name).read_bytes()).hexdigest()[:12]

def metadata(filename, title, description, image, dimensions, section=None):
    url = url_for(filename)
    title = TITLES.get(filename, title) + ' | Flower Shop POS'
    image_url = ORIGIN + '/assets/demo/pos-demo-' + image + '.jpg'
    graph = [
        {'@type': 'Organization', '@id': ORIGIN + '/#publisher', 'name': 'Strata Development Platform',
         'url': 'https://stratadevplatform.com/'},
        {'@type': 'WebSite', '@id': ORIGIN + '/#website', 'url': ORIGIN + '/',
         'name': 'Flower Shop POS', 'alternateName': 'Flower Shop POS by Strata Development Platform',
         'publisher': {'@id': ORIGIN + '/#publisher'}},
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': title,
         'description': description, 'isPartOf': {'@id': ORIGIN + '/#website'}, 'inLanguage': 'en-US'},
    ]
    if filename == 'pricing.html':
        catalog = service_catalog(url, ORIGIN + '/#publisher')
        graph[-1]['mainEntity'] = {'@id': catalog['@id']}
        graph.append(catalog)
    if filename != 'index.html':
        crumbs = [('Home', ORIGIN + '/')]
        if section:
            crumbs.append(('Features', url_for('features.html')))
        crumbs.append((section or TITLES[filename], url))
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i, 'name': label, 'item': target}
            for i, (label, target) in enumerate(crumbs, 1)]})
    structured = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('<', '\\u003c')
    def meta(name, value, prop=False):
        return f'<meta {"property" if prop else "name"}="{name}" content="{escape(value, quote=True)}">'
    return f'''<title>{escape(title)}</title>
<meta name="description" content="{escape(description, quote=True)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
{meta('og:type', 'website', True)}{meta('og:site_name', 'Flower Shop POS', True)}
{meta('og:title', title, True)}{meta('og:description', description, True)}{meta('og:url', url, True)}
{meta('og:image', image_url, True)}{meta('og:image:alt', 'Actual Flower Shop POS demo screen with fictional records', True)}
{meta('og:image:width', str(dimensions[0]), True)}{meta('og:image:height', str(dimensions[1]), True)}
{meta('twitter:card', 'summary_large_image')}{meta('twitter:title', title)}{meta('twitter:description', description)}{meta('twitter:image', image_url)}
<script type="application/ld+json">{structured}</script>'''

def crawler_files(filenames):
    from xml.etree.ElementTree import Element, SubElement, tostring
    root = Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for name in sorted(filenames):
        SubElement(SubElement(root, 'url'), 'loc').text = url_for(name)
    (ROOT / 'dist/sitemap.xml').write_bytes(tostring(root, encoding='utf-8', xml_declaration=True))
    (ROOT / 'dist/robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {ORIGIN}/sitemap.xml\n')
