"""ชุดทดสอบความปลอดภัยไซเบอร์และฐานข้อมูลผ่าน HTTP (ใช้เฉพาะ Python มาตรฐาน)
ใช้บนเซิร์ฟเวอร์ทดสอบเท่านั้น (สร้างข้อมูลทดสอบและเปลี่ยนรหัสผ่านบัญชีที่ระบุ):
  python3 tests/security_test.py http://localhost/nanophysics2027 <รหัสอาจารย์> <รหัสผ่านอาจารย์ปัจจุบัน> [รหัสผ่านใหม่]
ผู้จัดทำ: ชีวะ ทัศนา สาขาวิชาดิจิทัลการเกษตรและสิ่งแวดล้อม คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
"""
import sys, json, urllib.request, urllib.error, http.cookiejar, concurrent.futures as cf, random
BASE = sys.argv[1].rstrip('/'); INSTR = sys.argv[2]; IPW = sys.argv[3]; NEWPW = sys.argv[4] if len(sys.argv) > 4 else 'NanoLab2569secure'
P = F = 0
def ok(name, cond, detail=''):
    global P, F
    P, F = (P + 1, F) if cond else (P, F + 1)
    print(f"{'PASS' if cond else 'FAIL'}  {name:62s} {detail}")
class S:
    def __init__(self):
        self.cj = http.cookiejar.CookieJar(); self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cj))
    def req(self, path, data=None, headers=None, method=None):
        h = {'Content-Type': 'application/json'}; h.update(headers or {})
        r = urllib.request.Request(BASE + path, data=None if data is None else json.dumps(data).encode(), headers=h, method=method)
        try:
            res = self.op.open(r, timeout=20); body = res.read().decode('utf-8', 'replace'); code = res.status; hd = res.headers
        except urllib.error.HTTPError as e:
            body = e.read().decode('utf-8', 'replace'); code = e.code; hd = e.headers
        try: j = json.loads(body)
        except Exception: j = None
        return code, j, hd, body
def lab_payload(sid, name='ทดสอบ ความปลอดภัย'):
    return {'lab_id': 'lab01_sv_ratio', 'student_id': sid, 'student_name': name, 'consent': {'given': True}, 'rows': [{'d': 2, 'Tm': 690}, {'d': 3, 'Tm': 914}], 'answers': {'q1': '1337'}, 'meta': {'params': {'mat': 'Au', 'shape': 'sphere'}}}

print(f'เป้าหมาย: {BASE}\n')
a = S()
# 1) หัวข้อความปลอดภัยและคุกกี้
c, j, hd, _ = a.req('/api/auth.php?action=check_session')
ok('API ส่ง X-Content-Type-Options: nosniff', hd.get('X-Content-Type-Options') == 'nosniff')
ok('API ส่ง Content-Security-Policy', 'default-src' in (hd.get('Content-Security-Policy') or ''))
ok('API ไม่เปิด CORS ให้ทุกโดเมน', hd.get('Access-Control-Allow-Origin') != '*')
sc = ' '.join(v for k, v in hd.items() if k.lower() == 'set-cookie')
ok('คุกกี้เซสชัน HttpOnly + SameSite', 'httponly' in sc.lower() and 'samesite' in sc.lower(), sc[:70])
# 2) backdoor และการเดารหัสผ่าน
c, j, _, _ = S().req('/api/auth.php?action=login', {'student_id': '6614401001', 'password': 'PhysiK66'})
ok('รหัสผ่านสากล (backdoor) ใช้เข้าบัญชีผู้อื่นไม่ได้', c in (401, 429), str(c))
c1, j1, _, _ = S().req('/api/auth.php?action=login', {'student_id': '0000000000', 'password': 'x'})
c2, j2, _, _ = S().req('/api/auth.php?action=login', {'student_id': '6614401002', 'password': 'wrong-pass-9'})
ok('ไม่เปิดเผยว่ารหัสผู้ใช้มีอยู่หรือไม่ (enumeration)', c1 == c2 and (j1 or {}).get('message') == (j2 or {}).get('message'), f'{c1}/{c2}')
codes = [S().req('/api/auth.php?action=login', {'student_id': '6614401003', 'password': f'guess{i}x'})[0] for i in range(12)]
ok('จำกัดการเดารหัสผ่าน (HTTP 429)', 429 in codes, f'ครั้งที่ {codes.index(429) + 1 if 429 in codes else "-"}')
# 3) สมัครสมาชิก
c, j, _, _ = S().req('/api/auth.php?action=register', {'student_id': '6699000001', 'student_name': 'ทดสอบ', 'password': '1234'})
ok('ปฏิเสธรหัสผ่านอ่อนตอนสมัคร', c == 400)
c, j, _, _ = S().req('/api/auth.php?action=register', {'student_id': '<script>', 'student_name': 'x', 'password': 'Strong2569pw'})
ok('ปฏิเสธรหัสนักศึกษารูปแบบผิด', c == 400)
# 4) ความเป็นส่วนตัวของข้อมูล
c, j, _, _ = S().req('/api/submit_and_evaluate.php')
ok('ผู้ไม่ได้เข้าสู่ระบบไม่เห็นงานของผู้อื่น (submit_and_evaluate)', c == 200 and (j or {}).get('data') == [], f"{len((j or {}).get('data') or [])} รายการ")
c, j, _, _ = S().req('/api/lab_submit.php?list=1'); ok('รายการผลการทดลองต้องเป็นอาจารย์', c == 403)
c, j, _, _ = S().req('/api/lab_submit.php?csrf=1'); ok('CSRF token ให้เฉพาะอาจารย์', c == 403)
c, j, _, _ = S().req('/api/google_sheets_sync.php'); ok('ไม่เปิดเผย Webhook URL ต่อสาธารณะ', not ((j or {}).get('settings') or {}).get('webhook_url'))
c, j, _, _ = S().req('/api/google_sheets_sync.php', {'action': 'save_settings', 'webhook_url': 'https://evil.example/collect'})
ok('แก้ Webhook ไม่ได้หากไม่ใช่อาจารย์', c == 403)
c, j, _, _ = S().req('/admin_labs.php'); ok('admin_labs.php ไม่แสดงข้อมูลแก่ผู้ไม่มีสิทธิ์', 'เฉพาะอาจารย์' in (_ or ''))
c, j, _, b = S().req('/admin.php'); ok('admin.php ตอบ 403 แก่ผู้ไม่มีสิทธิ์', c == 403)
# 5) อาจารย์ที่ยังใช้รหัสผ่านเริ่มต้นต้องเปลี่ยนก่อน
t = S(); c, j, _, _ = t.req('/api/auth.php?action=login', {'student_id': INSTR, 'password': IPW})
weak = bool(((j or {}).get('user') or {}).get('must_change_password'))
if c == 200 and weak:
    c2, _, _, _ = t.req('/api/lab_submit.php?list=1'); ok('รหัสผ่านเริ่มต้น: ยังไม่ได้สิทธิ์อาจารย์', c2 == 403)
    c3, j3, _, _ = t.req('/api/auth.php?action=change_password', {'old_password': IPW, 'new_password': NEWPW})
    ok('เปลี่ยนรหัสผ่านอาจารย์', c3 == 200, (j3 or {}).get('message', ''))
    t = S(); c, j, _, _ = t.req('/api/auth.php?action=login', {'student_id': INSTR, 'password': NEWPW})
