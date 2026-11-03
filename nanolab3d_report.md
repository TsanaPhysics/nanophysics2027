# รายงานการตรวจสอบและพัฒนาห้องปฏิบัติการเสมือน 3 มิติ (NanoLab 3D)
รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ — อ้างอิงแกนหลักจาก `course.md` (CLO 1–4)
วันที่ 3 พฤศจิกายน 2569

## 1. ข้อผิดพลาดที่ตรวจพบ
### 1.1 ซิมูเลเตอร์ไม่ตรงกับเนื้อหารายวิชา (อ้างอิง `data/course_manifest.json`, `simulations/*.html`)
- `chapter10_bloch_sphere_qubit.html` เนื้อหาจริงคือ “แกลเลอรีจัดแสดงโครงงานนวัตกรรม” แต่ผูกกับสัปดาห์ที่ 6 (สมบัติแม่เหล็ก)
- `chapter10_quantum_entanglement.html` เนื้อหาจริงคือ “ตัวสแกนความปลอดภัยโค้ด” แต่ผูกกับสัปดาห์ที่ 2 (ควอนตัม)
- `chapter01_sec0_ar_metrology.html` เนื้อหาจริงคือ “ปริศนาข้ามแม่น้ำ” แต่ผูกกับสัปดาห์ที่ 10 (SEM/TEM/AFM)
- ไฟล์ `chapter03_*`, `chapter08_*`, `chapter10_*` หลายไฟล์ยกมาจากรายวิชา 4124941 (cs2027) ชื่อเรื่องยังเป็นวิทยาการคำนวณ
- สัปดาห์ที่ 3, 4, 5, 11 ใช้ซิมูเลเตอร์ตัวเดียวกัน (`chapter02_quantum_confinement_cnt.html`) สัปดาห์ที่ 8 ใช้ตัวเดียวกับสัปดาห์ที่ 1

### 1.2 ไฟล์ซ้ำซ้อน (MD5 เหมือนกันทุกไบต์)
- `sputtering_lab.html` = `chapter07_sputtering_pvd_lab.html`
- `xrd_crystal_lab.html` = `chapter09_xrd_crystal_bragg_lab.html`
- `quantum_nanolab.html` = `chapter02_quantum_confinement_cnt.html`
- `chapter10_project_roadmap.html` = `chapter10_project_roadmap_generator.html`

### 1.3 ระบบหลังบ้านยังเป็นของรายวิชา cs2027
- `api/submit_and_evaluate.php` ประเมินด้วยเกณฑ์การคิดเชิงคำนวณ (decomp/pattern/abstr/algo) ไม่รองรับข้อมูลการทดลองนาโน
- `database/db.php` ชื่อฐานข้อมูล MySQL `rbru_cs2027_db` • `database/schema_sqlite.sql` หัวไฟล์ระบุรายวิชา 4124941
- `assets/js/auth.js` ใช้คีย์ `cs2027_auth_user` • `config/google_sheets_settings.json` ชีต `CT_Submissions_2027`
- ไม่มีช่องทางให้ซิมูเลเตอร์ส่งข้อมูลการวัดเข้าระบบ

### 1.4 ความปลอดภัย
- `admin.php` ไม่มีการตรวจสิทธิ์ ผู้ใดเปิดก็เห็นสมุดคะแนนและส่งออก CSV ได้
- `data/users.json` (มีรหัสผ่านแบบแฮช) และ `database/course_database.sqlite3` ดาวน์โหลดตรงผ่านเว็บได้
- `config/google_sheets_settings.json` เปิดเผย URL Webhook

### 1.5 เอกสาร
- `README.md` บรรทัด 50 มีอักขระภาษาอื่นปน (“интерак티브”) • โฟลเดอร์ `assets/slides/` ว่าง

