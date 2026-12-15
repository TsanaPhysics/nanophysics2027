/**
 * 4014971 Physical Nanotechnology - Rubric Evaluator & Certificate Generator
 * Faculty of Science and Technology, Rambhai Barni Rajabhat University (RBRU)
 * Author: Antigravity IDE
 */

const RubricEvaluator = {
  activeRubricId: null,
  activeTargetKey: null,
  currentSelections: {},

  // Open Rubric Modal
  open(targetKey) {
    if (!AppState.rubricsData || !AppState.rubricsData.rubrics) {
      showToast('⚠️ ไม่พบข้อมูลเกณฑ์การประเมิน', 'warning');
      return;
    }

    // Mapping score key to rubric
    const map = {
      'lab_code': 'rubric_nanophysics_concept',
      'nanophysics_concept': 'rubric_nanophysics_concept',
      'innovation_media': 'rubric_innovation_media',
      'lesson_plan': 'rubric_active_lesson_plan',
      'active_lesson_plan': 'rubric_active_lesson_plan',
      'lesson_plan_micro': 'rubric_microteaching',
      'microteaching': 'rubric_microteaching',
      'final_project': 'rubric_innovation_media'
    };

    const rubricId = map[targetKey] || 'rubric_nanophysics_concept';
    const rubric = AppState.rubricsData.rubrics.find(r => r.id === rubricId);
    if (!rubric) return;

    this.activeRubricId = rubricId;
    this.activeTargetKey = targetKey;
    this.currentSelections = {};

    // Pre-fill with default excellent
    rubric.criteria.forEach((crit, idx) => {
      this.currentSelections[idx] = 'excellent';
    });

    const modal = document.getElementById('rubricModal');
    if (!modal) return;

    this.render(rubric);
    modal.classList.add('active');
    document.body.style.overflow = 'hidden';
  },

  showCertificate(opts) {
    openCertificateModal(opts);
  },

  // Render Rubric Table
  render(rubric) {
    const titleEl = document.getElementById('rubricModalTitle');
    const bodyEl = document.getElementById('rubricModalBody');
    if (!titleEl || !bodyEl) return;

    titleEl.textContent = rubric.title;

    bodyEl.innerHTML = `
      <p style="color: var(--text-muted); font-size: 0.95rem; margin-bottom: 1.5rem;">
        คลิกเลือกระดับคุณภาพในแต่ละเกณฑ์เพื่อคำนวณคะแนนตามสภาพจริง (Authentic Assessment) แล้วกดบันทึกคะแนนเข้าสู่สมุดเกรด
      </p>

      <div style="overflow-x: auto;">
        <table class="grade-breakdown-table" style="font-size: 0.9rem;">
          <thead>
            <tr>
              <th style="min-width: 180px;">ประเด็นการประเมิน (น้ำหนัก)</th>
              <th style="min-width: 160px;">ดีมาก (4 แต้ม)</th>
              <th style="min-width: 160px;">ดี (3 แต้ม)</th>
              <th style="min-width: 160px;">พอใช้ (2 แต้ม)</th>
              <th style="min-width: 160px;">ปรับปรุง (1 แต้ม)</th>
            </tr>
          </thead>
          <tbody>
            ${rubric.criteria.map((crit, idx) => {
              const currentLvl = this.currentSelections[idx];
              return `
                <tr>
                  <td>
                    <strong>${crit.name}</strong>
                    <div style="font-size: 0.8rem; color: var(--rbru-accent); font-weight: 600;">น้ำหนัก: ${crit.weight}%</div>
                  </td>
                  ${['excellent', 'good', 'fair', 'poor'].map(lvl => {
                    const isSelected = currentLvl === lvl;
                    return `
                      <td style="cursor: pointer; transition: all 0.2s; background: ${isSelected ? 'rgba(0, 132, 255, 0.12)' : 'transparent'}; border: ${isSelected ? '2px solid var(--rbru-accent)' : '1px solid var(--border-light)'}; border-radius: 6px;" onclick="RubricEvaluator.selectLevel(${idx}, '${lvl}')">
                        <div style="display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.35rem; font-weight: 700; color: ${isSelected ? 'var(--rbru-accent)' : 'inherit'};">
                          <i class="${isSelected ? 'fas fa-dot-circle' : 'far fa-circle'}"></i>
                          ${lvl === 'excellent' ? 'ดีมาก (100%)' : lvl === 'good' ? 'ดี (75%)' : lvl === 'fair' ? 'พอใช้ (50%)' : 'ปรับปรุง (25%)'}
                        </div>
                        <div style="font-size: 0.82rem; line-height: 1.4; color: var(--text-secondary);">
                          ${crit.levels[lvl]}
                        </div>
                      </td>
                    `;
                  }).join('')}
                </tr>
              `;
            }).join('')}
          </tbody>
        </table>
      </div>

      <div style="margin-top: 1.5rem; display: flex; align-items: center; justify-content: space-between; background: var(--bg-surface-subtle); padding: 1.25rem 1.5rem; border-radius: var(--radius-lg); border: 1px solid var(--border-light); flex-wrap: wrap; gap: 1rem;">
        <div>
          <span style="font-size: 0.9rem; color: var(--text-muted); display: block;">คะแนนคำนวณสุทธิ (เต็ม 20 คะแนน):</span>
          <strong id="rubricCalculatedScore" style="font-size: 1.8rem; color: var(--success); font-family: 'Outfit', sans-serif;">20.0 / 20.0</strong>
        </div>
        <div>
          <button class="btn-primary" onclick="RubricEvaluator.saveScore()">
            <i class="fas fa-save"></i> บันทึกผลการประเมินลงใน Gradebook
          </button>
        </div>
      </div>
    `;

    this.calculateScore(rubric);
  },

  // Select Level
  selectLevel(critIdx, level) {
    this.currentSelections[critIdx] = level;
    const rubric = AppState.rubricsData.rubrics.find(r => r.id === this.activeRubricId);
    if (rubric) this.render(rubric);
  },

  // Calculate Score
  calculateScore(rubric) {
    const levelMultipliers = {
      'excellent': 1.0,
      'good': 0.75,
      'fair': 0.50,
      'poor': 0.25
    };

    let totalPercent = 0;
    rubric.criteria.forEach((crit, idx) => {
      const lvl = this.currentSelections[idx] || 'excellent';
      const mult = levelMultipliers[lvl];
      totalPercent += (crit.weight * mult);
    });

    // Score out of 20
    const finalScore = (totalPercent / 100) * 20;
    const scoreEl = document.getElementById('rubricCalculatedScore');
    if (scoreEl) {
      scoreEl.textContent = `${finalScore.toFixed(1)} / 20.0 (${totalPercent.toFixed(0)}%)`;
    }
    return finalScore;
  },

  // Save Score
  saveScore() {
    const rubric = AppState.rubricsData.rubrics.find(r => r.id === this.activeRubricId);
    if (!rubric) return;

    const finalScore = this.calculateScore(rubric);
    AppState.studentProgress.scores[this.activeTargetKey] = finalScore;
    saveProgress();
    updateProgressUI();

    showToast(`บันทึกคะแนน ${rubric.title} เรียบร้อยแล้ว: ${finalScore.toFixed(1)} คะแนน`, 'success');
    this.close();
  },

  // Close Modal
  close() {
    const modal = document.getElementById('rubricModal');
    if (modal) modal.classList.remove('active');
    document.body.style.overflow = '';
  },

  // Show Certificate Modal
  showCertificate(info) {
    openCertificateModal(info);
  }
};

