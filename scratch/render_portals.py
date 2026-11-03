# -*- coding: utf-8 -*-
from weeks_data_1_8 import WEEKS_1_8
from weeks_data_9_15 import WEEKS_9_15

ALL_WEEKS = WEEKS_1_8 + WEEKS_9_15

# Build 15-Week Cards & Table Rows for 4014971
cards_html = ""
table_rows_html = ""

for w in ALL_WEEKS:
    wk = w["week"]
    clos_str = " ".join(w["clos"])
    clos_pills = " ".join([
        f'<span class="px-2 py-0.5 text-[11px] font-bold rounded bg-amber-500/20 text-amber-300 border border-amber-500/30">{c}</span>'
        for c in w["clos"]
    ])
    cards_html += f"""
    <div class="week-card glass-card rounded-2xl p-5 flex flex-col justify-between border border-slate-800 hover:border-cyan-400/60 transition duration-200" data-clos="{clos_str}" data-title="{w['title']} {w['subtitle']} {w['lab_title']}">
      <div class="space-y-3">
        <div class="flex items-center justify-between gap-2">
          <span class="px-2.5 py-1 rounded-lg bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 text-xs font-bold mono">สัปดาห์ที่ {wk:02d}</span>
          <div class="flex flex-wrap gap-1">{clos_pills}</div>
        </div>
        <h3 class="text-base font-bold text-white leading-snug">บทที่ {wk} {w["title"]}</h3>
        <p class="text-xs text-slate-300 leading-relaxed">{w["subtitle"]}</p>
        <div class="p-2.5 rounded-xl bg-slate-950/90 border border-slate-800 text-xs text-amber-300 overflow-x-auto">
          $${w["key_formula"]}$$
        </div>
        <div class="p-2.5 rounded-xl bg-emerald-950/30 border border-emerald-500/25 text-xs text-emerald-200">
          <strong>🔬 {w["lab_title"]}</strong>
        </div>
      </div>
      <div class="pt-4 mt-4 border-t border-slate-800/80 grid grid-cols-2 gap-2">
        <a href="lessons/week_{wk:02d}.html" class="px-3 py-2 rounded-xl bg-gradient-to-r from-sky-600 to-cyan-600 hover:from-sky-500 hover:to-cyan-500 text-white text-xs font-bold text-center shadow transition">
          🚀 บทเรียน 6 แท็บ
        </a>
        <a href="{w['sim_link'].replace('../', '')}" class="px-3 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-emerald-300 border border-slate-700 text-xs font-bold text-center transition">
          🎮 3D Simulator
        </a>
      </div>
    </div>
    """

    table_rows_html += f"""
    <tr class="border-t border-slate-800 hover:bg-slate-900/60 transition">
      <td class="p-3 text-center font-bold mono text-cyan-300">{wk}</td>
      <td class="p-3">
        <div class="font-bold text-white">{w["title"]}</div>
        <div class="text-xs text-slate-400 mt-0.5">{w["subtitle"]}</div>
        <div class="text-xs text-emerald-300 mt-1">• {w["lab_title"]}</div>
      </td>
      <td class="p-3 text-center mono text-xs text-slate-300">2 / 2 / 5</td>
      <td class="p-3 text-xs text-slate-300">{w["sim_name"]}</td>
      <td class="p-3 text-center"><div class="flex flex-wrap justify-center gap-1">{clos_pills}</div></td>
      <td class="p-3 text-center">
        <a href="lessons/week_{wk:02d}.html" class="px-3 py-1.5 rounded-lg bg-cyan-500/20 hover:bg-cyan-500/30 text-cyan-300 border border-cyan-500/40 text-xs font-bold inline-block">เปิดบทเรียน →</a>
      </td>
    </tr>
    """

