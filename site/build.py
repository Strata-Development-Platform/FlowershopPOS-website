"""Render the static Flower Shop POS marketing pages with Python's standard library."""

from html import escape
from pathlib import Path

from features import FEATURES

DIST = Path(__file__).resolve().parents[1] / "dist"
DEMO = "https://demo-shop.stratadevplatform.com/"
CONTACT = "mailto:hello@stratadevplatform.com?subject=Flower%20Shop%20POS%20inquiry"
LOOKUP = {feature["slug"]: feature for feature in FEATURES}

ICONS = {
    "flower": '<circle cx="12" cy="12" r="2.5"/><path d="M10 9c-6-3 2-10 4-4 .4 1.3-.2 2.6-1 4 5-4 10 3 5 5-1 .4-2.6.3-4 .1 5 3 1 9-2 6-1-.8-1.4-2.4-1.4-3.9-2 5-9 3-7-1 .7-1.4 2.2-2.2 3.7-2.5C2 12 3 7 7 7c1.2.1 2.2.9 3 2z"/>',
    "arrow": '<path d="M4 12h15m-6-6 6 6-6 6"/>',
    "external": '<path d="M6 18 18 6M8 6h10v10"/>',
    "clipboard": '<path d="M9 5H5v16h14V5h-4M8 11h8m-8 4h8"/><rect x="9" y="3" width="6" height="4" rx="1.5"/>',
    "truck": '<path d="M3 5h11v12H3zM14 9h4l3 4v4h-7"/><circle cx="7" cy="18" r="2.2" fill="var(--icon-bg, white)"/><circle cx="18" cy="18" r="2.2" fill="var(--icon-bg, white)"/>',
    "users": '<circle cx="9" cy="8" r="3"/><path d="M3 20v-2a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v2H3zm14-15a3 3 0 0 1 0 6m1 3a4 4 0 0 1 3 4v2"/>',
    "chart": '<path d="M4 20h16M6 16v-4m6 4V8m6 8V4"/>',
    "printer": '<path d="M7 8V3h10v5M7 17H3V9h18v8h-4M7 14h10v7H7zM6 11h2"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "cloud": '<path d="M7 18a4 4 0 1 1 1.1-7.85 5.5 5.5 0 0 1 10.8 1.49A3.25 3.25 0 0 1 18 18Z"/>',
    "server": '<rect x="4" y="4" width="16" height="7" rx="1.5"/><rect x="4" y="13" width="16" height="7" rx="1.5"/><path d="M8 7.5h.01M8 16.5h.01M12 7.5h5m-5 9h5"/>',
    "shield": '<path d="M12 3 4 6v6c0 4 3 7 8 9 5-2 8-5 8-9V6l-8-3Z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
}


def icon(name):
    return f'<svg class="icon" aria-hidden="true"><use href="#icon-{name}"/></svg>'


def icon_sheet():
    symbols = "".join(
        f'<symbol id="icon-{name}" viewBox="0 0 24 24">{paths}</symbol>'
        for name, paths in ICONS.items()
    )
    return f'<svg class="icons" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{symbols}</svg>'


def button(label, href, style="primary", glyph="arrow"):
    return f'<a class="button button-{style}" href="{escape(href, quote=True)}">{escape(label)}{icon(glyph)}</a>'


def brand(href="index.html"):
    return f'<a class="brand" href="{href}"><img src="assets/flower.svg" width="34" height="34" alt="">Flower Shop POS</a>'


def page(title, description, active, content):
    def nav(label, href, key):
        current = ' aria-current="page"' if active == key else ""
        return f'<a href="{href}"{current}>{label}</a>'

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#2736c7">
  <meta name="description" content="{escape(description, quote=True)}">
  <title>{escape(title)} | Flower Shop POS</title>
  <link rel="icon" href="assets/flower.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/site.css">
  <script src="assets/site.js" defer></script>
</head>
<body>
  {icon_sheet()}
  <a class="skip" href="#content">Skip to content</a>
  <header class="site-header">
    <div class="wrap header-inner">
      {brand()}
      <button class="menu-toggle" type="button" aria-controls="site-nav" aria-expanded="false" hidden>{icon("menu")}Menu</button>
      <nav id="site-nav" aria-label="Main navigation">
        {nav("Features", "features.html", "features")}
        {nav("Hosting &amp; data", "hosting.html", "hosting")}
        {nav("Demo guide", "demo.html", "demo")}
        {button("Open live demo", DEMO, glyph="external")}
      </nav>
    </div>
  </header>
  <main id="content">
{content}
  </main>
  <footer class="footer">
    <div class="wrap footer-inner">
      <div>
        {brand()}
        <p>Built by <a href="https://stratadevplatform.com/">Strata Development Platform</a> in conjunction with <strong>The Garden Gate Florist</strong> (<a href="https://www.thegardengateflowershop.com/">www.thegardengateflowershop.com</a>).</p>
      </div>
      <nav aria-label="Footer navigation"><a href="features.html">Features</a><a href="hosting.html">Hosting &amp; data</a><a href="demo.html">Demo guide</a><a href="{CONTACT}">Contact</a></nav>
    </div>
  </footer>
