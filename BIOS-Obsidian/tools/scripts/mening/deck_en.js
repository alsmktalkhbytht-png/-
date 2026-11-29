const pptxgen = require("pptxgenjs");
const IMG = __dirname + "/img/";

const THEME = {
  name: "Wine & Oat",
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
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Meningitis";

pres.defineSlideMaster({
  title: "TITLE_DARK", background: { color: WINE },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 1.1, y: 2.7, w: 11.1, h: 1.3, fontSize: 60, bold: true, color: "FFFFFF", align: "left", margin: 0 } } },
    { placeholder: { options: { name: "subtitle", type: "body", x: 1.1, y: 4.05, w: 11.1, h: 0.6, fontSize: 21, color: MID, align: "left", margin: 0 } } },
    { placeholder: { options: { name: "byline", type: "body", x: 1.1, y: 5.6, w: 11.1, h: 0.5, fontSize: 15, color: SOFT, align: "left", margin: 0 } } },
  ],
});

pres.defineSlideMaster({
  title: "CONTENT", background: { color: "FFFFFF" },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.4, w: 12.1, h: 0.7, fontSize: 34, bold: true, color: WINE, align: "left", margin: 0, valign: "middle" } } },
    { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 1.35, w: 12.1, h: 5.4, fontSize: 16, color: DARK, align: "left", margin: 0 } } },
  ],
  slideNumber: { x: 12.5, y: 6.95, w: 0.4, h: 0.3, fontSize: 11, color: MID, align: "right" },
});

pres.defineSlideMaster({
  title: "CLOSING", background: { color: WINE },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 3.05, w: 11.7, h: 1.4, fontSize: 64, bold: true, color: "FFFFFF", align: "center", margin: 0 } } },
  ],
});

const card = (s, o) => s.addShape(pres.ShapeType.roundRect, {
  x: o.x, y: o.y, w: o.w, h: o.h, rectRadius: 0.1,
  fill: { color: o.fill || OAT }, line: { color: o.line || SOFT, width: 1 }, objectName: o.name,
});
const num = (s, n, x, y, color) => {
  s.addShape(pres.ShapeType.ellipse, { x, y, w: 0.36, h: 0.36, fill: { color: color || WINE }, line: { width: 0 } });
  s.addText(String(n), { x, y, w: 0.36, h: 0.36, fontSize: 14, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, isTextBox: true });
};
const pic = (s, f, o) => s.addImage({ path: IMG + f, x: o.x, y: o.y, w: o.w, h: o.h, sizing: { type: "contain", w: o.w, h: o.h },
  shadow: { type: "outer", color: "000000", opacity: 0.18, blur: 10, offset: 2, angle: 90 }, objectName: o.name });
const cap = (s, t, o) => s.addText(t, { x: o.x, y: o.y, w: o.w, h: 0.3, fontSize: 12, italic: true, color: ROSE, align: "center", margin: 0, isTextBox: true });

// ---------------- 1 title ----------------
pres.addSection({ title: "Opening" });
let s = pres.addSlide({ masterName: "TITLE_DARK", sectionTitle: "Opening" });
s.addShape(pres.ShapeType.rect, { x: 1.1, y: 2.4, w: 1.6, h: 0.06, fill: { color: MID }, line: { width: 0 } });
s.addText("Meningitis", { placeholder: "title" });
s.addText("Clinical presentation · Diagnosis · Treatment · Precautions", { placeholder: "subtitle" });
s.addText("Prepared by: Ghaith Muayid", { placeholder: "byline" });
s.addNotes("Introduction: clinical presentation, diagnosis, treatment and precautions.");

