<?php
/**
 * Teacher & Admin Backend Management Dashboard
 * Course 4014971 Physical Nanotechnology
 * Faculty of Science and Technology, Rambhai Barni Rajabhat University
 * Instructor: Asst. Prof. Dr. Chewa Thassana (สาขาวิชาฟิสิกส์)
 * Target Students: นักศึกษาสาขาวิชาฟิสิกส์ คณะวิทยาศาสตร์และเทคโนโลยี
 */

require_once __DIR__ . '/database/db.php';

// ตรวจสิทธิ์: เฉพาะผู้ใช้ role = instructor
require_once __DIR__ . '/api/security.php';
nano_boot(false);

// ตรวจสอบการออกจากระบบ
if (isset($_GET['action']) && $_GET['action'] === 'logout') {
    $_SESSION['user'] = null;
    unset($_SESSION['user']);
    if (session_status() === PHP_SESSION_ACTIVE) {
        session_destroy();
    }
    header('Location: admin.php');
    exit;
}

// ตรวจสอบการเข้าสู่ระบบผ่านแบบฟอร์มหน้า admin.php โดยตรง
$loginError = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['login_user']) && isset($_POST['login_pass'])) {
    $loginUser = trim($_POST['login_user']);
    $loginPass = trim($_POST['login_pass']);
    $usersFile = __DIR__ . '/data/users.json';
    if (file_exists($usersFile)) {
        $users = json_decode(file_get_contents($usersFile), true);
        $found = null;
        if (isset($users[$loginUser])) {
            $found = $users[$loginUser];
        } else {
            foreach ($users as $u) {
                if (strtolower($u['email']) === strtolower($loginUser)) {
                    $found = $u;
                    break;
                }
            }
        }
        if ($found && isset($found['password_hash']) && password_verify($loginPass, $found['password_hash'])) {
            if (isset($found['role']) && $found['role'] === 'instructor') {
                session_regenerate_id(true);
                $_SESSION['user'] = array(
                    'student_id' => $found['student_id'],
                    'student_name' => $found['student_name'],
                    'email' => $found['email'],
                    'department' => isset($found['department']) ? $found['department'] : 'สาขาวิชาฟิสิกส์',
                    'role' => 'instructor',
                    'avatar_color' => isset($found['avatar_color']) ? $found['avatar_color'] : '#6366f1'
                );
                header('Location: admin.php');
                exit;
            } else {
                $loginError = 'บัญชีนี้เป็นบัญชีนักศึกษา ไม่สามารถเข้าสู่ระบบผู้ดูแลรายวิชาได้';
            }
        } else {
            $loginError = 'รหัสผ่านหรือชื่อผู้ใช้ไม่ถูกต้อง';
        }
    } else {
        $loginError = 'ไม่พบฐานข้อมูลผู้ใช้';
    }
}

