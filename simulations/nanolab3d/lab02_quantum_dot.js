import { LabKit, createScene, slider, select, gauss, fmt, near, plot, wavelengthToRGB, linreg, THREE } from './labkit.js';

/* ค่าพารามิเตอร์สารกึ่งตัวนำ: Eg (eV), มวลประสิทธิผล me*, mh* (×m0), สภาพยอมสัมพัทธ์ εr */
const MAT = {
  CdSe: { name: 'CdSe', Eg: 1.74, me: 0.13, mh: 0.45, er: 10.6, Rmin: 1.6, Rmax: 4.5 },
  CdS:  { name: 'CdS',  Eg: 2.42, me: 0.21, mh: 0.80, er: 5.7,  Rmin: 1.5, Rmax: 4.0 },
  InP:  { name: 'InP',  Eg: 1.34, me: 0.08, mh: 0.60, er: 12.4, Rmin: 2.0, Rmax: 4.5 }
};
const HB = 0.0380998 * Math.PI ** 2; // ħ²π²/(2m0) = 0.3760 eV·nm²
const KC = 1.8 * 1.439964;           // 1.8 e²/(4πε0) = 2.592 eV·nm
const st = { mat: 'CdSe', R: 2.4, t: 200, uv: true };
const brus = (m, R) => m.Eg + HB / (R * R) * (1 / m.me + 1 / m.mh) - KC / (m.er * R);
function spectrum(R) {
  const m = MAT[st.mat], E0 = brus(m, R);
  const dEdR = -2 * HB * (1 / m.me + 1 / m.mh) / R ** 3 + KC / (m.er * R * R);
  const sE = Math.hypot(Math.abs(dEdR) * 0.05 * R, 0.03);   // การกระจายขนาด 5% + การขยายตัวโดยธรรมชาติ
  const L = [], I = [], amp = 900 * (st.t / 200);
  for (let l = 380; l <= 800; l += 1) {
    const E = 1239.84 / l; const v = amp * Math.exp(-0.5 * ((E - E0) / sE) ** 2) * (1239.84 / l ** 2) * 300;
    L.push(l); I.push(Math.max(0, v + 6 + gauss(4 + 0.02 * v)));
  }
  return { L, I, E0, l0: 1239.84 / E0 };
}
function findPeak(sp) {
  let k = 0; sp.I.forEach((v, i) => { if (v > sp.I[k]) k = i; });
  const top = sp.I[k], thr = 0.5 * top; let a = k, b = k;
  while (a > 0 && sp.I[a] > thr) a--; while (b < sp.I.length - 1 && sp.I[b] > thr) b++;
  let s = 0, w = 0; for (let i = a; i <= b; i++) { const q = sp.I[i] - thr; s += q * sp.L[i]; w += q; }
  return { lp: s / w, fwhm: sp.L[b] - sp.L[a], top };
}

