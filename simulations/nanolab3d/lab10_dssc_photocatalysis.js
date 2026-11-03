import { LabKit, createScene, slider, select, gauss, fmt, near, plot, toast, L, THREE } from './labkit.js';

/* DSSC: แบบจำลองไดโอดเดี่ยว พื้นที่ 1 cm² (mA, V, Ω) • Iph = Jmax(1−e^(−t/6))G • I0 = 2×10⁻⁶(t/10)·f_rec • n = 1.8, Rs = 12 Ω, Rsh = 2500 Ω
   Photocatalysis: A(t) = A0·e^(−kt) ที่ 664 nm (เมทิลีนบลู) */
const DYE = {
  N719: { name: { th: 'สีย้อมรูทีเนียม N719 (มาตรฐาน)', en: 'Ruthenium dye N719 (standard)' }, J: 16.0, rec: 1.0, col: 0x7f1d1d },
  antho: { name: { th: 'แอนโทไซยานินจากเปลือกมังคุด/ดอกอัญชัน', en: 'Anthocyanin (mangosteen peel / butterfly pea)' }, J: 1.6, rec: 5.0, col: 0x581c87 },
  chloro: { name: { th: 'คลอโรฟิลล์จากใบเตย', en: 'Chlorophyll (pandan leaf)' }, J: 0.9, rec: 6.0, col: 0x166534 }
};
const CAT = { none: { name: { th: 'ไม่มีตัวเร่ง (โฟโตไลซิส)', en: 'No catalyst (photolysis)' } }, P25: { name: { th: 'TiO₂ P25 (อนาเทส/รูไทล์)', en: 'TiO₂ P25' } }, ZnO: { name: { th: 'ZnO นาโน', en: 'Nano ZnO' } }, NTiO2: { name: { th: 'TiO₂ เจือไนโตรเจน (N-TiO₂)', en: 'N-doped TiO₂' } } };
const KTAB = { none: { uv: 0.0025, vis: 0.0008, dark: 0 }, P25: { uv: 0.045, vis: 0.004, dark: 0.0008 }, ZnO: { uv: 0.038, vis: 0.003, dark: 0.0008 }, NTiO2: { uv: 0.040, vis: 0.018, dark: 0.0008 } };
const st = { mode: 'dssc', dye: 'N719', t: 12, G: 1.0, R: 100, cat: 'P25', light: 'uv', load: 1.0, tmin: 0, speed: 30, running: false, A0: 1.20 };

function dsscModel(dye = st.dye, t = st.t, G = st.G) {
  const d = DYE[dye], Iph = d.J * (1 - Math.exp(-t / 6)) * G, I0 = 2e-6 * (t / 10) * d.rec, nVt = 1.8 * 0.025693, Rs = 12, Rsh = 2500;
  const vj = I => { let a = 0, b = 1.5; for (let k = 0; k < 60; k++) { const m = (a + b) / 2; (Iph - I0 * (Math.exp(m / nVt) - 1) - m * 1000 / Rsh - I > 0) ? a = m : b = m; } return (a + b) / 2; };
  const atLoad = R => { let a = 0, b = Iph; for (let k = 0; k < 60; k++) { const m = (a + b) / 2; (vj(m) - m * Rs / 1000 - m * R / 1000 > 0) ? a = m : b = m; } const I = (a + b) / 2; return { I, V: I * R / 1000 }; };
  const curve = []; let pmax = 0, isc = 0;
  for (let k = 0; k <= 200; k++) { const I = Iph * k / 200, V = vj(I) - I * Rs / 1000; if (V < 0) break; curve.push([V, I]); pmax = Math.max(pmax, V * I); }
  { let a = 0, b = Iph; for (let k = 0; k < 60; k++) { const m = (a + b) / 2; (vj(m) - m * Rs / 1000 > 0) ? a = m : b = m; } isc = (a + b) / 2; }
  const voc = vj(0);
  return { atLoad, curve, isc, voc, pmax, ff: pmax / (voc * isc), eta: 100 * pmax / (100 * G) };
}
const kRate = (cat = st.cat, light = st.light, load = st.load) => cat === 'none' ? KTAB.none[light] : KTAB[cat][light] * Math.pow(Math.min(load, 1.5), 0.8);
const absNow = () => st.A0 * Math.exp(-kRate() * st.tmin);

