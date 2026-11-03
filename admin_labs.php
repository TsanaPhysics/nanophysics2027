<?php
/**
 * หน้าตรวจผลการทดลองห้องปฏิบัติการเสมือน 3 มิติ (NanoLab 3D) สำหรับอาจารย์ผู้สอน
 * รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ มหาวิทยาลัยราชภัฏรำไพพรรณี
 * ผู้จัดทำ: ชีวะ ทัศนา สาขาวิชาดิจิทัลการเกษตรและสิ่งแวดล้อม คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
 */
require_once __DIR__ . '/api/security.php';
nano_boot(false);
$u = isset($_SESSION['user']) ? $_SESSION['user'] : null;
$ok = nano_is_instructor();
header('Cache-Control: no-store');
?><!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ตรวจผลการทดลอง NanoLab 3D | 4014971</title>
<link rel="stylesheet" href="simulations/nanolab3d/labkit.css">
<style>
body{overflow:auto}
.wrap{max-width:1280px;margin:0 auto;padding:20px}
h1{font-size:22px;margin:0 0 4px}
.bar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:14px 0}
.bar select,.bar input{background:var(--panel2);color:var(--text);border:1px solid var(--line);border-radius:8px;padding:7px 9px;font:14px var(--font)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin:10px 0}
.card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:12px}
.card b{font:700 24px var(--mono);color:var(--acc)}
table.t{width:100%;border-collapse:collapse;font-size:13.5px;background:var(--panel);border-radius:10px;overflow:hidden}
.t th{background:var(--panel2);color:var(--muted);text-align:left;padding:8px;font-weight:600}
.t td{padding:7px 8px;border-top:1px solid var(--line)}
.t tr:hover td{background:#14203a;cursor:pointer}
.dlg{position:fixed;inset:0;background:rgba(0,0,0,.6);display:none;align-items:flex-start;justify-content:center;padding:30px;overflow:auto;z-index:50}
.dlg.on{display:flex}
.box{background:var(--panel);border:1px solid var(--line);border-radius:12px;max-width:980px;width:100%;padding:18px}
pre{white-space:pre-wrap;font:12px var(--mono);color:#cbd5e1}
.deny{max-width:560px;margin:80px auto;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:24px}
</style>
</head>
<body>
<?php if (!$ok): ?>
<div class="deny">
  <h1>เฉพาะอาจารย์ผู้สอน</h1>
  <p>กรุณาเข้าสู่ระบบด้วยบัญชีอาจารย์ที่หน้าหลักรายวิชาก่อน แล้วกลับมาที่หน้านี้อีกครั้ง<?php if ($u && !empty($u['must_change_password'])): ?><br><b>บัญชีนี้ยังใช้รหัสผ่านเริ่มต้น ต้องเปลี่ยนรหัสผ่านก่อนจึงจะใช้สิทธิ์อาจารย์ได้</b><?php endif; ?></p>
  <p><a class="lk-btn" href="index.html">ไปหน้าหลักรายวิชา</a></p>
</div>
<?php else: ?>
<div class="wrap">
  <h1>ผลการทดลองห้องปฏิบัติการเสมือน 3 มิติ (NanoLab 3D)</h1>
  <div class="lk-note">รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ • ผู้ใช้: <?= htmlspecialchars($u['student_name'] ?? $u['student_id'] ?? '', ENT_QUOTES, 'UTF-8') ?></div>
  <div class="bar">
    <select id="lab"><option value="">ทุกปฏิบัติการ</option></select>
    <input id="q" placeholder="ค้นหารหัส/ชื่อนักศึกษา">
    <button class="lk-btn alt" id="reload">โหลดใหม่</button>
    <a class="lk-btn" id="csv" href="api/lab_submit.php?export=csv">ส่งออก CSV</a>
    <a class="lk-btn alt" href="api/lab_submit.php?export=moodle" title="นำเข้าที่ Moodle: Grades → Import → CSV file จับคู่คอลัมน์ ID number">CSV สำหรับ Moodle</a>
    <button class="lk-btn bad" id="purge" title="ลบข้อมูลเก่าตามนโยบายการเก็บรักษาข้อมูล">ลบข้อมูลเก่า</button>
    <a class="lk-btn alt" href="simulations/nanolab3d/index.html">ห้องปฏิบัติการ</a>
  </div>
  <div class="cards" id="cards"></div>
  <table class="t"><thead><tr><th>วันเวลา</th><th>รหัส</th><th>ชื่อ-นามสกุล</th><th>หมู่เรียน</th><th>ปฏิบัติการ</th><th>ค่าการวัด</th><th>คะแนนระบบ</th><th>คะแนนอาจารย์</th></tr></thead><tbody id="tb"></tbody></table>
  <div class="lk-credit">ผู้จัดทำ: ชีวะ ทัศนา สาขาวิชาดิจิทัลการเกษตรและสิ่งแวดล้อม คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี</div>
</div>
<div class="dlg" id="dlg"><div class="box" id="box"></div></div>
<script>
const LABS = { lab01_sv_ratio: 'LAB 01 S/V ratio', lab02_quantum_dot: 'LAB 02 Quantum dot', lab03_lspr: 'LAB 03 LSPR', lab04_sputtering: 'LAB 04 Sputtering', lab05_xrd: 'LAB 05 XRD', lab06_afm: 'LAB 06 AFM', lab07_lotus_contact_angle: 'LAB 07 Contact angle', lab08_stm_tunneling: 'LAB 08 STM', lab09_superparamagnetism: 'LAB 09 Superparamagnetism', lab10_dssc_photocatalysis: 'LAB 10 DSSC/Photocatalysis' };
let CSRF = '';
fetch('api/lab_submit.php?csrf=1', { credentials: 'same-origin' }).then(r => r.json()).then(j => CSRF = j.token || '');
const postJSON = (url, body) => fetch(url, { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json', 'X-CSRF-Token': CSRF }, body: JSON.stringify(body) }).then(r => r.json());
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const sel = document.getElementById('lab'); Object.entries(LABS).forEach(([k, v]) => sel.add(new Option(v, k)));
let data = [];
async function load() {
  const lab = sel.value; document.getElementById('csv').href = 'api/lab_submit.php?export=csv' + (lab ? '&lab_id=' + lab : '');
  const r = await fetch('api/lab_submit.php?list=1' + (lab ? '&lab_id=' + lab : ''), { credentials: 'same-origin' }); const j = await r.json();
  data = j.results || []; render();
}
function render() {
  const q = document.getElementById('q').value.trim().toLowerCase();
  const rows = data.filter(r => !q || r.student_id.toLowerCase().includes(q) || r.student_name.toLowerCase().includes(q));
  const stu = new Set(rows.map(r => r.student_id)).size, avg = rows.length ? rows.reduce((s, r) => s + r.score_total, 0) / rows.length : 0;
  document.getElementById('cards').innerHTML = `<div class="card">จำนวนการส่ง<br><b>${rows.length}</b></div><div class="card">นักศึกษา<br><b>${stu}</b></div><div class="card">คะแนนระบบเฉลี่ย<br><b>${avg.toFixed(1)}</b></div><div class="card">ตรวจแล้ว<br><b>${rows.filter(r => r.instructor_score !== null).length}</b></div>`;
  document.getElementById('tb').innerHTML = rows.map(r => `<tr data-id="${esc(r.result_id)}"><td>${esc(r.created_at.replace('T', ' ').slice(0, 16))}</td><td>${esc(r.student_id)}</td><td>${esc(r.student_name)}</td><td>${esc(r.section)}</td><td>${esc(LABS[r.lab_id] || r.lab_id)}</td><td>${r.n_rows}</td><td>${r.score_total.toFixed(1)}</td><td>${r.instructor_score ?? '—'}</td></tr>`).join('') || '<tr><td colspan="8">ยังไม่มีข้อมูล</td></tr>';
  document.querySelectorAll('#tb tr[data-id]').forEach(tr => tr.onclick = () => open(tr.dataset.id));
}
async function open(id) {
  const j = await (await fetch('api/lab_submit.php?id=' + encodeURIComponent(id), { credentials: 'same-origin' })).json(); if (j.status !== 'success') return alert(j.message);
  const r = j.result, p = r.payload || {}, cols = p.columns || [];
  const tbl = `<table class="t"><thead><tr><th>#</th>${cols.map(c => `<th>${esc(c.label)}${c.unit ? ' (' + esc(c.unit) + ')' : ''}</th>`).join('')}</tr></thead><tbody>${(p.rows || []).map((row, i) => `<tr><td>${i + 1}</td>${cols.map(c => `<td>${esc(row[c.key])}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
  const fits = Object.entries(p.fits || {}).map(([k, f]) => `${esc(k)}: ${f.slope !== undefined ? `ความชัน ${(+f.slope).toPrecision(5)} • จุดตัด ${(+f.intercept).toPrecision(5)} • R² ${(+f.r2).toFixed(4)}` : 'ไม่มีการถดถอย'} (n=${f.n})`).join('<br>');
  const qa = (p.questions || []).map((q, i) => `<div class="lk-q"><div class="qt"><b>${i + 1}.</b> ${esc(q.text)}</div><div>${esc((p.answers || {})[q.id] ?? '—')}</div><div class="lk-note">คะแนนระบบข้อนี้: ${((p.auto_score || {}).detail || {})[q.id] ?? '—'}</div></div>`).join('');
  document.getElementById('box').innerHTML = `<div style="display:flex;justify-content:space-between;gap:10px"><h1>${esc(r.student_name)} (${esc(r.student_id)}) • ${esc(LABS[r.lab_id] || r.lab_id)}</h1><button class="lk-btn alt" onclick="document.getElementById('dlg').classList.remove('on')">ปิด</button></div>
    <p class="lk-note">เลขอ้างอิง ${esc(r.result_id)} • ส่งเมื่อ ${esc(r.created_at)} • คะแนนระบบ ${r.score_total} (ข้อมูล ${r.score_data}/30 • วิเคราะห์ ${r.score_analysis}/50 • สรุป ${r.score_conclusion}/20)</p>
    <h4>ข้อมูลดิบ</h4><div class="lk-tblwrap">${tbl}</div><h4>ผลการถดถอยเชิงเส้น</h4><div class="lk-fit">${fits || '—'}</div>
    <h4>คำตอบ</h4>${qa}
    <h4>ตรวจทานโดยอาจารย์</h4><div class="bar"><input id="gs" type="number" min="0" max="100" step="0.5" placeholder="คะแนน /100" value="${r.instructor_score ?? ''}"><input id="gn" style="flex:1" placeholder="ข้อเสนอแนะถึงนักศึกษา" value="${esc(r.instructor_note || '')}"><button class="lk-btn ok" id="gsave">บันทึก</button></div>
    ${p.prediction ? `<h4>คำทำนายก่อนการทดลอง</h4><p>${esc(p.prediction.text)} — ${esc(p.prediction.reason)}</p>` : ''}
    <details><summary class="lk-note">ค่าเฉลยรายบุคคล คะแนนรายข้อ และข้อมูลระบบ</summary><pre>${esc(JSON.stringify({ server: p.server || {}, meta: p.meta || {}, consent: p.consent || {} }, null, 2))}</pre></details>`;
  document.getElementById('dlg').classList.add('on');
  document.getElementById('gsave').onclick = async () => {
    const res = await postJSON('api/lab_submit.php?action=grade', { result_id: r.result_id, instructor_score: document.getElementById('gs').value, instructor_note: document.getElementById('gn').value });
    if (res.status === 'success') { document.getElementById('dlg').classList.remove('on'); load(); } else alert(res.message);
  };
}
document.getElementById('purge').onclick = async () => {
  const d = prompt('ลบผลการทดลองที่เก่ากว่ากี่วัน (ขั้นต่ำ 180 วัน ตามประกาศความเป็นส่วนตัว: เก็บ 2 ภาคเรียน)', '365'); if (!d) return;
  if (!confirm(`ยืนยันลบข้อมูลที่เก่ากว่า ${Math.max(180, +d)} วัน การลบไม่สามารถกู้คืนได้ (ควรส่งออก CSV ก่อน)`)) return;
  const j = await postJSON('api/lab_submit.php?action=purge', { older_than_days: +d }); alert(j.status === 'success' ? `ลบแล้ว ${j.deleted} รายการ` : j.message); load();
};
sel.onchange = load; document.getElementById('q').oninput = render; document.getElementById('reload').onclick = load;
document.getElementById('dlg').onclick = e => { if (e.target.id === 'dlg') e.target.classList.remove('on'); };
load();
</script>
<?php endif; ?>
</body>
</html>
