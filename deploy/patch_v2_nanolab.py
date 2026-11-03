"""Patch v2 สำหรับไฟล์เดิมของ nanophysics2027: Tailwind build, ผู้ช่วย LEQs, เส้นทางไฟล์ส่วนบุคคล, manifest LAB 08–10"""
import sys, os, re, json, glob, shutil
R = sys.argv[1]; B = os.path.join(R, '_backup_before_nanolab3d_v2')
def bk(rel):
    src = os.path.join(R, rel); dst = os.path.join(B, rel)
    if os.path.exists(src) and not os.path.exists(dst): os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)
def rd(rel): return open(os.path.join(R, rel), encoding='utf-8').read()
def wr(rel, s): bk(rel); open(os.path.join(R, rel), 'w', encoding='utf-8').write(s)
log = []
# 1) Tailwind: index.html
s = rd('index.html')
m = re.search(r'\s*<script src="https://cdn\.tailwindcss\.com"></script>\s*<script>\s*tailwind\.config = \{.*?\n        \}\n    </script>', s, re.S)
if m:
    s = s.replace(m.group(0), '\n    <!-- Tailwind CSS build ในเครื่อง (สร้างจาก tailwind.config เดิม) แทน cdn.tailwindcss.com -->\n    <link rel="stylesheet" href="assets/css/tailwind.portal.css">\n    <link rel="stylesheet" href="assets/css/tokens.css">', 1); log.append('index.html: tailwind build')
s = s.replace('<link rel="manifest"', '<link rel="manifest"')
if 'privacy.html' not in s and '</footer>' in s:
    s = s.replace('</footer>', '<p style="text-align:center;font-size:12px;margin:8px 0"><a href="privacy.html" style="color:#7dd3fc">ประกาศความเป็นส่วนตัว (PDPA)</a> • <a href="simulations/nanolab3d/index.html" style="color:#7dd3fc">NanoLab 3D</a></p>\n</footer>', 1); log.append('index.html: privacy link')
wr('index.html', s)
# 2) Tailwind: pages
pages = glob.glob(os.path.join(R, 'lessons', 'week_*.html')) + glob.glob(os.path.join(R, 'data', 'worksheets', '*.html')) + [os.path.join(R, 'simulations', f) for f in ['chapter01_sv_ratio_3d_simulator.html', 'chapter09_xrd_crystal_bragg_lab.html', 'chapter07_sputtering_pvd_lab.html', 'chapter02_quantum_confinement_cnt.html', 'voxel_lab.html']]
for p in pages:
    if not os.path.exists(p): continue
    rel = os.path.relpath(p, R); s = rd(rel)
    up = '../' * (rel.count(os.sep))
    if '<script src="https://cdn.tailwindcss.com"></script>' in s:
        s = s.replace('<script src="https://cdn.tailwindcss.com"></script>', f'<link rel="stylesheet" href="{up}assets/css/tailwind.pages.css">'); wr(rel, s); log.append(f'{rel}: tailwind build')
