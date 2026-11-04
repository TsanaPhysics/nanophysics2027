/* NanoScope 3D: เครื่องจำลองฟิสิกส์นาโนแบบสมจริง (PBR) สำหรับพอร์ทัลรายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์
 * 3 โหมด: (1) อนุภาคนาโนทองคำกับพลาสมอน LSPR  (2) ท่อนาโนคาร์บอน (n,m)  (3) จุดควอนตัม CdSe/ZnS
 * แบบจำลองฟิสิกส์:
 *  - Au: ε(λ) แบบวิเคราะห์ของ Etchegoin, Le Ru & Meyer (2006) J. Chem. Phys. 125, 164705 + การหน่วงตามขนาด Γ = Γ∞ + A·ħv_F/R
 *        ภาคตัดขวางการลดทอนด้วยการประมาณ MLWA (Meier & Wokaun 1983) ในน้ำ n = 1.333
 *  - CNT: d = a√(n²+nm+m²)/π, a = 0.246 nm; โลหะเมื่อ (n−m) mod 3 = 0; E_ii จาก zone folding (γ₀ = 2.9 eV, a_cc = 0.142 nm)
 *  - QD: สมการของบรูส (CdSe: Eg 1.74 eV, me* 0.13, mh* 0.45, εr 10.6)
 * โหมดฝัง (?embed=1) ซ่อนแผงข้าง และส่งข้อมูลสโคปให้หน้าพอร์ทัลผ่าน postMessage (ตรวจ origin ทั้งสองฝั่ง)
 * ผู้จัดทำ: ชีวะ ทัศนา สาขาวิชาดิจิทัลการเกษตรและสิ่งแวดล้อม คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี */
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { plot, wavelengthToRGB } from './labkit.js';

const Q = new URLSearchParams(location.search);
const EMBED = Q.has('embed');
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
document.documentElement.classList.toggle('ns-embed', EMBED);

/* ---------------- ฟิสิกส์ ---------------- */
const HC = 1239.84;                                  // eV·nm
// ε(λ) ของทองคำ (Etchegoin et al. 2006) λ ในหน่วย nm
function epsAu(lam, R_nm) {
  const einf = 1.53, lp = 145, gp0 = 17000;
  const G = HC / gp0 + (R_nm ? 0.921 / R_nm : 0);    // eV: การหน่วงจากการชนผิว A·ħv_F/R (A = 1, ħv_F = 0.921 eV·nm)
  const gp = HC / G;
  // Drude: −1/(λp²(1/λ² + i/(γp λ)))
  let re = einf, im = 0;
  { const a = 1 / (lam * lam), b = 1 / (gp * lam), d = lp * lp * (a * a + b * b); re -= a / d; im += b / d; }
  const cp = [[0.94, -Math.PI / 4, 468, 2300], [1.36, -Math.PI / 4, 331, 940]];
  for (const [A, ph, li, gi] of cp) {
    // A/λi [ e^{iφ}/(1/λi − 1/λ − i/γi) + e^{−iφ}/(1/λi + 1/λ + i/γi) ]
    const c = Math.cos(ph), s = Math.sin(ph);
    const d1r = 1 / li - 1 / lam, d1i = -1 / gi, d2r = 1 / li + 1 / lam, d2i = 1 / gi;
    const n1 = d1r * d1r + d1i * d1i, n2 = d2r * d2r + d2i * d2i;
    const t1r = (c * d1r + s * d1i) / n1, t1i = (s * d1r - c * d1i) / n1;     // (c + i s)/(d1r + i d1i)
    const t2r = (c * d2r - s * d2i) / n2, t2i = (-s * d2r - c * d2i) / n2;    // (c − i s)/(d2r + i d2i)
    re += A / li * (t1r + t2r); im += A / li * (t1i + t2i);
  }
  return [re, im];
}
const cdiv = (ar, ai, br, bi) => { const d = br * br + bi * bi; return [(ar * br + ai * bi) / d, (ai * br - ar * bi) / d]; };
function auExt(lam, D, nm = 1.333) {
  const R = D / 2, em = nm * nm, [er, ei] = epsAu(lam, R);
  const [fr, fi] = cdiv(er - em, ei, er + 2 * em, ei);           // (ε−εm)/(ε+2εm)
  const ar = R ** 3 * fr, ai = R ** 3 * fi, k = 2 * Math.PI * nm / lam;
  // MLWA: α' = α / (1 − k²α/R − i(2/3)k³α)
  const dr = 1 - k * k * ar / R + (2 / 3) * k ** 3 * ai, di = -k * k * ai / R - (2 / 3) * k ** 3 * ar;
  const [er2, ei2] = cdiv(ar, ai, dr, di);
  const Cext = 4 * Math.PI * k * ei2;                             // nm²
  return { Cext, Q: Cext / (Math.PI * R * R), amp: Math.hypot(er2, ei2) / R ** 3 };
}
const LAMS = []; for (let l = 400; l <= 800; l += 2) LAMS.push(l);
function cnt(n, m) {
  const a = 0.246, acc = 0.142, g0 = 2.9;
  const d = a * Math.sqrt(n * n + n * m + m * m) / Math.PI;
  const theta = Math.atan2(Math.sqrt(3) * m, 2 * n + m) * 180 / Math.PI;
  const metal = (n - m) % 3 === 0;
  const E0 = acc * g0 / d;                                        // eV  (E11S = 2E0, E22S = 4E0, E11M = 6E0)
  const Eii = metal ? [6 * E0, 12 * E0] : [2 * E0, 4 * E0, 8 * E0, 10 * E0];
  return { d, theta, metal, Eii, Eg: metal ? 0 : 2 * E0 };
}
function brus(R) {
  const Eg = 1.74, me = 0.13, mh = 0.45, er = 10.6;
  return Eg + 0.376 / (R * R) * (1 / me + 1 / mh) - 1.8 * 1.44 / (er * R);   // ħ²π²/(2m0) = 0.376 eV·nm², e²/(4πε0) = 1.44 eV·nm
}

