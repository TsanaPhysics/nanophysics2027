import { LabKit, createScene, slider, select, gauss, fmt, near, LOW_POWER, THREE } from './labkit.js';

/* วัสดุ: ค่าคงที่แลตทิซ fcc (nm), ความหนาแน่น (g/cm³), จุดหลอมเหลวก้อนใหญ่ (K), β ของแบบจำลองกิบส์–ทอมสันอย่างง่าย (nm) */
const MAT = {
  Au: { name: 'ทองคำ (Au)', a: 0.4078, rho: 19.32, Tb: 1337, beta: 0.95, core: 0xf5c542 },
  Ag: { name: 'เงิน (Ag)', a: 0.4086, rho: 10.49, Tb: 1235, beta: 0.90, core: 0xd7dde8 },
  Cu: { name: 'ทองแดง (Cu)', a: 0.3615, rho: 8.96, Tb: 1358, beta: 0.80, core: 0xd9824a }
};
const NB = [[1,1,0],[1,-1,0],[-1,1,0],[-1,-1,0],[1,0,1],[1,0,-1],[-1,0,1],[-1,0,-1],[0,1,1],[0,1,-1],[0,-1,1],[0,-1,-1]];
const st = { mat: 'Au', shape: 'sphere', d: 3.0, cut: false };

/** สร้างอนุภาค fcc จริงในพิกัดจำนวนเต็ม (หน่วย a/2) แล้วนับอะตอมผิวจากเลขโคออร์ดิเนชัน < 12 */
function buildParticle(matKey, shape, d) {
  const m = MAT[matKey], h = m.a / 2;
  const atoms = [], set = new Set();
  const key = (i, j, k) => (i + 512) * 1048576 + (j + 512) * 1024 + (k + 512);
  let edge = d;
  if (shape === 'cube') {
    const n = Math.max(1, Math.round(d / m.a)); edge = n * m.a; const M = 2 * n;
    for (let i = 0; i <= M; i++) for (let j = 0; j <= M; j++) for (let k = 0; k <= M; k++)
      if ((i + j + k) % 2 === 0) { atoms.push([i - n, j - n, k - n]); set.add(key(i - n, j - n, k - n)); }
  } else {
    const R = d / 2 / h, Ri = Math.ceil(R);
    for (let i = -Ri; i <= Ri; i++) for (let j = -Ri; j <= Ri; j++) for (let k = -Ri; k <= Ri; k++)
      if (((i + j + k) % 2 + 2) % 2 === 0 && i * i + j * j + k * k <= R * R) { atoms.push([i, j, k]); set.add(key(i, j, k)); }
  }
  let ns = 0; const surf = new Uint8Array(atoms.length);
  atoms.forEach((p, idx) => {
    let c = 0; for (const v of NB) if (set.has(key(p[0] + v[0], p[1] + v[1], p[2] + v[2]))) c++;
    if (c < 12) { surf[idx] = 1; ns++; }
  });
  return { atoms, surf, N: atoms.length, Ns: ns, size: edge, h };
}
function trueFraction(matKey, shape, d) { const p = buildParticle(matKey, shape, d); return p.Ns / p.N; }

