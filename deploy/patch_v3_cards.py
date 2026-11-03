"""Patch v3 (การ์ด): ภาพพื้นหลังการ์ดบทเรียนรายสัปดาห์ใน assets/js/app.js และลิงก์ cards.css ใน index.html"""
import sys, os, shutil
R = sys.argv[1]; B = os.path.join(R, '_backup_before_nanolab3d_v3')
def bk(rel):
    src, dst = os.path.join(R, rel), os.path.join(B, rel)
    if os.path.exists(src) and not os.path.exists(dst): os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)
log = []
rel = 'assets/js/app.js'; p = os.path.join(R, rel); s = open(p, encoding='utf-8').read()
old = """      <div class="week-card ${isExam ? 'is-exam-card' : ''}" style="--card-accent: ${cardColor};">
        <div>
          <div class="week-card-top">
            <span class="week-badge-num">สัปดาห์ที่ ${week.week}</span>
            <div class="week-icon-box">
              <i class="${week.icon || 'fas fa-book-open'}"></i>
            </div>
          </div>"""
new = """      <div class="week-card has-media ${isExam ? 'is-exam-card' : ''}" style="--card-accent: ${cardColor};">
        <div>
          <figure class="week-card-media">
            <img src="assets/images/cards/week_${String(week.week).padStart(2, '0')}.webp" alt="" loading="lazy" decoding="async" width="800" height="450">
            <figcaption class="week-card-top">
              <span class="week-badge-num">สัปดาห์ที่ ${week.week}</span>
              <span class="week-phase-chip" title="${escapeHtml(phaseName(week.phase))}">${escapeHtml(phaseName(week.phase))}</span>
              <div class="week-icon-box" aria-hidden="true">
                <i class="${week.icon || 'fas fa-book-open'}"></i>
              </div>
            </figcaption>
            ${isExam ? '<span class="week-media-tag exam"><i class="fas fa-file-signature"></i> สัปดาห์สอบ</span>' : (hasSim && week.simulation_url.indexOf('nanolab3d') >= 0 ? '<span class="week-media-tag"><i class="fas fa-flask"></i> NanoLab 3D</span>' : '')}
          </figure>"""
if 'week-card-media' not in s:
    if old not in s: raise SystemExit('ไม่พบโครงการ์ดเดิมใน app.js')
    s = s.replace(old, new, 1)
    s += """

// ชื่อช่วงการเรียนรู้แบบสั้นสำหรับป้ายบนภาพการ์ด
function phaseName(id) {
  const ph = ((AppState.courseData && AppState.courseData.phases) || []).find(p => String(p.id) === String(id));
  return ph ? String(ph.name).replace(/^Phase\\s*\\d+:\\s*/, '') : ('ช่วงที่ ' + id);
}
"""
    bk(rel); open(p, 'w', encoding='utf-8').write(s); log.append('app.js: การ์ดมีภาพพื้นหลัง')
rel = 'index.html'; p = os.path.join(R, rel); s = open(p, encoding='utf-8').read()
if 'cards.css' not in s:
    a = '<link rel="stylesheet" href="assets/css/main.css">'
    if a not in s: raise SystemExit('ไม่พบ main.css ใน index.html')
    s = s.replace(a, a + '\n    <link rel="stylesheet" href="assets/css/cards.css">', 1); bk(rel); open(p, 'w', encoding='utf-8').write(s); log.append('index.html: cards.css')
print('\n'.join(log) or 'ไม่มีอะไรต้องแก้')