# 3) ai-agent.js: ไม่ดึง users.json (ข้อมูลส่วนบุคคล) + ข้อความรายวิชา + ฐานความรู้นาโน
rel = 'assets/js/ai-agent.js'; s = rd(rel)
s = s.replace("            fetch('data/labs_database_180.json').then(r => r.json()),\n            fetch('data/users.json').then(r => r.json())", "            fetch('data/labs_database_180.json').then(r => r.json()),\n            fetch('data/nano_knowledge.json').then(r => r.json())")
s = s.replace("        if (usersRes.status === 'fulfilled' && Array.isArray(usersRes.value)) {\n            RAG_STORE.users = usersRes.value;\n        }", "        if (usersRes.status === 'fulfilled' && Array.isArray(usersRes.value.concepts)) {\n            RAG_STORE.concepts = usersRes.value.concepts;   // ฐานความรู้นาโน (ไม่ดึงข้อมูลผู้ใช้ตามหลัก PDPA)\n        }")
s = s.replace("            const uCount = (RAG_STORE.users.length ? RAG_STORE.users.length - 1 : 30);\n            pill.innerHTML = `RAG Live: ฐานข้อมูลสด (${wCount} สัปดาห์ • ${lCount} Labs • ${uCount} นักศึกษา) ⚡`;", "            const cCount = (RAG_STORE.concepts || []).length;\n            pill.innerHTML = `ฐานความรู้รายวิชา: ${wCount} สัปดาห์ • ${lCount} ใบงาน • ${cCount} แนวคิดนาโน • 10 ปฏิบัติการ NanoLab 3D`;")
REP = [("Need help with <strong>CS Courseware</strong>? 🌱", "Need help with <strong>Physical Nanotechnology</strong>? 🌱"),
 ("welcomeTitle: 'Welcome to Computational Science Portal (4124941)! 👋🌱'", "welcomeTitle: 'Welcome to Physical Nanotechnology 4014971! 👋🌱'"),
 ("16 Weeks of Courseware, 30 Pre/Post Quizzes, 180 Virtual Labs with LaTeX theories, and interactive 3D WebGL Simulators", "15 weeks of courseware, weekly pre/post quizzes, lab worksheets, and 10 NanoLab 3D virtual experiments with data submission"),
 ("{ text: '🧩 4 Pillars of CT', q: 'Explain the 4 pillars of Computational Thinking with examples' }", "{ text: '🧪 NanoLab 3D', q: 'What virtual labs are in NanoLab 3D and how do I submit results?' }"),
 ("{ text: '📚 16-Week Courseware', q: 'Give me an overview of the 16 weekly course topics' }", "{ text: '📚 15-Week Course', q: 'Give me an overview of the 15 weekly course topics' }"),
 ("{ text: '🔬 180 Virtual Labs', q: 'Tell me about the 180 laboratory experiments and LaTeX formulas' }", "{ text: '⚛️ Quantum confinement', q: 'What is quantum confinement and the Brus equation?' }"),
 ("subtitle: '自主智能体 • 计算科学教学 4124941'", "subtitle: '学习助手 • 物理纳米技术 4014971'"),
 ("welcomeTitle: '欢迎来到科学教学计算思维数字化平台！👋🌱'", "welcomeTitle: '欢迎来到物理纳米技术 4014971 课程平台！👋🌱'"),
 ("{ text: '🧩 计算思维 4 支柱', q: '介绍计算思维（Computational Thinking）的四大核心要素' }", "{ text: '🧪 NanoLab 3D', q: 'NanoLab 3D 有哪些虚拟实验？' }"),
 ("{ text: '📚 16 周核心课件', q: '介绍 16 周学期的主要教学主题与大纲' }", "{ text: '📚 15 周课程', q: '介绍 15 周课程主题' }"),
 ("โครงสร้างบทเรียน 16 สัปดาห์ (รายวิชา 4124941)", "โครงสร้างบทเรียน 15 สัปดาห์ (รายวิชา 4014971)"),
 ("Welcome to Computational Science Portal (4124941)", "Welcome to Physical Nanotechnology 4014971"),
 ("LEQs AI Copilot, your learning companion for Computational Science Courseware 4124941!", "LEQs AI Copilot, your learning companion for Physical Nanotechnology 4014971!"),
 ("您好！我是 LEQs 课程智能助手，随时为您解答计算科学 4124941", "您好！我是 LEQs 课程智能助手，随时为您解答物理纳米技术 4014971"),
 (" * Course: 4124941 Computational Science for Teaching Science", " * Course: 4014971 Physical Nanotechnology")]
for a, b in REP:
    if a in s: s = s.replace(a, b); log.append(f'ai-agent: {a[:30]}')