const lab = new LabKit({
  id: 'lab02_quantum_dot', tag: 'LAB 02', week: 3, clo: 'CLO 2', minRows: 6,
  title: 'การกักขังเชิงควอนตัม: สเปกตรัมการเปล่งแสงของจุดควอนตัมกับสมการของบรูส',
  intro: `
    <h4>วัตถุประสงค์</h4>
    <ol><li>วัดสเปกตรัมการเปล่งแสง (photoluminescence) ของจุดควอนตัมที่มีรัศมีต่างกัน</li>
    <li>วิเคราะห์ความสัมพันธ์ระหว่างพลังงานโฟตอนกับ 1/R² และหาช่องว่างแถบพลังงานของก้อนใหญ่</li>
    <li>หามวลลดทอนประสิทธิผลของคู่อิเล็กตรอน–โฮล และอธิบายการเลื่อนไปทางสีน้ำเงิน</li></ol>
    <h4>ทฤษฎีย่อ (สมการของบรูส)</h4>
    <div class="lk-eq">E(R) = Eg + ħ²π²/(2R²)·(1/mₑ* + 1/mₕ*) − 1.8e²/(4πε₀εᵣR)</div>
    <div class="lk-eq">ħ²π²/(2m₀) = 0.376 eV·nm² &nbsp;•&nbsp; E[eV] = 1239.84 / λ[nm]</div>
    <p>เมื่อรัศมีเล็กลง พจน์การกักขัง (∝1/R²) เด่นกว่าพจน์คูลอมบ์ (∝1/R) พลังงานจึงสูงขึ้นและแสงเลื่อนไปทางสีน้ำเงิน ตัวอย่างจริงมีการกระจายขนาดประมาณ 5% ทำให้พีคกว้าง</p>
    <h4>ขั้นตอน</h4>
    <ol><li>เลือกสารกึ่งตัวนำ ปรับรัศมีจุดควอนตัม (เทียบได้กับเวลาในการสังเคราะห์แบบ hot-injection)</li>
    <li>เปิดหลอด UV 365 nm อ่านสเปกตรัมจากเครื่องสเปกโทรมิเตอร์ (มุมขวาล่าง)</li>
    <li>กด “บันทึกค่าการวัด” ระบบจะหาตำแหน่งพีคและความกว้างครึ่งความสูง (FWHM) จากสเปกตรัมจริงที่มีสัญญาณรบกวน</li>
    <li>บันทึกอย่างน้อย 6 รัศมี วิเคราะห์กราฟ E กับ 1/R²</li></ol>`,
  refs: [
    { text: 'Brus, L. E. (1984). Electron–electron and electron–hole interactions in small semiconductor crystallites. J. Chem. Phys. 80, 4403.', doi: '10.1063/1.447218' },
    { text: 'Yu, W. W., Qu, L., Guo, W., Peng, X. (2003). Experimental determination of the extinction coefficient of CdTe, CdSe, and CdS nanocrystals. Chem. Mater. 15, 2854–2860.', doi: '10.1021/cm034081k' }
  ],
  modelNote: { th: 'ใช้สมการของบรูสแบบกำแพงศักย์อนันต์ พลังงานที่ได้สูงกว่าค่าจริงเมื่อ R < 2 nm ตำแหน่งพีคการเปล่งแสงจริงต่ำกว่าพีคดูดกลืน 10–30 nm (Stokes shift) ซึ่งแบบจำลองนี้ไม่ได้รวมไว้', en: 'Infinite-barrier Brus model; overestimates energy for R < 2 nm. Real emission is 10–30 nm red of absorption (Stokes shift), not included.' },
  predict: { text: { th: 'เมื่อจุดควอนตัม CdSe มีรัศมีเพิ่มขึ้นจาก 2 nm เป็น 4 nm สีที่เปล่งออกมาภายใต้แสง UV จะเปลี่ยนอย่างไร', en: 'As CdSe dots grow from R = 2 nm to 4 nm, how will their emission colour change under UV?' },
    options: [{ th: 'เลื่อนไปทางสีแดง (λ ยาวขึ้น)', en: 'Shift to red (longer λ)' }, { th: 'เลื่อนไปทางสีน้ำเงิน (λ สั้นลง)', en: 'Shift to blue (shorter λ)' }, { th: 'สีไม่เปลี่ยน แต่สว่างขึ้น', en: 'Same colour, brighter' }, { th: 'หยุดเปล่งแสง', en: 'Stop emitting' }] },
  en: {
    title: 'Quantum confinement: emission spectra of quantum dots and the Brus equation',
    intro: `<h4>Objectives</h4><ol><li>Measure photoluminescence spectra of quantum dots of different radii.</li><li>Analyse photon energy vs 1/R² to obtain the bulk band gap.</li><li>Find the reduced effective mass and explain the blue shift.</li></ol>
      <h4>Theory (Brus equation)</h4><div class="lk-eq">E(R) = Eg + ħ²π²/(2R²)(1/mₑ* + 1/mₕ*) − 1.8e²/(4πε₀εᵣR)</div><div class="lk-eq">ħ²π²/(2m₀) = 0.376 eV·nm² • E[eV] = 1239.84/λ[nm]</div>
      <h4>Procedure</h4><ol><li>Choose a semiconductor and set the radius.</li><li>Switch on the 365 nm UV lamp and read the spectrometer.</li><li>Record ≥ 6 radii; analyse E vs 1/R².</li></ol>`,
    columns: { R: 'Radius R', lp: 'Peak λ', E: 'E = hc/λ' },
    plots: { eR2: 'E vs 1/R² → Eg and reduced mass' },
    questions: { q1: 'Band gap Eg from the y-intercept of E vs 1/R²', q2: 'Slope of E vs 1/R²', q3: 'Reduced effective mass μ*/m₀ from the slope', q4: 'Radius needed for photon energy 0.40 eV above bulk Eg (Brus equation)', q5: 'Explain the blue shift using particle-in-a-box and the exciton Bohr radius', q6: 'Propose one application (energy, medicine, agriculture) and state the nanosafety issue of Cd-based dots' }
  },
  columns: [
    { key: 'R', label: 'รัศมี R', unit: 'nm', digits: 2 },
    { key: 'lp', label: 'λ พีค', unit: 'nm', digits: 1 },
    { key: 'fwhm', label: 'FWHM', unit: 'nm', digits: 0 },
    { key: 'E', label: 'E = hc/λ', unit: 'eV', digits: 3 },
    { key: 'invR2', label: '1/R²', unit: 'nm⁻²', digits: 4 }
  ],
  plots: [
    { id: 'eR2', label: 'E กับ 1/R² → Eg และมวลลดทอน', x: r => r.invR2, y: r => r.E, xLabel: '1/R² (nm⁻²)', yLabel: 'E (eV)', fitText: f => `Eg ≈ ${fmt(f.intercept, 3)} eV • μ*/m₀ ≈ 0.376/ความชัน = ${fmt(0.376 / f.slope, 3)}` },
    { id: 'lR', label: { th: 'λ พีค กับ R (เทียบข้อมูลทดลองจริง)', en: 'Peak λ vs R (vs experiment)' }, x: r => r.R, y: r => r.lp, xLabel: 'R (nm)', yLabel: 'λ (nm)', fit: false,
      ref: () => st.mat !== 'CdSe' ? null : (() => { const x = [], y = []; for (let l = 460; l <= 640; l += 5) { const D = 1.6122e-9 * l ** 4 - 2.6575e-6 * l ** 3 + 1.6242e-3 * l ** 2 - 0.4277 * l + 41.57; x.push(D / 2); y.push(l); } return { x, y, label: { th: 'Yu et al. (2003) CdSe ค่าทดลอง (พีคดูดกลืน)', en: 'Yu et al. (2003) CdSe experiment (absorption)' } }; })(),
      note: { th: 'เส้นประม่วงคือสมการเอมพิริคัลจากการวัดจริง สังเกตว่าสมการของบรูสให้พลังงานสูงเกินจริงเมื่ออนุภาคเล็กมาก (ความยาวคลื่นสั้นกว่า) เพราะสมมติกำแพงศักย์สูงอนันต์และมวลประสิทธิผลคงที่', en: 'The purple dashed curve is an empirical fit to real data. The Brus equation overestimates energies for very small dots (infinite barrier, constant effective mass).' } }
  ],
  questions: [
    { id: 'q1', text: 'ช่องว่างแถบพลังงาน (Eg) ของสารที่ได้จากจุดตัดแกน y ของกราฟ E กับ 1/R²', unit: 'eV', check: (v, c) => near(v, refFit(c.rows).intercept, 0.04) },
    { id: 'q2', text: 'ความชันของกราฟ E กับ 1/R²', unit: 'eV·nm²', check: (v, c) => near(v, refFit(c.rows).slope, 0.08) },
    { id: 'q3', text: 'มวลลดทอนประสิทธิผล μ*/m₀ ที่คำนวณจากความชัน (μ* = 1/(1/mₑ*+1/mₕ*))', check: v => { const m = MAT[st.mat]; return near(v, 1 / (1 / m.me + 1 / m.mh), 0.15); } },
    { id: 'q4', text: 'ต้องการจุดควอนตัมของสารนี้ที่เปล่งโฟตอนพลังงานสูงกว่า Eg ของก้อนใหญ่ 0.40 eV ควรมีรัศมีประมาณเท่าใด (ใช้สมการของบรูสและค่าพารามิเตอร์ของสาร)', unit: 'nm', check: v => near(v, solveR(MAT[st.mat].Eg + 0.40), 0.06) },
    { id: 'q5', type: 'text', text: 'อธิบายปรากฏการณ์การเลื่อนไปทางสีน้ำเงินเมื่ออนุภาคเล็กลง โดยเชื่อมโยงกับอนุภาคในกล่องและรัศมีโบร์ของเอกซิตอน', keywords: ['กักขัง', 'ระดับพลังงาน', 'รัศมีโบร์', 'เอกซิตอน', '1/R'] },
    { id: 'q6', type: 'text', text: 'เสนอการประยุกต์ใช้จุดควอนตัมด้านพลังงาน การแพทย์ หรือการเกษตร 1 ด้าน และระบุประเด็นความปลอดภัยทางนาโนของวัสดุที่มี Cd', keywords: ['Cd', 'พิษ', 'LED', 'เซนเซอร์', 'เปลือก', 'ความปลอดภัย'] }
  ],
  getParams: () => ({ ...st }),
  canRecord: () => { if (!st.uv) { alert('เปิดหลอด UV ก่อนวัดสเปกตรัม'); return false; } return true; },
  measure: () => {
    const R = +(st.R * (1 + gauss(0.01))).toFixed(2);           // รัศมีจาก TEM มีความคลาดเคลื่อน ~1%
    const pk = findPeak(spectrum(st.R));
    addToRack(st.R);
    return { R, lp: +pk.lp.toFixed(1), fwhm: pk.fwhm, E: +(1239.84 / pk.lp).toFixed(4), invR2: +(1 / (R * R)).toFixed(5) };
  }
});
function refFit(rows) { const xs = rows.map(r => 1 / r.R ** 2), ys = rows.map(r => brus(MAT[st.mat], r.R)); return linreg(xs, ys) || { slope: NaN, intercept: NaN }; }
function solveR(E) { const m = MAT[st.mat]; let a = 0.8, b = 12; for (let i = 0; i < 80; i++) { const c = (a + b) / 2; brus(m, c) > E ? a = c : b = c; } return (a + b) / 2; }