## 2. สิ่งที่พัฒนาใหม่ (ไฟล์ใหม่ทั้งหมด ไม่ได้แก้ไขไฟล์เดิม)
### 2.1 `simulations/nanolab3d/` ห้องปฏิบัติการเสมือน 3 มิติ 7 ปฏิบัติการ
| ปฏิบัติการ | สัปดาห์ | CLO | แบบจำลองทางฟิสิกส์ | ผลการวิเคราะห์ที่นักศึกษาต้องหา |
|---|---|---|---|---|
| LAB 01 `lab01_sv_ratio.html` | 1 | 1 | อนุภาค fcc สร้างทีละอะตอม นับอะตอมผิวจากเลขโคออร์ดิเนชัน, BET, กิบส์–ทอมสัน | Tb, β, ความหนาแน่นจาก SSA, % อะตอมผิว |
| LAB 02 `lab02_quantum_dot.html` | 3 | 2 | สมการของบรูส CdSe/CdS/InP, การกระจายขนาด 5% | Eg, ความชัน, μ*, รัศมีตามพลังงานที่กำหนด |
| LAB 03 `lab03_lspr.html` | 5 | 2 | LSPR ตาม Haiss et al. (2007), ความไว nm/RIU | ความไว S, ดัชนีหักเหตัวอย่างไม่ทราบค่า |
| LAB 04 `lab04_sputtering.html` | 7 | 3 | อัตราเคลือบ ∝ Y·Ω·P/D²·exp(−pD/(pD)₀), QCM | อัตราต่อวัตต์, (pD)₀, เวลาเคลือบ 100 nm |
| LAB 05 `lab05_xrd.html` | 9 | 3 | แบรกก์ + เชอร์เรอร์ + ความกว้างเครื่องมือ, 5 เฟส | ค่า a, ระบุสารไม่ทราบชนิด, ขนาดผลึก |
| LAB 06 `lab06_afm.html` | 10 | 3 | tip dilation หัววัดทรงกลม (FWHM² = D² + 4DRt) | รัศมีปลายหัววัด, ขนาดอนุภาคเฉลี่ย |
| LAB 07 `lab07_lotus_contact_angle.html` | 12 | 4 | แคสซี–แบกซ์เตอร์, ฝาทรงกลม, มุมไถล | θY, ค่า f สำหรับ 150°, การเกษตร + Nanosafety |

ทุกปฏิบัติการมี: ฉาก 3 มิติของเครื่องมือจริง • ค่าการวัดมีความคลาดเคลื่อนของเครื่องมือ • ตารางบันทึกผล (บันทึกร่างอัตโนมัติ) • กราฟพร้อมการถดถอยเชิงเส้น (ความชัน ± SE, R²) • คำถามท้ายการทดลอง • คะแนนเบื้องต้น (ข้อมูล 30 / วิเคราะห์ 50 / สรุปผล 20) • ส่งออก CSV/JSON • คิวส่งงานเมื่อออฟไลน์
- `labkit.js`, `labkit.css` โมดูลกลาง • `index.html` หน้ารวมปฏิบัติการ + “ผลการทดลองของฉัน”
- ตัวอย่างไม่ทราบค่า (LAB 03, 05, 06) สุ่มแยกตามเบราว์เซอร์ ลดการลอกคำตอบ

### 2.2 ระบบส่งและตรวจผล
- `api/lab_submit.php` รับผล (ตรวจรูปแบบ จำกัดขนาด ใช้รหัสจากเซสชันเมื่อล็อกอิน) เก็บในตาราง `lab_results` (สร้างอัตโนมัติ) สำรองเป็น `data/lab_results.json`
- `admin_labs.php` หน้าอาจารย์ (ต้องล็อกอินบัญชี role = instructor): ดูข้อมูลดิบ ผลถดถอย คำตอบ ให้คะแนนตรวจทาน ส่งออก CSV
- `data/.htaccess`, `database/.htaccess`, `config/.htaccess` ปิดการดาวน์โหลดไฟล์ข้อมูลส่วนบุคคล/ฐานข้อมูล/การตั้งค่า

