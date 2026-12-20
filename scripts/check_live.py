"""Read-only checks against the public marketing deployment. Run separately from offline CI."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, build_opener
from xml.etree import ElementTree
from html.parser import HTMLParser

DIST = Path(__file__).resolve().parents[1] / 'dist'
ROOT = 'https://flowershop-pos.com'


class FirstResponse(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = []
        self.assets = []
        self.meta = {}

    def handle_starttag(self, name, attrs):
        a = dict(attrs)
        if name == 'link' and a.get('rel') == 'canonical':
            self.canonical.append(a.get('href'))
        if name == 'meta' and a.get('name') in ('description', 'robots'):
            self.meta[a['name']] = a.get('content')
        if name == 'link' and a.get('rel') == 'stylesheet':
            self.assets.append(a.get('href'))
        if name == 'script' and a.get('src', '').startswith('assets/'):
            self.assets.append(a['src'])


def locations(xml):
    return sorted(el.text for el in ElementTree.fromstring(xml).findall('.//{*}loc'))


def check(item):
    url, status, expected = item
    try:
        try:
            reply = build_opener(FirstResponse()).open(url, timeout=15)
        except HTTPError as error:
            reply = error
        with reply:
            if reply.code != status:
                return f'{url} returned {reply.code}, expected {status}'
            if status == 301:
                actual = reply.headers.get('Location')
                if actual != expected:
                    return f'{url} redirects to {actual}, expected {expected}'
            elif status == 200:
                body = reply.read()
                if expected.suffix == '.xml':
                    if locations(body) != locations(expected.read_bytes()):
                        return 'Sitemap differs from the build'
                elif expected.suffix == '.html':
                    web, local = Head(), Head()
                    web.feed(body.decode())
                    local.feed(expected.read_text())
                    if web.canonical != [url] or web.meta != local.meta or web.assets != local.assets:
                        return f'{url} has different metadata or asset versions'
                    if 'noindex' in reply.headers.get('X-Robots-Tag','').lower():
                        return f'{url} has a noindex response header'
                elif body != expected.read_bytes():
                    return f'{url} differs from the build'
    except Exception as exc:
        return f'{url} failed ({exc})'


def main():
    sitemap = DIST/'sitemap.xml'
    tests = [(ROOT + '/sitemap.xml', 200, sitemap), (ROOT + '/robots.txt', 200, DIST/'robots.txt'),
             (ROOT + '/missing-website-check-872.html', 404, None)]
    for url in locations(sitemap.read_bytes()):
        if not url.startswith(ROOT + '/'):
            raise ValueError('Unexpected sitemap host')
        tests.append((url, 200, DIST/(url[len(ROOT)+1:] or 'index.html')))
    for asset in ('assets/site.css', 'assets/site.js', 'assets/Florist-POS-Demo-Scorecard.pdf'):
        if (DIST/asset).exists():
            tests.append((ROOT + '/' + asset, 200, DIST/asset))
    for host in ('flowershop-pos.com', 'www.flowershop-pos.com', 'flower-shop-pos.stratadevplatform.com'):
        for scheme in ('http', 'https'):
            origin = scheme + '://' + host
            for path in ('/', '/index.html?check=seo', '/migration.html?check=seo'):
                target = ROOT + path.replace('/index.html', '/')
                if origin + path != target:
                    tests.append((origin + path, 301, target))
    with ThreadPoolExecutor(max_workers=4) as workers:
        errors = list(filter(None, workers.map(check, tests)))
    for error in errors:
        print(error)
    print(f'{len(tests)-len(errors)}/{len(tests)} live checks passed')
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
