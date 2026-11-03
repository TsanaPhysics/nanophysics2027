import { LabKit, createScene, slider, select, gauss, fmt, near, plot, toast, L, THREE } from './labkit.js';

/* แมกนีไทต์ Fe3O4: Ms(bulk) = 92 emu/g, ρ = 5180 kg/m³, ชั้นไม่เป็นแม่เหล็กที่ผิว t = 0.5 nm, K_eff = 2.5×10⁴ J/m³
   M(B) = Ms(D)·L(μB/kT), μ = Ms,vol·π(D−2t)³/6, T_B = K·V/(25 k) */
const KB = 1.380649e-23, MUB = 9.2740100783e-24, MS0 = 92, RHO = 5180, TDL = 0.5, KEFF = 2.5e4;
const SMP = { s6: { name: { th: 'Fe₃O₄ ขนาด 6 nm', en: 'Fe₃O₄ 6 nm' }, D: 6 }, s10: { name: { th: 'Fe₃O₄ ขนาด 10 nm', en: 'Fe₃O₄ 10 nm' }, D: 10 }, s14: { name: { th: 'Fe₃O₄ ขนาด 14 nm', en: 'Fe₃O₄ 14 nm' }, D: 14 }, X: { name: { th: 'ตัวอย่างไม่ทราบขนาด X (เฟอร์โรฟลูอิด)', en: 'Unknown X (ferrofluid)' }, D: 11 } };
const st = { smp: 's10', B: 0.5, T: 300, dir: 1, lastB: 0.5 };
const Ms = D => MS0 * Math.pow(1 - 2 * TDL / D, 3);                                   // emu/g ต่อมวลทั้งหมด
const mu = D => MS0 * RHO * Math.PI * Math.pow(D - 2 * TDL, 3) / 6 * 1e-27;            // J/T
const TB = D => KEFF * Math.PI * D ** 3 / 6 * 1e-27 / (25 * KB);
const Lg = x => Math.abs(x) < 1e-4 ? x / 3 : 1 / Math.tanh(x) - 1 / x;
function Mtrue(B, T = st.T, D = SMP[st.smp].D, dir = st.dir) {
  const tb = TB(D); let Bc = 0;
  if (T < tb) Bc = 0.48 * 2 * KEFF / (MS0 * RHO) * (1 - Math.sqrt(T / tb));         // สนามลบล้าง μ0Hc (T) แบบ Stoner–Wohlfarth
  return Ms(D) * Lg(mu(D) * (B - dir * Bc) / (KB * T));
}
const readM = () => Mtrue(st.B) * (1 + gauss(0.003)) + gauss(0.05);

