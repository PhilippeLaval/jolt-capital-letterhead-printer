#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SRC_DIR="$SCRIPT_DIR/src"
VENV_DIR="$SCRIPT_DIR/.venv"

echo "=== JOLT CAPITAL Letterhead PDF Service - Installer ==="
echo ""

# 1. Create venv and install Python dependencies
echo "1/3  Setting up Python environment..."
if [ ! -d "$VENV_DIR" ]; then
    python3 -m venv "$VENV_DIR"
fi
source "$VENV_DIR/bin/activate"
pip install -q reportlab pypdf
echo "     Dependencies OK."

# 2. Generate the letterhead overlay PDF
echo "2/3  Generating letterhead overlay PDF..."
python3 "$SRC_DIR/generate_overlay.py"

# 3. Create and install the PDF Service workflow
echo "3/3  Installing PDF Service..."
python3 "$SRC_DIR/create_pdf_service.py"

echo ""
echo "=== Installation complete! ==="
echo ""
echo "To use:"
echo "  1. Open any application and press Cmd+P (Print)"
echo "  2. Click the 'PDF' dropdown button (bottom-left of the print dialog)"
echo "  3. Select 'Save as JOLT CAPITAL Letterhead'"
echo "  4. Choose where to save the file"
echo "  5. The PDF will open in Preview with the letterhead applied"
