import { readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import * as k from "/root/.claude/skills/anatomy/kit/iso-kit.mjs";
import { kitScript } from "/root/.claude/skills/anatomy/scripts/inline-kit.mjs";
import * as M from "./model.mjs";

const HERE = dirname(fileURLToPath(import.meta.url));
const theme = process.argv.includes("--light") ? "light" : "dark";
const WIDTH = 760;
const HEIGHT = 500;

// ───────────────────────── العالم ─────────────────────────
const PLATE = { x: -176, y: -120, w: 352, d: 234, r: 9 };
const PLATE_H = 12;
const FOOT_H = 5;
const W = 9; // عرض القناة
const DUCT_H = 8;
const ELBOW = 11;

const RX = -95, LX = 95; // مركزا القلب الأيمن والأيسر
const YA = -60, YV = 24; // صف الأذينين وصف البطينين
const HV = 24, HA = 17; // نصف عرض قاعدة البطين والأذين
const LUNG = { x: -30, y: YA - 16, w: 60, d: 32, r: 6 };
const LUNG_H = 20;
const BODY = { x: -30, y: 62, w: 60, d: 24, r: 5 };
const BODY_H = 16;
const CTRL = { x: -26, y: -112, w: 52, d: 22, r: 3 };
const CTRL_H = 14;
const VALVE = 20, VALVE_H = 12;

const P = k.fitProjection(
  [
    ...k.boxCorners(PLATE, -PLATE_H - FOOT_H, 0),
    [RX - 20, YV - 20, 112], [RX + 20, YV + 20, 112], [LX - 20, YV - 20, 112], [LX + 20, YV + 20, 112],
    [RX, YA, 90], [LX, YA, 90],
  ],
  WIDTH,
  HEIGHT,
  { pad: 22, azimuth: 42 },
);
const at = (point) => k.iso(point, P);
const S = (paths, style) => k.solidSvg(paths, style);
const L = (d, style) => k.lineSvg(d, style);
const D = (points, style) => k.dotsSvg(points, style);
const depth = (x, y, z = 0) => k.depthOf([x, y, z], P);
const byDepth = (points) => [...points].sort((a, b) => depth(a[0], a[1]) - depth(b[0], b[1]));
const grp = (name, inner, extra = "") => `<g data-name="${name}"${extra}>${inner}</g>`;

const items = []; // { key, svg }
const put = (cx, cy, svg, bias = 0) => items.push({ key: depth(cx, cy) + bias, svg });

// ───────────────────────── القاعدة ─────────────────────────
function plate() {
  const out = [`<path class="iso-halo" d="${k.haloOf(PLATE, -PLATE_H - FOOT_H, PLATE_H, P)}"/>`];
  const feet = [...k.corners(PLATE, 26), [0, PLATE.y + 26], [0, PLATE.y + PLATE.d - 26]];
  for (const [x, y] of byDepth(feet)) {
    out.push(S(k.cylinder(x, y, 7, -PLATE_H - FOOT_H, 1.6, P, 28), { tone: "lo" }));
    out.push(S(k.cylinder(x, y, 5.4, -PLATE_H - FOOT_H + 1.6, FOOT_H - 1.6, P, 28), { tone: "mid" }));
  }
  out.push(S(k.slabOf(PLATE, -PLATE_H, PLATE_H, P, 8, 1.6), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(PLATE, 5), 0, P), { tone: "lo" }));
  const screws = k.corners(PLATE, 10);
  out.push(L(screws.map(([x, y]) => k.ring(x, y, 2.2, 0, P, 16)).join(""), { tone: "lo" }));
  out.push(D(screws.map(([x, y]) => at([x, y, 0])), { size: 0.5 }));
  // مسطرة على الحافة الأمامية
  const strip = { x: -150, y: PLATE.y + PLATE.d - 17, w: 300, d: 7, r: 1 };
  out.push(S(k.slabOf(strip, 0, 0.6, P, 3), { tone: "lo", crease: "none" }));
  const ticks = k.topTicks(strip.x + 4, strip.x + strip.w - 4, 4, 5, strip.y + 0.8, 0.6, [2, 3.6], P);
  out.push(L(ticks.minor, { tone: "lo" }), L(ticks.major, { tone: "mid" }));
  out.push(D([at([strip.x + 2, strip.y + 3.5, 0.6]), at([strip.x + strip.w - 2, strip.y + 3.5, 0.6])], { size: 0.45 }));
  // لوحة صغيرة على الزاوية الخلفية اليمنى
  const tag = { x: 112, y: -108, w: 50, d: 16, r: 2 };
  out.push(S(k.slabOf(tag, 0, 0.8, P, 4), { tone: "lo", crease: "none" }));
  out.push(L(k.planOutline(k.insetPlan(tag, 1.6), 0.8, P), { tone: "faint" }));
  [[6, 7, 26], [6, 10, 18], [6, 13, 32]].forEach(([dx, dy, len]) => {
    out.push(L(k.lineOnTop([tag.x + dx, tag.y + dy - 3], [tag.x + dx + len, tag.y + dy - 3], 0.8, P), { tone: "lo", free: true }));
  });
  out.push(D([at([tag.x + 3, tag.y + 3, 0.8]), at([tag.x + tag.w - 3, tag.y + tag.d - 3, 0.8])], { size: 0.4 }));
  return out.join("");
}

