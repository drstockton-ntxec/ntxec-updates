"""Render each district's built web page to a PDF.

Usage (from the repo root, after build.py):
    UPDATES_DIST=$PWD python3 source/build_pdf.py 2026-12-18 [slug ...]

Writes <slug>/<date>/update.pdf next to index.html, email.html and email.txt.

Images are served from the repo instead of the network, so the PDF builds even
where ntxec.org hosts are unreachable:
  - https://updates.ntxec.org/<path>  ->  <repo root>/<path>
  - any other image                     ->  <repo root>/logos/<file name>, if present
The build stops if any image on the page fails to load, so a PDF never ships
without its district logo.
"""
import json
import os
import sys
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
DIST = Path(os.environ.get("UPDATES_DIST") or ROOT / "dist")
BRANDS = ROOT / "brands"

PRINT_CSS = """
@page { size: Letter; margin: 0.6in 0.6in 0.7in; }
body { background:#fff !important; }
.wrap { max-width:none !important; box-shadow:none !important; }
h2, h3 { break-after: avoid; }
tr, li, .district-note, .btn { break-inside: avoid; }
p { orphans: 3; widows: 3; }
.table-scroll { overflow: visible !important; }
"""

MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
        ".svg": "image/svg+xml", ".gif": "image/gif", ".webp": "image/webp"}


def local_file(url):
    u = urlparse(url)
    if u.scheme not in ("http", "https"):
        return None
    if u.hostname == "updates.ntxec.org":
        p = REPO / u.path.lstrip("/")
        if p.is_file():
            return p
    p = REPO / "logos" / Path(u.path).name
    return p if p.is_file() else None


def render(page_path, pdf_path, footer_text):
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page()
        missing = []

        def handle(route):
            req = route.request
            if req.url.startswith("file:"):
                return route.continue_()
            f = local_file(req.url)
            if f:
                return route.fulfill(path=str(f), content_type=MIME.get(f.suffix.lower(), "application/octet-stream"))
            if req.resource_type == "image":
                missing.append(req.url)
            return route.abort()

        page.route("**/*", handle)
        page.goto(page_path.resolve().as_uri(), wait_until="load")
        page.add_style_tag(content=PRINT_CSS)
        broken = page.evaluate("Array.from(document.images).filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src)")
        if broken or missing:
            browser.close()
            sys.exit(f"Image(s) did not load for {page_path}: {sorted(set(broken + missing))}\n"
                     "Put a copy of the logo in logos/ (same file name) or make its host reachable.")
        page.pdf(
            path=str(pdf_path),
            format="Letter",
            print_background=True,
            display_header_footer=True,
            header_template="<span></span>",
            footer_template=(
                '<div style="font-size:8px;color:#666;width:100%;padding:0 0.6in;display:flex;justify-content:space-between;">'
                f'<span>{footer_text}</span><span><span class="pageNumber"></span> of <span class="totalPages"></span></span></div>'
            ),
            margin={"top": "0.6in", "bottom": "0.7in", "left": "0.6in", "right": "0.6in"},
        )
        browser.close()


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    date = sys.argv[1]
    wanted = sys.argv[2:]
    for kit in sorted(BRANDS.glob("*.json")):
        b = json.loads(kit.read_text())
        if wanted and b["slug"] not in wanted:
            continue
        issue_dir = DIST / b["slug"] / date
        page_path = issue_dir / "index.html"
        if not page_path.exists():
            sys.exit(f"{page_path} not found. Run build.py first.")
        info = json.loads((issue_dir / "issue.json").read_text())
        footer = f"{b['district_name']} {b['update_name']}, {info['long_date']}"
        pdf_path = issue_dir / "update.pdf"
        render(page_path, pdf_path, footer)
        print(f"{b['district_name']}: {pdf_path}")


if __name__ == "__main__":
    main()
