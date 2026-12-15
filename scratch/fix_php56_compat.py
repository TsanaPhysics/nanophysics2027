#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re

ROOT = "/Users/chewathassana/Downloads/nanophysics2027"

def fix_submit_and_eval():
    p = os.path.join(ROOT, "api/submit_and_evaluate.php")
    with open(p, "r", encoding="utf-8") as f:
        code = f.read()

    # Arrow functions -> standard closures
    code = re.sub(r"fn\(\$item\)\s*=>\s*\$item\['student_id'\]\s*===\s*\$studentId",
                  "function($item) use ($studentId) { return $item['student_id'] === $studentId; }", code)
    code = re.sub(r"fn\(\$item\)\s*=>\s*intval\(\$item\['week'\]\)\s*===\s*\$week",
                  "function($item) use ($week) { return intval($item['week']) === $week; }", code)

    # Coalescing operators
    code = code.replace("$rawStats['avg_score'] ?? 0", "isset($rawStats['avg_score']) ? $rawStats['avg_score'] : 0")
    code = code.replace("$rawStats['avg_decomp'] ?? 0", "isset($rawStats['avg_decomp']) ? $rawStats['avg_decomp'] : 0")
    code = code.replace("$rawStats['avg_pattern'] ?? 0", "isset($rawStats['avg_pattern']) ? $rawStats['avg_pattern'] : 0")
    code = code.replace("$rawStats['avg_abstr'] ?? 0", "isset($rawStats['avg_abstr']) ? $rawStats['avg_abstr'] : 0")
    code = code.replace("$rawStats['avg_algo'] ?? 0", "isset($rawStats['avg_algo']) ? $rawStats['avg_algo'] : 0")
    code = code.replace("$rawStats['max_score'] ?? 0", "isset($rawStats['max_score']) ? $rawStats['max_score'] : 0")
    code = code.replace("$rawStats['min_score'] ?? 0", "isset($rawStats['min_score']) ? $rawStats['min_score'] : 0")

    code = code.replace("$r['strengths_json'] ?? '[]'", "isset($r['strengths_json']) ? $r['strengths_json'] : '[]'")
    code = code.replace("$r['growth_areas_json'] ?? '[]'", "isset($r['growth_areas_json']) ? $r['growth_areas_json'] : '[]'")
    code = code.replace("$r['pedagogical_recommendations_json'] ?? '[]'", "isset($r['pedagogical_recommendations_json']) ? $r['pedagogical_recommendations_json'] : '[]'")

    code = code.replace("$input['student_id'] ?? ''", "isset($input['student_id']) ? $input['student_id'] : ''")
    code = code.replace("$input['student_name'] ?? ''", "isset($input['student_name']) ? $input['student_name'] : ''")
    code = code.replace("$input['week'] ?? 1", "isset($input['week']) ? $input['week'] : 1")
    code = code.replace("$input['assignment_title'] ?? 'ปฏิบัติการ Problem-Based Learning CT Workshop'", "isset($input['assignment_title']) ? $input['assignment_title'] : 'ปฏิบัติการ Problem-Based Learning CT Workshop'")
    code = code.replace("$input['decomp'] ?? ''", "isset($input['decomp']) ? $input['decomp'] : ''")
    code = code.replace("$input['pattern'] ?? ''", "isset($input['pattern']) ? $input['pattern'] : ''")
    code = code.replace("$input['abstr'] ?? ''", "isset($input['abstr']) ? $input['abstr'] : ''")
    code = code.replace("$input['algo'] ?? ''", "isset($input['algo']) ? $input['algo'] : ''")
    code = code.replace("$input['reflection'] ?? ''", "isset($input['reflection']) ? $input['reflection'] : ''")
    code = code.replace("$input['work_link'] ?? ''", "isset($input['work_link']) ? $input['work_link'] : ''")

    with open(p, "w", encoding="utf-8") as f:
        f.write(code)
    print("Fixed api/submit_and_evaluate.php (remaining ??: {})".format(code.count("??")))

