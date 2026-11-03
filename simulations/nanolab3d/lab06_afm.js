import { LabKit, createScene, slider, select, gauss, fmt, near, plot, toast, THREE } from './labkit.js';

const N = 256;                                   // จำนวนพิกเซลต่อแนว
let RtB = 25, ready = false;   // รัศมีจริงประจำตัวมาจากเซิร์ฟเวอร์ (onParams)
const TIP = { A: { name: 'หัววัด A (ใหม่, R ≈ 8 nm)', R: 8 }, B: { name: 'หัววัด B (ผ่านการใช้งาน, ไม่ทราบรัศมี)', R: RtB } };
const SMP = {
  au20: { name: 'AuNPs-20 บนไมกา', gen: () => 20 + gauss(2.5), n: 34 },
  au40: { name: 'AuNPs-40 บนไมกา', gen: () => 40 + gauss(4), n: 16 },
  mix:  { name: 'AuNPs ขนาดผสม 8–60 nm', gen: () => 8 + Math.random() * 52, n: 26 }
};
const st = { smp: 'mix', tip: 'B', size: 500, lps: 24, line: 0, ex: 2 };
let parts = [], H = new Float32Array(N * N);

function makeSample() {
  parts = []; const L = st.size, g = SMP[st.smp]; let tries = 0;
  while (parts.length < g.n && tries++ < 3000) {
    const D = Math.max(5, g.gen()), x = 30 + Math.random() * (L - 60), y = 30 + Math.random() * (L - 60);
    if (parts.every(p => Math.hypot(p.x - x, p.y - y) > (p.D + D) / 2 + 45)) parts.push({ x, y, D });
  }
  computeImage();
}
/** ภาพความสูงที่ AFM บันทึก = การขยายตัว (dilation) ของพื้นผิวด้วยปลายหัววัดทรงกลมรัศมี Rt */
function computeImage() {
  const L = st.size, px = L / N, Rt = TIP[st.tip].R;
  const rough = new Float32Array(N * N).map(() => gauss(0.35));
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
    let z = (rough[i * N + j] + (rough[i * N + Math.min(N - 1, j + 1)] || 0) + (rough[Math.min(N - 1, i + 1) * N + j] || 0)) / 3;
    const X = j * px, Y = i * px;
    for (const p of parts) {
      const r = p.D / 2, R2 = (r + Rt) ** 2, q = (X - p.x) ** 2 + (Y - p.y) ** 2;
      if (q < R2) z = Math.max(z, Math.sqrt(R2 - q) + r - Rt);
    }
    H[i * N + j] = z + gauss(0.12);
  }
}
function profileAt(i) { return Array.from({ length: N }, (_, j) => H[i * N + j]); }
function analyse(ci, cj) {
  // ปรับหาจุดสูงสุดใกล้ตำแหน่งที่คลิก แล้ววัดความสูงและ FWHM จากเส้นโพรไฟล์แนวนอน
  let bi = ci, bj = cj;
  for (let i = Math.max(0, ci - 12); i < Math.min(N, ci + 13); i++) for (let j = Math.max(0, cj - 12); j < Math.min(N, cj + 13); j++) if (H[i * N + j] > H[bi * N + bj]) { bi = i; bj = j; }
  if (bi >= st.line) return null;
  const pr = profileAt(bi), px = st.size / N;
  const base = [...pr].sort((a, b) => a - b)[Math.floor(N * 0.3)];
  const top = pr[bj], h = top - base; if (h < 2) return null;
  const half = base + h / 2; let a = bj, b = bj;
  while (a > 0 && pr[a] > half) a--; while (b < N - 1 && pr[b] > half) b++;
  const xa = a + (half - pr[a]) / (pr[a + 1] - pr[a]), xb = b - 1 + (pr[b - 1] - half) / (pr[b - 1] - pr[b]);
  return { i: bi, j: bj, h, fwhm: (xb - xa) * px, x: bj * px, y: bi * px, pr, base };
}