/* ---------- ฉาก 3 มิติ: ชุดวัดการเปล่งแสง ---------- */
const S = createScene(lab.stage, { cam: [2.9, 2.3, 4.6], target: [0.3, 0.9, 0], bg: 0x05070d });
S.scene.children.filter(o => o.isLight).forEach(l => l.intensity *= 0.35);
const bench = new THREE.Mesh(new THREE.BoxGeometry(10, 0.2, 4), new THREE.MeshStandardMaterial({ color: 0x1b2333, roughness: 0.8 }));
bench.position.y = -0.1; S.scene.add(bench);
for (let i = -4; i <= 4; i++) for (let j = -1; j <= 1; j++) { const h = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 0.01, 12), new THREE.MeshStandardMaterial({ color: 0x0a0f18 })); h.position.set(i, 0.005, j); S.scene.add(h); }
const holder = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.5, 0.9), new THREE.MeshStandardMaterial({ color: 0x2c3448, metalness: 0.6, roughness: 0.4 })); holder.position.set(0, 0.25, 0); S.scene.add(holder);
const glass = new THREE.Mesh(new THREE.BoxGeometry(0.5, 1.6, 0.5), new THREE.MeshPhysicalMaterial({ color: 0xdfe8ff, roughness: 0.05, metalness: 0, transparent: true, opacity: 0.18, depthWrite: false }));
glass.position.set(0, 1.25, 0); S.scene.add(glass);
const liquidMat = new THREE.MeshStandardMaterial({ color: 0x222222, emissive: 0xff8800, emissiveIntensity: 1.6, transparent: true, opacity: 0.92 });
const liquid = new THREE.Mesh(new THREE.BoxGeometry(0.42, 1.15, 0.42), liquidMat); liquid.position.set(0, 1.03, 0); S.scene.add(liquid);
const glow = new THREE.PointLight(0xff8800, 3, 6, 1.5); glow.position.set(0, 1.1, 0); S.scene.add(glow);
// หลอด UV
const lamp = new THREE.Group(); lamp.position.set(-1.6, 1.05, 0); S.scene.add(lamp);
const lampBody = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.9, 24), new THREE.MeshStandardMaterial({ color: 0x3a3f4f, metalness: 0.7, roughness: 0.35 })); lampBody.rotation.z = Math.PI / 2; lamp.add(lampBody);
const lens = new THREE.Mesh(new THREE.CircleGeometry(0.18, 24), new THREE.MeshBasicMaterial({ color: 0x9d6bff })); lens.position.x = 0.46; lens.rotation.y = Math.PI / 2; lamp.add(lens);
const beam = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.08, 1.15, 24, 1, true), new THREE.MeshBasicMaterial({ color: 0x8b5cf6, transparent: true, opacity: 0.22, side: THREE.DoubleSide, depthWrite: false }));
beam.rotation.z = Math.PI / 2; beam.position.set(-0.95, 1.05, 0); S.scene.add(beam);
// สเปกโทรมิเตอร์ + ใยแก้วนำแสง
const spec = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.7, 1.1), new THREE.MeshStandardMaterial({ color: 0x1e3a5f, metalness: 0.3, roughness: 0.5 })); spec.position.set(2.6, 0.35, 1.0); S.scene.add(spec);
const lcdCanvas = document.createElement('canvas'); lcdCanvas.width = 256; lcdCanvas.height = 96;
const lcdTex = new THREE.CanvasTexture(lcdCanvas);
const lcd = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 0.48), new THREE.MeshBasicMaterial({ map: lcdTex })); lcd.position.set(2.6, 0.38, 1.556); S.scene.add(lcd);
const fiberCurve = new THREE.CatmullRomCurve3([new THREE.Vector3(0.3, 1.05, 0), new THREE.Vector3(0.9, 1.0, 0.1), new THREE.Vector3(1.6, 0.4, 0.6), new THREE.Vector3(1.8, 0.35, 1.0)]);
S.scene.add(new THREE.Mesh(new THREE.TubeGeometry(fiberCurve, 40, 0.035, 8), new THREE.MeshStandardMaterial({ color: 0xf59e0b, roughness: 0.6 })));
// แบบจำลองจุดควอนตัมขยาย (แกน + เมฆเอกซิตอน)
const qd = new THREE.Group(); qd.position.set(0.4, 3.1, -1.8); S.scene.add(qd);
const qdCore = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 3), new THREE.MeshStandardMaterial({ color: 0x8892a6, metalness: 0.4, roughness: 0.3, wireframe: true })); qd.add(qdCore);
const cloud = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 24), new THREE.MeshBasicMaterial({ color: 0xff8800, transparent: true, opacity: 0.25, depthWrite: false })); qd.add(cloud);
const qdLabel = document.createElement('canvas'); qdLabel.width = 320; qdLabel.height = 64;
const qdTex = new THREE.CanvasTexture(qdLabel); const qdSp = new THREE.Sprite(new THREE.SpriteMaterial({ map: qdTex, transparent: true })); qdSp.scale.set(2, 0.4, 1); qdSp.position.set(0.4, 2.15, -1.8); S.scene.add(qdSp);
// ชั้นวางตัวอย่างที่วัดแล้ว
const rack = new THREE.Group(); rack.position.set(-3.6, 0, -1.4); S.scene.add(rack);
function addToRack(R) {
  const n = rack.children.length; if (n >= 14) rack.remove(rack.children[0]);
  const [r, g, b] = wavelengthToRGB(spectrum(R).l0);
  const c = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.8, 0.28), new THREE.MeshStandardMaterial({ color: 0x111111, emissive: new THREE.Color(r, g, b), emissiveIntensity: 1.3 }));
  rack.add(c); rack.children.forEach((o, i) => o.position.set(i * 0.4, 0.4, 0));
}

