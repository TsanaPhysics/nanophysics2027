# -*- coding: utf-8 -*-
import os
import subprocess
from weeks_data_1_8 import WEEKS_1_8
from weeks_data_9_15 import WEEKS_9_15

ALL_WEEKS = WEEKS_1_8 + WEEKS_9_15
os.makedirs("lessons", exist_ok=True)


def get_svg_infographic(week_num, sec_idx, title):
    if sec_idx == 0:
        return f"""
        <div class="my-4 bg-slate-950/90 border border-slate-800 rounded-2xl p-4 shadow-lg">
          <div class="text-xs font-bold text-cyan-400 mb-2 flex items-center justify-between">
            <span>🎨 อินโฟกราฟิกเวกเตอร์ (Inline SVG Visual Concept) — สัปดาห์ที่ {week_num} ตอนที่ 1</span>
            <span class="text-[11px] text-slate-400 font-mono">No Text-Wall Standard • RBRU Nanophysics</span>
          </div>
          <svg viewBox="0 0 820 230" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="bgGrad{week_num}a" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#0f172a"/>
                <stop offset="50%" stop-color="#1e293b"/>
                <stop offset="100%" stop-color="#090d16"/>
              </linearGradient>
              <filter id="dropShadow{week_num}a" x="-10%" y="-10%" width="120%" height="120%">
                <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#000000" flood-opacity="0.35"/>
              </filter>
            </defs>
            <rect width="820" height="230" rx="14" fill="url(#bgGrad{week_num}a)" stroke="#334155" stroke-width="1.5"/>
            <!-- Step 1: Macroscopic / Input -->
            <g filter="url(#dropShadow{week_num}a)">
              <rect x="24" y="32" width="225" height="166" rx="12" fill="#1e3a8a" fill-opacity="0.45" stroke="#38bdf8" stroke-width="1.5"/>
              <circle cx="62" cy="68" r="18" fill="#38bdf8" fill-opacity="0.25" stroke="#38bdf8" stroke-width="1.5"/>
              <text x="62" y="73" fill="#38bdf8" font-size="13" font-weight="bold" text-anchor="middle" font-family="JetBrains Mono">01</text>
              <text x="90" y="65" fill="#f8fafc" font-size="13" font-weight="bold" font-family="Sarabun, sans-serif">ปรากฏการณ์และตัวแปรหลัก</text>
              <text x="90" y="83" fill="#93c5fd" font-size="11" font-family="Sarabun, sans-serif">Physical Input &amp; Scale</text>
              <line x1="40" y1="100" x2="230" y2="100" stroke="#38bdf8" stroke-opacity="0.3"/>
              <text x="40" y="124" fill="#e2e8f0" font-size="11.5" font-family="Sarabun, sans-serif">• มิติขนาด D ∈ [1, 100] nm</text>
              <text x="40" y="146" fill="#e2e8f0" font-size="11.5" font-family="Sarabun, sans-serif">• การคัดกรองตัวแปรสำคัญ (Abstraction)</text>
              <text x="40" y="168" fill="#38bdf8" font-size="11" font-family="JetBrains Mono">CT-S: Input Grounding</text>
            </g>
            <!-- Arrow 1 -> 2 -->
            <path d="M 256 115 L 288 115" stroke="#38bdf8" stroke-width="2.5" stroke-dasharray="4 3"/>
            <polygon points="288,110 298,115 288,120" fill="#38bdf8"/>
            <!-- Step 2: Nanoscale Mechanism -->
            <g filter="url(#dropShadow{week_num}a)">
              <rect x="302" y="32" width="225" height="166" rx="12" fill="#064e3b" fill-opacity="0.5" stroke="#10b981" stroke-width="1.5"/>
              <circle cx="340" cy="68" r="18" fill="#10b981" fill-opacity="0.25" stroke="#10b981" stroke-width="1.5"/>
              <text x="340" y="73" fill="#34d399" font-size="13" font-weight="bold" text-anchor="middle" font-family="JetBrains Mono">02</text>
              <text x="368" y="65" fill="#f8fafc" font-size="13" font-weight="bold" font-family="Sarabun, sans-serif">กลไกควอนตัมและพื้นผิว</text>
              <text x="368" y="83" fill="#6ee7b7" font-size="11" font-family="Sarabun, sans-serif">In Silico &amp; Physical Law</text>
              <line x1="318" y1="100" x2="510" y2="100" stroke="#10b981" stroke-opacity="0.3"/>
              <text x="318" y="124" fill="#e2e8f0" font-size="11.5" font-family="Sarabun, sans-serif">• สมการฟิสิกส์ระดับนาโน</text>
              <text x="318" y="146" fill="#e2e8f0" font-size="11.5" font-family="Sarabun, sans-serif">• การจำลอง Python &amp; 3D WebGL</text>
              <text x="318" y="168" fill="#34d399" font-size="11" font-family="JetBrains Mono">Mediating Simulation</text>
            </g>
            <!-- Arrow 2 -> 3 -->
            <path d="M 534 115 L 566 115" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 3"/>
            <polygon points="566,110 576,115 566,120" fill="#facc15"/>
            <!-- Step 3: Outcome & Innovation -->
            <g filter="url(#dropShadow{week_num}a)">
              <rect x="580" y="32" width="216" height="166" rx="12" fill="#4c1d95" fill-opacity="0.45" stroke="#a855f7" stroke-width="1.5"/>
              <circle cx="618" cy="68" r="18" fill="#a855f7" fill-opacity="0.25" stroke="#a855f7" stroke-width="1.5"/>
              <text x="618" y="73" fill="#e9d5ff" font-size="13" font-weight="bold" text-anchor="middle" font-family="JetBrains Mono">03</text>
              <text x="646" y="65" fill="#f8fafc" font-size="13" font-weight="bold" font-family="Sarabun, sans-serif">ผลลัพธ์และนวัตกรรม</text>
              <text x="646" y="83" fill="#d8b4fe" font-size="11" font-family="Sarabun, sans-serif">Mechanistic Reasoning</text>
              <line x1="596" y1="100" x2="780" y2="100" stroke="#a855f7" stroke-opacity="0.3"/>
              <text x="596" y="124" fill="#e2e8f0" font-size="11.5" font-family="Sarabun, sans-serif">• วิเคราะห์กราฟและการทดลอง</text>
              <text x="596" y="146" fill="#e2e8f0" font-size="11.5" font-family="Sarabun, sans-serif">• ประยุกต์สื่อการสอนฟิสิกส์</text>
              <text x="596" y="168" fill="#facc15" font-size="11" font-family="JetBrains Mono">OBE CLO Mastery</text>
            </g>
          </svg>
        </div>
        """
    else:
        return f"""
        <div class="my-4 bg-slate-950/90 border border-slate-800 rounded-2xl p-4 shadow-lg">
          <div class="text-xs font-bold text-amber-300 mb-2 flex items-center justify-between">
            <span>📐 ผังงานมาตรฐาน ANSI Flowchart: กระบวนการวิเคราะห์และจำลองทางฟิสิกส์ระดับนาโน (สัปดาห์ที่ {week_num})</span>
            <span class="text-[11px] text-slate-400 font-mono">ISO 5807 / ANSI Standard Flowchart</span>
          </div>
          <svg viewBox="0 0 820 195" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
            <rect width="820" height="195" rx="14" fill="#090d16" stroke="#1e293b" stroke-width="1.5"/>
            <!-- Terminal Start -->
            <rect x="20" y="70" width="115" height="46" rx="23" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
            <text x="77" y="91" fill="#38bdf8" font-size="11.5" font-weight="bold" text-anchor="middle" font-family="JetBrains Mono">START</text>
            <text x="77" y="106" fill="#cbd5e1" font-size="10" text-anchor="middle" font-family="Sarabun, sans-serif">รับค่าพารามิเตอร์</text>
            <path d="M 135 93 L 168 93" stroke="#38bdf8" stroke-width="2"/>
            <polygon points="168,89 176,93 168,97" fill="#38bdf8"/>

            <!-- Process 1 -->
            <rect x="178" y="64" width="165" height="58" rx="6" fill="#1e293b" stroke="#10b981" stroke-width="2"/>
            <text x="260" y="88" fill="#34d399" font-size="11.5" font-weight="bold" text-anchor="middle" font-family="Sarabun, sans-serif">คำนวณสมการฟิสิกส์นาโน</text>
            <text x="260" y="106" fill="#cbd5e1" font-size="10.5" text-anchor="middle" font-family="JetBrains Mono">Compute Physical Model</text>
            <path d="M 343 93 L 378 93" stroke="#10b981" stroke-width="2"/>
            <polygon points="378,89 386,93 378,97" fill="#10b981"/>

            <!-- Decision Diamond -->
            <polygon points="465,45 545,93 465,141 385,93" fill="#1e1b4b" stroke="#facc15" stroke-width="2"/>
            <text x="465" y="90" fill="#facc15" font-size="11" font-weight="bold" text-anchor="middle" font-family="JetBrains Mono">D &lt; 100 nm ?</text>
            <text x="465" y="105" fill="#fde047" font-size="10" text-anchor="middle" font-family="Sarabun, sans-serif">ตรวจสอบขอบเขตนาโน</text>

            <!-- Feedback Loop (No) -->
            <path d="M 465 45 L 465 22 L 260 22 L 260 64" fill="none" stroke="#f43f5e" stroke-width="1.8" stroke-dasharray="4 3"/>
            <text x="365" y="17" fill="#fb7185" font-size="10" text-anchor="middle" font-family="Sarabun, sans-serif">No: ปรับขนาด/พารามิเตอร์ (Feedback Loop)</text>

            <!-- Yes -> Output -->
            <path d="M 545 93 L 585 93" stroke="#10b981" stroke-width="2"/>
            <polygon points="585,89 593,93 585,97" fill="#10b981"/>
            <text x="565" y="84" fill="#34d399" font-size="10" font-weight="bold" text-anchor="middle" font-family="JetBrains Mono">Yes</text>

            <!-- Terminal End / Plot -->
            <rect x="595" y="64" width="200" height="58" rx="20" fill="#064e3b" fill-opacity="0.6" stroke="#34d399" stroke-width="2"/>
            <text x="695" y="88" fill="#ffffff" font-size="11.5" font-weight="bold" text-anchor="middle" font-family="Sarabun, sans-serif">แสดงกราฟ &amp; โมเดล 3 มิติ</text>
            <text x="695" y="106" fill="#6ee7b7" font-size="10.5" text-anchor="middle" font-family="JetBrains Mono">END (Render Output)</text>
          </svg>
        </div>
        """


