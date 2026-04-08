#!/usr/bin/env python3
"""Composite a PDF with the JOLT CAPITAL letterhead overlay.

Usage:
    print_with_letterhead.py <input.pdf> [output.pdf]

If output is omitted, the result is saved next to the input with a
"_JOLT" suffix. A file dialog also opens to let the user choose the
save location.
"""

import os
import sys
import subprocess
from pypdf import PdfReader, PdfWriter, Transformation, PageObject
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OVERLAY_PATH = os.path.join(SCRIPT_DIR, "..", "assets", "letterhead_overlay.pdf")

# Safe content zone (must match generate_overlay.py)
PAGE_W, PAGE_H = A4
HEADER_ZONE = 25 * mm     # reserved at top for logo
FOOTER_ZONE = 18 * mm     # reserved at bottom for legal text
SAFE_H = PAGE_H - HEADER_ZONE - FOOTER_ZONE


def apply_letterhead(input_path, output_path):
    overlay_reader = PdfReader(OVERLAY_PATH)
    overlay_page = overlay_reader.pages[0]

    reader = PdfReader(input_path)
    writer = PdfWriter()

    for page in reader.pages:
        src_w = float(page.mediabox.width)
        src_h = float(page.mediabox.height)

        # Scale to fit the safe zone between header and footer, +10% boost
        scale = min(SAFE_H / src_h, PAGE_W / src_w) * 1.10

        scaled_w = src_w * scale
        scaled_h = src_h * scale

        # Center horizontally, top-align just below header zone
        tx = (PAGE_W - scaled_w) / 2
        ty = (PAGE_H - HEADER_ZONE) - scaled_h

        new_page = PageObject.create_blank_page(width=PAGE_W, height=PAGE_H)

        # Place scaled content
        new_page.merge_transformed_page(
            page,
            Transformation().scale(scale, scale).translate(tx, ty),
        )

        # Overlay letterhead on top (white masks + logo + footer)
        new_page.merge_page(overlay_page)

        writer.add_page(new_page)

    with open(output_path, "wb") as f:
        writer.write(f)


def default_output_path(input_path):
    base, ext = os.path.splitext(input_path)
    return f"{base}_JOLT{ext}"


def pick_save_location(suggested_name):
    """Use osascript to show a native Save dialog and return the chosen path."""
    script = f'''
    set savePath to POSIX path of (choose file name with prompt "Save letterhead PDF as:" default name "{suggested_name}")
    return savePath
    '''
    try:
        result = subprocess.run(
            ["osascript", "-e", script],
            capture_output=True, text=True, timeout=120
        )
        if result.returncode == 0 and result.stdout.strip():
            path = result.stdout.strip()
            if not path.lower().endswith(".pdf"):
                path += ".pdf"
            return path
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    return None


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <input.pdf> [output.pdf]", file=sys.stderr)
        sys.exit(1)

    input_path = sys.argv[1]

    if not os.path.exists(input_path):
        print(f"Error: Input file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    if not os.path.exists(OVERLAY_PATH):
        print("Generating letterhead overlay...", file=sys.stderr)
        from generate_overlay import generate_overlay
        generate_overlay()

    if len(sys.argv) >= 3:
        output_path = sys.argv[2]
    else:
        suggested = os.path.basename(default_output_path(input_path))
        output_path = pick_save_location(suggested)
        if not output_path:
            output_path = default_output_path(input_path)

    apply_letterhead(input_path, output_path)
    print(f"Saved: {output_path}", file=sys.stderr)

    # Open the result in Preview
    subprocess.run(["open", output_path])


if __name__ == "__main__":
    main()
