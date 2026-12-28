// Draws the share image of every language from its own home page. Needs Playwright and the site served on port 8123.
const { chromium } = require('playwright');
const L = 'en ar tr ru es fr zh ja de pt it nl id ko hi fa'.split(' ');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const l of L) {
    await p.goto('http://localhost:8123/' + (l === 'en' ? '' : l + '/'));
    await p.addStyleTag({ content: '.hero .act,.bar nav,.langs,.float,.read{display:none!important}.hero .w{min-height:562px}.brand{font-size:26px}*{animation:none!important}' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: __dirname + `/../assets/og/${l}.jpg`, type: 'jpeg', quality: 84 });
  }
  await b.close();
})();
