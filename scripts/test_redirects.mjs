import assert from 'node:assert/strict';
import { redirectFor } from '../deploy/marketing-redirects.mjs';

const home = 'https://flowershop-pos.com';
let checks = 0;
for (const host of ['flowershop-pos.com','www.flowershop-pos.com','flower-shop-pos.stratadevplatform.com']) {
  for (const scheme of ['http','https']) {
    for (const path of ['/','/index.html','/migration.html','/assets/site.css','/floranext-alternative.html']) {
      const suffix = '?utm_source=guide&x=a%2Bb&x=123';
      const input = scheme + '://' + host + path + suffix;
      const expected = home + (path === '/index.html' ? '/' : path) + suffix;
      for (const method of ['GET', 'HEAD']) {
        const result = redirectFor(new Request(input,{method}));
        if (input === expected) assert.equal(result, null);
        else {
          assert.equal(result.status, 301);
          assert.equal(result.headers.get('location'), expected);
          assert.equal(redirectFor(new Request(expected,{method})), null);
        }
        checks++;
      }
    }
  }
}
for (const host of ['demo-shop.stratadevplatform.com','portal.stratadevplatform.com','gardengate.stratadevplatform.com','kingwilliamflorist.com','example.org']) {
  assert.equal(redirectFor(new Request('http://' + host + '/index.html')), null);
  checks++;
}
assert.equal(redirectFor(new Request('http://www.flowershop-pos.com/',{method:'POST'})), null);
console.log('PASS', checks + 1, 'marketing redirect, query, loop and host isolation checks');
