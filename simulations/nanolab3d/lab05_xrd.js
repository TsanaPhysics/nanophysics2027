import { LabKit, createScene, slider, select, gauss, fmt, near, plot, toast, THREE } from './labkit.js';

const LAMBDA = 0.154056, K = 0.9, BINST = 0.08;   // Cu Kα1 (nm), ค่าคงที่รูปร่าง, ความกว้างของเครื่องมือ (องศา)
/* โครงสร้างลูกบาศก์ ค่าคงที่แลตทิซ (nm) และความเข้มสัมพัทธ์โดยประมาณจากฐานข้อมูลผงผลึก */
const PH = {
  Au:   { name: 'ทองคำ (Au, fcc)', a: 0.40782, lat: 'fcc', pk: [['111', 100], ['200', 52], ['220', 32], ['311', 36], ['222', 12]] },
  Ag:   { name: 'เงิน (Ag, fcc)', a: 0.40862, lat: 'fcc', pk: [['111', 100], ['200', 40], ['220', 25], ['311', 26], ['222', 8]] },
  Cu:   { name: 'ทองแดง (Cu, fcc)', a: 0.36150, lat: 'fcc', pk: [['111', 100], ['200', 46], ['220', 20], ['311', 17], ['222', 5]] },
  NaCl: { name: 'โซเดียมคลอไรด์ (NaCl, rock salt)', a: 0.56402, lat: 'fcc', pk: [['111', 13], ['200', 100], ['220', 55], ['311', 2], ['222', 15], ['400', 6], ['331', 1], ['420', 11]] },
  Si:   { name: 'ซิลิคอน (Si, diamond)', a: 0.54309, lat: 'dia', pk: [['111', 100], ['220', 55], ['311', 30], ['400', 6], ['331', 11]] }
};
const KEYS = Object.keys(PH);
let unk = { ph: 'Au', D: 20 }, ready = false;   // ค่าจริงประจำตัวมาจากเซิร์ฟเวอร์ (onParams)
const st = { sample: 'Au', D: 25, speed: 6, scan: 20, running: true };
const cur = () => st.sample === 'UNK' ? { ph: PH[unk.ph], D: unk.D, key: unk.ph } : { ph: PH[st.sample], D: st.D, key: st.sample };
const hklSum = s => s.split('').reduce((q, c) => q + (+c) ** 2, 0);
function peaksOf(c) {
  return c.ph.pk.map(([hkl, I]) => {
    const d = c.ph.a / Math.sqrt(hklSum(hkl)), s = LAMBDA / (2 * d); if (s >= 1) return null;
    const th = Math.asin(s), tt = 2 * th * 180 / Math.PI;
    const bs = K * LAMBDA / (c.D * Math.cos(th)) * 180 / Math.PI;           // ความกว้างจากขนาดผลึก (องศา 2θ)
    return { hkl, I, tt, w: Math.hypot(bs, BINST) };
  }).filter(Boolean);
}
const TT = Array.from({ length: 3501 }, (_, i) => 20 + i * 0.02);
let pattern = [], peaks = [];
function simulate() {
  const c = cur(); peaks = peaksOf(c);
  pattern = TT.map(x => {
    let y = 60 + 900 * Math.exp(-(x - 20) / 12) * 0.12;
    peaks.forEach(p => { const g = (x - p.tt) / (p.w / 2); y += 1800 * (p.I / 100) * (0.5 * Math.exp(-0.693 * g * g) + 0.5 / (1 + g * g)); });
    return Math.max(0, y + gauss(Math.sqrt(y)));
  });
}
function pickPeak(x) {
  const i0 = Math.max(0, Math.round((x - 1.6 - 20) / 0.02)), i1 = Math.min(TT.length - 1, Math.round((x + 1.6 - 20) / 0.02));
  const lim = Math.round((st.scan - 20) / 0.02); if (i1 > lim) return null;
  let k = i0; for (let i = i0; i <= i1; i++) if (pattern[i] > pattern[k]) k = i;
  const bg = Math.min(...pattern.slice(i0, i0 + 8)) * 0.5 + Math.min(...pattern.slice(i1 - 8, i1 + 1)) * 0.5;
  const sm = i => (pattern[i - 1] + pattern[i] + pattern[i + 1]) / 3;
  const top = sm(k) - bg, half = bg + top / 2; if (top < 80) return null;
  let a = k; while (a > i0 && sm(a) > half) a--; let b = k; while (b < i1 && sm(b) > half) b++;
  const xa = TT[a] + (half - sm(a)) / (sm(a + 1) - sm(a)) * 0.02, xb = TT[b - 1] + (sm(b - 1) - half) / (sm(b - 1) - sm(b)) * 0.02;
  let s = 0, w = 0; for (let i = a; i <= b; i++) { const q = Math.max(0, pattern[i] - half); s += q * TT[i]; w += q; }
  return { tt: s / w + gauss(0.008), fwhm: Math.abs(xb - xa), I: top };
}