// ---------------- 2 misconceptions ----------------
pres.addSection({ title: "Misconceptions" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Misconceptions" });
s.addText("Common misconceptions", { placeholder: "title" });
card(s, { x: 0.6, y: 1.45, w: 5.9, h: 1.5, name: "mis1" });
num(s, 1, 0.9, 1.75);
s.addText("Meningitis is not a new disease; it has existed for a long time.",
  { x: 1.45, y: 1.68, w: 4.7, h: 1.05, fontSize: 18, bold: true, color: WINE, valign: "middle", margin: 0, isTextBox: true });
card(s, { x: 0.6, y: 3.2, w: 5.9, h: 1.75, name: "mis2" });
num(s, 2, 0.9, 3.5);
s.addText("It seems to have become more of a social media trend than a reflection of its actual prevalence.",
  { x: 1.45, y: 3.42, w: 4.7, h: 1.3, fontSize: 18, bold: true, color: WINE, valign: "middle", margin: 0, isTextBox: true });
pic(s, "hist.jpg", { x: 6.9, y: 1.45, w: 5.8, h: 2.1, name: "historical" });
pic(s, "social.jpg", { x: 6.9, y: 3.7, w: 5.8, h: 2.75, name: "socialtrend" });
s.addNotes("Two misconceptions to correct: the disease is old and well known, and the current noise is larger than its real prevalence.");

// ---------------- 3 clinical ----------------
pres.addSection({ title: "Diagnosis" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Diagnosis (1) — Clinical: signs & symptoms", { placeholder: "title" });
s.addText("More common in adults", { x: 0.6, y: 1.2, w: 6.2, h: 0.35, fontSize: 15, italic: true, color: ROSE, margin: 0, isTextBox: true });
["Fever", "Severe headache", "Neck stiffness", "Photophobia", "Nausea and vomiting", "Altered mental status"].forEach((t, i) => {
  const y = 1.7 + i * 0.75;
  card(s, { x: 0.6, y, w: 6.2, h: 0.62, name: "sym" + i });
  num(s, i + 1, 0.8, y + 0.13);
  s.addText(t, { x: 1.3, y: y + 0.04, w: 4.7, h: 0.54, fontSize: 18, bold: true, color: WINE, valign: "middle", margin: 0, isTextBox: true });
});
card(s, { x: 0.6, y: 6.2, w: 6.2, h: 0.55, fill: "FBF0F1", line: RED, name: "warn" });
s.addText("Absence of some of these does NOT exclude meningitis",
  { x: 0.85, y: 6.24, w: 5.7, h: 0.47, fontSize: 14, bold: true, color: RED, valign: "middle", margin: 0, isTextBox: true });
pic(s, "signs.jpg", { x: 7.6, y: 1.5, w: 4.6, h: 4.62, name: "kernig" });
cap(s, "Kernig & Brudzinski signs", { x: 7.6, y: 6.2, w: 4.6 });
s.addNotes("These are more common in adults; the absence of some of them does not rule out the diagnosis.");

// ---------------- 4 babies ----------------
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Clinical picture in babies", { placeholder: "title" });
["Bulging fontanelle", "Poor feeding", "Excessive irritability", "High-pitched crying", "Lethargy", "Seizures"].forEach((t, i) => {
  const x = 0.6 + (i % 2) * 3.3, y = 1.5 + Math.floor(i / 2) * 0.95;
  card(s, { x, y, w: 3.1, h: 0.72, name: "baby" + i });
  num(s, i + 1, x + 0.2, y + 0.18);
  s.addText(t, { x: x + 0.68, y: y + 0.06, w: 2.3, h: 0.6, fontSize: 15, bold: true, color: WINE, valign: "middle", margin: 0, isTextBox: true });
});
card(s, { x: 0.6, y: 4.6, w: 6.4, h: 1.5, fill: "FBF0F1", line: RED, name: "susp" });
s.addText("Doctors must maintain a high index of suspicion for meningitis, especially in infants and young children, as classical symptoms may be absent.",
  { x: 0.9, y: 4.75, w: 5.8, h: 1.2, fontSize: 15, bold: true, color: RED, valign: "middle", margin: 0, isTextBox: true });
pic(s, "baby.jpg", { x: 7.2, y: 1.5, w: 5.5, h: 3.85, name: "babysigns" });
s.addNotes("In infants the picture is different: a bulging fontanelle, poor feeding and high-pitched crying may be the only clue.");

// ---------------- 5 lumbar puncture ----------------
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Diagnosis (2) — Lumbar puncture", { placeholder: "title" });
pic(s, "lp.jpg", { x: 4.4, y: 1.4, w: 8.3, h: 5.1, name: "lp" });
card(s, { x: 0.6, y: 1.4, w: 3.5, h: 2.35, name: "lpa" });
s.addText("What it is", { x: 0.85, y: 1.6, w: 3.0, h: 0.4, fontSize: 19, bold: true, color: WINE, margin: 0, isTextBox: true });
s.addText("A needle is introduced into the lumbar subarachnoid space to obtain cerebrospinal fluid (CSF) for analysis.",
  { x: 0.85, y: 2.05, w: 3.0, h: 1.2, fontSize: 14, color: DARK, margin: 0, isTextBox: true });
card(s, { x: 0.6, y: 3.95, w: 3.5, h: 2.55, fill: "F2F5F2", line: SAGE, name: "lpb" });
s.addText("Why it matters", { x: 0.85, y: 4.15, w: 3.0, h: 0.4, fontSize: 19, bold: true, color: SAGE, margin: 0, isTextBox: true });
s.addText("It is the test that confirms the diagnosis and separates bacterial from viral meningitis through analysis of the fluid.",
  { x: 0.85, y: 4.6, w: 3.0, h: 1.6, fontSize: 14, color: DARK, margin: 0, isTextBox: true });
s.addNotes("Lumbar puncture is the second diagnostic step after the clinical assessment.");

// ---------------- 6 before LP ----------------
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Before the lumbar puncture", { placeholder: "title" });
card(s, { x: 0.6, y: 1.4, w: 7.1, h: 0.95, fill: "FBF0F1", line: RED, name: "kill" });
s.addText("“If you do a lumbar puncture — you kill the patient.”",
  { x: 0.9, y: 1.5, w: 6.5, h: 0.75, fontSize: 21, bold: true, color: RED, valign: "middle", margin: 0, isTextBox: true });
s.addText("A puncture in the presence of raised intracranial pressure may cause brain herniation.",
  { x: 0.6, y: 2.5, w: 7.1, h: 0.35, fontSize: 14, italic: true, color: ROSE, margin: 0, isTextBox: true });
s.addText("Must do a neurological examination first", { x: 0.6, y: 3.1, w: 7.1, h: 0.45, fontSize: 21, bold: true, color: WINE, margin: 0, isTextBox: true });
[["Fundoscopic examination", "looking for papilledema"], ["CT-scan", "before the puncture"]].forEach((t, i) => {
  const y = 3.75 + i * 1.3;
  card(s, { x: 0.6, y, w: 7.1, h: 1.05, name: "neu" + i });
  num(s, i + 1, 0.85, y + 0.33);
  s.addText(t[0], { x: 1.35, y: y + 0.14, w: 5.9, h: 0.4, fontSize: 19, bold: true, color: WINE, margin: 0, isTextBox: true });
  s.addText(t[1], { x: 1.35, y: y + 0.58, w: 5.9, h: 0.35, fontSize: 14, color: DARK, margin: 0, isTextBox: true });
});
pic(s, "neuro.jpg", { x: 8.0, y: 1.4, w: 4.7, h: 4.85, name: "fundoscopy" });
s.addNotes("Safety rule: neurological examination and fundoscopy, then CT, before the puncture.");

// ---------------- 7 CSF table ----------------
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("CSF findings — bacterial vs viral", { placeholder: "title" });
const hdr = (t) => ({ text: t, options: { bold: true, color: "FFFFFF", fill: { color: WINE }, fontSize: 15, align: "center", valign: "middle" } });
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
  text: c, options: { fontSize: 13.5, color: DARK, bold: j === 0, align: j === 0 ? "left" : "center",
  valign: "middle", fill: { color: i % 2 ? "FFFFFF" : OAT } } })));