const lab = new LabKit({
  id: 'lab10_dssc_photocatalysis', tag: 'LAB 10', week: 11, clo: 'CLO 4', minRows: 10,
  title: 'นาโนเทคโนโลยีพลังงานสะอาด: เซลล์ DSSC และการย่อยสลายสีย้อมด้วย TiO₂',
  intro: `
    <h4>วัตถุประสงค์</h4>
    <ol><li>วัดเส้นโค้งกระแส–แรงดัน (I–V) ของเซลล์แสงอาทิตย์ชนิดสีย้อมไวแสง หาค่า Isc, Voc, FF และประสิทธิภาพ η</li>
    <li>เปรียบเทียบสีย้อมมาตรฐาน N719 กับสีย้อมธรรมชาติจากพืชท้องถิ่นจันทบุรี (มังคุด อัญชัน ใบเตย)</li>
    <li>วัดจลนพลศาสตร์การย่อยสลายเมทิลีนบลูด้วยอนุภาคนาโน TiO₂/ZnO หาค่าคงที่อัตรา k และครึ่งชีวิต</li></ol>
    <h4>ทฤษฎีย่อ</h4>
    <div class="lk-eq">FF = P_max / (V_oc · I_sc) • η = P_max / P_in × 100% (P_in = 100 mW/cm² ที่ 1 sun)</div>
    <div class="lk-eq">ln(A₀/A) = k·t (ปฏิกิริยาอันดับหนึ่งเทียม) • t½ = ln2 / k</div>
    <p>ชั้น TiO₂ รูพรุนระดับนาโนมีพื้นที่ผิวสูงมาก ช่วยให้ดูดซับสีย้อมได้มาก อิเล็กตรอนจากสีย้อมที่ถูกกระตุ้นถูกฉีดเข้าแถบการนำของ TiO₂ ส่วนในตัวเร่งปฏิกิริยาเชิงแสง คู่อิเล็กตรอน–โฮลบนผิว TiO₂ สร้างอนุมูลไฮดรอกซิลที่ย่อยสลายสารอินทรีย์</p>
    <h4>ขั้นตอน</h4>
    <ol><li>ตอนที่ 1 (DSSC): N719, t = 12 µm, 1 sun ปรับตัวต้านทานโหลดจาก 10 Ω ถึง 100 kΩ อย่างน้อย 8 ค่า บันทึกทุกค่า แล้วทำซ้ำกับสีย้อมธรรมชาติ</li>
    <li>ตอนที่ 2 (ตัวเร่ง): TiO₂ P25 1 g/L ภายใต้ UV เริ่มฉายแสง เก็บตัวอย่างวัดค่าการดูดกลืนทุก ~10 นาที อย่างน้อย 6 จุด</li>
    <li>เปรียบเทียบกับ N-TiO₂ ภายใต้แสงที่ตามองเห็น</li></ol>
    <p class="lk-note">ความปลอดภัย: ผงนาโน TiO₂ ต้องชั่งในตู้ดูดควันและสวมหน้ากาก N95 หลีกเลี่ยงการสูดดม แสง UV ต้องใช้แว่นป้องกัน</p>`,
  refs: [
    { text: "O'Regan, B., Grätzel, M. (1991). A low-cost, high-efficiency solar cell based on dye-sensitized colloidal TiO₂ films. Nature 353, 737–740.", doi: '10.1038/353737a0' },
    { text: 'Hao, S., Wu, J., Huang, Y., Lin, J. (2006). Natural dyes as photosensitizers for dye-sensitized solar cell. Solar Energy 80, 209–214.', doi: '10.1016/j.solener.2005.05.009' },
    { text: 'Houas, A., Lachheb, H., Ksibi, M., Elaloui, E., Guillard, C., Herrmann, J.-M. (2001). Photocatalytic degradation pathway of methylene blue in water. Appl. Catal. B 31, 145–157.', doi: '10.1016/S0926-3373(00)00276-9' },
    { text: 'Asahi, R., Morikawa, T., Ohwaki, T., Aoki, K., Taga, Y. (2001). Visible-light photocatalysis in nitrogen-doped titanium oxides. Science 293, 269–271.', doi: '10.1126/science.1061051' }
  ],
  modelNote: { th: 'พารามิเตอร์เซลล์ (Jmax, I0, n, Rs, Rsh) และค่าคงที่อัตรา k เป็นค่าเพื่อการสอนที่ปรับให้อยู่ในช่วงที่รายงานในวรรณกรรม (N719 ~7%, สีย้อมธรรมชาติ ~0.3–0.6%) ไม่ได้มาจากการวัดของห้องปฏิบัติการนี้', en: 'Cell parameters and rate constants are teaching values within literature ranges (N719 ~7%, natural dyes ~0.3–0.6%), not measured in this laboratory.' },
  predict: { text: { th: 'เซลล์ DSSC ที่ใช้สีย้อมแอนโทไซยานินจากเปลือกมังคุดจะมีประสิทธิภาพเทียบกับสีย้อม N719 อย่างไร', en: 'How will a DSSC with mangosteen-peel anthocyanin compare in efficiency with N719?' },
    options: [{ th: 'ต่ำกว่ามาก (น้อยกว่า 1 ใน 5)', en: 'Much lower (< one fifth)' }, { th: 'ใกล้เคียงกัน', en: 'About the same' }, { th: 'สูงกว่า เพราะเป็นสีธรรมชาติ', en: 'Higher: natural dye' }, { th: 'ไม่ผลิตไฟฟ้าเลย', en: 'No power at all' }] },
  columns: [
    { key: 'exp', label: 'การทดลอง' }, { key: 'cond', label: 'เงื่อนไข' },
    { key: 'Rl', label: 'โหลด R', unit: 'Ω', digits: 0 }, { key: 'V', label: 'V', unit: 'V', digits: 4 }, { key: 'I', label: 'I', unit: 'mA', digits: 4 }, { key: 'P', label: 'P = VI', unit: 'mW', digits: 4 },
    { key: 'tm', label: 'เวลา t', unit: 'min', digits: 1 }, { key: 'A', label: 'A (664 nm)', digits: 4 }, { key: 'lnA', label: 'ln(A₀/A)', digits: 4 }
  ],
  plots: [
    { id: 'iv', label: { th: 'ตอนที่ 1: เส้นโค้ง I–V', en: 'Part 1: I–V curve' }, x: r => (r.exp === 'DSSC' ? r.V : NaN), y: r => (r.exp === 'DSSC' ? r.I : NaN), xLabel: 'V (V)', yLabel: 'I (mA)', fit: false,
      ref: () => { const m = dsscModel(); return { x: m.curve.map(p => p[0]), y: m.curve.map(p => p[1]), label: { th: 'เส้นโค้งของเซลล์ที่ตั้งค่าอยู่', en: 'current cell setting' } }; },
      note: { th: 'หา Isc (V ≈ 0) และ Voc (I ≈ 0) จากจุดปลายทั้งสอง ใช้กราฟ P–V หา P_max', en: 'Read Isc (V ≈ 0) and Voc (I ≈ 0) from the ends; use the P–V plot for P_max' } },
    { id: 'pv', label: { th: 'ตอนที่ 1: กำลังไฟฟ้า P–V', en: 'Part 1: power P–V' }, x: r => (r.exp === 'DSSC' ? r.V : NaN), y: r => (r.exp === 'DSSC' ? r.P : NaN), xLabel: 'V (V)', yLabel: 'P (mW)', fit: false },
    { id: 'kin', label: { th: 'ตอนที่ 2: ln(A₀/A) กับเวลา → k', en: 'Part 2: ln(A₀/A) vs time → k' }, x: r => (r.exp === 'PC' ? r.tm : NaN), y: r => (r.exp === 'PC' ? r.lnA : NaN), xLabel: 't (min)', yLabel: 'ln(A₀/A)',
      fitText: f => `k ≈ ${fmt(f.slope, 4)} min⁻¹ • t½ = ln2/k ≈ ${fmt(Math.log(2) / f.slope, 1)} min`,
      hint: rows => new Set(rows.filter(r => r.exp === 'PC').map(r => r.cond)).size > 1 ? { th: 'มีหลายเงื่อนไขตัวเร่งปนกัน วิเคราะห์ทีละชุด', en: 'Several catalyst conditions mixed; analyse one at a time' } : null }
  ],
  questions: [
    { id: 'q1', text: 'ประสิทธิภาพ η ของเซลล์ N719 (t = 12 µm, 1 sun, พื้นที่ 1 cm²)', unit: '%', check: v => near(v, dsscModel('N719', 12, 1).eta, 0.08) },
    { id: 'q2', text: 'Fill factor (FF) ของเซลล์ N719 เดียวกัน', check: v => near(v, dsscModel('N719', 12, 1).ff, 0.06) },
    { id: 'q3', text: 'ค่าคงที่อัตรา k ของ TiO₂ P25 1 g/L ภายใต้ UV', unit: 'min⁻¹', check: v => near(v, kRate('P25', 'uv', 1), 0.10) },
    { id: 'q4', text: 'ครึ่งชีวิตของเมทิลีนบลูในเงื่อนไขข้อ 3', unit: 'min', check: v => near(v, Math.log(2) / kRate('P25', 'uv', 1), 0.10) },
    { id: 'q5', type: 'choice', text: 'เหตุใด N-TiO₂ จึงเร่งการย่อยสลายภายใต้แสงที่ตามองเห็นได้ดีกว่า TiO₂ P25', options: ['เพราะมีพื้นที่ผิวมากกว่าเสมอ', 'เพราะไนโตรเจนดูดซับสีย้อมได้ดี', 'เพราะการเจือไนโตรเจนสร้างระดับพลังงานใหม่เหนือแถบวาเลนซ์ ทำให้ช่องว่างแถบพลังงานประสิทธิผลแคบลงจนดูดกลืนแสงที่ตามองเห็นได้', 'เพราะไนโตรเจนเป็นสารออกซิไดซ์'], correct: 2 },
    { id: 'q6', type: 'text', text: 'วิเคราะห์ความเป็นไปได้ของการใช้สีย้อมธรรมชาติจากพืชในจังหวัดจันทบุรี (เช่น เปลือกมังคุด ดอกอัญชัน) ใน DSSC และการใช้ TiO₂ บำบัดน้ำเสียจากฟาร์ม พร้อมประเด็นความปลอดภัยของผงนาโน TiO₂', keywords: ['แอนโทไซยานิน', 'มังคุด', 'อัญชัน', 'สีย้อม', 'TiO2', 'สูดดม', 'ความปลอดภัย'] }
  ],
  en: {
    title: 'Clean-energy nanotechnology: DSSC and TiO₂ photocatalytic dye degradation',
    intro: `<h4>Objectives</h4><ol><li>Measure DSSC I–V curves; find Isc, Voc, FF and η.</li><li>Compare N719 with natural dyes from Chanthaburi plants (mangosteen, butterfly pea, pandan).</li><li>Measure methylene-blue degradation kinetics with TiO₂/ZnO and obtain k and half-life.</li></ol>
      <h4>Theory</h4><div class="lk-eq">FF = Pmax/(Voc·Isc) • η = Pmax/Pin × 100% (100 mW/cm²)</div><div class="lk-eq">ln(A₀/A) = k·t • t½ = ln2/k</div>
      <h4>Procedure</h4><ol><li>Part 1: N719, 12 µm, 1 sun; vary load 10 Ω–100 kΩ (≥ 8 values); repeat with a natural dye.</li><li>Part 2: P25 1 g/L under UV; sample every ~10 min (≥ 6 points).</li><li>Compare N-TiO₂ under visible light.</li></ol>
      <p class="lk-note">Safety: weigh TiO₂ nanopowder in a fume hood with an N95 mask; wear UV goggles.</p>`,
    columns: { exp: 'Experiment', cond: 'Condition', Rl: 'Load R', tm: 'Time t' },
    questions: { q1: 'Efficiency η of the N719 cell (12 µm, 1 sun, 1 cm²)', q2: 'Fill factor of the same cell', q3: 'Rate constant k for P25 1 g/L under UV', q4: 'Half-life of methylene blue in condition 3', q5: 'Why does N-TiO₂ work better than P25 under visible light?', q6: 'Feasibility of Chanthaburi natural dyes in DSSCs and TiO₂ for farm wastewater, plus TiO₂ nanopowder safety' },
    options: { q5: ['It always has more surface area', 'Nitrogen adsorbs the dye', 'N doping creates states above the valence band, narrowing the effective gap to absorb visible light', 'Nitrogen is an oxidant'] }
  },
  getParams: () => ({ mode: st.mode, dye: st.dye, t: st.t, G: st.G, cat: st.cat, light: st.light, load: st.load }),
  canRecord: () => { if (st.mode === 'pc' && st.tmin <= 0 && lab.rows.some(r => r.exp === 'PC' && r.cond === pcCond())) { toast(L({ th: 'บันทึก t = 0 แล้ว เริ่มฉายแสงก่อนเก็บตัวอย่างถัดไป', en: 't = 0 already recorded; start irradiation first' })); return false; } return true; },
  measure: () => {
    if (st.mode === 'dssc') {
      const o = dsscModel().atLoad(st.R), V = o.V * (1 + gauss(0.004)), I = o.I * (1 + gauss(0.004));
      return { exp: 'DSSC', cond: `${st.dye}, ${st.t} µm, ${st.G.toFixed(2)} sun`, Rl: st.R, V: +V.toFixed(5), I: +I.toFixed(5), P: +(V * I).toFixed(5), tm: '', A: '', lnA: '' };
    }
    const A = absNow() + gauss(0.004);
    return { exp: 'PC', cond: pcCond(), Rl: '', V: '', I: '', P: '', tm: +st.tmin.toFixed(1), A: +A.toFixed(4), lnA: +Math.log(st.A0 / A).toFixed(4) };
  }
});
function pcCond() { return `${st.cat}, ${st.light}, ${st.load.toFixed(2)} g/L`; }

