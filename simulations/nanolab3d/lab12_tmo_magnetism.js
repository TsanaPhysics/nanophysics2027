import { LabKit, createScene, slider, select, gauss, fmt, near, plot, toast, L, THREE } from './labkit.js';

/* LAB 12 ห้องปฏิบัติการคำนวณ: โมเมนต์แม่เหล็กของ MnO และ NiO ด้วยวิธี LSDA+U
   ต่อยอดจากงานวิจัยของผู้สอน: Thassana & Techitdheera (2010, IEEE INEC; 2012, Appl. Mech. Mater. 110–116, 492–496)
   หมายเหตุ: นี่คือ "แบบจำลองตัวแทน" (surrogate) ที่ปรับให้แนวโน้มสอดคล้องกับผลการคำนวณ LSDA+U ที่ตีพิมพ์
   ไม่ได้แก้สมการ Kohn–Sham จริง ใช้เพื่อฝึกออกแบบการคำนวณ เก็บข้อมูล และวิเคราะห์แนวโน้ม */
const OX = {
  MnO: { name: 'MnO (Mn²⁺ 3d⁵)', a0: 4.445, ion: 0xa855f7, exp: '4.58–4.79 μB',
    ms: (U, J, x) => (4.30 + 0.040 * U + 0.10 * J) * (1 - 0.15 * x - 0.5 * x * x), ml: () => 0.0, gap: (U, J, x) => Math.max(0, 0.9 + 0.42 * U + 0.3 * J - 4 * x) },
  NiO: { name: 'NiO (Ni²⁺ 3d⁸)', a0: 4.177, ion: 0x22c55e, exp: '1.77–1.90 μB (spin+orbital)',
    ms: (U, J, x) => (1.15 + 0.55 * (1 - Math.exp(-U / 3.5)) + 0.03 * J) * (1 - 0.35 * x - 0.8 * x * x), ml: (U, J, x) => (0.05 + 0.04 * U) * (1 - x), gap: (U, J, x) => Math.max(0, 0.4 + 0.5 * U + 0.2 * J - 5 * x) }
};
const st = { ox: 'MnO', U: 5, J: 0.9, x: 0, conv: 1, it: 0, hist: [] };
const truth = (o = st.ox, U = st.U, J = st.J, x = st.x) => ({ ms: OX[o].ms(U, J, x), ml: OX[o].ml(U, J, x), gap: OX[o].gap(U, J, x) });

