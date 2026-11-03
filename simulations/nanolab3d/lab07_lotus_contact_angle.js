import { LabKit, createScene, slider, select, gauss, fmt, near, plot, toast, THREE } from './labkit.js';

const deg = Math.PI / 180;
const COAT = {
  fs:  { name: 'ซิลิกานาโน + ฟลูออโรไซเลน (θY = 115°)', thY: 115 },
  wax: { name: 'ไขพืชเลียนแบบใบบัว (θY = 105°)', thY: 105 },
  ps:  { name: 'พอลิสไตรีน (θY = 92°)', thY: 92 }
};
const SURF = {
  nano: { name: 'ผิวเคลือบนาโนรูปเสา (ปรับ f ได้)' },
  glass: { name: 'กระจกสะอาด (อ้างอิง)', theta: 28, alpha: 90 },
  lotus: { name: 'ใบบัวจริง (อ้างอิง)', theta: 161, alpha: 3 }
};
const st = { surf: 'nano', coat: 'fs', f: 0.30, V: 5, tilt: 0, rolling: false, rollX: 0, rollV: 0 };
const cassie = (f, thY) => Math.acos(Math.max(-1, Math.min(1, f * (Math.cos(thY * deg) + 1) - 1))) / deg;
function trueAngles() {
  if (st.surf !== 'nano') return { theta: SURF[st.surf].theta, alpha: SURF[st.surf].alpha };
  const thY = COAT[st.coat].thY, th = cassie(st.f, thY);
  const hyst = 4 + 70 * st.f + (thY < 100 ? 15 : 0);                         // ฮิสเทอรีซิสเพิ่มตามพื้นที่สัมผัสของแข็ง
  const a = Math.asin(Math.min(1, 0.0125 * hyst * Math.sin(th * deg) * (5 / st.V) ** (1 / 3))) / deg;
  return { theta: th, alpha: Math.max(1.5, Math.min(90, a)) };
}
function capGeom(theta, V) {                                                   // ทรงหยดน้ำแบบฝาทรงกลม ปริมาตร V (µL = mm³)
  const c = Math.cos(theta * deg), R = Math.cbrt(3 * V / (Math.PI * (2 - 3 * c + c ** 3)));
  return { R, a: R * Math.sin(theta * deg), h: R * (1 - c), c };
}

