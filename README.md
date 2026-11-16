# Flower Shop POS website

The product marketing site for Flower Shop POS, maintained by Strata Development Platform. The browser-based walkthrough uses fictional records. The [POS application](https://github.com/Strata-Development-Platform/Flower-Shop-POS) lives in its own repository.

## Preview and host

Serve the `dist/` directory with any static HTTP server:

```sh
python3 -m http.server 8080 --directory dist
```

Open http://localhost:8080. Deploy the contents of `dist/` to the document root of a static host. The site uses relative asset paths, so it also works under a path prefix. There is no build step or server-side dependency.

To update product claims, check the POS application's installation and feature guides. Keep walkthrough records fictional and link any future live demo or installer only once a customer-accessible destination is available.
