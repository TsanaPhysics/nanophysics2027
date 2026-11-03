import { LabKit, createScene, slider, select, gauss, fmt, near, toast, THREE } from './labkit.js';

/* Y = ผลผลิตการสปัตเตอร์ด้วยไอออน Ar⁺ ~500 eV (อะตอม/ไอออน), Ω = ปริมาตรต่ออะตอมในฟิล์ม (Å³) */
const TGT = {
  Cu: { name: 'ทองแดง (Cu)', Y: 2.3, Om: 11.8, col: 0xd9824a },
  Al: { name: 'อะลูมิเนียม (Al)', Y: 1.05, Om: 16.6, col: 0xc9ced6 },
  Ti: { name: 'ไทเทเนียม (Ti)', Y: 0.6, Om: 17.6, col: 0x8f99a6 },
  Au: { name: 'ทองคำ (Au)', Y: 2.8, Om: 17.0, col: 0xf5c542 }
};
const C0 = 9.11, PD0 = 150;   // ค่าคงที่ของระบบ (เทียบกับปืนแมกนีตรอน 2 นิ้ว) และผลคูณ p·D ลักษณะเฉพาะของการกระเจิงในแก๊ส (mTorr·cm)
const st = { tgt: 'Cu', P: 100, p: 5, D: 10, shutter: false, speed: 30, thick: 0, time: 0 };
const ignited = () => st.p >= 1.0 && st.P >= 15;
const rateTrue = (s = st) => C0 * TGT[s.tgt].Y * (TGT[s.tgt].Om / 11.8) * (s.P / 100) * (10 / s.D) ** 2 * Math.exp(-s.p * s.D / PD0);
const voltage = () => 360 + 32 * Math.log(st.P / 100) - 3.5 * (st.p - 5) + (st.tgt === 'Ti' ? 40 : st.tgt === 'Al' ? 25 : 0);

