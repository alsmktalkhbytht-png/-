---
source: BIOS-Obsidian/tools/scripts/goldenweb/template.html
handouts: [clinimm-golden-web]
saved: 2026-12-08
tags: [bios, code, web]
---
# template.html — قالب موقع Golden Loaf Immunology (إنكليزي، ثيم wineoat، تخطيط هاتف كامل)

```html
<title>Golden Loaf Immunology</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600;700&family=Spectral:ital,wght@0,500;0,600;0,700;1,400&display=swap">

<style>
/* Layout: a sticky console header over a board — one column of question cards
   with a quiet progress rail to its right on wide screens. */
:root{
  --band:#3d1b26; --band-ink:#f7f1ee; --band-dim:#c9b4a5;
  --bg:#f4ece7; --surface:#ffffff; --surface-2:#faf4f1; --sunken:#efe4de;
  --ink:#2e1a20; --ink-2:#6d555d; --ink-3:#9a8188;
  --line:#e3d4ca; --line-2:#d2bdb1;
  --accent:#8c3a4e; --accent-ink:#ffffff; --accent-soft:#f6e6e8;
  --oat:#c9b4a5;
  --ok:#1a6a4e; --ok-soft:#e4f1ea; --ok-line:#a8d4bf;
  --no:#a62f2a; --no-soft:#fae6e3; --no-line:#e8b3ad;
  --star:#9a6b16; --star-soft:#f7edd9;
  --ff-d:"Spectral",Georgia,"Times New Roman",serif;
  --ff-b:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
  --ff-m:"IBM Plex Mono",ui-monospace,SFMono-Regular,Menlo,monospace;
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
    --oat:#c9b4a5;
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
  --oat:#c9b4a5;
  --ok:#6fcfa4; --ok-soft:#14302a; --ok-line:#2d6a53;
  --no:#f0897f; --no-soft:#361b1b; --no-line:#7a3a35;
  --star:#e2b55f; --star-soft:#322714;
  --shadow:0 1px 2px rgba(0,0,0,.35), 0 10px 30px -18px rgba(0,0,0,.9);
  color-scheme:dark;
}

*{box-sizing:border-box}
body{
  background:var(--bg); color:var(--ink);
  font-family:var(--ff-b); font-size:15px; line-height:1.55;
  -webkit-font-smoothing:antialiased;
}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:30;background:var(--band)}
h1,h2,h3{font-family:var(--ff-d);font-weight:600;text-wrap:balance;margin:0}
p{margin:0}
button{font:inherit;color:inherit;cursor:pointer;background:none;border:none}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:4px}
::selection{background:var(--accent-soft);color:var(--ink)}
.gut{padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.inner{max-width:1180px;margin:0 auto}
.mono{font-family:var(--ff-m)}
.tnum{font-variant-numeric:tabular-nums}

/* ───────────────────────── header ───────────────────────── */
.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:20;background:var(--band);color:var(--band-ink)}
.top .inner{display:flex;align-items:center;gap:14px;padding-block:10px;flex-wrap:wrap}
.brand{display:flex;align-items:baseline;gap:9px;margin-right:auto;min-width:0}
.brand .bios{font-family:var(--ff-m);font-weight:600;font-size:12px;letter-spacing:.18em;
  border:1px solid var(--band-dim);color:var(--band-dim);padding:2px 7px;border-radius:5px}
.brand .nm{font-family:var(--ff-d);font-size:19px;font-weight:600;letter-spacing:.01em;white-space:nowrap}
.brand .sub{font-size:11.5px;color:var(--band-dim);letter-spacing:.09em;text-transform:uppercase;white-space:nowrap}
@media (max-width:560px){.brand .sub{display:none}}
.tabs{display:flex;gap:2px;background:rgba(255,255,255,.08);padding:3px;border-radius:9px}
.tabs button{padding:6px 13px;border-radius:7px;font-size:13.5px;font-weight:500;color:var(--band-dim);white-space:nowrap}
.tabs button[aria-current="true"]{background:var(--band-ink);color:var(--band)}
.ic{width:34px;height:34px;display:grid;place-items:center;border-radius:8px;border:1px solid rgba(255,255,255,.16);color:var(--band-dim)}
.ic:hover{color:var(--band-ink);border-color:var(--band-dim)}
.strip{border-top:1px solid rgba(255,255,255,.1)}
.strip .inner{display:flex;gap:16px;align-items:center;padding-block:7px;font-size:12px;
  font-family:var(--ff-m);color:var(--band-dim);flex-wrap:wrap}
.strip b{color:var(--band-ink);font-weight:600}

/* ───────────────────────── shell ───────────────────────── */
main{padding-block:26px 64px}
.board{display:grid;gap:26px;grid-template-columns:1fr;align-items:start}
@media (min-width:1040px){.board{grid-template-columns:minmax(0,1fr) 296px}}
.col{min-width:0;display:flex;flex-direction:column;gap:20px}

/* ───────────────────────── hero ───────────────────────── */
.hero{background:var(--band);color:var(--band-ink);border-radius:var(--r-l);overflow:hidden;
  box-shadow:var(--shadow)}
.hero .pad{padding:30px 26px 26px}
@media (max-width:520px){.hero .pad{padding:24px 18px 20px}}
.eyebrow{font-family:var(--ff-m);font-size:11.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--band-dim)}
.hero h1{font-size:clamp(28px,6vw,42px);line-height:1.1;margin-top:10px;color:var(--band-ink)}
.hero .lede{margin-top:12px;max-width:62ch;color:var(--band-dim);font-size:15px}
.hero .meta{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
.hero .meta span{font-family:var(--ff-m);font-size:11.5px;letter-spacing:.06em;
  border:1px solid rgba(255,255,255,.2);border-radius:999px;padding:4px 11px;color:var(--band-dim)}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid rgba(255,255,255,.14)}
@media (max-width:620px){.tiles{grid-template-columns:repeat(2,1fr)}}
.tile{padding:15px 18px;border-left:1px solid rgba(255,255,255,.14)}
.tile:first-child{border-left:none}
@media (max-width:620px){.tile:nth-child(3){border-left:none;border-top:1px solid rgba(255,255,255,.14)}
  .tile:nth-child(4){border-top:1px solid rgba(255,255,255,.14)}}
.tile .v{font-family:var(--ff-d);font-size:27px;font-weight:600;line-height:1;color:var(--band-ink)}
.tile .k{font-family:var(--ff-m);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;
  color:var(--band-dim);margin-top:7px}

/* ───────────────────────── cards ───────────────────────── */
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-l);padding:20px}
.note{background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--accent);
  border-radius:var(--r);padding:18px 20px;display:flex;flex-direction:column;gap:10px}
.note h2{font-size:17px}
.note .lab{font-family:var(--ff-m);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--accent)}
.note ul{margin:0;padding-left:18px;display:flex;flex-direction:column;gap:7px;color:var(--ink-2);font-size:14px}
.note li strong{color:var(--ink);font-weight:600}

.sect-h{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin-top:4px}
.sect-h h2{font-size:20px}
.sect-h .c{font-family:var(--ff-m);font-size:12px;color:var(--ink-3)}

.papers{display:grid;gap:10px}
.paper{display:grid;grid-template-columns:auto 1fr auto;gap:14px;align-items:center;
  background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:14px 16px;text-align:left;width:100%}
.paper:hover{border-color:var(--line-2);background:var(--surface-2)}
.paper .pn{font-family:var(--ff-m);font-size:11px;letter-spacing:.1em;text-transform:uppercase;
  background:var(--sunken);border-radius:6px;padding:5px 9px;color:var(--ink-2);white-space:nowrap}
.paper .pt{font-family:var(--ff-d);font-size:16.5px;font-weight:600}
.paper .pd{font-size:13px;color:var(--ink-2);margin-top:2px}
.paper .pc{font-family:var(--ff-m);font-size:12.5px;color:var(--ink-3);white-space:nowrap}
@media (max-width:560px){.paper{grid-template-columns:auto 1fr}.paper .pc{grid-column:2;text-align:left}}

.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:10px 18px;border-radius:9px;
  font-weight:600;font-size:14px;border:1px solid var(--line-2);background:var(--surface);color:var(--ink)}
.btn:hover{background:var(--surface-2);border-color:var(--ink-3)}
.btn.pri{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
.btn.pri:hover{filter:brightness(1.07)}
.btn.sm{padding:7px 13px;font-size:13px;font-weight:500}
.btn:disabled{opacity:.45;cursor:not-allowed}
.row{display:flex;flex-wrap:wrap;gap:10px}

/* ───────────────────────── toolbar ───────────────────────── */
.tool{display:flex;flex-direction:column;gap:12px;background:var(--surface);border:1px solid var(--line);
  border-radius:var(--r-l);padding:14px 16px}
.search{display:flex;align-items:center;gap:9px;background:var(--sunken);border:1px solid var(--line);
  border-radius:9px;padding:0 12px}
.search input{flex:1;min-width:0;background:none;border:none;outline:none;color:inherit;font:inherit;padding:9px 0}
.search input::placeholder{color:var(--ink-3)}
.search .k{font-family:var(--ff-m);font-size:11px;color:var(--ink-3);border:1px solid var(--line-2);
  border-radius:4px;padding:1px 5px}
.chips{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.chips .cl{font-family:var(--ff-m);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;
  color:var(--ink-3);margin-right:4px}
.chip{font-size:12.5px;padding:5px 11px;border-radius:999px;border:1px solid var(--line);
  background:var(--surface-2);color:var(--ink-2);white-space:nowrap}
.chip:hover{border-color:var(--line-2);color:var(--ink)}
.chip[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:var(--accent-ink);font-weight:500}
.chip .n{font-family:var(--ff-m);opacity:.65;margin-left:5px;font-size:11px}

/* ───────────────────────── question ───────────────────────── */
.qlist{display:flex;flex-direction:column;gap:14px}
.gh{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;padding:14px 2px 2px;border-top:1px solid var(--line)}
.gh:first-child{border-top:none;padding-top:0}
.gh h3{font-size:17px}
.gh .gd{font-size:13px;color:var(--ink-2)}
.gh .gc{font-family:var(--ff-m);font-size:11.5px;color:var(--ink-3);margin-left:auto}

.q{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-l);padding:18px 20px;
  display:flex;flex-direction:column;gap:14px;scroll-margin-top:120px}
@media (max-width:520px){.q{padding:16px 15px}}
.q.solved{border-color:var(--ok-line)}
.q.missed{border-color:var(--no-line)}
.qh{display:flex;align-items:center;gap:9px;flex-wrap:wrap}
.qn{font-family:var(--ff-m);font-size:12px;font-weight:600;color:var(--accent);
  background:var(--accent-soft);border-radius:6px;padding:3px 8px;letter-spacing:.04em}
.tag{font-family:var(--ff-m);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;
  color:var(--ink-3);border:1px solid var(--line);border-radius:999px;padding:2px 9px}
.tag.printed{color:var(--star);border-color:var(--star);background:var(--star-soft)}
.starbtn{margin-left:auto;width:30px;height:30px;display:grid;place-items:center;border-radius:7px;color:var(--ink-3)}
.starbtn:hover{color:var(--star);background:var(--surface-2)}
.starbtn[aria-pressed="true"]{color:var(--star)}
.stem{font-family:var(--ff-d);font-size:18px;line-height:1.45;font-weight:500}
@media (max-width:520px){.stem{font-size:17px}}

.opts{display:flex;flex-direction:column;gap:7px}
.op{display:grid;grid-template-columns:auto 1fr auto;gap:11px;align-items:start;text-align:left;width:100%;
  padding:10px 13px;border:1px solid var(--line);border-radius:9px;background:var(--surface-2);
  font-size:14.5px;line-height:1.45;transition:background .12s,border-color .12s}
.op:hover:not(:disabled){border-color:var(--line-2);background:var(--sunken)}
.op .l{font-family:var(--ff-m);font-weight:600;font-size:12.5px;color:var(--ink-2);
  background:var(--surface);border:1px solid var(--line);border-radius:5px;
  width:22px;height:22px;display:grid;place-items:center;margin-top:1px;flex:none}
.op .mk{font-family:var(--ff-m);font-size:12px;font-weight:600;align-self:center;white-space:nowrap}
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
.verdict{font-family:var(--ff-m);font-size:12.5px;font-weight:600;letter-spacing:.03em}
.verdict.ok{color:var(--ok)} .verdict.no{color:var(--no)}
.ans{font-family:var(--ff-m);font-size:12.5px;color:var(--ink-2)}
.ans b{color:var(--ink)}

.bnote{background:var(--sunken);border:1px solid var(--line);border-radius:var(--r);padding:13px 15px;
  font-size:14px;line-height:1.6;color:var(--ink-2)}
.bnote .lab{font-family:var(--ff-m);font-size:10px;letter-spacing:.17em;text-transform:uppercase;
  color:var(--accent);display:block;margin-bottom:6px}
.bnote strong{color:var(--ink);font-weight:600}
.bnote code{font-family:var(--ff-m);font-size:12.5px;background:var(--surface);border:1px solid var(--line);
  border-radius:4px;padding:1px 5px}

/* ───────────────────────── rail ───────────────────────── */
.rail{display:flex;flex-direction:column;gap:14px}
@media (min-width:1040px){.rail{position:sticky;top:calc(env(safe-area-inset-top,0px) + 96px)}}
.rcard{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-l);padding:16px}
.rcard h3{font-family:var(--ff-m);font-size:10.5px;letter-spacing:.17em;text-transform:uppercase;
  color:var(--ink-3);font-weight:600;margin-bottom:12px}
.gauge{display:flex;align-items:center;gap:14px}
.ring{width:72px;height:72px;flex:none}
.ring circle{fill:none;stroke-width:8}
.ring .bgc{stroke:var(--sunken)}
.ring .fgc{stroke:var(--accent);stroke-linecap:round;transition:stroke-dasharray .4s}
.gauge .g1{font-family:var(--ff-d);font-size:25px;font-weight:600;line-height:1}
.gauge .g2{font-size:12.5px;color:var(--ink-2);margin-top:4px}
.bars{display:flex;flex-direction:column;gap:9px}
.rcard .hint{margin-top:10px}
.bar{display:grid;grid-template-columns:62px 1fr auto;gap:9px;align-items:center;font-size:12.5px}
.bar .bn{font-family:var(--ff-m);font-size:11px;color:var(--ink-2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bar .bt{display:block;height:7px;border-radius:999px;background:var(--sunken);overflow:hidden}
.bar .bf{display:block;height:100%;border-radius:999px;background:var(--ok);min-width:3px}
.bar .bf.warn{background:var(--star)} .bar .bf.low{background:var(--no)}
.bar .bv{font-family:var(--ff-m);font-size:11px;color:var(--ink-3);white-space:nowrap}
.rlist{display:flex;flex-direction:column;gap:7px}
.rbtn{display:flex;align-items:center;gap:9px;padding:9px 11px;border:1px solid var(--line);
  border-radius:9px;background:var(--surface-2);font-size:13.5px;text-align:left;width:100%}
.rbtn:hover:not(:disabled){border-color:var(--line-2);background:var(--sunken)}
.rbtn .cnt{margin-left:auto;font-family:var(--ff-m);font-size:12px;color:var(--ink-3)}
.rbtn.danger{color:var(--no);border-color:var(--no-line)}
.rbtn:disabled{opacity:.45;cursor:not-allowed}

/* ───────────────────────── quiz ───────────────────────── */
.quiz{max-width:760px;margin:0 auto;display:flex;flex-direction:column;gap:16px;width:100%}
.qbar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;font-family:var(--ff-m);font-size:12px;color:var(--ink-2)}
.qbar .title{font-family:var(--ff-b);font-weight:600;font-size:14px;color:var(--ink);margin-right:auto}
.track{height:5px;border-radius:999px;background:var(--sunken);overflow:hidden}
.track .fill{height:100%;background:var(--accent);border-radius:999px;transition:width .25s}
.sc{display:flex;gap:7px}
.sc span{font-family:var(--ff-m);font-size:12px;padding:3px 9px;border-radius:999px;border:1px solid var(--line)}
.sc .g{color:var(--ok);border-color:var(--ok-line);background:var(--ok-soft)}
.sc .b{color:var(--no);border-color:var(--no-line);background:var(--no-soft)}

.res{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-l);padding:26px;
  display:flex;flex-direction:column;gap:20px}
.res .big{display:flex;align-items:center;gap:20px;flex-wrap:wrap}
.res .pct{font-family:var(--ff-d);font-size:52px;font-weight:600;line-height:1}
.res h2{font-size:22px}
.res .sum{color:var(--ink-2);font-size:14px;margin-top:4px}
.kbd{font-family:var(--ff-m);font-size:11px;border:1px solid var(--line-2);border-radius:4px;
  padding:1px 5px;color:var(--ink-3);background:var(--surface-2)}
.hint{font-size:12.5px;color:var(--ink-3);display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.empty{text-align:center;color:var(--ink-3);padding:40px 20px;font-size:14.5px}

.foot{border-top:1px solid var(--line);margin-top:40px;padding-block:22px;color:var(--ink-3);font-size:12.5px;
  display:flex;gap:14px;flex-wrap:wrap;align-items:center;font-family:var(--ff-m)}
.foot b{color:var(--ink-2);font-weight:600}

/* ───────────────────────── phone ───────────────────────── */
.quick{display:none}
.swipehint{display:none}
.fbtn{display:none}
.bottombar{display:none}
@media (max-width:900px){
  .top .tabs{display:none}
  .top .inner{padding-block:9px}
  .strip .inner{overflow-x:auto;flex-wrap:nowrap;gap:14px;-webkit-overflow-scrolling:touch;
    scrollbar-width:none}
  .strip .inner::-webkit-scrollbar{display:none}
  .strip .inner span{white-space:nowrap}

  main{padding-block:18px calc(74px + env(safe-area-inset-bottom,0px))}
  .board{gap:18px}

  /* practice sets as a swipeable strip above the questions */
  .quick{display:flex;gap:8px;overflow-x:auto;padding-bottom:2px;scroll-snap-type:x proximity;
    -webkit-overflow-scrolling:touch;scrollbar-width:none}
  .quick::-webkit-scrollbar{display:none}
  .quick button{scroll-snap-align:start;flex:none;display:flex;align-items:center;gap:7px;
    padding:9px 14px;border:1px solid var(--line);border-radius:999px;background:var(--surface);
    font-size:13.5px;font-weight:500;white-space:nowrap;min-height:40px}
  .quick button .cnt{font-family:var(--ff-m);font-size:11.5px;color:var(--accent);
    background:var(--accent-soft);border-radius:999px;padding:1px 7px}
  .quick button:disabled{opacity:.45}

  /* filters fold away */
  .tool{padding:12px 13px;gap:10px}
  .fbtn{display:flex;align-items:center;gap:8px;align-self:flex-start;font-size:13px;font-weight:500;
    color:var(--ink-2);border:1px solid var(--line);border-radius:999px;padding:7px 13px;min-height:38px}
  .fbtn .n{font-family:var(--ff-m);font-size:11px;background:var(--accent);color:var(--accent-ink);
    border-radius:999px;padding:1px 7px}
  .fbtn svg{transition:transform .15s}
  .tool.open .fbtn svg{transform:rotate(180deg)}
  .tool .chips{display:none}
  .tool.open .chips{display:flex}
  .search .k{display:none}

  /* bigger targets */
  .op{padding:13px 14px;min-height:50px;align-items:center}
  .op .l{width:26px;height:26px;margin-top:0}
  .op .mk{font-size:11px}
  .q{gap:13px}
  .starbtn{width:38px;height:38px}

  /* quiz: the controls stay under the thumb */
  .qnav{position:sticky;bottom:calc(58px + env(safe-area-inset-bottom,0px));z-index:5;
    background:var(--bg);padding:10px 0;box-shadow:0 -14px 16px -14px rgba(0,0,0,.35)}
  .qnav .btn{flex:1;min-width:0;min-height:46px}
  .qbar{gap:9px}
  .res{padding:20px 16px}
  .res .pct{font-size:44px}
  .rail{order:2}
  .gh .gc{margin-left:0}
  .keyhint{display:none}
  .swipehint{display:flex}

  /* the tab bar */
  .bottombar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:25;background:var(--surface);
    border-top:1px solid var(--line);
    padding:6px max(10px,env(safe-area-inset-left,0px)) calc(6px + env(safe-area-inset-bottom,0px))
      max(10px,env(safe-area-inset-right,0px))}
  .bottombar button{flex:1;display:flex;flex-direction:column;align-items:center;gap:3px;
    padding:6px 4px;border-radius:10px;color:var(--ink-3);font-size:11px;font-weight:500;
    letter-spacing:.02em;min-height:46px}
  .bottombar button[aria-current="true"]{color:var(--accent);background:var(--accent-soft)}
  .bottombar svg{width:19px;height:19px}
}
@media (max-width:420px){
  .hero h1{font-size:25px}
  .stem{font-size:16.5px}
  .tile{padding:13px 14px}
  .tile .v{font-size:23px}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
</style>

<header class="top">
  <div class="inner gut">
    <div class="brand">
      <span class="bios">BIOS</span>
      <span class="nm">Golden Loaf</span>
      <span class="sub">Clinical Immunology</span>
    </div>
    <nav class="tabs" id="tabs" aria-label="Views">
      <button data-view="home" aria-current="true">Overview</button>
      <button data-view="study">Study</button>
      <button data-view="quiz">Quiz</button>
    </nav>
    <button class="ic" id="theme" title="Switch theme" aria-label="Switch theme">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
           stroke-linecap="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
    </button>
  </div>
  <div class="strip">
    <div class="inner gut" id="strip"></div>
  </div>
</header>

<main class="gut">
  <div class="inner">

    <!-- ══════════════ OVERVIEW ══════════════ -->
    <section id="v-home" class="board">
      <div class="col">
        <div class="hero">
          <div class="pad">
            <div class="eyebrow">Fourth stage · Dr. Abeer Maulan</div>
            <h1>Every question Dr. Abeer has asked, in one place</h1>
            <p class="lede">Her three papers, written out exactly as they were printed, with the answer she
              circled under each one — and the 2024 practical paper merged in at the end.</p>
            <div class="meta"><span>Theory first</span><span>Practical last</span><span>Answers verbatim</span></div>
          </div>
          <div class="tiles">
            <div class="tile"><div class="v tnum">77</div><div class="k">Questions</div></div>
            <div class="tile"><div class="v tnum">60</div><div class="k">Theory</div></div>
            <div class="tile"><div class="v tnum">17</div><div class="k">Practical</div></div>
            <div class="tile"><div class="v tnum">4</div><div class="k">Papers</div></div>
          </div>
        </div>

        <div class="note">
          <span class="lab">Read this first</span>
          <h2>What is in this bank, and what was taken out</h2>
          <ul>
            <li><strong>Only Dr. Abeer's own questions.</strong> The 149 candidate questions of 2024 and the
              separate lecture-MCQ file have been removed. What is left is her file: 67 questions from three
              of her papers.</li>
            <li><strong>The practical exam is merged in.</strong> The ten questions of the photographed
              practical paper (form Q B) now sit at the end, beside her own practical paper.</li>
            <li><strong>Theory first, practical last.</strong> Exam 1 and exam 2 are theory; exam 3 and the
              Q B paper are practical.</li>
            <li><strong>The answer shown is the one marked on the paper.</strong> Where that answer is open to
              argument, a BIOS note under the question says so instead of quietly correcting it.</li>
            <li><strong>Spelling is the paper's, not ours.</strong> Items marked <em>as printed</em> keep a typo
              that was on the exam; the note spells out what was meant.</li>
          </ul>
        </div>

        <div class="sect-h"><h2>The papers</h2><span class="c" id="paperc"></span></div>
        <div class="papers" id="papers"></div>

        <div class="row">
          <button class="btn pri" data-start="theory">Quiz the theory · 60</button>
          <button class="btn" data-start="practical">Quiz the practical · 17</button>
          <button class="btn" data-start="all">Quiz everything · 77</button>
          <button class="btn" data-go="study">Read in study mode</button>
        </div>
      </div>
      <aside class="rail" id="rail-home"></aside>
    </section>

    <!-- ══════════════ STUDY ══════════════ -->
    <section id="v-study" class="board" hidden>
      <div class="col">
        <div class="tool">
          <label class="search">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                 stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
            <input id="q" type="text" placeholder="Search stems, options and notes…" autocomplete="off">
            <span class="k">/</span>
          </label>
          <button class="fbtn" id="fbtn" aria-expanded="false">
            <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor"
                 stroke-width="2" stroke-linecap="round"><path d="m6 9 6 6 6-6"/></svg>
            Filters<span class="n" id="fcount" hidden>1</span>
          </button>
          <div class="chips" id="f-paper"><span class="cl">Paper</span></div>
          <div class="chips" id="f-topic"><span class="cl">Topic</span></div>
          <div class="chips" id="f-state"><span class="cl">Show</span></div>
        </div>
        <div class="quick" id="quick"></div>
        <div class="qlist" id="list"></div>
      </div>
      <aside class="rail" id="rail-study"></aside>
    </section>

    <!-- ══════════════ QUIZ ══════════════ -->
    <section id="v-quiz" hidden>
      <div class="quiz" id="quiz"></div>
    </section>

    <footer class="foot">
      <b>BIOS</b><span>Telegram @BIOS0t</span><span>Clinical immunology · fourth stage</span>
      <span>Questions printed as they were set</span>
    </footer>
  </div>
</main>

<nav class="bottombar" id="bbar" aria-label="Views">
  <button data-view="home" aria-current="true">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"
      ><path d="M4 10 12 4l8 6v9a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z"/></svg>Overview</button>
  <button data-view="study">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"
      ><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5z"/><path d="M20 5.5A1.5 1.5 0 0 0 18.5 4H13v16h5.5a1.5 1.5 0 0 0 1.5-1.5z"/></svg>Study</button>
  <button data-view="quiz">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"
      ><circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.3a2.5 2.5 0 1 1 3.2 3.1c-.6.2-.9.7-.9 1.3v.4"/><path d="M12 17.1h.01"/></svg>Quiz</button>
</nav>

<script id="qdata" type="application/json">__QUESTIONS_JSON__</script>
<script>
(function(){
"use strict";
var DATA = JSON.parse(document.getElementById("qdata").textContent);
var QS = DATA.questions, PAPERS = DATA.papers;
var PBY = {}; PAPERS.forEach(function(p){ PBY[p.id] = p; });
var QBY = {}; QS.forEach(function(q){ QBY[q.id] = q; });

var TOPICS = {RA:"Rheumatoid arthritis", SLE:"Lupus (SLE)", AS:"Ankylosing spondylitis",
  Behcet:"Behçet's disease", PsA:"Psoriatic arthritis", Sjogren:"Sjögren's syndrome",
  Celiac:"Celiac disease", Technique:"Lab techniques"};
var TORDER = ["RA","SLE","AS","Behcet","PsA","Sjogren","Celiac","Technique"];

/* ── persistence ───────────────────────────────────────── */
var KEY = "bios.golden.imm.v1";
var S = {answers:{}, starred:{}, theme:null};
try { var raw = localStorage.getItem(KEY); if (raw) { var p = JSON.parse(raw);
  S.answers = p.answers || {}; S.starred = p.starred || {}; S.theme = p.theme || null; } } catch(e){}
function save(){ try { localStorage.setItem(KEY, JSON.stringify(S)); } catch(e){} }

/* ── theme ─────────────────────────────────────────────── */
function applyTheme(){ if (S.theme) document.documentElement.setAttribute("data-theme", S.theme);
  else document.documentElement.removeAttribute("data-theme"); }
applyTheme();
document.getElementById("theme").addEventListener("click", function(){
  var dark = S.theme ? S.theme === "dark"
    : window.matchMedia("(prefers-color-scheme: dark)").matches;
  S.theme = dark ? "light" : "dark"; applyTheme(); save();
});

/* ── helpers ───────────────────────────────────────────── */
function el(tag, cls, txt){ var n = document.createElement(tag);
  if (cls) n.className = cls; if (txt != null) n.textContent = txt; return n; }
function esc(s){ return String(s).replace(/[&<>]/g, function(c){
  return c === "&" ? "&amp;" : c === "<" ? "&lt;" : "&gt;"; }); }
function rich(s){ return esc(s)
  .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
  .replace(/`([^`]+)`/g, "<code>$1</code>"); }