const lab = new LabKit({
  id: 'lab05_xrd', tag: 'LAB 05', week: 9, clo: 'CLO 3', minRows: 5,
  title: 'การวิเคราะห์โครงสร้างผลึกนาโนด้วย XRD: กฎของแบรกก์และสมการเชอร์เรอร์',
  intro: `
    <h4>วัตถุประสงค์</h4>
    <ol><li>บันทึกรูปแบบการเลี้ยวเบนรังสีเอกซ์ด้วยเครื่อง XRD แบบ Bragg–Brentano (θ–2θ)</li>
    <li>คำนวณระยะระหว่างระนาบ กำหนดดัชนีมิลเลอร์ และหาค่าคงที่แลตทิซ</li>
    <li>หาขนาดผลึกนาโนด้วยสมการเชอร์เรอร์และกราฟ Williamson–Hall และระบุชนิดของตัวอย่างไม่ทราบชนิด</li></ol>
    <h4>ทฤษฎีย่อ</h4>
    <div class="lk-eq">กฎของแบรกก์: 2d sinθ = nλ &nbsp; (λ Cu Kα₁ = 0.154056 nm)</div>
    <div class="lk-eq">ลูกบาศก์: d = a / √(h² + k² + l²)</div>
    <div class="lk-eq">เชอร์เรอร์: D = Kλ / (β cosθ), K = 0.9, β [rad] = √(β_obs² − β_inst²), β_inst = 0.08°</div>
    <p>โครงสร้าง fcc ให้พีคเมื่อ h, k, l เป็นคู่ทั้งหมดหรือคี่ทั้งหมด (111, 200, 220, 311, 222 …) โครงสร้างเพชร (Si) ไม่มีพีค 200 ผลึกที่เล็กลงทำให้พีคกว้างขึ้น</p>
    <h4>ขั้นตอน</h4>
    <ol><li>เลือกตัวอย่างที่ทราบชนิด รอให้การสแกน 2θ = 20°–90° เสร็จ</li>
    <li><b>คลิกบนกราฟใกล้ยอดพีค</b> ระบบจะหาตำแหน่ง 2θ และ FWHM แล้วกด “บันทึกค่าการวัด”</li>
    <li>พิมพ์ดัชนีมิลเลอร์ (เช่น 111) ในคอลัมน์ hkl ของแต่ละแถว แล้วดูกราฟ d กับ 1/√(h²+k²+l²)</li>
    <li>ทำซ้ำกับ “ตัวอย่างไม่ทราบชนิด” เพื่อระบุสารและขนาดผลึก</li></ol>`,
  localParams: rnd => ({ unk: { ph: KEYS[Math.floor(rnd() * KEYS.length)], D: Math.round(8 + 30 * rnd()) } }),
  onParams: p => { unk = p.unk; if (ready && st.sample === 'UNK') restart(); },
  refs: [
    { text: 'Patterson, A. L. (1939). The Scherrer formula for X-ray particle size determination. Phys. Rev. 56, 978–982.', doi: '10.1103/PhysRev.56.978' },
    { text: 'Williamson, G. K., Hall, W. H. (1953). X-ray line broadening from filed aluminium and wolfram. Acta Metall. 1, 22–31.', doi: '10.1016/0001-6160(53)90006-6' },
    { text: 'Holder, C. F., Schaak, R. E. (2019). Tutorial on powder X-ray diffraction for characterizing nanoscale materials. ACS Nano 13, 7359–7365.', doi: '10.1021/acsnano.9b05157' }
  ],
  modelNote: { th: 'ความเข้มสัมพัทธ์ประมาณจากฐานข้อมูลผงผลึก ไม่รวมพีค Kα₂ ความเครียดในผลึก และการจัดเรียงตัวแบบมีทิศทาง (preferred orientation) ความกว้างของเครื่องมือ 0.08° คงที่ทุกมุม', en: 'Relative intensities approximate powder-database values; Kα₂, strain and preferred orientation are not modelled; instrumental width fixed at 0.08°.' },
  predict: { text: { th: 'ถ้าขนาดผลึกของตัวอย่างลดลงจาก 80 nm เป็น 8 nm พีค XRD จะเปลี่ยนอย่างไร', en: 'If crystallite size falls from 80 nm to 8 nm, how will the XRD peaks change?' },
    options: [{ th: 'ตำแหน่งเดิม แต่กว้างขึ้นและเตี้ยลง', en: 'Same position, broader and lower' }, { th: 'เลื่อนไปมุมสูงขึ้น', en: 'Shift to higher angle' }, { th: 'แคบลงและสูงขึ้น', en: 'Narrower and taller' }, { th: 'มีพีคใหม่เกิดขึ้น', en: 'New peaks appear' }] },
  en: {
    title: 'Nanocrystal structure by XRD: Bragg’s law and the Scherrer equation',
    intro: `<h4>Objectives</h4><ol><li>Record a Bragg–Brentano θ–2θ diffraction pattern.</li><li>Compute d-spacings, index peaks and find the lattice constant.</li><li>Find crystallite size (Scherrer, Williamson–Hall) and identify an unknown.</li></ol>
      <h4>Theory</h4><div class="lk-eq">2d sinθ = nλ (Cu Kα₁ = 0.154056 nm)</div><div class="lk-eq">Cubic: d = a/√(h²+k²+l²)</div><div class="lk-eq">D = Kλ/(β cosθ), K = 0.9, β² = β_obs² − β_inst²</div>
      <h4>Procedure</h4><ol><li>Choose a known sample; wait for the 20°–90° scan.</li><li>Click a peak on the graph, then “Record”.</li><li>Type hkl for each row.</li><li>Repeat with the unknown.</li></ol>`,
    columns: { sample: 'Sample', I: 'Intensity' },
    plots: { lat: 'd vs 1/√(h²+k²+l²) → lattice constant a', wh: 'Williamson–Hall: β cosθ vs 4 sinθ' },
    questions: { q1: 'Lattice constant a of your known sample (slope)', q2: 'Which substance is the unknown?', q3: 'Lattice constant of the unknown', q4: 'Mean crystallite size of the unknown (Scherrer or W–H)', q5: 'Why are nanocrystal peaks broader, and why does fcc lack (100) and (110)?', q6: 'Limitations of the Scherrer equation and complementary techniques (TEM, SEM)' }
  },
  columns: [
    { key: 'sample', label: 'ตัวอย่าง' }, { key: 'tt', label: '2θ', unit: '°', digits: 3 }, { key: 'fwhm', label: 'FWHM', unit: '°', digits: 3 },
    { key: 'I', label: 'ความเข้ม', unit: 'counts', digits: 0 }, { key: 'd', label: 'd', unit: 'nm', digits: 5 },
    { key: 'hkl', label: 'hkl', input: true, placeholder: 'เช่น 111' }
  ],
  plots: [
    { id: 'lat', label: 'd กับ 1/√(h²+k²+l²) → ค่าคงที่แลตทิซ a', x: r => { const s = hklSum(String(r.hkl || '').replace(/\D/g, '')); return s ? 1 / Math.sqrt(s) : NaN; }, y: r => r.d, xLabel: '1/√(h²+k²+l²)', yLabel: 'd (nm)', fitText: f => `a ≈ ${fmt(f.slope, 5)} nm`, hint: rows => rows.some(r => !String(r.hkl || '').trim()) ? { th: 'ยังมีแถวที่ไม่ได้กรอก hkl จุดเหล่านั้นไม่ถูกนำมาคำนวณ', en: 'Some rows have no hkl; they are excluded' } : null, note: 'ใช้แถวของตัวอย่างเดียวกัน และกรอก hkl ให้ครบก่อนอ่านค่า' },
    { id: 'wh', label: 'Williamson–Hall: β·cosθ กับ 4·sinθ', x: r => 4 * Math.sin(r.tt / 2 * Math.PI / 180), y: r => Math.sqrt(Math.max(0, r.fwhm ** 2 - BINST ** 2)) * Math.PI / 180 * Math.cos(r.tt / 2 * Math.PI / 180), xLabel: '4 sinθ', yLabel: 'β cosθ (rad)', fitText: f => `D = Kλ/จุดตัดแกน ≈ ${fmt(K * LAMBDA / f.intercept, 1)} nm • ความเครียด ε ≈ ${fmt(f.slope, 4)}` }
  ],
  questions: [
    { id: 'q1', text: 'ค่าคงที่แลตทิซ a ของตัวอย่างที่ทราบชนิดที่ท่านเลือกวิเคราะห์ (จากความชันของกราฟ)', unit: 'nm', check: (v, c) => { const r = c.rows.find(x => x.sample !== 'Unknown'); return r ? near(v, PH[r.key].a, 0.01) : 0; } },
    { id: 'q2', type: 'choice', text: 'ตัวอย่างไม่ทราบชนิดคือสารใด', options: KEYS.map(k => PH[k].name), correct: () => KEYS.indexOf(unk.ph) },
    { id: 'q3', text: 'ค่าคงที่แลตทิซของตัวอย่างไม่ทราบชนิด', unit: 'nm', check: v => near(v, PH[unk.ph].a, 0.012) },
    { id: 'q4', text: 'ขนาดผลึกเฉลี่ยของตัวอย่างไม่ทราบชนิด (เชอร์เรอร์หรือ Williamson–Hall)', unit: 'nm', check: v => near(v, unk.D, 0.15) },
    { id: 'q5', type: 'text', text: 'อธิบายว่าเหตุใดพีค XRD ของผลึกนาโนจึงกว้างกว่าผลึกขนาดใหญ่ และเหตุใดโครงสร้าง fcc จึงไม่มีพีค (100) และ (110)', keywords: ['แบรกก์', 'ระนาบ', 'แทรกสอด', 'ขนาดผลึก', 'แฟกเตอร์โครงสร้าง', 'หักล้าง'] },
    { id: 'q6', type: 'text', text: 'ข้อจำกัดของสมการเชอร์เรอร์คืออะไร และควรใช้ร่วมกับเทคนิคใด (เช่น TEM, SEM) เพื่อยืนยันขนาดอนุภาค', keywords: ['ความเครียด', 'TEM', 'เครื่องมือ', 'ผลึก', 'อนุภาค', 'K'] }
  ],
  getParams: () => ({ sample: st.sample, D: st.sample === 'UNK' ? 'hidden' : st.D }),
  canRecord: () => { if (!sel) { toast('คลิกบนกราฟที่ยอดพีคก่อน'); return false; } return true; },
  measure: () => {
    const c = cur(), th = sel.tt / 2 * Math.PI / 180;
    const r = { sample: st.sample === 'UNK' ? 'Unknown' : c.key, key: st.sample === 'UNK' ? '' : c.key, tt: +sel.tt.toFixed(3), fwhm: +sel.fwhm.toFixed(3), I: Math.round(sel.I), d: +(LAMBDA / (2 * Math.sin(th))).toFixed(5), hkl: '' };
    sel = null; return r;
  }
});

