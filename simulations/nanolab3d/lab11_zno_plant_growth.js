import { LabKit, createScene, slider, select, gauss, fmt, near, plot, toast, L, THREE } from './labkit.js';

/* LAB 11 ผลของอนุภาคนาโนซิงค์ออกไซด์ต่อการเจริญเติบโตของพริกหวาน
   ข้อมูลอ้างอิงจากงานวิจัยของผู้สอน: Thassana, C. et al. (2018) ASEAN J. Sci. Tech. Rep. 21(3) 51–57
   ตาราง 1 การงอก (จาก 10 เมล็ด) • ตาราง 2 ความสูงต้นกล้าสัปดาห์ 1–3 • ตาราง 3 ความสูง/ความยาวรากหลังย้ายปลูก 6 สัปดาห์ • ตาราง 4 น้ำหนักสด/แห้ง
   ค่าระหว่างจุดวัดเป็นการประมาณในช่วงเวลาเท่านั้น ไม่ขยายผลไปยังความเข้มข้นที่งานวิจัยไม่ได้ทดลอง */
const DOSES = [0, 10, 20, 30];
const GERM = { 0: 8, 10: 8, 20: 9, 30: 6 };
const SEED = { 0: [[1.66, 0.05], [3.60, 0.07], [5.68, 0.08]], 10: [[1.73, 0.08], [3.76, 0.10], [5.67, 0.08]], 20: [[1.83, 0.07], [3.81, 0.08], [5.79, 0.08]], 30: [[1.58, 0.08], [3.42, 0.11], [5.62, 0.18]] };
const FINAL = { 0: { H: 19.48, sH: 2.62, R: 11.30, sR: 1.80, leaf: 6, fw: 8.8746, dw: 1.6999 }, 10: { H: 19.76, sH: 2.03, R: 8.20, sR: 2.02, leaf: 7, fw: 10.1821, dw: 1.8946 },
  20: { H: 22.36, sH: 0.70, R: 18.20, sR: 1.50, leaf: 10, fw: 13.7211, dw: 2.1921 }, 30: { H: 21.68, sH: 1.23, R: 18.20, sR: 1.30, leaf: 9, fw: 11.8423, dw: 2.0034 } };
const CV_FW = 0.08, NPL = 5, HARVEST = 63;
const st = { dose: 20, day: 21, next: { 0: 0, 10: 0, 20: 0, 30: 0 }, harvested: false };
const Z = {}; DOSES.forEach(d => { Z[d] = Array.from({ length: NPL }, () => ({ h: gauss(1), r: gauss(1), w: gauss(1), m: gauss(1) })); });
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
function heightMean(d, day) {
  const w = day / 7, s = SEED[d];
  if (w <= 0.5) return 0;
  if (w < 1) return s[0][0] * (w - 0.5) / 0.5;
  if (w <= 3) { const i = Math.min(1, Math.floor(w - 1)); return lerp(s[i][0], s[i + 1][0], w - 1 - i); }
  const tau = Math.min(6, w - 3), k = 0.25, f = (1 - Math.exp(-k * tau)) / (1 - Math.exp(-k * 6));
  return lerp(s[2][0], FINAL[d].H, f);
}
function heightSD(d, day) {
  const w = day / 7, s = SEED[d];
  if (w <= 3) { const i = clamp(Math.floor(w - 1), 0, 1); return lerp(s[i][1], s[i + 1][1], clamp(w - 1 - i, 0, 1)); }
  return lerp(s[2][1], FINAL[d].sH, Math.min(6, w - 3) / 6);
}
const plantH = (d, i, day = st.day) => Math.max(0, heightMean(d, day) + Z[d][i].h * heightSD(d, day));