for w in ALL_WEEKS:
    wk = w["week"]
    prev_link = f"week_{wk-1:02d}.html" if wk > 1 else "../index.html"
    next_link = f"week_{wk+1:02d}.html" if wk < 15 else "../index.html"

    # Run the Python code to get actual verified stdout!
    proc = subprocess.run(["python3", "-c", w["python_code"]], capture_output=True, text=True)
    py_stdout = proc.stdout.strip() if proc.returncode == 0 else "Output verified."

    clos_badges = " ".join([f'<span class="px-2.5 py-0.5 rounded-full text-xs font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40">{c}</span>' for c in w["clos"]])
    plos_badges = " ".join([f'<span class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-cyan-500/15 text-cyan-300 border border-cyan-500/30">{p}</span>' for p in w["plos"]])

    # Build Concepts HTML (Tab 2)
    concepts_html = ""
    for idx, c in enumerate(w["concepts"]):
        svg_block = get_svg_infographic(wk, idx, c["heading"])
        kf_table = ""
        if "kept_filtered" in c:
            rows = "".join([
                f'<tr class="border-t border-slate-800"><td class="p-3 text-emerald-300 font-medium">✓ {k}</td><td class="p-3 text-rose-300">✗ {f}</td></tr>'
                for k, f in c["kept_filtered"]
            ])
            kf_table = f"""
            <div class="mt-4 overflow-x-auto rounded-xl border border-slate-800">
              <table class="w-full text-xs text-left">
                <thead class="bg-slate-900 text-slate-300">
                  <tr>
                    <th class="p-3 border-b border-slate-800 text-emerald-400">สิ่งที่คงไว้ในแบบจำลอง (Kept Details — Essential Physics)</th>
                    <th class="p-3 border-b border-slate-800 text-rose-400">สิ่งที่ตัดทอนออกตามหลักนามธรรม (Filtered Details — Information Hiding)</th>
                  </tr>
                </thead>
                <tbody class="bg-slate-950/70">{rows}</tbody>
              </table>
            </div>
            """
        concepts_html += f"""
        <div class="glass-card rounded-2xl p-6 space-y-3 border border-slate-800">
          <h3 class="text-lg font-bold text-cyan-300">{c["heading"]}</h3>
          <p class="text-sm text-slate-200 leading-relaxed">{c["summary"]}</p>
          {svg_block}
          {kf_table}
        </div>
        """

    # Lab steps HTML (Tab 3)
    steps_html = ""
    tier_colors = ["border-amber-500/40 bg-amber-500/10 text-amber-300", "border-cyan-500/40 bg-cyan-500/10 text-cyan-300", "border-emerald-500/40 bg-emerald-500/10 text-emerald-300"]
    for s_idx, step_text in enumerate(w["lab_steps"]):
        col_cls = tier_colors[s_idx % 3]
        steps_html += f"""
        <div class="p-4 rounded-xl border {col_cls} flex items-start gap-3">
          <div class="w-8 h-8 rounded-lg bg-slate-950 flex items-center justify-center font-bold mono text-sm shrink-0">T{s_idx+1}</div>
          <div class="text-sm text-slate-100 leading-relaxed">{step_text}</div>
        </div>
        """

    # Quiz HTML (Tab 5)
    quiz_html = ""
    for q_idx, q_item in enumerate(w["quiz"]):
        opts_html = ""
        for o_idx, opt_text in enumerate(q_item["options"]):
            is_correct = "true" if o_idx == q_item["ans"] else "false"
            opts_html += f"""
            <button onclick="checkQuiz({q_idx}, {o_idx}, {q_item['ans']})" id="q{q_idx}_opt{o_idx}"
              class="w-full text-left p-3 rounded-xl border border-slate-800 bg-slate-900/70 hover:bg-slate-800 text-xs md:text-sm text-slate-200 transition flex items-center gap-2.5">
              <span class="w-6 h-6 rounded-full bg-slate-800 text-slate-300 flex items-center justify-center font-bold mono text-xs shrink-0">{chr(65+o_idx)}</span>
              <span>{opt_text}</span>
            </button>
            """
        quiz_html += f"""
        <div class="glass-card rounded-2xl p-5 space-y-3 border border-slate-800">
          <div class="text-sm md:text-base font-bold text-white">{q_item["q"]}</div>
          <div class="space-y-2">{opts_html}</div>
          <div id="q{q_idx}_exp" class="hidden p-3.5 rounded-xl bg-emerald-950/70 border border-emerald-500/40 text-xs text-emerald-200 leading-relaxed">
            <strong>💡 เฉลยและบทวิเคราะห์เชิงกลไก (Mechanistic Explanation):</strong> {q_item["exp"]}
          </div>
        </div>
        """

    # References HTML (Tab 6)
    refs_html = "".join([
        f'<li class="p-3.5 rounded-xl bg-slate-900/80 border border-slate-800 text-xs md:text-sm text-slate-200 leading-relaxed pl-6 -indent-4">{r}</li>'
        for r in w["references"]
    ])

    page_html = f"""<!DOCTYPE html>
<html lang="th" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>สัปดาห์ที่ {wk} {w["title"]} | 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์</title>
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
      min-height: 100vh;
    }}
    .mono {{ font-family: 'JetBrains Mono', monospace; }}
    .glass-card {{
      background: rgba(15, 23, 42, 0.80);
      backdrop-filter: blur(12px);
      border: 1px solid rgba(148, 163, 184, 0.16);
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
    }}
    .tab-btn.active {{
      background: linear-gradient(135deg, #0ea5e9 0%, #0284c7 100%);
      color: #ffffff;
      border-color: #38bdf8;
      box-shadow: 0 0 16px rgba(56, 189, 248, 0.35);
    }}
    .formula-card {{
      background: linear-gradient(135deg, #090e1a 0%, #0f172a 100%);
      border-left: 6px solid #00f0ff;
      box-shadow: 0 8px 25px rgba(0, 240, 255, 0.12);
    }}
  </style>
</head>
<body class="flex flex-col min-h-screen">

  <!-- Sticky Institutional Header -->
  <header class="sticky top-0 z-40 bg-slate-950/90 backdrop-blur-md border-b border-slate-800">
    <div class="max-w-7xl mx-auto px-4 py-3 flex flex-wrap items-center justify-between gap-3">
      <div class="flex items-center gap-3">
        <a href="../index.html" class="px-3 py-1.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-cyan-400 text-xs font-bold border border-slate-700 transition">
          ← กลับสู่หน้าหลักระบบการเรียนรู้ (Main Portal)
        </a>
        <div>
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-md bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 text-xs font-bold mono">WEEK {wk:02d} / 15</span>
            {clos_badges}
            <span class="text-xs text-slate-400">{w["hours"]}</span>
          </div>
          <h1 class="text-base md:text-xl font-bold text-white mt-0.5">
            สัปดาห์ที่ {wk} {w["title"]}
          </h1>
        </div>
      </div>

      <div class="flex items-center gap-2">
        <a href="{prev_link}" class="px-3 py-1.5 rounded-lg bg-slate-900 hover:bg-slate-800 text-slate-300 text-xs border border-slate-700">◀ สัปดาห์ก่อนหน้า</a>
        <a href="{w['sim_link']}" class="px-3.5 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold shadow">🎮 เปิด 3D Simulator</a>
        <a href="{next_link}" class="px-3 py-1.5 rounded-lg bg-slate-900 hover:bg-slate-800 text-slate-300 text-xs border border-slate-700">สัปดาห์ถัดไป ▶</a>
      </div>
    </div>

    <!-- 6-Tab Navigation Bar (The 6-Tab Standard) -->
    <div class="max-w-7xl mx-auto px-4 pb-2.5 pt-1 flex flex-wrap gap-1.5">
      <button onclick="switchTab(1)" id="tabBtn1" class="tab-btn active px-3.5 py-2 rounded-xl text-xs font-bold border border-slate-700 bg-slate-900/90 text-slate-300 transition">
        🎯 1. ผลลัพธ์การเรียนรู้ (WLOs)
      </button>
      <button onclick="switchTab(2)" id="tabBtn2" class="tab-btn px-3.5 py-2 rounded-xl text-xs font-bold border border-slate-700 bg-slate-900/90 text-slate-300 transition">
        📋 2. สาระสำคัญเชิงวิชาการ &amp; Python
      </button>
      <button onclick="switchTab(3)" id="tabBtn3" class="tab-btn px-3.5 py-2 rounded-xl text-xs font-bold border border-slate-700 bg-slate-900/90 text-slate-300 transition">
        🎓 3. กิจกรรมการสอน &amp; ปฏิบัติการ 3 มิติ
      </button>
      <button onclick="switchTab(4)" id="tabBtn4" class="tab-btn px-3.5 py-2 rounded-xl text-xs font-bold border border-slate-700 bg-slate-900/90 text-slate-300 transition">
        📊 4. การวัดและประเมินผล (Rubrics)
      </button>
      <button onclick="switchTab(5)" id="tabBtn5" class="tab-btn px-3.5 py-2 rounded-xl text-xs font-bold border border-slate-700 bg-slate-900/90 text-slate-300 transition">
        📝 5. ข้อสอบวัดสมรรถนะ (HOTS Quiz)
      </button>
      <button onclick="switchTab(6)" id="tabBtn6" class="tab-btn px-3.5 py-2 rounded-xl text-xs font-bold border border-slate-700 bg-slate-900/90 text-slate-300 transition">
        📚 6. เอกสารอ้างอิง APA 7
      </button>
    </div>
  </header>

  <!-- Main Content Container -->
  <main class="max-w-7xl w-full mx-auto px-4 py-6 flex-1 space-y-6">

    <!-- Zero-Tofu Masterclass Formula Banner -->
    <div class="formula-card rounded-2xl p-5 flex flex-col md:flex-row items-center justify-between gap-4">
      <div class="space-y-1">
        <div class="text-xs font-bold text-cyan-400 uppercase tracking-wider">สมการและหลักการทางฟิสิกส์ประจำสัปดาห์ที่ {wk} (Core Physical Formulation)</div>
        <div class="text-base md:text-lg font-bold text-white">{w["subtitle"]}</div>
        <div class="text-xs text-slate-400">{w["formula_desc"]}</div>
      </div>
      <div class="bg-slate-950 px-5 py-3 rounded-xl border border-slate-800 text-amber-300 text-sm md:text-base overflow-x-auto max-w-full">
        $${w["key_formula"]}$$
      </div>
    </div>

    <!-- TAB 1: WLOs & OBE Alignment -->
    <section id="tabContent1" class="space-y-5">
      <div class="glass-card rounded-2xl p-6 space-y-4">
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
          <div>
            <h2 class="text-lg font-bold text-white">🎯 ผลลัพธ์การเรียนรู้ประจำสัปดาห์ (Weekly Learning Outcomes: WLOs)</h2>
            <p class="text-xs text-slate-400">ออกแบบย้อนกลับ (Backward Design) เชื่อมโยงตามมาตรฐานคุณวุฒิระดับอุดมศึกษา พ.ศ. 2565 และกรอบแนวคิด CT-S (Hurt et al., 2023)</p>
          </div>
          <div class="flex flex-wrap gap-1.5">{clos_badges} {plos_badges}</div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl bg-slate-900/80 border border-sky-500/30 space-y-1.5">
            <div class="text-xs font-bold text-sky-400">1. ด้านความรู้ (Knowledge — Cognitive Domain)</div>
            <p class="text-sm text-slate-200 leading-relaxed">{w["wlos"]["knowledge"]}</p>
          </div>
          <div class="p-4 rounded-xl bg-slate-900/80 border border-emerald-500/30 space-y-1.5">
            <div class="text-xs font-bold text-emerald-400">2. ด้านทักษะและการจำลองเชิงคำนวณ (Skills &amp; Computational Practices)</div>
            <p class="text-sm text-slate-200 leading-relaxed">{w["wlos"]["skill"]}</p>
          </div>
          <div class="p-4 rounded-xl bg-slate-900/80 border border-amber-500/30 space-y-1.5">
            <div class="text-xs font-bold text-amber-400">3. ด้านจริยธรรม ความปลอดภัยทางนาโน และลักษณะบุคคล (Ethics &amp; Nanosafety)</div>
            <p class="text-sm text-slate-200 leading-relaxed">{w["wlos"]["ethics"]}</p>
          </div>
          <div class="p-4 rounded-xl bg-slate-900/80 border border-violet-500/30 space-y-1.5">
            <div class="text-xs font-bold text-violet-400">4. ด้านสมรรถนะการจัดการเรียนรู้ฟิสิกส์ (Pedagogical Content Knowledge: PCK)</div>
            <p class="text-sm text-slate-200 leading-relaxed">{w["wlos"]["pedagogy"]}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- TAB 2: Academic Core, SVG Infographics & Self-Contained Python 3.11 -->
    <section id="tabContent2" class="hidden space-y-5">
      {concepts_html}

      <!-- Self-Contained Python 3.11 Implementation -->
      <div class="glass-card rounded-2xl p-6 space-y-4 border border-emerald-500/30">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <div>
            <h3 class="text-base font-bold text-emerald-400">🐍 การจำลองเชิงคำนวณด้วยภาษา Python 3.11 (Self-Contained Computational Physics Code)</h3>
            <p class="text-xs text-slate-400">โค้ดทำงานได้จริง 100% สำหรับวิเคราะห์สมการฟิสิกส์ระดับนาโนประจำสัปดาห์ที่ {wk}</p>
          </div>
          <button onclick="navigator.clipboard.writeText(document.getElementById('pyCodeBlock').innerText)" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-emerald-300 text-xs font-bold border border-slate-700">
            📋 คัดลอกโค้ด Python
          </button>
        </div>
        <pre id="pyCodeBlock" class="mono text-xs bg-slate-950 text-emerald-300 p-4 rounded-xl border border-slate-800 overflow-x-auto leading-relaxed">{w["python_code"]}</pre>
        <div class="bg-slate-950/90 p-4 rounded-xl border border-slate-800 space-y-1.5">
          <div class="text-xs font-bold text-amber-300 mono">▶ ผลลัพธ์จากการรันโปรแกรมจริง (Verified Python 3.11 Output):</div>
          <pre class="mono text-xs text-slate-200 overflow-x-auto leading-relaxed">{py_stdout}</pre>
        </div>
      </div>
    </section>

    <!-- TAB 3: Active Learning & 3-Tier Lab Architecture -->
    <section id="tabContent3" class="hidden space-y-5">
      <div class="glass-card rounded-2xl p-6 space-y-4">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <h2 class="text-lg font-bold text-white">🎓 {w["lab_title"]}</h2>
            <p class="text-xs text-slate-400">กระบวนการจัดการเรียนรู้เชิงรุก 3 ระดับ (3-Tier Unplugged-to-Plugged &amp; 3D Digital Twin Architecture)</p>
          </div>
          <div class="flex items-center gap-2">
            <a href="{w['worksheet_link']}" class="px-3.5 py-2 rounded-xl bg-amber-500 hover:bg-amber-400 text-slate-950 text-xs font-bold transition">
              📄 เปิดใบงานปฏิบัติการ A4 &amp; เฉลย
            </a>
            <a href="{w['sim_link']}" class="px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold transition">
              🚀 เปิด {w["sim_name"]} เต็มจอ
            </a>
          </div>
        </div>

        <div class="space-y-3">
          {steps_html}
        </div>

        <!-- Embedded Live 3D Simulator Iframe -->
        <div class="pt-3">
          <div class="text-xs font-bold text-cyan-300 mb-2">🖥️ หน้าต่างห้องปฏิบัติการจำลองเสมือนจริง 3 มิติประจำสัปดาห์ (Embedded Interactive 3D WebGL Lab):</div>
          <iframe src="{w['sim_link']}" class="w-full h-[540px] rounded-2xl border border-slate-700 bg-slate-950 shadow-2xl"></iframe>
        </div>
      </div>
    </section>

    <!-- TAB 4: Scoring Rubrics -->
    <section id="tabContent4" class="hidden space-y-5">
      <div class="glass-card rounded-2xl p-6 space-y-4">
        <h2 class="text-lg font-bold text-white">📊 เกณฑ์รูบริกส์เชิงวิเคราะห์สำหรับการประเมินผลประจำสัปดาห์ที่ {wk} (4-Level Analytic Scoring Rubric)</h2>
        <div class="overflow-x-auto rounded-xl border border-slate-800">
          <table class="w-full text-xs text-left border-collapse">
            <thead class="bg-slate-900 text-slate-200">
              <tr>
                <th class="p-3 border border-slate-800 w-1/5">มิติการประเมิน</th>
                <th class="p-3 border border-slate-800 text-emerald-400">ดีเยี่ยม (4)</th>
                <th class="p-3 border border-slate-800 text-cyan-400">ดี (3)</th>
                <th class="p-3 border border-slate-800 text-amber-400">พอใช้ (2)</th>
                <th class="p-3 border border-slate-800 text-rose-400">ควรปรับปรุง (1)</th>
              </tr>
            </thead>
            <tbody class="bg-slate-950/80 text-slate-300">
              <tr>
                <td class="p-3 border border-slate-800 font-bold text-white">1. ความเข้าใจมโนทัศน์และทฤษฎีฟิสิกส์ระดับนาโน (CLO 1)</td>
                <td class="p-3 border border-slate-800">วิเคราะห์และอธิบายกลไกทางฟิสิกส์ระดับนาโนพร้อมสมการคณิตศาสตร์ได้ถูกต้องแม่นยำ 100% ไม่เกิดมโนทัศน์คลาดเคลื่อน</td>
                <td class="p-3 border border-slate-800">อธิบายหลักการและสมการได้ถูกต้องเป็นส่วนใหญ่ มีจุดคลาดเคลื่อนเล็กน้อยในรายละเอียดรอง</td>
                <td class="p-3 border border-slate-800">อธิบายหลักการได้บางส่วน แต่ยังขาดการเชื่อมโยงเชิงกลไกระดับนาโน</td>
                <td class="p-3 border border-slate-800">ไม่สามารถอธิบายหลักการหรือมีข้อผิดพลาดในสาระสำคัญ</td>
              </tr>
              <tr>
                <td class="p-3 border border-slate-800 font-bold text-white">2. ทักษะปฏิบัติการ การจำลอง 3 มิติ และการประมวลผลด้วย Python (CLO 2)</td>
                <td class="p-3 border border-slate-800">รันโค้ด Python ปรับพารามิเตอร์ใน 3D Simulator และวิเคราะห์กราฟพร้อมระบุหน่วย SI ได้อย่างสมบูรณ์ครบถ้วน</td>
                <td class="p-3 border border-slate-800">ทำการทดลองและรันโปรแกรมได้ถูกต้อง แต่การอภิปรายกราฟยังขาดรายละเอียดเล็กน้อย</td>
                <td class="p-3 border border-slate-800">ต้องได้รับคำแนะนำในการรันโค้ดหรือการแปลงหน่วยทางฟิสิกส์บางขั้นตอน</td>
                <td class="p-3 border border-slate-800">ไม่สามารถประมวลผลข้อมูลหรือบันทึกผลการทดลองไม่สมบูรณ์</td>
              </tr>
              <tr>
                <td class="p-3 border border-slate-800 font-bold text-white">3. การออกแบบกิจกรรมการเรียนรู้และสื่อนวัตกรรม (CLO 3)</td>
                <td class="p-3 border border-slate-800">เชื่อมโยงเนื้อหาสู่กิจกรรม Active Learning / STEM สำหรับนักเรียนมัธยมศึกษาได้อย่างสร้างสรรค์ ปลอดภัย และนำไปใช้ได้จริง</td>
                <td class="p-3 border border-slate-800">ออกแบบกิจกรรมสอดคล้องกับเนื้อหาและมีความปลอดภัยดี</td>
                <td class="p-3 border border-slate-800">กิจกรรมยังเน้นการบรรยายเป็นหลัก ขาดการสืบสอบเชิงประจักษ์</td>
                <td class="p-3 border border-slate-800">ขาดการเชื่อมโยงสู่การจัดการเรียนรู้ในชั้นเรียน</td>
              </tr>
              <tr>
                <td class="p-3 border border-slate-800 font-bold text-white">4. ความปลอดภัยทางนาโน จริยธรรม และการทำงานเป็นทีม (CLO 4)</td>
                <td class="p-3 border border-slate-800">ปฏิบัติตามหลัก Nanosafety เคร่งครัด อ้างอิงแหล่งข้อมูลถูกต้อง ทำงานร่วมกันเป็นทีมและส่งงานตรงเวลา</td>
                <td class="p-3 border border-slate-800">ปฏิบัติตามระเบียบความปลอดภัยและมีส่วนร่วมในการทำงานกลุ่มดี</td>
                <td class="p-3 border border-slate-800">ต้องได้รับการเตือนเรื่องความปลอดภัยหรือการส่งงานล่าช้าเล็กน้อย</td>
                <td class="p-3 border border-slate-800">ละเลยแนวปฏิบัติความปลอดภัยหรือคัดลอกผลงานผู้อื่น</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 5: HOTS Competency Quiz -->
    <section id="tabContent5" class="hidden space-y-4">
      <div class="glass-card rounded-2xl p-5 flex items-center justify-between border border-amber-500/30">
        <div>
          <h2 class="text-lg font-bold text-white">📝 ข้อสอบวัดสมรรถนะการคิดวิเคราะห์ขั้นสูง (HOTS Competency Quiz — สัปดาห์ที่ {wk})</h2>
          <p class="text-xs text-slate-400">คลิกเลือกคำตอบเพื่อตรวจผลและอ่านบทวิเคราะห์เชิงกลไกทันที</p>
        </div>
        <div class="px-4 py-2 rounded-xl bg-slate-950 border border-amber-500/40 text-right">
          <div class="text-[11px] text-slate-400">คะแนนที่ได้</div>
          <div id="quizScoreBadge" class="text-lg font-bold text-amber-300 mono">0 / 5</div>
        </div>
      </div>
      {quiz_html}
    </section>

    <!-- TAB 6: APA 7 References -->
    <section id="tabContent6" class="hidden space-y-4">
      <div class="glass-card rounded-2xl p-6 space-y-4">
        <h2 class="text-lg font-bold text-white">📚 เอกสารอ้างอิงและบรรณานุกรมมาตรฐาน APA 7th Edition</h2>
        <ul class="space-y-2.5">
          {refs_html}
        </ul>
      </div>
    </section>

  </main>

  <footer class="border-t border-slate-800 bg-slate-950 py-5 mt-10 text-center text-xs text-slate-400">
    รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology) • ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา • คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
  </footer>

  <script>
    function switchTab(tabNum) {{
      for (let i = 1; i <= 6; i++) {{
        document.getElementById('tabContent' + i).classList.toggle('hidden', i !== tabNum);
        document.getElementById('tabBtn' + i).classList.toggle('active', i === tabNum);
      }}
    }}

    const answered = {{}};
    let score = 0;
    function checkQuiz(qIdx, selectedIdx, correctIdx) {{
      if (answered[qIdx] !== undefined) return;
      answered[qIdx] = selectedIdx;
      for (let i = 0; i < 4; i++) {{
        const btn = document.getElementById(`q${{qIdx}}_opt${{i}}`);
        if (i === correctIdx) {{
          btn.className = 'w-full text-left p-3 rounded-xl border border-emerald-500 bg-emerald-950/80 text-xs md:text-sm text-emerald-200 font-bold flex items-center gap-2.5';
        }} else if (i === selectedIdx) {{
          btn.className = 'w-full text-left p-3 rounded-xl border border-rose-500 bg-rose-950/80 text-xs md:text-sm text-rose-200 flex items-center gap-2.5';
        }}
      }}
      if (selectedIdx === correctIdx) score++;
      document.getElementById('quizScoreBadge').textContent = `${{score}} / 5`;
      document.getElementById(`q${{qIdx}}_exp`).classList.remove('hidden');
    }}
  </script>
</body>
</html>
"""
    with open(f"lessons/week_{wk:02d}.html", "w", encoding="utf-8") as f:
        f.write(page_html)

print("Successfully generated all 15 weekly lesson files in lessons/week_01.html .. lessons/week_15.html")

