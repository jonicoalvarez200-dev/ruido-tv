"""Busca imágenes en Wikimedia Commons y guarda candidatos con sus créditos.

Uso: python3 buscar_imagenes.py <carpeta> <clave> "<búsqueda>" [cantidad]
Guarda <carpeta>/<clave>_NN.jpg, <carpeta>/<clave>.json (título, autor, licencia, enlace)
y una hoja de contactos <carpeta>/<clave>_hoja.jpg para elegir.
"""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from PIL import Image, ImageDraw

UA = {"User-Agent": "RuidoTV-clips/1.0 (uso editorial)"}
carpeta, clave, q = sys.argv[1], sys.argv[2], sys.argv[3]
n = int(sys.argv[4]) if len(sys.argv) > 4 else 12
os.makedirs(carpeta, exist_ok=True)


def bajar(url):
    """Baja con pausas: Wikimedia pide no hacer muchas consultas seguidas."""
    for intento in range(6):
        try:
            time.sleep(1.5)
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(10 * (intento + 1))
    raise RuntimeError("Wikimedia sigue limitando: " + url)


def api(params):
    return json.loads(bajar("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)))


r = api({"action": "query", "generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6,
         "gsrlimit": n, "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 1280, "format": "json"})
pags = sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
limpiar = lambda s: re.sub("<[^>]+>", "", s or "").strip()
datos, thumbs = [], []
for i, p in enumerate(pags):
    ii = p["imageinfo"][0]
    md = ii.get("extmetadata", {})
    f = os.path.join(carpeta, f"{clave}_{i:02d}.jpg")
    try:
        open(f, "wb").write(bajar(ii.get("thumburl") or ii["url"]))
        im = Image.open(f).convert("RGB"); im.save(f, quality=92)
    except Exception as e:
        print("error", p["title"], e); continue
    datos.append({"archivo": os.path.basename(f), "titulo": p["title"], "autor": limpiar(md.get("Artist", {}).get("value")),
                  "licencia": md.get("LicenseShortName", {}).get("value", ""), "enlace": ii["descriptionurl"],
                  "ancho": im.width, "alto": im.height})
    t = im.copy(); t.thumbnail((300, 300)); c = Image.new("RGB", (300, 330), (20, 20, 20)); c.paste(t, ((300 - t.width) // 2, 0))
    ImageDraw.Draw(c).text((6, 305), f"{i} {im.width}x{im.height} {datos[-1]['licencia'][:20]}", fill=(255, 255, 0))
    thumbs.append(c)
json.dump(datos, open(os.path.join(carpeta, f"{clave}.json"), "w"), ensure_ascii=False, indent=1)
if thumbs:
    cols = 6; filas = (len(thumbs) + cols - 1) // cols
    hoja = Image.new("RGB", (300 * cols, 330 * filas))
    for i, t in enumerate(thumbs):
        hoja.paste(t, ((i % cols) * 300, (i // cols) * 330))
    hoja.save(os.path.join(carpeta, f"{clave}_hoja.jpg"), quality=80)
print(clave, len(datos))