const lab = new LabKit({
  id: 'lab07_lotus_contact_angle', tag: 'LAB 07', week: 12, clo: 'CLO 4', minRows: 6,
  title: 'ปรากฏการณ์ใบบัว: มุมสัมผัสบนพื้นผิวโครงสร้างนาโนกับแบบจำลองแคสซี–แบกซ์เตอร์',
  intro: `
    <h4>วัตถุประสงค์</h4>
    <ol><li>วัดมุมสัมผัสปรากฏของหยดน้ำบนผิวเคลือบนาโนที่มีสัดส่วนพื้นที่ของแข็ง f ต่างกัน</li>
    <li>ทดสอบแบบจำลองแคสซี–แบกซ์เตอร์ และหามุมสัมผัสโดยธรรมชาติ θY ของสารเคลือบ</li>
    <li>เชื่อมโยงสภาพไม่ชอบน้ำยิ่งยวดกับการทำความสะอาดตัวเอง การเกษตร และความปลอดภัยทางนาโน</li></ol>
    <h4>ทฤษฎีย่อ</h4>
    <div class="lk-eq">ยัง (ผิวเรียบ): cosθY = (γSV − γSL)/γLV</div>
    <div class="lk-eq">แคสซี–แบกซ์เตอร์: cosθ* = f(cosθY + 1) − 1</div>
    <div class="lk-eq">หยดน้ำฝาทรงกลม: V = πR³(2 − 3cosθ + cos³θ)/3</div>
    <p>ผิวที่มีเสานาโนกักฟองอากาศไว้ใต้หยดน้ำ หยดน้ำสัมผัสของแข็งเพียงสัดส่วน f ของพื้นที่ มุมสัมผัสจึงสูงขึ้นและแรงยึดเกาะลดลง หยดน้ำกลิ้งออกที่มุมเอียงเล็ก ๆ พร้อมพาฝุ่นออกไป (self-cleaning)</p>
    <h4>ขั้นตอน</h4>
    <ol><li>เลือกผิวเคลือบนาโนและสารเคลือบ ตั้งปริมาตรหยด 5 µL</li>
    <li>ปรับ f จาก 0.05 ถึง 1.0 อย่างน้อย 6 ค่า กด “บันทึกค่าการวัด” (ระบบวัดมุมจากเงาหยดน้ำทั้งซ้ายและขวา และวัดมุมไถลด้วยแท่นเอียงอัตโนมัติ)</li>
    <li>ทดลองเอียงแท่นด้วยตนเองเพื่อสังเกตการกลิ้งและการชะล้างฝุ่น</li>
    <li>วัดกระจกและใบบัวเป็นค่าอ้างอิง</li></ol>`,
  refs: [
    { text: 'Cassie, A. B. D., Baxter, S. (1944). Wettability of porous surfaces. Trans. Faraday Soc. 40, 546–551.', doi: '10.1039/tf9444000546' },
    { text: 'Barthlott, W., Neinhuis, C. (1997). Purity of the sacred lotus, or escape from contamination in biological surfaces. Planta 202, 1–8.', doi: '10.1007/s004250050096' },
    { text: 'Furmidge, C. G. L. (1962). Studies at phase interfaces. I. The sliding of liquid drops on solid surfaces. J. Colloid Sci. 17, 309–324.', doi: '10.1016/0095-8522(62)90011-9' }
  ],
  modelNote: { th: 'มุมสัมผัสใช้แบบจำลองแคสซี–แบกซ์เตอร์โดยถือว่าอยู่ในสภาวะแคสซีเสมอ มุมไถลประมาณจากฮิสเทอรีซิสที่เพิ่มตาม f (เชิงคุณภาพตามแนวคิดของ Furmidge) ไม่ใช่ค่าจากการวัดจริง', en: 'Contact angle from Cassie–Baxter assuming a stable Cassie state; sliding angle from a qualitative hysteresis model (after Furmidge), not measured data.' },
  predict: { text: { th: 'ถ้าลดสัดส่วนพื้นที่ของแข็ง f ของผิวเสานาโนจาก 0.8 เป็น 0.1 มุมสัมผัสของหยดน้ำจะเปลี่ยนอย่างไร', en: 'If the solid fraction f of a nanopillar surface drops from 0.8 to 0.1, how will the water contact angle change?' },
    options: [{ th: 'เพิ่มขึ้น หยดน้ำกลมขึ้น', en: 'Increase: rounder drop' }, { th: 'ลดลง หยดน้ำแผ่ออก', en: 'Decrease: drop spreads' }, { th: 'ไม่เปลี่ยน เพราะสารเคลือบเหมือนเดิม', en: 'No change: same coating' }, { th: 'น้ำซึมลงผิว', en: 'Water soaks in' }] },
  en: {
    title: 'The lotus effect: contact angle on nanostructured surfaces and the Cassie–Baxter model',
    intro: `<h4>Objectives</h4><ol><li>Measure apparent contact angles on nanopillar coatings with different solid fraction f.</li><li>Test the Cassie–Baxter model and obtain the intrinsic angle θY.</li><li>Link superhydrophobicity to self-cleaning, agriculture and nanosafety.</li></ol>
      <h4>Theory</h4><div class="lk-eq">Young: cosθY = (γSV − γSL)/γLV</div><div class="lk-eq">Cassie–Baxter: cosθ* = f(cosθY + 1) − 1</div>
      <h4>Procedure</h4><ol><li>Nano coating, 5 µL drop.</li><li>Vary f from 0.05 to 1.0 (≥ 6 values) and record.</li><li>Tilt the stage to observe rolling and dust removal.</li><li>Measure glass and lotus leaf as references.</li></ol>`,
    columns: { surf: 'Surface', thL: 'θ left', thR: 'θ right', th: 'Mean θ*', alpha: 'Sliding angle α' },
    plots: { cb: 'cosθ* vs f → θY (Cassie–Baxter)', af: 'Sliding angle α vs f' },
    questions: { q1: 'Intrinsic angle θY of the coating from the slope', q2: 'Maximum f for a 150° superhydrophobic surface with the same coating', q3: 'Why do drops roll off lotus leaves and carry dust away?', q4: 'Effect of superhydrophobic leaves on foliar spraying in agriculture and how to solve or exploit it', q5: 'Nanosafety and ethical risks of nano-coatings on farms or food packaging, with mitigation' },
    options: { q3: ['Leaves carry electric charge that repels water', 'Nanostructures trap air: little solid contact, low adhesion and hysteresis', 'Leaves are hot so water evaporates', 'Water surface tension is zero on lotus'] }
  },
  columns: [
    { key: 'surf', label: 'พื้นผิว' }, { key: 'f', label: 'f', digits: 2 }, { key: 'V', label: 'V', unit: 'µL', digits: 1 },
    { key: 'thL', label: 'θ ซ้าย', unit: '°', digits: 1 }, { key: 'thR', label: 'θ ขวา', unit: '°', digits: 1 },
    { key: 'th', label: 'θ* เฉลี่ย', unit: '°', digits: 1 }, { key: 'cos', label: 'cosθ*', digits: 4 }, { key: 'alpha', label: 'มุมไถล α', unit: '°', digits: 1 }
  ],
  plots: [
    { id: 'cb', label: 'cosθ* กับ f → θY (แคสซี–แบกซ์เตอร์)', x: r => (r.f === '-' ? NaN : +r.f), y: r => r.cos, xLabel: 'สัดส่วนพื้นที่ของแข็ง f', yLabel: 'cos θ*', fitText: f => `จุดตัดแกน ≈ ${fmt(f.intercept, 3)} (ทฤษฎี −1) • θY = arccos(ความชัน − 1) ≈ ${fmt(Math.acos(Math.max(-1, Math.min(1, f.slope - 1))) / deg, 1)}°`, note: 'ใช้เฉพาะแถวของผิวเคลือบนาโนชนิดเดียวกัน' },
    { id: 'af', label: 'มุมไถล α กับ f', x: r => (r.f === '-' ? NaN : +r.f), y: r => r.alpha, xLabel: 'f', yLabel: 'α (องศา)', fit: false }
  ],
  questions: [
    { id: 'q1', text: 'มุมสัมผัสโดยธรรมชาติ θY ของสารเคลือบที่ใช้ (คำนวณจากความชันของกราฟ cosθ* กับ f)', unit: 'องศา', check: (v, c) => { const r = c.rows.find(x => x.coat); return r ? near(v, COAT[r.coat].thY, 0.03) : 0; } },
    { id: 'q2', text: 'ต้องการผิวไม่ชอบน้ำยิ่งยวดที่มีมุมสัมผัส 150° ด้วยสารเคลือบชนิดเดียวกัน ค่า f ต้องไม่เกินเท่าใด', check: (v, c) => { const r = c.rows.find(x => x.coat); if (!r) return 0; const t = COAT[r.coat].thY * deg; return near(v, (Math.cos(150 * deg) + 1) / (Math.cos(t) + 1), 0.10); } },
    { id: 'q3', type: 'choice', text: 'หยดน้ำบนใบบัวกลิ้งออกได้ง่ายและพาฝุ่นออกไปเพราะเหตุใด', options: ['ใบบัวมีประจุไฟฟ้าผลักน้ำ', 'โครงสร้างนาโนกักอากาศใต้หยดน้ำ พื้นที่สัมผัสของแข็งน้อย แรงยึดเกาะและฮิสเทอรีซิสต่ำ', 'ใบบัวมีอุณหภูมิสูงทำให้น้ำระเหย', 'แรงตึงผิวของน้ำบนใบบัวเป็นศูนย์'], correct: 1 },
    { id: 'q4', type: 'text', text: 'อธิบายผลของพื้นผิวไม่ชอบน้ำยิ่งยวดต่อการฉีดพ่นสารชีวภัณฑ์หรือปุ๋ยทางใบในการเกษตร และเสนอแนวทางแก้ไขหรือการประยุกต์ใช้ประโยชน์ (เช่น ฟิล์มคลุมโรงเรือนทำความสะอาดตัวเอง)', keywords: ['ยึดเกาะ', 'สารลดแรงตึงผิว', 'หยด', 'ใบ', 'เคลือบ', 'ทำความสะอาด'] },
    { id: 'q5', type: 'text', text: 'ระบุความเสี่ยงด้านความปลอดภัยทางนาโนและจริยธรรมของการใช้สารเคลือบนาโนในฟาร์มหรือบรรจุภัณฑ์อาหาร พร้อมแนวปฏิบัติลดความเสี่ยง', keywords: ['สูดดม', 'สะสม', 'สิ่งแวดล้อม', 'ฉลาก', 'PPE', 'การปลดปล่อย', 'จริยธรรม'] }
  ],
  getParams: () => ({ surf: st.surf, coat: st.coat, f: st.f, V: st.V }),
  measure: () => {
    const t = trueAngles(), L = t.theta + gauss(1.2), R = t.theta + gauss(1.2), th = (L + R) / 2;
    return { surf: st.surf === 'nano' ? `นาโน (${st.coat})` : SURF[st.surf].name, coat: st.surf === 'nano' ? st.coat : '', f: st.surf === 'nano' ? st.f : '-', V: st.V,
      thL: +L.toFixed(1), thR: +R.toFixed(1), th: +th.toFixed(1), cos: +Math.cos(th * deg).toFixed(4), alpha: +Math.max(1, t.alpha + gauss(0.08 * t.alpha + 0.3)).toFixed(1) };
  }
});

