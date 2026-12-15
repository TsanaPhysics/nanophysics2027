if ('serviceWorker' in navigator && location.protocol.startsWith('http')) navigator.serviceWorker.register('sw.js').catch(() => {});
const LABS = [
  { id: 'lab01_sv_ratio', file: 'lab01_sv_ratio.html', tag: 'LAB 01', week: 1, clo: 'CLO 1', title: 'S/V Ratio อะตอมผิว และจุดหลอมเหลวอนุภาคนาโน', desc: 'สร้างอนุภาค fcc ทีละอะตอม นับอะตอมผิว วัด SSA (BET) และ Tm (DSC) หาความหนาแน่นและค่าคงที่กิบส์–ทอมสัน', tools: 'BET • DSC' },
  { id: 'lab02_quantum_dot', file: 'lab02_quantum_dot.html', tag: 'LAB 02', week: 3, clo: 'CLO 2', title: 'การกักขังเชิงควอนตัมในจุดควอนตัม (สมการของบรูส)', desc: 'วัดสเปกตรัมการเปล่งแสงของ CdSe/CdS/InP หลายรัศมี วิเคราะห์ E กับ 1/R² หา Eg และมวลลดทอน', tools: 'หลอด UV • สเปกโทรมิเตอร์' },
  { id: 'lab03_lspr', file: 'lab03_lspr.html', tag: 'LAB 03', week: 5, clo: 'CLO 2', title: 'พลาสมอนิกส์ LSPR และเซนเซอร์ดัชนีหักเห', desc: 'วัด UV-Vis ของ AuNPs/AgNPs ในตัวกลางต่างกัน หาความไว nm/RIU และหาดัชนีหักเหของตัวอย่างไม่ทราบค่า', tools: 'UV-Vis spectrophotometer' },
  { id: 'lab04_sputtering', file: 'lab04_sputtering.html', tag: 'LAB 04', week: 7, clo: 'CLO 3', title: 'การเคลือบฟิล์มบาง DC Magnetron Sputtering', desc: 'ควบคุมกำลังไฟฟ้า ความดัน Ar และระยะเป้า วัดความหนาด้วย QCM หาอัตราการเคลือบและผลการกระเจิงในแก๊ส', tools: 'ห้องสุญญากาศ • QCM' },
  { id: 'lab05_xrd', file: 'lab05_xrd.html', tag: 'LAB 05', week: 9, clo: 'CLO 3', title: 'XRD กฎของแบรกก์ ดัชนีมิลเลอร์ และขนาดผลึก', desc: 'สแกน θ–2θ คลิกวัดพีค กำหนด hkl หาค่าคงที่แลตทิซ ขนาดผลึกเชอร์เรอร์/Williamson–Hall และระบุตัวอย่างไม่ทราบชนิด', tools: 'Diffractometer Cu Kα' },
  { id: 'lab06_afm', file: 'lab06_afm.html', tag: 'LAB 06', week: 10, clo: 'CLO 3', title: 'กล้องจุลทรรศน์แรงอะตอม (AFM) และ tip convolution', desc: 'สแกนภาพภูมิประเทศอนุภาคทองคำ วัดความสูงและ FWHM จากโพรไฟล์ หารัศมีปลายหัววัดและขนาดอนุภาคจริง', tools: 'AFM tapping mode' },
  { id: 'lab07_lotus_contact_angle', file: 'lab07_lotus_contact_angle.html', tag: 'LAB 07', week: 12, clo: 'CLO 4', title: 'ปรากฏการณ์ใบบัวและมุมสัมผัสบนผิวนาโน', desc: 'วัดมุมสัมผัสและมุมไถลบนผิวเสานาโน ทดสอบแบบจำลองแคสซี–แบกซ์เตอร์ เชื่อมโยงการเกษตรและความปลอดภัยทางนาโน', tools: 'Contact angle goniometer' },
  { id: 'lab08_stm_tunneling', file: 'lab08_stm_tunneling.html', tag: 'LAB 08', week: 2, clo: 'CLO 2', title: 'ปรากฏการณ์อุโมงค์ควอนตัมด้วย STM', desc: 'วัดกระแสอุโมงค์กับระยะห่างปลายหัววัด วิเคราะห์ ln I กับ d หาความสูงกำแพงศักย์และฟังก์ชันงานของตัวอย่างไม่ทราบชนิด', tools: 'Scanning tunnelling microscope' },
  { id: 'lab09_superparamagnetism', file: 'lab09_superparamagnetism.html', tag: 'LAB 09', week: 6, clo: 'CLO 2', title: 'ภาวะซูเปอร์พาราแมกเนติกของอนุภาค Fe₃O₄', desc: 'วัดเส้นโค้ง M–H ด้วย VSM ที่อุณหภูมิต่าง ๆ วิเคราะห์ฟังก์ชันแลงเฌอแว็งหาโมเมนต์ต่ออนุภาคและขนาดแกนแม่เหล็ก', tools: 'Vibrating sample magnetometer' },
  { id: 'lab10_dssc_photocatalysis', file: 'lab10_dssc_photocatalysis.html', tag: 'LAB 10', week: 11, clo: 'CLO 4', title: 'เซลล์ DSSC และตัวเร่งปฏิกิริยาเชิงแสง TiO₂', desc: 'วัดเส้นโค้ง I–V ของ DSSC สีย้อม N719 เทียบสีย้อมธรรมชาติจากมังคุด/อัญชัน และหาค่าคงที่อัตราการย่อยสลายเมทิลีนบลูด้วย TiO₂', tools: 'Solar simulator • UV-Vis' },
  { id: 'lab11_zno_plant_growth', file: 'lab11_zno_plant_growth.html', tag: 'LAB 11', week: 13, clo: 'CLO 4', img: 'lab11', research: true, title: 'อนุภาคนาโน ZnO กับการเจริญเติบโตของพริกหวาน (dose–response)', desc: 'จากงานวิจัยของผู้สอน: รดน้ำผสม ZnO 0–30 mg/L วัดความสูงรายต้นตามเวลา หา RGR จาก ln H กับเวลา เปรียบเทียบความสูง ราก และความชื้นเมื่อเก็บเกี่ยว แล้วอภิปรายความปลอดภัยทางนาโน', tools: 'เรือนเพาะชำ • ไม้บรรทัด • ตู้อบ 60 °C • ตาชั่ง' },
  { id: 'lab12_tmo_magnetism', file: 'lab12_tmo_magnetism.html', tag: 'LAB 12', week: 6, clo: 'CLO 2', img: 'lab12', research: true, title: 'ห้องปฏิบัติการคำนวณ LSDA+U: โมเมนต์แม่เหล็กของ MnO และ NiO', desc: 'จากงานวิจัยของผู้สอน: ออกแบบชุดการคำนวณ เปลี่ยน U, J และการบีบอัดปริมาตร รอการคำนวณลู่เข้า บันทึกโมเมนต์สปิน/ออร์บิทัลและช่องว่างแถบ หาความชัน dM/dU และ U ที่ตรงกับการทดลอง', tools: 'แบบจำลองตัวแทน LSDA+U (FP-LMTO)' }
].sort((a, b) => a.week - b.week);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const outbox = (() => { try { return JSON.parse(localStorage.getItem('nanolab_outbox') || '[]'); } catch (e) { return []; } })();
document.getElementById('grid').innerHTML = LABS.map(l => {
  let draft = null; try { draft = JSON.parse(localStorage.getItem(`nanolab_${l.id}_draft`) || 'null'); } catch (e) { }
  const n = draft && draft.rows ? draft.rows.length : 0, pend = outbox.filter(p => p.lab_id === l.id).length;
  return `<div class="lab"><figure class="media wk-slides" style="--d:-${(l.week * 2.7) % 12}s" data-lab="${l.file}">${['', '_b', '_c'].map((x, i) => `<img src="../../assets/images/cards/${l.img || 'week_' + String(l.week).padStart(2, '0')}${x}.webp" alt="" loading="lazy" decoding="async" width="800" height="450" style="--i:${i}">`).join('')}<span class="clo">${l.clo}</span><button type="button" class="pv-btn" data-pv="${l.file}" aria-label="ดูตัวอย่างแล็บจำลองสด ${esc(l.tag)}">▶ ตัวอย่างสด</button></figure><div class="top"><span class="lk-badge" style="background:var(--acc);color:#04111d">${l.tag}</span><span class="lk-badge">สัปดาห์ ${l.week}</span><span class="lk-badge">${l.clo}</span>${l.research ? '<span class="lk-badge" style="background:#fbbf24;color:#1c1300">งานวิจัยผู้สอน</span>' : ''}</div>
    <h3>${l.title}</h3><p>${l.desc}</p><div class="meta">เครื่องมือ: ${l.tools}</div>
    <div class="st lk-note">${n ? `มีข้อมูลค้างในเครื่อง ${n} ค่า` : 'ยังไม่เริ่มบันทึกผล'}${pend ? ` • รอส่ง ${pend} รายการ` : ''}</div>
    <div class="go"><a class="lk-btn" href="${l.file}">เข้าห้องปฏิบัติการ</a></div></div>`;
}).join('');
(async () => {
  const el = document.getElementById('mineBody');
  if (location.protocol === 'file:') { el.textContent = 'เปิดจากไฟล์ในเครื่อง: ผลการทดลองจะถูกเก็บในเบราว์เซอร์และส่งเมื่อเปิดผ่านเว็บไซต์รายวิชา'; return; }
  const renderRows = rows => {
    if (!rows.length) { el.textContent = 'ยังไม่มีผลการทดลองที่ส่ง'; return; }
    el.innerHTML = `<table class="lk-tbl"><thead><tr><th>วันที่ส่ง</th><th>ปฏิบัติการ</th><th>ค่าการวัด</th><th>คะแนนระบบ</th><th>คะแนนอาจารย์</th><th>ข้อเสนอแนะ</th></tr></thead><tbody>${rows.map(r => `<tr><td>${esc((r.created_at || '').slice(0, 16).replace('T', ' '))}</td><td>${esc((LABS.find(l => l.id === r.lab_id) || {}).tag || r.lab_id)}</td><td>${r.n_rows || 0}</td><td>${r.score_total || 0}</td><td>${r.instructor_score ?? 'รอตรวจ'}</td><td style="text-align:left">${esc(r.instructor_note || '')}</td></tr>`).join('')}</tbody></table>`;
  };
  if (window.GSheetsDB && window.GSheetsDB.isStaticHost()) {
    try {
      let sid = '';
      try { const u = JSON.parse(localStorage.getItem('cs2027_auth_user') || 'null'); if (u && u.student_id) sid = u.student_id; } catch (_) {}
      if (!sid) { try { const g = JSON.parse(localStorage.getItem('nanolab_gate_v1') || 'null'); if (g && g.sid) sid = g.sid; } catch (_) {} }
      if (!sid) { el.innerHTML = 'กรุณาเข้าสู่ระบบที่ <a href="../../index.html">หน้าหลักรายวิชา</a> หรือเข้าทำปฏิบัติการเพื่อดูประวัติการส่งผล'; return; }
      const gRes = await window.GSheetsDB.list('LabResults', { student_id: sid });
      renderRows((gRes && Array.isArray(gRes.rows) ? gRes.rows : []).slice().reverse());
    } catch (e) { el.textContent = 'โหลดประวัติผลการทดลองจาก Cloud ไม่สำเร็จ'; }
    return;
  }
  try {
    const j = await (await fetch('../../api/lab_submit.php?mine=1', { credentials: 'same-origin' })).json();
    if (j.status !== 'success') { el.innerHTML = `${esc(j.message)} — <a href="../../index.html">ไปหน้าหลักรายวิชา</a> (ส่งงานได้โดยกรอกรหัสนักศึกษา แม้ไม่ได้ล็อกอิน)`; return; }
    renderRows(j.results || []);
  } catch (e) { el.textContent = 'ไม่สามารถเชื่อมต่อเซิร์ฟเวอร์รายวิชาได้'; }
})();

/* ตัวอย่างแล็บจำลองสดในการ์ด: โหลด iframe โหมดสาธิตเมื่อกดเท่านั้น และเปิดได้ครั้งละ 1 การ์ด เพื่อประหยัด GPU */
document.getElementById('grid').addEventListener('click', e => {
  const b = e.target.closest('.pv-btn'); if (!b) return;
  const fig = b.closest('figure');
  document.querySelectorAll('#grid figure.live').forEach(f => { f.classList.remove('live'); const fr = f.querySelector('iframe'); if (fr) fr.remove(); const c = f.querySelector('.pv-close'); if (c) c.remove(); });
  const fr = document.createElement('iframe');
  fr.src = b.dataset.pv + '?preview=1&lang=th'; fr.title = 'ตัวอย่างแล็บจำลอง'; fr.loading = 'lazy'; fr.allow = 'fullscreen';
  const x = document.createElement('button'); x.type = 'button'; x.className = 'pv-close'; x.textContent = '✕'; x.setAttribute('aria-label', 'ปิดตัวอย่าง');
  x.onclick = ev => { ev.stopPropagation(); fig.classList.remove('live'); fr.remove(); x.remove(); b.focus(); };
  fig.classList.add('live'); fig.append(fr, x); x.focus();
});
