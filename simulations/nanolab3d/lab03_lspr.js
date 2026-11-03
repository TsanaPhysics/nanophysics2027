import { LabKit, createScene, slider, select, gauss, fmt, near, plot, wavelengthToRGB, THREE } from './labkit.js';

/* แบบจำลองกึ่งเอมพิริคัล: Au ตาม Haiss et al. (2007) λ = 512 + 6.53·e^(0.0216d), Ag ใช้รูปแบบเดียวกัน
   ความไวต่อดัชนีหักเหของตัวกลาง S (nm/RIU) สำหรับทรงกลมขนาดเล็ก */
const METAL = {
  Au: { name: 'ทองคำ (AuNPs)', l0: 512, A: 6.53, k: 0.0216, S: 90, w0: 48, wd: 0.55, ib: 0.55 },
  Ag: { name: 'เงิน (AgNPs)', l0: 388, A: 4.5, k: 0.032, S: 160, w0: 38, wd: 0.85, ib: 0.05 }
};
let nX = 1.40;   // ค่าจริงประจำตัวนักศึกษามาจากเซิร์ฟเวอร์ (onParams)
const MED = [
  { id: 'w', label: 'น้ำ', n: 1.3330 }, { id: 'g20', label: 'กลีเซอรอล 20%', n: 1.3575 }, { id: 'g40', label: 'กลีเซอรอล 40%', n: 1.3841 },
  { id: 'g60', label: 'กลีเซอรอล 60%', n: 1.4120 }, { id: 'g80', label: 'กลีเซอรอล 80%', n: 1.4419 }, { id: 'g100', label: 'กลีเซอรอล 100%', n: 1.4730 },
  { id: 'X', label: 'ตัวอย่างไม่ทราบค่า X (น้ำผลไม้เจือจาง)', n: nX }
];
const st = { metal: 'Au', d: 20, med: 'w', conc: 1.0 };
const med = () => MED.find(m => m.id === st.med);
const lsp = (m, d, n) => m.l0 + m.A * Math.exp(m.k * d) + m.S * (n - 1.333);
function absorbance(lambda) {
  const m = METAL[st.metal], n = med().n, lp = lsp(m, st.d, n), w = m.w0 + m.wd * Math.max(0, st.d - 15);
  const amp = 0.85 * st.conc * Math.min(1.6, (st.d / 20) ** 0.6);
  return lambda.map(l => {
    const lor = 1 / (1 + ((l - lp) / (w / 2)) ** 2);
    const ib = m.ib * amp * Math.exp(-(l - 380) / 70) * (l < 560 ? 1 : 0.4);
    return amp * lor + ib;
  });
}
const LAM = Array.from({ length: 501 }, (_, i) => 350 + i);
function measureSpectrum() { return absorbance(LAM).map(a => a + gauss(0.004 + 0.004 * a)); }
function peak(A) {
  const s = A.map((_, i) => { let q = 0, c = 0; for (let k = -4; k <= 4; k++) if (A[i + k] !== undefined) { q += A[i + k]; c++; } return q / c; });
  const i0 = st.metal === 'Au' ? 60 : 12; let k = i0; for (let i = i0; i < s.length - 5; i++) if (s[i] > s[k]) k = i;     // Au: ข้ามช่วง < 410 nm ที่เป็นการดูดกลืนระหว่างแถบ
  const y1 = s[k - 3], y2 = s[k], y3 = s[k + 3]; const dx = 3 * (y1 - y3) / (2 * (y1 - 2 * y2 + y3) || 1);
  return { l: LAM[k] + (Number.isFinite(dx) ? Math.max(-3, Math.min(3, dx)) : 0), a: y2 };
}
/** สีของสารละลายที่ตาเห็น = แสงขาวที่ผ่านสารละลาย (ค่าส่งผ่าน 10^-A) */
function solutionColor(A) {
  let r = 0, g = 0, b = 0, r0 = 0, g0 = 0, b0 = 0;
  LAM.forEach((l, i) => { if (l < 400 || l > 700) return; const [cr, cg, cb] = wavelengthToRGB(l), T = Math.pow(10, -A[i] * 1.6); r += cr * T; g += cg * T; b += cb * T; r0 += cr; g0 += cg; b0 += cb; });
  return new THREE.Color(r / r0, g / g0, b / b0);
}