/* ---------------- เรนเดอร์และฉาก ---------------- */
const host = document.getElementById('nsView');
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: false, powerPreference: 'high-performance' });
let quality = Math.min(2, devicePixelRatio || 1);
renderer.setPixelRatio(quality);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
host.prepend(renderer.domElement);
renderer.domElement.setAttribute('role', 'img');
renderer.domElement.setAttribute('aria-label', 'NanoScope 3D');

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x02040a);
scene.fog = new THREE.FogExp2(0x02040a, 0.045);
const camera = new THREE.PerspectiveCamera(38, 1, 0.05, 200);
camera.position.set(5.4, 3.0, 7.4);
const controls = new OrbitControls(camera, renderer.domElement);
controls.target.set(0, 1.15, 0);
if (EMBED) { camera.position.set(2.3, 2.4, 5.0); controls.target.set(-0.75, 1.3, 0); } controls.enableDamping = true; controls.minDistance = 2.2; controls.maxDistance = 16; controls.maxPolarAngle = Math.PI * 0.49;

// สภาพแวดล้อมสตูดิโอสำหรับการสะท้อนแบบ PBR (แผงไฟซอฟต์บ็อกซ์)
{
  const env = new THREE.Scene();
  const room = new THREE.Mesh(new THREE.BoxGeometry(20, 12, 20), new THREE.MeshBasicMaterial({ color: 0x0b0f1a, side: THREE.BackSide }));
  env.add(room);
  const panel = (w, h, c, I, pos, look) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(I), side: THREE.DoubleSide })); m.position.set(...pos); m.lookAt(...look); env.add(m); };
  panel(8, 2.2, 0xffffff, 5, [0, 5.8, 0], [0, 0, 0]);
  panel(3, 6, 0x9fdcff, 3.2, [-9.5, 2, 2], [0, 1, 0]);
  panel(3, 6, 0xffd7a8, 2.6, [9.5, 2, -2], [0, 1, 0]);
  panel(10, 1, 0x67e8f9, 1.6, [0, 0.6, -9.5], [0, 1, 0]);
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(env, 0.04).texture;
  pm.dispose();
}
const key = new THREE.SpotLight(0xffffff, 60, 30, Math.PI / 6, 0.5, 1.6); key.position.set(4, 8, 5); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.bias = -0.0004; scene.add(key);
const rim = new THREE.DirectionalLight(0x7dd3fc, 1.3); rim.position.set(-6, 3, -5); scene.add(rim);
scene.add(new THREE.HemisphereLight(0x9fb4ff, 0x0b0b10, 0.25));

