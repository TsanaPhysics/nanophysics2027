<?php
/**
 * ชุดทดสอบระบบฐานข้อมูลของรายวิชา 4014971 (ทดสอบบนสำเนา ไม่แตะฐานข้อมูลจริง)
 * ใช้:  php tests/db_test.php
 *       php tests/db_test.php --mysql 127.0.0.1 user pass     (ทดสอบ schema_mysql.sql บน MySQL/MariaDB ฐานข้อมูลชั่วคราว)
 * ผู้จัดทำ: ชีวะ ทัศนา สาขาวิชาดิจิทัลการเกษตรและสิ่งแวดล้อม คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
 */
if (PHP_SAPI !== 'cli') { http_response_code(403); exit('CLI only'); }
$ROOT = dirname(__DIR__);
$pass = 0; $fail = 0; $warn = 0;
function t($name, $ok, $detail = '') { global $pass, $fail; $ok ? $pass++ : $fail++; printf("%s  %-58s %s\n", $ok ? 'PASS' : 'FAIL', $name, $detail); }
function w($name, $detail) { global $warn; $warn++; printf("WARN  %-58s %s\n", $name, $detail); }
function h($s) { echo "\n== $s ==\n"; }
function pdo_sqlite($f) { $d = new PDO('sqlite:' . $f, null, null, array(PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC, PDO::ATTR_TIMEOUT => 10)); $d->exec('PRAGMA foreign_keys = ON'); return $d; }
function schema_tables($sql) { preg_match_all('/CREATE TABLE IF NOT EXISTS\s+`?(\w+)`?\s*\((.*?)\n\);/s', $sql, $m, PREG_SET_ORDER); $out = array();
    foreach ($m as $t) { $cols = array(); foreach (preg_split('/,\s*\n/', $t[2]) as $line) { $line = trim($line); if (preg_match('/^`?(\w+)`?\s+[A-Z]/', $line, $c) && !preg_match('/^(PRIMARY|FOREIGN|UNIQUE|KEY|INDEX|CONSTRAINT)\b/i', $line)) $cols[] = $c[1]; } $out[$t[1]] = $cols; } return $out; }

$src = $ROOT . '/database/course_database.sqlite3';
$tmp = sys_get_temp_dir() . '/nano_dbtest_' . getmypid() . '.sqlite3';
h('A. ความสมบูรณ์ของฐานข้อมูลจริง (อ่านจากสำเนา)');
if (!file_exists($src)) { w('ไม่พบ database/course_database.sqlite3', 'ข้ามส่วน A'); } else {
    copy($src, $tmp); $db = pdo_sqlite($tmp);
    $ic = $db->query('PRAGMA integrity_check')->fetchColumn(); t('PRAGMA integrity_check', $ic === 'ok', $ic);
    $fk = $db->query('PRAGMA foreign_key_check')->fetchAll(); t('PRAGMA foreign_key_check (ไม่มีแถวกำพร้า)', count($fk) === 0, count($fk) . ' แถว');
    $jm = $db->query('PRAGMA journal_mode')->fetchColumn(); t('journal_mode', in_array($jm, array('wal', 'delete')), $jm);
    $tables = $db->query("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")->fetchAll(PDO::FETCH_COLUMN);
    foreach ($tables as $tb) printf("      ตาราง %-22s %6d แถว\n", $tb, $db->query("SELECT COUNT(*) FROM \"$tb\"")->fetchColumn());
    // ข้อมูลไม่สอดคล้อง
    if (in_array('evaluations', $tables) && in_array('submissions', $tables)) {
        $orph = $db->query('SELECT COUNT(*) FROM submissions s LEFT JOIN evaluations e ON s.submission_id = e.submission_id WHERE e.submission_id IS NULL')->fetchColumn();
        $orph ? w('งานที่ส่งแต่ไม่มีผลประเมิน', "$orph รายการ") : t('งานที่ส่งทุกชิ้นมีผลประเมิน', true);
        $bad = $db->query('SELECT COUNT(*) FROM evaluations WHERE total_score < 0 OR total_score > max_score')->fetchColumn(); t('คะแนนอยู่ในช่วง 0..max_score', $bad == 0, "$bad แถวผิดช่วง");
    }
    if (in_array('students', $tables)) {
        $dup = $db->query('SELECT COUNT(*) FROM (SELECT LOWER(email) e, COUNT(*) c FROM students WHERE email IS NOT NULL AND email <> \'\' GROUP BY LOWER(email) HAVING c > 1)')->fetchColumn();
        $dup ? w('อีเมลนักศึกษาซ้ำ', "$dup อีเมล") : t('อีเมลนักศึกษาไม่ซ้ำ', true);
        $cols = array_column($db->query('PRAGMA table_info(students)')->fetchAll(), 'name');
        if (in_array('password_hash', $cols)) { $plain = $db->query("SELECT COUNT(*) FROM students WHERE password_hash IS NOT NULL AND password_hash <> '' AND password_hash NOT LIKE '$2%'")->fetchColumn(); t('รหัสผ่านใน students เป็นแฮช bcrypt/argon', $plain == 0, "$plain แถวไม่ใช่แฮช"); }
    }
    $db = null; @unlink($tmp);
}