const lab = new LabKit({
  id: 'lab03_lspr', tag: 'LAB 03', week: 5, clo: 'CLO 2', minRows: 6,
  title: 'พลาสมอนิกส์: LSPR ของอนุภาคนาโนโลหะและเซนเซอร์ดัชนีหักเห',
  intro: `
    <h4>วัตถุประสงค์</h4>
    <ol><li>วัดสเปกตรัมการดูดกลืนแสง UV-Vis ของอนุภาคนาโนทองคำ/เงิน</li>
    <li>หาความไวของ LSPR ต่อดัชนีหักเหของตัวกลาง (nm/RIU) และใช้เป็นเซนเซอร์หาค่าดัชนีหักเหของตัวอย่างไม่ทราบค่า</li>
    <li>อธิบายสีของคอลลอยด์ทองคำและผลของขนาดอนุภาค</li></ol>
    <h4>ทฤษฎีย่อ</h4>
    <div class="lk-eq">เงื่อนไขการสั่นพ้อง (ทรงกลมเล็ก): ε₁(λ) = −2εₘ = −2nₘ²</div>
    <div class="lk-eq">Δλ_max ≈ S · Δn &nbsp; (S = ความไว, nm/RIU)</div>
    <div class="lk-eq">กฎเบียร์–แลมเบิร์ต: A = εbc</div>
    <p>อิเล็กตรอนนำไฟฟ้าในอนุภาคโลหะสั่นร่วมกันตามสนามไฟฟ้าของแสง เมื่อความถี่ตรงกับความถี่ธรรมชาติจะดูดกลืนแสงสูงสุด ตำแหน่งพีคขึ้นกับชนิดโลหะ ขนาด รูปร่าง และดัชนีหักเหของตัวกลางรอบอนุภาค</p>
    <h4>ขั้นตอน</h4>
    <ol><li>ตอนที่ 1 เลือก AuNPs ขนาด 20 nm วัดในตัวกลาง 6 ชนิด (น้ำ–กลีเซอรอล 100%) บันทึกทุกตัวกลาง</li>
    <li>ตอนที่ 2 วัดตัวอย่างไม่ทราบค่า X แล้วใช้กราฟมาตรฐานหาค่า n ของตัวอย่าง</li>
    <li>ตอนที่ 3 (เสริม) ในน้ำ เปลี่ยนขนาด 10–100 nm สังเกตการเลื่อนพีคและสีของสารละลาย</li></ol>`,
  localParams: rnd => ({ nX: +(1.36 + 0.07 * rnd()).toFixed(4) }),
  onParams: p => { nX = p.nX; const m = MED.find(x => x.id === 'X'); if (m) m.n = nX; },
  refs: [
    { text: 'Haiss, W., Thanh, N. T. K., Aveyard, J., Fernig, D. G. (2007). Determination of size and concentration of gold nanoparticles from UV−Vis spectra. Anal. Chem. 79, 4215–4221.', doi: '10.1021/ac0702084' },
    { text: 'Willets, K. A., Van Duyne, R. P. (2007). Localized surface plasmon resonance spectroscopy and sensing. Annu. Rev. Phys. Chem. 58, 267–297.', doi: '10.1146/annurev.physchem.58.032806.104607' }
  ],
  modelNote: { th: 'ตำแหน่งพีคของ Au ตามสมการเอมพิริคัลของ Haiss et al. ส่วน Ag ใช้รูปแบบเดียวกันโดยปรับค่าคงที่ ความไว S (Au 90, Ag 160 nm/RIU) เป็นค่าประมาณสำหรับทรงกลมในช่วงดัชนีหักเห 1.33–1.47', en: 'Au peak from the empirical Haiss et al. relation; Ag uses the same form with adjusted constants. Sensitivities (Au 90, Ag 160 nm/RIU) are approximate for spheres in n = 1.33–1.47.' },
  predict: { text: { th: 'ถ้าเปลี่ยนตัวกลางรอบ AuNPs จากน้ำ (n = 1.333) เป็นกลีเซอรอล (n = 1.473) ตำแหน่งพีค LSPR จะเปลี่ยนอย่างไร', en: 'If the medium around AuNPs changes from water (n = 1.333) to glycerol (n = 1.473), how will the LSPR peak move?' },
    options: [{ th: 'เลื่อนไปทางความยาวคลื่นยาว (red shift)', en: 'Red shift (longer λ)' }, { th: 'เลื่อนไปทางความยาวคลื่นสั้น (blue shift)', en: 'Blue shift' }, { th: 'ไม่เปลี่ยน', en: 'No change' }, { th: 'พีคหายไป', en: 'Peak disappears' }] },
  en: {
    title: 'Plasmonics: LSPR of metal nanoparticles and a refractive-index sensor',
    intro: `<h4>Objectives</h4><ol><li>Measure UV-Vis absorption of gold/silver nanoparticles.</li><li>Determine LSPR sensitivity (nm/RIU) and use it to find the refractive index of an unknown.</li><li>Explain the colour of colloidal gold and the size effect.</li></ol>
      <h4>Theory</h4><div class="lk-eq">Resonance (small sphere): ε₁(λ) = −2εₘ = −2nₘ²</div><div class="lk-eq">Δλmax ≈ S·Δn</div>
      <h4>Procedure</h4><ol><li>AuNPs 20 nm in six media (water → 100% glycerol).</li><li>Measure the unknown X and use the calibration line.</li><li>(Optional) vary size 10–100 nm in water.</li></ol>`,
    columns: { medium: 'Medium', n: 'n medium', d: 'Size d' },
    plots: { sens: 'λmax vs n (same size) → sensitivity S', size: 'λmax vs particle size d' },
    questions: { q1: 'LSPR sensitivity S from the slope of λmax vs n', q2: 'Refractive index of unknown X from the calibration line', q3: 'What colour is 20 nm AuNP colloid in water, and why?', q4: 'Explain the LSPR mechanism and why the peak red-shifts with medium index or size', q5: 'Design an LSPR sensor use in agriculture/environment and state a nanosafety precaution' },
    options: { q3: ['Yellow: absorbs blue ~400 nm', 'Ruby red: absorbs green ~520 nm', 'Blue: absorbs red ~650 nm', 'Colourless: particles smaller than λ'] }
  },
  columns: [
    { key: 'medium', label: 'ตัวกลาง' },
    { key: 'n', label: 'n ตัวกลาง', digits: 4 },
    { key: 'd', label: 'ขนาด d', unit: 'nm', digits: 0 },
    { key: 'lmax', label: 'λ_max', unit: 'nm', digits: 1 },
    { key: 'Amax', label: 'A_max', digits: 3 }
  ],
  plots: [
    { id: 'sens', label: 'λ_max กับ n (ขนาดเดียวกัน) → ความไว S', x: r => (r.medium.startsWith('ตัวอย่าง') ? NaN : +r.n), y: r => r.lmax, xLabel: 'ดัชนีหักเหของตัวกลาง n (RIU)', yLabel: 'λ_max (nm)', fitText: f => `ความไว S ≈ ${fmt(f.slope, 1)} nm/RIU`, note: 'ใช้เฉพาะข้อมูลที่ขนาดอนุภาคเท่ากัน แถวของตัวอย่าง X ไม่ถูกนำมาคำนวณ' },
    { id: 'size', label: 'λ_max กับขนาดอนุภาค d', x: r => r.d, y: r => r.lmax, xLabel: 'd (nm)', yLabel: 'λ_max (nm)', fit: false }
  ],
  questions: [
    { id: 'q1', text: 'ความไวของ LSPR (S) จากความชันของกราฟ λ_max กับ n', unit: 'nm/RIU', check: (v, c) => (c.rows.filter(x => x.n !== '?').length >= 3 ? near(v, METAL[st.metal].S, 0.10) : 0) },
    { id: 'q2', text: 'ดัชนีหักเหของตัวอย่างไม่ทราบค่า X ที่คำนวณจากกราฟมาตรฐาน', unit: 'RIU', check: v => near(v, nX, 0.004) },
    { id: 'q3', type: 'choice', text: 'คอลลอยด์ AuNPs ขนาด 20 nm ในน้ำมีสีใด และเพราะเหตุใด', options: ['สีเหลือง เพราะดูดกลืนแสงสีน้ำเงิน ~400 nm', 'สีแดงทับทิม เพราะดูดกลืนแสงสีเขียว ~520 nm', 'สีน้ำเงิน เพราะดูดกลืนแสงสีแดง ~650 nm', 'ไม่มีสี เพราะอนุภาคเล็กกว่าความยาวคลื่น'], correct: 1 },
    { id: 'q4', type: 'text', text: 'อธิบายกลไก LSPR และเหตุที่พีคเลื่อนไปทางความยาวคลื่นยาว (red shift) เมื่อดัชนีหักเหของตัวกลางหรือขนาดอนุภาคเพิ่มขึ้น', keywords: ['อิเล็กตรอน', 'สั่น', 'ตัวกลาง', 'ขนาด', 'red shift', 'ดัชนีหักเห'] },
    { id: 'q5', type: 'text', text: 'ออกแบบการใช้เซนเซอร์ LSPR ตรวจวัดในงานเกษตรหรือสิ่งแวดล้อม 1 ตัวอย่าง (เช่น ความหวานผลไม้ สารพิษตกค้าง) พร้อมข้อควรระวังด้านความปลอดภัยทางนาโน', keywords: ['เซนเซอร์', 'ดัชนีหักเห', 'ตกค้าง', 'ความหวาน', 'ปลอดภัย'] }
  ],
  getParams: () => ({ ...st, n: med().n }),
  measure: () => {
    const pk = peak(measureSpectrum());
    const m = med();
    return { medium: m.label, n: m.id === 'X' ? '?' : m.n, d: st.d, lmax: +pk.l.toFixed(1), Amax: +pk.a.toFixed(3) };
  }
});

