"""Genera las portadas (miniaturas) de los shorts (1080x1920) y del video largo (1280x720).

Uso: python3 portadas.py portadas.json <carpeta_trabajo> <carpeta_salida>
- portadas.json: por cada video, el clip, el segundo de la foto y los textos.
- La foto se toma del clip original (zona de la cámara del marco v2) y se centra en la cara.
Las portadas llevan la cara de Charly: NO se suben al repositorio (es público).
"""
import json, os, subprocess, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
F = lambda n: os.path.join(RAIZ, "assets/fuentes", n)
LOGO = os.path.join(RAIZ, "marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png")
NEGRO, BLANCO, LIMA = (10, 10, 10), (255, 255, 255), (215, 255, 31)
CAM = (222, 80, 646, 402)  # x, y, ancho, alto de la cámara dentro del marco v2

items = json.load(open(sys.argv[1]))
T, OUT = sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
caras = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
perfil = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_profileface.xml")


def foto(clip, seg):
    tmp = os.path.join(OUT, "_frame.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(seg), "-i", f"{T}/dl/{clip}.mp4", "-frames:v", "1",
                    "-vf", "crop={2}:{3}:{0}:{1}".format(*CAM), tmp], check=True)
    im = Image.open(tmp).convert("RGB"); os.remove(tmp)
    g = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY)
    det = list(caras.detectMultiScale(g, 1.1, 4, minSize=(60, 60))) + list(perfil.detectMultiScale(g, 1.1, 4, minSize=(60, 60)))
    if det:
        x, y, w, h = max(det, key=lambda d: d[2] * d[3])
        cx = x + w / 2
    else:
        cx = im.width * 0.5
    return im, cx


def recorte(im, cx, aspecto):
    """Recorta a todo el alto, con el ancho que pide el aspecto, centrado en la cara."""
    h = im.height; w = int(round(h * aspecto))
    if w > im.width:
        w = im.width; h = int(round(w / aspecto))
    x0 = int(min(max(cx - w / 2, 0), im.width - w))
    return im.crop((x0, 0, x0 + w, h))


def agrandar(im, w, h):
    im = im.resize((w, h), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(radius=2, percent=80, threshold=2))


def ajustar(d, texto, fuente, tam, ancho_max, min_tam=40, max_lineas=3, alto_max=None):
    """Achica la letra hasta que cada línea entre en el ancho."""
    while tam > min_tam:
        f = ImageFont.truetype(F(fuente), tam)
        lineas = partir(d, texto, f, ancho_max)
        if (all(d.textlength(l, font=f) <= ancho_max for l in lineas) and len(lineas) <= max_lineas
                and (alto_max is None or tam * 1.08 * len(lineas) <= alto_max)):
            return f, lineas
        tam -= 4
    f = ImageFont.truetype(F(fuente), min_tam)
    return f, partir(d, texto, f, ancho_max)


def partir(d, texto, f, ancho_max):
    lineas, cur = [], ""
    for p in texto.split():
        prueba = (cur + " " + p).strip()
        if d.textlength(prueba, font=f) <= ancho_max or not cur:
            cur = prueba
        else:
            lineas.append(cur); cur = p
    lineas.append(cur)
    return lineas


def logo(h):
    im = Image.open(LOGO).convert("RGBA")
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def short(it):
    W, H = 1080, 1920
    lienzo = Image.new("RGB", (W, H), NEGRO)
    d = ImageDraw.Draw(lienzo)
    lg = logo(80); lienzo.paste(lg, ((W - lg.width) // 2, 60), lg)
    d.text((W // 2, 178), "SÁBADO DE GLORIAS", font=ImageFont.truetype(F("ArchivoBlack-Regular.ttf"), 38), fill=LIMA, anchor="mm")
    # gancho
    f, lineas = ajustar(d, it["gancho"], "ArchivoBlack-Regular.ttf", 120, W - 100, alto_max=320)
    alto = f.size * 1.08
    y = 395 - alto * len(lineas) / 2 + alto / 2
    for l in lineas:
        d.text((W // 2, y), l, font=f, fill=BLANCO, anchor="mm"); y += alto
    # foto
    im, cx = foto(it["clip"], it["seg"])
    ft = agrandar(recorte(im, cx, 1080 / 1000), 1080, 1000)
    lienzo.paste(ft, (0, 590))
    d.rectangle([0, 582, W, 590], fill=LIMA)
    # tema
    d.rectangle([0, 1590, W, 1780], fill=LIMA)
    f, lineas = ajustar(d, it["tema"], "ArchivoBlack-Regular.ttf", 110, W - 80, max_lineas=1)
    d.text((W // 2, 1685), lineas[0], font=f, fill=NEGRO, anchor="mm")
    d.text((W // 2, 1840), it["artista"], font=ImageFont.truetype(F("ArchivoBlack-Regular.ttf"), 56), fill=BLANCO, anchor="mm")
    lienzo.save(os.path.join(OUT, it["archivo"] + ".jpg"), quality=92)


def largo(it):
    W, H = 1280, 720
    lienzo = Image.new("RGB", (W, H), NEGRO)
    im, cx = foto(it["clip"], it["seg"])
    ft = agrandar(recorte(im, cx, 1.0), 720, 720)
    lienzo.paste(ft, (W - 720, 0))
    # degradé de negro sobre el borde izquierdo de la foto
    grad = Image.new("L", (260, H))
    for x in range(260):
        grad.paste(int(255 * (1 - x / 259)), (x, 0, x + 1, H))
    lienzo.paste(Image.new("RGB", (260, H), NEGRO), (W - 720, 0), grad)
    d = ImageDraw.Draw(lienzo)
    lg = logo(54); lienzo.paste(lg, (48, 40), lg)
    d.text((48, 140), it["arriba"], font=ImageFont.truetype(F("ArchivoBlack-Regular.ttf"), 34), fill=LIMA)
    f, lineas = ajustar(d, it["gancho"], "ArchivoBlack-Regular.ttf", 92, 640)
    y = 200
    for l in lineas:
        d.text((48, y), l, font=f, fill=BLANCO); y += int(f.size * 1.05)
    d.text((48, y + 20), it["abajo"], font=ImageFont.truetype(F("Inter-ExtraBold.ttf"), 28), fill=(200, 200, 200))
    fv = ImageFont.truetype(F("ArchivoBlack-Regular.ttf"), 44)
    tw = d.textlength(it["sello"], font=fv)
    d.rectangle([48, 610, 48 + tw + 40, 680], fill=LIMA)
    d.text((68, 645), it["sello"], font=fv, fill=NEGRO, anchor="lm")
    lienzo.save(os.path.join(OUT, it["archivo"] + ".jpg"), quality=92)


for it in items:
    (largo if it.get("tipo") == "largo" else short)(it)
    print(it["archivo"])