### 2.3 การทดสอบ
- เปิดทุกหน้าใน Chromium ไม่มีข้อผิดพลาด JavaScript
- ทดสอบครบวงจร LAB 01: บันทึก 7 ค่า → วิเคราะห์ → ตอบ → ส่ง → บันทึกในฐานข้อมูล → อาจารย์ให้คะแนน → ส่งออก CSV → นักศึกษาเห็นคะแนน (PHP 8.3 + SQLite)

## 3. งานแก้ไขไฟล์เดิม (อนุมัติแล้ว ดำเนินการเมื่อ 3 พ.ย. 2569)
สำรองไฟล์เดิมทั้ง 21 ไฟล์ไว้ที่ `_backup_before_nanolab3d/` (โครงสร้างโฟลเดอร์เดิม) ก่อนแก้
1. `data/course_manifest.json` — ปฏิบัติการหลักของสัปดาห์ 1–13 และ 15 ชี้ไปยัง NanoLab 3D ซิมูเลเตอร์เดิมที่ตรงหัวข้อย้ายไปอยู่ใน `extra_simulations` (สัปดาห์ 14 คง `voxel_lab.html`)
2. `data/simulators_catalog.json` — เพิ่ม NanoLab 3D 8 รายการ ตัดรายการที่ย้ายไปเก็บถาวร
3. `lessons/week_02,03,04,05,07,08,09,10.html` — ลิงก์/iframe ที่ชี้ไฟล์ซ้ำเปลี่ยนเป็นปฏิบัติการ NanoLab 3D ของสัปดาห์นั้น • `tqf3.html` เปลี่ยนชื่อไฟล์ซ้ำเป็นไฟล์หลัก
4. `index.html` — การ์ด “AR Metrology Caliper 3D” (ไฟล์จริงเป็นปริศนาข้ามแม่น้ำ) เปลี่ยนเป็น “NanoLab 3D Virtual Lab” • ปุ่ม Python Sandbox ชี้ `chapter03_inbrowser_python_sandbox.html`
5. `admin.php` — เพิ่มการตรวจสิทธิ์ role = instructor (ไม่ใช่อาจารย์ได้ HTTP 403)
6. ชื่อรายวิชา cs2027/4124941 ในหัวไฟล์ `database/db.php`, `database/schema_*.sql`, `database/init_db.php`, `api/auth.php`, `api/google_sheets_sync.php`, `api/submit_and_evaluate.php` เปลี่ยนเป็น 4014971 • ชื่อฐานข้อมูล MySQL เป็น `rbru_nanophysics2027_db` (ระบบใช้ SQLite เป็นค่าเริ่มต้น จึงไม่กระทบ)
7. ย้าย 11 ไฟล์ไป `simulations/_archive/`: ไฟล์ซ้ำ 4 ไฟล์ + ไฟล์จากรายวิชา cs2027 7 ไฟล์ (bloch_sphere_qubit, quantum_entanglement, sec0_ar_metrology, innovation_gallery, poster_pitch_exam, python_live_sandbox, mediapipe_vision) ตรวจแล้วไม่มีไฟล์ใดอ้างอิงถึง
8. `README.md` — แก้อักขระปนบรรทัด 50 เพิ่มโครงสร้าง `nanolab3d/`, `lab_submit.php`, `admin_labs.php`

### ไม่ได้แก้ (ตั้งใจ)
- คีย์ `cs2027_auth_user` ใน `assets/js/auth.js` — เปลี่ยนแล้วผู้ใช้ทุกคนจะหลุดจากระบบ และ NanoLab 3D ใช้คีย์นี้ดึงรหัสนักศึกษา
- ชื่อชีต `CT_Submissions_2027` ใน `config/google_sheets_settings.json` — เป็นชีตจริงบน Google Drive
- สคริปต์ `scratch/gen_data_json.py`, `scratch/render_portals.py` ยังสร้างลิงก์แบบเดิม **ห้ามรันซ้ำ** มิฉะนั้นจะเขียนทับ `course_manifest.json` และหน้าบทเรียน