/* ---------- ฉาก 3 มิติ: เครื่องสเปกโทรโฟโตมิเตอร์ UV-Vis ---------- */
const S = createScene(lab.stage, { cam: [3.4, 3.3, 5.2], target: [0, 0.9, 0], bg: 0x0a0e18 });
const mat = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: 0.55, metalness: 0.15 }, o));
const floor = new THREE.Mesh(new THREE.PlaneGeometry(14, 10), mat(0x161c28)); floor.rotation.x = -Math.PI / 2; S.scene.add(floor);
const body = new THREE.Mesh(new THREE.BoxGeometry(5.2, 1.1, 2.6), mat(0xe5e7eb)); body.position.y = 0.55; S.scene.add(body);
const top = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.06, 2.6), mat(0xcbd5e1)); top.position.y = 1.13; S.scene.add(top);
const well = new THREE.Mesh(new THREE.BoxGeometry(1.2, 0.04, 1.0), mat(0x111827)); well.position.set(0, 1.17, 0); S.scene.add(well);
const lid = new THREE.Mesh(new THREE.BoxGeometry(1.3, 0.05, 1.1), mat(0x9ca3af)); lid.position.set(0, 1.75, -0.55); lid.rotation.x = -1.2; S.scene.add(lid);
const lampBox = new THREE.Mesh(new THREE.BoxGeometry(1.2, 0.8, 1.2), mat(0x374151)); lampBox.position.set(-1.9, 1.55, 0); S.scene.add(lampBox);
const detBox = new THREE.Mesh(new THREE.BoxGeometry(1.0, 0.7, 1.0), mat(0x1f2937)); detBox.position.set(1.9, 1.5, 0); S.scene.add(detBox);
const screenCv = document.createElement('canvas'); screenCv.width = 512; screenCv.height = 256; const screenTex = new THREE.CanvasTexture(screenCv);
const screen = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 0.9), new THREE.MeshBasicMaterial({ map: screenTex })); screen.position.set(1.5, 0.62, 1.305); S.scene.add(screen);
// คิวเวตต์
const cuv = new THREE.Group(); cuv.position.set(0, 1.19, 0); S.scene.add(cuv);
const cuvGlass = new THREE.Mesh(new THREE.BoxGeometry(0.42, 1.25, 0.42), new THREE.MeshPhysicalMaterial({ color: 0xffffff, transparent: true, opacity: 0.16, roughness: 0.02, depthWrite: false })); cuvGlass.position.y = 0.625; cuv.add(cuvGlass);
const solMat = new THREE.MeshPhysicalMaterial({ color: 0xaa2233, transparent: true, opacity: 0.85, roughness: 0.15, clearcoat: 0.6 });
const sol = new THREE.Mesh(new THREE.BoxGeometry(0.36, 0.95, 0.36), solMat); sol.position.y = 0.5; cuv.add(sol);
// ลำแสง: ช่วงก่อนสารละลาย (ขาว/สีที่สแกน) และหลังสารละลาย
const beamIn = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 1.3, 12), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.8 }));
beamIn.rotation.z = Math.PI / 2; beamIn.position.set(-0.85, 1.6, 0); S.scene.add(beamIn);
const beamOut = beamIn.clone(); beamOut.material = beamIn.material.clone(); beamOut.position.set(0.85, 1.6, 0); S.scene.add(beamOut);
// อนุภาคนาโนขยาย พร้อมเมฆอิเล็กตรอนที่สั่น
const np = new THREE.Group(); np.position.set(0, 3.0, -0.6); S.scene.add(np);
const npCore = new THREE.Mesh(new THREE.SphereGeometry(0.42, 40, 30), mat(0xf5c542, { metalness: 0.9, roughness: 0.25 })); np.add(npCore);
const eCloud = new THREE.Mesh(new THREE.SphereGeometry(0.47, 32, 24), new THREE.MeshBasicMaterial({ color: 0x60a5fa, transparent: true, opacity: 0.28, depthWrite: false })); np.add(eCloud);
const eArrow = new THREE.ArrowHelper(new THREE.Vector3(1, 0, 0), new THREE.Vector3(-0.9, 0, 0), 1.8, 0xfacc15, 0.18, 0.1); np.add(eArrow);