// ฐานเครื่องมือ: โต๊ะหินแกรนิตกันสั่น + แท่นตัวอย่างอะลูมิเนียมขัดเงา
const rig = new THREE.Group(); scene.add(rig);
const brushed = (() => {   // พื้นผิวขัดลายเส้น (สร้างจาก canvas) สำหรับความหยาบแบบมีทิศทาง
  const c = document.createElement('canvas'); c.width = 512; c.height = 512; const g = c.getContext('2d');
  g.fillStyle = '#888'; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 2600; i++) { const y = Math.random() * 512, v = 110 + Math.random() * 60; g.strokeStyle = `rgb(${v},${v},${v})`; g.globalAlpha = 0.35; g.beginPath(); g.moveTo(0, y); g.lineTo(512, y + (Math.random() - 0.5) * 2); g.stroke(); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2, 2); return t;
})();
const granite = new THREE.Mesh(new THREE.CylinderGeometry(3.4, 3.6, 0.35, 96), new THREE.MeshPhysicalMaterial({ color: 0x15171d, roughness: 0.32, metalness: 0.0, clearcoat: 0.6, clearcoatRoughness: 0.25 }));
granite.position.y = -0.175; granite.receiveShadow = true; scene.add(granite);
const ring = new THREE.Mesh(new THREE.TorusGeometry(3.45, 0.012, 8, 160), new THREE.MeshBasicMaterial({ color: 0x0e7490 })); ring.rotation.x = Math.PI / 2; ring.position.y = 0.005; scene.add(ring);
const alu = new THREE.MeshPhysicalMaterial({ color: 0xc9ced6, metalness: 1, roughness: 0.28, roughnessMap: brushed, clearcoat: 0.3 });
const stage = new THREE.Mesh(new THREE.CylinderGeometry(1.05, 1.2, 0.22, 96), alu); stage.position.y = 0.11; stage.castShadow = stage.receiveShadow = true; rig.add(stage);
const post = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.2, 0.55, 48), alu); post.position.y = 0.48; post.castShadow = true; rig.add(post);
const chuck = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.34, 0.08, 64), new THREE.MeshPhysicalMaterial({ color: 0x1f2937, metalness: 0.6, roughness: 0.35 })); chuck.position.y = 0.79; rig.add(chuck);
const wafer = new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.4, 0.012, 64), new THREE.MeshPhysicalMaterial({ color: 0x3b4252, metalness: 0.9, roughness: 0.08, iridescence: 1, iridescenceIOR: 1.8, iridescenceThicknessRange: [250, 600] })); wafer.position.y = 0.84; rig.add(wafer);
const specimen = new THREE.Group(); specimen.position.y = 1.55; rig.add(specimen);
// แขนเลเซอร์/หัววัด
const arm = new THREE.Group(); scene.add(arm);
const housing = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 1.1, 48), new THREE.MeshPhysicalMaterial({ color: 0x111827, metalness: 0.8, roughness: 0.25, clearcoat: 1 }));
housing.rotation.z = Math.PI / 2; housing.position.set(-2.55, 1.55, 0); housing.castShadow = true; arm.add(housing);
const lens = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.04, 48), new THREE.MeshPhysicalMaterial({ color: 0xffffff, transmission: 1, roughness: 0, ior: 1.5, thickness: 0.05 })); lens.rotation.z = Math.PI / 2; lens.position.set(-1.98, 1.55, 0); arm.add(lens);
const beamMat = new THREE.MeshBasicMaterial({ color: 0x22d3ee, transparent: true, opacity: 0.5, blending: THREE.AdditiveBlending, depthWrite: false });
const beam = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.045, 1, 24, 1, true), beamMat); beam.rotation.z = Math.PI / 2; arm.add(beam);
const glowTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.25, 'rgba(255,255,255,.45)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
const mkGlow = (c, s) => { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: c, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true })); sp.scale.setScalar(s); return sp; };
const lensGlow = mkGlow(0x22d3ee, 0.6); lensGlow.position.set(-1.96, 1.55, 0); arm.add(lensGlow);
const dust = (() => { const n = 500, p = new Float32Array(n * 3); for (let i = 0; i < n; i++) { p[i * 3] = (Math.random() - 0.5) * 9; p[i * 3 + 1] = Math.random() * 4; p[i * 3 + 2] = (Math.random() - 0.5) * 9; } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); return new THREE.Points(g, new THREE.PointsMaterial({ color: 0x7dd3fc, size: 0.012, transparent: true, opacity: 0.45 })); })();
scene.add(dust);

/* ---------------- โหมด 1: อนุภาคนาโนทองคำ ---------------- */
const auMat = new THREE.MeshPhysicalMaterial({ color: 0xffc85a, metalness: 1, roughness: 0.16, clearcoat: 0.15, envMapIntensity: 1.25 });
const au = new THREE.Group();
const auSphere = new THREE.Mesh(new THREE.IcosahedronGeometry(0.62, 12), auMat); auSphere.castShadow = true; au.add(auSphere);
const auAtoms = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 14, 10), auMat, 2600); auAtoms.castShadow = true; au.add(auAtoms);
const cloudMat = new THREE.MeshPhysicalMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.18, roughness: 0.2, transmission: 0, emissive: 0x0ea5e9, emissiveIntensity: 0.6, depthWrite: false, blending: THREE.AdditiveBlending });
const cloud = new THREE.Mesh(new THREE.SphereGeometry(0.66, 64, 48), cloudMat); au.add(cloud);
const hot = [mkGlow(0xffffff, 0.8), mkGlow(0xffffff, 0.8)]; hot.forEach(h => au.add(h));
// เส้นสนามไฟฟ้าของคลื่นแสง (ลูกศรเรียงตามลำแสง)
const eArrows = []; for (let i = 0; i < 9; i++) { const a = new THREE.ArrowHelper(new THREE.Vector3(0, 1, 0), new THREE.Vector3(-1.9 + i * 0.16, 0, 0), 0.3, 0xffffff, 0.08, 0.05); a.position.y = 0; eArrows.push(a); au.add(a); }
function buildAuAtoms(D) {
  // fcc a = 0.4078 nm แสดงอะตอมจริงเมื่อ D ≤ 5 nm; ใหญ่กว่านั้นแสดงผิวต่อเนื่อง
  const a = 0.4078, R = D / 2, show = D <= 5;
  auSphere.visible = !show; auAtoms.visible = show;
  if (!show) return 0;
  const s = 0.62 / R, rAt = 0.144 * s * 0.98, M = new THREE.Matrix4(), n = Math.ceil(R / a) + 1; let c = 0;
  const basis = [[0, 0, 0], [0.5, 0.5, 0], [0.5, 0, 0.5], [0, 0.5, 0.5]];
  for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) for (let k = -n; k <= n; k++) for (const b of basis) {
    const x = (i + b[0]) * a, y = (j + b[1]) * a, z = (k + b[2]) * a;
    if (x * x + y * y + z * z > R * R || c >= auAtoms.count) continue;
    M.makeScale(rAt, rAt, rAt).setPosition(x * s, y * s, z * s); auAtoms.setMatrixAt(c++, M);
  }
  for (let i = c; i < auAtoms.count; i++) { M.makeScale(0, 0, 0); auAtoms.setMatrixAt(i, M); }
  auAtoms.instanceMatrix.needsUpdate = true; return c;
}