// ───────────────────────── القنوات (الأوعية) ─────────────────────────
// كل ممر: نقاط مستقيمة متعامدة. الأطراف تلامس كتلاً، والزوايا فيها كوع مربع.
function duct(points, { name, tone, gaps = [] }) {
  const flowStyle = { tone, flow: true, free: false };
  const stepAlong = (a, b) => [Math.sign(b[0] - a[0]), Math.sign(b[1] - a[1])];
  const pieces = (x0, y0, x1, y1) => {
    // قطعة مستقيمة بين نقطتين؛ تُقسم إلى أجزاء قصيرة وتتجاوز مواضع الصمامات
    const axisX = y0 === y1;
    const from = axisX ? x0 : y0, to = axisX ? x1 : y1;
    const sign = Math.sign(to - from);
    const fixed = axisX ? y0 : x0;
    let spans = [[Math.min(from, to), Math.max(from, to)]];
    for (const g of gaps) {
      if ((axisX ? g.y : g.x) !== fixed) continue;
      const lo = (axisX ? g.x : g.y) - VALVE / 2, hi = (axisX ? g.x : g.y) + VALVE / 2;
      spans = spans.flatMap(([a, b]) => (hi <= a || lo >= b ? [[a, b]] : [[a, Math.min(b, lo)], [Math.max(a, hi), b]].filter(([p, q]) => q - p > 0.01)));
    }
    const out = [];
    for (const [a, b] of spans) {
      const n = Math.max(1, Math.ceil((b - a) / 44));
      for (let i = 0; i < n; i++) {
        const lo = a + ((b - a) * i) / n, hi = a + ((b - a) * (i + 1)) / n;
        out.push([lo, hi]);
      }
    }
    return out.map(([lo, hi]) => {
      const plan = axisX ? { x: lo, y: fixed - W / 2, w: hi - lo, d: W, r: 1.2 } : { x: fixed - W / 2, y: lo, w: W, d: hi - lo, r: 1.2 };
      const a = axisX ? [sign > 0 ? lo : hi, fixed] : [fixed, sign > 0 ? lo : hi];
      const b = axisX ? [sign > 0 ? hi : lo, fixed] : [fixed, sign > 0 ? hi : lo];
      return { plan, a, b, centre: [plan.x + plan.w / 2, plan.y + plan.d / 2] };
    });
  };
  const trims = points.map((_, i) => (i === 0 || i === points.length - 1 ? 0 : ELBOW / 2));
  for (let i = 0; i < points.length - 1; i++) {
    const [ax, ay] = points[i], [bx, by] = points[i + 1];
    const [sx, sy] = stepAlong(points[i], points[i + 1]);
    const x0 = ax + sx * trims[i], y0 = ay + sy * trims[i];
    const x1 = bx - sx * trims[i + 1], y1 = by - sy * trims[i + 1];
    for (const piece of pieces(x0, y0, x1, y1)) {
      const svg = S(k.slabOf(piece.plan, 0, DUCT_H, P, 3, 0.4), { tone: "mid" }) + L(k.lineOnTop(piece.a, piece.b, DUCT_H, P), flowStyle);
      put(piece.centre[0], piece.centre[1], grp(name, svg));
    }
  }
  for (let i = 1; i < points.length - 1; i++) {
    const [cx, cy] = points[i];
    const inDir = stepAlong(points[i - 1], points[i]);
    const outDir = stepAlong(points[i], points[i + 1]);
    const plan = { x: cx - ELBOW / 2, y: cy - ELBOW / 2, w: ELBOW, d: ELBOW, r: 2.4 };
    const a = [cx - inDir[0] * ELBOW / 2, cy - inDir[1] * ELBOW / 2];
    const b = [cx + outDir[0] * ELBOW / 2, cy + outDir[1] * ELBOW / 2];
    const svg =
      S(k.slabOf(plan, 0, DUCT_H, P, 4, 0.4), { tone: "mid" }) +
      L(k.onTop([a, [cx, cy], b], DUCT_H, P), flowStyle);
    put(cx, cy, grp(name, svg));
  }
}

