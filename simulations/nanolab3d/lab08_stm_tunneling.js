import { LabKit, createScene, slider, select, gauss, fmt, near, plot, toast, L, THREE } from './labkit.js';

/* κ = √(2mφ)/ħ = 5.1231·√φ[eV] nm⁻¹ • I = C·V·exp(−2κd) • C ปรับให้ I(0.5 nm, 0.1 V, φ = 4.6 eV) ≈ 1 nA */
const K0 = 5.1231, C = 5.93e5, FLOOR = 0.002, SAT = 100;      // nA/V, ระดับสัญญาณรบกวนพื้น 2 pA, พรีแอมป์อิ่มตัว 100 nA
const SMP = {
  HOPG: { name: { th: 'แกรไฟต์ไพโรไลติก (HOPG)', en: 'Graphite (HOPG)' }, phi: 4.6, col: 0x4b5563, hex: true },
  Au: { name: { th: 'ทองคำ Au(111)', en: 'Gold Au(111)' }, phi: 5.1, col: 0xf5c542, hex: true },
  Cu: { name: { th: 'ทองแดง Cu(111)', en: 'Copper Cu(111)' }, phi: 4.65, col: 0xd9824a, hex: true },
  X: { name: { th: 'ตัวอย่างไม่ทราบชนิด X', en: 'Unknown sample X' }, phi: 4.2, col: 0x8b9bb4, hex: true }
};
const st = { smp: 'HOPG', d: 0.60, V: 0.10, scan: false };
const phi = () => SMP[st.smp].phi;
const current = (d = st.d, V = st.V, p = phi()) => C * V * Math.exp(-2 * K0 * Math.sqrt(p) * d);
function readI() { const I = current(); return Math.min(SAT, Math.max(0, I * (1 + gauss(0.03)) + gauss(FLOOR))); }