/* ---------------- โหมด 2: ท่อนาโนคาร์บอน ---------------- */
const cMat = new THREE.MeshPhysicalMaterial({ color: 0x2b2f36, metalness: 0.15, roughness: 0.35, clearcoat: 0.8, clearcoatRoughness: 0.2 });
const bMat = new THREE.MeshPhysicalMaterial({ color: 0x9ca3af, metalness: 0.4, roughness: 0.3 });
const tube = new THREE.Group();
const cAtoms = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 12, 8), cMat, 4200); cAtoms.castShadow = true;
const cBonds = new THREE.InstancedMesh(new THREE.CylinderGeometry(1, 1, 1, 8), bMat, 6400);
const flow = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 10, 8), new THREE.MeshBasicMaterial({ color: 0x67e8f9, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false }), 60);
tube.add(cAtoms, cBonds, flow);
let tubeInfo = { L: 3, r: 0.4 };
function buildCNT(n, m) {
  // ม้วนแผ่นกราฟีน: เวกเตอร์ไครัล Ch = n a1 + m a2, เวกเตอร์ทรานสเลชัน T = t1 a1 + t2 a2
  const acc = 0.142, a = 0.246, a1 = [a * Math.sqrt(3) / 2, a / 2], a2 = [a * Math.sqrt(3) / 2, -a / 2];
  const Ch = [n * a1[0] + m * a2[0], n * a1[1] + m * a2[1]], Lc = Math.hypot(...Ch), R = Lc / (2 * Math.PI);
  const ex = [Ch[0] / Lc, Ch[1] / Lc], ey = [-ex[1], ex[0]];
  const Lnm = 4.2;                                               // ความยาวท่อที่แสดง (nm)
  const S = 2.6 / Lnm;                                           // nm → หน่วยฉาก
  const pts = []; const span = Math.ceil((Lc + Lnm) / a) + 2;
  // ฐาน 2 อะตอมของกราฟีนในพิกัดคาร์ทีเซียน: A = (0,0), B = (a1 + a2)/3
  const bA = [0, 0], bB = [(a1[0] + a2[0]) / 3, (a1[1] + a2[1]) / 3];
  for (let i = -span; i <= span; i++) for (let j = -span; j <= span; j++) for (const bb of [bA, bB]) {
    const x = i * a1[0] + j * a2[0] + bb[0], y = i * a1[1] + j * a2[1] + bb[1];
    const u = x * ex[0] + y * ex[1], v = x * ey[0] + y * ey[1];
    if (u < -1e-6 || u >= Lc - 1e-6 || v < 0 || v > Lnm) continue;
    const ph = u / R; pts.push([R * Math.cos(ph), v - Lnm / 2, R * Math.sin(ph), ph]);
  }
  const M = new THREE.Matrix4(), rA = 0.035 * S * 2.2;
  const N = Math.min(pts.length, cAtoms.count);
  for (let i = 0; i < N; i++) { const p = pts[i]; M.makeScale(rA, rA, rA).setPosition(p[0] * S, p[1] * S, p[2] * S); cAtoms.setMatrixAt(i, M); }
  for (let i = N; i < cAtoms.count; i++) { M.makeScale(0, 0, 0); cAtoms.setMatrixAt(i, M); }
  cAtoms.instanceMatrix.needsUpdate = true;
  // พันธะ: คู่อะตอมที่ห่างกัน ≈ a_cc (ใช้ตารางกริดเพื่อค้นหาเร็ว)
  const cell = 0.2, grid = new Map(), keyOf = (x, y, z) => `${Math.floor(x / cell)},${Math.floor(y / cell)},${Math.floor(z / cell)}`;
  pts.slice(0, N).forEach((p, i) => { const k = keyOf(p[0], p[1], p[2]); (grid.get(k) || grid.set(k, []).get(k)).push(i); });
  let nb = 0; const up = new THREE.Vector3(0, 1, 0), A = new THREE.Vector3(), Bv = new THREE.Vector3(), d = new THREE.Vector3(), qt = new THREE.Quaternion();
  for (let i = 0; i < N && nb < cBonds.count; i++) {
    const p = pts[i], cx = Math.floor(p[0] / cell), cy = Math.floor(p[1] / cell), cz = Math.floor(p[2] / cell);
    for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) for (let dz = -1; dz <= 1; dz++) {
      for (const j of grid.get(`${cx + dx},${cy + dy},${cz + dz}`) || []) {
        if (j <= i) continue; const q = pts[j];
        const dist = Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]);
        if (dist > acc * 1.15 || nb >= cBonds.count) continue;
        A.set(p[0] * S, p[1] * S, p[2] * S); Bv.set(q[0] * S, q[1] * S, q[2] * S); d.subVectors(Bv, A);
        qt.setFromUnitVectors(up, d.clone().normalize());
        M.compose(A.clone().add(Bv).multiplyScalar(0.5), qt, new THREE.Vector3(0.012 * S * 2.2, d.length(), 0.012 * S * 2.2)); cBonds.setMatrixAt(nb++, M);
      }
    }
  }
  for (let i = nb; i < cBonds.count; i++) { M.makeScale(0, 0, 0); cBonds.setMatrixAt(i, M); }
  cBonds.instanceMatrix.needsUpdate = true;
  tubeInfo = { L: Lnm * S, r: R * S, atoms: N, bonds: nb };
  tube.rotation.z = Math.PI / 2;                                  // วางท่อแนวนอนบนแท่น
}

