<?php
/**
 * NanoLab 3D — แกนกลางฝั่งเซิร์ฟเวอร์
 * - พารามิเตอร์ตัวอย่างไม่ทราบค่าประจำตัวนักศึกษา (HMAC จากรหัสนักศึกษา + กุญแจลับของเซิร์ฟเวอร์)
 * - การให้คะแนนอย่างเป็นทางการ (คำนวณค่าอ้างอิงด้วยแบบจำลองฟิสิกส์เดียวกับฝั่งเบราว์เซอร์)
 * - CSRF token, ตำแหน่งไฟล์ข้อมูลส่วนบุคคล (รองรับการย้ายออกนอก web root), xAPI
 * รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ มหาวิทยาลัยราชภัฏรำไพพรรณี
 * ผู้จัดทำ: ชีวะ ทัศนา สาขาวิชาดิจิทัลการเกษตรและสิ่งแวดล้อม คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
 */
require_once __DIR__ . '/security.php';
nano_boot(true);
date_default_timezone_set('Asia/Bangkok');

const NANO_LABS = array(
    'lab01_sv_ratio' => 1, 'lab02_quantum_dot' => 3, 'lab03_lspr' => 5, 'lab04_sputtering' => 7,
    'lab05_xrd' => 9, 'lab06_afm' => 10, 'lab07_lotus_contact_angle' => 12,
    'lab08_stm_tunneling' => 2, 'lab09_superparamagnetism' => 6, 'lab10_dssc_photocatalysis' => 11,
    'lab11_zno_plant_growth' => 13, 'lab12_tmo_magnetism' => 6
);
const NANO_KB = 1.380649e-23;
const NANO_MUB = 9.2740100783e-24;

/* ---------------- ตำแหน่งไฟล์ส่วนบุคคล ----------------
 * ถ้ามีโฟลเดอร์ ../nanophysics_private (อยู่นอก web root ระดับเดียวกับโฟลเดอร์รายวิชา) ระบบจะใช้โฟลเดอร์นั้นอัตโนมัติ
 * ไม่มีก็ใช้ data/ ตามเดิม (ป้องกันด้วย data/.htaccess) */
function nano_private_dir() {
    $out = dirname(__DIR__, 2) . '/nanophysics_private';
    return (is_dir($out) && is_writable($out)) ? $out : dirname(__DIR__) . '/data';
}
function nano_private_file($name) {
    $p = nano_private_dir() . '/' . $name;
    $legacy = dirname(__DIR__) . '/data/' . $name;
    return (file_exists($p) || !file_exists($legacy)) ? $p : $legacy;
}

/* ---------------- กุญแจลับและตัวสุ่มประจำตัว ---------------- */
function nano_secret() {
    $f = dirname(__DIR__) . '/config/lab_secret.php';
    if (file_exists($f)) { $s = include $f; if (is_string($s) && strlen($s) >= 32) return $s; }
    $s = bin2hex(random_bytes(32));
    if (@file_put_contents($f, "<?php\n// กุญแจลับสำหรับสร้างตัวอย่างไม่ทราบค่าประจำตัวนักศึกษา ห้ามเผยแพร่ ห้ามเปลี่ยนระหว่างภาคเรียน\nreturn '" . $s . "';\n") === false) {
        // เขียนไฟล์ไม่ได้: ใช้ค่าคงที่ที่ได้จากเครื่องแม่ข่ายและตำแหน่งติดตั้ง เพื่อให้ค่าเดิมทุกครั้ง (ควรแก้สิทธิ์โฟลเดอร์ config/ ให้เขียนได้)
        return hash('sha256', php_uname('n') . '|' . __DIR__ . '|nanolab3d');
    }
    return $s;
}
function nano_u($sid, $lab, $k) {
    $h = hash_hmac('sha256', $sid . '|' . $lab . '|' . $k, nano_secret());
    return hexdec(substr($h, 0, 8)) / 4294967296.0;
}
function nano_params($lab, $sid) {
    switch ($lab) {
        case 'lab03_lspr': return array('nX' => round(1.36 + 0.07 * nano_u($sid, $lab, 'n'), 4));
        case 'lab05_xrd':
            $keys = array('Au', 'Ag', 'Cu', 'NaCl', 'Si');
            return array('unk' => array('ph' => $keys[(int)floor(nano_u($sid, $lab, 'ph') * 5)], 'D' => (int)round(8 + 30 * nano_u($sid, $lab, 'D'))));
        case 'lab06_afm': return array('RtB' => (int)round(15 + 20 * nano_u($sid, $lab, 'R')));
        case 'lab08_stm_tunneling': return array('phiX' => round(3.6 + 2.0 * nano_u($sid, $lab, 'phi'), 2));
        case 'lab09_superparamagnetism': return array('Dx' => round(7 + 8 * nano_u($sid, $lab, 'D'), 1));
    }
    return array();
}