/* ---------- ฉาก 3 มิติ: โกนิโอมิเตอร์ ---------- */
const S = createScene(lab.stage, { cam: [0.5, 3.4, 9.5], target: [0, 1.2, 0], bg: 0x0a0d16 });
const M = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, metalness: 0.5, roughness: 0.4 }, o));
const floor = new THREE.Mesh(new THREE.PlaneGeometry(20, 12), M(0x141821, { metalness: 0 })); floor.rotation.x = -Math.PI / 2; floor.position.y = -1.2; S.scene.add(floor);
const cab = new THREE.Mesh(new THREE.BoxGeometry(9, 0.4, 3.5), M(0xe2e8f0)); cab.position.y = -1; S.scene.add(cab);
const ring = new THREE.Mesh(new THREE.TorusGeometry(3.2, 0.08, 12, 96), M(0x94a3b8)); ring.position.set(0, 1.2, -0.6); S.scene.add(ring);
for (let a = 0; a <= 180; a += 10) { const t = new THREE.Mesh(new THREE.BoxGeometry(0.02, 0.18, 0.02), M(0xcbd5e1)); const r = a * Math.PI / 180; t.position.set(3.05 * Math.cos(r), 1.2 + 3.05 * Math.sin(r), -0.6); t.rotation.z = r - Math.PI / 2; S.scene.add(t); }
const stage = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.6, 0.6, 32), M(0x64748b)); stage.position.set(0, 0.85, 0); S.scene.add(stage);
const sample = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 0.06, 40), M(0xf5c542, { roughness: 0.9, metalness: 0.2 })); sample.position.set(0, 1.18, 0); S.scene.add(sample);
const mkArm = (col, len) => { const g = new THREE.Group(); const arm = new THREE.Mesh(new THREE.BoxGeometry(len, 0.18, 0.4), M(0x475569)); arm.position.x = len / 2; g.add(arm); const head = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.7, 0.7), M(col)); head.position.x = len; g.add(head); g.position.set(0, 1.2, 0); S.scene.add(g); return g; };
const tube = mkArm(0x1e40af, 3.4), det = mkArm(0x065f46, 3.4);
const beamMat = new THREE.MeshBasicMaterial({ color: 0x7dd3fc, transparent: true, opacity: 0.55, depthWrite: false, blending: THREE.AdditiveBlending });
const beamIn = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 1, 8), beamMat), beamOut = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.06, 1, 8), beamMat.clone());
S.scene.add(beamIn, beamOut);
function setBeam(m, a, b) { const d = new THREE.Vector3().subVectors(b, a); m.position.copy(a).addScaledVector(d, 0.5); m.scale.set(1, d.length(), 1); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); }
// เซลล์หน่วยและระนาบแบรกก์
const cell = new THREE.Group(); cell.position.set(3.6, 4.0, -1.6); cell.scale.setScalar(1.1); S.scene.add(cell);
cell.add(new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(1, 1, 1)), new THREE.LineBasicMaterial({ color: 0x94a3b8 })));
const atomG = new THREE.SphereGeometry(0.09, 16, 12); const atomM = M(0xf5c542, { metalness: 0.8, roughness: 0.25 });
const fccPts = []; for (const x of [0, 1]) for (const y of [0, 1]) for (const z of [0, 1]) fccPts.push([x, y, z]);
[[.5, .5, 0], [.5, .5, 1], [.5, 0, .5], [.5, 1, .5], [0, .5, .5], [1, .5, .5]].forEach(p => fccPts.push(p));
const atomMeshes = fccPts.map(p => { const m = new THREE.Mesh(atomG, atomM); m.position.set(p[0] - .5, p[1] - .5, p[2] - .5); cell.add(m); return m; });
const planeMesh = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial({ color: 0x22d3ee, transparent: true, opacity: 0.45, side: THREE.DoubleSide, depthWrite: false })); cell.add(planeMesh);
const cellLbl = document.createElement('canvas'); cellLbl.width = 256; cellLbl.height = 64; const cellTex = new THREE.CanvasTexture(cellLbl);
const cellSp = new THREE.Sprite(new THREE.SpriteMaterial({ map: cellTex, transparent: true })); cellSp.scale.set(1.6, 0.4, 1); cellSp.position.set(0, -0.95, 0); cell.add(cellSp);
let shownPlane = '';
function showPlane(hkl) {
  if (hkl === shownPlane) return; shownPlane = hkl;
  const g = cellLbl.getContext('2d'); g.clearRect(0, 0, 256, 64); g.fillStyle = '#67e8f9'; g.font = 'bold 30px JetBrains Mono, monospace'; g.textAlign = 'center'; g.fillText(hkl ? `ระนาบ (${hkl})` : 'เซลล์หน่วย', 128, 42); cellTex.needsUpdate = true;
  if (!hkl) { planeMesh.visible = false; return; }
  const [h, k, l] = hkl.split('').map(Number), n = Math.max(h, k, l) === 2 && h % 2 === 0 && k % 2 === 0 && l % 2 === 0 ? 2 : 1;
  const H = h / n, Kk = k / n, L = l / n, ptsP = [];
  const E = [[[0, 0, 0], [1, 0, 0]], [[0, 1, 0], [1, 1, 0]], [[0, 0, 1], [1, 0, 1]], [[0, 1, 1], [1, 1, 1]], [[0, 0, 0], [0, 1, 0]], [[1, 0, 0], [1, 1, 0]], [[0, 0, 1], [0, 1, 1]], [[1, 0, 1], [1, 1, 1]], [[0, 0, 0], [0, 0, 1]], [[1, 0, 0], [1, 0, 1]], [[0, 1, 0], [0, 1, 1]], [[1, 1, 0], [1, 1, 1]]];
  const f = p => H * p[0] + Kk * p[1] + L * p[2] - 1;
  E.forEach(([a, b]) => { const fa = f(a), fb = f(b); if (fa === 0) ptsP.push(a); else if (fa * fb < 0) { const t = fa / (fa - fb); ptsP.push(a.map((v, i) => v + t * (b[i] - v))); } });
  const uniq = []; ptsP.forEach(p => { if (!uniq.some(q => Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]) < 1e-6)) uniq.push(p); });
  if (uniq.length < 3) { planeMesh.visible = false; return; }
  const c = uniq.reduce((s, p) => s.map((v, i) => v + p[i] / uniq.length), [0, 0, 0]);
  const nrm = new THREE.Vector3(H, Kk, L).normalize(), u = new THREE.Vector3(...uniq[0].map((v, i) => v - c[i])).normalize(), w = new THREE.Vector3().crossVectors(nrm, u);
  uniq.sort((p, q) => { const a = new THREE.Vector3(...p.map((v, i) => v - c[i])), b = new THREE.Vector3(...q.map((v, i) => v - c[i])); return Math.atan2(a.dot(w), a.dot(u)) - Math.atan2(b.dot(w), b.dot(u)); });
  const verts = []; for (let i = 1; i < uniq.length - 1; i++) [uniq[0], uniq[i], uniq[i + 1]].forEach(p => verts.push(p[0] - .5, p[1] - .5, p[2] - .5));
  planeMesh.geometry.dispose(); planeMesh.geometry = new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(verts, 3)); planeMesh.visible = true;
}