// ───────────────────────── الصمامات ─────────────────────────
const VALVES = [
  { id: "tv", cx: RX, cy: (YA + HA + YV - HV) / 2, axis: "y", dir: 1, kind: "av", tone: "blue" },
  { id: "pv", cx: -52, cy: YV, axis: "x", dir: 1, kind: "out", tone: "blue" },
  { id: "mv", cx: LX, cy: (YA + HA + YV - HV) / 2, axis: "y", dir: 1, kind: "av", tone: "red" },
  { id: "av", cx: 137, cy: YV, axis: "x", dir: 1, kind: "out", tone: "red" },
];
const CAP_Z = 24, STEM_FROM = 19, LIFT = 6;

function valve(v) {
  const plan = { x: v.cx - VALVE / 2, y: v.cy - VALVE / 2, w: VALVE, d: VALVE, r: 3 };
  const out = [`<path class="iso-halo" d="${k.haloOf(plan, 0, VALVE_H, P)}" style="filter:blur(3px)"/>`];
  out.push(S(k.slabOf(plan, 0, VALVE_H, P, 5, 0.6), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(plan, 2.2), VALVE_H, P, 4), { tone: "faint" }));
  const bolts = k.corners(plan, 3.2).map(([x, y]) => at([x, y, VALVE_H]));
  out.push(D(bolts, { size: 0.42 }));
  // سهمان صغيران يدلان على اتجاه الجريان
  const along = v.axis === "x" ? [v.dir, 0] : [0, v.dir];
  const across = v.axis === "x" ? [0, 1] : [1, 0];
  for (const side of [-1, 1]) {
    const tip = [v.cx + along[0] * (side * 8 + 1.6), v.cy + along[1] * (side * 8 + 1.6)];
    const armA = [tip[0] - along[0] * 3 + across[0] * 2.4, tip[1] - along[1] * 3 + across[1] * 2.4];
    const armB = [tip[0] - along[0] * 3 - across[0] * 2.4, tip[1] - along[1] * 3 - across[1] * 2.4];
    out.push(L(k.onTop([armA, tip, armB], VALVE_H, P), { tone: "lo", free: true }));
  }
  out.push(S(k.cylinder(v.cx, v.cy, 6.4, VALVE_H, 5, P, 28, 0.4), { tone: "mid" }));
  out.push(L(k.sideArc(v.cx, v.cy, 6.4, VALVE_H + 2.5, P, 14), { tone: "faint" }));
  out.push(S(k.cylinder(v.cx, v.cy, 3.3, VALVE_H + 5, STEM_FROM - VALVE_H - 5, P, 20), { tone: "hi", crease: "none" }));
  out.push(`<g data-stem="${v.id}">${stemSvg(v, 0)}</g>`);
  out.push(`<g data-cap="${v.id}" transform="${k.translateAlong(P, [0, 0, 0])}">${capSvg(v)}</g>`);
  return grp(v.id, out.join(""));
}
const stemSvg = (v, lift) => S(k.cylinder(v.cx, v.cy, 1.1, STEM_FROM, CAP_Z - STEM_FROM + lift, P, 12), { tone: "hi", crease: "none", lit: true });
const capSvg = (v) =>
  S(k.cylinder(v.cx, v.cy, 4.8, CAP_Z, 2.2, P, 24, 0.3), { tone: "hi", lit: true }) +
  L(k.ring(v.cx, v.cy, 2.6, CAP_Z + 2.2, P, 16), { tone: "lo" });

// ───────────────────────── المحاقن (الحجرات) ─────────────────────────
const SYRINGES = {
  rv: { name: "rv", cx: RX, cy: YV, half: HV, barrel: [14, 36, 15, 60, 13.5], flange: [16.5, 60, 3.5], boss: [5.5, 63.5, 4.5], rodR: 2.4, plateR: 10, perMl: 0.22, vMax: 150, get: (p) => M.ventricle(p) },
  lv: { name: "lv", cx: LX, cy: YV, half: HV, barrel: [14, 42, 17.5, 60, 13.5], flange: [16.5, 60, 3.5], boss: [5.5, 63.5, 4.5], rodR: 2.4, plateR: 10, perMl: 0.22, vMax: 150, get: (p) => M.ventricle(p) },
  ra: { name: "ra", cx: RX, cy: YA, half: HA, barrel: [14, 30, 11.5, 44, 9.5], flange: [12, 44, 3.5], boss: [4, 47.5, 3.5], rodR: 1.8, plateR: 7, perMl: 0.5, vMax: 80, get: (p) => M.atrium(p) },
  la: { name: "la", cx: LX, cy: YA, half: HA, barrel: [14, 30, 11.5, 44, 9.5], flange: [12, 44, 3.5], boss: [4, 47.5, 3.5], rodR: 1.8, plateR: 7, perMl: 0.5, vMax: 80, get: (p) => M.atrium(p) },
};
for (const s of Object.values(SYRINGES)) {
  s.bossTop = s.boss[1] + s.boss[2];
  s.plateZ0 = s.bossTop + (s.name === "ra" || s.name === "la" ? 3 : 4);
  s.pillarX = s.cx + s.half - (s.name === "ra" || s.name === "la" ? 3.6 : 4.4);
}

