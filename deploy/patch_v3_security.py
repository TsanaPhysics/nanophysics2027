"""Patch v3: เสริมความปลอดภัยไซเบอร์ให้ไฟล์เดิมของ nanophysics2027 (สำรองไฟล์ก่อนแก้ทุกครั้ง)
ใช้: python3 deploy/patch_v3_security.py <โฟลเดอร์รายวิชา>
ผู้จัดทำ: ชีวะ ทัศนา สาขาวิชาดิจิทัลการเกษตรและสิ่งแวดล้อม คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
"""
import sys, os, re, shutil
R = sys.argv[1]; B = os.path.join(R, '_backup_before_nanolab3d_v3')
log = []
def bk(rel):
    src, dst = os.path.join(R, rel), os.path.join(B, rel)
    if os.path.exists(src) and not os.path.exists(dst): os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)
def rd(rel): return open(os.path.join(R, rel), encoding='utf-8').read()
def wr(rel, s): bk(rel); open(os.path.join(R, rel), 'w', encoding='utf-8').write(s)
def need(s, a, rel):
    if a not in s: raise SystemExit(f'ไม่พบข้อความที่ต้องแก้ใน {rel}: {a[:70]!r}')
CORS = "header('Access-Control-Allow-Origin: *');\nheader('Access-Control-Allow-Methods: GET, POST, OPTIONS');\nheader('Access-Control-Allow-Headers: Content-Type');\n"
BOOT = "require_once __DIR__ . '/lab_core.php';   // security.php: คุกกี้ปลอดภัย หัวข้อความปลอดภัย rate limit CSRF (ไม่อนุญาต CORS ข้ามโดเมน)\n"

