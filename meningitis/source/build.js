// Meningitis presentation — pptxgenjs build script.
// Run:  NODE_PATH=<node_modules> PPTX_SKILL=<pptx skill dir> node build.js [out.pptx]
// Pictures are read from .prep/ (made by prep_images.py from assets/). A picture that is not
// there yet is drawn as a labelled frame, so the deck builds before the images arrive.
const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const React = require("react");
const { renderToStaticMarkup } = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa6");
const { applyTheme } = require(path.join(process.env.PPTX_SKILL, "scripts/apply_theme.js"));

const HERE = __dirname;
const OUT = process.argv[2] || path.join(HERE, "..", "Meningitis.pptx");
const PREP = path.join(HERE, ".prep");

const THEME = {
  name: "Meningitis",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "14233A", // body text — deep navy ink
    lt1: "FFFFFF",
    dk2: "0E2444", // navy — titles, dark slides
    lt2: "EEF4FA", // ice — light panels
    accent1: "1F5FA8", // medical blue
    accent2: "C8323C", // crimson — inflamed meninges, warnings
    accent3: "7FA6D6", // soft blue — rings, text on navy
    accent4: "B26B12", // amber — tuberculous column
    accent5: "23866F", // teal — normal column
    accent6: "5D6E85", // slate — muted text
    hlink: "1F5FA8",
    folHlink: "6B4FA0",
  },
};
const HEX = THEME.colors;

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Meningitis";
pres.subject = "Meningitis: misconceptions, diagnosis, treatment and precautions";
pres.author = "";
pres.company = "";

const C = pres.SchemeColor;
const W = 13.333, H = 7.5, ML = 0.6, CW = W - 2 * ML;
const AR = { fontFace: "Arial", rtlMode: true, lang: "ar-IQ" }; // Arabic runs: Arial carries Arabic glyphs on Windows and Mac
const HEAD = "+mj-lt"; // theme heading font (Cambria) for headings drawn outside placeholders
const frames = {}; // picture file -> frame size, read by prep_images.py