const rodSvg = (s, ml) => S(k.cylinder(s.cx, s.cy, s.rodR, s.bossTop, s.plateZ0 + ml * s.perMl - s.bossTop, P, 16), { tone: "hi", crease: "none", lit: true });

function syringe(s) {
  const out = [];
  const plan = { x: s.cx - s.half, y: s.cy - s.half, w: s.half * 2, d: s.half * 2, r: 5 };
  out.push(`<path class="iso-halo" d="${k.haloOf(plan, 0, 14, P)}"/>`);
  out.push(S(k.slabOf(plan, 0, 14, P, 8, 0.8), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(plan, 3), 14, P), { tone: "faint" }));
  out.push(D(k.corners(plan, 4.2).map(([x, y]) => at([x, y, 14])), { size: 0.45 }));
  // بدن المحقنة: قاعدة سميكة هي جدار العضلة ثم أسطوانة أرفع
  const [z0, midTop, rLow, top, rHigh] = s.barrel;
  out.push(S(k.cylinder(s.cx, s.cy, rLow, z0, midTop - z0, P, 44, 0.5), { tone: "hi" }));
  out.push(L(k.sideArc(s.cx, s.cy, rLow, z0 + 4, P, 24), { tone: "faint" }));
  out.push(S(k.cylinder(s.cx, s.cy, rHigh, midTop, top - midTop, P, 40), { tone: "hi", crease: "none" }));
  out.push(L(k.sideArc(s.cx, s.cy, rHigh, (midTop + top) / 2, P, 20), { tone: "faint" }));
  const [fr, fz, fh] = s.flange;
  out.push(S(k.cylinder(s.cx, s.cy, fr, fz, fh, P, 40, 0.5), { tone: "mid" }));
  out.push(L(k.ring(s.cx, s.cy, fr - 2.4, fz + fh, P, 36), { tone: "lo" }));
  const bolts = Array.from({ length: 6 }, (_, i) => [s.cx + Math.cos((i / 6) * Math.PI * 2 + 0.3) * (fr - 1.2), s.cy + Math.sin((i / 6) * Math.PI * 2 + 0.3) * (fr - 1.2)]);
  out.push(D(bolts.map(([x, y]) => at([x, y, fz + fh])), { size: 0.4 }));
  const [br, bz, bh] = s.boss;
  out.push(S(k.cylinder(s.cx, s.cy, br, bz, bh, P, 24), { tone: "mid" }));
  out.push(L(k.ring(s.cx, s.cy, br - 1.4, bz + bh, P, 20), { tone: "lo" }));
  const ml0 = s.get(0.3);
  out.push(`<g data-rod="${s.name}">${rodSvg(s, ml0)}</g>`);
  // المكبس: قرص على قضيب، وذراع صغيرة تقرأ الحجم على المسطرة
  const tab = { x: s.cx + s.plateR - 2, y: s.cy - 1.6, w: s.pillarX - (s.cx + s.plateR - 2), d: 3.2, r: 0.6 };
  const plateSvg =
    S(k.slabOf(tab, s.plateZ0, 2.4, P, 3, 0.3), { tone: "hi" }) +
    S(k.cylinder(s.cx, s.cy, s.plateR, s.plateZ0, 3, P, 36, 0.4), { tone: "hi" }) +
    L(k.knurl(s.cx, s.cy, s.plateR, s.plateZ0, s.plateZ0 + 3, 28, P, 0.3), { tone: "lo" }) +
    L(k.ring(s.cx, s.cy, s.plateR - 2, s.plateZ0 + 3, P, 28), { tone: "lo" }) +
    D([at([s.cx, s.cy, s.plateZ0 + 3])], { size: 0.5, tone: "hi" });
  out.push(`<g data-plate="${s.name}" transform="${k.translateAlong(P, [0, 0, ml0 * s.perMl])}">${plateSvg}</g>`);
  // عمود المسطرة (مليلتر)
  const pillar = { x: s.pillarX, y: s.cy - 3, w: 4, d: 6, r: 0.6 };
  const top0 = s.plateZ0 + s.vMax * s.perMl + 4;
  out.push(S(k.slabOf(pillar, 14, top0 - 14, P, 3, 0.4), { tone: "mid" }));
  const face = pillar.y + pillar.d, left = pillar.x;
  const minor = [], major = [];
  for (let ml = 0; ml <= s.vMax; ml += 10) {
    const z = s.plateZ0 + ml * s.perMl;
    const big = ml % 50 === 0;
    (big ? major : minor).push(k.segment([left, face, z], [left + (big ? 2.8 : 1.5), face, z], P));
  }
  out.push(L(minor.join(""), { tone: "lo" }), L(major.join(""), { tone: "hi" }));
  out.push(D([at([pillar.x + 2, face, top0 - 1.6])], { size: 0.4 }));
  return grp(s.name, out.join(""));
}

