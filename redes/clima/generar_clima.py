"""Placa de pronóstico (1080x1350). Uso: python3 redes/clima/generar_clima.py redes/clima/<fecha>
Lee <carpeta>/clima.json y la foto de <carpeta>/fotos/. Regla 6: sin fuentes ni créditos en la placa."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = Path(__file__).resolve().parents[2]
F = RAIZ / "assets" / "fuentes"
NEGRO, BLANCO, LIMA, GRIS = "#0A0A0A", "#FFFFFF", "#D7FF1F", "#2A2A2A"
W, H, M = 1080, 1350, 72
f = lambda n, t: ImageFont.truetype(str(F / n), t)

def main(c):
    c = Path(c); d = json.loads((c / "clima.json").read_text(encoding="utf-8"))
    im = Image.new("RGB", (W, H), NEGRO)
    alto = 560
    foto = Image.open(c / "fotos" / d["foto"]).convert("RGB")
    im.paste(ImageOps.fit(foto, (W, alto), Image.LANCZOS, centering=(0.5, 0.35)), (0, 0))
    g = Image.new("L", (1, 240))
    for y in range(240): g.putpixel((0, y), int(255 * y / 239))
    im.paste(Image.new("RGB", (W, 240), NEGRO), (0, alto - 240), g.resize((W, 240)))
    im = im.convert("RGBA"); dr = ImageDraw.Draw(im)
    logo = Image.open(RAIZ / "marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png").convert("RGBA")
    logo = logo.resize((int(logo.width * 70 / logo.height), 70), Image.LANCZOS)
    im.alpha_composite(logo, (M, 48))
    y = alto - 110
    fe = f("Inter-ExtraBold.ttf", 32); et = d["etiqueta"]
    dr.rectangle([M, y, M + dr.textlength(et, font=fe) + 36, y + 56], fill=LIMA)
    dr.text((M + 18, y + 9), et, font=fe, fill=NEGRO)
    dr.text((M, y + 78), d["titulo"], font=f("ArchivoBlack-Regular.ttf", 84), fill=BLANCO)
    y = alto + 90
    for dia in d["dias"]:
        dr.line([M, y, W - M, y], fill=GRIS, width=2)
        dr.text((M, y + 26), dia["dia"], font=f("ArchivoBlack-Regular.ttf", 40), fill=LIMA)
        dr.text((M, y + 82), dia["cielo"], font=f("Inter-Regular.ttf", 34), fill=BLANCO)
        ft = f("ArchivoBlack-Regular.ttf", 60)
        tx = f'{dia["max"]}°'; w = dr.textlength(tx, font=ft)
        dr.text((W - M - w, y + 22), tx, font=ft, fill=BLANCO)
        fm = f("Inter-SemiBold.ttf", 28); tm = f'mín {dia["min"]}°'; w2 = dr.textlength(tm, font=fm)
        dr.text((W - M - w2, y + 96), tm, font=fm, fill="#BBBBBB")
        y += 150
    dr.line([M, y, W - M, y], fill=GRIS, width=2)
    dr.text((M, y + 28), d["nota"], font=f("Inter-SemiBold.ttf", 32), fill=BLANCO)
    (c / "placas").mkdir(exist_ok=True)
    im.convert("RGB").save(c / "placas" / "clima.jpg", quality=92)
    print(c / "placas" / "clima.jpg")

if __name__ == "__main__":
    main(sys.argv[1])
