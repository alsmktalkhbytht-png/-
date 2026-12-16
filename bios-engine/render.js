// usage: node render.js measure in.html            -> prints JSON heights (mm) of [data-m]
//        node render.js pdf in.html out.pdf shots/ -> prints overflow report, writes pdf + page PNGs
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [mode, inp, out, shots] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 1.3 });
  await page.goto('file://' + path.resolve(inp));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  if (mode === 'measure') {
    const r = await page.evaluate(() => { const o = {};
      document.querySelectorAll('[data-m]').forEach(e => { o[e.dataset.m] = e.getBoundingClientRect().height * 25.4 / 96; }); return o; });
    console.log(JSON.stringify(r));
  } else {
    const rep = await page.evaluate(() => {
      const bad = []; document.querySelectorAll('.page').forEach((p, i) => { const b = p.querySelector('.body');
        if (b && b.scrollHeight > b.clientHeight + 1) bad.push(`page ${i} overflows by ${((b.scrollHeight - b.clientHeight) * 25.4 / 96).toFixed(1)} mm`); });
      const f = [...document.fonts].filter(x => x.status === 'error').map(x => x.family);
      return { bad, f }; });
    console.log(rep.bad.length ? rep.bad.join('\n') : 'no overflow');
    if (rep.f.length) console.log('FONT LOAD ERRORS: ' + rep.f.join(','));
    if (shots) { const els = await page.$$('.page');
      for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: `${shots}/p${String(i + 1).padStart(2, '0')}.png` }); }
    await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  }
  await browser.close();
})();
