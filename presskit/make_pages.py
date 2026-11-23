# -*- coding: utf-8 -*-
"""Press kit as HTML pages in the web's visual language -> build/presskit.html (printed to PDF by Chrome; see README.md)."""
import json, math, html
from pathlib import Path
HERE = Path(__file__).resolve().parent          # presskit/
R = str(HERE.parent) + "/"                       # repo root
B = HERE / "build"                               # generated: html, images, fonts, pdf
artists = {a["slug"]: a for a in json.load(open(R + "artists.json"))}
content = json.load(open(R + "content.json"))
releases = json.load(open(R + "releases.json"))
site = json.load(open(R + "site.json"))
links = json.load(open(R + "links.json"))
CONTACT = site["contact"]
TOTAL = 9
e = html.escape

# ---------------------------------------------------------------- drawing helpers
def waves(t, W=1280, H=720, h=0):
    """The web's background waves (bg.js), one frozen frame."""
    hue = (270 + h) % 360
    out = []
    for i in range(7):
        base = H * (i + .7) / (7 + .4)
        amp, f, sp = 22 + i * 3, .0035 + i * .0007, .35 + i * .07
        pts, x = [], 0
        while x <= W + 8:
            a = amp * math.sin(x * f + t * sp + i * 1.7) + amp * .55 * math.sin(x * f * 2.3 - t * sp * 1.3 + i)
            pts.append(f"{'M' if x == 0 else 'L'}{x} {base + a:.1f}")
            x += 8
        out.append(f'<path d="{" ".join(pts)}" fill="none" stroke="hsl({(hue + i * 9) % 360} 80% 68%)" '
                   f'stroke-opacity="{.17 + i * .015:.3f}" stroke-width="1.1"/>')
    return "".join(out)

def backdrop(n, t):
    grid = "".join(f"M{x} 0V720" for x in range(0, 1281, 48)) + "".join(f"M0 {y}H1280" for y in range(0, 721, 48))
    return f'''<svg class="bgsvg" width="1280" height="720" viewBox="0 0 1280 720" aria-hidden="true">
<defs>
<radialGradient id="va{n}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="translate({.12*1280} {-.05*720}) scale({1.2*1280} {.8*720})"><stop offset="0" stop-color="#e8b04b" stop-opacity=".09"/><stop offset=".55" stop-color="#e8b04b" stop-opacity="0"/></radialGradient>
<radialGradient id="vb{n}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="translate({.88*1280} {1.05*720}) scale({1.2*1280} {.9*720})"><stop offset="0" stop-color="#8b93ff" stop-opacity=".11"/><stop offset=".55" stop-color="#8b93ff" stop-opacity="0"/></radialGradient>
</defs>
<rect width="1280" height="720" fill="#0a0a0d"/>
<path d="{grid}" stroke="#f1ede6" stroke-opacity=".032" stroke-width="1" fill="none"/>
<rect width="1280" height="720" fill="url(#va{n})"/><rect width="1280" height="720" fill="url(#vb{n})"/>
{waves(t)}
<rect x="80" y="0" width="1" height="720" fill="#2a2a33"/><rect x="1199" y="0" width="1" height="720" fill="#2a2a33"/>
</svg>'''

def ruler(w=1080, big=60, small=12):
    s = "".join(f"M{x + .5} 0V4" for x in range(0, w, small))
    b = "".join(f"M{x + .5} 0V9" for x in range(0, w, big))
    return (f'<svg class="ruler" width="{w}" height="9" viewBox="0 0 {w} 9" aria-hidden="true">'
            f'<rect width="{w}" height="1" fill="#3a3a46"/><path d="{s}" stroke="#3a3a46"/><path d="{b}" stroke="#8b8b97"/></svg>')

def sec_ruler(w=1080):
    s = "".join(f"M{x + .5} 2V7" for x in range(0, w, 10))
    return (f'<svg class="sruler" width="{w}" height="7" viewBox="0 0 {w} 7" aria-hidden="true">'
            f'<path d="{s}" stroke="#3a3a46"/><rect y="6" width="{w}" height="1" fill="#3a3a46"/></svg>')