h('B. โครงสร้างตารางตรงกับ schema_sqlite.sql');
$schemaSql = file_get_contents($ROOT . '/database/schema_sqlite.sql'); $expect = schema_tables($schemaSql);
t('อ่าน schema_sqlite.sql', count($expect) >= 4, implode(', ', array_keys($expect)));
if (file_exists($src)) {
    copy($src, $tmp); $db = pdo_sqlite($tmp);   // ใช้สำเนา ไม่เปิดไฟล์จริง
    foreach ($expect as $tb => $cols) {
        $have = array_column($db->query("PRAGMA table_info(\"$tb\")")->fetchAll(), 'name');
        $miss = array_diff($cols, $have);
        if (!$have) w("ตาราง $tb", 'ไม่มีในฐานข้อมูลจริง (จะสร้างเมื่อเรียก init_db.php)');
        else t("ตาราง $tb มีคอลัมน์ครบ", !$miss, $miss ? 'ขาด: ' . implode(',', $miss) : count($have) . ' คอลัมน์');
    }
    $db = null; @unlink($tmp);
}

h('C. สร้างฐานข้อมูลใหม่จาก schema (ฐานข้อมูลว่าง)');
$mem = pdo_sqlite(':memory:');
try { $mem->exec($schemaSql); t('รัน schema_sqlite.sql บนฐานข้อมูลว่าง', true); } catch (Exception $e) { t('รัน schema_sqlite.sql บนฐานข้อมูลว่าง', false, $e->getMessage()); }
$labDDL = "CREATE TABLE IF NOT EXISTS lab_results (result_id VARCHAR(40) PRIMARY KEY, student_id VARCHAR(20) NOT NULL, student_name VARCHAR(120) NOT NULL, section VARCHAR(80), lab_id VARCHAR(60) NOT NULL, lab_title VARCHAR(255), week INTEGER, clo VARCHAR(20), n_rows INTEGER DEFAULT 0, score_data REAL DEFAULT 0, score_analysis REAL DEFAULT 0, score_conclusion REAL DEFAULT 0, score_total REAL DEFAULT 0, instructor_score REAL, instructor_note TEXT, payload_json MEDIUMTEXT, client_ip VARCHAR(64), created_at VARCHAR(32) NOT NULL)";
$mem->exec($labDDL); $mem->exec('CREATE INDEX IF NOT EXISTS idx_lab_results_sid ON lab_results (student_id)'); $mem->exec('CREATE INDEX IF NOT EXISTS idx_lab_results_lab ON lab_results (lab_id, created_at)');
t('สร้างตาราง lab_results + ดัชนี', true);

