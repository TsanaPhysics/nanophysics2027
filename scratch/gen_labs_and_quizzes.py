#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generates data/labs_database_180.json and data/quizzes_bank.json
for Course 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology).
"""
import json
from pathlib import Path

ROOT = Path('/Users/chewathassana/Downloads/nanophysics2027')
DATA_DIR = ROOT / 'data'

labs_data = [
  {
    "global_id": 1,
    "lab_code": "1.1.1",
    "volume_num": 1,
    "volume_title": "หมวดที่ ๑ รากฐานฟิสิกส์ระดับนาโนและการกักขังเชิงควอนตัม",
    "chapter_num": 1,
    "chapter_title": "อัตราส่วนพื้นที่ผิวต่อปริมาตร (S/V Ratio) และพลังงานพื้นผิว",
    "sub_id": 1,
    "title_th": "ปฏิบัติการที่ 1.1: การคำนวณอัตราส่วนพื้นที่ผิวต่อปริมาตรของลูกบาศก์และทรงกลมนาโน",
    "title_en": "Surface-to-Volume Ratio of Nanocubes and Nanospheres",
    "tier": 1,
    "bloom_level": "C4 (วิเคราะห์)",
    "estimated_minutes": 60,
    "theory": "\\text{S/V}_{\\text{cube}} = \\frac{6n}{L_0}, \\quad \\text{S/V}_{\\text{sphere}} = \\frac{3}{r} = \\frac{6}{D}",
    "code": "import math\ndef sv_nanosphere(r_nm):\n    area = 4 * math.pi * (r_nm ** 2)\n    vol = (4/3) * math.pi * (r_nm ** 3)\n    return {'r_nm': r_nm, 'Area_nm2': round(area,2), 'Vol_nm3': round(vol,2), 'SV_nm_inv': round(3/r_nm, 3)}\nfor r in [1, 5, 10, 50]:\n    print(sv_nanosphere(r))",
    "questions": [
      "เมื่อแบ่งลูกบาศก์ขนาด 1 cm ออกเป็นลูกบาศก์นาโนขนาด 1 nm จำนวนลูกบาศก์ย่อยและพื้นที่ผิวรวมเพิ่มขึ้นกี่เท่า?",
      "เหตุใดอนุภาคทองคำขนาด 3 nm จึงมีจุดหลอมเหลวต่ำกว่าทองคำแท่งมหภาค (1,064 °C) อย่างมาก?"
    ]
  },
  {
    "global_id": 2,
    "lab_code": "1.1.2",
    "volume_num": 1,
    "volume_title": "หมวดที่ ๑ รากฐานฟิสิกส์ระดับนาโนและการกักขังเชิงควอนตัม",
    "chapter_num": 1,
    "chapter_title": "อัตราส่วนพื้นที่ผิวต่อปริมาตร (S/V Ratio) และพลังงานพื้นผิว",
    "sub_id": 2,
    "title_th": "ปฏิบัติการที่ 1.2: สัดส่วนอะตอมพื้นผิว (Surface Atom Fraction) และพลังงานพื้นผิวส่วนเกิน",
    "title_en": "Surface Atom Fraction and Excess Surface Energy",
    "tier": 2,
    "bloom_level": "C4 (วิเคราะห์)",
    "estimated_minutes": 60,
    "theory": "F_s = \\frac{N_{\\text{surface}}}{N_{\\text{total}}} = 1 - \\left(1 - \\frac{2d_{\\text{atom}}}{D}\\right)^3, \\quad \\Delta G_s = \\gamma \\cdot \\Delta A",
    "code": "def surface_atom_fraction(D_nm, d_atom_nm=0.288):\n    if D_nm <= 2 * d_atom_nm: return 1.0\n    return 1.0 - ((1.0 - (2.0 * d_atom_nm / D_nm)) ** 3)\nfor D in [2.0, 5.0, 10.0, 100.0]:\n    print(f'D = {D} nm -> Fs = {surface_atom_fraction(D)*100:.1f}%')",
    "questions": [
      "ที่เส้นผ่านศูนย์กลางอนุภาคทองคำเท่าใดที่อะตอมมากกว่า 50% อาศัยอยู่บนพื้นผิว?",
      "อธิบายความเชื่อมโยงระหว่างค่า Fs ที่สูงกับประสิทธิภาพของตัวเร่งปฏิกิริยานาโน (Nanocatalyst)"
    ]
  },
  {
    "global_id": 3,
    "lab_code": "1.2.1",
    "volume_num": 1,
    "volume_title": "หมวดที่ ๑ รากฐานฟิสิกส์ระดับนาโนและการกักขังเชิงควอนตัม",
    "chapter_num": 2,
    "chapter_title": "ฟิสิกส์ควอนตัมพื้นฐานและปรากฏการณ์อุโมงค์ควอนตัม",
    "sub_id": 1,
    "title_th": "ปฏิบัติการที่ 2.1: ความยาวคลื่นเดอบรอยล์และระดับพลังงานของอิเล็กตรอนในบ่อศักย์ 1 มิติ",
    "title_en": "De Broglie Wavelength & 1D Infinite Quantum Well",
    "tier": 1,
    "bloom_level": "C3 (ประยุกต์ใช้)",
    "estimated_minutes": 60,
    "theory": "\\lambda_{\\text{dB}} = \\frac{h}{p} = \\frac{h}{\\sqrt{2m^* E}}, \\quad E_n = \\frac{n^2 h^2}{8 m^* L^2}",
    "code": "h = 6.626e-34; m0 = 9.109e-31; eV = 1.602e-19\ndef quantum_well_energy(n, L_nm, m_eff_ratio=0.067):\n    L = L_nm * 1e-9\n    m_eff = m_eff_ratio * m0\n    E_joule = (n**2) * (h**2) / (8 * m_eff * (L**2))\n    return E_joule / eV\nfor n in [1, 2, 3]:\n    print(f'n={n}: E = {quantum_well_energy(n, 5.0):.3f} eV')",
    "questions": [
      "เมื่อลดความกว้างบ่อศักย์ L จาก 10 nm เหลือ 5 nm ระยะห่างระหว่างระดับพลังงาน E2 - E1 จะเปลี่ยนไปกี่เท่า?",
      "เพราะเหตุใดมวลยังผล (Effective Mass, m*) ของอิเล็กตรอนใน GaAs จึงทำให้สังเกตเห็นผลทางควอนตัมได้ชัดเจนที่ขนาดใหญ่กว่าโลหะทั่วไป?"
    ]
  },
  {
    "global_id": 4,
    "lab_code": "1.2.2",
    "volume_num": 1,
    "volume_title": "หมวดที่ ๑ รากฐานฟิสิกส์ระดับนาโนและการกักขังเชิงควอนตัม",
    "chapter_num": 2,
    "chapter_title": "ฟิสิกส์ควอนตัมพื้นฐานและปรากฏการณ์อุโมงค์ควอนตัม",
    "sub_id": 2,
    "title_th": "ปฏิบัติการที่ 2.2: การจำลองสภาพส่งผ่านอุโมงค์ควอนตัม (Quantum Tunneling) และหลักการของกล้อง STM",
    "title_en": "Quantum Tunneling Transmission & STM Current Modeling",
    "tier": 2,
    "bloom_level": "C4 (วิเคราะห์)",
    "estimated_minutes": 60,
    "theory": "T(E) \\approx \\exp(-2\\kappa a), \\quad \\kappa = \\frac{\\sqrt{2m(V_0 - E)}}{\\hbar}, \\quad I_{\\text{STM}} \\propto V \\exp(-2\\kappa d)",
    "code": "import math\nhbar = 1.0546e-34; m0 = 9.109e-31; eV = 1.602e-19\ndef tunneling_prob(barrier_eV, E_eV, width_nm):\n    kappa = math.sqrt(2 * m0 * (barrier_eV - E_eV) * eV) / hbar\n    return math.exp(-2 * kappa * (width_nm * 1e-9))\nfor d in [0.2, 0.4, 0.6, 1.0]:\n    print(f'd={d} nm -> T = {tunneling_prob(4.5, 0.5, d):.3e}')",
    "questions": [
      "หากระยะห่างระหว่างหัวเข็ม STM กับพื้นผิวตัวอย่างเพิ่มขึ้นเพียง 0.1 nm กระแสอุโมงค์จะลดลงประมาณกี่เท่า?",
      "ความไวแบบเอ็กซ์โพเนนเชียลนี้ช่วยให้กล้อง STM มีกำลังแยกชัดในแนวตั้ง (Vertical Resolution) ในระดับใด?"
    ]
  },
  {
    "global_id": 5,
    "lab_code": "1.3.1",
    "volume_num": 1,
    "volume_title": "หมวดที่ ๑ รากฐานฟิสิกส์ระดับนาโนและการกักขังเชิงควอนตัม",
    "chapter_num": 3,
    "chapter_title": "การกักขังเชิงควอนตัมและความหนาแน่นของสถานะ (DOS)",
    "sub_id": 1,
    "title_th": "ปฏิบัติการที่ 3.1: สมการของบรูส (Brus Equation) และการเปลี่ยนสีตามขนาดของควอนตัมดอท CdSe",
    "title_en": "Brus Equation & Size-Dependent Emission of CdSe Quantum Dots",
    "tier": 2,
    "bloom_level": "C4 (วิเคราะห์)",
    "estimated_minutes": 60,
    "theory": "E_g(R) = E_{g,\\text{bulk}} + \\frac{h^2}{8R^2}\\left(\\frac{1}{m_e^*} + \\frac{1}{m_h^*}\\right) - \\frac{1.8 e^2}{4\\pi \\varepsilon_0 \\varepsilon_r R}",
    "code": "def cdse_bandgap_wavelength(R_nm):\n    Eg_bulk = 1.74 # eV\n    confinement = 0.376 * (1/(0.13) + 1/(0.45)) / (R_nm**2)\n    coulomb = (1.8 * 1.44) / (10.2 * R_nm)\n    Eg = Eg_bulk + confinement - coulomb\n    wavelength_nm = 1240.0 / Eg\n    return round(Eg, 3), round(wavelength_nm, 1)\nfor r in [1.5, 2.0, 3.0, 5.0]:\n    print(f'R={r} nm -> (Eg, lambda_nm) = {cdse_bandgap_wavelength(r)}')",
    "questions": [
      "อธิบายสาเหตุที่ควอนตัมดอท CdSe ขนาดเล็กลงจึงเปล่งแสงเลื่อนไปทางสีน้ำเงิน (Blue Shift)",
      "เปรียบเทียบบทบาทของพจน์พลังงานจลน์กักขัง (แปรผันกับ 1/R^2) กับพจน์แรงดึงดูดคูลอมบ์ (แปรผันกับ 1/R)"
    ]
  },
  {
    "global_id": 6,
    "lab_code": "1.3.2",
    "volume_num": 1,
    "volume_title": "หมวดที่ ๑ รากฐานฟิสิกส์ระดับนาโนและการกักขังเชิงควอนตัม",
    "chapter_num": 3,
    "chapter_title": "การกักขังเชิงควอนตัมและความหนาแน่นของสถานะ (DOS)",
    "sub_id": 2,
    "title_th": "ปฏิบัติการที่ 3.2: การเขียนโปรแกรม Python วิเคราะห์ความหนาแน่นของสถานะ (DOS) ในวัสดุ 3D, 2D, 1D และ 0D",
    "title_en": "Python Analysis of Density of States (DOS) in 3D, 2D, 1D, and 0D",
    "tier": 2,
    "bloom_level": "C4 (วิเคราะห์)",
    "estimated_minutes": 60,
    "theory": "g_{3D}(E) \\propto E^{1/2}, \\quad g_{2D}(E) \\propto \\sum \\Theta(E-E_n), \\quad g_{1D}(E) \\propto \\sum (E-E_n)^{-1/2}, \\quad g_{0D}(E) \\propto \\sum \\delta(E-E_n)",
    "code": "import math\ndef dos_comparison(E, E1=1.0):\n    g3d = math.sqrt(max(0, E))\n    g2d = sum(1 for n in [1,2,3] if E >= (n**2)*E1)\n    g1d = sum(1/math.sqrt(E - (n**2)*E1) for n in [1,2,3] if E > (n**2)*E1 + 0.01)\n    return {'E': E, '3D': round(g3d,2), '2D_steps': g2d, '1D_vanHove': round(g1d,2)}\nfor e in [0.5, 1.2, 4.1, 9.1]:\n    print(dos_comparison(e))",
    "questions": [
      "เหตุใดความหนาแน่นของสถานะในวัสดุ 2 มิติ (Quantum Well) จึงมีลักษณะเป็นขั้นบันได (Step Function)?",
      "จุดเอกฐานแวนโฮฟ (Van Hove Singularity) ในวัสดุ 1 มิติ ส่งผลดีต่อการทำเลเซอร์สายนาโนอย่างไร?"
    ]
  },
  {
    "global_id": 7,
    "lab_code": "1.4.1",
    "volume_num": 1,
    "volume_title": "หมวดที่ ๑ รากฐานฟิสิกส์ระดับนาโนและการกักขังเชิงควอนตัม",
    "chapter_num": 4,
    "chapter_title": "โครงสร้างผลึก กราฟีน และท่อนาโนคาร์บอน",
    "sub_id": 1,
    "title_th": "ปฏิบัติการที่ 4.1: เวกเตอร์ไครัล (n, m) เส้นผ่านศูนย์กลาง และสภาพนำไฟฟ้าของท่อนาโนคาร์บอน (SWCNT)",
    "title_en": "Chiral Vector (n,m), Diameter, and Electronic Type of SWCNTs",
    "tier": 2,
    "bloom_level": "C3/C4",
    "estimated_minutes": 60,
    "theory": "\\vec{C}_h = n\\vec{a}_1 + m\\vec{a}_2, \\quad d_t = \\frac{a_{C-C}\\sqrt{3(n^2 + nm + m^2)}}{\\pi}, \\quad (n - m) \\equiv 0 \\pmod 3 \\implies \\text{Metallic}",
    "code": "import math\ndef analyze_cnt(n, m, a_cc=0.142):\n    d_nm = (a_cc * math.sqrt(3 * (n**2 + n*m + m**2))) / math.pi\n    chiral_type = 'Armchair' if n == m else ('Zigzag' if m == 0 else 'Chiral')\n    electronic = 'Metallic' if (n - m) % 3 == 0 else 'Semiconducting'\n    return {'(n,m)': (n,m), 'd_nm': round(d_nm,3), 'structure': chiral_type, 'electronic': electronic}\nfor pair in [(6,6), (9,0), (10,0), (8,4)]:\n    print(analyze_cnt(*pair))",
    "questions": [
      "เพราะเหตุใดท่อนาโนคาร์บอนแบบ Armchair (n, n) ทุกขนาดจึงมีสมบัติเป็นตัวนำโลหะ (Metallic) เสมอ?",
      "คำนวณเส้นผ่านศูนย์กลางและช่องว่างแถบพลังงานของท่อนาโนคาร์บอนกึ่งตัวนำพิกัด (10, 0)"
    ]
  },
  {
    "global_id": 8,
    "lab_code": "2.1.1",
    "volume_num": 2,
    "volume_title": "หมวดที่ ๒ สมบัติวัสดุนาโนและการสังเคราะห์",
    "chapter_num": 5,
    "chapter_title": "สมบัติทางแสง พลาสมอนิกส์ LSPR และ Tauc Plot",
    "sub_id": 1,
    "title_th": "ปฏิบัติการที่ 5.1: การวิเคราะห์สเปกตรัมดูดกลืนแสง UV-Vis และคำนวณช่องว่างแถบพลังงานทางแสงด้วยวิธี Tauc Plot",
    "title_en": "UV-Vis Absorption Spectrum & Optical Bandgap via Tauc Plot",
    "tier": 2,
    "bloom_level": "C4 (วิเคราะห์)",
    "estimated_minutes": 60,
    "theory": "(\\alpha h\\nu)^{1/r} = A(h\\nu - E_g), \\quad h\\nu\\,(\\text{eV}) = \\frac{1240}{\\lambda\\,(\\text{nm})}",
    "code": "def tauc_direct_point(wavelength_nm, absorbance, thickness_cm=1.0):\n    hv = 1240.0 / wavelength_nm\n    alpha = 2.303 * absorbance / thickness_cm\n    tauc_y = (alpha * hv) ** 2\n    return {'lambda_nm': wavelength_nm, 'hv_eV': round(hv,3), '(alpha*hv)^2': round(tauc_y,2)}\nfor wl, A in [(390, 0.15), (370, 0.65), (350, 1.45), (330, 2.10)]:\n    print(tauc_direct_point(wl, A))",
    "questions": [
      "ในการพล็อตกราฟ Tauc สำหรับสารกึ่งตัวนำแบบ Direct Bandgap เช่น ZnO และ TiO2 ต้องใช้เลขชี้กำลังเท่าใด?",
      "หากอนุภาคนาโน ZnO มีขนาดเล็กลงกว่า 5 nm จุดตัดแกนพลังงานของกราฟ Tauc จะเลื่อนไปอย่างไร?"
    ]
  },
  {
    "global_id": 9,
    "lab_code": "2.2.1",
    "volume_num": 2,
    "volume_title": "หมวดที่ ๒ สมบัติวัสดุนาโนและการสังเคราะห์",
    "chapter_num": 6,
    "chapter_title": "สมบัติทางไฟฟ้าและแม่เหล็กระดับนาโน",
    "sub_id": 1,
    "title_th": "ปฏิบัติการที่ 6.1: ควอนตัมของความนำไฟฟ้าแบบบอลลิสติก (Ballistic Conductance) และ Coulomb Blockade",
    "title_en": "Ballistic Conductance Quantization & Coulomb Blockade Energy",
    "tier": 2,
    "bloom_level": "C4 (วิเคราะห์)",
    "estimated_minutes": 60,
    "theory": "G_0 = \\frac{2e^2}{h} \\approx 77.48\\,\\mu\\text{S} \\implies R_0 = \\frac{1}{G_0} \\approx 12.906\\,\\text{k}\\Omega, \\quad E_C = \\frac{e^2}{2C}",
    "code": "e = 1.60217663e-19; h = 6.62607015e-34; kB = 1.380649e-23\nG0 = (2 * e**2) / h\nR0 = 1 / G0\nprint(f'Quantum Conductance G0 = {G0*1e6:.2f} uS, R0 = {R0/1e3:.3f} kOhm')",
    "questions": [
      "เหตุใดสายนาโนที่สั้นกว่าระยะทางอิสระเฉลี่ย (Mean Free Path) จึงยังมีความต้านทานจำกัดอยู่ที่ 12.9 kOhm ต่อช่องทางการนำ?",
      "คำนวณความจุไฟฟ้าสูงสุด C ที่ทำให้สังเกตปรากฏการณ์การบล็อกแบบคูลอมบ์ได้ที่อุณหภูมิห้อง (T = 300 K)"
    ]
  },
  {
    "global_id": 10,
    "lab_code": "2.3.1",
    "volume_num": 2,
    "volume_title": "หมวดที่ ๒ สมบัติวัสดุนาโนและการสังเคราะห์",
    "chapter_num": 7,
    "chapter_title": "การเคลือบฟิล์มบางเชิงกายภาพ Reactive RF Magnetron Sputtering",
    "sub_id": 1,
    "title_th": "ปฏิบัติการที่ 7.1: การจำลอง 3 มิติกระบวนการเคลือบฟิล์มบาง Reactive RF Magnetron Sputtering",
    "title_en": "3D Simulation of Reactive RF Magnetron Sputtering Process",
    "tier": 3,
    "bloom_level": "C4/P4",
    "estimated_minutes": 90,
    "theory": "\\lambda_{\\text{mfp}} = \\frac{k_B T}{\\sqrt{2}\\pi d^2 P}, \\quad R_{\\text{dep}} \\propto \\frac{P_{\\text{RF}} \\cdot Y(E_i)}{d_{T-S}\\,(1 + \\alpha P)}",
    "code": "def sputtering_simulation(power_W, pressure_mTorr, o2_percent):\n    mfp_cm = 5.0 / max(0.5, pressure_mTorr)\n    poisoning_factor = 1.0 / (1.0 + 0.08 * (o2_percent ** 1.4))\n    dep_rate_nm_min = 0.12 * power_W * poisoning_factor * (5.0 / (pressure_mTorr + 3.0))\n    return {'mfp_cm': round(mfp_cm,2), 'dep_rate_nm_min': round(dep_rate_nm_min,2)}\nfor o2 in [0, 10, 25, 40]:\n    print(f'O2={o2}% ->', sputtering_simulation(150, 5.0, o2))",
    "questions": [
      "อธิบายปรากฏการณ์ Target Poisoning เมื่อเพิ่มสัดส่วนแก๊สออกซิเจน (O2) ในระบบ Reactive Sputtering",
      "ความดันแก๊สอาร์กอน (Ar) ส่งผลต่อระยะทางอิสระเฉลี่ย (Mean Free Path) และโครงสร้างความหนาแน่นของฟิล์มบางอย่างไร?"
    ]
  },
  {
    "global_id": 11,
    "lab_code": "3.1.1",
    "volume_num": 3,
    "volume_title": "หมวดที่ ๓ การวิเคราะห์ลักษณะเฉพาะและการประยุกต์ใช้",
    "chapter_num": 9,
    "chapter_title": "การวิเคราะห์โครงสร้างผลึกนาโนด้วย XRD (กฎของแบรกก์และสมการเชอร์เรอร์)",
    "sub_id": 1,
    "title_th": "ปฏิบัติการที่ 9.1: การคำนวณระยะห่างระนาบผลึกตามกฎของแบรกก์และขนาดผลึกนาโนด้วยสมการเชอร์เรอร์",
    "title_en": "Bragg's Law Interplanar Spacing & Scherrer Crystallite Size Calculation",
    "tier": 3,
    "bloom_level": "C4/P4",
    "estimated_minutes": 90,
    "theory": "2 d_{hkl} \\sin\\theta = n\\lambda, \\quad D = \\frac{K\\lambda}{\\beta \\cos\\theta} \\quad (K = 0.9,\\; \\lambda_{\\text{CuK}\\alpha} = 0.15406\\,\\text{nm})",
    "code": "import math\ndef xrd_scherrer(two_theta_deg, fwhm_deg, wavelength_nm=0.15406, K=0.9):\n    theta_rad = math.radians(two_theta_deg / 2.0)\n    beta_rad = math.radians(fwhm_deg)\n    d_nm = wavelength_nm / (2.0 * math.sin(theta_rad))\n    D_nm = (K * wavelength_nm) / (beta_rad * math.cos(theta_rad))\n    return {'2theta_deg': two_theta_deg, 'd_nm': round(d_nm,4), 'D_crystallite_nm': round(D_nm,2)}\nfor fwhm in [0.25, 0.50, 0.85, 1.40]:\n    print(xrd_scherrer(25.28, fwhm))",
    "questions": [
      "เหตุใดพีคการเลี้ยวเบนรังสีเอกซ์ (XRD Peak) ของผลึกขนาดระดับนาโนจึงมีความกว้างครึ่งพีค (FWHM) กว้างกว่าผลึกขนาดไมครอน?",
      "ในการใช้สมการเชอร์เรอร์ เหตุใดจึงต้องแปลงหน่วยมุม FWHM จากองศา (Degrees) เป็นเรเดียน (Radians) เสมอ?"
    ]
  },
  {
    "global_id": 12,
    "lab_code": "3.4.1",
    "volume_num": 3,
    "volume_title": "หมวดที่ ๓ การวิเคราะห์ลักษณะเฉพาะและการประยุกต์ใช้",
    "chapter_num": 12,
    "chapter_title": "พื้นผิวไม่ชอบน้ำยิ่งยวด (Superhydrophobic) และการวัดมุมสัมผัสหยดน้ำ",
    "sub_id": 1,
    "title_th": "ปฏิบัติการที่ 12.1: สมการของยัง-แคสซี-แบกซ์เตอร์ และการวิเคราะห์มุมสัมผัสหยดน้ำ (Contact Angle)",
    "title_en": "Young, Wenzel, and Cassie-Baxter Superhydrophobic Contact Angle Analysis",
    "tier": 2,
    "bloom_level": "C4/P4",
    "estimated_minutes": 60,
    "theory": "\\cos\\theta_Y = \\frac{\\gamma_{SG} - \\gamma_{SL}}{\\gamma_{LG}}, \\quad \\cos\\theta_{\\text{CB}} = f_s (\\cos\\theta_Y + 1) - 1",
    "code": "import math\ndef cassie_baxter_angle(theta_young_deg, solid_fraction_fs):\n    cos_cb = solid_fraction_fs * (math.cos(math.radians(theta_young_deg)) + 1.0) - 1.0\n    theta_cb = math.degrees(math.acos(max(-1.0, min(1.0, cos_cb))))\n    return round(theta_cb, 1)\nfor fs in [0.5, 0.25, 0.10, 0.05]:\n    print(f'fs={fs} -> Contact Angle = {cassie_baxter_angle(105, fs)} deg')",
    "questions": [
      "พื้นผิวใบบัวมีสัดส่วนพื้นที่สัมผัสของแข็ง (fs) ต่ำเพียงใดจึงทำให้มุมสัมผัสหยดน้ำสูงกว่า 150 องศา?",
      "เปรียบเทียบความแตกต่างของการเปียกผิวแบบ Wenzel State กับ Cassie-Baxter State"
    ]
  }
]

(DATA_DIR / 'labs_database_180.json').write_text(
    json.dumps(labs_data, ensure_ascii=False, indent=2), encoding='utf-8'
)

# 4. quizzes_bank.json (Midterm, Final, and Weekly Pre/Post tests for Weeks 1-15)
weekly_quiz_topics = [
  (1, "บทนำสู่นาโนเทคโนโลยีเชิงฟิสิกส์ และอัตราส่วนพื้นที่ผิวต่อปริมาตร (S/V Ratio)", "CLO1",
   "สำหรับอนุภาคทรงกลมรัศมี r อัตราส่วนพื้นที่ผิวต่อปริมาตร (S/V Ratio) มีค่าตามข้อใด?",
   ["3 / r", "6 / r", "4πr²", "r / 3"], 0,
   "พื้นที่ผิวทรงกลม S = 4πr² และปริมาตร V = (4/3)πr³ ดังนั้น S/V = 3/r"),
  (2, "ฟิสิกส์ควอนตัมพื้นฐานและปรากฏการณ์อุโมงค์ควอนตัม", "CLO1",
   "ในบ่อศักย์อนันต์ 1 มิติ หากลดความกว้างบ่อศักย์ L ลงครึ่งหนึ่ง (L/2) พลังงานสถานะพื้น E1 จะเปลี่ยนแปลงอย่างไร?",
   ["เพิ่มขึ้นเป็น 4 เท่า", "เพิ่มขึ้นเป็น 2 เท่า", "ลดลงครึ่งหนึ่ง", "ลดลง 4 เท่า"], 0,
   "จาก E_n = n²h² / (8m*L²) เมื่อ L ลดลง 2 เท่า พลังงาน E_n ซึ่งแปรผกผันกับ L² จะเพิ่มขึ้น 2² = 4 เท่า"),
  (3, "การกักขังเชิงควอนตัมและมิติของวัสดุนาโน (0D, 1D, 2D, 3D)", "CLO1",
   "โครงสร้างควอนตัมดอท (Quantum Dot) จัดเป็นวัสดุนาโนกี่มิติ และความหนาแน่นของสถานะ DOS(E) มีลักษณะอย่างไร?",
   ["0 มิติ (0D) และ DOS(E) มีลักษณะเป็นฟังก์ชันเดลตา (Delta Function) แยกเป็นระดับไม่ต่อเนื่อง", "1 มิติ (1D) และ DOS(E) เป็นขั้นบันได", "2 มิติ (2D) และ DOS(E) แปรผันกับ √E", "3 มิติ (3D) และ DOS(E) คงที่"], 0,
   "ควอนตัมดอทกักขังอิเล็กตรอนทั้ง 3 แกน จึงมีมิติการเคลื่อนที่อิสระเป็น 0 มิติ (0D) ทำให้ DOS มีลักษณะคล้ายอะตอมเทียม (Delta-like discrete levels)"),
  (4, "โครงสร้างผลึกระดับนาโน กราฟีน และท่อนาโนคาร์บอน", "CLO1",
   "ท่อนาโนคาร์บอนผนังเดี่ยว (SWCNT) ที่มีเวกเตอร์ไครัล (n, m) ในข้อใดมีสมบัติเป็นตัวนำโลหะ (Metallic)?",
   ["(9, 0) และ (6, 6)", "(10, 0) และ (8, 0)", "(7, 0) และ (5, 3)", "(11, 0) เท่านั้น"], 0,
   "เงื่อนไขการเป็นโลหะของ SWCNT คือ (n - m) หารด้วย 3 ลงตัว ซึ่ง (9-0)=9 และ (6-6)=0 หารด้วย 3 ลงตัวทั้งคู่"),
  (5, "สมบัติทางแสง พลาสมอนิกส์ LSPR และ Tauc Plot", "CLO2",
   "ปรากฏการณ์ที่คอลลอยด์ของอนุภาคนาโนทองคำ (AuNPs) ขนาด ~20 nm มีสีแดงทับทิม เกิดจากกลไกทางฟิสิกส์ใด?",
   ["การสั่นพ้องพลาสมอนที่พื้นผิวเฉพาะที่ (Localized Surface Plasmon Resonance: LSPR)", "การแผ่รังสีวัตถุดำ", "การเลี้ยวเบนรังสีเอกซ์", "ปรากฏการณ์เพียโซอิเล็กทริก"], 0,
   "อนุภาคโลหะนาโน AuNPs เกิดการสั่นพ้องร่วมกันของกลุ่มหมอกอิเล็กตรอนอิสระที่พื้นผิวกับคลื่นแสงสีเขียว (~520 nm) จึงส่งผ่านและสะท้อนแสงสีแดงทับทิม"),
  (6, "สมบัติทางไฟฟ้า แม่เหล็ก ความร้อน และทางกลระดับนาโน", "CLO1",
   "ควอนตัมของความนำไฟฟ้า (Quantum of Conductance, G0 = 2e²/h) ในการขนส่งอิเล็กตรอนแบบบอลลิสติกมีค่าความต้านทานสมมูลประมาณเท่าใด?",
   ["12.9 kΩ", "100 Ω", "1.0 MΩ", "0 Ω สัมบูรณ์"], 0,
   "G0 = 2e²/h ≈ 77.48 μS ซึ่งส่วนกลับคือความต้านทานควอนตัม R0 = h/(2e²) ≈ 12.906 kΩ"),
  (7, "การสังเคราะห์โครงสร้างนาโน Top-Down และ PVD Sputtering", "CLO2",
   "ในกระบวนการเคลือบฟิล์มบาง Reactive RF Magnetron Sputtering สนามแม่เหล็กด้านหลังเป้าสปัตเตอร์ (Target) มีหน้าที่หลักคืออะไร?",
   ["กักขังอิเล็กตรอนทุติยภูมิให้เคลื่อนที่เป็นเกลียวใกล้หน้าเป้า เพื่อเพิ่มโอกาสการชนแตกตัวของแก๊สอาร์กอน (Ar+)", "เร่งให้อะตอมของเป้าหลอมเหลวด้วยความร้อน", "ดูดผลึกจากฐานรองรับกลับมาที่เป้า", "กั้นไม่ให้แก๊สออกซิเจนทำปฏิกิริยา"], 0,
   "สนามแม่เหล็กในหัว Magnetron ทำให้อิเล็กตรอนเคลื่อนที่เป็นวงไซโคลตรอนใกล้หน้าเป้า เพิ่มความหนาแน่นพลาสมาและอัตราการสปัตเตอร์ที่ความดันต่ำ"),
  (8, "การสังเคราะห์วัสดุนาโนแนวทาง Bottom-Up และเคมีสีเขียว", "CLO2",
   "ในการสังเคราะห์อนุภาคนาโนเงิน (AgNPs) ด้วยสารสกัดใบพืชท้องถิ่น (Green Synthesis) สารกลุ่มโพลีฟีนอลและฟลาโวนอยด์ในพืชทำหน้าที่ใด?",
   ["ทำหน้าที่เป็นทั้งตัวรีดิวซ์ (Reducing Agent) เปลี่ยน Ag+ เป็น Ag0 และสารเคลือบผิวป้องกันการรวมตัว (Capping Agent)", "ทำหน้าที่เป็นกรดกัดกร่อนโลหะเงินขนาดมหภาค", "ทำหน้าที่เพิ่มอุณหภูมิจุดเดือดของน้ำเป็น 500 °C", "ทำหน้าที่เป็นตัวทำละลายอินทรีย์มีพิษ"], 0,
   "สารพฤกษเคมีในสารสกัดพืชช่วยให้อิเล็กตรอนรีดิวซ์ไอออนโลหะและหุ้มผิวอนุภาคนาโนเพื่อคงเสถียรภาพคอลลอยด์อย่างปลอดภัย"),
  (9, "การวิเคราะห์โครงสร้างผลึกระดับนาโนด้วย XRD", "CLO2",
   "จากสมการเชอร์เรอร์ D = Kλ / (β cosθ) หากวัดพีค XRD ของอนุภาคนาโน TiO2 พบว่าความกว้างครึ่งพีค (β หรือ FWHM) กว้างขึ้น 2 เท่าที่มุม 2θ เดิม ขนาดผลึกเฉลี่ย D จะเป็นอย่างไร?",
   ["มีขนาดผลึกเล็กลงครึ่งหนึ่ง (D/2)", "มีขนาดผลึกใหญ่ขึ้น 2 เท่า (2D)", "ขนาดผลึกเท่าเดิม", "ขนาดผลึกเพิ่มขึ้น 4 เท่า"], 0,
   "ตามสมการเชอร์เรอร์ ขนาดผลึกเฉลี่ย D แปรผกผันกับความกว้างครึ่งพีค β (ในหน่วยเรเดียน) เมื่อ β กว้างขึ้น 2 เท่า จึงหมายถึงผลึกมีขนาดเล็กลงครึ่งหนึ่ง"),
  (10, "กล้องจุลทรรศน์อิเล็กตรอนและกล้องจุลทรรศน์หัววัดส่องกราด (SEM, TEM, STM, AFM)", "CLO2",
   "กล้องจุลทรรศน์แรงอะตอม (AFM) สามารถสำรวจภูมิประเทศพื้นผิวระดับนาโนของวัสดุที่ไม่นำไฟฟ้า (ฉนวนหรือตัวอย่างชีวภาพ) ได้เพราะอาศัยหลักการใด?",
   ["การตรวจวัดแรงกระทำระหว่างอะตอม (แรงแวนเดอร์วาลส์) ระหว่างปลายเข็มบนคานยื่น (Cantilever) กับพื้นผิว", "การยิงลำอิเล็กตรอนพลังงานสูงทะลุผ่านชิ้นงาน", "การวัดกระแสอุโมงค์ควอนตัมที่ไหลผ่านตัวอย่างเท่านั้น", "การใช้เลนส์แก้วขยายแสงที่มองเห็นได้"], 0,
   "AFM วัดการโก่งงอของคานยื่นด้วยลำแสงเลเซอร์ที่สะท้อนเข้าโฟโตไดโอดจากแรงแวนเดอร์วาลส์ จึงไม่ต้องพึ่งพากระแสไฟฟ้าเหมือน STM"),
  (11, "นาโนเทคโนโลยีด้านพลังงานสะอาดและตัวเร่งปฏิกิริยาเชิงแสง", "CLO3",
   "เหตุใดในโซลาร์เซลล์สีย้อมไวแสง (DSSC) จึงนิยมใช้ฟิล์มรูพรุนของอนุภาคนาโน TiO2 แทนแผ่นผลึกเดี่ยว TiO2 เรียบ?",
   ["เพื่อเพิ่มพื้นที่ผิวจำเพาะขึ้นเกือบพันเท่า ให้โมเลกุลสีย้อมธรรมชาติเกาะดูดกลืนแสงได้ในปริมาณมาก", "เพื่อให้ TiO2 เปลี่ยนเป็นโลหะนำไฟฟ้า", "เพื่อป้องกันไม่ให้แสงอาทิตย์ส่องผ่านเข้าสู่เซลล์", "เพื่อลดค่าช่องว่างแถบพลังงานของ TiO2 เหลือ 0 eV"], 0,
   "ฟิล์มนาโนรูพรุน TiO2 มีอัตราส่วนพื้นที่ผิวต่อปริมาตรสูงมาก ทำให้ดูดซับโมเลกุลสีย้อมไวแสงชั้นเดียว (Monolayer) ได้จำนวนมหาศาล"),
  (12, "นาโนเซนเซอร์ และนาโนเทคโนโลยีเพื่อการเกษตรและสิ่งแวดล้อม", "CLO3",
   "พื้นผิวที่มีสมบัติไม่ชอบน้ำยิ่งยวดและทำความสะอาดตัวเองได้ตามปรากฏการณ์ใบบัว (Superhydrophobic Lotus Effect) ต้องมีมุมสัมผัสหยดน้ำ (Contact Angle) เป็นอย่างไร?",
   ["มากกว่า 150 องศา และมีมุมกลิ้งไถล (Roll-off Angle) ต่ำกว่า 10 องศา", "น้อยกว่า 10 องศา (น้ำแผ่กระจายเต็มผิว)", "เท่ากับ 90 องศาพอดี", "หยดน้ำต้องซึมทะลุผ่านใบไม้ทันที"], 0,
   "โครงสร้างระดับไมโคร-นาโนร่วมกับชั้นขี้ผึ้งพลังงานพื้นผิวต่ำทำให้เกิดสภาวะ Cassie-Baxter ที่มีมุมสัมผัส > 150°"),
  (13, "ความปลอดภัยทางนาโน (Nanosafety) พิษวิทยานาโน และจริยธรรม", "CLO4",
   "ช่องทางใดถือเป็นช่องทางการรับสัมผัสอนุภาคนาโนเข้าสู่ร่างกายที่มีความเสี่ยงสูงที่สุดในการปฏิบัติงานกับผงอนุภาคนาโนแห้ง?",
   ["ระบบทางเดินหายใจ (Inhalation) จากการสูดดมละอองอนุภาคนาโนลอยตัวในอากาศเข้าสู่ถุงลมปอด", "การมองเห็นผ่านแว่นตานิรภัย", "การสะท้อนของคลื่นเสียงจากเครื่องอัลตราโซนิก", "การวางขวดสารละลายปิดฝาสนิทไว้ในตู้ดูดควัน"], 0,
   "ผงนาโนแห้งสามารถฟุ้งกระจายและเข้าสู่ถุงลมปอดลึก (Alveolar Region) ได้ จึงควรจัดการในรูปสารละลายแขวนลอยหรือทำในตู้ดูดควันเสมอ"),
  (14, "การออกแบบสื่อนวัตกรรมและกิจกรรมการเรียนรู้ฟิสิกส์เรื่องนาโนเทคโนโลยี", "CLO3",
   "ในการออกแบบชุดทดลองนาโนเทคโนโลยีต้นทุนต่ำสำหรับนักเรียนมัธยมศึกษา ข้อใดสอดคล้องกับแนวทางการเรียนรู้เชิงรุก (Active Inquiry / STEM) มากที่สุด?",
   ["ให้นักเรียนทดลองวัดมุมสัมผัสหยดน้ำบนใบพืชท้องถิ่นเทียบกับผิวเคลือบนาโนด้วยกล้องสมาร์ทโฟนและซอฟต์แวร์ ImageJ พร้อมสร้างแบบจำลองอธิบาย", "ให้นักเรียนท่องจำตารางค่าคงที่ผลึกทั้งหมดโดยไม่ทำการทดลอง", "ใช้สารเคมีอันตรายร้ายแรงในห้องเรียนปกติโดยไม่มีอุปกรณ์ป้องกัน", "คัดลอกรายงานจากอินเทอร์เน็ตส่งโดยไม่อ้างอิง"], 0,
   "การใช้ปรากฏการณ์จริงใกล้ตัวร่วมกับเครื่องมือดิจิทัลที่เข้าถึงง่ายช่วยให้ผู้เรียนสืบสอบมโนทัศน์ระดับนาโนได้อย่างปลอดภัยและมีความหมาย"),
  (15, "การนำเสนอสื่อนวัตกรรมการเรียนรู้นาโนเทคโนโลยี (Micro-teaching) และ AAR", "CLO3",
   "ตามเกณฑ์รูบริกส์เชิงวิเคราะห์ของรายวิชา 4014971 (CLO 3 — 25%) ประเด็นใดมีน้ำหนักคะแนนสูงที่สุด?",
   ["ความถูกต้องของมโนทัศน์ทางฟิสิกส์ระดับนาโน (8%)", "ความสวยงามของปกเอกสารเพียงอย่างเดียว", "ความยาวของสไลด์มากกว่า 200 หน้า", "การพูดบรรยายโดยไม่เปิดโอกาสให้ผู้เรียนซักถาม"], 0,
   "เกณฑ์รูบริกส์กำหนดน้ำหนัก: 1) ความถูกต้องของมโนทัศน์ทางฟิสิกส์ระดับนาโน (8%), 2) ความคิดสร้างสรรค์และคุณภาพสื่อ (7%), 3) แผนการสอนเชิงรุก (5%), 4) ทักษะการสาธิตการสอน (5%)")
]

quizzes_bank = {
  "midterm": {
    "id": "midterm_exam",
    "title": "การสอบวัดผลกลางภาคเรียน (Midterm Examination — 17.5%)",
    "description": "วัดผลสัมฤทธิ์ทางการเรียนสัปดาห์ที่ 1–8 (CLO 1: 15%, CLO 2: 2.5%)",
    "time_limit_minutes": 60,
    "pass_percentage": 50,
    "questions": []
  },
  "final_exam": {
    "id": "final_exam",
    "title": "การสอบวัดผลปลายภาคเรียน (Final Examination — 17.5%)",
    "description": "วัดผลสัมฤทธิ์ทางการเรียนรวบยอดสัปดาห์ที่ 1–15 (CLO 1: 15%, CLO 2: 2.5%)",
    "time_limit_minutes": 60,
    "pass_percentage": 50,
    "questions": []
  }
}

for wk, title, clo, q_text, opts, ans, exp in weekly_quiz_topics:
    q_obj = {
      "id": f"w{wk}_q1",
      "question": q_text,
      "options": opts,
      "correct_index": ans,
      "explanation": exp,
      "clo": clo,
      "points": 1
    }
    q_obj_2 = {
      "id": f"w{wk}_q2",
      "question": f"[วิเคราะห์เชิงลึก สัปดาห์ที่ {wk}] ข้อใดกล่าวถูกต้องเกี่ยวกับหลักการและการประยุกต์ในหัวข้อ \"{title}\"?",
      "options": [
        exp,
        "สมบัติของวัสดุระดับนาโนไม่ขึ้นกับขนาดและมีค่าเท่ากับวัสดุมหภาคทุกประการ",
        "ปรากฏการณ์ควอนตัมและผลของพื้นที่ผิวจะหายไปเมื่อขนาดอนุภาคเล็กลงต่ำกว่า 10 nm",
        "ไม่สามารถตรวจสอบหรือจำลองด้วยสมการทางฟิสิกส์ได้"
      ],
      "correct_index": 0,
      "explanation": exp,
      "clo": clo,
      "points": 1
    }
    wk_key_pre = f"week_{wk:02d}_pre"
    wk_key_post = f"week_{wk:02d}_post"
    quizzes_bank[wk_key_pre] = {
      "id": wk_key_pre,
      "title": f"แบบทดสอบก่อนเรียน (Pre-test) สัปดาห์ที่ {wk}: {title}",
      "description": f"ประเมินความรู้พื้นฐานก่อนเรียนสัปดาห์ที่ {wk} ({clo})",
      "time_limit_minutes": 15,
      "pass_percentage": 50,
      "questions": [q_obj, q_obj_2]
    }
    quizzes_bank[wk_key_post] = {
      "id": wk_key_post,
      "title": f"แบบทดสอบหลังเรียน (Post-test) สัปดาห์ที่ {wk}: {title}",
      "description": f"วัดผลสัมฤทธิ์หลังเรียนสัปดาห์ที่ {wk} ({clo})",
      "time_limit_minutes": 20,
      "pass_percentage": 50,
      "questions": [q_obj, q_obj_2]
    }
    if wk <= 8:
        quizzes_bank["midterm"]["questions"].append(q_obj)
    quizzes_bank["final_exam"]["questions"].append(q_obj)

(DATA_DIR / 'quizzes_bank.json').write_text(
    json.dumps(quizzes_bank, ensure_ascii=False, indent=2), encoding='utf-8'
)
print("Generated labs_database_180.json and quizzes_bank.json")

