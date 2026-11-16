# Flower Shop POS website

The product marketing site for Flower Shop POS, maintained by Strata Development Platform. Its screenshots show the [public sample shop](https://demo-shop.stratadevplatform.com/) and fictional records. The [POS application](https://github.com/Strata-Development-Platform/Flower-Shop-POS) lives in a separate repository.

## Preview and host

Serve the checked-in `dist/` pages with any static HTTP server:

```sh
python3 -m http.server 8080 --directory dist
```

Open http://localhost:8080. Deploy the contents of `dist/` to the document root of a static host. Relative links also work under a path prefix.

## Update the pages

Edit feature copy in `site/features.py` and shared layout, hosting, or demo guidance in `site/build.py`. Run `python3 -B site/build.py` and commit the updated HTML together with its sources. CSS, JavaScript, and screenshots are in `dist/assets/`. The live site has no build or server-side dependency.

Check product claims against the POS feature and installation guides. When replacing screenshots, capture the public sample shop and use fictional records.
