"""Genera las placas del resumen semanal de noticias (carrusel 1080x1350).

Uso:  python3 redes/resumen-semanal/generar_resumen.py redes/resumen-semanal/2026-12-14

Lee <carpeta>/noticias.json y las fotos de <carpeta>/fotos/, y deja las placas
en <carpeta>/placas/. Las fotos son de terceros: no se suben al repositorio.
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
FUENTES = RAIZ / "assets" / "fuentes"
LOGOS = RAIZ / "marca" / "02-logos" / "v1"

NEGRO, BLANCO, LIMA, GRIS = "#0A0A0A", "#FFFFFF", "#D7FF1F", "#2A2A2A"
ANCHO, ALTO = 1080, 1350
MARGEN = 72


def fuente(nombre, tam):
    return ImageFont.truetype(str(FUENTES / nombre), tam)


def partir(draw, texto, f, ancho_max):
    lineas, actual = [], ""
    for palabra in texto.split():
        prueba = f"{actual} {palabra}".strip()
        if draw.textlength(prueba, font=f) <= ancho_max:
            actual = prueba
        else:
            lineas.append(actual)
            actual = palabra
    if actual:
        lineas.append(actual)
    return lineas


def logo(alto):
    im = Image.open(LOGOS / "logo-principal-transparente-para-fondo-oscuro.png").convert("RGBA")
    return im.resize((int(im.width * alto / im.height), alto), Image.LANCZOS)


def portada(datos, n):
    lienzo = Image.new("RGB", (ANCHO, ALTO), NEGRO)
    # mosaico de las fotos de la semana, oscurecido
    fotos = [Image.open(Path(datos["_dir"]) / "fotos" / x["foto"]).convert("RGB") for x in datos["noticias"]]
    celda_w, celda_h = ANCHO // 2, ALTO // 4
    for i, f in enumerate(fotos[:8]):
        f = ImageOps.fit(f, (celda_w, celda_h), Image.LANCZOS)
        lienzo.paste(f, ((i % 2) * celda_w, (i // 2) * celda_h))
    velo = Image.new("RGBA", (ANCHO, ALTO), (10, 10, 10, 205))
    lienzo = Image.alpha_composite(lienzo.convert("RGBA"), velo)
    d = ImageDraw.Draw(lienzo)
    lg = logo(110)
    lienzo.alpha_composite(lg, (MARGEN, MARGEN))
    y = 430
    fe = fuente("Inter-ExtraBold.ttf", 36)
    d.rectangle([MARGEN, y, MARGEN + d.textlength("RESUMEN SEMANAL", font=fe) + 40, y + 64], fill=LIMA)
    d.text((MARGEN + 20, y + 10), "RESUMEN SEMANAL", font=fe, fill=NEGRO)
    y += 110
    for linea in ["LO QUE PASÓ", "ESTA SEMANA"]:
        d.text((MARGEN, y), linea, font=fuente("ArchivoBlack-Regular.ttf", 112), fill=BLANCO)
        y += 132
    d.text((MARGEN, y + 30), datos["semana"], font=fuente("Inter-SemiBold.ttf", 46), fill=LIMA)
    d.text((MARGEN, y + 100), f"Tucumán y el país en {len(datos['noticias'])} noticias", font=fuente("Inter-Regular.ttf", 40), fill=BLANCO)
    d.text((MARGEN, ALTO - MARGEN - 40), "Deslizá >>", font=fuente("Inter-ExtraBold.ttf", 40), fill=LIMA)
    return lienzo.convert("RGB")


def placa(x, i, total):
    lienzo = Image.new("RGB", (ANCHO, ALTO), NEGRO)
    alto_foto = 760
    foto = Image.open(Path(x["_dir"]) / "fotos" / x["foto"]).convert("RGB")
    lienzo.paste(ImageOps.fit(foto, (ANCHO, alto_foto), Image.LANCZOS, centering=(0.5, 0.4)), (0, 0))
    # degradé de la foto al negro
    grad = Image.new("L", (1, 220))
    for yy in range(220):
        grad.putpixel((0, yy), int(255 * yy / 219))
    grad = grad.resize((ANCHO, 220))
    lienzo.paste(Image.new("RGB", (ANCHO, 220), NEGRO), (0, alto_foto - 220), grad)
    d = ImageDraw.Draw(lienzo)

    # crédito sobre la foto
    fc = fuente("Inter-Regular.ttf", 22)
    cred = x["credito_foto"]
    w = d.textlength(cred, font=fc)
    d.rectangle([ANCHO - w - 40, 24, ANCHO - 16, 62], fill=(10, 10, 10))
    d.text((ANCHO - w - 28, 30), cred, font=fc, fill=BLANCO)

    # número y sección
    y = alto_foto - 70
    fs = fuente("Inter-ExtraBold.ttf", 32)
    etiqueta = f"{i:02d} · {x['seccion']}"
    d.rectangle([MARGEN, y, MARGEN + d.textlength(etiqueta, font=fs) + 36, y + 56], fill=LIMA)
    d.text((MARGEN + 18, y + 9), etiqueta, font=fs, fill=NEGRO)

    y += 90
    ft = fuente("ArchivoBlack-Regular.ttf", 66)
    for linea in partir(d, x["titulo"], ft, ANCHO - 2 * MARGEN):
        d.text((MARGEN, y), linea, font=ft, fill=BLANCO)
        y += 80
    y += 18
    fx = fuente("Inter-Regular.ttf", 42)
    for linea in partir(d, x["texto"], fx, ANCHO - 2 * MARGEN):
        d.text((MARGEN, y), linea, font=fx, fill=BLANCO)
        y += 58

    # pie
    d.line([MARGEN, ALTO - 120, ANCHO - MARGEN, ALTO - 120], fill=GRIS, width=2)
    d.text((MARGEN, ALTO - 96), f"Fuente: {x['fuente']}", font=fuente("Inter-Regular.ttf", 26), fill="#BBBBBB")
    lienzo = lienzo.convert("RGBA")
    iso = Image.open(LOGOS / "isotipo-transparente.png").convert("RGBA")
    iso = iso.resize((56, int(iso.height * 56 / iso.width)), Image.LANCZOS)
    lienzo.alpha_composite(iso, (ANCHO - MARGEN - 56, ALTO - 104))
    d = ImageDraw.Draw(lienzo)
    d.text((ANCHO - MARGEN - 56 - 110, ALTO - 92), f"{i}/{total}", font=fuente("Inter-SemiBold.ttf", 28), fill=LIMA)
    return lienzo.convert("RGB")


def cierre(datos):
    lienzo = Image.new("RGBA", (ANCHO, ALTO), NEGRO)
    d = ImageDraw.Draw(lienzo)
    lg = logo(150)
    lienzo.alpha_composite(lg, ((ANCHO - lg.width) // 2, 360))
    f = fuente("ArchivoBlack-Regular.ttf", 76)
    for k, linea in enumerate(["Hacemos ruido."]):
        w = d.textlength(linea, font=f)
        d.text(((ANCHO - w) / 2, 600 + k * 90), linea, font=f, fill=LIMA)
    fx = fuente("Inter-Regular.ttf", 40)
    for k, linea in enumerate(["Todos los lunes, el resumen de la semana.",
                               "Fuentes y créditos de las fotos en los comentarios."]):
        w = d.textlength(linea, font=fx)
        d.text(((ANCHO - w) / 2, 760 + k * 60), linea, font=fx, fill=BLANCO)
    return lienzo.convert("RGB")


def main(carpeta):
    carpeta = Path(carpeta)
    datos = json.loads((carpeta / "noticias.json").read_text(encoding="utf-8"))
    datos["_dir"] = str(carpeta)
    salida = carpeta / "placas"
    salida.mkdir(exist_ok=True)
    total = len(datos["noticias"]) + 2
    portada(datos, total).save(salida / "01-portada.jpg", quality=92)
    for i, x in enumerate(datos["noticias"], start=1):
        x["_dir"] = str(carpeta)
        placa(x, i, len(datos["noticias"])).save(salida / f"{i + 1:02d}-noticia.jpg", quality=92)
    cierre(datos).save(salida / f"{total:02d}-cierre.jpg", quality=92)
    print(f"{total} placas en {salida}")


if __name__ == "__main__":
    main(sys.argv[1])