const lab = new LabKit({
  id: 'lab06_afm', tag: 'LAB 06', week: 10, clo: 'CLO 3', minRows: 8,
  title: 'กล้องจุลทรรศน์แรงอะตอม (AFM): วัดขนาดอนุภาคนาโนและผลของรัศมีปลายหัววัด',
  intro: `
    <h4>วัตถุประสงค์</h4>
    <ol><li>สแกนภาพพื้นผิวอนุภาคนาโนทองคำบนไมกาด้วย AFM โหมดเคาะ (tapping mode)</li>
    <li>วัดความสูงและความกว้างครึ่งความสูง (FWHM) ของอนุภาคจากเส้นโพรไฟล์</li>
    <li>อธิบายผลการขยายภาพด้านข้างจากรูปร่างปลายหัววัด (tip convolution) และหารัศมีปลายหัววัด</li></ol>
    <h4>ทฤษฎีย่อ</h4>
    <p>AFM วัดความสูงได้แม่นยำระดับอังสตรอม แต่ความกว้างที่เห็นถูกขยายเพราะปลายหัววัดมีขนาดจำกัด สำหรับอนุภาคทรงกลมเส้นผ่านศูนย์กลาง D และปลายหัววัดทรงกลมรัศมี R<sub>t</sub></p>
    <div class="lk-eq">ความสูงที่วัดได้ h ≈ D</div>
    <div class="lk-eq">FWHM² = D² + 4·D·R<sub>t</sub> &nbsp;⇒&nbsp; (FWHM² − h²) = 4R<sub>t</sub> · h</div>
    <p>การสะท้อนเลเซอร์จากหลังคานยื่น (cantilever) ไปยังโฟโตไดโอดสี่ส่วนใช้ตรวจการเปลี่ยนแอมพลิจูดการสั่น ระบบป้อนกลับปรับความสูงของหัววัดให้แอมพลิจูดคงที่ ค่าความสูงนั้นคือภาพภูมิประเทศ</p>
    <h4>ขั้นตอน</h4>
    <ol><li>เลือกตัวอย่าง “ขนาดผสม” และหัววัด B รอสแกนครบ 256 เส้น</li>
    <li><b>คลิกบนภาพความสูง</b> ที่อนุภาค ระบบจะลากเส้นโพรไฟล์ผ่านยอดอนุภาค แล้วกด “บันทึกค่าการวัด”</li>
    <li>วัดอย่างน้อย 8 อนุภาคที่มีขนาดต่างกัน วิเคราะห์กราฟ (FWHM² − h²) กับ h</li>
    <li>เปลี่ยนเป็นตัวอย่าง AuNPs-20 วัดอนุภาค 5 ตัวขึ้นไปเพื่อหาขนาดเฉลี่ย</li></ol>`,
  localParams: rnd => ({ RtB: Math.round(15 + 20 * rnd()) }),
  onParams: p => { RtB = p.RtB; TIP.B.R = RtB; if (ready && st.tip === 'B') restart(); },
  refs: [
    { text: 'Binnig, G., Quate, C. F., Gerber, Ch. (1986). Atomic force microscope. Phys. Rev. Lett. 56, 930–933.', doi: '10.1103/PhysRevLett.56.930' },
    { text: 'Villarrubia, J. S. (1997). Algorithms for scanned probe microscope image simulation, surface reconstruction, and tip estimation. J. Res. NIST 102, 425–454.', doi: '10.6028/jres.102.030' }
  ],
  modelNote: { th: 'ภาพจำลองด้วยการขยายตัว (dilation) ของพื้นผิวด้วยปลายหัววัดทรงกลม ไม่รวมด้านข้างทรงกรวยของหัววัด การเสียรูปของอนุภาค และแรงดูดติดของชั้นน้ำ', en: 'Image = surface dilated by a spherical tip apex; cone flanks, particle deformation and capillary forces are not modelled.' },
  predict: { text: { th: 'เมื่อสแกนอนุภาคทองคำขนาด 20 nm ด้วยหัววัดรัศมี 25 nm ความกว้างที่เห็นในภาพ AFM จะเป็นอย่างไรเมื่อเทียบกับ 20 nm', en: 'Scanning a 20 nm gold particle with a 25 nm-radius tip, how will the apparent width compare with 20 nm?' },
    options: [{ th: 'กว้างกว่า 20 nm ชัดเจน', en: 'Clearly wider than 20 nm' }, { th: 'ประมาณ 20 nm', en: 'About 20 nm' }, { th: 'แคบกว่า 20 nm', en: 'Narrower than 20 nm' }, { th: 'มองไม่เห็นอนุภาค', en: 'Particle invisible' }] },
  en: {
    title: 'Atomic force microscopy (AFM): nanoparticle size and tip radius',
    intro: `<h4>Objectives</h4><ol><li>Scan gold nanoparticles on mica in tapping mode.</li><li>Measure height and FWHM from line profiles.</li><li>Explain tip convolution and determine the tip radius.</li></ol>
      <h4>Theory</h4><div class="lk-eq">Measured height h ≈ D</div><div class="lk-eq">FWHM² = D² + 4·D·Rt ⇒ (FWHM² − h²) = 4Rt·h</div>
      <h4>Procedure</h4><ol><li>Mixed-size sample, tip B; wait for 256 lines.</li><li>Click a particle on the height image, then “Record”.</li><li>Measure ≥ 8 particles of different size.</li><li>Switch to AuNPs-20 and measure ≥ 5 particles.</li></ol>`,
    columns: { smp: 'Sample', tip: 'Tip', h: 'Height h' },
    plots: { tip: '(FWHM² − h²) vs h → tip radius', wh: 'FWHM vs height h' },
    questions: { q1: 'Radius of tip B from the slope', q2: 'Mean particle size of AuNPs-20 from heights', q3: 'Why is the AFM width larger than the true size while the height is accurate?', q4: 'Compare AFM, SEM and TEM: principle, information, sample preparation, limitations', q5: 'An AFM application in agriculture/environment and a nanosafety precaution during sample preparation' },
    options: { q3: ['Van der Waals forces flatten the particle', 'The tip flank touches the particle before the apex is above it (tip convolution)', 'The laser wavelength is larger than the particle', 'The scan rate is always too high'] }
  },
  columns: [
    { key: 'smp', label: 'ตัวอย่าง' }, { key: 'tip', label: 'หัววัด' }, { key: 'x', label: 'x', unit: 'nm', digits: 0 }, { key: 'y', label: 'y', unit: 'nm', digits: 0 },
    { key: 'h', label: 'ความสูง h', unit: 'nm', digits: 2 }, { key: 'w', label: 'FWHM', unit: 'nm', digits: 1 }
  ],
  plots: [
    { id: 'tip', label: '(FWHM² − h²) กับ h → รัศมีปลายหัววัด', x: r => r.h, y: r => r.w ** 2 - r.h ** 2, xLabel: 'h (nm)', yLabel: 'FWHM² − h² (nm²)', fitText: f => `R<sub>t</sub> = ความชัน/4 ≈ ${fmt(f.slope / 4, 1)} nm`, note: 'ใช้แถวที่วัดด้วยหัววัดเดียวกันเท่านั้น' },
    { id: 'wh', label: 'FWHM กับความสูง h', x: r => r.h, y: r => r.w, xLabel: 'h (nm)', yLabel: 'FWHM (nm)', fit: false, note: 'ถ้าไม่มีผลของหัววัด จุดควรอยู่บนเส้น FWHM = h' }
  ],
  questions: [
    { id: 'q1', text: 'รัศมีปลายหัววัด B ที่หาได้จากความชันของกราฟ', unit: 'nm', check: v => near(v, RtB, 0.15) },
    { id: 'q2', text: 'ขนาดเฉลี่ยของอนุภาคในตัวอย่าง AuNPs-20 จากค่าความสูง', unit: 'nm', check: (v, c) => { const r = c.rows.filter(x => x.key === 'au20'); return r.length >= 3 ? near(v, r.reduce((s, x) => s + x.h, 0) / r.length, 0.08) : 0; } },
    { id: 'q3', type: 'choice', text: 'เหตุใดความกว้างของอนุภาคในภาพ AFM จึงมากกว่าขนาดจริง ขณะที่ความสูงใกล้เคียงขนาดจริง', options: ['เพราะแรงแวนเดอร์วาลส์ดึงอนุภาคให้แบนลง', 'เพราะด้านข้างของปลายหัววัดแตะอนุภาคก่อนปลายสุดจะอยู่เหนืออนุภาค (tip convolution)', 'เพราะเลเซอร์มีความยาวคลื่นมากกว่าอนุภาค', 'เพราะความเร็วสแกนสูงเกินไปเสมอ'], correct: 1 },
    { id: 'q4', type: 'text', text: 'เปรียบเทียบ AFM, SEM และ TEM ในด้านหลักการ ข้อมูลที่ได้ (ความสูง/ภาพฉาย/โครงสร้างภายใน) การเตรียมตัวอย่าง และข้อจำกัด', keywords: ['อิเล็กตรอน', 'สุญญากาศ', 'หัววัด', 'ความสูง', 'ความละเอียด', 'นำไฟฟ้า'] },
    { id: 'q5', type: 'text', text: 'ยกตัวอย่างการใช้ AFM ตรวจวัดในงานเกษตรหรือสิ่งแวดล้อม (เช่น ผิวใบพืช สารเคลือบนาโน ถ่านชีวภาพ) และข้อควรระวังด้านความปลอดภัยทางนาโนระหว่างเตรียมตัวอย่าง', keywords: ['ผิว', 'ความขรุขระ', 'อนุภาค', 'ความปลอดภัย', 'ถุงมือ', 'ฝุ่น'] }
  ],
  getParams: () => ({ smp: st.smp, tip: st.tip, size: st.size }),
  canRecord: () => { if (!sel) { toast('คลิกบนภาพความสูงที่อนุภาคก่อน'); return false; } return true; },
  measure: () => {
    const r = { smp: SMP[st.smp].name, key: st.smp, tip: st.tip, x: +sel.x.toFixed(0), y: +sel.y.toFixed(0), h: +sel.h.toFixed(2), w: +sel.fwhm.toFixed(1) };
    sel = null; return r;
  }
});
const nearestPart = (x, y) => parts.reduce((b, p) => (!b || Math.hypot(p.x - x, p.y - y) < Math.hypot(b.x - x, b.y - y) ? p : b), null);