h('D. CRUD ข้อจำกัด และธุรกรรม');
try {
    $mem->exec("INSERT INTO assignments (week, title, module_name) VALUES (1, 'ทดสอบ', 'ทดสอบ')");
    $mem->prepare('INSERT INTO students (student_id, student_name, email) VALUES (?,?,?)')->execute(array('9999900001', 'ทดสอบ ระบบ', 't@example.ac.th'));
    $mem->prepare('INSERT INTO submissions (submission_id, student_id, student_name, week, assignment_title) VALUES (?,?,?,?,?)')->execute(array('S1', '9999900001', 'ทดสอบ ระบบ', 1, 'ทดสอบ'));
    $mem->prepare('INSERT INTO evaluations (submission_id, score_decomp, score_pattern, score_abstr, score_algo, total_score, grade, cognitive_level) VALUES (?,?,?,?,?,?,?,?)')->execute(array('S1', 4, 4, 4, 4, 16, 'B+', 'Analyzing'));
    t('INSERT นักศึกษา/งาน/ผลประเมิน', true);
    $r = $mem->query("SELECT s.student_name, e.total_score FROM submissions s JOIN evaluations e USING (submission_id) WHERE s.submission_id='S1'")->fetch();
    t('SELECT + JOIN อ่านกลับถูกต้อง (UTF-8 ไทย)', $r && $r['student_name'] === 'ทดสอบ ระบบ' && (float)$r['total_score'] === 16.0);
    $mem->exec("UPDATE evaluations SET total_score = 17 WHERE submission_id='S1'"); t('UPDATE', (float)$mem->query("SELECT total_score FROM evaluations WHERE submission_id='S1'")->fetchColumn() === 17.0);
    $fkok = false; try { $mem->prepare('INSERT INTO submissions (submission_id, student_id, student_name, week, assignment_title) VALUES (?,?,?,?,?)')->execute(array('S2', 'NO_SUCH', 'x', 1, 'x')); } catch (Exception $e) { $fkok = true; }
    t('FOREIGN KEY ปฏิเสธนักศึกษาที่ไม่มีอยู่', $fkok);
    $uq = false; try { $mem->prepare('INSERT INTO evaluations (submission_id, score_decomp, score_pattern, score_abstr, score_algo, total_score, grade, cognitive_level) VALUES (?,?,?,?,?,?,?,?)')->execute(array('S1', 1, 1, 1, 1, 4, 'D', 'x')); } catch (Exception $e) { $uq = true; }
    t('UNIQUE ผลประเมินหนึ่งรายการต่อหนึ่งงาน', $uq);
    $mem->beginTransaction(); $mem->exec("DELETE FROM evaluations"); $mem->rollBack();
    t('ROLLBACK คืนข้อมูลเดิม', (int)$mem->query('SELECT COUNT(*) FROM evaluations')->fetchColumn() === 1);
    $mem->exec("DELETE FROM students WHERE student_id='9999900001'");
    t('ON DELETE CASCADE ลบงานและผลประเมินที่ผูกกัน', (int)$mem->query('SELECT COUNT(*) FROM submissions')->fetchColumn() === 0 && (int)$mem->query('SELECT COUNT(*) FROM evaluations')->fetchColumn() === 0);
} catch (Exception $e) { t('CRUD', false, $e->getMessage()); }

h('E. ป้องกัน SQL injection (prepared statements)');
$evil = "x'); DROP TABLE lab_results; --";
$st = $mem->prepare('INSERT INTO lab_results (result_id, student_id, student_name, lab_id, created_at) VALUES (?,?,?,?,?)');
$st->execute(array('INJ1', '9999900001', $evil, 'lab01_sv_ratio', date('c')));
t('ข้อความอันตรายถูกเก็บเป็นข้อความธรรมดา', $mem->query("SELECT student_name FROM lab_results WHERE result_id='INJ1'")->fetchColumn() === $evil);
t('ตาราง lab_results ยังอยู่', (int)$mem->query("SELECT COUNT(*) FROM sqlite_master WHERE name='lab_results'")->fetchColumn() === 1);
$st = $mem->prepare('SELECT COUNT(*) FROM lab_results WHERE student_id = ?'); $st->execute(array("' OR '1'='1"));
t("เงื่อนไข ' OR '1'='1 ไม่คืนข้อมูลทั้งหมด", (int)$st->fetchColumn() === 0);

h('F. ประสิทธิภาพและดัชนี');
$t0 = microtime(true); $mem->beginTransaction();
$st = $mem->prepare('INSERT INTO lab_results (result_id, student_id, student_name, lab_id, score_total, payload_json, created_at) VALUES (?,?,?,?,?,?,?)');
for ($i = 0; $i < 5000; $i++) $st->execute(array("P$i", sprintf('66%08d', $i % 300), 'นักศึกษา ' . $i, 'lab0' . ($i % 9 + 1), 50 + $i % 50, str_repeat('{"d":2.5},', 40), date('c', time() - $i * 60)));
$mem->commit(); $ins = microtime(true) - $t0;
t('INSERT 5,000 แถวในธุรกรรมเดียว', $ins < 5, sprintf('%.2f s', $ins));
$t0 = microtime(true); $st = $mem->prepare('SELECT * FROM lab_results WHERE student_id = ? ORDER BY created_at DESC'); for ($i = 0; $i < 300; $i++) { $st->execute(array(sprintf('66%08d', $i))); $st->fetchAll(); }
$q = microtime(true) - $t0; t('ค้นผลรายนักศึกษา 300 ครั้ง', $q < 2, sprintf('%.3f s', $q));
$plan = implode(' ', array_column($mem->query("EXPLAIN QUERY PLAN SELECT * FROM lab_results WHERE student_id = '6600000001'")->fetchAll(), 'detail'));
t('คิวรีรายนักศึกษาใช้ดัชนี', stripos($plan, 'idx_lab_results_sid') !== false, $plan);