const lab = new LabKit({
  id: 'lab04_sputtering', tag: 'LAB 04', week: 7, clo: 'CLO 3', minRows: 8,
  title: 'การเคลือบฟิล์มบางด้วยเทคนิค DC Magnetron Sputtering (PVD)',
  intro: `
    <h4>วัตถุประสงค์</h4>
    <ol><li>ศึกษาผลของกำลังไฟฟ้า ความดันแก๊สอาร์กอน และระยะเป้า–ชิ้นงาน ต่ออัตราการเคลือบฟิล์ม</li>
    <li>ใช้เครื่องวัดความหนาแบบผลึกควอตซ์ (QCM) หาอัตราการเคลือบและวางแผนการเคลือบฟิล์มตามความหนาที่ต้องการ</li>
    <li>อธิบายกลไกการสปัตเตอร์และการกระเจิงของอะตอมในแก๊ส</li></ol>
    <h4>ทฤษฎีย่อ</h4>
    <div class="lk-eq">R ∝ Y · Ω · P · (1/D²) · exp(−p·D / (pD)₀)</div>
    <p>ไอออน Ar⁺ ในพลาสมาถูกเร่งเข้าชนเป้า (แคโทด) ทำให้อะตอมของเป้าหลุดออกมา (ผลผลิตการสปัตเตอร์ Y) แม่เหล็กใต้เป้ากักอิเล็กตรอนเป็นวงแหวน (racetrack) ทำให้พลาสมาหนาแน่น อัตราการเคลือบแปรผันตามกำลังไฟฟ้า ลดลงตามระยะทาง และลดลงแบบเอกซ์โพเนนเชียลเมื่อความดันสูง เพราะระยะทางเสรีเฉลี่ยสั้นลง อะตอมกระเจิงก่อนถึงชิ้นงาน</p>
    <h4>ขั้นตอน</h4>
    <ol><li>ตั้งค่าแล้วรอพลาสมาจุดติด (ต้องมีความดัน ≥ 1 mTorr)</li>
    <li>กด “ชิ้นงานใหม่” เปิดชัตเตอร์ เคลือบประมาณ 3–5 นาที (เวลาจำลองเร่ง) ปิดชัตเตอร์ แล้วบันทึกค่า</li>
    <li>ชุดที่ 1: เปลี่ยนกำลังไฟฟ้า 50–300 W (p = 5 mTorr, D = 10 cm)</li>
    <li>ชุดที่ 2: เปลี่ยนความดัน 2–25 mTorr (P = 150 W, D = 10 cm)</li>
    <li>ชุดที่ 3 (เสริม): เปลี่ยนระยะ D</li></ol>
    <p class="lk-note">ความปลอดภัย: ระบบจริงใช้ไฟฟ้าแรงสูงหลายร้อยโวลต์และระบบสุญญากาศ ต้องผ่านการอบรมก่อนใช้งานทุกครั้ง</p>`,
  refs: [
    { text: 'Westwood, W. D. (1978). Calculation of deposition rates in diode sputtering systems. J. Vac. Sci. Technol. 15, 1–9.', doi: '10.1116/1.569429' },
    { text: 'Kelly, P. J., Arnell, R. D. (2000). Magnetron sputtering: a review of recent developments and applications. Vacuum 56, 159–172.', doi: '10.1016/S0042-207X(99)00189-X' }
  ],
  modelNote: { th: 'ค่าคงที่ของระบบและ (pD)₀ = 150 mTorr·cm เป็นค่าเพื่อการสอนที่ปรับให้อัตราการเคลือบ Cu ใกล้ปืนแมกนีตรอนขนาด 2 นิ้ว (~15 nm/min ที่ 100 W) ระบบจริงต้องสอบเทียบ tooling factor ของ QCM ก่อนใช้งาน', en: 'System constant and (pD)₀ = 150 mTorr·cm are teaching values tuned to a 2-inch magnetron (~15 nm/min Cu at 100 W). Real systems require QCM tooling-factor calibration.' },
  predict: { text: { th: 'ถ้าเพิ่มความดันแก๊ส Ar จาก 5 เป็น 20 mTorr (กำลังไฟฟ้าคงที่) อัตราการเคลือบจะเป็นอย่างไร', en: 'If Ar pressure rises from 5 to 20 mTorr at constant power, how will the deposition rate change?' },
    options: [{ th: 'เพิ่มขึ้น เพราะมีไอออนมากขึ้น', en: 'Increase: more ions' }, { th: 'ลดลง เพราะอะตอมชนแก๊สกระเจิงก่อนถึงชิ้นงาน', en: 'Decrease: atoms scatter in the gas' }, { th: 'คงที่', en: 'Stay the same' }, { th: 'เป็นศูนย์', en: 'Drop to zero' }] },
  en: {
    title: 'Thin-film deposition by DC magnetron sputtering (PVD)',
    intro: `<h4>Objectives</h4><ol><li>Study the effect of power, Ar pressure and target–substrate distance on deposition rate.</li><li>Use a quartz-crystal monitor (QCM) to obtain rates and plan a film thickness.</li><li>Explain sputtering and gas scattering.</li></ol>
      <h4>Theory</h4><div class="lk-eq">R ∝ Y·Ω·P·(1/D²)·exp(−pD/(pD)₀)</div>
      <h4>Procedure</h4><ol><li>Wait for plasma ignition (p ≥ 1 mTorr).</li><li>New substrate → open shutter 3–5 min → close → record.</li><li>Series 1: P = 50–300 W; Series 2: p = 2–25 mTorr; Series 3: vary D.</li></ol>`,
    columns: { tgt: 'Target', P: 'Power P', p: 'Pressure p', D: 'Distance D', t: 'Time t', h: 'Thickness (QCM)', R: 'Rate R' },
    plots: { rp: 'Series 1: R vs power', lnp: 'Series 2: ln R vs pressure', rd: 'Series 3: R vs 1/D²' },
    questions: { q1: 'Rate increase per watt from Series 1', q2: '(pD)₀ of the system from Series 2', q3: 'Shutter time for a 100 nm Cu film at 200 W, 5 mTorr, 10 cm', q4: 'Why does rate fall at higher pressure, and why does plasma fail at very low pressure?', q5: 'Compare sputtering (PVD) with CVD and sol-gel; give an application of thin films' }
  },
  columns: [
    { key: 'tgt', label: 'เป้า' }, { key: 'P', label: 'กำลัง P', unit: 'W', digits: 0 }, { key: 'p', label: 'ความดัน p', unit: 'mTorr', digits: 1 },
    { key: 'D', label: 'ระยะ D', unit: 'cm', digits: 1 }, { key: 't', label: 'เวลา t', unit: 'min', digits: 2 },
    { key: 'h', label: 'ความหนา (QCM)', unit: 'nm', digits: 1 }, { key: 'R', label: 'อัตรา R', unit: 'nm/min', digits: 2 }
  ],
  plots: [
    { id: 'rp', label: 'ชุดที่ 1: R กับกำลังไฟฟ้า P', x: r => r.P, y: r => r.R, xLabel: 'P (W)', yLabel: 'R (nm/min)', fitText: f => `อัตราต่อกำลัง ≈ ${fmt(f.slope, 4)} nm·min⁻¹·W⁻¹`, note: 'เลือกเฉพาะแถวที่ p และ D เท่ากัน หากปนกันให้ลบแถวที่ไม่ใช่ชุดนี้ชั่วคราวหรือดาวน์โหลด CSV ไปวิเคราะห์' },
    { id: 'lnp', label: 'ชุดที่ 2: ln R กับความดัน p', x: r => r.p, y: r => Math.log(r.R), xLabel: 'p (mTorr)', yLabel: 'ln R', fitText: f => `(pD)₀ = −D/ความชัน ≈ ${fmt(-10 / f.slope, 1)} mTorr·cm (เมื่อ D = 10 cm)` },
    { id: 'rd', label: 'ชุดที่ 3: R กับ 1/D²', x: r => 1 / r.D ** 2, y: r => r.R, xLabel: '1/D² (cm⁻²)', yLabel: 'R (nm/min)' }
  ],
  questions: [
    { id: 'q1', text: 'จากชุดที่ 1 อัตราการเคลือบเพิ่มขึ้นกี่ nm/min ต่อกำลังไฟฟ้า 1 W', unit: 'nm·min⁻¹·W⁻¹', check: (v, c) => { const r = c.rows[0]; return r ? near(v, rateTrue({ tgt: r.tgt, P: 1, p: r.p, D: r.D }), 0.08) : 0; } },
    { id: 'q2', text: 'จากชุดที่ 2 ค่า (pD)₀ ของระบบนี้มีค่าเท่าใด', unit: 'mTorr·cm', check: v => near(v, PD0, 0.12) },
    { id: 'q3', text: 'ต้องการฟิล์มทองแดง (Cu) หนา 100 nm ที่ P = 200 W, p = 5 mTorr, D = 10 cm ต้องเปิดชัตเตอร์นานกี่นาที', unit: 'min', check: v => near(v, 100 / rateTrue({ tgt: 'Cu', P: 200, p: 5, D: 10 }), 0.07) },
    { id: 'q4', type: 'text', text: 'อธิบายเหตุที่อัตราการเคลือบลดลงเมื่อเพิ่มความดันแก๊ส และเหตุที่ระบบไม่จุดพลาสมาเมื่อความดันต่ำเกินไป', keywords: ['ระยะทางเสรีเฉลี่ย', 'ชน', 'กระเจิง', 'ไอออน', 'อิเล็กตรอน'] },
    { id: 'q5', type: 'text', text: 'เปรียบเทียบ Sputtering (PVD) กับ CVD และ Sol-Gel ในแง่หลักการและการเลือกใช้ พร้อมยกตัวอย่างการนำฟิล์มบางไปใช้ (เช่น เซลล์แสงอาทิตย์ เซนเซอร์เกษตร)', keywords: ['PVD', 'CVD', 'Top-Down', 'Bottom-Up', 'ฟิล์ม', 'ปฏิกิริยาเคมี'] }
  ],
  getParams: () => ({ tgt: st.tgt, P: st.P, p: st.p, D: st.D }),
  canRecord: () => { if (st.time < 30) { toast('ต้องเคลือบอย่างน้อย 30 วินาที (เวลาจำลอง) ก่อนบันทึก'); return false; } if (st.shutter) { toast('ปิดชัตเตอร์ก่อนบันทึกความหนา'); return false; } return true; },
  measure: () => {
    const t = st.time / 60, h = st.thick * (1 + gauss(0.012));
    return { tgt: st.tgt, P: st.P, p: st.p, D: st.D, t: +t.toFixed(3), h: +h.toFixed(2), R: +(h / t).toFixed(3) };
  }
});

