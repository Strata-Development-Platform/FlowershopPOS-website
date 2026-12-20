"""Compare two periods of Google Search Console Queries.csv and Pages.csv locally."""
import argparse
from collections import defaultdict
import csv
from pathlib import Path
import re
from urllib.parse import urlsplit

COMPETITORS = re.compile(r'\b(flora\s*next|hana( florist)? pos|one\s*stem|bloom\s*nation|floristware|quickflora|teleflora|ftd mercury)\b')
BRAND = re.compile(r'flowershop-pos\.com|\b(strata development platform|stratadevplatform|flowershoppos)\b')
GENERIC_NAME = re.compile(r'\bflower\s*shop\s+pos\b')


def bucket(query):
    query = query.lower()
    if COMPETITORS.search(query):
        return 'Competitor'
    if BRAND.search(query):
        return 'Explicit brand'
    if GENERIC_NAME.search(query):
        return 'Category or brand'
    return 'Other searches'


def load(folder):
    result = defaultdict(lambda: [0, 0])
    for name, dimension in [('Queries','Top queries'), ('Pages','Top pages')]:
        with (folder / (name + '.csv')).open(encoding='utf-8-sig', newline='') as stream:
            rows = csv.DictReader(stream)
            if not {dimension, 'Clicks', 'Impressions'} <= set(rows.fieldnames or []):
                raise ValueError(f'Expected English Search Console columns in {name}.csv')
            for row in rows:
                if name == 'Queries':
                    label = bucket(row[dimension])
                else:
                    url = urlsplit(row[dimension])
                    if url.hostname != 'flowershop-pos.com':
                        label = 'Other hostname'
                    else:
                        path = url.path.lstrip('/') or 'index.html'
                        label = '/' if path == 'index.html' else '/' + path if path in PAGES else 'Other page'
                counts = result[name, label]
                for i, field in enumerate(('Clicks','Impressions')):
                    counts[i] += int(row[field].replace(',',''))
    return result


PAGES = {f.name for f in (Path(__file__).resolve().parents[1]/'dist').glob('*.html')}


def compare(before, after):
    print('Separate report dimensions. Each cell shows clicks, impressions and click-through rate.')
    for dimension in ('Queries', 'Pages'):
        print('\n' + dimension)
        print(f'{"Group":35} {"Earlier":>24} {"Later":>24} {"Click change":>13}')
        for key in sorted(set(before) | set(after)):
            if key[0] != dimension:
                continue
            cells = []
            for data in (before, after):
                clicks, views = data.get(key, (0, 0))
                rate = f'{clicks/views:.2%}' if views else '—'
                cells.append(f'{clicks:,} / {views:,} / {rate}')
            delta = after.get(key, (0,))[0] - before.get(key, (0,))[0]
            print(f'{key[1]:35} {cells[0]:>24} {cells[1]:>24} {delta:+13,}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('before', type=Path)
    parser.add_argument('after', type=Path)
    args = parser.parse_args()
    compare(load(args.before), load(args.after))