def fix_google_sheets_sync():
    p = os.path.join(ROOT, "api/google_sheets_sync.php")
    with open(p, "r", encoding="utf-8") as f:
        code = f.read()

    code = code.replace("$settings['webhook_url'] ?? ''", "isset($settings['webhook_url']) ? $settings['webhook_url'] : ''")
    code = code.replace("$record['evaluation'] ?? []", "isset($record['evaluation']) ? $record['evaluation'] : []")
    code = code.replace("$eval['scores'] ?? []", "isset($eval['scores']) ? $eval['scores'] : []")
    code = code.replace("$record['student_input'] ?? []", "isset($record['student_input']) ? $record['student_input'] : []")

    code = code.replace("$record['submission_id'] ?? ''", "isset($record['submission_id']) ? $record['submission_id'] : ''")
    code = code.replace("$record['timestamp'] ?? date('c')", "isset($record['timestamp']) ? $record['timestamp'] : date('c')")
    code = code.replace("$record['student_id'] ?? ''", "isset($record['student_id']) ? $record['student_id'] : ''")
    code = code.replace("$record['student_name'] ?? ''", "isset($record['student_name']) ? $record['student_name'] : ''")
    code = code.replace("$record['week'] ?? 1", "isset($record['week']) ? $record['week'] : 1")
    code = code.replace("$record['assignment_title'] ?? ''", "isset($record['assignment_title']) ? $record['assignment_title'] : ''")
    code = code.replace("$record['work_link'] ?? ''", "isset($record['work_link']) ? $record['work_link'] : ''")

    code = code.replace("$scores['decomp'] ?? 0", "isset($scores['decomp']) ? $scores['decomp'] : 0")
    code = code.replace("$scores['pattern'] ?? 0", "isset($scores['pattern']) ? $scores['pattern'] : 0")
    code = code.replace("$scores['abstr'] ?? 0", "isset($scores['abstr']) ? $scores['abstr'] : 0")
    code = code.replace("$scores['algo'] ?? 0", "isset($scores['algo']) ? $scores['algo'] : 0")
    code = code.replace("$scores['total'] ?? 0", "isset($scores['total']) ? $scores['total'] : 0")
    code = code.replace("$scores['max_total'] ?? 20", "isset($scores['max_total']) ? $scores['max_total'] : 20")
    code = code.replace("$scores['percentage'] ?? 0", "isset($scores['percentage']) ? $scores['percentage'] : 0")
    code = code.replace("$scores['grade'] ?? ''", "isset($scores['grade']) ? $scores['grade'] : ''")

    code = code.replace("$eval['cognitive_level'] ?? ''", "isset($eval['cognitive_level']) ? $eval['cognitive_level'] : ''")
    code = code.replace("$input['decomp'] ?? ''", "isset($input['decomp']) ? $input['decomp'] : ''")
    code = code.replace("$input['pattern'] ?? ''", "isset($input['pattern']) ? $input['pattern'] : ''")
    code = code.replace("$input['abstr'] ?? ''", "isset($input['abstr']) ? $input['abstr'] : ''")
    code = code.replace("$input['algo'] ?? ''", "isset($input['algo']) ? $input['algo'] : ''")
    code = code.replace("$input['reflection'] ?? ''", "isset($input['reflection']) ? $input['reflection'] : ''")

    code = code.replace("$eval['personalized_feedback'] ?? ''", "isset($eval['personalized_feedback']) ? $eval['personalized_feedback'] : ''")
    code = code.replace("$eval['strengths'] ?? []", "isset($eval['strengths']) ? $eval['strengths'] : []")
    code = code.replace("$eval['growth_areas'] ?? []", "isset($eval['growth_areas']) ? $eval['growth_areas'] : []")

    code = code.replace("$settings['timeout_seconds'] ?? 8", "isset($settings['timeout_seconds']) ? $settings['timeout_seconds'] : 8")
    code = code.replace("$_SERVER['SCRIPT_FILENAME'] ?? ''", "isset($_SERVER['SCRIPT_FILENAME']) ? $_SERVER['SCRIPT_FILENAME'] : ''")
    code = code.replace("$settings['enabled'] ?? true", "isset($settings['enabled']) ? $settings['enabled'] : true")
    code = code.replace("$settings['timeout_seconds'] ?? 5", "isset($settings['timeout_seconds']) ? $settings['timeout_seconds'] : 5")
    code = code.replace("$settings['sheet_name'] ?? 'CT_Submissions_2027'", "isset($settings['sheet_name']) ? $settings['sheet_name'] : 'CT_Submissions_2027'")
    code = code.replace("$settings['last_sync_status'] ?? 'none'", "isset($settings['last_sync_status']) ? $settings['last_sync_status'] : 'none'")
    code = code.replace("$settings['last_sync_time'] ?? null", "isset($settings['last_sync_time']) ? $settings['last_sync_time'] : null")
    code = code.replace("$input['action'] ?? 'save_settings'", "isset($input['action']) ? $input['action'] : 'save_settings'")

    with open(p, "w", encoding="utf-8") as f:
        f.write(code)
    print("Fixed api/google_sheets_sync.php (remaining ??: {})".format(code.count("??")))

