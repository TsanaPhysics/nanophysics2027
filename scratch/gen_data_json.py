#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generates standardized JSON data files in data/ for
4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology)
matching the exact structure of 41249CS2027.
"""
import json
from pathlib import Path

false = False
true = True

ROOT = Path('/Users/chewathassana/Downloads/nanophysics2027')
DATA_DIR = ROOT / 'data'
DATA_DIR.mkdir(parents=True, exist_ok=True)

# 1. course_manifest.json
course_manifest = {
  "course_info": {
    "code": "4014971",
    "title_th": "นาโนเทคโนโลยีเชิงฟิสิกส์",
    "title_en": "Physical Nanotechnology",
    "credits": "3(2-2-5)",
    "hours_breakdown": {
      "lecture": 30,
      "lab": 30,
      "self_study": 75
    },
    "faculty": "คณะวิทยาศาสตร์และเทคโนโลยี",
    "department": "สาขาวิชาฟิสิกส์ / สาขาวิชาวิทยาศาสตร์ทั่วไป",
    "institution": "มหาวิทยาลัยราชภัฏรำไพพรรณี",
    "instructor": "ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา",
    "degree": "ครุศาสตรบัณฑิต สาขาวิชาฟิสิกส์ (ชั้นปีที่ 4 Sec. 1)",
    "semester": "ภาคเรียนที่ 2 / 2569",
    "room": "อาคาร 9 ห้อง 9202 ศูนย์วิทยาศาสตร์ วันอังคาร เวลา 13:30 - 17:30 น."
  },
  "grading_weights": [
    {
      "id": "participation",
      "title": "1. แบบฝึกหัดและทดสอบย่อยวิเคราะห์มโนทัศน์ระดับนาโนตลอดภาค",
      "weight": 10,
      "type": "formative"
    },
    {
      "id": "lab_code",
      "title": "2. การปฏิบัติการทดลอง รายงานปฏิบัติการ และวิเคราะห์ข้อมูลชุดจำลอง 3 มิติ (12 ปฏิบัติการหลัก)",
      "weight": 20,
      "type": "practical"
    },
    {
      "id": "midterm",
      "title": "3. การสอบวัดผลกลางภาคเรียน (Midterm Examination)",
      "weight": 17.5,
      "type": "summative"
    },
    {
      "id": "final_project",
      "title": "4. โครงงานออกแบบสื่อนวัตกรรม / ชุดทดลอง / สื่อเสมือนจริงพร้อมแผนจัดการเรียนรู้",
      "weight": 15,
      "type": "project"
    },
    {
      "id": "lesson_plan_micro",
      "title": "5. การนำเสนอผลงานและสาธิตการจัดการเรียนรู้ (Micro-teaching)",
      "weight": 10,
      "type": "pedagogy"
    },
    {
      "id": "nanosafety_team",
      "title": "6. ความปลอดภัยทางนาโน ความซื่อสัตย์ทางวิชาการ และการทำงานเป็นทีม (Self & Peer Assessment)",
      "weight": 10,
      "type": "ethics"
    },
    {
      "id": "final_exam",
      "title": "7. การสอบวัดผลปลายภาคเรียน (Final Examination)",
      "weight": 17.5,
      "type": "summative"
    }
  ],
  "clos": [
    {
      "id": "CLO1",
      "domain": "มโนทัศน์และทฤษฎีฟิสิกส์ระดับนาโน (Analyze: C4 — 40%)",
      "desc": "วิเคราะห์และอธิบายปรากฏการณ์เชิงขนาด อัตราส่วนพื้นที่ผิวต่อปริมาตร การกักขังเชิงควอนตัม และความแตกต่างของสมบัติทางแสง ไฟฟ้า แม่เหล็ก ความร้อน และทางกลของวัสดุนาโนเทียบกับวัสดุมหภาคได้อย่างถูกต้องตามหลักฟิสิกส์"
    },
    {
      "id": "CLO2",
      "domain": "ปฏิบัติการสังเคราะห์และวิเคราะห์ลักษณะเฉพาะวัสดุนาโน (Apply: C3/P4 — 25%)",
      "desc": "ปฏิบัติการสังเคราะห์โครงสร้างนาโนเบื้องต้น จำลองกระบวนการเคลือบฟิล์มบางเชิงกายภาพ และคำนวณวิเคราะห์ข้อมูลลักษณะเฉพาะของวัสดุนาโน (เช่น XRD ตามกฎของแบรกก์และสมการเชอร์เรอร์, UV-Vis Tauc Plot, SEM/AFM) ได้อย่างเป็นระบบ"
    },
    {
      "id": "CLO3",
      "domain": "การสร้างสรรค์สื่อนวัตกรรมและแผนจัดการเรียนรู้ฟิสิกส์นาโน (Create: C6/P5 — 25%)",
      "desc": "ออกแบบและสร้างสรรค์สื่อนวัตกรรมการเรียนรู้ ชุดทดลองเสมือนจริง หรือแผนจัดกิจกรรมการเรียนรู้เรื่องนาโนเทคโนโลยีเชิงฟิสิกส์ที่เชื่อมโยงกับการประยุกต์ใช้ด้านพลังงาน เซนเซอร์ เกษตรกรรม และสิ่งแวดล้อมสำหรับผู้เรียนระดับมัธยมศึกษาได้"
    },
    {
      "id": "CLO4",
      "domain": "ความปลอดภัยทางนาโน จริยธรรม และการทำงานเป็นทีม (Characterization: A5 — 10%)",
      "desc": "แสดงออกถึงความใฝ่รู้ ความซื่อสัตย์ทางวิชาการ การปฏิบัติตามหลักความปลอดภัยทางนาโน (Nanosafety) และทำงานร่วมกันเป็นทีมในการแก้ปัญหาและสื่อสารนำเสนอผลงานวิชาการได้อย่างมืออาชีพ"
    }
  ],
  "phases": [
    {
      "id": 1,
      "name": "Phase 1: รากฐานฟิสิกส์ระดับนาโนและควอนตัม",
      "en_name": "Nanoscale Physics & Quantum Confinement",
      "weeks_range": "สัปดาห์ที่ 1 - 4",
      "desc": "มาตราส่วนระดับนาโน S/V Ratio พลังงานพื้นผิว อุโมงค์ควอนตัม การกักขังเชิงควอนตัม DOS (0D-3D) กราฟีน และท่อนาโนคาร์บอน",
      "badge_color": "#10b981"
    },
    {
      "id": 2,
      "name": "Phase 2: สมบัติวัสดุนาโนและการสังเคราะห์",
      "en_name": "Nanomaterial Properties & Synthesis (Top-Down / Bottom-Up)",
      "weeks_range": "สัปดาห์ที่ 5 - 8",
      "desc": "พลาสมอนิกส์ LSPR, Tauc Plot, การขนส่งแบบบอลลิสติก, ของไหลแม่เหล็กนาโน, Reactive RF Magnetron Sputtering, Green Synthesis และสอบกลางภาค",
      "badge_color": "#3b82f6"
    },
    {
      "id": 3,
      "name": "Phase 3: การวิเคราะห์ลักษณะเฉพาะและการประยุกต์ใช้",
      "en_name": "Characterization (XRD/SEM/AFM) & Clean Energy/Agri Applications",
      "weeks_range": "สัปดาห์ที่ 9 - 12",
      "desc": "การเลี้ยวเบนรังสีเอกซ์ (XRD) กฎของแบรกก์ สมการเชอร์เรอร์, SEM/TEM/AFM, โซลาร์เซลล์สีย้อมไวแสง (DSSC), นาโนเซนเซอร์ และปรากฏการณ์ใบบัว",
      "badge_color": "#8b5cf6"
    },
    {
      "id": 4,
      "name": "Phase 4: ความปลอดภัยทางนาโนและสื่อนวัตกรรมการสอน",
      "en_name": "Nanosafety, Pedagogical Innovation & Micro-teaching",
      "weeks_range": "สัปดาห์ที่ 13 - 15",
      "desc": "พิษวิทยานาโนและมาตรฐาน NanoQ, คลินิกออกแบบสื่อนวัตกรรม/ชุดทดลองฟิสิกส์นาโน, การสาธิตการสอน (Micro-teaching) และสอบปลายภาค",
      "badge_color": "#f59e0b"
    }
  ],
  "weeks": [
    {
      "week": 1,
      "phase": 1,
      "title": "บทนำสู่นาโนเทคโนโลยีเชิงฟิสิกส์ และอัตราส่วนพื้นที่ผิวต่อปริมาตร (S/V Ratio)",
      "subtitle": "วิวัฒนาการจากไฟน์แมน มาตราส่วนนาโน S/V Ratio = 3/r พลังงานพื้นผิว และโครงสร้างนาโนในธรรมชาติ",
      "file": "lessons/week_01.html",
      "icon": "fas fa-cubes",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/chapter01_sv_ratio_3d_simulator.html",
      "extra_simulations": [
        "simulations/chapter01_lotus_sv_phenomenon.html",
        "simulations/chapter08_multiscale_universe.html"
      ],
      "worksheet_url": "data/worksheets/worksheet_week01_sv_ratio.html",
      "slide_url": "",
      "lab_codes": ["1.1.1", "1.1.2"]
    },
    {
      "week": 2,
      "phase": 1,
      "title": "ฟิสิกส์ควอนตัมพื้นฐานสำหรับโครงสร้างระดับนาโน และปรากฏการณ์อุโมงค์ควอนตัม",
      "subtitle": "ความยาวคลื่นเดอบรอยล์ สมการชเรอดิงเงอร์ในบ่อศักย์ และ Quantum Tunneling",
      "file": "lessons/week_02.html",
      "icon": "fas fa-atom",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/chapter02_quantum_confinement_cnt.html",
      "extra_simulations": [
        "simulations/chapter10_quantum_entanglement.html",
        "simulations/chapter08_wave_superposition.html"
      ],
      "slide_url": "",
      "lab_codes": ["1.2.1", "1.2.2"]
    },
    {
      "week": 3,
      "phase": 1,
      "title": "การกักขังเชิงควอนตัมและมิติของวัสดุนาโน (0D, 1D, 2D, 3D & DOS)",
      "subtitle": "Quantum Confinement รัศมีโบร์เอกซิตอน สมการของบรูส และความหนาแน่นของสถานะ (DOS)",
      "file": "lessons/week_03.html",
      "icon": "fas fa-layer-group",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/chapter02_quantum_confinement_cnt.html",
      "extra_simulations": [
        "simulations/chapter03_inbrowser_python_sandbox.html",
        "simulations/chapter08_matplotlib_2d_plotter.html"
      ],
      "slide_url": "",
      "lab_codes": ["1.3.1", "1.3.2"]
    },
    {
      "week": 4,
      "phase": 1,
      "title": "โครงสร้างผลึกระดับนาโน วัสดุคาร์บอนนาโน และวัสดุสองมิติ (Graphene & CNTs)",
      "subtitle": "แลตทิซ ดัชนีมิลเลอร์ ฟูลเลอรีน (C60) กราฟีน MoS2 และเวกเตอร์ไครัล (n, m) ของท่อนาโนคาร์บอน",
      "file": "lessons/week_04.html",
      "icon": "fas fa-project-diagram",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/chapter02_quantum_confinement_cnt.html",
      "extra_simulations": [
        "simulations/chapter09_xrd_crystal_bragg_lab.html",
        "simulations/voxel_lab.html"
      ],
      "slide_url": "",
      "lab_codes": ["1.4.1", "1.4.2"]
    },
    {
      "week": 5,
      "phase": 2,
      "title": "สมบัติทางแสงและพลาสมอนิกส์ระดับนาโน (Nanophotonics, LSPR & Tauc Plot)",
      "subtitle": "การเลื่อนไปทางสีน้ำเงิน (Blue Shift) การสั่นพ้องพลาสมอนที่พื้นผิวเฉพาะที่ (LSPR) และ UV-Vis Tauc Plot",
      "file": "lessons/week_05.html",
      "icon": "fas fa-sun",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/chapter02_quantum_confinement_cnt.html",
      "extra_simulations": [
        "simulations/chapter08_matplotlib_2d_plotter.html"
      ],
      "slide_url": "",
      "lab_codes": ["2.1.1", "2.1.2"]
    },
    {
      "week": 6,
      "phase": 2,
      "title": "สมบัติทางไฟฟ้า แม่เหล็ก ความร้อน และทางกลระดับนาโน (Ferrofluid & Ballistic)",
      "subtitle": "การขนส่งอิเล็กตรอนแบบบอลลิสติก Coulomb Blockade ภาวะซูเปอร์พาราแมกเนติก และของไหลแม่เหล็กนาโน",
      "file": "lessons/week_06.html",
      "icon": "fas fa-magnet",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/chapter10_bloch_sphere_qubit.html",
      "extra_simulations": [
        "simulations/chapter03_inbrowser_python_sandbox.html"
      ],
      "slide_url": "",
      "lab_codes": ["2.2.1", "2.2.2"]
    },
    {
      "week": 7,
      "phase": 2,
      "title": "การสังเคราะห์และขึ้นรูปโครงสร้างนาโน: แนวทาง Top-Down และ PVD Sputtering",
      "subtitle": "เปรียบเทียบ Top-Down กับ Bottom-Up, DC/RF Reactive Magnetron Sputtering และลิโทกราฟีระดับนาโน",
      "file": "lessons/week_07.html",
      "icon": "fas fa-bolt",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/chapter07_sputtering_pvd_lab.html",
      "extra_simulations": [
        "simulations/voxel_lab.html"
      ],
      "slide_url": "",
      "lab_codes": ["2.3.1", "2.3.2"]
    },
    {
      "week": 8,
      "phase": 2,
      "title": "การสังเคราะห์วัสดุนาโนแนวทาง Bottom-Up (Green Synthesis) และสอบกลางภาค",
      "subtitle": "Sol-Gel, CVD, การสังเคราะห์อนุภาคนาโน ZnO/AgNPs ด้วยสารสกัดพืชท้องถิ่น และสอบวัดผลกลางภาคเรียน (17.5%)",
      "file": "lessons/week_08.html",
      "icon": "fas fa-file-signature",
      "is_exam": true,
      "hours": "4 ชั่วโมง (ปฏิบัติการเคมีสีเขียว + สอบกลางภาค)",
      "simulation_url": "simulations/chapter01_sv_ratio_3d_simulator.html",
      "extra_simulations": [],
      "slide_url": "",
      "lab_codes": ["2.4.1"]
    },
    {
      "week": 9,
      "phase": 3,
      "title": "การวิเคราะห์โครงสร้างผลึกระดับนาโนด้วยการเลี้ยวเบนรังสีเอกซ์ (XRD)",
      "subtitle": "กฎการเลี้ยวเบนของแบรกก์ (2d sinθ = nλ) และการคำนวณขนาดผลึกนาโนด้วยสมการเชอร์เรอร์ (Scherrer Equation)",
      "file": "lessons/week_09.html",
      "icon": "fas fa-x-ray",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/chapter09_xrd_crystal_bragg_lab.html",
      "extra_simulations": [
        "simulations/chapter03_inbrowser_python_sandbox.html"
      ],
      "slide_url": "",
      "lab_codes": ["3.1.1", "3.1.2"]
    },
    {
      "week": 10,
      "phase": 3,
      "title": "กล้องจุลทรรศน์อิเล็กตรอนและกล้องจุลทรรศน์หัววัดส่องกราด (SEM, TEM, STM, AFM)",
      "subtitle": "อันตรกิริยาของลำอิเล็กตรอน การวิเคราะห์ธาตุด้วย EDS แรงแวนเดอร์วาลส์ใน AFM และการวัดการกระจายขนาดอนุภาค",
      "file": "lessons/week_10.html",
      "icon": "fas fa-microscope",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/chapter01_sec0_ar_metrology.html",
      "extra_simulations": [
        "simulations/chapter08_matplotlib_2d_plotter.html"
      ],
      "slide_url": "",
      "lab_codes": ["3.2.1", "3.2.2"]
    },
    {
      "week": 11,
      "phase": 3,
      "title": "นาโนเทคโนโลยีด้านพลังงานสะอาดและตัวเร่งปฏิกิริยาเชิงแสง (DSSC & Photocatalysis)",
      "subtitle": "โซลาร์เซลล์สีย้อมไวแสง (DSSC) โซลาร์เซลล์เพอรอฟสไกต์ Supercapacitors และการเร่งปฏิกิริยาเชิงแสงของ TiO2/ZnO",
      "file": "lessons/week_11.html",
      "icon": "fas fa-solar-panel",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/chapter02_quantum_confinement_cnt.html",
      "extra_simulations": [
        "simulations/chapter10_project_roadmap.html"
      ],
      "slide_url": "",
      "lab_codes": ["3.3.1", "3.3.2"]
    },
    {
      "week": 12,
      "phase": 3,
      "title": "นาโนเซนเซอร์ และนาโนเทคโนโลยีเพื่อการเกษตรและสิ่งแวดล้อม (Lotus Effect)",
      "subtitle": "นาโนเซนเซอร์ตรวจวัดแก๊สและชีวโมเลกุล ถ่านชีวภาพรูพรุนนาโน และการวัดมุมสัมผัสหยดน้ำ (Contact Angle)",
      "file": "lessons/week_12.html",
      "icon": "fas fa-seedling",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/chapter01_lotus_sv_phenomenon.html",
      "extra_simulations": [
        "simulations/chapter09_mediapipe_vision.html"
      ],
      "slide_url": "",
      "lab_codes": ["3.4.1", "3.4.2"]
    },
    {
      "week": 13,
      "phase": 4,
      "title": "ความปลอดภัยทางนาโน (Nanosafety) พิษวิทยานาโน มาตรฐาน NanoQ และจริยธรรม",
      "subtitle": "ช่องทางการรับสัมผัสอนุภาคนาโน กลไกความเป็นพิษระดับเซลล์ แนวปฏิบัติความปลอดภัย และคู่มือชุดทดลองในโรงเรียน",
      "file": "lessons/week_13.html",
      "icon": "fas fa-shield-virus",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/chapter10_project_roadmap_generator.html",
      "extra_simulations": [],
      "slide_url": "",
      "lab_codes": ["4.1.1", "4.1.2"]
    },
    {
      "week": 14,
      "phase": 4,
      "title": "การออกแบบสื่อนวัตกรรมและกิจกรรมการเรียนรู้ฟิสิกส์เรื่องนาโนเทคโนโลยี",
      "subtitle": "คลินิกพัฒนาชุดทดลองต้นทุนต่ำ แบบจำลอง 3 มิติจากการพิมพ์ 3 มิติ (STL) สื่อ WebAR และแผนจัดการเรียนรู้ STEM",
      "file": "lessons/week_14.html",
      "icon": "fas fa-chalkboard-teacher",
      "is_exam": false,
      "hours": "4 ชั่วโมง (บรรยาย 2 ชม. + ปฏิบัติ 2 ชม.)",
      "simulation_url": "simulations/voxel_lab.html",
      "extra_simulations": [
        "simulations/chapter09_xrd_crystal_bragg_lab.html",
        "simulations/chapter10_thesis_formatter.html"
      ],
      "slide_url": "",
      "lab_codes": ["4.2.1", "4.2.2"]
    },
    {
      "week": 15,
      "phase": 4,
      "title": "การนำเสนอสื่อนวัตกรรมการเรียนรู้นาโนเทคโนโลยี (Micro-teaching) และสอบปลายภาค",
      "subtitle": "สาธิตการจัดการเรียนรู้ นิทรรศการนวัตกรรมสื่อนาโนสำหรับครูฟิสิกส์ สะท้อนคิด (AAR) และสอบวัดผลปลายภาคเรียน (17.5%)",
      "file": "lessons/week_15.html",
      "icon": "fas fa-trophy",
      "is_exam": true,
      "hours": "4 ชั่วโมง (นำเสนอผลงาน Micro-teaching + สอบปลายภาค)",
      "simulation_url": "simulations/chapter10_innovation_gallery.html",
      "extra_simulations": [
        "simulations/chapter10_poster_pitch_exam.html"
      ],
      "slide_url": "",
      "lab_codes": ["4.3.1", "4.3.2"]
    }
  ]
}

(DATA_DIR / 'course_manifest.json').write_text(
    json.dumps(course_manifest, ensure_ascii=False, indent=2), encoding='utf-8'
)

# 2. simulators_catalog.json
simulators_catalog = [
  {
    "file": "chapter01_sv_ratio_3d_simulator.html",
    "path": "simulations/chapter01_sv_ratio_3d_simulator.html",
    "prefix": "chapter01",
    "category": "บทที่ 1: มาตราส่วนนาโน & พื้นที่ผิวต่อปริมาตร (S/V Ratio)",
    "title": "3D Nanoscale S/V Ratio & Surface Energy Simulator (ลูกบาศก์ ทรงกลม แท่งนาโน)"
  },
  {
    "file": "chapter01_lotus_sv_phenomenon.html",
    "path": "simulations/chapter01_lotus_sv_phenomenon.html",
    "prefix": "chapter01",
    "category": "บทที่ 1: มาตราส่วนนาโน & พื้นที่ผิวต่อปริมาตร (S/V Ratio)",
    "title": "Phenomenon-Based Learning: ปรากฏการณ์ใบบัว ปีกผีเสื้อมอร์โฟ และ S/V Ratio = 3/r"
  },
  {
    "file": "chapter02_quantum_confinement_cnt.html",
    "path": "simulations/chapter02_quantum_confinement_cnt.html",
    "prefix": "chapter02",
    "category": "บทที่ 2-5: การกักขังเชิงควอนตัม DOS และท่อนาโนคาร์บอน",
    "title": "3D Quantum Dot Confinement (Brus Equation), DOS (0D-3D) & CNT Chiral Vector (n,m)"
  },
  {
    "file": "chapter07_sputtering_pvd_lab.html",
    "path": "simulations/chapter07_sputtering_pvd_lab.html",
    "prefix": "chapter07",
    "category": "บทที่ 7: การเคลือบฟิล์มบางเชิงกายภาพ (PVD & Sputtering)",
    "title": "3D Reactive RF Magnetron Sputtering & Thin-Film Growth Simulator"
  },
  {
    "file": "chapter09_xrd_crystal_bragg_lab.html",
    "path": "simulations/chapter09_xrd_crystal_bragg_lab.html",
    "prefix": "chapter09",
    "category": "บทที่ 9: การเลี้ยวเบนรังสีเอกซ์ (XRD, Bragg & Scherrer)",
    "title": "3D XRD Crystal Structure, Bragg's Law, Scherrer Equation & Binary STL 3D Print Export"
  },
  {
    "file": "voxel_lab.html",
    "path": "simulations/voxel_lab.html",
    "prefix": "chapter14",
    "category": "บทที่ 14: การออกแบบสื่อ 3 มิติและการพิมพ์ 3 มิติ (STL)",
    "title": "3D Voxel Nanostructure Builder & Binary STL Exporter"
  },
  {
    "file": "chapter03_inbrowser_python_sandbox.html",
    "path": "simulations/chapter03_inbrowser_python_sandbox.html",
    "prefix": "chapter03",
    "category": "เครื่องมือคำนวณทางฟิสิกส์นาโน (Python Scientific Sandbox)",
    "title": "Python 3 Live Sandbox สำหรับคำนวณฟังก์ชัน DOS, สมการบรูส และเชอร์เรอร์"
  },
  {
    "file": "chapter08_matplotlib_2d_plotter.html",
    "path": "simulations/chapter08_matplotlib_2d_plotter.html",
    "prefix": "chapter05",
    "category": "เครื่องมือพล็อตกราฟสเปกตรัม (Tauc Plot & XRD Peak Plotter)",
    "title": "2D Scientific Graph Plotter สำหรับพล็อตกราฟ Tauc Plot และฮิสโทแกรมขนาดอนุภาคนาโน"
  },
  {
    "file": "chapter10_bloch_sphere_qubit.html",
    "path": "simulations/chapter10_bloch_sphere_qubit.html",
    "prefix": "chapter06",
    "category": "บทที่ 6: สปินอิเล็กตรอนและควอนตัมระดับนาโน",
    "title": "3D Bloch Sphere & Quantum Spin State Visualizer"
  },
  {
    "file": "hand_detect.html",
    "path": "simulations/mediapipe_hands/hand_detect.html",
    "prefix": "mediapipe",
    "category": "AR MediaPipe Hand Tracking (ควบคุมโครงสร้างอะตอมด้วยมือ)",
    "title": "AR 2-Hand 21-Joint Gesture Sensor Lab"
  },
  {
    "file": "ultimate.html",
    "path": "simulations/mediapipe_hands/ultimate.html",
    "prefix": "mediapipe",
    "category": "AR MediaPipe Hand Tracking (ควบคุมโครงสร้างอะตอมด้วยมือ)",
    "title": "Ultimate 3D Nanoparticle & Quantum Field Arena (MediaPipe Hands)"
  }
]

(DATA_DIR / 'simulators_catalog.json').write_text(
    json.dumps(simulators_catalog, ensure_ascii=False, indent=2), encoding='utf-8'
)

# 3. rubrics_criteria.json (Aligned 100% with มคอ 3 นาโนเทคโน.docx Section 5.4)
rubrics_criteria = {
  "rubrics": [
    {
      "id": "rubric_nanophysics_concept",
      "title": "1. ความถูกต้องของมโนทัศน์ทางฟิสิกส์ระดับนาโน (8%)",
      "criteria": [
        {
          "name": "ความถูกต้องของหลักการ สมการ และปรากฏการณ์ระดับนาโน (8%)",
          "weight": 32,
          "levels": {
            "excellent": "อธิบายหลักการ สมการ และปรากฏการณ์ระดับนาโนได้ถูกต้องแม่นยำครบถ้วน ไม่ก่อให้เกิดมโนทัศน์คลาดเคลื่อนแก่ผู้เรียน (ระดับ 4)",
            "good": "อธิบายหลักการทางฟิสิกส์ระดับนาโนได้ถูกต้องเป็นส่วนใหญ่ มีจุดคลาดเคลื่อนเล็กน้อยในรายละเอียดรอง (ระดับ 3)",
            "fair": "อธิบายหลักการพื้นฐานได้บางส่วน แต่ยังขาดความเชื่อมโยงเชิงฟิสิกส์หรือมีมโนทัศน์คลาดเคลื่อนบางประเด็น (ระดับ 2)",
            "poor": "อธิบายหลักการทางฟิสิกส์ระดับนาโนผิดพลาดในสาระสำคัญ ไม่สามารถเชื่อมโยงทฤษฎีได้ (ระดับ 1)"
          }
        }
      ]
    },
    {
      "id": "rubric_innovation_media",
      "title": "2. ความคิดสร้างสรรค์และคุณภาพของสื่อนวัตกรรม/ชุดทดลอง (7%)",
      "criteria": [
        {
          "name": "คุณภาพสื่อนวัตกรรม ความปลอดภัย และความทนทาน (7%)",
          "weight": 28,
          "levels": {
            "excellent": "สื่อ/ชุดทดลองแปลงปรากฏการณ์ระดับนาโนที่มองไม่เห็นให้เป็นรูปธรรมได้อย่างโดดเด่น ปลอดภัย ใช้งานได้จริงและทนทาน (ระดับ 4)",
            "good": "สื่อ/ชุดทดลองช่วยให้เห็นภาพระดับนาโนได้ชัดเจน มีความปลอดภัยและนำไปใช้ในชั้นเรียนได้ดี (ระดับ 3)",
            "fair": "สื่อ/ชุดทดลองใช้งานได้ในระดับพื้นฐาน แต่ยังขาดความชัดเจนในการสื่อความหมายหรือต้องปรับปรุงด้านความปลอดภัย (ระดับ 2)",
            "poor": "สื่อ/ชุดทดลองไม่สามารถทำงานได้ตามวัตถุประสงค์ หรือมีความเสี่ยงด้านความปลอดภัย (ระดับ 1)"
          }
        }
      ]
    },
    {
      "id": "rubric_active_lesson_plan",
      "title": "3. การออกแบบแผนจัดกิจกรรมการเรียนรู้เชิงรุก (5%)",
      "criteria": [
        {
          "name": "การออกแบบกิจกรรมสืบสอบ (Inquiry/STEM) และการวัดผล (5%)",
          "weight": 20,
          "levels": {
            "excellent": "กิจกรรมการเรียนรู้เน้นการสืบสอบ (Inquiry/STEM) สอดคล้องกับตัวชี้วัด มีการวัดผลที่ตรงกับจุดประสงค์อย่างเป็นระบบ (ระดับ 4)",
            "good": "กิจกรรมการเรียนรู้ส่งเสริมการมีส่วนร่วมของผู้เรียนและมีการวัดประเมินผลสอดคล้องกับเนื้อหา (ระดับ 3)",
            "fair": "กิจกรรมการเรียนรู้ยังเน้นการบรรยายเป็นหลัก การวัดประเมินผลครอบคลุมเนื้อหาเพียงบางส่วน (ระดับ 2)",
            "poor": "แผนการจัดการเรียนรู้ขาดความเชื่อมโยงระหว่างจุดประสงค์ กิจกรรม และการวัดผล (ระดับ 1)"
          }
        }
      ]
    },
    {
      "id": "rubric_microteaching",
      "title": "4. ทักษะการสื่อสารและการสาธิตการสอน Micro-teaching (5%)",
      "criteria": [
        {
          "name": "การสื่อสาร การตั้งคำถามกระตุ้นคิด และการบริหารเวลา (5%)",
          "weight": 20,
          "levels": {
            "excellent": "สื่อสารชัดเจน น่าสนใจ บริหารเวลาดีเยี่ยม ตั้งคำถามกระตุ้นคิดและตอบข้อซักถามเชิงลึกได้อย่างแม่นยำ (ระดับ 4)",
            "good": "สื่อสารชัดเจน ลำดับขั้นตอนการสอนดี ตอบคำถามได้ถูกต้องเป็นส่วนใหญ่ (ระดับ 3)",
            "fair": "สื่อสารเข้าใจได้ในระดับพื้นฐาน การบริหารเวลาหรือการตอบคำถามยังไม่คล่องตัว (ระดับ 2)",
            "poor": "สื่อสารสับสน ขาดการเตรียมความพร้อมในการสาธิตและไม่สามารถตอบคำถามหลักได้ (ระดับ 1)"
          }
        }
      ]
    }
  ]
}

(DATA_DIR / 'rubrics_criteria.json').write_text(
    json.dumps(rubrics_criteria, ensure_ascii=False, indent=2), encoding='utf-8'
)
print("Generated course_manifest.json, simulators_catalog.json, rubrics_criteria.json")