function state(q){ var a = S.answers[q.id];
  return a == null ? "unseen" : (a === q.answer ? "right" : "wrong"); }
function stats(ids){ var r = 0, w = 0;
  (ids || QS.map(function(q){ return q.id; })).forEach(function(id){
    var s = state(QBY[id]); if (s === "right") r++; else if (s === "wrong") w++; });
  return {right:r, wrong:w, done:r + w}; }
function wrongIds(){ return QS.filter(function(q){ return state(q) === "wrong"; })
  .map(function(q){ return q.id; }); }
function starIds(){ return QS.filter(function(q){ return S.starred[q.id]; })
  .map(function(q){ return q.id; }); }

/* ── header strip ──────────────────────────────────────── */
function drawStrip(){
  var st = stats(), acc = st.done ? Math.round(st.right / st.done * 100) : 0;
  var s = document.getElementById("strip");
  s.innerHTML = "";
  function bit(k, v){ var d = el("span"); d.innerHTML = k + " <b>" + v + "</b>"; s.appendChild(d); }
  bit("Answered", st.done + " / " + QS.length);
  bit("Accuracy", st.done ? acc + "%" : "—");
  bit("Mistakes", String(st.wrong));
  bit("Starred", String(starIds().length));
}

/* ── overview ──────────────────────────────────────────── */
function drawPapers(){
  var box = document.getElementById("papers"); box.innerHTML = "";
  PAPERS.forEach(function(p){
    var ids = QS.filter(function(q){ return q.paper === p.id; }).map(function(q){ return q.id; });
    var st = stats(ids);
    var b = el("button", "paper");
    b.appendChild(el("span", "pn", p.part === "theory" ? "Theory" : "Practical"));
    var mid = el("span");
    mid.appendChild(el("span", "pt", p.title + " — " + p.full));
    mid.appendChild(el("span", "pd", p.note));
    mid.firstChild.style.display = "block"; mid.lastChild.style.display = "block";
    b.appendChild(mid);
    b.appendChild(el("span", "pc", st.done + "/" + ids.length + " answered"));
    b.addEventListener("click", function(){ startQuiz(ids, p.title); });
    box.appendChild(b);
  });
  document.getElementById("paperc").textContent = "tap a paper to sit it as a quiz";
}

