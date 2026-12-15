/* NanoLab 3D — LabKit v2 (โมดูลกลางของห้องปฏิบัติการเสมือน 3 มิติ)
 * รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ มหาวิทยาลัยราชภัฏรำไพพรรณี
 * ฉาก 3 มิติ • ตารางบันทึกผล • กราฟ + การถดถอยเชิงเส้น + กราฟกำหนดเอง • ผู้ช่วยวิเคราะห์ข้อมูล
 * ทำนายก่อนวัด (POE) • ความยินยอมตาม PDPA • สองภาษา ไทย/อังกฤษ • การเข้าถึง (WCAG 2.2 AA) • โหมดประหยัดพลังงาน
 * พารามิเตอร์รายบุคคลและคะแนนอย่างเป็นทางการมาจากเซิร์ฟเวอร์ (api/lab_params.php, api/lab_submit.php)
 * ผู้จัดทำ: ผศ.ดร.ชีวะ ทัศนา สาขาวิชาฟิสิกส์ คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
 */
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

export { THREE };

/* ---------- ภาษาและการตั้งค่า ---------- */
const store = {
  get(k, d = null) { try { const v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* ไม่มีพื้นที่ */ } },
  json(k, d) { try { return JSON.parse(localStorage.getItem(k) || 'null') ?? d; } catch (e) { return d; } }
};
const URL_LANG = (() => { try { return new URLSearchParams(location.search).get('lang'); } catch (e) { return null; } })();
export const LANG = (URL_LANG === 'en' || URL_LANG === 'th') ? URL_LANG : store.get('nanolab_lang', (navigator.language || 'th').startsWith('th') ? 'th' : 'en') === 'en' ? 'en' : 'th';
const reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
/* โหมดสาธิต (?preview=1): ฝังในพอร์ทัล ปรับค่าเล่นได้ ไม่เก็บข้อมูลส่วนบุคคล ไม่บันทึก/ส่งผล */
export const PREVIEW = (() => { try { return new URLSearchParams(location.search).has('preview'); } catch (e) { return false; } })();
export const LOW_POWER = store.get('nanolab_lowpower', (reduceMotion || PREVIEW) ? '1' : '0') === '1';
const UI = {
  th: {
    week: 'สัปดาห์', all: '← ห้องปฏิบัติการทั้งหมด', ctrl: 'แผงควบคุมเครื่องมือ', hint: 'ลากเมาส์เพื่อหมุน • สกรอลล์เพื่อซูม • คลิกขวาลากเพื่อเลื่อน',
    tIntro: 'คำชี้แจง', tData: 'บันทึกผล', tGraph: 'กราฟ/วิเคราะห์', tSubmit: 'คำถาม & ส่งงาน', skip: 'ข้ามไปยังแผงบันทึกผล',
    dataNote: n => `ปรับค่าที่แผงควบคุม รอให้ค่าในจอแสดงผลนิ่ง แล้วกด “บันทึกค่าการวัด” ค่าที่ได้มีความคลาดเคลื่อนของเครื่องมือเหมือนการทดลองจริง ควรบันทึกอย่างน้อย <b>${n}</b> ค่าที่ต่างกัน`,
    rec: '＋ บันทึกค่าการวัด', csv: 'ดาวน์โหลด CSV', clr: 'ล้างตาราง', clrQ: 'ล้างข้อมูลทั้งหมดในตาราง?', recOk: n => `บันทึกค่าลำดับที่ ${n} แล้ว`,
    plotSel: 'เลือกกราฟวิเคราะห์', custom: 'กราฟกำหนดเอง (เลือกแกนเอง)', xAxis: 'แกน x', yAxis: 'แกน y', noData: 'ยังไม่มีข้อมูลเพียงพอ (ต้องมีอย่างน้อย 2 จุด)',
    line: 'สมการเส้นตรง', points: 'จำนวนจุด', assistant: 'ผู้ช่วยวิเคราะห์ข้อมูลอัตโนมัติ', ref: 'ข้อมูลอ้างอิง', yourPred: 'คำทำนายของคุณ',
    who: 'ข้อมูลผู้ส่ง', sid: 'รหัสนักศึกษา', sname: 'ชื่อ-นามสกุล', sec: 'หมู่เรียน/กลุ่ม', qs: 'คำถามท้ายการทดลอง', send: 'ส่งผลการทดลอง', sending: 'กำลังส่ง…',
    json: 'บันทึกไฟล์ผลการทดลอง (.json)', retry: 'ส่งงานที่ค้างอยู่อีกครั้ง', changeUser: 'เปลี่ยนผู้ทดลอง',
    scoreNote: 'คะแนนอย่างเป็นทางการคำนวณโดยเซิร์ฟเวอร์รายวิชา (ข้อมูล 30 • การวิเคราะห์ 50 • การสรุปผล 20) อาจารย์ผู้สอนตรวจทานจากข้อมูลดิบอีกครั้ง หากเปิดไฟล์จากเครื่องโดยไม่มีเซิร์ฟเวอร์ ผลจะถูกเก็บในเบราว์เซอร์และส่งให้อัตโนมัติเมื่อเปิดผ่านเว็บไซต์รายวิชา',
    official: 'คะแนนจากเซิร์ฟเวอร์รายวิชา', preview: 'คะแนนประมาณการในเครื่อง (ยังไม่เป็นทางการ)', sent: id => `ส่งสำเร็จ • เลขที่อ้างอิง ${id}`,
    queued: e => `ยังส่งไปยังเซิร์ฟเวอร์ไม่ได้ (${e}) ระบบเก็บผลไว้ในเบราว์เซอร์แล้ว กรุณาบันทึกไฟล์ .json สำรองไว้`,
    sData: 'ข้อมูลการทดลอง', sAna: 'การวิเคราะห์', sCon: 'การสรุปผล', badSid: 'กรุณากรอกรหัสนักศึกษาให้ถูกต้อง', badName: 'กรุณากรอกชื่อ-นามสกุล', needRows: 'ต้องบันทึกผลการวัดอย่างน้อย 2 ค่าก่อนส่ง',
    flushed: n => `ส่งงานที่ค้างไว้สำเร็จ ${n} รายการ`, noServer: 'ยังเชื่อมต่อเซิร์ฟเวอร์ไม่ได้', fileMode: 'เปิดไฟล์จากเครื่อง ไม่มีเซิร์ฟเวอร์',
    gateT: 'ก่อนเริ่มการทดลอง', gate1: 'ข้อมูลผู้ทดลอง', consent: 'ข้าพเจ้ายินยอมให้รายวิชาเก็บรหัสนักศึกษา ชื่อ ข้อมูลการวัด และคำตอบ เพื่อใช้ประเมินผลการเรียนในรายวิชานี้เท่านั้น ตาม', privacy: 'ประกาศความเป็นส่วนตัว',
    gate2: 'ทำนายก่อนวัด (Predict)', reason: 'เหตุผลเชิงฟิสิกส์ของคำทำนาย (อย่างน้อย 1 ประโยค)', start: 'เริ่มการทดลอง', needConsent: 'ต้องยอมรับประกาศความเป็นส่วนตัวก่อน', needPred: 'กรุณาเลือกคำทำนายและให้เหตุผล',
    params: s => s ? 'ได้รับชุดตัวอย่างประจำตัวจากเซิร์ฟเวอร์แล้ว' : 'ออฟไลน์: ใช้ชุดตัวอย่างในเครื่อง (อาจารย์จะตรวจตัวอย่างไม่ทราบค่าเมื่อส่งผ่านเซิร์ฟเวอร์)',
    poeQ: 'เปรียบเทียบผลที่ทำนายไว้ก่อนการทดลองกับผลที่วัดได้ ตรงหรือต่างกันอย่างไร และเพราะเหตุใด', lang: 'EN', lowOn: 'ประหยัดพลังงาน: เปิด', lowOff: 'ประหยัดพลังงาน: ปิด',
    numInp: 'ตัวเลข', unit: 'หน่วย', choose: '— เลือกคำตอบ —', textPh: 'อธิบายโดยอ้างอิงข้อมูลจากการทดลอง', del: 'ลบแถว', sceneAlt: 'ฉาก 3 มิติของเครื่องมือ ค่าที่อ่านได้แสดงในกล่องตัวเลขและตารางบันทึกผล',
    refs: 'เอกสารอ้างอิง', model: 'หมายเหตุแบบจำลอง',
    dx: { few: 'ควรมีอย่างน้อย 5 จุดเพื่อให้ความชันเชื่อถือได้', narrow: 'ช่วงของตัวแปรต้นแคบ ลองขยายช่วงการวัดให้กว้างขึ้น', dup: n => `มีค่าแกน x ซ้ำ ${n} จุด ควรวัดที่เงื่อนไขต่างกัน`, r2: r => `R² = ${r} ค่อนข้างต่ำ ตรวจว่ามีข้อมูลต่างชุด (ต่างตัวอย่าง/เงื่อนไข) ปนกันหรือมีค่าผิดปกติ`, out: l => `จุดที่อาจผิดปกติ (ส่วนเหลือ > 2.5σ): แถวที่ ${l}`, se: p => `ความไม่แน่นอนของความชันประมาณ ${p}% ควรเพิ่มจำนวนจุดหรือช่วงการวัด`, ok: 'ข้อมูลชุดนี้มีความเป็นเชิงเส้นดี พร้อมใช้ตอบคำถาม' }
  },
  en: {
    week: 'Week', all: '← All labs', ctrl: 'Instrument controls', hint: 'Drag to rotate • Scroll to zoom • Right-drag to pan',
    tIntro: 'Brief', tData: 'Data', tGraph: 'Graph/Analysis', tSubmit: 'Questions & Submit', skip: 'Skip to data panel',
    dataNote: n => `Adjust the controls, wait for the readout to settle, then press “Record measurement”. Readings include realistic instrument error. Record at least <b>${n}</b> different values.`,
    rec: '＋ Record measurement', csv: 'Download CSV', clr: 'Clear table', clrQ: 'Clear all rows?', recOk: n => `Measurement #${n} recorded`,
    plotSel: 'Select analysis plot', custom: 'Custom plot (choose axes)', xAxis: 'x axis', yAxis: 'y axis', noData: 'Not enough data (need at least 2 points)',
    line: 'Linear fit', points: 'Points', assistant: 'Automatic data assistant', ref: 'Reference data', yourPred: 'Your prediction',
    who: 'Submitter', sid: 'Student ID', sname: 'Full name', sec: 'Section/Group', qs: 'Post-lab questions', send: 'Submit results', sending: 'Submitting…',
    json: 'Save result file (.json)', retry: 'Retry pending submissions', changeUser: 'Change experimenter',
    scoreNote: 'The official score is computed by the course server (data 30 • analysis 50 • conclusion 20) and reviewed by the instructor from raw data. Offline results are kept in the browser and sent automatically when opened from the course website.',
    official: 'Official score from course server', preview: 'Local preview score (not official)', sent: id => `Submitted • reference ${id}`,
    queued: e => `Could not reach the server (${e}). Results are stored in this browser; please also save the .json file.`,
    sData: 'Data', sAna: 'Analysis', sCon: 'Conclusion', badSid: 'Please enter a valid student ID', badName: 'Please enter your full name', needRows: 'Record at least 2 measurements before submitting',
    flushed: n => `${n} pending submission(s) sent`, noServer: 'Server not reachable', fileMode: 'Opened as a local file (no server)',
    gateT: 'Before you start', gate1: 'Experimenter', consent: 'I consent to the course storing my student ID, name, measurements and answers solely for assessment in this course, according to the', privacy: 'privacy notice',
    gate2: 'Predict before measuring', reason: 'Physical reasoning for your prediction (at least one sentence)', start: 'Start experiment', needConsent: 'Please accept the privacy notice', needPred: 'Please choose a prediction and give a reason',
    params: s => s ? 'Personal sample set received from the server' : 'Offline: using a local sample set (unknowns are verified only when submitted through the server)',
    poeQ: 'Compare your prediction with the measured result. Did it match? Explain why.', lang: 'ไทย', lowOn: 'Low-power: on', lowOff: 'Low-power: off',
    numInp: 'number', unit: 'Unit', choose: '— choose —', textPh: 'Explain using evidence from your data', del: 'Delete row', sceneAlt: '3D instrument scene. Readings are shown in the numeric readout and the data table.',
    refs: 'References', model: 'Model note',
    dx: { few: 'Use at least 5 points for a reliable slope', narrow: 'The independent-variable range is narrow; widen it', dup: n => `${n} repeated x values; measure at different conditions`, r2: r => `R² = ${r} is low; check for mixed data sets or outliers`, out: l => `Possible outliers (residual > 2.5σ): rows ${l}`, se: p => `Slope uncertainty ≈ ${p}%; add points or widen the range`, ok: 'Good linearity; ready to answer the questions' }
  }
};
export const T = UI[LANG];
/** เลือกข้อความตามภาษา: รับสตริงหรือ {th, en} */
export const L = v => (v && typeof v === 'object' && !Array.isArray(v) && ('th' in v || 'en' in v)) ? (v[LANG] ?? v.th) : v;

