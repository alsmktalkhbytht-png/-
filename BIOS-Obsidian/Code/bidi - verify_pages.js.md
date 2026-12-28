---
source: BIOS-Obsidian/tools/scripts/bidi/verify_pages.js
handouts: []
saved: 2026-12-28
tags: [bios, code, bidi]
---
# bidi/verify_pages.js

الفحص النهائي: يفتح كل صفحة مبنيّة ويبلّغ عن أي انعكاس باقٍ.

جزء من سلسلة فحص اتجاه النص المختلط — انظر `BIOS-Obsidian/tools/scripts/bidi/README.md`.

```javascript
// End-to-end check: open each built page and look for any Arabic (rtl) element whose
// Latin/number tokens come out in a different order than the source says.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const files = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').filter(Boolean);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  let bad = 0, checked = 0;
  for (const f of files) {
    await p.goto('file://' + f);
    const hits = await p.evaluate(() => {
      const RUN = /[A-Za-z0-9\u00B5\u207A-\u207F][A-Za-z0-9 .,\/+%\u2013\u2014\u207A-\u207F\u00B5-]*[A-Za-z0-9\u207A-\u207F%]/g;
      const out = [];
      const rtl = document.querySelectorAll('[dir="rtl"]');
      for (const el of rtl) {
        const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
        let n;
        while ((n = w.nextNode())) {
          // skip text already inside an LTR isolate
          let anc = n.parentElement, iso = false;
          while (anc && anc !== el) { if (anc.getAttribute && anc.getAttribute('dir') === 'ltr') { iso = true; break; } anc = anc.parentElement; }
          if (iso) continue;
          const data = n.data; let m;
          RUN.lastIndex = 0;
          while ((m = RUN.exec(data))) {
            const run = m[0];
            if (!/[0-9]/.test(run)) continue;
            const toks = []; let cur = null;
            for (let k = m.index; k < m.index + run.length; k++) {
              const c = data[k];
              if (/[A-Za-z0-9\u00B5\u207A-\u207F]/.test(c) || (cur && /[.,]/.test(c))) {
                if (!cur) { const r = document.createRange(); r.setStart(n, k); r.setEnd(n, k + 1); cur = { t: c, x: r.getBoundingClientRect().x }; }
                else cur.t += c;
              } else if (cur) { toks.push(cur); cur = null; }
            }
            if (cur) toks.push(cur);
            const cl = toks.map(t => ({ t: t.t.replace(/[.,]+$/, ''), x: t.x })).filter(t => t.t);
            if (cl.length < 2) continue;
            const L = cl.map(t => t.t).join('|');
            const V = cl.slice().sort((a, c) => a.x - c.x).map(t => t.t).join('|');
            if (L !== V) out.push(run + '   ' + L + ' -> ' + V);
          }
        }
      }
      return [...new Set(out)];
    });
    checked++;
    if (hits.length) { bad += hits.length; console.log('--- ' + path.basename(path.dirname(path.dirname(f))) + '/' + path.basename(f)); for (const h of hits.slice(0, 8)) console.log('    ' + h); }
  }
  console.log('pages checked:', checked, '| reversed runs found:', bad);
  await b.close();
})();
```