/* ---------- ฉาก 3 มิติ ---------- */
const S = createScene(lab.stage, { cam: [0.5, 4.2, 9.2], target: [0, 1.2, 0], bg: 0x0a0e17 });
const Mt = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, metalness: 0.3, roughness: 0.5 }, o));
const bench = new THREE.Mesh(new THREE.BoxGeometry(14, 0.3, 5), Mt(0x1e293b)); bench.position.y = -0.15; S.scene.add(bench);
// ฝั่ง DSSC
const dssc = new THREE.Group(); dssc.position.set(-3, 0, 0); S.scene.add(dssc);
const glassM = new THREE.MeshPhysicalMaterial({ color: 0xdbeafe, transparent: true, opacity: 0.35, roughness: 0.05 });
const g1 = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.06, 2.2), glassM); g1.position.y = 1.15; dssc.add(g1);
const g2 = g1.clone(); g2.position.y = 0.95; dssc.add(g2);
const dyeLayer = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.08, 1.6), Mt(DYE.N719.col, { roughness: 0.8 })); dyeLayer.position.y = 1.05; dssc.add(dyeLayer);
const stand = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.9, 0.3), Mt(0x475569)); stand.position.y = 0.45; dssc.add(stand);
const sun = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 0.7, 0.5, 32), Mt(0x334155)); sun.position.set(0, 3.6, 0); dssc.add(sun);
const sunBeam = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 1.1, 2.3, 32, 1, true), new THREE.MeshBasicMaterial({ color: 0xfff7cc, transparent: true, opacity: 0.18, side: THREE.DoubleSide, depthWrite: false })); sunBeam.position.set(0, 2.25, 0); dssc.add(sunBeam);
const meter = new THREE.Mesh(new THREE.BoxGeometry(1.2, 0.8, 0.5), Mt(0xfacc15)); meter.position.set(1.9, 0.4, 0.8); dssc.add(meter);
const lcdC = document.createElement('canvas'); lcdC.width = 256; lcdC.height = 128; const lcdT = new THREE.CanvasTexture(lcdC);
const lcd = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 0.5), new THREE.MeshBasicMaterial({ map: lcdT })); lcd.position.set(1.9, 0.5, 1.06); dssc.add(lcd);
// ฝั่งตัวเร่งปฏิกิริยา
const pc = new THREE.Group(); pc.position.set(3, 0, 0); S.scene.add(pc);
const beaker = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 0.9, 1.8, 48, 1, true), new THREE.MeshPhysicalMaterial({ color: 0xe0f2fe, transparent: true, opacity: 0.18, side: THREE.DoubleSide, depthWrite: false })); beaker.position.y = 0.9; pc.add(beaker);
const solM = new THREE.MeshPhysicalMaterial({ color: 0x1d4ed8, transparent: true, opacity: 0.85, roughness: 0.2 });
const sol = new THREE.Mesh(new THREE.CylinderGeometry(0.86, 0.86, 1.4, 48), solM); sol.position.y = 0.72; pc.add(sol);
const stir = new THREE.Mesh(new THREE.CapsuleGeometry(0.06, 0.4, 6, 12), Mt(0xf8fafc)); stir.rotation.z = Math.PI / 2; stir.position.y = 0.1; pc.add(stir);
const lampP = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.25, 0.8), Mt(0x1f2937)); lampP.position.set(0, 3.2, 0); pc.add(lampP);
const lampGlow = new THREE.Mesh(new THREE.BoxGeometry(2.0, 0.05, 0.6), new THREE.MeshBasicMaterial({ color: 0xa78bfa })); lampGlow.position.set(0, 3.06, 0); pc.add(lampGlow);
const pcBeam = new THREE.Mesh(new THREE.BoxGeometry(2.0, 1.4, 0.6), new THREE.MeshBasicMaterial({ color: 0xa78bfa, transparent: true, opacity: 0.12, depthWrite: false })); pcBeam.position.set(0, 2.3, 0); pc.add(pcBeam);
const parts = new THREE.InstancedMesh(new THREE.SphereGeometry(0.025, 6, 4), Mt(0xffffff), 200); pc.add(parts);
const pp = Array.from({ length: 200 }, () => ({ r: Math.random() * 0.8, a: Math.random() * 6.28, y: 0.1 + Math.random() * 1.3 }));

