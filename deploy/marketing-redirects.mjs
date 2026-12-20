// Optional Cloudflare Worker for the marketing hosts only. Deploy on routes with
// an origin. No credentials or application hosts belong in this configuration.
const primary = 'flowershop-pos.com';
const marketing = new Set([primary, 'www.' + primary, 'flower-shop-pos.stratadevplatform.com']);

export function redirectFor(request) {
  const url = new URL(request.url);
  if (!marketing.has(url.hostname) || !['GET', 'HEAD'].includes(request.method)) return null;
  if (url.protocol === 'https:' && url.hostname === primary && url.pathname !== '/index.html') return null;
  url.protocol = 'https:';
  url.host = primary;
  url.port = '';
  if (url.pathname === '/index.html') url.pathname = '/';
  return Response.redirect(url.href, 301);
}

export default {
  fetch(request) {
    return redirectFor(request) || fetch(request);
  }
};