/* ---------------- โหมด 3: จุดควอนตัม CdSe/ZnS ---------------- */
const qd = new THREE.Group();
const shellMat = new THREE.MeshPhysicalMaterial({ color: 0xffffff, transmission: 1, roughness: 0.05, thickness: 0.3, ior: 2.37, iridescence: 0.4, envMapIntensity: 1.2 });
const coreMats = []; const QREF = [1.8, 2.1, 2.5, 3.0, 3.6, 4.2], QDN = QREF.length + 1, qdObjs = [];
for (let i = 0; i < QDN; i++) {
  const g = new THREE.Group();
  const cm = new THREE.MeshPhysicalMaterial({ color: 0xffffff, emissive: 0xffffff, emissiveIntensity: 2.2, roughness: 0.4 }); coreMats.push(cm);
  const core = new THREE.Mesh(new THREE.IcosahedronGeometry(0.16, 4), cm), shell = new THREE.Mesh(new THREE.IcosahedronGeometry(0.24, 5), shellMat);
  const halo = mkGlow(0xffffff, 0.9); g.add(core, shell, halo); g.userData = { core, shell, halo, R: i === 0 ? 2.4 : QREF[i - 1], hero: i === 0 }; qd.add(g); qdObjs.push(g);
}
const uvLamp = mkGlow(0x8b5cf6, 1.6); uvLamp.position.set(0, 1.4, 0); qd.add(uvLamp);

specimen.add(au, tube, qd);

/* ---------------- สถานะ UI ---------------- */
const st = { mode: Q.get('mode') || 'au', D: 20, lam: 532, n: 10, m: 5, qdR: null, sound: false, tilt: 0, elev: 0, ultra: false };
const MODES = {
  au: { th: 'อนุภาคนาโนทองคำ & LSPR', en: 'Au nanoparticle & LSPR' },
  cnt: { th: 'ท่อนาโนคาร์บอน (n,m)', en: 'Carbon nanotube (n,m)' },
  qd: { th: 'จุดควอนตัม CdSe/ZnS', en: 'CdSe/ZnS quantum dots' }
};
const $ = id => document.getElementById(id);
let audio = null;
function beep(f = 660, d = 0.08, type = 'sine') {
  if (!st.sound) return;
  try { audio = audio || new (window.AudioContext || window.webkitAudioContext)(); const o = audio.createOscillator(), g = audio.createGain(); o.type = type; o.frequency.value = f; g.gain.setValueAtTime(0.12, audio.currentTime); g.gain.exponentialRampToValueAtTime(0.0001, audio.currentTime + d); o.connect(g).connect(audio.destination); o.start(); o.stop(audio.currentTime + d); } catch (e) { /* เบราว์เซอร์ไม่อนุญาต */ }
}
function setMode(m) {
  if (!MODES[m]) m = 'au'; st.mode = m;
  au.visible = m === 'au'; tube.visible = m === 'cnt'; qd.visible = m === 'qd';
  specimen.position.y = m === 'au' ? 1.55 : m === 'cnt' ? 1.2 : 1.4;
  arm.visible = m !== 'qd';
  document.querySelectorAll('[data-mode]').forEach(b => { const on = b.dataset.mode === m; b.classList.toggle('on', on); b.setAttribute('aria-selected', on); });
  document.querySelectorAll('[data-for]').forEach(el => { el.hidden = el.dataset.for !== m; });
  if (m === 'cnt') buildCNT(st.n, st.m);
  update(); beep(520 + 120 * Object.keys(MODES).indexOf(m), 0.1, 'triangle');
}
function rgbHex(lam) { const [r, g, b] = wavelengthToRGB(lam); return new THREE.Color(r, g, b); }