const inset = document.createElement('div'); inset.className = 'lk-inset';
inset.innerHTML = '<p class="t" id="insT"></p><canvas id="ins"></canvas>'; lab.stage.appendChild(inset); const ins = inset.querySelector('#ins');

/* ---------- แผงควบคุม ---------- */
const groups = {};
const sec = (k, title) => { const d = document.createElement('div'); d.innerHTML = `<h3 class="h3" style="margin-top:10px">${L(title)}</h3>`; lab.ctrl.appendChild(d); groups[k] = d; return d; };
select(lab.ctrl, { id: 'mode', label: { th: 'การทดลอง', en: 'Experiment' }, value: st.mode, options: [{ value: 'dssc', label: { th: 'ตอนที่ 1: เซลล์ DSSC', en: 'Part 1: DSSC' } }, { value: 'pc', label: { th: 'ตอนที่ 2: ตัวเร่งปฏิกิริยาเชิงแสง', en: 'Part 2: photocatalysis' } }], onChange: v => { st.mode = v; showGroups(); } });
const gD = sec('dssc', { th: 'เซลล์ DSSC (1 cm²)', en: 'DSSC (1 cm²)' });
select(gD, { id: 'dye', label: { th: 'สีย้อมไวแสง', en: 'Sensitiser dye' }, value: st.dye, options: Object.keys(DYE).map(k => ({ value: k, label: DYE[k].name })), onChange: v => { st.dye = v; dyeLayer.material.color.set(DYE[v].col); } });
slider(gD, { id: 'th', label: { th: 'ความหนาฟิล์ม TiO₂ นาโนรูพรุน', en: 'Mesoporous TiO₂ thickness' }, min: 2, max: 16, step: 1, value: st.t, unit: 'µm', digits: 0, onInput: v => st.t = v });
slider(gD, { id: 'G', label: { th: 'ความเข้มแสง (AM1.5)', en: 'Irradiance (AM1.5)' }, min: 0.2, max: 1.0, step: 0.05, value: st.G, unit: 'sun', digits: 2, onInput: v => st.G = v });
slider(gD, { id: 'Rl', label: { th: 'ตัวต้านทานโหลด log₁₀(R/Ω)', en: 'Load resistor log₁₀(R/Ω)' }, min: 1, max: 5, step: 0.05, value: 2, digits: 2, onInput: v => st.R = Math.round(10 ** v) });
const gP = sec('pc', { th: 'ตัวเร่งปฏิกิริยาเชิงแสง (MB 10 ppm, 100 mL)', en: 'Photocatalysis (MB 10 ppm, 100 mL)' });
select(gP, { id: 'cat', label: { th: 'ตัวเร่งปฏิกิริยา', en: 'Catalyst' }, value: st.cat, options: Object.keys(CAT).map(k => ({ value: k, label: CAT[k].name })), onChange: v => { st.cat = v; resetPC(); } });
select(gP, { id: 'light', label: { th: 'แหล่งแสง', en: 'Light source' }, value: st.light, options: [{ value: 'uv', label: { th: 'UV-A 365 nm', en: 'UV-A 365 nm' } }, { value: 'vis', label: { th: 'แสงที่ตามองเห็น (LED ขาว)', en: 'Visible (white LED)' } }, { value: 'dark', label: { th: 'มืด (ควบคุมการดูดซับ)', en: 'Dark (adsorption control)' } }], onChange: v => { st.light = v; resetPC(); } });
slider(gP, { id: 'load', label: { th: 'ปริมาณตัวเร่ง', en: 'Catalyst loading' }, min: 0.25, max: 2, step: 0.25, value: st.load, unit: 'g/L', digits: 2, onInput: v => { st.load = v; resetPC(); } });
slider(gP, { id: 'spd', label: { th: 'อัตราเร่งเวลา', en: 'Time acceleration' }, min: 1, max: 120, step: 1, value: st.speed, unit: '×', digits: 0, onInput: v => st.speed = v });
const pb = document.createElement('div'); pb.className = 'lk-btnrow'; pb.innerHTML = `<button class="lk-btn" id="run">${L({ th: 'เริ่ม/หยุดฉายแสง', en: 'Start/stop irradiation' })}</button><button class="lk-btn alt" id="rst">${L({ th: 'เตรียมสารละลายใหม่', en: 'New solution' })}</button>`; gP.appendChild(pb);
pb.querySelector('#run').onclick = () => { st.running = !st.running; };
pb.querySelector('#rst').onclick = resetPC;
function resetPC() { st.tmin = 0; st.running = false; }
function showGroups() { gD.hidden = st.mode !== 'dssc'; gP.hidden = st.mode !== 'pc'; S.controls.target.set(st.mode === 'dssc' ? -3 : 3, 1.2, 0); }
showGroups();

