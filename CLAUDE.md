# esτocasτic — estocastic.xyz

Web del colectivo de música electrónica esτocasτic (Barcelona). Estática y bilingüe: **ES en `/`, EN en `/en/`**. Alojada en GitHub Pages (rama `main`, raíz, `CNAME` estocastic.xyz). Dominio en Namecheap. El HTML publicado está en el repo y lo genera Python: **no se edita a mano, se edita `build.py`/JSON/`assets/` y se ejecuta `python3 build.py`**.

Idioma de trabajo con el dueño (Sewa): español, mensajes cortos y directos.

## Cómo funciona
- `build.py` (Python + Pillow) genera todas las páginas desde `site.json`, `events.json`, `artists.json`, `releases.json`, `content.json`, `links.json`. Textos EN con sufijo `_en`; los textos de interfaz están en los diccionarios `T["es"]`/`T["en"]` de `build.py`.
- `assets/style.css`, `assets/app.js` (menú, lightbox), `assets/bg.js` (fondo generativo + color variable del logo).
- `source/` (**gitignorada**) = originales; `media/` = salida optimizada (**sí se sube**). Estructura de `source/` en la cabecera de `build.py`. Para ver el sitio en local: `python3 build.py && python3 -m http.server 8000`.
- `media_base` en `site.json`: vacío = mismas rutas del dominio; más adelante puede apuntar a `https://media.estocastic.xyz` (Cloudflare R2).
- Despliegue: commit + `git push origin main`; Pages tarda 1–2 min. Los commits de Claude llevan el trailer `Co-Authored-By`.
- Secretos: nunca guardar tokens en el repo ni pegarlos en mensajes de commit.

## Secciones (menú, en este orden)
ABOUT · RADIO · EVENTS · COMMUNITY · AGENCY, más (orden: qué es → música → fiestas → fotos → contratar; SHOP entraría entre COMMUNITY y AGENCY) `/linktree/` (bio de Instagram, sin enlace en el menú) y un enlace "✉ CONTACTO" en la barra.
- **Radio:** mixes (las 12 piezas actuales, de más nueva a más vieja por `date`; para añadir uno: entrada en `releases.json` + portada `source/releases/elixir-NN.jpg`) y vídeos (shows de PNC). Portadas en `source/releases/` (hi-res, 1200 px de salida). Los vídeos van con una columna menos que los mixes y la misma altura. **Label** (releases) aún sin releases: la primera sale en enero de 2027 y entonces vuelve al menú (la descripción del home ya dice «colectivo y label»). `/label/` redirige a `/radio/`.
- **About:** solo definición + manifiesto (`content.json`).
- **Shop:** oculta hasta que haya tienda (`"hidden_sections": ["shop"]` en `site.json`; quitarla de la lista la devuelve al menú, al home y al sitemap). `/shop/` redirige al home.
- **Agency:** tarjetas solo con el nombre del artista (sin rol). Ficha por artista: bio, retrato 4:5, extras, botones SoundCloud e Instagram (`links`) y mixes (`links_extra`).
- **Events:** muro de carteles. El cartel de un evento con fotos enlaza a `/community/<slug>/`; los demás se abren en lightbox (zoom al pasar el ratón / clic).
- **Community:** fotos y vídeo de los eventos que ya tienen (Yin Gathering). Vídeo: `events.json` → `video` (src, crédito); archivo en `media/<slug>/video.mp4`. El aviso de retirada de fotos va **en el pie de página**, no bajo el título.