const lab = new LabKit({
  id: 'lab01_sv_ratio', tag: 'LAB 01', week: 1, clo: 'CLO 1', minRows: 6,
  title: 'อัตราส่วนพื้นที่ผิวต่อปริมาตร อะตอมที่ผิว และจุดหลอมเหลวของอนุภาคนาโน',
  intro: `
    <h4>วัตถุประสงค์</h4>
    <ol><li>หาความสัมพันธ์ระหว่างขนาดอนุภาคกับอัตราส่วนพื้นที่ผิวต่อปริมาตร (S/V) และสัดส่วนอะตอมที่ผิว</li>
    <li>หาความหนาแน่นของวัสดุจากพื้นที่ผิวจำเพาะ (BET) และหาจุดหลอมเหลวก้อนใหญ่จากกราฟ</li>
    <li>อธิบายเหตุที่อนุภาคนาโนมีสมบัติต่างจากวัสดุก้อนใหญ่</li></ol>
    <h4>ทฤษฎีย่อ</h4>
    <div class="lk-eq">ทรงกลม: S/V = 3/r = 6/d &nbsp;•&nbsp; ลูกบาศก์: S/V = 6/L</div>
    <div class="lk-eq">พื้นที่ผิวจำเพาะ SSA = 6/(ρd) → SSA[m²/g] = 6000 /(ρ[g/cm³]·d[nm])</div>
    <div class="lk-eq">กิบส์–ทอมสัน: T<sub>m</sub>(d) = T<sub>b</sub>(1 − β/d)</div>
    <p>แบบจำลองสร้างอนุภาคจากโครงผลึก fcc จริงทีละอะตอม อะตอมที่มีเพื่อนบ้านใกล้สุดน้อยกว่า 12 ตัวถือเป็นอะตอมผิว (สีแดง) ค่าพื้นที่ผิวจำเพาะวัดด้วยเครื่อง BET และจุดหลอมเหลววัดด้วย DSC ซึ่งมีความคลาดเคลื่อนของเครื่องมือ</p>
    <h4>ขั้นตอน</h4>
    <ol><li>เลือกวัสดุและรูปทรง</li><li>ปรับขนาด d จาก 1.5 ถึง 6 nm อย่างน้อย 6 ค่า กด “บันทึกค่าการวัด” ทุกครั้ง</li>
    <li>เปิดแท็บกราฟ ดูความชัน จุดตัดแกน และ R² ของแต่ละกราฟ</li><li>ตอบคำถามแล้วส่งผล</li></ol>`,
  refs: [
    { text: 'Buffat, Ph., Borel, J.-P. (1976). Size effect on the melting temperature of gold particles. Phys. Rev. A 13, 2287.', doi: '10.1103/PhysRevA.13.2287' },
    { text: 'Roduner, E. (2006). Size matters: why nanomaterials are different. Chem. Soc. Rev. 35, 583–592.', doi: '10.1039/b502142c' }
  ],
  modelNote: { th: 'จำนวนอะตอมผิวนับจากโครงผลึก fcc จริง ส่วน β ของแบบจำลองกิบส์–ทอมสันเป็นค่าประมาณเพื่อการสอน (Au ≈ 0.95 nm) ข้อมูลจริงของ Buffat–Borel มีความไม่แน่นอนสูงที่ขนาดต่ำกว่า 3 nm', en: 'Surface atoms are counted on a real fcc lattice. β in the Gibbs–Thomson model is a teaching estimate (Au ≈ 0.95 nm); real data (Buffat–Borel) are uncertain below 3 nm.' },
  predict: { text: { th: 'ถ้าอนุภาคทองคำเล็กลงจาก 6 nm เป็น 2 nm จุดหลอมเหลวจะเปลี่ยนอย่างไร', en: 'If a gold particle shrinks from 6 nm to 2 nm, how will its melting point change?' },
    options: [{ th: 'ลดลงอย่างชัดเจน', en: 'Decrease markedly' }, { th: 'แทบไม่เปลี่ยน', en: 'Hardly change' }, { th: 'เพิ่มขึ้น', en: 'Increase' }, { th: 'ลดลงแล้วเพิ่มขึ้น', en: 'Decrease then increase' }] },
  en: {
    title: 'Surface-to-volume ratio, surface atoms and melting point of nanoparticles',
    intro: `<h4>Objectives</h4><ol><li>Relate particle size to S/V and to the fraction of surface atoms.</li><li>Determine density from BET specific surface area and the bulk melting point from a graph.</li><li>Explain why nanoparticles differ from bulk.</li></ol>
      <h4>Theory</h4><div class="lk-eq">Sphere: S/V = 3/r = 6/d • Cube: S/V = 6/L</div><div class="lk-eq">SSA[m²/g] = 6000/(ρ[g/cm³]·d[nm])</div><div class="lk-eq">Gibbs–Thomson: Tm(d) = Tb(1 − β/d)</div>
      <h4>Procedure</h4><ol><li>Choose material and shape.</li><li>Vary d from 1.5 to 6 nm (≥ 6 values) and record each.</li><li>Use the graph tab for slope, intercept and R².</li><li>Answer and submit.</li></ol>`,
    columns: { d: 'Size d', N: 'Total atoms', Ns: 'Surface atoms', F: 'Surface fraction' },
    plots: { tm: 'Tm vs 1/d → Tb and β', ssa: 'SSA vs 1/d → density', f: 'Surface fraction vs 1/d' },
    questions: { q1: 'Bulk melting point Tb from the Tm vs 1/d graph', q2: 'Constant β of this material', q3: 'Density from the slope of SSA vs 1/d', q4: 'Percentage of surface atoms in a 2.0 nm particle (selected shape)', q5: 'Explain why nanoparticles melt at lower temperature and are more reactive, citing your numbers', q6: 'Give one agricultural or environmental application of high S/V with a physical reason' }
  },
  columns: [
    { key: 'd', label: 'ขนาด d', unit: 'nm', digits: 2 },
    { key: 'N', label: 'อะตอมทั้งหมด', digits: 0 },
    { key: 'Ns', label: 'อะตอมผิว', digits: 0 },
    { key: 'F', label: 'สัดส่วนผิว', digits: 3 },
    { key: 'SV', label: 'S/V', unit: 'nm⁻¹', digits: 3 },
    { key: 'SSA', label: 'SSA (BET)', unit: 'm²/g', digits: 1 },
    { key: 'Tm', label: 'Tm (DSC)', unit: 'K', digits: 0 }
  ],
  plots: [
    { id: 'tm', label: 'Tm กับ 1/d → หา Tb และ β', x: r => 1 / r.d, y: r => r.Tm, xLabel: '1/d (nm⁻¹)', yLabel: 'Tm (K)', fitText: f => `T<sub>b</sub> ≈ ${fmt(f.intercept, 0)} K • β = −ความชัน/T<sub>b</sub> ≈ ${fmt(-f.slope / f.intercept, 3)} nm` },
    { id: 'ssa', label: 'SSA กับ 1/d → หาความหนาแน่น', x: r => 1 / r.d, y: r => r.SSA, xLabel: '1/d (nm⁻¹)', yLabel: 'SSA (m²/g)', fitText: f => `ρ = 6000/ความชัน ≈ ${fmt(6000 / f.slope, 2)} g/cm³` },
    { id: 'f', label: 'สัดส่วนอะตอมผิวกับ 1/d', x: r => 1 / r.d, y: r => r.F, xLabel: '1/d (nm⁻¹)', yLabel: 'Ns/N', note: 'สังเกต: ที่ขนาดเล็กมาก ความสัมพันธ์เริ่มไม่เป็นเชิงเส้น เพราะอะตอมเกือบทั้งหมดอยู่ที่ผิว' }
  ],
  questions: [
    { id: 'q1', text: 'จากกราฟ Tm กับ 1/d จุดหลอมเหลวของวัสดุก้อนใหญ่ (T<sub>b</sub>) มีค่าเท่าใด', unit: 'K', check: v => near(v, MAT[st.mat].Tb, 0.03) },
    { id: 'q2', text: 'ค่าคงที่ β ของวัสดุนี้มีค่าเท่าใด', unit: 'nm', check: v => near(v, MAT[st.mat].beta, 0.12) },
    { id: 'q3', text: 'ความหนาแน่นของวัสดุที่คำนวณจากความชันของกราฟ SSA กับ 1/d', unit: 'g/cm³', check: v => near(v, MAT[st.mat].rho, 0.06) },
    { id: 'q4', text: 'อนุภาคขนาด 2.0 nm ของวัสดุนี้ (รูปทรงที่เลือก) มีอะตอมอยู่ที่ผิวกี่เปอร์เซ็นต์', unit: '%', check: v => near(v, 100 * trueFraction(st.mat, st.shape, 2.0), 0.12) },
    { id: 'q5', type: 'text', text: 'อธิบายว่าเหตุใดอนุภาคนาโนจึงมีจุดหลอมเหลวต่ำลงและว่องไวต่อปฏิกิริยามากขึ้น โดยอ้างอิงตัวเลขจากการทดลอง', keywords: ['ผิว', 'พันธะ', 'พลังงาน', 'อะตอม', 'S/V'] },
    { id: 'q6', type: 'text', text: 'ยกตัวอย่างการประยุกต์ใช้ S/V สูงของอนุภาคนาโนในด้านการเกษตรหรือสิ่งแวดล้อม 1 ตัวอย่าง พร้อมเหตุผลเชิงฟิสิกส์', keywords: ['ปุ๋ย', 'ตัวเร่ง', 'ดูดซับ', 'ปลดปล่อย', 'ผิว'] }
  ],
  getParams: () => ({ ...st }),
  measure: () => {
    const p = cur; const m = MAT[st.mat];
    const d = p.size;
    return {
      d: +d.toFixed(3), N: p.N, Ns: p.Ns, F: +(p.Ns / p.N).toFixed(4), SV: +(6 / d).toFixed(4),
      SSA: +((6000 / (m.rho * d)) * (1 + gauss(0.025))).toFixed(2),
      Tm: Math.round(m.Tb * (1 - m.beta / d) + gauss(9))
    };
  }
});

