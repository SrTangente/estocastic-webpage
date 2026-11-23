#!/bin/zsh
# Builds the press kit PDF -> presskit/build/ESTOCASTIC_PRESSKIT_2026.pdf  (see README.md)
#   PRESSKIT_PY=path/to/python  (needs pillow, pymupdf, fonttools, brotli; default: python3)
set -e
cd "$(dirname "$0")"
PY=${PRESSKIT_PY:-python3}
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
mkdir -p build
"$PY" make_fonts.py
"$PY" gen_assets.py
"$PY" make_pages.py
timeout 150 "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --export-tagged-pdf --generate-pdf-document-outline \
  --run-all-compositor-stages-before-draw --virtual-time-budget=8000 \
  --print-to-pdf=build/presskit_raw.pdf "file://$PWD/build/presskit.html" 2>&1 | grep -E "bytes written" || true
"$PY" finish.py
