#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Upgrades the entire Nanophysics 2027 web ecosystem (index.html, assets/css/main.css,
tqf3.html, lessons/week_01..15.html, simulations/chapter*.html, worksheets, admin.php)
to be 100% responsive across all devices (320px smartphone to 4K desktop) and ensures
every page includes a sleek Smartphone Bottom Navigation Bar.
"""
import os
import glob

ROOT = "/Users/chewathassana/Downloads/nanophysics2027"

# ==============================================================================
# 1. UPGRADE index.html (Mobile Bottom Nav lg:hidden + Touch 3D Orbit + Responsive)
# ==============================================================================
index_path = os.path.join(ROOT, "index.html")
with open(index_path, "r", encoding="utf-8") as f:
    idx_html = f.read()

# Make mobileBottomNav visible on all screens < 1024px (lg:hidden) to match top nav (hidden lg:flex)
idx_html = idx_html.replace(
    '<nav id="mobileBottomNav" class="md:hidden fixed bottom-0',
    '<nav id="mobileBottomNav" class="lg:hidden fixed bottom-0'
)
idx_html = idx_html.replace(
    '<footer class="bg-slate-900 text-white pt-16 pb-28 md:pb-8 border-t border-slate-800">',
    '<footer class="bg-slate-900 text-white pt-16 pb-28 lg:pb-8 border-t border-slate-800">'
)
idx_html = idx_html.replace(
    'id="leqsBotFloatingTrigger" class="fixed bottom-[88px] md:bottom-6',
    'id="leqsBotFloatingTrigger" class="fixed bottom-[90px] lg:bottom-6'
)

# Add touch orbit support to Three.js viewport in index.html if not already present
touch_snippet = """            host.addEventListener('touchstart', (e) => {
                if (e.touches.length === 1) {
                    isDragging = true;
                    prevMouseX = e.touches[0].clientX;
                }
            }, { passive: true });
            window.addEventListener('touchend', () => isDragging = false, { passive: true });
            window.addEventListener('touchmove', (e) => {
                if (!isDragging || e.touches.length !== 1) return;
                const deltaX = e.touches[0].clientX - prevMouseX;
                labApparatus.rotation.y += deltaX * 0.012;
                prevMouseX = e.touches[0].clientX;
            }, { passive: true });"""

if "host.addEventListener('touchstart'" not in idx_html:
    idx_html = idx_html.replace(
        "window.addEventListener('mouseup', () => isDragging = false);",
        "window.addEventListener('mouseup', () => isDragging = false);\n" + touch_snippet
    )

with open(index_path, "w", encoding="utf-8") as f:
    f.write(idx_html)
print("1. Updated index.html responsive breakpoints & 3D touch controls.")

# ==============================================================================
# 2. UPGRADE assets/css/main.css (Comprehensive Mobile/Tablet Media Queries)
# ==============================================================================
css_path = os.path.join(ROOT, "assets/css/main.css")
with open(css_path, "r", encoding="utf-8") as f:
    css_txt = f.read()

responsive_css_addition = """
/* ==========================================================================
   FULL-SYSTEM RESPONSIVE OVERRIDES (Smartphone 320px - Tablet 1024px - Desktop)
   ========================================================================== */
@media (max-width: 1024px) {
  body {
    padding-bottom: calc(84px + env(safe-area-inset-bottom, 0px));
  }
  .toast-container {
    bottom: calc(92px + env(safe-area-inset-bottom, 0px));
    right: 1rem;
    left: 1rem;
  }
  .sims-grid, .labs-grid, .elibrary-grid, #weeksGrid, #labsGrid, #simsGrid {
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 1rem;
  }
}

@media (max-width: 640px) {
  html {
    font-size: 15px;
  }
  .sims-grid, .labs-grid, .elibrary-grid, #weeksGrid, #labsGrid, #simsGrid {
    grid-template-columns: 1fr !important;
    gap: 0.9rem;
  }
  .week-card, .sim-item-card, .lab-item-card {
    padding: 1.1rem !important;
    border-radius: 16px !important;
  }
  .week-card-actions {
    flex-wrap: wrap;
    gap: 0.45rem;
  }
  .btn-open-lesson {
    flex: 1 1 100%;
    justify-content: center;
  }
  .lesson-modal-dialog,
  .quiz-dialog {
    width: 100vw !important;
    max-width: 100vw !important;
    height: calc(100dvh - 76px) !important;
    max-height: calc(100dvh - 76px) !important;
    margin: 0 !important;
    border-radius: 18px 18px 0 0 !important;
  }
  .lesson-modal,
  .quiz-modal {
    align-items: flex-end !important;
    padding: 0 !important;
  }
  .lesson-modal-header,
  .quiz-header {
    padding: 0.75rem 1rem !important;
    flex-wrap: wrap;
    gap: 0.5rem;
  }
  .lesson-modal-footer,
  .quiz-footer {
    padding: 0.75rem 1rem !important;
    flex-wrap: wrap;
    gap: 0.5rem;
  }
  .grade-breakdown-table {
    display: block;
    width: 100%;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
}
"""

if "FULL-SYSTEM RESPONSIVE OVERRIDES" not in css_txt:
    css_txt += "\n" + responsive_css_addition
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css_txt)
print("2. Updated assets/css/main.css with full-system mobile/tablet media queries.")

# ==============================================================================
# 3. UNIVERSAL SMARTPHONE BOTTOM NAVIGATION BAR SNIPPET FOR SUBPAGES
# ==============================================================================
def build_subpage_mobile_nav(prefix=""):
    return f"""