# ---------------- api/auth.php ----------------
rel = 'api/auth.php'; s = rd(rel)
if 'nano_weak_password' not in s:
    need(s, CORS, rel); s = s.replace(CORS, BOOT, 1)
    s = s.replace("require_once __DIR__ . '/lab_core.php';\n$dataFile", "$dataFile", 1)
    # 1) ลบรหัสผ่านสำรองสากล (backdoor) ที่ทำให้เข้าบัญชีใดก็ได้ รวมถึงบัญชีอาจารย์
    s2 = re.sub(r"\s*\}\s*elseif\s*\(\$password === '123456' \|\| \$password === 'PhysiK66'\)\s*\{\s*\$passOk = true;[^\n]*\n(\s*)\}", "\n\\1}", s)
    if s2 == s: raise SystemExit('ไม่พบ backdoor ใน auth.php')
    s = s2
    # 2) จำกัดการเดารหัสผ่าน
    a = "    $users = getUsersMap($dataFile);\n    $foundUser = null;"
    need(s, a, rel)
    s = s.replace(a, "    if (!nano_rate_limit('login_ip', nano_client_ip(), 30, 900) || !nano_rate_limit('login_id', strtolower($loginId), 10, 900)) nano_deny_rate();\n" + a, 1)
    # 3) ไม่เปิดเผยว่ารหัสใดมีอยู่ในระบบ (user enumeration)
    s = re.sub(r"if \(!\$foundUser\) \{\s*http_response_code\(404\);", "if (!$foundUser) {\n        nano_security_log('login_failed', array('id' => substr($loginId, 0, 40), 'reason' => 'unknown'));\n        http_response_code(401);", s, count=1)
    s = re.sub(r"('message' => ')ไม่พบข้อมูลผู้ใช้นี้ในระบบ[^']*'", r"\1รหัสนักศึกษา/อีเมล หรือรหัสผ่านไม่ถูกต้อง'", s, count=1)
    s = s.replace("    if (!$passOk) {\n", "    if (!$passOk) {\n        nano_security_log('login_failed', array('id' => substr($loginId, 0, 40), 'reason' => 'password'));\n", 1)
    s = re.sub(r"('message' => ')รหัสผ่านไม่ถูกต้อง กรุณาลองใหม่อีกครั้ง'", r"\1รหัสนักศึกษา/อีเมล หรือรหัสผ่านไม่ถูกต้อง'", s, count=1)
    # 4) กันการตรึงเซสชัน + บังคับเปลี่ยนรหัสผ่านเริ่มต้น
    s2 = re.sub(r"(        'avatar_color' => isset\(\$foundUser\['avatar_color'\]\) \? \$foundUser\['avatar_color'\] : '#0284c7')\n    \);\s*\n(\s*)\$_SESSION\['user'\] = \$safeUser;",
        lambda m: m.group(1) + ",\n        'must_change_password' => nano_weak_password($password)\n    );\n    session_regenerate_id(true);\n    nano_rate_reset('login_id', strtolower($loginId));\n    $_SESSION['user'] = $safeUser;", s, count=1)
    if s2 == s: raise SystemExit('ไม่พบ $safeUser ของ login')
    s = s2
    # 5) สมัครสมาชิก: จำกัดอัตรา ตรวจรูปแบบ นโยบายรหัสผ่าน
    a = "    if (empty($email)) {\n        $email = $studentId . '@rbru.ac.th';"
    need(s, a, rel)
    s = s.replace(a, """    if (!nano_rate_limit('register_ip', nano_client_ip(), 5, 3600)) nano_deny_rate();
    $studentName = nano_clean_text($studentName, 120); $department = nano_clean_text($department, 100);
    if (!preg_match('/^[0-9]{8,13}$/', $studentId)) {
        http_response_code(400);
        echo json_encode(array('status' => 'error', 'message' => 'รหัสนักศึกษาต้องเป็นตัวเลข 8–13 หลัก'), JSON_UNESCAPED_UNICODE);
        exit;
    }
    if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) {
        http_response_code(400);
        echo json_encode(array('status' => 'error', 'message' => 'รูปแบบอีเมลไม่ถูกต้อง'), JSON_UNESCAPED_UNICODE);
        exit;
    }
""" + a, 1)
    s2 = re.sub(r"if \(strlen\(\$password\) < 4\) \{(\s*http_response_code\(400\);\s*echo json_encode\(array\(\s*'status' => 'error',\s*'message' => ')[^']*'", r"if (nano_weak_password($password)) {\1รหัสผ่านต้องยาวอย่างน้อย 8 ตัว มีทั้งตัวอักษรและตัวเลข และไม่ใช่รหัสผ่านที่คาดเดาง่าย'", s, count=1)
    if s2 == s: raise SystemExit('ไม่พบเงื่อนไขรหัสผ่านใน register')
    s = s2
    s = s.replace("        'role' => 'student',\n        'avatar_color' => $avatarColor\n    );\n    $_SESSION['user'] = $safeUser;", "        'role' => 'student',\n        'avatar_color' => $avatarColor\n    );\n    session_regenerate_id(true);\n    $_SESSION['user'] = $safeUser;", 1)
    # 6) ออกจากระบบ: ลบคุกกี้เซสชันด้วย
    s = s.replace("    session_destroy();\n", "    session_destroy();\n    if (!headers_sent()) setcookie(session_name(), '', time() - 3600, '/');\n", 1)
    # 7) เปลี่ยนรหัสผ่าน
    a = "// Default fallback"
    need(s, a, rel)
    s = s.replace(a, """// --------------------------------------------------------------------------
// 5. ACTION: CHANGE PASSWORD (เปลี่ยนรหัสผ่าน • บังคับเมื่อยังใช้รหัสผ่านเริ่มต้น)
// --------------------------------------------------------------------------
if ($action === 'change_password' && $method === 'POST') {
    $su = isset($_SESSION['user']) ? $_SESSION['user'] : null;
    if (!$su || empty($su['student_id'])) { http_response_code(401); echo json_encode(array('status' => 'error', 'message' => 'กรุณาเข้าสู่ระบบก่อน'), JSON_UNESCAPED_UNICODE); exit; }
    if (!nano_rate_limit('chpw', $su['student_id'], 6, 900)) nano_deny_rate();
    $old = isset($input['old_password']) ? (string)$input['old_password'] : ''; $new = isset($input['new_password']) ? (string)$input['new_password'] : '';
    $users = getUsersMap($dataFile); $id = $su['student_id'];
    if (!isset($users[$id]) || empty($users[$id]['password_hash']) || !password_verify($old, $users[$id]['password_hash'])) { nano_security_log('chpw_failed', array('id' => $id)); http_response_code(401); echo json_encode(array('status' => 'error', 'message' => 'รหัสผ่านปัจจุบันไม่ถูกต้อง'), JSON_UNESCAPED_UNICODE); exit; }
    if (nano_weak_password($new) || $new === $old) { http_response_code(400); echo json_encode(array('status' => 'error', 'message' => 'รหัสผ่านใหม่ต้องยาวอย่างน้อย 8 ตัว มีทั้งตัวอักษรและตัวเลข และต่างจากรหัสเดิม'), JSON_UNESCAPED_UNICODE); exit; }
    $users[$id]['password_hash'] = password_hash($new, PASSWORD_DEFAULT); $users[$id]['password_changed_at'] = date('c');
    saveUsersMap($dataFile, $users);
    try { require_once __DIR__ . '/../database/db.php'; $db = Database::getConnection(); $st = $db->prepare('UPDATE students SET password_hash = ? WHERE student_id = ?'); $st->execute(array($users[$id]['password_hash'], $id)); } catch (Exception $e) { /* ตาราง students อาจไม่มีคอลัมน์นี้ */ }
    unset($_SESSION['user']['must_change_password']); session_regenerate_id(true);
    nano_security_log('password_changed', array('id' => $id));
    echo json_encode(array('status' => 'success', 'message' => 'เปลี่ยนรหัสผ่านเรียบร้อยแล้ว', 'user' => $_SESSION['user']), JSON_UNESCAPED_UNICODE);
    exit;
}

""" + a, 1)
    # เขียน users.json แบบล็อกไฟล์ป้องกันข้อมูลเสียเมื่อสมัครพร้อมกัน
    s = s.replace("    file_put_contents($dataFile, json_encode($users, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT));", "    file_put_contents($dataFile, json_encode($users, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT), LOCK_EX);", 1)
    wr(rel, s); log.append('auth.php: ลบ backdoor, rate limit, regenerate id, นโยบายรหัสผ่าน, เปลี่ยนรหัสผ่าน')

