const pptxgen = require("pptxgenjs");
const IMG = __dirname + "/img/";
const THEME = { name: "Immunology Teal", headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: { dk1: "10323D", lt1: "FFFFFF", dk2: "0B242C", lt2: "E8F1F2", accent1: "0E7C86",
            accent2: "E4842E", accent3: "C8456A", accent4: "2E8B57", accent5: "7A4FB6",
            accent6: "149AA6", hlink: "0E7C86", folHlink: "9EC8CE" } };
const DEEP = "10323D", TEAL = "0E7C86", TEAL2 = "149AA6", AMBER = "E4842E", ROSE = "C8456A",
      GREEN = "2E8B57", PURPLE = "7A4FB6", SOFT = "E8F1F2", LINE = "BCD4D8", INK = "14303A";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "The Human Immune System";

pres.defineSlideMaster({ title: "TITLE_DARK", background: { color: DEEP }, objects: [
  { placeholder: { options: { name: "title", type: "title", x: 0.9, y: 2.25, w: 11.5, h: 1.1, fontSize: 44, bold: true, color: "FFFFFF", align: "center", margin: 0 } } },
]});
pres.defineSlideMaster({ title: "CONTENT", background: { color: "FFFFFF" }, objects: [
  { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.38, w: 12.1, h: 0.68, fontSize: 30, bold: true, color: DEEP, align: "left", margin: 0, valign: "middle" } } },
  { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 1.3, w: 12.1, h: 5.5, fontSize: 15, color: INK, align: "left", margin: 0 } } },
  { text: { text: "The Human Immune System", options: { x: 0.6, y: 6.94, w: 6, h: 0.3, fontSize: 10, color: "8FA9B0", align: "left" } } },
], slideNumber: { x: 12.5, y: 6.94, w: 0.4, h: 0.3, fontSize: 10, color: "8FA9B0", align: "right" } });
pres.defineSlideMaster({ title: "CLOSING", background: { color: DEEP }, objects: [
  { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 2.9, w: 11.7, h: 1.3, fontSize: 54, bold: true, color: "FFFFFF", align: "center", margin: 0 } } },
]});

const card = (s, o) => s.addShape(pres.ShapeType.roundRect, { x: o.x, y: o.y, w: o.w, h: o.h, rectRadius: 0.1,
  fill: { color: o.fill || SOFT }, line: { color: o.line || LINE, width: 1 }, objectName: o.name });
const num = (s, n, x, y, color) => {
  s.addShape(pres.ShapeType.ellipse, { x, y, w: 0.34, h: 0.34, fill: { color: color || TEAL }, line: { width: 0 } });
  s.addText(String(n), { x, y, w: 0.34, h: 0.34, fontSize: 13, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, isTextBox: true });
};
const pic = (s, f, o) => s.addImage({ path: IMG + f, x: o.x, y: o.y, w: o.w, h: o.h,
  sizing: { type: "contain", w: o.w, h: o.h }, objectName: o.name });
const rows = (s, items, o) => items.forEach((t, i) => {
  const y = o.y + i * (o.h + (o.gap === undefined ? 0.14 : o.gap));
  card(s, { x: o.x, y, w: o.w, h: o.h, fill: o.fill, line: o.line, name: "r" + i });
  num(s, i + 1, o.x + 0.17, y + (o.h - 0.34) / 2, o.color);
  const two = Array.isArray(t);
  s.addText(two ? t[0] : t, { x: o.x + 0.62, y: y + (two ? 0.08 : 0), w: o.w - 0.8, h: two ? 0.3 : o.h,
    fontSize: o.fs || 14.5, bold: true, color: DEEP, valign: two ? "top" : "middle", margin: 0, isTextBox: true });
  if (two) s.addText(t[1], { x: o.x + 0.62, y: y + 0.38, w: o.w - 0.8, h: o.h - 0.44, fontSize: 12.5, color: "4A6B73", margin: 0, isTextBox: true });
});