index_html = f"""<!DOCTYPE html>
<html lang="th" class="dark scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology) | ระบบการเรียนรู้ OBE &amp; 3D Virtual Lab</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    window.MathJax = {{
      tex: {{ inlineMath: [['$', '$'], ['\\\\(', '\\\\)']], displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']] }},
      svg: {{ fontCache: 'global' }}
    }};
  </script>
  <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600;700&family=Sarabun:wght@400;600;700&display=swap" rel="stylesheet">
  <style>
    :root {{ color-scheme: dark; }}
    body {{
      font-family: 'IBM Plex Sans Thai', 'Sarabun', sans-serif;
      background: radial-gradient(circle at top right, #132238 0%, #090d16 55%, #05080f 100%);
      color: #e2e8f0;
      overflow-x: hidden;
    }}
    .mono {{ font-family: 'JetBrains Mono', monospace; }}
    .glass-card {{
      background: rgba(15, 23, 42, 0.80);
      backdrop-filter: blur(12px);
      border: 1px solid rgba(148, 163, 184, 0.16);
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
    }}
    @keyframes pulse-slow {{
      0%, 100% {{ transform: scale(1); opacity: 0.85; }}
      50% {{ transform: scale(1.06); opacity: 1.0; }}
    }}
    @keyframes spin-slow {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    @keyframes dash-flow {{
      to {{ stroke-dashoffset: -24; }}
    }}
    .anim-pulse {{ animation: pulse-slow 3.2s infinite ease-in-out; transform-origin: center; }}
    .anim-spin {{ animation: spin-slow 24s linear infinite; transform-origin: 620px 115px; }}
    .anim-ray {{ animation: dash-flow 1.2s linear infinite; }}
  </style>
</head>
<body class="min-h-screen flex flex-col">

  <!-- Top Sticky Navigation Bar -->
  <header class="sticky top-0 z-50 bg-slate-950/90 backdrop-blur-md border-b border-slate-800">
    <div class="max-w-7xl mx-auto px-4 py-3 flex flex-wrap items-center justify-between gap-3">
      <div class="flex items-center gap-3">
        <div class="w-11 h-11 rounded-2xl bg-gradient-to-br from-cyan-400 via-sky-500 to-emerald-500 flex items-center justify-center text-slate-950 font-extrabold text-base shadow-lg mono">
          NANO
        </div>
        <div>
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-2 py-0.5 text-xs font-bold rounded bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 mono">4014971 • 3(2-2-5)</span>
            <span class="px-2 py-0.5 text-xs font-bold rounded bg-amber-500/20 text-amber-300 border border-amber-500/30">OBE Curriculum 2567</span>
            <h1 class="text-base md:text-lg font-bold text-white">รายวิชานาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology)</h1>
          </div>
          <p class="text-xs text-slate-400">
            คณะครุศาสตร์ และคณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี • ผู้สอน: ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา
          </p>
        </div>
      </div>

      <nav class="flex flex-wrap items-center gap-1.5 text-xs">
        <a href="#overview" class="px-2.5 py-1.5 rounded-lg hover:bg-slate-800 text-slate-300 font-medium">หมวด 1–3 ข้อมูลวิชา</a>
        <a href="#obe-alignment" class="px-2.5 py-1.5 rounded-lg hover:bg-slate-800 text-slate-300 font-medium">หมวด 2 &amp; 4 CLOs/OBE</a>
        <a href="#simulators" class="px-2.5 py-1.5 rounded-lg hover:bg-slate-800 text-emerald-300 font-bold">🎮 3D Simulators</a>
        <a href="#weeks-grid" class="px-2.5 py-1.5 rounded-lg hover:bg-slate-800 text-cyan-300 font-bold">📚 บทเรียน 15 สัปดาห์</a>
        <a href="#assessment" class="px-2.5 py-1.5 rounded-lg hover:bg-slate-800 text-amber-300 font-bold">📊 ประเมินผล &amp; คำนวณ CLO</a>
        <a href="course_4124941.html" class="px-3 py-1.5 rounded-xl bg-violet-600/30 hover:bg-violet-600/50 text-violet-200 border border-violet-500/40 font-bold transition">
          🔄 สลับดูวิชา 4124941 วิทยาการคำนวณฯ
        </a>
      </nav>
    </div>
  </header>

  <main class="max-w-7xl w-full mx-auto px-4 py-6 space-y-8 flex-1">

    <!-- HERO SECTION: 3D Animated SVG Cover + Promo Video + Quick Stats -->
    <section class="glass-card rounded-3xl p-6 border border-cyan-500/30 space-y-6">
      <!-- 3D Animated SVG Banner (RBRU Masterclass Standard) -->
      <div class="w-full rounded-2xl overflow-hidden border border-slate-800 bg-slate-950 shadow-2xl">
        <svg viewBox="0 0 760 225" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="heroBg" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#050814"/>
              <stop offset="50%" stop-color="#0f172a"/>
              <stop offset="100%" stop-color="#06283d"/>
            </linearGradient>
            <radialGradient id="qdGlow" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stop-color="#00f0ff" stop-opacity="0.6"/>
              <stop offset="60%" stop-color="#10b981" stop-opacity="0.2"/>
              <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
            </radialGradient>
          </defs>
          <rect width="760" height="225" fill="url(#heroBg)"/>
          <!-- Perspective Grid -->
          <g stroke="#1e293b" stroke-width="1">
            <line x1="0" y1="45" x2="760" y2="45"/><line x1="0" y1="90" x2="760" y2="90"/>
            <line x1="0" y1="135" x2="760" y2="135"/><line x1="0" y1="180" x2="760" y2="180"/>
            <line x1="120" y1="0" x2="120" y2="225"/><line x1="260" y1="0" x2="260" y2="225"/>
            <line x1="400" y1="0" x2="400" y2="225"/><line x1="540" y1="0" x2="540" y2="225"/>
          </g>
          <!-- Animated Quantum Core & Lattice on Right -->
          <circle cx="620" cy="115" r="88" fill="url(#qdGlow)" class="anim-pulse"/>
          <g class="anim-spin" stroke="#38bdf8" stroke-width="1.5" fill="none">
            <polygon points="620,42 683,78 683,152 620,188 557,152 557,78" stroke-opacity="0.7"/>
            <polygon points="620,58 669,86 669,144 620,172 571,144 571,86" stroke="#10b981" stroke-opacity="0.8"/>
            <line x1="620" y1="42" x2="620" y2="188" stroke-opacity="0.4"/>
            <line x1="557" y1="78" x2="683" y2="152" stroke-opacity="0.4"/>
            <line x1="683" y1="78" x2="557" y2="152" stroke-opacity="0.4"/>
          </g>
          <!-- Animated Bragg X-Ray Wave -->
          <path d="M 460 55 L 620 115 L 745 55" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4" class="anim-ray"/>
          <circle cx="620" cy="115" r="14" fill="#facc15"/>
          <circle cx="683" cy="78" r="7" fill="#38bdf8"/><circle cx="557" cy="152" r="7" fill="#38bdf8"/>
          <circle cx="683" cy="152" r="7" fill="#10b981"/><circle cx="557" cy="78" r="7" fill="#10b981"/>

          <!-- Left Title & Formula Badges -->
          <rect x="26" y="24" width="295" height="24" rx="12" fill="#0ea5e9" fill-opacity="0.2" stroke="#38bdf8"/>
          <text x="173" y="40" fill="#38bdf8" font-size="11" font-weight="bold" text-anchor="middle" font-family="JetBrains Mono">RBRU OBE COURSE PORTAL • 4014971</text>
          <text x="26" y="78" fill="#ffffff" font-size="23" font-weight="bold" font-family="Sarabun, sans-serif">รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์</text>
          <text x="26" y="103" fill="#94a3b8" font-size="13.5" font-family="Sarabun, sans-serif">Physical Nanotechnology • หลักสูตรครุศาสตรบัณฑิต สาขาวิชาฟิสิกส์ (3 หน่วยกิต 2-2-5)</text>
          <text x="26" y="128" fill="#cbd5e1" font-size="12" font-family="Sarabun, sans-serif">สถาปัตยกรรมการเรียนรู้ตามรูปแบบวิชาวิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์ (6-Tab Standard &amp; 3-Tier Lab)</text>

          <!-- Key Equations Pill Strip -->
          <rect x="26" y="148" width="142" height="32" rx="8" fill="#090d16" stroke="#facc15" stroke-width="1.2"/>
          <text x="97" y="168" fill="#facc15" font-size="11.5" font-weight="bold" text-anchor="middle" font-family="JetBrains Mono">S/V = 6/L , f_s(D)</text>

          <rect x="178" y="148" width="160" height="32" rx="8" fill="#090d16" stroke="#38bdf8" stroke-width="1.2"/>
          <text x="258" y="168" fill="#38bdf8" font-size="11.5" font-weight="bold" text-anchor="middle" font-family="JetBrains Mono">E_n = n²h² / (8m*L²)</text>

          <rect x="348" y="148" width="165" height="32" rx="8" fill="#090d16" stroke="#10b981" stroke-width="1.2"/>
          <text x="430" y="168" fill="#34d399" font-size="11.5" font-weight="bold" text-anchor="middle" font-family="JetBrains Mono">D = Kλ / (β cos θ)</text>

          <text x="26" y="204" fill="#6ee7b7" font-size="11.5" font-weight="bold" font-family="Sarabun, sans-serif">ผู้รับผิดชอบรายวิชาและผู้สอน: ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา — คณะวิทยาศาสตร์และเทคโนโลยี มรภ.รำไพพรรณี</text>
        </svg>
      </div>

      <!-- Grid: Course Highlights + Embedded Promo Video + Quick Downloads -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-center">
        <div class="lg:col-span-7 space-y-4">
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-3">
            <div class="p-3.5 rounded-2xl bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-2xl font-extrabold text-cyan-400 mono">15</div>
              <div class="text-xs text-slate-400 mt-0.5">สัปดาห์บทเรียน (6 แท็บ)</div>
            </div>
            <div class="p-3.5 rounded-2xl bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-2xl font-extrabold text-emerald-400 mono">5</div>
              <div class="text-xs text-slate-400 mt-0.5">3D WebGL Simulators</div>
            </div>
            <div class="p-3.5 rounded-2xl bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-2xl font-extrabold text-amber-400 mono">75</div>
              <div class="text-xs text-slate-400 mt-0.5">ข้อสอบวิเคราะห์ HOTS</div>
            </div>
            <div class="p-3.5 rounded-2xl bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-2xl font-extrabold text-violet-400 mono">135</div>
              <div class="text-xs text-slate-400 mt-0.5">ชั่วโมงการเรียนรู้รวม</div>
            </div>
          </div>

          <div class="p-4 rounded-2xl bg-slate-900/70 border border-slate-800 space-y-2 text-xs md:text-sm text-slate-300 leading-relaxed">
            <div class="font-bold text-cyan-300">📌 คำอธิบายรายวิชา (Course Description — รูปแบบ OBE):</div>
            <p>
              สามารถวิเคราะห์ อธิบาย และประยุกต์ใช้แนวคิดและทฤษฎีทางฟิสิกส์ระดับนาโน อัตราส่วนพื้นที่ผิวต่อปริมาตร ผลกระทบเชิงขนาดและปรากฏการณ์การกักขังเชิงควอนตัมในโครงสร้างวัสดุนาโนศูนย์มิติ หนึ่งมิติ สองมิติ และสามมิติ สมบัติทางแสง ไฟฟ้า แม่เหล็ก ความร้อน และทางกลของวัสดุนาโน กระบวนการสังเคราะห์และขึ้นรูปโครงสร้างนาโนแบบบนลงล่างและล่างขึ้นบน เทคนิคการเคลือบฟิล์มบางเชิงกายภาพ หลักการวิเคราะห์ลักษณะเฉพาะของวัสดุนาโนด้วยการเลี้ยวเบนรังสีเอกซ์ กล้องจุลทรรศน์อิเล็กตรอน กล้องจุลทรรศน์แรงอะตอม และสเปกโทรสโกปี ตลอดจนการประยุกต์ใช้นาโนเทคโนโลยีด้านพลังงาน เซนเซอร์ เกษตรกรรม และสิ่งแวดล้อม ความปลอดภัยและจริยธรรมทางนาโนเทคโนโลยี โดยใช้กระบวนการสืบสอบ ปฏิบัติการ และการจำลองเสมือนจริง เพื่อสร้างสรรค์สื่อหรือนวัตกรรมการจัดการเรียนรู้ฟิสิกส์ได้
            </p>
          </div>

          <!-- Download Original Syllabus & Worksheet Files -->
          <div class="flex flex-wrap gap-2.5">
            <a href="lessons/week_01.html" class="px-4 py-2.5 rounded-xl bg-gradient-to-r from-cyan-500 to-sky-600 hover:from-cyan-400 hover:to-sky-500 text-slate-950 font-bold text-xs shadow-lg transition">
              🚀 เริ่มเรียนสัปดาห์ที่ 1 ทันที
            </a>
            <a href="worksheets/lab_01_sv_ratio.html" class="px-3.5 py-2.5 rounded-xl bg-amber-500/20 hover:bg-amber-500/30 text-amber-300 border border-amber-500/40 font-bold text-xs transition">
              📄 ใบงานปฏิบัติการที่ 1 (A4 &amp; เฉลย)
            </a>
            <a href="มคอ3_OBE_4014971_นาโนเทคโนโลยีเชิงฟิสิกส์-2.docx" download class="px-3.5 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 font-semibold text-xs transition">
              📥 ดาวน์โหลด มคอ.3 (4014971.docx)
            </a>
            <a href="มคอ 3  วิทยาการคำนวณ.pdf" target="_blank" class="px-3.5 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-violet-300 border border-slate-700 font-semibold text-xs transition">
              📑 ดูไฟล์ต้นแบบ มคอ.3 วิทยาการคำนวณ.pdf
            </a>
          </div>
        </div>

        <!-- Promo Video Player -->
        <div class="lg:col-span-5">
          <div class="rounded-2xl overflow-hidden border border-slate-700 bg-slate-950 shadow-xl">
            <div class="px-3.5 py-2 bg-slate-900 border-b border-slate-800 flex items-center justify-between text-xs">
              <span class="font-bold text-amber-300">🎬 วิดีโอแนะนำรายวิชาและตำรานาโนเทคโนโลยีเชิงฟิสิกส์</span>
              <span class="mono text-slate-400">MP4 Master</span>
            </div>
            <video controls preload="metadata" class="w-full h-[240px] object-cover bg-black">
              <source src="nanophysics_book_promo_master_latest.mp4" type="video/mp4" />
              เบราว์เซอร์ของท่านไม่รองรับการเล่นวิดีโอ HTML5
            </video>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 1: หมวดที่ 1 & 3 ข้อมูลทั่วไป โครงสร้างชั่วโมงเรียน และการให้คำปรึกษา -->
    <section id="overview" class="grid grid-cols-1 lg:grid-cols-12 gap-6">
      <div class="lg:col-span-7 glass-card rounded-2xl p-6 space-y-4">
        <h2 class="text-lg font-bold text-white border-b border-slate-800 pb-2">🏛️ หมวดที่ 1 ลักษณะและข้อมูลโดยทั่วไปของรายวิชา (General Information)</h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
          <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800">
            <div class="text-slate-400">1. ชื่อสถาบันอุดมศึกษา / คณะ / สาขาวิชา</div>
            <div class="font-bold text-white mt-0.5">มหาวิทยาลัยราชภัฏรำไพพรรณี</div>
            <div class="text-cyan-300">คณะครุศาสตร์ และคณะวิทยาศาสตร์และเทคโนโลยี / สาขาวิชาฟิสิกส์</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800">
            <div class="text-slate-400">2. รหัสและชื่อรายวิชา / หน่วยกิต</div>
            <div class="font-bold text-amber-300 mt-0.5">4014971 นาโนเทคโนโลยีเชิงฟิสิกส์</div>
            <div class="text-slate-200">Physical Nanotechnology • 3 หน่วยกิต 3(2-2-5)</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800">
            <div class="text-slate-400">3. หลักสูตรและประเภทของรายวิชา</div>
            <div class="font-bold text-white mt-0.5">ครุศาสตรบัณฑิต สาขาวิชาฟิสิกส์ (4 ปี) พ.ศ. 2567</div>
            <div class="text-slate-300">หมวดวิชาเฉพาะ กลุ่มวิชาเอกเลือก (เทคโนโลยีพลังงานและวิทยาการสมัยใหม่)</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800">
            <div class="text-slate-400">4. อาจารย์ผู้รับผิดชอบรายวิชาและผู้สอน</div>
            <div class="font-bold text-emerald-300 mt-0.5">ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา</div>
            <div class="text-slate-300">ปร.ด. (ฟิสิกส์ประยุกต์), วท.ม. (ฟิสิกส์ประยุกต์), วท.บ. (ฟิสิกส์)</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800">
            <div class="text-slate-400">5. ภาคการศึกษา / ชั้นปีที่เรียน / รายวิชาบังคับก่อน</div>
            <div class="font-bold text-white mt-0.5">ภาคเรียนที่ 2 / ชั้นปีที่ 3 หรือ ชั้นปีที่ 4</div>
            <div class="text-slate-300">วิชาบังคับก่อน: ไม่มี (แนะนำพื้นฐาน 4013920 ฟิสิกส์ยุคใหม่)</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800">
            <div class="text-slate-400">6. สถานที่เรียนและวันปรับปรุง มคอ.3 ล่าสุด</div>
            <div class="font-bold text-white mt-0.5">อาคาร 40205 / ศูนย์วิทยาศาสตร์ คณะวิทยาศาสตร์และเทคโนโลยี</div>
            <div class="text-slate-300">ปรับปรุงล่าสุด: 2 พฤศจิกายน พ.ศ. 2569</div>
          </div>
        </div>
      </div>

      <div class="lg:col-span-5 glass-card rounded-2xl p-6 space-y-4">
        <h2 class="text-lg font-bold text-white border-b border-slate-800 pb-2">⏱️ หมวดที่ 3 โครงสร้างเวลาเรียนและการให้คำปรึกษา</h2>
        <table class="w-full text-xs text-left border-collapse">
          <thead class="bg-slate-900 text-slate-300">
            <tr>
              <th class="p-2.5 border border-slate-800">กิจกรรมการจัดการเรียนรู้</th>
              <th class="p-2.5 border border-slate-800 text-center">ชม./สัปดาห์</th>
              <th class="p-2.5 border border-slate-800 text-center">รวม 15 สัปดาห์</th>
            </tr>
          </thead>
          <tbody class="bg-slate-950/70">
            <tr>
              <td class="p-2.5 border border-slate-800">1. บรรยายและเรียนรู้เชิงรุก (Active Lecture)</td>
              <td class="p-2.5 border border-slate-800 text-center mono">2 ชม.</td>
              <td class="p-2.5 border border-slate-800 text-center mono text-cyan-300">30 ชม.</td>
            </tr>
            <tr>
              <td class="p-2.5 border border-slate-800">2. ปฏิบัติการทดลอง / จำลอง 3 มิติ / สื่อนวัตกรรม</td>
              <td class="p-2.5 border border-slate-800 text-center mono">2 ชม.</td>
              <td class="p-2.5 border border-slate-800 text-center mono text-emerald-300">30 ชม.</td>
            </tr>
            <tr>
              <td class="p-2.5 border border-slate-800">3. การศึกษาค้นคว้าด้วยตนเอง (Self-Directed)</td>
              <td class="p-2.5 border border-slate-800 text-center mono">5 ชม.</td>
              <td class="p-2.5 border border-slate-800 text-center mono text-amber-300">75 ชม.</td>
            </tr>
            <tr class="font-bold bg-slate-900">
              <td class="p-2.5 border border-slate-800 text-white">รวมเวลาจัดการเรียนรู้ทั้งหมด</td>
              <td class="p-2.5 border border-slate-800 text-center mono text-white">9 ชม.</td>
              <td class="p-2.5 border border-slate-800 text-center mono text-amber-400">135 ชม.</td>
            </tr>
          </tbody>
        </table>

        <div class="p-3.5 rounded-xl bg-slate-900/90 border border-cyan-500/30 text-xs space-y-1.5">
          <div class="font-bold text-cyan-300">💬 ช่องทางและการนัดหมายให้คำปรึกษาทางวิชาการ (6 ชม./สัปดาห์):</div>
          <div>• <strong>เวลาประจำ:</strong> วันพุธ และ วันพฤหัสบดี เวลา 13:00–16:00 น. ณ ห้องพักอาจารย์ 9219 อาคาร 9 ศูนย์วิทยาศาสตร์</div>
          <div>• <strong>อีเมล:</strong> <span class="mono text-amber-300">chewa.t@rbru.ac.th</span> (ผศ.ดร.ชีวะ ทัศนา) • <strong>โทร:</strong> <span class="mono">093-7422654</span></div>
          <div>• <strong>LINE Official Group:</strong> <a href="https://line.me/R/ti/g/N4fjcg9Vs8" target="_blank" class="text-emerald-400 underline mono">https://line.me/R/ti/g/N4fjcg9Vs8</a></div>
        </div>
      </div>
    </section>

    <!-- SECTION 2: หมวดที่ 2 & 4 จุดมุ่งหมาย ผลลัพธ์การเรียนรู้ CLOs และ Constructive Alignment -->
    <section id="obe-alignment" class="glass-card rounded-2xl p-6 space-y-6">
      <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
        <div>
          <h2 class="text-lg md:text-xl font-bold text-white">🎯 หมวดที่ 2 และหมวดที่ 4 ความเชื่อมโยงผลลัพธ์การเรียนรู้ตามแนวทาง OBE (Backward Design &amp; Constructive Alignment)</h2>
          <p class="text-xs text-slate-400">ความสอดคล้องจาก PEOs → Phy_PLOs → YLOs (PTRU Model) → CLOs 1–4 และมาตรฐานคุณวุฒิระดับอุดมศึกษา พ.ศ. 2565 (4 ด้าน)</p>
        </div>
      </div>

      <!-- 4 CLOs Cards -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <div class="p-4 rounded-2xl bg-slate-900/90 border border-sky-500/40 flex flex-col justify-between space-y-3">
          <div>
            <div class="flex items-center justify-between">
              <span class="px-2.5 py-0.5 rounded bg-sky-500 text-slate-950 font-extrabold text-xs mono">CLO 1 (40%)</span>
              <span class="text-xs font-semibold text-sky-300">Analyze: C4</span>
            </div>
            <p class="text-xs text-slate-200 mt-2.5 leading-relaxed">
              วิเคราะห์และอธิบายปรากฏการณ์เชิงขนาด อัตราส่วนพื้นที่ผิวต่อปริมาตร การกักขังเชิงควอนตัม และความแตกต่างของสมบัติทางแสง ไฟฟ้า แม่เหล็ก ความร้อน และทางกลของวัสดุนาโนเทียบกับวัสดุมหภาคได้อย่างถูกต้องตามหลักฟิสิกส์
            </p>
          </div>
          <div class="pt-2 border-t border-slate-800 text-[11px] text-slate-400">
            เชื่อมโยง: <span class="text-sky-300 font-semibold">Phy_PLO 2 (●), Phy_PLO 3 (○)</span> | ด้านความรู้ (1.1, 1.2)
          </div>
        </div>

        <div class="p-4 rounded-2xl bg-slate-900/90 border border-emerald-500/40 flex flex-col justify-between space-y-3">
          <div>
            <div class="flex items-center justify-between">
              <span class="px-2.5 py-0.5 rounded bg-emerald-500 text-slate-950 font-extrabold text-xs mono">CLO 2 (25%)</span>
              <span class="text-xs font-semibold text-emerald-300">Apply: C3 / P4</span>
            </div>
            <p class="text-xs text-slate-200 mt-2.5 leading-relaxed">
              ปฏิบัติการสังเคราะห์โครงสร้างนาโนเบื้องต้น จำลองกระบวนการเคลือบฟิล์มบางเชิงกายภาพ และคำนวณวิเคราะห์ข้อมูลลักษณะเฉพาะของวัสดุนาโน (เช่น XRD ตามกฎของแบรกก์และสมการเชอร์เรอร์, UV-Vis Tauc Plot, SEM/AFM) ได้อย่างเป็นระบบ
            </p>
          </div>
          <div class="pt-2 border-t border-slate-800 text-[11px] text-slate-400">
            เชื่อมโยง: <span class="text-emerald-300 font-semibold">Phy_PLO 3 (●)</span> | ด้านทักษะ (2.1, 2.3, 2.7)
          </div>
        </div>

        <div class="p-4 rounded-2xl bg-slate-900/90 border border-amber-500/40 flex flex-col justify-between space-y-3">
          <div>
            <div class="flex items-center justify-between">
              <span class="px-2.5 py-0.5 rounded bg-amber-400 text-slate-950 font-extrabold text-xs mono">CLO 3 (25%)</span>
              <span class="text-xs font-semibold text-amber-300">Create: C6 / P5</span>
            </div>
            <p class="text-xs text-slate-200 mt-2.5 leading-relaxed">
              ออกแบบและสร้างสรรค์สื่อนวัตกรรมการเรียนรู้ ชุดทดลองเสมือนจริง หรือแผนจัดกิจกรรมการเรียนรู้เรื่องนาโนเทคโนโลยีเชิงฟิสิกส์ที่เชื่อมโยงกับการประยุกต์ใช้ด้านพลังงาน เซนเซอร์ เกษตรกรรม และสิ่งแวดล้อมสำหรับผู้เรียนระดับมัธยมศึกษาได้
            </p>
          </div>
          <div class="pt-2 border-t border-slate-800 text-[11px] text-slate-400">
            เชื่อมโยง: <span class="text-amber-300 font-semibold">Phy_PLO 1 (●), Phy_PLO 2 (●)</span> | ความรู้ (1.3), ทักษะ (2.4, 2.5)
          </div>
        </div>

        <div class="p-4 rounded-2xl bg-slate-900/90 border border-violet-500/40 flex flex-col justify-between space-y-3">
          <div>
            <div class="flex items-center justify-between">
              <span class="px-2.5 py-0.5 rounded bg-violet-400 text-slate-950 font-extrabold text-xs mono">CLO 4 (10%)</span>
              <span class="text-xs font-semibold text-violet-300">Characterization: A5</span>
            </div>
            <p class="text-xs text-slate-200 mt-2.5 leading-relaxed">
              แสดงออกถึงความใฝ่รู้ ความซื่อสัตย์ทางวิชาการ การปฏิบัติตามหลักความปลอดภัยทางนาโน (Nanosafety) และทำงานร่วมกันเป็นทีมในการแก้ปัญหาและสื่อสารนำเสนอผลงานวิชาการได้อย่างมืออาชีพ
            </p>
          </div>
          <div class="pt-2 border-t border-slate-800 text-[11px] text-slate-400">
            เชื่อมโยง: <span class="text-violet-300 font-semibold">Phy_PLO 4 (●), Phy_PLO 6 (●)</span> | จริยธรรม &amp; ลักษณะบุคคล
          </div>
        </div>
      </div>

      <!-- Curriculum Responsibility Mapping Table (2.4) -->
      <div class="overflow-x-auto rounded-xl border border-slate-800">
        <table class="w-full text-xs text-center border-collapse">
          <thead class="bg-slate-900 text-slate-200">
            <tr>
              <th class="p-2.5 border border-slate-800">รหัส CLO</th>
              <th class="p-2.5 border border-slate-800">Phy_PLO 1</th>
              <th class="p-2.5 border border-slate-800">Phy_PLO 2</th>
              <th class="p-2.5 border border-slate-800">Phy_PLO 3</th>
              <th class="p-2.5 border border-slate-800">Phy_PLO 4</th>
              <th class="p-2.5 border border-slate-800">Phy_PLO 5</th>
              <th class="p-2.5 border border-slate-800">Phy_PLO 6</th>
              <th class="p-2.5 border border-slate-800 text-sky-300">1. ความรู้</th>
              <th class="p-2.5 border border-slate-800 text-emerald-300">2. ทักษะ</th>
              <th class="p-2.5 border border-slate-800 text-amber-300">3. จริยธรรม</th>
              <th class="p-2.5 border border-slate-800 text-violet-300">4. ลักษณะบุคคล</th>
            </tr>
          </thead>
          <tbody class="bg-slate-950/70">
            <tr>
              <td class="p-2.5 border border-slate-800 font-bold text-sky-300">CLO 1</td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800 text-amber-400 font-bold">●</td>
              <td class="p-2.5 border border-slate-800 text-slate-400">○</td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800 text-amber-400 font-bold">●</td>
              <td class="p-2.5 border border-slate-800 text-slate-400">○</td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800"></td>
            </tr>
            <tr>
              <td class="p-2.5 border border-slate-800 font-bold text-emerald-300">CLO 2</td>
              <td class="p-2.5 border border-slate-800 text-slate-400">○</td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800 text-amber-400 font-bold">●</td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800 text-slate-400">○</td>
              <td class="p-2.5 border border-slate-800 text-amber-400 font-bold">●</td>
              <td class="p-2.5 border border-slate-800 text-slate-400">○</td>
              <td class="p-2.5 border border-slate-800"></td>
            </tr>
            <tr>
              <td class="p-2.5 border border-slate-800 font-bold text-amber-300">CLO 3</td>
              <td class="p-2.5 border border-slate-800 text-amber-400 font-bold">●</td>
              <td class="p-2.5 border border-slate-800 text-amber-400 font-bold">●</td>
              <td class="p-2.5 border border-slate-800 text-slate-400">○</td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800 text-amber-400 font-bold">●</td>
              <td class="p-2.5 border border-slate-800 text-amber-400 font-bold">●</td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800 text-slate-400">○</td>
            </tr>
            <tr>
              <td class="p-2.5 border border-slate-800 font-bold text-violet-300">CLO 4</td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800 text-amber-400 font-bold">●</td>
              <td class="p-2.5 border border-slate-800 text-slate-400">○</td>
              <td class="p-2.5 border border-slate-800 text-amber-400 font-bold">●</td>
              <td class="p-2.5 border border-slate-800"></td>
              <td class="p-2.5 border border-slate-800 text-slate-400">○</td>
              <td class="p-2.5 border border-slate-800 text-amber-400 font-bold">●</td>
              <td class="p-2.5 border border-slate-800 text-amber-400 font-bold">●</td>
            </tr>
            <tr class="bg-slate-900 font-bold text-amber-400">
              <td class="p-2.5 border border-slate-800 text-white">ภาพรวมรายวิชา</td>
              <td class="p-2.5 border border-slate-800">●</td>
              <td class="p-2.5 border border-slate-800">●</td>
              <td class="p-2.5 border border-slate-800">●</td>
              <td class="p-2.5 border border-slate-800">●</td>
              <td class="p-2.5 border border-slate-800 text-slate-400">○</td>
              <td class="p-2.5 border border-slate-800">●</td>
              <td class="p-2.5 border border-slate-800">●</td>
              <td class="p-2.5 border border-slate-800">●</td>
              <td class="p-2.5 border border-slate-800">●</td>
              <td class="p-2.5 border border-slate-800">●</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- SECTION 3: ศูนย์รวมห้องปฏิบัติการจำลองเสมือนจริง 3 มิติ (3D Interactive Simulators Hub) -->
    <section id="simulators" class="glass-card rounded-2xl p-6 space-y-4 border border-emerald-500/30">
      <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
        <div>
          <h2 class="text-lg md:text-xl font-bold text-emerald-400">🎮 ศูนย์รวมห้องปฏิบัติการจำลองเสมือนจริง 3 มิติ (3D Interactive WebGL Simulators &amp; Digital Twins)</h2>
          <p class="text-xs text-slate-400">พัฒนาตามสถาปัตยกรรม 3-Tier Unplugged-to-Plugged ของวิชาวิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์ พร้อมระบบส่งออกภาพ PNG และไฟล์ 3D Printer (Binary STL)</p>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <div class="p-4 rounded-2xl bg-slate-900/90 border border-amber-500/40 flex flex-col justify-between space-y-3">
          <div>
            <span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 text-xs font-bold mono">LAB 01 • S/V RATIO &amp; CORE-SHELL</span>
            <h3 class="text-base font-bold text-white mt-2">3D Nanoscale S/V Ratio &amp; Surface Physics Simulator</h3>
            <p class="text-xs text-slate-300 mt-1">จำลองการผ่าแบ่งลูกบาศก์ 3 มิติ และคลัสเตอร์อะตอมนาโน (Au, Ag, ZnO, Si) วิเคราะห์สัดส่วนอะตอมพื้นผิว $f_s$ และการลดลงของจุดหลอมเหลว</p>
          </div>
          <div class="flex gap-2">
            <a href="Nanoscale_SV_3D_Simulator_4014971.html" class="flex-1 py-2 rounded-xl bg-amber-500 hover:bg-amber-400 text-slate-950 font-bold text-xs text-center">🚀 เปิด 3D Simulator</a>
            <a href="worksheets/lab_01_sv_ratio.html" class="px-3 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-amber-300 text-xs font-bold border border-slate-700">📄 ใบงาน A4</a>
          </div>
        </div>

        <div class="p-4 rounded-2xl bg-slate-900/90 border border-emerald-500/40 flex flex-col justify-between space-y-3">
          <div>
            <span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 text-xs font-bold mono">LAB 02–05 • QUANTUM &amp; CARBON</span>
            <h3 class="text-base font-bold text-white mt-2">3D Quantum Confinement (Brus) &amp; Carbon Nanotube (n,m)</h3>
            <p class="text-xs text-slate-300 mt-1">สำรวจการกักขังเชิงควอนตัมใน 0D CdSe Quantum Dot, การเลื่อนสีเรืองแสง Blue Shift, โครงสร้างท่อนาโนคาร์บอน $(n,m)$ และแผ่นกราฟีน 2 มิติ</p>
          </div>
          <a href="simulations/quantum_nanolab.html" class="w-full py-2 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-bold text-xs text-center">🚀 เปิด 3D Quantum &amp; CNT Lab</a>
        </div>

        <div class="p-4 rounded-2xl bg-slate-900/90 border border-violet-500/40 flex flex-col justify-between space-y-3">
          <div>
            <span class="px-2 py-0.5 rounded bg-violet-500/20 text-violet-300 text-xs font-bold mono">LAB 07 • PVD THIN FILM</span>
            <h3 class="text-base font-bold text-white mt-2">3D Reactive RF Magnetron Sputtering Simulator</h3>
            <p class="text-xs text-slate-300 mt-1">จำลองพลาสมาอาร์กอน-ออกซิเจน สนามแม่เหล็กกักขังอิเล็กตรอน ระยะทางอิสระเฉลี่ย $\lambda_{{\text{{mfp}}}}$ และอัตราการเติบโตของฟิล์มบางนาโน $\text{{TiO}}_2, \text{{ZnO}}, \text{{TiN}}$</p>
          </div>
          <a href="simulations/sputtering_lab.html" class="w-full py-2 rounded-xl bg-violet-500 hover:bg-violet-400 text-white font-bold text-xs text-center">🚀 เปิด 3D Sputtering Lab</a>
        </div>

        <div class="p-4 rounded-2xl bg-slate-900/90 border border-cyan-500/40 flex flex-col justify-between space-y-3">
          <div>
            <span class="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 text-xs font-bold mono">LAB 09 • XRD &amp; SCHERRER</span>
            <h3 class="text-base font-bold text-white mt-2">3D XRD Crystal Structure &amp; Bragg-Scherrer Simulator</h3>
            <p class="text-xs text-slate-300 mt-1">จำลองแลตทิซผลึก 3 มิติ การแทรกสอดของรังสีเอกซ์ตามกฎของแบรกก์ $2d\sin\theta = n\lambda$ การขยายกว้างของพีคตามขนาดผลึกนาโน $D$ และส่งออกไฟล์ STL</p>
          </div>
          <a href="simulations/xrd_crystal_lab.html" class="w-full py-2 rounded-xl bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-bold text-xs text-center">🚀 เปิด 3D XRD Crystal Lab</a>
        </div>

        <div class="p-4 rounded-2xl bg-slate-900/90 border border-sky-500/40 flex flex-col justify-between space-y-3">
          <div>
            <span class="px-2 py-0.5 rounded bg-sky-500/20 text-sky-300 text-xs font-bold mono">CT-S BRIDGE • RLE VOXEL</span>
            <h3 class="text-base font-bold text-white mt-2">3D Voxel Science Lab &amp; RLE Nanostructure Builder</h3>
            <p class="text-xs text-slate-300 mt-1">เชื่อมโยงการคิดเชิงนามธรรมและการบีบอัดข้อมูล RLE 2 มิติ สู่โครงสร้างผลึกและพีระมิดควอนตัมดอท 3 มิติ (บูรณาการวิชา 4124941 &amp; 4014971)</p>
          </div>
          <a href="simulations/voxel_lab.html" class="w-full py-2 rounded-xl bg-sky-500 hover:bg-sky-400 text-slate-950 font-bold text-xs text-center">🚀 เปิด 3D Voxel Science Lab</a>
        </div>

        <div class="p-4 rounded-2xl bg-slate-900/90 border border-rose-500/40 flex flex-col justify-between space-y-3">
          <div>
            <span class="px-2 py-0.5 rounded bg-rose-500/20 text-rose-300 text-xs font-bold mono">PRINTABLE • A4 WORKSHEET</span>
            <h3 class="text-base font-bold text-white mt-2">ชุดใบงานปฏิบัติการ A4 พร้อมระบบเฉลยไดนามิก</h3>
            <p class="text-xs text-slate-300 mt-1">ใบงานปฏิบัติการที่ 1 ครบทุกตารางบันทึกผล สคริปต์ Python และคำถามวิเคราะห์ท้ายการทดลอง พร้อมปุ่มสลับแสดงเฉลยอาจารย์และสั่งพิมพ์ A4</p>
          </div>
          <a href="worksheets/lab_01_sv_ratio.html" class="w-full py-2 rounded-xl bg-rose-500 hover:bg-rose-400 text-white font-bold text-xs text-center">🖨️ เปิดใบงานปฏิบัติการ A4</a>
        </div>
      </div>
    </section>

    <!-- SECTION 4: หมวดที่ 5.1 แผนการจัดการเรียนรู้รายสัปดาห์ (15-Week Interactive Course Modules) -->
    <section id="weeks-grid" class="space-y-4">
      <div class="glass-card rounded-2xl p-5 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 class="text-lg md:text-xl font-bold text-white">📚 หมวดที่ 5.1 บทเรียนออนไลน์เชิงโต้ตอบและแผนการจัดการเรียนรู้ 15 สัปดาห์ (6-Tab Standard)</h2>
          <p class="text-xs text-slate-400">ทุกสัปดาห์ประกอบด้วย 6 แท็บมาตรฐาน: 1) WLOs 2) สาระสำคัญ &amp; SVG &amp; โค้ด Python 3) ปฏิบัติการ 3 มิติ 4) Rubrics 5) ข้อสอบ HOTS 6) เอกสารอ้างอิง APA 7</p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <input id="searchWeekInput" type="text" oninput="filterWeeks()" placeholder="🔍 ค้นหาหัวข้อ / สมการ / ปฏิบัติการ..." class="bg-slate-900 border border-slate-700 rounded-xl px-3 py-1.5 text-xs text-white focus:outline-none focus:border-cyan-400 w-56" />
          <select id="cloFilterSelect" onchange="filterWeeks()" class="bg-slate-900 border border-slate-700 rounded-xl px-3 py-1.5 text-xs text-white">
            <option value="ALL">แสดงทุก CLOs (15 สัปดาห์)</option>
            <option value="CLO 1">กรองเฉพาะ CLO 1 (วิเคราะห์ทฤษฎีนาโน)</option>
            <option value="CLO 2">กรองเฉพาะ CLO 2 (ปฏิบัติการ &amp; จำลอง 3D)</option>
            <option value="CLO 3">กรองเฉพาะ CLO 3 (สื่อนวัตกรรมการสอน)</option>
            <option value="CLO 4">กรองเฉพาะ CLO 4 (Nanosafety &amp; จริยธรรม)</option>
          </select>
        </div>
      </div>

      <!-- 15-Week Interactive Cards Grid -->
      <div id="weeksCardGrid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {cards_html}
      </div>

      <!-- Complete 15-Week Syllabus Table -->
      <details class="glass-card rounded-2xl p-5 border border-slate-800">
        <summary class="cursor-pointer font-bold text-sm text-cyan-300">📋 คลิกเพื่อเปิด/ปิดตารางแผนการจัดการเรียนรู้รายสัปดาห์ฉบับเต็มตาม มคอ.3 (15 สัปดาห์)</summary>
        <div class="mt-4 overflow-x-auto rounded-xl border border-slate-800">
          <table class="w-full text-xs text-left border-collapse">
            <thead class="bg-slate-900 text-slate-200">
              <tr>
                <th class="p-3 border border-slate-800 text-center w-14">สัปดาห์</th>
                <th class="p-3 border border-slate-800">หัวข้อบรรยายและหัวข้อปฏิบัติการ</th>
                <th class="p-3 border border-slate-800 text-center w-24">ชม. (บ/ป/ศ)</th>
                <th class="p-3 border border-slate-800 w-56">สื่อจำลอง 3 มิติ / เครื่องมือ</th>
                <th class="p-3 border border-slate-800 text-center w-28">CLOs</th>
                <th class="p-3 border border-slate-800 text-center w-28">เข้าสู่บทเรียน</th>
              </tr>
            </thead>
            <tbody class="bg-slate-950/80">
              {table_rows_html}
            </tbody>
          </table>
        </div>
      </details>
    </section>

    <!-- SECTION 5: หมวดที่ 5.2–5.4 แผนการประเมินผล, เครื่องคำนวณการบรรลุ CLO รายบุคคล และเกณฑ์รูบริกส์ -->
    <section id="assessment" class="grid grid-cols-1 lg:grid-cols-12 gap-6">
      <!-- Left 7 Cols: Assessment Blueprint Table (100%) -->
      <div class="lg:col-span-7 glass-card rounded-2xl p-6 space-y-4">
        <h2 class="text-lg font-bold text-white border-b border-slate-800 pb-2">📊 หมวดที่ 5.2 แผนการประเมินผลการเรียนรู้ตาม CLOs (Assessment Blueprint — รวม 100%)</h2>
        <div class="overflow-x-auto rounded-xl border border-slate-800">
          <table class="w-full text-xs text-center border-collapse">
            <thead class="bg-slate-900 text-slate-200">
              <tr>
                <th class="p-2.5 border border-slate-800 text-left">รายการประเมินผล / เครื่องมือวัดผล</th>
                <th class="p-2.5 border border-slate-800">สัปดาห์</th>
                <th class="p-2.5 border border-slate-800 text-sky-300">CLO 1 (40%)</th>
                <th class="p-2.5 border border-slate-800 text-emerald-300">CLO 2 (25%)</th>
                <th class="p-2.5 border border-slate-800 text-amber-300">CLO 3 (25%)</th>
                <th class="p-2.5 border border-slate-800 text-violet-300">CLO 4 (10%)</th>
                <th class="p-2.5 border border-slate-800 font-bold text-white">รวม (%)</th>
              </tr>
            </thead>
            <tbody class="bg-slate-950/70">
              <tr>
                <td class="p-2.5 border border-slate-800 text-left">1. แบบฝึกหัดและทดสอบย่อยวิเคราะห์มโนทัศน์ระดับนาโน</td>
                <td class="p-2.5 border border-slate-800 mono">ตลอดภาค, 6</td>
                <td class="p-2.5 border border-slate-800 mono text-sky-300">10%</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800 font-bold mono">10%</td>
              </tr>
              <tr>
                <td class="p-2.5 border border-slate-800 text-left">2. ปฏิบัติการทดลอง รายงานปฏิบัติการ และวิเคราะห์ชุดจำลอง 3 มิติ</td>
                <td class="p-2.5 border border-slate-800 mono">1–12</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800 mono text-emerald-300">20%</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800 font-bold mono">20%</td>
              </tr>
              <tr>
                <td class="p-2.5 border border-slate-800 text-left">3. การสอบวัดผลกลางภาคเรียน (Midterm Examination)</td>
                <td class="p-2.5 border border-slate-800 mono">8</td>
                <td class="p-2.5 border border-slate-800 mono text-sky-300">15%</td>
                <td class="p-2.5 border border-slate-800 mono text-emerald-300">2.5%</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800 font-bold mono">17.5%</td>
              </tr>
              <tr>
                <td class="p-2.5 border border-slate-800 text-left">4. โครงงานออกแบบสื่อนวัตกรรม / ชุดทดลอง พร้อมแผนจัดการเรียนรู้</td>
                <td class="p-2.5 border border-slate-800 mono">11–15</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800 mono text-amber-300">15%</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800 font-bold mono">15%</td>
              </tr>
              <tr>
                <td class="p-2.5 border border-slate-800 text-left">5. การนำเสนอผลงานและสาธิตการจัดการเรียนรู้ (Micro-teaching)</td>
                <td class="p-2.5 border border-slate-800 mono">15</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800 mono text-amber-300">10%</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800 font-bold mono">10%</td>
              </tr>
              <tr>
                <td class="p-2.5 border border-slate-800 text-left">6. ความปลอดภัยทางนาโน ความรับผิดชอบ และการทำงานเป็นทีม</td>
                <td class="p-2.5 border border-slate-800 mono">1–15</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800 mono text-violet-300">10%</td>
                <td class="p-2.5 border border-slate-800 font-bold mono">10%</td>
              </tr>
              <tr>
                <td class="p-2.5 border border-slate-800 text-left">7. การสอบวัดผลปลายภาคเรียน (Final Examination)</td>
                <td class="p-2.5 border border-slate-800 mono">15</td>
                <td class="p-2.5 border border-slate-800 mono text-sky-300">15%</td>
                <td class="p-2.5 border border-slate-800 mono text-emerald-300">2.5%</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800 font-bold mono">17.5%</td>
              </tr>
              <tr class="bg-slate-900 font-bold text-white">
                <td class="p-2.5 border border-slate-800 text-left">รวมสัดส่วนคะแนนทั้งสิ้น</td>
                <td class="p-2.5 border border-slate-800">-</td>
                <td class="p-2.5 border border-slate-800 mono text-sky-300">40%</td>
                <td class="p-2.5 border border-slate-800 mono text-emerald-300">25%</td>
                <td class="p-2.5 border border-slate-800 mono text-amber-300">25%</td>
                <td class="p-2.5 border border-slate-800 mono text-violet-300">10%</td>
                <td class="p-2.5 border border-slate-800 mono text-emerald-400">100%</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Right 5 Cols: Interactive OBE CLO Attainment & Grade Simulator -->
      <div class="lg:col-span-5 glass-card rounded-2xl p-6 space-y-4 border border-amber-500/30">
        <h2 class="text-lg font-bold text-amber-300 border-b border-slate-800 pb-2">🧮 เครื่องคำนวณการบรรลุ CLO รายบุคคลและเกรดตามเกณฑ์ OBE</h2>
        <p class="text-xs text-slate-300">
          เกณฑ์ข้อบังคับ มรภ.รำไพพรรณี พ.ศ. 2566: นักศึกษาต้องได้คะแนนในแต่ละ CLO (CLO 1–4) <strong>ไม่ต่ำกว่าร้อยละ 50</strong> จึงจะถือว่าบรรลุผลลัพธ์การเรียนรู้ครบถ้วน
        </p>

        <div class="space-y-3 text-xs">
          <div>
            <div class="flex justify-between mb-1">
              <span>คะแนน CLO 1 (เต็ม 40 คะแนน — เกณฑ์ผ่าน ≥ 20):</span>
              <span id="lblClo1" class="mono font-bold text-sky-300">34.0 / 40 (85.0%)</span>
            </div>
            <input id="inpClo1" type="range" min="0" max="40" step="0.5" value="34" oninput="calcOBE()" class="w-full accent-sky-400" />
          </div>
          <div>
            <div class="flex justify-between mb-1">
              <span>คะแนน CLO 2 (เต็ม 25 คะแนน — เกณฑ์ผ่าน ≥ 12.5):</span>
              <span id="lblClo2" class="mono font-bold text-emerald-300">21.0 / 25 (84.0%)</span>
            </div>
            <input id="inpClo2" type="range" min="0" max="25" step="0.5" value="21" oninput="calcOBE()" class="w-full accent-emerald-400" />
          </div>
          <div>
            <div class="flex justify-between mb-1">
              <span>คะแนน CLO 3 (เต็ม 25 คะแนน — เกณฑ์ผ่าน ≥ 12.5):</span>
              <span id="lblClo3" class="mono font-bold text-amber-300">22.0 / 25 (88.0%)</span>
            </div>
            <input id="inpClo3" type="range" min="0" max="25" step="0.5" value="22" oninput="calcOBE()" class="w-full accent-amber-400" />
          </div>
          <div>
            <div class="flex justify-between mb-1">
              <span>คะแนน CLO 4 (เต็ม 10 คะแนน — เกณฑ์ผ่าน ≥ 5.0):</span>
              <span id="lblClo4" class="mono font-bold text-violet-300">9.0 / 10 (90.0%)</span>
            </div>
            <input id="inpClo4" type="range" min="0" max="10" step="0.5" value="9" oninput="calcOBE()" class="w-full accent-violet-400" />
          </div>
        </div>

        <div class="p-4 rounded-2xl bg-slate-950 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs text-slate-400">คะแนนรวม / ระดับผลการเรียน</div>
            <div id="obeTotalGrade" class="text-xl font-extrabold text-emerald-400 mono mt-0.5">86.0% → เกรด A (4.0)</div>
          </div>
          <div id="obeMasteryBadge" class="px-3 py-1.5 rounded-xl bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 text-xs font-bold">
            ✓ บรรลุครบทุก CLO (≥ 50%)
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 6: หมวดที่ 5.4 เกณฑ์รูบริกส์เชิงวิเคราะห์ (CLO 3 — 25%) & หมวดที่ 6–7 ทรัพยากรและการทวนสอบ -->
    <section id="rubrics" class="glass-card rounded-2xl p-6 space-y-4">
      <h2 class="text-lg font-bold text-white border-b border-slate-800 pb-2">🏆 หมวดที่ 5.4 เกณฑ์รูบริกส์เชิงวิเคราะห์สำหรับประเมินโครงงานสื่อนวัตกรรมและการสาธิตการสอน (CLO 3 — 25%)</h2>
      <div class="overflow-x-auto rounded-xl border border-slate-800">
        <table class="w-full text-xs text-left border-collapse">
          <thead class="bg-slate-900 text-slate-200">
            <tr>
              <th class="p-3 border border-slate-800 w-1/5">ประเด็นการประเมิน (น้ำหนัก)</th>
              <th class="p-3 border border-slate-800 text-emerald-400">ดีเยี่ยม (4)</th>
              <th class="p-3 border border-slate-800 text-cyan-400">ดี (3)</th>
              <th class="p-3 border border-slate-800 text-amber-400">พอใช้ (2)</th>
              <th class="p-3 border border-slate-800 text-rose-400">ควรปรับปรุง (1)</th>
            </tr>
          </thead>
          <tbody class="bg-slate-950/75 text-slate-300">
            <tr>
              <td class="p-3 border border-slate-800 font-bold text-white">1. ความถูกต้องของมโนทัศน์ทางฟิสิกส์ระดับนาโน (8%)</td>
              <td class="p-3 border border-slate-800">อธิบายหลักการ สมการ และปรากฏการณ์ระดับนาโนได้ถูกต้องแม่นยำครบถ้วน ไม่ก่อให้เกิดมโนทัศน์คลาดเคลื่อนแก่ผู้เรียน</td>
              <td class="p-3 border border-slate-800">อธิบายหลักการทางฟิสิกส์ระดับนาโนได้ถูกต้องเป็นส่วนใหญ่ มีจุดคลาดเคลื่อนเล็กน้อยในรายละเอียดรอง</td>
              <td class="p-3 border border-slate-800">อธิบายหลักการพื้นฐานได้บางส่วน แต่ยังขาดความเชื่อมโยงเชิงฟิสิกส์หรือมีมโนทัศน์คลาดเคลื่อนบางประเด็น</td>
              <td class="p-3 border border-slate-800">อธิบายหลักการทางฟิสิกส์ระดับนาโนผิดพลาดในสาระสำคัญ ไม่สามารถเชื่อมโยงทฤษฎีได้</td>
            </tr>
            <tr>
              <td class="p-3 border border-slate-800 font-bold text-white">2. ความคิดสร้างสรรค์และคุณภาพของสื่อนวัตกรรม/ชุดทดลอง (7%)</td>
              <td class="p-3 border border-slate-800">สื่อ/ชุดทดลองแปลงปรากฏการณ์ระดับนาโนที่มองไม่เห็นให้เป็นรูปธรรมได้อย่างโดดเด่น ปลอดภัย ใช้งานได้จริงและทนทาน</td>
              <td class="p-3 border border-slate-800">สื่อ/ชุดทดลองช่วยให้เห็นภาพระดับนาโนได้ชัดเจน มีความปลอดภัยและนำไปใช้ในชั้นเรียนได้ดี</td>
              <td class="p-3 border border-slate-800">สื่อ/ชุดทดลองใช้งานได้ในระดับพื้นฐาน แต่ยังขาดความชัดเจนในการสื่อความหมายหรือต้องปรับปรุงด้านความปลอดภัย</td>
              <td class="p-3 border border-slate-800">สื่อ/ชุดทดลองไม่สามารถทำงานได้ตามวัตถุประสงค์ หรือมีความเสี่ยงด้านความปลอดภัย</td>
            </tr>
            <tr>
              <td class="p-3 border border-slate-800 font-bold text-white">3. การออกแบบแผนจัดกิจกรรมการเรียนรู้เชิงรุก (5%)</td>
              <td class="p-3 border border-slate-800">กิจกรรมการเรียนรู้เน้นการสืบสอบ (Inquiry/STEM) สอดคล้องกับตัวชี้วัด มีการวัดผลที่ตรงกับจุดประสงค์อย่างเป็นระบบ</td>
              <td class="p-3 border border-slate-800">กิจกรรมการเรียนรู้ส่งเสริมการมีส่วนร่วมของผู้เรียนและมีการวัดประเมินผลสอดคล้องกับเนื้อหา</td>
              <td class="p-3 border border-slate-800">กิจกรรมการเรียนรู้ยังเน้นการบรรยายเป็นหลัก การวัดประเมินผลครอบคลุมเนื้อหาเพียงบางส่วน</td>
              <td class="p-3 border border-slate-800">แผนการจัดการเรียนรู้ขาดความเชื่อมโยงระหว่างจุดประสงค์ กิจกรรม และการวัดผล</td>
            </tr>
            <tr>
              <td class="p-3 border border-slate-800 font-bold text-white">4. ทักษะการสื่อสารและการสาธิตการสอน (Micro-teaching) (5%)</td>
              <td class="p-3 border border-slate-800">สื่อสารชัดเจน น่าสนใจ บริหารเวลาดีเยี่ยม ตั้งคำถามกระตุ้นคิดและตอบข้อซักถามเชิงลึกได้อย่างมั่นใจ</td>
              <td class="p-3 border border-slate-800">สื่อสารชัดเจน ลำดับขั้นตอนการสอนดี ตอบคำถามได้ถูกต้องเป็นส่วนใหญ่</td>
              <td class="p-3 border border-slate-800">สื่อสารเข้าใจได้ในระดับพื้นฐาน การบริหารเวลาหรือการตอบคำถามยังไม่คล่องตัว</td>
              <td class="p-3 border border-slate-800">สื่อสารสับสน ขาดการเตรียมความพร้อมในการสาธิตและไม่สามารถตอบคำถามหลักได้</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

  </main>

  <footer class="border-t border-slate-800 bg-slate-950 py-6 mt-10">
    <div class="max-w-7xl mx-auto px-4 flex flex-wrap items-center justify-between gap-4 text-xs text-slate-400">
      <div>
        <strong class="text-white">รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology)</strong> • หลักสูตรครุศาสตรบัณฑิต สาขาวิชาฟิสิกส์<br>
        คณะครุศาสตร์ และคณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี • ผู้สอน: ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา
      </div>
      <div class="flex gap-3">
        <a href="course_4124941.html" class="text-cyan-400 hover:underline font-semibold">ดูพอร์ทัลคู่ขนาน: 4124941 วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์ →</a>
      </div>
    </div>
  </footer>

  <script>
    function filterWeeks() {{
      const q = document.getElementById('searchWeekInput').value.toLowerCase();
      const clo = document.getElementById('cloFilterSelect').value;
      document.querySelectorAll('.week-card').forEach(card => {{
        const matchText = card.dataset.title.toLowerCase().includes(q);
        const matchClo = (clo === 'ALL') || card.dataset.clos.includes(clo);
        card.style.display = (matchText && matchClo) ? 'flex' : 'none';
      }});
    }}

    function calcOBE() {{
      const c1 = parseFloat(document.getElementById('inpClo1').value);
      const c2 = parseFloat(document.getElementById('inpClo2').value);
      const c3 = parseFloat(document.getElementById('inpClo3').value);
      const c4 = parseFloat(document.getElementById('inpClo4').value);

      const p1 = (c1 / 40) * 100, p2 = (c2 / 25) * 100, p3 = (c3 / 25) * 100, p4 = (c4 / 10) * 100;
      document.getElementById('lblClo1').textContent = `${{c1.toFixed(1)}} / 40 (${{p1.toFixed(1)}}%)`;
      document.getElementById('lblClo2').textContent = `${{c2.toFixed(1)}} / 25 (${{p2.toFixed(1)}}%)`;
      document.getElementById('lblClo3').textContent = `${{c3.toFixed(1)}} / 25 (${{p3.toFixed(1)}}%)`;
      document.getElementById('lblClo4').textContent = `${{c4.toFixed(1)}} / 10 (${{p4.toFixed(1)}}%)`;

      const tot = c1 + c2 + c3 + c4;
      let grade = 'F (0.0)';
      if (tot >= 80) grade = 'A (4.0 ดีเยี่ยม)';
      else if (tot >= 75) grade = 'B+ (3.5 ดีมาก)';
      else if (tot >= 70) grade = 'B (3.0 ดี)';
      else if (tot >= 65) grade = 'C+ (2.5 ดีพอใช้)';
      else if (tot >= 60) grade = 'C (2.0 พอใช้)';
      else if (tot >= 55) grade = 'D+ (1.5 อ่อน)';
      else if (tot >= 50) grade = 'D (1.0 อ่อนมาก)';

      document.getElementById('obeTotalGrade').textContent = `${{tot.toFixed(1)}}% → เกรด ${{grade}}`;

      const badge = document.getElementById('obeMasteryBadge');
      if (p1 >= 50 && p2 >= 50 && p3 >= 50 && p4 >= 50) {{
        badge.textContent = '✓ บรรลุครบทุก CLO (≥ 50%)';
        badge.className = 'px-3 py-1.5 rounded-xl bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 text-xs font-bold';
      }} else {{
        badge.textContent = '⚠ มี CLO ต่ำกว่า 50% (ต้องเข้าคลินิกซ่อมเสริม)';
        badge.className = 'px-3 py-1.5 rounded-xl bg-rose-500/20 text-rose-300 border border-rose-500/40 text-xs font-bold';
      }}
    }}
  </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(index_html)

# Now generate course_4124941.html (Companion Portal directly from มคอ 3 วิทยาการคำนวณ.pdf)
cs_weeks = [
    (1, "ปฐมนิเทศและภาพรวมวิทยาการคำนวณ", "4 เสาหลักของแนวคิดเชิงคำนวณ (CT) และปฏิบัติการที่ 1 สำรวจและวิเคราะห์แนวคิด CT จากโจทย์วิทยาศาสตร์", "CLO 1, CLO 4"),
    (2, "การคิดเชิงนามธรรมและการแยกส่วนประกอบปัญหา", "Abstraction & Decomposition, การแปลงภาพ 2D RLE สู่ 3D Voxel Science Lab Simulator", "CLO 1, CLO 2"),
    (3, "การหารูปแบบและการคิดเชิงตรรกะทางวิทยาศาสตร์", "Pattern Recognition ในข้อมูลการทดลอง และสร้างแบบจำลองรูปแบบการเคลื่อนที่", "CLO 1, CLO 2"),
    (4, "การออกแบบขั้นตอนวิธี รหัสลำลอง และผังงาน", "Algorithm Design, Pseudocode, Flowchart (Draw.io / Flowgorithm) และตรวจสอบด้วย Trace Table", "CLO 1"),
    (5, "การเขียนโปรแกรมอย่างง่าย 1: โครงสร้างลำดับและเงื่อนไข", "ตัวแปร ชนิดข้อมูล โครงสร้าง If-Else จำลองเครื่องวัดอุณหภูมิและจำแนกสถานะสาร (Scratch/Blockly)", "CLO 1, CLO 3"),
    (6, "การเขียนโปรแกรมอย่างง่าย 2: การวนซ้ำและฟังก์ชัน", "Loops (For, While), การดีบัก (Debugging) สร้างกราฟการเคลื่อนที่แนวตรง และทดสอบย่อยครั้งที่ 1", "CLO 1, CLO 3, CLO 4"),
    (7, "การเขียนโปรแกรมภาษาไพทอนเพื่อการประมวลผลวิทยาศาสตร์", "Python 3 บน Google Colab, List/Dictionary และพลอตกราฟผลการทดลองเคมีและฟิสิกส์ด้วย Matplotlib", "CLO 2, CLO 3"),
    (8, "การประเมินผลกลางภาคเรียน (Midterm Examination)", "ทดสอบข้อเขียนเชิงวิเคราะห์และสอบภาคปฏิบัติการเขียนโปรแกรมแก้ปัญหาทางวิทยาศาสตร์", "CLO 1, CLO 2"),
    (9, "การจำลองสถานการณ์ทางวิทยาศาสตร์ด้วยคอมพิวเตอร์", "Science Simulations: การเคลื่อนที่แบบโพรเจกไทล์ การตกอิสระ และการแทรกสอดของคลื่น 3 มิติ", "CLO 2, CLO 3"),
    (10, "การจัดการสารสนเทศและวิทยาศาสตร์ข้อมูลเบื้องต้น", "รวบรวมข้อมูลด้วยเซนเซอร์/Open Data และจัดทำแดชบอร์ดข้อมูลสภาพอากาศ/สิ่งแวดล้อมท้องถิ่นจันทบุรี", "CLO 2, CLO 4"),
    (11, "ความปลอดภัยทางไซเบอร์ จริยธรรม และกฎหมายคอมพิวเตอร์", "พ.ร.บ. คอมพิวเตอร์, PDPA, การรู้เท่าทันสื่อดิจิทัล และแนวปฏิบัติ Digital Citizenship ในโรงเรียน", "CLO 4"),
    (12, "การออกแบบการจัดการเรียนรู้วิทยาการคำนวณในหลักสูตรสถานศึกษา", "วิเคราะห์ตัวชี้วัดสาระเทคโนโลยี (วิทยาการคำนวณ) บูรณาการ STEM & Active Learning ตาม Backward Design", "CLO 1, CLO 3"),
    (13, "การผลิตสื่อนวัตกรรมและชุดกิจกรรมการเรียนรู้วิทยาการคำนวณ", "ออกแบบชุดสื่อ Unplugged ควบคู่กับสื่อดิจิทัล/3D Simulator และสร้างเกณฑ์วัดผล Rubrics", "CLO 3, CLO 4"),
    (14, "การสาธิตการจัดการเรียนรู้และการสอนจุลภาค (Micro-teaching)", "ฝึกปฏิบัติการสอนจุลภาคโดยใช้สื่อนวัตกรรมและแผนการสอนที่พัฒนาขึ้น พร้อมรับข้อเสนอแนะ", "CLO 1, CLO 2, CLO 3, CLO 4"),
    (15, "นิทรรศการนวัตกรรมโครงงาน สรุปบทเรียน และสอบปลายภาค", "Final Project Showcase, กิจกรรมสะท้อนคิด (AAR) รายบุคคล และการสอบวัดผลปลายภาคเรียน", "CLO 1, CLO 2, CLO 3, CLO 4")
]

cs_rows = "".join([
    f"""<tr class="border-t border-slate-800 hover:bg-slate-900/60">
      <td class="p-3 text-center font-bold mono text-violet-300">{w[0]}</td>
      <td class="p-3"><div class="font-bold text-white">{w[1]}</div><div class="text-xs text-slate-400 mt-0.5">{w[2]}</div></td>
      <td class="p-3 text-center mono text-xs">2 / 2 / 5</td>
      <td class="p-3 text-center"><span class="px-2 py-0.5 rounded bg-violet-500/20 text-violet-300 border border-violet-500/30 text-xs font-bold">{w[3]}</span></td>
    </tr>"""
    for w in cs_weeks
])

cs_html = f"""<!DOCTYPE html>
<html lang="th" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>4124941 วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์ | มคอ.3 ต้นแบบสถาปัตยกรรม</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
  <style>
    body {{
      font-family: 'IBM Plex Sans Thai', sans-serif;
      background: radial-gradient(circle at top right, #1e1b4b 0%, #090d16 60%, #05080f 100%);
      color: #e2e8f0;
    }}
    .mono {{ font-family: 'JetBrains Mono', monospace; }}
    .glass-card {{
      background: rgba(15, 23, 42, 0.82);
      backdrop-filter: blur(12px);
      border: 1px solid rgba(167, 139, 250, 0.22);
    }}
  </style>
</head>
<body class="min-h-screen flex flex-col">
  <header class="sticky top-0 z-40 bg-slate-950/90 backdrop-blur-md border-b border-slate-800">
    <div class="max-w-7xl mx-auto px-4 py-3 flex flex-wrap items-center justify-between gap-3">
      <div class="flex items-center gap-3">
        <a href="index.html" class="px-3.5 py-1.5 rounded-xl bg-cyan-500 hover:bg-cyan-400 text-slate-950 text-xs font-bold transition">
          ← กลับสู่เว็บไซต์หลัก: 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์
        </a>
        <div>
          <h1 class="text-base md:text-lg font-bold text-white">รายวิชา 4124941 วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์ (Computational Science for Teaching Science)</h1>
          <p class="text-xs text-slate-400">ข้อมูลต้นแบบจาก มคอ 3 วิทยาการคำนวณ.pdf • 3(2-2-5) • ผู้สอน: ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา</p>
        </div>
      </div>
      <div class="flex items-center gap-2">
        <a href="simulations/voxel_lab.html" class="px-3 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold">🎮 เปิด 3D Voxel &amp; RLE Simulator</a>
        <a href="มคอ 3  วิทยาการคำนวณ.pdf" target="_blank" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-violet-300 border border-slate-700 text-xs font-bold">📄 เปิดไฟล์ PDF ต้นฉบับ</a>
      </div>
    </div>
  </header>

  <main class="max-w-7xl w-full mx-auto px-4 py-6 space-y-6 flex-1">
    <section class="glass-card rounded-2xl p-6 space-y-4">
      <h2 class="text-lg font-bold text-violet-300">🏛️ ข้อมูลทั่วไปและผลลัพธ์การเรียนรู้ระดับรายวิชา (CLOs 1–4 จาก มคอ.3 วิทยาการคำนวณสำหรับการสอนวิทยาศาสตร์)</h2>
      <p class="text-xs md:text-sm text-slate-300 leading-relaxed">
        <strong>คำอธิบายรายวิชา:</strong> วิเคราะห์หลักการแนวคิดเชิงคำนวณเพื่อพัฒนาทักษะการคิดเชิงนามธรรมการใช้เหตุผลเชิงตรรกะในการแยกส่วนประกอบและการย่อยปัญหาผ่านกระบวนการหารูปแบบในการแก้ไขปัญหาอย่างเป็นขั้นตอนและเป็นระบบ การเขียนรหัสลำลองและผังงาน การออกแบบและการเขียนโปรแกรมอย่างง่ายที่สอดคล้องเหมาะสมกับสถานการณ์และบริบทของสถานศึกษา ประยุกต์ใช้แนวคิดเชิงคำนวณเพื่อการจัดการเรียนรู้วิทยาศาสตร์
      </p>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
        <div class="p-3.5 rounded-xl bg-slate-900 border border-slate-800">
          <div class="font-bold text-violet-300 mono">CLO 1 (30%) • Analyze C4 / Apply C3</div>
          <p class="text-slate-300 mt-1">มีทักษะการคิดเชิงคำนวณในการคิดวิเคราะห์ แก้ปัญหาอย่างเป็นขั้นตอน ด้วยการใช้เหตุผลเชิงตรรกะ ออกแบบอัลกอริทึม ผังงาน รหัสลำลอง และอธิบายหลักการทำงานของระบบคอมพิวเตอร์</p>
        </div>
        <div class="p-3.5 rounded-xl bg-slate-900 border border-slate-800">
          <div class="font-bold text-cyan-300 mono">CLO 2 (25%) • Apply C3 / P4</div>
          <p class="text-slate-300 mt-1">มีทักษะในการค้นหาข้อมูลหรือสารสนเทศ ประเมิน จัดการ วิเคราะห์ สังเคราะห์ และนำสารสนเทศไปใช้ในการแก้ปัญหาด้วยซอฟต์แวร์หรือบริการดิจิทัลที่หลากหลาย</p>
        </div>
        <div class="p-3.5 rounded-xl bg-slate-900 border border-slate-800">
          <div class="font-bold text-emerald-300 mono">CLO 3 (30%) • Create C6 / P5</div>
          <p class="text-slate-300 mt-1">ประยุกต์ความรู้ด้านวิทยาการคอมพิวเตอร์ สื่อดิจิทัล และ ICT ในการแก้ปัญหาในชีวิตจริง ผ่านการพัฒนาโครงงานบูรณาการวิทยาศาสตร์และการเขียนโปรแกรมอย่างง่าย</p>
        </div>
        <div class="p-3.5 rounded-xl bg-slate-900 border border-slate-800">
          <div class="font-bold text-amber-300 mono">CLO 4 (15%) • Characterization A5</div>
          <p class="text-slate-300 mt-1">ใช้เทคโนโลยีสารสนเทศและการสื่อสารอย่างปลอดภัย รู้เท่าทัน มีจริยธรรม เข้าใจกฎหมายคอมพิวเตอร์ PDPA ลิขสิทธิ์ข้อมูล และทำงานร่วมกับผู้อื่นตามจรรยาบรรณวิชาชีพ</p>
        </div>
      </div>
    </section>

    <section class="glass-card rounded-2xl p-6 space-y-4">
      <h2 class="text-lg font-bold text-white">📅 แผนการจัดการเรียนรู้รายสัปดาห์ (15 สัปดาห์ — รายวิชา 4124941)</h2>
      <div class="overflow-x-auto rounded-xl border border-slate-800">
        <table class="w-full text-xs text-left border-collapse">
          <thead class="bg-slate-900 text-slate-200">
            <tr>
              <th class="p-3 border border-slate-800 text-center w-16">สัปดาห์</th>
              <th class="p-3 border border-slate-800">หัวข้อบรรยายและหัวข้อปฏิบัติการ</th>
              <th class="p-3 border border-slate-800 text-center w-28">ชม. (บ/ป/ศ)</th>
              <th class="p-3 border border-slate-800 text-center w-36">CLOs</th>
            </tr>
          </thead>
          <tbody class="bg-slate-950/80">
            {cs_rows}
          </tbody>
        </table>
      </div>
    </section>
  </main>
</body>
</html>
"""

with open("course_4124941.html", "w", encoding="utf-8") as f:
    f.write(cs_html)

print("Successfully generated index.html and course_4124941.html")

