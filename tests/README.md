# ชุดทดสอบ NanoLab 3D

| คำสั่ง | ตรวจอะไร |
|---|---|
| `php tests/physics_check.php` | ค่าจากแบบจำลองฟิสิกส์ฝั่งเซิร์ฟเวอร์ไม่เปลี่ยนโดยไม่ตั้งใจ |
| `bash tests/api_test.sh http://localhost/nanophysics2027` | API ปฏิเสธข้อมูลผิด ต้องยินยอม PDPA หน้าอาจารย์ถูกป้องกัน ไฟล์ส่วนบุคคลดาวน์โหลดไม่ได้ |
| `python3 tests/smoke_test.py http://localhost/nanophysics2027` | ทุกปฏิบัติการเปิดได้ ไม่มี JavaScript error บันทึกและส่งผลได้คะแนนจากเซิร์ฟเวอร์ |

ควรรันทั้ง 3 ชุดบนเซิร์ฟเวอร์ทดสอบ (staging) ทุกครั้งก่อนอัปโหลดขึ้นระบบจริง ข้อมูลทดสอบใช้รหัส `9999900001` ลบได้จากหน้า `admin_labs.php`
| `php tests/db_test.php [--mysql host user pass]` | ความสมบูรณ์ของฐานข้อมูลจริง (ทดสอบบนสำเนา) โครงสร้างตาราง CRUD ข้อจำกัด FK/UNIQUE ธุรกรรม SQL injection ดัชนี การเขียนพร้อมกัน และ schema MySQL |
| `python3 tests/security_test.py <URL> <รหัสอาจารย์> <รหัสผ่าน>` | หัวข้อความปลอดภัย คุกกี้ backdoor การเดารหัสผ่าน ความเป็นส่วนตัว CSRF XSS การส่งพร้อมกัน (**ใช้บน staging เท่านั้น** เพราะจะเปลี่ยนรหัสผ่านบัญชีที่ระบุ) |
