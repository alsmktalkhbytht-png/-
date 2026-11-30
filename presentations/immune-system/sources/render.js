const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
  await p.goto('file://' + __dirname + '/deck.html', { waitUntil: 'networkidle' });
  await p.pdf({ path: __dirname + '/The Human Immune System (slides).pdf', width: '13.333in', height: '7.5in', printBackground: true, preferCSSPageSize: true });
  await b.close(); console.log('pdf done');
})();