const lab = new LabKit({
  id: 'lab08_stm_tunneling', tag: 'LAB 08', week: 2, clo: 'CLO 2', minRows: 8,
  title: 'ปรากฏการณ์อุโมงค์ควอนตัม: กระแสอุโมงค์ใน STM และฟังก์ชันงานของพื้นผิว',
  intro: `
    <h4>วัตถุประสงค์</h4>
    <ol><li>วัดกระแสอุโมงค์ระหว่างปลายหัววัดกับพื้นผิวเมื่อเปลี่ยนระยะห่างและแรงดันไบแอส</li>
    <li>ใช้กราฟ ln I กับระยะห่าง d หาค่าคงที่การสลายตัว κ และความสูงกำแพงศักย์ (ฟังก์ชันงานประสิทธิผล) φ</li>
    <li>อธิบายว่าเหตุใดความไวแบบเอกซ์โพเนนเชียลทำให้ STM เห็นอะตอมแต่ละตัวได้</li></ol>
    <h4>ทฤษฎีย่อ</h4>
    <div class="lk-eq">I ∝ V · exp(−2κd), κ = √(2mφ)/ħ = 5.123·√φ[eV] nm⁻¹</div>
    <div class="lk-eq">ln I = ln(CV) − 2κ·d ⇒ φ = (−ความชัน / (2 × 5.123))² eV</div>
    <p>อิเล็กตรอนมีพลังงานน้อยกว่ากำแพงศักย์ของช่องว่างสุญญากาศ ตามกลศาสตร์คลาสสิกจะผ่านไม่ได้ แต่ฟังก์ชันคลื่นสลายตัวแบบเอกซ์โพเนนเชียลในกำแพงจึงมีความน่าจะเป็นที่จะทะลุผ่าน</p>
    <h4>ขั้นตอน</h4>
    <ol><li>เลือก HOPG ตั้งไบแอส 0.10 V ปรับระยะ d จาก 0.35 ถึง 0.95 nm อย่างน้อย 8 ค่า บันทึกทุกค่า</li>
    <li>ระวังค่าที่ต่ำกว่าระดับสัญญาณรบกวน (~2 pA) หรือสูงกว่าพรีแอมป์อิ่มตัว (100 nA)</li>
    <li>ทำซ้ำกับตัวอย่างไม่ทราบชนิด X</li>
    <li>(เสริม) ที่ d คงที่ เปลี่ยนไบแอส ดูความสัมพันธ์ I กับ V</li></ol>`,
  localParams: rnd => ({ phiX: +(3.6 + 2.0 * rnd()).toFixed(2) }),
  onParams: p => { SMP.X.phi = p.phiX; },
  refs: [
    { text: 'Binnig, G., Rohrer, H., Gerber, Ch., Weibel, E. (1982). Tunneling through a controllable vacuum gap. Appl. Phys. Lett. 40, 178–180.', doi: '10.1063/1.92999' },
    { text: 'Binnig, G., Rohrer, H., Gerber, Ch., Weibel, E. (1982). Surface studies by scanning tunneling microscopy. Phys. Rev. Lett. 49, 57–61.', doi: '10.1103/PhysRevLett.49.57' }
  ],
  modelNote: { th: 'ใช้แบบจำลองกำแพงศักย์สี่เหลี่ยมมิติเดียวที่ไบแอสต่ำ ค่าความสูงกำแพงที่วัดใน STM จริงมักต่ำกว่าฟังก์ชันงานในตำรา เพราะผลของแรงภาพ (image potential) และรูปร่างปลายหัววัด', en: 'One-dimensional rectangular barrier at low bias. Apparent barrier heights in real STM are often below textbook work functions (image potential, tip shape).' },
  predict: { text: { th: 'ถ้าขยับปลายหัววัดให้ห่างจากผิวเพิ่มขึ้นเพียง 0.1 nm (ประมาณครึ่งหนึ่งของขนาดอะตอม) กระแสอุโมงค์จะเปลี่ยนอย่างไร', en: 'If the tip retracts by only 0.1 nm (about half an atom), how will the tunnelling current change?' },
    options: [{ th: 'ลดลงเล็กน้อย (~10%)', en: 'Drop slightly (~10%)' }, { th: 'ลดลงครึ่งหนึ่ง', en: 'Halve' }, { th: 'ลดลงประมาณ 10 เท่า', en: 'Drop about tenfold' }, { th: 'ไม่เปลี่ยน', en: 'No change' }] },
  columns: [
    { key: 'smp', label: 'ตัวอย่าง' }, { key: 'V', label: 'ไบแอส V', unit: 'V', digits: 3 },
    { key: 'd', label: 'ระยะห่าง d', unit: 'nm', digits: 3 }, { key: 'I', label: 'กระแส I', unit: 'nA', digits: 4 }
  ],
  plots: [
    { id: 'lnI', label: { th: 'ln I กับ d → κ และ φ', en: 'ln I vs d → κ and φ' }, x: r => r.d, y: r => (r.I > 0.005 && r.I < SAT * 0.99 ? Math.log(r.I) : NaN), xLabel: 'd (nm)', yLabel: 'ln(I / nA)',
      fitText: f => `κ = −ความชัน/2 ≈ ${fmt(-f.slope / 2, 3)} nm⁻¹ • φ ≈ ${fmt((f.slope / (2 * K0)) ** 2, 3)} eV`,
      hint: rows => new Set(rows.map(r => r.smp)).size > 1 ? { th: 'ตารางมีหลายตัวอย่างปนกัน ความชันจะผิด ให้ดาวน์โหลด CSV แยกวิเคราะห์ หรือใช้กราฟกำหนดเองทีละชุด', en: 'Several samples are mixed; analyse them separately' } : (rows.some(r => r.I <= 0.005) ? { th: 'บางจุดต่ำกว่าระดับสัญญาณรบกวน (~2 pA) ระบบตัดออกจากกราฟ', en: 'Points below the ~2 pA noise floor are excluded' } : null),
      note: { th: 'ตัดจุดที่กระแสต่ำกว่า 5 pA หรือพรีแอมป์อิ่มตัวออกอัตโนมัติ', en: 'Points below 5 pA or saturated are excluded automatically' } },
    { id: 'IV', label: { th: 'I กับ V (ที่ d คงที่)', en: 'I vs V (fixed d)' }, x: r => r.V, y: r => r.I, xLabel: 'V (V)', yLabel: 'I (nA)' }
  ],
  questions: [
    { id: 'q1', text: 'ความสูงกำแพงศักย์ (ฟังก์ชันงานประสิทธิผล) φ ของตัวอย่างที่ทราบชนิดที่ท่านวัด', unit: 'eV', check: (v, c) => { const r = c.rows.find(x => x.key && x.key !== 'X'); return r ? near(v, SMP[r.key].phi, 0.08) : 0; } },
    { id: 'q2', text: 'φ ของตัวอย่างไม่ทราบชนิด X', unit: 'eV', check: () => 0 },
    { id: 'q3', text: 'สำหรับ HOPG กระแสเปลี่ยนไปกี่เท่าเมื่อระยะห่างเปลี่ยน 0.1 nm', unit: 'เท่า', check: v => near(v, Math.exp(2 * K0 * Math.sqrt(4.6) * 0.1), 0.08) },
    { id: 'q4', type: 'choice', text: 'เหตุใด STM จึงแยกอะตอมแต่ละตัวในแนวราบได้ แม้ปลายหัววัดจะมีขนาดใหญ่กว่าอะตอม', options: ['เพราะใช้แสงความยาวคลื่นสั้นมาก', 'เพราะหัววัดสั่นด้วยความถี่สูง', 'เพราะกระแสขึ้นกับระยะแบบเอกซ์โพเนนเชียล กระแสเกือบทั้งหมดผ่านอะตอมที่ปลายสุดเพียงตัวเดียว', 'เพราะใช้อิเล็กตรอนพลังงานสูงหลายพันอิเล็กตรอนโวลต์'], correct: 2 },
    { id: 'q5', type: 'text', text: 'เปรียบเทียบการเคลื่อนที่ของอนุภาคผ่านกำแพงศักย์ตามกลศาสตร์คลาสสิกกับกลศาสตร์ควอนตัม โดยอ้างอิงผลการวัด', keywords: ['อุโมงค์', 'ฟังก์ชันคลื่น', 'พลังงานศักย์', 'คลาสสิก', 'ความน่าจะเป็น', 'เอกซ์โพเนนเชียล'] },
    { id: 'q6', type: 'text', text: 'ยกตัวอย่างอุปกรณ์หรือเทคโนโลยีที่อาศัยปรากฏการณ์อุโมงค์ควอนตัม (เช่น หน่วยความจำแฟลช STM) และข้อจำกัดของ STM ต่อตัวอย่างทางการเกษตร/ชีวภาพ', keywords: ['STM', 'อะตอม', 'สุญญากาศ', 'นำไฟฟ้า', 'อุปกรณ์', 'แฟลช'] }
  ],
  en: {
    title: 'Quantum tunnelling: STM tunnelling current and surface work function',
    intro: `<h4>Objectives</h4><ol><li>Measure tunnelling current versus gap and bias.</li><li>Use ln I vs d to obtain the decay constant κ and barrier height φ.</li><li>Explain why exponential sensitivity gives atomic resolution.</li></ol>
      <h4>Theory</h4><div class="lk-eq">I ∝ V·exp(−2κd), κ = 5.123·√φ[eV] nm⁻¹</div><div class="lk-eq">φ = (−slope/(2 × 5.123))² eV</div>
      <h4>Procedure</h4><ol><li>HOPG, 0.10 V; vary d from 0.35 to 0.95 nm (≥ 8 values).</li><li>Avoid the ~2 pA noise floor and 100 nA saturation.</li><li>Repeat with unknown X.</li><li>(Optional) I vs V at fixed d.</li></ol>`,
    columns: { smp: 'Sample', V: 'Bias V', d: 'Gap d', I: 'Current I' },
    questions: { q1: 'Barrier height φ of your known sample', q2: 'φ of unknown sample X', q3: 'Factor by which the HOPG current changes for a 0.1 nm gap change', q4: 'Why can STM resolve single atoms although the tip is larger than an atom?', q5: 'Contrast classical and quantum motion through a barrier using your data', q6: 'A device based on tunnelling and STM limitations for agricultural/biological samples' },
    options: { q4: ['It uses very short-wavelength light', 'The tip vibrates at high frequency', 'Current depends exponentially on distance, so almost all flows through the single apex atom', 'It uses keV electrons'] }
  },
  getParams: () => ({ smp: st.smp, V: st.V }),
  measure: () => ({ smp: L(SMP[st.smp].name), key: st.smp, V: st.V, d: +(st.d + gauss(0.002)).toFixed(4), I: +readI().toFixed(5) })
});
lab.cfg.questions.find(q => q.id === 'q2').check = v => near(v, SMP.X.phi, 0.08);

