#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import shutil
import glob

ROOT = "/Users/chewathassana/Downloads/nanophysics2027"
CS2027 = "/Applications/XAMPP/xamppfiles/htdocs/G2_Education_Curriculum_Exam/41249CS2027"

# 1. Copy missing data files from CS2027
for fn in ["users.json", "submissions.json", "quiz_scores.json", "ct_rubric_scores.json"]:
    src = os.path.join(CS2027, "data", fn)
    dst = os.path.join(ROOT, "data", fn)
    if os.path.exists(src) and not os.path.exists(dst):
        shutil.copy2(src, dst)

# 2. Copy and update admin.php
admin_src = os.path.join(CS2027, "admin.php")
if os.path.exists(admin_src):
    with open(admin_src, "r", encoding="utf-8") as f:
        admin_code = f.read()
    admin_code = admin_code.replace("4124941 วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์", "4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology)")
    admin_code = admin_code.replace("4124941 Computational Science for Teaching Science", "4014971 Physical Nanotechnology")
    admin_code = admin_code.replace("วิชา 4124941", "วิชา 4014971")
    admin_code = admin_code.replace("RBRU_4124941_Gradebook_", "RBRU_4014971_Gradebook_")
    admin_code = admin_code.replace("RBRU CS2027 TEACHER BACKEND CMS", "RBRU NANOPHYSICS 2027 TEACHER BACKEND CMS")
    admin_code = admin_code.replace("4124941 ภาคเรียนที่ 2/2569", "4014971 ภาคเรียนที่ 2/2569")
    admin_code = admin_code.replace('href="course.md"', 'href="tqf3.html"')
    admin_code = admin_code.replace("1. การแยกย่อย (Decomp)", "1. โครงสร้างนาโน & S/V")
    admin_code = admin_code.replace("2. การหารูปแบบ (Pattern)", "2. กลศาสตร์ควอนตัมนาโน")
    admin_code = admin_code.replace("3. การคิดนามธรรม (Abstr)", "3. การสังเคราะห์ PVD/CVD")
    admin_code = admin_code.replace("4. ขั้นตอนวิธี (Algo)", "4. วิเคราะห์โครงสร้าง XRD/SEM")
    admin_code = admin_code.replace("คะแนนเฉลี่ย 4 เสาหลักแนวคิดเชิงคำนวณ (CT Pillars: เต็ม 5)", "คะแนนเฉลี่ย 4 มิติสมรรถนะนาโนฟิสิกส์ (CLO 1–4 Mastery: เต็ม 5)")
    with open(os.path.join(ROOT, "admin.php"), "w", encoding="utf-8") as f:
        f.write(admin_code)

# 3. Update assets/js/app.js, auth.js, rubric-evaluator.js, assessment-engine.js
for js_fn in ["app.js", "auth.js", "rubric-evaluator.js", "assessment-engine.js"]:
    p = os.path.join(ROOT, "assets/js", js_fn)
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            txt = f.read()
        txt = txt.replace("4124941 วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์", "4014971 นาโนเทคโนโลยีเชิงฟิสิกส์")
        txt = txt.replace("4124941 Computational Science for Teaching Science", "4014971 Physical Nanotechnology")
        txt = txt.replace("Computational Science for Teaching Science (3 หน่วยกิต)", "Physical Nanotechnology • นาโนเทคโนโลยีเชิงฟิสิกส์ (3 หน่วยกิต)")
        txt = txt.replace("RBRU-CS2027-", "RBRU-NANO2027-")
        txt = txt.replace("จาก 180 การทดลอง", "จากคลังปฏิบัติการนาโนฟิสิกส์")
        txt = txt.replace("newWeek <= 16", "newWeek <= 15")
        txt = txt.replace("(completedCount / 16)", "(completedCount / 15)")
        txt = txt.replace("${completedCount} / 16", "${completedCount} / 15")
        with open(p, "w", encoding="utf-8") as f:
            f.write(txt)