/* ---------- ฉาก 3 มิติ ---------- */
const S = createScene(lab.stage, { cam: [5.5, 3.6, 6.5], bg: 0x070b16 });
const grid = new THREE.GridHelper(12, 24, 0x1d2b4d, 0x121c33); grid.position.y = -3.5; S.scene.add(grid);
const atomGeo = LOW_POWER ? new THREE.SphereGeometry(1, 6, 4) : new THREE.SphereGeometry(1, 12, 8);
let mesh = null, cur = null, ruler = null, label = null;
const shell = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), new THREE.MeshBasicMaterial({ color: 0x38bdf8, wireframe: true, transparent: true, opacity: 0.12 }));
S.scene.add(shell);

function makeLabel(text) {
  const c = document.createElement('canvas'); c.width = 256; c.height = 64; const g = c.getContext('2d');
  g.font = 'bold 34px JetBrains Mono, monospace'; g.fillStyle = '#7dd3fc'; g.textAlign = 'center'; g.fillText(text, 128, 44);
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true })); sp.scale.set(1.6, 0.4, 1); return sp;
}
function rebuild() {
  cur = buildParticle(st.mat, st.shape, st.d);
  const m = MAT[st.mat], h = cur.h, rAtom = m.a / (2 * Math.SQRT2) * 0.98;
  if (mesh) { S.scene.remove(mesh); mesh.dispose(); }
  const show = cur.atoms.map((p, i) => i).filter(i => !st.cut || cur.atoms[i][2] <= 0);
  mesh = new THREE.InstancedMesh(atomGeo, new THREE.MeshStandardMaterial({ metalness: 0.55, roughness: 0.32 }), show.length);
  const M = new THREE.Matrix4(), col = new THREE.Color(), cs = new THREE.Color(0xef4444), cc = new THREE.Color(m.core);
  show.forEach((i, k) => {
    const p = cur.atoms[i];
    M.makeScale(rAtom, rAtom, rAtom).setPosition(p[0] * h, p[1] * h, p[2] * h); mesh.setMatrixAt(k, M);
    mesh.setColorAt(k, cur.surf[i] ? cs : cc);
  });
  S.scene.add(mesh);
  const half = cur.size / 2;
  shell.visible = st.shape === 'sphere'; shell.scale.setScalar(half + rAtom);
  if (ruler) S.scene.remove(ruler); if (label) S.scene.remove(label);
  const y = -half - 0.6;
  ruler = new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-half, y, 0), new THREE.Vector3(half, y, 0)]), new THREE.LineBasicMaterial({ color: 0x7dd3fc }));
  S.scene.add(ruler);
  label = makeLabel(`${cur.size.toFixed(2)} nm`); label.position.set(0, y - 0.4, 0); label.scale.multiplyScalar(Math.max(1, cur.size / 4)); S.scene.add(label);
  const dist = Math.max(4.5, cur.size * 2.1); S.camera.position.setLength(dist);
  updateReadout();
}
function updateReadout() {
  const m = MAT[st.mat], d = cur.size;
  lab.readout('เครื่องมือวัด: BET + DSC', {
    'ขนาดจริง d': `${d.toFixed(2)} nm`, 'อะตอมทั้งหมด': cur.N.toLocaleString(), 'อะตอมผิว': `${cur.Ns.toLocaleString()} (${(100 * cur.Ns / cur.N).toFixed(1)}%)`,
    'S/V': `${(6 / d).toFixed(3)} nm⁻¹`, 'SSA (BET)': `${(6000 / (m.rho * d) * (1 + gauss(0.01))).toFixed(1)} m²/g`, 'Tm (DSC)': `${Math.round(m.Tb * (1 - m.beta / d) + gauss(4))} K`
  });
}
let tmr = null; const later = () => { clearTimeout(tmr); tmr = setTimeout(rebuild, 120); };
select(lab.ctrl, { id: 'mat', label: 'วัสดุ (โครงผลึก fcc)', value: st.mat, options: Object.entries(MAT).map(([k, v]) => ({ value: k, label: v.name })), onChange: v => { st.mat = v; rebuild(); } });
select(lab.ctrl, { id: 'shape', label: 'รูปทรงอนุภาค', value: st.shape, options: [{ value: 'sphere', label: 'ทรงกลม (เส้นผ่านศูนย์กลาง d)' }, { value: 'cube', label: 'ลูกบาศก์ (ความยาวขอบ d)' }], onChange: v => { st.shape = v; rebuild(); } });
slider(lab.ctrl, { id: 'd', label: 'ขนาดอนุภาค d', min: 1.2, max: 6, step: 0.1, value: st.d, unit: 'nm', digits: 1, onInput: v => { st.d = v; later(); } });
const cutRow = document.createElement('div'); cutRow.className = 'row';
cutRow.innerHTML = `<label><span>ตัดครึ่งดูอะตอมภายใน</span><input type="checkbox" id="cut"></label><p class="lk-note">สีแดง = อะตอมผิว (โคออร์ดิเนชัน &lt; 12) • สีโลหะ = อะตอมภายใน</p>`;
lab.ctrl.appendChild(cutRow);
cutRow.querySelector('#cut').onchange = e => { st.cut = e.target.checked; rebuild(); };
setInterval(() => cur && updateReadout(), 1200);
S.onFrame(dt => { if (mesh) mesh.rotation.y += dt * 0.12; });
rebuild();
