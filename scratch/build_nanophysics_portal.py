#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Adapts the 41249CS2027 Portal Architecture (index.html, admin.php, ai-agent.js,
tqf3.html, README.md, MASTER_PLAN.md, course.md) for:
  Course 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology)
  Faculty of Science and Technology, Rambhai Barni Rajabhat University (RBRU)
"""
from pathlib import Path

ROOT = Path('/Users/chewathassana/Downloads/nanophysics2027')
CS_ROOT = Path('/Applications/XAMPP/xamppfiles/htdocs/G2_Education_Curriculum_Exam/41249CS2027')

# -------------------------------------------------------------------------
# 1. Build index.html from 41249CS2027/index.html template
# -------------------------------------------------------------------------
cs_index = (CS_ROOT / 'index.html').read_text(encoding='utf-8')

replacements_index = [
    (
        '<title>4124941 วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์ | RBRU Smart Science Learning Hub</title>',
        '<title>4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology) | RBRU Smart Science Learning Hub</title>'
    ),
    (
        '                                CS\n                            </div>',
        '                                NP\n                            </div>'
    ),
    (
        '                            4124941 CS2027',
        '                            4014971 NANO2027'
    ),
    (
        '                            วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์ • มรภ.รำไพพรรณี',
        '                            นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology) • มรภ.รำไพพรรณี'
    ),
    (
        '<span>บทเรียน 16 สัปดาห์</span>',
        '<span>บทเรียน 15 สัปดาห์</span>'
    ),
    (
        '<span>180 Labs & ตำรา</span>',
        '<span>ปฏิบัติการ & มคอ.3</span>'
    ),
    (
        '<i class="fa-solid fa-book-open mr-2 text-blue-500"></i> บทเรียน 16 สัปดาห์',
        '<i class="fa-solid fa-book-open mr-2 text-blue-500"></i> บทเรียน 15 สัปดาห์'
    ),
    (
        '<i class="fa-solid fa-flask mr-2 text-amber-500"></i> 180 Labs & ตำรา',
        '<i class="fa-solid fa-flask mr-2 text-amber-500"></i> ปฏิบัติการ & มคอ.3'
    ),
    (
        '🏛️ คณะวิทยาศาสตร์และเทคโนโลยี ร่วมกับ คณะครุศาสตร์ มหาวิทยาลัยราชภัฏรำไพพรรณี • หลักสูตร ค.บ. วิทยาศาสตร์ทั่วไป (4 ปี) • วิทยาการคำนวณ 4 เสาหลัก (Decomposition, Pattern, Abstraction, Algorithm) • Virtual AR 3D Lab Simulation',
        '🏛️ คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี • หลักสูตรครุศาสตรบัณฑิต สาขาวิชาฟิสิกส์ ชั้นปีที่ 4 (Sec. 1) • รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ 3(2-2-5) • อาคาร 9 ห้อง 9202 วันอังคาร 13:30–17:30 น. • 3D XRD & Reactive RF Magnetron Sputtering Virtual Lab'
    ),
    (
        '<i class="fa-solid fa-graduation-cap"></i> รายวิชา 4124941 • 3(2-2-5) หน่วยกิต',
        '<i class="fa-solid fa-atom"></i> รายวิชา 4014971 • 3(2-2-5) หน่วยกิต • ภาคเรียนที่ 2/2569'
    ),
    (
        '''                        <h1 class="text-3xl sm:text-4xl lg:text-5xl font-heading font-extrabold tracking-tight text-slate-900 dark:text-white leading-tight">
                            วิทยาการคำนวณสำหรับ<br>
                            <span class="bg-clip-text text-transparent bg-gradient-to-r from-brand-600 via-cyan-500 to-indigo-600 dark:from-cyan-400 dark:via-blue-400 dark:to-indigo-300">
                                การสอนวิทยาศาสตร์
                            </span>
                        </h1>''',
        '''                        <h1 class="text-3xl sm:text-4xl lg:text-5xl font-heading font-extrabold tracking-tight text-slate-900 dark:text-white leading-tight">
                            นาโนเทคโนโลยี<br>
                            <span class="bg-clip-text text-transparent bg-gradient-to-r from-brand-600 via-cyan-500 to-indigo-600 dark:from-cyan-400 dark:via-blue-400 dark:to-indigo-300">
                                เชิงฟิสิกส์ (Physical Nanotechnology)
                            </span>
                        </h1>'''
    ),
    (
        '''                        <p class="text-base sm:text-lg text-slate-600 dark:text-slate-300 font-sans leading-relaxed">
                            ระบบนิเวศการเรียนรู้ดิจิทัลแบบไฮบริด (Hybrid OBE Learning Platform) ผสานแนวคิด <strong>Computational Thinking</strong> 4 เสาหลัก, ห้องทดลองจำลอง 3D Virtual Lab, สื่อ Augmented Reality (AR) และเครื่องมือ AI Pedagogical Copilot เพื่อเตรียมนิสิต-นักศึกษาครูวิทยาศาสตร์สู่ครูยุคดิจิทัล
                        </p>''',
        '''                        <p class="text-base sm:text-lg text-slate-600 dark:text-slate-300 font-sans leading-relaxed">
                            ระบบนิเวศการเรียนรู้ดิจิทัลตามแนวทาง <strong>Outcome-Based Education (OBE)</strong> บูรณาการทฤษฎีฟิสิกส์ระดับนาโน อัตราส่วนพื้นที่ผิวต่อปริมาตร การกักขังเชิงควอนตัม การสังเคราะห์ฟิล์มบาง PVD Sputtering และการวิเคราะห์ด้วย XRD/SEM/AFM ร่วมกับห้องปฏิบัติการจำลอง 3 มิติ เพื่อสร้างสรรค์นวัตกรรมสื่อการสอนฟิสิกส์
                        </p>'''
    ),
    (
        '''                            <div class="p-3.5 rounded-2xl glass-card border border-slate-200 dark:border-slate-800 text-center">
                                <div class="text-2xl font-tech font-bold text-brand-600 dark:text-cyan-400">16</div>
                                <div class="text-xs text-slate-500 font-heading">สัปดาห์การเรียนรู้</div>
                            </div>
                            <div class="p-3.5 rounded-2xl glass-card border border-slate-200 dark:border-slate-800 text-center">
                                <div class="text-2xl font-tech font-bold text-emerald-600 dark:text-emerald-400">30</div>
                                <div class="text-xs text-slate-500 font-heading">ชุด Pre/Post Test</div>
                            </div>
                            <div class="p-3.5 rounded-2xl glass-card border border-slate-200 dark:border-slate-800 text-center">
                                <div class="text-2xl font-tech font-bold text-indigo-600 dark:text-indigo-400">137+</div>
                                <div class="text-xs text-slate-500 font-heading">แบบจำลอง 3D AR</div>
                            </div>
                            <div class="p-3.5 rounded-2xl glass-card border border-slate-200 dark:border-slate-800 text-center">
                                <div class="text-2xl font-tech font-bold text-amber-600 dark:text-amber-400">180</div>
                                <div class="text-xs text-slate-500 font-heading">ปฏิบัติการ & ใบงาน</div>
                            </div>''',
        '''                            <div class="p-3.5 rounded-2xl glass-card border border-slate-200 dark:border-slate-800 text-center">
                                <div class="text-2xl font-tech font-bold text-brand-600 dark:text-cyan-400">15</div>
                                <div class="text-xs text-slate-500 font-heading">สัปดาห์การเรียนรู้</div>
                            </div>
                            <div class="p-3.5 rounded-2xl glass-card border border-slate-200 dark:border-slate-800 text-center">
                                <div class="text-2xl font-tech font-bold text-emerald-600 dark:text-emerald-400">30</div>
                                <div class="text-xs text-slate-500 font-heading">ชุด Pre/Post Test</div>
                            </div>
                            <div class="p-3.5 rounded-2xl glass-card border border-slate-200 dark:border-slate-800 text-center">
                                <div class="text-2xl font-tech font-bold text-indigo-600 dark:text-indigo-400">12+</div>
                                <div class="text-xs text-slate-500 font-heading">3D & AR Nano Labs</div>
                            </div>
                            <div class="p-3.5 rounded-2xl glass-card border border-slate-200 dark:border-slate-800 text-center">
                                <div class="text-2xl font-tech font-bold text-amber-600 dark:text-amber-400">135</div>
                                <div class="text-xs text-slate-500 font-heading">ชั่วโมงเรียนรู้รวม</div>
                            </div>'''
    ),
    (
        '''                            <a href="มคอ3_4124941_วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์.docx" download class="p-3.5 rounded-2xl border border-slate-200 dark:border-slate-800 text-slate-600 dark:text-slate-300 hover:text-brand-600 dark:hover:text-cyan-400 transition" title="ดาวน์โหลด มคอ.3 (.docx)">
                                <i class="fa-solid fa-file-word text-lg text-blue-600"></i>
                            </a>''',
        '''                            <a href="tqf3.html" class="px-5 py-3.5 rounded-2xl bg-amber-500 hover:bg-amber-400 text-slate-950 font-heading font-bold shadow-md transition flex items-center gap-2" title="เปิดหน้าเว็บรายละเอียดของรายวิชา มคอ.3 รูปแบบ OBE">
                                <i class="fa-solid fa-file-lines"></i>
                                <span>รายละเอียดวิชา (มคอ.3 OBE)</span>
                            </a>
                            <a href="มคอ3_4014971_นาโนเทคโนโลยีเชิงฟิสิกส์.docx" download class="p-3.5 rounded-2xl border border-slate-200 dark:border-slate-800 text-slate-600 dark:text-slate-300 hover:text-brand-600 dark:hover:text-cyan-400 transition" title="ดาวน์โหลด มคอ.3 (.docx)">
                                <i class="fa-solid fa-file-word text-lg text-blue-600"></i>
                            </a>'''
    ),
    (
        '''                        <!-- 4 Quick Launch Simulators -->
                        <div class="space-y-2.5 font-heading">
                            <!-- Mission Maps (Coding4Kids) -->
                            <div onclick="openSimulatorModal('simulations/coding4kid/mission-maps.html', 'Mission Maps & Algorithm Simulator (Coding4Kids)')" 
                                 class="p-3 rounded-2xl bg-slate-800/80 hover:bg-slate-800 border border-slate-700/80 hover:border-cyan-500/50 cursor-pointer transition flex items-center justify-between group">
                                <div class="flex items-center gap-3">
                                    <div class="w-9 h-9 rounded-xl bg-emerald-500/20 text-emerald-400 flex items-center justify-center font-bold">
                                        <i class="fa-solid fa-robot"></i>
                                    </div>
                                    <div>
                                        <div class="text-sm font-semibold text-white group-hover:text-emerald-400 transition">Mission Maps ภารกิจหุ่นยนต์</div>
                                        <div class="text-[11px] text-slate-400">Coding4Kids • แผนที่ 5x5/6x6/8x8 & อัลกอริทึม</div>
                                    </div>
                                </div>
                                <i class="fa-solid fa-play text-xs text-slate-500 group-hover:text-emerald-400 transition"></i>
                            </div>

                            <!-- AR MediaPipe 2-Hand Sensor -->
                            <div onclick="openSimulatorModal('simulations/mediapipe_hands/hand_detect.html', 'AR MediaPipe 2-Hand Gesture Sensor Lab')" 
                                 class="p-3 rounded-2xl bg-slate-800/80 hover:bg-slate-800 border border-slate-700/80 hover:border-cyan-500/50 cursor-pointer transition flex items-center justify-between group">
                                <div class="flex items-center gap-3">
                                    <div class="w-9 h-9 rounded-xl bg-cyan-500/20 text-cyan-400 flex items-center justify-center font-bold">
                                        <i class="fa-solid fa-hand"></i>
                                    </div>
                                    <div>
                                        <div class="text-sm font-semibold text-white group-hover:text-cyan-400 transition">AR 2-Hand Sensor Lab</div>
                                        <div class="text-[11px] text-slate-400">MediaPipe Hands • ตรวจจับมือ 2 ข้าง 21 จุด</div>
                                    </div>
                                </div>
                                <i class="fa-solid fa-play text-xs text-slate-500 group-hover:text-cyan-400 transition"></i>
                            </div>

                            <!-- AR MediaPipe SHM Pendulum -->
                            <div onclick="openSimulatorModal('simulations/mediapipe_hands/shm.html', 'AR MediaPipe 3D Pendulum Physics Lab')" 
                                 class="p-3 rounded-2xl bg-slate-800/80 hover:bg-slate-800 border border-slate-700/80 hover:border-cyan-500/50 cursor-pointer transition flex items-center justify-between group">
                                <div class="flex items-center gap-3">
                                    <div class="w-9 h-9 rounded-xl bg-indigo-500/20 text-indigo-400 flex items-center justify-center font-bold">
                                        <i class="fa-solid fa-stopwatch-20"></i>
                                    </div>
                                    <div>
                                        <div class="text-sm font-semibold text-white group-hover:text-indigo-400 transition">AR 3D Pendulum Physics</div>
                                        <div class="text-[11px] text-slate-400">Three.js + MediaPipe • ลูกตุ้ม SHM คุมด้วยมือ</div>
                                    </div>
                                </div>
                                <i class="fa-solid fa-play text-xs text-slate-500 group-hover:text-indigo-400 transition"></i>
                            </div>

                            <!-- AR MediaPipe Friction Incline Plane -->
                            <div onclick="openSimulatorModal('simulations/mediapipe_hands/lab_incline.html', 'AR MediaPipe Friction Incline Plane Kinematics')" 
                                 class="p-3 rounded-2xl bg-slate-800/80 hover:bg-slate-800 border border-slate-700/80 hover:border-cyan-500/50 cursor-pointer transition flex items-center justify-between group">
                                <div class="flex items-center gap-3">
                                    <div class="w-9 h-9 rounded-xl bg-amber-500/20 text-amber-400 flex items-center justify-center font-bold">
                                        <i class="fa-solid fa-ruler-combined"></i>
                                    </div>
                                    <div>
                                        <div class="text-sm font-semibold text-white group-hover:text-amber-400 transition">AR Friction Incline Plane</div>
                                        <div class="text-[11px] text-slate-400">MediaPipe • ปรับมุมระนาบเอียงด้วยฝ่ามือ</div>
                                    </div>
                                </div>
                                <i class="fa-solid fa-play text-xs text-slate-500 group-hover:text-amber-400 transition"></i>
                            </div>
                        </div>''',
        '''                        <!-- 4 Quick Launch Nanophysics Simulators -->
                        <div class="space-y-2.5 font-heading">
                            <!-- 1. 3D Nanoscale S/V Ratio Simulator -->
                            <div onclick="openSimulatorModal('simulations/chapter01_sv_ratio_3d_simulator.html', '3D Nanoscale S/V Ratio & Surface Energy Simulator')" 
                                 class="p-3 rounded-2xl bg-slate-800/80 hover:bg-slate-800 border border-slate-700/80 hover:border-cyan-500/50 cursor-pointer transition flex items-center justify-between group">
                                <div class="flex items-center gap-3">
                                    <div class="w-9 h-9 rounded-xl bg-emerald-500/20 text-emerald-400 flex items-center justify-center font-bold">
                                        <i class="fa-solid fa-cubes"></i>
                                    </div>
                                    <div>
                                        <div class="text-sm font-semibold text-white group-hover:text-emerald-400 transition">3D Nanoscale S/V Ratio Lab</div>
                                        <div class="text-[11px] text-slate-400">ปฏิบัติการที่ 1 • พื้นที่ผิวต่อปริมาตร & พลังงานพื้นผิว</div>
                                    </div>
                                </div>
                                <i class="fa-solid fa-play text-xs text-slate-500 group-hover:text-emerald-400 transition"></i>
                            </div>

                            <!-- 2. 3D Quantum Confinement & CNT Lab -->
                            <div onclick="openSimulatorModal('simulations/chapter02_quantum_confinement_cnt.html', '3D Quantum Dot Confinement, DOS & Carbon Nanotube Lab')" 
                                 class="p-3 rounded-2xl bg-slate-800/80 hover:bg-slate-800 border border-slate-700/80 hover:border-cyan-500/50 cursor-pointer transition flex items-center justify-between group">
                                <div class="flex items-center gap-3">
                                    <div class="w-9 h-9 rounded-xl bg-cyan-500/20 text-cyan-400 flex items-center justify-center font-bold">
                                        <i class="fa-solid fa-atom"></i>
                                    </div>
                                    <div>
                                        <div class="text-sm font-semibold text-white group-hover:text-cyan-400 transition">3D Quantum Dot & CNT (n,m)</div>
                                        <div class="text-[11px] text-slate-400">ปฏิบัติการที่ 2–5 • สมการบรูส, DOS (0D-3D) & กราฟีน</div>
                                    </div>
                                </div>
                                <i class="fa-solid fa-play text-xs text-slate-500 group-hover:text-cyan-400 transition"></i>
                            </div>

                            <!-- 3. 3D Reactive RF Magnetron Sputtering -->
                            <div onclick="openSimulatorModal('simulations/chapter07_sputtering_pvd_lab.html', '3D Reactive RF Magnetron Sputtering PVD Simulator')" 
                                 class="p-3 rounded-2xl bg-slate-800/80 hover:bg-slate-800 border border-slate-700/80 hover:border-cyan-500/50 cursor-pointer transition flex items-center justify-between group">
                                <div class="flex items-center gap-3">
                                    <div class="w-9 h-9 rounded-xl bg-indigo-500/20 text-indigo-400 flex items-center justify-center font-bold">
                                        <i class="fa-solid fa-bolt"></i>
                                    </div>
                                    <div>
                                        <div class="text-sm font-semibold text-white group-hover:text-indigo-400 transition">3D RF Magnetron Sputtering</div>
                                        <div class="text-[11px] text-slate-400">ปฏิบัติการที่ 7 • พลาสมาสุญญากาศ & การเคลือบฟิล์มบาง</div>
                                    </div>
                                </div>
                                <i class="fa-solid fa-play text-xs text-slate-500 group-hover:text-indigo-400 transition"></i>
                            </div>

                            <!-- 4. 3D XRD Crystal Structure & Bragg/Scherrer -->
                            <div onclick="openSimulatorModal('simulations/chapter09_xrd_crystal_bragg_lab.html', '3D XRD Crystal Structure, Bragg Law & Scherrer Simulator')" 
                                 class="p-3 rounded-2xl bg-slate-800/80 hover:bg-slate-800 border border-slate-700/80 hover:border-cyan-500/50 cursor-pointer transition flex items-center justify-between group">
                                <div class="flex items-center gap-3">
                                    <div class="w-9 h-9 rounded-xl bg-amber-500/20 text-amber-400 flex items-center justify-center font-bold">
                                        <i class="fa-solid fa-x-ray"></i>
                                    </div>
                                    <div>
                                        <div class="text-sm font-semibold text-white group-hover:text-amber-400 transition">3D XRD Crystal & Scherrer Lab</div>
                                        <div class="text-[11px] text-slate-400">ปฏิบัติการที่ 9 • กฎของแบรกก์ สมการเชอร์เรอร์ & ส่งออก STL</div>
                                    </div>
                                </div>
                                <i class="fa-solid fa-play text-xs text-slate-500 group-hover:text-amber-400 transition"></i>
                            </div>
                        </div>'''
    ),
    (
        '''                        <!-- Card 1: Mission Maps (Coding4Kids) -->
                        <div x-show="arTab === 'all' || arTab === 'coding4kid'" x-transition class="p-5 rounded-3xl bg-slate-900/90 border border-slate-800 hover:border-emerald-500/50 transition-all flex flex-col justify-between group shadow-xl">
                            <div>
                                <div class="flex justify-between items-start mb-3">
                                    <div class="w-12 h-12 rounded-2xl bg-gradient-to-tr from-emerald-500 to-teal-400 text-slate-950 flex items-center justify-center text-xl shadow-lg shadow-emerald-500/20 group-hover:scale-110 transition duration-300">
                                        <i class="fa-solid fa-map-location-dot"></i>
                                    </div>
                                    <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 text-[10px] font-bold font-mono">Mission Map</span>
                                </div>
                                <h4 class="font-heading font-bold text-base text-white group-hover:text-emerald-400 transition">Mission Maps &amp; Simulator</h4>
                                <div class="text-[11px] text-emerald-400/80 font-mono mb-2">Coding4Kids • แผนที่ภารกิจหุ่นยนต์ 5x5/6x6/8x8</div>
                                <p class="text-xs text-slate-400 font-sans leading-relaxed line-clamp-3 mb-4">
                                    จำลองการเคลื่อนที่ของหุ่นยนต์บนตารางกริด ฝึกเขียนคำสั่งอัลกอริทึม เลี้ยวซ้าย ขวา เดินหน้า ลูป และเก็บสมบัติแก้ปัญหา
                                </p>
                            </div>
                            <div class="flex gap-2 pt-3 border-t border-slate-800/80">
                                <button onclick="openSimulatorModal('simulations/coding4kid/mission-maps.html', 'Mission Maps & Algorithm Simulator (Coding4Kids)')" class="flex-1 py-2 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-heading font-bold text-xs flex items-center justify-center gap-1.5 transition active:scale-95">
                                    <i class="fa-solid fa-play text-[10px]"></i> เปิดเล่นจำลอง
                                </button>
                                <a href="simulations/coding4kid/mission-maps.html" target="_blank" class="p-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition" title="เปิดแท็บใหม่">
                                    <i class="fa-solid fa-external-link-alt text-xs"></i>
                                </a>
                            </div>
                        </div>''',
        '''                        <!-- Card 1: 3D Nanoscale S/V Ratio Simulator -->
                        <div x-show="arTab === 'all' || arTab === 'physics'" x-transition class="p-5 rounded-3xl bg-slate-900/90 border border-slate-800 hover:border-emerald-500/50 transition-all flex flex-col justify-between group shadow-xl">
                            <div>
                                <div class="flex justify-between items-start mb-3">
                                    <div class="w-12 h-12 rounded-2xl bg-gradient-to-tr from-emerald-500 to-teal-400 text-slate-950 flex items-center justify-center text-xl shadow-lg shadow-emerald-500/20 group-hover:scale-110 transition duration-300">
                                        <i class="fa-solid fa-cubes"></i>
                                    </div>
                                    <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 text-[10px] font-bold font-mono">Lab 1 • S/V Ratio</span>
                                </div>
                                <h4 class="font-heading font-bold text-base text-white group-hover:text-emerald-400 transition">3D Nanoscale S/V Ratio Lab</h4>
                                <div class="text-[11px] text-emerald-400/80 font-mono mb-2">สัปดาห์ที่ 1 • พื้นที่ผิวต่อปริมาตร &amp; พลังงานพื้นผิว</div>
                                <p class="text-xs text-slate-400 font-sans leading-relaxed line-clamp-3 mb-4">
                                    จำลองการแบ่งย่อยลูกบาศก์ ทรงกลม และแท่งนาโน 3 มิติ วิเคราะห์สัดส่วนอะตอมพื้นผิว พลังงานพื้นผิว และจุดหลอมเหลวที่ลดลง
                                </p>
                            </div>
                            <div class="flex gap-2 pt-3 border-t border-slate-800/80">
                                <button onclick="openSimulatorModal('simulations/chapter01_sv_ratio_3d_simulator.html', '3D Nanoscale S/V Ratio & Surface Energy Simulator')" class="flex-1 py-2 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-heading font-bold text-xs flex items-center justify-center gap-1.5 transition active:scale-95">
                                    <i class="fa-solid fa-play text-[10px]"></i> เปิดเล่นจำลอง
                                </button>
                                <a href="simulations/chapter01_sv_ratio_3d_simulator.html" target="_blank" class="p-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition" title="เปิดแท็บใหม่">
                                    <i class="fa-solid fa-external-link-alt text-xs"></i>
                                </a>
                            </div>
                        </div>'''
    ),
    (
        '''                        <!-- Card 6: Coding4Kids Unplugged Simulator -->
                        <div x-show="arTab === 'all' || arTab === 'coding4kid'" x-transition class="p-5 rounded-3xl bg-slate-900/90 border border-slate-800 hover:border-teal-500/50 transition-all flex flex-col justify-between group shadow-xl">
                            <div>
                                <div class="flex justify-between items-start mb-3">
                                    <div class="w-12 h-12 rounded-2xl bg-gradient-to-tr from-teal-500 to-emerald-500 text-slate-950 flex items-center justify-center text-xl shadow-lg shadow-teal-500/20 group-hover:scale-110 transition duration-300">
                                        <i class="fa-solid fa-cubes"></i>
                                    </div>
                                    <span class="px-2.5 py-0.5 rounded-full bg-teal-500/20 text-teal-300 text-[10px] font-bold font-mono">Unplugged CT</span>
                                </div>
                                <h4 class="font-heading font-bold text-base text-white group-hover:text-teal-400 transition">Unplugged Logic Simulator</h4>
                                <div class="text-[11px] text-teal-400/80 font-mono mb-2">Coding4Kids • ลอจิกและการตัดสินใจ</div>
                                <p class="text-xs text-slate-400 font-sans leading-relaxed line-clamp-3 mb-4">
                                    ห้องปฏิบัติการโค้ดดิ้ง Unplugged จำลองการจัดลำดับ เงื่อนไข ถ้า-แล้ว (If-Else) และเครือข่ายเรียงลำดับ (Sorting Network)
                                </p>
                            </div>
                            <div class="flex gap-2 pt-3 border-t border-slate-800/80">
                                <button onclick="openSimulatorModal('simulations/coding4kid/unplugged-sim.html', 'Coding4Kids Unplugged Logic Simulator')" class="flex-1 py-2 rounded-xl bg-teal-500 hover:bg-teal-400 text-slate-950 font-heading font-bold text-xs flex items-center justify-center gap-1.5 transition active:scale-95">
                                    <i class="fa-solid fa-play text-[10px]"></i> เปิดเล่นจำลอง
                                </button>
                                <a href="simulations/coding4kid/unplugged-sim.html" target="_blank" class="p-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition" title="เปิดแท็บใหม่">
                                    <i class="fa-solid fa-external-link-alt text-xs"></i>
                                </a>
                            </div>
                        </div>

                        <!-- Card 7: Human-Robot Simulator -->
                        <div x-show="arTab === 'all' || arTab === 'coding4kid'" x-transition class="p-5 rounded-3xl bg-slate-900/90 border border-slate-800 hover:border-purple-500/50 transition-all flex flex-col justify-between group shadow-xl">
                            <div>
                                <div class="flex justify-between items-start mb-3">
                                    <div class="w-12 h-12 rounded-2xl bg-gradient-to-tr from-purple-500 to-indigo-500 text-white flex items-center justify-center text-xl shadow-lg shadow-purple-500/20 group-hover:scale-110 transition duration-300">
                                        <i class="fa-solid fa-person-walking"></i>
                                    </div>
                                    <span class="px-2.5 py-0.5 rounded-full bg-purple-500/20 text-purple-300 text-[10px] font-bold font-mono">Robotics</span>
                                </div>
                                <h4 class="font-heading font-bold text-base text-white group-hover:text-purple-400 transition">Human-Robot Simulator</h4>
                                <div class="text-[11px] text-purple-400/80 font-mono mb-2">Coding4Kids • กิจกรรมหุ่นยนต์มนุษย์</div>
                                <p class="text-xs text-slate-400 font-sans leading-relaxed line-clamp-3 mb-4">
                                    จำลองการสั่งงานหุ่นยนต์มนุษย์ด้วยคำสั่งการเขียนโค้ดและชุดการ์ดคำสั่ง เพื่อทำความเข้าใจตรรกะความแม่นยำของคอมพิวเตอร์
                                </p>
                            </div>
                            <div class="flex gap-2 pt-3 border-t border-slate-800/80">
                                <button onclick="openSimulatorModal('simulations/coding4kid/human-robot.html', 'Human-Robot Collaborative Simulator')" class="flex-1 py-2 rounded-xl bg-purple-500 hover:bg-purple-400 text-white font-heading font-bold text-xs flex items-center justify-center gap-1.5 transition active:scale-95">
                                    <i class="fa-solid fa-play text-[10px]"></i> เปิดเล่นจำลอง
                                </button>
                                <a href="simulations/coding4kid/human-robot.html" target="_blank" class="p-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition" title="เปิดแท็บใหม่">
                                    <i class="fa-solid fa-external-link-alt text-xs"></i>
                                </a>
                            </div>
                        </div>

                        <!-- Card 8: Game & Spatial Physics Builder -->
                        <div x-show="arTab === 'all' || arTab === 'coding4kid'" x-transition class="p-5 rounded-3xl bg-slate-900/90 border border-slate-800 hover:border-yellow-500/50 transition-all flex flex-col justify-between group shadow-xl">
                            <div>
                                <div class="flex justify-between items-start mb-3">
                                    <div class="w-12 h-12 rounded-2xl bg-gradient-to-tr from-yellow-500 to-amber-500 text-slate-950 flex items-center justify-center text-xl shadow-lg shadow-yellow-500/20 group-hover:scale-110 transition duration-300">
                                        <i class="fa-solid fa-gamepad"></i>
                                    </div>
                                    <span class="px-2.5 py-0.5 rounded-full bg-yellow-500/20 text-yellow-300 text-[10px] font-bold font-mono">Game Builder</span>
                                </div>
                                <h4 class="font-heading font-bold text-base text-white group-hover:text-yellow-400 transition">Game &amp; Spatial Builder</h4>
                                <div class="text-[11px] text-yellow-400/80 font-mono mb-2">Coding4Kids • สร้างด่านเกมฟิสิกส์</div>
                                <p class="text-xs text-slate-400 font-sans leading-relaxed line-clamp-3 mb-4">
                                    เครื่องมือสร้างฉากและออกแบบเกมการเรียนรู้เชิงพื้นที่ กำหนดฟิสิกส์ของตัวละคร แรงโน้มถ่วง และการตรวจจับการชน
                                </p>
                            </div>
                            <div class="flex gap-2 pt-3 border-t border-slate-800/80">
                                <button onclick="openSimulatorModal('simulations/coding4kid/builder.html', 'Game & Spatial Physics Builder')" class="flex-1 py-2 rounded-xl bg-yellow-500 hover:bg-yellow-400 text-slate-950 font-heading font-bold text-xs flex items-center justify-center gap-1.5 transition active:scale-95">
                                    <i class="fa-solid fa-play text-[10px]"></i> เปิดเล่นจำลอง
                                </button>
                                <a href="simulations/coding4kid/builder.html" target="_blank" class="p-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition" title="เปิดแท็บใหม่">
                                    <i class="fa-solid fa-external-link-alt text-xs"></i>
                                </a>
                            </div>
                        </div>''',
        '''                        <!-- Card 6: 3D Quantum Confinement, DOS & CNT Simulator -->
                        <div x-show="arTab === 'all' || arTab === 'physics'" x-transition class="p-5 rounded-3xl bg-slate-900/90 border border-slate-800 hover:border-teal-500/50 transition-all flex flex-col justify-between group shadow-xl">
                            <div>
                                <div class="flex justify-between items-start mb-3">
                                    <div class="w-12 h-12 rounded-2xl bg-gradient-to-tr from-teal-500 to-emerald-500 text-slate-950 flex items-center justify-center text-xl shadow-lg shadow-teal-500/20 group-hover:scale-110 transition duration-300">
                                        <i class="fa-solid fa-atom"></i>
                                    </div>
                                    <span class="px-2.5 py-0.5 rounded-full bg-teal-500/20 text-teal-300 text-[10px] font-bold font-mono">Quantum 0D–3D</span>
                                </div>
                                <h4 class="font-heading font-bold text-base text-white group-hover:text-teal-400 transition">3D Quantum Dot &amp; CNT Lab</h4>
                                <div class="text-[11px] text-teal-400/80 font-mono mb-2">สัปดาห์ที่ 2–5 • สมการบรูส, DOS &amp; ท่อนาโนคาร์บอน</div>
                                <p class="text-xs text-slate-400 font-sans leading-relaxed line-clamp-3 mb-4">
                                    จำลองการกักขังเชิงควอนตัมในควอนตัมดอท ความหนาแน่นของสถานะ (0D–3D) และเวกเตอร์ไครัล (n, m) ของท่อนาโนคาร์บอน
                                </p>
                            </div>
                            <div class="flex gap-2 pt-3 border-t border-slate-800/80">
                                <button onclick="openSimulatorModal('simulations/chapter02_quantum_confinement_cnt.html', '3D Quantum Confinement, DOS & CNT Simulator')" class="flex-1 py-2 rounded-xl bg-teal-500 hover:bg-teal-400 text-slate-950 font-heading font-bold text-xs flex items-center justify-center gap-1.5 transition active:scale-95">
                                    <i class="fa-solid fa-play text-[10px]"></i> เปิดเล่นจำลอง
                                </button>
                                <a href="simulations/chapter02_quantum_confinement_cnt.html" target="_blank" class="p-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition" title="เปิดแท็บใหม่">
                                    <i class="fa-solid fa-external-link-alt text-xs"></i>
                                </a>
                            </div>
                        </div>

                        <!-- Card 7: 3D Reactive RF Magnetron Sputtering Simulator -->
                        <div x-show="arTab === 'all' || arTab === 'physics'" x-transition class="p-5 rounded-3xl bg-slate-900/90 border border-slate-800 hover:border-purple-500/50 transition-all flex flex-col justify-between group shadow-xl">
                            <div>
                                <div class="flex justify-between items-start mb-3">
                                    <div class="w-12 h-12 rounded-2xl bg-gradient-to-tr from-purple-500 to-indigo-500 text-white flex items-center justify-center text-xl shadow-lg shadow-purple-500/20 group-hover:scale-110 transition duration-300">
                                        <i class="fa-solid fa-bolt"></i>
                                    </div>
                                    <span class="px-2.5 py-0.5 rounded-full bg-purple-500/20 text-purple-300 text-[10px] font-bold font-mono">PVD Plasma</span>
                                </div>
                                <h4 class="font-heading font-bold text-base text-white group-hover:text-purple-400 transition">3D RF Magnetron Sputtering</h4>
                                <div class="text-[11px] text-purple-400/80 font-mono mb-2">สัปดาห์ที่ 7 • การเคลือบฟิล์มบางระดับนาโน</div>
                                <p class="text-xs text-slate-400 font-sans leading-relaxed line-clamp-3 mb-4">
                                    จำลองพลาสมาสุญญากาศ ผลของความดันแก๊สอาร์กอน กำลังไฟฟ้า RF และสัดส่วนแก๊สออกซิเจนต่ออัตราการเติบโตของฟิล์มบาง
                                </p>
                            </div>
                            <div class="flex gap-2 pt-3 border-t border-slate-800/80">
                                <button onclick="openSimulatorModal('simulations/chapter07_sputtering_pvd_lab.html', '3D Reactive RF Magnetron Sputtering Simulator')" class="flex-1 py-2 rounded-xl bg-purple-500 hover:bg-purple-400 text-white font-heading font-bold text-xs flex items-center justify-center gap-1.5 transition active:scale-95">
                                    <i class="fa-solid fa-play text-[10px]"></i> เปิดเล่นจำลอง
                                </button>
                                <a href="simulations/chapter07_sputtering_pvd_lab.html" target="_blank" class="p-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition" title="เปิดแท็บใหม่">
                                    <i class="fa-solid fa-external-link-alt text-xs"></i>
                                </a>
                            </div>
                        </div>

                        <!-- Card 8: 3D XRD Crystal Structure & Bragg/Scherrer Lab -->
                        <div x-show="arTab === 'all' || arTab === 'physics'" x-transition class="p-5 rounded-3xl bg-slate-900/90 border border-slate-800 hover:border-yellow-500/50 transition-all flex flex-col justify-between group shadow-xl">
                            <div>
                                <div class="flex justify-between items-start mb-3">
                                    <div class="w-12 h-12 rounded-2xl bg-gradient-to-tr from-yellow-500 to-amber-500 text-slate-950 flex items-center justify-center text-xl shadow-lg shadow-yellow-500/20 group-hover:scale-110 transition duration-300">
                                        <i class="fa-solid fa-x-ray"></i>
                                    </div>
                                    <span class="px-2.5 py-0.5 rounded-full bg-yellow-500/20 text-yellow-300 text-[10px] font-bold font-mono">XRD &amp; STL</span>
                                </div>
                                <h4 class="font-heading font-bold text-base text-white group-hover:text-yellow-400 transition">3D XRD Crystal &amp; Scherrer Lab</h4>
                                <div class="text-[11px] text-yellow-400/80 font-mono mb-2">สัปดาห์ที่ 9 • กฎของแบรกก์ &amp; สมการเชอร์เรอร์</div>
                                <p class="text-xs text-slate-400 font-sans leading-relaxed line-clamp-3 mb-4">
                                    สำรวจโครงสร้างผลึก 3D (SC/BCC/FCC/Diamond/ZnS) คำนวณขนาดผลึกนาโนจากพีค XRD และส่งออกไฟล์ STL สำหรับพิมพ์ 3 มิติ
                                </p>
                            </div>
                            <div class="flex gap-2 pt-3 border-t border-slate-800/80">
                                <button onclick="openSimulatorModal('simulations/chapter09_xrd_crystal_bragg_lab.html', '3D XRD Crystal Structure & Scherrer Simulator')" class="flex-1 py-2 rounded-xl bg-yellow-500 hover:bg-yellow-400 text-slate-950 font-heading font-bold text-xs flex items-center justify-center gap-1.5 transition active:scale-95">
                                    <i class="fa-solid fa-play text-[10px]"></i> เปิดเล่นจำลอง
                                </button>
                                <a href="simulations/chapter09_xrd_crystal_bragg_lab.html" target="_blank" class="p-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition" title="เปิดแท็บใหม่">
                                    <i class="fa-solid fa-external-link-alt text-xs"></i>
                                </a>
                            </div>
                        </div>'''
    ),
    (
        '''                    <h2 class="text-3xl sm:text-4xl font-heading font-extrabold text-slate-900 dark:text-white mt-2">
                        แผนการจัดการเรียนรู้ <span class="text-brand-600 dark:text-cyan-400">16 สัปดาห์</span>
                    </h2>''',
        '''                    <h2 class="text-3xl sm:text-4xl font-heading font-extrabold text-slate-900 dark:text-white mt-2">
                        แผนการจัดการเรียนรู้ <span class="text-brand-600 dark:text-cyan-400">15 สัปดาห์ (ระบบทวิภาค)</span>
                    </h2>'''
    ),
    (
        '''            <!-- Phase Filter Chips -->
            <div class="flex items-center gap-2 overflow-x-auto pb-4 mb-8 text-xs font-heading">
                <button class="phase-chip active px-4 py-2 rounded-xl bg-brand-500 text-white font-semibold transition flex-shrink-0" data-phase="all">
                    ทั้งหมด (16 สัปดาห์)
                </button>
                <button class="phase-chip px-4 py-2 rounded-xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-100 transition flex-shrink-0" data-phase="1">
                    ระยะที่ 1: พื้นฐานการคิดเชิงคำนวณ (สัปดาห์ 1-4)
                </button>
                <button class="phase-chip px-4 py-2 rounded-xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-100 transition flex-shrink-0" data-phase="2">
                    ระยะที่ 2: วิทยาการข้อมูลและการเขียนโปรแกรม (สัปดาห์ 5-8)
                </button>
                <button class="phase-chip px-4 py-2 rounded-xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-100 transition flex-shrink-0" data-phase="3">
                    ระยะที่ 3: แบบจำลองทางวิทยาศาสตร์และ AI (สัปดาห์ 9-12)
                </button>
                <button class="phase-chip px-4 py-2 rounded-xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-100 transition flex-shrink-0" data-phase="4">
                    ระยะที่ 4: นวัตกรรมการสอนและจุลการสอน (สัปดาห์ 13-16)
                </button>
            </div>''',
        '''            <!-- Phase Filter Chips -->
            <div class="flex items-center gap-2 overflow-x-auto pb-4 mb-8 text-xs font-heading">
                <button class="phase-chip active px-4 py-2 rounded-xl bg-brand-500 text-white font-semibold transition flex-shrink-0" data-phase="all">
                    ทั้งหมด (15 สัปดาห์)
                </button>
                <button class="phase-chip px-4 py-2 rounded-xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-100 transition flex-shrink-0" data-phase="1">
                    ระยะที่ 1: รากฐานฟิสิกส์นาโน &amp; ควอนตัม (สัปดาห์ 1-4)
                </button>
                <button class="phase-chip px-4 py-2 rounded-xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-100 transition flex-shrink-0" data-phase="2">
                    ระยะที่ 2: สมบัติวัสดุนาโน &amp; การสังเคราะห์ (สัปดาห์ 5-8)
                </button>
                <button class="phase-chip px-4 py-2 rounded-xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-100 transition flex-shrink-0" data-phase="3">
                    ระยะที่ 3: การวิเคราะห์ XRD/SEM/AFM &amp; ประยุกต์ใช้ (สัปดาห์ 9-12)
                </button>
                <button class="phase-chip px-4 py-2 rounded-xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-100 transition flex-shrink-0" data-phase="4">
                    ระยะที่ 4: ความปลอดภัยนาโน &amp; สื่อนวัตกรรม (สัปดาห์ 13-15)
                </button>
            </div>'''
    ),
    (
        '''                <!-- 4 CT Pillars Visual Card Grid -->
                <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
                    <div class="p-6 rounded-3xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 shadow-sm hover:shadow-md transition">
                        <div class="w-12 h-12 rounded-2xl bg-blue-500/10 text-blue-600 dark:text-blue-400 flex items-center justify-center font-bold text-xl mb-4">
                            <i class="fa-solid fa-puzzle-piece"></i>
                        </div>
                        <h3 class="font-heading font-bold text-lg text-slate-900 dark:text-white">1. Decomposition</h3>
                        <p class="text-xs text-slate-500 dark:text-slate-400 mt-2 font-sans leading-relaxed">
                            การแยกย่อยปัญหาทางวิทยาศาสตร์ออกเป็นระบบย่อย ระบุตัวแปรต้น ตัวแปรตาม และปัจจัยควบคุม
                        </p>
                    </div>

                    <div class="p-6 rounded-3xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 shadow-sm hover:shadow-md transition">
                        <div class="w-12 h-12 rounded-2xl bg-amber-500/10 text-amber-600 dark:text-amber-400 flex items-center justify-center font-bold text-xl mb-4">
                            <i class="fa-solid fa-eye"></i>
                        </div>
                        <h3 class="font-heading font-bold text-lg text-slate-900 dark:text-white">2. Pattern Recognition</h3>
                        <p class="text-xs text-slate-500 dark:text-slate-400 mt-2 font-sans leading-relaxed">
                            การค้นหารูปแบบ ความสัมพันธ์เชิงฟังก์ชัน และแนวโน้มของข้อมูลเชิงตัวเลขหรือกราฟการทดลอง
                        </p>
                    </div>

                    <div class="p-6 rounded-3xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 shadow-sm hover:shadow-md transition">
                        <div class="w-12 h-12 rounded-2xl bg-emerald-500/10 text-emerald-600 dark:text-emerald-400 flex items-center justify-center font-bold text-xl mb-4">
                            <i class="fa-solid fa-cube"></i>
                        </div>
                        <h3 class="font-heading font-bold text-lg text-slate-900 dark:text-white">3. Abstraction</h3>
                        <p class="text-xs text-slate-500 dark:text-slate-400 mt-2 font-sans leading-relaxed">
                            การคิดเชิงนามธรรม กรองสัญญาณรบกวน สร้างแบบจำลองมวลจุด (Point Mass) และสมการอธิบายระบบ
                        </p>
                    </div>

                    <div class="p-6 rounded-3xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 shadow-sm hover:shadow-md transition">
                        <div class="w-12 h-12 rounded-2xl bg-purple-500/10 text-purple-600 dark:text-purple-400 flex items-center justify-center font-bold text-xl mb-4">
                            <i class="fa-solid fa-code-merge"></i>
                        </div>
                        <h3 class="font-heading font-bold text-lg text-slate-900 dark:text-white">4. Algorithm Design</h3>
                        <p class="text-xs text-slate-500 dark:text-slate-400 mt-2 font-sans leading-relaxed">
                            การออกแบบลำดับขั้นตอน ผังงาน (Flowchart) และรหัสลำลอง (Pseudocode) แก้ปัญหาอย่างเป็นระบบ
                        </p>
                    </div>
                </div>''',
        '''                <!-- 4 Course Learning Outcomes (CLOs 1-4) Visual Card Grid -->
                <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
                    <div class="p-6 rounded-3xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 shadow-sm hover:shadow-md transition">
                        <div class="w-12 h-12 rounded-2xl bg-blue-500/10 text-blue-600 dark:text-blue-400 flex items-center justify-center font-bold text-xl mb-4">
                            <i class="fa-solid fa-atom"></i>
                        </div>
                        <h3 class="font-heading font-bold text-lg text-slate-900 dark:text-white">CLO 1 (40% • C4)</h3>
                        <p class="text-xs text-slate-500 dark:text-slate-400 mt-2 font-sans leading-relaxed">
                            วิเคราะห์ปรากฏการณ์เชิงขนาด อัตราส่วนพื้นที่ผิวต่อปริมาตร การกักขังเชิงควอนตัม และสมบัติทางฟิสิกส์ของวัสดุนาโนเทียบกับวัสดุมหภาค
                        </p>
                    </div>

                    <div class="p-6 rounded-3xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 shadow-sm hover:shadow-md transition">
                        <div class="w-12 h-12 rounded-2xl bg-emerald-500/10 text-emerald-600 dark:text-emerald-400 flex items-center justify-center font-bold text-xl mb-4">
                            <i class="fa-solid fa-microscope"></i>
                        </div>
                        <h3 class="font-heading font-bold text-lg text-slate-900 dark:text-white">CLO 2 (25% • C3/P4)</h3>
                        <p class="text-xs text-slate-500 dark:text-slate-400 mt-2 font-sans leading-relaxed">
                            ปฏิบัติการสังเคราะห์โครงสร้างนาโน จำลองการเคลือบฟิล์มบาง PVD และคำนวณวิเคราะห์ข้อมูล XRD, UV-Vis Tauc Plot และ SEM/AFM
                        </p>
                    </div>

                    <div class="p-6 rounded-3xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 shadow-sm hover:shadow-md transition">
                        <div class="w-12 h-12 rounded-2xl bg-purple-500/10 text-purple-600 dark:text-purple-400 flex items-center justify-center font-bold text-xl mb-4">
                            <i class="fa-solid fa-chalkboard-user"></i>
                        </div>
                        <h3 class="font-heading font-bold text-lg text-slate-900 dark:text-white">CLO 3 (25% • C6/P5)</h3>
                        <p class="text-xs text-slate-500 dark:text-slate-400 mt-2 font-sans leading-relaxed">
                            ออกแบบและสร้างสรรค์สื่อนวัตกรรมการเรียนรู้ ชุดทดลองเสมือนจริง หรือแผนจัดกิจกรรมการเรียนรู้ฟิสิกส์นาโนสำหรับมัธยมศึกษา
                        </p>
                    </div>

                    <div class="p-6 rounded-3xl bg-white dark:bg-darkCard border border-slate-200 dark:border-slate-800 shadow-sm hover:shadow-md transition">
                        <div class="w-12 h-12 rounded-2xl bg-amber-500/10 text-amber-600 dark:text-amber-400 flex items-center justify-center font-bold text-xl mb-4">
                            <i class="fa-solid fa-shield-halved"></i>
                        </div>
                        <h3 class="font-heading font-bold text-lg text-slate-900 dark:text-white">CLO 4 (10% • A5)</h3>
                        <p class="text-xs text-slate-500 dark:text-slate-400 mt-2 font-sans leading-relaxed">
                            แสดงออกถึงความซื่อสัตย์ทางวิชาการ การปฏิบัติตามหลักความปลอดภัยทางนาโน (Nanosafety) และการทำงานร่วมกันเป็นทีมอย่างมืออาชีพ
                        </p>
                    </div>
                </div>'''
    ),
    (
        '''                    <h2 class="text-3xl sm:text-4xl font-heading font-extrabold text-slate-900 dark:text-white mt-2">
                        คลังปฏิบัติการ <span class="text-amber-500">180 Labs & ตำราวิชาการ</span>
                    </h2>
                    <p class="text-slate-600 dark:text-slate-400 text-sm mt-1">
                        ใบงานวิทยาการคำนวณมาตรฐาน สไลด์บรรยาย (.pptx) และตำราคู่มือประกอบการสอน
                    </p>''',
        '''                    <h2 class="text-3xl sm:text-4xl font-heading font-extrabold text-slate-900 dark:text-white mt-2">
                        คลังปฏิบัติการ <span class="text-amber-500">12 ปฏิบัติการหลัก &amp; เอกสาร มคอ.3</span>
                    </h2>
                    <p class="text-slate-600 dark:text-slate-400 text-sm mt-1">
                        ใบงานปฏิบัติการนาโนเทคโนโลยีเชิงฟิสิกส์ สมการ LaTeX โค้ดคำนวณ Python และเอกสารรายละเอียดรายวิชา (มคอ.3 รูปแบบ OBE)
                    </p>'''
    ),
    (
        '''                        <div class="w-10 h-10 rounded-xl bg-gradient-to-tr from-brand-600 to-cyan-400 flex items-center justify-center font-brand font-extrabold text-lg text-white">
                            CS
                        </div>
                        <div>
                            <div class="font-heading font-bold text-base text-white">4124941 Computational Science</div>
                            <div class="text-xs text-cyan-400">RBRU Science Education 2027</div>
                        </div>
                    </div>
                    <p class="text-slate-400 text-xs leading-relaxed font-sans">
                        รายวิชาวิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์ หลักสูตรครุศาสตรบัณฑิต (ค.บ. 4 ปี) สาขาวิชาวิทยาศาสตร์ทั่วไป คณะวิทยาศาสตร์และเทคโนโลยี ร่วมกับ คณะครุศาสตร์ มหาวิทยาลัยราชภัฏรำไพพรรณี จันทบุรี
                    </p>''',
        '''                        <div class="w-10 h-10 rounded-xl bg-gradient-to-tr from-brand-600 to-cyan-400 flex items-center justify-center font-brand font-extrabold text-lg text-white">
                            NP
                        </div>
                        <div>
                            <div class="font-heading font-bold text-base text-white">4014971 Physical Nanotechnology</div>
                            <div class="text-xs text-cyan-400">RBRU Physics Education 2027</div>
                        </div>
                    </div>
                    <p class="text-slate-400 text-xs leading-relaxed font-sans">
                        รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ หลักสูตรครุศาสตรบัณฑิต สาขาวิชาฟิสิกส์ (ชั้นปีที่ 4 Sec. 1) คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี จันทบุรี
                    </p>'''
    ),
    (
        '''                        <li><a href="#courseware" class="hover:text-cyan-300 transition flex items-center gap-2"><i class="fa-solid fa-angle-right text-cyan-500"></i> แผนบทเรียน 16 สัปดาห์</a></li>
                        <li><a href="#ar-lab" class="hover:text-cyan-300 transition flex items-center gap-2"><i class="fa-solid fa-angle-right text-cyan-500"></i> ห้องทดลองเสมือนจริง AR 3D Lab</a></li>
                        <li><a href="#assessments" class="hover:text-cyan-300 transition flex items-center gap-2"><i class="fa-solid fa-angle-right text-cyan-500"></i> แบบทดสอบ Pre-test & Post-test</a></li>
                        <li><a href="#labs-library" class="hover:text-cyan-300 transition flex items-center gap-2"><i class="fa-solid fa-angle-right text-cyan-500"></i> คลังปฏิบัติการ 180 Labs & ตำรา</a></li>
                        <li><a href="มคอ3_4124941_วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์.docx" download class="hover:text-cyan-300 transition flex items-center gap-2"><i class="fa-solid fa-file-word text-blue-400"></i> ดาวน์โหลด มคอ.3 ฉบับเต็ม (.docx)</a></li>''',
        '''                        <li><a href="tqf3.html" class="hover:text-amber-300 text-amber-400 font-semibold transition flex items-center gap-2"><i class="fa-solid fa-file-lines text-amber-400"></i> รายละเอียดของรายวิชา มคอ.3 (OBE Web)</a></li>
                        <li><a href="#courseware" class="hover:text-cyan-300 transition flex items-center gap-2"><i class="fa-solid fa-angle-right text-cyan-500"></i> แผนบทเรียน 15 สัปดาห์</a></li>
                        <li><a href="#ar-lab" class="hover:text-cyan-300 transition flex items-center gap-2"><i class="fa-solid fa-angle-right text-cyan-500"></i> ห้องทดลองเสมือนจริง AR &amp; 3D Nano Lab</a></li>
                        <li><a href="data/worksheets/worksheet_week01_sv_ratio.html" class="hover:text-cyan-300 transition flex items-center gap-2"><i class="fa-solid fa-angle-right text-cyan-500"></i> ใบงานปฏิบัติการที่ 1 (S/V Ratio + เฉลย)</a></li>
                        <li><a href="มคอ3_4014971_นาโนเทคโนโลยีเชิงฟิสิกส์.docx" download class="hover:text-cyan-300 transition flex items-center gap-2"><i class="fa-solid fa-file-word text-blue-400"></i> ดาวน์โหลด มคอ.3 ฉบับเต็ม (.docx)</a></li>'''
    ),
    (
        'Course 4124941 • Curriculum Revised 2024 (ค.บ. 4 ปี)',
        'Course 4014971 Physical Nanotechnology • ภาคเรียนที่ 2/2569 (อาคาร 9 ห้อง 9202)'
    ),
    (
        '<span>RAG Agentic AI • วิทยาการคำนวณ 4124941</span>',
        '<span>RAG Agentic AI • นาโนเทคโนโลยีเชิงฟิสิกส์ 4014971</span>'
    ),
    (
        '<span id="leqsRagSyncText">RAG Live: เชื่อมฐานข้อมูลสดระบบวิทยาการคำนวณ 4124941 ⚡</span>',
        '<span id="leqsRagSyncText">RAG Live: เชื่อมฐานข้อมูลสดรายวิชานาโนเทคโนโลยีเชิงฟิสิกส์ 4014971 ⚡</span>'
    ),
]

for old, new in replacements_index:
    assert old in cs_index, f"Missing target snippet in cs_index: {old[:60]}..."
    cs_index = cs_index.replace(old, new)

(ROOT / 'index.html').write_text(cs_index, encoding='utf-8')
print("Generated standardized index.html")