/* ---------- แผงควบคุม ---------- */
const insetWrap = document.createElement('div'); insetWrap.className = 'lk-inset';
insetWrap.innerHTML = '<p class="t">สเปกโทรมิเตอร์ (ความเข้มสัมพัทธ์, counts)</p><canvas id="specCv"></canvas>';
lab.stage.appendChild(insetWrap);
const specCv = insetWrap.querySelector('#specCv');
let Rs;
select(lab.ctrl, { id: 'mat', label: 'สารกึ่งตัวนำ', value: st.mat, options: Object.keys(MAT).map(k => ({ value: k, label: `${k} (Eg ${MAT[k].Eg} eV)` })), onChange: v => { st.mat = v; const m = MAT[v]; Rs.el.min = m.Rmin; Rs.el.max = m.Rmax; st.R = Math.min(Math.max(st.R, m.Rmin), m.Rmax); Rs.value = st.R; while (rack.children.length) rack.remove(rack.children[0]); } });
Rs = slider(lab.ctrl, { id: 'R', label: 'รัศมีจุดควอนตัม R', min: 1.6, max: 4.5, step: 0.05, value: st.R, unit: 'nm', digits: 2, onInput: v => st.R = v });
slider(lab.ctrl, { id: 'tint', label: 'เวลาเก็บสัญญาณ', min: 50, max: 400, step: 10, value: st.t, unit: 'ms', digits: 0, onInput: v => st.t = v });
const uvRow = document.createElement('div'); uvRow.className = 'row';
uvRow.innerHTML = '<label><span>หลอด UV 365 nm</span><input type="checkbox" id="uv" checked></label><p class="lk-note">เพิ่มเวลาเก็บสัญญาณเพื่อลดสัญญาณรบกวนเชิงสัมพัทธ์ ระวังสัญญาณอิ่มตัวที่ 4000 counts</p>';
lab.ctrl.appendChild(uvRow); uvRow.querySelector('#uv').onchange = e => st.uv = e.target.checked;