/* ---------- ฉาก 3 มิติ: ห้องสุญญากาศ ---------- */
const S = createScene(lab.stage, { cam: [6.2, 4.6, 7.4], target: [0, 2.0, 0], bg: 0x080b12 });
const M = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, metalness: 0.75, roughness: 0.3 }, o));
const floor = new THREE.Mesh(new THREE.CircleGeometry(9, 48), M(0x141922, { metalness: 0.1, roughness: 0.9 })); floor.rotation.x = -Math.PI / 2; floor.position.y = -0.6; S.scene.add(floor);
const base = new THREE.Mesh(new THREE.CylinderGeometry(3.3, 3.3, 0.4, 64), M(0x9aa3ad)); base.position.y = -0.2; S.scene.add(base);
const lidTop = base.clone(); lidTop.position.y = 5.4; S.scene.add(lidTop);
const wall = new THREE.Mesh(new THREE.CylinderGeometry(3.1, 3.1, 5.4, 64, 1, true, 1.36, Math.PI * 2 - 1.3), M(0xb8c0c8, { side: THREE.DoubleSide })); wall.position.y = 2.5; S.scene.add(wall);
const glass = new THREE.Mesh(new THREE.CylinderGeometry(3.1, 3.1, 5.4, 48, 1, true, 0.06, 1.3), new THREE.MeshPhysicalMaterial({ color: 0x9fd3ff, transparent: true, opacity: 0.08, roughness: 0, side: THREE.DoubleSide, depthWrite: false })); glass.position.y = 2.5; S.scene.add(glass);
// แมกนีตรอนและเป้า
const gun = new THREE.Mesh(new THREE.CylinderGeometry(1.45, 1.6, 0.5, 48), M(0x4b5563)); gun.position.y = 0.25; S.scene.add(gun);
const target = new THREE.Mesh(new THREE.CylinderGeometry(1.25, 1.25, 0.12, 64), M(TGT[st.tgt].col, { roughness: 0.25 })); target.position.y = 0.56; S.scene.add(target);
const erosion = new THREE.Mesh(new THREE.TorusGeometry(0.72, 0.1, 12, 64), M(0x1f2937, { metalness: 0.3 })); erosion.rotation.x = Math.PI / 2; erosion.position.y = 0.62; S.scene.add(erosion);
const plasmaMat = new THREE.MeshBasicMaterial({ color: 0xc084fc, transparent: true, opacity: 0.5, depthWrite: false, blending: THREE.AdditiveBlending });
const plasma = new THREE.Mesh(new THREE.TorusGeometry(0.72, 0.32, 24, 80), plasmaMat); plasma.rotation.x = Math.PI / 2; plasma.position.y = 0.85; S.scene.add(plasma);
const halo = new THREE.Mesh(new THREE.SphereGeometry(1.5, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0x9333ea, transparent: true, opacity: 0.12, depthWrite: false, blending: THREE.AdditiveBlending })); halo.position.y = 0.62; S.scene.add(halo);
const plasmaLight = new THREE.PointLight(0xc084fc, 6, 8, 1.6); plasmaLight.position.y = 1.2; S.scene.add(plasmaLight);
// ชิ้นงาน ฟิล์ม ชัตเตอร์ และ QCM
const holder = new THREE.Group(); S.scene.add(holder);
const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 5, 16), M(0x9ca3af)); holder.add(rod);
const plate = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.1, 0.12, 48), M(0x6b7280)); holder.add(plate);
const substrate = new THREE.Mesh(new THREE.BoxGeometry(1.2, 0.04, 1.2), new THREE.MeshPhysicalMaterial({ color: 0xbfe3ff, roughness: 0.05, transparent: true, opacity: 0.6 })); holder.add(substrate);
const filmMat = M(TGT[st.tgt].col, { roughness: 0.2, transparent: true, opacity: 0 });
const film = new THREE.Mesh(new THREE.BoxGeometry(1.2, 1, 1.2), filmMat); holder.add(film);
const shutter = new THREE.Mesh(new THREE.CylinderGeometry(1.3, 1.3, 0.05, 48), M(0xd1d5db)); S.scene.add(shutter);
const qcm = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.25, 0.2, 24), M(0xfbbf24)); S.scene.add(qcm);
const atomsN = 600, pos = new Float32Array(atomsN * 3), vel = new Float32Array(atomsN * 3);
const pts = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(pos, 3)), new THREE.PointsMaterial({ color: TGT[st.tgt].col, size: 0.06, transparent: true, opacity: 0.9 }));
S.scene.add(pts);
function respawn(i) {
  const a = Math.random() * Math.PI * 2, r = 0.72 + gauss(0.1);
  pos[i * 3] = r * Math.cos(a); pos[i * 3 + 1] = 0.65; pos[i * 3 + 2] = r * Math.sin(a);
  const th = Math.acos(Math.sqrt(Math.random())), ph = Math.random() * Math.PI * 2, v = 2.5 + Math.random() * 2;   // การกระจายแบบโคไซน์
  vel[i * 3] = v * Math.sin(th) * Math.cos(ph); vel[i * 3 + 1] = v * Math.cos(th); vel[i * 3 + 2] = v * Math.sin(th) * Math.sin(ph);
}
for (let i = 0; i < atomsN; i++) { respawn(i); pos[i * 3 + 1] = 0.65 + Math.random() * 3; }
const subY = () => 0.62 + st.D * 0.32;
function layout() {
  const y = subY(); plate.position.y = y + 0.1; substrate.position.y = y; rod.position.y = y + 2.6;
  shutter.position.set(st.shutter ? 2.0 : 0, y - 0.35, st.shutter ? -1.2 : 0); qcm.position.set(1.7, y, -0.8);
  target.material.color.set(TGT[st.tgt].col); filmMat.color.set(TGT[st.tgt].col); pts.material.color.set(TGT[st.tgt].col);
}

