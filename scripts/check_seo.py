"""Fail the static build for broken canonical, crawler or sharing contracts."""
from html.parser import HTMLParser
from pathlib import Path
import json
import sys
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
sys.path.insert(0, str(ROOT / 'site'))
from seo import ORIGIN, url_for

class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.metas = {}; self.canonicals = []; self.titles = []; self.structured = []
        self.in_title = False; self.in_json = False; self.buffer = ''

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'meta':
            key = a.get('name') or a.get('property')
            if key in self.metas: raise ValueError(f'duplicate meta {key}')
            if key: self.metas[key] = a.get('content', '')
        if tag == 'link' and a.get('rel') == 'canonical': self.canonicals.append(a.get('href'))
        if tag == 'title': self.in_title = True; self.buffer = ''
        if tag == 'script' and a.get('type') == 'application/ld+json': self.in_json = True; self.buffer = ''

    def handle_data(self, value):
        if self.in_title or self.in_json: self.buffer += value

    def handle_endtag(self, tag):
        if tag == 'title' and self.in_title: self.titles.append(self.buffer); self.in_title = False
        if tag == 'script' and self.in_json: self.structured.append(json.loads(self.buffer)); self.in_json = False

def check():
    titles = set(); descriptions = set(); expected = set()
    for path in sorted(DIST.glob('*.html')):
        head = Head(); head.feed(path.read_text())
        if path.name == '404.html':
            assert head.metas.get('robots') == 'noindex,follow', '404 must not be indexed'
            continue
        expected.add(url_for(path.name))
        assert head.canonicals == [url_for(path.name)], f'{path.name}: wrong canonical'
        assert len(head.titles) == 1 and head.titles[0] not in titles, f'{path.name}: duplicate/missing title'
        titles.add(head.titles[0])
        desc = head.metas.get('description', '')
        assert 60 <= len(desc) <= 200 and desc not in descriptions, f'{path.name}: missing/duplicate/unbounded description'
        if path.name == 'migration.html':
            assert 'Floranext' in head.titles[0] and 'Floranext' in desc, 'Identify the supported migration service'
        descriptions.add(desc)
        assert head.metas.get('robots') == 'index,follow,max-image-preview:large', f'{path.name}: unexpectedly blocked'
        for key in ('og:title','og:description','og:url','og:image','og:image:alt','twitter:card','twitter:image'):
            assert head.metas.get(key), f'{path.name}: missing {key}'
        assert head.metas['og:url'] == head.canonicals[0], f'{path.name}: conflicting sharing URL'
        assert head.metas['og:title'] == head.titles[0] and head.metas['og:description'] == desc
        assert head.metas['twitter:card'] == 'summary_large_image'
        image = head.metas['og:image']
        assert image.startswith(ORIGIN + '/') and (DIST / urlsplit(image).path.lstrip('/')).is_file(), f'{path.name}: missing sharing image'
        assert head.structured, f'{path.name}: missing structured data'
        graph = head.structured[0]['@graph']
        assert any(node['@type'] == 'WebPage' and node['url'] == head.canonicals[0] for node in graph)
        assert all('aggregateRating' not in node and 'review' not in node for node in graph), 'Do not invent reviews'
        if path.name == 'pricing.html':
            service = next(node for node in graph if node['@type'] == 'Service')
            offers = service['hasOfferCatalog']['itemListElement']
            by_plan = {urlsplit(o['url']).fragment: o for o in offers}
            assert len(offers) == 4 and set(by_plan) == {'pos', 'storefront', 'support', 'design'}
            for name, monthly in [('pos', 80), ('storefront', 175), ('support', 50)]:
                plan = by_plan[name]
                spec = plan['priceSpecification']
                assert spec['priceCurrency'] == 'USD' and spec['price'] == monthly and spec['unitText'] == 'month'
                expected_support = '10 hours' if name == 'support' else 'Support included'
                assert expected_support in plan['itemOffered']['description']
            custom = by_plan['design']
            assert not {'price', 'priceSpecification', 'priceCurrency'} & custom.keys()
            assert 'quote' in custom['itemOffered']['description'] and 'features' in custom['itemOffered']['description']
            assert '$80/month' in desc and '$175/month' in desc and 'include support' in desc
            assert all('id="' + o['url'].split('#')[1] + '"' in path.read_text() for o in offers)
        if path.name != 'index.html':
            crumbs = next(node['itemListElement'] for node in graph if node['@type'] == 'BreadcrumbList')
            assert crumbs[-1]['item'] == head.canonicals[0]
    sitemap = ET.parse(DIST / 'sitemap.xml')
    urls = [node.text for node in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    assert len(urls) == len(set(urls)) and set(urls) == expected, 'Sitemap and canonical pages disagree'
    robots = (DIST / 'robots.txt').read_text()
    assert 'Allow: /' in robots and f'Sitemap: {ORIGIN}/sitemap.xml' in robots and 'Disallow: /' not in robots
    css = (DIST / 'assets/site.css').read_text()
    assert '@import' not in css, 'Avoid a render-blocking external font import'
    print(f'PASS: {len(expected)} unique canonical pages, metadata, sharing images, JSON-LD, sitemap and robots.')

if __name__ == '__main__':
    check()