/* ---------- ฉาก 3 มิติ: หัว AFM ---------- */
const S = createScene(lab.stage, { cam: [0.5, 5.2, 7.4], target: [0, 0.4, 0], bg: 0x0a0d14 });
const M = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, metalness: 0.4, roughness: 0.45 }, o));
const base = new THREE.Mesh(new THREE.CylinderGeometry(3.9, 4.1, 0.5, 64), M(0x334155)); base.position.y = -0.35; S.scene.add(base);
const SZ = 5;                                                   // ขนาดภาพในฉาก (หน่วยฉาก)
const geo = new THREE.PlaneGeometry(SZ, SZ, N - 1, N - 1); geo.rotateX(-Math.PI / 2);
const colors = new Float32Array(N * N * 3); geo.setAttribute('color', new THREE.BufferAttribute(colors, 3));
const surf = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, metalness: 0.1 })); S.scene.add(surf);
const tipG = new THREE.Group(); S.scene.add(tipG);
const cant = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.04, 0.32), M(0xcbd5e1, { metalness: 0.9, roughness: 0.15 })); cant.position.set(-0.8, 0.5, 0); tipG.add(cant);
const chip = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.3, 0.9), M(0x64748b)); chip.position.set(-2.0, 0.6, 0); tipG.add(chip);
const tipCone = new THREE.Mesh(new THREE.ConeGeometry(0.1, 0.42, 24), M(0xe2e8f0, { metalness: 0.8 })); tipCone.rotation.x = Math.PI; tipCone.position.set(0, 0.27, 0); tipG.add(tipCone);
const laserMat = new THREE.LineBasicMaterial({ color: 0xff2d2d });
const laser = new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()]), laserMat); S.scene.add(laser);
const pd = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.5, 0.1), M(0x111827)); pd.position.set(1.6, 3.0, 0); pd.lookAt(0, 0.6, 0); S.scene.add(pd);
const ld = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.5, 16), M(0x991b1b)); ld.position.set(-1.6, 3.0, 0); S.scene.add(ld);
const zColor = (z, zmax) => { const t = Math.max(0, Math.min(1, z / zmax)); return [0.12 + 0.88 * Math.min(1, t * 1.4), 0.06 + 0.8 * t ** 1.3, 0.02 + 0.5 * t ** 3]; };
function updateSurface(fromRow = 0) {
  const pos = geo.attributes.position.array, zmax = 60, k = SZ / st.size * st.ex;
  for (let i = fromRow; i < N; i++) for (let j = 0; j < N; j++) {
    const v = i * N + j, on = i < st.line, z = on ? H[v] : 0;
    pos[v * 3 + 1] = z * k; const c = on ? zColor(z, zmax) : [0.08, 0.1, 0.14]; colors[v * 3] = c[0]; colors[v * 3 + 1] = c[1]; colors[v * 3 + 2] = c[2];
  }
  geo.attributes.position.needsUpdate = true; geo.attributes.color.needsUpdate = true; geo.computeVertexNormals();
}

