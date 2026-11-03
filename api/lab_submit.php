<?php
/**
 * REST API: รับ จัดเก็บ ให้คะแนน และส่งออกผลการทดลอง NanoLab 3D
 * รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ มหาวิทยาลัยราชภัฏรำไพพรรณี
 * ผู้จัดทำ: ชีวะ ทัศนา สาขาวิชาดิจิทัลการเกษตรและสิ่งแวดล้อม คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
 *
 * POST  (JSON)                         นักศึกษาส่งผล → เซิร์ฟเวอร์ให้คะแนนอย่างเป็นทางการ (lab_core.php)
 * POST  ?action=grade   [X-CSRF-Token] อาจารย์บันทึกคะแนนตรวจทาน/ข้อเสนอแนะ
 * POST  ?action=purge   [X-CSRF-Token] อาจารย์ลบข้อมูลที่เก่ากว่า N วัน (≥ 180) ตามนโยบายการเก็บรักษาข้อมูล
 * GET   ?csrf=1                         โทเคน CSRF (อาจารย์)
 * GET   ?mine=1                         ผลของนักศึกษาที่ล็อกอิน
 * GET   ?list=1[&lab_id=]               รายการทั้งหมด (อาจารย์)
 * GET   ?id=<result_id>                 รายละเอียด (อาจารย์ หรือเจ้าของ)
 * GET   ?export=csv[&lab_id=]           CSV รายการส่ง (อาจารย์)
 * GET   ?export=moodle                  CSV นำเข้าสมุดคะแนน Moodle (ID number + 1 คอลัมน์ต่อปฏิบัติการ)
 */
header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
require_once __DIR__ . '/lab_core.php';
require_once __DIR__ . '/../database/db.php';

const LAB_MAX_BYTES = 600000;
$JSON_FALLBACK = nano_private_file('lab_results.json');

function out($code, $arr) { http_response_code($code); echo json_encode($arr, JSON_UNESCAPED_UNICODE); exit; }
function sess_user() { return isset($_SESSION['user']) && is_array($_SESSION['user']) ? $_SESSION['user'] : null; }
function is_instructor() { return nano_is_instructor(); }   // อาจารย์ที่ยังใช้รหัสผ่านเริ่มต้นไม่ได้สิทธิ์
function clip($s, $n) { $s = trim((string)$s); return function_exists('mb_substr') ? mb_substr($s, 0, $n, 'UTF-8') : substr($s, 0, $n); }

function lab_db() {
    try {
        $db = Database::getConnection();
        $db->exec("CREATE TABLE IF NOT EXISTS lab_results (
            result_id VARCHAR(40) PRIMARY KEY, student_id VARCHAR(20) NOT NULL, student_name VARCHAR(120) NOT NULL, section VARCHAR(80),
            lab_id VARCHAR(60) NOT NULL, lab_title VARCHAR(255), week INTEGER, clo VARCHAR(20), n_rows INTEGER DEFAULT 0,
            score_data REAL DEFAULT 0, score_analysis REAL DEFAULT 0, score_conclusion REAL DEFAULT 0, score_total REAL DEFAULT 0,
            instructor_score REAL, instructor_note TEXT, payload_json MEDIUMTEXT, client_ip VARCHAR(64), created_at VARCHAR(32) NOT NULL)");
        try { $db->exec('CREATE INDEX IF NOT EXISTS idx_lab_results_sid ON lab_results (student_id)'); $db->exec('CREATE INDEX IF NOT EXISTS idx_lab_results_lab ON lab_results (lab_id, created_at)'); } catch (Exception $e) { /* MySQL รุ่นเก่าไม่รองรับ IF NOT EXISTS */ }
        return $db;
    } catch (Exception $e) { return null; }
}
function fallback_read($file) { if (!file_exists($file)) return array(); $j = json_decode((string)@file_get_contents($file), true); return is_array($j) ? $j : array(); }
function fallback_write($file, $rec) {
    $fp = @fopen($file, 'c+'); if (!$fp) return false;
    flock($fp, LOCK_EX); $all = json_decode(stream_get_contents($fp) ?: '[]', true); if (!is_array($all)) $all = array();
    $all[] = $rec; ftruncate($fp, 0); rewind($fp); fwrite($fp, json_encode($all, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT));
    fflush($fp); flock($fp, LOCK_UN); fclose($fp); return true;
}
function summary_row($r) {
    return array('result_id' => $r['result_id'], 'student_id' => $r['student_id'], 'student_name' => $r['student_name'], 'section' => $r['section'],
        'lab_id' => $r['lab_id'], 'lab_title' => $r['lab_title'], 'week' => (int)$r['week'], 'clo' => $r['clo'], 'n_rows' => (int)$r['n_rows'],
        'score_data' => (float)$r['score_data'], 'score_analysis' => (float)$r['score_analysis'], 'score_conclusion' => (float)$r['score_conclusion'],
        'score_total' => (float)$r['score_total'], 'instructor_score' => $r['instructor_score'] === null ? null : (float)$r['instructor_score'],
        'instructor_note' => $r['instructor_note'], 'created_at' => $r['created_at']);
}
function all_rows($labId = '') {
    global $JSON_FALLBACK; $rows = array(); $db = lab_db();
    if ($db) {
        if ($labId !== '') { $st = $db->prepare("SELECT * FROM lab_results WHERE lab_id = ? ORDER BY created_at DESC"); $st->execute(array($labId)); }
        else $st = $db->query("SELECT * FROM lab_results ORDER BY created_at DESC");
        $rows = $st->fetchAll(PDO::FETCH_ASSOC);
    }
    foreach (fallback_read($JSON_FALLBACK) as $r) if ($labId === '' || $r['lab_id'] === $labId) $rows[] = $r;
    return $rows;
}

