---
source: BIOS-Obsidian/tools/scripts/bidicheck/bidiprove.js
handouts: []
saved: 2026-12-18
tags: [bios, code]
---
# bidiprove.js — إثبات الانعكاس بقياس مواضع المحارف في Chromium

```javascript
// Decide, by measuring glyph positions in Chromium, which runs bidi actually re-orders.
const { chromium } = require('playwright');
const runs = JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8'));
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  const html = runs.map((r, i) =>
    `<p id="p${i}" dir="rtl" style="font-size:24px">القيمة هي ${r} عند البالغ</p>`).join('');
  await p.setContent(html);
  const bad = [];
  for (let i = 0; i < runs.length; i++) {
    const res = await p.evaluate(({ i, run }) => {
      const el = document.getElementById('p' + i);
      const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      const n = w.nextNode();
      const start = n.data.indexOf(run);
      const marks = [];
      for (let k = start; k < start + run.length; k++) {
        if (/\s/.test(n.data[k])) continue;
        const rg = document.createRange();
        rg.setStart(n, k); rg.setEnd(n, k + 1);
        marks.push([n.data[k], rg.getBoundingClientRect().x]);
      }
      const visual = marks.slice().sort((a, c) => a[1] - c[1]).map(x => x[0]).join('');
      const logical = marks.map(x => x[0]).join('');
      return { visual, logical };
    }, { i, run: runs[i] });
    if (res.visual !== res.logical) bad.push([runs[i], res.logical, res.visual]);
  }
  console.log('checked', runs.length, '| actually reordered:', bad.length);
  for (const [r, l, v] of bad) console.log('  REVERSED  %s   logical "%s" -> shown "%s"', JSON.stringify(r), l, v);
  await b.close();
})();
```