# ---------------- api/submit_and_evaluate.php ----------------
rel = 'api/submit_and_evaluate.php'; s = rd(rel)
if 'nano_is_instructor' not in s:
    need(s, CORS, rel); s = s.replace(CORS, BOOT, 1)
    a = "if ($_SERVER['REQUEST_METHOD'] === 'GET') {\n"
    need(s, a, rel)
    s = s.replace(a, a + """    // ความเป็นส่วนตัว: อาจารย์เห็นทั้งหมด นักศึกษาเห็นเฉพาะของตนเอง ผู้ไม่ได้เข้าสู่ระบบไม่เห็นข้อมูลผู้อื่น
    if (!nano_is_instructor()) {
        $__u = isset($_SESSION['user']) ? $_SESSION['user'] : null;
        if (!$__u || empty($__u['student_id'])) { echo json_encode(array('status' => 'success', 'data' => array(), 'message' => 'เข้าสู่ระบบเพื่อดูประวัติการส่งงานของตนเอง'), JSON_UNESCAPED_UNICODE); exit; }
        $_GET['student_id'] = $__u['student_id']; unset($_GET['analytics']);
    }
""", 1)
    a = "    $workLink = trim($input['work_link'] ?? '');\n"
    need(s, a, rel)
    s = s.replace(a, a + """    if (!nano_rate_limit('ct_submit', nano_client_ip(), 20, 600)) nano_deny_rate();
    $__u = isset($_SESSION['user']) ? $_SESSION['user'] : null;
    if ($__u && !nano_is_instructor() && !empty($__u['student_id'])) { $studentId = $__u['student_id']; if (!empty($__u['student_name'])) $studentName = $__u['student_name']; }
    if ($studentId !== '' && !preg_match('/^[0-9A-Za-z\\-]{5,15}$/', $studentId)) { echo json_encode(['status' => 'error', 'message' => 'รหัสนักศึกษาไม่ถูกต้อง'], JSON_UNESCAPED_UNICODE); exit; }
    $studentName = nano_clean_text($studentName, 120); $assignmentTitle = nano_clean_text($assignmentTitle, 255);
    foreach (array('decomp', 'pattern', 'abstr', 'algo', 'reflection') as $__k) { $$__k = nano_clean_text($$__k, 8000); }
    if ($workLink !== '' && !preg_match('#^https?://#i', $workLink)) $workLink = '';      // กัน javascript: URL
    $week = max(1, min(16, $week));
""", 1)
    wr(rel, s); log.append('submit_and_evaluate.php: จำกัดสิทธิ์ GET, ผูกตัวตนเซสชัน, ทำความสะอาดข้อมูล')

