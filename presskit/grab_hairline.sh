#!/bin/zsh
# Refreshes presskit/hairline.svg: the About page's symbol figure (Hairline), captured as it rests, as a vector.
# Only needed if the figure on the web changes (assets/hairline/symbol.js). Needs Google Chrome and python3.
set -e
cd "$(dirname "$0")/.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT=8199
python3 -m http.server $PORT >/dev/null 2>&1 &
SRV=$!
trap "kill $SRV 2>/dev/null" EXIT
sleep 1
timeout 90 "$CHROME" --headless=new --disable-gpu --window-size=1280,900 --virtual-time-budget=6000 \
  --dump-dom http://localhost:$PORT/about/ 2>/dev/null > /tmp/estocastic_about_dom.html
python3 - <<'EOF'
import re
h = open("/tmp/estocastic_about_dom.html").read()
m = re.search(r'<svg viewBox="0 0 400 320".*?</svg>', h, re.S)
assert m, "figure not found in the About page"
open("presskit/hairline.svg", "w").write(m.group(0))
print("hairline.svg", len(m.group(0)) // 1024, "KB")
EOF
