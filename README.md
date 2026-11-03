# 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology)
**สถาปัตยกรรมระบบจัดการเรียนรู้ดิจิทัล (Modular Courseware & 3D Virtual Lab Ecosystem)**  
คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี (RBRU)  
อาจารย์ผู้รับผิดชอบรายวิชาและผู้สอน: **ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา (Asst. Prof. Dr. Chewa Thassana)**  
🌐 **Live URL:** `https://chewa.rbru.ac.th/nanophysics/`

---

## 📁 โครงสร้างโฟลเดอร์และการจัดเก็บไฟล์มาตรฐาน (Standardized Directory Architecture)

จัดระเบียบตามรูปแบบเดียวกับรายวิชา **4124941 วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์ (`cs2027`)** แยกส่วนแสดงผล (View), ลอจิกควบคุม (Controller), ฐานข้อมูล JSON/SQLite (Model), และห้องทดลองเสมือนจริง 3D (Simulations) ออกจากกันอย่างชัดเจน เพื่อรองรับการพัฒนาต่อยอดได้ง่าย:

```text
nanophysics2027/
├── index.html                  # หน้าพอร์ทัลหลัก (3D Lab + 15 Weeks + Assessments + Labs Hub + LEQs AI)
├── tqf3.html                   # เอกสารรายละเอียดของรายวิชา (มคอ.3) ฉบับสมบูรณ์ (OBE 4 CLOs)
├── admin.php                   # ระบบบริหารจัดการและประเมินผลสำหรับอาจารย์ผู้สอน (Teacher Backend CMS, ต้องล็อกอินอาจารย์)
├── privacy.html                # ประกาศความเป็นส่วนตัว (PDPA) ไทย/อังกฤษ
├── tests/                      # ชุดทดสอบอัตโนมัติ (physics_check.php, api_test.sh, smoke_test.py)
├── deploy/                     # STAGING.md, gitignore, ตัวอย่างค่า xAPI, สคริปต์ปรับปรุง v2
├── admin_labs.php              # ตรวจผลการทดลอง NanoLab 3D ให้คะแนน และส่งออก CSV (ต้องล็อกอินอาจารย์)
├── README.md                   # คู่มือนักพัฒนาและการจัดโครงสร้างไฟล์
├── MASTER_PLAN.md              # แผนผังสถาปัตยกรรมและการเชื่อมโยงข้อมูลของระบบ
├── course.md                   # สรุปรายละเอียดรายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์
│
├── api/                        # ระบบ API หลังบ้าน (PHP Dual-Engine: SQLite3 + JSON Fallback)
│   ├── auth.php                # ระบบยืนยันตัวตนและสมัครสมาชิกนักศึกษา/อาจารย์
│   ├── submit_and_evaluate.php # ระบบส่งงานและประเมินผลตามเกณฑ์ Rubrics อัตโนมัติ
│   ├── lab_submit.php          # รับ/จัดเก็บผลการทดลอง NanoLab 3D ให้คะแนนฝั่งเซิร์ฟเวอร์ CSV/Moodle
│   ├── lab_params.php          # ชุดตัวอย่างไม่ทราบค่าประจำตัวนักศึกษา
│   ├── lab_core.php            # แบบจำลองฟิสิกส์ฝั่งเซิร์ฟเวอร์ CSRF xAPI ตำแหน่งไฟล์ส่วนบุคคล
│   └── google_sheets_sync.php  # ระบบซิงก์คะแนนเข้ากับ Google Sheets แบบเรียลไทม์
│
├── assets/                     # ทรัพยากรส่วนหน้า (Frontend Assets)
│   ├── css/
│   │   └── main.css            # สไตล์ชีตหลักและตัวแปร CSS Theme (Dark/Light Mode)
│   ├── js/
│   │   ├── app.js              # ตัวควบคุมหลัก โหลด JSON และเรนเดอร์ 15 สัปดาห์ / Labs / Simulators
│   │   ├── auth.js             # ระบบจัดการเซสชันล็อกอินนักศึกษา (LocalStorage + PHP Session)
│   │   ├── assessment-engine.js# เครื่องยนต์ข้อสอบ Pre-test / Post-test / Midterm / Final
│   │   ├── rubric-evaluator.js # ระบบประเมินตามสภาพจริง (Analytic Rubrics) และใบรับรองสมรรถนะ
│   │   └── ai-agent.js         # ผู้ช่วยอัจฉริยะ "น้อง LEQs AI Agent" (RAG + Web Speech TTS/STT)
│   ├── docs/                   # เอกสารต้นฉบับ มคอ.3 (.docx, .pdf)
│   ├── images/                 # รูปภาพและสื่อวิดีโอประกอบรายวิชา
│   └── slides/                 # สไลด์บรรยายประจำสัปดาห์ (.pptx / .pdf)
│
├── config/
│   └── google_sheets_settings.json # ค่าตั้งต้น Webhook สำหรับเชื่อมต่อ Google Sheets
│
├── data/                       # คลังข้อมูล JSON ขับเคลื่อนหน้าเว็บ (Data-Driven Architecture)
│   ├── course_manifest.json    # โครงสร้างรายวิชา 15 สัปดาห์, 4 CLOs, สัดส่วนคะแนน 100%
│   ├── quizzes_bank.json       # คลังข้อสอบ Pre-test & Post-test ครบทั้ง 15 สัปดาห์ + สอบกลางภาค/ปลายภาค
│   ├── labs_database_180.json  # คลังใบงานปฏิบัติการนาโนฟิสิกส์ พร้อมสมการ LaTeX และโค้ด Python
│   ├── simulators_catalog.json # บัญชีรายชื่อซิมูเลเตอร์ 3D ในระบบ
│   ├── rubrics_criteria.json   # เกณฑ์ Analytic Rubrics 4 ระดับ (CLO 1–4)
│   ├── users.json              # ข้อมูลบัญชีผู้ใช้เริ่มต้น
│   └── worksheets/             # ใบงานปฏิบัติการเชิงโต้ตอบรายสัปดาห์
│       └── worksheet_week01_sv_ratio.html
│
├── database/                   # ระบบฐานข้อมูล SQLite3 และสคริปต์ SQL
│   ├── db.php                  # ตัวเชื่อมต่อ PDO SQLite3 พร้อมระบบสร้างตารางอัตโนมัติ
│   ├── init_db.php             # สคริปต์ตั้งต้นฐานข้อมูลและข้อมูลตัวอย่าง
│   ├── course_database.sqlite3 # ไฟล์ฐานข้อมูล SQLite3
│   ├── schema_sqlite.sql       # โครงสร้างตาราง SQLite
│   └── schema_mysql.sql        # โครงสร้างตาราง MySQL สำหรับขยายระบบในอนาคต
│
├── lessons/                    # บทเรียนออนไลน์รายสัปดาห์ (Week 01 - Week 15)
│   ├── week_01.html            # สัปดาห์ที่ 1: ปฐมบทนาโนเทคโนโลยีและอัตราส่วนพื้นที่ผิวต่อปริมาตร (S/V Ratio)
│   ├── week_02.html            # สัปดาห์ที่ 2: โครงสร้างวัสดุนาโน 0D, 1D, 2D, 3D และท่อนาโนคาร์บอน
│   ├── ...
│   └── week_15.html            # สัปดาห์ที่ 15: นาโนเทคโนโลยีเพื่อความยั่งยืน การนำเสนอโครงงาน และสอบปลายภาค
│
├── simulations/                # ห้องปฏิบัติการจำลองเสมือนจริง 3D (WebGL / Three.js / MediaPipe AR)
│   ├── chapter01_sv_ratio_3d_simulator.html      # บทที่ 1: 3D Cube Slicing & S/V Ratio Simulator
│   ├── chapter01_lotus_sv_phenomenon.html        # บทที่ 1: ปรากฏการณ์ใบัว (Lotus Effect) & พลังงานพื้นผิว
│   ├── chapter02_quantum_confinement_cnt.html    # บทที่ 2: Quantum Confinement & Carbon Nanotube (n,m)
│   ├── chapter07_sputtering_pvd_lab.html         # บทที่ 7: DC/RF Magnetron Sputtering & Thin-Film PVD
│   ├── chapter09_xrd_crystal_bragg_lab.html      # บทที่ 9: XRD Bragg's Law & Debye-Scherrer Analyzer
│   ├── nanolab3d/                                # ★ NanoLab 3D: ห้องปฏิบัติการเสมือน 3 มิติ 7 ปฏิบัติการ (ส่งผลได้จริง)
│   │   ├── index.html                            # หน้ารวมปฏิบัติการ + ผลการทดลองของฉัน
│   │   ├── labkit.js / labkit.css                # โมดูลกลาง: ฉาก 3D, ตารางบันทึกผล, กราฟ+ถดถอย, คำถาม, ส่งผล
│   │   ├── lab01_sv_ratio.html                   # สัปดาห์ 1 • CLO 1: S/V ratio, อะตอมผิว, BET, Tm
│   │   ├── lab02_quantum_dot.html                # สัปดาห์ 3 • CLO 2: จุดควอนตัม สมการของบรูส
│   │   ├── lab03_lspr.html                       # สัปดาห์ 5 • CLO 2: LSPR และเซนเซอร์ดัชนีหักเห
│   │   ├── lab04_sputtering.html                 # สัปดาห์ 7 • CLO 3: DC Magnetron Sputtering + QCM
│   │   ├── lab05_xrd.html                        # สัปดาห์ 9 • CLO 3: XRD แบรกก์ เชอร์เรอร์ Williamson–Hall
│   │   ├── lab06_afm.html                        # สัปดาห์ 10 • CLO 3: AFM และ tip convolution
│   │   ├── lab07_lotus_contact_angle.html        # สัปดาห์ 12 • CLO 4: มุมสัมผัส แคสซี–แบกซ์เตอร์ Nanosafety
│   │   ├── lab08_stm_tunneling.html              # สัปดาห์ 2 • CLO 2: ปรากฏการณ์อุโมงค์ควอนตัม (STM)
│   │   ├── lab09_superparamagnetism.html         # สัปดาห์ 6 • CLO 2: ซูเปอร์พาราแมกเนติก Fe₃O₄ (VSM)
│   │   ├── lab10_dssc_photocatalysis.html        # สัปดาห์ 11 • CLO 4: DSSC และตัวเร่งปฏิกิริยาเชิงแสง TiO₂
│   │   └── sw.js, manifest.webmanifest           # ใช้งานออฟไลน์ (PWA)
│   ├── voxel_lab.html                            # 3D Voxel & Nanostructure Sandbox
│   ├── mediapipe_hands/                          # โมดูลตรวจจับมือ 21 จุดแบบ Offline-ready
│   └── coding4kid/                               # โมดูลฝึกตรรกะและการจำลองเชิงคำนวณ
│
└── scratch/                    # สคริปต์เครื่องมือสำหรับนักพัฒนา (Build & FTP Deployment Scripts)
    ├── build_nanophysics_portal.py # สคริปต์สร้างหน้า index.html
    ├── gen_data_json.py            # สคริปต์สร้าง course_manifest.json, simulators_catalog.json, rubrics_criteria.json
    ├── gen_labs_and_quizzes.py     # สคริปต์สร้าง labs_database_180.json และ quizzes_bank.json
    └── ftp_deploy_nanophysics.py   # สคริปต์อัปโหลดขึ้นเซิร์ฟเวอร์ chewa.rbru.ac.th/nanophysics
```