# ---------------- api/google_sheets_sync.php ----------------
rel = 'api/google_sheets_sync.php'; s = rd(rel)
if 'nano_csrf_ok' not in s:
    need(s, CORS, rel); s = s.replace(CORS, BOOT, 1)
    s = s.replace("                'webhook_url' => $url,", "                'webhook_url' => nano_is_instructor() ? $url : '',", 1)
    a = "    if ($method === 'POST') {\n"
    need(s, a, rel)
    s = s.replace(a, a + "        if (!nano_is_instructor() || !nano_csrf_ok()) { http_response_code(403); echo json_encode(array('status' => 'error', 'message' => 'เฉพาะอาจารย์ผู้สอน (ต้องมี CSRF token)'), JSON_UNESCAPED_UNICODE); exit; }\n", 1)
    a = "            if (isset($input['webhook_url'])) {\n                $settings['webhook_url'] = trim($input['webhook_url']);"
    need(s, a, rel)
    s = s.replace(a, "            if (isset($input['webhook_url']) && trim($input['webhook_url']) !== '' && !preg_match('#^https://script\\.google\\.com/macros/s/[A-Za-z0-9_\\-]+/exec$#', trim($input['webhook_url']))) {\n                http_response_code(400); echo json_encode(array('status' => 'error', 'message' => 'อนุญาตเฉพาะ URL ของ Google Apps Script (https://script.google.com/macros/s/.../exec)'), JSON_UNESCAPED_UNICODE); exit;\n            }\n" + a, 1)
    s = s.replace("    curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, false);\n    curl_setopt($ch, CURLOPT_SSL_VERIFYHOST, 0);", "    curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, true);   // ตรวจใบรับรอง TLS\n    curl_setopt($ch, CURLOPT_SSL_VERIFYHOST, 2);", 1)
    wr(rel, s); log.append('google_sheets_sync.php: อาจารย์+CSRF, ซ่อน URL, จำกัดปลายทาง, ตรวจ TLS')

# ---------------- admin.php ----------------
rel = 'admin.php'; s = rd(rel)
a = "if (session_status() === PHP_SESSION_NONE) { @session_start(); }\n$__u = isset($_SESSION['user']) ? $_SESSION['user'] : null;\nif (!$__u || !isset($__u['role']) || $__u['role'] !== 'instructor') {"
if a in s:
    s = s.replace(a, "require_once __DIR__ . '/api/security.php';\nnano_boot(false);\n$__u = isset($_SESSION['user']) ? $_SESSION['user'] : null;\nif (!nano_is_instructor()) {", 1)
    wr(rel, s); log.append('admin.php: ใช้ nano_is_instructor (บังคับเปลี่ยนรหัสผ่านเริ่มต้น)')

