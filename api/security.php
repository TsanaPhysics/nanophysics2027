<?php
/**
 * ชั้นความปลอดภัยกลางของเว็บไซต์รายวิชา 4014971 (เรียกก่อน session_start ทุกไฟล์ PHP)
 * - คุกกี้เซสชัน HttpOnly + SameSite=Lax + Secure (เมื่อใช้ HTTPS) + strict mode
 * - หัวข้อความปลอดภัยของ HTTP สำหรับ API และหน้า PHP
 * - จำกัดอัตราการเรียก (rate limit) แบบไฟล์ ใช้ได้ทั้ง SQLite/MySQL/ไม่มีฐานข้อมูล
 * - บันทึกเหตุการณ์ความปลอดภัย (ไม่บันทึกรหัสผ่าน)
 * - ตรวจรหัสผ่านอ่อน/รหัสผ่านเริ่มต้นที่ต้องเปลี่ยน
 * ผู้จัดทำ: ชีวะ ทัศนา สาขาวิชาดิจิทัลการเกษตรและสิ่งแวดล้อม คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
 */
if (defined('NANO_SECURITY_LOADED')) return;
define('NANO_SECURITY_LOADED', 1);

function nano_is_https() {
    return (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off') || (isset($_SERVER['SERVER_PORT']) && (int)$_SERVER['SERVER_PORT'] === 443)
        || (isset($_SERVER['HTTP_X_FORWARDED_PROTO']) && strtolower($_SERVER['HTTP_X_FORWARDED_PROTO']) === 'https');
}
function nano_client_ip() { return isset($_SERVER['REMOTE_ADDR']) ? substr((string)$_SERVER['REMOTE_ADDR'], 0, 64) : 'cli'; }

/** เริ่มเซสชันอย่างปลอดภัย และส่งหัวข้อความปลอดภัย (เรียกได้หลายครั้ง) */
function nano_boot($api = true) {
    if (PHP_SAPI !== 'cli' && !headers_sent()) {
        header('X-Content-Type-Options: nosniff');
        header('X-Frame-Options: SAMEORIGIN');
        header('Referrer-Policy: strict-origin-when-cross-origin');
        header('Permissions-Policy: camera=(self), microphone=(self), geolocation=(), payment=()');
        if ($api) { header('Cache-Control: no-store'); header("Content-Security-Policy: default-src 'none'; frame-ancestors 'none'"); }
        if (nano_is_https()) header('Strict-Transport-Security: max-age=31536000');
    }
    if (session_status() === PHP_SESSION_NONE && PHP_SAPI !== 'cli') {
        @ini_set('session.use_strict_mode', '1');
        @ini_set('session.use_only_cookies', '1');
        @ini_set('session.cookie_httponly', '1');
        @ini_set('session.cookie_samesite', 'Lax');
        @ini_set('session.sid_length', '48');
        @ini_set('session.gc_maxlifetime', '7200');
        if (nano_is_https()) @ini_set('session.cookie_secure', '1');
        @session_name('NANO4014971');
        @session_start();
        // หมดอายุเมื่อไม่ใช้งาน 2 ชั่วโมง
        $now = time();
        if (isset($_SESSION['_last']) && $now - $_SESSION['_last'] > 7200) { $_SESSION = array(); session_regenerate_id(true); }
        $_SESSION['_last'] = $now;
    }
}

/** โฟลเดอร์เก็บสถานะความปลอดภัย (นอก web root ถ้ามี ../nanophysics_private) */
function nano_sec_dir() {
    $out = dirname(__DIR__, 2) . '/nanophysics_private';
    $base = (is_dir($out) && is_writable($out)) ? $out : dirname(__DIR__) . '/data';
    $d = $base . '/security';
    if (!is_dir($d)) { @mkdir($d, 0770, true); @file_put_contents($d . '/.htaccess', "Require all denied\n"); }
    return $d;
}

/** จำกัดอัตรา: คืน true ถ้ายังไม่เกิน; $max ครั้งต่อ $window วินาที ต่อคีย์ */
function nano_rate_limit($bucket, $key, $max, $window) {
    $f = nano_sec_dir() . '/rl_' . preg_replace('/[^a-z0-9_]/', '', $bucket) . '_' . substr(hash('sha256', $key), 0, 24) . '.json';
    $fp = @fopen($f, 'c+'); if (!$fp) return true;              // ถ้าเขียนไม่ได้ ไม่ปิดกั้นผู้ใช้
    flock($fp, LOCK_EX);
    $now = time(); $hits = json_decode(stream_get_contents($fp) ?: '[]', true); if (!is_array($hits)) $hits = array();
    $hits = array_values(array_filter($hits, function ($t) use ($now, $window) { return $t > $now - $window; }));
    $ok = count($hits) < $max;
    if ($ok) $hits[] = $now;
    ftruncate($fp, 0); rewind($fp); fwrite($fp, json_encode($hits)); fflush($fp); flock($fp, LOCK_UN); fclose($fp);
    if (!$ok) nano_security_log('rate_limit', array('bucket' => $bucket));
    return $ok;
}
function nano_rate_reset($bucket, $key) { @unlink(nano_sec_dir() . '/rl_' . preg_replace('/[^a-z0-9_]/', '', $bucket) . '_' . substr(hash('sha256', $key), 0, 24) . '.json'); }
function nano_deny_rate() {
    http_response_code(429); header('Retry-After: 600');
    echo json_encode(array('status' => 'error', 'message' => 'มีการเรียกใช้งานถี่เกินไป กรุณารอ 10 นาทีแล้วลองใหม่'), JSON_UNESCAPED_UNICODE);
    exit;
}

/** บันทึกเหตุการณ์ (JSON lines) — ไม่บันทึกรหัสผ่านหรือข้อมูลการทดลอง */
function nano_security_log($event, $ctx = array()) {
    $line = json_encode(array('t' => date('c'), 'event' => $event, 'ip' => nano_client_ip(), 'uri' => isset($_SERVER['REQUEST_URI']) ? substr($_SERVER['REQUEST_URI'], 0, 120) : '', 'ctx' => $ctx), JSON_UNESCAPED_UNICODE);
    $f = nano_sec_dir() . '/security.log';
    if (@filesize($f) > 2000000) @rename($f, $f . '.1');
    @file_put_contents($f, $line . "\n", FILE_APPEND | LOCK_EX);
}

/** รหัสผ่านอ่อนหรือรหัสผ่านเริ่มต้นที่เคยเปิดเผยในซอร์สโค้ด */
function nano_weak_password($p) {
    $bad = array('123456', '12345678', 'physik66', 'password', 'rbru1234', 'qwerty', '11111111');
    return strlen($p) < 8 || in_array(strtolower($p), $bad, true) || !preg_match('/[A-Za-z]/', $p) || !preg_match('/[0-9]/', $p);
}
/** ผู้ใช้ที่ยังใช้รหัสผ่านเริ่มต้นจะไม่ได้สิทธิ์อาจารย์จนกว่าจะเปลี่ยนรหัสผ่าน */
function nano_is_instructor() {
    $u = isset($_SESSION['user']) ? $_SESSION['user'] : null;
    return $u && isset($u['role']) && $u['role'] === 'instructor' && empty($u['must_change_password']);
}
function nano_clean_text($s, $n) {
    $s = trim(strip_tags((string)$s));
    $s = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $s);
    return function_exists('mb_substr') ? mb_substr($s, 0, $n, 'UTF-8') : substr($s, 0, $n);
}