// ---------- helpers ----------
const iconCache = {};
async function icon(name, hex, size = 256) {
  const key = name + hex;
  if (iconCache[key]) return iconCache[key];
  const Comp = fa[name];
  if (!Comp) throw new Error("Missing icon " + name);
  const svg = renderToStaticMarkup(React.createElement(Comp, { size, color: "#" + hex }));
  const png = await sharp(Buffer.from(svg)).png().toBuffer();
  return (iconCache[key] = "image/png;base64," + png.toString("base64"));
}
async function ringGlyph() {
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
    <circle cx="120" cy="120" r="108" fill="none" stroke="#${HEX.dk2}" stroke-width="14"/>
    <circle cx="120" cy="120" r="78" fill="none" stroke="#${HEX.accent2}" stroke-width="18"/>
    <circle cx="120" cy="120" r="44" fill="#${HEX.accent1}"/></svg>`;
  return "image/png;base64," + (await sharp(Buffer.from(svg)).png().toBuffer()).toString("base64");
}
const shadow = () => ({ type: "outer", color: HEX.dk2, opacity: 0.1, blur: 8, offset: 2, angle: 90 });
const NOLINE = () => ({ type: "none" });

function card(s, x, y, w, h, o = {}) {
  s.addShape(o.shape || pres.shapes.ROUNDED_RECTANGLE, {
    x, y, w, h,
    rectRadius: o.r ?? 0.1,
    fill: o.fill || { color: C.background1 },
    line: o.line || { color: C.accent3, width: 0.75, transparency: 55 },
    shadow: o.shadow === false ? undefined : shadow(),
    objectName: o.name || "Card",
  });
}
function disc(s, x, y, d, color, name) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color }, line: NOLINE(), objectName: name || "Disc" });
}
function badge(s, x, y, d, label, color = C.accent2) {
  disc(s, x, y, d, color, `Number ${label}`);
  s.addText(String(label), {
    x, y, w: d, h: d, align: "center", valign: "middle", margin: 0,
    fontFace: HEAD, bold: true, fontSize: Math.round(d * 30), color: C.background1,
    isTextBox: true, objectName: `Number ${label} label`,
  });
}
async function iconDisc(s, x, y, d, name, color = C.accent1, alt = "") {
  disc(s, x, y, d, color, `Icon disc ${name}`);
  const k = d * 0.52;
  s.addImage({ data: await icon(name, "FFFFFF"), x: x + (d - k) / 2, y: y + (d - k) / 2, w: k, h: k, altText: alt, objectName: `Icon ${name}` });
}
async function picture(s, file, x, y, w, h, label) {
  frames[file] = { w, h };
  const p = path.join(PREP, file);
  if (fs.existsSync(p)) {
    s.addImage({ path: p, x, y, w, h, altText: label, objectName: `Picture: ${label}` });
    return;
  }
  s.addShape(pres.shapes.RECTANGLE, {
    x, y, w, h, fill: { color: C.background2 },
    line: { color: C.accent3, width: 1, dashType: "dash" }, objectName: `Picture frame: ${label}`,
  });
  const k = Math.min(w, h) * 0.2;
  s.addImage({ data: await icon("FaImage", HEX.accent3), x: x + (w - k) / 2, y: y + h / 2 - k * 0.9, w: k, h: k, objectName: "Picture frame icon" });
  s.addText(label, {
    x: x + 0.15, y: y + h / 2 + k * 0.25, w: w - 0.3, h: 0.6, align: "center", valign: "top", margin: 0,
    fontSize: 12, italic: true, color: C.accent6, isTextBox: true, objectName: "Picture frame label",
  });
}
function rings(s, cx, cy, k = 1) {
  const core = 2.2 * k;
  s.addShape(pres.shapes.OVAL, {
    x: cx - core, y: cy - core, w: 2 * core, h: 2 * core,
    fill: { color: C.accent1, transparency: 82 }, line: NOLINE(), objectName: "Motif: brain",
  });
  for (const [r0, color, width, transparency, name] of [
    [3.45, C.accent3, 1.25, 55, "dura mater"],
    [2.95, C.accent2, 3.5, 0, "arachnoid (inflamed)"],
    [2.45, C.accent3, 1.25, 30, "pia mater"],
  ]) {
    const r = r0 * k;
    s.addShape(pres.shapes.OVAL, {
      x: cx - r, y: cy - r, w: 2 * r, h: 2 * r,
      fill: { type: "none" }, line: { color, width, transparency }, objectName: `Motif: ${name}`,
    });
  }
}
function header(s, kicker, title) {
  s.addText(kicker, { placeholder: "kicker" });
  s.addText(title, { placeholder: "title" });
}

// ---------- layouts ----------
async function defineLayouts() {
  pres.defineSlideMaster({
    title: "Title",
    background: { color: C.text2 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 1.95, w: 6.6, h: 1.4, fontSize: 66, bold: true, color: C.background1, align: "left", valign: "bottom", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "subtitle", type: "body", x: 0.8, y: 3.45, w: 6.6, h: 0.8, fontSize: 30, color: C.accent3, valign: "top", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "tagline", type: "body", x: 0.8, y: 5.05, w: 6.6, h: 0.5, fontSize: 16, color: C.accent3, valign: "middle", margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "Content",
    background: { color: C.background1 },
    objects: [
      { image: { x: ML, y: 0.445, w: 0.26, h: 0.26, data: await ringGlyph(), altText: "" } },
      { placeholder: { options: { name: "kicker", type: "body", x: 0.98, y: 0.42, w: 8.5, h: 0.31, fontSize: 13, bold: true, color: C.accent2, charSpacing: 2.5, valign: "middle", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "title", type: "title", x: ML, y: 0.76, w: CW, h: 0.8, fontSize: 34, bold: true, color: C.text2, align: "left", valign: "middle", margin: 0 }, text: "" } },
      { text: { text: "Meningitis", options: { x: ML, y: 7.0, w: 4, h: 0.28, fontSize: 11, color: C.accent6, valign: "middle", margin: 0 } } },
    ],
    slideNumber: { x: W - ML - 0.6, y: 7.0, w: 0.6, h: 0.28, fontSize: 11, color: C.accent6, align: "right" },
  });
  pres.defineSlideMaster({
    title: "Feature",
    background: { color: C.text2 },
    objects: [
      { placeholder: { options: { name: "kicker", type: "body", x: 0.95, y: 5.8, w: 5.0, h: 0.31, fontSize: 13, bold: true, color: C.accent3, charSpacing: 2.5, valign: "middle", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "title", type: "title", x: 0.95, y: 6.12, w: 5.3, h: 0.62, fontSize: 32, bold: true, color: C.background1, align: "left", valign: "middle", margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "Closing",
    background: { color: C.text2 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: W / 2 - 3, y: 2.9, w: 6, h: 1.05, fontSize: 56, bold: true, color: C.background1, align: "center", valign: "middle", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: W / 2 - 3, y: 3.95, w: 6, h: 0.5, fontSize: 20, color: C.accent3, align: "center", valign: "top", margin: 0 }, text: "" } },
    ],
  });
}

// ---------- slides ----------
async function build() {
  await defineLayouts();
  let s;

  // 1 — Cover
  pres.addSection({ title: "Opening" });
  s = pres.addSlide({ masterName: "Title", sectionTitle: "Opening" });
  rings(s, 10.55, 3.75);
  s.addText("Meningitis", { placeholder: "title" });
  s.addText("التهاب السحايا", { placeholder: "subtitle", ...AR, align: "left" });
  s.addText("Misconceptions  ·  Diagnosis  ·  Treatment  ·  Precautions", { placeholder: "tagline" });
  s.addNotes("Meningitis: misconceptions, diagnosis, treatment and precautions.");

  // 2 — Page 1: misconceptions
  pres.addSection({ title: "Misconceptions" });
  s = pres.addSlide({ masterName: "Content", sectionTitle: "Misconceptions" });
  header(s, "INTRODUCTION", "Misconceptions about Meningitis");
  s.addText("مفاهيم خاطئة عن مرض Meningitis", {
    x: 6.6, y: 0.34, w: W - ML - 6.6, h: 0.45, ...AR, align: "right", valign: "middle", margin: 0,
    fontSize: 18, bold: true, color: C.accent1, isTextBox: true, objectName: "Arabic title",
  });
  {
    const colW = (CW - 0.4) / 2;
    const points = [
      ["img1.jpg", "Image 1 · Meningitis is not a new disease", "Meningitis is not a new disease; it has existed for a long time."],
      ["img2.jpg", "Image 2 · Social media trend", "It seems to have become more of a social media trend than a reflection of its actual prevalence."],
    ];
    for (let i = 0; i < points.length; i++) {
      const [file, label, text] = points[i];
      const x = ML + i * (colW + 0.4);
      await picture(s, file, x, 1.75, colW, 3.19, label);
      badge(s, x, 5.22, 0.5, i + 1);
      s.addText(text, { x: x + 0.7, y: 5.2, w: colW - 0.7, h: 1.4, fontSize: 20, color: C.text1, valign: "top", margin: 0, isTextBox: true, objectName: `Point ${i + 1}` });
    }
  }
  s.addNotes("Two misconceptions: meningitis is an old, well-known disease, and its recent visibility reflects social-media attention more than its actual prevalence.");

  // 3 — Page 2: diagnosis, clinical
  pres.addSection({ title: "Diagnosis" });
  s = pres.addSlide({ masterName: "Content", sectionTitle: "Diagnosis" });
  header(s, "DIAGNOSIS", "1. Clinical (Sign + Symptom)");
  {
    const LW = 7.0, tw = (LW - 0.25) / 2, th = 0.82;
    ["Fever", "Severe headache", "Neck stiffness", "Photophobia", "Nausea and vomiting", "Altered mental status"].forEach((t, i) => {
      const x = ML + Math.floor(i / 3) * (tw + 0.25), y = 1.8 + (i % 3) * (th + 0.2);
      card(s, x, y, tw, th, { fill: { color: C.background2 }, line: NOLINE(), shadow: false, name: `Symptom ${i + 1}` });
      badge(s, x + 0.2, y + (th - 0.5) / 2, 0.5, i + 1);
      s.addText(t, { x: x + 0.86, y, w: tw - 0.98, h: th, fontSize: 18, bold: true, color: C.text2, valign: "middle", margin: 0, isTextBox: true, objectName: `Symptom ${i + 1} text` });
    });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: ML, y: 4.86, w: 3.05, h: 0.46, rectRadius: 0.23, fill: { color: C.accent1, transparency: 88 }, line: NOLINE(), objectName: "More common in adults" });
    s.addImage({ data: await icon("FaUser", HEX.accent1), x: ML + 0.2, y: 4.86 + 0.11, w: 0.24, h: 0.24, objectName: "Adult icon" });
    s.addText("More common in adults", { x: ML + 0.55, y: 4.86, w: 2.45, h: 0.46, fontSize: 16, bold: true, color: C.accent1, valign: "middle", margin: 0, isTextBox: true });
    card(s, ML, 5.5, LW, 1.15, { fill: { color: C.accent2, transparency: 91 }, line: NOLINE(), shadow: false, name: "Arabic note" });
    await iconDisc(s, ML + LW - 0.8, 5.5 + (1.15 - 0.55) / 2, 0.55, "FaCircleInfo", C.accent2);
    s.addText("عدم وجود جميع هذه الأعراض لا يستبعد الإصابة بالتهاب السحايا.", {
      x: ML + 0.3, y: 5.5, w: LW - 1.25, h: 1.15, ...AR, align: "right", valign: "middle", margin: 0,
      fontSize: 20, bold: true, color: C.text2, isTextBox: true, objectName: "Arabic note text",
    });
  }
  await picture(s, "img4.jpg", 8.0, 1.8, W - ML - 8.0, W - ML - 8.0, "Image 4 · Kernig and Brudzinski signs");
  s.addNotes("Classic clinical features, more common in adults; the image shows the Kernig and Brudzinski signs. The absence of all these features does not rule out meningitis.");

  // 4 — Page 3: in babies
  s = pres.addSlide({ masterName: "Content", sectionTitle: "Diagnosis" });
  header(s, "DIAGNOSIS  ·  CLINICAL", "In Babies");
  {
    const bw = 2.35, ih = 1.94, ch = 0.44, g = 0.18, pad = 0.06;
    const signs = ["Bulging fontanelle", "Poor feeding", "Excessive irritability", "High-pitched crying", "Lethargy", "Seizures"];
    for (let i = 0; i < signs.length; i++) {
      const x = ML + (i % 3) * (bw + g), y = 1.78 + Math.floor(i / 3) * (ih + ch + 0.2);
      card(s, x, y, bw, ih + ch, { r: 0.06, name: `Sign ${i + 1}` });
      await picture(s, `baby-${i + 1}.jpg`, x + pad, y + pad, bw - 2 * pad, ih - pad, `Image 3 · panel ${i + 1}`);
      s.addText([{ text: `${i + 1}   `, options: { bold: true, color: C.accent2 } }, { text: signs[i], options: { bold: true, color: C.text2 } }], {
        x: x + 0.14, y: y + ih, w: bw - 0.28, h: ch, fontSize: 15, valign: "middle", margin: 0, isTextBox: true, objectName: `Sign ${i + 1} caption`,
      });
    }
    const cx = ML + 3 * bw + 2 * g + 0.4, cw = W - ML - cx;
    card(s, cx, 1.78, cw, 4.92, { fill: { color: C.text2 }, line: NOLINE(), r: 0.12, name: "Index of suspicion" });
    await iconDisc(s, cx + 0.4, 2.2, 0.85, "FaBaby", C.accent2, "Baby icon");
    s.addText([
      { text: "Doctors must maintain a " },
      { text: "high index of suspicion", options: { bold: true, color: C.accent3 } },
      { text: " for meningitis, especially in infants and young children, as classical symptoms may be absent." },
    ], { x: cx + 0.4, y: 3.3, w: cw - 0.8, h: 3.1, fontSize: 21, color: C.background1, valign: "top", margin: 0, isTextBox: true, objectName: "Index of suspicion text" });
  }
  s.addNotes("Infants often lack the classic signs; look for these six and keep a high index of suspicion.");

  // 5 — Page 4: lumbar puncture
  s = pres.addSlide({ masterName: "Feature", sectionTitle: "Diagnosis" });
  await picture(s, "img5.jpg", 0, 0, W, H, "Image 5 · Lumbar puncture");
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: ML, y: 5.6, w: 5.75, h: 1.32, rectRadius: 0.1, fill: { color: C.text2, transparency: 8 }, line: NOLINE(), objectName: "Title panel" });
  s.addText("DIAGNOSIS", { placeholder: "kicker" });
  s.addText("2. Lumbar Puncture", { placeholder: "title" });
  s.addNotes("Lumbar puncture is the key diagnostic test: CSF is sent for cell count, protein, glucose, Gram stain and culture.");

  // 6 — Page 5: before lumbar puncture
  s = pres.addSlide({ masterName: "Content", sectionTitle: "Diagnosis" });
  header(s, "DIAGNOSIS  ·  LUMBAR PUNCTURE", "Before Lumbar Puncture");
  card(s, ML, 1.8, CW, 1.2, { fill: { color: C.accent2, transparency: 90 }, line: NOLINE(), shadow: false, name: "Warning" });
  await iconDisc(s, ML + 0.3, 1.8 + 0.25, 0.7, "FaTriangleExclamation", C.accent2, "Warning");
  s.addText("If you do a lumbar puncture when intracranial pressure is raised, you may kill the patient.", {
    x: ML + 1.25, y: 1.8, w: CW - 1.5, h: 1.2, fontSize: 22, bold: true, color: C.accent2, valign: "middle", margin: 0, isTextBox: true, objectName: "Warning text",
  });
  s.addText("A neurological examination must be done first:", { x: ML, y: 3.25, w: CW, h: 0.5, fontSize: 20, bold: true, color: C.text2, valign: "middle", margin: 0, isTextBox: true });
  {
    const ew = (CW - 0.4) / 2;
    const exams = [["FaEye", "1. Fundoscopic examination", "Papilledema"], ["FaBrain", "2. CT scan", null]];
    for (let i = 0; i < exams.length; i++) {
      const [ic, title, pill] = exams[i];
      const x = ML + i * (ew + 0.4), y = 3.95, ch = 2.65;
      card(s, x, y, ew, ch, { name: title });
      await iconDisc(s, x + 0.45, y + (ch - 1.15) / 2, 1.15, ic, C.accent1);
      // title (+ pill) block centred on the card's middle, like the icon
      const ty = pill ? y + ch / 2 - 0.78 : y + (ch - 0.8) / 2;
      s.addText(title, { x: x + 1.95, y: ty, w: ew - 2.2, h: 0.8, fontFace: HEAD, fontSize: 26, bold: true, color: C.text2, valign: "middle", margin: 0, isTextBox: true });
      if (pill) {
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 1.95, y: ty + 0.95, w: 2.4, h: 0.55, rectRadius: 0.275, fill: { color: C.accent2, transparency: 88 }, line: NOLINE(), objectName: "Papilledema pill" });
        s.addText(pill, { x: x + 1.95, y: ty + 0.95, w: 2.4, h: 0.55, fontSize: 18, bold: true, color: C.accent2, align: "center", valign: "middle", margin: 0, isTextBox: true });
      }
    }
  }
  s.addNotes("Before the LP, look for raised intracranial pressure: papilledema on fundoscopy, and a CT scan. LP with raised pressure risks brain herniation.");

  // 7 — Page 6: CSF findings
  s = pres.addSlide({ masterName: "Content", sectionTitle: "Diagnosis" });
  header(s, "DIAGNOSIS  ·  LUMBAR PUNCTURE", "CSF Findings");
  {
    const head = (t, color) => ({ text: t, options: { bold: true, fontSize: 16, color: C.background1, fill: { color } } });
    const zebra = (r) => (r % 2 ? { color: C.background1 } : { color: C.background2 });
    const body = [
      ["Appearance", "Clear", "Turbid (cloudy)", "Clear", "Clear / fibrin web"],
      ["Opening pressure", "10–20 cmH₂O", "↑↑", "Normal / mild ↑", "↑"],
      ["WBC (cells/mm³)", "< 5", "100 – 10,000", "10 – 500", "50 – 500"],
      ["Main cells", "Lymphocytes", "Neutrophils", "Lymphocytes", "Lymphocytes"],
      ["Protein (g/L)", "0.15 – 0.45", "↑↑  1 – 5", "Normal / mild ↑", "↑↑  1 – 5"],
      ["Glucose (CSF : blood)", "≥ 0.6", "↓↓  < 0.4", "Normal (≥ 0.6)", "↓  < 0.5"],
      ["Microbiology", "Sterile", "Gram stain & culture +", "Viral PCR +", "ZN stain · culture · PCR"],
    ];
    const rows = [[head("Parameter", C.text2), head("Normal", C.accent5), head("Bacterial", C.accent2), head("Viral", C.accent1), head("Tuberculous", C.accent4)]];
    body.forEach((r, ri) => rows.push(r.map((cell, ci) => ({
      text: cell,
      options: ci === 0
        ? { bold: true, color: C.text2, align: "left", fill: zebra(ri) }
        : { fill: zebra(ri) },
    }))));
    s.addTable(rows, {
      x: ML, y: 1.72, w: CW, colW: [2.6, 2.1, 2.55, 2.35, 2.533], rowH: [0.55, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58],
      fontSize: 15, color: C.text1, align: "center", valign: "middle", margin: [0.03, 0.1, 0.03, 0.1],
      border: { type: "solid", pt: 0.75, color: "D5DFEA" }, objectName: "CSF findings table",
    });
    s.addText("Typical values — findings can overlap (e.g., partially treated bacterial meningitis).", {
      x: ML, y: 6.45, w: CW, h: 0.34, fontSize: 12, italic: true, color: C.accent6, valign: "middle", margin: 0, isTextBox: true,
    });
  }
  s.addNotes("Bacterial: turbid, neutrophils, high protein, low glucose. Viral: clear, lymphocytes, normal glucose. Tuberculous: lymphocytes, high protein, low glucose.");

  // 8 — Page 7: blood investigations
  s = pres.addSlide({ masterName: "Content", sectionTitle: "Diagnosis" });
  header(s, "DIAGNOSIS", "3. Blood Investigations");
  {
    const tests = [
      ["FaDroplet", "CBC & differential", "Leukocytosis with neutrophilia; low platelets suggest sepsis or DIC"],
      ["FaBacteria", "Blood culture", "Take before antibiotics if possible, but never delay treatment"],
      ["FaFire", "CRP & procalcitonin", "Raised in bacterial meningitis; help distinguish it from viral"],
      ["FaGaugeHigh", "Blood glucose", "Taken with the LP to calculate the CSF : blood glucose ratio"],
      ["FaFlaskVial", "Serum electrolytes", "Low sodium (hyponatremia) may indicate SIADH"],
      ["FaClipboardList", "Renal & liver function", "Baseline before drugs such as vancomycin"],
      ["FaStopwatch", "Coagulation profile", "PT & APTT: DIC in meningococcal disease; safety before LP"],
      ["FaDna", "Blood PCR", "Meningococcal / pneumococcal DNA, useful even after antibiotics"],
    ];
    const tw = (CW - 3 * 0.25) / 4, th = 2.3;
    for (let i = 0; i < tests.length; i++) {
      const [ic, title, desc] = tests[i];
      const x = ML + (i % 4) * (tw + 0.25), y = 1.8 + Math.floor(i / 4) * (th + 0.25);
      card(s, x, y, tw, th, { name: title });
      await iconDisc(s, x + 0.22, y + 0.27, 0.6, ic, C.accent1);
      s.addText(title, { x: x + 0.95, y: y + 0.2, w: tw - 1.1, h: 0.74, fontSize: 16, bold: true, color: C.text2, valign: "middle", margin: 0, isTextBox: true });
      s.addText(desc, { x: x + 0.22, y: y + 1.08, w: tw - 0.44, h: 1.1, fontSize: 15, color: C.text1, valign: "top", margin: 0, isTextBox: true });
    }
  }
  s.addNotes("Blood tests support the diagnosis and guide management. Take blood cultures before antibiotics, but never delay treatment.");

  // 9 — Page 8: urine examination
  s = pres.addSlide({ masterName: "Content", sectionTitle: "Diagnosis" });
  header(s, "DIAGNOSIS", "4. Urine Examination");
  {
    const tests = [
      ["FaVial", "Urine sodium & osmolality", [{ text: "With serum sodium and osmolality, confirms SIADH: concentrated urine with high urinary Na⁺ despite low serum Na⁺" }]],
      ["FaGlassWater", "Urine output & specific gravity", [{ text: "Monitors fluid balance; low output with high specific gravity suggests SIADH" }]],
      ["FaBacteria", "Urine culture", [{ text: "Part of the septic screen in neonates and young infants" }]],
      ["FaMagnifyingGlass", "Pneumococcal urinary antigen", [{ text: "Supports " }, { text: "Streptococcus pneumoniae", options: { italic: true } }, { text: " infection in adults" }]],
    ];
    const uw = (CW - 0.4) / 2, uh = 2.3;
    for (let i = 0; i < tests.length; i++) {
      const [ic, title, desc] = tests[i];
      const x = ML + (i % 2) * (uw + 0.4), y = 1.8 + Math.floor(i / 2) * (uh + 0.25);
      card(s, x, y, uw, uh, { name: title });
      await iconDisc(s, x + 0.32, y + (uh - 0.85) / 2, 0.85, ic, C.accent1);
      // title and description in one box, centred on the card like the icon
      s.addText([
        { text: title, options: { bold: true, color: C.text2, fontSize: 20, breakLine: true, paraSpaceAfter: 6 } },
        ...desc.map((r) => ({ text: r.text, options: { color: C.text1, fontSize: 17, ...(r.options || {}) } })),
      ], { x: x + 1.45, y: y + 0.2, w: uw - 1.7, h: uh - 0.4, valign: "middle", margin: 0, isTextBox: true, objectName: `${title} text` });
    }
  }
  s.addNotes("Urine tests mainly help detect SIADH and complete the septic screen in infants.");

  // 10 — Page 9: empirical antibiotics
  pres.addSection({ title: "Treatment" });
  s = pres.addSlide({ masterName: "Content", sectionTitle: "Treatment" });
  header(s, "TREATMENT", "Bacterial Meningitis");
  badge(s, ML, 1.84, 0.5, 1);
  s.addText("Empirical antibiotic therapy", { x: ML + 0.68, y: 1.8, w: 7, h: 0.58, fontSize: 22, bold: true, color: C.text2, valign: "middle", margin: 0, isTextBox: true });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: W - ML - 3.75, y: 1.82, w: 3.75, h: 0.55, rectRadius: 0.275, fill: { color: C.text2 }, line: NOLINE(), objectName: "Age group" });
  s.addText([{ text: "AGE   ", options: { bold: true, color: C.accent3, fontSize: 12, charSpacing: 2 } }, { text: "1 month – 49 years", options: { bold: true, color: C.background1 } }], {
    x: W - ML - 3.75, y: 1.82, w: 3.75, h: 0.55, fontSize: 17, align: "center", valign: "middle", margin: 0, isTextBox: true,
  });
  {
    const drugs = [
      ["Cefotaxime", ["200 mg/kg/24 h"]],
      ["Ceftriaxone", ["100 mg/kg/24 h"]],
      ["Vancomycin", ["15–20 mg/kg", "every 8–12 h"]],
      ["Penicillin G", ["250,000–400,000", "U/kg/24 h"]],
    ];
    const dw = (CW - 3 * 0.25) / 4, dy = 2.65, dh = 2.45;
    for (let i = 0; i < drugs.length; i++) {
      const [name, dose] = drugs[i];
      const x = ML + i * (dw + 0.25);
      card(s, x, dy, dw, dh, { name });
      await iconDisc(s, x + 0.25, dy + 0.28, 0.58, "FaSyringe", C.accent1);
      s.addText(name, { x: x + 0.25, y: dy + 1.0, w: dw - 0.5, h: 0.5, fontFace: HEAD, fontSize: 22, bold: true, color: C.text2, valign: "middle", margin: 0, isTextBox: true });
      s.addText(dose.map((t, k) => ({ text: t, options: { breakLine: k < dose.length - 1 } })), {
        x: x + 0.25, y: dy + 1.55, w: dw - 0.5, h: 0.75, fontSize: 19, bold: true, color: C.accent2, valign: "top", margin: 0, isTextBox: true,
      });
    }
  }
  card(s, ML, 5.4, CW, 1.28, { fill: { color: C.accent2, transparency: 90 }, line: NOLINE(), shadow: false, name: "Ampicillin" });
  await iconDisc(s, ML + 0.3, 5.4 + 0.29, 0.7, "FaPlus", C.accent2, "Add");
  s.addText([
    { text: "Add ampicillin for patients less than 1 month or more than 50 years", options: { bold: true, color: C.text2, fontSize: 20, breakLine: true } },
    { text: "To cover ", options: { color: C.text1, fontSize: 18 } },
    { text: "Listeria monocytogenes", options: { italic: true, bold: true, color: C.accent2, fontSize: 18 } },
  ], { x: ML + 1.25, y: 5.4, w: CW - 1.5, h: 1.28, valign: "middle", margin: 0, isTextBox: true, objectName: "Ampicillin text" });
  s.addNotes("Start empirical antibiotics promptly. Add ampicillin at the extremes of age (under 1 month, over 50 years) to cover Listeria monocytogenes.");

  // 11 — Page 10 (+ first line of page 11): supportive treatment
  s = pres.addSlide({ masterName: "Content", sectionTitle: "Treatment" });
  header(s, "TREATMENT", "Supportive Treatment");
  {
    const LW = 7.75;
    badge(s, ML, 1.84, 0.5, 1);
    s.addText("Corticosteroids (dexamethasone)", { x: ML + 0.68, y: 1.8, w: LW - 0.7, h: 0.58, fontSize: 22, bold: true, color: C.text2, valign: "middle", margin: 0, isTextBox: true });
    const dw = (LW - 0.3) / 2;
    const doses = [["FaUser", "Adults", "10 mg"], ["FaChild", "Children", "0.15 mg/kg"]];
    for (let i = 0; i < doses.length; i++) {
      const [ic, who, dose] = doses[i];
      const x = ML + i * (dw + 0.3), y = 2.6;
      card(s, x, y, dw, 2.25, { name: who });
      await iconDisc(s, x + 0.3, y + 0.3, 0.62, ic, C.accent1);
      s.addText(who, { x: x + 1.08, y: y + 0.3, w: dw - 1.3, h: 0.62, fontSize: 18, bold: true, color: C.accent1, valign: "middle", margin: 0, isTextBox: true });
      s.addText(dose, { x: x + 0.3, y: y + 1.08, w: dw - 0.6, h: 0.55, fontFace: HEAD, fontSize: 30, bold: true, color: C.text2, valign: "middle", margin: 0, isTextBox: true });
      s.addText("every 6 h for 4 days", { x: x + 0.3, y: y + 1.65, w: dw - 0.6, h: 0.4, fontSize: 17, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
    }
    card(s, ML, 5.1, LW, 1.55, { fill: { color: C.accent2, transparency: 90 }, line: NOLINE(), shadow: false, name: "Timing warning" });
    await iconDisc(s, ML + 0.3, 5.1 + 0.42, 0.7, "FaBan", C.accent2, "Do not");
    s.addText([
      { text: "Don’t give after antibiotics", options: { bold: true, color: C.accent2, fontSize: 22, breakLine: true } },
      { text: "Give before or with the first antibiotic dose", options: { color: C.text1, fontSize: 17 } },
    ], { x: ML + 1.25, y: 5.1, w: LW - 1.45, h: 1.55, valign: "middle", margin: 0, isTextBox: true });

    const rx = ML + LW + 0.35, rw = W - ML - rx;
    card(s, rx, 1.8, rw, 4.85, { fill: { color: C.text2 }, line: NOLINE(), r: 0.12, name: "Fluid management" });
    s.addImage({ data: await icon("FaDroplet", HEX.accent3), x: rx + rw - 1.45, y: 1.8 + 4.85 - 1.55, w: 1.1, h: 1.1, transparency: 70, objectName: "Droplet" });
    badge(s, rx + 0.4, 2.2, 0.55, 2);
    s.addText("Fluid management", { x: rx + 0.4, y: 2.95, w: rw - 0.8, h: 0.6, fontFace: HEAD, fontSize: 26, bold: true, color: C.background1, valign: "middle", margin: 0, isTextBox: true });
    s.addText("To prevent syndrome of inappropriate antidiuretic hormone secretion (SIADH)", {
      x: rx + 0.4, y: 3.7, w: rw - 0.8, h: 1.6, fontSize: 19, color: C.background1, valign: "top", margin: 0, isTextBox: true,
    });
  }
  s.addNotes("Dexamethasone is given before or with the first antibiotic dose. Careful fluid management prevents SIADH-related hyponatremia.");

  // 12 — Page 11: precautions
  pres.addSection({ title: "Prevention" });
  s = pres.addSlide({ masterName: "Content", sectionTitle: "Prevention" });
  header(s, "PREVENTION", "Precautions for Meningitis");
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: ML, y: 1.75, w: 6.1, h: 0.5, rectRadius: 0.25, fill: { color: C.accent2, transparency: 90 }, line: NOLINE(), objectName: "Meningococcal" });
  s.addImage({ data: await icon("FaBacterium", HEX.accent2), x: ML + 0.2, y: 1.75 + 0.1, w: 0.3, h: 0.3, objectName: "Bacterium icon" });
  s.addText("Especially in cases of meningococcal meningitis:", { x: ML + 0.62, y: 1.75, w: 5.4, h: 0.5, fontSize: 17, bold: true, color: C.accent2, valign: "middle", margin: 0, isTextBox: true });
  {
    const pw = (CW - 0.35) / 2, top = 2.45, gap = 0.13;
    const cols = [
      [
        ["FaHeadSideCough", "Droplet precautions.", null, 0.95],
        ["FaDoorClosed", "Patient isolation:", "Until 24 hours after starting effective antibiotic therapy.", 0.95],
        ["FaMaskFace", "Surgical mask:", "Wear a surgical mask.", 0.95],
        ["FaHandsBubbles", "Hand hygiene:", "Wash and sanitize hands regularly.", 0.95],
      ],
      [
        ["FaBan", "Avoid sharing personal items.", null, 0.95],
        ["FaPills", "Chemoprophylaxis:", "Administer prophylactic antibiotics to close contacts, such as Rifampicin, Ciprofloxacin, or Ceftriaxone.", 1.5],
        ["FaSyringe", "Vaccination:", [{ text: "Meningococcal, pneumococcal, and " }, { text: "Haemophilus influenzae", options: { italic: true } }, { text: " type b (Hib) vaccines." }], 1.48],
      ],
    ];
    for (let c = 0; c < cols.length; c++) {
      let y = top;
      for (const [ic, label, desc, h] of cols[c]) {
        const x = ML + c * (pw + 0.35);
        card(s, x, y, pw, h, { fill: { color: C.background2 }, line: NOLINE(), shadow: false, name: label });
        await iconDisc(s, x + 0.22, y + (h - 0.6) / 2, 0.6, ic, C.accent1);
        const runs = [{ text: label, options: { bold: true, color: C.text2, fontSize: 17 } }];
        if (desc) {
          const parts = typeof desc === "string" ? [{ text: desc }] : desc;
          runs.push({ text: " " }, ...parts.map((p) => ({ text: p.text, options: { color: C.text1, fontSize: 16, ...(p.options || {}) } })));
        }
        s.addText(runs, { x: x + 1.0, y, w: pw - 1.2, h, valign: "middle", margin: 0, isTextBox: true, objectName: `${label} text` });
        y += h + gap;
      }
    }
  }
  s.addNotes("Infection control, chemoprophylaxis for close contacts, and vaccination, especially for meningococcal meningitis.");

  // 13 — Page 12: thank you
  pres.addSection({ title: "Closing" });
  s = pres.addSlide({ masterName: "Closing", sectionTitle: "Closing" });
  rings(s, W / 2, H / 2, 1.05);
  s.addText("Thank You", { placeholder: "title" });
  s.addText("for your attention", { placeholder: "body" });
  s.addNotes("Thank the audience and invite questions.");

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  fs.writeFileSync(path.join(HERE, "frames.json"), JSON.stringify(frames, null, 1));
  const missing = Object.keys(frames).filter((f) => !fs.existsSync(path.join(PREP, f)));
  console.log("wrote", OUT, "| pictures placed:", Object.keys(frames).length - missing.length, "| frames waiting for images:", missing.length);
}

build().catch((e) => { console.error(e); process.exit(1); });