const lab = new LabKit({
  id: 'lab12_tmo_magnetism', tag: 'LAB 12', week: 6, clo: 'CLO 2', minRows: 8,
  title: 'ห้องปฏิบัติการคำนวณ: โมเมนต์แม่เหล็กของ MnO และ NiO ด้วย LSDA+U (จากงานวิจัยของผู้สอน)',
  intro: `
    <h4>ที่มา</h4>
    <p>ผู้สอนคำนวณโมเมนต์แม่เหล็กของออกไซด์โลหะทรานซิชัน MnO และ NiO ด้วยวิธี LSDA+U (FP-LMTO) และพบว่าโมเมนต์แม่เหล็กสปินเพิ่มขึ้นตามพลังงานคูลอมบ์ U และพลังงานแลกเปลี่ยน J ส่วนการบีบอัดปริมาตรทำให้โมเมนต์ลดลง ออกไซด์กลุ่มนี้เป็นวัสดุสำคัญของอนุภาคนาโนแม่เหล็ก เซนเซอร์ และ exchange bias</p>
    <h4>วัตถุประสงค์</h4>
    <ol><li>ออกแบบชุดการคำนวณโดยเปลี่ยน U ทีละค่าที่ J คงที่ และบันทึกโมเมนต์แม่เหล็กหลังการคำนวณลู่เข้า</li>
    <li>หาความชัน dM/dU และค่า U ที่ทำให้ผลคำนวณตรงกับการทดลอง</li>
    <li>อธิบายว่าทำไม LSDA อย่างเดียวให้โมเมนต์และช่องว่างพลังงานต่ำกว่าการทดลอง และผลของการบีบอัดปริมาตร (เทียบความเครียดในผลึกนาโน)</li></ol>
    <h4>ทฤษฎีย่อ</h4>
    <div class="lk-eq">E(LSDA+U) = E(LSDA) + (U − J)/2 · Σσ Tr[nσ − nσnσ]</div>
    <p>เทอม U ลงโทษการครอบครองวงโคจร d แบบเศษส่วน ทำให้อิเล็กตรอน d อยู่เฉพาะที่มากขึ้น แถบพลังงานแยกกว้างขึ้น โมเมนต์สปินเพิ่มขึ้น และเกิดช่องว่างแถบพลังงานแบบมอตต์–ฮับบาร์ด</p>
    <h4>ขั้นตอน</h4>
    <ol><li>เลือก MnO ตั้ง J = 0.9 eV และ ΔV/V₀ = 0 กด "รันการคำนวณ" รอให้ลู่เข้า แล้วบันทึกค่า</li>
    <li>เปลี่ยน U จาก 0 ถึง 8 eV อย่างน้อย 6 ค่า (บันทึกทุกค่า)</li>
    <li>เลือก NiO ที่ U = 6.26 eV, J = 0.9 eV บันทึกโมเมนต์สปินและออร์บิทัล แล้วลองบีบอัดปริมาตร 0–20%</li></ol>`,
  refs: [
    { text: 'Thassana, C., Techitdheera, W. (2010). The Coulomb interaction and volume compress effect on spin and orbital moment of NiO. 3rd IEEE International Nanoelectronics Conference (INEC 2010).', doi: '10.1109/INEC.2010.5425146' },
    { text: 'Thassana, C., Techitdheera, W. (2012). Coulomb and exchange interaction effect on magnetic properties of MnO. Applied Mechanics and Materials 110–116, 492–496.', doi: '10.4028/www.scientific.net/AMM.110-116.492' },
    { text: 'Anisimov, V. I., Zaanen, J., Andersen, O. K. (1991). Band theory and Mott insulators: Hubbard U instead of Stoner I. Phys. Rev. B 44, 943–954.', doi: '10.1103/PhysRevB.44.943' },
    { text: 'Kwon, S. K., Min, B. I. (2000). Unquenched large orbital magnetic moment in NiO. arXiv:cond-mat/0003371. https://arxiv.org/abs/cond-mat/0003371' }
  ],
  modelNote: { th: 'แบบจำลองตัวแทนเชิงประมาณ ไม่ได้คำนวณ DFT จริง ปรับให้ได้ค่าใกล้เคียงผลตีพิมพ์: MnO (LSDA ≈ 4.3 μB เพิ่มตาม U และ J), NiO (LSDA ≈ 1.15 μB, LSDA+U ที่ U ≈ 6.3 eV ได้สปิน ≈ 1.6 μB และออร์บิทัล ≈ 0.3 μB) ค่าตัวเลขรายละเอียดของงานวิจัยต้นฉบับให้ดูจากบทความ', en: 'Surrogate model, not a real DFT calculation; tuned to published trends: MnO (LSDA ≈ 4.3 μB, rising with U and J), NiO (LSDA ≈ 1.15 μB; LSDA+U at U ≈ 6.3 eV gives spin ≈ 1.6 μB, orbital ≈ 0.3 μB). See the original papers for exact values.' },
  predict: { text: { th: 'เมื่อเพิ่มพลังงานคูลอมบ์ U ในการคำนวณ LSDA+U ของ MnO โมเมนต์แม่เหล็กสปินของ Mn จะเปลี่ยนอย่างไร', en: 'Increasing the Coulomb energy U in LSDA+U for MnO, how will the Mn spin moment change?' },
    options: [{ th: 'เพิ่มขึ้น เพราะอิเล็กตรอน d อยู่เฉพาะที่มากขึ้น', en: 'Increases, d electrons become more localised' }, { th: 'ลดลง เพราะอิเล็กตรอนกระจายตัว', en: 'Decreases, electrons delocalise' }, { th: 'ไม่เปลี่ยน', en: 'No change' }, { th: 'กลายเป็นศูนย์', en: 'Becomes zero' }] },
  columns: [
    { key: 'ox', label: 'ออกไซด์' }, { key: 'U', label: 'U', unit: 'eV', digits: 2 }, { key: 'J', label: 'J', unit: 'eV', digits: 2 },
    { key: 'x', label: 'ΔV/V₀', unit: '%', digits: 1 }, { key: 'a', label: 'ค่าคงที่แลตทิซ a', unit: 'Å', digits: 3 },
    { key: 'ms', label: 'โมเมนต์สปิน Ms', unit: 'μB', digits: 3 }, { key: 'ml', label: 'โมเมนต์ออร์บิทัล ML', unit: 'μB', digits: 3 }, { key: 'gap', label: 'ช่องว่างแถบ Eg', unit: 'eV', digits: 2 }
  ],
  plots: [
    { id: 'msU', label: { th: 'Ms กับ U (ออกไซด์เดียว J และ ΔV คงที่) → dM/dU', en: 'Ms vs U (one oxide, fixed J and ΔV) → dM/dU' }, x: r => r.U, y: r => r.ms, xLabel: 'U (eV)', yLabel: 'Ms (μB)',
      fitText: f => ({ th: `dMs/dU ≈ ${fmt(f.slope, 4)} μB/eV • Ms(LSDA, U=0) ≈ ${fmt(f.intercept, 3)} μB`, en: `dMs/dU ≈ ${fmt(f.slope, 4)} μB/eV • Ms(U=0) ≈ ${fmt(f.intercept, 3)} μB` }),
      hint: rows => new Set(rows.map(r => `${r.ox}|${r.J}|${r.x}`)).size > 1 ? { th: 'มีข้อมูลต่างออกไซด์ ต่าง J หรือต่าง ΔV ปนกัน ให้วิเคราะห์ทีละชุด', en: 'Mixed oxide/J/ΔV; analyse one set at a time' } : null },
    { id: 'msV', label: { th: 'Ms กับการบีบอัดปริมาตร ΔV/V₀', en: 'Ms vs volume compression ΔV/V₀' }, x: r => r.x, y: r => r.ms, xLabel: 'ΔV/V₀ (%)', yLabel: 'Ms (μB)', fit: false },
    { id: 'gapU', label: { th: 'ช่องว่างแถบ Eg กับ U', en: 'Band gap vs U' }, x: r => r.U, y: r => r.gap, xLabel: 'U (eV)', yLabel: 'Eg (eV)' }
  ],
  questions: [
    { id: 'q1', text: 'ความชัน dMs/dU ของ MnO ที่ J = 0.9 eV, ΔV/V₀ = 0', unit: 'μB/eV', check: v => near(v, 0.040, 0.15) },
    { id: 'q2', text: 'ค่า U ที่ทำให้ Ms ของ MnO เท่ากับค่าทดลอง 4.58 μB (J = 0.9 eV)', unit: 'eV', check: v => near(v, (4.58 - 4.39) / 0.040, 0.12) },
    { id: 'q3', text: 'โมเมนต์แม่เหล็กรวม (สปิน + ออร์บิทัล) ของ NiO ที่ U = 6.26 eV, J = 0.9 eV, ΔV/V₀ = 0', unit: 'μB', check: v => near(v, OX.NiO.ms(6.26, 0.9, 0) + OX.NiO.ml(6.26, 0.9, 0), 0.05) },
    { id: 'q4', type: 'choice', text: 'เหตุใด LSDA (U = 0) จึงให้โมเมนต์แม่เหล็กและช่องว่างแถบพลังงานของ MnO/NiO ต่ำกว่าการทดลอง', options: ['LSDA มีความผิดพลาดจากอันตรกิริยากับตนเอง (self-interaction) และไม่รวมแรงผลักคูลอมบ์ในตำแหน่งเดียวกันของอิเล็กตรอน d ทำให้อิเล็กตรอน d กระจายตัวเกินจริง', 'LSDA ไม่คิดนิวเคลียส', 'เพราะอุณหภูมิในการคำนวณสูงเกินไป', 'เพราะออกซิเจนเป็นแม่เหล็ก'], correct: 0 },
    { id: 'q5', type: 'text', text: 'เชื่อมโยงผลของการบีบอัดปริมาตรกับอนุภาคนาโน NiO หรือ MnO (เช่น ความเครียดที่ผิว แลตทิซหด/ขยาย exchange bias) และเสนอการนำไปใช้ 1 ตัวอย่าง', keywords: ['ความเครียด', 'แลตทิซ', 'ผิว', 'อนุภาคนาโน', 'โมเมนต์', 'exchange bias', 'เซนเซอร์', 'แม่เหล็ก'] }
  ],
  en: {
    title: 'Computational lab: magnetic moments of MnO and NiO with LSDA+U (from the instructor’s research)',
    intro: `<h4>Background</h4><p>The instructor computed MnO and NiO moments with LSDA+U (FP-LMTO): the spin moment rises with Coulomb U and exchange J, and falls under volume compression.</p>
      <h4>Objectives</h4><ol><li>Design a series of runs varying U at fixed J; record converged moments.</li><li>Find dMs/dU and the U that matches experiment.</li><li>Explain why LSDA underestimates moments and gaps, and the effect of compression (cf. strain in nanocrystals).</li></ol>
      <h4>Theory</h4><div class="lk-eq">E(LSDA+U) = E(LSDA) + (U − J)/2 · Σσ Tr[nσ − nσnσ]</div>
      <h4>Procedure</h4><ol><li>MnO, J = 0.9 eV, ΔV/V₀ = 0; run, wait for convergence, record.</li><li>Vary U from 0 to 8 eV (≥ 6 values).</li><li>NiO at U = 6.26 eV; record spin and orbital moments; try 0–20% compression.</li></ol>`,
    columns: { ox: 'Oxide', U: 'U', J: 'J', x: 'ΔV/V₀', a: 'Lattice constant a', ms: 'Spin moment Ms', ml: 'Orbital moment ML', gap: 'Band gap Eg' },
    questions: { q1: 'Slope dMs/dU of MnO at J = 0.9 eV, ΔV/V₀ = 0', q2: 'U giving MnO Ms equal to the experimental 4.58 μB (J = 0.9 eV)', q3: 'Total moment (spin + orbital) of NiO at U = 6.26 eV, J = 0.9 eV, ΔV/V₀ = 0', q4: 'Why does LSDA (U = 0) underestimate the moments and gaps of MnO/NiO?', q5: 'Relate volume compression to NiO/MnO nanoparticles (surface strain, lattice contraction, exchange bias) and propose one application' },
    options: { q4: ['LSDA suffers self-interaction error and lacks on-site Coulomb repulsion between d electrons, over-delocalising them', 'LSDA ignores nuclei', 'The temperature is too high', 'Oxygen is magnetic'] }
  },
  getParams: () => ({ ox: st.ox, U: st.U, J: st.J, x: st.x }),
  canRecord: () => { if (st.conv > 1e-5) { toast(L({ th: 'การคำนวณยังไม่ลู่เข้า กด "รันการคำนวณ" แล้วรอให้ค่าคลาดเคลื่อนต่ำกว่า 10⁻⁵', en: 'Not converged yet: run and wait until the error is below 1e-5' })); return false; } return true; },
  measure: () => {
    const t = truth(), a = OX[st.ox].a0 * Math.cbrt(1 - st.x);
    return { ox: st.ox, U: st.U, J: st.J, x: +(100 * st.x).toFixed(1), a: +a.toFixed(4), ms: +(t.ms + gauss(0.0015)).toFixed(4), ml: +(t.ml + gauss(0.0008)).toFixed(4), gap: +(t.gap + gauss(0.01)).toFixed(3) };
  }
});