/* ---------- ฉาก 3 มิติ: เครื่องวัดมุมสัมผัส ---------- */
const S = createScene(lab.stage, { cam: [0, 4.2, 11], target: [0, 1.2, 0], bg: 0x0b1018, shadows: true });
const M = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, metalness: 0.3, roughness: 0.5 }, o));
const floor = new THREE.Mesh(new THREE.PlaneGeometry(30, 20), M(0x151b26)); floor.rotation.x = -Math.PI / 2; floor.position.y = -1.6; floor.receiveShadow = true; S.scene.add(floor);
const rail = new THREE.Mesh(new THREE.BoxGeometry(16, 0.3, 1.2), M(0x374151, { metalness: 0.7 })); rail.position.y = -1.3; S.scene.add(rail);
const camBody = new THREE.Mesh(new THREE.BoxGeometry(1.4, 1.2, 1.2), M(0x111827)); camBody.position.set(-6.3, 0.6, 0); S.scene.add(camBody);
const camLens = new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.45, 1.4, 32), M(0x1f2937, { metalness: 0.8 })); camLens.rotation.z = Math.PI / 2; camLens.position.set(-4.9, 0.6, 0); S.scene.add(camLens);
const lightBox = new THREE.Mesh(new THREE.BoxGeometry(0.4, 2.2, 2.2), new THREE.MeshBasicMaterial({ color: 0xf8fafc })); lightBox.position.set(6.3, 0.6, 0); S.scene.add(lightBox);
const tiltG = new THREE.Group(); tiltG.position.set(0, -0.4, 0); S.scene.add(tiltG);
const stageMesh = new THREE.Mesh(new THREE.BoxGeometry(8, 0.35, 4), M(0x9ca3af, { metalness: 0.6 })); stageMesh.position.y = -0.2; stageMesh.receiveShadow = true; tiltG.add(stageMesh);
const slideMat = M(0xdbeafe, { roughness: 0.25, metalness: 0.05 });
const slide = new THREE.Mesh(new THREE.BoxGeometry(7.6, 0.08, 2.6), slideMat); slide.position.y = 0.01; slide.receiveShadow = true; tiltG.add(slide);
const pillarsN = 40 * 14;
const pillars = new THREE.InstancedMesh(new THREE.CylinderGeometry(1, 1, 1, 8), M(0xe5e7eb, { roughness: 0.35 }), pillarsN); tiltG.add(pillars);
const dropMat = new THREE.MeshPhysicalMaterial({ color: 0xbfe6ff, roughness: 0.02, metalness: 0, transmission: 0.92, thickness: 1.2, ior: 1.33, transparent: true, opacity: 0.95, clearcoat: 1 });
let drop = new THREE.Mesh(new THREE.SphereGeometry(1, 64, 32), dropMat); drop.castShadow = true; tiltG.add(drop);
const needle = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 3, 12), M(0xd1d5db, { metalness: 0.9 })); needle.position.set(0, 4.2, 0); S.scene.add(needle);
// ฝุ่น
const dust = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.06, 0), M(0x6b4f2a), 60); tiltG.add(dust);
const dustPos = Array.from({ length: 60 }, () => ({ x: -3.5 + Math.random() * 7, z: -1 + Math.random() * 2, on: true }));
function layoutPillars() {
  const m = new THREE.Matrix4(), f = st.surf === 'nano' ? st.f : st.surf === 'lotus' ? 0.12 : 0, show = st.surf !== 'glass';
  const pitch = 0.19, r = Math.sqrt(f / Math.PI) * pitch;
  let k = 0;
  for (let i = 0; i < 40; i++) for (let j = 0; j < 14; j++) {
    m.makeScale(show ? Math.max(0.004, r) : 0.0001, show ? 0.08 : 0.0001, show ? Math.max(0.004, r) : 0.0001).setPosition(-3.7 + i * pitch, 0.09, -1.23 + j * pitch); pillars.setMatrixAt(k++, m);
  }
  pillars.instanceMatrix.needsUpdate = true;
  slideMat.color.set(st.surf === 'lotus' ? 0x3f7d3a : st.surf === 'glass' ? 0xdbeafe : 0xcbd5e1);
}
function layoutDrop() {
  const t = trueAngles(), g = capGeom(t.theta, st.V), s = 0.55;     // 1 หน่วยฉาก ≈ 1/0.55 mm
  tiltG.remove(drop); drop.geometry.dispose();
  drop = new THREE.Mesh(new THREE.SphereGeometry(g.R * s, 72, 36, 0, Math.PI * 2, 0, t.theta * deg), dropMat); drop.castShadow = true;
  drop.position.set(st.rollX, 0.13 - g.R * s * g.c, 0); tiltG.add(drop);
  return { t, g, s };
}
function layoutDust() { const m = new THREE.Matrix4(); dustPos.forEach((d, i) => { m.makeTranslation(d.x, d.on ? 0.16 : -50, d.z); dust.setMatrixAt(i, m); }); dust.instanceMatrix.needsUpdate = true; }