</body>
</html>
"""


def intro(label, title, text, heading_id):
    return f"""<div class="section-intro">
        <p class="eyebrow">{escape(label)}</p>
        <h2 id="{heading_id}">{escape(title)}</h2>
        <p>{escape(text)}</p>
      </div>"""


def screenshot(slug, label, alt, *, priority=False):
    path = f"assets/demo/{slug}.webp"
    loading = 'fetchpriority="high"' if priority else 'loading="lazy"'
    return f"""<figure class="product-shot">
        <div class="shot-bar"><span class="shot-dot"></span> Flower Shop POS <span class="shot-label">Sample shop</span></div>
        <a href="{path}" aria-label="Open full-size screenshot of {escape(label, quote=True)}"><img src="{path}" {loading} alt="{escape(alt, quote=True)}"></a>
        <figcaption>{escape(label)} <span>Fictional demo records</span></figcaption>
      </figure>"""


def card(feature, compact=False):
    slug = feature["slug"]
    image = "" if compact else f'\n          <div class="card-crop"><img src="assets/demo/{slug}.webp" alt="" loading="lazy"></div>'
    return f"""<article class="feature-card theme-{feature["color"]}">
        <a class="card-link" href="{slug}.html">{image}
          <div class="card-copy">
            <span class="feature-icon">{icon(feature["icon"])}</span>
            <h3>{escape(feature["name"])}</h3>
            <p>{escape(feature["card"])}</p>
            <span class="card-arrow" aria-hidden="true">{icon("arrow")}</span>
          </div>
        </a>
      </article>"""


def callout(title, description):
    return f"""<section class="wrap end-section" aria-labelledby="end-heading">
      <div class="end-band">
        <div><h2 id="end-heading">{escape(title)}</h2><p>{escape(description)}</p></div>
        {button("Open live demo", DEMO, "white", "external")}
      </div>
    </section>"""


def home():
    featured = [LOOKUP[slug] for slug in ("orders", "deliveries", "accounting")]
    more = [feature for feature in FEATURES if feature not in featured]
    return f"""    <section class="hero" aria-labelledby="home-title">
      <div class="wrap hero-inner">
        <div class="hero-copy">
          <p class="eyebrow hero-label"><span></span> POS for independent florists</p>
          <h1 id="home-title">See every order.<br>Plan every delivery.</h1>
          <p>Take orders, coordinate deliveries, and manage house accounts from one browser-based POS. Use our managed cloud or run it on your own server.</p>
          <div class="actions">{button("Open live demo", DEMO, "white", "external")}{button("Explore features", "features.html", "outline-light")}</div>
        </div>
        <div class="hero-product">
          {screenshot("today", "Today dashboard in the live demo", "The Today dashboard shows the order queue, pickups, delivery run, and orders that need attention.", priority=True)}
        </div>
      </div>
      <img class="hero-flowers" src="assets/hero-flowers.webp" width="640" height="960" alt="">
    </section>

    <section class="wrap section-pad" id="features" aria-labelledby="home-features">
      <div class="section-head">
        {intro("Daily operations", "Keep the whole shop in sync.", "Follow an arrangement from the order counter to the design bench, delivery route, and books.", "home-features")}
        <a class="text-link" href="features.html">View all features {icon("arrow")}</a>
      </div>
      <div class="feature-grid">{"".join(card(feature) for feature in featured)}</div>
      <div class="compact-grid">{"".join(card(feature, compact=True) for feature in more)}</div>
    </section>

    <section class="ownership" id="ownership" aria-labelledby="ownership-heading">
      <div class="wrap ownership-inner">
        <div>
          <p class="eyebrow">{icon("shield")} Our commitment</p>
          <h2 id="ownership-heading">Your shop.<br>Your data.</h2>
          <p>Your orders, customer records, and shop history belong to you. Administrators choose what to back up and restore.</p>
        </div>
        <div class="ownership-aside">
          <h3>Keep the features you rely on.</h3>
          <p>We won’t remove features your shop depends on to push you into another product.</p>
          <a class="text-link" href="hosting.html#ownership">Explore data ownership {icon("arrow")}</a>
        </div>
      </div>
    </section>

    <section class="wrap section-pad home-hosting" id="setup" aria-labelledby="home-host">
      {intro("Hosting", "Choose how you run the POS.", "Staff use their browser with either option. Both keep your shop in control of its data.", "home-host")}
      <div class="hosting-mini">
        <article><span class="feature-icon">{icon("cloud")}</span><h3>Managed cloud</h3><p>We host the POS and manage the server hardware for your shop.</p></article>
        <article><span class="feature-icon">{icon("server")}</span><h3>Self-hosted</h3><p>Install the POS on a Linux server you control and manage it yourself.</p></article>
      </div>
      <a class="text-link" href="hosting.html">Compare hosting options {icon("arrow")}</a>
    </section>

    <div id="demo">{callout("Try a day in the sample shop.", "Open the live demo to see the same screens shown here, with fictional orders, proposals, and accounts.")}</div>"""


def feature_directory():
    return f"""    <section class="directory-hero">
      <div class="wrap narrow">
        <p class="eyebrow">Product features</p>
        <h1>Built around how florists work.</h1>
        <p>Explore the workspaces your team uses at the counter, in the design room, on the road, and in the back office.</p>
      </div>
    </section>
    <section class="wrap section-pad directory-grid" aria-label="All product features">
      <div class="feature-grid">{"".join(card(feature) for feature in FEATURES)}</div>
    </section>
    {callout("See the workspaces in action.", "The live demo opens a sample shop with its own orders, deliveries, proposals, and reports.")}"""


def feature_page(feature):
    slug = feature["slug"]
    steps = "".join(
        f'<li><h3>{escape(title)}</h3><p>{escape(text)}</p></li>' for title, text in feature["steps"]
    )
    details = "".join(
        f'<article><span class="detail-mark"></span><h3>{escape(title)}</h3><p>{escape(text)}</p></article>'
        for title, text in feature["details"]
    )
    related = "".join(card(LOOKUP[item], compact=True) for item in feature["related"])
    return f"""    <section class="feature-hero theme-{feature["color"]}" aria-labelledby="feature-title">
      <div class="wrap">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><a href="features.html">Features</a><span aria-current="page">{escape(feature["name"])}</span></nav>
        <div class="feature-hero-layout">
          <div>
            <p class="eyebrow">{icon(feature["icon"])} {escape(feature["name"])}</p>
            <h1 id="feature-title">{escape(feature["headline"])}</h1>
            <p class="lead">{escape(feature["intro"])}</p>
            <div class="actions">{button("Open live demo", DEMO, glyph="external")}</div>
          </div>
          {screenshot(slug, feature["screen"], feature["alt"], priority=True)}
        </div>
      </div>
    </section>

    <section class="wrap section-pad workflow" aria-labelledby="workflow-title">
      {intro("At the shop", "How it fits into your day.", feature["example"], "workflow-title")}
      <ol class="workflow-steps">{steps}</ol>
    </section>

    <section class="details-band" aria-labelledby="details-title">
      <div class="wrap section-pad">
        <h2 id="details-title">What you can do</h2>
        <div class="details-grid">{details}</div>
      </div>
    </section>

    <section class="wrap section-pad feature-followup" aria-labelledby="try-title">
      <div class="demo-note">
        <div><h2 id="try-title">Try it in the sample shop.</h2><p>{escape(feature["demo"])}</p></div>
        <a class="text-link" href="demo.html">Demo sign-in guide {icon("arrow")}</a>
      </div>
      <h2 class="related-title">Related features</h2>
      <div class="compact-grid">{"".join(related)}</div>
    </section>"""


def hosting():
    return f"""    <section class="directory-hero">
      <div class="wrap narrow">
        <p class="eyebrow">Hosting &amp; data</p>
        <h1>Choose where your POS runs.</h1>
        <p>Use the browser at your shop with managed cloud hosting or a Linux server you control. With either option, the shop owns its data.</p>
        <div class="actions">{button("Ask about hosting", CONTACT, glyph="external")}</div>
      </div>
    </section>

    <section class="wrap section-pad" aria-labelledby="hosting-choices">
      <h2 id="hosting-choices">Two ways to host</h2>
      <div class="hosting-choices">
        <article><span class="feature-icon">{icon("cloud")}</span><h3>Managed cloud hosting</h3><p>We host the POS and manage the server hardware. Your team uses the POS in a browser without buying or maintaining a shop server.</p></article>
        <article><span class="feature-icon">{icon("server")}</span><h3>Self-hosted</h3><p>Install and manage Flower Shop POS on your own Linux server. Start with a clean installation or set up a separate sample installation for staff practice.</p></article>
      </div>
    </section>

    <section class="details-band" id="ownership" aria-labelledby="data-title">
      <div class="wrap section-pad workflow">
        <div>
          {intro("Data ownership", "Your records belong to your shop.", "Keep your own copies of your work. Administrators can choose the data and customizations to include in a backup ZIP, preview a backup, and select which categories to restore.", "data-title")}
          <div class="commitment"><h3>Keep the features you rely on.</h3><p>We won’t remove features your shop depends on to push you into another product.</p></div>
        </div>
        {screenshot("hosting", "Backup settings in the live demo", "Backup and restore settings with selectable categories for business records, catalog, shop settings, branding, and images.")}
      </div>
    </section>
    <section class="wrap section-pad wide-faq" aria-labelledby="hosting-faq">
      <h2 id="hosting-faq">Hosting questions</h2>
      <details><summary>Can I train staff with sample orders?</summary><p>The public demo offers fictional records. For hands-on training with your own setup, use a separate sample installation.</p></details>
      <details><summary>Can I bring over records from an existing POS?</summary><p>Migration depends on the format and completeness of your records. Ask us to review your orders, customers, and balances before planning a transfer.</p></details>
      <details><summary>What happens to printers when I move?</summary><p>Shop configurations can include printer profiles. Pair each Windows station and verify its printer assignments after moving to a new installation.</p></details>
    </section>"""


def demo_guide():
    return f"""    <section class="feature-hero theme-green" aria-labelledby="demo-heading">
      <div class="wrap feature-hero-layout demo-hero-layout">
        <div>
          <p class="eyebrow">Live product demo</p>
          <h1 id="demo-heading">Step inside the sample shop.</h1>
          <p class="lead">Open the demo, choose a sample login listed on the sign-in page, and use the example records to explore the POS. The sample shop resets every hour.</p>
          <div class="actions">{button("Open live demo", DEMO, glyph="external")}</div>
        </div>
        {screenshot("today", "Today dashboard in the live demo", "Live demo dashboard showing the order queue and work that needs attention.", priority=True)}
      </div>
    </section>

    <section class="wrap section-pad" aria-labelledby="demo-roles">
      {intro("Demo logins", "Choose a role to explore.", "Use the sample logins shown on the demo sign-in page. Use fictional information while exploring.", "demo-roles")}
      <div class="role-grid">
        <article><span class="feature-icon">{icon("shield")}</span><h3>Owner</h3><p>See Today, Accounting, Payroll, and shop settings.</p></article>
        <article><span class="feature-icon">{icon("clipboard")}</span><h3>Staff</h3><p>Browse orders and see the day-to-day sales workspace.</p></article>
        <article><span class="feature-icon">{icon("truck")}</span><h3>Driver</h3><p>Use the Delivery Log to see the driver’s view of assigned stops.</p></article>
        <article><span class="feature-icon">{icon("clock")}</span><h3>Timeclock</h3><p>Open the timeclock view for staff time entry.</p></article>
      </div>
    </section>

    <section class="details-band" aria-labelledby="demo-route">
      <div class="wrap section-pad workflow">
        {intro("First visit", "Start with the owner demo.", "Use this route to see how information flows through the shop.", "demo-route")}
        <ol class="workflow-steps">
          <li><h3><a href="orders.html">Today and Orders</a></h3><p>Open a sample order, then review its fulfillment method and print options.</p></li>
          <li><h3><a href="deliveries.html">Deliveries</a></h3><p>Choose a date with sample stops and review the dispatch columns.</p></li>
          <li><h3><a href="accounting.html">Accounting</a></h3><p>Open House accounts due and inspect the invoices, statements, and payments workflow.</p></li>
        </ol>
      </div>
    </section>"""


def build():
    output = {
        "index": page("Point of sale for independent florists",
                      "Flower Shop POS brings orders, deliveries, house accounts, reporting, and staff tools into one florist POS.", "home", home()),
        "features": page("Product features", "Explore Flower Shop POS features from orders and delivery to house accounts, printing, and payroll.", "features", feature_directory()),
        "hosting": page("Hosting and data ownership", "Compare managed cloud and self-hosted Flower Shop POS. Choose how to host and keep ownership of your flower shop data.", "hosting", hosting()),
        "demo": page("Live demo guide", "Explore the Flower Shop POS public demo with sample orders, deliveries, proposals, and house accounts.", "demo", demo_guide()),
    }
    for feature in FEATURES:
        output[feature["slug"]] = page(feature["name"], feature["intro"], "", feature_page(feature))
    DIST.mkdir(exist_ok=True)
    for slug, html in output.items():
        (DIST / f"{slug}.html").write_text(html, encoding="utf-8")
    print(f"Rendered {len(output)} pages in {DIST}")


if __name__ == "__main__":
    build()