s.addTable(rows, { x: 0.6, y: 1.4, w: 12.1, colW: [3.5, 4.3, 4.3], rowH: 0.49,
  border: { type: "solid", color: SOFT, pt: 1 }, margin: 0.08, autoPage: false });
s.addNotes("This table is the key to separating bacterial from viral: turbidity, neutrophils, high protein and low glucose mean bacterial.");

// ---------------- 8 blood ----------------
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Diagnosis (3) — Blood investigations", { placeholder: "title" });
const grp = (x, y, w, h, title, color, items) => {
  card(s, { x, y, w, h, fill: "FFFFFF", line: color, name: "grp" + title });
  s.addShape(pres.ShapeType.roundRect, { x: x + 0.22, y: y + 0.22, w: w - 0.44, h: 0.48, rectRadius: 0.08, fill: { color }, line: { width: 0 } });
  s.addText(title, { x: x + 0.22, y: y + 0.22, w: w - 0.44, h: 0.48, fontSize: 16, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, isTextBox: true });
  items.forEach((it, i) => {
    const yy = y + 0.92 + i * 0.6;
    s.addText("•", { x: x + 0.3, y: yy, w: 0.2, h: 0.32, fontSize: 18, bold: true, color, margin: 0, isTextBox: true });
    s.addText(it, { x: x + 0.58, y: yy - 0.01, w: w - 0.85, h: 0.34, fontSize: 15.5, bold: true, color: WINE, margin: 0, isTextBox: true });
  });
};
grp(0.6, 1.45, 4.0, 3.3, "Decreased  ↓", ROSE, ["Leukopenia", "Thrombocytopenia", "Hypoalbuminemia", "Hypocalcemia"]);
grp(4.9, 1.45, 4.0, 3.3, "Increased  ↑", WINE, ["Leukocytosis", "Elevated ESR", "Elevated CRP"]);
grp(9.2, 1.45, 3.5, 3.3, "Metabolic", SAGE, ["Metabolic acidosis"]);
card(s, { x: 0.6, y: 5.1, w: 12.1, h: 1.0, name: "bloodnote" });
s.addText([{ text: "Why ESR and CRP rise:  ", options: { bold: true, color: WINE, fontSize: 15 } },
           { text: "because of the infection — both are acute-phase markers, not specific to meningitis.", options: { color: DARK, fontSize: 15 } }],
  { x: 0.9, y: 5.25, w: 11.5, h: 0.7, valign: "middle", margin: 0, isTextBox: true });