<!-- Universal Smartphone Bottom Navigation Bar (4014971 Physical Nanotechnology) -->
<style>
  .np-mobile-bottom-nav {{
    display: none;
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    z-index: 9999;
    background: rgba(10, 18, 34, 0.96);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border-top: 1px solid rgba(56, 189, 248, 0.28);
    box-shadow: 0 -8px 28px rgba(0, 0, 0, 0.45);
    padding: 6px 8px calc(6px + env(safe-area-inset-bottom, 0px));
    font-family: 'Sarabun', 'IBM Plex Sans Thai', sans-serif;
  }}
  .np-mobile-nav-inner {{
    max-width: 460px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    align-items: end;
    gap: 4px;
  }}
  .np-m-item {{
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-decoration: none !important;
    color: #94a3b8 !important;
    font-size: 10.5px;
    font-weight: 600;
    padding: 4px 2px;
    border-radius: 12px;
    transition: all 0.2s ease;
    line-height: 1.2;
    text-align: center;
  }}
  .np-m-item:hover, .np-m-item.active {{
    color: #38bdf8 !important;
  }}
  .np-m-icon {{
    width: 34px;
    height: 34px;
    border-radius: 11px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 15px;
    margin-bottom: 3px;
    background: rgba(30, 41, 59, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.2);
    color: #e2e8f0;
  }}
  .np-m-item.center-fab .np-m-icon {{
    width: 46px;
    height: 46px;
    border-radius: 50%;
    margin-top: -16px;
    background: linear-gradient(135deg, #06b6d4, #10b981);
    border: 2px solid #ffffff;
    color: #ffffff;
    font-size: 18px;
    box-shadow: 0 6px 18px rgba(6, 182, 212, 0.45);
  }}
  .np-m-item.center-fab {{
    color: #34d399 !important;
    font-weight: 700;
  }}
  @media (max-width: 1024px) {{
    .np-mobile-bottom-nav {{
      display: block;
    }}
    body {{
      padding-bottom: calc(82px + env(safe-area-inset-bottom, 0px)) !important;
    }}
  }}
</style>
<nav class="np-mobile-bottom-nav" aria-label="เมนูนำทางบนสมาร์ทโฟน">
  <div class="np-mobile-nav-inner">
    <a href="{prefix}index.html#home" class="np-m-item">
      <span class="np-m-icon">🏠</span>
      <span>หน้าแรก</span>
    </a>
    <a href="{prefix}index.html#courseware" class="np-m-item">
      <span class="np-m-icon">📚</span>
      <span>15 สัปดาห์</span>
    </a>
    <a href="{prefix}simulations/chapter01_sv_ratio_3d_simulator.html" class="np-m-item center-fab">
      <span class="np-m-icon">🧊</span>
      <span>3D Lab</span>
    </a>
    <a href="{prefix}tqf3.html" class="np-m-item">
      <span class="np-m-icon">📋</span>
      <span>มคอ.3 OBE</span>
    </a>
    <a href="{prefix}index.html#assessments" class="np-m-item">
      <span class="np-m-icon">📝</span>
      <span>แบบทดสอบ</span>
    </a>
  </div>
</nav>
"""

# ==============================================================================
# 4. UPGRADE tqf3.html (Responsive Tables + Mobile Bottom Nav)
# ==============================================================================
tqf_path = os.path.join(ROOT, "tqf3.html")
if os.path.exists(tqf_path):
    with open(tqf_path, "r", encoding="utf-8") as f:
        tqf_html = f.read()

    tqf_responsive_css = """
    /* Smartphone & Tablet Full Responsive Enhancements */
    @media (max-width: 1024px) {
      .app-layout {
        grid-template-columns: 1fr !important;
      }
      .sidebar {
        position: relative !important;
        height: auto !important;
        padding: 16px 14px !important;
      }
      .nav-list {
        flex-direction: row !important;
        overflow-x: auto !important;
        padding-bottom: 6px !important;
        gap: 6px !important;
        -webkit-overflow-scrolling: touch;
      }
      .nav-list li {
        flex-shrink: 0;
      }
      .nav-list a {
        white-space: nowrap;
        padding: 7px 11px !important;
        font-size: 13px !important;
      }
      .content-area {
        padding: 16px 12px 96px !important;
      }
    }
    @media (max-width: 640px) {
      .hero-banner {
        padding: 18px 16px !important;
      }
      .hero-title {
        font-size: 21px !important;
      }
      .section-card {
        padding: 16px 14px !important;
      }
      table {
        display: block;
        width: 100%;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
      }
      .week-summary {
        flex-direction: column !important;
        align-items: flex-start !important;
        gap: 8px !important;
      }
      .week-body {
        grid-template-columns: 1fr !important;
      }
    }
"""
    if "Smartphone & Tablet Full Responsive Enhancements" not in tqf_html:
        tqf_html = tqf_html.replace("</style>", tqf_responsive_css + "\n  </style>", 1)

    if "np-mobile-bottom-nav" not in tqf_html:
        tqf_html = tqf_html.replace("</body>", build_subpage_mobile_nav("") + "\n</body>")

    with open(tqf_path, "w", encoding="utf-8") as f:
        f.write(tqf_html)
    print("3. Updated tqf3.html with responsive layout and Smartphone Bottom Nav.")

# ==============================================================================
# 5. UPGRADE lessons/week_01.html .. week_15.html
# ==============================================================================
lesson_files = sorted(glob.glob(os.path.join(ROOT, "lessons/week_*.html")))
for lf in lesson_files:
    with open(lf, "r", encoding="utf-8") as f:
        l_html = f.read()

    # Fix any remaining old simulator path
    l_html = l_html.replace("../Nanoscale_SV_3D_Simulator_4014971.html", "../simulations/chapter01_sv_ratio_3d_simulator.html")
    l_html = l_html.replace("../Lotus_Effect_SV_Ratio_4014971.html", "../simulations/chapter01_lotus_sv_phenomenon.html")
    l_html = l_html.replace("../Quantum_Confinement_CNT_4014971.html", "../simulations/chapter02_quantum_confinement_cnt.html")
    l_html = l_html.replace("../Sputtering_ThinFilm_PVD_4014971.html", "../simulations/chapter07_sputtering_pvd_lab.html")
    l_html = l_html.replace("../XRD_Crystal_Structure_4014971.html", "../simulations/chapter09_xrd_crystal_bragg_lab.html")
    l_html = l_html.replace("../Worksheet_Week01_SV_Ratio_4014971.html", "../data/worksheets/worksheet_week01_sv_ratio.html")

    lesson_resp_css = """
    @media (max-width: 768px) {
      header .max-w-7xl.pb-2\\.5 {
        flex-wrap: nowrap !important;
        overflow-x: auto !important;
        -webkit-overflow-scrolling: touch;
        padding-bottom: 8px !important;
      }
      header .tab-btn {
        white-space: nowrap;
        flex-shrink: 0;
      }
      table {
        display: block;
        width: 100%;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
      }
      pre {
        max-width: 100%;
        overflow-x: auto;
      }
    }
"""
    if "header .tab-btn" not in l_html:
        l_html = l_html.replace("</style>", lesson_resp_css + "\n  </style>", 1)

    if "np-mobile-bottom-nav" not in l_html:
        l_html = l_html.replace("</body>", build_subpage_mobile_nav("../") + "\n</body>")

    with open(lf, "w", encoding="utf-8") as f:
        f.write(l_html)
print(f"4. Updated {len(lesson_files)} weekly lesson files with responsive tabs & Smartphone Bottom Nav.")

# ==============================================================================
# 6. UPGRADE simulations/chapter*.html, voxel_lab.html, worksheet, and admin.php
# ==============================================================================
sim_files = sorted(glob.glob(os.path.join(ROOT, "simulations/chapter*.html"))) + [
    os.path.join(ROOT, "simulations/voxel_lab.html")
]
for sf in sim_files:
    if not os.path.exists(sf):
        continue
    with open(sf, "r", encoding="utf-8") as f:
        s_html = f.read()
    if "np-mobile-bottom-nav" not in s_html:
        s_html = s_html.replace("</body>", build_subpage_mobile_nav("../") + "\n</body>")
        with open(sf, "w", encoding="utf-8") as f:
            f.write(s_html)

ws_path = os.path.join(ROOT, "data/worksheets/worksheet_week01_sv_ratio.html")
if os.path.exists(ws_path):
    with open(ws_path, "r", encoding="utf-8") as f:
        w_html = f.read()
    if "np-mobile-bottom-nav" not in w_html:
        w_html = w_html.replace("</body>", build_subpage_mobile_nav("../../") + "\n</body>")
        with open(ws_path, "w", encoding="utf-8") as f:
            f.write(w_html)

admin_path = os.path.join(ROOT, "admin.php")
if os.path.exists(admin_path):
    with open(admin_path, "r", encoding="utf-8") as f:
        a_html = f.read()
    if "np-mobile-bottom-nav" not in a_html:
        a_html = a_html.replace("</body>", build_subpage_mobile_nav("") + "\n</body>")
        with open(admin_path, "w", encoding="utf-8") as f:
            f.write(a_html)

print("5. Updated simulations, worksheets, and admin.php with Smartphone Bottom Nav.")