// ───────── 1 · title
pres.addSection({ title: "Opening" });
let s = pres.addSlide({ masterName: "TITLE_DARK", sectionTitle: "Opening" });
s.addText("Bilad Al Rafidain University  ·  College of Nursing",
  { x: 0.9, y: 0.75, w: 11.5, h: 0.4, fontSize: 16, bold: true, color: "9EC8CE", align: "center", margin: 0, isTextBox: true });
s.addText("Academic Year 2026 – 2027", { x: 0.9, y: 1.18, w: 11.5, h: 0.3, fontSize: 13, color: "7FA3AB", align: "center", margin: 0, isTextBox: true });
s.addShape(pres.ShapeType.rect, { x: 6.17, y: 1.85, w: 1.0, h: 0.05, fill: { color: TEAL2 }, line: { width: 0 } });
s.addText("The Human Immune System", { placeholder: "title" });
s.addText("Seminar presentation", { x: 0.9, y: 3.4, w: 11.5, h: 0.35, fontSize: 16, color: "9EC8CE", align: "center", margin: 0, isTextBox: true });
s.addShape(pres.ShapeType.roundRect, { x: 1.35, y: 4.15, w: 4.6, h: 2.25, rectRadius: 0.1, fill: { color: "16414E" }, line: { color: "2A5A68", width: 1 } });
s.addText("Supervised by", { x: 1.6, y: 4.38, w: 4.1, h: 0.3, fontSize: 12, color: "8FB8C0", align: "center", margin: 0, isTextBox: true, charSpacing: 2 });
s.addText("Dr. Saja Mohammed", { x: 1.6, y: 4.72, w: 4.1, h: 0.45, fontSize: 22, bold: true, color: "FFFFFF", align: "center", margin: 0, isTextBox: true });
s.addText("Lecturer of the subject", { x: 1.6, y: 5.25, w: 4.1, h: 0.3, fontSize: 12.5, color: "9EC8CE", align: "center", margin: 0, isTextBox: true });
s.addShape(pres.ShapeType.roundRect, { x: 7.35, y: 4.15, w: 4.6, h: 2.25, rectRadius: 0.1, fill: { color: "16414E" }, line: { color: "2A5A68", width: 1 } });
s.addText("Prepared by the students", { x: 7.6, y: 4.3, w: 4.1, h: 0.3, fontSize: 12, color: "8FB8C0", align: "center", margin: 0, isTextBox: true, charSpacing: 2 });
["Ali Salman Fattah Hameed", "Abdulrahman Hassan", "Yousif Nofal", "Yousif Hassan", "Ibrahim Abdulrasool"]
  .forEach((n, i) => s.addText(`${i + 1}.  ${n}`,
    { x: 7.75, y: 4.66 + i * 0.33, w: 3.9, h: 0.3, fontSize: 13.5, color: "FFFFFF", margin: 0, isTextBox: true }));
s.addNotes("Title slide: university, subject, supervisor and the five students.");

