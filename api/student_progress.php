<?php
/**
 * REST API: บันทึกและดึงข้อมูลผลแบบทดสอบ (Pre-test / Post-test / Midterm / Final)
 * และความคืบหน้าการเรียนของนักศึกษาในฐานข้อมูล SQLite/MySQL
 * Course 4014971 Physical Nanotechnology, RBRU
 */

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
require_once __DIR__ . '/lab_core.php';
require_once __DIR__ . '/../database/db.php';

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    exit(0);
}

function sp_out($code, $arr) {
    http_response_code($code);
    echo json_encode($arr, JSON_UNESCAPED_UNICODE);
    exit;
}

function sp_ensure_tables($db) {
    $db->exec("CREATE TABLE IF NOT EXISTS students (
        student_id VARCHAR(20) PRIMARY KEY,
        student_name VARCHAR(100) NOT NULL,
        email VARCHAR(100),
        department VARCHAR(100) DEFAULT 'สาขาวิชาฟิสิกส์ (วท.บ.)',
        faculty VARCHAR(100) DEFAULT 'คณะวิทยาศาสตร์และเทคโนโลยี',
        university VARCHAR(100) DEFAULT 'มหาวิทยาลัยราชภัฏรำไพพรรณี',
        avatar_color VARCHAR(20) DEFAULT '#0284c7',
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        password_hash VARCHAR(255)
    )");

    $db->exec("CREATE TABLE IF NOT EXISTS quiz_results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id VARCHAR(20) NOT NULL,
        student_name VARCHAR(120),
        quiz_id VARCHAR(80) NOT NULL,
        quiz_title VARCHAR(255),
        correct_count INTEGER DEFAULT 0,
        total_questions INTEGER DEFAULT 0,
        percentage REAL DEFAULT 0,
        scaled_score REAL DEFAULT 0,
        max_score REAL DEFAULT 10,
        passed INTEGER DEFAULT 0,
        answers_json TEXT,
        submitted_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )");
    try {
        $db->exec("CREATE INDEX IF NOT EXISTS idx_quiz_results_sid ON quiz_results (student_id, quiz_id)");
    } catch (Exception $e) {}

    $db->exec("CREATE TABLE IF NOT EXISTS student_progress (
        student_id VARCHAR(20) PRIMARY KEY,
        completed_weeks_json TEXT DEFAULT '[]',
        scores_json TEXT DEFAULT '{}',
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )");
}

$method = $_SERVER['REQUEST_METHOD'];
$sessUser = (isset($_SESSION['user']) && is_array($_SESSION['user'])) ? $_SESSION['user'] : null;

if ($method === 'GET') {
    if (!$sessUser || empty($sessUser['student_id'])) {
        sp_out(200, array('status' => 'auth_required', 'message' => 'กรุณาเข้าสู่ระบบเพื่อดูความคืบหน้า'));
    }

    try {
        $db = Database::getConnection();
        sp_ensure_tables($db);

        // สำหรับอาจารย์: ดูสรุปผลแบบทดสอบทั้งหมด
        if (isset($_GET['all']) && nano_is_instructor()) {
            $qStmt = $db->query("SELECT id, student_id, student_name, quiz_id, quiz_title, correct_count, total_questions, percentage, scaled_score, max_score, passed, submitted_at FROM quiz_results ORDER BY submitted_at DESC LIMIT 200");
            $quizzes = $qStmt ? $qStmt->fetchAll(PDO::FETCH_ASSOC) : array();
            sp_out(200, array('status' => 'success', 'quiz_results' => $quizzes));
        }

        $sid = $sessUser['student_id'];
        $pStmt = $db->prepare("SELECT completed_weeks_json, scores_json, updated_at FROM student_progress WHERE student_id = ?");
        $pStmt->execute(array($sid));
        $pRow = $pStmt->fetch(PDO::FETCH_ASSOC);

        $qStmt = $db->prepare("SELECT id, quiz_id, quiz_title, correct_count, total_questions, percentage, scaled_score, max_score, passed, submitted_at FROM quiz_results WHERE student_id = ? ORDER BY submitted_at DESC");
        $qStmt->execute(array($sid));
        $quizzes = $qStmt->fetchAll(PDO::FETCH_ASSOC);

        sp_out(200, array(
            'status' => 'success',
            'student_id' => $sid,
            'completed_weeks' => $pRow ? (json_decode($pRow['completed_weeks_json'], true) ?: array()) : array(),
            'scores' => $pRow ? (json_decode($pRow['scores_json'], true) ?: array()) : array(),
            'quiz_results' => $quizzes,
            'updated_at' => $pRow ? $pRow['updated_at'] : null
        ));
    } catch (Exception $e) {
        sp_out(500, array('status' => 'error', 'message' => 'ไม่สามารถเชื่อมต่อฐานข้อมูลได้'));
    }
}