// ───────────────────────── الرئتان والجسم وناظمة النبض ─────────────────────────
function lungs() {
  const out = [`<path class="iso-halo" d="${k.haloOf(LUNG, 0, LUNG_H, P)}"/>`];
  out.push(S(k.slabOf(LUNG, 0, LUNG_H, P, 8, 0.8), { tone: "mid" }));
  const inner = k.insetPlan(LUNG, 3);
  out.push(L(k.planOutline(inner, LUNG_H, P, 6), { tone: "faint" }));
  // شق في المنتصف يفصل الفصين، وأخاديد مغلقة تمثل الحويصلات
  const cx = LUNG.x + LUNG.w / 2;
  out.push(S(k.slabOf({ x: cx - 1.2, y: LUNG.y + 6, w: 2.4, d: LUNG.d - 12, r: 1.1 }, LUNG_H, 0.5, P, 3), { tone: "lo", crease: "none" }));
  for (const side of [-1, 1]) {
    for (let i = 0; i < 4; i++) {
      const slot = { x: cx + side * (6 + i * 5.2) - (side > 0 ? 0 : 2.4), y: LUNG.y + 6, w: 2.4, d: LUNG.d - 12, r: 1.1 };
      out.push(L(k.planOutline(slot, LUNG_H, P, 3), { tone: "lo" }));
    }
  }
  out.push(D(k.corners(LUNG, 4).map(([x, y]) => at([x, y, LUNG_H])), { size: 0.45 }));
  return grp("lungs", out.join(""));
}

function body() {
  const out = [`<path class="iso-halo" d="${k.haloOf(BODY, 0, BODY_H, P)}"/>`];
  out.push(S(k.slabOf(BODY, 0, BODY_H, P, 8, 0.8), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(BODY, 3), BODY_H, P, 5), { tone: "faint" }));
  for (let i = 0; i < 6; i++) {
    const slot = { x: BODY.x + 8 + i * 8.2, y: BODY.y + 6, w: 3.2, d: BODY.d - 12, r: 1.3 };
    out.push(L(k.planOutline(slot, BODY_H, P, 3), { tone: "lo" }));
  }
  out.push(D(k.corners(BODY, 4).map(([x, y]) => at([x, y, BODY_H])), { size: 0.45 }));
  return grp("body", out.join(""));
}

const DIAL = [CTRL.x + 16, CTRL.y + CTRL.d / 2];
const DIAL_R = 8.6, DIAL_Z = CTRL_H + 3;
const needleAt = (phase) => {
  const a = phase * Math.PI * 2;
  return k.lineOnTop([DIAL[0] - Math.sin(a) * 2.6, DIAL[1] + Math.cos(a) * 2.6], [DIAL[0] + Math.sin(a) * DIAL_R, DIAL[1] - Math.cos(a) * DIAL_R], DIAL_Z + 0.2, P);
};
function controller() {
  const out = [`<path class="iso-halo" d="${k.haloOf(CTRL, 0, CTRL_H, P)}"/>`];
  out.push(S(k.slabOf(CTRL, 0, CTRL_H, P, 5, 0.7), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(CTRL, 2.4), CTRL_H, P, 4), { tone: "faint" }));
  out.push(D(k.corners(CTRL, 3.6).map(([x, y]) => at([x, y, CTRL_H])), { size: 0.4 }));
  const [dx, dy] = DIAL;
  out.push(S(k.cylinder(dx, dy, DIAL_R, CTRL_H, 3, P, 40, 0.5), { tone: "hi" }));
  const ticks = k.radialTicks(dx, dy, DIAL_R, 40, 10, DIAL_Z, [1.1, 2.4], P);
  out.push(L(ticks.minor, { tone: "lo" }), L(ticks.major, { tone: "mid" }));
  out.push(L(k.ring(dx, dy, 1.5, DIAL_Z, P, 12), { tone: "mid" }));
  out.push(`<path data-needle class="iso-line" data-tone="lit" data-free="start" d="${needleAt(0.3)}" style="stroke-width:1.1"/>`);
  // مفتاح دوّار صغير وصف من الثقوب
  const knob = [CTRL.x + CTRL.w - 12, CTRL.y + CTRL.d / 2];
  out.push(S(k.cylinder(knob[0], knob[1], 4.6, CTRL_H, 3.2, P, 24), { tone: "mid" }));
  out.push(L(k.knurl(knob[0], knob[1], 4.6, CTRL_H, CTRL_H + 3.2, 20, P, 0.3), { tone: "lo" }));
  out.push(L(k.lineOnTop([knob[0] - 4.6, knob[1]], [knob[0] + 4.6, knob[1]], CTRL_H + 3.2, P), { tone: "hi" }));
  return grp("pace", out.join(""));
}