/* ---------- แผงควบคุมและกราฟ ---------- */
const inset = document.createElement('div'); inset.className = 'lk-inset';
inset.innerHTML = '<p class="t">รูปแบบการเลี้ยวเบน (คลิกที่ยอดพีคเพื่อวัด 2θ และ FWHM)</p><canvas id="xrdCv" style="cursor:crosshair"></canvas>';
lab.stage.appendChild(inset); const cv = inset.querySelector('#xrdCv');
let sel = null, zoom = null;
cv.addEventListener('click', e => {
  const m = cv._map; if (!m) return; const r = cv.getBoundingClientRect(); const x = m.invX(e.clientX - r.left);
  const p = pickPeak(x); if (!p) { toast('ไม่พบพีคที่ชัดเจนบริเวณนี้ (หรือยังสแกนไม่ถึง)'); return; }
  sel = p; zoom = p.tt; toast(`พีคที่ 2θ = ${p.tt.toFixed(3)}° • FWHM = ${p.fwhm.toFixed(3)}° — กด “บันทึกค่าการวัด”`, 3500);
});
cv.addEventListener('dblclick', () => { zoom = null; });
const sampleSel = select(lab.ctrl, { id: 'smp', label: 'ตัวอย่างผง', value: st.sample, options: KEYS.map(k => ({ value: k, label: PH[k].name })).concat([{ value: 'UNK', label: 'ตัวอย่างไม่ทราบชนิด (Unknown)' }]), onChange: v => { st.sample = v; restart(); } });
const Ds = slider(lab.ctrl, { id: 'D', label: 'ขนาดผลึกของตัวอย่างที่สังเคราะห์', min: 5, max: 100, step: 1, value: st.D, unit: 'nm', digits: 0, onInput: v => { st.D = v; if (st.sample !== 'UNK') { simulate(); } } });
slider(lab.ctrl, { id: 'spd', label: 'ความเร็วสแกน', min: 1, max: 20, step: 1, value: st.speed, unit: '°/s', digits: 0, onInput: v => st.speed = v });
const b = document.createElement('div'); b.className = 'lk-btnrow'; b.innerHTML = '<button class="lk-btn alt" id="rs">สแกนใหม่</button><button class="lk-btn alt" id="uz">ดูทั้งช่วง</button>';
lab.ctrl.appendChild(b); b.querySelector('#rs').onclick = restart; b.querySelector('#uz').onclick = () => zoom = null;
const note = document.createElement('p'); note.className = 'lk-note'; note.textContent = 'หลอดรังสีเอกซ์ Cu 40 kV 30 mA • ตัวอย่างไม่ทราบชนิดมีขนาดผลึกที่ไม่เปิดเผย'; lab.ctrl.appendChild(note);
function restart() { st.scan = 20; simulate(); sel = null; zoom = null; Ds.el.disabled = st.sample === 'UNK'; }
restart(); ready = true;

