#!/usr/bin/env bash
# Convert a PDF to an HTML bundle preserving images and table-like layout.
# Requires: pdftohtml (Poppler), pdfimages (Poppler)
# Usage:
#   bash tools/pdf_to_html.sh <input.pdf> [output_dir]
# If output_dir is omitted, it will create <input_basename>_html next to the input.

set -euo pipefail

if [[ $# -lt 1 ]];
then
  echo "Usage: bash tools/pdf_to_html.sh <input.pdf> [output_dir]" >&2
  exit 1
fi

INPUT_PDF="$1"
if [[ ! -f "$INPUT_PDF" ]]; then
  echo "Input file not found: $INPUT_PDF" >&2
  exit 1
fi

if [[ $# -ge 2 ]]; then
  OUT_DIR="$2"
else
  base="${INPUT_PDF%.*}"
  OUT_DIR="${base}_html"
fi

mkdir -p "$OUT_DIR"

# Check dependencies
if ! command -v pdftohtml >/dev/null 2>&1; then
  echo "pdftohtml not found. Install poppler-utils (apt install poppler-utils)." >&2
  exit 2
fi
if ! command -v pdfimages >/dev/null 2>&1; then
  echo "pdfimages not found. Install poppler-utils (apt install poppler-utils)." >&2
  exit 2
fi

# Extract images (optional but gives best fidelity)
mkdir -p "$OUT_DIR/images"
pdfimages -all "$INPUT_PDF" "$OUT_DIR/images/img"

# Convert PDF to HTML preserving layout; -c creates complex output (CSS), -noframes avoids frames
# -zoom 1.5 can improve fidelity at the cost of size; adjust as needed
pdftohtml -c -noframes -zoom 1.5 "$INPUT_PDF" "$OUT_DIR/index.html"

echo "HTML exported to: $OUT_DIR/index.html"
echo "Images extracted to: $OUT_DIR/images/"
