#!/usr/bin/env bash
# ทดสอบ API ของ NanoLab 3D ใช้: bash tests/api_test.sh http://localhost/nanophysics2027
B="${1:-http://localhost/nanophysics2027}"; fail=0
chk(){ if echo "$2" | grep -q "$3"; then echo "PASS $1"; else echo "FAIL $1 → $2"; fail=1; fi; }
chk "params seeded"        "$(curl -s "$B/api/lab_params.php?lab_id=lab05_xrd&student_id=9999900001")" '"status":"success"'
chk "params stable"        "$(curl -s "$B/api/lab_params.php?lab_id=lab05_xrd&student_id=9999900001")" "$(curl -s "$B/api/lab_params.php?lab_id=lab05_xrd&student_id=9999900001" | grep -o '"params":{[^}]*}' | head -c 40)"
chk "reject bad lab"       "$(curl -s -X POST "$B/api/lab_submit.php" -H 'Content-Type: application/json' -d '{"lab_id":"x"}')" 'ไม่รู้จัก'
chk "reject no consent"    "$(curl -s -X POST "$B/api/lab_submit.php" -H 'Content-Type: application/json' -d '{"lab_id":"lab01_sv_ratio","student_id":"9999900001","student_name":"ทดสอบ ระบบ","rows":[{"d":2},{"d":3}]}')" 'ยินยอม'
chk "list needs instructor" "$(curl -s "$B/api/lab_submit.php?list=1")" 'เฉพาะอาจารย์'
chk "admin.php gated"      "$(curl -s -o /dev/null -w '%{http_code}' "$B/admin.php")" '403'
chk "users.json blocked"   "$(curl -s -o /dev/null -w '%{http_code}' "$B/data/users.json")" '403'
chk "sqlite blocked"       "$(curl -s -o /dev/null -w '%{http_code}' "$B/database/course_database.sqlite3")" '403'
exit $fail