/* ---------- ฉาก 3 มิติ: หัว STM บนพื้นผิวผลึก ---------- */
const S = createScene(lab.stage, { cam: [3.2, 2.6, 4.2], target: [0, 0.6, 0], bg: 0x070a12 });
const M = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, metalness: 0.6, roughness: 0.35 }, o));
const atomG = new THREE.SphereGeometry(0.16, 20, 14);
const NA = 18 * 18; const atoms = new THREE.InstancedMesh(atomG, M(0x4b5563), NA); S.scene.add(atoms);
function layoutAtoms() {
  const m = new THREE.Matrix4(), a = 0.32; let k = 0;
  for (let i = 0; i < 18; i++) for (let j = 0; j < 18; j++) { m.makeTranslation((i - 9) * a + (j % 2) * a / 2, 0, (j - 9) * a * 0.866); atoms.setMatrixAt(k++, m); }
  atoms.instanceMatrix.needsUpdate = true; atoms.material.color.set(SMP[st.smp].col);
}
layoutAtoms();
const base = new THREE.Mesh(new THREE.CylinderGeometry(3.4, 3.6, 0.3, 64), M(0x1f2937, { metalness: 0.3 })); base.position.y = -0.32; S.scene.add(base);
const tipG = new THREE.Group(); S.scene.add(tipG);
const piezo = new THREE.Mesh(new THREE.CylinderGeometry(0.35, 0.35, 2.2, 32), M(0xe5e7eb, { metalness: 0.2, roughness: 0.6 })); piezo.position.y = 2.6; tipG.add(piezo);
const wire = new THREE.Mesh(new THREE.ConeGeometry(0.12, 1.4, 24), M(0xd1d5db, { metalness: 0.95, roughness: 0.15 })); wire.rotation.x = Math.PI; wire.position.y = 0.85; tipG.add(wire);
const apex = new THREE.Mesh(new THREE.SphereGeometry(0.16, 20, 14), M(0xf1f5f9, { metalness: 0.9 })); apex.position.y = 0.16; tipG.add(apex);
// เมฆอิเล็กตรอนที่ทะลุช่องว่าง (ความสว่างตามกระแส)
const flowMat = new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.5, depthWrite: false, blending: THREE.AdditiveBlending });
const flow = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.12, 1, 16, 1, true), flowMat); S.scene.add(flow);
const ePts = new Float32Array(60 * 3); const eGeo = new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(ePts, 3));
const electrons = new THREE.Points(eGeo, new THREE.PointsMaterial({ color: 0x7dd3fc, size: 0.05 })); S.scene.add(electrons);
const ePh = Array.from({ length: 60 }, () => Math.random());
// ฟังก์ชันคลื่นในกำแพงศักย์ (กราฟเล็ก)
const inset = document.createElement('div'); inset.className = 'lk-inset';
inset.innerHTML = `<p class="t">${L({ th: 'ฟังก์ชันคลื่นอิเล็กตรอนข้ามช่องว่างสุญญากาศ |ψ|² และกระแสบนออสซิลโลสโคป', en: 'Electron |ψ|² across the vacuum gap and current trace' })}</p><canvas id="wv"></canvas>`;
lab.stage.appendChild(inset); const wv = inset.querySelector('#wv');
const SCALE = 2.2;            // หน่วยฉากต่อ nm ของช่องว่าง
select(lab.ctrl, { id: 'smp', label: { th: 'ตัวอย่าง', en: 'Sample' }, value: st.smp, options: Object.keys(SMP).map(k => ({ value: k, label: SMP[k].name })), onChange: v => { st.smp = v; layoutAtoms(); } });
slider(lab.ctrl, { id: 'd', label: { th: 'ระยะห่างปลายหัววัด–ผิว d (ตัวควบคุม Z piezo)', en: 'Tip–surface gap d (Z piezo)' }, min: 0.30, max: 1.20, step: 0.01, value: st.d, unit: 'nm', digits: 2, onInput: v => st.d = v });
slider(lab.ctrl, { id: 'V', label: { th: 'แรงดันไบแอส', en: 'Bias voltage' }, min: 0.02, max: 0.50, step: 0.01, value: st.V, unit: 'V', digits: 2, onInput: v => st.V = v });
const sc = document.createElement('div'); sc.className = 'row'; sc.innerHTML = `<label class="lk-check"><input type="checkbox" id="scan"> <span>${L({ th: 'สแกนภาพผิว (โหมดกระแสคงที่) เพื่อดูอะตอม', en: 'Constant-current scan to image atoms' })}</span></label>`;
lab.ctrl.appendChild(sc); sc.querySelector('#scan').onchange = e => st.scan = e.target.checked;

