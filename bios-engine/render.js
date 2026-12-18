// usage: node render.js in.html out.pdf [shotsDir]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [inp, out, shots] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 1.4 });
  await page.goto('file://' + path.resolve(inp));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);
  const bad = await page.evaluate(() => [...document.fonts].filter(f => f.status === 'error').map(f => f.family));
  if (bad.length) console.log('FONT LOAD ERRORS', bad.join(','));
  const over = await page.evaluate(() => {
    const mm = px => (px * 25.4 / 96).toFixed(1), r = [];
    document.querySelectorAll('.page').forEach((p, i) => {
      const b = p.querySelector('.body');
      if (b && b.scrollHeight > b.clientHeight + 1) r.push(`page ${i} overflows by ${mm(b.scrollHeight - b.clientHeight)} mm`);
    });
    return r;
  });
  console.log(over.length ? over.join('\n') : 'no overflow');
  if (shots) {
    const els = await page.$$('.page');
    for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: `${shots}/p${String(i).padStart(2, '0')}.png` });
  }
  await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  await browser.close();
})();