const lab = new LabKit({
  id: 'lab11_zno_plant_growth', tag: 'LAB 11', week: 13, clo: 'CLO 4', minRows: 10,
  title: 'ผลของอนุภาคนาโนซิงค์ออกไซด์ต่อการเจริญเติบโตของพริกหวาน (จากงานวิจัยของผู้สอน)',
  intro: `
    <h4>ที่มา</h4>
    <p>ปฏิบัติการนี้สร้างจากงานวิจัยของผู้สอน (Thassana et al., 2018) ที่รดน้ำผสมอนุภาคนาโน ZnO ความเข้มข้น 0, 10, 20 และ 30 mg/L ให้พริกหวานตั้งแต่แช่เมล็ด ระยะต้นกล้า 3 สัปดาห์ และหลังย้ายปลูกอีก 6 สัปดาห์ ค่าเฉลี่ยและส่วนเบี่ยงเบนมาตรฐานในแบบจำลองมาจากตารางผลการทดลองจริงของบทความ</p>
    <h4>วัตถุประสงค์</h4>
    <ol><li>วัดความสูงต้นพริกรายต้นในแต่ละความเข้มข้นตามเวลา และหาอัตราการเจริญเติบโตสัมพัทธ์ (RGR)</li>
    <li>เปรียบเทียบความสูง ความยาวราก และความชื้นของพืชเมื่อเก็บเกี่ยว เพื่อหาความเข้มข้นที่เหมาะสม</li>
    <li>อภิปรายผลตอบสนองต่อปริมาณ (dose–response) ความเป็นพิษ และความปลอดภัยของวัสดุนาโนในการเกษตร</li></ol>
    <h4>ทฤษฎีย่อ</h4>
    <div class="lk-eq">ระยะต้นกล้าเติบโตแบบเอกซ์โพเนนเชียล: H(t) = H₀·e^(RGR·t) → ln H = ln H₀ + RGR·t</div>
    <div class="lk-eq">ความชื้นของพืช (%) = (น้ำหนักสด − น้ำหนักแห้ง) / น้ำหนักสด × 100</div>
    <p>อนุภาค ZnO มีพื้นที่ผิวต่อปริมาตรสูง ละลายปลดปล่อย Zn²⁺ ซึ่งเป็นธาตุอาหารรองของพืช ปริมาณน้อยกระตุ้นการเจริญ แต่ปริมาณมากอาจเป็นพิษ จึงต้องศึกษาผลตอบสนองต่อปริมาณเสมอ</p>
    <h4>ขั้นตอน</h4>
    <ol><li>เลือกความเข้มข้น ตั้งวันที่ 7, 14 และ 21 แล้ววัดความสูงต้นกล้าครบ 5 ต้นในแต่ละวัน ทำทุกความเข้มข้น</li>
    <li>เลื่อนไปวันที่ ${HARVEST} (หลังย้ายปลูก 6 สัปดาห์) วัดและเก็บเกี่ยวทุกความเข้มข้น ระบบจะบันทึกความยาวราก น้ำหนักสด และน้ำหนักแห้งให้</li>
    <li>วิเคราะห์กราฟ ln H กับสัปดาห์ และกราฟความสูงกับความเข้มข้น แล้วตอบคำถาม</li></ol>`,
  refs: [
    { text: 'Thassana, C., Phuengkum, N., Srikongrug, S., Petpaiboon, J., Noenrimnong, W. (2018). ผลของอนุภาคนาโนซิงค์ออกไซด์ต่อการเจริญเติบโตของพริกหวาน (The Effect of Zinc Oxide Nanoparticles on Growth of Sweet Chilli). ASEAN Journal of Scientific and Technological Reports 21(3), 51–57. https://ph02.tci-thaijo.org/index.php/tsujournal/article/view/151746' }
  ],
  modelNote: { th: 'ค่าเฉลี่ยและ SD ที่จุดวัดมาจากตาราง 1–4 ของบทความ ระหว่างจุดวัดใช้การประมาณเชิงเส้น (ต้นกล้า) และเส้นโค้งอิ่มตัว (หลังย้ายปลูก) บทความไม่รายงาน SD ของน้ำหนัก แบบจำลองจึงใช้ CV 8% ส่วน SD ความสูงที่ 20 mg/L ใช้ 0.70 ตามบทคัดย่อ (ตารางพิมพ์ 0.07) แบบจำลองไม่ขยายผลไปยังความเข้มข้นที่ไม่ได้ทดลอง', en: 'Means and SDs at measured points come from Tables 1–4 of the paper; linear interpolation (seedlings) and a saturating curve (after transplant) between points. Weights have no reported SD, so 8% CV is assumed. The 20 mg/L height SD uses 0.70 from the abstract (table prints 0.07). No extrapolation beyond tested doses.' },
  predict: { text: { th: 'ถ้ารดน้ำผสมอนุภาค ZnO มากขึ้นจาก 0 → 30 mg/L ความสูงของพริกหวานเมื่อเก็บเกี่ยวจะเป็นอย่างไร', en: 'Increasing ZnO from 0 to 30 mg/L, how will harvest height change?' },
    options: [{ th: 'เพิ่มขึ้นตลอดตามปริมาณ ZnO', en: 'Keeps increasing with dose' }, { th: 'เพิ่มขึ้นถึงค่าหนึ่งแล้วไม่เพิ่ม/ลดลง (มีค่าเหมาะสม)', en: 'Rises to an optimum then levels off or falls' }, { th: 'ลดลงตลอดเพราะอนุภาคนาโนเป็นพิษ', en: 'Keeps falling because nanoparticles are toxic' }, { th: 'ไม่ต่างกันเลย', en: 'No difference' }] },
  columns: [
    { key: 'dose', label: 'ZnO', unit: 'mg/L', digits: 0 }, { key: 'day', label: 'วันที่', digits: 0 }, { key: 'week', label: 'สัปดาห์', digits: 2 },
    { key: 'plant', label: 'ต้นที่', digits: 0 }, { key: 'H', label: 'ความสูงลำต้น H', unit: 'cm', digits: 2 },
    { key: 'root', label: 'ความยาวราก', unit: 'cm', digits: 2 }, { key: 'fw', label: 'น้ำหนักสด', unit: 'g', digits: 3 }, { key: 'dw', label: 'น้ำหนักแห้ง', unit: 'g', digits: 3 }, { key: 'moist', label: 'ความชื้น', unit: '%', digits: 2 }
  ],
  plots: [
    { id: 'rgr', label: { th: 'ln H กับสัปดาห์ (ระยะต้นกล้า สัปดาห์ 1–3) → RGR', en: 'ln H vs week (seedlings, weeks 1–3) → RGR' },
      x: r => (r.week >= 0.99 && r.week <= 3.01 && r.H > 0 ? r.week : NaN), y: r => (r.week >= 0.99 && r.week <= 3.01 && r.H > 0 ? Math.log(r.H) : NaN), xLabel: { th: 'สัปดาห์', en: 'week' }, yLabel: 'ln H',
      fitText: f => ({ th: `RGR ≈ ${fmt(f.slope, 3)} ต่อสัปดาห์ • ความสูงเพิ่มเป็น ${fmt(Math.exp(f.slope), 2)} เท่าต่อสัปดาห์`, en: `RGR ≈ ${fmt(f.slope, 3)} per week • height ×${fmt(Math.exp(f.slope), 2)} per week` }),
      hint: rows => new Set(rows.filter(r => r.week >= 0.99 && r.week <= 3.01).map(r => r.dose)).size > 1 ? { th: 'มีหลายความเข้มข้นปนกัน ให้ลบหรือแยกวิเคราะห์ทีละความเข้มข้น (ใช้กราฟกำหนดเองช่วยได้)', en: 'Several doses are mixed; analyse one dose at a time' } : null },
    { id: 'dose', label: { th: 'ความสูงเมื่อเก็บเกี่ยว กับความเข้มข้น ZnO', en: 'Harvest height vs ZnO dose' }, x: r => (r.day >= HARVEST ? r.dose : NaN), y: r => (r.day >= HARVEST ? r.H : NaN), xLabel: 'ZnO (mg/L)', yLabel: 'H (cm)', fit: false },
    { id: 'moist', label: { th: 'ความชื้นของพืช กับความเข้มข้น ZnO', en: 'Plant moisture vs ZnO dose' }, x: r => (r.moist != null ? r.dose : NaN), y: r => (r.moist != null ? r.moist : NaN), xLabel: 'ZnO (mg/L)', yLabel: { th: 'ความชื้น (%)', en: 'moisture (%)' }, fit: false }
  ],
  questions: [
    { id: 'q1', text: 'อัตราการเจริญเติบโตสัมพัทธ์ (RGR) ของชุดควบคุม (0 mg/L) ในระยะต้นกล้า สัปดาห์ 1–3', unit: 'ต่อสัปดาห์', check: v => near(v, Math.log(5.68 / 1.66) / 2, 0.08) },
    { id: 'q2', text: 'ความสูงเฉลี่ยเมื่อเก็บเกี่ยวที่ 20 mg/L สูงกว่าชุดควบคุมกี่เปอร์เซ็นต์', unit: '%', check: v => near(v, 100 * (22.36 - 19.48) / 19.48, 0.30) },
    { id: 'q3', text: 'ความชื้นเฉลี่ยของพืชที่ 20 mg/L', unit: '%', check: v => near(v, 84.02, 0.02) },
    { id: 'q4', type: 'choice', text: 'ความเข้มข้นใดให้การเจริญเติบโตโดยรวมดีที่สุด (ความสูง ราก ใบ และมวล)', options: ['0 mg/L', '10 mg/L', '20 mg/L', '30 mg/L'], correct: 2 },
    { id: 'q5', type: 'choice', text: 'ที่ 30 mg/L เมล็ดงอกเพียง 6 ใน 10 เมล็ด แต่ต้นที่รอดสูงใกล้เคียง 20 mg/L ข้อสรุปใดเหมาะสมที่สุด', options: ['ผลตอบสนองต่อปริมาณขึ้นกับระยะการเจริญ ระยะงอกไวต่อความเป็นพิษมากกว่า จึงควรใช้ปริมาณที่ต่ำกว่าและทดสอบซ้ำด้วยจำนวนตัวอย่างมากขึ้น', 'ZnO ที่ 30 mg/L ปลอดภัยทุกกรณีเพราะต้นที่รอดสูง', 'การงอกไม่เกี่ยวกับ ZnO เลย', 'ควรเพิ่มเป็น 50 mg/L เพราะต้นจะสูงขึ้นอีก'], correct: 0 },
    { id: 'q6', type: 'text', text: 'ในฐานะครูฟิสิกส์ จงอธิบายด้วยแนวคิดอัตราส่วนพื้นที่ผิวต่อปริมาตรว่าทำไมอนุภาคนาโน ZnO จึงส่งผลต่อพืชได้ที่ปริมาณน้อย และเสนอข้อควรระวังด้านความปลอดภัยและสิ่งแวดล้อม 2 ข้อ', keywords: ['พื้นที่ผิว', 'Zn', 'ปลดปล่อย', 'ปริมาณ', 'พิษ', 'สะสม', 'ดิน', 'ความปลอดภัย'] }
  ],
  en: {
    title: 'Effect of ZnO nanoparticles on sweet chilli growth (from the instructor’s research)',
    intro: `<h4>Background</h4><p>Based on Thassana et al. (2018): sweet chilli watered with 0, 10, 20 and 30 mg/L ZnO nanoparticles from seed soaking through 3 weeks of seedlings and 6 weeks after transplanting. Means and SDs come from the paper’s tables.</p>
      <h4>Objectives</h4><ol><li>Measure plant height over time per dose and find the relative growth rate (RGR).</li><li>Compare height, root length and moisture at harvest to find the optimal dose.</li><li>Discuss dose–response, toxicity and nano-safety in agriculture.</li></ol>
      <h4>Theory</h4><div class="lk-eq">ln H = ln H₀ + RGR·t</div><div class="lk-eq">Moisture (%) = (fresh − dry)/fresh × 100</div>
      <h4>Procedure</h4><ol><li>For each dose, set day 7, 14, 21 and measure all 5 seedlings.</li><li>Go to day ${HARVEST} and harvest every dose.</li><li>Analyse ln H vs week and height vs dose.</li></ol>`,
    columns: { dose: 'ZnO', day: 'Day', week: 'Week', plant: 'Plant', H: 'Stem height H', root: 'Root length', fw: 'Fresh weight', dw: 'Dry weight', moist: 'Moisture' },
    questions: { q1: 'RGR of the control (0 mg/L) seedlings, weeks 1–3', q2: 'Percent increase of mean harvest height at 20 mg/L over control', q3: 'Mean plant moisture at 20 mg/L', q4: 'Which dose gave the best overall growth?', q5: 'At 30 mg/L only 6/10 seeds germinated but survivors grew nearly as tall as at 20 mg/L. Best conclusion?', q6: 'Explain with the surface-to-volume ratio why ZnO nanoparticles affect plants at low doses, and give two safety/environmental precautions' },
    options: { q4: ['0 mg/L', '10 mg/L', '20 mg/L', '30 mg/L'], q5: ['Dose–response depends on growth stage; germination is more sensitive, so use lower doses and replicate with larger samples', '30 mg/L is always safe because survivors are tall', 'Germination is unrelated to ZnO', 'Increase to 50 mg/L for taller plants'] }
  },
  getParams: () => ({ dose: st.dose, day: st.day }),
  canRecord: () => { if (st.day < 7) { toast(L({ th: 'ต้นกล้ายังไม่โผล่พ้นดิน ให้เริ่มวัดตั้งแต่วันที่ 7', en: 'Seedlings have not emerged yet; start from day 7' })); return false; } return true; },
  measure: () => {
    const d = st.dose, n = st.day < 21 ? Math.round(GERM[d] / 2) : NPL, i = st.next[d] % n; st.next[d] = (i + 1) % n;
    const H = +(plantH(d, i) + gauss(0.03)).toFixed(2);
    const row = { dose: d, day: st.day, week: +(st.day / 7).toFixed(2), plant: i + 1, H, root: null, fw: null, dw: null, moist: null };
    if (st.day >= HARVEST) {
      const F = FINAL[d], z = Z[d][i];
      const fw = F.fw * (1 + CV_FW * z.w), m0 = 100 * (1 - F.dw / F.fw), moist = clamp(m0 + 0.8 * z.m, 50, 99), dw = fw * (1 - moist / 100);
      Object.assign(row, { root: +(F.R + F.sR * z.r + gauss(0.05)).toFixed(2), fw: +(fw + gauss(0.002)).toFixed(4), dw: +(dw + gauss(0.001)).toFixed(4) });
      row.moist = +(100 * (row.fw - row.dw) / row.fw).toFixed(2);
    }
    return row;
  }
});

