<?php
/**
 * คืนชุดพารามิเตอร์ตัวอย่างไม่ทราบค่าประจำตัวนักศึกษา (สร้างจาก HMAC ฝั่งเซิร์ฟเวอร์ ค่าเดิมทุกครั้งสำหรับรหัสเดิม)
 * GET ?lab_id=<id>&student_id=<รหัส>  (ถ้าล็อกอินอยู่ ใช้รหัสจากเซสชันเสมอ)
 * ผู้จัดทำ: ชีวะ ทัศนา สาขาวิชาดิจิทัลการเกษตรและสิ่งแวดล้อม คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
 */
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
require_once __DIR__ . '/lab_core.php';
if (!nano_rate_limit('params', nano_client_ip(), 300, 600)) nano_deny_rate();
$lab = isset($_GET['lab_id']) ? (string)$_GET['lab_id'] : '';
$sid = isset($_GET['student_id']) ? trim((string)$_GET['student_id']) : '';
$u = isset($_SESSION['user']) ? $_SESSION['user'] : null;
if ($u && !empty($u['student_id']) && (!isset($u['role']) || $u['role'] !== 'instructor')) $sid = $u['student_id'];
if (!array_key_exists($lab, NANO_LABS) || !preg_match('/^[0-9A-Za-z\-]{5,15}$/', $sid)) {
    http_response_code(422);
    echo json_encode(array('status' => 'error', 'message' => 'ข้อมูลไม่ครบหรือไม่ถูกต้อง'), JSON_UNESCAPED_UNICODE);
    exit;
}
echo json_encode(array('status' => 'success', 'lab_id' => $lab, 'student_id' => $sid, 'params' => (object)nano_params($lab, $sid)), JSON_UNESCAPED_UNICODE);
