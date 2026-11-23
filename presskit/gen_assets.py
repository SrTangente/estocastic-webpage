import json, shutil
from pathlib import Path
from PIL import Image, ImageOps
HERE = Path(__file__).resolve().parent
R = str(HERE.parent) + "/"
O = str(HERE / "build" / "img") + "/"
Path(O).mkdir(parents=True, exist_ok=True)
LANCZOS = getattr(Image, "Resampling", Image).LANCZOS

def save(im, name, q=88):
    im = im.convert("RGB"); im.save(O + name, "JPEG", quality=q, optimize=True, progressive=True)

# portraits 4:5 (the sources are already 4:5)
for s in ("tangente", "akagat", "klim", "neopreno"):
    im = ImageOps.exif_transpose(Image.open(f"{R}source/artists/{s}.jpg"))
    im = ImageOps.fit(im, (720, 900), LANCZOS, centering=(.5, .35))
    save(im, f"{s}.jpg")

# posters: keep full image (no crop), height 1000
posters = {"yin": "source/posters/yin-gathering.jpg"}
for n in range(1, 8): posters[f"f{n:02d}"] = f"source/fiestas/{n:02d}.jpg"
for k, p in posters.items():
    im = ImageOps.exif_transpose(Image.open(R + p))
    w, h = im.size; im = im.resize((round(w * 1000 / h), 1000), LANCZOS)
    save(im, f"poster-{k}.jpg", 86)

# release covers 600x600
for r in json.load(open(R + "releases.json")):
    im = ImageOps.exif_transpose(Image.open(f"{R}source/releases/{r['cover']}.jpg"))
    save(ImageOps.fit(im, (600, 600), LANCZOS), f"cover-{r['id']}.jpg")

# radio thumbs as they are
for t in ("ginsengboy", "klim", "e5g0000", "memory-palace", "ona"):
    shutil.copy(f"{R}source/radio/{t}.jpg", f"{O}radio-{t}.jpg")

# group photo: exact 16:9, 1920x1080
im = ImageOps.exif_transpose(Image.open(R + "source/about/group.jpg"))
save(ImageOps.fit(im, (1920, 1080), LANCZOS), "group.jpg", 88)

# symbol (chrome) as is; logo white as is + tinted logo (the web tints it with the live hue; here the original purple)
shutil.copy(R + "symbol.png", O + "symbol.png"); shutil.copy(R + "symbol-white.png", O + "symbol-white.png")
shutil.copy(R + "logo.png", O + "logo.png")
lg = Image.open(R + "logo.png").convert("RGBA")
a = lg.split()[3]
tint = Image.new("RGBA", lg.size, (176, 160, 244, 255)); tint.putalpha(a)
tint.save(O + "logo-tint.png")
print("ok")