### ข้อสังเกตเพิ่มเติม
- `assets/js/app.js` มีฟังก์ชัน `renderSimulatorsHub()` แต่ `index.html` ไม่มีกล่อง `#simsGrid` คลังซิมูเลเตอร์จาก `simulators_catalog.json` จึงไม่แสดงบนหน้าหลัก (ปัญหาเดิม) การ์ดสัปดาห์ใน `#weeksGrid` แสดงลิงก์ใหม่ครบ 15 สัปดาห์แล้ว

## 4. รอบที่ 2: ปรับตามข้อเสนอแนะ 12 ข้อ (3 พ.ย. 2569)
สำรองไฟล์ก่อนแก้ทั้งหมด 39 ไฟล์ที่ `_backup_before_nanolab3d_v2/` และบันทึกเวอร์ชันใน git (`v2.0-nanolab3d`)

| ข้อ | สิ่งที่ทำ | ไฟล์ |
|---|---|---|
| 1 | คะแนนอย่างเป็นทางการคำนวณที่เซิร์ฟเวอร์ ตัวอย่างไม่ทราบค่าสร้างจาก HMAC ของรหัสนักศึกษา (แต่ละคนได้โจทย์ต่างกัน) | `api/lab_core.php`, `api/lab_params.php`, `api/lab_submit.php` |
| 2 | เพิ่ม LAB 08 STM (สัปดาห์ 2), LAB 09 ซูเปอร์พาราแมกเนติก (สัปดาห์ 6), LAB 10 DSSC + ตัวเร่งปฏิกิริยาเชิงแสง (สัปดาห์ 11) | `simulations/nanolab3d/lab08–10` |
| 3 | ความยินยอมก่อนเริ่มทดลอง ประกาศความเป็นส่วนตัว CSRF ลบข้อมูลตามระยะเก็บรักษา รองรับย้ายไฟล์ส่วนบุคคลนอก web root | `privacy.html`, `admin_labs.php`, `api/auth.php`, `admin.php` |
| 4 | สองภาษา ไทย/อังกฤษ (ปุ่ม EN/ไทย) | `labkit.js` และทุกปฏิบัติการ |
| 5 | เอกสารอ้างอิงพร้อม DOI หมายเหตุแบบจำลอง กราฟเทียบข้อมูลทดลองจริง (Yu et al. 2003 ใน LAB 02) | ทุกปฏิบัติการ |
| 6 | CSV นำเข้าสมุดคะแนน Moodle, xAPI ไปยัง LRS (ปิดไว้ ตั้งค่าที่ `config/xapi.json`) | `api/lab_submit.php`, `deploy/xapi.example.json` |
| 7 | WCAG: ลิงก์ข้าม แท็บใช้แป้นพิมพ์ได้ ป้ายกำกับฟอร์ม คำอธิบายกราฟ คอนทราสต์ โหมดประหยัดพลังงาน/ลดการเคลื่อนไหว | `labkit.js`, `labkit.css` |
| 8 | Design tokens กลาง และ Tailwind build แทน CDN (พอร์ทัล บทเรียน 15 สัปดาห์ ใบงาน ซิมูเลเตอร์เดิม 5 ไฟล์) | `assets/css/tokens.css`, `tailwind.portal.css`, `tailwind.pages.css` |
| 9 | Three.js และฟอนต์ในเครื่อง service worker ใช้งานออฟไลน์ | `assets/vendor/`, `sw.js`, `manifest.webmanifest` |
| 10 | ทำนายก่อนวัด (POE) พร้อมคำถามเปรียบเทียบ และกราฟกำหนดเอง | `labkit.js` |
| 11 | ผู้ช่วย LEQs ใช้ฐานความรู้นาโน 15 แนวคิดพร้อมที่มา เลิกดึง `users.json` แก้ข้อความ 4124941 ผู้ช่วยวิเคราะห์ข้อมูลในทุกปฏิบัติการ | `assets/js/ai-agent.js`, `data/nano_knowledge.json` |
| 12 | git (`.gitignore` ยกเว้นข้อมูลนักศึกษา/ความลับ), ชุดทดสอบ, ขั้นตอน staging | `tests/`, `deploy/STAGING.md` |