if ($method === 'POST') {
    if (!$sessUser || empty($sessUser['student_id'])) {
        sp_out(401, array('status' => 'auth_required', 'message' => 'กรุณาเข้าสู่ระบบก่อนบันทึกข้อมูลลงฐานข้อมูล'));
    }

    $raw = file_get_contents('php://input');
    $in = json_decode($raw, true);
    if (!is_array($in)) {
        sp_out(400, array('status' => 'error', 'message' => 'รูปแบบข้อมูลไม่ถูกต้อง'));
    }

    $sid = $sessUser['student_id'];
    $sname = isset($sessUser['student_name']) ? $sessUser['student_name'] : $sid;
    $action = isset($_GET['action']) ? trim($_GET['action']) : (isset($in['action']) ? trim($in['action']) : 'save_progress');

    if (!nano_rate_limit('student_progress', $sid, 60, 600)) {
        nano_deny_rate();
    }

    try {
        $db = Database::getConnection();
        sp_ensure_tables($db);

        // Ensure student row exists
        $stStu = $db->prepare("INSERT OR IGNORE INTO students (student_id, student_name, email) VALUES (?, ?, ?)");
        $stStu->execute(array($sid, nano_clean_text($sname, 120), $sid . '@rbru.ac.th'));

        if ($action === 'save_quiz') {
            $quizId = nano_clean_text(isset($in['quiz_id']) ? $in['quiz_id'] : '', 80);
            if ($quizId === '') {
                sp_out(422, array('status' => 'error', 'message' => 'ไม่พบรหัสชุดข้อสอบ'));
            }
            $quizTitle = nano_clean_text(isset($in['quiz_title']) ? $in['quiz_title'] : $quizId, 255);
            $correct = max(0, (int)(isset($in['correct_count']) ? $in['correct_count'] : 0));
            $totalQ = max(1, (int)(isset($in['total_questions']) ? $in['total_questions'] : 1));
            $pct = max(0, min(100, (float)(isset($in['percentage']) ? $in['percentage'] : 0)));
            $scaled = max(0, (float)(isset($in['scaled_score']) ? $in['scaled_score'] : 0));
            $maxScore = max(1, (float)(isset($in['max_score']) ? $in['max_score'] : 10));
            $passed = !empty($in['passed']) ? 1 : 0;
            $answersJson = json_encode(isset($in['answers']) ? $in['answers'] : array(), JSON_UNESCAPED_UNICODE);
            $now = date('Y-m-d H:i:s');

            $st = $db->prepare("INSERT INTO quiz_results (student_id, student_name, quiz_id, quiz_title, correct_count, total_questions, percentage, scaled_score, max_score, passed, answers_json, submitted_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)");
            $st->execute(array($sid, nano_clean_text($sname, 120), $quizId, $quizTitle, $correct, $totalQ, $pct, $scaled, $maxScore, $passed, $answersJson, $now));

            sp_out(200, array(
                'status' => 'success',
                'stored' => 'database',
                'id' => (int)$db->lastInsertId(),
                'submitted_at' => $now
            ));
        }

        // Default: save_progress
        $weeks = (isset($in['completed_weeks']) && is_array($in['completed_weeks']))
            ? array_values(array_unique(array_map('intval', $in['completed_weeks'])))
            : array();
        $scores = (isset($in['scores']) && is_array($in['scores'])) ? $in['scores'] : array();
        $now = date('Y-m-d H:i:s');

        $st = $db->prepare("INSERT INTO student_progress (student_id, completed_weeks_json, scores_json, updated_at) VALUES (?, ?, ?, ?) ON CONFLICT(student_id) DO UPDATE SET completed_weeks_json = excluded.completed_weeks_json, scores_json = excluded.scores_json, updated_at = excluded.updated_at");
        $st->execute(array(
            $sid,
            json_encode($weeks, JSON_UNESCAPED_UNICODE),
            json_encode($scores, JSON_UNESCAPED_UNICODE),
            $now
        ));

        sp_out(200, array(
            'status' => 'success',
            'stored' => 'database',
            'updated_at' => $now
        ));
    } catch (Exception $e) {
        sp_out(500, array('status' => 'error', 'message' => 'บันทึกข้อมูลลงฐานข้อมูลไม่สำเร็จ: ' . $e->getMessage()));
    }
}