/* ---------- ภาพจากกล้องข้าง (เงาหยดน้ำ + เส้นสัมผัส) ---------- */
const inset = document.createElement('div'); inset.className = 'lk-inset';
inset.innerHTML = '<p class="t">ภาพจากกล้อง CCD ด้านข้าง (แสงพื้นหลัง) และการวัดมุมด้วยเส้นสัมผัส</p><canvas id="ccd"></canvas>';
lab.stage.appendChild(inset); const ccd = inset.querySelector('#ccd');
function drawCCD(t, g) {
  const dpr = devicePixelRatio || 1, W = ccd.clientWidth, H = ccd.clientHeight; ccd.width = W * dpr; ccd.height = H * dpr;
  const c = ccd.getContext('2d'); c.setTransform(dpr, 0, 0, dpr, 0, 0);
  const grd = c.createRadialGradient(W / 2, H / 2, 10, W / 2, H / 2, W / 1.2); grd.addColorStop(0, '#f8fafc'); grd.addColorStop(1, '#94a3b8'); c.fillStyle = grd; c.fillRect(0, 0, W, H);
  const base = H * 0.72, k = Math.min((W * 0.36) / Math.max(g.a, 0.01), (H * 0.55) / Math.max(g.h, 0.01), 55);
  c.fillStyle = '#1f2937'; c.fillRect(0, base, W, H - base);
  const cx = W / 2, R = g.R * k, cy = base + g.c * R;
  c.save(); c.beginPath(); c.rect(0, 0, W, base); c.clip(); c.beginPath(); c.arc(cx, cy, R, 0, Math.PI * 2); c.fillStyle = '#0f172a'; c.fill();
  c.beginPath(); c.arc(cx - R * 0.35, base - g.h * k * 0.65, Math.max(2, R * 0.08), 0, 7); c.fillStyle = '#e2e8f0'; c.fill(); c.restore();
  c.strokeStyle = '#facc15'; c.lineWidth = 1.5; c.setLineDash([5, 4]); c.beginPath(); c.moveTo(10, base); c.lineTo(W - 10, base); c.stroke(); c.setLineDash([]);
  const a = g.a * k, th = t.theta * deg, Lt = 70;
  c.strokeStyle = '#ef4444'; c.lineWidth = 2;
  c.beginPath(); c.moveTo(cx - a, base); c.lineTo(cx - a + Lt * Math.cos(th), base - Lt * Math.sin(th)); c.stroke();
  c.beginPath(); c.moveTo(cx + a, base); c.lineTo(cx + a - Lt * Math.cos(th), base - Lt * Math.sin(th)); c.stroke();
  c.fillStyle = '#b91c1c'; c.font = 'bold 13px JetBrains Mono, monospace';
  c.fillText(`θL ${(t.theta + gauss(0.4)).toFixed(1)}°`, Math.max(4, cx - a - 110), base - 8); c.fillText(`θR ${(t.theta + gauss(0.4)).toFixed(1)}°`, Math.min(W - 100, cx + a + 14), base - 8);
  c.fillStyle = '#334155'; c.font = '12px Sarabun, sans-serif'; c.fillText(`ฐานหยด ${(2 * g.a).toFixed(2)} mm • สูง ${g.h.toFixed(2)} mm • V ${st.V} µL`, 10, 18);
}