s.addNotes("Note the split: a decreased group and an increased group, plus metabolic acidosis. All are non-specific but supportive.");

// ---------------- 9 urine ----------------
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Diagnosis (4) — Urine examination", { placeholder: "title" });
["Hematuria", "Proteinuria"].forEach((t, i) => {
  const y = 1.55 + i * 1.25;
  card(s, { x: 0.6, y, w: 6.2, h: 0.95, name: "ur" + i });
  num(s, i + 1, 0.9, y + 0.3);
  s.addText(t, { x: 1.45, y: y + 0.1, w: 4.5, h: 0.75, fontSize: 22, bold: true, color: WINE, valign: "middle", margin: 0, isTextBox: true });
});
s.addShape(pres.ShapeType.rightArrow, { x: 7.1, y: 2.1, w: 0.85, h: 0.55, fill: { color: MID }, line: { width: 0 } });
card(s, { x: 8.2, y: 1.55, w: 4.5, h: 1.65, fill: "FBF0F1", line: RED, name: "kidney" });
s.addText("Kidney damage", { x: 8.45, y: 1.55, w: 4.0, h: 1.65, fontSize: 24, bold: true, color: RED, valign: "middle", margin: 0, isTextBox: true });
pic(s, "urine.jpg", { x: 0.6, y: 4.25, w: 2.3, h: 2.1, name: "urinetube" });
card(s, { x: 3.2, y: 4.25, w: 9.5, h: 2.1, name: "urnote" });
s.addText("Both findings are part of the systemic involvement of severe infection; they point to renal injury and are followed with the rest of the laboratory work-up.",
  { x: 3.55, y: 4.45, w: 8.9, h: 1.7, fontSize: 15, color: DARK, valign: "middle", margin: 0, isTextBox: true });
s.addNotes("Hematuria and proteinuria point to renal injury in the setting of sepsis.");