/* ---------------- CSRF ---------------- */
function nano_csrf_token() {
    if (empty($_SESSION['nano_csrf'])) $_SESSION['nano_csrf'] = bin2hex(random_bytes(16));
    return $_SESSION['nano_csrf'];
}
function nano_csrf_ok() {
    $h = isset($_SERVER['HTTP_X_CSRF_TOKEN']) ? $_SERVER['HTTP_X_CSRF_TOKEN'] : '';
    return !empty($_SESSION['nano_csrf']) && is_string($h) && hash_equals($_SESSION['nano_csrf'], $h);
}

/* ---------------- xAPI (ปิดไว้เป็นค่าเริ่มต้น ตั้งค่าที่ config/xapi.json) ---------------- */
function nano_xapi_send($rec, $score) {
    $f = dirname(__DIR__) . '/config/xapi.json';
    if (!file_exists($f) || !function_exists('curl_init')) return 'skipped';
    $c = json_decode((string)file_get_contents($f), true);
    if (empty($c['enabled']) || empty($c['endpoint'])) return 'skipped';
    $base = rtrim(isset($c['activity_base']) ? $c['activity_base'] : 'https://chewa.rbru.ac.th/nanophysics/simulations/nanolab3d/', '/') . '/';
    $st = array(
        'actor' => array('objectType' => 'Agent', 'name' => $rec['student_name'], 'account' => array('homePage' => isset($c['account_home']) ? $c['account_home'] : 'https://www.rbru.ac.th', 'name' => $rec['student_id'])),
        'verb' => array('id' => 'http://adlnet.gov/expapi/verbs/completed', 'display' => array('en-US' => 'completed')),
        'object' => array('objectType' => 'Activity', 'id' => $base . $rec['lab_id'] . '.html', 'definition' => array('name' => array('th-TH' => $rec['lab_title']), 'type' => 'http://adlnet.gov/expapi/activities/simulation')),
        'result' => array('score' => array('raw' => $score['total'], 'min' => 0, 'max' => 100, 'scaled' => round($score['total'] / 100, 4)), 'completion' => true),
        'context' => array('platform' => 'NanoLab 3D', 'extensions' => array($base . 'course' => '4014971', $base . 'result_id' => $rec['result_id'])),
        'timestamp' => date('c')
    );
    $ch = curl_init(rtrim($c['endpoint'], '/') . '/statements');
    curl_setopt_array($ch, array(CURLOPT_POST => true, CURLOPT_POSTFIELDS => json_encode($st, JSON_UNESCAPED_UNICODE), CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 4,
        CURLOPT_HTTPHEADER => array('Content-Type: application/json', 'X-Experience-API-Version: 1.0.3'), CURLOPT_USERPWD => (isset($c['username']) ? $c['username'] : '') . ':' . (isset($c['password']) ? $c['password'] : '')));
    curl_exec($ch); $code = curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
    return 'http ' . $code;
}

