# Presskit 2026

PDF 16:9 de 9 páginas con el lenguaje visual de la web (fondo oscuro con rejilla y ondas, Syne 800 + JetBrains Mono, marcas de registro, títulos de sección en vertical). Sin índice, por decisión del dueño. Se genera: **no se edita el PDF a mano, se edita aquí y se ejecuta `build.sh`**.

## Cómo se genera
`build.sh` → `make_fonts.py` (fuentes estáticas de `assets/fonts/`) → `gen_assets.py` (imágenes desde `source/`, nunca del PDF) → `make_pages.py` (HTML `build/presskit.html`) → Chrome headless (`--print-to-pdf`, PDF etiquetado) → `finish.py` (marcadores, metadatos, idioma). Salida: `build/ESTOCASTIC_PRESSKIT_2026.pdf` (carpeta `build/` ignorada por git).

```bash
python3 -m venv .venv-presskit && .venv-presskit/bin/pip install pillow pymupdf fonttools brotli   # una vez
PRESSKIT_PY=.venv-presskit/bin/python presskit/build.sh
```
Necesita Google Chrome en `/Applications` y `source/` (originales; gitignorada).

## Qué sale de dónde
- **Textos:** `artists.json` (bios, enlaces, `links_extra`), `content.json` (definición, manifiesto, párrafo de fiestas, vídeos de PNC), `releases.json` (mixes, de más nuevo a más viejo por `date`), `links.json` y `site.json` (contacto). Cambiar ahí cambia web y PDF.
- **Páginas:** portada · manifiesto · integrantes ×2 · eventos (carteles) · eventos (vídeos de PNC) · mixes · contacto · foto de grupo. Cada sección lleva su título numerado en vertical en el margen izquierdo (`.vt` en `press.css`).
- **Orden de integrantes:** `ORDER` en `make_pages.py` (Tangente, Akagat, KLIM, Neøpreno). Carteles: Yin Gathering y después `source/fiestas/07…01` (el orden de la web).
- **Estilo:** `press.css` (mismos tokens que `assets/style.css`). Las ondas replican `assets/bg.js` en un fotograma fijo por página (`waves()`).
- **Figura del manifiesto:** `hairline.svg` = la figura de contornos de About, capturada como vector. Si cambia en la web: `presskit/grab_hairline.sh`.
- **Portada/contacto:** `symbol.png`; el logo en morado original se tiñe en `gen_assets.py` (`logo-tint.png`).

## Si se añade algo
- Más mixes: solo `releases.json` (+ portada en `source/releases/`); la rejilla de 6×2 de `.rels` admite 12, para más hay que cambiar la rejilla (o pasar a otra página) y `TOTAL`.
- Más integrantes o páginas: revisar `TOTAL` (número de páginas), los números de `page(n, …)` y los marcadores de `finish.py`.
- Las páginas miden 1280×720 px (= 960×540 pt): el texto de interfaz usa solo 11/12/13 px como la web.
