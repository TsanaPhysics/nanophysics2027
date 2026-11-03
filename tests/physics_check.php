<?php
// ทดสอบถดถอย (regression) ของแบบจำลองฟิสิกส์ฝั่งเซิร์ฟเวอร์ ใช้: php tests/physics_check.php
require __DIR__ . '/../api/lab_core.php';
$ok = true;
function t($name, $v, $lo, $hi) { global $ok; $p = $v >= $lo && $v <= $hi; $ok = $ok && $p; printf("%s %-40s %.5g (คาด %.4g–%.4g)\n", $p ? 'PASS' : 'FAIL', $name, $v, $lo, $hi); }
t('Au 2 nm สัดส่วนอะตอมผิว', nano_surface_fraction(0.4078, 'sphere', 2.0), 0.60, 0.70);
t('CdSe R=2 nm พลังงาน (eV)', nano_brus(array('Eg' => 1.74, 'me' => 0.13, 'mh' => 0.45, 'er' => 10.6), 2.0), 2.50, 2.60);
t('Cu 100 W 5 mTorr 10 cm (nm/min)', nano_sputter_rate('Cu', 100, 5, 10), 14.5, 15.5);
$d = nano_dssc('N719', 12, 1.0); t('DSSC N719 η (%)', $d[4], 5.0, 7.5); t('DSSC N719 Voc (V)', $d[1], 0.68, 0.76);
t('P25 UV k (min⁻¹)', nano_pc_k('P25', 'uv', 1.0), 0.044, 0.046);
$p1 = nano_params('lab05_xrd', '9999900001'); $p2 = nano_params('lab05_xrd', '9999900001'); t('พารามิเตอร์ประจำตัวคงที่', $p1 == $p2 ? 1 : 0, 1, 1);
exit($ok ? 0 : 1);
