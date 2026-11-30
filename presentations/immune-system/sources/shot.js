const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1100, height: 700 }, deviceScaleFactor: 2 });
  await p.goto('file://' + __dirname + '/figs.html', { waitUntil: 'networkidle' });
  for (let i = 1; i <= 13; i++) {
    const el = await p.$('#f' + i);
    await el.screenshot({ path: __dirname + '/img/fig' + i + '.png' });
  }
  await b.close(); console.log('figures done');
})();