let acc = 0;
S.onFrame((dt, t) => {
  const m = MAT[st.mat], sp = spectrum(st.R), [r, g, b] = wavelengthToRGB(sp.l0), col = new THREE.Color(r, g, b);
  liquidMat.emissive.copy(col); liquidMat.emissiveIntensity = st.uv ? 0.85 : 0.03; glow.color.copy(col); glow.intensity = st.uv ? 3 : 0;
  beam.visible = st.uv; lens.material.color.set(st.uv ? 0x9d6bff : 0x222233);
  const s = 0.35 + st.R * 0.18; qdCore.scale.setScalar(s); cloud.scale.setScalar(s * (0.85 + 0.05 * Math.sin(t * 3))); cloud.material.color.copy(col); qd.rotation.y += dt * 0.4;
  acc += dt; if (acc < 0.25) return; acc = 0;
  const I = st.uv ? sp.I.map(v => Math.min(4000, v)) : sp.I.map(() => Math.max(0, 6 + gauss(4)));
  plot(specCv, { series: [{ x: sp.L, y: I, color: `rgb(${r * 255 | 0},${g * 255 | 0},${b * 255 | 0})`, width: 1.4 }], xLabel: 'ความยาวคลื่น λ (nm)', yLabel: 'counts', xRange: [380, 800], yRange: [0, Math.max(200, Math.min(4200, Math.max(...I) * 1.15))] });
  const pk = st.uv ? findPeak({ L: sp.L, I }) : null;
  lab.readout('สเปกโทรมิเตอร์ PL', { 'วัสดุ': m.name, 'รัศมี (TEM)': `${st.R.toFixed(2)} nm`, 'λ พีค': pk ? `${pk.lp.toFixed(1)} nm` : '—', 'FWHM': pk ? `${pk.fwhm} nm` : '—', 'E โฟตอน': pk ? `${(1239.84 / pk.lp).toFixed(3)} eV` : '—', 'สัญญาณสูงสุด': pk ? `${pk.top.toFixed(0)} counts${pk.top >= 3999 ? ' (อิ่มตัว!)' : ''}` : 'ปิดหลอด' });
  const g2 = lcdCanvas.getContext('2d'); g2.fillStyle = '#031018'; g2.fillRect(0, 0, 256, 96); g2.fillStyle = '#5eead4'; g2.font = 'bold 26px monospace'; g2.fillText(pk ? `${pk.lp.toFixed(1)} nm` : 'STANDBY', 14, 40); g2.font = '16px monospace'; g2.fillText(`${m.name}  R=${st.R.toFixed(2)}nm`, 14, 76); lcdTex.needsUpdate = true;
  const q = qdLabel.getContext('2d'); q.clearRect(0, 0, 320, 64); q.fillStyle = '#cbd5e1'; q.font = '22px Sarabun, sans-serif'; q.textAlign = 'center'; q.fillText(`จุดควอนตัม ${m.name} (ขยาย) D = ${(2 * st.R).toFixed(1)} nm`, 160, 40); qdTex.needsUpdate = true;
});