let acc = 0;
S.onFrame((dt, t) => {
  if (st.mode === 'pc' && st.running) st.tmin += dt * st.speed / 60;
  const A = absNow(); solM.color.setRGB(0.85 - 0.6 * Math.min(1, A / 1.2), 0.9 - 0.65 * Math.min(1, A / 1.2), 0.95); solM.opacity = 0.35 + 0.5 * Math.min(1, A / 1.2);
  stir.rotation.y += dt * 8; lampGlow.material.color.set(st.light === 'uv' ? 0xa78bfa : st.light === 'vis' ? 0xfef9c3 : 0x111827); pcBeam.visible = st.light !== 'dark' && st.running; pcBeam.material.color.copy(lampGlow.material.color);
  const m4 = new THREE.Matrix4(); pp.forEach((p, i) => { p.a += dt * 2; m4.makeTranslation(p.r * Math.cos(p.a), p.y + 0.02 * Math.sin(t * 5 + i), p.r * Math.sin(p.a)); parts.setMatrixAt(i, st.cat === 'none' ? m4.makeScale(0, 0, 0) : m4); }); parts.instanceMatrix.needsUpdate = true;
  sunBeam.material.opacity = 0.06 + 0.2 * st.G;
  acc += dt; if (acc < 0.25) return; acc = 0;
  if (st.mode === 'dssc') {
    const m = dsscModel(), o = m.atLoad(st.R), V = o.V * (1 + gauss(0.002)), I = o.I * (1 + gauss(0.002));
    document.getElementById('insT').textContent = L({ th: 'เส้นโค้ง I–V ของเซลล์ (จุดสีเหลือง = จุดทำงานที่โหลดปัจจุบัน)', en: 'Cell I–V curve (yellow = operating point at current load)' });
    plot(ins, { series: [{ x: m.curve.map(p => p[0]), y: m.curve.map(p => p[1]), color: '#38bdf8', width: 2 }, { type: 'scatter', x: [V], y: [I], color: '#facc15', r: 6 }], xLabel: 'V (V)', yLabel: 'I (mA)', yZero: true });
    const g = lcdC.getContext('2d'); g.fillStyle = '#1a2e05'; g.fillRect(0, 0, 256, 128); g.fillStyle = '#bef264'; g.font = 'bold 30px monospace'; g.fillText(`${V.toFixed(3)} V`, 12, 48); g.fillText(`${I.toFixed(3)} mA`, 12, 100); lcdT.needsUpdate = true;
    lab.readout('Source meter', { [L({ th: 'โหลด', en: 'Load' })]: `${st.R} Ω`, V: `${V.toFixed(4)} V`, I: `${I.toFixed(4)} mA`, P: `${(V * I).toFixed(4)} mW`, [L({ th: 'สีย้อม', en: 'Dye' })]: st.dye });
  } else {
    const a = A + gauss(0.002), L0 = [], Ab = [];
    for (let l = 450; l <= 800; l += 2) { L0.push(l); Ab.push(a * (Math.exp(-(((l - 664) / 28) ** 2)) + 0.45 * Math.exp(-(((l - 612) / 30) ** 2))) + gauss(0.003)); }
    document.getElementById('insT').textContent = L({ th: 'สเปกตรัมการดูดกลืนของเมทิลีนบลูในตัวอย่างที่เก็บ (พีคหลัก 664 nm)', en: 'Methylene blue absorption of the sample (main peak 664 nm)' });
    plot(ins, { series: [{ x: L0, y: Ab, color: '#60a5fa', width: 1.6 }], xLabel: 'λ (nm)', yLabel: 'A', xRange: [450, 800], yRange: [0, 1.6], vlines: [{ x: 664, label: '664 nm' }] });
    lab.readout('UV-Vis', { [L({ th: 'เวลาฉายแสง', en: 'Irradiation time' })]: `${st.tmin.toFixed(1)} min`, 'A₆₆₄': a.toFixed(4), 'C/C₀': (a / st.A0).toFixed(3), [L({ th: 'สถานะ', en: 'Status' })]: st.running ? L({ th: 'กำลังฉายแสง', en: 'irradiating' }) : L({ th: 'หยุด', en: 'paused' }) });
  }
});