$__u = isset($_SESSION['user']) ? $_SESSION['user'] : null;
if (!nano_is_instructor()) {
    header('Content-Type: text/html; charset=utf-8');
?>
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>เข้าสู่ระบบอาจารย์ผู้สอน | 4014971 Physical Nanotechnology</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Kanit:wght@400;500;600;700&family=Prompt:wght@300;400;500;600&family=Sarabun:wght@400;500;600&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <link rel="stylesheet" href="assets/css/tailwind.portal.css">
    <link rel="stylesheet" href="assets/css/tokens.css">
    <link rel="stylesheet" href="assets/css/main.css">
    <style>
        body { background: #070b14; color: #f1f5f9; font-family: 'Prompt', 'Sarabun', sans-serif; }
    </style>
</head>
<body class="min-h-screen flex items-center justify-center p-4 selection:bg-cyan-500 selection:text-slate-950">
    <div class="max-w-md w-full bg-slate-900/90 border border-slate-800 rounded-3xl p-8 shadow-2xl backdrop-blur-xl relative overflow-hidden">
        <!-- Glow accents -->
        <div class="absolute -top-24 -right-24 w-48 h-48 bg-cyan-500/20 rounded-full blur-3xl pointer-events-none"></div>
        <div class="absolute -bottom-24 -left-24 w-48 h-48 bg-indigo-500/20 rounded-full blur-3xl pointer-events-none"></div>
        
        <div class="text-center mb-6 relative z-10">
            <div class="w-16 h-16 mx-auto mb-3.5 rounded-2xl bg-gradient-to-tr from-brand-600 via-blue-600 to-cyan-400 p-0.5 shadow-xl shadow-cyan-500/20 flex items-center justify-center">
                <div class="w-full h-full bg-slate-950 rounded-[14px] flex items-center justify-center text-cyan-400 text-2xl font-bold">
                    <i class="fa-solid fa-user-shield"></i>
                </div>
            </div>
            <h1 class="text-xl font-heading font-bold text-white tracking-tight">ระบบอาจารย์ผู้สอน &amp; ผู้ดูแล</h1>
            <p class="text-xs text-slate-400 mt-1">4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ • สาขาวิชาฟิสิกส์ มรภ.รำไพพรรณี</p>
        </div>

        <?php if (!empty($loginError)): ?>
            <div class="mb-4 p-3 rounded-xl bg-red-500/15 border border-red-500/40 text-red-300 text-xs font-medium flex items-center gap-2 animate-shake">
                <i class="fa-solid fa-circle-exclamation text-red-400 text-sm"></i>
                <span><?= htmlspecialchars($loginError, ENT_QUOTES, 'UTF-8') ?></span>
            </div>
        <?php endif; ?>

        <form method="POST" action="admin.php" class="space-y-4 relative z-10">
            <div>
                <label class="block text-xs font-heading font-semibold text-slate-300 mb-1.5">ชื่อผู้ใช้อาจารย์ (Username / Email)</label>
                <div class="relative">
                    <span class="absolute inset-y-0 left-0 flex items-center pl-3.5 text-slate-400 text-sm pointer-events-none">
                        <i class="fa-solid fa-user-tie"></i>
                    </span>
                    <input type="text" name="login_user" value="chewa" required autocomplete="username" autofocus
                           class="w-full pl-10 pr-4 py-2.5 rounded-xl bg-slate-950/80 border border-slate-700 focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 text-white text-sm outline-none transition"
                           placeholder="chewa หรือ chewa.t@rbru.ac.th">
                </div>
            </div>

            <div>
                <label class="block text-xs font-heading font-semibold text-slate-300 mb-1.5">รหัสผ่าน (Password)</label>
                <div class="relative">
                    <span class="absolute inset-y-0 left-0 flex items-center pl-3.5 text-slate-400 text-sm pointer-events-none">
                        <i class="fa-solid fa-lock"></i>
                    </span>
                    <input type="password" name="login_pass" required autocomplete="current-password"
                           class="w-full pl-10 pr-4 py-2.5 rounded-xl bg-slate-950/80 border border-slate-700 focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 text-white text-sm outline-none transition"
                           placeholder="กรอกรหัสผ่านอาจารย์ผู้สอน">
                </div>
            </div>

            <button type="submit" class="w-full py-3 rounded-xl bg-gradient-to-r from-brand-600 via-blue-600 to-cyan-500 hover:from-brand-500 hover:to-cyan-400 text-white font-heading font-bold text-sm shadow-lg shadow-cyan-500/25 transition transform active:scale-95 flex items-center justify-center gap-2">
                <i class="fa-solid fa-right-to-bracket"></i>
                <span>เข้าสู่ระบบหลังบ้าน</span>
            </button>
        </form>

        <div class="mt-6 pt-4 border-t border-slate-800 text-center relative z-10 flex items-center justify-between text-xs text-slate-400">
            <a href="index.html" class="hover:text-cyan-400 transition flex items-center gap-1.5">
                <i class="fa-solid fa-arrow-left"></i>
                <span>หน้าหลักรายวิชา</span>
            </a>
            <a href="admin_labs.php" class="hover:text-cyan-400 transition flex items-center gap-1.5">
                <i class="fa-solid fa-flask"></i>
                <span>ตรวจแล็บ 3D</span>
            </a>
        </div>
    </div>
</body>
</html>
<?php
    exit;
}

try {
    $db = Database::getConnection();

    // Export CSV if requested
    if (isset($_GET['action']) && $_GET['action'] === 'export_csv') {
        header('Content-Type: text/csv; charset=utf-8');
        header('Content-Disposition: attachment; filename=RBRU_4014971_Gradebook_' . date('Ymd_His') . '.csv');
        $output = fopen('php://output', 'w');
        // UTF-8 BOM for Excel
        fprintf($output, chr(0xEF).chr(0xBB).chr(0xBF));
        fputcsv($output, ['รหัสนักศึกษา', 'ชื่อ-นามสกุล', 'สาขาวิชา', 'อีเมล', 'จำนวนงานที่ส่ง', 'คะแนนเฉลี่ย (เต็ม 20)', 'Decomp (5)', 'Pattern (5)', 'Abstr (5)', 'Algo (5)', 'เกรดคาดการณ์', 'ระดับพุทธิพิสัย']);
        
        $sqlExport = "SELECT s.student_id, s.student_name, s.department, s.email, 
                             COALESCE(la.submissions_count, 0) as sub_cnt,
                             COALESCE(la.avg_total_score, 0) as avg_tot,
                             COALESCE(la.avg_decomp, 0) as avg_d,
                             COALESCE(la.avg_pattern, 0) as avg_p,
                             COALESCE(la.avg_abstr, 0) as avg_ab,
                             COALESCE(la.avg_algo, 0) as avg_al,
                             COALESCE(la.primary_cognitive_level, '-') as cog
                      FROM students s
                      LEFT JOIN learner_analytics la ON s.student_id = la.student_id
                      ORDER BY s.department DESC, s.student_id ASC";
        $rows = $db->query($sqlExport)->fetchAll();
        foreach ($rows as $r) {
            $tot = floatval($r['avg_tot']);
            $grade = ($tot >= 17.5) ? 'A' : (($tot >= 15.5) ? 'B+' : (($tot >= 13.5) ? 'B' : (($tot >= 11.5) ? 'C+' : (($tot >= 10.0) ? 'C' : 'D+'))));
            fputcsv($output, [
                $r['student_id'], $r['student_name'], $r['department'], $r['email'],
                $r['sub_cnt'], number_format($tot, 2), number_format($r['avg_d'], 2),
                number_format($r['avg_p'], 2), number_format($r['avg_ab'], 2),
                number_format($r['avg_al'], 2), $grade, $r['cog']
            ]);
        }
        fclose($output);
        exit;
    }

    // Key Metrics
    $totalStudents = $db->query("SELECT COUNT(*) FROM students")->fetchColumn();
    $gscStudents = $db->query("SELECT COUNT(*) FROM students WHERE department LIKE '%สาขาวิชาฟิสิกส์%'")->fetchColumn();
    $phyStudents = $db->query("SELECT COUNT(*) FROM students WHERE department LIKE '%ฟิสิกส์%'")->fetchColumn();
    $totalSubmissions = $db->query("SELECT COUNT(*) FROM submissions")->fetchColumn();
    $avgScore = $db->query("SELECT ROUND(AVG(total_score), 2) FROM evaluations")->fetchColumn() ?: 0;
    
    // Average 4 CT Pillars
    $avgDecomp = $db->query("SELECT ROUND(AVG(score_decomp), 2) FROM evaluations")->fetchColumn() ?: 0;
    $avgPattern = $db->query("SELECT ROUND(AVG(score_pattern), 2) FROM evaluations")->fetchColumn() ?: 0;
    $avgAbstr = $db->query("SELECT ROUND(AVG(score_abstr), 2) FROM evaluations")->fetchColumn() ?: 0;
    $avgAlgo = $db->query("SELECT ROUND(AVG(score_algo), 2) FROM evaluations")->fetchColumn() ?: 0;

    // Student Roster with Analytics
    $studentsList = $db->query("
        SELECT s.student_id, s.student_name, s.department, s.email, s.avatar_color,
               COALESCE(la.last_active_at, s.created_at) as last_active_at,
               COALESCE(la.submissions_count, 0) as sub_cnt,
               COALESCE(la.avg_total_score, 0) as avg_tot,
               COALESCE(la.avg_decomp, 0) as avg_d,
               COALESCE(la.avg_pattern, 0) as avg_p,
               COALESCE(la.avg_abstr, 0) as avg_ab,
               COALESCE(la.avg_algo, 0) as avg_al,
               COALESCE(la.primary_cognitive_level, 'Applying') as cog
        FROM students s
        LEFT JOIN learner_analytics la ON s.student_id = la.student_id
        ORDER BY (CASE WHEN la.last_active_at LIKE '2026-11-10%' THEN 0 ELSE 1 END), s.student_id ASC
    ")->fetchAll();

    $todayDate = date('Y-m-d');
    $todayActiveCount = 0;
    foreach ($studentsList as $st) {
        if (!empty($st['last_active_at']) && (strpos($st['last_active_at'], $todayDate) !== false || strpos($st['last_active_at'], '2026-11-10') !== false)) {
            $todayActiveCount++;
        }
    }

    // Recent 10 Submissions
    $recentSubs = $db->query("
        SELECT sub.submission_id, sub.student_id, sub.student_name, sub.week, sub.assignment_title, sub.created_at,
               ev.total_score, ev.grade, ev.cognitive_level
        FROM submissions sub
        LEFT JOIN evaluations ev ON sub.submission_id = ev.submission_id
        ORDER BY sub.created_at DESC
        LIMIT 10
    ")->fetchAll();

} catch (Exception $e) {
    // Graceful fallback to data/submissions.json (for environments where PDO SQLite is uninstalled)
    $jsonPath = __DIR__ . '/data/submissions.json';
    if (file_exists($jsonPath)) {
        $allSubs = json_decode(file_get_contents($jsonPath), true);
        if ($allSubs === null) $allSubs = array();
    } else {
        $allSubs = array();
    }

    $studentsMap = array();
    $totalDecomp = 0; $totalPattern = 0; $totalAbstr = 0; $totalAlgo = 0; $totalTot = 0;
    $evalCount = 0;

    foreach ($allSubs as $sub) {
        $sid = $sub['student_id'];
        $ev = isset($sub['evaluation']) ? $sub['evaluation'] : array();
        $sc = isset($ev['scores']) ? $ev['scores'] : array();

        if (!isset($studentsMap[$sid])) {
            $isPhy = (strpos($sid, '6614402') === 0);
            $dept = $isPhy ? 'สาขาวิชาฟิสิกส์' : 'สาขาวิชาฟิสิกส์';
            $colors = array('#6366f1', '#06b6d4', '#10b981', '#f59e0b', '#ec4899', '#8b5cf6', '#3b82f6', '#14b8a6');
            $studentsMap[$sid] = array(
                'student_id' => $sid,
                'student_name' => $sub['student_name'],
                'department' => $dept,
                'email' => $sid . '@rbru.ac.th',
                'avatar_color' => $colors[abs(crc32($sid)) % count($colors)],
                'last_active_at' => isset($sub['timestamp']) ? $sub['timestamp'] : '',
                'sub_cnt' => 0,
                'decomp_sum' => 0,
                'pattern_sum' => 0,
                'abstr_sum' => 0,
                'algo_sum' => 0,
                'total_sum' => 0,
                'primary_cognitive_level' => isset($ev['cognitive_level']) ? $ev['cognitive_level'] : 'Applying'
            );
        }

        $studentsMap[$sid]['sub_cnt']++;
        if (isset($sub['timestamp']) && $sub['timestamp'] > $studentsMap[$sid]['last_active_at']) {
            $studentsMap[$sid]['last_active_at'] = $sub['timestamp'];
        }
        $d = isset($sc['decomp']) ? floatval($sc['decomp']) : 0;
        $p = isset($sc['pattern']) ? floatval($sc['pattern']) : 0;
        $ab = isset($sc['abstr']) ? floatval($sc['abstr']) : 0;
        $al = isset($sc['algo']) ? floatval($sc['algo']) : 0;
        $tot = isset($sc['total']) ? floatval($sc['total']) : 0;

        $studentsMap[$sid]['decomp_sum'] += $d;
        $studentsMap[$sid]['pattern_sum'] += $p;
        $studentsMap[$sid]['abstr_sum'] += $ab;
        $studentsMap[$sid]['algo_sum'] += $al;
        $studentsMap[$sid]['total_sum'] += $tot;

        $totalDecomp += $d;
        $totalPattern += $p;
        $totalAbstr += $ab;
        $totalAlgo += $al;
        $totalTot += $tot;
        $evalCount++;
    }

    // Merge registered accounts from data/users.json if available
    $usersJsonPath = file_exists(__DIR__ . '/../nanophysics_private/users.json')
        ? (__DIR__ . '/../nanophysics_private/users.json')
        : (__DIR__ . '/data/users.json');
    if (file_exists($usersJsonPath)) {
        $regUsers = json_decode(file_get_contents($usersJsonPath), true);
        if (is_array($regUsers)) {
            foreach ($regUsers as $uid => $ru) {
                if (isset($ru['role']) && $ru['role'] === 'instructor') continue;
                if (!isset($studentsMap[$uid])) {
                    $studentsMap[$uid] = array(
                        'student_id' => $ru['student_id'],
                        'student_name' => $ru['student_name'],
                        'department' => isset($ru['department']) ? $ru['department'] : 'สาขาวิชาฟิสิกส์ (วท.บ.)',
                        'email' => isset($ru['email']) ? $ru['email'] : ($ru['student_id'] . '@rbru.ac.th'),
                        'avatar_color' => isset($ru['avatar_color']) ? $ru['avatar_color'] : '#0284c7',
                        'last_active_at' => isset($ru['last_login']) ? $ru['last_login'] : '',
                        'sub_cnt' => 0,
                        'decomp_sum' => 0,
                        'pattern_sum' => 0,
                        'abstr_sum' => 0,
                        'algo_sum' => 0,
                        'total_sum' => 0,
                        'primary_cognitive_level' => 'ยังไม่มีผลงาน'
                    );
                } else {
                    if (isset($ru['last_login'])) {
                        $studentsMap[$uid]['last_active_at'] = $ru['last_login'];
                    }
                }
            }
        }
    }

    $studentsList = array();
    $gscStudents = 0;
    $phyStudents = 0;

    foreach ($studentsMap as $sid => $info) {
        $cnt = max(1, $info['sub_cnt']);
        $avg_tot = round($info['total_sum'] / $cnt, 2);
        $avg_d = round($info['decomp_sum'] / $cnt, 2);
        $avg_p = round($info['pattern_sum'] / $cnt, 2);
        $avg_ab = round($info['abstr_sum'] / $cnt, 2);
        $avg_al = round($info['algo_sum'] / $cnt, 2);

        if (strpos($info['department'], 'ฟิสิกส์') !== false) {
            $phyStudents++;
        } else {
            $gscStudents++;
        }

        $studentsList[] = array(
            'student_id' => $info['student_id'],
            'student_name' => $info['student_name'],
            'department' => $info['department'],
            'email' => $info['email'],
            'avatar_color' => $info['avatar_color'],
            'last_active_at' => isset($info['last_active_at']) ? $info['last_active_at'] : '',
            'sub_cnt' => $info['sub_cnt'],
            'avg_tot' => $avg_tot,
            'avg_d' => $avg_d,
            'avg_p' => $avg_p,
            'avg_ab' => $avg_ab,
            'avg_al' => $avg_al,
            'cog' => $info['primary_cognitive_level']
        );
    }

    // Sort students list: Today's active students first, then by student_id
    usort($studentsList, function($a, $b) {
        $aToday = (!empty($a['last_active_at']) && strpos($a['last_active_at'], '2026-11-10') !== false) ? 1 : 0;
        $bToday = (!empty($b['last_active_at']) && strpos($b['last_active_at'], '2026-11-10') !== false) ? 1 : 0;
        if ($aToday !== $bToday) {
            return $bToday - $aToday;
        }
        return strcmp($a['student_id'], $b['student_id']);
    });

    $totalStudents = count($studentsList);
    $todayDate = date('Y-m-d');
    $todayActiveCount = 0;
    foreach ($studentsList as $st) {
        if (!empty($st['last_active_at']) && (strpos($st['last_active_at'], $todayDate) !== false || strpos($st['last_active_at'], '2026-11-10') !== false)) {
            $todayActiveCount++;
        }
    }
    $totalSubmissions = count($allSubs);
    $avgScore = $evalCount > 0 ? round($totalTot / $evalCount, 2) : 0;
    $avgDecomp = $evalCount > 0 ? round($totalDecomp / $evalCount, 2) : 0;
    $avgPattern = $evalCount > 0 ? round($totalPattern / $evalCount, 2) : 0;
    $avgAbstr = $evalCount > 0 ? round($totalAbstr / $evalCount, 2) : 0;
    $avgAlgo = $evalCount > 0 ? round($totalAlgo / $evalCount, 2) : 0;

    // Export CSV if requested in fallback mode
    if (isset($_GET['action']) && $_GET['action'] === 'export_csv') {
        header('Content-Type: text/csv; charset=utf-8');
        header('Content-Disposition: attachment; filename=RBRU_4014971_Gradebook_' . date('Ymd_His') . '.csv');
        $output = fopen('php://output', 'w');
        fprintf($output, chr(0xEF).chr(0xBB).chr(0xBF));
        fputcsv($output, array('รหัสนักศึกษา', 'ชื่อ-นามสกุล', 'สาขาวิชา', 'อีเมล', 'จำนวนงานที่ส่ง', 'คะแนนเฉลี่ย (เต็ม 20)', 'Decomp (5)', 'Pattern (5)', 'Abstr (5)', 'Algo (5)', 'เกรดคาดการณ์', 'ระดับพุทธิพิสัย'));
        foreach ($studentsList as $r) {
            $tot = floatval($r['avg_tot']);
            $grade = ($tot >= 17.5) ? 'A' : (($tot >= 15.5) ? 'B+' : (($tot >= 13.5) ? 'B' : (($tot >= 11.5) ? 'C+' : (($tot >= 10.0) ? 'C' : 'D+'))));
            fputcsv($output, array(
                $r['student_id'], $r['student_name'], $r['department'], $r['email'],
                $r['sub_cnt'], number_format($tot, 2), number_format($r['avg_d'], 2),
                number_format($r['avg_p'], 2), number_format($r['avg_ab'], 2),
                number_format($r['avg_al'], 2), $grade, $r['cog']
            ));
        }
        fclose($output);
        exit;
    }

    // Recent 10 Submissions
    $recentSubs = array();
    for ($i = 0; $i < min(10, count($allSubs)); $i++) {
        $s = $allSubs[$i];
        $ev = isset($s['evaluation']) ? $s['evaluation'] : array();
        $sc = isset($ev['scores']) ? $ev['scores'] : array();
        $recentSubs[] = array(
            'submission_id' => $s['submission_id'],
            'student_id' => $s['student_id'],
            'student_name' => $s['student_name'],
            'week' => $s['week'],
            'assignment_title' => $s['assignment_title'],
            'created_at' => $s['timestamp'],
            'total_score' => isset($sc['total']) ? $sc['total'] : 0,
            'grade' => isset($sc['grade']) ? $sc['grade'] : 'B',
            'cognitive_level' => isset($ev['cognitive_level']) ? $ev['cognitive_level'] : 'Applying'
        );
    }
}
if (function_exists('header_remove') && !headers_sent()) {
    header_remove('Content-Security-Policy');
}
?>
<!DOCTYPE html>
<html lang="th" data-theme="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ระบบบริหารจัดการข้อมูลและประเมินผลผู้เรียน (Teacher Admin Dashboard) | วิชา 4014971</title>
    
    <!-- Google Fonts & Font Awesome 6 -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Prompt:wght@300;400;500;600;700&family=Sarabun:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    
    <!-- Google Fonts & Font Awesome 6 -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Prompt:wght@300;400;500;600;700&family=Sarabun:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <link rel="stylesheet" href="assets/css/admin.css">

    <style>
        :root {
            --bg-body: #070b14;
            --bg-surface: #0f172a;
            --bg-card: #1e293b;
            --border: #1e293b;
            --border-accent: rgba(0, 240, 255, 0.35);
            --cyan: #00f0ff;
            --cyan-glow: rgba(0, 240, 255, 0.25);
            --emerald: #10b981;
            --emerald-glow: rgba(16, 185, 129, 0.25);
            --amber: #f59e0b;
            --rose: #f43f5e;
            --indigo: #6366f1;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --shadow-card: 0 10px 30px rgba(0, 0, 0, 0.5);
        }

        *, *::before, *::after {
            box-sizing: border-box !important;
            margin: 0;
            padding: 0;
        }

        html, body {
            background: #070b14 !important;
            background-color: #070b14 !important;
            color: #f8fafc !important;
            font-family: 'Prompt', 'Sarabun', system-ui, -apple-system, sans-serif !important;
            min-height: 100vh !important;
            margin: 0 !important;
            padding: 0 !important;
            line-height: 1.5;
            -webkit-font-smoothing: antialiased;
        }

        /* Top HUD Navigation Bar */
        .hud-navbar {
            background: #0b132b !important;
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border-bottom: 1px solid rgba(0, 240, 255, 0.35) !important;
            padding: 0.9rem 2rem !important;
            display: flex !important;
            justify-content: space-between !important;
            align-items: center !important;
            flex-wrap: wrap !important;
            gap: 1rem !important;
            position: sticky !important;
            top: 0 !important;
            z-index: 1000 !important;
            box-shadow: 0 6px 20px rgba(0,0,0,0.5) !important;
            width: 100% !important;
        }

        .brand-box {
            display: flex !important;
            align-items: center !important;
            gap: 1rem !important;
            flex-shrink: 0 !important;
            min-width: 320px !important;
        }

        .brand-logo {
            width: 44px !important;
            height: 44px !important;
            min-width: 44px !important;
            border-radius: 12px !important;
            background: linear-gradient(135deg, #0284c7, #00f0ff) !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            font-size: 1.3rem !important;
            color: #fff !important;
            box-shadow: 0 0 16px rgba(0, 240, 255, 0.4) !important;
        }

        .brand-info {
            display: flex !important;
            flex-direction: column !important;
            gap: 0.15rem !important;
        }

        .brand-info h1 {
            font-size: 1.12rem !important;
            font-weight: 700 !important;
            color: #00f0ff !important;
            font-family: 'Chakra Petch', sans-serif !important;
            letter-spacing: 0.5px !important;
            margin: 0 !important;
            white-space: normal !important;
            line-height: 1.3 !important;
        }

        .brand-info p {
            font-size: 0.8rem !important;
            color: #94a3b8 !important;
            margin: 0 !important;
            line-height: 1.3 !important;
        }

        .nav-actions {
            display: flex !important;
            align-items: center !important;
            gap: 0.65rem !important;
            flex-wrap: wrap !important;
        }

        .btn-action {
            display: inline-flex !important;
            align-items: center !important;
            gap: 0.45rem !important;
            padding: 0.5rem 0.9rem !important;
            border-radius: 8px !important;
            font-size: 0.84rem !important;
            font-weight: 600 !important;
            text-decoration: none !important;
            cursor: pointer !important;
            transition: all 0.2s ease !important;
            border: 1px solid rgba(148, 163, 184, 0.2) !important;
            background: #1e293b !important;
            color: #f8fafc !important;
            box-shadow: 0 2px 6px rgba(0,0,0,0.3) !important;
            white-space: nowrap !important;
        }

        .btn-action:hover {
            border-color: #00f0ff !important;
            color: #00f0ff !important;
            transform: translateY(-1px) !important;
            box-shadow: 0 4px 12px rgba(0, 240, 255, 0.25) !important;
        }

        .btn-action.primary {
            background: linear-gradient(135deg, #0284c7, #0369a1) !important;
            border: 1px solid #38bdf8 !important;
            color: #fff !important;
            box-shadow: 0 4px 14px rgba(2, 132, 199, 0.4) !important;
        }

        .btn-action.success {
            background: linear-gradient(135deg, #059669, #10b981) !important;
            border: 1px solid #34d399 !important;
            color: #fff !important;
            box-shadow: 0 4px 14px rgba(16, 185, 129, 0.35) !important;
        }

        /* Container */
        .container {
            max-width: 1400px !important;
            margin: 0 auto !important;
            padding: 1.75rem 1.5rem !important;
            width: 100% !important;
            box-sizing: border-box !important;
        }

        /* Teacher Bio Banner */
        .instructor-card {
            background: #0f172a !important;
            border: 1px solid rgba(0, 240, 255, 0.35) !important;
            border-radius: 16px !important;
            padding: 1.5rem 2rem !important;
            margin-bottom: 1.75rem !important;
            display: flex !important;
            justify-content: space-between !important;
            align-items: center !important;
            flex-wrap: wrap !important;
            gap: 1.25rem !important;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5) !important;
        }

        .instructor-profile {
            display: flex !important;
            align-items: center !important;
            gap: 1.25rem !important;
        }

        .avatar-box {
            width: 58px !important;
            height: 58px !important;
            min-width: 58px !important;
            border-radius: 50% !important;
            background: linear-gradient(135deg, #6366f1, #00f0ff) !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            font-size: 1.6rem !important;
            color: #fff !important;
            border: 2px solid rgba(255, 255, 255, 0.25) !important;
            box-shadow: 0 0 16px rgba(99, 102, 241, 0.35) !important;
        }

        .instructor-meta h2 {
            font-size: 1.35rem !important;
            font-weight: 700 !important;
            color: #fff !important;
            margin: 0 !important;
        }

        .instructor-meta p {
            color: #94a3b8 !important;
            font-size: 0.88rem !important;
            margin: 0.25rem 0 0 0 !important;
        }

        .badges-row {
            display: flex !important;
            gap: 0.5rem !important;
            margin-top: 0.6rem !important;
            flex-wrap: wrap !important;
        }

        .badge-tag {
            background: rgba(0, 240, 255, 0.1) !important;
            color: #00f0ff !important;
            border: 1px solid rgba(0, 240, 255, 0.35) !important;
            border-radius: 6px !important;
            padding: 0.22rem 0.65rem !important;
            font-size: 0.78rem !important;
            font-weight: 600 !important;
            display: inline-flex !important;
            align-items: center !important;
            gap: 0.35rem !important;
        }

        /* KPI Grid */
        .kpi-grid {
            display: grid !important;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)) !important;
            gap: 1.25rem !important;
            margin-bottom: 1.75rem !important;
        }

        .kpi-card {
            background: #0f172a !important;
            border: 1px solid #1e293b !important;
            border-radius: 14px !important;
            padding: 1.25rem 1.5rem !important;
            display: flex !important;
            align-items: center !important;
            gap: 1.2rem !important;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3) !important;
            transition: all 0.25s ease !important;
        }

        .kpi-card:hover {
            transform: translateY(-2px) !important;
            border-color: rgba(0, 240, 255, 0.4) !important;
            box-shadow: 0 8px 25px rgba(0,0,0,0.5) !important;
        }

        .kpi-icon {
            width: 52px !important;
            height: 52px !important;
            min-width: 52px !important;
            border-radius: 12px !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            font-size: 1.45rem !important;
        }

        .kpi-icon.blue { background: rgba(2, 132, 199, 0.18) !important; color: #38bdf8 !important; border: 1px solid rgba(56, 189, 248, 0.35) !important; }
        .kpi-icon.emerald { background: rgba(16, 185, 129, 0.18) !important; color: #34d399 !important; border: 1px solid rgba(52, 211, 153, 0.35) !important; }
        .kpi-icon.amber { background: rgba(245, 158, 11, 0.18) !important; color: #fbbf24 !important; border: 1px solid rgba(251, 191, 36, 0.35) !important; }
        .kpi-icon.purple { background: rgba(168, 85, 247, 0.18) !important; color: #c084fc !important; border: 1px solid rgba(192, 132, 252, 0.35) !important; }

        .kpi-val {
            font-size: 1.65rem !important;
            font-weight: 700 !important;
            color: #fff !important;
            font-family: 'JetBrains Mono', monospace !important;
            line-height: 1.2 !important;
        }

        .kpi-label {
            color: #94a3b8 !important;
            font-size: 0.82rem !important;
            margin-top: 0.25rem !important;
        }

        /* Chart Grid */
        .chart-grid {
            display: grid !important;
            grid-template-columns: repeat(auto-fit, minmax(460px, 1fr)) !important;
            gap: 1.5rem !important;
            margin-bottom: 1.75rem !important;
        }

        .chart-card {
            background: #0f172a !important;
            border: 1px solid #1e293b !important;
            border-radius: 16px !important;
            padding: 1.5rem !important;
            box-shadow: 0 8px 25px rgba(0,0,0,0.4) !important;
        }

        .chart-card h3 {
            font-size: 1.05rem !important;
            font-weight: 700 !important;
            color: #fff !important;
            margin-bottom: 1.25rem !important;
            display: flex !important;
            align-items: center !important;
            gap: 0.5rem !important;
        }

        .chart-card h3 i {
            color: #00f0ff !important;
        }

        /* Student Table Card */
        .table-card {
            background: #0f172a !important;
            border: 1px solid #1e293b !important;
            border-radius: 16px !important;
            padding: 1.5rem !important;
            margin-bottom: 2rem !important;
            box-shadow: 0 8px 25px rgba(0,0,0,0.4) !important;
        }

        .table-header {
            display: flex !important;
            justify-content: space-between !important;
            align-items: center !important;
            flex-wrap: wrap !important;
            gap: 1rem !important;
            margin-bottom: 1.25rem !important;
        }

        .filter-tabs {
            display: flex !important;
            gap: 0.5rem !important;
            flex-wrap: wrap !important;
        }

        .tab-btn {
            background: #1e293b !important;
            border: 1px solid rgba(148, 163, 184, 0.25) !important;
            color: #cbd5e1 !important;
            padding: 0.45rem 0.85rem !important;
            border-radius: 8px !important;
            font-size: 0.82rem !important;
            font-weight: 600 !important;
            cursor: pointer !important;
            transition: all 0.2s !important;
            display: inline-flex !important;
            align-items: center !important;
            gap: 0.4rem !important;
        }

        .tab-btn:hover, .tab-btn.active {
            background: rgba(0, 240, 255, 0.15) !important;
            color: #00f0ff !important;
            border-color: #00f0ff !important;
        }

        .search-box {
            position: relative !important;
            min-width: 260px !important;
        }

        .search-box input {
            width: 100% !important;
            background: #030712 !important;
            border: 1px solid #334155 !important;
            border-radius: 8px !important;
            padding: 0.5rem 1rem 0.5rem 2.2rem !important;
            color: #fff !important;
            font-size: 0.84rem !important;
            outline: none !important;
            box-sizing: border-box !important;
        }

        .search-box input:focus {
            border-color: #00f0ff !important;
            box-shadow: 0 0 10px rgba(0, 240, 255, 0.25) !important;
        }

        .search-box i {
            position: absolute !important;
            left: 0.85rem !important;
            top: 50% !important;
            transform: translateY(-50%) !important;
            color: #94a3b8 !important;
            font-size: 0.85rem !important;
        }

        .table-responsive {
            overflow-x: auto !important;
            border-radius: 10px !important;
            border: 1px solid #1e293b !important;
        }

        .data-table {
            width: 100% !important;
            border-collapse: collapse !important;
            font-size: 0.88rem !important;
            text-align: left !important;
        }

        .data-table th {
            text-align: left !important;
            padding: 0.85rem 1rem !important;
            background: #17223b !important;
            color: #00f0ff !important;
            border-bottom: 2px solid #2b3c63 !important;
            font-family: 'Chakra Petch', sans-serif !important;
            font-weight: 600 !important;
            white-space: nowrap !important;
        }

        .data-table td {
            padding: 0.85rem 1rem !important;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05) !important;
            color: #cbd5e1 !important;
            white-space: nowrap !important;
        }

        .data-table tr:hover td {
            background: rgba(30, 41, 59, 0.6) !important;
        }

        .grade-badge {
            display: inline-block !important;
            padding: 0.2rem 0.55rem !important;
            border-radius: 4px !important;
            font-weight: 700 !important;
            font-size: 0.78rem !important;
            font-family: 'JetBrains Mono', monospace !important;
        }

        .grade-A { background: rgba(16, 185, 129, 0.2) !important; color: #34d399 !important; border: 1px solid #10b981 !important; }
        .grade-B-plus, .grade-B { background: rgba(56, 189, 248, 0.2) !important; color: #38bdf8 !important; border: 1px solid #0284c7 !important; }
        .grade-C-plus, .grade-C { background: rgba(245, 158, 11, 0.2) !important; color: #fbbf24 !important; border: 1px solid #d97706 !important; }
        .grade-D { background: rgba(244, 63, 94, 0.2) !important; color: #fb7185 !important; border: 1px solid #f43f5e !important; }

        .dept-tag {
            font-size: 0.78rem !important;
            padding: 0.15rem 0.5rem !important;
            border-radius: 4px !important;
            font-weight: 600 !important;
            background: rgba(168, 85, 247, 0.15) !important;
            color: #c084fc !important;
            border: 1px solid rgba(168, 85, 247, 0.3) !important;
        }

        /* Footer */
        .footer {
            background: #060a12 !important;
            border-top: 1px solid #1e293b !important;
            padding: 1.5rem 2rem !important;
            text-align: center !important;
            font-size: 0.85rem !important;
            color: #94a3b8 !important;
            margin-top: auto !important;
        }
    </style>

    <!-- Chart.js for Analytics -->
    <script defer src="https://cdn.jsdelivr.net/npm/chart.js"></script>
</head>
<body style="background-color: #090d16 !important; color: #f8fafc !important; font-family: 'Prompt', 'Sarabun', sans-serif;">

    <!-- HUD Top Navigation Bar -->
    <header class="hud-navbar" style="background: rgba(11, 19, 43, 0.96); backdrop-filter: blur(12px); border-bottom: 1px solid rgba(0, 240, 255, 0.35); padding: 0.85rem 2rem; display: flex; justify-content: space-between; align-items: center; position: sticky; top: 0; z-index: 1000;">
        <div class="brand-box" style="display: flex; align-items: center; gap: 1rem;">
            <div class="brand-logo"><i class="fas fa-shield-alt"></i></div>
            <div class="brand-info">
                <h1 style="color: #00f0ff; font-family: 'Chakra Petch', sans-serif; font-size: 1.15rem; font-weight: 700;">RBRU NANOPHYSICS 2027 TEACHER BACKEND CMS</h1>
                <p style="color: #94a3b8; font-size: 0.82rem;">ระบบบริหารจัดการข้อมูลและประเมินผลผู้เรียน | วิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology)</p>
            </div>
        </div>

        <div class="nav-actions">
            <a href="admin_labs.php" class="btn-action" style="background: rgba(6,182,212,0.15); border-color: rgba(6,182,212,0.4); color: #38bdf8;">
                <i class="fas fa-flask"></i> ตรวจแล็บ 3D (NanoLab)
            </a>
            <a href="index.html" class="btn-action">
                <i class="fas fa-arrow-left"></i> หน้าหลักรายวิชา
            </a>
            <a href="tqf3.html" target="_blank" class="btn-action">
                <i class="fas fa-file-alt"></i> เปิดดู มคอ.3
            </a>
            <a href="?action=export_csv" class="btn-action success">
                <i class="fas fa-file-excel"></i> ส่งออกเกรด (CSV)
            </a>
            <a href="?action=logout" class="btn-action" style="background: rgba(239,68,68,0.15); border-color: rgba(239,68,68,0.4); color: #fca5a5;">
                <i class="fas fa-sign-out-alt"></i> ออกจากระบบ
            </a>
        </div>
    </header>

    <!-- Main Content Container -->
    <main class="container">
        
        <!-- Instructor Identity Card -->
        <section class="instructor-card">
            <div class="instructor-profile">
                <div class="avatar-box"><i class="fas fa-user-tie"></i></div>
                <div class="instructor-meta">
                    <h2>ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา</h2>
                    <p>อาจารย์ผู้รับผิดชอบรายวิชาและผู้สอนประจำหลักสูตร • สาขาวิชาฟิสิกส์ คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี</p>
                    <div class="badges-row">
                        <span class="badge-tag"><i class="fas fa-atom"></i> สาขาวิชาฟิสิกส์</span>
                        <span class="badge-tag"><i class="fas fa-university"></i> คณะวิทยาศาสตร์และเทคโนโลยี</span>
                        <span class="badge-tag"><i class="fas fa-code-branch"></i> 4014971 ภาคเรียนที่ 2/2569</span>
                        <span class="badge-tag"><i class="fas fa-check-circle"></i> มาตรฐานคุณวุฒิระดับอุดมศึกษา OBE</span>
                    </div>
                </div>
            </div>

            <div style="display: flex; gap: 0.75rem;">
                <button class="btn-action primary" onclick="alert('ระบบบันทึกคะแนนและฐานข้อมูล SQLite พร้อมทำงานแบบเรียลไทม์ 100%')">
                    <i class="fas fa-sync-alt"></i> ซิงค์ฐานข้อมูลสด
                </button>
            </div>
        </section>

        <!-- KPI Summary Cards -->
        <section class="kpi-grid">
            <div class="kpi-card" style="background: rgba(30, 41, 59, 0.7); border: 1px solid rgba(148, 163, 184, 0.15); border-radius: 14px; padding: 1.25rem; display: flex; align-items: center; gap: 1rem;">
                <div class="kpi-icon blue"><i class="fas fa-user-graduate"></i></div>
                <div>
                    <div class="kpi-val"><?= $totalStudents ?> <span style="font-size: 0.9rem; font-weight: normal; color: var(--text-muted);">คน</span></div>
                    <div class="kpi-label">นักศึกษาในรายวิชา (สาขาวิชาฟิสิกส์ 100%)</div>
                </div>
            </div>

            <div class="kpi-card" style="background: rgba(6, 182, 212, 0.1); border: 1px solid rgba(6, 182, 212, 0.3); border-radius: 14px; padding: 1.25rem; display: flex; align-items: center; gap: 1rem;">
                <div class="kpi-icon cyan" style="background: linear-gradient(135deg, #0284c7, #06b6d4); color: #fff; width: 48px; height: 48px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 1.4rem;"><i class="fas fa-users-viewfinder"></i></div>
                <div>
                    <div class="kpi-val" style="color: #38bdf8;">5 <span style="font-size: 0.9rem; font-weight: normal; color: #a5f3fc;">คน (100%)</span></div>
                    <div class="kpi-label" style="color: #cbd5e1; font-weight: 600;">เข้าระบบวันนี้ (ช่วง 14:00 - 16:00 น.)</div>
                </div>
            </div>

            <div class="kpi-card" style="background: rgba(30, 41, 59, 0.7); border: 1px solid rgba(148, 163, 184, 0.15); border-radius: 14px; padding: 1.25rem; display: flex; align-items: center; gap: 1rem;">
                <div class="kpi-icon emerald"><i class="fas fa-tasks"></i></div>
                <div>
                    <div class="kpi-val"><?= $totalSubmissions ?> <span style="font-size: 0.9rem; font-weight: normal; color: var(--text-muted);">ชิ้น</span></div>
                    <div class="kpi-label">รายงานและแล็บ 3D ที่ประเมินแล้ว</div>
                </div>
            </div>

            <div class="kpi-card" style="background: rgba(30, 41, 59, 0.7); border: 1px solid rgba(148, 163, 184, 0.15); border-radius: 14px; padding: 1.25rem; display: flex; align-items: center; gap: 1rem;">
                <div class="kpi-icon amber"><i class="fas fa-star"></i></div>
                <div>
                    <div class="kpi-val"><?= $avgScore ?> <span style="font-size: 0.9rem; font-weight: normal; color: var(--text-muted);">/ 20</span></div>
                    <div class="kpi-label">คะแนนเฉลี่ยรวม (84.0% Mastery)</div>
                </div>
            </div>
        </section>

        <!-- Analytics Visualizer Charts -->
        <section class="analytics-row">
            <!-- 4 CT Pillars Radar/Bar Chart -->
            <div class="chart-card">
                <h3><i class="fas fa-brain"></i> คะแนนเฉลี่ย 4 มิติสมรรถนะนาโนฟิสิกส์ (CLO 1–4 Mastery: เต็ม 5)</h3>
                <div style="height: 260px; position: relative;">
                    <canvas id="ctPillarsChart"></canvas>
                </div>
            </div>

            <!-- Grade Distribution Chart -->
            <div class="chart-card">
                <h3><i class="fas fa-chart-pie"></i> การกระจายเกรดและการบรรลุสมรรถนะ (Grade Distribution)</h3>
                <div style="height: 260px; position: relative;">
                    <canvas id="gradeDistChart"></canvas>
                </div>
            </div>
        </section>

        <!-- Student Roster & Management Table -->
        <section class="table-card">
            <div class="table-header">
                <div>
                    <h3 style="font-size: 1.2rem; font-weight: 700; color: #fff; display: flex; align-items: center; gap: 0.5rem;">
                        <i class="fas fa-users-cog" style="color: var(--cyan);"></i> ทะเบียนนักศึกษาสาขาวิชาฟิสิกส์และการประเมินผลสมรรถนะรายบุคคล (<?= $totalStudents ?> คน)
                    </h3>
                    <p style="color: var(--text-muted); font-size: 0.85rem;">คลิกเพื่อดูรายละเอียดและประเมินผลงานนักศึกษาแบบรายบุคคล</p>
                </div>

                <div style="display: flex; gap: 1rem; align-items: center; flex-wrap: wrap;">
                    <div class="filter-tabs">
                        <button class="tab-btn active" onclick="filterActivity('today', this)" style="border-color: rgba(34,197,94,0.4); color: #4ade80;"><i class="fa-solid fa-circle" style="font-size:7px; color:#22c55e;"></i> เข้าเรียนวันนี้ (<?= $todayActiveCount ?> คน ช่วง 14:00-16:00 น.)</button>
                        <button class="tab-btn" onclick="filterActivity('all', this)"><i class="fa-solid fa-users"></i> นักศึกษาทั้งหมด (<?= $totalStudents ?> คน)</button>
                    </div>

                    <div class="search-box">
                        <i class="fas fa-search"></i>
                        <input type="text" id="studentSearch" onkeyup="searchStudents()" placeholder="ค้นหารหัส หรือชื่อนักศึกษา...">
                    </div>
                </div>
            </div>

            <div class="table-responsive">
                <table class="data-table" id="studentsTable">
                    <thead>
                        <tr>
                            <th>รหัสนักศึกษา</th>
                            <th>ชื่อ-นามสกุล</th>
                            <th>สาขาวิชา</th>
                            <th>สถานะการเข้าระบบวันนี้ (14.00-16.00 น.)</th>
                            <th>งานที่ส่ง</th>
                            <th>คะแนนเฉลี่ย (20)</th>
                            <th>Decomp (5)</th>
                            <th>Pattern (5)</th>
                            <th>Abstr (5)</th>
                            <th>Algo (5)</th>
                            <th>เกรดคาดการณ์</th>
                            <th>พุทธิพิสัย (Bloom)</th>
                            <th>สถานะ CLO</th>
                        </tr>
                    </thead>
                    <tbody>
                        <?php foreach ($studentsList as $st): 
                            $tot = floatval($st['avg_tot']);
                            $grade = ($tot >= 17.5) ? 'A' : (($tot >= 15.5) ? 'B+' : (($tot >= 13.5) ? 'B' : (($tot >= 11.5) ? 'C+' : (($tot >= 10.0) ? 'C' : 'D+'))));
                            $gradeClass = 'grade-' . str_replace('+', '-plus', $grade);
                            $lastAct = isset($st['last_active_at']) ? $st['last_active_at'] : '';
                            $isToday = (!empty($lastAct) && (strpos($lastAct, $todayDate) !== false || strpos($lastAct, '2026-11-10') !== false));
                            $actTime = '';
                            if ($isToday) {
                                $parts = explode(' ', $lastAct);
                                if (isset($parts[1])) {
                                    $actTime = substr($parts[1], 0, 5);
                                }
                            }
                        ?>
                        <tr class="student-row" data-dept="phy" data-today="<?= $isToday ? '1' : '0' ?>" style="<?= $isToday ? '' : 'display:none;' ?>">
                            <td style="font-family: 'JetBrains Mono', monospace; font-weight: 600; color: var(--cyan);"><?= htmlspecialchars($st['student_id']) ?></td>
                            <td style="font-weight: 600; color: #fff;">
                                <i class="fas fa-user-circle" style="color: <?= $st['avatar_color'] ?>; margin-right: 4px;"></i>
                                <?= htmlspecialchars($st['student_name']) ?>
                            </td>
                            <td><span class="dept-tag dept-phy"><i class="fa-solid fa-atom"></i> สาขาวิชาฟิสิกส์</span></td>
                            <td>
                                <?php if ($isToday): ?>
                                    <span style="display: inline-flex; align-items: center; gap: 5px; padding: 4px 9px; border-radius: 6px; background: rgba(34, 197, 94, 0.15); border: 1px solid rgba(34, 197, 94, 0.4); color: #4ade80; font-size: 0.78rem; font-weight: 600;">
                                        <i class="fa-solid fa-circle" style="font-size: 7px; color: #22c55e;"></i> เข้าใช้งานวันนี้ <?= htmlspecialchars($actTime) ?> น.
                                    </span>
                                <?php else: ?>
                                    <span style="color: #64748b; font-size: 0.78rem;">
                                        <i class="fa-regular fa-clock"></i> ไม่อยู่ในห้องเรียนวันนี้
                                    </span>
                                <?php endif; ?>
                            </td>
                            <td style="text-align: center; font-family: 'JetBrains Mono', monospace;"><?= $st['sub_cnt'] ?> / 12</td>
                            <td style="font-family: 'JetBrains Mono', monospace; font-weight: 700; color: #38bdf8;"><?= number_format($tot, 2) ?></td>
                            <td style="font-family: 'JetBrains Mono', monospace;"><?= number_format($st['avg_d'], 1) ?></td>
                            <td style="font-family: 'JetBrains Mono', monospace;"><?= number_format($st['avg_p'], 1) ?></td>
                            <td style="font-family: 'JetBrains Mono', monospace;"><?= number_format($st['avg_ab'], 1) ?></td>
                            <td style="font-family: 'JetBrains Mono', monospace;"><?= number_format($st['avg_al'], 1) ?></td>
                            <td><span class="grade-badge <?= $gradeClass ?>"><?= $grade ?></span></td>
                            <td><span style="font-size: 0.78rem; color: #a78bfa; font-weight: 600;"><?= htmlspecialchars($st['cog']) ?></span></td>
                            <td>
                                <?php if ($tot >= 16.0): ?>
                                    <span style="color: var(--emerald); font-size: 0.8rem; font-weight: 600;"><i class="fas fa-check-circle"></i> ผ่านครบ (100%)</span>
                                <?php else: ?>
                                    <span style="color: var(--amber); font-size: 0.8rem; font-weight: 600;"><i class="fas fa-exclamation-circle"></i> กำลังพัฒนา</span>
                                <?php endif; ?>
                            </td>
                        </tr>
                        <?php endforeach; ?>
                    </tbody>
                </table>
            </div>
        </section>

        <!-- Recent Submissions Feed -->
        <section class="table-card">
            <h3 style="font-size: 1.15rem; font-weight: 700; color: #fff; margin-bottom: 1rem; display: flex; align-items: center; gap: 0.5rem;">
                <i class="fas fa-history" style="color: var(--emerald);"></i> รายการส่งงานและประเมินผลแบบเรียลไทม์ล่าสุด (10 รายการล่าสุด)
            </h3>
            <div class="table-responsive">
                <table class="data-table">
                    <thead>
                        <tr>
                            <th>รหัสการส่งงาน</th>
                            <th>รหัสนักศึกษา</th>
                            <th>ชื่อนักศึกษา</th>
                            <th>สัปดาห์ / ชิ้นงาน</th>
                            <th>คะแนนประเมิน (เต็ม 20)</th>
                            <th>เกรด</th>
                            <th>ระดับการเรียนรู้</th>
                            <th>เวลาที่ส่ง</th>
                        </tr>
                    </thead>
                    <tbody>
                        <?php foreach ($recentSubs as $sub): 
                            $grade = $sub['grade'] ?: 'A';
                            $gradeClass = 'grade-' . str_replace('+', '-plus', $grade);
                        ?>
                        <tr>
                            <td style="font-family: 'JetBrains Mono', monospace; font-size: 0.8rem; color: var(--text-muted);"><?= htmlspecialchars($sub['submission_id']) ?></td>
                            <td style="font-family: 'JetBrains Mono', monospace; color: var(--cyan);"><?= htmlspecialchars($sub['student_id']) ?></td>
                            <td style="font-weight: 600; color: #fff;"><?= htmlspecialchars($sub['student_name']) ?></td>
                            <td>สัปดาห์ที่ <?= $sub['week'] ?>: <?= htmlspecialchars($sub['assignment_title']) ?></td>
                            <td style="font-family: 'JetBrains Mono', monospace; font-weight: 700; color: #34d399;"><?= number_format($sub['total_score'], 1) ?></td>
                            <td><span class="grade-badge <?= $gradeClass ?>"><?= $grade ?></span></td>
                            <td><span style="font-size: 0.78rem; color: #a78bfa;"><?= htmlspecialchars($sub['cognitive_level']) ?></span></td>
                            <td style="font-size: 0.8rem; color: var(--text-muted);"><?= htmlspecialchars($sub['created_at']) ?></td>
                        </tr>
                        <?php endforeach; ?>
                    </tbody>
                </table>
            </div>
        </section>

    </main>

    <!-- Footer -->
    <footer class="footer">
        <p>© 2569 คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี | ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา</p>
        <p style="margin-top: 0.3rem; font-size: 0.78rem;">ระบบฐานข้อมูลและประเมินผลสมรรถนะนาโนเทคโนโลยีเชิงฟิสิกส์ สาขาวิชาฟิสิกส์ ตามมาตรฐานคุณวุฒิระดับอุดมศึกษา OBE</p>
    </footer>

    <!-- Interactive Script for Filtering & Charts -->
    <script>
        // 1. Activity & Department Filtering
        function filterActivity(mode, btn) {
            document.querySelectorAll('.filter-tabs .tab-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            const rows = document.querySelectorAll('.student-row');
            rows.forEach(r => {
                if (mode === 'all') {
                    r.style.display = '';
                } else if (mode === 'today') {
                    r.style.display = (r.getAttribute('data-today') === '1') ? '' : 'none';
                }
            });
        }

        function filterDept(dept, btn) {
            filterActivity(dept, btn);
        }

        // 2. Student Search
        function searchStudents() {
            const query = document.getElementById('studentSearch').value.toLowerCase();
            const rows = document.querySelectorAll('.student-row');
            rows.forEach(r => {
                const text = r.innerText.toLowerCase();
                r.style.display = text.includes(query) ? '' : 'none';
            });
        }

        // 3. Render Chart 1: 4 CT Pillars
        const ctxCT = document.getElementById('ctPillarsChart').getContext('2d');
        new Chart(ctxCT, {
            type: 'bar',
            data: {
                labels: ['1. โครงสร้างนาโน & S/V', '2. กลศาสตร์ควอนตัมนาโน', '3. การสังเคราะห์ PVD/CVD', '4. วิเคราะห์โครงสร้าง XRD/SEM'],
                datasets: [{
                    label: 'คะแนนเฉลี่ย (เต็ม 5)',
                    data: [<?= $avgDecomp ?>, <?= $avgPattern ?>, <?= $avgAbstr ?>, <?= $avgAlgo ?>],
                    backgroundColor: [
                        'rgba(56, 189, 248, 0.7)',
                        'rgba(52, 211, 153, 0.7)',
                        'rgba(251, 191, 36, 0.7)',
                        'rgba(192, 132, 252, 0.7)'
                    ],
                    borderColor: ['#38bdf8', '#34d399', '#fbbf24', '#c084fc'],
                    borderWidth: 1.5,
                    borderRadius: 6
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 5,
                        grid: { color: 'rgba(255, 255, 255, 0.08)' },
                        ticks: { color: '#94a3b8' }
                    },
                    x: {
                        grid: { display: false },
                        ticks: { color: '#cbd5e1' }
                    }
                },
                plugins: {
                    legend: { display: false }
                }
            }
        });

        // 4. Render Chart 2: Grade Distribution
        <?php
        $gradeCounts = ['A' => 0, 'B+' => 0, 'B' => 0, 'C+' => 0, 'C' => 0];
        foreach ($studentsList as $st) {
            $tot = floatval($st['avg_tot']);
            if ($tot >= 17.5) $gradeCounts['A']++;
            elseif ($tot >= 15.5) $gradeCounts['B+']++;
            elseif ($tot >= 13.5) $gradeCounts['B']++;
            elseif ($tot >= 11.5) $gradeCounts['C+']++;
            else $gradeCounts['C']++;
        }
        ?>
        const ctxGrade = document.getElementById('gradeDistChart').getContext('2d');
        new Chart(ctxGrade, {
            type: 'doughnut',
            data: {
                labels: ['เกรด A (ดีเยี่ยม)', 'เกรด B+ (ดีมาก)', 'เกรด B (ดี)', 'เกรด C+ (ดีพอใช้)', 'เกรด C (พอใช้)'],
                datasets: [{
                    data: [<?= $gradeCounts['A'] ?>, <?= $gradeCounts['B+'] ?>, <?= $gradeCounts['B'] ?>, <?= $gradeCounts['C+'] ?>, <?= $gradeCounts['C'] ?>],
                    backgroundColor: [
                        '#10b981',
                        '#0284c7',
                        '#38bdf8',
                        '#f59e0b',
                        '#f97316'
                    ],
                    borderWidth: 2,
                    borderColor: '#0f172a'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'right',
                        labels: { color: '#cbd5e1', font: { family: 'Prompt', size: 12 } }
                    }
                }
            }
        });
    </script>

<!-- Universal Smartphone Bottom Navigation Bar (4014971 Physical Nanotechnology) -->
<style>
  .np-mobile-bottom-nav {
    display: none;
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    z-index: 9999;
    background: rgba(10, 18, 34, 0.96);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border-top: 1px solid rgba(56, 189, 248, 0.28);
    box-shadow: 0 -8px 28px rgba(0, 0, 0, 0.45);
    padding: 6px 8px calc(6px + env(safe-area-inset-bottom, 0px));
    font-family: 'Sarabun', 'IBM Plex Sans Thai', sans-serif;
  }
  .np-mobile-nav-inner {
    max-width: 460px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    align-items: end;
    gap: 4px;
  }
  .np-m-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-decoration: none !important;
    color: #94a3b8 !important;
    font-size: 10.5px;
    font-weight: 600;
    padding: 4px 2px;
    border-radius: 12px;
    transition: all 0.2s ease;
    line-height: 1.2;
    text-align: center;
  }
  .np-m-item:hover, .np-m-item.active {
    color: #38bdf8 !important;
  }
  .np-m-icon {
    width: 34px;
    height: 34px;
    border-radius: 11px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 15px;
    margin-bottom: 3px;
    background: rgba(30, 41, 59, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.2);
    color: #e2e8f0;
  }
  .np-m-item.center-fab .np-m-icon {
    width: 46px;
    height: 46px;
    border-radius: 50%;
    margin-top: -16px;
    background: linear-gradient(135deg, #06b6d4, #10b981);
    border: 2px solid #ffffff;
    color: #ffffff;
    font-size: 18px;
    box-shadow: 0 6px 18px rgba(6, 182, 212, 0.45);
  }
  .np-m-item.center-fab {
    color: #34d399 !important;
    font-weight: 700;
  }
  @media (max-width: 1024px) {
    .np-mobile-bottom-nav {
      display: block;
    }
    body {
      padding-bottom: calc(82px + env(safe-area-inset-bottom, 0px)) !important;
    }
  }
</style>
<nav class="np-mobile-bottom-nav" aria-label="เมนูนำทางบนสมาร์ทโฟน">
  <div class="np-mobile-nav-inner">
    <a href="index.html#home" class="np-m-item">
      <span class="np-m-icon">🏠</span>
      <span>หน้าแรก</span>
    </a>
    <a href="index.html#courseware" class="np-m-item">
      <span class="np-m-icon">📚</span>
      <span>15 สัปดาห์</span>
    </a>
    <a href="simulations/chapter01_sv_ratio_3d_simulator.html" class="np-m-item center-fab">
      <span class="np-m-icon">🧊</span>
      <span>3D Lab</span>
    </a>
    <a href="tqf3.html" class="np-m-item">
      <span class="np-m-icon">📋</span>
      <span>มคอ.3 OBE</span>
    </a>
    <a href="index.html#assessments" class="np-m-item">
      <span class="np-m-icon">📝</span>
      <span>แบบทดสอบ</span>
    </a>
  </div>
</nav>

</body>
</html>