// ───────────────────────── التجميع والترتيب ─────────────────────────
const pointsFlow = {
  vc: [[BODY.x, 74], [-160, 74], [-160, YA], [RX - HA, YA]],
  rr: [[RX, YA + HA], [RX, YV - HV]],
  pa: [[RX + HV, YV], [0, YV], [0, LUNG.y + LUNG.d]],
  pvn: [[LUNG.x + LUNG.w, YA], [LX - HA, YA]],
  ll: [[LX, YA + HA], [LX, YV - HV]],
  ao: [[LX + HV, YV], [160, YV], [160, 74], [BODY.x + BODY.w, 74]],
};
duct(pointsFlow.vc, { name: "vc", tone: "blue" });
duct(pointsFlow.rr, { name: "tv-duct", tone: "blue", gaps: [VALVES[0]] });
duct(pointsFlow.pa, { name: "pa", tone: "blue", gaps: [VALVES[1]] });
duct(pointsFlow.pvn, { name: "pvn", tone: "red" });
duct(pointsFlow.ll, { name: "mv-duct", tone: "red", gaps: [VALVES[2]] });
duct(pointsFlow.ao, { name: "ao", tone: "red", gaps: [VALVES[3]] });
for (const v of VALVES) put(v.cx, v.cy, valve(v), 0.5);
for (const s of Object.values(SYRINGES)) put(s.cx, s.cy, syringe(s));
put(0, YA, lungs());
put(0, 74, body());
put(0, CTRL.y + CTRL.d / 2, controller());

// أسماء القنوات الوصلية تتبع صمامها حتى تضيء معه
const ordered = items.sort((a, b) => a.key - b.key).map((item) => item.svg);

const LABEL =
  "رسم تفاعلي مجسم لقلب على هيئة مضخة مزدوجة: أربع محاقن تمثل الحجرات الأربع، وأربعة صمامات ترتفع أغطيتها وتهبط، وأقنية تصل بين الرئتين والجسم.";

const svg = k.figureSvg({
  width: WIDTH,
  height: HEIGHT,
  label: LABEL,
  body: [plate(), ...ordered],
});

// ───────────────────────── الشرح العربي ─────────────────────────
const PARTS = [
  ["ra", "الأذين الأيمن", "يستقبل الدم الفقير بالأكسجين من الجسم"],
  ["rv", "البطين الأيمن", "يدفع الدم إلى الرئتين"],
  ["la", "الأذين الأيسر", "يستقبل الدم الغني بالأكسجين من الرئتين"],
  ["lv", "البطين الأيسر", "أقوى الحجرات: جداره أسمك ويدفع الدم إلى الجسم كله"],
  ["tv", "الصمام ثلاثي الشرفات", "بين الأذين الأيمن والبطين الأيمن"],
  ["pv", "الصمام الرئوي", "بين البطين الأيمن والشريان الرئوي"],
  ["mv", "الصمام التاجي (ذو الشرفتين)", "بين الأذين الأيسر والبطين الأيسر"],
  ["av", "الصمام الأبهري", "بين البطين الأيسر والأبهر"],
  ["vc", "الوريد الأجوف", "يعيد دم الجسم إلى الأذين الأيمن"],
  ["pa", "الشريان الرئوي", "يحمل الدم من البطين الأيمن إلى الرئتين"],
  ["pvn", "الأوردة الرئوية", "تعيد الدم المؤكسج من الرئتين إلى الأذين الأيسر"],
  ["ao", "الأبهر (الشريان الأورطي)", "أكبر شريان يوزع الدم على الجسم"],
  ["lungs", "الرئتان", "يتبادل فيهما الدم ثاني أكسيد الكربون بالأكسجين"],
  ["body", "الجسم", "تستهلك أنسجته الأكسجين ويعود الدم منها فقيرًا به"],
  ["pace", "ناظمة النبض (العقدة الجيبية الأذينية)", "تضبط إيقاع النبضة، والقرص يدور دورة كاملة في كل نبضة"],
];
const partList = PARTS.map(
  ([id, name, note], i) => `<li tabindex="0" data-for="${id}"><span class="hp-n">${i + 1}</span><span><b>${name}</b><small>${note}</small></span></li>`,
).join("");

