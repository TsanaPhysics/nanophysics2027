#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generates the complete OBE Course Specification (มคอ.3) webpage for
4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology)
strictly based on:
  - Content: /Users/chewathassana/Downloads/nanophysics2027/มคอ 3 นาโนเทคโน.docx
  - Template/Layout: /Users/chewathassana/Downloads/nanophysics2027/deepseek_html_20261103_c76aea.html
"""

from pathlib import Path

HTML_CONTENT = r"""<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>มคอ.3 (OBE) รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ | มหาวิทยาลัยราชภัฏรำไพพรรณี</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Sarabun:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root {
      --navy: #0f2a4a;
      --navy-2: #183b66;
      --teal: #0e7c7b;
      --teal-soft: #e6f4f3;
      --gold: #d9a441;
      --gold-soft: #fdf6e4;
      --bg: #f4f7fb;
      --card: #ffffff;
      --text: #1e293b;
      --muted: #5b6778;
      --border: #dce4ee;
      --success: #15803d;
      --info: #1d4ed8;
      --purple: #6d28d9;
      --amber: #b45309;
      --shadow: 0 10px 28px rgba(15, 42, 74, 0.08);
      --radius: 14px;
    }

    * { box-sizing: border-box; }

    html { scroll-behavior: smooth; }

    body {
      margin: 0;
      font-family: 'Sarabun', -apple-system, BlinkMacSystemFont, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.68;
      font-size: 16px;
    }

    .app-layout {
      display: grid;
      grid-template-columns: 290px 1fr;
      min-height: 100vh;
    }

    /* Sidebar Navigation */
    .sidebar {
      background: linear-gradient(180deg, var(--navy) 0%, #0a1d35 100%);
      color: #fff;
      padding: 24px 18px;
      position: sticky;
      top: 0;
      height: 100vh;
      overflow-y: auto;
      border-right: 1px solid rgba(255,255,255,0.08);
    }

    .brand-box {
      padding: 14px 14px 18px;
      border-bottom: 1px solid rgba(255,255,255,0.14);
      margin-bottom: 16px;
    }

    .brand-pill {
      display: inline-block;
      background: rgba(217, 164, 65, 0.22);
      color: #ffd98a;
      border: 1px solid rgba(217, 164, 65, 0.45);
      padding: 3px 10px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.4px;
      margin-bottom: 8px;
    }

    .brand-title {
      font-size: 17px;
      font-weight: 800;
      line-height: 1.35;
      margin: 0 0 4px;
    }

    .brand-sub {
      font-size: 12.5px;
      color: #cbd5e1;
      margin: 0;
    }

    .nav-list {
      list-style: none;
      padding: 0;
      margin: 0;
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .nav-list a {
      display: flex;
      align-items: center;
      gap: 10px;
      color: #dbe7f5;
      text-decoration: none;
      padding: 9px 12px;
      border-radius: 10px;
      font-size: 13.8px;
      font-weight: 500;
      transition: all 0.2s ease;
    }

    .nav-list a:hover,
    .nav-list a.active {
      background: rgba(255, 255, 255, 0.13);
      color: #ffffff;
      transform: translateX(3px);
    }

    .nav-num {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 24px;
      height: 24px;
      border-radius: 7px;
      background: rgba(255,255,255,0.12);
      color: #ffd98a;
      font-size: 12px;
      font-weight: 700;
      flex-shrink: 0;
    }

    .sidebar-actions {
      margin-top: 18px;
      padding-top: 14px;
      border-top: 1px solid rgba(255,255,255,0.14);
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .btn-print {
      width: 100%;
      border: none;
      background: linear-gradient(135deg, var(--gold) 0%, #c58b24 100%);
      color: #0f2a4a;
      font-family: inherit;
      font-weight: 800;
      font-size: 14px;
      padding: 10px 14px;
      border-radius: 10px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      text-decoration: none;
      box-shadow: 0 4px 12px rgba(217, 164, 65, 0.35);
      transition: transform 0.15s ease, filter 0.15s ease;
    }

    .btn-print:hover {
      transform: translateY(-1px);
      filter: brightness(1.04);
    }

    .btn-portal {
      width: 100%;
      background: rgba(14, 124, 123, 0.3);
      border: 1px solid rgba(94, 234, 212, 0.45);
      color: #99f6e4;
      font-family: inherit;
      font-weight: 700;
      font-size: 13.5px;
      padding: 9px 12px;
      border-radius: 10px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      text-decoration: none;
      transition: all 0.2s ease;
    }

    .btn-portal:hover {
      background: rgba(14, 124, 123, 0.55);
      color: #ffffff;
    }

    /* Main Content */
    .main-content {
      padding: 32px 38px 64px;
      max-width: 1220px;
      width: 100%;
      margin: 0 auto;
    }

    /* Hero Header */
    .hero {
      background: linear-gradient(135deg, var(--navy) 0%, var(--navy-2) 60%, var(--teal) 100%);
      color: #fff;
      border-radius: 18px;
      padding: 30px 34px;
      box-shadow: var(--shadow);
      position: relative;
      overflow: hidden;
      margin-bottom: 26px;
    }

    .hero::after {
      content: "";
      position: absolute;
      right: -60px;
      top: -60px;
      width: 240px;
      height: 240px;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(217,164,65,0.28) 0%, rgba(217,164,65,0) 70%);
      pointer-events: none;
    }

    .hero-top {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin-bottom: 12px;
    }

    .hero-badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: rgba(255,255,255,0.14);
      border: 1px solid rgba(255,255,255,0.24);
      padding: 5px 14px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 700;
      color: #ffe29a;
    }

    .hero h1 {
      font-size: 27px;
      font-weight: 800;
      margin: 4px 0 6px;
      letter-spacing: 0.2px;
    }

    .hero h2 {
      font-size: 18px;
      font-weight: 500;
      color: #dbeafe;
      margin: 0 0 18px;
    }

    .hero-meta-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 12px;
      margin-top: 14px;
    }

    .hero-meta-item {
      background: rgba(255,255,255,0.1);
      border: 1px solid rgba(255,255,255,0.16);
      padding: 11px 14px;
      border-radius: 12px;
      backdrop-filter: blur(6px);
    }

    .hero-meta-label {
      font-size: 12px;
      color: #cbd5e1;
      display: block;
    }

    .hero-meta-value {
      font-size: 14.5px;
      font-weight: 700;
      color: #ffffff;
    }

    /* Section Card */
    .section {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 26px 28px;
      margin-bottom: 24px;
      box-shadow: var(--shadow);
    }

    .section-header {
      display: flex;
      align-items: center;
      gap: 12px;
      border-bottom: 2px solid #edf2f7;
      padding-bottom: 12px;
      margin-bottom: 20px;
    }

    .section-no {
      background: linear-gradient(135deg, var(--navy) 0%, var(--teal) 100%);
      color: #fff;
      font-weight: 800;
      font-size: 14px;
      padding: 6px 12px;
      border-radius: 9px;
      letter-spacing: 0.3px;
      flex-shrink: 0;
    }

    .section-title {
      font-size: 20px;
      font-weight: 800;
      color: var(--navy);
      margin: 0;
    }

    .sub-title {
      font-size: 16.5px;
      font-weight: 700;
      color: var(--navy-2);
      margin: 22px 0 10px;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .sub-title::before {
      content: "";
      display: inline-block;
      width: 6px;
      height: 18px;
      border-radius: 3px;
      background: var(--teal);
    }

    /* Info Grid */
    .info-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 14px;
    }

    .info-card {
      background: #f8fafc;
      border: 1px solid var(--border);
      border-left: 4px solid var(--navy);
      border-radius: 10px;
      padding: 12px 15px;
    }

    .info-card.teal { border-left-color: var(--teal); }
    .info-card.gold { border-left-color: var(--gold); }

    .info-label {
      font-size: 12.5px;
      font-weight: 700;
      color: var(--muted);
      text-transform: uppercase;
      letter-spacing: 0.3px;
      margin-bottom: 3px;
    }

    .info-value {
      font-size: 15px;
      font-weight: 700;
      color: var(--text);
    }

    .info-sub {
      font-size: 13.5px;
      color: var(--muted);
      margin-top: 2px;
    }

    /* Checkboxes List for Official Form Representation */
    .chk-grid {
      display: flex;
      flex-wrap: wrap;
      gap: 8px 16px;
      margin-top: 6px;
      font-size: 13.8px;
    }

    .chk-item {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      color: var(--muted);
    }

    .chk-item.checked {
      color: var(--navy);
      font-weight: 700;
      background: var(--teal-soft);
      padding: 2px 9px;
      border-radius: 999px;
      border: 1px solid #99f6e4;
    }

    /* Objectives List */
    .obj-list {
      list-style: none;
      padding: 0;
      margin: 0;
      display: grid;
      gap: 10px;
    }

    .obj-list li {
      display: flex;
      gap: 12px;
      align-items: flex-start;
      background: #f8fafc;
      border: 1px solid var(--border);
      padding: 12px 16px;
      border-radius: 11px;
    }

    .obj-num {
      background: var(--teal);
      color: #fff;
      font-weight: 800;
      font-size: 13px;
      width: 28px;
      height: 28px;
      border-radius: 50%;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      margin-top: 2px;
    }

    /* Tables */
    .table-wrap {
      overflow-x: auto;
      border: 1px solid var(--border);
      border-radius: 12px;
      margin-top: 10px;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      background: #fff;
      font-size: 14.5px;
    }

    thead th {
      background: var(--navy);
      color: #ffffff;
      font-weight: 700;
      text-align: left;
      padding: 12px 14px;
      border-bottom: 2px solid var(--gold);
      vertical-align: middle;
    }

    thead th.center,
    tbody td.center {
      text-align: center;
    }

    tbody td {
      padding: 12px 14px;
      border-bottom: 1px solid var(--border);
      vertical-align: top;
    }

    tbody tr:last-child td { border-bottom: none; }
    tbody tr:nth-child(even) { background: #f9fbfd; }
    tbody tr.total-row {
      background: var(--gold-soft);
      font-weight: 800;
      color: var(--navy);
    }

    /* Badges & Tags */
    .tag {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 999px;
      font-size: 12.5px;
      font-weight: 700;
      margin: 2px 3px 2px 0;
      white-space: nowrap;
    }

    .tag-clo1 { background: #dbeafe; color: #1e40af; border: 1px solid #bfdbfe; }
    .tag-clo2 { background: #dcfce7; color: #166534; border: 1px solid #bbf7d0; }
    .tag-clo3 { background: #f3e8ff; color: #6b21a8; border: 1px solid #e9d5ff; }
    .tag-clo4 { background: #fef3c7; color: #92400e; border: 1px solid #fde68a; }
    .tag-plo  { background: #e2e8f0; color: #0f172a; }
    .tag-tax  { background: var(--teal-soft); color: var(--teal); border: 1px solid #b5e2e1; }
    .tag-peo  { background: #fef3c7; color: #92400e; border: 1px solid #fde68a; }
    .tag-ylo  { background: #ede9fe; color: #5b21b6; border: 1px solid #ddd6fe; }

    .dot-primary {
      color: var(--navy);
      font-size: 18px;
      font-weight: 900;
    }

    .dot-secondary {
      color: var(--teal);
      font-size: 18px;
      font-weight: 900;
    }

    /* Description Dual Box */
    .desc-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
    }

    .desc-box {
      padding: 18px 20px;
      border-radius: 12px;
      border: 1px solid var(--border);
      background: #f8fafc;
    }

    .desc-box.en {
      background: #fcfdff;
      border-left: 4px solid var(--gold);
    }

    .desc-box.th {
      border-left: 4px solid var(--teal);
    }

    .desc-box h4 {
      margin: 0 0 8px;
      font-size: 15px;
      color: var(--navy);
    }

    .desc-box p {
      margin: 0;
      text-align: justify;
      font-size: 14.5px;
    }

    /* Interactive Weekly Plan Controls */
    .week-toolbar {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin-bottom: 14px;
    }

    .filter-group {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }

    .btn-chip {
      border: 1px solid var(--border);
      background: #fff;
      color: var(--text);
      padding: 6px 12px;
      border-radius: 999px;
      font-family: inherit;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.15s ease;
    }

    .btn-chip:hover,
    .btn-chip.active {
      background: var(--navy);
      color: #fff;
      border-color: var(--navy);
    }

    .week-card {
      border: 1px solid var(--border);
      border-radius: 12px;
      background: #fff;
      margin-bottom: 10px;
      overflow: hidden;
      transition: box-shadow 0.2s ease;
    }

    .week-card:hover {
      box-shadow: 0 4px 14px rgba(15, 42, 74, 0.07);
    }

    .week-summary {
      display: grid;
      grid-template-columns: 95px 1fr auto;
      align-items: center;
      gap: 14px;
      padding: 13px 16px;
      cursor: pointer;
      background: #f8fafc;
      user-select: none;
      list-style: none;
    }

    .week-summary::-webkit-details-marker { display: none; }

    .week-pill {
      background: var(--navy);
      color: #fff;
      font-weight: 800;
      font-size: 13px;
      padding: 5px 10px;
      border-radius: 8px;
      text-align: center;
    }

    .week-card.exam .week-pill {
      background: #b45309;
    }

    .week-title-main {
      font-weight: 700;
      color: var(--navy);
      font-size: 15.5px;
    }

    .week-meta-right {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      justify-content: flex-end;
    }

    .week-hours {
      font-size: 12.5px;
      font-weight: 700;
      color: var(--teal);
      background: var(--teal-soft);
      padding: 3px 9px;
      border-radius: 999px;
    }

    .week-body {
      padding: 14px 18px 16px;
      border-top: 1px solid var(--border);
      display: grid;
      grid-template-columns: 1.4fr 1fr;
      gap: 16px;
      font-size: 14.3px;
    }

    .week-body ul {
      margin: 6px 0 0;
      padding-left: 18px;
    }

    .week-lab-box {
      background: #f0fdfa;
      border: 1px solid #ccfbf1;
      border-left: 4px solid var(--teal);
      padding: 10px 14px;
      border-radius: 9px;
      margin-top: 8px;
    }

    .week-links-bar {
      margin-top: 12px;
      padding-top: 10px;
      border-top: 1px dashed var(--border);
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    .btn-week-link {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 5px 12px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 700;
      text-decoration: none;
      transition: all 0.15s ease;
    }

    .btn-week-link.primary {
      background: var(--navy);
      color: #ffffff;
    }

    .btn-week-link.primary:hover {
      background: var(--teal);
    }

    .btn-week-link.sim {
      background: var(--teal-soft);
      color: var(--teal);
      border: 1px solid #99f6e4;
    }

    .btn-week-link.sim:hover {
      background: var(--teal);
      color: #ffffff;
    }

    .btn-week-link.gold {
      background: var(--gold-soft);
      color: #92400e;
      border: 1px solid #fde68a;
    }

    .btn-week-link.gold:hover {
      background: var(--gold);
      color: var(--navy);
    }

    /* Callout Alert */
    .callout {
      background: var(--gold-soft);
      border: 1px solid #f3d999;
      border-left: 5px solid var(--gold);
      padding: 14px 18px;
      border-radius: 11px;
      margin-top: 14px;
      font-size: 14.5px;
    }

    /* Resource Launch Cards */
    .sim-hub-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 12px;
      margin: 14px 0 6px;
    }

    .sim-hub-card {
      background: linear-gradient(135deg, #f8fafc 0%, #f0fdfa 100%);
      border: 1px solid #99f6e4;
      border-left: 4px solid var(--teal);
      border-radius: 11px;
      padding: 12px 14px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 8px;
    }

    .sim-hub-card h5 {
      margin: 0;
      font-size: 14.5px;
      color: var(--navy);
    }

    .sim-hub-card p {
      margin: 0;
      font-size: 13px;
      color: var(--muted);
    }

    /* Signature Section */
    .sig-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 24px;
      margin-top: 16px;
    }

    .sig-box {
      border: 1px dashed var(--border);
      background: #f8fafc;
      border-radius: 12px;
      padding: 24px 20px;
      text-align: center;
    }

    .sig-line {
      margin: 28px auto 8px;
      border-bottom: 1px dotted #64748b;
      max-width: 280px;
    }

    /* Responsive */
    @media (max-width: 980px) {
      .app-layout { grid-template-columns: 1fr; }
      .sidebar {
        position: relative;
        height: auto;
      }
      .main-content { padding: 20px 16px 48px; }
      .desc-grid, .week-body, .sig-grid { grid-template-columns: 1fr; }
      .week-summary { grid-template-columns: 80px 1fr; }
      .week-meta-right { grid-column: 1 / -1; justify-content: flex-start; }
    }

    /* Print Styles */
    @media print {
      body { background: #fff; font-size: 12.5pt; }
      .app-layout { display: block; }
      .sidebar, .week-toolbar, .week-links-bar, .no-print { display: none !important; }
      .main-content { max-width: 100%; padding: 0; }
      .hero {
        background: #0f2a4a !important;
        -webkit-print-color-adjust: exact;
        print-color-adjust: exact;
        margin-bottom: 16px;
      }
      .section {
        box-shadow: none;
        border: 1px solid #cbd5e1;
        break-inside: avoid;
        margin-bottom: 16px;
      }
      details.week-card { break-inside: avoid; }
    }
  </style>
</head>
<body>

<div class="app-layout">
  <!-- SIDEBAR -->
  <aside class="sidebar">
    <div class="brand-box">
      <span class="brand-pill">OBE SYLLABUS • มคอ.3</span>
      <h2 class="brand-title">4014971 นาโนเทคโนโลยีเชิงฟิสิกส์</h2>
      <p class="brand-sub">Physical Nanotechnology • 3(2-2-5)<br>ค.บ. ฟิสิกส์ มรภ.รำไพพรรณี</p>
    </div>

    <ul class="nav-list" id="toc">
      <li><a href="#overview" class="active"><span class="nav-num">★</span> ภาพรวมรายวิชา</a></li>
      <li><a href="#course-info"><span class="nav-num">1</span> หมวดที่ 1 ข้อมูลทั่วไป</a></li>
      <li><a href="#objectives"><span class="nav-num">2</span> หมวดที่ 2 จุดมุ่งหมาย & CLOs</a></li>
      <li><a href="#backward-design"><span class="nav-num">2.2</span> ความเชื่อมโยง PEO / PLO / YLO</a></li>
      <li><a href="#mapping"><span class="nav-num">2.4</span> แผนที่กระจายความรับผิดชอบ</a></li>
      <li><a href="#structure"><span class="nav-num">3</span> หมวดที่ 3 คำอธิบาย & ชั่วโมง</a></li>
      <li><a href="#alignment"><span class="nav-num">4</span> หมวดที่ 4 การพัฒนาผลการเรียนรู้</a></li>
      <li><a href="#weekly"><span class="nav-num">5.1</span> แผนการสอน 15 สัปดาห์</a></li>
      <li><a href="#assessment"><span class="nav-num">5.2</span> แผนการประเมินผล & เกรด</a></li>
      <li><a href="#rubric"><span class="nav-num">5.4</span> เกณฑ์รูบริกส์ (CLO 3)</a></li>
      <li><a href="#resources"><span class="nav-num">6</span> หมวดที่ 6 ทรัพยากรการเรียนรู้</a></li>
      <li><a href="#improvement"><span class="nav-num">7</span> หมวดที่ 7 การประเมินและปรับปรุง</a></li>
      <li><a href="#signatures"><span class="nav-num">✓</span> การลงนามรับรอง</a></li>
    </ul>

    <div class="sidebar-actions">
      <button class="btn-print" onclick="expandAllWeeks(true); window.print();">
        🖨️ พิมพ์ / บันทึกเป็น PDF
      </button>
      <a class="btn-portal" href="deepseek_html_20261103_017b86.html">
        ⚡ บทเรียนสัปดาห์ที่ 1 (S/V Lab)
      </a>
      <a class="btn-portal" href="Nanoscale_SV_3D_Simulator_4014971.html">
        🧊 3D Nanoscale S/V Simulator
      </a>
      <a class="btn-portal" href="worksheets/lab_01_sv_ratio.html">
        📄 ใบงานปฏิบัติการที่ 1 + เฉลย
      </a>
      <a class="btn-portal" href="portal_3d.html">
        🌌 เปิด 3D Virtual Lab Portal
      </a>
    </div>
  </aside>

  <!-- MAIN CONTENT -->
  <main class="main-content">

    <!-- HERO -->
    <header class="hero" id="overview">
      <div class="hero-top">
        <span class="hero-badge">🎓 รายละเอียดของรายวิชา (Course Specification: มคอ.3) • รูปแบบ OBE</span>
        <span class="hero-badge">มคอ. ระดับอุดมศึกษา พ.ศ. 2565</span>
      </div>
      <h1>รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์</h1>
      <h2>Physical Nanotechnology • หลักสูตรครุศาสตรบัณฑิต สาขาวิชาฟิสิกส์</h2>
      <p style="margin:0 0 12px; color:#e2e8f0; font-size:14.5px;">
        <strong>ชื่อสถาบันอุดมศึกษา:</strong> มหาวิทยาลัยราชภัฏรำไพพรรณี &nbsp;|&nbsp;
        <strong>วิทยาเขต/คณะ/ภาควิชา:</strong> คณะวิทยาศาสตร์และเทคโนโลยี สาขาวิชาวิทยาศาสตร์ทั่วไป / สาขาวิชาฟิสิกส์
      </p>

      <div class="hero-meta-grid">
        <div class="hero-meta-item">
          <span class="hero-meta-label">จำนวนหน่วยกิต</span>
          <span class="hero-meta-value">3 หน่วยกิต 3(2-2-5)</span>
        </div>
        <div class="hero-meta-item">
          <span class="hero-meta-label">ภาคการศึกษา / ชั้นปีที่เรียน</span>
          <span class="hero-meta-value">ภาคเรียนที่ 2 / 2569 ชั้นปีที่ 4 สาขาวิชาฟิสิกส์ (Sec. 1)</span>
        </div>
        <div class="hero-meta-item">
          <span class="hero-meta-label">สถานที่เรียนและวันเวลา</span>
          <span class="hero-meta-value">อาคาร 9 ห้อง 9202 วันอังคาร 13:30–17:30 น.</span>
        </div>
        <div class="hero-meta-item">
          <span class="hero-meta-label">อาจารย์ผู้รับผิดชอบและผู้สอน</span>
          <span class="hero-meta-value">ผศ.ดร. ชีวะ ทัศนา</span>
        </div>
      </div>
    </header>

    <!-- หมวดที่ 1 -->
    <section class="section" id="course-info">
      <div class="section-header">
        <span class="section-no">หมวดที่ 1</span>
        <h3 class="section-title">ลักษณะและข้อมูลโดยทั่วไปของรายวิชา</h3>
      </div>

      <div class="info-grid">
        <div class="info-card">
          <div class="info-label">1. รหัสและชื่อรายวิชา</div>
          <div class="info-value">รายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์</div>
          <div class="info-sub">Physical Nanotechnology</div>
        </div>

        <div class="info-card teal">
          <div class="info-label">2. จำนวนหน่วยกิต</div>
          <div class="info-value">3 หน่วยกิต &nbsp;|&nbsp; 3(2-2-5)</div>
          <div class="info-sub">บรรยาย 2 ชม. • ปฏิบัติ 2 ชม. • ศึกษาด้วยตนเอง 5 ชม./สัปดาห์</div>
        </div>

        <div class="info-card gold">
          <div class="info-label">3. หลักสูตรและประเภทของรายวิชา</div>
          <div class="info-value">ครุศาสตรบัณฑิต สาขาวิชาฟิสิกส์</div>
          <div class="chk-grid">
            <span class="chk-item">☐ หมวดวิชาศึกษาทั่วไป</span>
            <span class="chk-item checked">☑ หมวดวิชาเฉพาะ</span>
            <span class="chk-item checked">☑ วิชาชีพ</span>
            <span class="chk-item">☐ วิชาแกน</span>
            <span class="chk-item checked">☑ วิชาเอกบังคับ</span>
            <span class="chk-item checked">☑ วิชาเอกเลือก</span>
            <span class="chk-item">☐ หมวดวิชาเลือกเสรี</span>
          </div>
        </div>

        <div class="info-card">
          <div class="info-label">4. อาจารย์ผู้รับผิดชอบรายวิชาและอาจารย์ผู้สอน</div>
          <div class="info-value">ผู้ช่วยศาสตราจารย์ ดร. ชีวะ ทัศนา</div>
          <div class="info-sub">อาจารย์ผู้รับผิดชอบรายวิชา และ อาจารย์ผู้สอน</div>
        </div>

        <div class="info-card teal">
          <div class="info-label">5. ภาคการศึกษา / ชั้นปีที่เรียน</div>
          <div class="info-value">ภาคเรียนที่ 2 / 2569</div>
          <div class="info-sub">ชั้นปีที่ 4 สาขาวิชาฟิสิกส์ (Sec. 1)</div>
        </div>

        <div class="info-card gold">
          <div class="info-label">6. รายวิชาที่ต้องเรียนมาก่อน & 7. เรียนพร้อมกัน</div>
          <div class="info-value">Pre-requisite: ☑ ไม่มี &nbsp;|&nbsp; Co-requisite: ☑ ไม่มี</div>
          <div class="info-sub">ไม่กำหนดรายวิชาบังคับก่อนและรายวิชาเรียนพร้อมกัน</div>
        </div>

        <div class="info-card">
          <div class="info-label">8. สถานที่เรียน</div>
          <div class="info-value">อาคาร 9 ห้อง 9202 ศูนย์วิทยาศาสตร์</div>
          <div class="info-sub">คณะวิทยาศาสตร์และเทคโนโลยี วันอังคาร เวลา 13:30 - 17:30 น.</div>
        </div>

        <div class="info-card teal">
          <div class="info-label">9. วันที่จัดทำรายละเอียดของรายวิชา หรือปรับปรุงครั้งล่าสุด</div>
          <div class="info-value">2 พฤศจิกายน 2569</div>
          <div class="info-sub">ปรับปรุงเพื่อรองรับการจัดการเรียนรู้ตามแนวทาง OBE</div>
        </div>
      </div>
    </section>

    <!-- หมวดที่ 2 -->
    <section class="section" id="objectives">
      <div class="section-header">
        <span class="section-no">หมวดที่ 2</span>
        <h3 class="section-title">จุดมุ่งหมายและผลลัพธ์การเรียนรู้ตามแนวทาง OBE</h3>
      </div>

      <h4 class="sub-title">2.1 จุดมุ่งหมายของรายวิชา (Course Objectives)</h4>
      <ul class="obj-list">
        <li>
          <span class="obj-num">1</span>
          <div>เพื่อให้นักศึกษามีความรู้ความเข้าใจอย่างลึกซึ้งเกี่ยวกับหลักการและทฤษฎีทางฟิสิกส์ในระดับนาโน ผลกระทบเชิงขนาด อัตราส่วนพื้นที่ผิวต่อปริมาตร และปรากฏการณ์การกักขังเชิงควอนตัมที่ส่งผลต่อสมบัติทางแสง ไฟฟ้า แม่เหล็ก ความร้อน และทางกลของวัสดุนาโน</div>
        </li>
        <li>
          <span class="obj-num">2</span>
          <div>เพื่อพัฒนาทักษะปฏิบัติการสังเคราะห์โครงสร้างวัสดุนาโนเบื้องต้น การจำลองกระบวนการเคลือบฟิล์มบางเชิงกายภาพ และการคำนวณวิเคราะห์ลักษณะเฉพาะของวัสดุนาโนด้วยเครื่องมือทางฟิสิกส์และซอฟต์แวร์จำลองเชิงโต้ตอบ 3 มิติ</div>
        </li>
        <li>
          <span class="obj-num">3</span>
          <div>เพื่อส่งเสริมสมรรถนะการเป็นนวัตกรทางการศึกษาฟิสิกส์ที่สามารถบูรณาการองค์ความรู้ด้านนาโนเทคโนโลยีด้านพลังงาน เซนเซอร์ เกษตรกรรม และสิ่งแวดล้อม สู่การออกแบบสื่อนวัตกรรม ชุดทดลองต้นทุนต่ำ หรือแผนจัดกิจกรรมการเรียนรู้สำหรับผู้เรียนระดับมัธยมศึกษา</div>
        </li>
        <li>
          <span class="obj-num">4</span>
          <div>เพื่อปลูกฝังความตระหนักด้านความปลอดภัยทางนาโน (Nanosafety) จริยธรรมทางวิทยาศาสตร์ ความซื่อสัตย์ทางวิชาการ และทักษะการทำงานร่วมกับผู้อื่นอย่างสร้างสรรค์ตามจรรยาบรรณวิชาชีพครู</div>
        </li>
      </ul>

      <h4 class="sub-title" id="backward-design">2.2 ความเชื่อมโยงของผลลัพธ์การเรียนรู้ระดับหลักสูตรสู่รายวิชา (Backward Design Alignment)</h4>
      <p style="margin: 0 0 8px; color: var(--muted); font-size: 14.5px;">
        รายวิชานี้ออกแบบแบบย้อนกลับ (Backward Design) ให้สอดคล้องกับมาตรฐานคุณวุฒิระดับอุดมศึกษา พ.ศ. 2565 วัตถุประสงค์ของหลักสูตร (PEOs) ผลลัพธ์การเรียนรู้กลุ่มวิชาเอก (Phy_PLOs) และผลลัพธ์การเรียนรู้ชั้นปี (YLOs) ดังนี้
      </p>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th style="width: 22%;">องค์ประกอบหลักสูตร</th>
              <th style="width: 14%;" class="center">รหัส</th>
              <th>คำอธิบายผลลัพธ์การเรียนรู้ที่รายวิชานี้ร่วมรับผิดชอบ</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>วัตถุประสงค์ของหลักสูตร (PEOs)</strong></td>
              <td class="center">
                <span class="tag tag-peo">PEO 1</span><br>
                <span class="tag tag-peo">PEO 2</span>
              </td>
              <td>
                <strong>PEO 1:</strong> มีสมรรถนะในการนำทักษะและองค์ความรู้ด้านวิชาชีพครูสาขาฟิสิกส์ไปใช้ในการปฏิบัติการสอนในสถานศึกษาได้อย่างมืออาชีพตามมาตรฐานวิชาชีพที่กำหนด<br>
                <strong>PEO 2:</strong> สามารถแสวงหาและพัฒนาองค์ความรู้อย่างต่อเนื่อง มีความเชี่ยวชาญในการจัดการเรียนรู้อย่างมีคุณภาพ มีคุณธรรม จริยธรรม และจรรยาบรรณวิชาชีพครู
              </td>
            </tr>
            <tr>
              <td rowspan="5"><strong>ผลลัพธ์การเรียนรู้กลุ่มวิชาเอก (Phy_PLOs)</strong></td>
              <td class="center"><span class="tag tag-plo">Phy_PLO 1</span></td>
              <td>บริหารจัดการชั้นเรียนได้ทันสมัย มีความยืดหยุ่นและหลากหลายในการประยุกต์ใช้สื่อ นวัตกรรม และเทคโนโลยีดิจิทัลในการจัดการชั้นเรียนได้อย่างเหมาะสมสำหรับสาขาฟิสิกส์ สามารถผลิตและพัฒนาสื่อการสอนทางฟิสิกส์เพื่อยกระดับการเรียนรู้ของนักเรียนได้</td>
            </tr>
            <tr>
              <td class="center"><span class="tag tag-plo">Phy_PLO 2</span></td>
              <td>เป็นนักนวัตกรการสอนและการวิจัยด้านฟิสิกส์ สามารถออกแบบการสอน การวิจัย การเรียนรู้ และการบูรณาการศาสตร์การสอนด้านฟิสิกส์ได้อย่างเหมาะสมและยืดหยุ่นกับสภาพผู้เรียน ใช้สื่อนวัตกรรมและผลการวิจัยพัฒนากระบวนการสอนให้เกิดผลสัมฤทธิ์อย่างแท้จริง</td>
            </tr>
            <tr>
              <td class="center"><span class="tag tag-plo">Phy_PLO 3</span></td>
              <td>ประยุกต์ใช้ทักษะและกระบวนการทางวิทยาศาสตร์สาขาฟิสิกส์และสาขาที่เกี่ยวข้อง การใช้เครื่องมือและการทดลองทางด้านวิทยาศาสตร์สาขาฟิสิกส์ สามารถซ่อม พัฒนา และผลิตสื่ออุปกรณ์เสริมการเรียนรู้ ตลอดจนแก้ปัญหาและนำปัญหาไปสู่การวิจัยเพื่อพัฒนากระบวนการสอนได้</td>
            </tr>
            <tr>
              <td class="center"><span class="tag tag-plo">Phy_PLO 4</span></td>
              <td>หมั่นพัฒนาตนเองอยู่เสมอ ใฝ่เรียนรู้ทั้งภายในและภายนอกชั้นเรียน ส่งเสริมให้ผู้เรียนมีพฤติกรรมการเรียนรู้ตลอดชีวิต มีทัศนคติที่ดีและถูกต้องต่อชุมชน สังคม และประเทศชาติ</td>
            </tr>
            <tr>
              <td class="center"><span class="tag tag-plo">Phy_PLO 6</span></td>
              <td>ทำงานเป็นทีมได้อย่างมีประสิทธิภาพ เป็นแบบอย่างผู้นำที่ดีและผู้ตามที่ดี ร่วมกิจกรรมในการพัฒนาวิชาชีพ ทำงานด้วยจิตอาสา จิตสาธารณะ และจิตวิญญาณครูวิทยาศาสตร์สาขาฟิสิกส์</td>
            </tr>
            <tr>
              <td><strong>ผลลัพธ์การเรียนรู้ชั้นปี (YLOs)</strong></td>
              <td class="center">
                <span class="tag tag-ylo">YLO 3</span><br>
                <span class="tag tag-ylo">YLO 4</span>
              </td>
              <td>
                <strong>YLO 3:</strong> ประยุกต์ใช้องค์ความรู้วิชาชีพครูและวิชาเอกออกแบบแผนการจัดการเรียนรู้และวิเคราะห์ผู้เรียน<br>
                <strong>YLO 4:</strong> ปฏิบัติหน้าที่ครูฟิสิกส์อย่างมืออาชีพครอบคลุม 17 สมรรถนะตาม PTRU Model
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <h4 class="sub-title" id="clo">2.3 ผลลัพธ์การเรียนรู้ระดับรายวิชา (Course Learning Outcomes: CLOs)</h4>
      <p style="margin: 0 0 8px; color: var(--muted); font-size: 14.5px;">เมื่อสิ้นสุดการเรียนการสอนในรายวิชานี้ นักศึกษาสามารถแสดงผลลัพธ์การเรียนรู้ได้ดังนี้</p>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th style="width: 90px;" class="center">รหัส CLO</th>
              <th>ผลลัพธ์การเรียนรู้ระดับรายวิชา (Course Learning Outcomes)</th>
              <th style="width: 170px;">ระดับพฤติกรรม<br>(Learning Taxonomy)</th>
              <th style="width: 145px;">ความเชื่อมโยงกับ<br>Phy_PLOs</th>
              <th style="width: 175px;">มาตรฐานคุณวุฒิฯ<br>พ.ศ. 2565 (4 ด้าน)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="center"><span class="tag tag-clo1">CLO 1</span></td>
              <td>วิเคราะห์และอธิบายปรากฏการณ์เชิงขนาด อัตราส่วนพื้นที่ผิวต่อปริมาตร การกักขังเชิงควอนตัม และความแตกต่างของสมบัติทางแสง ไฟฟ้า แม่เหล็ก ความร้อน และทางกลของวัสดุนาโนเทียบกับวัสดุมหภาคได้อย่างถูกต้องตามหลักฟิสิกส์</td>
              <td><span class="tag tag-tax">วิเคราะห์ (Analyze: C4)</span></td>
              <td>
                <span class="tag tag-plo">Phy_PLO 2 (●)</span>
                <span class="tag tag-plo">Phy_PLO 3 (○)</span>
              </td>
              <td>1. ด้านความรู้ (1.1, 1.2)</td>
            </tr>
            <tr>
              <td class="center"><span class="tag tag-clo2">CLO 2</span></td>
              <td>ปฏิบัติการสังเคราะห์โครงสร้างนาโนเบื้องต้น จำลองกระบวนการเคลือบฟิล์มบางเชิงกายภาพ และคำนวณวิเคราะห์ข้อมูลลักษณะเฉพาะของวัสดุนาโน (เช่น XRD ตามกฎของแบรกก์และสมการเชอร์เรอร์, UV-Vis Tauc Plot, SEM/AFM) ได้อย่างเป็นระบบ</td>
              <td><span class="tag tag-tax">ประยุกต์ใช้และปฏิบัติ (Apply: C3 / P4)</span></td>
              <td><span class="tag tag-plo">Phy_PLO 3 (●)</span></td>
              <td>2. ด้านทักษะ (2.1, 2.3, 2.7)</td>
            </tr>
            <tr>
              <td class="center"><span class="tag tag-clo3">CLO 3</span></td>
              <td>ออกแบบและสร้างสรรค์สื่อนวัตกรรมการเรียนรู้ ชุดทดลองเสมือนจริง หรือแผนจัดกิจกรรมการเรียนรู้เรื่องนาโนเทคโนโลยีเชิงฟิสิกส์ที่เชื่อมโยงกับการประยุกต์ใช้ด้านพลังงาน เซนเซอร์ เกษตรกรรม และสิ่งแวดล้อมสำหรับผู้เรียนระดับมัธยมศึกษาได้</td>
              <td><span class="tag tag-tax">สร้างสรรค์ (Create: C6 / P5)</span></td>
              <td>
                <span class="tag tag-plo">Phy_PLO 1 (●)</span>
                <span class="tag tag-plo">Phy_PLO 2 (●)</span>
              </td>
              <td>1. ด้านความรู้ (1.3)<br>2. ด้านทักษะ (2.4, 2.5)</td>
            </tr>
            <tr>
              <td class="center"><span class="tag tag-clo4">CLO 4</span></td>
              <td>แสดงออกถึงความใฝ่รู้ ความซื่อสัตย์ทางวิชาการ การปฏิบัติตามหลักความปลอดภัยทางนาโน (Nanosafety) และทำงานร่วมกันเป็นทีมในการแก้ปัญหาและสื่อสารนำเสนอผลงานวิชาการได้อย่างมืออาชีพ</td>
              <td><span class="tag tag-tax">จัดระบบคุณค่า (Characterization: A5)</span></td>
              <td>
                <span class="tag tag-plo">Phy_PLO 4 (●)</span>
                <span class="tag tag-plo">Phy_PLO 6 (●)</span>
              </td>
              <td>2. ด้านทักษะ (2.6)<br>3. ด้านจริยธรรม (3.1, 3.2)<br>4. ด้านลักษณะบุคคล (4.2, 4.3)</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h4 class="sub-title" id="mapping">2.4 แผนที่แสดงการกระจายความรับผิดชอบของ CLOs สู่ Phy_PLOs และมาตรฐานคุณวุฒิฯ พ.ศ. 2565</h4>
      <p style="margin: 0 0 8px; color: var(--muted); font-size: 14px;">
        สัญลักษณ์: <span class="dot-primary">●</span> = ความรับผิดชอบหลัก (Primary Responsibility) &nbsp;&nbsp;|&nbsp;&nbsp;
        <span class="dot-secondary">○</span> = ความรับผิดชอบรอง (Secondary Support)
      </p>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th class="center">รหัส CLO</th>
              <th class="center">Phy_PLO 1</th>
              <th class="center">Phy_PLO 2</th>
              <th class="center">Phy_PLO 3</th>
              <th class="center">Phy_PLO 4</th>
              <th class="center">Phy_PLO 5</th>
              <th class="center">Phy_PLO 6</th>
              <th class="center">1. ความรู้</th>
              <th class="center">2. ทักษะ</th>
              <th class="center">3. จริยธรรม</th>
              <th class="center">4. ลักษณะบุคคล</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="center"><span class="tag tag-clo1">CLO 1</span></td>
              <td class="center"></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-secondary">○</span></td>
              <td class="center"></td>
              <td class="center"></td>
              <td class="center"></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-secondary">○</span></td>
              <td class="center"></td>
              <td class="center"></td>
            </tr>
            <tr>
              <td class="center"><span class="tag tag-clo2">CLO 2</span></td>
              <td class="center"><span class="dot-secondary">○</span></td>
              <td class="center"></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"></td>
              <td class="center"></td>
              <td class="center"></td>
              <td class="center"><span class="dot-secondary">○</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-secondary">○</span></td>
              <td class="center"></td>
            </tr>
            <tr>
              <td class="center"><span class="tag tag-clo3">CLO 3</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-secondary">○</span></td>
              <td class="center"></td>
              <td class="center"></td>
              <td class="center"></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"></td>
              <td class="center"><span class="dot-secondary">○</span></td>
            </tr>
            <tr>
              <td class="center"><span class="tag tag-clo4">CLO 4</span></td>
              <td class="center"></td>
              <td class="center"></td>
              <td class="center"></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-secondary">○</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"></td>
              <td class="center"><span class="dot-secondary">○</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
            </tr>
            <tr class="total-row">
              <td class="center">ภาพรวมรายวิชา</td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
              <td class="center"><span class="dot-primary">●</span></td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- หมวดที่ 3 -->
    <section class="section" id="structure">
      <div class="section-header">
        <span class="section-no">หมวดที่ 3</span>
        <h3 class="section-title">ลักษณะและการดำเนินการ (Course Structure & Implementation)</h3>
      </div>

      <h4 class="sub-title">3.1 คำอธิบายรายวิชา</h4>
      <div class="desc-grid">
        <div class="desc-box th">
          <h4>คำอธิบายรายวิชา (ภาษาไทย)</h4>
          <p>
            สามารถวิเคราะห์ อธิบาย และประยุกต์ใช้แนวคิดและทฤษฎีทางฟิสิกส์ระดับนาโน อัตราส่วนพื้นที่ผิวต่อปริมาตร ผลกระทบเชิงขนาดและปรากฏการณ์การกักขังเชิงควอนตัมในโครงสร้างวัสดุนาโนศูนย์มิติ หนึ่งมิติ สองมิติ และสามมิติ สมบัติทางแสง ไฟฟ้า แม่เหล็ก ความร้อน และทางกลของวัสดุนาโน กระบวนการสังเคราะห์และขึ้นรูปโครงสร้างนาโนแบบบนลงล่างและล่างขึ้นบน เทคนิคการเคลือบฟิล์มบางเชิงกายภาพ หลักการวิเคราะห์ลักษณะเฉพาะของวัสดุนาโนด้วยการเลี้ยวเบนรังสีเอกซ์ กล้องจุลทรรศน์อิเล็กตรอน กล้องจุลทรรศน์แรงอะตอม และสเปกโทรสโกปี ตลอดจนการประยุกต์ใช้นาโนเทคโนโลยีด้านพลังงาน เซนเซอร์ เกษตรกรรม และสิ่งแวดล้อม ความปลอดภัยและจริยธรรมทางนาโนเทคโนโลยี โดยใช้กระบวนการสืบสอบ ปฏิบัติการ และการจำลองเสมือนจริง เพื่อสร้างสรรค์สื่อหรือนวัตกรรมการจัดการเรียนรู้ฟิสิกส์ได้
          </p>
        </div>
        <div class="desc-box en">
          <h4>Course Description (English)</h4>
          <p>
            Analyze, explain, and apply concepts and theories of nanoscale physics, surface-to-volume ratio, size effects, and quantum confinement phenomena in zero-dimensional, one-dimensional, two-dimensional, and three-dimensional nanostructures; optical, electrical, magnetic, thermal, and mechanical properties of nanomaterials; top-down and bottom-up synthesis and fabrication processes; physical vapor deposition (PVD) thin-film coating techniques; principles of nanomaterial characterization using X-ray diffraction (XRD), electron microscopy (SEM/TEM), atomic force microscopy (AFM), and spectroscopy; applications of nanotechnology in clean energy, sensors, agriculture, and environment; nanosafety and ethics in nanotechnology; utilizing inquiry-based learning, hands-on experimentation, and interactive virtual simulations to create instructional media and learning innovations in physics.
          </p>
        </div>
      </div>

      <h4 class="sub-title">3.2 จำนวนชั่วโมงที่ใช้ต่อภาคการศึกษา (ระบบทวิภาค 15 สัปดาห์)</h4>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>กิจกรรมการจัดการเรียนรู้</th>
              <th class="center" style="width: 220px;">จำนวนชั่วโมงต่อสัปดาห์</th>
              <th class="center" style="width: 260px;">จำนวนชั่วโมงตลอดภาคการศึกษา (15 สัปดาห์)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>1. บรรยายและกิจกรรมการเรียนรู้เชิงรุกในชั้นเรียน (Active Lecture)</td>
              <td class="center">2 ชั่วโมง</td>
              <td class="center">30 ชั่วโมง</td>
            </tr>
            <tr>
              <td>2. ปฏิบัติการทดลอง / ห้องปฏิบัติการจำลองเสมือนจริง 3 มิติ / โครงงานสื่อนวัตกรรม</td>
              <td class="center">2 ชั่วโมง</td>
              <td class="center">30 ชั่วโมง</td>
            </tr>
            <tr>
              <td>3. การศึกษาค้นคว้าด้วยตนเองนอกเวลาเรียน (Self-Directed Study)</td>
              <td class="center">5 ชั่วโมง</td>
              <td class="center">75 ชั่วโมง</td>
            </tr>
            <tr class="total-row">
              <td>รวมเวลาจัดการเรียนรู้ทั้งหมด</td>
              <td class="center">9 ชั่วโมง/สัปดาห์</td>
              <td class="center">135 ชั่วโมง</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h4 class="sub-title">3.3 จำนวนชั่วโมงต่อสัปดาห์ที่อาจารย์ให้คำปรึกษาและแนะนำทางวิชาการแก่นักศึกษาเป็นรายบุคคล</h4>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th style="width: 28%;">ช่องทางการให้คำปรึกษา</th>
              <th style="width: 28%;">ชื่อ-นามสกุลอาจารย์</th>
              <th style="width: 24%;">วัน และช่วงเวลา</th>
              <th>สถานที่ / ข้อมูลติดต่อ</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>☑ ให้คำปรึกษา ณ ห้องพักอาจารย์ (6 ชั่วโมง/สัปดาห์)</strong></td>
              <td>ผศ.ดร.ชีวะ ทัศนา</td>
              <td>วันพุธ 13:00–16:00 น. (3 ชม.)<br>วันพฤหัสบดี 13:00–16:00 น. (3 ชม.)</td>
              <td>ห้อง 9219 อาคาร 9 ศูนย์วิทยาศาสตร์<br>คณะวิทยาศาสตร์และเทคโนโลยี</td>
            </tr>
            <tr>
              <td><strong>☑ ผ่าน e-mail</strong></td>
              <td>ผศ.ดร.ชีวะ ทัศนา</td>
              <td>ตลอดภาคการศึกษา</td>
              <td><a href="mailto:chewa.t@rbru.ac.th" style="color:var(--teal); font-weight:700;">chewa.t@rbru.ac.th</a></td>
            </tr>
            <tr>
              <td><strong>☑ นักศึกษาติดต่อนัดเวลาล่วงหน้าเป็นรายบุคคล</strong></td>
              <td>ผศ.ดร.ชีวะ ทัศนา<br>อ.ดร.วิญญู ภักดี</td>
              <td>นัดหมายล่วงหน้าในเวลาราชการ</td>
              <td>โทร. <strong>093 7422654</strong> (ผศ.ดร.ชีวะ ทัศนา)<br>โทร. <strong>089 9397190</strong> (อ.ดร.วิญญู ภักดี)</td>
            </tr>
            <tr>
              <td><strong>☑ อื่น ๆ (Line Application กลุ่มรายวิชา)</strong></td>
              <td>ผศ.ดร.ชีวะ ทัศนา</td>
              <td>ตลอดภาคการศึกษา</td>
              <td><a href="https://line.me/R/ti/g/8ZUJTEkxgJ" target="_blank" rel="noopener" style="color:var(--teal); font-weight:700;">https://line.me/R/ti/g/8ZUJTEkxgJ</a></td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- หมวดที่ 4 -->
    <section class="section" id="alignment">
      <div class="section-header">
        <span class="section-no">หมวดที่ 4</span>
        <h3 class="section-title">การพัฒนาผลการเรียนรู้ของนักศึกษาตามกรอบ OBE (Constructive Alignment)</h3>
      </div>
      <p style="margin-top:0; color:var(--muted);">
        การจัดกระบวนการเรียนรู้และกลยุทธ์การประเมินผลออกแบบตามหลักความสอดคล้องเชิงสร้างสรรค์ (Constructive Alignment) เชื่อมโยงผลลัพธ์การเรียนรู้ตามมาตรฐานคุณวุฒิระดับอุดมศึกษา พ.ศ. 2565 ทั้ง 4 ด้าน เข้ากับ CLOs ดังนี้
      </p>

      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th style="width: 22%;">ด้านตามมาตรฐานคุณวุฒิฯ พ.ศ. 2565</th>
              <th style="width: 110px;" class="center">CLOs ที่รับผิดชอบ</th>
              <th>กลยุทธ์การจัดการเรียนรู้ (Teaching Strategies)</th>
              <th>กลยุทธ์และวิธีการประเมินผล (Assessment Methods)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>
                <strong>1. ด้านความรู้ (Knowledge: 1.1, 1.2, 1.3)</strong><br>
                <span style="font-size:13.5px; color:var(--muted);">รอบรู้หลักการ ทฤษฎีฟิสิกส์ระดับนาโน และบูรณาการสู่การสร้างสรรค์ชิ้นงาน</span>
              </td>
              <td class="center">
                <span class="tag tag-clo1">CLO 1</span>
                <span class="tag tag-clo3">CLO 3</span>
              </td>
              <td>
                • การเรียนรู้โดยใช้ปรากฏการณ์เป็นฐาน (Phenomenon-Based Learning) เช่น ปรากฏการณ์ใบบัว การเปลี่ยนสีของคอลลอยด์ทองคำตามขนาดอนุภาค<br>
                • การจัดการเรียนรู้ตามแนวทฤษฎีสรรสร้างนิยม (Constructivism) ร่วมกับการแก้โจทย์ปัญหาเชิงฟิสิกส์ควอนตัมระดับนาโน
              </td>
              <td>
                • การทดสอบย่อย สอบกลางภาค และสอบปลายภาคด้วยข้อสอบวิเคราะห์มโนทัศน์และการคำนวณเชิงฟิสิกส์<br>
                • แบบฝึกหัดวิเคราะห์ปรากฏการณ์ระดับนาโน<br>
                • ประเมินความถูกต้องเชิงเนื้อหาในชิ้นงานสื่อนวัตกรรม
              </td>
            </tr>
            <tr>
              <td>
                <strong>2. ด้านทักษะ (Skills: 2.1, 2.3, 2.4, 2.5, 2.6, 2.7)</strong><br>
                <span style="font-size:13.5px; color:var(--muted);">สืบสอบ ปฏิบัติการ วิเคราะห์ข้อมูลเครื่องมือทางฟิสิกส์ และสร้างสื่อนวัตกรรมการสอน</span>
              </td>
              <td class="center">
                <span class="tag tag-clo2">CLO 2</span>
                <span class="tag tag-clo3">CLO 3</span>
                <span class="tag tag-clo4">CLO 4</span>
              </td>
              <td>
                • การเรียนรู้โดยใช้การสืบสอบ (Inquiry-Based Learning) ผ่านปฏิบัติการสังเคราะห์อนุภาคนาโนแบบเป็นมิตรต่อสิ่งแวดล้อม (Green Synthesis)<br>
                • การเรียนรู้แบบผสมผสาน (Blended Learning) ด้วยชุดปฏิบัติการจำลอง 3 มิติบนเว็บ (3D XRD & Reactive RF Magnetron Sputtering Simulators)<br>
                • การเรียนรู้โดยใช้โครงงานเป็นฐาน (Project-Based Learning) พัฒนาสื่อนวัตกรรมสำหรับนักเรียนมัธยมศึกษา
              </td>
              <td>
                • การประเมินด้านการปฏิบัติงานจริง (Performance Assessment) ในห้องปฏิบัติการและห้องปฏิบัติการเสมือนจริง<br>
                • รายงานปฏิบัติการวิเคราะห์ข้อมูล XRD, UV-Vis และภาพถ่ายจุลทรรศน์อิเล็กตรอน<br>
                • การประเมินชิ้นงานสื่อนวัตกรรมและสาธิตการสอน (Micro-teaching) ด้วยเกณฑ์รูบริกส์ (Scoring Rubrics)
              </td>
            </tr>
            <tr>
              <td>
                <strong>3. ด้านจริยธรรม (Ethics: 3.1, 3.2)</strong><br>
                <span style="font-size:13.5px; color:var(--muted);">ซื่อสัตย์สุจริต ไม่ละเมิดทรัพย์สินทางปัญญา รับผิดชอบต่อความปลอดภัยและสิ่งแวดล้อม</span>
              </td>
              <td class="center">
                <span class="tag tag-clo4">CLO 4</span>
              </td>
              <td>
                • กระบวนการกระจ่างค่านิยม (Values Clarification) ผ่านการวิเคราะห์กรณีศึกษาด้านพิษวิทยานาโน (Nanotoxicology) และความปลอดภัยทางนาโน (Nanosafety)<br>
                • การฝึกปฏิบัติการเคมีสีเขียวและการอ้างอิงแหล่งข้อมูลวิชาการอย่างถูกต้อง
              </td>
              <td>
                • สังเกตพฤติกรรมการปฏิบัติตามระเบียบความปลอดภัยในห้องปฏิบัติการอย่างเคร่งครัด<br>
                • การตรวจสอบความซื่อสัตย์ทางวิชาการและการไม่คัดลอกผลงานในรายงานและสื่อนวัตกรรม
              </td>
            </tr>
            <tr>
              <td>
                <strong>4. ด้านลักษณะบุคคล (Character: 4.2, 4.3)</strong><br>
                <span style="font-size:13.5px; color:var(--muted);">ใฝ่เรียนรู้ มีความคิดเชิงตรรกะ มีมนุษยสัมพันธ์ มีภาวะผู้นำและผู้ตามที่ดี</span>
              </td>
              <td class="center">
                <span class="tag tag-clo4">CLO 4</span>
              </td>
              <td>
                • การเรียนรู้แบบรวมพลัง (Collaborative Learning) ในการทำปฏิบัติการกลุ่มและคลินิกพัฒนาโครงงานสื่อนวัตกรรม<br>
                • กิจกรรมสะท้อนคิดหลังปฏิบัติงาน (After Action Review: AAR) และแลกเปลี่ยนเรียนรู้ในชั้นเรียน
              </td>
              <td>
                • สังเกตพฤติกรรมการมีส่วนร่วม ความรับผิดชอบ และการตรงต่อเวลา<br>
                • แบบประเมินตนเองและเพื่อนร่วมทีม (Self & Peer Assessment)
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- หมวดที่ 5 -->
    <section class="section" id="weekly">
      <div class="section-header">
        <span class="section-no">หมวดที่ 5</span>
        <h3 class="section-title">แผนการสอนและการประเมินผล (Teaching & Assessment Plan)</h3>
      </div>

      <h4 class="sub-title">5.1 แผนการจัดการเรียนรู้รายสัปดาห์ (15 สัปดาห์)</h4>

      <div class="week-toolbar">
        <div class="filter-group" id="cloFilters">
          <button class="btn-chip active" onclick="filterWeeks('ALL', this)">ทั้งหมด (15 สัปดาห์)</button>
          <button class="btn-chip" onclick="filterWeeks('CLO 1', this)">CLO 1 (มโนทัศน์ฟิสิกส์นาโน)</button>
          <button class="btn-chip" onclick="filterWeeks('CLO 2', this)">CLO 2 (ปฏิบัติการ/วิเคราะห์ข้อมูล)</button>
          <button class="btn-chip" onclick="filterWeeks('CLO 3', this)">CLO 3 (สื่อนวัตกรรมการสอน)</button>
          <button class="btn-chip" onclick="filterWeeks('CLO 4', this)">CLO 4 (ความปลอดภัย & ทีม)</button>
        </div>
        <div class="filter-group">
          <button class="btn-chip" onclick="expandAllWeeks(true)">ขยายดูรายละเอียดทั้ง 15 สัปดาห์</button>
          <button class="btn-chip" onclick="expandAllWeeks(false)">ย่อทั้งหมด</button>
        </div>
      </div>

      <div id="weeksContainer"></div>

      <!-- 5.2 Assessment Blueprint -->
      <h4 class="sub-title" id="assessment">5.2 แผนการประเมินผลการเรียนรู้ตาม CLOs (Assessment Blueprint — รวม 100%)</h4>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>รายการประเมินผล / เครื่องมือวัดผล</th>
              <th class="center" style="width: 110px;">สัปดาห์ที่ประเมิน</th>
              <th class="center" style="width: 95px;">CLO 1<br>(40%)</th>
              <th class="center" style="width: 95px;">CLO 2<br>(25%)</th>
              <th class="center" style="width: 95px;">CLO 3<br>(25%)</th>
              <th class="center" style="width: 95px;">CLO 4<br>(10%)</th>
              <th class="center" style="width: 115px;">รวมน้ำหนัก<br>(%)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>1. แบบฝึกหัดและทดสอบย่อยวิเคราะห์มโนทัศน์ระดับนาโนตลอดภาค</td>
              <td class="center">ตลอดภาค</td>
              <td class="center"><strong>10%</strong></td>
              <td class="center">-</td>
              <td class="center">-</td>
              <td class="center">-</td>
              <td class="center"><strong>10%</strong></td>
            </tr>
            <tr>
              <td>2. การปฏิบัติการทดลอง รายงานปฏิบัติการ และการวิเคราะห์ข้อมูลจากชุดจำลอง 3 มิติ (12 ปฏิบัติการหลัก)</td>
              <td class="center">1–12</td>
              <td class="center">-</td>
              <td class="center"><strong>20%</strong></td>
              <td class="center">-</td>
              <td class="center">-</td>
              <td class="center"><strong>20%</strong></td>
            </tr>
            <tr>
              <td>3. การสอบวัดผลกลางภาคเรียน (Midterm Examination)</td>
              <td class="center">8</td>
              <td class="center"><strong>15%</strong></td>
              <td class="center"><strong>2.5%</strong></td>
              <td class="center">-</td>
              <td class="center">-</td>
              <td class="center"><strong>17.5%</strong></td>
            </tr>
            <tr>
              <td>4. โครงงานออกแบบสื่อนวัตกรรม / ชุดทดลอง / สื่อเสมือนจริงพร้อมแผนจัดการเรียนรู้</td>
              <td class="center">11–15</td>
              <td class="center">-</td>
              <td class="center">-</td>
              <td class="center"><strong>15%</strong></td>
              <td class="center">-</td>
              <td class="center"><strong>15%</strong></td>
            </tr>
            <tr>
              <td>5. การนำเสนอผลงานและสาธิตการจัดการเรียนรู้ (Micro-teaching)</td>
              <td class="center">15</td>
              <td class="center">-</td>
              <td class="center">-</td>
              <td class="center"><strong>10%</strong></td>
              <td class="center">-</td>
              <td class="center"><strong>10%</strong></td>
            </tr>
            <tr>
              <td>6. การปฏิบัติตามหลักความปลอดภัยในห้องปฏิบัติการ ความรับผิดชอบ ความซื่อสัตย์ทางวิชาการ และการทำงานเป็นทีม (Self & Peer Assessment)</td>
              <td class="center">1–15</td>
              <td class="center">-</td>
              <td class="center">-</td>
              <td class="center">-</td>
              <td class="center"><strong>10%</strong></td>
              <td class="center"><strong>10%</strong></td>
            </tr>
            <tr>
              <td>7. การสอบวัดผลปลายภาคเรียน (Final Examination)</td>
              <td class="center">15</td>
              <td class="center"><strong>15%</strong></td>
              <td class="center"><strong>2.5%</strong></td>
              <td class="center">-</td>
              <td class="center">-</td>
              <td class="center"><strong>17.5%</strong></td>
            </tr>
            <tr class="total-row">
              <td>รวมสัดส่วนคะแนนทั้งสิ้น</td>
              <td class="center">-</td>
              <td class="center">40%</td>
              <td class="center">25%</td>
              <td class="center">25%</td>
              <td class="center">10%</td>
              <td class="center">100%</td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- 5.3 Grading Criteria -->
      <h4 class="sub-title">5.3 เกณฑ์การตัดสินผลการเรียน (ตามข้อบังคับมหาวิทยาลัยราชภัฏรำไพพรรณี พ.ศ. 2566)</h4>
      <p style="margin: 0 0 8px;">
        • ผู้เรียนต้องมีเวลาเรียน<strong>ไม่น้อยกว่าร้อยละ 80</strong> ของเวลาเรียนทั้งหมด จึงจะมีสิทธิ์เข้าสอบปลายภาค<br>
        • <strong>1) เกณฑ์การให้ระดับคะแนน:</strong> เป็นไปตามข้อบังคับมหาวิทยาลัยราชภัฏรำไพพรรณี ว่าด้วยการจัดการศึกษาระดับปริญญาตรี พ.ศ. 2566 โดยแบ่งเป็น 8 ระดับคะแนน ดังนี้
      </p>

      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th class="center">ระดับการประเมิน</th>
              <th class="center">ความหมายของผลการศึกษา</th>
              <th class="center">ค่าระดับคะแนน</th>
              <th class="center">เกณฑ์ช่วงคะแนนร้อยละ</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="center"><strong>A</strong></td>
              <td class="center">ดีเยี่ยม</td>
              <td class="center">4.0</td>
              <td class="center">80 – 100</td>
            </tr>
            <tr>
              <td class="center"><strong>B+</strong></td>
              <td class="center">ดีมาก</td>
              <td class="center">3.5</td>
              <td class="center">75 – 79</td>
            </tr>
            <tr>
              <td class="center"><strong>B</strong></td>
              <td class="center">ดี</td>
              <td class="center">3.0</td>
              <td class="center">70 – 74</td>
            </tr>
            <tr>
              <td class="center"><strong>C+</strong></td>
              <td class="center">ดีพอใช้</td>
              <td class="center">2.5</td>
              <td class="center">65 – 69</td>
            </tr>
            <tr>
              <td class="center"><strong>C</strong></td>
              <td class="center">พอใช้</td>
              <td class="center">2.0</td>
              <td class="center">60 – 64</td>
            </tr>
            <tr>
              <td class="center"><strong>D+</strong></td>
              <td class="center">อ่อน</td>
              <td class="center">1.5</td>
              <td class="center">55 – 59</td>
            </tr>
            <tr>
              <td class="center"><strong>D</strong></td>
              <td class="center">อ่อนมาก</td>
              <td class="center">1.0</td>
              <td class="center">50 – 54</td>
            </tr>
            <tr>
              <td class="center"><strong>F</strong></td>
              <td class="center">ตก</td>
              <td class="center">0.0 (ไม่คิดค่าระดับคะแนน)</td>
              <td class="center">0 – 49</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="callout">
        <strong>2) เกณฑ์การบรรลุผลลัพธ์การเรียนรู้รายบุคคล (CLO Achievement Criterion):</strong><br>
        นักศึกษาต้องได้รับคะแนนในแต่ละผลลัพธ์การเรียนรู้ระดับรายวิชา (CLO 1 – CLO 4) <strong>ไม่ต่ำกว่าร้อยละ 50</strong> ของคะแนนเต็มในแต่ละ CLO จึงจะถือว่าบรรลุผลลัพธ์การเรียนรู้ครบถ้วน กรณีที่นักศึกษามีคะแนนใน CLO ใดต่ำกว่าร้อยละ 50 ระหว่างภาคการศึกษา อาจารย์ผู้สอนจะจัดกิจกรรมเสริมทักษะเฉพาะจุด (Remedial Coaching / Formative Re-assessment) เพื่อพัฒนาผู้เรียนให้บรรลุมาตรฐานก่อนสิ้นสุดภาคการศึกษา
      </div>

      <!-- 5.4 Rubrics -->
      <h4 class="sub-title" id="rubric">5.4 เกณฑ์รูบริกส์เชิงวิเคราะห์สำหรับประเมินโครงงานสื่อนวัตกรรมและการสาธิตการสอน (CLO 3 — 25%)</h4>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th style="width: 20%;">ประเด็นการประเมิน (น้ำหนัก)</th>
              <th style="width: 20%;">ดีเยี่ยม (4)</th>
              <th style="width: 20%;">ดี (3)</th>
              <th style="width: 20%;">พอใช้ (2)</th>
              <th style="width: 20%;">ควรปรับปรุง (1)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. ความถูกต้องของมโนทัศน์ทางฟิสิกส์ระดับนาโน (8%)</strong></td>
              <td>อธิบายหลักการ สมการ และปรากฏการณ์ระดับนาโนได้ถูกต้องแม่นยำครบถ้วน ไม่ก่อให้เกิดมโนทัศน์คลาดเคลื่อนแก่ผู้เรียน</td>
              <td>อธิบายหลักการทางฟิสิกส์ระดับนาโนได้ถูกต้องเป็นส่วนใหญ่ มีจุดคลาดเคลื่อนเล็กน้อยในรายละเอียดรอง</td>
              <td>อธิบายหลักการพื้นฐานได้บางส่วน แต่ยังขาดความเชื่อมโยงเชิงฟิสิกส์หรือมีมโนทัศน์คลาดเคลื่อนบางประเด็น</td>
              <td>อธิบายหลักการทางฟิสิกส์ระดับนาโนผิดพลาดในสาระสำคัญ ไม่สามารถเชื่อมโยงทฤษฎีได้</td>
            </tr>
            <tr>
              <td><strong>2. ความคิดสร้างสรรค์และคุณภาพของสื่อนวัตกรรม/ชุดทดลอง (7%)</strong></td>
              <td>สื่อ/ชุดทดลองแปลงปรากฏการณ์ระดับนาโนที่มองไม่เห็นให้เป็นรูปธรรมได้อย่างโดดเด่น ปลอดภัย ใช้งานได้จริงและทนทาน</td>
              <td>สื่อ/ชุดทดลองช่วยให้เห็นภาพระดับนาโนได้ชัดเจน มีความปลอดภัยและนำไปใช้ในชั้นเรียนได้ดี</td>
              <td>สื่อ/ชุดทดลองใช้งานได้ในระดับพื้นฐาน แต่ยังขาดความชัดเจนในการสื่อความหมายหรือต้องปรับปรุงด้านความปลอดภัย</td>
              <td>สื่อ/ชุดทดลองไม่สามารถทำงานได้ตามวัตถุประสงค์ หรือมีความเสี่ยงด้านความปลอดภัย</td>
            </tr>
            <tr>
              <td><strong>3. การออกแบบแผนจัดกิจกรรมการเรียนรู้เชิงรุก (5%)</strong></td>
              <td>กิจกรรมการเรียนรู้เน้นการสืบสอบ (Inquiry/STEM) สอดคล้องกับตัวชี้วัด มีการวัดผลที่ตรงกับจุดประสงค์อย่างเป็นระบบ</td>
              <td>กิจกรรมการเรียนรู้ส่งเสริมการมีส่วนร่วมของผู้เรียนและมีการวัดประเมินผลสอดคล้องกับเนื้อหา</td>
              <td>กิจกรรมการเรียนรู้ยังเน้นการบรรยายเป็นหลัก การวัดประเมินผลครอบคลุมเนื้อหาเพียงบางส่วน</td>
              <td>แผนการจัดการเรียนรู้ขาดความเชื่อมโยงระหว่างจุดประสงค์ กิจกรรม และการวัดผล</td>
            </tr>
            <tr>
              <td><strong>4. ทักษะการสื่อสารและการสาธิตการสอน (Micro-teaching) (5%)</strong></td>
              <td>สื่อสารชัดเจน น่าสนใจ บริหารเวลาดีเยี่ยม ตั้งคำถามกระตุ้นคิดและตอบข้อซักถามเชิงลึกได้อย่างแม่นยำ</td>
              <td>สื่อสารชัดเจน ลำดับขั้นตอนการสอนดี ตอบคำถามได้ถูกต้องเป็นส่วนใหญ่</td>
              <td>สื่อสารเข้าใจได้ในระดับพื้นฐาน การบริหารเวลาหรือการตอบคำถามยังไม่คล่องตัว</td>
              <td>สื่อสารสับสน ขาดการเตรียมความพร้อมในการสาธิตและไม่สามารถตอบคำถามหลักได้</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- หมวดที่ 6 -->
    <section class="section" id="resources">
      <div class="section-header">
        <span class="section-no">หมวดที่ 6</span>
        <h3 class="section-title">ทรัพยากรประกอบการเรียนการสอน (Instructional Resources)</h3>
      </div>

      <h4 class="sub-title">6.1 ตำราและเอกสารหลัก</h4>
      <ol style="margin-top: 6px; padding-left: 22px;">
        <li><strong>ชีวะ ทัศนา. (2569).</strong> <em>เอกสารคำสอนและคู่มือปฏิบัติการ รายวิชานาโนเทคโนโลยีเชิงฟิสิกส์ (Physical Nanotechnology).</em> สาขาวิชาฟิสิกส์ คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี.</li>
        <li>Rogers, B., Adams, J., & Pennathur, S. (2014). <em>Nanotechnology: Understanding Small Systems</em> (3rd ed.). CRC Press.</li>
        <li>Cao, G., & Wang, Y. (2011). <em>Nanostructures and Nanomaterials: Synthesis, Properties, and Applications</em> (2nd ed.). World Scientific.</li>
        <li>Kuno, M. (2011). <em>Introductory Nanoscience: Physical and Chemical Concepts.</em> Garland Science.</li>
        <li>Hornyak, G. L., Tibbals, H. F., Dutta, J., & Moore, J. J. (2008). <em>Introduction to Nanoscience and Nanotechnology.</em> CRC Press.</li>
      </ol>

      <h4 class="sub-title">6.2 เอกสาร ข้อมูลสำคัญ และสื่อดิจิทัลจำลองเสมือนจริงเชิงโต้ตอบ</h4>
      <ul style="margin-top: 6px; padding-left: 22px;">
        <li><strong>ชุดปฏิบัติการจำลองเสมือนจริงเชิงโต้ตอบ 3 มิติบนเว็บ (3D Interactive Web Lab Simulators):</strong> ได้แก่ <em>3D XRD Crystal Structure Simulator</em> (จำลองการจัดเรียงอะตอมและการเลี้ยวเบนรังสีเอกซ์ตามกฎของแบรกก์) และ <em>3D Reactive RF Magnetron Sputtering Simulator</em> (จำลองพลาสมาและกระบวนการเคลือบฟิล์มบางระดับนาโน)</li>
        <li><strong>สื่อจำลองทางฟิสิกส์ควอนตัม:</strong> PhET Interactive Simulations (Quantum Bound States, Quantum Tunneling and Wave Packets)</li>
        <li><strong>ซอฟต์แวร์วิเคราะห์และประมวลผลข้อมูลทางวิทยาศาสตร์:</strong> Python (NumPy, SciPy, Matplotlib), โปรแกรม ImageJ (สำหรับวัดการกระจายขนาดอนุภาคนาโนและมุมสัมผัสหยดน้ำ) และซอฟต์แวร์จำลองโครงสร้างผลึก VESTA</li>
        <li><strong>ฐานข้อมูลบทความวิจัยและคู่มือความปลอดภัยทางนาโน:</strong> ศูนย์นาโนเทคโนโลยีแห่งชาติ (NANOTEC) สำนักงานพัฒนาวิทยาศาสตร์และเทคโนโลยีแห่งชาติ (สวทช.)</li>
      </ul>

      <div class="sim-hub-grid no-print">
        <div class="sim-hub-card">
          <div>
            <h5>⚡ บทเรียนสัปดาห์ที่ 1 (Phenomenon & S/V Simulator)</h5>
            <p>สื่อจำลองอัตราส่วนพื้นที่ผิวต่อปริมาตร (S/V Ratio = 3/r) และปรากฏการณ์นาโนในธรรมชาติ</p>
          </div>
          <div>
            <a class="btn-week-link primary" href="deepseek_html_20261103_017b86.html">เปิดสื่อการสอนสัปดาห์ที่ 1 →</a>
          </div>
        </div>
        <div class="sim-hub-card">
          <div>
            <h5>🧊 3D Nanoscale S/V Ratio & Surface Energy Lab</h5>
            <p>ชุดจำลอง 3 มิติการแบ่งย่อยลูกบาศก์ ทรงกลม และแท่งนาโน พร้อมกราฟวิเคราะห์และใบงาน</p>
          </div>
          <div>
            <a class="btn-week-link primary" href="Nanoscale_SV_3D_Simulator_4014971.html">เปิด 3D S/V Simulator →</a>
          </div>
        </div>
        <div class="sim-hub-card">
          <div>
            <h5>🔬 3D XRD Crystal Structure & Bragg Simulator</h5>
            <p>จำลองโครงสร้างผลึก SC/BCC/FCC/Diamond/ZnS กฎของแบรกก์ สมการเชอร์เรอร์ และส่งออกไฟล์ STL</p>
          </div>
          <div>
            <a class="btn-week-link primary" href="simulations/xrd_crystal_lab.html">เปิด 3D XRD Simulator →</a>
          </div>
        </div>
        <div class="sim-hub-card">
          <div>
            <h5>⚛️ 3D Reactive RF Magnetron Sputtering Lab</h5>
            <p>จำลองพลาสมาสุญญากาศ สปัตเตอริง และอัตราการเติบโตของฟิล์มบางระดับนาโน</p>
          </div>
          <div>
            <a class="btn-week-link primary" href="simulations/sputtering_lab.html">เปิด 3D Sputtering Simulator →</a>
          </div>
        </div>
        <div class="sim-hub-card">
          <div>
            <h5>🌈 3D Quantum Confinement, DOS & CNT (n,m) Lab</h5>
            <p>จำลองควอนตัมดอท สมการของบรูส ความหนาแน่นของสถานะ (0D–3D) และเวกเตอร์ไครัลของท่อนาโนคาร์บอน</p>
          </div>
          <div>
            <a class="btn-week-link primary" href="simulations/quantum_nanolab.html">เปิด 3D Quantum Lab →</a>
          </div>
        </div>
        <div class="sim-hub-card">
          <div>
            <h5>📄 ใบงานปฏิบัติการที่ 1 (A4 พร้อมพิมพ์ + เฉลย)</h5>
            <p>ใบงานการคำนวณและสร้างแบบจำลองเปรียบเทียบ S/V Ratio ต่ออัตราการเกิดปฏิกิริยาและพลังงานพื้นผิว</p>
          </div>
          <div>
            <a class="btn-week-link gold" href="worksheets/lab_01_sv_ratio.html">เปิดใบงานปฏิบัติการที่ 1 →</a>
          </div>
        </div>
      </div>

      <h4 class="sub-title">6.3 อุปกรณ์และสิ่งสนับสนุนการเรียนรู้ในห้องปฏิบัติการ</h4>
      <div class="info-card teal">
        ห้องปฏิบัติการสาขาวิชาฟิสิกส์ คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี อาทิ เครื่องกำเนิดพลาสมา เครื่องพิมพ์ 3 มิติ (สำหรับขึ้นรูปต้นแบบโครงสร้างผลึกและอุปกรณ์ชุดสาธิต) ออสซิลโลสโคป มัลติมิเตอร์ดิจิทัล เครื่องวัดการดูดกลืนแสง (UV-Vis Spectrophotometer) ชุดทดลองโซลาร์เซลล์สีย้อมไวแสง และชุดอุปกรณ์สังเคราะห์อนุภาคนาโนแบบปลอดภัย
      </div>
    </section>

    <!-- หมวดที่ 7 -->
    <section class="section" id="improvement">
      <div class="section-header">
        <span class="section-no">หมวดที่ 7</span>
        <h3 class="section-title">การประเมินและปรับปรุงการดำเนินการของรายวิชา</h3>
      </div>

      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th style="width: 28%;">หัวข้อการประเมินและปรับปรุง</th>
              <th>กลยุทธ์และแนวทางการดำเนินงานตาม มคอ.3</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. กลยุทธ์การประเมินประสิทธิผลของรายวิชาโดยนักศึกษา</strong></td>
              <td>
                <div class="chk-grid" style="margin-bottom:8px;">
                  <span class="chk-item checked">☑ การสนทนากลุ่มระหว่างผู้สอนและผู้เรียน</span>
                  <span class="chk-item checked">☑ สังเกตการณ์จากพฤติกรรมของผู้เรียน</span>
                  <span class="chk-item checked">☑ แบบประเมินผู้สอน</span>
                  <span class="chk-item checked">☑ แบบประเมินตนเองของนักศึกษา</span>
                  <span class="chk-item checked">☑ แบบประเมินรายวิชา</span>
                  <span class="chk-item checked">☑ เปิดช่องทางสื่อสารผ่านเว็บบอร์ด/Line เพื่อรับข้อเสนอแนะ</span>
                </div>
                1) ให้นักศึกษาประเมินประสิทธิผลของการจัดการเรียนการสอนผ่านระบบประเมินออนไลน์ของมหาวิทยาลัยราชภัฏรำไพพรรณี เมื่อสิ้นสุดภาคการศึกษา ครอบคลุมด้านการเรียนการสอน ด้านการวัดและประเมินผล ด้านเอกสารและสื่อประกอบการสอน และด้านสิ่งสนับสนุนการเรียนรู้<br>
                2) จัดกิจกรรมสะท้อนคิดผลการเรียนรู้ (After Action Review: AAR) และแบบสำรวจการบรรลุผลลัพธ์การเรียนรู้รายบุคคล (Self-Perceived CLO Achievement) ในสัปดาห์ที่ 15
              </td>
            </tr>
            <tr>
              <td><strong>2. กลยุทธ์การประเมินการสอน</strong></td>
              <td>
                <div class="chk-grid" style="margin-bottom:8px;">
                  <span class="chk-item checked">☑ คณะกรรมการประเมินการสอน แต่งตั้งโดยภาควิชา/สาขาวิชา</span>
                  <span class="chk-item checked">☑ การสังเกตการณ์สอนของผู้ร่วมทีมการสอน</span>
                  <span class="chk-item checked">☑ การทวนสอบผลประเมินการเรียนรู้</span>
                </div>
                1) ประเมินจากร้อยละของนักศึกษาที่บรรลุผลลัพธ์การเรียนรู้ในแต่ละ CLO (% CLO Attainment) จากผลการทดสอบย่อย คะแนนสอบกลางภาคและปลายภาค คุณภาพรายงานปฏิบัติการ และคุณภาพชิ้นงานสื่อนวัตกรรม<br>
                2) การสังเกตพฤติกรรมการมีส่วนร่วมและการปฏิบัติงานในห้องปฏิบัติการของนักศึกษา ตลอดจนการแลกเปลี่ยนเรียนรู้ร่วมกับคณาจารย์ประจำหลักสูตรสาขาวิชาฟิสิกส์
              </td>
            </tr>
            <tr>
              <td><strong>3. การปรับปรุงการสอน</strong></td>
              <td>
                <div class="chk-grid" style="margin-bottom:8px;">
                  <span class="chk-item checked">☑ สัมมนาการจัดการเรียนการสอน</span>
                  <span class="chk-item checked">☑ การวิจัยในชั้นเรียน</span>
                </div>
                1) นำผลการประเมินเพื่อพัฒนา (Formative Assessment) ในระหว่างภาคเรียนมาปรับกลยุทธ์การสอน ซ่อมเสริมมโนทัศน์ที่คลาดเคลื่อน และปรับปรุงใบงานปฏิบัติการทันที<br>
                2) นำผลการวิเคราะห์ผลสัมฤทธิ์ราย CLO เมื่อสิ้นภาคการศึกษาไปใช้เป็นโจทย์วิจัยในชั้นเรียน เพื่อพัฒนาชุดจำลองเสมือนจริง 3 มิติและชุดทดลองต้นทุนต่ำในปีการศึกษาถัดไป
              </td>
            </tr>
            <tr>
              <td><strong>4. กระบวนการทวนสอบมาตรฐานผลสัมฤทธิ์รายวิชาของนักศึกษา</strong></td>
              <td>
                <div class="chk-grid" style="margin-bottom:8px;">
                  <span class="chk-item checked">☑ ทวนสอบการให้คะแนนจากการสุ่มตรวจผลงานนักศึกษา โดยอาจารย์ท่านอื่นในสาขาวิชา</span>
                  <span class="chk-item checked">☑ คณะกรรมการทวนสอบผลสัมฤทธิ์รายวิชาของนักศึกษา แต่งตั้งโดยภาควิชา/สาขาวิชา</span>
                </div>
                1) คณะกรรมการบริหารหลักสูตรและอาจารย์ผู้รับผิดชอบหลักสูตรตรวจสอบความสอดคล้องของ CLOs แผนการสอน ข้อสอบ และเกณฑ์รูบริกส์ใน มคอ.3 ให้ตรงตาม PLOs ของหลักสูตร<br>
                2) คณะกรรมการกำกับมาตรฐานประจำสาขาวิชาดำเนินการทวนสอบมาตรฐานผลสัมฤทธิ์จากการสุ่มตรวจกระดาษคำตอบ รายงานปฏิบัติการ และแฟ้มผลงานสื่อนวัตกรรมของนักศึกษา ก่อนรายงานผลใน มคอ.5
              </td>
            </tr>
            <tr>
              <td><strong>5. การดำเนินการทบทวนและการวางแผนปรับปรุงประสิทธิผลของรายวิชา</strong></td>
              <td>
                <strong>☑ ทุกปีการศึกษา:</strong> รวบรวมข้อมูลผลการบรรลุ CLOs ผลการประเมินความพึงพอใจของนักศึกษา และข้อเสนอแนะจากการทวนสอบผลสัมฤทธิ์จัดทำเป็นรายงานผลการดำเนินการของรายวิชา (มคอ.5) เสนอต่อที่ประชุมอาจารย์ประจำหลักสูตรครุศาสตรบัณฑิต สาขาวิชาฟิสิกส์ เพื่อวางแผนปรับปรุงเนื้อหา ปฏิบัติการ และสื่อนวัตกรรมให้ทันสมัยอย่างต่อเนื่องทุกปีการศึกษา
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- ลงนาม -->
    <section class="section" id="signatures">
      <div class="section-header">
        <span class="section-no">การรับรอง</span>
        <h3 class="section-title">การลงนามรับรองรายละเอียดของรายวิชา (มคอ.3)</h3>
      </div>

      <div class="sig-grid">
        <div class="sig-box">
          <div class="sig-line"></div>
          <strong>(ผู้ช่วยศาสตราจารย์ ดร.ชีวะ ทัศนา)</strong><br>
          <span style="color:var(--muted); font-size:14px;">อาจารย์ผู้รับผิดชอบรายวิชาและอาจารย์ผู้สอน</span><br>
          <span style="font-size:13.5px;">วันที่ 2 พฤศจิกายน พ.ศ. 2569</span>
        </div>

        <div class="sig-box">
          <div class="sig-line"></div>
          <strong>(..........................................................)</strong><br>
          <span style="color:var(--muted); font-size:14px;">ประธานหลักสูตรครุศาสตรบัณฑิต สาขาวิชาฟิสิกส์</span><br>
          <span style="font-size:13.5px;">วันที่ ......... เดือน ........................ พ.ศ. ............</span>
        </div>
      </div>
    </section>

  </main>
