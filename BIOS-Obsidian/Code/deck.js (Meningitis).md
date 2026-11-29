---
source: BIOS-Obsidian/tools/scripts/mening/deck.js
output: presentations/meningitis/BIOS - Meningitis.pptx
saved: 2026-11-29
tags: [bios, code, pptx]
---
# deck.js — عرض باوربوينت «التهاب السحايا» بهوية بايوس (14 شريحة)

يُبنى بـ `node deck.js` مع `NODE_PATH` يشير إلى مجلد `node_modules` الذي فيه pptxgenjs، ثم `applyTheme` من مهارة pptx.
الصور في `presentations/meningitis/img` (مسار `IMG` في أعلى السكربت).

```js
const pptxgen = require("pptxgenjs");
const IMG = __dirname + "/img/";

const THEME = {
  name: "BIOS Wineoat",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "4A2C34", lt1: "FFFFFF", dk2: "2E1A20", lt2: "F7F1EE",
    accent1: "C9B4A5", accent2: "8C5A6A", accent3: "B03A48", accent4: "6E7F74",
    accent5: "E6DAD2", accent6: "5E4049", hlink: "8C5A6A", folHlink: "C9B4A5",
  },
};
const WINE = "4A2C34", DARK = "2E1A20", OAT = "F7F1EE", MID = "C9B4A5",
      ROSE = "8C5A6A", RED = "B03A48", SAGE = "6E7F74", SOFT = "E6DAD2";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";            // 13.3 x 7.5
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.author = "BIOS";
pres.company = "BIOS";
pres.title = "Meningitis";

const FOOT = [
  { text: "BIOS", options: { x: 0.6, y: 6.95, w: 4, h: 0.3, fontSize: 11, bold: true, color: MID, align: "left" } },
  { text: "Telegram @BIOS0t", options: { x: 1.35, y: 6.95, w: 4, h: 0.3, fontSize: 11, color: MID, align: "left" } },
];

pres.defineSlideMaster({
  title: "TITLE_DARK", background: { color: WINE },
  objects: [
    { rect: { x: 0, y: 0, w: 13.3, h: 7.5, fill: { color: WINE } } },
    { placeholder: { options: { name: "title", type: "title", x: 1.0, y: 2.55, w: 8.6, h: 1.25, fontSize: 54, bold: true, color: "FFFFFF", align: "left", margin: 0 } } },
    { placeholder: { options: { name: "subtitle", type: "body", x: 1.0, y: 3.8, w: 8.6, h: 0.6, fontSize: 22, color: MID, align: "left", margin: 0 } } },
    { placeholder: { options: { name: "byline", type: "body", x: 1.0, y: 5.5, w: 8.6, h: 0.9, fontSize: 14, color: SOFT, align: "left", margin: 0 } } },
  ],
});

pres.defineSlideMaster({
  title: "CONTENT", background: { color: "FFFFFF" },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.34, w: 10.6, h: 0.62, fontSize: 32, bold: true, color: WINE, align: "left", margin: 0, valign: "middle" } } },
    { placeholder: { options: { name: "subtitle", type: "body", x: 0.6, y: 0.97, w: 10.6, h: 0.38, fontSize: 15, color: ROSE, align: "left", margin: 0, valign: "top", rtlMode: true } } },
    { image: { x: 11.75, y: 0.33, w: 1.0, h: 0.68, path: IMG + "logo.png" } },
    ...FOOT,
    { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 1.55, w: 12.1, h: 5.2, fontSize: 16, color: DARK, align: "left", margin: 0 } } },
  ],
  slideNumber: { x: 12.5, y: 6.95, w: 0.4, h: 0.3, fontSize: 11, color: MID, align: "right" },
});

pres.defineSlideMaster({
  title: "CLOSING", background: { color: WINE },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 3.0, w: 11.7, h: 1.3, fontSize: 60, bold: true, color: "FFFFFF", align: "center", margin: 0 } } },
    { placeholder: { options: { name: "subtitle", type: "body", x: 0.8, y: 4.35, w: 11.7, h: 0.6, fontSize: 22, color: MID, align: "center", margin: 0 } } },
  ],
});

// ---------- helpers ----------
const card = (s, o) => s.addShape(pres.ShapeType.roundRect, {
  x: o.x, y: o.y, w: o.w, h: o.h, rectRadius: 0.1,
  fill: { color: o.fill || OAT }, line: { color: o.line || SOFT, width: 1 },
  objectName: o.name,
});
const num = (s, n, x, y, color) => {
  s.addShape(pres.ShapeType.ellipse, { x, y, w: 0.34, h: 0.34, fill: { color: color || WINE }, line: { color: color || WINE, width: 0 } });
  s.addText(String(n), { x, y, w: 0.34, h: 0.34, fontSize: 13, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, isTextBox: true });
};
const ar = (s, t, o) => s.addText(t, { x: o.x, y: o.y, w: o.w, h: o.h || 0.32, fontSize: o.size || 13, color: o.color || ROSE,
  align: "right", rtlMode: true, fontFace: "Calibri", margin: 0, isTextBox: true, italic: o.italic });
const pic = (s, f, o) => s.addImage({ path: IMG + f, x: o.x, y: o.y, w: o.w, h: o.h, sizing: o.sizing || { type: "contain", w: o.w, h: o.h },
  shadow: { type: "outer", color: "000000", opacity: 0.18, blur: 10, offset: 2, angle: 90 }, objectName: o.name });

// ================= 1 · title =================
pres.addSection({ title: "Opening" });
let s = pres.addSlide({ masterName: "TITLE_DARK", sectionTitle: "Opening" });
s.addImage({ path: IMG + "logo_light.png", x: 9.55, y: 2.1, w: 3.0, h: 2.04 });
s.addShape(pres.ShapeType.rect, { x: 1.0, y: 2.25, w: 1.5, h: 0.06, fill: { color: MID }, line: { width: 0 } });
s.addText("Meningitis", { placeholder: "title" });
s.addText("التهاب السحايا", { placeholder: "subtitle", rtlMode: true, align: "left" });
s.addText([
  { text: "Clinical presentation · Diagnosis · Treatment · Precautions", options: { breakLine: true, color: "FFFFFF", fontSize: 15 } },
  { text: "إعداد: غيث مؤيد   —   تنسيق وتصميم: BIOS", options: { rtlMode: true, color: SOFT, fontSize: 13 } },
], { placeholder: "byline" });
s.addNotes("مقدمة: التهاب السحايا — العرض السريري والتشخيص والعلاج والاحتياطات.");

// ================= 2 · misconceptions =================
pres.addSection({ title: "Misconceptions" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Misconceptions" });
s.addText("Common misconceptions", { placeholder: "title" });
s.addText("مفاهيم خاطئة شائعة عن التهاب السحايا", { placeholder: "subtitle" });
card(s, { x: 0.6, y: 1.6, w: 6.0, h: 1.55, name: "mis1" });
num(s, 1, 0.85, 1.85);
s.addText("Meningitis is not a new disease; it has existed for a long time.",
  { x: 1.32, y: 1.82, w: 5.0, h: 0.75, fontSize: 16, bold: true, color: WINE, margin: 0, isTextBox: true });
ar(s, "التهاب السحايا ليس مرضًا جديدًا؛ فهو موجود منذ زمن طويل.", { x: 0.85, y: 2.62, w: 5.45 });
card(s, { x: 0.6, y: 3.35, w: 6.0, h: 1.9, name: "mis2" });
num(s, 2, 0.85, 3.6);
s.addText("It seems to have become more of a social media trend than a reflection of its actual prevalence.",
  { x: 1.32, y: 3.57, w: 5.0, h: 1.0, fontSize: 16, bold: true, color: WINE, margin: 0, isTextBox: true });
ar(s, "يبدو أنه صار موضة على مواقع التواصل أكثر مما يعكس انتشاره الحقيقي.", { x: 0.85, y: 4.62, w: 5.45 });
pic(s, "hist.jpg", { x: 6.95, y: 1.6, w: 5.75, h: 2.1, name: "historical" });
pic(s, "social.jpg", { x: 6.95, y: 3.85, w: 5.75, h: 2.55, name: "socialtrend" });
s.addNotes("نبدأ بتصحيح مفهومين شائعين: المرض قديم ومعروف، والضجة الحالية أكبر من الانتشار الفعلي.");

// ================= 3 · clinical (adults) =================
pres.addSection({ title: "Diagnosis" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Diagnosis (1) — Clinical: signs & symptoms", { placeholder: "title" });
s.addText("التشخيص السريري — العلامات والأعراض (أكثر شيوعًا عند البالغين)", { placeholder: "subtitle" });
const sx = [["Fever", "حمّى"], ["Severe headache", "صداع شديد"], ["Neck stiffness", "تيبّس الرقبة"],
            ["Photophobia", "رهاب الضوء"], ["Nausea and vomiting", "غثيان وتقيّؤ"], ["Altered mental status", "تغيّر الحالة العقلية"]];
sx.forEach((t, i) => {
  const y = 1.62 + i * 0.73;
  card(s, { x: 0.6, y, w: 6.1, h: 0.62, name: "sym" + i });
  num(s, i + 1, 0.78, y + 0.14);
  s.addText(t[0], { x: 1.25, y: y + 0.05, w: 3.3, h: 0.52, fontSize: 16, bold: true, color: WINE, valign: "middle", margin: 0, isTextBox: true });
  ar(s, t[1], { x: 4.5, y: y + 0.17, w: 2.0 });
});
card(s, { x: 0.6, y: 6.05, w: 6.1, h: 0.62, fill: "FBF0F1", line: RED, name: "warn" });
s.addText("Absence of some of these does NOT exclude meningitis",
  { x: 0.85, y: 6.1, w: 5.6, h: 0.26, fontSize: 13, bold: true, color: RED, margin: 0, isTextBox: true });
ar(s, "عدم وجود جميع هذه الأعراض لا يستبعد الإصابة بالتهاب السحايا.", { x: 0.85, y: 6.38, w: 5.6, color: RED });
pic(s, "signs.jpg", { x: 7.6, y: 1.62, w: 4.5, h: 4.52, name: "kernig" });
s.addText("Kernig & Brudzinski signs", { x: 7.6, y: 6.2, w: 4.5, h: 0.3, fontSize: 12, italic: true, color: ROSE, align: "center", margin: 0, isTextBox: true });
s.addNotes("هذه الأعراض أكثر شيوعًا عند البالغين. غياب بعضها لا ينفي التشخيص.");

// ================= 4 · babies =================
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Clinical picture in babies", { placeholder: "title" });
s.addText("العلامات عند الرضّع — قد تغيب الأعراض الكلاسيكية تمامًا", { placeholder: "subtitle" });
const bb = [["Bulging fontanelle", "انتفاخ اليافوخ"], ["Poor feeding", "ضعف الرضاعة"], ["Excessive irritability", "تهيّج شديد"],
            ["High-pitched crying", "بكاء حادّ النبرة"], ["Lethargy", "خمول"], ["Seizures", "تشنّجات"]];
bb.forEach((t, i) => {
  const x = 0.6 + (i % 2) * 3.2, y = 1.62 + Math.floor(i / 2) * 1.0;
  card(s, { x, y, w: 3.0, h: 0.85, name: "baby" + i });
  num(s, i + 1, x + 0.18, y + 0.12);
  s.addText(t[0], { x: x + 0.62, y: y + 0.07, w: 2.3, h: 0.35, fontSize: 14, bold: true, color: WINE, margin: 0, isTextBox: true });
  ar(s, t[1], { x: x + 0.1, y: y + 0.5, w: 2.75, size: 12 });
});
card(s, { x: 0.6, y: 4.85, w: 6.2, h: 1.55, fill: "FBF0F1", line: RED, name: "susp" });
s.addText("Doctors must maintain a high index of suspicion for meningitis, especially in infants and young children, as classical symptoms may be absent.",
  { x: 0.85, y: 4.98, w: 5.7, h: 0.8, fontSize: 13.5, bold: true, color: RED, margin: 0, isTextBox: true });
ar(s, "على الطبيب أن يبقى عالي الشك خاصة عند الرضّع وصغار الأطفال، فقد تغيب الأعراض الكلاسيكية.", { x: 0.85, y: 5.85, w: 5.7, color: RED, size: 12.5 });
pic(s, "baby.jpg", { x: 7.1, y: 1.62, w: 5.6, h: 3.9, name: "babysigns" });
s.addNotes("عند الرضّع الصورة مختلفة: انتفاخ اليافوخ وضعف الرضاعة والبكاء الحاد قد تكون العلامة الوحيدة.");

// ================= 5 · lumbar puncture =================
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Diagnosis (2) — Lumbar puncture", { placeholder: "title" });
s.addText("البزل القطني — الخطوة التشخيصية الحاسمة للحصول على السائل الدماغي الشوكي", { placeholder: "subtitle" });
pic(s, "lp.jpg", { x: 4.3, y: 1.6, w: 8.4, h: 5.0, name: "lp" });
card(s, { x: 0.6, y: 1.6, w: 3.4, h: 2.3, name: "lpa" });
s.addText("What it is", { x: 0.85, y: 1.8, w: 2.9, h: 0.35, fontSize: 17, bold: true, color: WINE, margin: 0, isTextBox: true });
s.addText("A needle is introduced into the lumbar subarachnoid space to obtain cerebrospinal fluid (CSF) for analysis.",
  { x: 0.85, y: 2.2, w: 2.9, h: 1.1, fontSize: 13, color: DARK, margin: 0, isTextBox: true });
card(s, { x: 0.6, y: 4.05, w: 3.4, h: 2.55, fill: "F2F5F2", line: SAGE, name: "lpb" });
s.addText("Why it matters", { x: 0.85, y: 4.25, w: 2.9, h: 0.35, fontSize: 17, bold: true, color: SAGE, margin: 0, isTextBox: true });
ar(s, "البزل القطني هو الفحص الذي يؤكّد التشخيص ويفرّق بين الالتهاب الجرثومي والفيروسي من خلال تحليل السائل.",
  { x: 0.85, y: 4.68, w: 2.9, h: 1.6, size: 12.5, color: DARK });
s.addNotes("البزل القطني هو الخطوة الثانية في التشخيص بعد التقييم السريري.");

// ================= 6 · before LP =================
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Before the lumbar puncture", { placeholder: "title" });
s.addText("ما يجب عمله قبل البزل القطني", { placeholder: "subtitle" });
card(s, { x: 0.6, y: 1.6, w: 7.0, h: 1.15, fill: "FBF0F1", line: RED, name: "kill" });
s.addText("“If you do a lumbar puncture — you kill the patient.”",
  { x: 0.9, y: 1.72, w: 6.4, h: 0.45, fontSize: 19, bold: true, color: RED, margin: 0, isTextBox: true });
ar(s, "البزل مع وجود ارتفاع في الضغط داخل القحف قد يؤدّي إلى انفتاق الدماغ.", { x: 0.9, y: 2.25, w: 6.4, color: RED });
s.addText("Must do a neurological examination first", { x: 0.6, y: 3.0, w: 7.0, h: 0.42, fontSize: 19, bold: true, color: WINE, margin: 0, isTextBox: true });
[["Fundoscopic examination", "papilledema", "تنظير قاع العين — وذمة حليمة العصب البصري"],
 ["CT-scan", "before the puncture", "التصوير المقطعي قبل إجراء البزل"]].forEach((t, i) => {
  const y = 3.55 + i * 1.35;
  card(s, { x: 0.6, y, w: 7.0, h: 1.15, name: "neu" + i });
  num(s, i + 1, 0.85, y + 0.2);
  s.addText([{ text: t[0] + "  ", options: { bold: true, fontSize: 17, color: WINE } },
             { text: "(" + t[1] + ")", options: { fontSize: 14, color: ROSE } }],
    { x: 1.32, y: y + 0.14, w: 6.0, h: 0.4, margin: 0, isTextBox: true });
  ar(s, t[2], { x: 0.9, y: y + 0.62, w: 6.4 });
});
pic(s, "neuro.jpg", { x: 7.95, y: 1.6, w: 4.75, h: 4.9, name: "fundoscopy" });
s.addNotes("قاعدة أمان: فحص عصبي وتنظير قاع العين ثم CT قبل البزل، تجنّبًا للانفتاق.");

// ================= 7 · CSF table =================
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("CSF findings — bacterial vs viral", { placeholder: "title" });
s.addText("موجودات السائل الدماغي الشوكي — الجرثومي مقابل الفيروسي", { placeholder: "subtitle" });
const hdr = (t) => ({ text: t, options: { bold: true, color: "FFFFFF", fill: { color: WINE }, fontSize: 14, align: "center", valign: "middle" } });
const rows = [
  [hdr("CSF parameter"), hdr("Bacterial meningitis"), hdr("Viral meningitis")],
  ["Appearance", "Cloudy or turbid", "Clear"],
  ["Opening pressure", "Increased", "Normal or slightly increased"],
  ["WBC count (cells/µL)", "Increased (typically 1,000–5,000)", "Increased (typically 10–1,000)"],
  ["Predominant WBC type", "Neutrophils (PMNs)", "Lymphocytes"],
  ["Protein (mg/dL)", "Increased (typically >100)", "Normal or slightly increased (40–100)"],
  ["Glucose (mg/dL)", "Decreased (typically <40)", "Usually normal (typically ≥45)"],
  ["CSF-to-blood glucose ratio", "Decreased (usually <0.4)", "Usually normal (≥0.6)"],
  ["Gram stain", "May be positive (bacteria seen)", "Negative"],
  ["Bacterial culture", "May be positive (identifies the organism)", "Negative"],
].map((r, i) => i === 0 ? r : r.map((c, j) => ({
  text: c, options: { fontSize: 12.5, color: DARK, bold: j === 0, align: j === 0 ? "left" : "center",
  valign: "middle", fill: { color: i % 2 ? "FFFFFF" : OAT } } })));
s.addTable(rows, { x: 0.6, y: 1.6, w: 12.1, colW: [3.5, 4.3, 4.3], rowH: 0.45,
  border: { type: "solid", color: SOFT, pt: 1 }, margin: 0.07, autoPage: false });
s.addNotes("الجدول هو مفتاح التفريق بين الجرثومي والفيروسي: العكارة، كثرة العدلات، البروتين العالي والسكر المنخفض تعني جرثوميًا.");

// ================= 8 · blood =================
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Diagnosis (3) — Blood investigations", { placeholder: "title" });
s.addText("الفحوص الدموية في التهاب السحايا", { placeholder: "subtitle" });
const grp = (x, y, w, h, title, titleAr, color, items) => {
  card(s, { x, y, w, h, fill: "FFFFFF", line: color, name: "grp" + title });
  s.addShape(pres.ShapeType.roundRect, { x: x + 0.22, y: y + 0.2, w: w - 0.44, h: 0.42, rectRadius: 0.08, fill: { color }, line: { width: 0 } });
  s.addText(title, { x: x + 0.3, y: y + 0.23, w: w - 1.0, h: 0.36, fontSize: 14, bold: true, color: "FFFFFF", valign: "middle", margin: 0, isTextBox: true });
  ar(s, titleAr, { x: x + 0.3, y: y + 0.29, w: w - 0.7, size: 12, color: "FFFFFF" });
  items.forEach((it, i) => {
    const yy = y + 0.78 + i * 0.62;
    s.addText("•", { x: x + 0.25, y: yy, w: 0.2, h: 0.3, fontSize: 16, bold: true, color, margin: 0, isTextBox: true });
    s.addText(it[0], { x: x + 0.5, y: yy - 0.02, w: w - 0.8, h: 0.3, fontSize: 14.5, bold: true, color: WINE, margin: 0, isTextBox: true });
    ar(s, it[1], { x: x + 0.3, y: yy + 0.28, w: w - 0.6, size: 11.5 });
  });
};
grp(0.6, 1.6, 4.0, 3.5, "Decreased  ↓", "نازلة", ROSE,
    [["Leukopenia", "نقص الكريات البيض"], ["Thrombocytopenia", "نقص الصفيحات"], ["Hypoalbuminemia", "نقص الألبومين"], ["Hypocalcemia", "نقص الكالسيوم"]]);
grp(4.9, 1.6, 4.0, 3.5, "Increased  ↑", "مرتفعة", WINE,
    [["Leukocytosis", "كثرة الكريات البيض"], ["Elevated ESR", "ارتفاع سرعة الترسيب"], ["Elevated CRP", "ارتفاع البروتين التفاعلي C"]]);
grp(9.2, 1.6, 3.5, 3.5, "Metabolic", "اضطراب أيضي", SAGE,
    [["Metabolic acidosis", "حُماض استقلابي"]]);
card(s, { x: 0.6, y: 5.35, w: 12.1, h: 1.05, name: "bloodnote" });
s.addText([{ text: "Why ESR and CRP rise:  ", options: { bold: true, color: WINE, fontSize: 14 } },
           { text: "because of the infection — both are acute-phase markers, not specific to meningitis.", options: { color: DARK, fontSize: 14 } }],
  { x: 0.9, y: 5.5, w: 11.5, h: 0.35, margin: 0, isTextBox: true });
ar(s, "ارتفاع سرعة الترسيب والبروتين التفاعلي سببه الالتهاب نفسه، وهما دلالتان عامّتان غير نوعيّتين للمرض.", { x: 0.9, y: 5.92, w: 11.5 });
s.addNotes("لاحظ التقسيم: مجموعة نازلة ومجموعة مرتفعة، مع الحُماض الاستقلابي. كلها غير نوعية لكنها تدعم التشخيص.");

// ================= 9 · urine =================
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Diagnosis (4) — Urine examination", { placeholder: "title" });
s.addText("فحص الإدرار", { placeholder: "subtitle" });
[["Hematuria", "بيلة دموية — وجود دم في الإدرار"], ["Proteinuria", "بيلة بروتينية — تسرّب البروتين في الإدرار"]].forEach((t, i) => {
  const y = 1.7 + i * 1.35;
  card(s, { x: 0.6, y, w: 6.3, h: 1.1, name: "ur" + i });
  num(s, i + 1, 0.85, y + 0.18);
  s.addText(t[0], { x: 1.32, y: y + 0.12, w: 4.8, h: 0.4, fontSize: 19, bold: true, color: WINE, margin: 0, isTextBox: true });
  ar(s, t[1], { x: 0.9, y: y + 0.6, w: 5.7 });
});
s.addShape(pres.ShapeType.rightArrow, { x: 7.15, y: 2.3, w: 0.8, h: 0.5, fill: { color: MID }, line: { width: 0 } });
card(s, { x: 8.15, y: 1.7, w: 4.55, h: 1.7, fill: "FBF0F1", line: RED, name: "kidney" });
s.addText("Kidney damage", { x: 8.45, y: 2.0, w: 3.9, h: 0.45, fontSize: 22, bold: true, color: RED, margin: 0, isTextBox: true });
ar(s, "دلالة على تأذّي الكلية", { x: 8.45, y: 2.6, w: 3.9, color: RED, size: 14 });
pic(s, "urine.jpg", { x: 0.6, y: 4.4, w: 2.3, h: 2.1, name: "urinetube" });
card(s, { x: 3.1, y: 4.5, w: 9.6, h: 2.0, name: "urnote" });
s.addText("Both findings are part of the systemic involvement of severe infection; they point to renal injury and are followed with the rest of the laboratory work-up.",
  { x: 3.4, y: 4.72, w: 9.0, h: 0.8, fontSize: 14, color: DARK, margin: 0, isTextBox: true });
ar(s, "كلا الموجودَين جزء من الإصابة الجهازية في الإنتان الشديد، ويدلّان على تأذٍّ كلوي يُتابَع مع بقيّة الفحوص المختبرية.",
  { x: 3.4, y: 5.65, w: 9.0, h: 0.6, size: 13 });
s.addNotes("البيلة الدموية والبروتينية تدلّان على تأذّي الكلية في سياق الإنتان.");

// ================= 10 · differential diagnosis =================
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Differential diagnosis", { placeholder: "title" });
s.addText("التشخيص التفريقي", { placeholder: "subtitle" });
const dd = [
  ["Meningitis caused by other bacteria", "Gram-negative bacteria · Streptococcus pneumoniae · Staphylococcus aureus · Group A Streptococcus", "التهاب سحايا بجراثيم أخرى"],
  ["Tubercular meningitis", "Tuberculous involvement of the meninges", "التهاب السحايا السلّي"],
  ["Viral meningitis", "Usually a milder, self-limiting course", "التهاب السحايا الفيروسي"],
];
dd.forEach((t, i) => {
  const y = 1.75 + i * 1.6;
  card(s, { x: 0.6, y, w: 12.1, h: 1.35, name: "dd" + i });
  num(s, i + 1, 0.9, y + 0.28, i === 0 ? WINE : (i === 1 ? ROSE : SAGE));
  s.addText(t[0], { x: 1.45, y: y + 0.18, w: 7.0, h: 0.4, fontSize: 19, bold: true, color: WINE, margin: 0, isTextBox: true });
  s.addText(t[1], { x: 1.45, y: y + 0.63, w: 8.2, h: 0.55, fontSize: 13, italic: true, color: DARK, margin: 0, isTextBox: true });
  ar(s, t[2], { x: 9.0, y: y + 0.45, w: 3.4, size: 15 });
});
s.addNotes("التشخيص التفريقي: جراثيم أخرى، السلّ، والفيروسي.");

// ================= 11 · treatment =================
pres.addSection({ title: "Treatment" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Treatment" });
s.addText("Treatment — empirical antibiotic therapy", { placeholder: "title" });
s.addText("العلاج التجريبي بالمضادات الحيوية — الفئة العمرية من شهر إلى 49 سنة", { placeholder: "subtitle" });
const drug = [["Cefotaxime", "200 mg/kg/24 h"], ["Ceftriaxone", "100 mg/kg/24 h"],
               ["Vancomycin", "15–20 mg/kg every 8–12 h"], ["Penicillin G", "250,000–400,000 U/kg/24 h"]];
drug.forEach((d, i) => {
  const y = 1.65 + i * 1.0;
  card(s, { x: 0.6, y, w: 8.2, h: 0.85, name: "dr" + i });
  num(s, i + 1, 0.82, y + 0.25);
  s.addText(d[0], { x: 1.3, y: y + 0.2, w: 2.9, h: 0.45, fontSize: 19, bold: true, color: WINE, valign: "middle", margin: 0, isTextBox: true });
  s.addShape(pres.ShapeType.roundRect, { x: 4.3, y: y + 0.17, w: 4.25, h: 0.5, rectRadius: 0.08, fill: { color: SOFT }, line: { width: 0 } });
  s.addText(d[1], { x: 4.4, y: y + 0.2, w: 4.05, h: 0.45, fontSize: 15, bold: true, color: WINE, align: "center", valign: "middle", margin: 0, isTextBox: true });
});
card(s, { x: 0.6, y: 5.7, w: 8.2, h: 0.95, fill: "F2F5F2", line: SAGE, name: "listeria" });
s.addText([{ text: "Add ampicillin ", options: { bold: true, color: SAGE, fontSize: 15 } },
           { text: "for < 1 month and > 50 years — to cover ", options: { color: DARK, fontSize: 14 } },
           { text: "Listeria monocytogenes", options: { italic: true, bold: true, color: DARK, fontSize: 14 } }],
  { x: 0.9, y: 5.82, w: 7.6, h: 0.35, margin: 0, isTextBox: true });
ar(s, "يُضاف الأمبيسلين لمن هم دون الشهر وفوق الخمسين لتغطية الليستيريا.", { x: 0.9, y: 6.2, w: 7.6, color: SAGE });
pic(s, "cefo.jpg", { x: 9.3, y: 2.3, w: 3.4, h: 3.4, name: "cefotaxime" });
s.addNotes("العلاج التجريبي يبدأ فورًا قبل ظهور نتائج الزرع. انتبه لإضافة الأمبيسلين في طرفَي العمر.");

// ================= 12 · supportive =================
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Treatment" });
s.addText("Supportive treatment", { placeholder: "title" });
s.addText("العلاج المساند", { placeholder: "subtitle" });
card(s, { x: 0.6, y: 1.6, w: 8.3, h: 2.15, name: "steroid" });
s.addText("1 · Corticosteroids — dexamethasone", { x: 0.9, y: 1.75, w: 6.0, h: 0.4, fontSize: 18, bold: true, color: WINE, margin: 0, isTextBox: true });
s.addText([{ text: "Adults: ", options: { bold: true, color: WINE, fontSize: 14 } },
           { text: "10 mg every 6 h for 4 days", options: { color: DARK, fontSize: 14, breakLine: true } },
           { text: "Children: ", options: { bold: true, color: WINE, fontSize: 14 } },
           { text: "0.15 mg/kg every 6 h for 4 days", options: { color: DARK, fontSize: 14 } }],
  { x: 0.9, y: 2.2, w: 5.2, h: 0.75, margin: 0, isTextBox: true, lineSpacingMultiple: 1.15 });
s.addShape(pres.ShapeType.roundRect, { x: 0.9, y: 3.05, w: 7.7, h: 0.55, rectRadius: 0.08, fill: { color: "FBF0F1" }, line: { color: RED, width: 1 } });
s.addText("Give it before or with the first dose of antibiotics — never after", { x: 1.05, y: 3.08, w: 4.6, h: 0.5, fontSize: 13, bold: true, color: RED, valign: "middle", margin: 0, isTextBox: true });
ar(s, "يُعطى قبل المضاد الحيوي أو معه، لا بعده.", { x: 5.7, y: 3.2, w: 2.75, color: RED });
const sup = [["2 · Maintenance of blood pressure", "IV fluids · Vasopressors", "الحفاظ على ضغط الدم"],
             ["3 · Reduction of cerebral edema", "Mannitol · Steroids", "تقليل وذمة الدماغ"],
             ["4 · Anticonvulsant therapy", "For seizure control", "العلاج المضاد للتشنّج"]];
sup.forEach((t, i) => {
  const y = 3.95 + i * 0.92;
  card(s, { x: 0.6, y, w: 8.3, h: 0.78, name: "sup" + i });
  s.addText(t[0], { x: 0.9, y: y + 0.06, w: 4.3, h: 0.32, fontSize: 15.5, bold: true, color: WINE, margin: 0, isTextBox: true });
  s.addText(t[1], { x: 0.9, y: y + 0.42, w: 4.3, h: 0.3, fontSize: 13, color: DARK, margin: 0, isTextBox: true });
  ar(s, t[2], { x: 5.3, y: y + 0.24, w: 3.3, size: 13.5 });
});
pic(s, "dexa.jpg", { x: 9.3, y: 1.6, w: 3.4, h: 3.4, name: "dexamethasone" });
card(s, { x: 9.3, y: 5.2, w: 3.4, h: 1.45, fill: "F2F5F2", line: SAGE, name: "siadh" });
s.addText("Watch fluid balance to prevent SIADH", { x: 9.5, y: 5.35, w: 3.0, h: 0.6, fontSize: 13.5, bold: true, color: SAGE, margin: 0, isTextBox: true });
s.addText("syndrome of inappropriate antidiuretic hormone secretion", { x: 9.5, y: 5.95, w: 3.0, h: 0.6, fontSize: 11, italic: true, color: DARK, margin: 0, isTextBox: true });
s.addNotes("الستيرويد قبل المضاد أو معه. مراقبة السوائل تمنع متلازمة الإفراز غير الملائم للهرمون المضاد للإدرار.");

// ================= 13 · precautions =================
pres.addSection({ title: "Precautions" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Precautions" });
s.addText("Precautions — especially meningococcal meningitis", { placeholder: "title" });
s.addText("الاحتياطات، خاصّة في التهاب السحايا بالمكوّرات السحائية", { placeholder: "subtitle" });
const pc = [["Droplet precautions", "احتياطات الرذاذ"],
            ["Patient isolation until 24 h after effective antibiotics", "عزل المريض حتى 24 ساعة من بدء المضاد الفعّال"],
            ["Surgical mask", "ارتداء الكمّامة الجراحية"],
            ["Hand hygiene — wash and sanitize regularly", "نظافة اليدين بالغسل والتعقيم باستمرار"],
            ["Avoid sharing personal items", "تجنّب مشاركة الأغراض الشخصية"],
            ["Chemoprophylaxis for close contacts — rifampicin, ciprofloxacin or ceftriaxone", "وقاية دوائية للمخالطين القريبين"],
            ["Vaccination — meningococcal, pneumococcal and Hib", "التطعيم: السحائي والرئوي والمستدمية النزلية ب"]];
pc.forEach((t, i) => {
  const y = 1.58 + i * 0.76;
  card(s, { x: 0.6, y, w: 7.5, h: 0.68, name: "pc" + i });
  num(s, i + 1, 0.78, y + 0.17, i >= 5 ? SAGE : WINE);
  s.addText(t[0], { x: 1.25, y: y + 0.03, w: 3.75, h: 0.62, fontSize: 12.5, bold: true, color: WINE, valign: "middle", margin: 0, isTextBox: true });
  ar(s, t[1], { x: 5.05, y: y + 0.09, w: 2.85, h: 0.5, size: 11 });
});
pic(s, "precaution.jpg", { x: 8.45, y: 2.45, w: 4.25, h: 2.39, name: "precautions" });
s.addNotes("الاحتياطات الأهم: الرذاذ والعزل 24 ساعة والوقاية الدوائية للمخالطين واللقاحات.");

// ================= 14 · thank you =================
pres.addSection({ title: "Closing" });
s = pres.addSlide({ masterName: "CLOSING", sectionTitle: "Closing" });
s.addImage({ path: IMG + "logo_light.png", x: 5.4, y: 1.2, w: 2.5, h: 1.7 });
s.addText("Thank you", { placeholder: "title" });
s.addText("شكرًا لإصغائكم", { placeholder: "subtitle", rtlMode: true });
s.addShape(pres.ShapeType.rect, { x: 6.15, y: 5.25, w: 1.0, h: 0.05, fill: { color: MID }, line: { width: 0 } });
s.addText("BIOS · Telegram @BIOS0t", { x: 0.8, y: 5.55, w: 11.7, h: 0.4, fontSize: 15, color: SOFT, align: "center", margin: 0, isTextBox: true });
s.addNotes("شكرًا.");

(async () => {
  const out = __dirname + "/BIOS - Meningitis.pptx";
  await pres.writeFile({ fileName: out });
  const { applyTheme } = require("/root/.claude/skills/synced/04aab221-5186-442c-876a-8a1f76832ea2_4b2c4af6-3316-468c-80ba-66f4d376165a/pptx/scripts/apply_theme.js");
  await applyTheme(out, THEME);
  console.log("written", out);
})();

```