/* ── rail ──────────────────────────────────────────────── */
function railHTML(host){
  host.innerHTML = "";
  var st = stats(), acc = st.done ? Math.round(st.right / st.done * 100) : 0;
  var pct = Math.round(st.done / QS.length * 100);

  var c1 = el("div", "rcard");
  c1.appendChild(el("h3", null, "Your progress"));
  var g = el("div", "gauge");
  var C = 2 * Math.PI * 30;
  g.innerHTML =
    '<svg class="ring" viewBox="0 0 72 72" aria-hidden="true">' +
      '<circle class="bgc" cx="36" cy="36" r="30"></circle>' +
      (pct > 0 ? '<circle class="fgc" cx="36" cy="36" r="30" transform="rotate(-90 36 36)" ' +
      'stroke-dasharray="' + (C * pct / 100).toFixed(1) + ' ' + C.toFixed(1) + '"></circle>' : '') +
    '</svg><div><div class="g1 tnum">' + (st.done ? acc + "%" : "—") + '</div>' +
    '<div class="g2">' + st.right + " right · " + st.wrong + " wrong<br>" +
    st.done + " of " + QS.length + " answered</div></div>";
  c1.appendChild(g);
  host.appendChild(c1);

  var c2 = el("div", "rcard");
  c2.appendChild(el("h3", null, "Practice sets"));
  var list = el("div", "rlist");
  var w = wrongIds(), s2 = starIds();
  list.appendChild(railBtn("Retry wrong answers", w.length, function(){ startQuiz(w, "Wrong answers"); }, w.length === 0));
  list.appendChild(railBtn("Starred questions", s2.length, function(){ startQuiz(s2, "Starred"); }, s2.length === 0));
  var un = QS.filter(function(q){ return state(q) === "unseen"; }).map(function(q){ return q.id; });
  list.appendChild(railBtn("Not answered yet", un.length, function(){ startQuiz(un, "Unanswered"); }, un.length === 0));
  list.appendChild(railBtn("Shuffle all 77", null, function(){
    startQuiz(QS.map(function(q){ return q.id; }), "Shuffled", true); }, false));
  c2.appendChild(list);
  host.appendChild(c2);

  var c3 = el("div", "rcard");
  c3.appendChild(el("h3", null, "Accuracy by topic"));
  var bars = el("div", "bars"), any = false;
  TORDER.forEach(function(t){
    var ids = QS.filter(function(q){ return q.topic === t; }).map(function(q){ return q.id; });
    if (!ids.length) return;
    var ts = stats(ids), a = ts.done ? Math.round(ts.right / ts.done * 100) : 0;
    if (ts.done) any = true;
    var b = el("div", "bar");
    b.appendChild(el("span", "bn", t === "Behcet" ? "Behçet" : t === "Sjogren" ? "Sjögren" : t));
    var tr = el("span", "bt"), fl = el("span", "bf" + (a < 50 ? " low" : a < 75 ? " warn" : ""));
    fl.style.width = (ts.done ? a : 0) + "%"; if (!ts.done || !a) fl.style.minWidth = "0"; tr.appendChild(fl); b.appendChild(tr);
    b.appendChild(el("span", "bv", ts.done ? a + "% · " + ts.done + "/" + ids.length : "—"));
    bars.appendChild(b);
  });
  c3.appendChild(bars);
  if (!any) c3.appendChild(el("div", "hint", "Answer a few questions and your weak spots show up here."));
  host.appendChild(c3);

  var c4 = el("div", "rcard");
  c4.appendChild(el("h3", null, "Session"));
  var l2 = el("div", "rlist");
  l2.appendChild(railBtn("Clear all progress", null, function(){
    if (clearArmed) { S.answers = {}; S.starred = {}; save(); clearArmed = false; redraw(); }
    else { clearArmed = true; redraw();
      setTimeout(function(){ if (clearArmed) { clearArmed = false; redraw(); } }, 4000); }
  }, false, clearArmed ? "danger" : null, clearArmed ? "Tap again to confirm" : null));
  c4.appendChild(l2);
  host.appendChild(c4);
}
var clearArmed = false;
function railBtn(label, count, fn, disabled, cls, altLabel){
  var b = el("button", "rbtn" + (cls ? " " + cls : ""));
  b.appendChild(el("span", null, altLabel || label));
  if (count != null) b.appendChild(el("span", "cnt", String(count)));
  if (disabled) b.disabled = true; else b.addEventListener("click", fn);
  return b;
}