## Decisiones tomadas (respetar)
- Todos los eventos ya han pasado. **Yang Alchemy se canceló: no debe aparecer en ningún sitio** (`"cancelled": true` en `events.json`; no mostrar "cancelado").
- **Sin subtítulos/introducciones innecesarias** bajo los títulos de página (Radio, Agency, Events, Community). Solo lo imprescindible.
- Contacto accesible en toda la web (nav + pie). Actualmente `estocastic.sound@gmail.com`; cambiará a `contact@estocastic.xyz` cuando exista el reenvío (cambiar `contact` en `site.json`).
- Linktree: primero el **último mix** (automático: el release más reciente por `date` en `releases.json`, etiqueta `last_mix` en `T`; no hay que tocar `links.json`), luego Web (el botón **destacado**, `"primary"` en `links.json`), SoundCloud, Instagram y Contacto. No incluye "Radio · Mixes".
- **Símbolo:** el home y `/linktree/` usan `symbol.png` (cromado); al hacer clic cambia de color y da una vuelta (`bg.js` + `.mark.spin`). `/about/` lleva el símbolo como figura de contornos en 3D estilo Hairline ("superposición": siete láminas del símbolo; la de abajo es la marca recta y fija, y encima suben las demás giradas en espiral, unidas por hilos discontinuos; aparece así, girada, y al «observarla» con el cursor las siete se alinean y se cierran sobre la de abajo, en onda desde la capa tocada (la que se ilumina); al salir se vuelve a abrir desde esa misma capa. Sin tour automático en escritorio; en pantallas táctiles (sin hover) da una sola vuelta de reclamo al entrar en pantalla; a la derecha del manifiesto en escritorio, debajo en móvil). Fuente en `assets/hairline/` (`kernel.js` del proyecto MIT lucasmarkes/hairline + `LICENSE`, y `symbol.js` = la figura); `build.py` → `make_symbol_figure()` los une en `assets/hairline-symbol.js` (generado, se sube) y `about_page` lo carga con `scripts=`. HTML/CSS: `#hl-symbol`, `.about-cols`, `.hl-fig`, `.hl-stage` (colores atados a `--h`). `symbol.svg` es el trazado plano (de `LOGOS 2/PNG/Logos 2D/símbolo blanco.png`) del que salen los contornos. Los `.brk` necesitan `position:relative` (no `static`) o sus esquinas se salen de la página. El logo-palabra sigue en PNG.
- Fondo generativo `bg.js`: ondas que se aplanan junto al cursor y con ripples al clic; respeta `prefers-reduced-motion`. Color del logo y símbolo por visita: ~50 % el morado original, resto aleatorio; clic en el símbolo cambia de color; se guarda en `sessionStorage`.
- Imágenes siempre en alta resolución desde los originales (carpetas MIXTAPES, CARTELES, FOTACAS del usuario y la exportación de Instagram), nunca desde el press kit PDF (ahí están comprimidas). Carteles en 5/7 con `object-fit: contain`; retratos de artista 4:5 `cover`.
- **Vocabulario** en `GLOSSARY.md`: **Mix** (set publicado por esτocasτic) ≠ **Release** (lanzamiento del label); **Elixir** es la serie única de mixes, numerada 001–012 (antes «esτocasτic presents» y «Mix»); **Integrante** = **residente** = los cuatro artistas de **Agency**; **Invitado** = quien toca sin ser integrante. En `releases.json` los mixes siguen llamándose «release»: es un nombre heredado, no se renombra.
- **Efectos visuales de la web** (pedido «visuales más vistosos»): son efectos CSS/JS/canvas, no vídeos de `VISUALS/` ni nada en el PDF (el PDF va por mail a clubes, ligero). Objetivo: que la identidad se note en los primeros segundos y llevar a Agency o Radio, sin retener. **Alcance: solo home y linktree** (más el fondo común `bg.js`); Radio, Agency, Events, Community y About no se tocan. Idea: conectar lo que ya existe desde «observar colapsa la onda». El dueño eligió los tres, siempre activos y sin selector: **Mezcla** (los faders `.ch` del home —y los enlaces `.lk` del linktree, al pasar el cursor o tocar— escalan la amplitud de las ondas del fondo); **Brillo** (el símbolo cromado se inclina hacia el cursor o el dedo con un reflejo que se mueve, y un destello al entrar en pantalla; en táctil solo actúa al arrastrar sobre el símbolo, el scroll no lo inclina); **Oleaje** (faders y enlaces flotan ±5 px con la onda más cercana y se quedan quietos al observarlos). Se conserva el clic del símbolo (color + vuelta). Implementación: `assets/fx.js` + ganchos `EST_BG.gain/tick/at` en `bg.js` + `.mk`/`.glint` en `style.css`; `build.py` carga `fx.js` con `scripts=` solo en `home_page` y `links_page` (ES y EN). Reglas que se mantienen: sin librerías nuevas; `prefers-reduced-motion` (Brillo y Oleaje quietos, Mezcla apagada en el linktree y fija según los faders en el home) y equivalente táctil; como mucho 5 KB comprimidos de JS extra por página (hoy ≈2,6 KB), 60 fps y pausa con la pestaña oculta. Comprobado en Chrome (ratón y móvil emulado, 60 fps); sin probar en un móvil real ni en el navegador de Instagram.
- Galería exclusiva de fotos analógicas en `/s/<secret>/` (noindex): oculta hasta que `site.json` tenga `endpoint` (Apps Script, ver `apps_script_correos.gs`) o se construya con `--with-gate`.

