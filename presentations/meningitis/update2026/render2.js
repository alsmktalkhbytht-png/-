const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [html, pdf, png] of [['page_a.html','p1.pdf','pa.png'], ['page.html','p2.pdf','pb.png']]) {
    const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
    await p.goto('file://' + __dirname + '/' + html, { waitUntil: 'networkidle' });
    await p.pdf({ path: __dirname + '/' + pdf, width: '13.333in', height: '7.5in', printBackground: true, pageRanges: '1' });
    await p.screenshot({ path: __dirname + '/' + png });
    await p.close();
  }
  await b.close(); console.log('done');
})();