/* ---------- ยูทิลิตีเชิงตัวเลข ---------- */
export function gauss(sd = 1) {
  let u = 0, v = 0;
  while (u === 0) u = Math.random();
  while (v === 0) v = Math.random();
  return sd * Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
}
export function linreg(xs, ys) {
  const n = xs.length;
  if (n < 2) return null;
  let sx = 0, sy = 0, sxx = 0, sxy = 0;
  for (let i = 0; i < n; i++) { sx += xs[i]; sy += ys[i]; sxx += xs[i] * xs[i]; sxy += xs[i] * ys[i]; }
  const d = n * sxx - sx * sx;
  if (Math.abs(d) < 1e-30) return null;
  const m = (n * sxy - sx * sy) / d, c = (sy - m * sx) / n;
  let ssr = 0, sst = 0; const my = sy / n; const res = [];
  for (let i = 0; i < n; i++) { const e = ys[i] - (m * xs[i] + c); res.push(e); ssr += e * e; sst += (ys[i] - my) ** 2; }
  const r2 = sst > 0 ? 1 - ssr / sst : 1;
  const s2 = n > 2 ? ssr / (n - 2) : 0;
  return { slope: m, intercept: c, r2, n, se_m: Math.sqrt(s2 * n / d), se_c: Math.sqrt(s2 * sxx / d), res, s: Math.sqrt(s2) };
}
export function fmt(v, d = 3) {
  if (v === null || v === undefined || Number.isNaN(v)) return '–';
  if (typeof v !== 'number') return String(v);
  const a = Math.abs(v);
  if (a !== 0 && (a < 1e-3 || a >= 1e6)) return v.toExponential(Math.max(1, d - 1));
  return v.toFixed(d);
}
export function wavelengthToRGB(l) {
  let r = 0, g = 0, b = 0;
  if (l >= 380 && l < 440) { r = -(l - 440) / 60; b = 1; }
  else if (l < 490) { g = (l - 440) / 50; b = 1; }
  else if (l < 510) { g = 1; b = -(l - 510) / 20; }
  else if (l < 580) { r = (l - 510) / 70; g = 1; }
  else if (l < 645) { r = 1; g = -(l - 645) / 65; }
  else if (l <= 780) { r = 1; }
  let f = 1;
  if (l < 420) f = 0.3 + 0.7 * (l - 380) / 40; else if (l > 700) f = 0.3 + 0.7 * (780 - l) / 80;
  if (l < 380 || l > 780) f = 0;
  return [r * f, g * f, b * f];
}
export function near(val, target, relTol = 0.05) {
  const v = Number(val);
  if (!Number.isFinite(v) || !Number.isFinite(target)) return 0;
  const e = Math.abs(v - target) / (Math.abs(target) || 1);
  return e <= relTol ? 1 : e <= 2 * relTol ? 0.5 : 0;
}
/** ตัวสุ่มแบบกำหนดเมล็ด (ใช้สร้างชุดตัวอย่างในโหมดออฟไลน์) */
export function seeded(str) { let h = 2166136261; for (const c of String(str)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return () => { h ^= h << 13; h ^= h >>> 17; h ^= h << 5; return ((h >>> 0) % 1e9) / 1e9; }; }

/* ---------- กราฟ 2 มิติแบบเบา ---------- */
export function plot(canvas, o) {
  const dpr = window.devicePixelRatio || 1;
  const W = canvas.clientWidth || 400, H = canvas.clientHeight || 220;
  if (canvas.width !== W * dpr || canvas.height !== H * dpr) { canvas.width = W * dpr; canvas.height = H * dpr; }
  const g = canvas.getContext('2d');
  g.setTransform(dpr, 0, 0, dpr, 0, 0);
  g.clearRect(0, 0, W, H);
  const L0 = 62, R = 14, Tp = 14, B = 40;
  const series = o.series || [];
  let xs = [], ys = [];
  series.forEach(s => { if (!s.noScale) { xs = xs.concat(s.x); ys = ys.concat(s.y); } });
  xs = xs.filter(Number.isFinite); ys = ys.filter(Number.isFinite);
  let [x0, x1] = o.xRange || [Math.min(...xs), Math.max(...xs)];
  let [y0, y1] = o.yRange || [Math.min(...ys), Math.max(...ys)];
  if (!Number.isFinite(x0) || !Number.isFinite(x1)) { x0 = 0; x1 = 1; }
  if (!Number.isFinite(y0) || !Number.isFinite(y1)) { y0 = 0; y1 = 1; }
  if (x1 === x0) { x1 += 1; x0 -= 1; }
  if (y1 === y0) { y1 += Math.abs(y1) * 0.1 + 1; y0 -= Math.abs(y0) * 0.1 + 1; }
  if (!o.xRange) { const p = (x1 - x0) * 0.06; x0 -= p; x1 += p; }
  if (!o.yRange) { const p = (y1 - y0) * 0.08; y0 -= p; y1 += p; }
  if (o.yZero && y0 > 0) y0 = 0;
  const X = x => L0 + (x - x0) / (x1 - x0) * (W - L0 - R);
  const Y = y => H - B - (y - y0) / (y1 - y0) * (H - Tp - B);
  g.font = '11px "JetBrains Mono", monospace';
  g.strokeStyle = '#22314f'; g.fillStyle = '#9fb0d6'; g.lineWidth = 1;
  const ticks = (a, b, n) => { const st = Math.pow(10, Math.floor(Math.log10((b - a) / n))); const m = [1, 2, 5, 10].find(k => (b - a) / (st * k) <= n) * st; const out = []; for (let v = Math.ceil(a / m) * m; v <= b + 1e-12; v += m) out.push(+v.toPrecision(12)); return out; };
  const tk = v => { const a = Math.abs(v); return a !== 0 && (a < 1e-3 || a >= 1e5) ? v.toExponential(1) : String(Number(v.toPrecision(6))); };
  ticks(x0, x1, 6).forEach(v => { const px = X(v); g.beginPath(); g.moveTo(px, Tp); g.lineTo(px, H - B); g.stroke(); g.textAlign = 'center'; g.fillText(tk(v), px, H - B + 14); });
  ticks(y0, y1, 5).forEach(v => { const py = Y(v); g.beginPath(); g.moveTo(L0, py); g.lineTo(W - R, py); g.stroke(); g.textAlign = 'right'; g.fillText(tk(v), L0 - 5, py + 4); });
  g.strokeStyle = '#4b5f8f'; g.strokeRect(L0, Tp, W - L0 - R, H - Tp - B);
  g.fillStyle = '#dbe4ff'; g.font = '12px Sarabun, sans-serif'; g.textAlign = 'center';
  if (o.xLabel) g.fillText(o.xLabel, L0 + (W - L0 - R) / 2, H - 6);
  if (o.yLabel) { g.save(); g.translate(13, Tp + (H - Tp - B) / 2); g.rotate(-Math.PI / 2); g.fillText(o.yLabel, 0, 0); g.restore(); }
  g.save(); g.beginPath(); g.rect(L0, Tp, W - L0 - R, H - Tp - B); g.clip();
  series.forEach(s => {
    g.strokeStyle = g.fillStyle = s.color || '#38bdf8';
    if (s.type === 'scatter') {
      for (let i = 0; i < s.x.length; i++) { if (!Number.isFinite(s.x[i]) || !Number.isFinite(s.y[i])) continue; g.beginPath(); if (s.marker === 'square') g.rect(X(s.x[i]) - 4, Y(s.y[i]) - 4, 8, 8); else g.arc(X(s.x[i]), Y(s.y[i]), s.r || 4, 0, 7); g.fill(); }
    } else {
      g.lineWidth = s.width || 1.6; g.setLineDash(s.dash || []); g.beginPath(); let started = false;
      for (let i = 0; i < s.x.length; i++) { if (!Number.isFinite(s.x[i]) || !Number.isFinite(s.y[i])) { started = false; continue; } const px = X(s.x[i]), py = Y(s.y[i]); started ? g.lineTo(px, py) : g.moveTo(px, py); started = true; }
      g.stroke(); g.setLineDash([]);
    }
  });
  (o.vlines || []).forEach(v => { g.strokeStyle = v.color || '#f59e0b'; g.setLineDash([4, 3]); g.beginPath(); g.moveTo(X(v.x), Tp); g.lineTo(X(v.x), H - B); g.stroke(); g.setLineDash([]); if (v.label) { g.fillStyle = v.color || '#f59e0b'; g.textAlign = 'left'; g.font = '11px "JetBrains Mono"'; g.fillText(v.label, X(v.x) + 4, Tp + 12); } });
  g.restore();
  const leg = series.filter(s => s.label);
  if (leg.length) { g.font = '11px Sarabun, sans-serif'; g.textAlign = 'left'; leg.forEach((s, i) => { g.fillStyle = s.color || '#38bdf8'; g.fillRect(L0 + 8, Tp + 8 + i * 15, 10, 3); g.fillStyle = '#dbe4ff'; g.fillText(s.label, L0 + 22, Tp + 13 + i * 15); }); }
  canvas._map = { x0, x1, y0, y1, L: L0, R, T: Tp, B, W, H, invX: px => x0 + (px - L0) / (W - L0 - R) * (x1 - x0) };
  return canvas._map;
}

/* ---------- ฉาก 3 มิติมาตรฐาน ---------- */
export function createScene(stage, opt = {}) {
  let renderer = null;
  try {
    renderer = new THREE.WebGLRenderer({ antialias: !LOW_POWER, preserveDrawingBuffer: true, powerPreference: LOW_POWER ? 'low-power' : 'high-performance' });
  } catch (err) {
    const warn = document.createElement('div');
    warn.style.cssText = 'position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:24px;background:rgba(11,16,32,0.94);color:#e2e8f0;z-index:5;font-size:14px;line-height:1.6;';
    warn.innerHTML = `<div style="font-size:28px;margin-bottom:8px;">⚠️</div><strong style="color:#fbbf24;font-size:15px;margin-bottom:6px;">เบราว์เซอร์ปิดการใช้งาน WebGL (ไม่สามารถแสดงผลโมเดล 3 มิติ)</strong><div style="max-width:460px;color:#94a3b8;font-size:13px;">หากใช้ <b>Safari</b> และเปิด <b>Lockdown Mode (โหมดล็อกดาวน์)</b> อยู่ ให้ไปที่เมนู <b>Safari → Settings for tsanaphysics.github.io... → ติ๊กออก "Enable Lockdown Mode"</b> แล้วรีเฟรชหน้าเว็บ (หรือเปิดด้วย Chrome / Edge)</div>`;
    stage.prepend(warn);
    const dummyScene = new THREE.Scene();
    const dummyCam = new THREE.PerspectiveCamera(opt.fov ?? 45, 1, 0.01, 5000);
    return { scene: dummyScene, camera: dummyCam, renderer: null, controls: { update() {}, target: new THREE.Vector3() }, onFrame() {}, resize() {} };
  }
  renderer.setPixelRatio(LOW_POWER ? 1 : Math.min(2, window.devicePixelRatio || 1));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.shadowMap.enabled = !!opt.shadows && !LOW_POWER;
  renderer.domElement.className = 'three';
  renderer.domElement.setAttribute('role', 'img');
  renderer.domElement.setAttribute('aria-label', T.sceneAlt);
  renderer.domElement.tabIndex = -1;
  stage.prepend(renderer.domElement);
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(opt.bg ?? 0x0b1020);
  const camera = new THREE.PerspectiveCamera(opt.fov ?? 45, 1, 0.01, 5000);
  camera.position.set(...(opt.cam || [6, 4, 8]));
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = !LOW_POWER;
  controls.target.set(...(opt.target || [0, 0, 0]));
  scene.add(new THREE.HemisphereLight(0xdfe8ff, 0x1a1f2e, 0.9));
  const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(5, 9, 6); key.castShadow = renderer.shadowMap.enabled;
  if (key.castShadow) { key.shadow.mapSize.set(2048, 2048); const c = key.shadow.camera; c.left = c.bottom = -12; c.right = c.top = 12; }
  scene.add(key);
  const fill = new THREE.DirectionalLight(0x88aaff, 0.5); fill.position.set(-6, 3, -4); scene.add(fill);
  const cbs = [];
  const clock = new THREE.Clock();
  let skip = 0;
  function resize() {
    const w = stage.clientWidth, h = stage.clientHeight;
    renderer.setSize(w, h, false); camera.aspect = w / Math.max(1, h); camera.updateProjectionMatrix();
  }
  new ResizeObserver(resize).observe(stage); resize();
  renderer.setAnimationLoop(() => {
    if (LOW_POWER && (skip = (skip + 1) % 2)) return;                 // โหมดประหยัดพลังงาน: ~30 fps
    if (document.hidden) return;
    const dt = Math.min(0.05 * (LOW_POWER ? 2 : 1), clock.getDelta()), t = clock.elapsedTime;
    cbs.forEach(f => f(dt, t));
    controls.update(); renderer.render(scene, camera);
  });
  return { THREE, scene, camera, renderer, controls, key, onFrame: f => cbs.push(f) };
}

/* ---------- ตัวช่วยสร้างแผงควบคุม ---------- */
export function slider(parent, { id, label, min, max, step, value, unit = '', digits = 2, onInput }) {
  const row = document.createElement('div'); row.className = 'row';
  row.innerHTML = `<label for="${id}"><span>${L(label)}</span><b id="${id}_v" aria-hidden="true"></b></label><input type="range" id="${id}" min="${min}" max="${max}" step="${step}" value="${value}">`;
  parent.appendChild(row);
  const inp = row.querySelector('input'), out = row.querySelector('b');
  const show = () => { const t = `${(+inp.value).toFixed(digits)} ${unit}`; out.textContent = t; inp.setAttribute('aria-valuetext', t); };
  inp.addEventListener('input', () => { show(); onInput && onInput(+inp.value); });
  show();
  return { el: inp, get value() { return +inp.value; }, set value(v) { inp.value = v; show(); } };
}
export function select(parent, { id, label, options, value, onChange }) {
  const row = document.createElement('div'); row.className = 'row';
  row.innerHTML = `<label for="${id}"><span>${L(label)}</span></label><select id="${id}">${options.map(o => `<option value="${o.value}">${L(o.label)}</option>`).join('')}</select>`;
  parent.appendChild(row);
  const s = row.querySelector('select'); if (value !== undefined) s.value = value;
  s.addEventListener('change', () => onChange && onChange(s.value));
  return s;
}
export function toast(msg, ms = 2600) {
  const t = document.createElement('div'); t.className = 'lk-toast'; t.setAttribute('role', 'status'); t.textContent = msg; document.body.appendChild(t);
  setTimeout(() => { t.style.opacity = 0; setTimeout(() => t.remove(), 400); }, ms);
}
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const strip = s => String(s ?? '').replace(/<[^>]+>/g, '');
const TRANS = { x: v => v, inv: v => 1 / v, sq: v => v * v, sqrt: v => Math.sqrt(v), ln: v => Math.log(v), inv2: v => 1 / (v * v) };
const TRANS_LABEL = { x: 'v', inv: '1/v', sq: 'v²', sqrt: '√v', ln: 'ln v', inv2: '1/v²' };

/* ---------- LabKit ---------- */
export class LabKit {
  constructor(cfg) {
    this.cfg = Object.assign({ minRows: 5, apiBase: '../../api/', plots: [], questions: [] }, cfg);
    const c = this.cfg, en = LANG === 'en' && c.en ? c.en : {};
    this.tr = {
      title: en.title || c.title, intro: en.intro || c.intro,
      col: k => (en.columns && en.columns[k]) || c.columns.find(x => x.key === k).label,
      plot: p => (en.plots && en.plots[p.id]) || p.label,
      q: q => (en.questions && en.questions[q.id]) || q.text,
      opts: q => (en.options && en.options[q.id]) || q.options,
      predict: c.predict ? Object.assign({}, c.predict, en.predict || {}) : null
    };
    if (c.predict && !c.questions.some(q => q.id === 'poe')) c.questions.push({ id: 'poe', type: 'text', text: T.poeQ, keywords: [] });
    this.rows = []; this.answers = {}; this.gate = null; this.params = null; this.paramsSeeded = false;
    this.startedAt = new Date().toISOString();
    this.draftKey = `nanolab_${c.id}_draft`;
    this._build();
    if (PREVIEW) { this._preview(); return; }
    this._loadDraft();
    this.renderTable(); this.renderPlot();
    this._flushOutbox(true);
    if (c.localParams) this._applyParams(c.localParams(seeded((this.gate && this.gate.sid) || String(Math.random()))), false);
    this.gate && this.gate.done ? this._fetchParams() : this._openGate();
    if ('serviceWorker' in navigator && location.protocol.startsWith('http')) navigator.serviceWorker.register('sw.js').catch(() => { });
  }
  get api() { return this.cfg.apiBase; }
  _preview() {
    const c = this.cfg;
    document.documentElement.classList.add('lk-preview');
    if (c.localParams) this._applyParams(c.localParams(seeded(String(Math.random()))), false);
    const full = location.pathname.split('/').pop() || 'index.html';
    const b = document.createElement('div'); b.className = 'lk-pvbar';
    b.innerHTML = `<span class="dot" aria-hidden="true"></span><span>${LANG === 'en' ? 'Demo mode: adjust the controls freely. Open the full lab to record and submit data.' : 'โหมดสาธิต ปรับค่าได้อิสระ เปิดแล็บเต็มเพื่อบันทึกผลและส่งงาน'}</span><a href="${esc(full)}" target="_top" rel="noopener">${LANG === 'en' ? 'Open full lab' : 'เปิดแล็บเต็ม'} ↗</a>`;
    document.getElementById('lkStage').appendChild(b);
    const t = document.createElement('button'); t.type = 'button'; t.className = 'lk-pvtoggle'; t.setAttribute('aria-expanded', 'false');
    t.textContent = LANG === 'en' ? '⚙ Controls' : '⚙ ปรับค่า';
    t.onclick = () => { const on = document.documentElement.classList.toggle('lk-pvctrl'); t.setAttribute('aria-expanded', String(on)); };
    document.getElementById('lkStage').appendChild(t);
  }

  _build() {
    const c = this.cfg;
    document.documentElement.lang = LANG;
    document.title = `${c.tag} ${strip(this.tr.title)} | 4014971 ${LANG === 'en' ? 'Physical Nanotechnology' : 'นาโนเทคโนโลยีเชิงฟิสิกส์'}`;
    const refs = (c.refs || []).map(r => `<li>${esc(r.text)}${r.doi ? ` <a href="https://doi.org/${esc(r.doi)}" target="_blank" rel="noopener">doi:${esc(r.doi)}</a>` : ''}</li>`).join('');
    const app = document.createElement('div'); app.className = 'lk-app';
    app.innerHTML = `
      <a class="lk-skip" href="#lkPanel">${T.skip}</a>
      <header class="lk-top">
        <span class="tag">${esc(c.tag)}</span>
        <h1>${esc(strip(this.tr.title))}</h1>
        <span class="lk-badge">${T.week} ${esc(c.week)} • ${esc(c.clo)}</span>
        <span class="sp"></span>
        <span class="who" id="lkWho"></span>
        <button class="lk-btn alt sm" id="lkLow" aria-pressed="${LOW_POWER}">${LOW_POWER ? T.lowOn : T.lowOff}</button>
        <button class="lk-btn alt sm" id="lkLang" lang="${LANG === 'th' ? 'en' : 'th'}">${T.lang}</button>
        <a class="home" href="index.html">${T.all}</a>
      </header>
      <main class="lk-stage" id="lkStage" aria-label="${esc(strip(this.tr.title))}">
        <div class="lk-ctrl" id="lkCtrl" role="region" aria-label="${T.ctrl}"><h2 class="h3">${T.ctrl}</h2></div>
        <div class="lk-readout" id="lkReadout" role="region" aria-label="readout"></div>
        <div class="lk-hint" aria-hidden="true">${T.hint}</div>
      </main>
      <aside class="lk-panel" id="lkPanel" tabindex="-1">
        <div class="lk-tabs" role="tablist">
          <button role="tab" id="tab-intro" aria-controls="sec-intro" data-t="intro" class="on" aria-selected="true">${T.tIntro}</button>
          <button role="tab" id="tab-data" aria-controls="sec-data" data-t="data" aria-selected="false" tabindex="-1">${T.tData}<span class="n" id="lkN">0</span></button>
          <button role="tab" id="tab-graph" aria-controls="sec-graph" data-t="graph" aria-selected="false" tabindex="-1">${T.tGraph}</button>
          <button role="tab" id="tab-submit" aria-controls="sec-submit" data-t="submit" aria-selected="false" tabindex="-1">${T.tSubmit}</button>
        </div>
        <div class="lk-body">
          <section class="lk-sec on" role="tabpanel" id="sec-intro" aria-labelledby="tab-intro" data-s="intro">${this.tr.intro}
            ${c.modelNote ? `<h4>${T.model}</h4><p class="lk-note">${L(c.modelNote)}</p>` : ''}
            ${refs ? `<h4>${T.refs}</h4><ol class="lk-refs">${refs}</ol>` : ''}
            <div id="lkParamNote" class="lk-note"></div>
            <div class="lk-credit">${LANG === 'en' ? 'Developed by Chewa Thassana, Physics Program, Faculty of Science and Technology, Rambhai Barni Rajabhat University' : 'ผู้จัดทำ: ผศ.ดร.ชีวะ ทัศนา สาขาวิชาฟิสิกส์ คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี'}</div>
          </section>
          <section class="lk-sec" role="tabpanel" id="sec-data" aria-labelledby="tab-data" data-s="data" hidden>
            <p class="lk-note">${T.dataNote(c.minRows)}</p>
            <div class="lk-btnrow">
              <button class="lk-btn" id="lkRec">${T.rec}</button>
              <button class="lk-btn alt" id="lkCsv">${T.csv}</button>
              <button class="lk-btn bad" id="lkClr">${T.clr}</button>
            </div>
            <div class="lk-tblwrap"><table class="lk-tbl" id="lkTbl"></table></div>
          </section>
          <section class="lk-sec" role="tabpanel" id="sec-graph" aria-labelledby="tab-graph" data-s="graph" hidden>
            <div class="lk-field"><label for="lkPlotSel">${T.plotSel}</label><select id="lkPlotSel">${c.plots.map((p, i) => `<option value="${i}">${esc(L(this.tr.plot(p)))}</option>`).join('')}<option value="custom">${T.custom}</option></select></div>
            <div id="lkCustom" class="lk-custom" hidden></div>
            <canvas class="lk-plot" id="lkPlot" role="img" aria-label="plot"></canvas>
            <div class="lk-fit" id="lkFit" aria-live="polite">${T.noData}</div>
            <div id="lkPred" class="lk-note"></div>
            <div class="lk-assist" id="lkAssist"></div>
            <div id="lkPlotNote" class="lk-note" style="margin-top:8px"></div>
          </section>
          <section class="lk-sec" role="tabpanel" id="sec-submit" aria-labelledby="tab-submit" data-s="submit" hidden>
            <h4>${T.who}</h4>
            <div class="lk-field"><label for="lkSid">${T.sid}</label><input id="lkSid" readonly></div>
            <div class="lk-field"><label for="lkSname">${T.sname}</label><input id="lkSname" readonly></div>
            <div class="lk-field"><label for="lkSec">${T.sec}</label><input id="lkSec"></div>
            <button class="lk-btn alt sm" id="lkChange">${T.changeUser}</button>
            <h4>${T.qs}</h4>
            <div id="lkQs"></div>
            <div id="lkScore" aria-live="polite"></div>
            <div class="lk-btnrow"><button class="lk-btn ok block" id="lkSend">${T.send}</button></div>
            <div class="lk-btnrow"><button class="lk-btn alt" id="lkJson">${T.json}</button><button class="lk-btn alt" id="lkRetry" hidden>${T.retry}</button></div>
            <p class="lk-note">${T.scoreNote}</p>
          </section>
        </div>
      </aside>`;
    document.body.appendChild(app);
    this.stage = app.querySelector('#lkStage');
    this.ctrl = app.querySelector('#lkCtrl');
    this.readoutEl = app.querySelector('#lkReadout');
    const tabs = [...app.querySelectorAll('[role=tab]')];
    tabs.forEach((b, i) => {
      b.onclick = () => this.tab(b.dataset.t);
      b.onkeydown = e => { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { const n = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length]; this.tab(n.dataset.t); n.focus(); } };
    });
    app.querySelector('#lkRec').onclick = () => this.record();
    app.querySelector('#lkCsv').onclick = () => this.downloadCSV();
    app.querySelector('#lkClr').onclick = () => { if (confirm(T.clrQ)) { this.rows = []; this._changed(); } };
    app.querySelector('#lkPlotSel').onchange = () => this.renderPlot();
    app.querySelector('#lkSend').onclick = () => this.submit();
    app.querySelector('#lkJson').onclick = () => this._download(`${c.id}_${this._val('lkSid') || 'result'}.json`, JSON.stringify(this.payload(), null, 2), 'application/json');
    app.querySelector('#lkRetry').onclick = () => this._flushOutbox(false);
    app.querySelector('#lkLang').onclick = () => { store.set('nanolab_lang', LANG === 'th' ? 'en' : 'th'); location.reload(); };
    app.querySelector('#lkLow').onclick = () => { store.set('nanolab_lowpower', LOW_POWER ? '0' : '1'); location.reload(); };
    app.querySelector('#lkChange').onclick = () => { if (confirm(LANG === 'en' ? 'Changing the experimenter clears the data table. Continue?' : 'การเปลี่ยนผู้ทดลองจะล้างตารางข้อมูล ดำเนินการต่อ?')) { this.rows = []; this.answers = {}; this.gate = null; this._saveDraft(); location.reload(); } };
    app.querySelector('#lkSec').addEventListener('input', () => this._saveDraft());
    window.addEventListener('resize', () => this.renderPlot());
    // กราฟกำหนดเอง
    const numCols = c.columns.filter(x => x.digits !== undefined && !x.input);
    const opt = numCols.map(x => `<option value="${x.key}">${esc(strip(this.tr.col(x.key)))}</option>`).join('');
    const tOpt = Object.entries(TRANS_LABEL).map(([k, v]) => `<option value="${k}">${v}</option>`).join('');
    const cu = app.querySelector('#lkCustom');
    cu.innerHTML = `<div class="lk-field"><label for="cx">${T.xAxis}</label><div class="lk-pair"><select id="cxT" aria-label="x transform">${tOpt}</select><select id="cx">${opt}</select></div></div>
      <div class="lk-field"><label for="cy">${T.yAxis}</label><div class="lk-pair"><select id="cyT" aria-label="y transform">${tOpt}</select><select id="cy">${opt}</select></div></div>`;
    if (numCols.length > 1) cu.querySelector('#cy').value = numCols[numCols.length - 1].key;
    cu.addEventListener('change', () => this.renderPlot());
    // คำถาม
    const qs = app.querySelector('#lkQs');
    c.questions.forEach((q, i) => {
      const d = document.createElement('div'); d.className = 'lk-q'; const fid = `q_${q.id}`;
      let field;
      if (q.type === 'text') field = `<textarea id="${fid}" data-q="${q.id}" placeholder="${T.textPh}"></textarea>`;
      else if (q.type === 'choice') field = `<select id="${fid}" data-q="${q.id}"><option value="">${T.choose}</option>${this.tr.opts(q).map((o, k) => `<option value="${k}">${esc(L(o))}</option>`).join('')}</select>`;
      else field = `<input id="${fid}" data-q="${q.id}" inputmode="decimal" placeholder="${T.numInp}">${q.unit ? `<div class="unit">${T.unit}: ${q.unit}</div>` : ''}`;
      d.innerHTML = `<label class="qt" for="${fid}"><b>${i + 1}.</b> ${L(this.tr.q(q))}</label>${field}`;
      qs.appendChild(d);
    });
    const onQ = e => { const k = e.target.dataset.q; if (k) { this.answers[k] = e.target.value; this._saveDraft(); } };
    qs.addEventListener('input', onQ); qs.addEventListener('change', onQ);
  }

  /* ----- ความยินยอม + ทำนายก่อนวัด ----- */
  _openGate() {
    if (document.querySelector('.lk-gate')) return;
    const c = this.cfg, pr = this.tr.predict;
    let u = null; try { u = JSON.parse(localStorage.getItem('cs2027_auth_user') || 'null'); } catch (e) { /* ไม่มีผู้ใช้ */ }
    const g = document.createElement('div'); g.className = 'lk-gate'; g.setAttribute('role', 'dialog'); g.setAttribute('aria-modal', 'true'); g.setAttribute('aria-labelledby', 'gateT');
    g.innerHTML = `<form class="lk-gatebox" novalidate>
      <h2 id="gateT">${T.gateT}: ${esc(c.tag)}</h2>
      <fieldset><legend>${T.gate1}</legend>
        <div class="lk-field"><label for="gSid">${T.sid}</label><input id="gSid" required inputmode="numeric" autocomplete="off" value="${esc(u && u.student_id || '')}"></div>
        <div class="lk-field"><label for="gName">${T.sname}</label><input id="gName" required autocomplete="name" value="${esc(u && u.student_name || '')}"></div>
        <div class="lk-field"><label for="gSec">${T.sec}</label><input id="gSec"></div>
        <label class="lk-check"><input type="checkbox" id="gConsent"> <span>${T.consent} <a href="../../privacy.html" target="_blank" rel="noopener">${T.privacy}</a></span></label>
      </fieldset>
      ${pr ? `<fieldset><legend>${T.gate2}</legend><p>${L(pr.text)}</p>
        ${pr.options.map((o, i) => `<label class="lk-check"><input type="radio" name="gPred" value="${i}"> <span>${L(o)}</span></label>`).join('')}
        <div class="lk-field"><label for="gReason">${T.reason}</label><textarea id="gReason" rows="3"></textarea></div></fieldset>` : ''}
      <p class="lk-note lk-err" id="gErr" role="alert"></p>
      <button class="lk-btn block" type="submit">${T.start}</button></form>`;
    document.body.appendChild(g);
    const f = g.querySelector('form'); setTimeout(() => g.querySelector('#gSid').focus(), 50);
    f.onsubmit = e => {
      e.preventDefault();
      const sid = g.querySelector('#gSid').value.trim(), name = g.querySelector('#gName').value.trim(), err = g.querySelector('#gErr');
      if (!/^[0-9A-Za-z\-]{5,15}$/.test(sid)) { err.textContent = T.badSid; return; }
      if (name.length < 3) { err.textContent = T.badName; return; }
      if (!g.querySelector('#gConsent').checked) { err.textContent = T.needConsent; return; }
      let pred = null;
      if (pr) { const ch = g.querySelector('input[name=gPred]:checked'), rs = g.querySelector('#gReason').value.trim(); if (!ch || rs.length < 10) { err.textContent = T.needPred; return; } pred = { choice: +ch.value, text: strip(L(pr.options[+ch.value])), reason: rs }; }
      this.gate = { done: true, sid, name, sec: g.querySelector('#gSec').value.trim(), consentAt: new Date().toISOString(), prediction: pred };
      this._fillWho(); this._saveDraft(); g.remove(); this._fetchParams(); document.getElementById('lkPanel').focus();
    };
  }
  async _fetchParams() {
    const c = this.cfg; if (!c.localParams && !c.onParams) return;
    let p = null, ok = false;
    const isStatic = window.GSheetsDB && window.GSheetsDB.isStaticHost();
    if (location.protocol.startsWith('http') && !isStatic) {
      try {
        const r = await fetch(`${this.api}lab_params.php?lab_id=${encodeURIComponent(c.id)}&student_id=${encodeURIComponent(this.gate.sid)}`, { credentials: 'same-origin' });
        const j = await r.json(); if (j.status === 'success') { p = j.params; ok = true; }
      } catch (e) { /* ออฟไลน์ */ }
    }
    if (!p && c.localParams) p = c.localParams(seeded(this.gate.sid + c.id));
    this._applyParams(p, ok);
  }
  _applyParams(p, ok) {
    this.params = p; this.paramsSeeded = ok;
    if (this.cfg.onParams && p) this.cfg.onParams(p);
    const n = document.getElementById('lkParamNote'); if (n && this.gate) n.textContent = T.params(ok);
  }
  _fillWho() {
    if (!this.gate) { document.getElementById('lkWho').textContent = ''; return; }
    document.getElementById('lkSid').value = this.gate.sid; document.getElementById('lkSname').value = this.gate.name;
    if (this.gate.sec && !document.getElementById('lkSec').value) document.getElementById('lkSec').value = this.gate.sec;
    document.getElementById('lkWho').textContent = `${this.gate.name} (${this.gate.sid})`;
  }

  _val(id) { return (document.getElementById(id)?.value || '').trim(); }
  tab(t) {
    document.querySelectorAll('.lk-tabs [role=tab]').forEach(b => { const on = b.dataset.t === t; b.classList.toggle('on', on); b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; });
    document.querySelectorAll('.lk-sec').forEach(s => { const on = s.dataset.s === t; s.classList.toggle('on', on); s.hidden = !on; });
    if (t === 'graph') requestAnimationFrame(() => this.renderPlot());
  }
  readout(title, kv) {
    this.readoutEl.innerHTML = `<div class="t">${esc(title)}</div>` + Object.entries(kv).map(([k, v]) => `<div class="kv"><span>${esc(k)}</span><span>${esc(v)}</span></div>`).join('');
  }
  record() {
    if (!this.gate) { this._openGate(); return; }
    if (this.cfg.canRecord && !this.cfg.canRecord()) return;
    const r = this.cfg.measure();
    if (!r) return;
    this.rows.push(r); this._changed();
    toast(T.recOk(this.rows.length));
  }
  addRow(r) { this.rows.push(r); this._changed(); }
  _changed() { this.renderTable(); this.renderPlot(); this._saveDraft(); }
  renderTable() {
    const cols = this.cfg.columns, t = document.getElementById('lkTbl');
    document.getElementById('lkN').textContent = this.rows.length;
    t.innerHTML = `<caption class="sr">${esc(strip(this.tr.title))}</caption><thead><tr><th scope="col">#</th>${cols.map(c => `<th scope="col">${this.tr.col(c.key)}${c.unit ? `<br><span style="font-weight:400">(${c.unit})</span>` : ''}</th>`).join('')}<th scope="col"><span class="sr">${T.del}</span></th></tr></thead><tbody>` +
      this.rows.map((r, i) => `<tr><td>${i + 1}</td>${cols.map(c => c.input ? `<td><input aria-label="${esc(strip(this.tr.col(c.key)))} #${i + 1}" data-r="${i}" data-k="${c.key}" value="${esc(r[c.key] ?? '')}" placeholder="${esc(c.placeholder || '')}"></td>` : `<td>${typeof r[c.key] === 'number' ? fmt(r[c.key], c.digits ?? 3) : esc(r[c.key] ?? '')}</td>`).join('')}<td><button class="x" data-del="${i}" aria-label="${T.del} ${i + 1}">✕</button></td></tr>`).join('') + '</tbody>';
    t.querySelectorAll('input').forEach(inp => inp.oninput = () => { this.rows[+inp.dataset.r][inp.dataset.k] = inp.value; this.renderPlot(); this._saveDraft(); });
    t.querySelectorAll('[data-del]').forEach(b => b.onclick = () => { this.rows.splice(+b.dataset.del, 1); this._changed(); });
  }
  _plotDef() {
    const v = document.getElementById('lkPlotSel').value; const cu = document.getElementById('lkCustom');
    cu.hidden = v !== 'custom';
    if (v !== 'custom') return this.cfg.plots[+v || 0];
    const xk = document.getElementById('cx').value, yk = document.getElementById('cy').value, xt = document.getElementById('cxT').value, yt = document.getElementById('cyT').value;
    const lab = (k, tf) => TRANS_LABEL[tf].replace('v', strip(this.tr.col(k)));
    return { id: 'custom', x: r => TRANS[xt](+r[xk]), y: r => TRANS[yt](+r[yk]), xLabel: lab(xk, xt), yLabel: lab(yk, yt) };
  }
  fits() {
    const out = {};
    this.cfg.plots.forEach(p => {
      const pts = this.rows.map(r => [p.x(r), p.y(r)]).filter(([a, b]) => Number.isFinite(a) && Number.isFinite(b));
      const f = p.fit === false ? null : linreg(pts.map(q => q[0]), pts.map(q => q[1]));
      out[p.id] = f ? { slope: f.slope, intercept: f.intercept, r2: f.r2, n: f.n, se_m: f.se_m, se_c: f.se_c } : { n: pts.length };
    });
    return out;
  }
  diagnose(p, pts, f) {
    const D = T.dx, out = [];
    if (pts.length < 5) out.push(D.few);
    if (pts.length >= 2) {
      const xs = pts.map(q => q[0]), mn = Math.min(...xs), mx = Math.max(...xs), mean = xs.reduce((a, b) => a + b, 0) / xs.length;
      if ((mx - mn) / (Math.abs(mean) || 1) < 0.25) out.push(D.narrow);
      const dup = xs.length - new Set(xs.map(v => v.toPrecision(5))).size; if (dup > 0) out.push(D.dup(dup));
    }
    if (f && f.n >= 4) {
      if (f.r2 < 0.95) out.push(D.r2(f.r2.toFixed(3)));
      const bad = f.res.map((e, i) => (f.s > 0 && Math.abs(e) > 2.5 * f.s ? i + 1 : 0)).filter(Boolean); if (bad.length) out.push(D.out(bad.join(', ')));
      const rel = Math.abs(f.se_m / f.slope) * 100; if (rel > 10) out.push(D.se(rel.toFixed(0)));
    }
    if (p.hint) { const h = p.hint(this.rows); if (h) out.push(L(h)); }
    if (!out.length) out.push(f ? D.ok : (LANG === 'en' ? 'Enough points recorded; read values from the graph' : 'บันทึกข้อมูลเพียงพอแล้ว อ่านค่าจากกราฟเพื่อตอบคำถาม'));
    return out;
  }
  renderPlot() {
    const sel = document.getElementById('lkPlotSel'); if (!sel) return;
    const p = this._plotDef();
    const cv = document.getElementById('lkPlot');
    if (!cv.offsetParent) return;
    const pts = [];
    this.rows.forEach(r => { const a = p.x(r), b = p.y(r); if (Number.isFinite(a) && Number.isFinite(b)) pts.push([a, b]); });
    const series = [{ type: 'scatter', x: pts.map(q => q[0]), y: pts.map(q => q[1]), color: '#38bdf8', label: LANG === 'en' ? 'measured' : 'ค่าที่วัด' }];
    const f = p.fit === false ? null : linreg(series[0].x, series[0].y);
    const fitEl = document.getElementById('lkFit');
    if (f) {
      const xa = Math.min(...series[0].x), xb = Math.max(...series[0].x);
      series.push({ type: 'line', x: [xa, xb], y: [f.slope * xa + f.intercept, f.slope * xb + f.intercept], color: '#f59e0b', dash: [6, 4], label: LANG === 'en' ? 'linear fit' : 'เส้นถดถอย' });
      fitEl.innerHTML = `${T.line}: y = (${fmt(f.slope, 4)} ± ${fmt(f.se_m, 2)}) x + (${fmt(f.intercept, 4)} ± ${fmt(f.se_c, 2)})<br>R² = ${f.r2.toFixed(4)} • n = ${f.n}` + (p.fitText ? `<br>${L(p.fitText(f))}` : '');
    } else fitEl.textContent = p.fit === false ? `${T.points} n = ${pts.length}` : T.noData;
    if (p.ref) { const rf = p.ref(this.rows); if (rf) series.push({ type: 'line', x: rf.x, y: rf.y, color: '#c084fc', width: 1.6, dash: [2, 3], label: L(rf.label) || T.ref }); }
    plot(cv, { series, xLabel: L(p.xLabel), yLabel: L(p.yLabel), yZero: p.yZero });
    cv.setAttribute('aria-label', `${L(p.yLabel)} vs ${L(p.xLabel)}: ${pts.length} points${f ? `, slope ${fmt(f.slope, 4)}, intercept ${fmt(f.intercept, 4)}, R² ${f.r2.toFixed(3)}` : ''}`);
    document.getElementById('lkPlotNote').innerHTML = L(p.note) || '';
    const pr = this.gate && this.gate.prediction; document.getElementById('lkPred').innerHTML = pr ? `<b>${T.yourPred}:</b> ${esc(pr.text)} — ${esc(pr.reason)}` : '';
    const dx = this.diagnose(p, pts, f);
    document.getElementById('lkAssist').innerHTML = `<div class="t">${T.assistant}</div><ul>${dx.map(s => `<li>${esc(s)}</li>`).join('')}</ul>`;
  }
  score() {   // คะแนนประมาณการในเครื่อง (ใช้แสดงเมื่อออฟไลน์เท่านั้น)
    const c = this.cfg, ctx = { rows: this.rows, fits: this.fits(), answers: this.answers, params: this.params || {} };
    const data = 30 * Math.min(1, this.rows.length / c.minRows);
    const num = c.questions.filter(q => q.type !== 'text'), txt = c.questions.filter(q => q.type === 'text');
    let a = 0;
    num.forEach(q => { const v = this.answers[q.id]; let s = 0; if (v !== undefined && v !== '') { try { s = q.type === 'choice' ? (+v === (typeof q.correct === 'function' ? q.correct(ctx) : q.correct) ? 1 : 0) : (q.check ? q.check(+String(v).replace(',', '.'), ctx) : 0); } catch (e) { s = 0; } } a += s; });
    let t = 0;
    txt.forEach(q => { const v = (this.answers[q.id] || '').trim(); let s = v.length >= 80 ? 0.7 : v.length >= 30 ? 0.4 : 0; if (q.keywords && q.keywords.length && v) { const hit = q.keywords.filter(k => v.toLowerCase().includes(k.toLowerCase())).length; s += 0.3 * Math.min(1, hit / Math.max(1, Math.ceil(q.keywords.length / 2))); } else if (v.length >= 80) s += 0.3; t += Math.min(1, s); });
    const analysis = num.length ? 50 * a / num.length : 50, conclusion = txt.length ? 20 * t / txt.length : 20;
    return { data: +data.toFixed(1), analysis: +analysis.toFixed(1), conclusion: +conclusion.toFixed(1), total: +(data + analysis + conclusion).toFixed(1), max: 100, preview: true };
  }
  payload() {
    const c = this.cfg;
    return {
      lab_id: c.id, lab_title: strip(c.title), week: c.week, clo: c.clo, lang: LANG,
      student_id: this.gate ? this.gate.sid : '', student_name: this.gate ? this.gate.name : '', section: this._val('lkSec'),
      consent: { given: !!(this.gate && this.gate.consentAt), at: this.gate ? this.gate.consentAt : null }, prediction: this.gate ? this.gate.prediction : null,
      columns: c.columns.map(x => ({ key: x.key, label: strip(x.label), unit: x.unit || '' })),
      rows: this.rows, fits: this.fits(), answers: this.answers,
      questions: c.questions.map(q => ({ id: q.id, text: strip(L(q.text)), type: q.type || 'number' })),
      auto_score: this.score(),
      meta: { started_at: this.startedAt, submitted_at: new Date().toISOString(), params: c.getParams ? c.getParams() : {}, params_seeded: this.paramsSeeded, ua: navigator.userAgent, version: 'nanolab3d-2.0', low_power: LOW_POWER }
    };
  }
  async submit() {
    if (!this.gate) { this._openGate(); return; }
    const p = this.payload();
    if (this.rows.length < 2) { toast(T.needRows); this.tab('data'); return; }
    const btn = document.getElementById('lkSend'); btn.disabled = true; btn.textContent = T.sending;
    const gsRow = (rid, sc) => ({
      result_id: rid || ('NL-' + Date.now()),
      student_id: p.student_id, student_name: p.student_name, section: p.section || '',
      lab_id: p.lab_id, lab_title: p.lab_title, week: p.week, clo: p.clo || '',
      n_rows: p.rows.length, score_data: sc.data, score_analysis: sc.analysis,
      score_conclusion: sc.conclusion, score_total: sc.total
    });
    try {
      if (window.GSheetsDB && window.GSheetsDB.isStaticHost()) {
        if (window.GSheetsDB.getUrl()) {
          const rid = 'NL-' + Date.now();
          const gRes = await window.GSheetsDB.insert('LabResults', gsRow(rid, p.auto_score));
          if (gRes && !gRes.queued) {
            this._showScore(p.auto_score, false, T.sent(rid));
            toast(T.sent(rid));
            btn.disabled = false; btn.textContent = T.send;
            return;
          }
        }
        throw new Error('offline_queue');
      }
      const res = await this._post(p);
      this._showScore(res.score || p.auto_score, !!res.score, T.sent(res.result_id));
      toast(T.sent(res.result_id));
      if (window.GSheetsDB) window.GSheetsDB.dualSync('LabResults', gsRow(res.result_id, res.score || p.auto_score)).catch(() => {});
    } catch (e) {
      if (window.GSheetsDB && window.GSheetsDB.getUrl() && e.message !== 'offline_queue') {
        const rid = 'NL-' + Date.now();
        const gRes = await window.GSheetsDB.insert('LabResults', gsRow(rid, p.auto_score));
        if (gRes && !gRes.queued) {
          this._showScore(p.auto_score, false, T.sent(rid));
          toast(T.sent(rid));
          btn.disabled = false; btn.textContent = T.send;
          return;
        }
      }
      const box = store.json('nanolab_outbox', []); box.push(p); store.set('nanolab_outbox', JSON.stringify(box));
      this._showScore(p.auto_score, false, T.queued(e.message));
      document.getElementById('lkRetry').hidden = false;
    }
    btn.disabled = false; btn.textContent = T.send;
  }
  async _post(p) {
    if (location.protocol === 'file:') throw new Error(T.fileMode);
    const r = await fetch(`${this.api}lab_submit.php`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(p), credentials: 'same-origin' });
    let j = null; try { j = await r.json(); } catch (e) { /* ไม่ใช่ JSON */ }
    if (!r.ok || !j || j.status !== 'success') throw new Error((j && j.message) || `HTTP ${r.status}`);
    return j;
  }
  async _flushOutbox(silent) {
    const box = store.json('nanolab_outbox', []);
    if (!box.length) return;
    const left = [];
    const isStatic = window.GSheetsDB && window.GSheetsDB.isStaticHost();
    for (const p of box) {
      try {
        if (isStatic && window.GSheetsDB.getUrl()) {
          const sc = (p.auto_score || {});
          const gRes = await window.GSheetsDB.insert('LabResults', {
            result_id: 'NL-' + Date.now(),
            student_id: p.student_id, student_name: p.student_name, section: p.section || '',
            lab_id: p.lab_id, lab_title: p.lab_title, week: p.week, clo: p.clo || '',
            n_rows: (p.rows || []).length, score_data: sc.data, score_analysis: sc.analysis,
            score_conclusion: sc.conclusion, score_total: sc.total
          });
          if (!gRes || gRes.queued) left.push(p);
        } else {
          await this._post(p);
        }
      } catch (e) { left.push(p); }
    }
    store.set('nanolab_outbox', JSON.stringify(left));
    const btn = document.getElementById('lkRetry'); if (btn) btn.hidden = !left.length;
    if (box.length - left.length > 0) toast(T.flushed(box.length - left.length));
    else if (!silent) toast(T.noServer);
  }
  _showScore(s, official, msg) {
    document.getElementById('lkScore').innerHTML = `<div class="lk-score${official ? '' : ' pv'}"><div class="lk-note">${official ? T.official : T.preview}</div><div class="big">${s.total} / 100</div><div class="lk-note">${T.sData} ${s.data}/30 • ${T.sAna} ${s.analysis}/50 • ${T.sCon} ${s.conclusion}/20</div><div class="lk-note" style="margin-top:6px">${esc(msg)}</div></div>`;
  }
  downloadCSV() {
    const cols = this.cfg.columns;
    const lines = [cols.map(c => `"${strip(this.tr.col(c.key))}${c.unit ? ` (${c.unit})` : ''}"`).join(',')].concat(this.rows.map(r => cols.map(c => JSON.stringify(r[c.key] ?? '')).join(',')));
    this._download(`${this.cfg.id}_data.csv`, '﻿' + lines.join('\n'), 'text/csv');
  }
  _download(name, text, type) {
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type })); a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  }
  _saveDraft() { if (PREVIEW) return; store.set(this.draftKey, JSON.stringify({ rows: this.rows, answers: this.answers, gate: this.gate, sec: this._val('lkSec') })); }
  _loadDraft() {
    const d = store.json(this.draftKey, null);
    if (d) {
      this.rows = d.rows || []; this.answers = d.answers || {}; this.gate = d.gate || null;
      if (d.sec) document.getElementById('lkSec').value = d.sec;
      document.querySelectorAll('[data-q]').forEach(el => { if (this.answers[el.dataset.q] !== undefined) el.value = this.answers[el.dataset.q]; });
    }
    this._fillWho();
  }
}