let scope = { x: [], y: [], label: '', marker: null, xLabel: '', yLabel: '', tele: '' };
function update() {
  if (st.mode === 'au') {
    const n = buildAuAtoms(st.D);
    const ys = LAMS.map(l => auExt(l, st.D).Q), i = ys.indexOf(Math.max(...ys)), lmax = LAMS[i];
    const cur = auExt(st.lam, st.D);
    const col = rgbHex(st.lam); beamMat.color.copy(col); lensGlow.material.color.copy(col); hot.forEach(h => h.material.color.copy(col));
    au.userData = { strength: Math.min(1.4, cur.Q / Math.max(...ys)), amp: cur.amp };
    scope = { x: LAMS, y: ys, marker: st.lam, peak: lmax, xLabel: 'λ (nm)', yLabel: 'Q_ext', label: 'Au extinction Q_ext(λ)', tele: `D = ${st.D} nm | λ = ${st.lam} nm | λ_LSPR ≈ ${lmax} nm` };
    $('nsInfo').innerHTML = row('เส้นผ่านศูนย์กลาง', `${st.D} nm`) + row('จำนวนอะตอมที่แสดง', n ? `${n.toLocaleString()} อะตอม (fcc)` : 'ผิวต่อเนื่อง (D > 5 nm)') + row('จุดยอด LSPR', `${lmax} nm`) + row('Q_ext ที่ λ เลเซอร์', cur.Q.toFixed(2)) + row('สัดส่วนอะตอมผิว ≈', `${Math.min(100, 100 * 6 * 0.288 / st.D).toFixed(1)} %`);
  } else if (st.mode === 'cnt') {
    const c = cnt(st.n, st.m), E = [], Y = [];
    for (let e = 0; e <= 3; e += 0.01) { E.push(+e.toFixed(2)); let s = c.metal ? 0.25 : 0; for (const ei of c.Eii) if (e > ei) s += ei / Math.sqrt(e * e - ei * ei + 0.0025); Y.push(e < c.Eg ? 0 : Math.min(6, s)); }
    scope = { x: E, y: Y, marker: c.Eii[0], xLabel: 'E (eV)', yLabel: 'DOS', label: 'CNT density of states', tele: `(n,m) = (${st.n},${st.m}) | d = ${c.d.toFixed(2)} nm | ${c.metal ? 'metallic' : `Eg ≈ ${c.Eg.toFixed(2)} eV`}` };
    $('nsInfo').innerHTML = row('ดัชนีไครัล (n,m)', `(${st.n},${st.m})`) + row('เส้นผ่านศูนย์กลาง d', `${c.d.toFixed(3)} nm`) + row('มุมไครัล θ', `${c.theta.toFixed(1)}°`) + row('ชนิด', c.metal ? 'โลหะ ((n−m) หาร 3 ลงตัว)' : 'สารกึ่งตัวนำ') + row('ช่องว่างแถบ Eg', c.metal ? '0 eV' : `${c.Eg.toFixed(3)} eV`) + row('อะตอม / พันธะที่แสดง', `${tubeInfo.atoms} / ${tubeInfo.bonds}`);
  } else {
    const R = st.qdR ?? 2.4, E = brus(R), lam = HC / E, X = [], Y = [];
    qdObjs[0].userData.R = R;
    qdObjs.forEach(g => { const r = g.userData.R, l = HC / brus(r), col = rgbHex(l); g.userData.core.material.color.copy(col); g.userData.core.material.emissive.copy(col); g.userData.halo.material.color.copy(col); g.userData.core.scale.setScalar(r / 3); g.userData.shell.scale.setScalar(r / 3); });
    for (let l = 400; l <= 750; l += 2) { X.push(l); let s = 0; qdObjs.forEach(g => { const lc = HC / brus(g.userData.R); s += Math.exp(-((l - lc) ** 2) / (2 * 12 ** 2)) * (g.userData.hero ? 1 : 0.25); }); Y.push(s); }
    scope = { x: X, y: Y, marker: lam, xLabel: 'λ (nm)', yLabel: 'PL', label: 'QD photoluminescence', tele: `R = ${R.toFixed(2)} nm | E = ${E.toFixed(2)} eV | λ_em ≈ ${lam.toFixed(0)} nm` };
    $('nsInfo').innerHTML = row('รัศมีแกน CdSe R', `${R.toFixed(2)} nm`) + row('พลังงานการเปล่งแสง', `${E.toFixed(3)} eV`) + row('ความยาวคลื่นเปล่งแสง', `${lam.toFixed(0)} nm`) + row('Eg ของ CdSe ก้อนใหญ่', '1.74 eV (713 nm)') + row('เปลือก ZnS', 'ลดการสูญเสียที่ผิว เพิ่มประสิทธิภาพเชิงควอนตัม');
  }
  $('nsTele').textContent = scope.tele;
  drawScope();
  if (EMBED && parent !== window) parent.postMessage({ type: 'nanoscope:scope', scope: { x: scope.x, y: scope.y, marker: scope.marker, label: scope.label, tele: scope.tele, mode: st.mode } }, location.origin);
}
const row = (k, v) => `<div class="kv"><span>${k}</span><b>${v}</b></div>`;
function drawScope() {
  const cv = $('nsScope'); if (!cv || !cv.offsetParent) return;
  plot(cv, { series: [{ x: scope.x, y: scope.y, color: '#22d3ee', width: 2 }], xLabel: scope.xLabel, yLabel: scope.yLabel, vlines: scope.marker ? [{ x: scope.marker, color: '#f59e0b', label: st.mode === 'au' ? `λ = ${st.lam}` : st.mode === 'cnt' ? 'E11' : 'λ_em' }] : [] });
}

