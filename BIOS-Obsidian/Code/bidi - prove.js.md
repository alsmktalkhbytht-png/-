---
source: BIOS-Obsidian/tools/scripts/bidi/prove.js
handouts: []
saved: 2026-12-28
tags: [bios, code, bidi]
---
# bidi/prove.js

يعرض كل مقطع في Chromium ويقارن ترتيب الكلمات منطقيًا مقابل البصري.

جزء من سلسلة فحص اتجاه النص المختلط — انظر `BIOS-Obsidian/tools/scripts/bidi/README.md`.

```javascript
// A run is BROKEN when the order of its alphanumeric TOKENS changes on screen.
// Punctuation that merely drifts to the other side (a trailing % in Arabic, which is
// normal Arabic typography) is not a defect, so tokens are compared, not characters.
const { chromium } = require('playwright');
const runs = JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8'));
const mode = process.argv[4] || 'prose';          // prose | cell
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  const wrap = r => mode === 'cell'
    ? `<p dir="rtl" style="font-size:24px">${r}</p>`
    : `<p dir="rtl" style="font-size:24px">القيمة هي ${r} عند البالغ</p>`;
  await p.setContent(runs.map((r, i) => wrap(r).replace('<p', `<p id="p${i}"`)).join(''));
  const bad = [];
  for (let i = 0; i < runs.length; i++) {
    const res = await p.evaluate(({ i, run }) => {
      const el = document.getElementById('p' + i);
      const n = document.createTreeWalker(el, NodeFilter.SHOW_TEXT).nextNode();
      const s = n.data.indexOf(run);
      if (s < 0) return null;
      // every alphanumeric token of the run, with the x of its first glyph
      const toks = []; let cur = null;
      for (let k = s; k < s + run.length; k++) {
        const c = n.data[k];
        if (/[A-Za-z0-9%\u00B5\u207A-\u207F]/.test(c) || (cur && /[.,]/.test(c))) {
          if (!cur) {
            const rg = document.createRange(); rg.setStart(n, k); rg.setEnd(n, k + 1);
            cur = { t: c, x: rg.getBoundingClientRect().x };
          } else cur.t += c;
        } else if (cur) { toks.push(cur); cur = null; }
      }
      if (cur) toks.push(cur);
      const clean = toks.map(t => ({ t: t.t.replace(/[.,]+$/, ''), x: t.x })).filter(t => t.t);
      return { logical: clean.map(t => t.t).join('|'),
               visual: clean.slice().sort((a, c) => a.x - c.x).map(t => t.t).join('|') };
    }, { i, run: runs[i] });
    if (res && res.visual !== res.logical) bad.push([runs[i], res.logical, res.visual]);
  }
  console.log(mode, '| checked', runs.length, '| token order broken:', bad.length);
  for (const [r, l, v] of bad) console.log('  BROKEN %s  %s -> %s', JSON.stringify(r), l, v);
  require('fs').writeFileSync(process.argv[3], JSON.stringify(bad.map(x => x[0]), null, 1));
  await b.close();
})();
```
