// نموذج دورة القلب: دالة نقية من طور الدورة (0..1) إلى حجوم الحجرات وانفتاح الصمامات.
// الأرقام تقريبية لشخص بالغ في الراحة: 72 نبضة/د، حجم الضربة 70 مل، الامتلاء 120 مل، المتبقي 50 مل.
export const BPM = 72;
export const SV = 70; // مل في كل ضربة
export const EDV = 120; // حجم البطين في نهاية الامتلاء
export const ESV = 50; // حجم البطين في نهاية القذف

const ease3 = (t) => {
  const c = Math.min(1, Math.max(0, t));
  return c * c * (3 - 2 * c);
};

// أطوار الدورة: [من، إلى، حجم البطين عند البداية، حجمه عند النهاية]
const SEGMENTS = [
  [0.0, 0.12, 105, 120], // انقباض الأذينين: يدفعان آخر 15 مل
  [0.12, 0.2, 120, 120], // انقباض متساوي الحجم: كل الصمامات مغلقة
  [0.2, 0.45, 120, 50], // القذف: ينفتح الصمام الرئوي أو الأبهري
  [0.45, 0.52, 50, 50], // ارتخاء متساوي الحجم
  [0.52, 0.8, 50, 105], // امتلاء سريع ثم بطيء: 55 مل بلا انقباض
  [0.8, 1.0, 105, 105], // سكون قبل النبضة التالية
];

export const wrap = (p) => ((p % 1) + 1) % 1;

export function ventricle(p) {
  const x = wrap(p);
  for (const [a, b, v0, v1] of SEGMENTS) if (x >= a && x < b) return v0 + (v1 - v0) * ease3((x - a) / (b - a));
  return 105;
}

// حجم الأذين من حفظ الكتلة: يدخله SV مل في الدورة، ويخرج منه ما يدخل البطين وهو مفتوح الصمام.
const N = 1200;
const TABLE = (() => {
  const volume = new Float64Array(N + 1);
  let sum = 0;
  for (let i = 0; i < N; i++) {
    const p = i / N;
    const dv = ventricle(p + 1 / N) - ventricle(p);
    const open = p < 0.12 || p >= 0.52;
    volume[i] = sum;
    sum += (SV / N) - (open ? Math.max(dv, 0) : 0);
  }
  volume[N] = sum;
  const low = Math.min(...volume);
  return volume.map((v) => v - low + 18);
})();

export function atrium(p) {
  const x = wrap(p) * N;
  const i = Math.floor(x);
  return TABLE[i] + (TABLE[i + 1] - TABLE[i]) * (x - i);
}

const ramp = 0.025;
const pulse = (x, a, b) => ease3((x - a) / ramp) * (1 - ease3((x - b) / ramp));

// الصمامان الأذينيان البطينيان (ثلاثي الشرفات والتاجي) مفتوحان من 0.52 حتى 0.12 من الدورة التالية
export const atrioventricularOpen = (p) => pulse(wrap(p - 0.52), 0, 0.6 - ramp);
// الصمامان الهلاليان (الرئوي والأبهري) مفتوحان أثناء القذف
export const outletOpen = (p) => pulse(wrap(p), 0.2, 0.45 - ramp);

export function phaseName(p) {
  const x = wrap(p);
  if (x < 0.12) return "انقباض الأذينين";
  if (x < 0.2) return "انقباض متساوي الحجم";
  if (x < 0.45) return "قذف الدم";
  if (x < 0.52) return "ارتخاء متساوي الحجم";
  return "امتلاء البطينين";
}