/* ---------------- ปุ่มควบคุม ---------------- */
document.querySelectorAll('[data-mode]').forEach(b => b.onclick = () => setMode(b.dataset.mode));
const bind = (id, fn) => { const el = $(id); if (!el) return; const out = $(id + 'V'); const h = () => { fn(+el.value); if (out) out.textContent = el.value; update(); }; el.oninput = h; out && (out.textContent = el.value); };
bind('nsD', v => { st.D = v; beep(300 + v * 6, 0.04); });
bind('nsLam', v => { st.lam = v; beep(200 + (800 - v) * 1.4, 0.04); });
bind('nsN', v => { st.n = v; if (st.m > v) { st.m = v; $('nsM').value = v; $('nsMV').textContent = v; } buildCNT(st.n, st.m); });
bind('nsM', v => { st.m = Math.min(v, st.n); $('nsM').value = st.m; buildCNT(st.n, st.m); });
bind('nsR', v => { st.qdR = v; });
$('nsSound') && ($('nsSound').onclick = () => { st.sound = !st.sound; $('nsSound').setAttribute('aria-pressed', st.sound); beep(880, 0.1); });
$('nsUp') && ($('nsUp').onclick = () => elev(0.1));
$('nsDown') && ($('nsDown').onclick = () => elev(-0.1));
$('ns8k') && ($('ns8k').onclick = () => capture());
$('nsUltra') && ($('nsUltra').onclick = () => { st.ultra = !st.ultra; quality = st.ultra ? Math.min(3, (devicePixelRatio || 1) * 1.5) : Math.min(2, devicePixelRatio || 1); renderer.setPixelRatio(quality); $('nsUltra').setAttribute('aria-pressed', st.ultra); resize(); });
function elev(d) { st.elev = Math.max(-0.6, Math.min(0.8, st.elev + d)); beep(440 + st.elev * 200, 0.08, 'triangle'); }

/* ---------------- บันทึกภาพ 8K (7680×4320) ---------------- */
async function capture() {
  const gl = renderer.getContext();
  const maxRB = gl.getParameter(gl.MAX_RENDERBUFFER_SIZE), vp = gl.getParameter(gl.MAX_VIEWPORT_DIMS);
  let W = 7680, H = 4320; const lim = Math.min(maxRB, vp[0], vp[1]);
  if (W > lim) { W = lim; H = Math.round(lim * 9 / 16); }
  const msg = $('nsMsg'); const say = t => { if (msg) { msg.textContent = t; msg.hidden = false; } if (EMBED) parent.postMessage({ type: 'nanoscope:msg', text: t }, location.origin); };
  say(`กำลังเรนเดอร์ภาพ ${W}×${H} พิกเซล…`);
  await new Promise(r => setTimeout(r, 30));
  const prev = { pr: renderer.getPixelRatio(), w: host.clientWidth, h: host.clientHeight, a: camera.aspect };
  try {
    renderer.setPixelRatio(1); renderer.setSize(W, H, false); camera.aspect = W / H; camera.updateProjectionMatrix();
    renderer.render(scene, camera);
    const url = renderer.domElement.toDataURL('image/png');          // อ่านทันทีหลังเรนเดอร์ (ก่อนบัฟเฟอร์ถูกล้าง)
    if (!url || url.length < 1000) throw new Error('empty');
    renderer.setPixelRatio(prev.pr); camera.aspect = prev.a; resize();
    const bin = atob(url.slice(url.indexOf(',') + 1)), u8 = new Uint8Array(bin.length);   // ไม่ใช้ fetch(data:) เพราะ CSP connect-src 'self'
    for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
    const blob = new Blob([u8], { type: 'image/png' });
    const name = `nanoscope_${st.mode}_${W}x${H}.png`;
    if (EMBED && parent !== window) parent.postMessage({ type: 'nanoscope:image', blob, name }, location.origin);   // ให้หน้าพอร์ทัลเป็นผู้ดาวน์โหลด
    else { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); }
    say(W >= 7680 ? 'บันทึกภาพ 8K (7680×4320) แล้ว' : `การ์ดจอนี้รองรับสูงสุด ${W}×${H} จึงบันทึกที่ความละเอียดนี้`);
  } catch (e) {
    say('การ์ดจอไม่มีหน่วยความจำพอสำหรับ 8K ลองปิดแท็บอื่นแล้วลองใหม่');
  } finally {
    renderer.setPixelRatio(prev.pr); camera.aspect = prev.a; resize();
  }
}