const CSS = `
<style>
.hp-stage{outline:none;cursor:default}
.hp-stage:focus-visible{box-shadow:0 0 0 1px var(--anatomy-lit)}
.hp-stage [data-name]{transition:opacity .25s var(--anatomy-ease)}
.iso-plate-corner{letter-spacing:0!important;text-transform:none!important;font-family:"Noto Naskh Arabic","Segoe UI",Tahoma,system-ui,sans-serif!important;font-size:12px!important}
.iso-caption,.iso-key{font-family:"Noto Naskh Arabic","Segoe UI",Tahoma,system-ui,sans-serif}
.hp-parts{list-style:none;margin:18px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2px 28px;font:13px/1.7 "Noto Naskh Arabic","Segoe UI",Tahoma,system-ui,sans-serif;color:var(--anatomy-text)}
.hp-parts li{display:flex;gap:10px;align-items:baseline;padding:5px 8px;border-radius:2px;outline:none;cursor:default;transition:background .2s,color .2s}
.hp-parts li b{display:block;font-weight:600;color:var(--anatomy-strong)}
.hp-parts li small{display:block;font-size:12px;color:var(--anatomy-muted)}
.hp-parts li .hp-n{flex:none;width:20px;font:11px var(--anatomy-mono);color:var(--anatomy-muted);text-align:center}
.hp-parts li.on,.hp-parts li:focus-visible{background:color-mix(in srgb,var(--anatomy-lit) 8%,transparent)}
.hp-parts li.on b{color:var(--anatomy-lit)}
@media (max-width:620px){.hp-parts{grid-template-columns:1fr}}
</style>`;

const card = k.plateHtml({
  fig: "شكل 1",
  title: "القلب مضخة مزدوجة",
  hint: "مرّر على الأجزاء · المسافة توقف الحركة",
  readout: `${M.phaseName(0.3)} · ${Math.round(M.ventricle(0.3))} مل`,
  keys: [
    { mark: "lit", label: "القضيب والغطاء: ما يتحرك مع كل نبضة" },
    { mark: "blue", label: "دم فقير بالأكسجين" },
    { mark: "red", label: "دم غني بالأكسجين" },
  ],
  caption:
    "كل حجرة محقنة: سحب المكبس امتلاء ودفعه ضخ، وارتفاعه على المسطرة يقرأ الحجم بالمليلتر. يرتفع غطاء الصمام حين ينفتح، فلا يجري الدم إلا في اتجاه واحد. الحركة مبطأة نحو ثلاث مرات، والنبضة الحقيقية 72 في الدقيقة.",
  body: `<div class="iso-stage hp-stage" tabindex="0" role="group" aria-label="${LABEL}">${svg}</div>`,
});

const html = `${CSS}${card}<ol class="hp-parts" dir="rtl" aria-label="أسماء أجزاء القلب">${partList}</ol>`;