/* ---------- แผงควบคุม ---------- */
select(lab.ctrl, { id: 'tgt', label: 'วัสดุเป้า (target)', value: st.tgt, options: Object.entries(TGT).map(([k, v]) => ({ value: k, label: `${v.name} • Y ≈ ${v.Y}` })), onChange: v => { if (st.thick > 0) toast('เปลี่ยนเป้าแล้ว ควรกด “ชิ้นงานใหม่”'); st.tgt = v; layout(); } });
slider(lab.ctrl, { id: 'P', label: 'กำลังไฟฟ้า DC', min: 20, max: 300, step: 5, value: st.P, unit: 'W', digits: 0, onInput: v => st.P = v });
slider(lab.ctrl, { id: 'p', label: 'ความดัน Ar', min: 0.5, max: 25, step: 0.5, value: st.p, unit: 'mTorr', digits: 1, onInput: v => st.p = v });
slider(lab.ctrl, { id: 'D', label: 'ระยะเป้า–ชิ้นงาน D', min: 5, max: 15, step: 0.5, value: st.D, unit: 'cm', digits: 1, onInput: v => { st.D = v; layout(); } });
slider(lab.ctrl, { id: 'spd', label: 'อัตราเร่งเวลาจำลอง', min: 1, max: 120, step: 1, value: st.speed, unit: '×', digits: 0, onInput: v => st.speed = v });
const btns = document.createElement('div'); btns.className = 'lk-btnrow';
btns.innerHTML = '<button class="lk-btn" id="shut">เปิดชัตเตอร์</button><button class="lk-btn alt" id="newS">ชิ้นงานใหม่</button>';
lab.ctrl.appendChild(btns);
const shutBtn = btns.querySelector('#shut');
shutBtn.onclick = () => { if (!ignited()) { toast('พลาสมายังไม่จุดติด'); return; } st.shutter = !st.shutter; shutBtn.textContent = st.shutter ? 'ปิดชัตเตอร์' : 'เปิดชัตเตอร์'; shutBtn.className = st.shutter ? 'lk-btn ok' : 'lk-btn'; layout(); };
btns.querySelector('#newS').onclick = () => { st.thick = 0; st.time = 0; st.shutter = false; shutBtn.textContent = 'เปิดชัตเตอร์'; shutBtn.className = 'lk-btn'; layout(); toast('เปลี่ยนชิ้นงานใหม่ ความหนาและเวลาเริ่มที่ 0'); };
layout();