// ---------------- 10 differential ----------------
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Diagnosis" });
s.addText("Differential diagnosis", { placeholder: "title" });
[["Meningitis caused by other bacteria", "Gram-negative bacteria · Streptococcus pneumoniae · Staphylococcus aureus · Group A Streptococcus"],
 ["Tubercular meningitis", "Tuberculous involvement of the meninges"],
 ["Viral meningitis", "Usually a milder, self-limiting course"]].forEach((t, i) => {
  const y = 1.6 + i * 1.65;
  card(s, { x: 0.6, y, w: 12.1, h: 1.35, name: "dd" + i });
  num(s, i + 1, 0.95, y + 0.3, i === 0 ? WINE : (i === 1 ? ROSE : SAGE));
  s.addText(t[0], { x: 1.55, y: y + 0.2, w: 10.2, h: 0.45, fontSize: 21, bold: true, color: WINE, margin: 0, isTextBox: true });
  s.addText(t[1], { x: 1.55, y: y + 0.7, w: 10.2, h: 0.5, fontSize: 14, italic: true, color: DARK, margin: 0, isTextBox: true });
});
s.addNotes("Differential diagnosis: other bacteria, tuberculosis and viral meningitis.");

// ---------------- 11 treatment ----------------
pres.addSection({ title: "Treatment" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Treatment" });
s.addText("Treatment — empirical antibiotic therapy", { placeholder: "title" });
s.addText("Age group: 1 month – 49 years", { x: 0.6, y: 1.18, w: 8.2, h: 0.35, fontSize: 15, italic: true, color: ROSE, margin: 0, isTextBox: true });
[["Cefotaxime", "200 mg/kg/24 h"], ["Ceftriaxone", "100 mg/kg/24 h"],
 ["Vancomycin", "15–20 mg/kg every 8–12 h"], ["Penicillin G", "250,000–400,000 U/kg/24 h"]].forEach((d, i) => {
  const y = 1.7 + i * 1.02;
  card(s, { x: 0.6, y, w: 8.2, h: 0.86, name: "dr" + i });
  num(s, i + 1, 0.85, y + 0.25);
  s.addText(d[0], { x: 1.35, y: y + 0.18, w: 2.9, h: 0.5, fontSize: 20, bold: true, color: WINE, valign: "middle", margin: 0, isTextBox: true });
  s.addShape(pres.ShapeType.roundRect, { x: 4.3, y: y + 0.17, w: 4.25, h: 0.52, rectRadius: 0.08, fill: { color: SOFT }, line: { width: 0 } });
  s.addText(d[1], { x: 4.35, y: y + 0.17, w: 4.15, h: 0.52, fontSize: 16, bold: true, color: WINE, align: "center", valign: "middle", margin: 0, isTextBox: true });
});
card(s, { x: 0.6, y: 5.85, w: 8.2, h: 0.8, fill: "F2F5F2", line: SAGE, name: "listeria" });
s.addText([{ text: "Add ampicillin ", options: { bold: true, color: SAGE, fontSize: 16 } },
           { text: "for < 1 month and > 50 years — to cover ", options: { color: DARK, fontSize: 15 } },
           { text: "Listeria monocytogenes", options: { italic: true, bold: true, color: DARK, fontSize: 15 } }],
  { x: 0.9, y: 5.9, w: 7.7, h: 0.7, valign: "middle", margin: 0, isTextBox: true });
pic(s, "cefo.jpg", { x: 9.3, y: 2.2, w: 3.4, h: 3.4, name: "cefotaxime" });
s.addNotes("Empirical therapy starts immediately, before culture results. Remember ampicillin at both extremes of age.");

// ---------------- 12 supportive ----------------
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Treatment" });
s.addText("Supportive treatment", { placeholder: "title" });
card(s, { x: 0.6, y: 1.4, w: 8.3, h: 2.1, name: "steroid" });
s.addText("1 · Corticosteroids — dexamethasone", { x: 0.9, y: 1.55, w: 7.0, h: 0.4, fontSize: 19, bold: true, color: WINE, margin: 0, isTextBox: true });
s.addText([{ text: "Adults: ", options: { bold: true, color: WINE, fontSize: 15 } },
           { text: "10 mg every 6 h for 4 days", options: { color: DARK, fontSize: 15, breakLine: true } },
           { text: "Children: ", options: { bold: true, color: WINE, fontSize: 15 } },
           { text: "0.15 mg/kg every 6 h for 4 days", options: { color: DARK, fontSize: 15 } }],
  { x: 0.9, y: 2.0, w: 6.0, h: 0.8, margin: 0, isTextBox: true, lineSpacingMultiple: 1.2 });
s.addShape(pres.ShapeType.roundRect, { x: 0.9, y: 2.85, w: 7.7, h: 0.5, rectRadius: 0.08, fill: { color: "FBF0F1" }, line: { color: RED, width: 1 } });
s.addText("Give it before or with the first dose of antibiotics — never after",
  { x: 1.05, y: 2.85, w: 7.4, h: 0.5, fontSize: 14, bold: true, color: RED, valign: "middle", margin: 0, isTextBox: true });
[["2 · Maintenance of blood pressure", "IV fluids · Vasopressors"],
 ["3 · Reduction of cerebral edema", "Mannitol · Steroids"],
 ["4 · Anticonvulsant therapy", "For seizure control"]].forEach((t, i) => {
  const y = 3.7 + i * 0.98;
  card(s, { x: 0.6, y, w: 8.3, h: 0.82, name: "sup" + i });
  s.addText(t[0], { x: 0.9, y: y + 0.07, w: 5.0, h: 0.34, fontSize: 16.5, bold: true, color: WINE, margin: 0, isTextBox: true });
  s.addText(t[1], { x: 0.9, y: y + 0.44, w: 5.0, h: 0.32, fontSize: 14, color: DARK, margin: 0, isTextBox: true });
});
pic(s, "dexa.jpg", { x: 9.3, y: 1.4, w: 3.4, h: 3.4, name: "dexamethasone" });
card(s, { x: 9.3, y: 5.0, w: 3.4, h: 1.5, fill: "F2F5F2", line: SAGE, name: "siadh" });
s.addText("Watch fluid balance to prevent SIADH", { x: 9.5, y: 5.15, w: 3.0, h: 0.6, fontSize: 14, bold: true, color: SAGE, margin: 0, isTextBox: true });
s.addText("syndrome of inappropriate antidiuretic hormone secretion", { x: 9.5, y: 5.75, w: 3.0, h: 0.6, fontSize: 11.5, italic: true, color: DARK, margin: 0, isTextBox: true });
s.addNotes("Steroids before or with the antibiotic. Fluid monitoring prevents SIADH.");

// ---------------- 13 precautions ----------------
pres.addSection({ title: "Precautions" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Precautions" });
s.addText("Precautions — especially meningococcal meningitis", { placeholder: "title" });
["Droplet precautions",
 "Patient isolation until 24 h after starting effective antibiotics",
 "Surgical mask",
 "Hand hygiene — wash and sanitize regularly",
 "Avoid sharing personal items",
 "Chemoprophylaxis for close contacts — rifampicin, ciprofloxacin or ceftriaxone",
 "Vaccination — meningococcal, pneumococcal and Hib"].forEach((t, i) => {
  const y = 1.45 + i * 0.76;
  card(s, { x: 0.6, y, w: 7.4, h: 0.64, name: "pc" + i });
  num(s, i + 1, 0.8, y + 0.14, i >= 5 ? SAGE : WINE);
  s.addText(t, { x: 1.3, y: y + 0.03, w: 6.5, h: 0.58, fontSize: 14.5, bold: true, color: WINE, valign: "middle", margin: 0, isTextBox: true });
});
pic(s, "precaution.jpg", { x: 8.4, y: 2.4, w: 4.3, h: 2.42, name: "precautions" });
s.addNotes("Key precautions: droplet isolation for 24 hours, chemoprophylaxis for close contacts, and vaccination.");

// ---------------- 14 thank you ----------------
pres.addSection({ title: "Closing" });
s = pres.addSlide({ masterName: "CLOSING", sectionTitle: "Closing" });
s.addText("Thank you", { placeholder: "title" });
s.addShape(pres.ShapeType.rect, { x: 6.15, y: 4.6, w: 1.0, h: 0.05, fill: { color: MID }, line: { width: 0 } });
s.addNotes("Thank you.");

(async () => {
  const out = __dirname + "/Meningitis.pptx";
  await pres.writeFile({ fileName: out });
  const { applyTheme } = require("/root/.claude/skills/synced/04aab221-5186-442c-876a-8a1f76832ea2_4b2c4af6-3316-468c-80ba-66f4d376165a/pptx/scripts/apply_theme.js");
  await applyTheme(out, THEME);
  console.log("written", out);
})();
