"""Published USD subscriptions. We quote custom storefront work separately."""
from html import escape

MANAGED_POS = 80
MANAGED_STOREFRONT = 175
SELF_HOSTED_SUPPORT = 50
CUSTOM_DESIGN_DESCRIPTION = (
    'The price depends on the features you request beyond the standard storefront.'
)
PRICING_DESCRIPTION = (
    f'Managed florist POS costs ${MANAGED_POS}/month or ${MANAGED_STOREFRONT}/month with a storefront. '
    'Both plans include support. Request a quote for custom storefront features.'
)
PLANS = (
    ('pos', 'Managed POS', MANAGED_POS, 'Support included', 'We host your POS. Take counter and phone orders, organize deliveries and manage house accounts. Keep your existing website if you have one.', 'features.html', 'Explore POS features'),
    ('storefront', 'Managed POS + storefront', MANAGED_STOREFRONT, 'Support included', 'We host your POS and standard storefront. Publish products online, review paid orders and send accepted tickets to the design bench.', 'storefront.html', 'Follow a web order'),
    ('support', 'Self-hosted POS support', SELF_HOSTED_SUPPORT, '10 hours of POS support per month', 'You run your own installation and manage the server, updates and backups.', 'hosting.html', 'Review self-hosting'),
)


def pricing_data():
    plans, options = [], []
    compact = {'pos': 'Managed POS', 'storefront': 'Hosted POS + website', 'support': 'Self-hosted support'}
    for key, name, monthly, support, copy, link, label in PLANS:
        plans.append(f'''<article class="rate" id="{key}">
          <h2>{escape(name)}</h2>
          <p><strong>${monthly}</strong> / month</p>
          <p class="small">${monthly * 12:,} for 12 months</p>
          <p><b>{escape(support)}</b></p>
          <p>{escape(copy)}</p>
          <a class="text-link" href="{link}">{escape(label)}</a>
        </article>''')
        options.append(f'<option value="{key}" data-monthly="{monthly}" data-support="{escape(support)}">{escape(compact[key])}</option>')
    return dict(plans=''.join(plans), options=''.join(options), design_description=CUSTOM_DESIGN_DESCRIPTION)


def service_catalog(url, publisher):
    offers = []
    for key, name, monthly, support, copy, *_ in PLANS:
        offers.append({
            '@type': 'Offer', 'url': f'{url}#{key}',
            'itemOffered': {'@type': 'Service', 'name': name, 'description': f'{support}. {copy}'},
            'priceSpecification': {'@type': 'UnitPriceSpecification', 'priceCurrency': 'USD',
                                   'price': monthly, 'unitText': 'month', 'unitCode': 'MON'},
        })
    offers.append({
        '@type': 'Offer', 'url': url + '#design',
        'itemOffered': {'@type': 'Service', 'name': 'Custom storefront design',
                        'description': 'Separate quote required. ' + CUSTOM_DESIGN_DESCRIPTION},
    })
    return {'@type': 'Service', '@id': url + '#services', 'name': 'Flower Shop POS hosting and support',
            'provider': {'@id': publisher}, 'hasOfferCatalog': {
                '@type': 'OfferCatalog', 'name': 'Hosting, support and design', 'itemListElement': offers}}