// ───────── 2 · definition
pres.addSection({ title: "Basics" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Basics" });
s.addText("What is immunity?", { placeholder: "title" });
card(s, { x: 0.6, y: 1.3, w: 12.1, h: 1.25, fill: "F3F9FA", line: TEAL });
s.addText("Immunity is the ability of the body to resist and defend itself against pathogens, foreign substances and abnormal body cells, while leaving its own healthy tissues unharmed.",
  { x: 0.95, y: 1.45, w: 11.4, h: 0.95, fontSize: 17, bold: true, color: DEEP, valign: "middle", margin: 0, isTextBox: true });
s.addText("Key terms", { x: 0.6, y: 2.75, w: 5, h: 0.35, fontSize: 17, bold: true, color: TEAL, margin: 0, isTextBox: true });
rows(s, [["Immune system", "the organs, cells and proteins that carry out this defence"],
         ["Antigen", "any substance the body recognises as foreign and responds to"],
         ["Antibody (immunoglobulin)", "a protein made by B cells that binds one specific antigen"],
         ["Pathogen", "a disease-causing organism: bacteria, virus, fungus or parasite"]],
  { x: 0.6, y: 3.2, w: 7.2, h: 0.78, gap: 0.12 });
card(s, { x: 8.1, y: 3.2, w: 4.6, h: 3.4, fill: "FDF3EC", line: "ECCAA9" });
s.addText("Why does it matter in nursing?", { x: 8.4, y: 3.4, w: 4.0, h: 0.35, fontSize: 15.5, bold: true, color: AMBER, margin: 0, isTextBox: true });
["Most hospital patients are at risk of infection.",
 "Immunization is a core nursing responsibility.",
 "Many diseases are caused by an immune system that is too weak or too active.",
 "Understanding immunity guides isolation, wound care and patient teaching."]
 .forEach((t, i) => {
   s.addText("•", { x: 8.45, y: 3.82 + i * 0.66, w: 0.2, h: 0.3, fontSize: 15, bold: true, color: AMBER, margin: 0, isTextBox: true });
   s.addText(t, { x: 8.7, y: 3.8 + i * 0.66, w: 3.8, h: 0.62, fontSize: 12.5, color: INK, margin: 0, isTextBox: true });
 });
s.addNotes("Start with the definition, then the four key terms, then why it matters for a nurse.");

// ───────── 3 · lines of defence
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Basics" });
s.addText("The three lines of defence", { placeholder: "title" });
pic(s, "fig1.png", { x: 4.3, y: 1.2, w: 8.4, h: 5.3, name: "defence" });
rows(s, [["First line", "skin, mucous membranes, cilia, tears, saliva, gastric acid, normal flora"],
         ["Second line", "phagocytes, natural killer cells, inflammation, fever, complement"],
         ["Third line", "B and T lymphocytes and antibodies — specific, with memory"]],
  { x: 0.6, y: 1.45, w: 3.5, h: 1.42, gap: 0.16, fs: 15 });
s.addText("The first two lines are innate; the third is adaptive.",
  { x: 0.6, y: 6.32, w: 3.5, h: 0.4, fontSize: 12.5, italic: true, color: "4A6B73", margin: 0, isTextBox: true });
s.addNotes("The pathogen must pass the barriers, then the innate cells, before the adaptive response is needed.");

// ───────── 4 · innate vs adaptive
pres.addSection({ title: "Types of immunity" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Types of immunity" });
s.addText("Types of immunity (1): innate and adaptive", { placeholder: "title" });
pic(s, "fig2.png", { x: 1.15, y: 1.25, w: 11.0, h: 4.55, name: "innate" });
card(s, { x: 0.6, y: 5.95, w: 12.1, h: 0.75, fill: "F3F9FA", line: TEAL });
s.addText("The two systems work together: the innate response holds the infection and calls the adaptive response, which then clears it and remembers it.",
  { x: 0.9, y: 5.95, w: 11.5, h: 0.75, fontSize: 13.5, bold: true, color: DEEP, valign: "middle", margin: 0, isTextBox: true });
s.addNotes("Innate = born with it, fast, non-specific, no memory. Adaptive = learned, slower, specific, has memory.");

// ───────── 5 · active and passive
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Types of immunity" });
s.addText("Types of immunity (2): active and passive", { placeholder: "title" });
pic(s, "fig3.png", { x: 1.25, y: 1.2, w: 10.8, h: 5.4, name: "activepassive" });
s.addNotes("Active immunity: the body itself produces the antibodies — by infection or by vaccine. Passive immunity: antibodies come from outside — from the mother or by injection.");

// ───────── 6 · organs
pres.addSection({ title: "Structure" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Structure" });
s.addText("Organs of the immune system", { placeholder: "title" });
pic(s, "fig4.png", { x: 3.55, y: 1.2, w: 6.3, h: 5.4, name: "organs" });
card(s, { x: 0.6, y: 1.5, w: 2.75, h: 2.3, fill: "F3F9FA", line: TEAL });
s.addText("Primary organs", { x: 0.85, y: 1.7, w: 2.3, h: 0.3, fontSize: 15, bold: true, color: TEAL, margin: 0, isTextBox: true });
s.addText("Bone marrow — all blood cells and B cells mature here\n\nThymus — T cells mature here",
  { x: 0.85, y: 2.08, w: 2.3, h: 1.6, fontSize: 12.5, color: INK, margin: 0, isTextBox: true });
card(s, { x: 0.6, y: 4.0, w: 2.75, h: 2.5, fill: "FDF3EC", line: "ECCAA9" });
s.addText("Secondary organs", { x: 0.85, y: 4.2, w: 2.3, h: 0.3, fontSize: 15, bold: true, color: AMBER, margin: 0, isTextBox: true });
s.addText("Lymph nodes\nSpleen\nTonsils and adenoids\nMALT of gut and airways\n\nHere lymphocytes meet the antigen.",
  { x: 0.85, y: 4.58, w: 2.3, h: 1.8, fontSize: 12.5, color: INK, margin: 0, isTextBox: true });
card(s, { x: 10.1, y: 2.3, w: 2.6, h: 2.9, fill: "F3F9FA", line: LINE });
s.addText("Remember", { x: 10.35, y: 2.5, w: 2.1, h: 0.3, fontSize: 15, bold: true, color: DEEP, margin: 0, isTextBox: true });
s.addText("The lymphatic vessels carry lymph and lymphocytes between these organs, which is why lymph nodes enlarge during infection.",
  { x: 10.35, y: 2.9, w: 2.1, h: 2.1, fontSize: 12.5, color: INK, margin: 0, isTextBox: true });
s.addNotes("Primary = production and maturation. Secondary = where the response actually happens.");

// ───────── 7 · cells
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Structure" });
s.addText("Cells of the immune system", { placeholder: "title" });
pic(s, "fig5.png", { x: 1.0, y: 1.2, w: 11.3, h: 4.6, name: "cells" });
card(s, { x: 0.6, y: 5.95, w: 12.1, h: 0.75, fill: "F3F9FA", line: TEAL });
s.addText("All of them are white blood cells (leukocytes) and all of them start in the bone marrow.",
  { x: 0.9, y: 5.95, w: 11.5, h: 0.75, fontSize: 13.5, bold: true, color: DEEP, valign: "middle", margin: 0, isTextBox: true });
s.addNotes("Neutrophils and macrophages do the eating; dendritic cells present the antigen; B and T lymphocytes run the specific response.");

// ───────── 8 · antibodies
pres.addSection({ title: "Response" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Response" });
s.addText("Antibodies (immunoglobulins)", { placeholder: "title" });
pic(s, "fig6.png", { x: 0.75, y: 1.25, w: 6.4, h: 5.3, name: "antibody" });
rows(s, [["IgG", "most abundant · crosses the placenta · main antibody of the secondary response"],
         ["IgM", "first antibody produced in a new infection · largest in size"],
         ["IgA", "in secretions: breast milk, saliva, tears, mucus"],
         ["IgE", "allergy and parasitic infection"],
         ["IgD", "on the surface of B cells · helps activate them"]],
  { x: 7.4, y: 1.45, w: 5.3, h: 0.95, gap: 0.14, fs: 14 });
s.addNotes("A Y-shaped protein with two antigen-binding sites. The five classes and what each one does.");

// ───────── 9 · primary vs secondary
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Response" });
s.addText("Immune response and memory", { placeholder: "title" });
pic(s, "fig7.png", { x: 0.7, y: 1.2, w: 7.6, h: 5.3, name: "memory" });
card(s, { x: 8.55, y: 1.5, w: 4.15, h: 2.2, fill: "F3F9FA", line: TEAL });
s.addText("Primary response", { x: 8.8, y: 1.7, w: 3.6, h: 0.3, fontSize: 15.5, bold: true, color: TEAL, margin: 0, isTextBox: true });
s.addText("First contact with the antigen. Takes 1–2 weeks, the antibody level is low and it is mainly IgM.",
  { x: 8.8, y: 2.1, w: 3.6, h: 1.4, fontSize: 13, color: INK, margin: 0, isTextBox: true });
card(s, { x: 8.55, y: 3.9, w: 4.15, h: 2.2, fill: "FDF3EC", line: "ECCAA9" });
s.addText("Secondary response", { x: 8.8, y: 4.1, w: 3.6, h: 0.3, fontSize: 15.5, bold: true, color: AMBER, margin: 0, isTextBox: true });
s.addText("Memory cells react within hours. The antibody level is much higher, lasts longer and is mainly IgG — this is the principle of vaccination and of booster doses.",
  { x: 8.8, y: 4.5, w: 3.6, h: 1.5, fontSize: 13, color: INK, margin: 0, isTextBox: true });
s.addNotes("This graph is the reason vaccines work and the reason we give boosters.");

// ───────── 10 · disorders
pres.addSection({ title: "Disorders" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Disorders" });
s.addText("When the immune system fails", { placeholder: "title" });
const dis = [["Immunodeficiency", "Too weak a response", "Primary (congenital) or secondary: HIV/AIDS, chemotherapy, steroids, malnutrition, diabetes, old age.", "Result: repeated and opportunistic infections.", TEAL],
             ["Hypersensitivity (allergy)", "Too strong a response", "Reaction to a harmless antigen: pollen, food, drugs, latex. Severe form: anaphylaxis.", "Result: tissue damage, shock.", AMBER],
             ["Autoimmune disease", "A response against the self", "The body attacks its own tissue: rheumatoid arthritis, SLE, type 1 diabetes, rheumatic fever.", "Result: chronic inflammation.", ROSE]];
dis.forEach((d, i) => {
  const x = 0.6 + i * 4.08;
  card(s, { x, w: 3.85, y: 1.35, h: 5.2, fill: "FFFFFF", line: d[4] });
  s.addShape(pres.ShapeType.roundRect, { x: x + 0.2, y: 1.55, w: 3.45, h: 0.55, rectRadius: 0.08, fill: { color: d[4] }, line: { width: 0 } });
  s.addText(d[0], { x: x + 0.2, y: 1.55, w: 3.45, h: 0.55, fontSize: 15, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, isTextBox: true });
  s.addText(d[1], { x: x + 0.3, y: 2.3, w: 3.25, h: 0.35, fontSize: 14, bold: true, italic: true, color: d[4], margin: 0, isTextBox: true });
  s.addText(d[2], { x: x + 0.3, y: 2.75, w: 3.25, h: 1.9, fontSize: 13, color: INK, margin: 0, isTextBox: true });
  s.addText(d[3], { x: x + 0.3, y: 5.4, w: 3.25, h: 0.9, fontSize: 12.5, bold: true, color: "4A6B73", margin: 0, isTextBox: true });
});
s.addNotes("Three ways it fails: too weak, too strong, or against the self.");

// ───────── 11 · nurse
pres.addSection({ title: "Nursing" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Nursing" });
s.addText("The role of the nurse", { placeholder: "title" });
pic(s, "fig8.png", { x: 0.75, y: 1.2, w: 11.8, h: 5.4, name: "nurse" });
s.addNotes("Close with the nursing role: prevention, immunization, nutrition, protection of vulnerable patients, early detection and health education.");

// ───────── 12 · thank you
pres.addSection({ title: "Closing" });
s = pres.addSlide({ masterName: "CLOSING", sectionTitle: "Closing" });
s.addText("Thank you", { placeholder: "title" });
s.addShape(pres.ShapeType.rect, { x: 6.15, y: 4.3, w: 1.0, h: 0.05, fill: { color: TEAL2 }, line: { width: 0 } });
s.addText("The Human Immune System", { x: 0.8, y: 4.6, w: 11.7, h: 0.4, fontSize: 16, color: "9EC8CE", align: "center", margin: 0, isTextBox: true });
s.addText("Any questions?", { x: 0.8, y: 5.1, w: 11.7, h: 0.4, fontSize: 14, italic: true, color: "7FA3AB", align: "center", margin: 0, isTextBox: true });
s.addNotes("Thank you and invite questions.");

(async () => {
  const out = __dirname + "/The Human Immune System.pptx";
  await pres.writeFile({ fileName: out });
  const { applyTheme } = require("/root/.claude/skills/synced/04aab221-5186-442c-876a-8a1f76832ea2_4b2c4af6-3316-468c-80ba-66f4d376165a/pptx/scripts/apply_theme.js");
  await applyTheme(out, THEME);
  console.log("written", out);
})();