$method = $_SERVER['REQUEST_METHOD'];
if ($method === 'OPTIONS') exit(0);

/* ------------------------------ POST ------------------------------ */
if ($method === 'POST') {
    $raw = file_get_contents('php://input');
    if (strlen($raw) > LAB_MAX_BYTES) out(413, array('status' => 'error', 'message' => 'ข้อมูลมีขนาดใหญ่เกินกำหนด'));
    $in = json_decode($raw, true);
    if (!is_array($in)) out(400, array('status' => 'error', 'message' => 'รูปแบบข้อมูลไม่ถูกต้อง'));
    $action = isset($_GET['action']) ? $_GET['action'] : '';

    if ($action === 'grade' || $action === 'purge') {
        if (!is_instructor()) out(403, array('status' => 'error', 'message' => 'เฉพาะอาจารย์ผู้สอน'));
        if (!nano_csrf_ok()) out(403, array('status' => 'error', 'message' => 'CSRF token ไม่ถูกต้อง กรุณาโหลดหน้าใหม่'));
        $db = lab_db(); if (!$db) out(500, array('status' => 'error', 'message' => 'ฐานข้อมูลไม่พร้อมใช้งาน'));
        if ($action === 'grade') {
            $score = (!isset($in['instructor_score']) || $in['instructor_score'] === '' || $in['instructor_score'] === null) ? null : max(0, min(100, (float)$in['instructor_score']));
            $st = $db->prepare("UPDATE lab_results SET instructor_score = ?, instructor_note = ? WHERE result_id = ?");
            $st->execute(array($score, nano_clean_text(isset($in['instructor_note']) ? $in['instructor_note'] : '', 2000), clip(isset($in['result_id']) ? $in['result_id'] : '', 40)));
            out(200, array('status' => 'success', 'updated' => $st->rowCount()));
        }
        $days = max(180, (int)(isset($in['older_than_days']) ? $in['older_than_days'] : 0));
        $cut = date('c', time() - $days * 86400);
        $st = $db->prepare("DELETE FROM lab_results WHERE created_at < ?"); $st->execute(array($cut));
        nano_security_log('purge', array('days' => $days, 'deleted' => $st->rowCount(), 'by' => isset($_SESSION['user']['student_id']) ? $_SESSION['user']['student_id'] : ''));
        out(200, array('status' => 'success', 'deleted' => $st->rowCount(), 'cutoff' => $cut));
    }

    if (!nano_rate_limit('submit_ip', nano_client_ip(), 60, 600)) nano_deny_rate();
    $labId = clip(isset($in['lab_id']) ? $in['lab_id'] : '', 60);
    if (!array_key_exists($labId, NANO_LABS)) out(422, array('status' => 'error', 'message' => 'ไม่รู้จักรหัสปฏิบัติการ'));
    $sid = clip(isset($in['student_id']) ? $in['student_id'] : '', 20);
    $name = clip(isset($in['student_name']) ? $in['student_name'] : '', 120);
    $u = sess_user();
    if ($u && !is_instructor() && !empty($u['student_id'])) { $sid = $u['student_id']; if (!empty($u['student_name'])) $name = $u['student_name']; }
    if (!preg_match('/^[0-9A-Za-z\-]{5,15}$/', $sid)) out(422, array('status' => 'error', 'message' => 'รหัสนักศึกษาไม่ถูกต้อง'));
    if (!nano_rate_limit('submit_sid', $sid, 20, 600)) nano_deny_rate();
    $name = nano_clean_text($name, 120);
    if ((function_exists('mb_strlen') ? mb_strlen($name, 'UTF-8') : strlen($name)) < 3) out(422, array('status' => 'error', 'message' => 'กรุณาระบุชื่อ-นามสกุล'));
    if (empty($in['consent']['given'])) out(422, array('status' => 'error', 'message' => 'ต้องให้ความยินยอมตามประกาศความเป็นส่วนตัวก่อนส่งข้อมูล'));
    $rows = isset($in['rows']) && is_array($in['rows']) ? array_slice(array_values(array_filter($in['rows'], 'is_array')), 0, 300) : array();
    if (count($rows) < 2) out(422, array('status' => 'error', 'message' => 'ต้องมีข้อมูลการวัดอย่างน้อย 2 ค่า'));
    $in['rows'] = $rows;

    $params = nano_params($labId, $sid);
    $score = nano_grade($labId, $in, $params);                          // คะแนนอย่างเป็นทางการจากเซิร์ฟเวอร์
    $now = date('c');
    $rid = 'NL' . date('ymdHis') . '-' . substr(bin2hex(random_bytes(4)), 0, 6);
    $in['server'] = array('received_at' => $now, 'session_user' => $u ? (isset($u['student_id']) ? $u['student_id'] : '') : null, 'params' => $params, 'score' => $score, 'client_score' => isset($in['auto_score']) ? $in['auto_score'] : null);
    $rec = array('result_id' => $rid, 'student_id' => $sid, 'student_name' => $name, 'section' => nano_clean_text(isset($in['section']) ? $in['section'] : '', 80),
        'lab_id' => $labId, 'lab_title' => nano_clean_text(isset($in['lab_title']) ? $in['lab_title'] : '', 255), 'week' => NANO_LABS[$labId],
        'clo' => clip(isset($in['clo']) ? $in['clo'] : '', 20), 'n_rows' => count($rows),
        'score_data' => $score['data'], 'score_analysis' => $score['analysis'], 'score_conclusion' => $score['conclusion'], 'score_total' => $score['total'],
        'instructor_score' => null, 'instructor_note' => null, 'payload_json' => json_encode($in, JSON_UNESCAPED_UNICODE),
        'client_ip' => clip(isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '', 64), 'created_at' => $now);
    $stored = 'database'; $db = lab_db();
    try {
        if (!$db) throw new Exception('no db');
        $cols = array_keys($rec);
        $st = $db->prepare('INSERT INTO lab_results (' . implode(',', $cols) . ') VALUES (' . implode(',', array_fill(0, count($cols), '?')) . ')');
        $st->execute(array_values($rec));
    } catch (Exception $e) {
        if (!fallback_write($JSON_FALLBACK, $rec)) out(500, array('status' => 'error', 'message' => 'บันทึกข้อมูลไม่สำเร็จ'));
        $stored = 'json_fallback';
    }
    $x = nano_xapi_send($rec, $score);
    $pub = $score; unset($pub['detail']);
    out(200, array('status' => 'success', 'result_id' => $rid, 'stored' => $stored, 'score' => $pub, 'xapi' => $x, 'received_at' => $now));
}