def fix_init_db():
    p = os.path.join(ROOT, "database/init_db.php")
    with open(p, "r", encoding="utf-8") as f:
        code = f.read()

    code = code.replace("$sub['submission_id'] ?? ('SUB-' . uniqid())", "isset($sub['submission_id']) ? $sub['submission_id'] : ('SUB-' . uniqid())")
    code = code.replace("$sub['student_id'] ?? '6614401001'", "isset($sub['student_id']) ? $sub['student_id'] : '6614401001'")
    code = code.replace("$sub['student_name'] ?? 'จิรภัทร ชัยมงคล'", "isset($sub['student_name']) ? $sub['student_name'] : 'จิรภัทร ชัยมงคล'")
    code = code.replace("$sub['week'] ?? 1", "isset($sub['week']) ? $sub['week'] : 1")
    code = code.replace("$sub['assignment_title'] ?? 'ปฏิบัติการ Problem-Based Learning CT Workshop'", "isset($sub['assignment_title']) ? $sub['assignment_title'] : 'ปฏิบัติการ Problem-Based Learning CT Workshop'")
    code = code.replace("$sub['work_link'] ?? ''", "isset($sub['work_link']) ? $sub['work_link'] : ''")
    code = code.replace("$sub['student_input'] ?? []", "isset($sub['student_input']) ? $sub['student_input'] : []")
    code = code.replace("$sub['evaluation'] ?? []", "isset($sub['evaluation']) ? $sub['evaluation'] : []")
    code = code.replace("$ev['scores'] ?? []", "isset($ev['scores']) ? $ev['scores'] : []")
    code = code.replace("$sub['timestamp'] ?? date('c')", "isset($sub['timestamp']) ? $sub['timestamp'] : date('c')")

    code = code.replace("$inp['decomp'] ?? ''", "isset($inp['decomp']) ? $inp['decomp'] : ''")
    code = code.replace("$inp['pattern'] ?? ''", "isset($inp['pattern']) ? $inp['pattern'] : ''")
    code = code.replace("$inp['abstr'] ?? ''", "isset($inp['abstr']) ? $inp['abstr'] : ''")
    code = code.replace("$inp['algo'] ?? ''", "isset($inp['algo']) ? $inp['algo'] : ''")
    code = code.replace("$inp['reflection'] ?? ''", "isset($inp['reflection']) ? $inp['reflection'] : ''")

    code = code.replace("$scores['decomp'] ?? 4.0", "isset($scores['decomp']) ? $scores['decomp'] : 4.0")
    code = code.replace("$scores['pattern'] ?? 4.0", "isset($scores['pattern']) ? $scores['pattern'] : 4.0")
    code = code.replace("$scores['abstr'] ?? 4.0", "isset($scores['abstr']) ? $scores['abstr'] : 4.0")
    code = code.replace("$scores['algo'] ?? 4.0", "isset($scores['algo']) ? $scores['algo'] : 4.0")
    code = code.replace("$scores['total'] ?? 16.0", "isset($scores['total']) ? $scores['total'] : 16.0")
    code = code.replace("$scores['max_total'] ?? 20.0", "isset($scores['max_total']) ? $scores['max_total'] : 20.0")
    code = code.replace("$scores['grade'] ?? 'ดีมาก (A)'", "isset($scores['grade']) ? $scores['grade'] : 'ดีมาก (A)'")
    code = code.replace("$ev['cognitive_level'] ?? 'Applying'", "isset($ev['cognitive_level']) ? $ev['cognitive_level'] : 'Applying'")
    code = code.replace("$ev['strengths'] ?? []", "isset($ev['strengths']) ? $ev['strengths'] : []")
    code = code.replace("$ev['growth_areas'] ?? []", "isset($ev['growth_areas']) ? $ev['growth_areas'] : []")
    code = code.replace("$ev['personalized_feedback'] ?? ''", "isset($ev['personalized_feedback']) ? $ev['personalized_feedback'] : ''")
    code = code.replace("$ev['pedagogical_recommendations'] ?? []", "isset($ev['pedagogical_recommendations']) ? $ev['pedagogical_recommendations'] : []")

    with open(p, "w", encoding="utf-8") as f:
        f.write(code)
    print("Fixed database/init_db.php (remaining ??: {})".format(code.count("??")))

if __name__ == "__main__":
    fix_submit_and_eval()
    fix_google_sheets_sync()
    fix_init_db()

