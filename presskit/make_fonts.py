# -*- coding: utf-8 -*-
"""Static TTF instances of the web's fonts (Syne 800, JetBrains Mono 400) + build/fonts.css.

Chrome embeds variable fonts in a PDF as Type 3 (worse rendering in some viewers); static TrueType
instances are embedded as proper CID TrueType. Needs fonttools + brotli (to read the woff2 files).
"""
import re
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "build"
(OUT / "fonts_static").mkdir(parents=True, exist_ok=True)

FACES = {("Syne", 800): "syne", ("JetBrains Mono", 400): "jetbrains-mono"}   # the only weights the press kit uses
SUBSETS = ("latin", "latin-ext", "greek")

for (fam, wght), name in FACES.items():
    for sub in SUBSETS:
        f = TTFont(ROOT / "assets" / "fonts" / f"{name}-{sub}.woff2")
        if "fvar" in f:
            f = instancer.instantiateVariableFont(f, {"wght": wght}, inplace=False)
        f.flavor = None
        f.save(OUT / "fonts_static" / f"{name}-{sub}.ttf")

css = (ROOT / "assets" / "fonts.css").read_text()
rules = []
for m in re.finditer(r"/\* (greek|latin-ext|latin) \*/\s*@font-face \{(.*?)\}", css, re.S):
    sub, body = m.groups()
    fam = re.search(r"font-family: '([^']+)'", body).group(1)
    w = int(re.search(r"font-weight: *(\d+)", body).group(1))
    if (fam, w) not in FACES:
        continue
    ur = re.search(r"unicode-range: ([^;]+);", body).group(1)
    rules.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};"
                 f"src:url(fonts_static/{FACES[(fam, w)]}-{sub}.ttf) format('truetype');unicode-range:{ur}}}")
assert len(rules) == 6, len(rules)
(OUT / "fonts.css").write_text("\n".join(rules) + "\n")
print("fonts ok:", len(rules), "faces")