/* ---------------- สื่อสารกับพอร์ทัล (ตรวจ origin) ---------------- */
window.addEventListener('message', e => {
  if (e.origin !== location.origin || !e.data || typeof e.data !== 'object') return;
  const d = e.data;
  if (d.type === 'nanoscope:elev') elev(Number(d.delta) || 0);
  else if (d.type === 'nanoscope:sound') { st.sound = !!d.on; }
  else if (d.type === 'nanoscope:tilt') { const t = Number(d.rad); if (Number.isFinite(t)) st.tilt = Math.max(-1.2, Math.min(1.2, t)); }
  else if (d.type === 'nanoscope:capture') capture();
  else if (d.type === 'nanoscope:mode') setMode(String(d.mode));
});

/* ---------------- วงรอบแอนิเมชัน ---------------- */
function resize() { const w = host.clientWidth, h = host.clientHeight; renderer.setSize(w, h, false); camera.aspect = w / Math.max(1, h); camera.updateProjectionMatrix(); drawScope(); }
new ResizeObserver(resize).observe(host); resize();
const clock = new THREE.Clock(); const tmpV = new THREE.Vector3(), M4 = new THREE.Matrix4();
renderer.setAnimationLoop(() => {
  if (document.hidden) return;
  const dt = Math.min(0.05, clock.getDelta()), t = clock.elapsedTime, sp = reduceMotion ? 0.15 : 1;
  rig.position.y += (st.elev - rig.position.y) * 0.12;
  specimen.rotation.z += (st.tilt * 0.5 - specimen.rotation.z) * 0.1;
  specimen.rotation.y += dt * 0.25 * sp;
  // ลำแสงจากเลนส์ถึงตัวอย่าง
  const bx0 = -1.97, bx1 = st.mode === 'cnt' ? -0.05 : -0.66; beam.scale.y = bx1 - bx0; const by = specimen.position.y + rig.position.y; beam.position.set((bx0 + bx1) / 2, by, 0); housing.position.y = lens.position.y = lensGlow.position.y = by;
  beamMat.opacity = 0.35 + 0.15 * Math.sin(t * 20);
  if (st.mode === 'au') {
    const s = au.userData.strength || 0, w = 2 * Math.PI * (299792 / st.lam) * 1e-4 * sp;   // ความถี่แสดงผลแบบย่อส่วน
    const ph = Math.sin(t * w * 60);
    cloud.position.y = 0.09 * s * ph; cloudMat.opacity = 0.08 + 0.22 * s; cloudMat.emissive.copy(beamMat.color);
    hot[0].position.set(0, 0.7, 0); hot[1].position.set(0, -0.7, 0);
    hot.forEach((h, k) => { h.scale.setScalar(0.25 + 1.1 * s * Math.abs(ph) * (k ? 1 : 1)); h.material.opacity = 0.3 + 0.7 * s; });
    eArrows.forEach((a, i) => { const e = Math.sin(t * w * 60 - i * 0.9); a.setDirection(tmpV.set(0, Math.sign(e) || 1, 0)); a.setLength(0.05 + 0.28 * Math.abs(e), 0.07, 0.05); a.setColor(beamMat.color); });
  } else if (st.mode === 'cnt') {
    const c = cnt(st.n, st.m), speed = c.metal ? 1.2 : 0.25;
    for (let i = 0; i < flow.count; i++) { const f = ((i / flow.count) + t * speed * 0.15 * sp) % 1, ang = i * 2.39996; const y = (f - 0.5) * tubeInfo.L, r = tubeInfo.r * 1.02; M4.makeScale(0.022, 0.022, 0.022).setPosition(r * Math.cos(ang), y, r * Math.sin(ang)); flow.setMatrixAt(i, M4); }
    flow.instanceMatrix.needsUpdate = true; flow.material.color.set(c.metal ? 0x67e8f9 : 0xa78bfa); flow.material.opacity = c.metal ? 0.95 : 0.4;
  } else {
    qdObjs.forEach((g, i) => { if (g.userData.hero) { g.position.set(0, 0.05 * Math.sin(t), 0); g.scale.setScalar(1.6); return; } const a = (i - 1) / (QDN - 1) * Math.PI * 2 + t * 0.15 * sp; g.position.set(Math.cos(a) * 1.15, Math.sin(t * 0.8 + i) * 0.08 - 0.1, Math.sin(a) * 1.15); g.scale.setScalar(0.75); g.userData.halo.scale.setScalar(0.7 + 0.15 * Math.sin(t * 3 + i)); });
    uvLamp.scale.setScalar(1.2 + 0.2 * Math.sin(t * 6));
  }
  dust.rotation.y += dt * 0.01;
  controls.update(); renderer.render(scene, camera);
});

setMode(st.mode);