const lab = new LabKit({
  id: 'lab09_superparamagnetism', tag: 'LAB 09', week: 6, clo: 'CLO 2', minRows: 8,
  title: 'ภาวะซูเปอร์พาราแมกเนติก: วัดเส้นโค้ง M–H ของอนุภาคนาโนแมกนีไทต์ด้วย VSM',
  intro: `
    <h4>วัตถุประสงค์</h4>
    <ol><li>วัดความเป็นแม่เหล็ก M ของอนุภาคนาโน Fe₃O₄ เทียบกับสนามแม่เหล็ก B ด้วยเครื่อง VSM</li>
    <li>ใช้ฟังก์ชันแลงเฌอแว็งหาโมเมนต์แม่เหล็กต่ออนุภาค μ และขนาดแกนแม่เหล็ก</li>
    <li>อธิบายภาวะซูเปอร์พาราแมกเนติก อุณหภูมิบล็อกกิง และการประยุกต์</li></ol>
    <h4>ทฤษฎีย่อ</h4>
    <div class="lk-eq">M = Ms·L(x), L(x) = coth x − 1/x, x = μB/(k_BT)</div>
    <div class="lk-eq">สนามสูง (x ≫ 1): M ≈ Ms − Ms·k_BT/(μ·B) → กราฟ M กับ 1/B เป็นเส้นตรง</div>
    <div class="lk-eq">μ = −Ms·k_BT/ความชัน • D_mag = (6μ/(π·Ms,vol))^(1/3), Ms,vol = 92 emu/g × 5180 kg/m³</div>
    <p>เมื่ออนุภาคเล็กพอ พลังงานความร้อน k_BT สูงกว่ากำแพงพลังงานแอนไอโซโทรปี KV โมเมนต์แม่เหล็กจึงพลิกกลับได้เองตลอดเวลา ไม่มีฮิสเทอรีซิสที่อุณหภูมิห้อง แต่ตอบสนองต่อสนามภายนอกได้แรงมาก</p>
    <h4>ขั้นตอน</h4>
    <ol><li>ตั้งอุณหภูมิ 300 K เลือกตัวอย่างไม่ทราบขนาด X</li><li>ปรับสนาม B จาก 0.3 ถึง 1.5 T อย่างน้อย 8 ค่า บันทึกทุกค่า แล้ววิเคราะห์กราฟ M กับ 1/B</li>
    <li>(เสริม) กวาดสนาม +1.5 → −1.5 → +1.5 T ที่ 10 K เทียบกับ 300 K สังเกตฮิสเทอรีซิส</li></ol>`,
  localParams: rnd => ({ Dx: +(7 + 8 * rnd()).toFixed(1) }),
  onParams: p => { SMP.X.D = p.Dx; },
  refs: [
    { text: 'Bean, C. P., Livingston, J. D. (1959). Superparamagnetism. J. Appl. Phys. 30, S120–S129.', doi: '10.1063/1.2185850' },
    { text: 'Chantrell, R. W., Popplewell, J., Charles, S. W. (1978). Measurements of particle size distribution parameters in ferrofluids. IEEE Trans. Magn. 14, 975–977.', doi: '10.1109/TMAG.1978.1059918' }
  ],
  modelNote: { th: 'อนุภาคขนาดเดียว (ไม่มีการกระจายขนาด) ชั้นผิวไม่เป็นแม่เหล็กหนา 0.5 nm และค่า K_eff คงที่ ฮิสเทอรีซิสใต้ T_B ใช้แบบจำลอง Stoner–Wohlfarth อย่างง่าย ข้อมูลจริงมีการกระจายขนาดทำให้ต้องฟิตด้วยฟังก์ชันแลงเฌอแว็งถ่วงน้ำหนัก', en: 'Monodisperse particles, 0.5 nm magnetically dead layer, constant K_eff; simple Stoner–Wohlfarth hysteresis below T_B. Real ferrofluids need size-distribution-weighted Langevin fits.' },
  predict: { text: { th: 'ที่อุณหภูมิห้อง เมื่อกวาดสนามแม่เหล็กขึ้นแล้วลงกับอนุภาค Fe₃O₄ ขนาด 10 nm เส้นโค้ง M–H จะเป็นอย่างไร', en: 'At room temperature, sweeping the field up and down on 10 nm Fe₃O₄, what will the M–H curve look like?' },
    options: [{ th: 'ทับเส้นเดิม ไม่มีฮิสเทอรีซิส และอิ่มตัวที่สนามสูง', en: 'Retrace, no hysteresis, saturating at high field' }, { th: 'มีวงฮิสเทอรีซิสกว้างแบบแม่เหล็กถาวร', en: 'Wide hysteresis loop like a permanent magnet' }, { th: 'เป็นเส้นตรงตลอดไม่อิ่มตัว', en: 'Straight line, never saturates' }, { th: 'M เป็นศูนย์ทุกสนาม', en: 'M is zero at all fields' }] },
  columns: [
    { key: 'smp', label: 'ตัวอย่าง' }, { key: 'T', label: 'อุณหภูมิ T', unit: 'K', digits: 0 },
    { key: 'B', label: 'สนาม μ₀H', unit: 'T', digits: 3 }, { key: 'M', label: 'ความเป็นแม่เหล็ก M', unit: 'emu/g', digits: 3 }
  ],
  plots: [
    { id: 'hf', label: { th: 'M กับ 1/B (B ≥ 0.3 T) → Ms และ μ', en: 'M vs 1/B (B ≥ 0.3 T) → Ms and μ' }, x: r => (r.B >= 0.3 ? 1 / r.B : NaN), y: r => (r.B >= 0.3 ? r.M : NaN), xLabel: '1/B (T⁻¹)', yLabel: 'M (emu/g)',
      fitText: f => { const T0 = 300, m = -f.intercept * KB * T0 / f.slope; const D = Math.cbrt(6 * m / (Math.PI * MS0 * RHO)) * 1e9; return `Ms ≈ ${fmt(f.intercept, 2)} emu/g • μ ≈ ${fmt(m / MUB, 0)} μB (T = 300 K) • D_mag ≈ ${fmt(D, 2)} nm`; },
      hint: rows => new Set(rows.filter(r => r.B >= 0.3).map(r => r.smp + r.T)).size > 1 ? { th: 'มีข้อมูลต่างตัวอย่างหรือต่างอุณหภูมิปนกัน ให้วิเคราะห์ทีละชุด', en: 'Mixed samples/temperatures; analyse one set at a time' } : null },
    { id: 'MH', label: { th: 'เส้นโค้ง M–H', en: 'M–H curve' }, x: r => r.B, y: r => r.M, xLabel: 'μ₀H (T)', yLabel: 'M (emu/g)', fit: false }
  ],
  questions: [
    { id: 'q1', text: 'ความเป็นแม่เหล็กอิ่มตัว Ms ของตัวอย่าง X (จุดตัดแกน y)', unit: 'emu/g', check: () => near(0, 1) },
    { id: 'q2', text: 'โมเมนต์แม่เหล็กต่ออนุภาคของตัวอย่าง X', unit: 'μB', check: () => 0 },
    { id: 'q3', text: 'เส้นผ่านศูนย์กลางแกนแม่เหล็ก D_mag ของตัวอย่าง X', unit: 'nm', check: () => 0 },
    { id: 'q4', type: 'choice', text: 'เหตุใดอนุภาค Fe₃O₄ ขนาด 10 nm จึงไม่มีฮิสเทอรีซิสที่ 300 K แต่มีที่ 10 K', options: ['เพราะที่ 300 K พลังงานความร้อนมากกว่ากำแพงแอนไอโซโทรปี KV โมเมนต์พลิกกลับเองได้ (สูงกว่าอุณหภูมิบล็อกกิง)', 'เพราะที่ 300 K อนุภาคหลอมเหลว', 'เพราะที่ 10 K อนุภาคกลายเป็นตัวนำยิ่งยวด', 'เพราะสนามแม่เหล็กโลกมีผลที่อุณหภูมิต่ำเท่านั้น'], correct: 0 },
    { id: 'q5', type: 'text', text: 'เสนอการใช้อนุภาคนาโนซูเปอร์พาราแมกเนติกในการเกษตรหรือสิ่งแวดล้อม (เช่น แยกฟอสเฟต/โลหะหนักจากน้ำ) หรือการแพทย์ พร้อมเหตุผลว่าทำไมต้องเป็นซูเปอร์พาราแมกเนติก และประเด็นความปลอดภัย', keywords: ['แยก', 'แม่เหล็ก', 'ฟอสเฟต', 'โลหะหนัก', 'ไฮเปอร์เทอร์เมีย', 'ความปลอดภัย'] }
  ],
  en: {
    title: 'Superparamagnetism: M–H curves of magnetite nanoparticles by VSM',
    intro: `<h4>Objectives</h4><ol><li>Measure magnetisation M of Fe₃O₄ nanoparticles versus field B with a VSM.</li><li>Use the Langevin function to find the moment per particle and the magnetic core size.</li><li>Explain superparamagnetism, blocking temperature and applications.</li></ol>
      <h4>Theory</h4><div class="lk-eq">M = Ms·L(x), x = μB/(k_BT)</div><div class="lk-eq">High field: M ≈ Ms − Ms·k_BT/(μB)</div><div class="lk-eq">μ = −Ms·k_BT/slope • D_mag = (6μ/(π·Ms,vol))^(1/3)</div>
      <h4>Procedure</h4><ol><li>300 K, unknown X.</li><li>B from 0.3 to 1.5 T (≥ 8 values); analyse M vs 1/B.</li><li>(Optional) sweep ±1.5 T at 10 K vs 300 K.</li></ol>`,
    columns: { smp: 'Sample', T: 'Temperature T', B: 'Field μ₀H', M: 'Magnetisation M' },
    questions: { q1: 'Saturation magnetisation Ms of sample X (intercept)', q2: 'Magnetic moment per particle of X', q3: 'Magnetic core diameter D_mag of X', q4: 'Why do 10 nm Fe₃O₄ particles show no hysteresis at 300 K but do at 10 K?', q5: 'Propose an agricultural/environmental or medical use of superparamagnetic particles, why superparamagnetism matters, and safety issues' },
    options: { q4: ['At 300 K thermal energy exceeds the anisotropy barrier KV, moments flip spontaneously (above blocking temperature)', 'At 300 K the particles melt', 'At 10 K they become superconducting', 'Earth’s field matters only at low temperature'] }
  },
  getParams: () => ({ smp: st.smp, T: st.T }),
  measure: () => ({ smp: L(SMP[st.smp].name), key: st.smp, T: st.T, B: +(st.B + gauss(0.0005)).toFixed(4), M: +readM().toFixed(4) })
});
const DX = () => SMP.X.D;
Object.assign(lab.cfg.questions.find(q => q.id === 'q1'), { check: v => near(v, Ms(DX()), 0.04) });
Object.assign(lab.cfg.questions.find(q => q.id === 'q2'), { check: v => near(v, mu(DX()) / MUB, 0.15) });
Object.assign(lab.cfg.questions.find(q => q.id === 'q3'), { check: v => near(v, DX() - 2 * TDL, 0.10) });