const inset = document.createElement('div'); inset.className = 'lk-inset';
inset.innerHTML = '<p class="t">สเปกตรัมการดูดกลืนแสง (Absorbance) — เส้นประ = พีคที่ตรวจพบ</p><canvas id="absCv"></canvas>';
lab.stage.appendChild(inset); const absCv = inset.querySelector('#absCv');

select(lab.ctrl, { id: 'metal', label: 'ชนิดอนุภาคนาโนโลหะ', value: st.metal, options: Object.entries(METAL).map(([k, v]) => ({ value: k, label: v.name })), onChange: v => { st.metal = v; npCore.material.color.set(v === 'Au' ? 0xf5c542 : 0xdfe3ea); } });
slider(lab.ctrl, { id: 'd', label: 'เส้นผ่านศูนย์กลาง d', min: 10, max: 100, step: 5, value: st.d, unit: 'nm', digits: 0, onInput: v => st.d = v });
select(lab.ctrl, { id: 'med', label: 'ตัวกลาง (ดัชนีหักเห n)', value: st.med, options: MED.map(m => ({ value: m.id, label: m.id === 'X' ? m.label : `${m.label} (n = ${m.n.toFixed(4)})` })), onChange: v => st.med = v });
slider(lab.ctrl, { id: 'c', label: 'ความเข้มข้นสัมพัทธ์', min: 0.3, max: 1.5, step: 0.05, value: st.conc, digits: 2, onInput: v => st.conc = v });

