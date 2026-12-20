"""Published USD rates. Annual figures cover only the selected services."""
from html import escape

CUSTOM_DESIGN = 650
PLANS = (
    ('pos', 'Managed POS', 75, 'We host the point of sale. Take counter and phone orders, organize deliveries and manage house accounts. Keep your existing website if you have one.', 'features.html', 'Explore POS features'),
    ('storefront', 'Managed POS + storefront', 150, 'We host your POS and storefront website. Publish products online, review paid orders and send accepted tickets to the design bench.', 'storefront.html', 'Follow a web order'),
    ('support', 'Self-hosted POS support', 50, 'This support contract provides 10 hours of POS support each month. You run your own installation and manage the server, updates and backups.', 'hosting.html', 'Review self-hosting'),
)


def pricing_data():
    plans, options = [], []
    compact = {'pos': 'Managed POS', 'storefront': 'Hosted POS + website', 'support': 'Self-hosted support'}
    for key, name, monthly, copy, link, label in PLANS:
        plans.append(f'''<article class="rate" id="{key}">
          <h2>{escape(name)}</h2>
          <p><strong>${monthly}</strong> / month</p>
          <p class="small">${monthly * 12:,} for 12 months</p>
          <p>{escape(copy)}</p>
          <a class="text-link" href="{link}">{escape(label)}</a>
        </article>''')
        options.append(f'<option value="{key}" data-monthly="{monthly}">{escape(compact[key])}</option>')
    return dict(plans=''.join(plans), options=''.join(options),
                design=f'${CUSTOM_DESIGN:,}', design_amount=CUSTOM_DESIGN)


def service_catalog(url, publisher):
    offers = []
    for key, name, monthly, copy, *_ in PLANS:
        offers.append({
            '@type': 'Offer', 'url': f'{url}#{key}',
            'itemOffered': {'@type': 'Service', 'name': name, 'description': copy},
            'priceSpecification': {'@type': 'UnitPriceSpecification', 'priceCurrency': 'USD',
                                   'price': monthly, 'unitText': 'month', 'unitCode': 'MON'},
        })
    offers.append({
        '@type': 'Offer', 'url': url + '#design', 'priceCurrency': 'USD', 'price': CUSTOM_DESIGN,
        'itemOffered': {'@type': 'Service', 'name': 'One-time custom design for the hosted storefront'},
    })
    return {'@type': 'Service', '@id': url + '#services', 'name': 'Flower Shop POS hosting and support',
            'provider': {'@id': publisher}, 'hasOfferCatalog': {
                '@type': 'OfferCatalog', 'name': 'Hosting, support and design', 'itemListElement': offers}}