let acc = 0; const trace = [];
S.onFrame((dt, t) => {
  let x = 0, z = 0, corr = 0;
  if (st.scan) { x = 2.4 * Math.sin(t * 0.5); z = 0.6 * Math.sin(t * 0.13); corr = 0.05 * (Math.cos(x / 0.32 * 2 * Math.PI) + Math.cos((x * 0.5 + z * 0.866) / 0.32 * 2 * Math.PI)); }
  const gapY = 0.16 + st.d * SCALE + corr;
  tipG.position.set(x, gapY, z);
  const I = current(), lvl = Math.min(1, Math.max(0, (Math.log10(I) + 3) / 5));
  flow.position.set(x, 0.16 + (gapY - 0.16) / 2, z); flow.scale.set(1, Math.max(0.01, gapY - 0.16), 1); flowMat.opacity = 0.1 + 0.6 * lvl;
  for (let i = 0; i < 60; i++) { ePh[i] = (ePh[i] + dt * (0.3 + 2 * lvl)) % 1; ePts[i * 3] = x + gauss(0.03); ePts[i * 3 + 1] = 0.16 + ePh[i] * (gapY - 0.16); ePts[i * 3 + 2] = z + gauss(0.03); }
  eGeo.attributes.position.needsUpdate = true; electrons.material.opacity = lvl; electrons.material.transparent = true;
  acc += dt; if (acc < 0.2) return; acc = 0;
  const Ir = readI(); trace.push(Ir); if (trace.length > 80) trace.shift();
  const k = K0 * Math.sqrt(phi()), xs = [], ys = [];
  for (let u = -0.3; u <= st.d + 0.3; u += 0.01) { xs.push(u); ys.push(u < 0 ? 1 : u <= st.d ? Math.exp(-2 * k * u) : Math.exp(-2 * k * st.d)); }
  plot(wv, { series: [{ x: xs, y: ys.map(v => Math.log10(v)), color: '#38bdf8', width: 2, label: 'log₁₀|ψ|²' }], xLabel: L({ th: 'ตำแหน่ง (nm): ผิวตัวอย่าง → ช่องว่าง → ปลายหัววัด', en: 'Position (nm): sample → gap → tip' }), yLabel: 'log₁₀ |ψ|²', vlines: [{ x: 0, label: L({ th: 'ผิว', en: 'surface' }), color: '#94a3b8' }, { x: st.d, label: L({ th: 'ปลายหัววัด', en: 'tip' }), color: '#f59e0b' }] });
  lab.readout('STM controller', {
    [L({ th: 'ตัวอย่าง', en: 'Sample' })]: L(SMP[st.smp].name), [L({ th: 'ไบแอส', en: 'Bias' })]: `${st.V.toFixed(2)} V`, [L({ th: 'ระยะห่าง d', en: 'Gap d' })]: `${st.d.toFixed(3)} nm`,
    [L({ th: 'กระแสอุโมงค์', en: 'Tunnel current' })]: Ir >= SAT * 0.99 ? `> ${SAT} nA (${L({ th: 'อิ่มตัว', en: 'saturated' })})` : Ir < 0.005 ? `${(Ir * 1000).toFixed(1)} pA (${L({ th: 'ใกล้ระดับรบกวน', en: 'near noise' })})` : `${fmt(Ir, 4)} nA`,
    'ln(I/nA)': Ir > 0 ? Math.log(Ir).toFixed(3) : '—'
  });
});
