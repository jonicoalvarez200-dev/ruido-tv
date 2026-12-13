"""Genera los fondos fijos (PNG) para shorts verticales y video largo horizontal.
Uso: python3 fondos.py <carpeta_salida>
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
F = lambda n: os.path.join(RAIZ, "assets/fuentes", n)
LOGO = os.path.join(RAIZ, "marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png")
ISO = os.path.join(RAIZ, "marca/02-logos/v1/isotipo-lima.png")
NEGRO, BLANCO, LIMA, GRIS = (10, 10, 10), (255, 255, 255), (215, 255, 31), (42, 42, 42)
out = sys.argv[1]
os.makedirs(out, exist_ok=True)

def logo(h):
    im = Image.open(LOGO).convert("RGBA")
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)

def iso(h):
    im = Image.open(ISO).convert("RGBA")
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)

def barras(d, w, y0, alto, paso, color):
    import math
    for i, x in enumerate(range(0, w, paso)):
        h = int(alto * (0.25 + 0.75 * abs(math.sin(i * 0.7) * math.cos(i * 0.23))))
        d.rectangle([x, y0 + alto - h, x + paso // 2, y0 + alto], fill=color)

# ---------- SHORT 1080x1920 ----------
# Hueco de cámara: 1080x810 en y=470 (se pinta encima en ffmpeg)
W, H = 1080, 1920
im = Image.new("RGB", (W, H), NEGRO)
d = ImageDraw.Draw(im)
barras(d, W, 1780, 140, 18, (30, 36, 10))
lg = logo(84); im.paste(lg, ((W - lg.width) // 2, 70), lg)
d.text((W // 2, 190), "SÁBADO DE GLORIAS", font=ImageFont.truetype(F("ArchivoBlack-Regular.ttf"), 40), fill=LIMA, anchor="mm")
# marco lima alrededor de la cámara
d.rectangle([0, 462, W - 1, 470 + 810 + 7], outline=LIMA, width=8)
# zócalo
y = 1600
d.rounded_rectangle([60, y, W - 60, y + 130], 18, fill=GRIS)
ic = iso(86); im.paste(ic, (82, y + 22), ic)
d.text((190, y + 22), "CHARLY MORENO", font=ImageFont.truetype(F("ArchivoBlack-Regular.ttf"), 44), fill=BLANCO)
d.text((190, y + 80), "Sábados 14 a 18 h · LV7 Radio Tucumán", font=ImageFont.truetype(F("Inter-SemiBold.ttf"), 30), fill=LIMA)
d.text((W // 2, 1790), "RUIDO TV · Hacemos ruido.", font=ImageFont.truetype(F("Inter-SemiBold.ttf"), 30), fill=(170, 170, 170), anchor="mm")
im.save(os.path.join(out, "fondo-short.png"))

# ---------- LARGO 1920x1080 ----------
# Hueco de cámara: 1344x836 en x=288, y=118
W, H = 1920, 1080
im = Image.new("RGB", (W, H), NEGRO)
d = ImageDraw.Draw(im)
barras(d, W, 990, 90, 16, (30, 36, 10))
lg = logo(64); im.paste(lg, (40, 28), lg)
d.text((W // 2, 46), "SÁBADO DE GLORIAS", font=ImageFont.truetype(F("ArchivoBlack-Regular.ttf"), 44), fill=BLANCO, anchor="mm")
d.text((W // 2, 92), "LAS HISTORIAS DETRÁS DE LAS CANCIONES", font=ImageFont.truetype(F("Inter-ExtraBold.ttf"), 24), fill=LIMA, anchor="mm")
d.rectangle([280, 110, 288 + 1344 + 7, 118 + 836 + 7], outline=LIMA, width=8)
d.text((W - 40, 46), "Sábados 14 a 18 h", font=ImageFont.truetype(F("Inter-SemiBold.ttf"), 26), fill=BLANCO, anchor="rm")
d.text((W - 40, 82), "LV7 Radio Tucumán", font=ImageFont.truetype(F("Inter-SemiBold.ttf"), 26), fill=LIMA, anchor="rm")
im.save(os.path.join(out, "fondo-largo.png"))
print("ok")