# ฐานความรู้นาโนก่อน intent เดิม
hook = "function processRAGQuery(rawQuery, lang) {\n    const q = rawQuery.toLowerCase().trim();"
if hook in s and 'matchNanoConcept' not in s:
    s = s.replace(hook, """// ค้นแนวคิดนาโนจาก data/nano_knowledge.json (อ้างอิงแหล่งที่มาเสมอ)
function matchNanoConcept(q) {
    const cs = RAG_STORE.concepts || []; let best = null, bestScore = 0;
    cs.forEach(c => { const sc = (c.keywords || []).reduce((n, k) => n + (q.includes(k.toLowerCase()) ? (k.length > 3 ? 2 : 1) : 0), 0); if (sc > bestScore) { bestScore = sc; best = c; } });
    return bestScore >= 2 ? best : null;
}
""" + hook + """
    const nc = matchNanoConcept(q);
    if (nc) {
        const T = (lang === 'en' && nc.en) ? nc.en : nc.th;
        return {
            reply: `<div class="space-y-2 text-xs"><div class="font-bold text-cyan-400 text-sm">⚛️ ${escapeHtml(T.title)}</div><p class="text-slate-200 leading-relaxed">${escapeHtml(T.summary)}</p>${nc.equation ? `<div class="bg-slate-900 p-2 rounded-lg font-mono text-amber-300 text-[11px]">${escapeHtml(nc.equation)}</div>` : ''}<p class="text-slate-400 text-[11px]">${lang === 'en' ? 'Source' : 'ที่มา'}: ${escapeHtml(nc.source)}</p></div>`,
            speechText: T.summary,
            actions: [nc.lab ? { label: lang === 'en' ? 'Open ' + nc.lab.toUpperCase().slice(0, 5) : 'เปิดปฏิบัติการ ' + nc.lab.slice(3, 5), icon: 'fa-solid fa-flask', url: 'simulations/nanolab3d/' + nc.lab + '.html' } : null, nc.week ? { label: (lang === 'en' ? 'Week ' : 'บทเรียนสัปดาห์ที่ ') + nc.week, icon: 'fa-solid fa-book-open', onclick: 'openLessonModal(' + nc.week + ')' } : null].filter(Boolean)
        };
    }""", 1); log.append('ai-agent: nano knowledge intent')
wr(rel, s)
# 4) auth.php / admin.php: ใช้ตำแหน่งไฟล์ส่วนบุคคลจาก lab_core (ย้ายนอก web root ได้)
rel = 'api/auth.php'; s = rd(rel)
if "nano_private_file('users.json')" not in s:
    s = s.replace("$dataFile = __DIR__ . '/../data/users.json';", "require_once __DIR__ . '/lab_core.php';\n$dataFile = nano_private_file('users.json');   // ใช้ ../nanophysics_private/ อัตโนมัติถ้ามี (นอก web root)"); wr(rel, s); log.append('auth.php: private path')
rel = 'admin.php'; s = rd(rel)
if "nano_private_file('users.json')" not in s:
    s = s.replace("$usersJsonPath = __DIR__ . '/data/users.json';", "require_once __DIR__ . '/api/lab_core.php';\n    $usersJsonPath = nano_private_file('users.json');"); wr(rel, s); log.append('admin.php: private path')
# 5) manifest + catalog: LAB 08–10
rel = 'data/course_manifest.json'; m = json.loads(rd(rel)); NL = 'simulations/nanolab3d/'
newp = {2: 'lab08_stm_tunneling', 6: 'lab09_superparamagnetism', 11: 'lab10_dssc_photocatalysis'}
for w in m['weeks']:
    n = int(w['week'])
    if n in newp:
        old = w['simulation_url']; w['simulation_url'] = NL + newp[n] + '.html'
        if old and old not in w['extra_simulations'] and old != w['simulation_url']: w['extra_simulations'].insert(0, old)
bk(rel); open(os.path.join(R, rel), 'w', encoding='utf-8').write(json.dumps(m, ensure_ascii=False, indent=2)); log.append('manifest: weeks 2,6,11')
rel = 'data/simulators_catalog.json'; c = json.loads(rd(rel))
add = [('lab08_stm_tunneling', 'chapter02', 'บทที่ 2: ฟิสิกส์ควอนตัมและปรากฏการณ์อุโมงค์ (CLO 2)', 'LAB 08 STM กระแสอุโมงค์และฟังก์ชันงานของพื้นผิว'),
       ('lab09_superparamagnetism', 'chapter06', 'บทที่ 6: สมบัติแม่เหล็กระดับนาโน (CLO 2)', 'LAB 09 ภาวะซูเปอร์พาราแมกเนติกของ Fe₃O₄ (VSM)'),
       ('lab10_dssc_photocatalysis', 'chapter11', 'บทที่ 11: นาโนเทคโนโลยีพลังงานสะอาด (CLO 4)', 'LAB 10 เซลล์ DSSC และตัวเร่งปฏิกิริยาเชิงแสง TiO₂')]
have = {x['file'] for x in c}
for f, p, cat, t in add:
    if f + '.html' not in have: c.insert(8, {'file': f + '.html', 'path': NL + f + '.html', 'prefix': p, 'category': cat, 'title': t})
bk(rel); open(os.path.join(R, rel), 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False, indent=2)); log.append('catalog: +3')
print('\n'.join(log))