/* ---------- ฉาก 3 มิติ: ผลึกเกลือหิน (rock-salt) แบบแอนติเฟอร์โรแมกเนติก AFM-II ---------- */
const S = createScene(lab.stage, { cam: [4.6, 3.3, 5.4], target: [0, 0, 0], bg: 0x070912 });
const N = 2, cells = [], arrows = [];
const ionMat = new THREE.MeshStandardMaterial({ color: OX.MnO.ion, metalness: 0.3, roughness: 0.35, emissive: OX.MnO.ion, emissiveIntensity: 0.15 });
const oMat = new THREE.MeshStandardMaterial({ color: 0xef4444, metalness: 0.1, roughness: 0.5 });
const lat = new THREE.Group(); S.scene.add(lat);
for (let i = -N; i <= N; i++) for (let j = -N; j <= N; j++) for (let k = -N; k <= N; k++) {
  const metal = (i + j + k) % 2 === 0;
  const m = new THREE.Mesh(new THREE.SphereGeometry(metal ? 0.2 : 0.13, 16, 12), metal ? ionMat : oMat);
  m.userData = { i, j, k }; lat.add(m); cells.push(m);
  if (metal) { const up = ((i + j + k) / 2) % 2 === 0; const a = new THREE.ArrowHelper(new THREE.Vector3(1, 1, 1).normalize().multiplyScalar(up ? 1 : -1), new THREE.Vector3(), 0.6, up ? 0x38bdf8 : 0xf472b6, 0.16, 0.1); a.userData = { i, j, k, up }; lat.add(a); arrows.push(a); }
}
const box = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(1, 1, 1)), new THREE.LineBasicMaterial({ color: 0x334155 })); lat.add(box);
const inset = document.createElement('div'); inset.className = 'lk-inset';
inset.innerHTML = `<p class="t">${L({ th: 'ความหนาแน่นสถานะ d แบบแยกสปิน (เชิงคุณภาพ) และการลู่เข้าของการคำนวณ', en: 'Schematic spin-resolved d DOS and SCF convergence' })}</p><canvas id="dos"></canvas>`;
lab.stage.appendChild(inset); const dos = inset.querySelector('#dos');
const reset = () => { st.conv = 1; st.it = 0; st.hist = []; };
select(lab.ctrl, { id: 'ox', label: { th: 'ออกไซด์โลหะทรานซิชัน', en: 'Transition-metal oxide' }, value: st.ox, options: Object.keys(OX).map(k => ({ value: k, label: OX[k].name })), onChange: v => { st.ox = v; ionMat.color.set(OX[v].ion); ionMat.emissive.set(OX[v].ion); reset(); } });
slider(lab.ctrl, { id: 'U', label: { th: 'พลังงานคูลอมบ์ U', en: 'Coulomb U' }, min: 0, max: 10, step: 0.01, value: st.U, unit: 'eV', digits: 2, onInput: v => { st.U = v; reset(); } });
slider(lab.ctrl, { id: 'J', label: { th: 'พลังงานแลกเปลี่ยน J', en: 'Exchange J' }, min: 0, max: 1.2, step: 0.05, value: st.J, unit: 'eV', digits: 2, onInput: v => { st.J = v; reset(); } });
slider(lab.ctrl, { id: 'xv', label: { th: 'การบีบอัดปริมาตร ΔV/V₀', en: 'Volume compression ΔV/V₀' }, min: 0, max: 30, step: 1, value: 0, unit: '%', digits: 0, onInput: v => { st.x = v / 100; reset(); } });
const bb = document.createElement('div'); bb.className = 'lk-btnrow'; bb.innerHTML = `<button class="lk-btn" id="run">${L({ th: '▶ รันการคำนวณ (SCF)', en: '▶ Run SCF' })}</button>`; lab.ctrl.appendChild(bb);
let running = false; bb.querySelector('#run').onclick = () => { reset(); running = true; };