# ---------------- assets/js/app.js ----------------
rel = 'assets/js/app.js'; s = rd(rel)
if 'nanoCsrfToken' not in s:
    for f in ['item.submission_id', 'item.student_id', 'item.student_name', 'data.submission_id', 'data.student_name', 'data.student_id']:
        s = s.replace('${' + f + '}', '${escapeHtml(String(' + f + ' ?? \'\'))}')
    s = s.replace("<strong>${escapeHtml(String(item.student_id ?? ''))}</strong>", "<strong>${escapeHtml(String(item.student_id ?? ''))}</strong>")
    s = s.replace("onclick=\"viewCachedSubmission('${escapeHtml(String(item.submission_id ?? ''))}')\"", "onclick=\"viewCachedSubmission('${String(item.submission_id ?? '').replace(/[^A-Za-z0-9_\\-]/g, '')}')\"")
    for n in (2,):
        s = s.replace("    const res = await fetch('api/google_sheets_sync.php', {\n      method: 'POST',\n      headers: { 'Content-Type': 'application/json' },", "    const res = await fetch('api/google_sheets_sync.php', {\n      method: 'POST',\n      headers: { 'Content-Type': 'application/json', 'X-CSRF-Token': await nanoCsrfToken() },")
    s += """

// ---- ความปลอดภัย: CSRF token สำหรับคำสั่งของอาจารย์ (ดึงจากเซิร์ฟเวอร์เฉพาะผู้มีสิทธิ์) ----
let __nanoCsrf = '';
async function nanoCsrfToken() {
  if (__nanoCsrf) return __nanoCsrf;
  try { const r = await fetch('api/lab_submit.php?csrf=1', { credentials: 'same-origin' }); const j = await r.json(); __nanoCsrf = j.token || ''; } catch (e) { __nanoCsrf = ''; }
  return __nanoCsrf;
}
"""
    s = s.replace("function escapeHtml(text) {\n  return text\n", "function escapeHtml(text) {\n  return String(text ?? '')\n", 1)
    wr(rel, s); log.append('app.js: escape ข้อมูลผู้ใช้ (กัน stored XSS), CSRF header')

# ---------------- assets/js/auth.js ----------------
rel = 'assets/js/auth.js'; s = rd(rel)
if 'forcePasswordChange' not in s:
    a = "        this.closeLoginModal();\n"
    need(s, a, rel)
    s = s.replace(a, a + "        if (data.user.must_change_password) setTimeout(() => Auth.forcePasswordChange(), 400);\n", 1)
    s += """

// ---- บังคับเปลี่ยนรหัสผ่านเริ่มต้น (บัญชีที่ใช้รหัสผ่านอ่อนหรือรหัสผ่านที่เคยเปิดเผย) ----
Auth.forcePasswordChange = async function () {
  for (let i = 0; i < 3; i++) {
    const oldp = prompt('บัญชีนี้ยังใช้รหัสผ่านเริ่มต้นหรือรหัสผ่านที่คาดเดาง่าย กรุณาเปลี่ยนรหัสผ่านเพื่อความปลอดภัย\\n\\nรหัสผ่านปัจจุบัน:');
    if (oldp === null) return;
    const np = prompt('รหัสผ่านใหม่ (อย่างน้อย 8 ตัว มีทั้งตัวอักษรและตัวเลข):'); if (np === null) return;
    const np2 = prompt('พิมพ์รหัสผ่านใหม่อีกครั้ง:'); if (np2 === null) return;
    if (np !== np2) { alert('รหัสผ่านใหม่ทั้งสองครั้งไม่ตรงกัน'); continue; }
    try {
      const r = await fetch('api/auth.php?action=change_password', { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ old_password: oldp, new_password: np }) });
      const j = await r.json(); alert(j.message || 'เกิดข้อผิดพลาด');
      if (j.status === 'success') { if (this.currentUser) { delete this.currentUser.must_change_password; localStorage.setItem('cs2027_auth_user', JSON.stringify(this.currentUser)); } return; }
    } catch (e) { alert('เชื่อมต่อเซิร์ฟเวอร์ไม่ได้'); return; }
  }
};
"""
    wr(rel, s); log.append('auth.js: บังคับเปลี่ยนรหัสผ่านเริ่มต้น')

