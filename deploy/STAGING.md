# ขั้นตอนเผยแพร่แบบมีเซิร์ฟเวอร์ทดสอบ (Staging)

แยกเซิร์ฟเวอร์ทดสอบออกจากระบบที่นักศึกษาใช้จริง เพื่อไม่ให้การแก้ไขกระทบการเรียนระหว่างภาคเรียน

| สภาพแวดล้อม | URL | ใช้ทำอะไร |
|---|---|---|
| Local | `http://localhost/nanophysics2027` (XAMPP) | พัฒนาและแก้ไข |
| Staging | `https://chewa.rbru.ac.th/nanophysics-staging/` | ทดสอบก่อนเปิดใช้ ใช้ฐานข้อมูลแยก |
| Production | `https://chewa.rbru.ac.th/nanophysics/` | นักศึกษาใช้จริง |

## ขั้นตอนทุกครั้งที่ปรับปรุง
1. แก้ไขใน Local แล้ว `git commit` (ดูหัวข้อ git ด้านล่าง)
2. รันทดสอบใน Local: `php tests/physics_check.php` และ `python3 tests/smoke_test.py http://localhost/nanophysics2027`
3. อัปโหลดขึ้น Staging (ไม่ต้องอัปโหลด `data/users.json`, `database/*.sqlite3`, `config/lab_secret.php`)
4. รัน `bash tests/api_test.sh https://chewa.rbru.ac.th/nanophysics-staging` (ตรวจ .htaccess บน Apache จริง)
5. ผ่านทั้งหมดจึงอัปโหลดขึ้น Production นอกช่วงเวลาที่มีการสอบหรือส่งงาน
6. บันทึกเวอร์ชันด้วย `git tag` เช่น `v2.0-nanolab3d`

## ข้อควรระวังด้านความลับ
- `scratch/ftp_deploy_nanophysics.py` มีรหัสผ่าน FTP แบบข้อความธรรมดา ควรเปลี่ยนรหัสผ่าน FTP และแก้สคริปต์ให้อ่านจากตัวแปรสภาพแวดล้อม เช่น `os.environ['FTP_PASS']` ไฟล์นี้ถูกยกเว้นจาก git แล้ว
- `config/lab_secret.php` สร้างอัตโนมัติครั้งแรกที่มีการเรียก API ต้องใช้ไฟล์เดียวกันตลอดภาคเรียน (ถ้าเปลี่ยน ตัวอย่างไม่ทราบค่าของนักศึกษาจะเปลี่ยน) และไม่ต้องคัดลอกจาก Staging ไป Production
- ย้ายข้อมูลส่วนบุคคลออกนอก web root ได้โดยสร้างโฟลเดอร์ `nanophysics_private/` ระดับเดียวกับโฟลเดอร์รายวิชา (ให้ PHP เขียนได้) แล้วย้าย `data/users.json` ไปไว้ในนั้น ระบบตรวจพบและใช้อัตโนมัติ

## การเชื่อมต่อ Moodle และ LRS
- สมุดคะแนน: หน้า `admin_labs.php` → “CSV สำหรับ Moodle” → Moodle: Grades → Import → CSV file → จับคู่คอลัมน์ `ID number`
- xAPI: คัดลอก `deploy/xapi.example.json` เป็น `config/xapi.json` ใส่ endpoint/คีย์ของ LRS แล้วเปลี่ยน `enabled` เป็น `true`
- LTI 1.3 (เปิดจาก Moodle โดยตรงพร้อมส่งคะแนนกลับอัตโนมัติ) ต้องลงทะเบียนเครื่องมือกับผู้ดูแล Moodle ของมหาวิทยาลัยและติดตั้งไลบรารี LTI ฝั่ง PHP ยังไม่ได้ติดตั้งในรอบนี้

## git
```bash
cp deploy/gitignore.txt .gitignore
git init && git add . && git commit -m "NanoLab 3D v2"
```