// ───────────────────────── الجزء الحي ─────────────────────────
const model = readFileSync(join(HERE, "model.mjs"), "utf8").replace(/^export /gm, "");
const live = `
${model}
const P = ${JSON.stringify(P)};
const SYR = ${JSON.stringify(Object.fromEntries(Object.entries(SYRINGES).map(([id, s]) => [id, { cx: s.cx, cy: s.cy, rodR: s.rodR, bossTop: s.bossTop, plateZ0: s.plateZ0, perMl: s.perMl }])))};
const VALVES = ${JSON.stringify(VALVES)};
const CAP_Z = ${CAP_Z}, STEM_FROM = ${STEM_FROM}, LIFT = ${LIFT};
const DIAL = ${JSON.stringify(DIAL)}, DIAL_R = ${DIAL_R}, DIAL_Z = ${DIAL_Z};
const SLOW = 3.2; // الحركة أبطأ من الحقيقة بنحو ثلاث مرات
const stage = document.querySelector(".hp-stage");
const svg = stage.querySelector("svg");
const readout = document.querySelector("[data-readout]");
readout.setAttribute("dir", "rtl");
const list = [...document.querySelectorAll(".hp-parts li")];
const still = matchMedia("(prefers-reduced-motion: reduce)");
const q = (sel) => svg.querySelector(sel);
const rods = Object.fromEntries(Object.keys(SYR).map((id) => [id, { rod: q('[data-rod="' + id + '"]'), plate: q('[data-plate="' + id + '"]') }]));
const valves = VALVES.map((v) => ({ v, stem: q('[data-stem="' + v.id + '"]'), cap: q('[data-cap="' + v.id + '"]') }));
const needle = q("[data-needle]");
const needleAt = (phase) => { const a = phase * Math.PI * 2; return lineOnTop([DIAL[0] - Math.sin(a) * 2.6, DIAL[1] + Math.cos(a) * 2.6], [DIAL[0] + Math.sin(a) * DIAL_R, DIAL[1] - Math.cos(a) * DIAL_R], DIAL_Z + 0.2, P); };
const stemSvg = (v, lift) => solidSvg(cylinder(v.cx, v.cy, 1.1, STEM_FROM, CAP_Z - STEM_FROM + lift, P, 12), { tone: "hi", crease: "none", lit: true });
const rodSvg = (s, ml) => solidSvg(cylinder(s.cx, s.cy, s.rodR, s.bossTop, s.plateZ0 + ml * s.perMl - s.bossTop, P, 16), { tone: "hi", crease: "none", lit: true });
let phase = 0.3, last = 0, frame = 0, paused = still.matches, visible = false, lastText = "";
function draw() {
  const vv = ventricle(phase), aa = atrium(phase);
  for (const id of Object.keys(SYR)) {
    const ml = id === "ra" || id === "la" ? aa : vv;
    const s = SYR[id];
    rods[id].rod.innerHTML = rodSvg(s, ml);
    rods[id].plate.setAttribute("transform", translateAlong(P, [0, 0, ml * s.perMl]));
  }
  const av = atrioventricularOpen(phase), out = outletOpen(phase);
  for (const { v, stem, cap } of valves) {
    const lift = (v.kind === "av" ? av : out) * LIFT;
    stem.innerHTML = stemSvg(v, lift);
    cap.setAttribute("transform", translateAlong(P, [0, 0, lift]));
  }
  needle.setAttribute("d", needleAt(phase));
  const text = phaseName(phase) + " · حجم البطين " + Math.round(vv) + " مل";
  if (text !== lastText) { readout.textContent = text; lastText = text; }
}
function tick(now) {
  const dt = last ? Math.min((now - last) / 1000, 1 / 30) : 1 / 60;
  last = now;
  if (!paused) phase = wrap(phase + dt / SLOW);
  draw();
  frame = visible && !paused ? requestAnimationFrame(tick) : 0;
}
const run = () => { if (!frame && visible) { last = 0; frame = requestAnimationFrame(tick); } };
new IntersectionObserver((entries) => { visible = entries[entries.length - 1].isIntersecting; if (visible) run(); }, { rootMargin: "120px 0px" }).observe(stage);
const toggle = () => { paused = !paused; if (!paused) run(); };
stage.addEventListener("click", toggle);
stage.addEventListener("keydown", (event) => {
  if (event.key === " " || event.key === "Enter") { event.preventDefault(); toggle(); }
  else if (event.key === "ArrowRight" || event.key === "ArrowLeft") {
    event.preventDefault(); paused = true;
    phase = wrap(phase + (event.key === "ArrowRight" ? 0.04 : -0.04)); draw();
  }
});
// إضاءة الجزء المختار وإخفات الباقي
const parts = [...svg.querySelectorAll("[data-name]")];
function focus(id) {
  for (const part of parts) {
    const name = part.getAttribute("data-name");
    const same = !id || name === id || name === id + "-duct";
    part.style.opacity = same ? "" : "0.18";
  }
  for (const li of list) li.classList.toggle("on", li.dataset.for === id);
}
svg.addEventListener("pointerover", (event) => {
  const part = event.target.closest("[data-name]");
  if (!part) return;
  const name = part.getAttribute("data-name").replace(/-duct$/, "");
  focus(name === "tv" || name === "mv" ? name : name);
});
svg.addEventListener("pointerleave", () => focus(null));
for (const li of list) {
  li.addEventListener("pointerenter", () => focus(li.dataset.for));
  li.addEventListener("pointerleave", () => focus(null));
  li.addEventListener("focus", () => focus(li.dataset.for));
  li.addEventListener("blur", () => focus(null));
}
draw();
`;

const file = theme === "light" ? "heart-light.html" : "heart.html";
const page = k.pageHtml({ title: "كيف يضخ القلب الدم", theme, body: html, script: kitScript() + live, width: 780 }).replace('<html lang="en">', '<html lang="ar">');
writeFileSync(join(HERE, file), page);
console.log("wrote", file, "items", items.length, "bytes", page.length);