/* ---------- ภาพ 2 มิติ + เส้นโพรไฟล์ ---------- */
const inset = document.createElement('div'); inset.className = 'lk-inset';
inset.innerHTML = '<p class="t">ภาพความสูง (คลิกที่อนุภาค) • เส้นโพรไฟล์ผ่านยอดอนุภาค</p><div style="display:flex;gap:8px"><canvas id="img" width="256" height="256" style="width:210px;height:210px;cursor:crosshair;image-rendering:pixelated;border-radius:6px;flex:none"></canvas><canvas id="prof" style="flex:1;min-width:0;width:100%;height:210px"></canvas></div>';
lab.stage.appendChild(inset);
const img = inset.querySelector('#img'), prof = inset.querySelector('#prof'), ig = img.getContext('2d'), idata = ig.createImageData(N, N);
function drawImage() {
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
    const v = i * N + j, c = i < st.line ? zColor(H[v], 60) : [0.05, 0.06, 0.09];
    idata.data[v * 4] = c[0] * 255; idata.data[v * 4 + 1] = c[1] * 255; idata.data[v * 4 + 2] = c[2] * 255; idata.data[v * 4 + 3] = 255;
  }
  ig.putImageData(idata, 0, 0);
  if (sel) { ig.strokeStyle = '#22d3ee'; ig.beginPath(); ig.moveTo(0, sel.i + 0.5); ig.lineTo(N, sel.i + 0.5); ig.stroke(); ig.strokeRect(sel.j - 8, sel.i - 8, 16, 16); }
  ig.fillStyle = '#fff'; ig.fillRect(N - 70, N - 14, N / 5, 3);
  ig.font = '10px monospace'; ig.fillText(`${Math.round(st.size / 5)} nm`, N - 70, N - 18);
}
let sel = null;
img.addEventListener('click', e => {
  const r = img.getBoundingClientRect(), j = Math.floor((e.clientX - r.left) / r.width * N), i = Math.floor((e.clientY - r.top) / r.height * N);
  const a = analyse(i, j); if (!a) { toast('ไม่พบอนุภาคบริเวณนี้ หรือยังสแกนไม่ถึง'); return; }
  sel = a; drawImage(); drawProfile();
  toast(`ความสูง ${a.h.toFixed(2)} nm • FWHM ${a.fwhm.toFixed(1)} nm — กด “บันทึกค่าการวัด”`, 3500);
});
function drawProfile() {
  if (!sel) { plot(prof, { series: [{ x: [0, st.size], y: [0, 0], color: '#475569' }], xLabel: 'x (nm)', yLabel: 'z (nm)' }); return; }
  const px = st.size / N, j0 = Math.max(0, sel.j - 40), j1 = Math.min(N, sel.j + 41);
  const xs = [], ys = []; for (let j = j0; j < j1; j++) { xs.push(j * px); ys.push(sel.pr[j]); }
  const hm = sel.base + sel.h / 2;
  plot(prof, { series: [{ x: xs, y: ys, color: '#fbbf24', width: 1.8 }, { x: [xs[0], xs[xs.length - 1]], y: [hm, hm], color: '#22d3ee', dash: [4, 3], width: 1 }], xLabel: 'x (nm)', yLabel: 'z (nm)', yZero: true });
}