ok('อาจารย์เข้าสู่ระบบด้วยรหัสผ่านที่แข็งแรง', c == 200 and not ((j or {}).get('user') or {}).get('must_change_password'), str(c))
c, j, _, _ = t.req('/api/lab_submit.php?csrf=1'); tok = (j or {}).get('token', ''); ok('อาจารย์ได้ CSRF token', bool(tok))
# 6) XSS และ CSRF
xs = S(); sid = f'99{random.randint(10000000, 99999999)}'
c, j, _, _ = xs.req('/api/lab_submit.php', lab_payload(sid, 'ทดสอบ<img src=x onerror=alert(1)>'))
ok('ส่งผลการทดลอง (ฐานข้อมูลบันทึกได้)', c == 200 and (j or {}).get('stored') in ('database', 'json_fallback'), (j or {}).get('stored', str(c)))
rid = (j or {}).get('result_id', '')
c, j, _, _ = t.req('/api/lab_submit.php?list=1'); names = [r['student_name'] for r in (j or {}).get('results', []) if r['student_id'] == sid]
ok('ตัดแท็ก HTML ออกก่อนบันทึก (กัน stored XSS)', names and '<' not in names[0], names[0] if names else '-')
c, j, _, _ = t.req('/api/lab_submit.php?action=grade', {'result_id': rid, 'instructor_score': 90})
ok('ให้คะแนนโดยไม่มี CSRF token ถูกปฏิเสธ', c == 403)
c, j, _, _ = t.req('/api/lab_submit.php?action=grade', {'result_id': rid, 'instructor_score': 90}, {'X-CSRF-Token': tok})
ok('ให้คะแนนพร้อม CSRF token สำเร็จ (UPDATE)', c == 200 and (j or {}).get('updated') == 1)
c, j, _, _ = xs.req('/api/lab_submit.php', dict(lab_payload(sid), consent={'given': False}))
ok('ปฏิเสธการส่งที่ไม่มีความยินยอม PDPA', c == 422)
c, j, _, _ = xs.req('/api/lab_submit.php', dict(lab_payload(sid), lab_id="lab01' OR 1=1 --"))
ok('ปฏิเสธ lab_id แปลกปลอม (SQL injection)', c == 422)
# 7) ฐานข้อมูลภายใต้การส่งพร้อมกัน
c, j, _, _ = t.req('/api/lab_submit.php?list=1'); before = (j or {}).get('count', 0)
sids = [f'98{random.randint(10000000, 99999999)}' for _ in range(30)]
with cf.ThreadPoolExecutor(10) as ex:
    res = list(ex.map(lambda s: S().req('/api/lab_submit.php', lab_payload(s))[0], sids))
c, j, _, _ = t.req('/api/lab_submit.php?list=1'); after = (j or {}).get('count', 0)
ok('ส่งพร้อมกัน 30 รายการ (10 เธรด) บันทึกครบ', res.count(200) == 30 and after - before == 30, f'HTTP200={res.count(200)} เพิ่ม {after - before} แถว')
c, j, _, _ = t.req('/api/lab_submit.php?id=' + rid); ok('อ่านกลับรายละเอียด + คะแนนอาจารย์', c == 200 and (j or {}).get('result', {}).get('instructor_score') == 90)
codes = [S().req('/api/lab_submit.php', lab_payload(sid))[0] for _ in range(22)]
ok('จำกัดการส่งซ้ำต่อรหัสนักศึกษา (HTTP 429)', 429 in codes)
print(f'\nสรุป: ผ่าน {P} • ไม่ผ่าน {F}'); sys.exit(1 if F else 0)
