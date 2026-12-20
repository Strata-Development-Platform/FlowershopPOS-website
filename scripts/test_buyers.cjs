// Optional local integration suite. Serve dist at POS_SITE or localhost:8691.
const assert = require('node:assert/strict');
const {chromium} = require('playwright');
const base = process.env.POS_SITE || 'http://127.0.0.1:8691/';
const phases = {
  async referrals(p, load) {
    await p.addInitScript(() => Object.defineProperty(navigator,'clipboard',{
      value:{writeText: async text=>{window.copied=text;}}
    }));
    await load('florist-pos-workshop.html?utm_campaign=florist_guide&utm_source=association&person=DO-NOT-SEND');
    assert.deepEqual(await p.evaluate(()=>window.dataLayer),[{event:'florist_referral_association',page:'florist-pos-workshop'}]);
    assert.equal(await p.locator('link[rel="canonical"]').getAttribute('href'),'https://flowershop-pos.com/florist-pos-workshop.html');
    await p.locator('[data-copy-workshop]').click();
    assert.equal(await p.evaluate(()=>window.copied),'https://flowershop-pos.com/florist-pos-workshop.html');
    await load('florist-pos-workshop.html?utm_campaign=florist_guide&utm_source=DO-NOT-SEND');
    assert.deepEqual(await p.evaluate(()=>window.dataLayer),[]);
    await p.locator('main a[href="florist-pos-checklist.html"]').click();
    await p.waitForURL(base+'florist-pos-checklist.html');
  },

  async shops(p,load) {
    await load('florist-workflows.html');
    assert.deepEqual(await p.locator('main a[href^="https:"]:not([href*="demo-shop"])').evaluateAll(links => links.map(a=>a.href)),
      ['https://www.thegardengateflowershop.com/','https://kingwilliamflorist.com/']);
    await p.locator('a[href="#king-william"]').click();
    assert.match(await p.locator('.order-slip').innerText(),/18 roses/);
    assert.match(await p.locator('#king-william').innerText(),/Let Love Bloom/);
    await p.locator('main a[href="manual.html#web-orders"]').click();
    await p.waitForURL(base+'manual.html#web-orders');
    assert(await p.locator('#web-orders[open]').isVisible());
  },

  async worksheet(p,load) {
    await load('florist-pos-checklist.html');
    assert.equal(await p.locator('.ratings select').count(),18);
    const name = '<b>Private shop</b>';
    await p.locator('.system-fields input').first().fill(name);
    assert.equal(await p.locator('[data-vendor="1"]').first().textContent(),name);
    for (const item of await p.locator('[data-system="1"]').all()) await item.selectOption({label:'Shown'});
    await p.locator('[data-system="1"]').first().selectOption({label:'Gap'});
    assert.match(await p.locator('#review-counts p').first().textContent(),/6\/6 marked · 5 shown · 0 to verify · 1 gap ·/);
    assert.match(await p.locator('#review-counts p').last().textContent(),/0\/6 marked/);
    assert.deepEqual(await p.evaluate(()=>window.dataLayer),[{event:'florist_worksheet_column_complete',page:'florist-pos-checklist'}]);
    for (const link of await p.locator('.exercise [data-tour]').all()) {
      await link.click();
      assert(await p.locator('#tour').isVisible());
      await p.locator('#tour [data-close]').click();
    }
    const download = p.waitForEvent('download');
    await p.locator('a[download]').click();
    assert.equal((await download).suggestedFilename(),'Florist-POS-Demo-Scorecard.pdf');
  },

  async pricing(p, load) {
    await load('');
    if (await p.locator('#menu').isVisible()) await p.locator('#menu').click();
    await p.locator('#nav a[href="pricing.html"]').click();
    await p.waitForURL(base+'pricing.html');
    await load('pricing.html');
    const amount = p.locator('#year-one strong');
    const support = p.locator('#plan-support');
    const subject = async () => new URL(await p.locator('.planner [data-quote]').getAttribute('href')).searchParams.get('subject');
    assert.equal(await amount.innerText(),'$960 in year one');
    assert.equal(await support.innerText(),'Support included');
    assert.match(await subject(), /Managed POS/);
    assert.equal(await p.locator('.planner input[type="checkbox"]').count(),0);
    await p.selectOption('#plan','storefront');
    assert.equal(await amount.innerText(),'$2,100 in year one');
    assert.equal(await support.innerText(),'Support included');
    assert.match(await subject(), /POS \+ website/);
    assert.match(await p.locator('#storefront').innerText(), /standard storefront/i);
    const design = p.locator('#design');
    assert.match(await design.innerText(), /quote.*features.*beyond the standard storefront/is);
    assert.doesNotMatch(await design.innerText(), /\$/);
    const request = new URL(await design.locator('[data-quote]').getAttribute('href'));
    assert.equal(request.pathname,'hello@stratadevplatform.com');
    assert.match(request.searchParams.get('subject'), /custom storefront design quote/i);
    assert.match(request.searchParams.get('body'), /features.*beyond the standard storefront/i);
    await p.selectOption('#plan','support');
    assert.equal(await amount.innerText(),'$600 in year one');
    assert.match(await support.innerText(),/10 hours/);
    assert.match(await subject(), /Self-hosted support/);
    await p.selectOption('#plan','pos');
    assert.equal(await amount.innerText(),'$960 in year one');
    assert.equal(await support.innerText(),'Support included');
    assert.match(await p.locator('#estimate').innerText(), /estimate excludes migration and custom storefront design/i);
    assert.match(await p.locator('#migration').innerText(), /separate quote required/i);
    await p.locator('#migration a[href="migration.html#review"]').click();
    await p.waitForURL(base+'migration.html#review');
    const review = p.locator('#review');
    assert.match(await review.innerText(), /with your permission, a technician can sign in/i);
    assert.match(await review.innerText(), /leave passwords, sign-in codes, customer files and payment information out of your email/i);
    const mail = new URL(await review.locator('a[href^="mailto:"]').getAttribute('href'));
    assert.equal(mail.pathname, 'hello@stratadevplatform.com');
    assert.match(mail.searchParams.get('subject'), /migration review and quote/);
    assert.match(mail.searchParams.get('body'), /records and date range to keep/i);
    assert.doesNotMatch(mail.searchParams.get('body'), /password|sign-in code|customer files|payment information/i);
  },

  async technical(p, load) {
    await load('demo.html?query=DO-NOT-SEND');
    await p.locator('main a[data-tour]').first().click();
    await p.locator('#next').click();
    await p.locator('#tour [data-close]').click();
    await p.locator('main a[href*="demo-shop"]').first().evaluate(el => {
      el.addEventListener('click', ev => ev.preventDefault());
      el.click();
    });
    const events = await p.evaluate(() => window.dataLayer);
    assert.deepEqual(events,[{event:'florist_tour_open',page:'demo'}, {event:'florist_demo_click',page:'demo'}]);
    await load('migration.html');
    await p.locator('#review a[href^="mailto"]').evaluate(el => {
      el.addEventListener('click', ev => ev.preventDefault());
      el.click();
    });
    assert.equal(await p.evaluate(() => window.dataLayer[0].event),'florist_migration_click');
  },
  async comparison(p, load) {
    await load('floranext-alternative.html');
    assert.equal(await p.locator('.compare-row').count(),6);
    assert.equal(await p.locator('.compare-row a[href*="floranext.com/"]').count(),6);
    await p.locator('.faq-answer summary').click();
    assert.match(await p.locator('.faq-answer p').innerText(),/\$175/);
    await p.locator('main a[href="migration.html#review"]').click();
    await p.waitForURL(base + 'migration.html#review');
    assert.equal(await p.locator('#review a[href^="mailto"]').count(),1);
  },
};

