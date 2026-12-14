---
source: BIOS-Obsidian/tools/scripts/pathweb/template.html
handouts: [pathology-masakin-web]
saved: 2026-12-14
tags: [bios, code, web]
---
# template.html — قالب موقع «صمونة المساكين» (واجهة عربية RTL، أسئلة إنكليزية، ثيم wineoat، تخطيط هاتف كامل)

```html
<title>صمونة المساكين</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=Spectral:wght@500;600&display=swap">

<style>
/* Layout: an Arabic right-to-left console — header, a column of English question
   cards reading left-to-right inside it, and a progress rail beside them. */
:root{
  --band:#3d1b26; --band-ink:#f7f1ee; --band-dim:#c9b4a5;
  --bg:#f4ece7; --surface:#fff; --surface-2:#faf4f1; --sunken:#efe4de;
  --ink:#2e1a20; --ink-2:#6d555d; --ink-3:#9a8188;
  --line:#e3d4ca; --line-2:#d2bdb1;
  --accent:#8c3a4e; --accent-ink:#fff; --accent-soft:#f6e6e8;
  --ok:#1a6a4e; --ok-soft:#e4f1ea; --ok-line:#a8d4bf;
  --no:#a62f2a; --no-soft:#fae6e3; --no-line:#e8b3ad;
  --star:#9a6b16; --star-soft:#f7edd9;
  --ff-ar:"IBM Plex Sans Arabic",system-ui,-apple-system,"Segoe UI",sans-serif;
  --ff-en:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
  --ff-d:"Spectral",Georgia,"Times New Roman",serif;
  --ff-m:"IBM Plex Mono",ui-monospace,SFMono-Regular,Menlo,monospace;
  --qsize:18px; --osize:14.5px;
  --r:10px; --r-l:16px;
  --shadow:0 1px 2px rgba(46,26,32,.05), 0 8px 24px -16px rgba(46,26,32,.3);
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    --band:#120b0e; --band-ink:#f1e5e0; --band-dim:#a98f85;
    --bg:#150e11; --surface:#1e1518; --surface-2:#251a1e; --sunken:#120c0e;
    --ink:#f3e8e4; --ink-2:#bda69e; --ink-3:#8d746d;
    --line:#352429; --line-2:#4a3339;
    --accent:#e3a0ad; --accent-ink:#2a1017; --accent-soft:#33202a;
    --ok:#6fcfa4; --ok-soft:#14302a; --ok-line:#2d6a53;
    --no:#f0897f; --no-soft:#361b1b; --no-line:#7a3a35;
    --star:#e2b55f; --star-soft:#322714;
    --shadow:0 1px 2px rgba(0,0,0,.35), 0 10px 30px -18px rgba(0,0,0,.9);
    color-scheme:dark;
  }
}
:root[data-theme="dark"]{
  --band:#120b0e; --band-ink:#f1e5e0; --band-dim:#a98f85;
  --bg:#150e11; --surface:#1e1518; --surface-2:#251a1e; --sunken:#120c0e;
  --ink:#f3e8e4; --ink-2:#bda69e; --ink-3:#8d746d;
  --line:#352429; --line-2:#4a3339;
  --accent:#e3a0ad; --accent-ink:#2a1017; --accent-soft:#33202a;
  --ok:#6fcfa4; --ok-soft:#14302a; --ok-line:#2d6a53;
  --no:#f0897f; --no-soft:#361b1b; --no-line:#7a3a35;
  --star:#e2b55f; --star-soft:#322714;
  --shadow:0 1px 2px rgba(0,0,0,.35), 0 10px 30px -18px rgba(0,0,0,.9);
  color-scheme:dark;
}
:root[data-size="s"]{--qsize:16px;--osize:13.5px}
:root[data-size="l"]{--qsize:21px;--osize:16.5px}

*{box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font-family:var(--ff-ar);font-size:15px;line-height:1.7;
  -webkit-font-smoothing:antialiased}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:30;
  background:var(--band)}
h1,h2,h3{font-weight:600;text-wrap:balance;margin:0;line-height:1.4}
p{margin:0}
button{font:inherit;color:inherit;cursor:pointer;background:none;border:none}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:4px}
::selection{background:var(--accent-soft);color:var(--ink)}
.gut{padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.inner{max-width:1180px;margin:0 auto}
.en{font-family:var(--ff-en);direction:ltr;text-align:left}
.mono{font-family:var(--ff-m)}
.tnum{font-variant-numeric:tabular-nums}

/* ───────── header ───────── */
.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:20;background:var(--band);color:var(--band-ink)}
.top .inner{display:flex;align-items:center;gap:13px;padding-block:10px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;margin-left:auto;min-width:0}
.brand .bios{font-family:var(--ff-m);font-weight:600;font-size:12px;letter-spacing:.18em;
  border:1px solid var(--band-dim);color:var(--band-dim);padding:2px 7px;border-radius:5px}
.brand .nm{font-size:19px;font-weight:700;white-space:nowrap}
.brand .sub{font-size:12px;color:var(--band-dim);white-space:nowrap}
@media (max-width:620px){.brand .sub{display:none}}
.tabs{display:flex;gap:2px;background:rgba(255,255,255,.08);padding:3px;border-radius:9px}
.tabs button{padding:6px 15px;border-radius:7px;font-size:14px;font-weight:500;color:var(--band-dim);
  white-space:nowrap}
.tabs button[aria-current="true"]{background:var(--band-ink);color:var(--band)}
.ic{width:34px;height:34px;display:grid;place-items:center;border-radius:8px;
  border:1px solid rgba(255,255,255,.16);color:var(--band-dim)}
.ic:hover{color:var(--band-ink);border-color:var(--band-dim)}
.ic.txt{width:auto;padding:0 10px;font-size:12.5px;gap:5px}
.strip{border-top:1px solid rgba(255,255,255,.1)}
.strip .inner{display:flex;gap:18px;align-items:center;padding-block:7px;font-size:12.5px;
  color:var(--band-dim);flex-wrap:wrap}
.strip b{color:var(--band-ink);font-weight:600;font-family:var(--ff-m)}

/* ───────── shell ───────── */
main{padding-block:24px 60px}
.board{display:grid;gap:24px;grid-template-columns:1fr;align-items:start}
@media (min-width:1040px){.board{grid-template-columns:minmax(0,1fr) 288px}}
.col{min-width:0;display:flex;flex-direction:column;gap:18px}

/* ───────── hero ───────── */
.hero{background:var(--band);color:var(--band-ink);border-radius:var(--r-l);overflow:hidden;
  box-shadow:var(--shadow)}
.hero .pad{padding:28px 26px 24px}
@media (max-width:520px){.hero .pad{padding:22px 18px 18px}}
.eyebrow{font-size:12.5px;color:var(--band-dim)}
.hero h1{font-size:clamp(26px,5.4vw,38px);line-height:1.25;margin-top:8px;color:var(--band-ink)}
.hero .lede{margin-top:10px;max-width:60ch;color:var(--band-dim);font-size:15px}
.hero .meta{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.hero .meta span{font-size:12.5px;border:1px solid rgba(255,255,255,.2);border-radius:999px;
  padding:3px 12px;color:var(--band-dim)}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid rgba(255,255,255,.14)}
@media (max-width:620px){.tiles{grid-template-columns:repeat(2,1fr)}}
.tile{padding:14px 18px;border-right:1px solid rgba(255,255,255,.14)}
.tile:first-child{border-right:none}
@media (max-width:620px){.tile:nth-child(3){border-right:none;border-top:1px solid rgba(255,255,255,.14)}
  .tile:nth-child(4){border-top:1px solid rgba(255,255,255,.14)}}
.tile .v{font-family:var(--ff-m);font-size:25px;font-weight:600;line-height:1;color:var(--band-ink)}
.tile .k{font-size:12px;color:var(--band-dim);margin-top:6px}

/* ───────── cards ───────── */
.note{background:var(--surface);border:1px solid var(--line);border-right:4px solid var(--accent);
  border-radius:var(--r);padding:16px 19px;display:flex;flex-direction:column;gap:9px}
.note h2{font-size:17px}
.note .lab{font-size:12px;color:var(--accent);font-weight:600}
.note ul{margin:0;padding-right:19px;padding-left:0;display:flex;flex-direction:column;gap:6px;
  color:var(--ink-2);font-size:14.5px}
.note li strong{color:var(--ink);font-weight:600}

.sect-h{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin-top:2px}
.sect-h h2{font-size:20px}
.sect-h .c{font-size:13px;color:var(--ink-3)}

.lecs{display:grid;gap:10px}
.lec{display:grid;grid-template-columns:auto 1fr auto;gap:14px;align-items:center;
  background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:13px 16px;
  text-align:right;width:100%}
.lec:hover{border-color:var(--line-2);background:var(--surface-2)}
.lec .ln{font-family:var(--ff-m);font-size:12.5px;font-weight:600;background:var(--accent-soft);
  color:var(--accent);border-radius:7px;padding:6px 10px;white-space:nowrap}
.lec .lt{font-size:16px;font-weight:600;display:block}
.lec .ld{font-size:13px;color:var(--ink-2);display:block;font-family:var(--ff-en);direction:ltr;
  text-align:right}
.lec .lp{display:flex;flex-direction:column;align-items:flex-start;gap:5px;min-width:96px}
.lec .lbar{width:96px;height:6px;border-radius:999px;background:var(--sunken);overflow:hidden;display:block}
.lec .lfill{display:block;height:100%;border-radius:999px;background:var(--ok)}
.lec .lnum{font-family:var(--ff-m);font-size:11.5px;color:var(--ink-3)}
@media (max-width:560px){.lec{grid-template-columns:auto 1fr}.lec .lp{grid-column:1/-1;flex-direction:row;
  align-items:center;gap:9px}.lec .lbar{flex:1;width:auto}}

.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:10px 18px;
  border-radius:9px;font-weight:600;font-size:14.5px;border:1px solid var(--line-2);
  background:var(--surface);color:var(--ink)}
.btn:hover:not(:disabled){background:var(--surface-2);border-color:var(--ink-3)}
.btn.pri{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
.btn.pri:hover:not(:disabled){filter:brightness(1.07)}
.btn.sm{padding:7px 14px;font-size:13.5px;font-weight:500}
.btn:disabled{opacity:.45;cursor:not-allowed}
.row{display:flex;flex-wrap:wrap;gap:10px}

/* ───────── toolbar ───────── */
.tool{display:flex;flex-direction:column;gap:11px;background:var(--surface);border:1px solid var(--line);
  border-radius:var(--r-l);padding:14px 16px}
.search{display:flex;align-items:center;gap:9px;background:var(--sunken);border:1px solid var(--line);
  border-radius:9px;padding:0 12px}
.search input{flex:1;min-width:0;background:none;border:none;outline:none;color:inherit;font:inherit;
  padding:9px 0}
.search input::placeholder{color:var(--ink-3)}
.chips{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.chips .cl{font-size:12.5px;color:var(--ink-3);margin-left:4px;font-weight:500}
.chip{font-size:13px;padding:5px 12px;border-radius:999px;border:1px solid var(--line);
  background:var(--surface-2);color:var(--ink-2);white-space:nowrap}
.chip:hover{border-color:var(--line-2);color:var(--ink)}
.chip[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:var(--accent-ink);
  font-weight:500}
.chip .n{font-family:var(--ff-m);opacity:.65;margin-right:5px;font-size:11px}
.switches{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding-top:2px;
  border-top:1px solid var(--line)}
.sw{display:flex;align-items:center;gap:7px;font-size:13px;color:var(--ink-2);border:1px solid var(--line);
  border-radius:999px;padding:5px 12px;background:var(--surface-2)}
.sw[aria-pressed="true"]{color:var(--accent);border-color:var(--accent);background:var(--accent-soft);
  font-weight:500}
.sizer{display:flex;gap:1px;border:1px solid var(--line);border-radius:999px;overflow:hidden;
  background:var(--surface-2)}
.sizer button{padding:5px 11px;font-size:13px;color:var(--ink-2)}
.sizer button[aria-pressed="true"]{background:var(--accent);color:var(--accent-ink)}

/* ───────── question ───────── */
.qlist{display:flex;flex-direction:column;gap:13px}
.gh{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;padding:12px 2px 0;
  border-top:1px solid var(--line)}
.gh:first-child{border-top:none;padding-top:0}
.gh h3{font-size:17px}
.gh .gd{font-size:13px;color:var(--ink-2);font-family:var(--ff-en);direction:ltr}
.gh .gc{font-family:var(--ff-m);font-size:11.5px;color:var(--ink-3);margin-right:auto}

.q{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-l);padding:17px 19px;
  display:flex;flex-direction:column;gap:13px;scroll-margin-top:120px}
@media (max-width:520px){.q{padding:15px 14px}}
.q.solved{border-color:var(--ok-line)}
.q.missed{border-color:var(--no-line)}
.qh{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.qn{font-family:var(--ff-m);font-size:12px;font-weight:600;color:var(--accent);background:var(--accent-soft);
  border-radius:6px;padding:3px 9px}
.tag{font-size:12px;color:var(--ink-3);border:1px solid var(--line);border-radius:999px;padding:1px 10px}
.tag.top{color:var(--accent);border-color:var(--accent);font-weight:600}
.starbtn{margin-right:auto;width:32px;height:32px;display:grid;place-items:center;border-radius:7px;
  color:var(--ink-3)}
.starbtn:hover{color:var(--star);background:var(--surface-2)}
.starbtn[aria-pressed="true"]{color:var(--star)}
.stem{font-family:var(--ff-d);font-size:var(--qsize);line-height:1.5;font-weight:500;
  direction:ltr;text-align:left}

.opts{display:flex;flex-direction:column;gap:7px}
.op{display:grid;grid-template-columns:auto 1fr auto;gap:11px;align-items:start;text-align:left;
  width:100%;direction:ltr;padding:10px 13px;border:1px solid var(--line);border-radius:9px;
  background:var(--surface-2);font-family:var(--ff-en);font-size:var(--osize);line-height:1.5;
  transition:background .12s,border-color .12s}
.op:hover:not(:disabled){border-color:var(--line-2);background:var(--sunken)}
.op .l{font-family:var(--ff-m);font-weight:600;font-size:12.5px;color:var(--ink-2);background:var(--surface);
  border:1px solid var(--line);border-radius:5px;width:22px;height:22px;display:grid;place-items:center;
  margin-top:1px;flex:none}
.op .mk{font-family:var(--ff-ar);font-size:12.5px;font-weight:600;align-self:center;white-space:nowrap;
  direction:rtl}
.op.key{background:var(--ok-soft);border-color:var(--ok-line)}
.op.key .l{background:var(--ok);border-color:var(--ok);color:#fff}
.op.key .mk{color:var(--ok)}
.op.bad{background:var(--no-soft);border-color:var(--no-line)}
.op.bad .l{background:var(--no);border-color:var(--no);color:#fff}
.op.bad .mk{color:var(--no)}
.op.bad .tx{text-decoration:line-through;text-decoration-color:var(--no-line);text-decoration-thickness:1px}
.op.dim{opacity:.55}
.op:disabled{cursor:default}

.reveal{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.verdict{font-size:13.5px;font-weight:600}
.verdict.ok{color:var(--ok)} .verdict.no{color:var(--no)}
.ans{font-size:13.5px;color:var(--ink-2)}
.ans b{color:var(--ink);font-family:var(--ff-en);direction:ltr;display:inline-block}

/* ───────── rail ───────── */
.rail{display:flex;flex-direction:column;gap:13px}
@media (min-width:1040px){.rail{position:sticky;top:calc(env(safe-area-inset-top,0px) + 96px)}}
.rcard{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-l);padding:15px}
.rcard h3{font-size:13px;color:var(--ink-3);font-weight:600;margin-bottom:11px}
.gauge{display:flex;align-items:center;gap:14px}
.ring{width:72px;height:72px;flex:none}
.ring circle{fill:none;stroke-width:8}
.ring .bgc{stroke:var(--sunken)}
.ring .fgc{stroke:var(--accent);stroke-linecap:round}
.gauge .g1{font-family:var(--ff-m);font-size:24px;font-weight:600;line-height:1}
.gauge .g2{font-size:12.5px;color:var(--ink-2);margin-top:5px}
.bars{display:flex;flex-direction:column;gap:9px}
.bar{display:grid;grid-template-columns:62px 1fr auto;gap:9px;align-items:center;font-size:12.5px}
.bar .bn{font-family:var(--ff-m);font-size:11px;color:var(--ink-2);white-space:nowrap}
.bar .bt{display:block;height:7px;border-radius:999px;background:var(--sunken);overflow:hidden}
.bar .bf{display:block;height:100%;border-radius:999px;background:var(--ok);min-width:3px}
.bar .bf.warn{background:var(--star)} .bar .bf.low{background:var(--no)}
.bar .bv{font-family:var(--ff-m);font-size:11px;color:var(--ink-3);white-space:nowrap}
.rlist{display:flex;flex-direction:column;gap:7px}
.rbtn{display:flex;align-items:center;gap:9px;padding:9px 12px;border:1px solid var(--line);
  border-radius:9px;background:var(--surface-2);font-size:13.5px;text-align:right;width:100%}
.rbtn:hover:not(:disabled){border-color:var(--line-2);background:var(--sunken)}
.rbtn .cnt{margin-right:auto;font-family:var(--ff-m);font-size:12px;color:var(--ink-3)}
.rbtn.danger{color:var(--no);border-color:var(--no-line)}
.rbtn:disabled{opacity:.45;cursor:not-allowed}

/* ───────── quiz ───────── */
.quiz{max-width:780px;margin:0 auto;display:flex;flex-direction:column;gap:15px;width:100%}
.setup{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-l);padding:22px;
  display:flex;flex-direction:column;gap:20px}
@media (max-width:520px){.setup{padding:17px 15px}}
.setup h2{font-size:21px}
.fld{display:flex;flex-direction:column;gap:9px}
.fld .lbl{font-size:13.5px;color:var(--ink-3);font-weight:600}
.seg{display:flex;flex-wrap:wrap;gap:6px}
.seg button{padding:8px 15px;border-radius:9px;border:1px solid var(--line);background:var(--surface-2);
  font-size:13.5px;color:var(--ink-2)}
.seg button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);
  color:var(--accent-ink);font-weight:600}
.seg button:disabled{opacity:.4;cursor:not-allowed}
.hintline{font-size:13px;color:var(--ink-3)}

.qbar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;font-size:13px;color:var(--ink-2)}
.qbar .title{font-weight:600;font-size:14.5px;color:var(--ink);margin-left:auto}
.qbar .num{font-family:var(--ff-m)}
.clock{font-family:var(--ff-m);font-size:13px;padding:3px 10px;border-radius:999px;
  border:1px solid var(--line);background:var(--surface-2)}
.clock.warn{color:var(--no);border-color:var(--no-line);background:var(--no-soft)}
.track{height:5px;border-radius:999px;background:var(--sunken);overflow:hidden}
.track .fill{height:100%;background:var(--accent);border-radius:999px;transition:width .25s}
.sc{display:flex;gap:7px}
.sc span{font-family:var(--ff-m);font-size:12.5px;padding:3px 10px;border-radius:999px;
  border:1px solid var(--line)}
.sc .g{color:var(--ok);border-color:var(--ok-line);background:var(--ok-soft)}
.sc .b{color:var(--no);border-color:var(--no-line);background:var(--no-soft)}
.dots{display:flex;flex-wrap:wrap;gap:4px}
.dots button{width:26px;height:26px;border-radius:7px;border:1px solid var(--line);
  background:var(--surface-2);font-family:var(--ff-m);font-size:11px;color:var(--ink-3)}
.dots button.done{background:var(--accent-soft);border-color:var(--accent);color:var(--accent)}
.dots button.good{background:var(--ok-soft);border-color:var(--ok-line);color:var(--ok)}
.dots button.bad{background:var(--no-soft);border-color:var(--no-line);color:var(--no)}
.dots button.now{outline:2px solid var(--accent);outline-offset:1px}

.res{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-l);padding:24px;
  display:flex;flex-direction:column;gap:18px}
@media (max-width:520px){.res{padding:18px 15px}}
.res .big{display:flex;align-items:center;gap:20px;flex-wrap:wrap}
.res .pct{font-family:var(--ff-m);font-size:50px;font-weight:600;line-height:1}
.res h2{font-size:21px}
.res .sum{color:var(--ink-2);font-size:14px;margin-top:4px}
.kbd{font-family:var(--ff-m);font-size:11px;border:1px solid var(--line-2);border-radius:4px;
  padding:1px 5px;color:var(--ink-3);background:var(--surface-2)}
.hint{font-size:13px;color:var(--ink-3);display:flex;flex-wrap:wrap;gap:9px;align-items:center}
.empty{text-align:center;color:var(--ink-3);padding:38px 20px;font-size:14.5px}

.foot{border-top:1px solid var(--line);margin-top:36px;padding-block:20px;color:var(--ink-3);
  font-size:13px;display:flex;gap:14px;flex-wrap:wrap;align-items:center}
.foot b{color:var(--ink-2);font-weight:600;font-family:var(--ff-m)}

/* ───────── phone ───────── */
.quick{display:none}
.fbtn{display:none}
.swipehint{display:none}
.bottombar{display:none}
@media (max-width:900px){
  .top .tabs{display:none}
  .strip .inner{overflow-x:auto;flex-wrap:nowrap;gap:15px;scrollbar-width:none}
  .strip .inner::-webkit-scrollbar{display:none}
  .strip .inner span{white-space:nowrap}
  main{padding-block:16px calc(74px + env(safe-area-inset-bottom,0px))}
  .board{gap:16px}
  .quick{display:flex;gap:8px;overflow-x:auto;padding-bottom:2px;scrollbar-width:none}
  .quick::-webkit-scrollbar{display:none}
  .quick button{flex:none;display:flex;align-items:center;gap:7px;padding:9px 15px;
    border:1px solid var(--line);border-radius:999px;background:var(--surface);font-size:13.5px;
    font-weight:500;white-space:nowrap;min-height:40px}
  .quick button .cnt{font-family:var(--ff-m);font-size:11.5px;color:var(--accent);
    background:var(--accent-soft);border-radius:999px;padding:1px 7px}
  .quick button:disabled{opacity:.45}
  .fbtn{display:flex;align-items:center;gap:8px;align-self:flex-start;font-size:13.5px;font-weight:500;
    color:var(--ink-2);border:1px solid var(--line);border-radius:999px;padding:7px 14px;min-height:38px}
  .fbtn .n{font-family:var(--ff-m);font-size:11px;background:var(--accent);color:var(--accent-ink);
    border-radius:999px;padding:1px 7px}
  .fbtn svg{transition:transform .15s}
  .tool.open .fbtn svg{transform:rotate(180deg)}
  .tool .chips,.tool .switches{display:none}
  .tool.open .chips{display:flex}
  .tool.open .switches{display:flex}
  .op{padding:13px 14px;min-height:50px;align-items:center}
  .op .l{width:26px;height:26px;margin-top:0}
  .starbtn{width:38px;height:38px}
  .qnav{position:sticky;bottom:calc(58px + env(safe-area-inset-bottom,0px));z-index:5;
    background:var(--bg);padding:10px 0;box-shadow:0 -14px 16px -14px rgba(0,0,0,.35)}
  .qnav .btn{flex:1;min-width:0;min-height:46px}
  .rail{order:2}
  .gh .gc{margin-right:0}
  .keyhint{display:none}
  .swipehint{display:flex}
  .bottombar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:25;background:var(--surface);
    border-top:1px solid var(--line);
    padding:6px max(10px,env(safe-area-inset-right,0px)) calc(6px + env(safe-area-inset-bottom,0px))
      max(10px,env(safe-area-inset-left,0px))}
  .bottombar button{flex:1;display:flex;flex-direction:column;align-items:center;gap:3px;padding:6px 4px;
    border-radius:10px;color:var(--ink-3);font-size:11.5px;font-weight:500;min-height:46px}
  .bottombar button[aria-current="true"]{color:var(--accent);background:var(--accent-soft)}
  .bottombar svg{width:19px;height:19px}
}
@media (max-width:420px){.hero h1{font-size:23px}.tile{padding:12px 14px}.tile .v{font-size:22px}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
</style>

<div id="app" dir="rtl">
<header class="top">
  <div class="inner gut">
    <div class="brand">
      <span class="bios">BIOS</span>
      <span class="nm">صمونة المساكين</span>
      <span class="sub">علم الأمراض · المحاضرات 1–5</span>
    </div>
    <nav class="tabs" id="tabs" aria-label="الأقسام">
      <button data-view="home" aria-current="true">الرئيسية</button>
      <button data-view="study">مذاكرة</button>
      <button data-view="quiz">امتحان</button>
    </nav>
    <button class="ic" id="theme" title="تبديل الثيم" aria-label="تبديل الثيم">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
           stroke-linecap="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
    </button>
  </div>
  <div class="strip"><div class="inner gut" id="strip"></div></div>
</header>

<main class="gut">
  <div class="inner">

    <!-- ══════ الرئيسية ══════ -->
    <section id="v-home" class="board">
      <div class="col">
        <div class="hero">
          <div class="pad">
            <div class="eyebrow">المرحلة الرابعة · د. حامد خليل التميمي</div>
            <h1>216 سؤال اختيار على محاضرات علم الأمراض الخمس</h1>
            <p class="lede">بنك أسئلة شامل مبني على المحاضرات نفسها، كل سؤال بأربعة خيارات
              وجواب واحد صحيح. ذاكر على مهلك أو جرّب نفسك بامتحان تضبط إعداداته مثل ما تريد.</p>
            <div class="meta"><span>الأسئلة بالإنكليزي</span><span>الواجهة بالعربي</span>
              <span>تقدّمك ينحفظ تلقائيًا</span></div>
          </div>
          <div class="tiles">
            <div class="tile"><div class="v tnum">216</div><div class="k">سؤال</div></div>
            <div class="tile"><div class="v tnum">5</div><div class="k">محاضرات</div></div>
            <div class="tile"><div class="v tnum">4</div><div class="k">خيارات لكل سؤال</div></div>
            <div class="tile"><div class="v tnum" id="t-done">0</div><div class="k">جاوبتها</div></div>
          </div>
        </div>

        <div class="note">
          <span class="lab">اقرأها قبل ما تبدي</span>
          <h2>شلون تستعمل الموقع</h2>
          <ul>
            <li><strong>مذاكرة:</strong> كل الأسئلة معروضة، تضغط على الخيار يبيّن لك صح لو غلط فورًا،
              وتكدر تخلي الأجوبة كلها ظاهرة من زر «إظهار الأجوبة».</li>
            <li><strong>امتحان:</strong> تختار المحاضرات وعدد الأسئلة والترتيب، وإذا تريد مؤقّت،
              وإذا تريد التصحيح فوري لو بالنهاية مثل الامتحان الحقيقي.</li>
            <li><strong>أهم 20 من كل محاضرة:</strong> 100 سؤال مختارة من الـ216 — التعاريف
              والأرقام والتصانيف اللي تدور عليها المحاضرة. مؤشّرة بعلامة <strong>«مهم»</strong>،
              وإلها زر بالتمارين السريعة وخيار بإعدادات الامتحان.</li>
            <li><strong>إعادة الأخطاء:</strong> كل سؤال تغلط بيه ينحفظ، وبزر واحد تعيد الأسئلة
              الخاطئة بس.</li>
            <li><strong>الأسئلة والخيارات بالإنكليزي</strong> مثل ما تجي بالامتحان، والواجهة والأزرار
              بالعربي.</li>
            <li><strong>تقدّمك محفوظ</strong> بهذا المتصفح: تكدر تطلع وترجع ويبقى محفوظ.</li>
          </ul>
        </div>

        <div class="sect-h"><h2>المحاضرات</h2><span class="c">اضغط على المحاضرة حتى تمتحن بيها</span></div>
        <div class="lecs" id="lecs"></div>

        <div class="row">
          <button class="btn pri" data-start="setup">ابدأ امتحان جديد</button>
          <button class="btn" data-go="study">افتح وضع المذاكرة</button>
          <button class="btn" id="btn-resume" hidden>كمّل من وين وقفت</button>
        </div>
      </div>
      <aside class="rail" id="rail-home"></aside>
    </section>

    <!-- ══════ مذاكرة ══════ -->
    <section id="v-study" class="board" hidden>
      <div class="col">
        <div class="tool" id="tool">
          <label class="search">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                 stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/>
              <path d="m20 20-3.5-3.5"/></svg>
            <input id="q" type="text" placeholder="دوّر بالأسئلة والخيارات…" autocomplete="off">
          </label>
          <button class="fbtn" id="fbtn" aria-expanded="false">
            <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor"
                 stroke-width="2" stroke-linecap="round"><path d="m6 9 6 6 6-6"/></svg>
            خيارات العرض<span class="n" id="fcount" hidden>1</span>
          </button>
          <div class="chips" id="f-lec"><span class="cl">المحاضرة</span></div>
          <div class="chips" id="f-state"><span class="cl">اعرض</span></div>
          <div class="switches" id="f-sw"></div>
        </div>
        <div class="quick" id="quick"></div>
        <div class="qlist" id="list"></div>
      </div>
      <aside class="rail" id="rail-study"></aside>
    </section>

    <!-- ══════ امتحان ══════ -->
    <section id="v-quiz" hidden><div class="quiz" id="quiz"></div></section>

    <footer class="foot">
      <b>BIOS</b><span>Telegram @BIOS0t</span><span>علم الأمراض · المرحلة الرابعة</span>
      <span>د. حامد خليل التميمي</span>
    </footer>
  </div>
</main>

<nav class="bottombar" id="bbar" aria-label="الأقسام">
  <button data-view="home" aria-current="true">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"
      ><path d="M4 10 12 4l8 6v9a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z"/></svg>الرئيسية</button>
  <button data-view="study">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"
      ><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5z"/><path d="M20 5.5A1.5 1.5 0 0 0 18.5 4H13v16h5.5a1.5 1.5 0 0 0 1.5-1.5z"/></svg>مذاكرة</button>
  <button data-view="quiz">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"
      ><circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.3a2.5 2.5 0 1 1 3.2 3.1c-.6.2-.9.7-.9 1.3v.4"/>
      <path d="M12 17.1h.01"/></svg>امتحان</button>
</nav>
</div>

<script id="qdata" type="application/json">__QUESTIONS_JSON__</script>
<script>
(function(){
"use strict";
var DATA = JSON.parse(document.getElementById("qdata").textContent);
var QS = DATA.questions, LECS = DATA.lectures;
var LBY = {}; LECS.forEach(function(l){ LBY[l.id] = l; });
var QBY = {}; QS.forEach(function(q){ QBY[q.id] = q; });
var AR_L = {L1:"المحاضرة 1", L2:"المحاضرة 2", L3:"المحاضرة 3", L4:"المحاضرة 4", L5:"المحاضرة 5"};

/* ── الحفظ ────────────────────────────────────────────── */
var KEY = "bios.masakin.v1";
var S = {answers:{}, starred:{}, theme:null, size:"m", showAll:false, cfg:null};
try { var raw = localStorage.getItem(KEY); if (raw) { var p = JSON.parse(raw);
  S.answers = p.answers || {}; S.starred = p.starred || {}; S.theme = p.theme || null;
  S.size = p.size || "m"; S.showAll = !!p.showAll; S.cfg = p.cfg || null; } } catch(e){}
function save(){ try { localStorage.setItem(KEY, JSON.stringify(S)); } catch(e){} }

function applyTheme(){ var r = document.documentElement;
  if (S.theme) r.setAttribute("data-theme", S.theme); else r.removeAttribute("data-theme");
  r.setAttribute("data-size", S.size); }
applyTheme();
document.getElementById("theme").addEventListener("click", function(){
  var dark = S.theme ? S.theme === "dark" : window.matchMedia("(prefers-color-scheme: dark)").matches;
  S.theme = dark ? "light" : "dark"; applyTheme(); save();
});

/* ── أدوات ────────────────────────────────────────────── */
function el(t, c, x){ var n = document.createElement(t); if (c) n.className = c;
  if (x != null) n.textContent = x; return n; }
function esc(s){ return String(s).replace(/[&<>]/g, function(c){
  return c === "&" ? "&amp;" : c === "<" ? "&lt;" : "&gt;"; }); }
function state(q){ var a = S.answers[q.id];
  return a == null ? "unseen" : (a === q.answer ? "right" : "wrong"); }
function stats(ids){ var r = 0, w = 0;
  (ids || QS.map(function(q){ return q.id; })).forEach(function(id){
    var s = state(QBY[id]); if (s === "right") r++; else if (s === "wrong") w++; });
  return {right:r, wrong:w, done:r + w}; }
function idsOf(f){ return QS.filter(f).map(function(q){ return q.id; }); }
function wrongIds(){ return idsOf(function(q){ return state(q) === "wrong"; }); }
function starIds(){ return idsOf(function(q){ return S.starred[q.id]; }); }
function topIds(){ return idsOf(function(q){ return q.top; }); }
function topOf(lid){ return idsOf(function(q){ return q.top && q.lecture === lid; }); }
function unseenIds(){ return idsOf(function(q){ return state(q) === "unseen"; }); }
function shuffled(a){ a = a.slice();
  for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1));
    var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

function drawStrip(){
  var st = stats(), acc = st.done ? Math.round(st.right / st.done * 100) : 0;
  var s = document.getElementById("strip"); s.innerHTML = "";
  function bit(k, v){ var d = el("span"); d.innerHTML = k + " <b>" + v + "</b>"; s.appendChild(d); }
  bit("جاوبت", st.done + " / " + QS.length);
  bit("الدقّة", st.done ? acc + "%" : "—");
  bit("أخطاء", String(st.wrong));
  bit("منجّمة", String(starIds().length));
  document.getElementById("t-done").textContent = String(st.done);
}

/* ── المحاضرات ───────────────────────────────────────── */
function drawLecs(){
  var box = document.getElementById("lecs"); box.innerHTML = "";
  LECS.forEach(function(l){
    var ids = idsOf(function(q){ return q.lecture === l.id; });
    var st = stats(ids), pct = Math.round(st.done / ids.length * 100);
    var acc = st.done ? Math.round(st.right / st.done * 100) : 0;
    var b = el("button", "lec");
    b.appendChild(el("span", "ln", AR_L[l.id]));
    var mid = el("span");
    mid.appendChild(el("span", "lt", l.name_ar.split("—")[1] ? l.name_ar.split("—")[1].trim() : l.name_ar));
    mid.appendChild(el("span", "ld", l.name_en));
    b.appendChild(mid);
    var pr = el("span", "lp");
    var bar = el("span", "lbar"), fl = el("span", "lfill");
    fl.style.width = pct + "%";
    fl.style.background = !st.done ? "var(--sunken)" : acc >= 75 ? "var(--ok)"
      : acc >= 50 ? "var(--star)" : "var(--no)";
    bar.appendChild(fl); pr.appendChild(bar);
    pr.appendChild(el("span", "lnum", st.done + "/" + ids.length +
      (st.done ? " · " + acc + "%" : "")));
    b.appendChild(pr);
    b.addEventListener("click", function(){ openSetup([l.id]); });
    box.appendChild(b);
  });
}

/* ── الشريط الجانبي ──────────────────────────────────── */
var clearArmed = false;
function railBtn(label, count, fn, disabled, cls){
  var b = el("button", "rbtn" + (cls ? " " + cls : ""));
  b.appendChild(el("span", null, label));
  if (count != null) b.appendChild(el("span", "cnt", String(count)));
  if (disabled) b.disabled = true; else b.addEventListener("click", fn);
  return b;
}
function railHTML(host){
  host.innerHTML = "";
  var st = stats(), acc = st.done ? Math.round(st.right / st.done * 100) : 0;
  var pct = Math.round(st.done / QS.length * 100), C = 2 * Math.PI * 30;

  var c1 = el("div", "rcard"); c1.appendChild(el("h3", null, "تقدّمك"));
  var g = el("div", "gauge");
  g.innerHTML = '<svg class="ring" viewBox="0 0 72 72" aria-hidden="true">' +
    '<circle class="bgc" cx="36" cy="36" r="30"></circle>' +
    (pct > 0 ? '<circle class="fgc" cx="36" cy="36" r="30" transform="rotate(-90 36 36)" ' +
      'stroke-dasharray="' + (C * pct / 100).toFixed(1) + ' ' + C.toFixed(1) + '"></circle>' : '') +
    '</svg><div><div class="g1 tnum">' + (st.done ? acc + "%" : "—") + '</div>' +
    '<div class="g2">' + st.right + " صح · " + st.wrong + " غلط<br>جاوبت " + st.done +
    " من " + QS.length + "</div></div>";
  c1.appendChild(g); host.appendChild(c1);

  var c2 = el("div", "rcard"); c2.appendChild(el("h3", null, "تمارين سريعة"));
  var list = el("div", "rlist"), w = wrongIds(), s2 = starIds(), un = unseenIds();
  list.appendChild(railBtn("أعد الأسئلة الخاطئة", w.length,
    function(){ startQuiz(w, "الأسئلة الخاطئة"); }, !w.length));
  list.appendChild(railBtn("الأسئلة المنجّمة", s2.length,
    function(){ startQuiz(s2, "المنجّمة"); }, !s2.length));
  list.appendChild(railBtn("اللي ما جاوبتها", un.length,
    function(){ startQuiz(un, "ما جاوبتها"); }, !un.length));
  list.appendChild(railBtn("أهم 20 من كل محاضرة", topIds().length,
    function(){ startQuiz(shuffled(topIds()), "أهم 20 من كل محاضرة"); }, false));
  list.appendChild(railBtn("خلط الـ216 كلها", null,
    function(){ startQuiz(shuffled(QS.map(function(q){ return q.id; })), "خلط الكل"); }, false));
  list.appendChild(railBtn("امتحان بإعدادات", null, function(){ openSetup(null); }, false));
  c2.appendChild(list); host.appendChild(c2);

  var c3 = el("div", "rcard"); c3.appendChild(el("h3", null, "الدقّة حسب المحاضرة"));
  var bars = el("div", "bars"), any = false;
  LECS.forEach(function(l){
    var ids = idsOf(function(q){ return q.lecture === l.id; });
    var ts = stats(ids), a = ts.done ? Math.round(ts.right / ts.done * 100) : 0;
    if (ts.done) any = true;
    var b = el("div", "bar");
    b.appendChild(el("span", "bn", AR_L[l.id]));
    var tr = el("span", "bt"), fl = el("span", "bf" + (a < 50 ? " low" : a < 75 ? " warn" : ""));
    fl.style.width = (ts.done ? a : 0) + "%"; if (!ts.done || !a) fl.style.minWidth = "0";
    tr.appendChild(fl); b.appendChild(tr);
    b.appendChild(el("span", "bv", ts.done ? a + "% · " + ts.done + "/" + ids.length : "—"));
    bars.appendChild(b);
  });
  c3.appendChild(bars);
  if (!any) c3.appendChild(el("div", "hint", "جاوب شوية أسئلة وراح تبيّن لك نقاط ضعفك هنا."));
  host.appendChild(c3);

  var c4 = el("div", "rcard"); c4.appendChild(el("h3", null, "إدارة"));
  var l2 = el("div", "rlist");
  l2.appendChild(railBtn(clearArmed ? "متأكد؟ اضغط مرة ثانية" : "امسح كل التقدّم", null, function(){
    if (clearArmed) { S.answers = {}; S.starred = {}; clearArmed = false; save(); redraw(); }
    else { clearArmed = true; redraw();
      setTimeout(function(){ if (clearArmed) { clearArmed = false; redraw(); } }, 4000); }
  }, false, clearArmed ? "danger" : null));
  c4.appendChild(l2); host.appendChild(c4);
}

/* ── شريط التمارين (موبايل) ──────────────────────────── */
function drawQuick(){
  var host = document.getElementById("quick"); host.innerHTML = "";
  [["أهم 100", topIds(), "أهم 20 من كل محاضرة"],
   ["أعد الخاطئة", wrongIds(), "الأسئلة الخاطئة"],
   ["المنجّمة", starIds(), "المنجّمة"],
   ["ما جاوبتها", unseenIds(), "ما جاوبتها"]].forEach(function(x){
    var b = el("button");
    b.appendChild(el("span", null, x[0]));
    b.appendChild(el("span", "cnt", String(x[1].length)));
    if (!x[1].length) b.disabled = true;
    else b.addEventListener("click", function(){ startQuiz(x[1], x[2]); });
    host.appendChild(b);
  });
  var b2 = el("button"); b2.appendChild(el("span", null, "امتحان بإعدادات"));
  b2.addEventListener("click", function(){ openSetup(null); }); host.appendChild(b2);
}

/* ── الفلاتر ─────────────────────────────────────────── */
var F = {lec:"all", state:"all", text:""};
var fbtn = document.getElementById("fbtn"), tool = document.getElementById("tool");
fbtn.addEventListener("click", function(){
  var open = tool.classList.toggle("open");
  fbtn.setAttribute("aria-expanded", open ? "true" : "false");
});
function drawFcount(){
  var n = (F.lec !== "all" ? 1 : 0) + (F.state !== "all" ? 1 : 0);
  var c = document.getElementById("fcount"); c.textContent = String(n); c.hidden = n === 0;
}
function buildChips(){
  var fl = document.getElementById("f-lec"), fs = document.getElementById("f-state");
  var sw = document.getElementById("f-sw");
  [fl, fs].forEach(function(n){ while (n.children.length > 1) n.removeChild(n.lastChild); });
  sw.innerHTML = "";
  function add(host, key, val, label, count){
    var b = el("button", "chip");
    b.innerHTML = esc(label) + (count != null ? '<span class="n">' + count + "</span>" : "");
    b.setAttribute("aria-pressed", F[key] === val ? "true" : "false");
    b.addEventListener("click", function(){ F[key] = val; buildChips(); drawList(); drawFcount(); });
    host.appendChild(b);
  }
  add(fl, "lec", "all", "الكل", QS.length);
  LECS.forEach(function(l){ add(fl, "lec", l.id, AR_L[l.id], l.count); });
  add(fs, "state", "all", "كل الأسئلة", null);
  add(fs, "state", "wrong", "غلطت بيها", wrongIds().length);
  add(fs, "state", "right", "صحّيتها", idsOf(function(q){ return state(q) === "right"; }).length);
  add(fs, "state", "unseen", "ما جاوبتها", unseenIds().length);
  add(fs, "state", "star", "منجّمة", starIds().length);
  add(fs, "state", "top", "المهمة فقط", topIds().length);

  var a = el("button", "sw", "إظهار الأجوبة");
  a.setAttribute("aria-pressed", S.showAll ? "true" : "false");
  a.addEventListener("click", function(){ S.showAll = !S.showAll; save(); buildChips(); drawList(); });
  sw.appendChild(a);
  var lab = el("span", "cl", "حجم الخط"); sw.appendChild(lab);
  var sz = el("div", "sizer");
  [["s", "صغير"], ["m", "عادي"], ["l", "كبير"]].forEach(function(x){
    var b = el("button", null, x[1]);
    b.setAttribute("aria-pressed", S.size === x[0] ? "true" : "false");
    b.addEventListener("click", function(){ S.size = x[0]; applyTheme(); save(); buildChips(); });
    sz.appendChild(b);
  });
  sw.appendChild(sz);
  drawFcount();
}
function match(q){
  if (F.lec !== "all" && F.lec !== q.lecture) return false;
  if (F.state === "wrong" && state(q) !== "wrong") return false;
  if (F.state === "right" && state(q) !== "right") return false;
  if (F.state === "unseen" && state(q) !== "unseen") return false;
  if (F.state === "star" && !S.starred[q.id]) return false;
  if (F.state === "top" && !q.top) return false;
  if (F.text) {
    var hay = (q.stem + " " + q.options.map(function(o){ return o[1]; }).join(" ")).toLowerCase();
    if (hay.indexOf(F.text) === -1) return false;
  }
  return true;
}

/* ── بطاقة السؤال ────────────────────────────────────── */
function keyText(q){
  for (var i = 0; i < q.options.length; i++) if (q.options[i][0] === q.answer) return q.options[i][1];
  return "";
}
function card(q, opts){
  opts = opts || {};
  var picked = opts.picked !== undefined ? opts.picked : S.answers[q.id];
  var order = opts.order || q.options;
  var shown = opts.forceShow || (picked != null && opts.hideKey !== true);
  var n = el("div", "q" + (shown && picked != null ? (picked === q.answer ? " solved" : " missed") : ""));
  n.id = "card-" + q.id;

  var h = el("div", "qh");
  h.appendChild(el("span", "qn", opts.label || ("Q" + q.n)));
  h.appendChild(el("span", "tag", AR_L[q.lecture]));
  if (q.top) h.appendChild(el("span", "tag top", "مهم"));
  var sb = el("button", "starbtn");
  sb.setAttribute("aria-pressed", S.starred[q.id] ? "true" : "false");
  sb.setAttribute("aria-label", "نجّم السؤال");
  sb.innerHTML = '<svg width="17" height="17" viewBox="0 0 24 24" fill="' +
    (S.starred[q.id] ? "currentColor" : "none") + '" stroke="currentColor" stroke-width="1.8" ' +
    'stroke-linejoin="round"><path d="m12 3.6 2.6 5.3 5.9.9-4.3 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8L3.5 9.8l5.9-.9z"/></svg>';
  sb.addEventListener("click", function(ev){ ev.stopPropagation();
    if (S.starred[q.id]) delete S.starred[q.id]; else S.starred[q.id] = 1;
    save(); redraw(); });
  h.appendChild(sb);
  n.appendChild(h);
  n.appendChild(el("div", "stem", q.stem));

  var ob = el("div", "opts");
  order.forEach(function(o){
    var b = el("button", "op"), isKey = o[0] === q.answer, isPick = picked === o[0];
    if (picked != null) {
      b.disabled = true;
      if (shown) b.className = isKey ? "op key" : (isPick ? "op bad" : "op dim");
      else b.className = isPick ? "op key" : "op dim";
    }
    b.appendChild(el("span", "l", o[0]));
    b.appendChild(el("span", "tx", o[1]));
    var mk = el("span", "mk");
    if (shown && isKey) mk.textContent = isPick ? "✓ جوابك" : "✓ الجواب";
    else if (shown && isPick) mk.textContent = "✕ اخترتها";
    else if (!shown && isPick) mk.textContent = "اخترتها";
    b.appendChild(mk);
    if (picked == null) b.addEventListener("click", function(){
      opts.onPick ? opts.onPick(o[0]) : pick(q, o[0]); });
    ob.appendChild(b);
  });
  n.appendChild(ob);

  if (picked == null && !opts.forceShow) {
    var r = el("div", "reveal");
    var rb = el("button", "btn sm", "بيّن الجواب");
    rb.addEventListener("click", function(){
      n.replaceWith(card(q, {forceShow:true, picked:null, label:opts.label, order:order})); });
    r.appendChild(rb);
    r.appendChild(el("span", "hint", "أربعة خيارات · جواب واحد صحيح"));
    n.appendChild(r);
  } else if (shown) {
    var rv = el("div", "reveal");
    if (picked != null)
      rv.appendChild(el("span", "verdict " + (picked === q.answer ? "ok" : "no"),
        picked === q.answer ? "صحيحة" : "مو هذي"));
    var a = el("span", "ans");
    a.innerHTML = "الجواب: <b>" + esc(q.answer) + " — " + esc(keyText(q)) + "</b>";
    rv.appendChild(a);
    if (opts.allowRetry !== false) {
      var ag = el("button", "btn sm", picked == null ? "خفّي الجواب" : "جرّبها مرة ثانية");
      ag.addEventListener("click", function(){
        if (picked != null) { delete S.answers[q.id]; save(); }
        n.replaceWith(card(q, {picked:null, label:opts.label, order:order}));
        drawStrip(); railHTML(document.getElementById("rail-study")); drawQuick();
      });
      rv.appendChild(ag);
    }
    n.appendChild(rv);
  }
  return n;
}
function pick(q, letter){
  S.answers[q.id] = letter; save();
  var old = document.getElementById("card-" + q.id);
  if (old) old.replaceWith(card(q));
  drawStrip(); railHTML(document.getElementById("rail-study")); buildChips(); drawQuick();
}

/* ── قائمة المذاكرة ──────────────────────────────────── */
function drawList(){
  var box = document.getElementById("list"); box.innerHTML = "";
  var seen = {}, count = 0, per = {};
  QS.forEach(function(q){ if (match(q)) per[q.lecture] = (per[q.lecture] || 0) + 1; });
  QS.forEach(function(q){
    if (!match(q)) return;
    count++;
    if (!seen[q.lecture]) {
      seen[q.lecture] = 1;
      var l = LBY[q.lecture], g = el("div", "gh");
      g.appendChild(el("h3", null, AR_L[l.id] + " — " +
        (l.name_ar.split("—")[1] ? l.name_ar.split("—")[1].trim() : l.name_ar)));
      g.appendChild(el("span", "gd", l.name_en));
      g.appendChild(el("span", "gc", per[l.id] + " سؤال" +
        (per[l.id] !== l.count ? " من " + l.count : "")));
      box.appendChild(g);
    }
    box.appendChild(card(q, S.showAll && S.answers[q.id] == null ? {forceShow:true} : {}));
  });
  if (!count) box.appendChild(el("div", "empty",
    "ماكو سؤال يطابق هذي الفلاتر. امسح البحث أو اختر محاضرة ثانية."));
}

/* ── الامتحان ────────────────────────────────────────── */
var Z = null, TICK = null;
var CFG = S.cfg || {lecs:["L1","L2","L3","L4","L5"], count:25, order:"shuffle",
                    shuffleOpts:false, feedback:"instant", minutes:0, pool:"all"};

function openSetup(lecs){
  if (lecs) CFG.lecs = lecs.slice();
  go("quiz"); drawSetup();
}
function poolIds(){
  var ids = idsOf(function(q){
    if (CFG.lecs.indexOf(q.lecture) === -1) return false;
    if (CFG.pool === "unseen" && state(q) !== "unseen") return false;
    if (CFG.pool === "wrong" && state(q) !== "wrong") return false;
    if (CFG.pool === "star" && !S.starred[q.id]) return false;
    if (CFG.pool === "top" && !q.top) return false;
    return true;
  });
  return ids;
}
function drawSetup(){
  var host = document.getElementById("quiz"); host.innerHTML = "";
  var box = el("div", "setup");
  box.appendChild(el("h2", null, "اضبط امتحانك"));

  function field(label, items, key, note){
    var f = el("div", "fld");
    f.appendChild(el("span", "lbl", label));
    var seg = el("div", "seg");
    items.forEach(function(x){
      var b = el("button", null, x[1]);
      var on = typeof key === "function" ? key(x[0]) : CFG[key] === x[0];
      b.setAttribute("aria-pressed", on ? "true" : "false");
      if (x[2]) b.disabled = true;
      else b.addEventListener("click", function(){
        if (typeof key === "function") key(x[0], true); else CFG[key] = x[0];
        S.cfg = CFG; save(); drawSetup(); });
      seg.appendChild(b);
    });
    f.appendChild(seg);
    if (note) f.appendChild(el("span", "hintline", note));
    box.appendChild(f);
  }

  field("المحاضرات", LECS.map(function(l){ return [l.id, AR_L[l.id] + " · " + l.count]; }),
    function(id, set){
      if (!set) return CFG.lecs.indexOf(id) !== -1;
      var i = CFG.lecs.indexOf(id);
      if (i === -1) CFG.lecs.push(id); else if (CFG.lecs.length > 1) CFG.lecs.splice(i, 1);
    }, "تكدر تختار أكثر من محاضرة.");

  field("من أي أسئلة؟", [["all", "كل الأسئلة"], ["top", "أهم 20 بكل محاضرة"],
    ["unseen", "اللي ما جاوبتها"], ["wrong", "اللي غلطت بيها"],
    ["star", "المنجّمة"]], "pool");

  var avail = poolIds().length;
  field("عدد الأسئلة", [[10, "10"], [25, "25"], [50, "50"], [100, "100"], [0, "الكل"]].map(
    function(x){ return [x[0], x[1], x[0] !== 0 && x[0] > avail]; }), "count",
    "المتوفّر الآن: " + avail + " سؤال.");

  field("الترتيب", [["shuffle", "مخلوطة"], ["doc", "حسب ترتيب الملزمة"]], "order");
  field("خيارات كل سؤال", [[false, "مثل الملزمة"], [true, "مخلوطة"]].map(function(x){ return x; }),
    function(v, set){ if (!set) return CFG.shuffleOpts === v; CFG.shuffleOpts = v; });
  field("التصحيح", [["instant", "فوري بعد كل سؤال"], ["end", "بالنهاية مثل الامتحان"]], "feedback");
  field("المؤقّت", [[0, "بلا مؤقّت"], [10, "10 دقائق"], [20, "20 دقيقة"], [30, "30 دقيقة"],
    [60, "ساعة"]], "minutes");

  var row = el("div", "row");
  var go1 = el("button", "btn pri", "ابدأ الامتحان");
  go1.disabled = avail === 0;
  go1.addEventListener("click", function(){
    var ids = poolIds();
    if (CFG.order === "shuffle") ids = shuffled(ids);
    if (CFG.count && CFG.count < ids.length) ids = ids.slice(0, CFG.count);
    var names = CFG.lecs.length === LECS.length ? "كل المحاضرات"
      : CFG.lecs.map(function(x){ return AR_L[x]; }).join(" + ");
    startQuiz(ids, names, {opts:CFG.shuffleOpts, feedback:CFG.feedback, minutes:CFG.minutes});
  });
  row.appendChild(go1);
  if (avail === 0) row.appendChild(el("span", "hintline", "ماكو أسئلة بهذا الاختيار — غيّر الفلتر."));
  var back = el("button", "btn", "رجوع");
  back.addEventListener("click", function(){ go("home"); });
  row.appendChild(back);
  box.appendChild(row);
  host.appendChild(box);
}

function startQuiz(ids, label, o){
  if (!ids || !ids.length) return;
  o = o || {};
  Z = {ids:ids.slice(), i:0, picked:{}, label:label || "امتحان", t0:Date.now(), done:false,
       feedback:o.feedback || "instant", minutes:o.minutes || 0, orders:{}};
  if (o.opts) Z.ids.forEach(function(id){ Z.orders[id] = shuffled(QBY[id].options); });
  if (Z.minutes) Z.deadline = Date.now() + Z.minutes * 60000;
  go("quiz"); drawQuiz(); startTick();
}
function startTick(){
  stopTick();
  if (!Z || !Z.deadline) return;
  TICK = setInterval(function(){
    var c = document.getElementById("clock");
    if (!Z || Z.done) { stopTick(); return; }
    var left = Math.max(0, Z.deadline - Date.now());
    if (c) {
      var m = Math.floor(left / 60000), s = Math.floor(left % 60000 / 1000);
      c.textContent = "⏱ " + m + ":" + (s < 10 ? "0" : "") + s;
      c.className = "clock" + (left < 60000 ? " warn" : "");
    }
    if (left <= 0) { stopTick(); Z.done = true; Z.timeout = true; drawQuiz();
      window.scrollTo({top:0, behavior:"smooth"}); }
  }, 1000);
}
function stopTick(){ if (TICK) { clearInterval(TICK); TICK = null; } }

function drawQuiz(){
  var host = document.getElementById("quiz"); host.innerHTML = "";
  if (!Z) { drawSetup(); return; }
  if (Z.done) { stopTick(); drawResults(host); return; }

  var id = Z.ids[Z.i], q = QBY[id], instant = Z.feedback === "instant";
  var right = 0, wrong = 0, answered = 0;
  Z.ids.forEach(function(x){ var p = Z.picked[x];
    if (p != null) { answered++; if (p === QBY[x].answer) right++; else wrong++; } });

  var bar = el("div", "qbar");
  bar.appendChild(el("span", "title", Z.label));
  if (instant) {
    var sc = el("div", "sc");
    sc.appendChild(el("span", "g", "✓ " + right)); sc.appendChild(el("span", "b", "✕ " + wrong));
    bar.appendChild(sc);
  }
  if (Z.deadline) { var c = el("span", "clock"); c.id = "clock"; c.textContent = "⏱ --:--";
    bar.appendChild(c); }
  bar.appendChild(el("span", "num", (Z.i + 1) + " / " + Z.ids.length));
  host.appendChild(bar);

  var tr = el("div", "track"), fl = el("div", "fill");
  fl.style.width = (answered / Z.ids.length * 100) + "%"; tr.appendChild(fl); host.appendChild(tr);

  var picked = Z.picked[id];
  host.appendChild(card(q, {
    picked: picked === undefined ? null : picked,
    order: Z.orders[id],
    label: "Q" + (Z.i + 1),
    allowRetry: false,
    hideKey: !instant,
    onPick: function(letter){
      Z.picked[id] = letter; S.answers[id] = letter; save();
      if (!instant && Z.i < Z.ids.length - 1) { Z.i++; drawQuiz(); }
      else drawQuiz();
      drawStrip();
    }
  }));

  var nav = el("div", "row qnav");
  var prev = el("button", "btn sm", "→ السابق");
  prev.disabled = Z.i === 0;
  prev.addEventListener("click", function(){ if (Z.i > 0) { Z.i--; drawQuiz(); } });
  nav.appendChild(prev);
  var last = Z.i === Z.ids.length - 1;
  var next = el("button", "btn sm" + (picked != null ? " pri" : ""), last ? "شوف النتيجة" : "التالي ←");
  next.addEventListener("click", function(){
    if (last) { Z.done = true; drawQuiz(); window.scrollTo({top:0, behavior:"smooth"}); }
    else { Z.i++; drawQuiz(); } });
  nav.appendChild(next);
  var fin = el("button", "btn sm", "إنهاء");
  fin.addEventListener("click", function(){ Z.done = true; drawQuiz(); window.scrollTo({top:0}); });
  nav.appendChild(fin);
  host.appendChild(nav);

  if (Z.ids.length <= 60) {
    var dots = el("div", "dots");
    Z.ids.forEach(function(x, k){
      var p = Z.picked[x];
      var cls = "";
      if (p != null) cls = instant ? (p === QBY[x].answer ? "good" : "bad") : "done";
      var b = el("button", cls + (k === Z.i ? " now" : ""), String(k + 1));
      b.addEventListener("click", function(){ Z.i = k; drawQuiz(); });
      dots.appendChild(b);
    });
    host.appendChild(dots);
  }

  var h = el("div", "hint keyhint");
  h.innerHTML = 'اختصارات: <span class="kbd">A</span>–<span class="kbd">D</span> للإجابة · ' +
    '<span class="kbd">←</span> التالي · <span class="kbd">→</span> السابق · ' +
    '<span class="kbd">S</span> نجمة';
  host.appendChild(h);
  host.appendChild(el("div", "hint swipehint", "اسحب بإصبعك يمين أو يسار حتى تنتقل بين الأسئلة."));
}

function drawResults(host){
  var right = [], wrong = [], skipped = [];
  Z.ids.forEach(function(id){ var p = Z.picked[id];
    if (p == null) skipped.push(id); else if (p === QBY[id].answer) right.push(id); else wrong.push(id); });
  var graded = right.length + wrong.length;
  var pct = graded ? Math.round(right.length / graded * 100) : 0;
  var mins = Math.max(1, Math.round((Date.now() - Z.t0) / 60000));

  var r = el("div", "res");
  var big = el("div", "big");
  var p = el("div", "pct tnum", pct + "%");
  p.style.color = pct >= 75 ? "var(--ok)" : pct >= 50 ? "var(--star)" : "var(--no)";
  big.appendChild(p);
  var txt = el("div");
  txt.appendChild(el("h2", null, Z.label + " — " + right.length + " من " + graded + " صح"));
  txt.appendChild(el("p", "sum", (Z.timeout ? "خلص الوقت · " : "") + wrong.length + " غلط" +
    (skipped.length ? " · " + skipped.length + " ما جاوبتها" : "") + " · بحدود " + mins + " دقيقة"));
  big.appendChild(txt);
  r.appendChild(big);

  var tb = el("div", "bars"), byL = {};
  Z.ids.forEach(function(id){ var q = QBY[id], pk = Z.picked[id];
    if (pk == null) return;
    byL[q.lecture] = byL[q.lecture] || {r:0, n:0};
    byL[q.lecture].n++; if (pk === q.answer) byL[q.lecture].r++; });
  LECS.forEach(function(l){
    if (!byL[l.id]) return;
    var a = Math.round(byL[l.id].r / byL[l.id].n * 100), b = el("div", "bar");
    b.appendChild(el("span", "bn", AR_L[l.id]));
    var tr = el("span", "bt"), fl = el("span", "bf" + (a < 50 ? " low" : a < 75 ? " warn" : ""));
    fl.style.width = a + "%"; if (!a) fl.style.minWidth = "0";
    tr.appendChild(fl); b.appendChild(tr);
    b.appendChild(el("span", "bv", a + "% · " + byL[l.id].r + "/" + byL[l.id].n));
    tb.appendChild(b);
  });
  if (tb.children.length) r.appendChild(tb);

  var row = el("div", "row");
  var rw = el("button", "btn pri", "أعد الـ" + wrong.length + " الغلط");
  rw.disabled = !wrong.length;
  rw.addEventListener("click", function(){
    wrong.forEach(function(id){ delete S.answers[id]; }); save();
    startQuiz(wrong, "الأسئلة الخاطئة"); window.scrollTo({top:0}); });
  row.appendChild(rw);
  if (skipped.length) {
    var sk = el("button", "btn", "جاوب الـ" + skipped.length + " الفاضية");
    sk.addEventListener("click", function(){ startQuiz(skipped, "اللي ما جاوبتها"); });
    row.appendChild(sk);
  }
  var ag = el("button", "btn", "أعد نفس الامتحان");
  ag.addEventListener("click", function(){
    var ids = Z.ids.slice(), lb = Z.label, fb = Z.feedback, mn = Z.minutes;
    ids.forEach(function(id){ delete S.answers[id]; }); save();
    startQuiz(ids, lb, {feedback:fb, minutes:mn}); window.scrollTo({top:0}); });
  row.appendChild(ag);
  var nw = el("button", "btn", "امتحان جديد بإعدادات");
  nw.addEventListener("click", function(){ Z = null; openSetup(null); window.scrollTo({top:0}); });
  row.appendChild(nw);
  var hm = el("button", "btn", "الرئيسية");
  hm.addEventListener("click", function(){ Z = null; go("home"); });
  row.appendChild(hm);
  r.appendChild(row);
  host.appendChild(r);

  var showList = wrong.concat(skipped);
  if (showList.length) {
    var h = el("div", "sect-h");
    h.appendChild(el("h2", null, "مراجعة اللي ضاع عليك"));
    h.appendChild(el("span", "c", showList.length + " سؤال"));
    host.appendChild(h);
    var ql = el("div", "qlist");
    showList.forEach(function(id){
      ql.appendChild(card(QBY[id], {picked:Z.picked[id] == null ? null : Z.picked[id],
        forceShow:true, allowRetry:false, order:Z.orders[id]})); });
    host.appendChild(ql);
  }
}

/* ── التنقّل ─────────────────────────────────────────── */
var VIEWS = ["home", "study", "quiz"];
function go(v){
  if (VIEWS.indexOf(v) === -1) v = "home";
  VIEWS.forEach(function(x){ document.getElementById("v-" + x).hidden = x !== v; });
  ["tabs", "bbar"].forEach(function(id){
    [].forEach.call(document.getElementById(id).children, function(b){
      b.setAttribute("aria-current", b.dataset.view === v ? "true" : "false"); }); });
  if (location.hash.slice(1) !== v) history.replaceState(null, "", "#" + v);
  if (v === "study") { buildChips(); drawQuick(); drawList(); railHTML(document.getElementById("rail-study")); }
  if (v === "home") { drawLecs(); railHTML(document.getElementById("rail-home"));
    var rb = document.getElementById("btn-resume"); rb.hidden = !Z || Z.done; }
  if (v === "quiz") drawQuiz();
  drawStrip();
}
function redraw(){
  drawStrip(); buildChips(); drawQuick();
  if (!document.getElementById("v-study").hidden) { drawList(); railHTML(document.getElementById("rail-study")); }
  if (!document.getElementById("v-home").hidden) { drawLecs(); railHTML(document.getElementById("rail-home")); }
  if (!document.getElementById("v-quiz").hidden) drawQuiz();
}
["tabs", "bbar"].forEach(function(id){
  [].forEach.call(document.getElementById(id).children, function(b){
    b.addEventListener("click", function(){ go(b.dataset.view); window.scrollTo({top:0}); }); }); });
document.querySelectorAll("[data-go]").forEach(function(b){
  b.addEventListener("click", function(){ go(b.dataset.go); }); });
document.querySelectorAll("[data-start]").forEach(function(b){
  b.addEventListener("click", function(){ Z = null; openSetup(null); }); });
document.getElementById("btn-resume").addEventListener("click", function(){ go("quiz"); });
window.addEventListener("hashchange", function(){ go(location.hash.slice(1) || "home"); });

var qin = document.getElementById("q");
qin.addEventListener("input", function(){ F.text = qin.value.trim().toLowerCase(); drawList(); });

(function(){
  var host = document.getElementById("v-quiz"), x0 = 0, y0 = 0, t0 = 0;
  host.addEventListener("touchstart", function(e){
    if (e.touches.length !== 1) return;
    x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; t0 = Date.now();
  }, {passive:true});
  host.addEventListener("touchend", function(e){
    if (!Z || Z.done || !t0) return;
    var t = e.changedTouches[0], dx = t.clientX - x0, dy = t.clientY - y0;
    t0 = 0;
    if (Math.abs(dx) < 60 || Math.abs(dx) < Math.abs(dy) * 2) return;
    /* right-to-left page: swiping left goes forward, as the arrows read */
    if (dx < 0) { if (Z.i < Z.ids.length - 1) { Z.i++; drawQuiz(); }
                  else { Z.done = true; drawQuiz(); window.scrollTo({top:0}); } }
    else if (Z.i > 0) { Z.i--; drawQuiz(); }
  }, {passive:true});
})();

document.addEventListener("keydown", function(e){
  var tag = (e.target.tagName || "").toLowerCase();
  if (tag === "input" || tag === "textarea") { if (e.key === "Escape") e.target.blur(); return; }
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  if (document.getElementById("v-quiz").hidden || !Z || Z.done) return;
  var id = Z.ids[Z.i], q = QBY[id], k = e.key.toUpperCase();
  if (/^[A-D]$/.test(k) || /^[1-4]$/.test(k)) {
    var letter = /^[1-4]$/.test(k) ? "ABCD"[parseInt(k, 10) - 1] : k;
    if (Z.picked[id] == null && q.options.some(function(o){ return o[0] === letter; })) {
      e.preventDefault(); Z.picked[id] = letter; S.answers[id] = letter; save();
      if (Z.feedback === "end" && Z.i < Z.ids.length - 1) Z.i++;
      drawQuiz(); drawStrip();
    }
    return;
  }
  if (e.key === "ArrowLeft" || e.key === "Enter") { e.preventDefault();
    if (Z.i === Z.ids.length - 1) { Z.done = true; drawQuiz(); window.scrollTo({top:0}); }
    else { Z.i++; drawQuiz(); } return; }
  if (e.key === "ArrowRight") { e.preventDefault(); if (Z.i > 0) { Z.i--; drawQuiz(); } return; }
  if (k === "S") { e.preventDefault();
    if (S.starred[id]) delete S.starred[id]; else S.starred[id] = 1; save(); drawQuiz(); drawStrip(); }
});

go(location.hash.slice(1) || "home");
})();
</script>
```