/* ── practice-set strip (phone) ────────────────────────── */
function drawQuick(){
  var host = document.getElementById("quick"); host.innerHTML = "";
  var w = wrongIds(), st = starIds();
  var un = QS.filter(function(q){ return state(q) === "unseen"; }).map(function(q){ return q.id; });
  [["Retry wrong", w, "Wrong answers", false],
   ["Starred", st, "Starred", false],
   ["Not answered", un, "Unanswered", false],
   ["Shuffle all", QS.map(function(q){ return q.id; }), "Shuffled", true]].forEach(function(x){
    var b = el("button");
    b.appendChild(el("span", null, x[0]));
    if (!x[3]) b.appendChild(el("span", "cnt", String(x[1].length)));
    if (!x[1].length) b.disabled = true;
    else b.addEventListener("click", function(){ startQuiz(x[1], x[2], x[3]); });
    host.appendChild(b);
  });
}

/* ── filters ───────────────────────────────────────────── */
var F = {paper:"all", topic:"all", state:"all", text:""};
function buildChips(){
  var fp = document.getElementById("f-paper");
  var ft = document.getElementById("f-topic");
  var fs = document.getElementById("f-state");
  [fp, ft, fs].forEach(function(n){ while (n.children.length > 1) n.removeChild(n.lastChild); });

  function add(host, key, val, label, count){
    var b = el("button", "chip");
    b.innerHTML = esc(label) + (count != null ? '<span class="n">' + count + "</span>" : "");
    b.setAttribute("aria-pressed", F[key] === val ? "true" : "false");
    b.addEventListener("click", function(){ F[key] = val; buildChips(); drawList(); drawFcount(); });
    host.appendChild(b);
  }
  add(fp, "paper", "all", "All", QS.length);
  add(fp, "paper", "theory", "Theory", QS.filter(function(q){ return PBY[q.paper].part === "theory"; }).length);
  add(fp, "paper", "practical", "Practical", QS.filter(function(q){ return PBY[q.paper].part === "practical"; }).length);
  PAPERS.forEach(function(p){
    add(fp, "paper", p.id, p.title, QS.filter(function(q){ return q.paper === p.id; }).length); });

  add(ft, "topic", "all", "All", null);
  TORDER.forEach(function(t){
    var n = QS.filter(function(q){ return q.topic === t; }).length;
    if (n) add(ft, "topic", t, t === "Behcet" ? "Behçet" : t === "Sjogren" ? "Sjögren" : t, n); });

  add(fs, "state", "all", "Everything", null);
  add(fs, "state", "wrong", "Wrong", wrongIds().length);
  add(fs, "state", "right", "Right", QS.filter(function(q){ return state(q) === "right"; }).length);
  add(fs, "state", "unseen", "Untouched", QS.filter(function(q){ return state(q) === "unseen"; }).length);
  add(fs, "state", "star", "Starred", starIds().length);
  add(fs, "state", "note", "With a BIOS note", QS.filter(function(q){ return q.note; }).length);
  add(fs, "state", "printed", "As printed", QS.filter(function(q){ return q.asprinted; }).length);
  drawFcount();
}
var fbtn = document.getElementById("fbtn"), tool = fbtn.closest(".tool");
fbtn.addEventListener("click", function(){
  var open = tool.classList.toggle("open");
  fbtn.setAttribute("aria-expanded", open ? "true" : "false");
});
function drawFcount(){
  var n = (F.paper !== "all" ? 1 : 0) + (F.topic !== "all" ? 1 : 0) + (F.state !== "all" ? 1 : 0);
  var c = document.getElementById("fcount");
  c.textContent = String(n); c.hidden = n === 0;
}