---

## 🚀 แนวทางการพัฒนาเพิ่มเติม (How to Extend Easily)

1. **การเพิ่มหรือแก้ไขเนื้อหาประจำสัปดาห์:**
   - แก้ไขข้อมูลเมตาดาต้า (ชื่อบทเรียน, ชั่วโมง, ลิงก์ซิมูเลเตอร์, ลิงก์สไลด์) ได้ที่ไฟล์ [`data/course_manifest.json`](file:///Users/chewathassana/Downloads/nanophysics2027/data/course_manifest.json)
   - แก้ไขเนื้อหาบทเรียนรายสัปดาห์ได้ที่โฟลเดอร์ [`lessons/week_01.html`](file:///Users/chewathassana/Downloads/nanophysics2027/lessons/week_01.html) ถึง [`lessons/week_15.html`](file:///Users/chewathassana/Downloads/nanophysics2027/lessons/week_15.html)
2. **การเพิ่มซิมูเลเตอร์ 3D ชิ้นใหม่:**
   - นำไฟล์ `.html` ไปวางในโฟลเดอร์ `simulations/` โดยตั้งชื่อตามหมวดหมู่ เช่น `chapter05_nanolithography_3d.html`
   - เพิ่มรายการใน [`data/simulators_catalog.json`](file:///Users/chewathassana/Downloads/nanophysics2027/data/simulators_catalog.json) หน้าเว็บหลักจะดึงไปแสดงผลในการ์ดอัตโนมัติ
3. **การเพิ่มข้อสอบ Pre-test / Post-test:**
   - เพิ่มหรือแก้ไขโจทย์ ตัวเลือก 4 ตัวเลือก และคำอธิบายเฉลยในไฟล์ [`data/quizzes_bank.json`](file:///Users/chewathassana/Downloads/nanophysics2027/data/quizzes_bank.json)
4. **การอัปโหลดขึ้นเซิร์ฟเวอร์มหาวิทยาลัย (`chewa.rbru.ac.th/nanophysics`):**
   - รันคำสั่ง `python3 scratch/ftp_deploy_nanophysics.py` เพื่อซิงก์ไฟล์ทั้งหมดขึ้นเซิร์ฟเวอร์โดยอัตโนมัติ