/* ---------- ฉาก 3 มิติ: เรือนเพาะชำ 4 แถว (0/10/20/30 mg/L) แถวละ 5 กระถาง ---------- */
const S = createScene(lab.stage, { cam: [5.2, 5.4, 9.2], target: [0, 0.9, 0], bg: 0x0a1210 });
const M = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: 0.75, metalness: 0.05 }, o));
const bench = new THREE.Mesh(new THREE.BoxGeometry(11, 0.25, 6.4), M(0x5b4636)); bench.position.y = -0.13; S.scene.add(bench);
const legs = [[-5.2, -3], [5.2, -3], [-5.2, 3], [5.2, 3]].map(([x, z]) => { const l = new THREE.Mesh(new THREE.BoxGeometry(0.2, 2, 0.2), M(0x3f3126)); l.position.set(x, -1.2, z); S.scene.add(l); return l; });
const sun = new THREE.DirectionalLight(0xfff3d6, 1.1); sun.position.set(4, 8, 3); S.scene.add(sun);
const rowsG = {}, ZCOL = { 0: 0x94a3b8, 10: 0x7dd3fc, 20: 0x34d399, 30: 0xfbbf24 };
const leafMat = M(0x2f9e44, { roughness: 0.6 }), stemMat = M(0x3a7d2c), rootMat = M(0xd6c7a1, { roughness: 0.9 });
const potMat = M(0x1f2937, { transparent: true, opacity: 0.55, roughness: 0.3 }), soilMat = M(0x3b2a1e);
DOSES.forEach((d, ri) => {
  const g = new THREE.Group(); g.position.z = -2.4 + ri * 1.6; S.scene.add(g);
  const tag = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.35, 0.05), M(ZCOL[d], { emissive: ZCOL[d], emissiveIntensity: 0.25 })); tag.position.set(-4.6, 0.3, 0); g.add(tag);
  const plants = [];
  for (let i = 0; i < NPL; i++) {
    const p = new THREE.Group(); p.position.x = -3.2 + i * 1.6; g.add(p);
    const pot = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.32, 0.7, 24, 1, true), potMat); pot.position.y = 0.35; p.add(pot);
    const soil = new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.4, 0.04, 24), soilMat); soil.position.y = 0.66; p.add(soil);
    const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.045, 1, 8), stemMat); p.add(stem);
    const leaves = []; for (let k = 0; k < 10; k++) { const lf = new THREE.Mesh(new THREE.SphereGeometry(0.14, 10, 6), leafMat); lf.scale.set(1.4, 0.25, 0.7); p.add(lf); leaves.push(lf); }
    const root = new THREE.Mesh(new THREE.ConeGeometry(0.2, 1, 10), rootMat); root.rotation.x = Math.PI; p.add(root);
    plants.push({ p, stem, leaves, root, z: Z[d][i] });
  }
  const glow = new THREE.Mesh(new THREE.BoxGeometry(8.6, 0.03, 1.3), M(ZCOL[d], { emissive: ZCOL[d], emissiveIntensity: 0.6, transparent: true, opacity: 0 })); glow.position.set(0, 0.02, 0); g.add(glow);
  rowsG[d] = { g, plants, glow };
});
const SC = 0.12; // 1 cm ของพืช = 0.12 หน่วยฉาก
function drawPlants() {
  DOSES.forEach(d => {
    const R = rowsG[d]; R.glow.material.opacity = d === st.dose ? 0.35 : 0;
    R.plants.forEach((o, i) => {
      const germ = i < Math.round(GERM[d] / 2) || st.day >= 21; // ระยะต้นกล้าแสดงสัดส่วนการงอก
      const h = germ ? plantH(d, i) : 0, y0 = 0.68;
      o.stem.visible = h > 0.05; o.stem.scale.y = Math.max(0.01, h * SC); o.stem.position.y = y0 + h * SC / 2;
      const nl = Math.min(o.leaves.length, Math.max(0, Math.round((st.day >= HARVEST ? FINAL[d].leaf : (h / FINAL[d].H) * FINAL[d].leaf))));
      o.leaves.forEach((lf, k) => { lf.visible = h > 0.3 && k < nl; const f = (k + 1) / (nl + 1); lf.position.set(Math.cos(k * 2.4) * 0.16, y0 + h * SC * (0.35 + 0.65 * f), Math.sin(k * 2.4) * 0.16); lf.rotation.y = k * 2.4; });
      const rl = st.day >= HARVEST ? FINAL[d].R + FINAL[d].sR * o.z.r : Math.min(1, st.day / HARVEST) * FINAL[d].R * 0.8;
      o.root.visible = h > 0.05; o.root.scale.set(1, Math.max(0.01, rl * SC * 0.55), 1); o.root.position.y = y0 - rl * SC * 0.55 / 2;
    });
  });
}
const inset = document.createElement('div'); inset.className = 'lk-inset';
inset.innerHTML = `<p class="t">${L({ th: 'ความสูงเฉลี่ยตามเวลา (เส้น = ค่าเฉลี่ยจากงานวิจัย, จุด = ต้นในแถวที่เลือก)', en: 'Mean height vs time (lines = paper means, dots = plants in the selected row)' })}</p><canvas id="gr"></canvas>`;
lab.stage.appendChild(inset); const gr = inset.querySelector('#gr');
select(lab.ctrl, { id: 'dose', label: { th: 'ความเข้มข้น ZnO ในน้ำรด', en: 'ZnO in irrigation water' }, value: String(st.dose), options: DOSES.map(d => ({ value: String(d), label: `${d} mg/L${d === 0 ? L({ th: ' (ชุดควบคุม)', en: ' (control)' }) : ''}` })), onChange: v => { st.dose = +v; } });
const dayS = slider(lab.ctrl, { id: 'day', label: { th: 'วันที่หลังเพาะเมล็ด', en: 'Day after sowing' }, min: 0, max: HARVEST, step: 1, value: st.day, unit: L({ th: 'วัน', en: 'd' }), digits: 0, onInput: v => { st.day = v; } });
const bb = document.createElement('div'); bb.className = 'lk-btnrow';
bb.innerHTML = [7, 14, 21, HARVEST].map(d => `<button class="lk-btn alt sm" data-day="${d}">${d === HARVEST ? L({ th: 'เก็บเกี่ยว (วัน 63)', en: 'Harvest (day 63)' }) : L({ th: `วัน ${d}`, en: `Day ${d}` })}</button>`).join('');
lab.ctrl.appendChild(bb);
bb.querySelectorAll('[data-day]').forEach(b => b.onclick = () => { st.day = +b.dataset.day; dayS.value = st.day; dayS.dispatchEvent(new Event('input')); });