/* ---------- ฉาก 3 มิติ: เครื่อง VSM ---------- */
const S = createScene(lab.stage, { cam: [0.2, 3.2, 8.4], target: [0, 1.4, 0], bg: 0x080b13 });
const Mt = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, metalness: 0.55, roughness: 0.4 }, o));
const floor = new THREE.Mesh(new THREE.BoxGeometry(12, 0.3, 5), Mt(0x1e293b, { metalness: 0.2 })); floor.position.y = -0.15; S.scene.add(floor);
const mkPole = s => { const g = new THREE.Group(); const coil = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 1.2, 1.6, 48), Mt(0xb45309, { metalness: 0.8, roughness: 0.35 })); coil.rotation.z = Math.PI / 2; g.add(coil); const core = new THREE.Mesh(new THREE.CylinderGeometry(0.6, 0.8, 0.8, 48), Mt(0x9ca3af)); core.rotation.z = Math.PI / 2; core.position.x = -s * 1.15; g.add(core); g.position.set(s * 2.2, 1.4, 0); S.scene.add(g); return g; };
mkPole(1); mkPole(-1);
const yoke = new THREE.Mesh(new THREE.BoxGeometry(6.6, 0.5, 1.2), Mt(0x334155)); yoke.position.set(0, 0.25, 0); S.scene.add(yoke);
const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 3, 12), Mt(0xe2e8f0)); S.scene.add(rod);
const sample = new THREE.Mesh(new THREE.SphereGeometry(0.16, 24, 16), Mt(0x1f2937, { roughness: 0.9 })); S.scene.add(sample);
const pick = [-0.45, 0.45].map(x => { const c = new THREE.Mesh(new THREE.TorusGeometry(0.28, 0.06, 12, 36), Mt(0xd97706)); c.rotation.y = Math.PI / 2; c.position.set(x, 1.4, 0); S.scene.add(c); return c; });
// เส้นสนาม
const fieldMat = new THREE.LineBasicMaterial({ color: 0x60a5fa, transparent: true, opacity: 0.5 });
const fieldLines = []; for (let i = -2; i <= 2; i++) for (let j = -1; j <= 1; j++) { const l = new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-0.95, 1.4 + i * 0.18, j * 0.18), new THREE.Vector3(0.95, 1.4 + i * 0.18, j * 0.18)]), fieldMat); S.scene.add(l); fieldLines.push(l); }
// อนุภาคขยายพร้อมลูกศรโมเมนต์ (สุ่มทิศตามความร้อน)
const zoom = new THREE.Group(); zoom.position.set(0, 3.6, -0.5); S.scene.add(zoom);
const NP = 27, arrows = [];
for (let i = 0; i < NP; i++) {
  const p = new THREE.Vector3((i % 9 - 4) * 0.42, Math.floor(i / 9) * 0.42 - 0.42, 0);
  const s = new THREE.Mesh(new THREE.SphereGeometry(0.13, 16, 12), Mt(0x374151)); s.position.copy(p); zoom.add(s);
  const a = new THREE.ArrowHelper(new THREE.Vector3(1, 0, 0), p, 0.32, 0xf87171, 0.1, 0.07); zoom.add(a); arrows.push({ a, v: new THREE.Vector3(Math.random() - 0.5, Math.random() - 0.5, Math.random() - 0.5).normalize() });
}
const inset = document.createElement('div'); inset.className = 'lk-inset';
inset.innerHTML = `<p class="t">${L({ th: 'เส้นโค้ง M–H (สีฟ้า = จุดที่อ่านระหว่างกวาดสนาม)', en: 'M–H curve (cyan = readings during the sweep)' })}</p><canvas id="mh"></canvas>`;
lab.stage.appendChild(inset); const mh = inset.querySelector('#mh');
const sweep = [];
select(lab.ctrl, { id: 'smp', label: { th: 'ตัวอย่าง', en: 'Sample' }, value: st.smp, options: Object.keys(SMP).map(k => ({ value: k, label: SMP[k].name })), onChange: v => { st.smp = v; sweep.length = 0; } });
const Bs = slider(lab.ctrl, { id: 'B', label: { th: 'สนามแม่เหล็ก μ₀H (กระแสแม่เหล็กไฟฟ้า)', en: 'Field μ₀H (electromagnet)' }, min: -1.5, max: 1.5, step: 0.01, value: st.B, unit: 'T', digits: 2, onInput: v => { st.dir = v > st.lastB ? 1 : v < st.lastB ? -1 : st.dir; st.lastB = v; st.B = v; } });
slider(lab.ctrl, { id: 'T', label: { th: 'อุณหภูมิ (ไครโอสแตต)', en: 'Temperature (cryostat)' }, min: 10, max: 350, step: 5, value: st.T, unit: 'K', digits: 0, onInput: v => { st.T = v; sweep.length = 0; } });
const bb = document.createElement('div'); bb.className = 'lk-btnrow'; bb.innerHTML = `<button class="lk-btn alt" id="loop">${L({ th: 'กวาดสนามครบวง ±1.5 T', en: 'Full loop sweep ±1.5 T' })}</button>`; lab.ctrl.appendChild(bb);
let auto = null;
bb.querySelector('#loop').onclick = () => { sweep.length = 0; auto = { t: 0 }; };