function match(q){
  if (F.paper !== "all" && F.paper !== q.paper && F.paper !== PBY[q.paper].part) return false;
  if (F.topic !== "all" && F.topic !== q.topic) return false;
  if (F.state === "wrong" && state(q) !== "wrong") return false;
  if (F.state === "right" && state(q) !== "right") return false;
  if (F.state === "unseen" && state(q) !== "unseen") return false;
  if (F.state === "star" && !S.starred[q.id]) return false;
  if (F.state === "note" && !q.note) return false;
  if (F.state === "printed" && !q.asprinted) return false;
  if (F.text) {
    var hay = (q.stem + " " + q.options.map(function(o){ return o[1]; }).join(" ") + " " + q.note).toLowerCase();
    if (hay.indexOf(F.text) === -1) return false;
  }
  return true;
}

/* ── question card ─────────────────────────────────────── */
function card(q, opts){
  opts = opts || {};
  var picked = opts.picked !== undefined ? opts.picked : S.answers[q.id];
  var shown = opts.forceShow || picked != null;
  var n = el("div", "q" + (shown ? (picked === q.answer ? " solved" : picked != null ? " missed" : "") : ""));
  n.id = "card-" + q.id;

  var h = el("div", "qh");
  h.appendChild(el("span", "qn", opts.label || ("Q" + q.seq)));
  h.appendChild(el("span", "tag", PBY[q.paper].title));
  h.appendChild(el("span", "tag", q.topic === "Behcet" ? "Behçet" : q.topic === "Sjogren" ? "Sjögren" : q.topic));
  if (q.asprinted) h.appendChild(el("span", "tag printed", "as printed"));
  var sb = el("button", "starbtn");
  sb.setAttribute("aria-pressed", S.starred[q.id] ? "true" : "false");
  sb.setAttribute("aria-label", "Star this question");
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
  q.options.forEach(function(o){
    var b = el("button", "op");
    var isKey = o[0] === q.answer, isPick = picked === o[0];
    if (shown) {
      if (isKey) b.className = "op key";
      else if (isPick) b.className = "op bad";
      else b.className = "op dim";
      b.disabled = true;
    }
    b.appendChild(el("span", "l", o[0]));
    b.appendChild(el("span", "tx", o[1]));
    var mk = el("span", "mk");
    if (shown && isKey) mk.textContent = isPick ? "✓ your answer" : "✓ answer";
    else if (shown && isPick) mk.textContent = "✕ you picked";
    b.appendChild(mk);
    if (!shown) b.addEventListener("click", function(){ opts.onPick ? opts.onPick(o[0]) : pick(q, o[0]); });
    ob.appendChild(b);
  });
  n.appendChild(ob);

  if (!shown) {
    var r = el("div", "reveal");
    var rb = el("button", "btn sm", "Show the answer");
    rb.addEventListener("click", function(){
      var again = card(q, {forceShow:true, picked:null, label:opts.label});
      n.replaceWith(again);
    });
    r.appendChild(rb);
    r.appendChild(el("span", "hint", q.options.length + " options · answer marked on the paper"));
    n.appendChild(r);
  } else {
    var rv = el("div", "reveal");
    if (picked != null) {
      var v = el("span", "verdict " + (picked === q.answer ? "ok" : "no"),
        picked === q.answer ? "Correct" : "Not this one");
      rv.appendChild(v);
    }
    var a = el("span", "ans");
    a.innerHTML = "Paper's answer: <b>" + esc(q.answer) + " — " + esc(keyText(q)) + "</b>";
    rv.appendChild(a);
    if (opts.allowRetry !== false) {
      var ag = el("button", "btn sm", picked == null ? "Hide again" : "Try it again");
      ag.addEventListener("click", function(){
        if (picked != null) { delete S.answers[q.id]; save(); }
        n.replaceWith(card(q, {picked:null, label:opts.label}));
        drawStrip(); railHTML(document.getElementById("rail-study"));
      });
      rv.appendChild(ag);
    }
    n.appendChild(rv);

    if (q.note) {
      var bn = el("div", "bnote");
      bn.innerHTML = '<span class="lab">BIOS note</span>' + rich(q.note);
      n.appendChild(bn);
    }
  }
  return n;
}
function keyText(q){
  for (var i = 0; i < q.options.length; i++) if (q.options[i][0] === q.answer) return q.options[i][1];
  return "";
}
function pick(q, letter){
  S.answers[q.id] = letter; save();
  var old = document.getElementById("card-" + q.id);
  if (old) old.replaceWith(card(q));
  drawStrip(); railHTML(document.getElementById("rail-study")); buildChips(); drawQuick();
}