def brk(inner, cls=""):
    return f'<div class="brk {cls}">{inner}<i class="c tl"></i><i class="c tr"></i><i class="c bl"></i><i class="c br"></i></div>'

# ---------------------------------------------------------------- page chrome
def chrome(n, section, code, title=None, acc="var(--text)", cover=False, num=""):
    strip = (f'<div class="strip" aria-hidden="true"><span>EST—2026</span><span>{section}</span>'
             f'<span>{code}</span><span>41.39 N · 2.17 E</span></div>')
    head = ""
    if not cover:
        head = (f'<div class="bar"><a class="brand" href="#p1" aria-label="esτocasτic · portada"><img src="img/logo.png" alt="esτocasτic"></a>'
                f'<span class="barr"><span class="mut">PRESS KIT 2026</span>'
                f'<a class="contact" href="mailto:{CONTACT}">CONTACTO</a></span></div>{ruler()}')
    ttl = (f'<h1 class="vt">{num}. {title}</h1><i class="vtbar" style="background:{acc}"></i>') if title else ""
    foot = (f'<div class="foot">{ruler()}<div class="footrow"><a class="mut" href="https://www.instagram.com/estocastic_/">@estocastic_</a>'
            f'<span class="slogan">Let waveforms collapse</span>'
            f'<span class="mut">{("%02d / %02d" % (n, TOTAL)) if not cover else "BARCELONA"}</span></div></div>')
    return head, strip, ttl, foot

def page(n, section, code, body, title=None, acc="var(--text)", cover=False, t=None, label="", num=""):
    head, strip, ttl, foot = chrome(n, section, code, title, acc, cover, num)
    t = n * 3.1 if t is None else t
    return f'''<section class="page{' cover' if cover else ''}" id="p{n}" aria-label="{e(label or title or section)}">
{backdrop(n, t)}
{head}
<header class="pagehead"><span class="cross" aria-hidden="true"></span>{strip}</header>
{ttl}
{body}
{foot}
</section>'''

# ---------------------------------------------------------------- pages
pages = []

# 1 cover
pages.append(page(1, "PRESS KIT", "PK01 · 0.00", f'''
<div class="hero"><img class="mark" src="img/symbol.png" alt="Símbolo de esτocasτic"><h1 class="logo"><img src="img/logo-tint.png" alt="esτocasτic"></h1>
<p class="micro">PRESS KIT · 2026</p></div>''', cover=True, t=2.0, label="Portada"))

# 3 manifiesto (+ the symbol as hairline figure, the way About shows it)
svg = (HERE / "hairline.svg").read_text().replace('aria-hidden="true"', 'aria-hidden="true" preserveAspectRatio="xMidYMid meet"', 1)
ab = content["about"]
paras = "".join(f"<p>{e(p)}</p>" for p in ab["manifesto"])
pages.append(page(2, "MANIFIESTO/01", "AB107 · 0.19", f'''
<div class="content aboutc"><div class="atxt">
<div class="defn"><b>{e(ab["term"])}</b><i>{e(ab["etym"])}</i><span>{e(ab["def"])}</span></div>
<div class="prose">{paras}</div></div>
<aside class="hl-fig">{brk('<div class="hl-stage" role="img" aria-label="Símbolo de esτocasτic">' + svg + '</div>')}</aside></div>''',
    title="Manifiesto", num="01", acc="var(--text)", t=5.5))

# 4-5 integrantes (Tangente first)
ORDER = ["tangente", "akagat", "klim", "neopreno"]
def arow(slug):
    a = artists[slug]
    ps = a["bio"].split("\n\n")
    btns = [("Instagram", a["links"]["instagram"]), ("SoundCloud", a["links"]["soundcloud"])] + \
           [(x["label"], x["url"]) for x in a.get("links_extra", [])]
    b = "".join(f'<a class="btn" href="{e(u)}">{e(l)}</a>' for l, u in btns)
    return f'''<article class="arow">{brk(f'<img src="img/{slug}.jpg" alt="Retrato de {e(a["name"])}">', "ph4")}
<div class="at"><div class="ah"><h2>{e(a["name"])}</h2><div class="btns">{b}</div></div>
<div class="cols">{"".join(f"<p>{e(p)}</p>" for p in ps)}</div></div></article>'''
pages.append(page(3, "INTEGRANTES/02", "AG135 · 0.31", f'<div class="content artc">{arow(ORDER[0])}{arow(ORDER[1])}</div>',
                  title="Integrantes", num="02", acc="var(--yin)", t=9.2))