(async () => {
  const browser = await chromium.launch({executablePath:process.env.POS_TEST_CHROMIUM,args:['--disable-gpu']});
  const selected = process.argv.length > 2 ? process.argv.slice(2) : Object.keys(phases);
  try {
    for (const width of [320,390,768,1024,1440]) {
      const p = await browser.newPage({viewport:{width,height:920},reducedMotion:'reduce'});
      p.setDefaultTimeout(4500);
      const errors=[];
      p.on('pageerror', e => errors.push(e.message));
      p.on('response', r => {if (r.status() >= 400) errors.push(r.url());});
      await p.addInitScript(() => {window.dataLayer=[];});
      await p.route('**/*', route => route.request().url().startsWith(base) ? route.continue() : route.abort());
      async function load(path) {
        await p.goto(base+path);
        await p.evaluate(() => document.fonts.ready);
        assert(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth+1),path+' overflow at '+width);
      }
      for (const phase of selected) await phases[phase](p, load, width);
      assert.deepEqual(errors,[]);
      console.log('PASS',width,selected.join(', '));
      await p.close();
    }
    if (process.argv.length === 2) {
      const page = await browser.newPage({javaScriptEnabled:false,viewport:{width:390,height:840}});
      await page.route('**/*', route => route.request().url().startsWith(base) ? route.continue() : route.abort());
      for (const path of ['floranext-alternative','florist-workflows','pricing','florist-pos-checklist','florist-pos-workshop','index']) {
        await page.goto(base+path+'.html');
        assert(await page.locator('h1').isVisible(),path);
        assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),390);
        for (const image of await page.locator('main img[src]').all()) {
          await image.scrollIntoViewIfNeeded();
          await image.evaluate(img=>img.decode());
        }
        if (path==='pricing') {
          assert.match(await page.locator('#pos').innerText(),/\$80.*\$960.*Support included/s);
          assert.match(await page.locator('#storefront').innerText(),/\$175.*\$2,100.*Support included/s);
          assert(await page.locator('#design a[data-quote]').isVisible());
          assert(await page.locator('a[href*="POS%20quote"]:visible').count()>=1);
        }
        if (path==='florist-pos-checklist') assert.equal(await page.locator('.exercise').count(),6);
        if (path==='floranext-alternative') assert.equal(await page.locator('.compare-row').count(),6);
      }
      await page.close();
      console.log('PASS mobile navigation content and images without JavaScript');
    }
  } finally {await browser.close();}
})().catch(err => {console.error(err);process.exitCode=1;});
