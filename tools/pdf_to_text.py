#!/usr/bin/env python3
"""
Simple PDF to raw text converter.

Usage:
  python tools/pdf_to_text.py <input.pdf> [output.txt]

If output is omitted, it will write alongside the input with a .txt extension.

Notes:
- Prefers pdftotext (Poppler) if available for best fidelity and speed.
- Falls back to pdfminer.six if pdftotext is not found.
"""

import os
import shutil
import subprocess
import sys


def use_pdftotext(input_pdf: str, output_txt: str) -> bool:
    """Try converting using the pdftotext CLI. Returns True on success."""
    if shutil.which("pdftotext") is None:
        return False
    try:
        # -layout preserves text layout better; remove if you prefer flowed text
        subprocess.run([
            "pdftotext", "-layout", input_pdf, output_txt
        ], check=True)
        return True
    except subprocess.CalledProcessError:
        return False


def use_pdfminer(input_pdf: str, output_txt: str) -> bool:
    """Fallback conversion using pdfminer.six."""
    try:
        from pdfminer.high_level import extract_text
    except Exception as e:
        sys.stderr.write(
            "pdfminer.six is not available. Install with: pip install pdfminer.six\n"
        )
        return False

    try:
        text = extract_text(input_pdf)
        with open(output_txt, "w", encoding="utf-8") as f:
            f.write(text or "")
        return True
    except Exception as e:
        sys.stderr.write(f"pdfminer failed: {e}\n")
        return False


def main():
    if len(sys.argv) < 2:
        print("Usage: python tools/pdf_to_text.py <input.pdf> [output.txt]")
        sys.exit(1)

    input_pdf = sys.argv[1]
    if not os.path.isfile(input_pdf):
        print(f"Input file not found: {input_pdf}")
        sys.exit(1)

    if len(sys.argv) >= 3:
        output_txt = sys.argv[2]
    else:
        base, _ = os.path.splitext(input_pdf)
        output_txt = base + ".txt"

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_txt) or ".", exist_ok=True)

    # Try pdftotext first, then pdfminer
    if use_pdftotext(input_pdf, output_txt):
        print(f"Converted with pdftotext -> {output_txt}")
        return
    if use_pdfminer(input_pdf, output_txt):
        print(f"Converted with pdfminer.six -> {output_txt}")
        return

    print("Failed to convert PDF. Ensure either 'pdftotext' is installed or install 'pdfminer.six'.")
    sys.exit(2)


if __name__ == "__main__":
    main()
