# odyssey_fti

This repo includes a small utility to convert PDFs to raw text for use with Copilot and other tooling.

## PDF to raw text conversion

When you have a PDF in your workspace (e.g., `fti_odyssey_page.pdf`), you can convert it to a `.txt` file:

1. Ensure dependencies:
	- Option A: Install Poppler's `pdftotext` CLI (preferred)
	- Option B: Install `pdfminer.six` via pip

2. Run the converter:

	bash
	python tools/pdf_to_text.py <path/to/input.pdf> [path/to/output.txt]

Examples:

	bash
	# Preferred (pdftotext)
	python tools/pdf_to_text.py fti_odyssey_page.pdf
	# Explicit output path
	python tools/pdf_to_text.py fti_odyssey_page.pdf data/fti_odyssey_page.txt

### Installing dependencies (Ubuntu/Debian)

	bash
	# Option A: Poppler tools
	sudo apt update && sudo apt install -y poppler-utils

	# Option B: pdfminer.six (Python)
	python -m pip install --user pdfminer.six

The script will prefer `pdftotext` if available for best fidelity and speed, and fall back to `pdfminer.six` otherwise.

### Notes

- The `-layout` flag is used with `pdftotext` to preserve the visual arrangement. If you need reflowed text, you can modify the script to remove `-layout`.
- If the PDF isn't yet inside the workspace, place it under a known path (e.g., `./docs/fti_odyssey_page.pdf`) and run the converter with that path.

## PDF to HTML (with images and tables)

If you need images and table-like layout preserved, export the PDF to an HTML bundle:

```bash
bash tools/pdf_to_html.sh fti_odyssey_page.pdf
```

This will produce a directory like `fti_odyssey_page_html/` containing `index.html` and an `images/` subfolder with extracted images.

Dependencies (Ubuntu/Debian):

```bash
sudo apt update && sudo apt install -y poppler-utils
```

Advanced options:
- The script uses `pdftohtml -c -noframes -zoom 1.5` for better fidelity. You can adjust the zoom in the script if desired.
- `pdfimages -all` extracts embedded images at original quality into `images/`.

Alternative: PDF to Markdown with images (experimental)
- Tools like `pandoc` or `pdf2md` can attempt to convert to Markdown. Fidelity for tables varies. If you want this, let me know and I can wire up a markdown converter.
# odyssey_fti