/* ---------- แผงควบคุม ---------- */
const restart = () => { st.line = 0; sel = null; makeSample(); updateSurface(); drawImage(); drawProfile(); };
select(lab.ctrl, { id: 'smp', label: 'ตัวอย่าง', value: st.smp, options: Object.entries(SMP).map(([k, v]) => ({ value: k, label: v.name })), onChange: v => { st.smp = v; restart(); } });
select(lab.ctrl, { id: 'tip', label: 'หัววัด (cantilever)', value: st.tip, options: Object.entries(TIP).map(([k, v]) => ({ value: k, label: v.name })), onChange: v => { st.tip = v; restart(); } });
select(lab.ctrl, { id: 'size', label: 'ขนาดพื้นที่สแกน', value: String(st.size), options: [{ value: '500', label: '500 nm × 500 nm (1.95 nm/พิกเซล)' }, { value: '1000', label: '1 µm × 1 µm (3.9 nm/พิกเซล)' }], onChange: v => { st.size = +v; restart(); } });
slider(lab.ctrl, { id: 'lps', label: 'ความเร็วสแกน', min: 2, max: 64, step: 1, value: st.lps, unit: 'เส้น/วินาที', digits: 0, onInput: v => st.lps = v });
slider(lab.ctrl, { id: 'ex', label: 'การขยายแกนตั้ง (ภาพ 3 มิติ)', min: 1, max: 10, step: 0.5, value: st.ex, unit: '×', digits: 1, onInput: v => { st.ex = v; updateSurface(); } });
const bb = document.createElement('div'); bb.className = 'lk-btnrow'; bb.innerHTML = '<button class="lk-btn alt" id="rescan">ย้ายตำแหน่งและสแกนใหม่</button>'; lab.ctrl.appendChild(bb);
bb.querySelector('#rescan').onclick = restart;
restart(); ready = true;

