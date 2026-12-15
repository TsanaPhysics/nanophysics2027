/* Service worker ของ NanoLab 3D: ใช้งานออฟไลน์ได้หลังเปิดครั้งแรก
 * ไฟล์คงที่ (ไลบรารี ฟอนต์ ไอคอน) = cache-first • หน้าปฏิบัติการ = network-first แล้วสำรองจากแคช • API ไม่แคชเด็ดขาด */
const VERSION = 'nanolab3d-v2.5.0';
const PRECACHE = [
  './', './index.html', './hub.js', './labkit.js', './labkit.css', './manifest.webmanifest', './icon-192.png', './icon-512.png',
  '../../assets/js/cloud-sync.js', '../../data/cloud-config.json',
  './lab01_sv_ratio.html', './lab02_quantum_dot.html', './lab03_lspr.html', './lab04_sputtering.html', './lab05_xrd.html',
  './lab06_afm.html', './lab07_lotus_contact_angle.html', './lab08_stm_tunneling.html', './lab09_superparamagnetism.html', './lab10_dssc_photocatalysis.html', './lab11_zno_plant_growth.html', './lab12_tmo_magnetism.html', './nanoscope.html',
  './lab01_sv_ratio.js', './lab02_quantum_dot.js', './lab03_lspr.js', './lab04_sputtering.js', './lab05_xrd.js', './lab06_afm.js', './lab07_lotus_contact_angle.js', './lab08_stm_tunneling.js', './lab09_superparamagnetism.js', './lab10_dssc_photocatalysis.js', './lab11_zno_plant_growth.js', './lab12_tmo_magnetism.js', './nanoscope.js',
  '../../assets/vendor/three/three.module.js', '../../assets/vendor/three/addons/controls/OrbitControls.js',
  '../../assets/css/tokens.css', '../../assets/vendor/fonts/fonts.css', '../../privacy.html',
  '../../assets/vendor/fonts/sarabun-thai-400-normal.woff2', '../../assets/vendor/fonts/sarabun-latin-400-normal.woff2',
  '../../assets/vendor/fonts/sarabun-thai-600-normal.woff2', '../../assets/vendor/fonts/sarabun-latin-600-normal.woff2',
  '../../assets/vendor/fonts/sarabun-thai-700-normal.woff2', '../../assets/vendor/fonts/sarabun-latin-700-normal.woff2',
  '../../assets/vendor/fonts/jetbrains-mono-latin-400-normal.woff2', '../../assets/vendor/fonts/jetbrains-mono-latin-600-normal.woff2'
];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => Promise.all(PRECACHE.map(u => c.add(u).catch(() => null)))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin || url.pathname.includes('/api/') || url.pathname.endsWith('.php')) return;
  const isPage = req.mode === 'navigate' || url.pathname.endsWith('.html');
  if (isPage) {
    e.respondWith(fetch(req).then(r => { const cp = r.clone(); caches.open(VERSION).then(c => c.put(req, cp)); return r; }).catch(() => caches.match(req).then(r => r || caches.match('./index.html'))));
  } else {
    e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(r => { if (r.ok) { const cp = r.clone(); caches.open(VERSION).then(c => c.put(req, cp)); } return r; })));
  }
});