# ---------------- database/db.php ----------------
rel = 'database/db.php'; s = rd(rel)
if 'busy_timeout' not in s:
    a = "                    self::$instance = new PDO($dsn, null, null, array(\n                        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,\n                        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,\n                    ));"
    need(s, a, rel)
    s = s.replace(a, "                    self::$instance = new PDO($dsn, null, null, array(\n                        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,\n                        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,\n                        PDO::ATTR_TIMEOUT => 10,   // รอสูงสุด 10 วินาทีเมื่อมีผู้เขียนพร้อมกัน แทนที่จะล้มเหลวทันที\n                    ));", 1)
    a = '                        self::$instance->exec("PRAGMA journal_mode = WAL;");'
    need(s, a, rel)
    s = s.replace(a, a + '\n                        self::$instance->exec("PRAGMA busy_timeout = 10000;");\n                        self::$instance->exec("PRAGMA synchronous = NORMAL;");', 1)
    # ค่าการเชื่อมต่อ MySQL จากไฟล์ตั้งค่านอก git (config/database.php) แทนการฝังรหัสผ่านในซอร์สโค้ด
    a = "    public static function getConnection() {\n"
    need(s, a, rel)
    s = s.replace(a, a + """        static $cfgLoaded = false;
        if (!$cfgLoaded) {
            $cfgLoaded = true; $cf = __DIR__ . '/../config/database.php';
            if (file_exists($cf)) { $c = include $cf; if (is_array($c)) { foreach (array('driver', 'mysqlHost', 'mysqlDb', 'mysqlUser', 'mysqlPass', 'mysqlPort') as $k) if (isset($c[$k])) self::$$k = $c[$k]; } }
        }
""", 1)
    wr(rel, s); log.append('db.php: busy timeout, synchronous=NORMAL, อ่านค่าการเชื่อมต่อจาก config/database.php')

# ---------------- database/schema_*.sql ----------------
LAB_SQL = """
-- ตารางผลการทดลอง NanoLab 3D (api/lab_submit.php สร้างอัตโนมัติถ้ายังไม่มี)
CREATE TABLE IF NOT EXISTS lab_results (
  result_id VARCHAR(40) PRIMARY KEY,
  student_id VARCHAR(20) NOT NULL,
  student_name VARCHAR(120) NOT NULL,
  section VARCHAR(80),
  lab_id VARCHAR(60) NOT NULL,
  lab_title VARCHAR(255),
  week INTEGER,
  clo VARCHAR(20),
  n_rows INTEGER DEFAULT 0,
  score_data REAL DEFAULT 0,
  score_analysis REAL DEFAULT 0,
  score_conclusion REAL DEFAULT 0,
  score_total REAL DEFAULT 0,
  instructor_score REAL,
  instructor_note TEXT,
  payload_json MEDIUMTEXT,
  client_ip VARCHAR(64),
  created_at VARCHAR(32) NOT NULL
)%s;
CREATE INDEX %sidx_lab_results_sid ON lab_results (student_id);
CREATE INDEX %sidx_lab_results_lab ON lab_results (lab_id, created_at);
"""
rel = 'database/schema_mysql.sql'; s = rd(rel)
if 'SET NAMES utf8mb4' not in s:
    s = s.replace("CREATE DATABASE IF NOT EXISTS", "-- กำหนดชุดอักขระของการเชื่อมต่อ ป้องกันข้อผิดพลาด Invalid default value เมื่อนำเข้าผ่าน mysql CLI/phpMyAdmin\nSET NAMES utf8mb4 COLLATE utf8mb4_unicode_ci;\n\nCREATE DATABASE IF NOT EXISTS", 1)
if 'lab_results' not in s:
    s = s.rstrip() + "\n" + LAB_SQL % (' ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci', '', '')
wr(rel, s); log.append('schema_mysql.sql: SET NAMES utf8mb4 + ตาราง lab_results')
rel = 'database/schema_sqlite.sql'; s = rd(rel)
if 'lab_results' not in s:
    s = s.rstrip() + "\n" + LAB_SQL % ('', 'IF NOT EXISTS ', 'IF NOT EXISTS '); wr(rel, s); log.append('schema_sqlite.sql: ตาราง lab_results')

print('\n'.join(log) or 'ไม่มีอะไรต้องแก้ (เคยแก้แล้ว)')