### ผลการทดสอบ
- `tests/physics_check.php` ผ่าน 7/7 • `tests/smoke_test.py` ผ่าน 10/10 ปฏิบัติการ (เปิดได้ ไม่มี JavaScript error ส่งผลได้คะแนนจากเซิร์ฟเวอร์)
- ทดสอบครบวงจร LAB 01 ภาษาไทย: ยินยอม → ทำนาย → บันทึก 7 ค่า → ผู้ช่วยวิเคราะห์ → ส่ง → คะแนนเซิร์ฟเวอร์ 98/100
- พอร์ทัลและบทเรียนแสดงผลด้วย Tailwind build ถูกต้อง

### ยังไม่ได้ทำ/ต้องดำเนินการเอง
- LTI 1.3 ต้องลงทะเบียนกับผู้ดูแล Moodle ของมหาวิทยาลัย
- `scratch/ftp_deploy_nanophysics.py` มีรหัสผ่าน FTP แบบข้อความธรรมดา ควรเปลี่ยนรหัสผ่านและอ่านจากตัวแปรสภาพแวดล้อม (ยกเว้นจาก git แล้ว)
- ป้ายในแผงควบคุมเครื่องมือของ LAB 01–07 ยังเป็นภาษาไทยในโหมดอังกฤษ (LAB 08–10 เป็นสองภาษาครบ)
- ส่วนอื่นของพอร์ทัลยังโหลด Font Awesome, SweetAlert2, MathJax, Three.js r128 และ MediaPipe จาก CDN
- ไม่ควรรัน `scratch/gen_data_json.py` และ `scratch/render_portals.py` ซ้ำ จะเขียนทับการแก้ไข

## 5. รอบที่ 3: การ์ดภาพพื้นหลัง ความปลอดภัยไซเบอร์ และการทดสอบฐานข้อมูล (3 พ.ย. 2569)
สำรองไฟล์ 32 ไฟล์ที่ `_backup_before_nanolab3d_v3/`

### 5.1 ช่องโหว่ที่พบและแก้แล้ว
| ระดับ | ช่องโหว่ | ไฟล์ | การแก้ไข |
|---|---|---|---|
| วิกฤต | รหัสผ่านสากล `123456`/`PhysiK66` ใช้เข้าบัญชีใดก็ได้รวมถึงบัญชีอาจารย์ | `api/auth.php` | ลบออก |
| วิกฤต | ใครก็แก้ URL Webhook ได้ (ส่งข้อมูลนักศึกษาไปเซิร์ฟเวอร์อื่น) และอ่าน URL จริงได้ | `api/google_sheets_sync.php` | อาจารย์ + CSRF, จำกัดปลายทางเป็น script.google.com, ตรวจใบรับรอง TLS |
| สูง | ผู้ไม่ได้ล็อกอินดึงงานและคะแนนของนักศึกษาทุกคนได้ | `api/submit_and_evaluate.php` | อาจารย์เห็นทั้งหมด นักศึกษาเห็นเฉพาะของตน |
| สูง | Stored XSS ผ่านชื่อนักศึกษา + คุกกี้เซสชันไม่มี HttpOnly | `assets/js/app.js`, PHP ทุกไฟล์ | escape ผลลัพธ์, ตัดแท็กก่อนบันทึก, คุกกี้ HttpOnly/SameSite/Secure |
| สูง | ไม่จำกัดการเดารหัสผ่าน, บอกได้ว่ารหัสใดมีอยู่ในระบบ, ไม่เปลี่ยน session id หลังล็อกอิน | `api/auth.php` | rate limit (HTTP 429), ข้อความเดียวกัน, session_regenerate_id |
| กลาง | บัญชีทั้ง 32 บัญชีใช้รหัสผ่านเริ่มต้นที่เปิดเผยในซอร์สโค้ด | `data/users.json` | บังคับเปลี่ยนเมื่อล็อกอิน บัญชีอาจารย์ไม่ได้สิทธิ์จนกว่าจะเปลี่ยน |
| กลาง | CORS `*`, ไม่มีหัวข้อความปลอดภัย, ไม่มี CSP | `.htaccess`, API | ลบ CORS, เพิ่ม nosniff/X-Frame-Options/Referrer/Permissions/HSTS/CSP |
| กลาง | โฟลเดอร์ `.git`, `scratch/` (มีรหัสผ่าน FTP), `tests/`, `deploy/`, สำรอง เปิดผ่านเว็บได้ | `.htaccess` | ปิดด้วย RewriteRule และ FilesMatch |
| กลาง | SQLite ไม่มี busy timeout (เสี่ยง database is locked) | `database/db.php` | busy_timeout 10 วินาที, synchronous=NORMAL |
| กลาง | schema_mysql.sql นำเข้าผ่าน mysql CLI ไม่ได้ (Invalid default value) | `database/schema_mysql.sql` | เพิ่ม `SET NAMES utf8mb4` |