let acc = 0, scan = 0;
S.onFrame((dt, t) => {
  scan = (scan + dt * 120) % 500; const ls = 350 + scan; const [r, g, b] = wavelengthToRGB(ls);
  beamIn.material.color.setRGB(Math.max(0.15, r), Math.max(0.15, g), Math.max(0.15, b));
  const Ai = absorbance([ls])[0]; beamOut.material.color.copy(beamIn.material.color); beamOut.material.opacity = 0.8 * Math.pow(10, -Ai);
  const lp = lsp(METAL[st.metal], st.d, med().n); const amp = 0.05 + 0.05 * Math.exp(-(((ls - lp) / 40) ** 2)) * 6;
  eCloud.position.x = amp * Math.sin(t * 14); eArrow.setDirection(new THREE.Vector3(Math.sign(Math.cos(t * 14)) || 1, 0, 0));
  np.scale.setScalar(0.6 + st.d / 100); np.rotation.y += dt * 0.3;
  acc += dt; if (acc < 0.3) return; acc = 0;
  const A = measureSpectrum(), pk = peak(A);
  solMat.color.copy(solutionColor(absorbance(LAM)));
  plot(absCv, { series: [{ x: LAM, y: A, color: '#f472b6', width: 1.4 }], xLabel: 'ความยาวคลื่น λ (nm)', yLabel: 'A', xRange: [350, 850], yZero: true, vlines: [{ x: pk.l, label: `${pk.l.toFixed(1)} nm` }] });
  lab.readout('UV-Vis Spectrophotometer', { 'ตัวอย่าง': `${st.metal} ${st.d} nm`, 'ตัวกลาง': med().id === 'X' ? 'ตัวอย่าง X' : `n = ${med().n.toFixed(4)}`, 'λ_max': `${pk.l.toFixed(1)} nm`, 'A_max': pk.a.toFixed(3), 'ความยาวคลื่นที่สแกน': `${ls.toFixed(0)} nm` });
  const g2 = screenCv.getContext('2d'); g2.fillStyle = '#04121c'; g2.fillRect(0, 0, 512, 256); g2.strokeStyle = '#22d3ee'; g2.lineWidth = 3; g2.beginPath();
  A.forEach((a, i) => { const x = i / A.length * 500 + 6, y = 230 - Math.min(1, a / 1.6) * 200; i ? g2.lineTo(x, y) : g2.moveTo(x, y); }); g2.stroke();
  g2.fillStyle = '#a5f3fc'; g2.font = 'bold 30px monospace'; g2.fillText(`λmax ${pk.l.toFixed(1)} nm`, 16, 40); screenTex.needsUpdate = true;
});