let acc = 0, rateShown = 0;
S.onFrame((dt, t) => {
  const on = ignited(), R = on ? rateTrue() : 0, inten = on ? Math.min(1, st.P / 200) : 0;
  plasma.visible = halo.visible = on; plasmaLight.intensity = 8 * inten;
  plasmaMat.opacity = 0.25 + 0.45 * inten * (0.9 + 0.1 * Math.sin(t * 40)); plasma.scale.set(1, 1, 1 + 1.2 / Math.max(2, st.p));
  pts.visible = on;
  if (on && st.shutter) { st.time += dt * st.speed; st.thick += R / 60 * dt * st.speed * (1 + gauss(0.03)); }
  const y = subY(), scatter = st.p * 0.06;
  for (let i = 0; i < atomsN; i++) {
    const k = i * 3;
    vel[k] += gauss(scatter); vel[k + 2] += gauss(scatter); vel[k + 1] += gauss(scatter * 0.6);
    pos[k] += vel[k] * dt; pos[k + 1] += vel[k + 1] * dt; pos[k + 2] += vel[k + 2] * dt;
    const blocked = !st.shutter && pos[k + 1] > y - 0.37 && Math.hypot(pos[k], pos[k + 2]) < 1.3;
    if (pos[k + 1] > y - 0.02 || pos[k + 1] < 0.5 || Math.hypot(pos[k], pos[k + 2]) > 3 || blocked) respawn(i);
  }
  pts.geometry.attributes.position.needsUpdate = true;
  const hv = Math.min(0.5, st.thick / 400); film.scale.y = Math.max(0.001, hv); film.position.y = y - 0.02 - hv / 2; filmMat.opacity = Math.min(1, st.thick / 25);
  acc += dt; if (acc < 0.25) return; acc = 0;
  rateShown = on && st.shutter ? R * (1 + gauss(0.02)) : 0;
  const V = on ? voltage() : 0;
  lab.readout('ตัวควบคุมแมกนีตรอน + QCM', {
    'สถานะพลาสมา': on ? 'จุดติด (Ar⁺)' : st.p < 1 ? 'ไม่จุด (ความดันต่ำ)' : 'ปิด',
    'แรงดัน / กระแส': on ? `${V.toFixed(0)} V / ${(st.P / V * 1000).toFixed(0)} mA` : '—',
    'ชัตเตอร์': st.shutter ? 'เปิด (กำลังเคลือบ)' : 'ปิด',
    'อัตรา (QCM)': `${rateShown.toFixed(2)} nm/min`,
    'ความหนาสะสม': `${st.thick.toFixed(1)} nm`,
    'เวลาเคลือบ': `${Math.floor(st.time / 60)}:${String(Math.floor(st.time % 60)).padStart(2, '0')} นาที`
  });
});