/* ------------------------------ GET ------------------------------ */
if ($method === 'GET') {
    $u = sess_user();
    if (isset($_GET['csrf'])) { if (!is_instructor()) out(403, array('status' => 'error', 'message' => 'เฉพาะอาจารย์ผู้สอน')); out(200, array('status' => 'success', 'token' => nano_csrf_token())); }
    if (isset($_GET['mine'])) {
        if (!$u || empty($u['student_id'])) out(200, array('status' => 'auth_required', 'message' => 'กรุณาเข้าสู่ระบบรายวิชาก่อนดูผลการทดลอง'));
        $mine = array(); foreach (all_rows() as $r) if ($r['student_id'] === $u['student_id']) $mine[] = summary_row($r);
        out(200, array('status' => 'success', 'student_id' => $u['student_id'], 'results' => $mine));
    }
    if (isset($_GET['id'])) {
        foreach (all_rows() as $r) {
            if ($r['result_id'] !== $_GET['id']) continue;
            if (!is_instructor() && !($u && isset($u['student_id']) && $u['student_id'] === $r['student_id'])) out(403, array('status' => 'error', 'message' => 'ไม่มีสิทธิ์เข้าถึง'));
            $s = summary_row($r); $s['payload'] = json_decode($r['payload_json'], true);
            if (!is_instructor()) unset($s['payload']['server']['params']);
            out(200, array('status' => 'success', 'result' => $s));
        }
        out(404, array('status' => 'error', 'message' => 'ไม่พบข้อมูล'));
    }
    if (!is_instructor()) out(403, array('status' => 'error', 'message' => 'เฉพาะอาจารย์ผู้สอน (เข้าสู่ระบบด้วยบัญชีอาจารย์)'));
    $labId = isset($_GET['lab_id']) ? clip($_GET['lab_id'], 60) : '';
    $rows = all_rows($labId);
    $exp = isset($_GET['export']) ? $_GET['export'] : '';
    if ($exp === 'csv' || $exp === 'moodle') {
        header('Content-Type: text/csv; charset=utf-8');
        header('Content-Disposition: attachment; filename=nanolab3d-' . ($exp === 'moodle' ? 'moodle-gradebook' : 'results' . ($labId ? '-' . $labId : '')) . '.csv');
        $o = fopen('php://output', 'w'); fwrite($o, "\xEF\xBB\xBF");
        if ($exp === 'csv') {
            fputcsv($o, array('เลขอ้างอิง', 'วันเวลา', 'รหัสนักศึกษา', 'ชื่อ-นามสกุล', 'หมู่เรียน', 'ปฏิบัติการ', 'สัปดาห์', 'CLO', 'จำนวนค่าการวัด', 'ข้อมูล (30)', 'วิเคราะห์ (50)', 'สรุปผล (20)', 'คะแนนระบบ (100)', 'คะแนนอาจารย์', 'ข้อเสนอแนะ'));
            foreach ($rows as $r) fputcsv($o, array($r['result_id'], $r['created_at'], $r['student_id'], $r['student_name'], $r['section'], $r['lab_id'], $r['week'], $r['clo'], $r['n_rows'], $r['score_data'], $r['score_analysis'], $r['score_conclusion'], $r['score_total'], $r['instructor_score'], $r['instructor_note']));
        } else {
            // รูปแบบนำเข้าสมุดคะแนน Moodle: จับคู่ด้วย "ID number" ใช้คะแนนอาจารย์ถ้ามี มิฉะนั้นใช้คะแนนสูงสุดของระบบ
            $labs = array_keys(NANO_LABS); $by = array();
            foreach ($rows as $r) {
                $s = $r['instructor_score'] !== null ? (float)$r['instructor_score'] : (float)$r['score_total'];
                if (!isset($by[$r['student_id']])) $by[$r['student_id']] = array('name' => $r['student_name'], 'g' => array());
                $cur = isset($by[$r['student_id']]['g'][$r['lab_id']]) ? $by[$r['student_id']]['g'][$r['lab_id']] : null;
                if ($r['instructor_score'] !== null || $cur === null || $s > $cur) $by[$r['student_id']]['g'][$r['lab_id']] = $s;
            }
            fputcsv($o, array_merge(array('ID number', 'Full name'), array_map(function ($l) { return 'NanoLab ' . strtoupper(substr($l, 0, 5)) . ' (' . $l . ')'; }, $labs)));
            ksort($by);
            foreach ($by as $sid => $v) { $line = array($sid, $v['name']); foreach ($labs as $l) $line[] = isset($v['g'][$l]) ? $v['g'][$l] : ''; fputcsv($o, $line); }
        }
        fclose($o); exit;
    }
    out(200, array('status' => 'success', 'count' => count($rows), 'results' => array_map('summary_row', $rows)));
}
out(405, array('status' => 'error', 'message' => 'Method not allowed'));
