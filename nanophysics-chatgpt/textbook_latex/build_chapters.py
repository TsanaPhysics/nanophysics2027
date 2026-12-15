#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script to convert all 13 Docx chapters from nanophysics-chatgpt into
standard Academic B5 LaTeX chapters for RBRU Nanophysics Textbook.
"""

import os
import re
import glob
import subprocess

BASE_DIR = '/Users/chewathassana/Downloads/nanophysics2027/nanophysics-chatgpt'
TEX_DIR = os.path.join(BASE_DIR, 'textbook_latex')
CH_DIR = os.path.join(TEX_DIR, 'chapters')
IMG_DIR = os.path.join(TEX_DIR, 'images')

os.makedirs(CH_DIR, exist_ok=True)
os.makedirs(IMG_DIR, exist_ok=True)

CHAPTER_METADATA = [
    {
        'num': 1,
        'file': 'Chapter01_Nanoscale_Surface_Physics.docx',
        'title_th': 'มาตราส่วนนาโนและฟิสิกส์พื้นผิว',
        'title_en': 'Nanoscale Surface Physics and Scaling Laws',
        'subtitle': 'กฎสเกล อัตราส่วนพื้นที่ผิวต่อปริมาตร พลังงานอิสระพื้นผิว และปรากฏการณ์ใบบัว',
        'research': '''\\begin{researchbox}[การประยุกต์ใช้ในงานวิจัยของผู้แต่ง: กฎสเกลและพื้นที่ผิวจำเพาะของอนุภาคนาโน ZnO]
ในการศึกษาวิจัยของ \\textbf{Thassana et al. (2018)} เรื่อง \\textit{The Effect of Zinc Oxide Nanoparticles on Growth of Sweet Chilli} พบว่าอนุภาคนาโน $\\text{ZnO}$ ที่มีขนาดผลึกเฉลี่ย $20\\text{--}30\\text{ nm}$ จะมีพื้นที่ผิวจำเพาะ ($SSA$) สูงกว่าอนุภาคระดับไมโครเมตรหลายสิบเท่า ส่งผลให้อัตราการปลดปล่อยไอออนสังกะสี ($\\text{Zn}^{2+}$) เข้าสู่เนื้อเยื่อพืชเกิดขึ้นอย่างสมดุลที่ความเข้มข้นเหมาะสม $20\\text{ mg/L}$ ช่วยกระตุ้นการเจริญเติบโตของลำต้นพริกหวานเพิ่มขึ้น $+12.93\\%$ และลดความแปรปรวนของการเติบโต ($\\%\\text{CV}$) ลงเหลือเพียง $3.13\\%$ ซึ่งสอดคล้องกับแบบจำลองพื้นที่ผิวต่อปริมาตร $S/V \\propto 1/d$ ที่อธิบายในบทนี้
\\end{researchbox}'''
    },
    {
        'num': 2,
        'file': 'Chapter02_Quantum_Physics_Nanostructures.docx',
        'title_th': 'ฟิสิกส์ควอนตัมสำหรับโครงสร้างนาโน',
        'title_en': 'Quantum Physics for Nanostructures',
        'subtitle': 'ทวิภาวะคลื่น--อนุภาค ความยาวคลื่นเดอบรอยล์ สมการชเรอดิงเงอร์ และการลอดอุโมงค์ควอนตัม',
        'research': ''
    },
    {
        'num': 3,
        'file': 'Chapter03_Quantum_Confinement_Dimensionality.docx',
        'title_th': 'การกักขังเชิงควอนตัมและมิติของวัสดุนาโน',
        'title_en': 'Quantum Confinement and Dimensionality',
        'subtitle': 'การจำแนกมิติ 0D 1D 2D 3D บ่อศักย์ควอนตัม ความหนาแน่นสถานะ (DOS) และสมการของบรูส',
        'research': ''
    },
    {
        'num': 4,
        'file': 'Chapter04_Crystals_Carbon_Nanomaterials.docx',
        'title_th': 'โครงสร้างผลึกและวัสดุนาโนคาร์บอน',
        'title_en': 'Crystals and Carbon Nanomaterials',
        'subtitle': 'แลตทิซผลึก พันธะโคเวเลนต์ sp² ฟูลเลอรีน C₆₀ ท่อนาโนคาร์บอน กราฟีน และดัชนีไครัล',
        'research': '''\\begin{researchbox}[การประยุกต์ใช้ในงานวิจัยของผู้แต่ง: วัสดุคาร์บอนแบล็กและสมบัติทางความร้อน]
ในการศึกษาวิจัยของ \\textbf{Thassana et al. (2017)} เรื่อง \\textit{Effect of carbon black on thermal properties of charcoal and salacca leafstalk briquettes} ได้นำโครงสร้างคาร์บอนระดับนาโน (Carbon Black) ที่มีโครงสร้างอสัณฐานและอนุภาคย่อยขนาดเล็ก มาผสมกับถ่านก้านสละเพื่อปรับปรุงการนำความร้อนและเพิ่มค่าความร้อนของเชื้อเพลิงชีวมวล แสดงให้เห็นถึงการใช้ประโยชน์จากโครงตาข่ายคาร์บอนและการถ่ายโอนความร้อนในวัสดุคอมโพสิตเชิงพื้นที่
\\end{researchbox}'''
    },
    {
        'num': 5,
        'file': 'Chapter05_Optical_Properties_Plasmonics.docx',
        'title_th': 'สมบัติทางแสงและพลาสมอนิกส์ระดับนาโน',
        'title_en': 'Optical Properties and Plasmonics',
        'subtitle': 'การดูดกลืนและการเปล่งแสง จุดควอนตัม การสั่นพ้องพลาสมอนพื้นผิวเฉพาะที่ (LSPR) และเซนเซอร์แสง',
        'research': ''
    },
    {
        'num': 6,
        'file': 'Chapter06_Electrical_Magnetic_Thermal_Mechanical.docx',
        'title_th': 'สมบัติทางไฟฟ้า แม่เหล็ก ความร้อน และกลศาสตร์',
        'title_en': 'Electronic, Magnetic, Thermal, and Mechanical Properties',
        'subtitle': 'การขนส่งประจุแบบบอลลิสติก การปิดกั้นคูลอมบ์ ภาวะซูเปอร์พาราแมกเนติก และการนำความร้อนของโฟนอน',
        'research': '''\\begin{researchbox}[การสังเคราะห์งานวิจัยของผู้แต่ง: อันตรกิริยาคูลอมบ์และการบีบอัดปริมาตรต่อโมเมนต์แม่เหล็ก]
ในการศึกษาวิจัยทางฟิสิกส์เชิงคำนวณขั้นสูงของ \\textbf{Thassana \\& Techitdheera (2010b, 2011)} เรื่อง \\textit{The Coulomb interaction and volume compression effect on spin and orbital magnetic moment of NiO} และ \\textit{Effect of exchange interaction J on magnetic moment of MnO} ด้วยระเบียบวิธี FP-LMTO ร่วมกับ $\\text{LSDA}+U$ พบว่าอันตรกิริยาคูลอมบ์ $U = 6.0\\text{ eV}$ และ $J = 0.95\\text{ eV}$ มีบทบาทสำคัญอย่างยิ่งต่อการกำหนดขนาดของโมเมนต์แม่เหล็กสปินและออร์บิทัลในออกไซด์โลหะทรานซิชันระดับนาโน และเมื่อโครงสร้างผลึกถูกบีบอัดปริมาตรลงถึง $80\\%$ โมเมนต์สปินจะยุบตัวลงกลายเป็นศูนย์ ซึ่งเป็นการเปลี่ยนสถานะทางแม่เหล็กที่สำคัญในฟิสิกส์สสารควบแน่น
\\end{researchbox}'''
    },
    {
        'num': 7,
        'file': 'Chapter07_Physical_Fabrication_Thin_Films.docx',
        'title_th': 'การประดิษฐ์เชิงกายภาพและการเคลือบฟิล์มบาง',
        'title_en': 'Physical Fabrication and Thin Film Sputtering',
        'subtitle': 'ระบบสุญญากาศสูง การระเหยความร้อน การสปัตเตอริงด้วยสนามแม่เหล็ก DC/RF และการควบคุมพลาสมา',
        'research': '''\\begin{researchbox}[การประยุกต์ใช้ในงานวิจัยของผู้แต่ง: การเคลือบฟิล์มบาง Ni₃FeN ด้วย Reactive Gas Timing RF Sputtering]
ในการศึกษาวิจัยของ \\textbf{Techitdheera, Thassana, Pecharapa, \\& Nukaew (2010)} เรื่อง \\textit{Growth and characterization of $\\text{Ni}_3\\text{FeN}$ thin films by reactive gas timing RF magnetron sputtering} ได้ประดิษฐ์ฟิล์มบางไนไตรด์แม่เหล็กบนซับสเตรต Si(100) และกระจก ที่อุณหภูมิห้อง โดยควบคุมอัตราการไหลของก๊าซไนโตรเจนและอาร์กอนแบบเป็นจังหวะเวลา (Gas Timing) ผลการวิเคราะห์โครงสร้างพบการจัดเรียงตัวของผลึก fcc ในระนาบเด่น $(200)$ อย่างชัดเจน ซึ่งเป็นตัวอย่างเชิงประจักษ์ของการปรับปรุงคุณภาพฟิล์มบางระดับนาโนโดยไม่ต้องอบด้วยความร้อนสูง
\\end{researchbox}'''
    },
    {
        'num': 8,
        'file': 'Chapter08_Bottom_Up_Synthesis.docx',
        'title_th': 'การสังเคราะห์แบบล่างขึ้นบนและเคมีเชิงฟิสิกส์',
        'title_en': 'Bottom-Up Chemical Synthesis and Self-Assembly',
        'subtitle': 'ทฤษฎีนิวเคลียส การเจริญของผลึก กระบวนการโซล--เจล ไฮโดรเทอร์มอล และการประกอบตัวเองระดับโมเลกุล',
        'research': ''
    },
    {
        'num': 9,
        'file': 'Chapter09_XRay_Diffraction.docx',
        'title_th': 'การเลี้ยวเบนรังสีเอกซ์และการวิเคราะห์โครงสร้างผลึก',
        'title_en': 'X-Ray Diffraction and Crystallography',
        'subtitle': 'กฎของแบรกก์ สเปกตรัม XRD ดัชนีมิลเลอร์ (hkl) สมการเชอร์เรอร์ และการคำนวณขนาดผลึกระดับนาโน',
        'research': ''
    },
    {
        'num': 10,
        'file': 'Chapter10_Microscopy_Image_Analysis.docx',
        'title_th': 'กล้องจุลทรรศน์อิเล็กตรอนและหัววัดระดับนาโน',
        'title_en': 'Electron and Scanning Probe Microscopy',
        'subtitle': 'หลักการทางฟิสิกส์ของ SEM TEM AFM STM และการวิเคราะห์ภาพดิจิทัลระดับอะตอม',
        'research': ''
    },
    {
        'num': 11,
        'file': 'Chapter11_Energy_Photocatalysis.docx',
        'title_th': 'การประยุกต์ใช้ด้านพลังงานและการเร่งปฏิกิริยาด้วยแสง',
        'title_en': 'Energy Applications and Photocatalysis',
        'subtitle': 'เซลล์แสงอาทิตย์สีย้อมไวแสง (DSSC) การสังเคราะห์แสงประดิษฐ์ การสลายสารมลพิษด้วย TiO₂ และแบตเตอรี่นาโน',
        'research': ''
    },
    {
        'num': 12,
        'file': 'Chapter12_Nanosensors_Agriculture_Environment.docx',
        'title_th': 'เซนเซอร์นาโน การเกษตรอัจฉริยะและสิ่งแวดล้อม',
        'title_en': 'Nanosensors, Smart Agriculture, and Environment',
        'subtitle': 'เซนเซอร์เคมีไฟฟ้าและแสง การตรวจวัดไอออนในดิน การส่งมอบธาตุอาหารพืชระดับนาโน และบริบทภาคตะวันออก',
        'research': '''\\begin{researchbox}[การประยุกต์ใช้นาโนเทคโนโลยีในการเกษตรแปลงจริง: งานวิจัยผู้แต่งเรื่อง Sweet Chilli]
การวิจัยของ \\textbf{Thassana et al. (2018)} เป็นกรณีศึกษาประจักษ์ของการประยุกต์ใช้อนุภาคนาโนในการเกษตร โดยศึกษาผลของอนุภาคนาโนซิงค์ออกไซด์ ($\\text{ZnO NPs}$) ที่เตรียมด้วยการแขวนลอยในน้ำ ฉีดพ่นทางใบแก่ต้นกล้าพริกหวาน (Sweet Chilli) พบว่าอนุภาคนาโนสามารถซึมผ่านปากใบ (Stomatal Uptake) ได้อย่างมีประสิทธิภาพ เหนี่ยวนำให้เกิดการกระตุ้นฮอร์โมนอ็อกซินและเอนไซม์ต้านอนุมูลอิสระ ส่งผลให้อัตราการรอดชีวิตและความแข็งแรงของต้นกล้าสูงขึ้นอย่างมีนัยสำคัญทางสถิติ ($p < 0.05$) เมื่อเทียบกับกลุ่มควบคุม
\\end{researchbox}'''
    },
    {
        'num': 13,
        'file': 'Chapter13_Nanosafety_Ethics.docx',
        'title_th': 'ความปลอดภัย จริยธรรม และการประเมินความเสี่ยงทางนาโนเทคโนโลยี',
        'title_en': 'Nanosafety, Nanotoxicity, Risk Assessment, and Ethics',
        'subtitle': 'พิษวิทยานาโน เส้นทางการรับสัมผัส มาตรฐานความปลอดภัยห้องปฏิบัติการ การประเมินวัฏจักรชีวิต และจริยธรรม',
        'research': ''
    }
]

def clean_latex(tex_str, ch_meta):
    num = ch_meta['num']
    cname = f'chapter_{num:02d}'
    
    # 1. Update media paths from media/imageX.png to images/chapter_XX/media/imageX.png
    tex_str = re.sub(r'\{media/(image\d+\.[a-zA-Z0-9]+)\}', f'{{images/{cname}/media/\\1}}', tex_str)
    tex_str = re.sub(r'\{/Users/[^}]+/images/chapter_\d+/media/(image\d+\.[a-zA-Z0-9]+)\}', f'{{images/{cname}/media/\\1}}', tex_str)
    
    # 2. Adjust figure widths to fit B5 width (maximum 0.85\textwidth or \textwidth)
    tex_str = re.sub(r'width=[\d\.]+in,height=[\d\.]+in', r'width=0.88\\textwidth', tex_str)
    tex_str = re.sub(r'width=[\d\.]+in', r'width=0.88\\textwidth', tex_str)
    
    # 3. Clean up the top metadata header (before keyconcept or section 1)
    # Remove "เอกสารประกอบการเรียนการสอน ... คณะวิทยาศาสตร์และเทคโนโลยี ... มหาวิทยาลัยราชภัฏรำไพพรรณี"
    tex_str = re.sub(r'เอกสารประกอบการเรียนการสอน.*?มหาวิทยาลัยราชภัฏรำไพพรรณี', '', tex_str, flags=re.S)
    
    # 4. Remove the opening figure if it was at the very top, or style it nicely
    # Replace \subsection{แนวคิดหลักของบท} with keyconcept box
    def repl_keyconcept(match):
        content = match.group(1).strip()
        return f'\\begin{{keyconcept}}[แนวคิดหลักประจำบทที่ {num}: {ch_meta["title_th"]}]\n{content}\n\\end{{keyconcept}}\n'
    
    tex_str = re.sub(
        r'\\subsection\{แนวคิดหลักของบท\}(?:\\label\{[^}]*\})?\s*(.*?)(?=\\section|\Z)',
        repl_keyconcept,
        tex_str,
        flags=re.S
    )
    
    # 5. Convert Worked Examples (\subsection{ตัวอย่าง ...} or \subsubsection{ตัวอย่าง ...}) into \begin{worked}
    def repl_worked(match):
        title = match.group(1).strip()
        body = match.group(2).strip()
        # If there's a figure inside the worked box, convert \begin{figure} to \begin{center} and \caption to \captionof{figure}
        # to avoid "Not in outer par mode" LaTeX error
        body = re.sub(r'\\begin\{figure\}(?:\[[^\]]*\])?', r'\\begin{center}', body)
        body = re.sub(r'\\end\{figure\}', r'\\end{center}', body)
        body = re.sub(r'\\caption\{([^}]*)\}', r'\\captionof{figure}{\1}', body)
        return f'\\begin{{worked}}[{title}]\n{body}\n\\end{{worked}}\n'
    
    # Match examples until next section/subsection
    tex_str = re.sub(
        r'\\(?:sub)*section\{(ตัวอย่าง\s*[\d\.]+[^\}]*)\}(?:\\label\{[^}]*\})?\s*(.*?)(?=\\(?:sub)*section|\Z)',
        repl_worked,
        tex_str,
        flags=re.S
    )

    # Convert remaining figures inside any tcolorbox if any
    # Replace unicode super/subscripts with proper math notation
    unicode_math_replacements = [
        ('10⁻⁹', '$10^{-9}$'),
        ('10⁻¹²', '$10^{-12}$'),
        ('10⁻²', '$10^{-2}$'),
        ('10⁻¹', '$10^{-1}$'),
        ('10⁻³', '$10^{-3}$'),
        ('10⁻⁶', '$10^{-6}$'),
        ('10⁻⁸', '$10^{-8}$'),
        ('10⁻¹⁰', '$10^{-10}$'),
        ('10⁻⁷', '$10^{-7}$'),
        ('10³', '$10^3$'),
        ('10⁴', '$10^4$'),
        ('10⁵', '$10^5$'),
        ('10⁶', '$10^6$'),
        ('10⁷', '$10^7$'),
        ('10⁸', '$10^8$'),
        ('10⁹', '$10^9$'),
        ('10¹⁸', '$10^{18}$'),
        ('10²³', '$10^{23}$'),
        ('nm⁻¹', '$\\text{nm}^{-1}$'),
        ('m⁻¹', '$\\text{m}^{-1}$'),
        ('cm⁻¹', '$\\text{cm}^{-1}$'),
        ('s⁻¹', '$\\text{s}^{-1}$'),
        ('m²', '$\\text{m}^2$'),
        ('cm²', '$\\text{cm}^2$'),
        ('nm²', '$\\text{nm}^2$'),
        ('m³', '$\\text{m}^3$'),
        ('cm³', '$\\text{cm}^3$'),
        ('nm³', '$\\text{nm}^3$'),
        ('sp²', '$sp^2$'),
        ('sp³', '$sp^3$'),
        ('C₆₀', '$\\text{C}_{60}$'),
        ('Fe₃O₄', '$\\text{Fe}_3\\text{O}_4$'),
        ('TiO₂', '$\\text{TiO}_2$'),
        ('Ni₃FeN', '$\\text{Ni}_3\\text{FeN}$'),
        ('Ar⁺', '$\\text{Ar}^+$'),
        ('Zn²⁺', '$\\text{Zn}^{2+}$'),
        ('O²⁻', '$\\text{O}^{2-}$')
    ]
    for orig, repl in unicode_math_replacements:
        tex_str = tex_str.replace(orig, repl)
    
    # 6. Convert code listings:
    # If there are \begin{verbatim} ... \end{verbatim} containing python code
    tex_str = re.sub(r'\\begin\{verbatim\}', r'\\begin{lstlisting}[language=Python]', tex_str)
    tex_str = re.sub(r'\\end\{verbatim\}', r'\\end{lstlisting}', tex_str)
    
    # 7. Add index tags for core terms
    index_replacements = [
        ('อัตราส่วนพื้นที่ผิวต่อปริมาตร', 'อัตราส่วนพื้นที่ผิวต่อปริมาตร\\index{อัตราส่วนพื้นที่ผิวต่อปริมาตร (S/V Ratio)}\\index{Surface-to-Volume Ratio}'),
        ('การกักขังเชิงควอนตัม', 'การกักขังเชิงควอนตัม\\index{การกักขังเชิงควอนตัม (Quantum Confinement)}\\index{Quantum Confinement}'),
        ('จุดควอนตัม', 'จุดควอนตัม\\index{จุดควอนตัม (Quantum Dots)}\\index{Quantum Dot}'),
        ('ท่อนาโนคาร์บอน', 'ท่อนาโนคาร์บอน\\index{ท่อนาโนคาร์บอน (Carbon Nanotubes)}\\index{Carbon Nanotubes}'),
        ('กราฟีน', 'กราฟีน\\index{กราฟีน (Graphene)}\\index{Graphene}'),
        ('การสปัตเตอริง', 'การสปัตเตอริง\\index{การสปัตเตอริง (Sputtering)}\\index{Sputtering}'),
        ('การเลี้ยวเบนรังสีเอกซ์', 'การเลี้ยวเบนรังสีเอกซ์\\index{การเลี้ยวเบนรังสีเอกซ์ (X-Ray Diffraction)}\\index{X-Ray Diffraction (XRD)}'),
        ('สมการเชอร์เรอร์', 'สมการเชอร์เรอร์\\index{สมการเชอร์เรอร์ (Scherrer Equation)}\\index{Scherrer Equation}'),
        ('กฎของแบรกก์', 'กฎของแบรกก์\\index{กฎของแบรกก์ (Bragg\'s Law)}\\index{Bragg\'s Law}'),
        ('พลาสมอนิกส์', 'พลาสมอนิกส์\\index{พลาสมอนิกส์ (Plasmonics)}\\index{Plasmonics}'),
        ('ซูเปอร์พาราแมกเนติก', 'ซูเปอร์พาราแมกเนติก\\index{ซูเปอร์พาราแมกเนติก (Superparamagnetism)}\\index{Superparamagnetism}'),
        ('ปรากฏการณ์ใบบัว', 'ปรากฏการณ์ใบบัว\\index{ปรากฏการณ์ใบบัว (Lotus Effect)}\\index{Lotus Effect}'),
        ('กล้องจุลทรรศน์อิเล็กตรอน', 'กล้องจุลทรรศน์อิเล็กตรอน\\index{กล้องจุลทรรศน์อิเล็กตรอน (Electron Microscopy)}\\index{Electron Microscopy}'),
        ('กล้องจุลทรรศน์แรงอะตอม', 'กล้องจุลทรรศน์แรงอะตอม\\index{กล้องจุลทรรศน์แรงอะตอม (AFM)}\\index{Atomic Force Microscopy (AFM)}')
    ]
    
    for term, indexed in index_replacements:
        # replace first 2 occurrences only to avoid flooding
        tex_str = tex_str.replace(term, indexed, 1)

    # 8. Append Author Research Integration Box if defined
    if ch_meta['research']:
        # Insert before exercises or summary if found, else at end
        if '\\section{แบบฝึกหัดท้ายบท' in tex_str:
            tex_str = tex_str.replace('\\section{แบบฝึกหัดท้ายบท', ch_meta['research'] + '\n\n\\section{แบบฝึกหัดท้ายบท', 1)
        elif '\\section{เอกสารอ้างอิง' in tex_str:
            tex_str = tex_str.replace('\\section{เอกสารอ้างอิง', ch_meta['research'] + '\n\n\\section{เอกสารอ้างอิง', 1)
        else:
            tex_str += '\n\n' + ch_meta['research'] + '\n'

    # 9. Format Chapter Opener
    header = f'''% =======================================================================
% บทที่ {num}: {ch_meta['title_th']} ({ch_meta['title_en']})
% =======================================================================
\\chapter{{{ch_meta['title_th']}}}
\\label{{ch:{cname}}}

\\begin{{flushleft}}
\\displayfont\\large\\color{{nanoTeal!90!black}}\\textbf{{{ch_meta['title_en']}}}\\\\
\\displayfont\\small\\color{{nanoSlate!80}}{ch_meta['subtitle']}
\\end{{flushleft}}
\\vspace{{6pt}}
'''
    return header + '\n' + tex_str.strip() + '\n'

def process_all():
    for meta in CHAPTER_METADATA:
        num = meta['num']
        cname = f'chapter_{num:02d}'
        docx_file = os.path.join(BASE_DIR, meta['file'])
        tex_file = os.path.join(CH_DIR, f'{cname}.tex')
        media_dir = os.path.join(IMG_DIR, cname)
        os.makedirs(media_dir, exist_ok=True)
        
        print(f'Converting Chapter {num:02d}: {meta["title_th"]}...')
        cmd = [
            'pandoc',
            docx_file,
            f'--extract-media={media_dir}',
            '-f', 'docx',
            '-t', 'latex'
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)
        raw_tex = res.stdout
        
        cleaned_tex = clean_latex(raw_tex, meta)
        with open(tex_file, 'w', encoding='utf-8') as f:
            f.write(cleaned_tex)
        print(f' -> Saved {tex_file} ({len(cleaned_tex):,} bytes)')

if __name__ == '__main__':
    process_all()