</div>

<script>
  const weeklyData = [
    {
      week: 1,
      title: "บทนำสู่นาโนเทคโนโลยีเชิงฟิสิกส์",
      hours: "2 / 2",
      clos: ["CLO 1", "CLO 4"],
      exam: false,
      topics: [
        "วิวัฒนาการจากแนวคิดของไฟน์แมนสู่นาโนเทคโนโลยีสมัยใหม่",
        "มาตราส่วนระดับนาโน อัตราส่วนพื้นที่ผิวต่อปริมาตร (S/V Ratio) และพลังงานพื้นผิว"
      ],
      lab: "ปฏิบัติการที่ 1: การคำนวณและสร้างแบบจำลองเปรียบเทียบ S/V Ratio ต่ออัตราการเกิดปฏิกิริยาและพลังงานพื้นผิว",
      activities: [
        "ปฐมนิเทศ ชี้แจง CLOs และเกณฑ์ OBE",
        "Phenomenon-Based Learning จากโครงสร้างนาโนในธรรมชาติ (ปีกผีเสื้อมอร์โฟ, เท้าตุ๊กแก, ใบบัว)"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 1", url: "lessons/week_01.html", type: "primary" },
        { label: "⚡ สื่อ интерак티브 S/V & ใบบัว", url: "deepseek_html_20261103_017b86.html", type: "sim" },
        { label: "🧊 3D Nanoscale S/V Simulator", url: "Nanoscale_SV_3D_Simulator_4014971.html", type: "sim" },
        { label: "📄 ใบงานปฏิบัติการที่ 1 + เฉลย", url: "worksheets/lab_01_sv_ratio.html", type: "gold" }
      ]
    },
    {
      week: 2,
      title: "ฟิสิกส์ควอนตัมพื้นฐานสำหรับโครงสร้างระดับนาโน",
      hours: "2 / 2",
      clos: ["CLO 1", "CLO 2"],
      exam: false,
      topics: [
        "ทวิภาคของคลื่นและอนุภาค ความยาวคลื่นเดอบรอยล์ และความยาวคลื่นเฟอร์มี",
        "สมการชเรอดิงเงอร์สำหรับอนุภาคในบ่อศักย์และปรากฏการณ์อุโมงค์ควอนตัม (Quantum Tunneling)"
      ],
      lab: "ปฏิบัติการที่ 2: การจำลองคอมพิวเตอร์ปรากฏการณ์อุโมงค์ควอนตัมและสถานะขอบเขตในบ่อศักย์",
      activities: [
        "บรรยายเชิงรุกและแก้โจทย์ปัญหา",
        "ปฏิบัติการจำลองเสมือนจริงเชิงโต้ตอบ (PhAR / PhET / Interactive 3D Simulation)"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 2", url: "lessons/week_02.html", type: "primary" },
        { label: "🌈 3D Quantum Lab", url: "simulations/quantum_nanolab.html", type: "sim" }
      ]
    },
    {
      week: 3,
      title: "การกักขังเชิงควอนตัมและมิติของวัสดุนาโน (Quantum Confinement)",
      hours: "2 / 2",
      clos: ["CLO 1", "CLO 2"],
      exam: false,
      topics: [
        "การจำแนกโครงสร้างวัสดุนาโน 0D (Quantum Dots), 1D (Nanowires/CNTs), 2D (Thin Films/Graphene) และ 3D",
        "ความหนาแน่นของสถานะ (Density of States: DOS) ในแต่ละมิติ"
      ],
      lab: "ปฏิบัติการที่ 3: การเขียนกราฟและวิเคราะห์ฟังก์ชัน DOS ของวัสดุ 0D, 1D, 2D และ 3D ด้วยซอฟต์แวร์ Python",
      activities: [
        "Inquiry-Based Learning วิเคราะห์ผลของขนาดรัศมีโบร์เอกซิตอนต่อการกว้างขึ้นของช่องว่างแถบพลังงาน",
        "ฝึกวิเคราะห์เชิงคำนวณด้วยการจำลอง 3D Simulator และปัญญาประดิษฐ์"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 3", url: "lessons/week_03.html", type: "primary" },
        { label: "🌈 3D Quantum Dot & DOS Simulator", url: "simulations/quantum_nanolab.html", type: "sim" }
      ]
    },
    {
      week: 4,
      title: "โครงสร้างผลึกระดับนาโน วัสดุคาร์บอนนาโน และวัสดุสองมิติ",
      hours: "2 / 2",
      clos: ["CLO 1", "CLO 2"],
      exam: false,
      topics: [
        "โครงสร้างแลตทิซ ดัชนีมิลเลอร์และจุดบกพร่องในระดับนาโน",
        "ฟูลเลอรีน (C60) ท่อนาโนคาร์บอน (SWCNT/MWCNT) กราฟีน และวัสดุ 2 มิติยุคใหม่ (MoS2, MXenes)"
      ],
      lab: "ปฏิบัติการที่ 4: การสร้างและสำรวจแบบจำลองอะตอม 3 มิติของกราฟีนและเวกเตอร์ไครัล (n, m) ของท่อนาโนคาร์บอน",
      activities: [
        "กิจกรรมสืบสอบโครงสร้างผลึกผ่านสื่อ 3D Web Visualization / VESTA",
        "อภิปรายความสัมพันธ์ระหว่างค่า (n, m) กับสมบัติตัวนำและกึ่งตัวนำ"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 4", url: "lessons/week_04.html", type: "primary" },
        { label: "🔬 3D Crystal & CNT Simulator", url: "simulations/quantum_nanolab.html", type: "sim" },
        { label: "🧊 3D XRD Crystal Lab", url: "simulations/xrd_crystal_lab.html", type: "sim" }
      ]
    },
    {
      week: 5,
      title: "สมบัติทางแสงและพลาสมอนิกส์ระดับนาโน (Nanophotonics & Plasmonics)",
      hours: "2 / 2",
      clos: ["CLO 1", "CLO 2"],
      exam: false,
      topics: [
        "อันตรกิริยาของแสงกับโครงสร้างนาโน การเลื่อนไปทางสีน้ำเงิน (Blue Shift) ในควอนตัมดอท",
        "การสั่นพ้องพลาสมอนที่พื้นผิวเฉพาะที่ (LSPR) ในอนุภาคโลหะนาโน (Au, Ag)"
      ],
      lab: "ปฏิบัติการที่ 5: วิเคราะห์สเปกตรัมดูดกลืนแสง UV-Vis และคำนวณช่องว่างแถบพลังงานทางแสงด้วยวิธี Tauc Plot",
      activities: [
        "สาธิตและวิเคราะห์สเปกตรัมการดูดกลืนแสงของอนุภาคนาโนขนาดต่าง ๆ (Simulator)",
        "ฝึกวิเคราะห์ข้อมูลจากเครื่อง UV-Vis Spectrophotometer"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 5", url: "lessons/week_05.html", type: "primary" },
        { label: "🌈 3D Quantum & Optical Lab", url: "simulations/quantum_nanolab.html", type: "sim" }
      ]
    },
    {
      week: 6,
      title: "สมบัติทางไฟฟ้า แม่เหล็ก ความร้อน และทางกลระดับนาโน",
      hours: "2 / 2",
      clos: ["CLO 1", "CLO 2", "CLO 4"],
      exam: false,
      topics: [
        "การขนส่งอิเล็กตรอนแบบบอลลิสติก (Ballistic Transport) และปรากฏการณ์การบล็อกแบบคูลอมบ์ (Coulomb Blockade)",
        "ภาวะซูเปอร์พาราแมกเนติก (Superparamagnetism) ของอนุภาคแม่เหล็กนาโน สมบัติความร้อนและทางกล"
      ],
      lab: "ปฏิบัติการที่ 6: การทดลองศึกษาของไหลแม่เหล็กนาโน (Ferrofluid) ภายใต้สนามแม่เหล็กและการวัดสมบัติทางกายภาพ",
      activities: [
        "ปฏิบัติการทดลองกลุ่ม (Collaborative Learning)",
        "ทดสอบย่อยครั้งที่ 1 (เนื้อหาสัปดาห์ที่ 1–6)"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 6", url: "lessons/week_06.html", type: "primary" }
      ]
    },
    {
      week: 7,
      title: "การสังเคราะห์และขึ้นรูปโครงสร้างนาโน: แนวทาง Top-Down และ PVD",
      hours: "2 / 2",
      clos: ["CLO 1", "CLO 2"],
      exam: false,
      topics: [
        "เปรียบเทียบแนวทาง Top-Down และ Bottom-Up",
        "การเคลือบฟิล์มบางเชิงกายภาพ (PVD): การระเหยด้วยความร้อน, DC/RF Reactive Magnetron Sputtering และลิโทกราฟีระดับนาโน"
      ],
      lab: "ปฏิบัติการที่ 7: ปฏิบัติการจำลอง 3 มิติกระบวนการเคลือบฟิล์มบาง Reactive RF Magnetron Sputtering (วิเคราะห์ผลของความดันแก๊ส กำลังไฟฟ้า และอัตราส่วนแก๊สไวปฏิกิริยา)",
      activities: [
        "Blended Learning ร่วมกับชุดจำลอง 3D Reactive RF Magnetron Sputtering Simulator",
        "วิเคราะห์พลาสมาและอัตราการเติบโตของฟิล์มบางระดับนาโน"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 7", url: "lessons/week_07.html", type: "primary" },
        { label: "⚛️ 3D Reactive RF Magnetron Sputtering Simulator", url: "simulations/sputtering_lab.html", type: "sim" }
      ]
    },
    {
      week: 8,
      title: "การสังเคราะห์วัสดุนาโนแนวทาง Bottom-Up และสอบกลางภาค",
      hours: "2 / 2",
      clos: ["CLO 1", "CLO 2", "CLO 4"],
      exam: true,
      topics: [
        "กระบวนการตกสะกอนทางเคมี โซล-เจล (Sol-Gel) การปลูกผลึกด้วยไอเคมี (CVD) และการสังเคราะห์สีเขียว (Green Synthesis)",
        "สอบวัดผลกลางภาคเรียน (Midterm Examination)"
      ],
      lab: "ปฏิบัติการที่ 8: การสังเคราะห์อนุภาคนาโนซิงก์ออกไซด์ (ZnO) หรืออนุภาคนาโนเงิน (AgNPs) ด้วยสารสกัดพืชท้องถิ่นแบบปลอดภัย (Simulation)",
      activities: [
        "ปฏิบัติการทดลองจริงตามหลักเคมีสีเขียวและความปลอดภัยในห้องปฏิบัติการ",
        "สอบกลางภาคเรียน (วัด CLO 1 และ CLO 2 บางส่วน)"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 8", url: "lessons/week_08.html", type: "primary" }
      ]
    },
    {
      week: 9,
      title: "การวิเคราะห์โครงสร้างผลึกระดับนาโนด้วยการเลี้ยวเบนรังสีเอกซ์ (XRD)",
      hours: "2 / 2",
      clos: ["CLO 2"],
      exam: false,
      topics: [
        "หลักการกำเนิดรังสีเอกซ์ กฎการเลี้ยวเบนของแบรกก์และการระบุเฟสผลึก",
        "การขยายกว้างของพีคและการคำนวณขนาดผลึกระดับนาโนด้วยสมการเชอร์เรอร์ (Scherrer Equation)"
      ],
      lab: "ปฏิบัติการที่ 9: ปฏิบัติการจำลอง 3D XRD Crystal Structure Simulator และการคำนวณขนาดผลึกนาโนจากข้อมูล XRD จริง",
      activities: [
        "ฝึกปฏิบัติการผ่าน 3D XRD Simulator ควบคู่กับการประมวลผลกราฟการเลี้ยวเบนรังสีเอกซ์ของผงนาโนและฟิล์มบาง"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 9", url: "lessons/week_09.html", type: "primary" },
        { label: "🔬 3D XRD Crystal Structure Simulator", url: "simulations/xrd_crystal_lab.html", type: "sim" }
      ]
    },
    {
      week: 10,
      title: "กล้องจุลทรรศน์อิเล็กตรอนและกล้องจุลทรรศน์หัววัดส่องกราด (SEM, TEM, STM, AFM)",
      hours: "2 / 2",
      clos: ["CLO 2", "CLO 4"],
      exam: false,
      topics: [
        "ฟิสิกส์ของลำอิเล็กตรอน อันตรกิริยากับสสาร กำลังแยกชัดของ SEM/TEM และการวิเคราะห์ธาตุด้วย EDS",
        "หลักการแรงแวนเดอร์วาลส์และกระแสอุโมงค์ใน AFM และ STM"
      ],
      lab: "ปฏิบัติการที่ 10: การวัดการกระจายขนาดอนุภาคนาโน (Particle Size Histogram) และวิเคราะห์ความขรุขระพื้นผิวจากภาพ SEM/TEM/AFM",
      activities: [
        "Inquiry-Based Data Lab ฝึกใช้โปรแกรม ImageJ และ Python วิเคราะห์ขนาดอนุภาคระดับนาโนอย่างมีหลักสถิติ"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 10", url: "lessons/week_10.html", type: "primary" }
      ]
    },
    {
      week: 11,
      title: "นาโนเทคโนโลยีด้านพลังงานสะอาดและตัวเร่งปฏิกิริยาเชิงแสง",
      hours: "2 / 2",
      clos: ["CLO 2", "CLO 3", "CLO 4"],
      exam: false,
      topics: [
        "โซลาร์เซลล์สีย้อมไวแสง (DSSC) โซลาร์เซลล์เพอรอฟสไกต์ และวัสดุนาโนกักเก็บพลังงาน (Supercapacitors)",
        "กลไกการเร่งปฏิกิริยาด้วยแสง (Photocatalysis) ของสารกึ่งตัวนำนาโน TiO₂/ZnO ในการย่อยสลายมลพิษ"
      ],
      lab: "ปฏิบัติการที่ 11: การประกอบและวัดประสิทธิภาพโซลาร์เซลล์สีย้อมไวแสงจากสีธรรมชาติเคลือบฟิล์มนาโน TiO₂",
      activities: [
        "ปฏิบัติการเชิงประจักษ์ที่นำไปต่อยอดเป็นชุดทดลอง STEM ในโรงเรียนมัธยมศึกษา",
        "เสนอหัวข้อโครงงานสื่อนวัตกรรม"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 11", url: "lessons/week_11.html", type: "primary" }
      ]
    },
    {
      week: 12,
      title: "นาโนเซนเซอร์ และนาโนเทคโนโลยีเพื่อการเกษตรและสิ่งแวดล้อม",
      hours: "2 / 2",
      clos: ["CLO 2", "CLO 3", "CLO 4"],
      exam: false,
      topics: [
        "กลไกการทำงานของนาโนเซนเซอร์ตรวจวัดแก๊ส สารเคมี และชีวโมเลกุล",
        "การประยุกต์วัสดุนาโนและถ่านชีวภาพโครงสร้างรูพรุนนาโนในการตรวจวัดธาตุอาหารดิน การบำบัดน้ำเสีย และเกษตรอัจฉริยะ"
      ],
      lab: "ปฏิบัติการที่ 12: การศึกษาพื้นผิวไม่ชอบน้ำยิ่งยวด (Superhydrophobic / Lotus Effect) ด้วยการวัดมุมสัมผัสหยดน้ำ (Contact Angle) ผ่านกล้องสมาร์ทโฟน",
      activities: [
        "Problem-Based Learning เชื่อมโยงบริบทเกษตรกรรมและสิ่งแวดล้อมในท้องถิ่นจันทบุรีกับเทคโนโลยีนาโน"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 12", url: "lessons/week_12.html", type: "primary" }
      ]
    },
    {
      week: 13,
      title: "ความปลอดภัยทางนาโน (Nanosafety) พิษวิทยานาโน และจริยธรรม",
      hours: "2 / 2",
      clos: ["CLO 3", "CLO 4"],
      exam: false,
      topics: [
        "ช่องทางการรับสัมผัสอนุภาคนาโนเข้าสู่ร่างกาย กลไกความเป็นพิษระดับเซลล์ และผลกระทบต่อระบบนิเวศ",
        "แนวปฏิบัติความปลอดภัยในห้องปฏิบัติการนาโน มาตรฐานผลิตภัณฑ์นาโน (NanoQ) และจริยธรรมการวิจัย"
      ],
      lab: "ปฏิบัติการที่ 13: วิเคราะห์กรณีศึกษาและจัดทำคู่มือความปลอดภัยสำหรับชุดการทดลองนาโนในโรงเรียน",
      activities: [
        "Values Clarification อภิปรายประเด็นจริยธรรมและความปลอดภัย",
        "ติดตามความก้าวหน้าต้นแบบโครงงานสื่อนวัตกรรม"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 13", url: "lessons/week_13.html", type: "primary" }
      ]
    },
    {
      week: 14,
      title: "การออกแบบสื่อนวัตกรรมและกิจกรรมการเรียนรู้ฟิสิกส์เรื่องนาโนเทคโนโลยี",
      hours: "2 / 2",
      clos: ["CLO 3", "CLO 4"],
      exam: false,
      topics: [
        "การแปลงมโนทัศน์นาโนเทคโนโลยีเชิงฟิสิกส์สู่หลักสูตรวิทยาศาสตร์ระดับมัธยมศึกษา (STEM / Active Learning)",
        "การพัฒนาชุดทดลองต้นทุนต่ำ แบบจำลอง 3 มิติจากการพิมพ์ 3 มิติ สื่อ WebAR และการสร้างเครื่องมือวัดผล"
      ],
      lab: "ปฏิบัติการที่ 14: คลินิกพัฒนาและทดสอบประสิทธิภาพเบื้องต้นของสื่อนวัตกรรม/ชุดทดลองนาโนเทคโนโลยีเพื่อการสอนฟิสิกส์",
      activities: [
        "Project-Based Coaching & Peer Feedback (แลกเปลี่ยนข้อเสนอแนะเพื่อปรับปรุงชิ้นงานก่อนนำเสนอจริง)"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 14", url: "lessons/week_14.html", type: "primary" },
        { label: "🧱 3D Voxel & STL Builder", url: "simulations/voxel_lab.html", type: "sim" }
      ]
    },
    {
      week: 15,
      title: "การนำเสนอสื่อนวัตกรรมการเรียนรู้นาโนเทคโนโลยีเชิงฟิสิกส์และสรุปบทเรียน",
      hours: "2 / 2",
      clos: ["CLO 1", "CLO 2", "CLO 3", "CLO 4"],
      exam: true,
      topics: [
        "การสาธิตการจัดการเรียนรู้ (Micro-teaching) และนิทรรศการแสดงผลงานนวัตกรรมสื่อ/ชุดทดลองนาโนเทคโนโลยีสำหรับครูฟิสิกส์",
        "การสะท้อนคิดผลการเรียนรู้ (After Action Review: AAR) และการประเมินทบทวนรายวิชา",
        "สอบวัดผลปลายภาคเรียน (Final Examination)"
      ],
      lab: "ปฏิบัติการที่ 15: นำเสนอผลงานและสาธิตการสอนต่อชั้นเรียน ประเมินด้วย Rubrics, Self & Peer Assessment",
      activities: [
        "นำเสนอผลงานและสาธิตการสอนต่อชั้นเรียน ประเมินด้วย Rubrics, Self & Peer Assessment",
        "สอบปลายภาคเรียน"
      ],
      links: [
        { label: "📖 บทเรียนสัปดาห์ที่ 15", url: "lessons/week_15.html", type: "primary" }
      ]
    }
  ];

  function cloTagClass(clo) {
    if (clo === "CLO 1") return "tag-clo1";
    if (clo === "CLO 2") return "tag-clo2";
    if (clo === "CLO 3") return "tag-clo3";
    return "tag-clo4";
  }

  function renderWeeks(filter = "ALL") {
    const container = document.getElementById("weeksContainer");
    container.innerHTML = "";

    weeklyData
      .filter(item => filter === "ALL" || item.clos.includes(filter))
      .forEach((item, idx) => {
        const details = document.createElement("details");
        details.className = "week-card" + (item.exam ? " exam" : "");
        if (idx < 2 || filter !== "ALL") details.open = true;

        const cloBadges = item.clos
          .map(c => `<span class="tag ${cloTagClass(c)}">${c}</span>`)
          .join("");

        const topicsHtml = item.topics.map(t => `<li>${t}</li>`).join("");
        const actsHtml = item.activities.map(a => `<li>${a}</li>`).join("");
        const linksHtml = (item.links || [])
          .map(l => `<a class="btn-week-link ${l.type}" href="${l.url}">${l.label}</a>`)
          .join("");

        details.innerHTML = `
          <summary class="week-summary">
            <span class="week-pill">สัปดาห์ที่ ${item.week}</span>
            <span class="week-title-main">${item.title}</span>
            <div class="week-meta-right">
              <span class="week-hours">บรรยาย/ปฏิบัติ: ${item.hours} ชม.</span>
              ${cloBadges}
            </div>
          </summary>
          <div class="week-body">
            <div>
              <strong>หัวข้อบรรยาย:</strong>
              <ul>${topicsHtml}</ul>
              <div class="week-lab-box">
                <strong>🔬 ${item.lab}</strong>
              </div>
              <div class="week-links-bar">
                ${linksHtml}
              </div>
            </div>
            <div>
              <strong>กิจกรรมการเรียนรู้และสื่อที่ใช้:</strong>
              <ul>${actsHtml}</ul>
            </div>
          </div>
        `;
        container.appendChild(details);
      });
  }

  function filterWeeks(clo, btn) {
    document.querySelectorAll("#cloFilters .btn-chip").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    renderWeeks(clo);
  }

  function expandAllWeeks(openState) {
    document.querySelectorAll("details.week-card").forEach(d => {
      d.open = openState;
    });
  }

  // Highlight active section in sidebar on scroll
  const navLinks = document.querySelectorAll("#toc a");
  const sections = Array.from(navLinks).map(link => document.querySelector(link.getAttribute("href")));

  window.addEventListener("scroll", () => {
    let currentIndex = 0;
    sections.forEach((sec, i) => {
      if (sec && window.scrollY >= sec.offsetTop - 140) {
        currentIndex = i;
      }
    });
    navLinks.forEach((l, i) => l.classList.toggle("active", i === currentIndex));
  });

  renderWeeks("ALL");
</script>

</body>
</html>
"""

for target in ["deepseek_html_20261103_c76aea.html", "index.html", "tqf3_4014971.html"]:
    Path(target).write_text(HTML_CONTENT, encoding="utf-8")
    print(f"Written {target} ({len(HTML_CONTENT)} chars)")

