# -*- coding: utf-8 -*-
"""Chrome's raw PDF -> final PDF: clean bookmarks, metadata, language, title in the window bar."""
import sys
from pathlib import Path
import pymupdf as fitz

B = Path(__file__).resolve().parent / "build"
doc = fitz.open(B / "presskit_raw.pdf")
cat = doc.pdf_catalog()

# bookmarks: section -> first page (keep in step with make_pages.py)
doc.set_toc([[1, "Portada", 1], [1, "01. Manifiesto", 2], [1, "02. Integrantes", 3],
             [1, "03. Eventos", 5], [1, "04. Mixes", 6], [1, "05. PNC Radio", 7], [1, "06. Contacto", 8], [1, "Foto de grupo", 9]])
doc.set_metadata({"title": "esτocasτic · Press kit 2026", "author": "esτocasτic",
                  "subject": "Press kit 2026 del colectivo de música electrónica esτocasτic (Barcelona)",
                  "keywords": "esτocasτic, press kit, música electrónica, Barcelona", "creator": "estocastic.xyz", "producer": ""})
doc.xref_set_key(cat, "Lang", "(es-ES)")
doc.xref_set_key(cat, "ViewerPreferences", "<</DisplayDocTitle true>>")
out = B / "ESTOCASTIC_PRESSKIT_2026.pdf"
doc.save(out, garbage=3, deflate=True)

d = fitz.open(out)
links = sum(len(p.get_links()) for p in d)
print(f"{out.name}: {d.page_count} pages, {links} links, {out.stat().st_size / 1e6:.1f} MB")
if d.page_count != 9:
    sys.exit("expected 9 pages")