let acc = 0;
S.onFrame((dt, t) => {
  if (st.scan < 90) st.scan = Math.min(90, st.scan + st.speed * dt);
  const th = st.scan / 2 * Math.PI / 180;
  tube.rotation.z = Math.PI - th; det.rotation.z = th;
  const src = new THREE.Vector3(-3.4 * Math.cos(th), 1.2 + 3.4 * Math.sin(th), 0), dst = new THREE.Vector3(3.4 * Math.cos(th), 1.2 + 3.4 * Math.sin(th), 0), o = new THREE.Vector3(0, 1.2, 0);
  setBeam(beamIn, src, o); setBeam(beamOut, o, dst);
  const idx = Math.min(TT.length - 1, Math.round((st.scan - 20) / 0.02)); const cnt = pattern[idx];
  beamOut.material.opacity = Math.min(0.9, 0.05 + cnt / 1500);
  const near1 = peaks.find(p => Math.abs(p.tt - st.scan) < Math.max(0.6, p.w));
  showPlane(near1 ? near1.hkl : '');
  sample.material.color.set(cur().key === 'NaCl' ? 0xf1f5f9 : cur().key === 'Si' ? 0x6b7280 : cur().key === 'Cu' ? 0xd9824a : cur().key === 'Ag' ? 0xd7dde8 : 0xf5c542);
  cell.rotation.y += dt * 0.25; atomMeshes.forEach(m => m.material.color.copy(sample.material.color));
  acc += dt; if (acc < 0.15) return; acc = 0;
  const lim = Math.round((st.scan - 20) / 0.02) + 1;
  const xr = zoom ? [zoom - 2.5, zoom + 2.5] : [20, 90];
  const i0 = Math.max(0, Math.round((xr[0] - 20) / 0.02)), i1 = Math.min(lim, Math.round((xr[1] - 20) / 0.02));
  const xs = TT.slice(i0, i1), ys = pattern.slice(i0, i1);
  plot(cv, { series: [{ x: xs.length ? xs : [20], y: ys.length ? ys : [0], color: '#22d3ee', width: 1.2 }], xRange: xr, yRange: [0, Math.max(...(zoom ? ys : pattern)) * 1.1 || 100], xLabel: '2θ (องศา)', yLabel: 'counts', vlines: sel ? [{ x: sel.tt, label: `${sel.tt.toFixed(2)}°` }] : [] });
  lab.readout('XRD Bragg–Brentano θ–2θ', { 'ตัวอย่าง': st.sample === 'UNK' ? 'ไม่ทราบชนิด' : cur().key, 'ตำแหน่งตัวตรวจวัด 2θ': `${st.scan.toFixed(2)}°`, 'อัตรานับ': `${Math.round(cnt)} cps`, 'สถานะ': st.scan >= 90 ? 'สแกนเสร็จ' : 'กำลังสแกน', 'พีคที่เลือก': sel ? `${sel.tt.toFixed(3)}° (FWHM ${sel.fwhm.toFixed(3)}°)` : '—' });
});
