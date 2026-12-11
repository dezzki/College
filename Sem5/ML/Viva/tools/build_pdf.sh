#!/usr/bin/env bash
# Build a print-ready PDF from the study guide using headless Chrome.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STEM="${1:-ML_Viva_Study_Guide}"
HTML="$ROOT/$STEM.html"
PDF="$ROOT/$STEM.pdf"
CHROME="${CHROME:-google-chrome}"

if ! command -v "$CHROME" >/dev/null 2>&1; then
  echo "ERROR: $CHROME not found" >&2
  exit 1
fi
if [[ ! -f "$HTML" ]]; then
  echo "ERROR: $HTML not found. Build it first (tools/build.py or tools/build_focus.py)." >&2
  exit 1
fi

TMP_PROFILE="$(mktemp -d /tmp/opencode/chrome-profile.XXXXXX)"
trap 'rm -rf "$TMP_PROFILE"' EXIT

"$CHROME" \
  --headless=new \
  --disable-gpu \
  --no-sandbox \
  --hide-scrollbars \
  --user-data-dir="$TMP_PROFILE" \
  --run-all-compositor-stages-before-draw \
  --virtual-time-budget=15000 \
  --no-pdf-header-footer \
  --print-to-pdf="$PDF" \
  "file://$HTML?pdf=1" 2>&1 | grep -vE 'Fontconfig|dbus|DevTools|GPU|sandbox' || true

if [[ ! -s "$PDF" ]]; then
  echo "ERROR: PDF was not produced" >&2
  exit 1
fi

python3 - "$PDF" <<'PY'
import os, sys, tempfile
from pypdf import PdfReader, PdfWriter

p = sys.argv[1]
r = PdfReader(p)
pages = list(r.pages)

# Chrome occasionally emits a trailing blank page; drop trailing blanks.
removed = 0
while len(pages) > 1 and not (pages[-1].extract_text() or "").strip():
    pages.pop()
    removed += 1

if removed:
    fd, tmp = tempfile.mkstemp(suffix=".pdf", dir=os.path.dirname(p))
    os.close(fd)
    w = PdfWriter()
    for pg in pages:
        w.add_page(pg)
    with open(tmp, "wb") as fh:
        w.write(fh)
    os.replace(tmp, p)

print(f"PDF: {p}")
print(f"Pages: {len(pages)}" + (f" (trimmed {removed} blank)" if removed else ""))
print(f"Size: {os.path.getsize(p)/1024/1024:.2f} MB")
PY