/* ================= แบบจำลองฟิสิกส์ (ต้องตรงกับไฟล์ปฏิบัติการ) ================= */
function nano_linreg($xs, $ys) {
    $n = count($xs); if ($n < 2) return null;
    $sx = array_sum($xs); $sy = array_sum($ys); $sxx = 0; $sxy = 0;
    for ($i = 0; $i < $n; $i++) { $sxx += $xs[$i] * $xs[$i]; $sxy += $xs[$i] * $ys[$i]; }
    $d = $n * $sxx - $sx * $sx; if (abs($d) < 1e-30) return null;
    $m = ($n * $sxy - $sx * $sy) / $d;
    return array('slope' => $m, 'intercept' => ($sy - $m * $sx) / $n);
}
function nano_near($v, $t, $tol) {
    if (!is_numeric($v) || !is_finite((float)$t)) return 0;
    $e = abs((float)$v - $t) / (abs($t) ?: 1);
    return $e <= $tol ? 1 : ($e <= 2 * $tol ? 0.5 : 0);
}
// LAB 01: สัดส่วนอะตอมผิวของอนุภาค fcc
function nano_surface_fraction($a, $shape, $d) {
    $h = $a / 2; $set = array(); $atoms = array();
    if ($shape === 'cube') {
        $n = max(1, (int)round($d / $a)); $M = 2 * $n;
        for ($i = 0; $i <= $M; $i++) for ($j = 0; $j <= $M; $j++) for ($k = 0; $k <= $M; $k++)
            if (($i + $j + $k) % 2 === 0) { $p = array($i - $n, $j - $n, $k - $n); $atoms[] = $p; $set[implode(',', $p)] = 1; }
    } else {
        $R = $d / 2 / $h; $Ri = (int)ceil($R);
        for ($i = -$Ri; $i <= $Ri; $i++) for ($j = -$Ri; $j <= $Ri; $j++) for ($k = -$Ri; $k <= $Ri; $k++)
            if (((($i + $j + $k) % 2) + 2) % 2 === 0 && $i * $i + $j * $j + $k * $k <= $R * $R) { $p = array($i, $j, $k); $atoms[] = $p; $set["$i,$j,$k"] = 1; }
    }
    $nb = array(array(1,1,0),array(1,-1,0),array(-1,1,0),array(-1,-1,0),array(1,0,1),array(1,0,-1),array(-1,0,1),array(-1,0,-1),array(0,1,1),array(0,1,-1),array(0,-1,1),array(0,-1,-1));
    $ns = 0;
    foreach ($atoms as $p) { $c = 0; foreach ($nb as $v) if (isset($set[($p[0] + $v[0]) . ',' . ($p[1] + $v[1]) . ',' . ($p[2] + $v[2])])) $c++; if ($c < 12) $ns++; }
    return count($atoms) ? $ns / count($atoms) : 0;
}
// LAB 02: สมการของบรูส
function nano_brus($m, $R) { $HB = 0.0380998 * M_PI * M_PI; $KC = 1.8 * 1.439964; return $m['Eg'] + $HB / ($R * $R) * (1 / $m['me'] + 1 / $m['mh']) - $KC / ($m['er'] * $R); }
// LAB 04: อัตราการเคลือบ
function nano_sputter_rate($tgt, $P, $p, $D) {
    $T = array('Cu' => array(2.3, 11.8), 'Al' => array(1.05, 16.6), 'Ti' => array(0.6, 17.6), 'Au' => array(2.8, 17.0));
    if (!isset($T[$tgt])) return NAN;
    return 9.11 * $T[$tgt][0] * ($T[$tgt][1] / 11.8) * ($P / 100) * pow(10 / $D, 2) * exp(-$p * $D / 150);
}
// LAB 10: เซลล์ DSSC (แบบจำลองไดโอดเดี่ยว) คืนค่า [Isc, Voc, Pmax, FF, eta%]
function nano_dssc($dye, $t, $G) {
    $DY = array('N719' => array(16.0, 1.0), 'antho' => array(1.6, 5.0), 'chloro' => array(0.9, 6.0));
    if (!isset($DY[$dye])) return null;
    $Iph = $DY[$dye][0] * (1 - exp(-$t / 6)) * $G; $I0 = 2e-6 * ($t / 10) * $DY[$dye][1]; $nVt = 1.8 * 0.025693; $Rs = 12; $Rsh = 2500;
    $vj = function ($I) use ($Iph, $I0, $nVt, $Rsh) { $a = 0; $b = 1.5; for ($k = 0; $k < 60; $k++) { $m = ($a + $b) / 2; $f = $Iph - $I0 * (exp($m / $nVt) - 1) - $m * 1000 / $Rsh - $I; if ($f > 0) $a = $m; else $b = $m; } return ($a + $b) / 2; };
    $pmax = 0; $isc = 0; $voc = $vj(0);
    for ($k = 0; $k <= 400; $k++) { $I = $Iph * $k / 400; $V = $vj($I) - $I * $Rs / 1000; if ($V < 0) { $isc = $I; break; } $isc = $I; $pmax = max($pmax, $V * $I); }
    // หา Isc ละเอียด (V = 0)
    $a = 0; $b = $Iph; for ($k = 0; $k < 60; $k++) { $m = ($a + $b) / 2; if ($vj($m) - $m * $Rs / 1000 > 0) $a = $m; else $b = $m; } $isc = ($a + $b) / 2;
    $ff = ($voc * $isc) > 0 ? $pmax / ($voc * $isc) : 0;
    return array($isc, $voc, $pmax, $ff, 100 * $pmax / (100 * $G));
}
function nano_pc_k($cat, $light, $load) {
    $K = array('none' => array('uv' => 0.0025, 'vis' => 0.0008, 'dark' => 0.0),
        'P25' => array('uv' => 0.045, 'vis' => 0.004, 'dark' => 0.0008), 'ZnO' => array('uv' => 0.038, 'vis' => 0.003, 'dark' => 0.0008),
        'NTiO2' => array('uv' => 0.040, 'vis' => 0.018, 'dark' => 0.0008));
    if (!isset($K[$cat][$light])) return NAN;
    return $cat === 'none' ? $K[$cat][$light] : $K[$cat][$light] * pow(min($load, 1.5), 0.8);
}