NanoLab 3D ย้ายสคริปต์แทรกในหน้าออกเป็นไฟล์ .js และใช้ CSP เข้มงวด (`script-src 'self'` + แฮชของ import map) ไม่อนุญาตสคริปต์ภายนอก

### 5.2 ผลการทดสอบ
- `tests/db_test.php` บนสำเนาฐานข้อมูลจริง: ผ่าน 36/36 (integrity_check ok, FK ไม่มีแถวกำพร้า, 312 งานมีผลประเมินครบ, รหัสผ่านเป็นแฮช bcrypt, CRUD/FK/UNIQUE/ROLLBACK/CASCADE, SQL injection, 5,000 แถวใน 0.04 วินาที, ใช้ดัชนี, 8 โปรเซสเขียนพร้อมกัน 480/480 แถว, MariaDB 10.11 utf8mb4 + FK)
- `tests/security_test.py`: ผ่าน 29/29 รวมการส่งพร้อมกัน 30 รายการ 10 เธรดบันทึกครบ
- ทดสอบ API บน MySQL จริงและโหมดสำรอง JSON เมื่อฐานข้อมูลใช้ไม่ได้: บันทึกได้ทั้งสองแบบ
- NanoLab 3D ทำงานภายใต้ CSP เข้มงวดโดยไม่มีข้อผิดพลาด

### 5.3 การ์ดภาพพื้นหลัง
- การ์ดบทเรียน 15 สัปดาห์ (`assets/js/app.js`, `assets/css/cards.css`) และการ์ด NanoLab 3D ใช้ภาพจาก `assets/images/cards/week_XX.webp`
- สัปดาห์ 1–12 เป็นภาพเรนเดอร์จากฉาก 3 มิติของเครื่องมือในปฏิบัติการสัปดาห์นั้น สัปดาห์ 13–15 เป็นภาพวาด SVG (ความปลอดภัยทางนาโน การพิมพ์ 3 มิติ/AR การนำเสนอ) รวม 136 KB ไม่มีภาพจากแหล่งภายนอก

## 6. ข้อจำกัด
- คะแนนเบื้องต้นคำนวณฝั่งเบราว์เซอร์ อาจารย์ควรตรวจทานจากข้อมูลดิบในหน้า `admin_labs.php`
- ต้องใช้อินเทอร์เน็ตโหลด Three.js r160 จาก jsDelivr
- ค่าพารามิเตอร์บางตัวเป็นแบบจำลองเชิงการสอน (เช่น β ของกิบส์–ทอมสัน, (pD)₀) ไม่ใช่ค่าจากเครื่องจริงของห้องปฏิบัติการ

---
ผู้จัดทำ: ชีวะ ทัศนา สาขาวิชาดิจิทัลการเกษตรและสิ่งแวดล้อม คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
