# JOLT CAPITAL Letterhead PDF Printer

A macOS PDF Service that adds JOLT CAPITAL letterhead (logo + legal footer) to any document printed from any application.

## How it works

When installed, a new option **"Save as JOLT CAPITAL Letterhead"** appears in the **Print > PDF** dropdown of every macOS application. Selecting it:

1. Captures the printed document as PDF
2. Scales and positions the content to fit within the letterhead safe zone
3. Overlays the JOLT CAPITAL header (logo) and footer (legal information)
4. Opens a Save dialog, then previews the result

## Installation

```bash
git clone https://github.com/PhilippeLaval/jolt-capital-letterhead-printer.git
cd jolt-capital-letterhead-printer
bash install.sh
```

The installer will:
- Create a Python virtual environment and install dependencies (`reportlab`, `pypdf`)
- Generate the letterhead overlay PDF from the logo asset
- Build and install the Automator workflow to `~/Library/PDF Services/`

### Requirements

- macOS
- Python 3

## Usage

1. Open any application and press **Cmd+P** (Print)
2. Click the **PDF** dropdown button (bottom-left of the print dialog)
3. Select **"Save as JOLT CAPITAL Letterhead"**
4. Choose where to save the file
5. The PDF opens in Preview with the letterhead applied

## Project structure

```
├── assets/
│   ├── jolt_capital_logo.png        # Logo extracted from the DOTX template
│   └── letterhead_overlay.pdf       # Generated overlay (logo + footer)
├── src/
│   ├── generate_overlay.py          # Builds the overlay PDF with reportlab
│   ├── print_with_letterhead.py     # Composites any PDF with the overlay
│   └── create_pdf_service.py        # Creates & installs the Automator workflow
├── Papier en tête JOLT CAPITAL.dotx # Original Word template (reference)
├── install.sh                       # One-command installer
└── Save as JOLT CAPITAL Letterhead.workflow/  # Automator PDF Service bundle
```

## Customization

Layout parameters are defined in `src/generate_overlay.py`:

| Parameter | Default | Description |
|-----------|---------|-------------|
| `HEADER_FROM_TOP` | 5 mm | Logo distance from top edge |
| `MARGIN_TOP` | 25 mm | Header zone height (white mask) |
| `MARGIN_BOTTOM` | 18 mm | Footer zone height (white mask) |
| `MARGIN_LEFT` | 17.8 mm | Left margin |
| `MARGIN_RIGHT` | 17.2 mm | Right margin |

After changing parameters, re-run `bash install.sh` to regenerate the overlay and reinstall the service.
