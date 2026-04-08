#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
INSTALL_HOME="$HOME/.jolt-letterhead"

echo "=== JOLT CAPITAL Letterhead PDF Service - Installer ==="
echo ""

# 1. Copy project to permanent location
echo "1/4  Installing to $INSTALL_HOME ..."
if [ -d "$INSTALL_HOME" ]; then
    rm -rf "$INSTALL_HOME"
fi
mkdir -p "$INSTALL_HOME"
cp -R "$SCRIPT_DIR/src" "$SCRIPT_DIR/assets" "$INSTALL_HOME/"

# 2. Create venv and install Python dependencies
echo "2/4  Setting up Python environment..."
python3 -m venv "$INSTALL_HOME/.venv"
source "$INSTALL_HOME/.venv/bin/activate"
pip install -q reportlab pypdf
echo "     Dependencies OK."

# 3. Generate the letterhead overlay PDF
echo "3/4  Generating letterhead overlay PDF..."
python3 "$INSTALL_HOME/src/generate_overlay.py"

# 4. Create and install the PDF Service workflow
echo "4/4  Installing PDF Service..."
python3 "$INSTALL_HOME/src/create_pdf_service.py"

echo ""
echo "=== Installation complete! ==="
echo ""
echo "Project installed to: $INSTALL_HOME"
echo "You can safely delete the cloned repo."
echo ""
echo "To use:"
echo "  1. Open any application and press Cmd+P (Print)"
echo "  2. Click the 'PDF' dropdown button (bottom-left of the print dialog)"
echo "  3. Select 'Save as JOLT CAPITAL Letterhead'"
echo "  4. Choose where to save the file"
echo "  5. The PDF will open in Preview with the letterhead applied"
echo ""
echo "To uninstall:"
echo "  rm -rf ~/.jolt-letterhead"
echo "  rm -rf ~/Library/PDF\\ Services/Save\\ as\\ JOLT\\ CAPITAL\\ Letterhead.workflow"
