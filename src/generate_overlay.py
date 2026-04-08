#!/usr/bin/env python3
"""Generate a single-page A4 letterhead overlay PDF with JOLT CAPITAL branding.

The overlay contains:
- Header: Jolt Capital logo (top-left)
- Footer: Company legal information (centered)

This overlay is meant to be composited onto every page of a printed document.
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(SCRIPT_DIR, "..", "assets")
LOGO_PATH = os.path.join(ASSETS_DIR, "jolt_capital_logo.png")
OUTPUT_PATH = os.path.join(ASSETS_DIR, "letterhead_overlay.pdf")

# Page dimensions (A4)
PAGE_W, PAGE_H = A4  # 210mm x 297mm

# Margins from the DOTX template (converted from twips: 1 twip = 1/1440 inch = 0.0176mm)
MARGIN_LEFT = 17.8 * mm
MARGIN_RIGHT = 17.2 * mm
MARGIN_TOP = 25 * mm
MARGIN_BOTTOM = 18 * mm
HEADER_FROM_TOP = 5 * mm  # header position from top edge
FOOTER_FROM_BOTTOM = 13.9 * mm  # footer position from bottom edge

# Logo dimensions from template (EMU to mm: 1 EMU = 1/914400 inch)
LOGO_W = 1076325 / 914400 * 25.4 * mm  # ~29.9mm
LOGO_H = 676275 / 914400 * 25.4 * mm   # ~18.8mm

# Footer text
FOOTER_LINES = [
    "JOLT CAPITAL",
    "Société par actions simplifiée au capital social de 497 631 Euros",
    "Siège Social : 56-58, rue de Ponthieu, 75008 PARIS",
    "RCS PARIS B 535 249 387 – Agrément AMF : GP-12000004",
]

# Dark navy color matching the JOLT CAPITAL branding
DARK_NAVY = Color(0.1, 0.12, 0.2)


def generate_overlay(output_path=OUTPUT_PATH):
    c = canvas.Canvas(output_path, pagesize=A4)

    # --- White mask: header zone ---
    # Covers the top of the page so any content behind the header is hidden
    c.setFillColorRGB(1, 1, 1)
    c.rect(0, PAGE_H - MARGIN_TOP, PAGE_W, MARGIN_TOP, fill=1, stroke=0)

    # --- White mask: footer zone ---
    c.rect(0, 0, PAGE_W, MARGIN_BOTTOM, fill=1, stroke=0)

    # --- Header: Logo top-left ---
    logo_x = MARGIN_LEFT
    logo_y = PAGE_H - HEADER_FROM_TOP - LOGO_H
    c.drawImage(LOGO_PATH, logo_x, logo_y, width=LOGO_W, height=LOGO_H,
                preserveAspectRatio=True, mask="auto")

    # --- Footer: Centered text lines ---
    c.setFont("Helvetica", 6.5)  # Close to Franklin Gothic Book 8pt at print scale
    c.setFillColor(DARK_NAVY)

    line_height = 9  # points between lines
    # Position the footer block so it's centered at FOOTER_FROM_BOTTOM
    total_footer_height = len(FOOTER_LINES) * line_height
    footer_base_y = FOOTER_FROM_BOTTOM + total_footer_height / 2

    center_x = PAGE_W / 2
    for i, line in enumerate(FOOTER_LINES):
        y = footer_base_y - i * line_height
        c.drawCentredString(center_x, y, line)

    c.save()
    return output_path


if __name__ == "__main__":
    path = generate_overlay()
    print(f"Letterhead overlay generated: {path}")