# 4. Update assets/js/ai-agent.js with Nanophysics RAG Knowledge
ai_agent_path = os.path.join(ROOT, "assets/js/ai-agent.js")
if os.path.exists(ai_agent_path):
    with open(ai_agent_path, "r", encoding="utf-8") as f:
        ai_txt = f.read()
    ai_txt = ai_txt.replace("code: '4124941'", "code: '4014971'")
    ai_txt = ai_txt.replace("title_th: 'วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์'", "title_th: 'นาโนเทคโนโลยีเชิงฟิสิกส์'")
    ai_txt = ai_txt.replace("title_en: 'Computational Science for Teaching Science'", "title_en: 'Physical Nanotechnology'")
    ai_txt = ai_txt.replace("หลักสูตรครุศาสตรบัณฑิต (ค.บ. 4 ปี) ปรับปรุง พ.ศ. 2567", "หลักสูตรวิทยาศาสตรบัณฑิต (วท.บ. ฟิสิกส์) และ ครุศาสตรบัณฑิต (ค.บ. วิทยาศาสตร์ทั่วไป)")
    ai_txt = ai_txt.replace("วิทยาการคำนวณ 4124941", "นาโนเทคโนโลยีเชิงฟิสิกส์ 4014971")
    ai_txt = ai_txt.replace("Computational Science 4124941", "Physical Nanotechnology 4014971")
    ai_txt = ai_txt.replace("4124941 วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์", "4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology)")
    ai_txt = ai_txt.replace("16 สัปดาห์, 30 ชุดแบบทดสอบ Pre/Post-test, 180 ใบงานทดลองปฏิบัติการ", "15 สัปดาห์ (45 ชั่วโมง), 30 ชุดแบบทดสอบ Pre/Post-test, คลังใบงานทดลองปฏิบัติการนาโนฟิสิกส์")
    ai_txt = ai_txt.replace("{ text: '🧩 4 เสาหลัก CT', q: '4 เสาหลักการคิดเชิงคำนวณ Computational Thinking มีอะไรบ้าง?' }", "{ text: '🧊 S/V Ratio & Quantum', q: 'อัตราส่วนพื้นที่ผิวต่อปริมาตร (S/V Ratio) และ Quantum Confinement คืออะไร?' }")
    ai_txt = ai_txt.replace("{ text: '📚 16 สัปดาห์เรียน', q: 'สรุปหัวข้อบทเรียนทั้ง 16 สัปดาห์มีอะไรบ้าง?' }", "{ text: '📚 15 สัปดาห์เรียน', q: 'สรุปหัวข้อบทเรียนทั้ง 15 สัปดาห์มีอะไรบ้าง?' }")
    ai_txt = ai_txt.replace("{ text: '🔬 180 ใบงานทดลอง', q: '180 ใบงานทดลองและสมการวิทยาการคำนวณมีอะไรบ้าง?' }", "{ text: '🔬 แล็บ PVD & XRD', q: 'ใบงานทดลอง Sputtering PVD และการเลี้ยวเบนรังสีเอกซ์ XRD Bragg Law มีอะไรบ้าง?' }")
    with open(ai_agent_path, "w", encoding="utf-8") as f:
        f.write(ai_txt)

# 5. Update links across tqf3.html, tqf3_4014971.html, and lessons/week_*.html
link_replacements = {
    "Nanoscale_SV_3D_Simulator_4014971.html": "simulations/chapter01_sv_ratio_3d_simulator.html",
    "Lotus_Effect_SV_Ratio_4014971.html": "simulations/chapter01_lotus_sv_phenomenon.html",
    "Quantum_Confinement_CNT_4014971.html": "simulations/chapter02_quantum_confinement_cnt.html",
    "Sputtering_ThinFilm_PVD_4014971.html": "simulations/chapter07_sputtering_pvd_lab.html",
    "XRD_Crystal_Structure_4014971.html": "simulations/chapter09_xrd_crystal_bragg_lab.html",
    "Worksheet_Week01_SV_Ratio_4014971.html": "data/worksheets/worksheet_week01_sv_ratio.html",
    "course_4014971.html": "index.html",
    "tqf3_4014971.html": "tqf3.html",
}

for html_file in ["tqf3.html", "tqf3_4014971.html"]:
    p = os.path.join(ROOT, html_file)
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            c = f.read()
        for old_l, new_l in link_replacements.items():
            c = c.replace(old_l, new_l)
        # Fix week_01.html..week_15.html links in root tqf3.html
        for w in range(1, 16):
            w_name = f"week_{w:02d}.html"
            c = c.replace(f'href="{w_name}"', f'href="lessons/{w_name}"')
        with open(p, "w", encoding="utf-8") as f:
            f.write(c)

# In lessons/week_*.html, relative links to root need "../"
for lesson_path in sorted(glob.glob(os.path.join(ROOT, "lessons/week_*.html"))):
    with open(lesson_path, "r", encoding="utf-8") as f:
        c = f.read()
    c = c.replace('href="Nanoscale_SV_3D_Simulator_4014971.html"', 'href="../simulations/chapter01_sv_ratio_3d_simulator.html"')
    c = c.replace('href="Lotus_Effect_SV_Ratio_4014971.html"', 'href="../simulations/chapter01_lotus_sv_phenomenon.html"')
    c = c.replace('href="Quantum_Confinement_CNT_4014971.html"', 'href="../simulations/chapter02_quantum_confinement_cnt.html"')
    c = c.replace('href="Sputtering_ThinFilm_PVD_4014971.html"', 'href="../simulations/chapter07_sputtering_pvd_lab.html"')
    c = c.replace('href="XRD_Crystal_Structure_4014971.html"', 'href="../simulations/chapter09_xrd_crystal_bragg_lab.html"')
    c = c.replace('href="Worksheet_Week01_SV_Ratio_4014971.html"', 'href="../data/worksheets/worksheet_week01_sv_ratio.html"')
    c = c.replace('href="course_4014971.html"', 'href="../index.html"')
    c = c.replace('href="tqf3_4014971.html"', 'href="../tqf3.html"')
    c = c.replace('href="index.html"', 'href="../index.html"')
    with open(lesson_path, "w", encoding="utf-8") as f:
        f.write(c)

# Also update simulation files back-links to index.html / tqf3.html
for sim_path in sorted(glob.glob(os.path.join(ROOT, "simulations/chapter*.html"))):
    with open(sim_path, "r", encoding="utf-8") as f:
        c = f.read()
    c = c.replace('href="tqf3_4014971.html"', 'href="../tqf3.html"')
    c = c.replace('href="course_4014971.html"', 'href="../index.html"')
    c = c.replace('href="index.html"', 'href="../index.html"')
    c = c.replace('href="Worksheet_Week01_SV_Ratio_4014971.html"', 'href="../data/worksheets/worksheet_week01_sv_ratio.html"')
    with open(sim_path, "w", encoding="utf-8") as f:
        f.write(c)

print("Updated JS controllers, admin.php, tqf3.html, lessons/*, and simulations/* successfully.")