let acc = 0;
S.onFrame((dt, t) => {
  if (auto) { auto.t += dt; const ph = auto.t / 9; if (ph >= 1) auto = null; else { const v = ph < 0.25 ? 6 * ph : ph < 0.75 ? 1.5 - 6 * (ph - 0.25) : -1.5 + 6 * (ph - 0.75); Bs.value = +v.toFixed(2); st.dir = (ph < 0.25 || ph >= 0.75) ? 1 : -1; st.lastB = st.B = Bs.value; } }
  rod.position.set(0, 2.9 + 0.06 * Math.sin(t * 40), 0); sample.position.set(0, 1.4 + 0.06 * Math.sin(t * 40), 0);
  fieldMat.opacity = 0.08 + 0.5 * Math.min(1, Math.abs(st.B) / 1.5); fieldMat.color.set(st.B >= 0 ? 0x60a5fa : 0xf472b6);
  const D = SMP[st.smp].D, x = mu(D) * st.B / (KB * st.T), align = Lg(x), jitter = Math.min(1, 1 / (1 + Math.abs(x)));
  arrows.forEach(o => { o.v.add(new THREE.Vector3(gauss(1.5 * jitter * dt * 10), gauss(1.5 * jitter * dt * 10), gauss(1.5 * jitter * dt * 10))).normalize(); const d = o.v.clone().lerp(new THREE.Vector3(Math.sign(st.B) || 1, 0, 0), Math.abs(align)).normalize(); o.a.setDirection(d); });
  zoom.scale.setScalar(0.6 + D / 25);
  acc += dt; if (acc < 0.12) return; acc = 0;
  const m = readM(); sweep.push([st.B, m]); if (sweep.length > 400) sweep.shift();
  const ref = []; for (let b = -1.5; b <= 1.5; b += 0.02) ref.push([b, Mtrue(b, st.T, D, 1)]);
  plot(mh, { series: [{ x: ref.map(p => p[0]), y: ref.map(p => p[1]), color: '#334155', width: 1, label: L({ th: 'แนวทางกวาดขึ้น', en: 'up-sweep guide' }) }, { type: 'scatter', x: sweep.map(p => p[0]), y: sweep.map(p => p[1]), color: '#22d3ee', r: 2 }], xLabel: 'μ₀H (T)', yLabel: 'M (emu/g)', xRange: [-1.6, 1.6], yRange: [-Ms(D) * 1.1, Ms(D) * 1.1] });
  const tb = TB(D);
  lab.readout('VSM', { [L({ th: 'ตัวอย่าง', en: 'Sample' })]: L(SMP[st.smp].name), 'μ₀H': `${st.B.toFixed(3)} T`, 'T': `${st.T} K`, 'M': `${m.toFixed(3)} emu/g`,
    [L({ th: 'สถานะ', en: 'State' })]: st.smp === 'X' ? '—' : st.T > tb ? L({ th: `ซูเปอร์พาราแมกเนติก (T_B ≈ ${tb.toFixed(0)} K)`, en: `superparamagnetic (T_B ≈ ${tb.toFixed(0)} K)` }) : L({ th: `บล็อก (T_B ≈ ${tb.toFixed(0)} K)`, en: `blocked (T_B ≈ ${tb.toFixed(0)} K)` }) });
});