let acc = 0;
S.onFrame((dt, t) => {
  const tr = truth(), sc = Math.cbrt(1 - st.x) * 0.62;
  cells.forEach(m => m.position.set(m.userData.i * sc, m.userData.j * sc, m.userData.k * sc));
  arrows.forEach(a => { a.position.set(a.userData.i * sc, a.userData.j * sc, a.userData.k * sc); const len = 0.12 + 0.13 * (tr.ms + tr.ml) * (st.conv < 1e-3 ? 1 : 0.4 + 0.6 * Math.abs(Math.sin(t * 6 + a.userData.i))); a.setLength(len, 0.14, 0.09); });
  box.scale.setScalar(sc * 2); lat.rotation.y += dt * 0.08;
  if (running) { st.it++; st.conv = Math.max(1e-7, st.conv * (0.55 + 0.1 * Math.random())); st.hist.push(Math.log10(st.conv)); if (st.conv < 1e-6) { running = false; toast(L({ th: `ลู่เข้าใน ${st.it} รอบ`, en: `Converged in ${st.it} iterations` })); } }
  acc += dt; if (acc < 0.1) return; acc = 0;
  const E = [], up = [], dn = []; const D = 1 + 0.35 * tr.ms + 0.5 * st.U;     // การแยกระดับสปินขึ้น–ลงเชิงคุณภาพ
  for (let e = -8; e <= 6; e += 0.05) { E.push(e); up.push(Math.exp(-((e + D / 2) ** 2) / 0.6) + 0.3 * Math.exp(-((e + 4) ** 2) / 2)); dn.push(-(Math.exp(-((e - D / 2) ** 2) / 0.6) + 0.3 * Math.exp(-((e + 4) ** 2) / 2))); }
  plot(dos, { series: [{ x: E, y: up, color: '#38bdf8', label: L({ th: 'สปินขึ้น', en: 'spin ↑' }) }, { x: E, y: dn, color: '#f472b6', label: L({ th: 'สปินลง', en: 'spin ↓' }) }, { x: [0, 0], y: [-1.3, 1.3], color: '#94a3b8', dash: [4, 4], label: 'E_F' }], xLabel: 'E − E_F (eV)', yLabel: 'DOS', xRange: [-8, 6], yRange: [-1.4, 1.4] });
  const done = st.conv < 1e-5;
  lab.readout('LSDA+U (FP-LMTO*)', { [L({ th: 'ออกไซด์', en: 'Oxide' })]: OX[st.ox].name, 'U / J': `${st.U.toFixed(2)} / ${st.J.toFixed(2)} eV`, 'a': `${(OX[st.ox].a0 * Math.cbrt(1 - st.x)).toFixed(3)} Å`,
    [L({ th: 'รอบ / ค่าคลาดเคลื่อน', en: 'iter / error' })]: `${st.it} / ${st.conv.toExponential(1)}`,
    'Ms': done ? `${tr.ms.toFixed(3)} μB` : '…', 'ML': done ? `${tr.ml.toFixed(3)} μB` : '…', 'Eg': done ? `${tr.gap.toFixed(2)} eV` : '…',
    [L({ th: 'การทดลอง', en: 'Experiment' })]: OX[st.ox].exp });
});