## Presskit (PDF)
Generador en `presskit/` (ver su `README.md`): HTML con el CSS/fuentes de la web → Chrome headless → PDF 16:9 de 9 páginas en `presskit/build/` (ignorada; el PDF no se sube al repo, se entrega por fuera). **No se edita el PDF a mano: se edita `presskit/` o los JSON y se ejecuta `presskit/build.sh`.**
- Textos de `artists.json`, `content.json`, `releases.json`, `links.json`, `site.json` (un cambio vale para web y PDF). Imágenes desde `source/`, nunca del PDF anterior.
- Decisiones del dueño: **Tangente va el primero** en Integrantes (`ORDER` en `make_pages.py`); **títulos de sección en vertical** en el margen izquierdo; **sin página de índice**; mixes en **una sola página, solo portadas** (sin nombres, enlazadas, de más nueva a más vieja); carteles en el orden de la web; orden de secciones 01 Manifiesto · 02 Integrantes · 03 Eventos · **04 Mixes antes que 05 PNC Radio** (sección propia) · 06 Contacto.
- Pendiente igual que en la web: carteles de Hangar48 (17 may) y Hangar48/Siroco (5 sep) en 4:5; presskit por artista (carpeta de Drive) y `contact@estocastic.xyz`.

## Identidades (no confundir)
Gato = **Akagat** (@ak__gat) · Clim = **KLIM** (@klimthe_roland) · Juangui = **Neøpreno** (@juangui.222) · Sewa = **Tangente** (@tangente.py). SoundCloud: aka-gat, klimtheroland, borauricular, senoentrecoseno. Invitados que han tocado: Avsluta, Myrcene, Colell (no están en Agency).

## Pendientes
1. **Presskit por artista:** enlace "Presskit ↗" a una carpeta de Drive pública (fotos, vídeos, PDF presskit, tech rider). El usuario prepara las carpetas; luego añadir el enlace en `artists.json` y mostrarlo en la ficha.
2. Reenvío `contact@estocastic.xyz` (Namecheap email forwarding solo funciona con DNS de Namecheap; con Cloudflare, Email Routing) y cambiar `contact` en `site.json`.
3. Cloudflare R2 (`media.estocastic.xyz`, 10 GB gratis) antes del primer evento con muchas fotos; límite de GitHub Pages ≈ 1 GB.
4. Activar la galería exclusiva: endpoint de Apps Script; página de privacidad y nombre legal del responsable (`controller` en `site.json`).
5. Cartel de Hangar48 (17 may) y Hangar48/Siroco (5 sep) solo existen en 4:5 desde Instagram; pedir originales.
6. Instagram bio → `estocastic.xyz/linktree`.
7. Posible: añadir invitados (Avsluta, Myrcene, Colell) a Agency; fotos del fotógrafo de Yin Gathering (sin crédito conocido).