/* ── study list ────────────────────────────────────────── */
function drawList(){
  var box = document.getElementById("list"); box.innerHTML = "";
  var seen = {}, count = 0;
  QS.forEach(function(q){
    if (!match(q)) return;
    count++;
    if (!seen[q.paper]) {
      seen[q.paper] = 1;
      var p = PBY[q.paper];
      var g = el("div", "gh");
      g.appendChild(el("h3", null, p.title));
      g.appendChild(el("span", "gd", p.full));
      g.appendChild(el("span", "gc", p.part === "theory" ? "Theory" : "Practical"));
      box.appendChild(g);
    }
    box.appendChild(card(q));
  });
  if (!count) box.appendChild(el("div", "empty", "Nothing matches those filters. Clear the search or pick another topic."));
}

/* ── quiz ──────────────────────────────────────────────── */
var Z = null;
function startQuiz(ids, label, shuffle){
  if (!ids || !ids.length) return;
  var list = ids.slice();
  if (shuffle) for (var i = list.length - 1; i > 0; i--) {
    var j = Math.floor(Math.random() * (i + 1)), t = list[i]; list[i] = list[j]; list[j] = t; }
  Z = {ids:list, i:0, picked:{}, label:label || "Quiz", t0:Date.now(), done:false};
  go("quiz"); drawQuiz();
}
function drawQuiz(){
  var host = document.getElementById("quiz"); host.innerHTML = "";
  if (!Z) {
    var e = el("div", "card");
    e.appendChild(el("h2", null, "Pick a set to sit"));
    e.appendChild(el("p", "sum", "Choose a paper on the overview, or start one of these."));
    var r = el("div", "row"); r.style.marginTop = "16px";
    [["Theory · 60", "theory"], ["Practical · 17", "practical"], ["Everything · 77", "all"]].forEach(function(x){
      var b = el("button", "btn" + (x[1] === "theory" ? " pri" : ""), x[0]);
      b.addEventListener("click", function(){ startSet(x[1]); }); r.appendChild(b); });
    var w = wrongIds();
    if (w.length) { var b2 = el("button", "btn", "Retry wrong answers · " + w.length);
      b2.addEventListener("click", function(){ startQuiz(w, "Wrong answers"); }); r.appendChild(b2); }
    e.appendChild(r); host.appendChild(e); return;
  }
  if (Z.done) { drawResults(host); return; }

  var id = Z.ids[Z.i], q = QBY[id];
  var answered = Object.keys(Z.picked).length;
  var right = 0, wrong = 0;
  Z.ids.forEach(function(x){ var p = Z.picked[x];
    if (p != null) { if (p === QBY[x].answer) right++; else wrong++; } });

  var bar = el("div", "qbar");
  bar.appendChild(el("span", "title", Z.label));
  var sc = el("div", "sc");
  var g1 = el("span", "g", "✓ " + right), b1 = el("span", "b", "✕ " + wrong);
  sc.appendChild(g1); sc.appendChild(b1); bar.appendChild(sc);
  bar.appendChild(el("span", null, (Z.i + 1) + " / " + Z.ids.length));
  host.appendChild(bar);

  var tr = el("div", "track"), fl = el("div", "fill");
  fl.style.width = (answered / Z.ids.length * 100) + "%"; tr.appendChild(fl); host.appendChild(tr);

  var picked = Z.picked[id];
  host.appendChild(card(q, {
    picked: picked === undefined ? null : picked,
    label: "Q" + (Z.i + 1),
    allowRetry: false,
    onPick: function(letter){
      Z.picked[id] = letter; S.answers[id] = letter; save();
      drawQuiz(); drawStrip();
    }
  }));

  var nav = el("div", "row qnav");
  var prev = el("button", "btn sm", "← Previous");
  prev.disabled = Z.i === 0;
  prev.addEventListener("click", function(){ if (Z.i > 0) { Z.i--; drawQuiz(); } });
  nav.appendChild(prev);
  var last = Z.i === Z.ids.length - 1;
  var next = el("button", "btn sm" + (picked != null ? " pri" : ""), last ? "See the result →" : "Next →");
  next.addEventListener("click", function(){
    if (last) { Z.done = true; drawQuiz(); window.scrollTo({top:0, behavior:"smooth"}); }
    else { Z.i++; drawQuiz(); } });
  nav.appendChild(next);
  var skip = el("button", "btn sm", "Quit");
  skip.addEventListener("click", function(){ Z = null; go("home"); });
  nav.appendChild(skip);
  nav.style.marginTop = "4px";
  host.appendChild(nav);

  var h = el("div", "hint keyhint");
  h.innerHTML = 'Keys: <span class="kbd">A</span>–<span class="kbd">E</span> answer · ' +
    '<span class="kbd">→</span> next · <span class="kbd">←</span> back · <span class="kbd">S</span> star';
  host.appendChild(h);
  host.appendChild(el("div", "hint swipehint", "Swipe left or right to move between questions."));
}
function startSet(kind){
  var ids = QS.filter(function(q){
    return kind === "all" || PBY[q.paper].part === kind; }).map(function(q){ return q.id; });
  startQuiz(ids, kind === "all" ? "All 77 questions" : kind === "theory" ? "Theory" : "Practical");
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
  txt.appendChild(el("h2", null, Z.label + " — " + right.length + " of " + graded + " right"));
  txt.appendChild(el("p", "sum", wrong.length + " wrong" +
    (skipped.length ? ", " + skipped.length + " left blank" : "") + " · about " + mins + " min"));
  big.appendChild(txt);
  r.appendChild(big);

  var tb = el("div", "bars");
  var byTopic = {};
  Z.ids.forEach(function(id){ var q = QBY[id], pk = Z.picked[id];
    if (pk == null) return;
    byTopic[q.topic] = byTopic[q.topic] || {r:0, n:0};
    byTopic[q.topic].n++; if (pk === q.answer) byTopic[q.topic].r++; });
  TORDER.forEach(function(t){
    if (!byTopic[t]) return;
    var a = Math.round(byTopic[t].r / byTopic[t].n * 100);
    var b = el("div", "bar");
    b.appendChild(el("span", "bn", t === "Behcet" ? "Behçet" : t === "Sjogren" ? "Sjögren" : t));
    var tr = el("span", "bt"), fl = el("span", "bf" + (a < 50 ? " low" : a < 75 ? " warn" : ""));
    fl.style.width = a + "%"; if (!a) fl.style.minWidth = "0"; tr.appendChild(fl); b.appendChild(tr);
    b.appendChild(el("span", "bv", a + "% · " + byTopic[t].r + "/" + byTopic[t].n));
    tb.appendChild(b);
  });
  if (tb.children.length) r.appendChild(tb);

  var row = el("div", "row");
  var rw = el("button", "btn pri", "Retry the " + wrong.length + " wrong");
  rw.disabled = wrong.length === 0;
  rw.addEventListener("click", function(){
    wrong.forEach(function(id){ delete S.answers[id]; }); save();
    startQuiz(wrong, "Wrong answers, second pass"); window.scrollTo({top:0});
  });
  row.appendChild(rw);
  if (skipped.length) {
    var sk = el("button", "btn", "Do the " + skipped.length + " blank");
    sk.addEventListener("click", function(){ startQuiz(skipped, "Skipped"); });
    row.appendChild(sk);
  }
  var ag = el("button", "btn", "Sit the whole set again");
  ag.addEventListener("click", function(){
    Z.ids.forEach(function(id){ delete S.answers[id]; }); save();
    startQuiz(Z.ids, Z.label); window.scrollTo({top:0});
  });
  row.appendChild(ag);
  var rev = el("button", "btn", "Review every answer");
  rev.addEventListener("click", function(){
    F.paper = "all"; F.topic = "all"; F.state = "all"; F.text = "";
    document.getElementById("q").value = ""; buildChips(); drawList(); go("study");
    var first = document.getElementById("card-" + (wrong[0] || Z.ids[0]));
    if (first) first.scrollIntoView({behavior:"smooth", block:"center"});
  });
  row.appendChild(rev);
  var hm = el("button", "btn", "Back to the papers");
  hm.addEventListener("click", function(){ Z = null; go("home"); });
  row.appendChild(hm);
  r.appendChild(row);
  host.appendChild(r);

  if (wrong.length) {
    var h = el("div", "sect-h");
    h.appendChild(el("h2", null, "What you missed"));
    h.appendChild(el("span", "c", wrong.length + " question" + (wrong.length > 1 ? "s" : "")));
    host.appendChild(h);
    var ql = el("div", "qlist");
    wrong.forEach(function(id){ ql.appendChild(card(QBY[id], {picked:Z.picked[id], allowRetry:false})); });
    host.appendChild(ql);
  }
}