/* ================= การให้คะแนนอย่างเป็นทางการ ================= */
function nano_rows_where($rows, $key, $val) { return array_values(array_filter($rows, function ($r) use ($key, $val) { return isset($r[$key]) && $r[$key] === $val; })); }
function nano_spec($lab, $pl, $params) {
    $rows = $pl['rows']; $mp = isset($pl['meta']['params']) && is_array($pl['meta']['params']) ? $pl['meta']['params'] : array();
    $num = array(); $choice = array(); $text = array(); $min = 5;
    switch ($lab) {
        case 'lab01_sv_ratio':
            $MAT = array('Au' => array(0.4078, 19.32, 1337, 0.95), 'Ag' => array(0.4086, 10.49, 1235, 0.90), 'Cu' => array(0.3615, 8.96, 1358, 0.80));
            $m = isset($MAT[isset($mp['mat']) ? $mp['mat'] : '']) ? $MAT[$mp['mat']] : $MAT['Au']; $shape = (isset($mp['shape']) && $mp['shape'] === 'cube') ? 'cube' : 'sphere'; $min = 6;
            $num = array('q1' => array($m[2], 0.03), 'q2' => array($m[3], 0.12), 'q3' => array($m[1], 0.06), 'q4' => array(100 * nano_surface_fraction($m[0], $shape, 2.0), 0.12));
            $text = array('q5' => array('ผิว', 'พันธะ', 'พลังงาน', 'อะตอม', 'S/V'), 'q6' => array('ปุ๋ย', 'ตัวเร่ง', 'ดูดซับ', 'ปลดปล่อย', 'ผิว'));
            break;
        case 'lab02_quantum_dot':
            $MAT = array('CdSe' => array('Eg' => 1.74, 'me' => 0.13, 'mh' => 0.45, 'er' => 10.6), 'CdS' => array('Eg' => 2.42, 'me' => 0.21, 'mh' => 0.80, 'er' => 5.7), 'InP' => array('Eg' => 1.34, 'me' => 0.08, 'mh' => 0.60, 'er' => 12.4));
            $m = isset($MAT[isset($mp['mat']) ? $mp['mat'] : '']) ? $MAT[$mp['mat']] : $MAT['CdSe']; $min = 6;
            $xs = array(); $ys = array(); foreach ($rows as $r) if (isset($r['R']) && $r['R'] > 0) { $xs[] = 1 / ($r['R'] * $r['R']); $ys[] = nano_brus($m, $r['R']); }
            $f = nano_linreg($xs, $ys);
            $E = $m['Eg'] + 0.40; $a = 0.8; $b = 12; for ($k = 0; $k < 80; $k++) { $c = ($a + $b) / 2; if (nano_brus($m, $c) > $E) $a = $c; else $b = $c; }
            $num = array('q1' => array($f ? $f['intercept'] : NAN, 0.04), 'q2' => array($f ? $f['slope'] : NAN, 0.08), 'q3' => array(1 / (1 / $m['me'] + 1 / $m['mh']), 0.15), 'q4' => array(($a + $b) / 2, 0.06));
            $text = array('q5' => array('กักขัง', 'ระดับพลังงาน', 'รัศมีโบร์', 'เอกซิตอน', '1/R'), 'q6' => array('Cd', 'พิษ', 'LED', 'เซนเซอร์', 'เปลือก', 'ความปลอดภัย'));
            break;
        case 'lab03_lspr':
            $S = (isset($mp['metal']) && $mp['metal'] === 'Ag') ? 160 : 90; $min = 6;
            $known = array_filter($rows, function ($r) { return isset($r['n']) && $r['n'] !== '?'; });
            $num = array('q1' => array(count($known) >= 3 ? $S : NAN, 0.10), 'q2' => array($params['nX'], 0.004));
            $choice = array('q3' => 1);
            $text = array('q4' => array('อิเล็กตรอน', 'สั่น', 'ตัวกลาง', 'ขนาด', 'red shift', 'ดัชนีหักเห'), 'q5' => array('เซนเซอร์', 'ดัชนีหักเห', 'ตกค้าง', 'ความหวาน', 'ปลอดภัย'));
            break;
        case 'lab04_sputtering':
            $r0 = isset($rows[0]) ? $rows[0] : null; $min = 8;
            $num = array('q1' => array($r0 ? nano_sputter_rate($r0['tgt'], 1, (float)$r0['p'], (float)$r0['D']) : NAN, 0.08), 'q2' => array(150, 0.12), 'q3' => array(100 / nano_sputter_rate('Cu', 200, 5, 10), 0.07));
            $text = array('q4' => array('ระยะทางเสรีเฉลี่ย', 'ชน', 'กระเจิง', 'ไอออน', 'อิเล็กตรอน'), 'q5' => array('PVD', 'CVD', 'Top-Down', 'Bottom-Up', 'ฟิล์ม', 'ปฏิกิริยาเคมี'));
            break;
        case 'lab05_xrd':
            $A = array('Au' => 0.40782, 'Ag' => 0.40862, 'Cu' => 0.36150, 'NaCl' => 0.56402, 'Si' => 0.54309); $keys = array_keys($A);
            $kr = null; foreach ($rows as $r) if (!empty($r['key']) && isset($A[$r['key']])) { $kr = $r['key']; break; }
            $u = $params['unk']; $min = 5;
            $num = array('q1' => array($kr ? $A[$kr] : NAN, 0.01), 'q3' => array($A[$u['ph']], 0.012), 'q4' => array($u['D'], 0.15));
            $choice = array('q2' => array_search($u['ph'], $keys));
            $text = array('q5' => array('แบรกก์', 'ระนาบ', 'แทรกสอด', 'ขนาดผลึก', 'แฟกเตอร์โครงสร้าง', 'หักล้าง'), 'q6' => array('ความเครียด', 'TEM', 'เครื่องมือ', 'ผลึก', 'อนุภาค', 'K'));
            break;
        case 'lab06_afm':
            $a20 = nano_rows_where($rows, 'key', 'au20'); $mh = count($a20) >= 3 ? array_sum(array_map(function ($r) { return (float)$r['h']; }, $a20)) / count($a20) : NAN; $min = 8;
            $num = array('q1' => array($params['RtB'], 0.15), 'q2' => array($mh, 0.08));
            $choice = array('q3' => 1);
            $text = array('q4' => array('อิเล็กตรอน', 'สุญญากาศ', 'หัววัด', 'ความสูง', 'ความละเอียด', 'นำไฟฟ้า'), 'q5' => array('ผิว', 'ความขรุขระ', 'อนุภาค', 'ความปลอดภัย', 'ถุงมือ', 'ฝุ่น'));
            break;
        case 'lab07_lotus_contact_angle':
            $C = array('fs' => 115, 'wax' => 105, 'ps' => 92); $coat = null; foreach ($rows as $r) if (!empty($r['coat']) && isset($C[$r['coat']])) { $coat = $r['coat']; break; }
            $t = $coat ? deg2rad($C[$coat]) : NAN; $min = 6;
            $num = array('q1' => array($coat ? $C[$coat] : NAN, 0.03), 'q2' => array($coat ? (cos(deg2rad(150)) + 1) / (cos($t) + 1) : NAN, 0.10));
            $choice = array('q3' => 1);
            $text = array('q4' => array('ยึดเกาะ', 'สารลดแรงตึงผิว', 'หยด', 'ใบ', 'เคลือบ', 'ทำความสะอาด'), 'q5' => array('สูดดม', 'สะสม', 'สิ่งแวดล้อม', 'ฉลาก', 'PPE', 'การปลดปล่อย', 'จริยธรรม'));
            break;
        case 'lab08_stm_tunneling':
            $PHI = array('HOPG' => 4.6, 'Au' => 5.1, 'Cu' => 4.65); $ks = null; foreach ($rows as $r) if (!empty($r['key']) && isset($PHI[$r['key']])) { $ks = $r['key']; break; }
            $min = 8;
            $num = array('q1' => array($ks ? $PHI[$ks] : NAN, 0.08), 'q2' => array($params['phiX'], 0.08), 'q3' => array(exp(2 * 5.1231 * sqrt(4.6) * 0.1), 0.08));
            $choice = array('q4' => 2);
            $text = array('q5' => array('อุโมงค์', 'ฟังก์ชันคลื่น', 'พลังงานศักย์', 'คลาสสิก', 'ความน่าจะเป็น', 'เอกซ์โพเนนเชียล'), 'q6' => array('STM', 'อะตอม', 'สุญญากาศ', 'นำไฟฟ้า', 'อุปกรณ์', 'แฟลช'));
            break;
        case 'lab09_superparamagnetism':
            $Dx = $params['Dx']; $t = 0.5; $Msv = 92 * 5180; $min = 8;
            $mu = $Msv * M_PI * pow($Dx - 2 * $t, 3) / 6 * 1e-27;
            $num = array('q1' => array(92 * pow(1 - 2 * $t / $Dx, 3), 0.04), 'q2' => array($mu / NANO_MUB, 0.15), 'q3' => array($Dx - 2 * $t, 0.10));
            $choice = array('q4' => 0);
            $text = array('q5' => array('แยก', 'แม่เหล็ก', 'ฟอสเฟต', 'โลหะหนัก', 'ไฮเปอร์เทอร์เมีย', 'ความปลอดภัย'));
            break;
        case 'lab10_dssc_photocatalysis':
            $d = nano_dssc('N719', 12, 1.0); $k = nano_pc_k('P25', 'uv', 1.0); $min = 10;
            $num = array('q1' => array($d[4], 0.08), 'q2' => array($d[3], 0.06), 'q3' => array($k, 0.10), 'q4' => array(log(2) / $k, 0.10));
            $choice = array('q5' => 2);
            $text = array('q6' => array('แอนโทไซยานิน', 'มังคุด', 'อัญชัน', 'สีย้อม', 'TiO2', 'สูดดม', 'ความปลอดภัย'));
            break;
        case 'lab11_zno_plant_growth':
            // ค่าอ้างอิงจาก Thassana et al. (2018) ตาราง 2–4
            $min = 10;
            $num = array('q1' => array(log(5.68 / 1.66) / 2, 0.08), 'q2' => array(100 * (22.36 - 19.48) / 19.48, 0.30), 'q3' => array(84.02, 0.02));
            $choice = array('q4' => 2, 'q5' => 0);
            $text = array('q6' => array('พื้นที่ผิว', 'Zn', 'ปลดปล่อย', 'ปริมาณ', 'พิษ', 'สะสม', 'ดิน', 'ความปลอดภัย'));
            break;
        case 'lab12_tmo_magnetism':
            // แบบจำลองตัวแทน LSDA+U: MnO Ms = 4.30 + 0.040U + 0.10J ; NiO Ms = 1.15 + 0.55(1 − e^(−U/3.5)) + 0.03J, ML = 0.05 + 0.04U
            $min = 8;
            $niO = 1.15 + 0.55 * (1 - exp(-6.26 / 3.5)) + 0.03 * 0.9 + 0.05 + 0.04 * 6.26;
            $num = array('q1' => array(0.040, 0.15), 'q2' => array((4.58 - 4.39) / 0.040, 0.12), 'q3' => array($niO, 0.05));
            $choice = array('q4' => 0);
            $text = array('q5' => array('ความเครียด', 'แลตทิซ', 'ผิว', 'อนุภาคนาโน', 'โมเมนต์', 'exchange bias', 'เซนเซอร์', 'แม่เหล็ก'));
            break;
        default: return null;
    }
    if (!empty($pl['prediction'])) $text['poe'] = array();
    return array('min' => $min, 'num' => $num, 'choice' => $choice, 'text' => $text);
}
function nano_grade($lab, $pl, $params) {
    $sp = nano_spec($lab, $pl, $params); if (!$sp) return null;
    $rows = $pl['rows']; $ans = isset($pl['answers']) && is_array($pl['answers']) ? $pl['answers'] : array();
    $uniq = count(array_unique(array_map('json_encode', $rows)));
    $data = 30 * min(1, $uniq / $sp['min']);
    $detail = array(); $a = 0; $na = count($sp['num']) + count($sp['choice']);
    foreach ($sp['num'] as $id => $q) { $v = isset($ans[$id]) ? str_replace(',', '.', trim((string)$ans[$id])) : ''; $s = ($v === '' || !is_numeric($v)) ? 0 : nano_near($v, $q[0], $q[1]); $detail[$id] = $s; $a += $s; }
    foreach ($sp['choice'] as $id => $c) { $v = isset($ans[$id]) ? (string)$ans[$id] : ''; $s = ($v !== '' && (int)$v === (int)$c) ? 1 : 0; $detail[$id] = $s; $a += $s; }
    $t = 0;
    foreach ($sp['text'] as $id => $kw) {
        $v = trim(isset($ans[$id]) ? (string)$ans[$id] : ''); $len = function_exists('mb_strlen') ? mb_strlen($v, 'UTF-8') : strlen($v);
        $s = $len >= 80 ? 0.7 : ($len >= 30 ? 0.4 : 0);
        if (count($kw) && $v !== '') { $hit = 0; foreach ($kw as $k) if (stripos($v, $k) !== false) $hit++; $s += 0.3 * min(1, $hit / max(1, ceil(count($kw) / 2))); }
        elseif ($len >= 80) $s += 0.3;
        $s = min(1, $s); $detail[$id] = round($s, 2); $t += $s;
    }
    $analysis = $na ? 50 * $a / $na : 50; $conclusion = count($sp['text']) ? 20 * $t / count($sp['text']) : 20;
    return array('data' => round($data, 1), 'analysis' => round($analysis, 1), 'conclusion' => round($conclusion, 1), 'total' => round($data + $analysis + $conclusion, 1), 'max' => 100, 'detail' => $detail, 'source' => 'server');
}
