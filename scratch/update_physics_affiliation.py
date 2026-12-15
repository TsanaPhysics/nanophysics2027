#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Update Instructor and Student Affiliations to:
- อาจารย์ผู้สอน: ผศ.ดร.ชีวะ ทัศนา สาขาวิชาฟิสิกส์ คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยราชภัฏรำไพพรรณี
- กลุ่มผู้เรียน: นักศึกษาสาขาวิชาฟิสิกส์
"""
import os
import re

ROOT = "/Users/chewathassana/Downloads/nanophysics2027"

SKIP_DIRS = {'.git', '__pycache__', 'node_modules', '_backup_before_nanolab3d', '_backup_before_nanolab3d_v2', '_backup_before_nanolab3d_v3', '_backup_before_nanolab3d_v4', '_backup_before_nanolab3d_v5', '_backup_before_nanolab3d_v6'}

REPLACEMENTS = [
    # 1. Instructor affiliation
    ("ผศ.ดร.ชีวะ ทัศนา สาขาวิชาฟิสิกส์", "ผศ.ดร.ชีวะ ทัศนา สาขาวิชาฟิสิกส์"),
    ("ผศ.ดร.ชีวะ ทัศนา สาขาวิชาฟิสิกส์", "ผศ.ดร.ชีวะ ทัศนา สาขาวิชาฟิสิกส์"),
    ("สาขาวิชาฟิสิกส์", "สาขาวิชาฟิสิกส์"),
    ("Physics Program", "Physics Program"),
    
    # 2. Student curriculum / affiliation
    ("สาขาวิชาฟิสิกส์", "สาขาวิชาฟิสิกส์"),
    ("สาขาวิชาฟิสิกส์", "สาขาวิชาฟิสิกส์"),
    ("สาขาวิชาฟิสิกส์", "สาขาวิชาฟิสิกส์"),
    ("สาขาวิชาฟิสิกส์", "สาขาวิชาฟิสิกส์"),
    ("นักศึกษาสาขาวิชาฟิสิกส์", "นักศึกษาสาขาวิชาฟิสิกส์"),
    ("ประธานสาขาวิชาฟิสิกส์", "ประธานสาขาวิชาฟิสิกส์"),
]

updated_files = []

for r, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith('.')]
    for fname in files:
        if fname.startswith('.') or fname.endswith(('.png', '.jpg', '.webp', '.pdf', '.docx', '.ico', '.webmanifest')):
            continue
        fpath = os.path.join(r, fname)
        try:
            with open(fpath, 'r', encoding='utf-8') as f:
                content = f.read()
        except UnicodeDecodeError:
            continue

        orig = content
        for old, new in REPLACEMENTS:
            if old in content:
                content = content.replace(old, new)

        if content != orig:
            with open(fpath, 'w', encoding='utf-8') as f:
                f.write(content)
            updated_files.append(os.path.relpath(fpath, ROOT))

print(f"Updated {len(updated_files)} files:")
for u in updated_files:
    print(f"  - {u}")
