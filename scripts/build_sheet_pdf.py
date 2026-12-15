"""Build the print-ready ELEC 221 formula sheet PDFs from the built notes reader.

Writes into the deployment folder (dist/vercel-notes/dist):
- ELEC221-formula-sheet.pdf      the 4 sheet pages, one per US Letter page
- ELEC221-formula-sheet-2up.pdf  ONE sheet of paper: pages 1-2 side by side on the front, 3-4 on the back
                                  (landscape Letter, set to print two-sided, flip on the short edge, no scaling)

Steps: serve the built reader locally, print ?sheet=circuits to PDF with Chrome (playwright-core from
frontend/node_modules), then lay two pages on each landscape sheet with PyMuPDF.

Run after scripts/build_notes_site.py (which calls this at the end):
    uv run python scripts/build_sheet_pdf.py
"""

import functools
import http.server
import os
import subprocess
import sys
import threading
from pathlib import Path

import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
FRONTEND = ROOT / "frontend"
ASSETS = ROOT / "dist" / "vercel-notes" / "dist"
FULL_PDF = ASSETS / "ELEC221-formula-sheet.pdf"
TWO_UP_PDF = ASSETS / "ELEC221-formula-sheet-2up.pdf"

CHROME_CANDIDATES = [
    os.environ.get("OPENLECTURE_CHROME", ""),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
]

PRINT_JS = r"""
const { chromium } = require(process.argv[2]);
(async () => {
  const [, , , url, out, chrome] = process.argv;
  const browser = await chromium.launch({ executablePath: chrome });
  const page = await browser.newPage();
  await page.goto(url, { waitUntil: 'networkidle' });
  await page.waitForSelector('.paper-sheet[data-side="4"] .paper-col', { timeout: 30000 });
  await page.waitForTimeout(1500);
  await page.emulateMedia({ media: 'print' });
  await page.pdf({ path: out, format: 'Letter', printBackground: true, preferCSSPageSize: true });
  await browser.close();
})().catch((e) => { console.error('SHEET_PDF_ERROR ' + (e && e.stack || e)); process.exit(1); });
"""


class _Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def _serve(directory):
    handler = functools.partial(_Handler, directory=str(directory))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def _chrome():
    for path in CHROME_CANDIDATES:
        if path and Path(path).exists():
            return path
    raise SystemExit("build_sheet_pdf: no Chrome or Edge found. Set OPENLECTURE_CHROME to a Chromium browser path.")


def print_pages():
    server = _serve(ASSETS)
    try:
        url = f"http://127.0.0.1:{server.server_address[1]}/?sheet=circuits"
        playwright = str(FRONTEND / "node_modules" / "playwright-core")
        script = ASSETS.parent / "_print_sheet.cjs"
        script.write_text(PRINT_JS, encoding="utf-8")
        try:
            subprocess.run(["node", str(script), playwright, url, str(FULL_PDF), _chrome()], check=True)
        finally:
            script.unlink(missing_ok=True)
    finally:
        server.shutdown()


def two_up():
    """Pages 1-2 on the front of one landscape sheet, 3-4 on the back."""
    src = fitz.open(FULL_PDF)
    if src.page_count != 4:
        raise SystemExit(f"build_sheet_pdf: expected 4 sheet pages, got {src.page_count}. Check the sheet fits each page.")
    inch = 72
    sheet_w, sheet_h = 11 * inch, 8.5 * inch
    scale = 0.62  # a bit under half size, so the outer edges clear a printer's ~0.25 in dead zone
    w, h = 8.5 * inch * scale, 11 * inch * scale
    gap = sheet_w - 2 * w - 2 * 0.12 * inch
    top = (sheet_h - h) / 2
    out = fitz.open()
    for first in (0, 2):
        page = out.new_page(width=sheet_w, height=sheet_h)
        left = fitz.Rect(0.12 * inch, top, 0.12 * inch + w, top + h)
        right = fitz.Rect(left.x1 + gap, top, left.x1 + gap + w, top + h)
        page.show_pdf_page(left, src, first)
        page.show_pdf_page(right, src, first + 1)
    # Ask the printer for two-sided, flipped on the short edge (right for landscape), at 100% size.
    cat = out.pdf_catalog()
    out.xref_set_key(cat, "ViewerPreferences", "<</Duplex/DuplexFlipShortEdge/PrintScaling/None/NumCopies 1>>")
    out.set_metadata({"title": "ELEC 221 Final Formula Sheet (2 pages per side, two-sided)"})
    out.save(TWO_UP_PDF, garbage=3, deflate=True)


def main():
    if not (ASSETS / "index.html").exists():
        raise SystemExit("build_sheet_pdf: build the notes reader first (scripts/build_notes_site.py).")
    print_pages()
    two_up()
    print(f"Formula sheet PDFs: {FULL_PDF.name} (4 pages), {TWO_UP_PDF.name} (1 sheet, two-sided).")


if __name__ == "__main__":
    sys.exit(main())
