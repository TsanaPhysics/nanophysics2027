# MASTER PLAN: 4014971 Physical Nanotechnology Digital Courseware
**มาตรฐานสถาปัตยกรรมเดียวกับรายวิชา 4124941 วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์ (`cs2027`)**

## 1. มาตรฐานการตั้งชื่อไฟล์ (File Naming Convention)
- **ห้ามใช้ชื่อไฟล์ติดวันที่หรือรหัสสุ่ม** (เช่น `deepseek_html_20261103_*.html`)
- ใช้ระบบชื่อไฟล์สื่อความหมายแบบ `snake_case` แยกตามโฟลเดอร์หน้าที่:
  - หน้าหลักรายวิชา: `index.html`
  - เอกสาร มคอ.3 ออนไลน์: `tqf3.html`
  - ระบบหลังบ้านอาจารย์: `admin.php`
  - บทเรียน 15 สัปดาห์: `lessons/week_01.html` – `lessons/week_15.html`
  - ซิมูเลเตอร์ 3D: `simulations/chapterXX_<topic_slug>.html`
  - ใบงานปฏิบัติการ: `data/worksheets/worksheet_weekXX_<topic_slug>.html`

## 2. การเชื่อมโยงฐานข้อมูล JSON (Data-Driven Flow)
- `assets/js/app.js` โหลดไฟล์ JSON ทั้ง 5 ไฟล์จาก `data/` เมื่อเปิดหน้าเว็บ:
  1. `data/course_manifest.json` -> สร้างการ์ดบทเรียน 15 สัปดาห์ พร้อมปุ่ม Pre-test / Post-test / Simulator
  2. `data/quizzes_bank.json` -> ขับเคลื่อนระบบสอบ `#quizModal`
  3. `data/labs_database_180.json` -> ขับเคลื่อนคลังใบงานปฏิบัติการพร้อมสมการ MathJax 3 และโค้ด Python
  4. `data/simulators_catalog.json` -> ขับเคลื่อนคลังซิมูเลเตอร์ 3D
  5. `data/rubrics_criteria.json` -> ขับเคลื่อนระบบประเมิน Analytic Rubrics และใบประกาศนียบัตร