/* ── routing ───────────────────────────────────────────── */
var VIEWS = ["home", "study", "quiz"];
function go(v){
  if (VIEWS.indexOf(v) === -1) v = "home";
  VIEWS.forEach(function(x){ document.getElementById("v-" + x).hidden = x !== v; });
  ["tabs", "bbar"].forEach(function(id){
    [].forEach.call(document.getElementById(id).children, function(b){
      b.setAttribute("aria-current", b.dataset.view === v ? "true" : "false"); }); });
  if (location.hash.slice(1) !== v) history.replaceState(null, "", "#" + v);
  if (v === "study") { buildChips(); drawQuick(); drawList(); railHTML(document.getElementById("rail-study")); }
  if (v === "home") { drawPapers(); railHTML(document.getElementById("rail-home")); }
  if (v === "quiz") drawQuiz();
  drawStrip();
}
function redraw(){
  drawStrip(); buildChips();
  if (!document.getElementById("v-study").hidden) { drawQuick(); drawList(); railHTML(document.getElementById("rail-study")); }
  if (!document.getElementById("v-home").hidden) { drawPapers(); railHTML(document.getElementById("rail-home")); }
  if (!document.getElementById("v-quiz").hidden) drawQuiz();
}
[].forEach.call(document.getElementById("tabs").children, function(b){
  b.addEventListener("click", function(){ go(b.dataset.view); }); });