/* ---------- แผงควบคุม ---------- */
let fS;
select(lab.ctrl, { id: 'surf', label: 'ชนิดพื้นผิว', value: st.surf, options: Object.entries(SURF).map(([k, v]) => ({ value: k, label: v.name })), onChange: v => { st.surf = v; fS.el.disabled = v !== 'nano'; reset(); } });
select(lab.ctrl, { id: 'coat', label: 'สารเคลือบผิวเสานาโน', value: st.coat, options: Object.entries(COAT).map(([k, v]) => ({ value: k, label: v.name })), onChange: v => { st.coat = v; reset(); } });
fS = slider(lab.ctrl, { id: 'f', label: 'สัดส่วนพื้นที่ของแข็ง f', min: 0.05, max: 1, step: 0.01, value: st.f, digits: 2, onInput: v => { st.f = v; reset(); } });
slider(lab.ctrl, { id: 'V', label: 'ปริมาตรหยดน้ำ', min: 2, max: 10, step: 0.5, value: st.V, unit: 'µL', digits: 1, onInput: v => { st.V = v; reset(); } });
const tiltS = slider(lab.ctrl, { id: 'tilt', label: 'มุมเอียงแท่น', min: 0, max: 60, step: 0.5, value: 0, unit: '°', digits: 1, onInput: v => st.tilt = v });
const bb = document.createElement('div'); bb.className = 'lk-btnrow'; bb.innerHTML = '<button class="lk-btn alt" id="newDrop">หยดน้ำใหม่ + โรยฝุ่น</button>'; lab.ctrl.appendChild(bb);
bb.querySelector('#newDrop').onclick = () => { dustPos.forEach(d => d.on = true); reset(); };
function reset() { st.rolling = false; st.rollX = 0; st.rollV = 0; st.tilt = 0; tiltS.value = 0; layoutPillars(); layoutDust(); geo = layoutDrop(); }
let geo; reset();

