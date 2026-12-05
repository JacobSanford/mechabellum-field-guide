"""Print rendered pages to PDF with headless Chrome or Chromium."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

SHEETS = {
    "print/intents.html": "mechabellum-intents.pdf",
    "print/threats.html": "mechabellum-threat-counters.pdf",
    "print/unit-counters.html": "mechabellum-unit-counters.pdf",
    "print/upgrades.html": "mechabellum-upgrades.pdf",
}
CANDIDATES = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser")


class PdfError(Exception):
    pass


def find_chrome() -> str:
    explicit = os.environ.get("MFG_CHROME")
    if explicit:
        return explicit
    for name in CANDIDATES:
        found = shutil.which(name)
        if found:
            return found
    raise PdfError("no Chrome or Chromium found; set MFG_CHROME to the browser binary")


def print_pdfs(site: Path, dist: Path) -> list[Path]:
    chrome = find_chrome()
    dist.mkdir(parents=True, exist_ok=True)
    written = []
    for page, pdf_name in SHEETS.items():
        src = (site / page).resolve()
        if not src.exists():
            raise PdfError(f"{src} does not exist; run the build first")
        target = (dist / pdf_name).resolve()
        cmd = [
            chrome,
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={target}",
            src.as_uri(),
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.returncode != 0 or not target.exists():
            raise PdfError(f"Chrome failed for {page}: {result.stderr.strip()}")
        written.append(target)
    return written