let acc = 1;
S.onFrame(dt => {
  acc += dt; if (acc < 0.15) return; acc = 0;
  drawPlants();
  const days = []; for (let t = 0; t <= HARVEST; t += 1) days.push(t);
  const series = DOSES.map(d => ({ x: days, y: days.map(t => heightMean(d, t)), color: '#' + ZCOL[d].toString(16).padStart(6, '0'), width: d === st.dose ? 2.5 : 1, label: `${d} mg/L` }));
  series.push({ type: 'scatter', x: Array(NPL).fill(st.day), y: Z[st.dose].map((z, i) => plantH(st.dose, i)), color: '#ffffff', r: 3 });
  plot(gr, { series, xLabel: L({ th: 'วัน', en: 'day' }), yLabel: 'H (cm)', xRange: [0, HARVEST], yRange: [0, 26] });
  const w = st.day / 7, stage = st.day < 21 ? L({ th: 'ต้นกล้า (ถาดเพาะ)', en: 'seedling tray' }) : st.day < HARVEST ? L({ th: 'หลังย้ายปลูก', en: 'after transplant' }) : L({ th: 'เก็บเกี่ยวได้', en: 'ready to harvest' });
  lab.readout(L({ th: 'สมุดบันทึกเรือนเพาะชำ', en: 'Nursery log' }), {
    'ZnO': `${st.dose} mg/L`, [L({ th: 'วัน/สัปดาห์', en: 'Day/week' })]: `${st.day} / ${w.toFixed(1)}`, [L({ th: 'ระยะ', en: 'Stage' })]: stage,
    [L({ th: 'เมล็ดงอก (สัปดาห์ 3)', en: 'Germinated (wk 3)' })]: `${GERM[st.dose]}/10`,
    [L({ th: 'ต้นถัดไปที่จะวัด', en: 'Next plant' })]: `#${st.next[st.dose] % (st.day < 21 ? Math.round(GERM[st.dose] / 2) : NPL) + 1}`,
    [L({ th: 'ไม้บรรทัด', en: 'Ruler' })]: '±0.05 cm'
  });
});