let acc = 0, lineF = 0;
S.onFrame((dt, t) => {
  if (st.line < N) {
    const prev = st.line; lineF += st.lps * dt; const add = Math.floor(lineF); lineF -= add;
    if (add > 0) { st.line = Math.min(N, st.line + add); updateSurface(Math.max(0, prev - 1)); drawImage(); }
  }
  const i = Math.min(N - 1, st.line), frac = (t * st.lps) % 1, j = Math.floor((Math.floor(t * st.lps) % 2 ? 1 - frac : frac) * (N - 1));
  const x = -SZ / 2 + j / (N - 1) * SZ, z = -SZ / 2 + i / (N - 1) * SZ, hz = H[i * N + j] * SZ / st.size * st.ex;
  const osc = 0.02 * Math.sin(t * 90);
  tipG.position.set(x, hz + osc, z);
  const pA = ld.position.clone(), pB = new THREE.Vector3(x - 0.2, hz + 0.55, z), pC = pd.position.clone();
  laser.geometry.setFromPoints([pA, pB, pC]);
  acc += dt; if (acc < 0.2) return; acc = 0;
  lab.readout('ตัวควบคุม AFM (tapping mode)', {
    'เส้นสแกน': `${Math.min(st.line, N)} / ${N}`, 'หัววัด': st.tip === 'A' ? 'A (R ≈ 8 nm)' : 'B (ไม่ทราบ R)',
    'ความถี่สั่นพ้อง': `${(300 + gauss(0.3)).toFixed(1)} kHz`, 'แอมพลิจูด / setpoint': `${(20 + gauss(0.2)).toFixed(1)} / 16.0 nm`,
    'ความสูง Z ณ ปลายหัววัด': `${H[i * N + j].toFixed(2)} nm`, 'อนุภาคที่เลือก': sel ? `h ${sel.h.toFixed(2)} • FWHM ${sel.fwhm.toFixed(1)} nm` : '—'
  });
});