// Global helper
function openRubricModal(targetKey) {
  RubricEvaluator.open(targetKey);
}

// Certificate Modal Open
function openCertificateModal(info) {
  const modal = document.getElementById('certificateModal');
  const certBody = document.getElementById('certificateModalBody');
  if (!modal || !certBody) return;

  const user = (info && info.student_name) ? info : ((window.Auth && Auth.currentUser) ? Auth.currentUser : { student_id: '', student_name: 'ผู้เรียนศูนย์การเรียนรู้นาโนเทคโนโลยี' });
  const studentName = (typeof escapeHtml === 'function') ? escapeHtml(String(user.student_name || 'ผู้เรียน')) : String(user.student_name || 'ผู้เรียน');
  const studentId = (typeof escapeHtml === 'function') ? escapeHtml(String(user.student_id || '')) : String(user.student_id || '');
  const totalScore = typeof calculateTotalScore === 'function' ? calculateTotalScore() : 85.0;
  const gradeInfo = typeof getLetterGrade === 'function' ? getLetterGrade(totalScore) : { grade: 'A', gpa: '4.0' };
  const now = new Date();
  const dateStr = now.toLocaleDateString('th-TH', { year: 'numeric', month: 'long', day: 'numeric' });
  const certId = 'RBRU-NANO2027-' + Math.random().toString(36).substring(2, 8).toUpperCase();

  if (window.GSheetsDB && user.student_id) {
    window.GSheetsDB.dualSync('Certificates', {
      cert_id: certId,
      student_id: user.student_id,
      student_name: user.student_name,
      total_score: Number(totalScore.toFixed(1)),
      grade: gradeInfo.grade
    }).catch(() => {});
  }

  certBody.innerHTML = `
    <div style="background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%); color: #0b192c; padding: 2.75rem 2.5rem; border-radius: 14px; border: 10px double #1e3e62; box-shadow: 0 18px 50px rgba(0,0,0,0.3); text-align: center; position: relative; font-family: 'Sarabun', sans-serif; overflow: hidden;">
      
      <!-- Watermark / Background Accent -->
      <div style="position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; opacity: 0.04; pointer-events: none;">
        <i class="fas fa-atom" style="font-size: 20rem; color: #1e3e62;"></i>
      </div>

      <!-- Top Gold Accent Line -->
      <div style="width: 120px; height: 4px; background: linear-gradient(90deg, #0284c7, #f59e0b, #0284c7); border-radius: 99px; margin: 0 auto 1.25rem;"></div>

      <div style="margin-bottom: 1.15rem; position: relative; z-index: 1;">
        <div style="font-size: 1.35rem; font-weight: 800; color: #0b192c; letter-spacing: 0.08em; font-family: 'Outfit', sans-serif;">RAMBHAI BARNI RAJABHAT UNIVERSITY</div>
        <div style="font-size: 1.05rem; font-weight: 600; color: #1e3e62;">ศูนย์การเรียนรู้นาโนเทคโนโลยีเชิงฟิสิกส์ • คณะวิทยาศาสตร์และเทคโนโลยี มรภ.รำไพพรรณี</div>
      </div>

      <div style="font-size: 2rem; font-weight: 800; color: #d97706; margin-bottom: 0.35rem; font-family: 'Outfit', sans-serif; letter-spacing: 0.04em; text-transform: uppercase; position: relative; z-index: 1;">
        CERTIFICATE OF ACHIEVEMENT
      </div>
      <p style="font-size: 0.98rem; color: #475569; margin-bottom: 0.65rem; position: relative; z-index: 1;">ขอมอบเกียรติบัตรฉบับนี้ให้ไว้เพื่อแสดงว่า</p>

      <div style="font-size: 1.85rem; font-weight: 800; color: #0f172a; margin-bottom: 0.25rem; position: relative; z-index: 1;">
        ${studentName}
      </div>
      ${studentId ? `<div style="font-size: 0.88rem; color: #64748b; margin-bottom: 1.15rem; font-family: 'JetBrains Mono', monospace; position: relative; z-index: 1;">รหัสผู้เรียน: ${studentId}</div>` : '<div style="margin-bottom: 1rem;"></div>'}

      <div style="background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 10px; padding: 1rem 1.25rem; margin: 0 auto 1.5rem; max-width: 620px; position: relative; z-index: 1;">
        <div style="font-size: 0.88rem; color: #64748b; margin-bottom: 0.25rem;">ได้ผ่านการเรียนรู้และประเมินสมรรถนะในหลักสูตร</div>
        <h3 style="font-size: 1.25rem; font-weight: 700; color: #0b192c; margin-bottom: 0.15rem;">
          4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology)
        </h3>
        <p style="font-size: 0.88rem; color: #1e3e62; font-weight: 500;">
          สาขาวิชาฟิสิกส์ คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
        </p>
      </div>

      <div style="display: flex; justify-content: center; gap: 2.5rem; margin-bottom: 1.75rem; flex-wrap: wrap; position: relative; z-index: 1;">
        <div>
          <span style="font-size: 0.82rem; color: #64748b; display: block;">คะแนนรวมทั้งสิ้น</span>
          <strong style="font-size: 1.55rem; color: #0b192c; font-family: 'Outfit', sans-serif;">${totalScore.toFixed(1)} / 100</strong>
        </div>
        <div>
          <span style="font-size: 0.82rem; color: #64748b; display: block;">ระดับผลการประเมิน</span>
          <strong style="font-size: 1.55rem; color: #d97706; font-family: 'Outfit', sans-serif;">เกรด ${gradeInfo.grade} (${gradeInfo.gpa})</strong>
        </div>
        <div>
          <span style="font-size: 0.82rem; color: #64748b; display: block;">สถานะการรับรอง</span>
          <strong style="font-size: 1.55rem; color: #059669;">ผ่านเกณฑ์มาตรฐาน</strong>
        </div>
      </div>

      <div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 1.5rem; flex-wrap: wrap; margin-top: 1.25rem; padding: 1.25rem 1.5rem 0; border-top: 1px solid #e2e8f0; position: relative; z-index: 1;">
        <div style="text-align: left; font-size: 0.84rem; color: #64748b; line-height: 1.6;">
          <div>ให้ไว้ ณ วันที่: <strong style="color: #0f172a;">${dateStr}</strong></div>
          <div>รหัสตรวจสอบ: <strong style="color: #0284c7; font-family: 'JetBrains Mono', monospace;">${certId}</strong></div>
        </div>

        <!-- Official Academic Seal -->
        <div style="display: flex; flex-direction: column; align-items: center;">
          <div style="width: 68px; height: 68px; border-radius: 50%; border: 2px dashed #d97706; background: radial-gradient(circle, #fef3c7 0%, #fde68a 100%); display: flex; flex-direction: column; align-items: center; justify-content: center; color: #92400e; font-size: 0.62rem; font-weight: 800; box-shadow: 0 4px 12px rgba(217, 119, 6, 0.25);">
            <i class="fas fa-award" style="font-size: 1.2rem; color: #b45309; margin-bottom: 2px;"></i>
            <span>RBRU</span>
            <span>NANO</span>
          </div>
        </div>

        <!-- Handwritten Digital Signature: ผศ.ดร.ชีวะ ทัศนา -->
        <div style="text-align: center; min-width: 230px;">
          <div style="height: 64px; display: flex; align-items: center; justify-content: center; margin-bottom: 2px;">
            <img src="assets/images/signature_chewa.png" alt="ลายเซ็น ผศ.ดร.ชีวะ ทัศนา"
                 style="max-height: 60px; max-width: 210px; object-fit: contain; display: block;"
                 onerror="this.style.display='none'; this.nextElementSibling.style.display='block';">
            <svg viewBox="0 0 260 76" width="215" height="62" style="display: none; overflow: visible;" aria-label="ลายเซ็น ผศ.ดร.ชีวะ ทัศนา">
              <defs>
                <linearGradient id="chewaInk" x1="0%" y1="0%" x2="100%" y2="0%">
                  <stop offset="0%" stop-color="#1e3a8a"/>
                  <stop offset="55%" stop-color="#1d4ed8"/>
                  <stop offset="100%" stop-color="#1e3a8a"/>
                </linearGradient>
              </defs>
              <!-- Handwritten calligraphic stroke for Chewa Thassana -->
              <path d="M 24 44 C 14 26, 36 10, 52 18 C 36 22, 22 46, 38 52 C 50 56, 62 34, 70 22 C 66 36, 64 48, 72 48 C 78 48, 84 36, 90 36 C 96 36, 92 48, 100 47 C 108 46, 114 35, 120 38 C 124 40, 122 47, 130 46 C 138 45, 146 28, 152 18 C 147 32, 145 48, 154 48 C 162 48, 170 34, 178 36 C 184 38, 182 47, 192 46 C 202 45, 212 34, 224 38 C 232 40, 236 44, 246 40"
                    fill="none" stroke="url(#chewaInk)" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/>
              <!-- Signature underline flourish -->
              <path d="M 32 61 C 92 53, 172 51, 238 56"
                    fill="none" stroke="url(#chewaInk)" stroke-width="1.7" stroke-linecap="round" opacity="0.85"/>
              <path d="M 74 66 C 122 61, 168 61, 206 64"
                    fill="none" stroke="url(#chewaInk)" stroke-width="1.1" stroke-linecap="round" opacity="0.55"/>
            </svg>
          </div>
          <div style="font-size: 0.86rem; color: #334155; border-top: 1px solid #94a3b8; padding-top: 0.35rem; line-height: 1.45;">
            <strong style="color: #0f172a;">(ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา)</strong><br>
            อาจารย์ผู้รับผิดชอบรายวิชาและผู้อำนวยการศูนย์การเรียนรู้ฯ
          </div>
        </div>
      </div>

    </div>

    <div style="margin-top: 1.25rem; text-align: center;">
      <button class="btn-primary" onclick="window.print()">
        <i class="fas fa-print"></i> พิมพ์ / บันทึกเกียรติบัตร (PDF)
      </button>
      <button class="btn-ctrl" style="margin-left: 0.75rem;" onclick="closeCertificateModal()">
        <i class="fas fa-times"></i> ปิดหน้าต่าง
      </button>
    </div>
  `;

  modal.classList.add('active');
  document.body.style.overflow = 'hidden';
}

function closeCertificateModal() {
  const modal = document.getElementById('certificateModal');
  if (modal) modal.classList.remove('active');
  document.body.style.overflow = '';
}