h('G. เขียนพร้อมกันหลายโปรเซส (WAL + busy timeout)');
$cf = sys_get_temp_dir() . '/nano_conc_' . getmypid() . '.sqlite3'; @unlink($cf);
$c = pdo_sqlite($cf); $c->exec('PRAGMA journal_mode = WAL'); $c->exec($labDDL); $c = null;
$code = '$d=new PDO("sqlite:' . $cf . '",null,null,[PDO::ATTR_ERRMODE=>PDO::ERRMODE_EXCEPTION,PDO::ATTR_TIMEOUT=>10]);$d->exec("PRAGMA busy_timeout=10000");$e=0;for($i=0;$i<60;$i++){try{$s=$d->prepare("INSERT INTO lab_results (result_id,student_id,student_name,lab_id,created_at) VALUES (?,?,?,?,?)");$s->execute([getmypid()."-".$i,"1","x","lab01_sv_ratio",date("c")]);}catch(Exception $x){$e++;}}echo $e;';
$procs = array(); for ($p = 0; $p < 8; $p++) $procs[] = proc_open(array(PHP_BINARY, '-r', $code), array(1 => array('pipe', 'w'), 2 => array('pipe', 'w')), $pipes[$p]);
$errs = 0; foreach ($procs as $p => $pr) { $errs += (int)stream_get_contents($pipes[$p][1]); proc_close($pr); }
$n = (int)pdo_sqlite($cf)->query('SELECT COUNT(*) FROM lab_results')->fetchColumn();
t('8 โปรเซส × 60 แถว เขียนครบไม่มี database is locked', $n === 480 && $errs === 0, "$n/480 แถว, ล้มเหลว $errs");
@unlink($cf); @unlink($cf . '-wal'); @unlink($cf . '-shm');

h('H. การตั้งค่าการเชื่อมต่อใน database/db.php');
$dbphp = file_get_contents($ROOT . '/database/db.php');
t('เปิด foreign_keys', strpos($dbphp, 'foreign_keys = ON') !== false);
t('ตั้ง busy timeout ป้องกัน database is locked', stripos($dbphp, 'busy_timeout') !== false || strpos($dbphp, 'ATTR_TIMEOUT') !== false);
preg_match("/mysqlPass\s*=\s*'([^']*)'/", $dbphp, $mp); if (isset($mp[1]) && $mp[1] === '') w('MySQL ใช้ผู้ใช้ root ไม่มีรหัสผ่าน', 'ใช้ได้เฉพาะ XAMPP ในเครื่อง ห้ามใช้บนเซิร์ฟเวอร์จริง');

if (($k = array_search('--mysql', $argv)) !== false) {
    h('I. MySQL/MariaDB: schema_mysql.sql บนฐานข้อมูลชั่วคราว');
    list($hst, $usr, $pwd) = array($argv[$k + 1], $argv[$k + 2], $argv[$k + 3]);
    try {
        $my = new PDO("mysql:host=$hst;charset=utf8mb4", $usr, $pwd, array(PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION));
        $tmpdb = 'nano_test_' . getmypid();
        $sql = preg_replace('/rbru_nanophysics2027_db/', $tmpdb, file_get_contents($ROOT . '/database/schema_mysql.sql'));
        foreach (array_filter(array_map('trim', preg_split('/;\s*\n/', preg_replace('/^--.*$/m', '', $sql)))) as $stmt) $my->exec($stmt);
        t('รัน schema_mysql.sql', true, $tmpdb);
        $my->exec("USE `$tmpdb`"); $my->exec($labDDL); t('สร้าง lab_results บน MySQL (DDL เดียวกับ SQLite)', true);
        $my->exec("INSERT INTO assignments (week, title, module_name) VALUES (1,'ทดสอบ','ทดสอบ')");
        $my->prepare('INSERT INTO students (student_id, student_name, email) VALUES (?,?,?)')->execute(array('9999900001', 'ทดสอบ ภาษาไทย', 't@example.ac.th'));
        t('UTF-8 ภาษาไทยบน utf8mb4', $my->query("SELECT student_name FROM students WHERE student_id='9999900001'")->fetchColumn() === 'ทดสอบ ภาษาไทย');
        $fk = false; try { $my->exec("INSERT INTO submissions (submission_id, student_id, student_name, week, assignment_title) VALUES ('S9','NOPE','x',1,'x')"); } catch (Exception $e) { $fk = true; }
        t('FOREIGN KEY บน InnoDB', $fk);
        $my->exec("DROP DATABASE `$tmpdb`"); t('ลบฐานข้อมูลชั่วคราว', true);
    } catch (Exception $e) { t('MySQL', false, $e->getMessage()); }
}
printf("\nสรุป: ผ่าน %d • ไม่ผ่าน %d • ข้อควรระวัง %d\n", $pass, $fail, $warn);
exit($fail ? 1 : 0);
