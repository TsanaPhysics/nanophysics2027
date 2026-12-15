#!/bin/bash
# =======================================================================
# Multi-Pass Clean Build Pipeline for RBRU Nanophysics Textbook
# ตามมาตรฐาน รศ. คุณภาพดีมาก (Academic B5: 176 x 250 mm)
# =======================================================================

set -e

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
cd "$DIR"

echo "=========================================================="
echo "📚 Starting Multi-Pass Compilation for Nanophysics Textbook"
echo "=========================================================="

echo "[1/4] Running XeLaTeX Pass 1 (Extract structure & .idx)..."
/Library/TeX/texbin/xelatex -interaction=nonstopmode main.tex > /dev/null

echo "[2/4] Generating Bilingual Subject Index with MakeIndex..."
/Library/TeX/texbin/makeindex main.idx

echo "[3/4] Running XeLaTeX Pass 2 (Merge TOC, LOF, LOT & Index)..."
/Library/TeX/texbin/xelatex -interaction=nonstopmode main.tex > /dev/null

echo "[4/4] Running XeLaTeX Pass 3 (Finalizing Cross-References)..."
/Library/TeX/texbin/xelatex -interaction=nonstopmode main.tex > /dev/null

MASTER_PDF="Physical_Nanotechnology_RBRU_Textbook.pdf"
cp main.pdf "$MASTER_PDF"
cp main.pdf "../../$MASTER_PDF"

echo "=========================================================="
echo "🎉 Textbook Compilation Completed Successfully!"
echo "Master PDF: $DIR/$MASTER_PDF"
echo "Root Copy : $DIR/../../$MASTER_PDF"
PAGES=$(/usr/local/bin/pdfinfo "$MASTER_PDF" 2>/dev/null | grep Pages | awk '{print $2}' || /usr/bin/mdls -name kMDItemNumberOfPages "$MASTER_PDF" 2>/dev/null | awk '{print $3}' || echo "N/A")
SIZE=$(ls -lh "$MASTER_PDF" | awk '{print $5}')
echo "Total Pages: $PAGES pages | File Size: $SIZE"
echo "=========================================================="