[].forEach.call(document.getElementById("bbar").children, function(b){
  b.addEventListener("click", function(){ go(b.dataset.view); window.scrollTo({top:0}); }); });

/* swipe between quiz questions on a touch screen */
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
    if (dx < 0) { if (Z.i < Z.ids.length - 1) { Z.i++; drawQuiz(); }
                  else { Z.done = true; drawQuiz(); window.scrollTo({top:0}); } }
    else if (Z.i > 0) { Z.i--; drawQuiz(); }
  }, {passive:true});
})();
document.querySelectorAll("[data-start]").forEach(function(b){
  b.addEventListener("click", function(){ startSet(b.dataset.start); }); });
document.querySelectorAll("[data-go]").forEach(function(b){
  b.addEventListener("click", function(){ go(b.dataset.go); }); });
window.addEventListener("hashchange", function(){ go(location.hash.slice(1) || "home"); });

var qin = document.getElementById("q");
qin.addEventListener("input", function(){ F.text = qin.value.trim().toLowerCase(); drawList(); });

document.addEventListener("keydown", function(e){
  var tag = (e.target.tagName || "").toLowerCase();
  if (tag === "input" || tag === "textarea") { if (e.key === "Escape") e.target.blur(); return; }
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  if (e.key === "/") { e.preventDefault(); go("study"); qin.focus(); return; }
  if (document.getElementById("v-quiz").hidden || !Z || Z.done) return;
  var id = Z.ids[Z.i], q = QBY[id];
  var k = e.key.toUpperCase();
  if (/^[A-E]$/.test(k) || /^[1-5]$/.test(k)) {
    var letter = /^[1-5]$/.test(k) ? "ABCDE"[parseInt(k, 10) - 1] : k;
    if (Z.picked[id] == null && q.options.some(function(o){ return o[0] === letter; })) {
      e.preventDefault(); Z.picked[id] = letter; S.answers[id] = letter; save(); drawQuiz(); drawStrip();
    }
    return;
  }
  if (e.key === "ArrowRight" || e.key === "Enter") { e.preventDefault();
    if (Z.i === Z.ids.length - 1) { Z.done = true; drawQuiz(); window.scrollTo({top:0}); }
    else { Z.i++; drawQuiz(); } return; }
  if (e.key === "ArrowLeft") { e.preventDefault(); if (Z.i > 0) { Z.i--; drawQuiz(); } return; }
  if (k === "S") { e.preventDefault();
    if (S.starred[id]) delete S.starred[id]; else S.starred[id] = 1; save(); drawQuiz(); drawStrip(); }
});

go(location.hash.slice(1) || "home");
})();
</script>
```