let acc = 0;
S.onFrame((dt) => {
  tiltG.rotation.z = -st.tilt * deg;
  const t = trueAngles();
  if (!st.rolling && st.tilt > t.alpha) { st.rolling = true; toast(`หยดน้ำเริ่มไถลที่มุมเอียง ${st.tilt.toFixed(1)}° (มุมไถล ≈ ${t.alpha.toFixed(1)}°)`); }
  if (st.rolling && st.rollX < 5) {
    st.rollV += 9.8 * Math.sin(st.tilt * deg) * dt * 0.6; st.rollX += st.rollV * dt; drop.position.x = st.rollX; drop.rotation.z -= st.rollV * dt / Math.max(0.3, geo.g.R * geo.s);
    let changed = false; dustPos.forEach(d => { if (d.on && Math.abs(d.x - st.rollX) < geo.g.a * geo.s && Math.abs(d.z) < geo.g.a * geo.s) { d.on = false; changed = true; } }); if (changed) layoutDust();
  }
  needle.visible = !st.rolling;
  acc += dt; if (acc < 0.25) return; acc = 0;
  drawCCD(t, geo.g);
  lab.readout('เครื่องวัดมุมสัมผัส (sessile drop)', {
    'พื้นผิว': st.surf === 'nano' ? `เสานาโน f = ${st.f.toFixed(2)}` : SURF[st.surf].name,
    'มุมสัมผัส θ*': `${(t.theta + gauss(0.4)).toFixed(1)}°`, 'สภาพการเปียก': t.theta >= 150 ? 'ไม่ชอบน้ำยิ่งยวด' : t.theta >= 90 ? 'ไม่ชอบน้ำ' : 'ชอบน้ำ',
    'มุมเอียงแท่น': `${st.tilt.toFixed(1)}°`, 'สถานะหยด': st.rolling ? (st.rollX >= 5 ? 'กลิ้งออกแล้ว' : 'กำลังกลิ้ง') : 'ยึดเกาะ',
    'ฝุ่นที่ถูกชะล้าง': `${dustPos.filter(d => !d.on).length} / ${dustPos.length}`
  });
});