pages.append(page(4, "INTEGRANTES/02", "AG136 · 0.33", f'<div class="content artc">{arow(ORDER[2])}{arow(ORDER[3])}</div>',
                  title="Integrantes", num="02", acc="var(--yin)", t=13.4, label="Integrantes (2)"))

# 6 eventos: web order = Yin Gathering first, then the party posters newest to oldest
posters = ["yin"] + [f"f{n:02d}" for n in range(7, 0, -1)]
walls = "".join(f'<div class="pw">{brk(f"""<img src="img/poster-{k}.jpg" alt="Cartel de fiesta esτocasτic {i + 1:02d}">""")}</div>' for i, k in enumerate(posters))
pages.append(page(5, "EVENTOS/03", "EV121 · 0.25", f'''
<div class="content evc"><div class="wall">{walls}</div>
<div class="evtxt"><h2>Fiestas Estocastic</h2><p>{e(content["about"]["parties"])}</p></div></div>''',
    title="Eventos", num="03", acc="var(--yang)", t=16.9))

# 7 eventos: PNC radio shows
vids = "".join(f'<a class="vid" href="{e(v["url"])}"><div class="art">{brk(f"""<img src="img/radio-{v["thumb"]}.jpg" alt="Vídeo en PNC Radio: {e(v["title"])}">""")}<span class="play">PLAY</span></div>'
               f'<div class="cap"><span>{e(v["title"])}</span></div></a>' for v in content["radio"])
pages.append(page(6, "EVENTOS/03", "EV122 · 0.27", f'''
<div class="content vc"><div class="vids">{vids}<div class="pnc"><b>PNC Radio</b></div></div></div>''',
    title="Eventos", num="03", acc="var(--yang)", t=20.3, label="Eventos (2): PNC Radio"))

# 8 mixes: covers only, newest first (names are on the covers)
rels = sorted(releases, key=lambda r: r["date"], reverse=True)
covers = "".join(f'<a class="rel" href="{e(r["url"])}" aria-label="{e((r["series"] + " " + r["num"]).strip())} · {e(r["title"])}">'
                 f'{brk(f"""<img src="img/cover-{r["id"]}.jpg" alt="Portada: {e(r["title"])}">""")}</a>' for r in rels)
pages.append(page(7, "MIXES/04", "RA114 · 0.22", f'<div class="content rc"><div class="rels">{covers}</div></div>',
                  title="Mixes", num="04", acc="var(--yin)", t=23.8))

# 9 contacto (linktree rows)
def lk(l):
    u = l["url"].replace("{contact}", CONTACT)
    if u == "/": u = site["domain"]
    sub = l["sub"].replace("{contact}", CONTACT)
    return f'<a class="lk{" primary" if l.get("primary") else ""}" href="{e(u)}"><span class="l">{e(l["label"])}</span><span class="s">{e(sub)}</span></a>'
pages.append(page(8, "CONTACTO/05", "CT105 · 0.40", f'''
<div class="content cc"><div class="lklist">{"".join(lk(l) for l in links)}</div>
<div class="cmark">{brk('<img src="img/symbol.png" alt="">')}</div></div>''', title="Contacto", num="05", acc="var(--text)", t=27.1))

# 10 closing photo
pages.append(page(9, "ESTOCASTIC & FRIENDS", "PK10 · 0.99", f'''
<div class="content gc">{brk('<img src="img/group.jpg" alt="Foto de grupo de esτocasτic y amigos">')}</div>''', t=30.6, label="Foto de grupo"))

CSS = (HERE / "press.css").read_text()
doc = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>esτocasτic · Press kit 2026</title>
<meta name="author" content="esτocasτic"><meta name="description" content="Press kit 2026 del colectivo de música electrónica esτocasτic (Barcelona)">
<link rel="stylesheet" href="fonts.css"><style>{CSS}</style></head><body>
{"".join(pages)}
</body></html>'''
(B / "presskit.html").write_text(doc)
print("pages", len(pages), "bytes", len(doc))
