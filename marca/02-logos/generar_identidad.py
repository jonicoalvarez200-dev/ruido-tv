"""Genera la identidad visual de RUIDO TV (Ruta A, v1) en SVG.

Todo el texto se convierte a trazos (curvas), así los SVG se ven igual
en cualquier computadora aunque no tenga las fuentes instaladas.

Uso:  python3 marca/02-logos/generar_identidad.py
Después: node marca/02-logos/exportar_png.js  (convierte los SVG a PNG)
"""
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

RAIZ = Path(__file__).resolve().parents[2]
FUENTES = RAIZ / "assets" / "fuentes"
VERSION = "v1"

# ---------- Paleta (Ruta A) ----------
NEGRO = "#0A0A0A"
BLANCO = "#FFFFFF"
LIMA = "#D7FF1F"
MAGENTA = "#FF3B8B"
GRIS = "#2A2A2A"
GRIS_TEXTO = "#9A9A9A"

ARCHIVO = TTFont(FUENTES / "ArchivoBlack-Regular.ttf")
INTER = TTFont(FUENTES / "Inter-Regular.ttf")
INTER_SEMI = TTFont(FUENTES / "Inter-SemiBold.ttf")
INTER_XB = TTFont(FUENTES / "Inter-ExtraBold.ttf")


def texto(font, txt, size, x=0.0, y=0.0, tracking=0.0, anchor="start"):
    """Devuelve (path_d, ancho) del texto convertido a curvas.
    y = línea de base. tracking en unidades de 'em' (0.02 = 2%)."""
    upm = font["head"].unitsPerEm
    esc = size / upm
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    hmtx = font["hmtx"]
    nombres = [cmap[ord(c)] for c in txt]
    ancho = sum(hmtx[n][0] for n in nombres) * esc + tracking * size * (len(txt) - 1)
    if anchor == "middle":
        x -= ancho / 2
    elif anchor == "end":
        x -= ancho
    pen = SVGPathPen(gs)
    cx = x
    for n in nombres:
        tp = TransformPen(pen, (esc, 0, 0, -esc, cx, y))
        gs[n].draw(tp)
        cx += hmtx[n][0] * esc + tracking * size
    return pen.getCommands(), ancho


def alto_mayus(font, size):
    os2 = font["OS/2"]
    return os2.sCapHeight * size / font["head"].unitsPerEm


def svg(w, h, cuerpo, fondo=None):
    bg = f'<rect width="{w}" height="{h}" fill="{fondo}"/>' if fondo else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}">{bg}{cuerpo}</svg>\n'
    )


# ---------- Piezas de la marca ----------

def palabra_ruido(x, y, size, relleno, sombra):
    """RUIDO con UNA sola sombra desplazada (abajo-derecha). y = línea de base."""
    d, ancho = texto(ARCHIVO, "RUIDO", size, x, y, tracking=-0.01)
    off = size * 0.045
    partes = []
    if sombra:
        partes.append(f'<path d="{d}" fill="{sombra}" transform="translate({off:.2f},{off:.2f})"/>')
    partes.append(f'<path d="{d}" fill="{relleno}"/>')
    return "".join(partes), ancho


def etiqueta_tv(cx, cy, size, fondo, letra, angulo=-6):
    """Etiqueta redondeada inclinada con 'TV'. size = alto de la etiqueta."""
    fs = size * 0.62
    d, ancho = texto(ARCHIVO, "TV", fs, 0, 0, tracking=0.02, anchor="middle")
    w = ancho + size * 0.62
    h = size
    cap = alto_mayus(ARCHIVO, fs)
    return (
        f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({angulo})">'
        f'<rect x="{-w/2:.2f}" y="{-h/2:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{h*0.2:.2f}" fill="{fondo}"/>'
        f'<path d="{d}" fill="{letra}" transform="translate(0,{cap/2:.2f})"/>'
        f"</g>"
    ), w


def onda(x, y, ancho, alto, color, n=29):
    """Onda de audio: barras redondeadas con alturas fijas (patrón propio)."""
    patron = [0.30, 0.55, 0.20, 0.75, 0.40, 1.00, 0.60, 0.35, 0.85, 0.50,
              0.25, 0.70, 0.95, 0.45, 0.65, 0.30, 0.90, 0.55, 0.20, 0.80,
              0.40, 1.00, 0.50, 0.30, 0.75, 0.60, 0.25, 0.45, 0.20]
    paso = ancho / n
    bw = paso * 0.55
    barras = []
    for i in range(n):
        h = max(alto * patron[i % len(patron)], bw)
        bx = x + i * paso + (paso - bw) / 2
        barras.append(
            f'<rect x="{bx:.2f}" y="{y - h/2:.2f}" width="{bw:.2f}" height="{h:.2f}" rx="{bw/2:.2f}" fill="{color}"/>'
        )
    return "".join(barras)


def logo_principal(x, y, size, modo="negativo"):
    """RUIDO + etiqueta TV arriba a la derecha. (x,y) = esquina sup. izq. del bloque.
    Devuelve (svg, ancho, alto)."""
    cap = alto_mayus(ARCHIVO, size)
    tag_h = size * 0.36
    top = tag_h * 0.55  # espacio que la etiqueta sobresale arriba
    base = y + top + cap
    if modo == "negativo":
        rel, som, tfondo, tletra = BLANCO, LIMA, LIMA, NEGRO
    elif modo == "positivo":
        rel, som, tfondo, tletra = NEGRO, LIMA, LIMA, NEGRO
    else:  # monocromo negro (un solo color, para sellos o grabados)
        rel, som, tfondo, tletra = NEGRO, None, NEGRO, BLANCO
    ruido, ancho = palabra_ruido(x, base, size, rel, som)
    tag, tw = etiqueta_tv(x + ancho - tw_aprox(size) * 0.30, y + top - tag_h * 0.05, tag_h, tfondo, tletra)
    total_w = ancho + tw_aprox(size) * 0.25
    total_h = top + cap + size * 0.06
    return ruido + tag, total_w, total_h


def tw_aprox(size):
    return size * 0.36 * 0.62 * 1.25 + size * 0.36 * 0.62


def isotipo(cx, cy, lado, fondo=LIMA, letra=NEGRO, angulo=-6):
    """La R dentro de la etiqueta inclinada."""
    fs = lado * 0.72
    d, _ = texto(ARCHIVO, "R", fs, 0, 0, anchor="middle")
    cap = alto_mayus(ARCHIVO, fs)
    return (
        f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({angulo})">'
        f'<rect x="{-lado/2:.2f}" y="{-lado/2:.2f}" width="{lado:.2f}" height="{lado:.2f}" rx="{lado*0.2:.2f}" fill="{fondo}"/>'
        f'<path d="{d}" fill="{letra}" transform="translate({lado*0.01:.2f},{cap/2:.2f})"/>'
        f"</g>"
    )


def punto_vivo(x, y, r, color=MAGENTA):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{color}"/>'


def guardar(rel, contenido):
    p = RAIZ / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(contenido, encoding="utf-8")
    print("  ", rel)


# ---------- Entregables ----------

def logos():
    carpeta = f"marca/02-logos/{VERSION}"
    for modo, fondo in [("negativo", NEGRO), ("positivo", BLANCO), ("monocromo", BLANCO)]:
        size = 300
        cuerpo, w, h = logo_principal(0, 0, size, modo)
        pad = 80
        W, H = int(w + pad * 2), int(h + pad * 2)
        guardar(f"{carpeta}/logo-principal-{modo}.svg",
                svg(W, H, f'<g transform="translate({pad},{pad})">{cuerpo}</g>', fondo))

    # Versiones con fondo transparente (para poner encima de videos, cámara o fotos)
    for modo, nombre in [("negativo", "para-fondo-oscuro"), ("positivo", "para-fondo-claro")]:
        size = 300
        cuerpo, w, h = logo_principal(0, 0, size, modo)
        pad = 30
        guardar(f"{carpeta}/logo-principal-transparente-{nombre}.svg",
                svg(int(w + pad * 2), int(h + pad * 2), f'<g transform="translate({pad},{pad})">{cuerpo}</g>'))

    # Secundario: horizontal con onda de audio y eslogan
    for modo, fondo, ctexto in [("negativo", NEGRO, BLANCO), ("positivo", BLANCO, NEGRO)]:
        size = 220
        cuerpo, w, h = logo_principal(0, 0, size, modo)
        pad = 80
        gap = 70
        eslogan, ew = texto(INTER_XB, "HACEMOS RUIDO.", 64, 0, 0, tracking=0.02)
        bloque_x = w + gap
        cap_es = alto_mayus(INTER_XB, 64)
        onda_h = 90
        bloque_h = cap_es + 36 + onda_h
        oy = (h - bloque_h) / 2 + 30
        der = (
            f'<path d="{eslogan}" fill="{ctexto}" transform="translate({bloque_x:.2f},{oy + cap_es:.2f})"/>'
            + onda(bloque_x, oy + cap_es + 36 + onda_h / 2, ew, onda_h, LIMA if modo == "negativo" else NEGRO, n=22)
        )
        W, H = int(bloque_x + ew + pad * 2), int(h + pad * 2)
        guardar(f"{carpeta}/logo-secundario-{modo}.svg",
                svg(W, H, f'<g transform="translate({pad},{pad})">{cuerpo}{der}</g>', fondo))

    # Isotipo
    for nombre, fondo_pag, f, l in [("lima", NEGRO, LIMA, NEGRO), ("negro", BLANCO, NEGRO, LIMA),
                                    ("transparente", None, LIMA, NEGRO)]:
        guardar(f"{carpeta}/isotipo-{nombre}.svg", svg(512, 512, isotipo(256, 256, 380, f, l), fondo_pag))

    # Prueba de tamaño chico (favicon, marca de agua)
    piezas = []
    x = 40
    for lado in [16, 32, 48, 64, 128]:
        piezas.append(isotipo(x + lado / 2, 100, lado))
        x += lado + 40
    guardar(f"{carpeta}/prueba-tamanos-chicos.svg", svg(int(x + 20), 200, "".join(piezas), NEGRO))


def ficha_paleta():
    W, H = 1600, 1000
    p = []
    t, _ = texto(ARCHIVO, "RUIDO TV — PALETA Y TIPOGRAFÍAS", 44, 80, 120)
    p.append(f'<path d="{t}" fill="{BLANCO}"/>')
    sub, _ = texto(INTER, "Ruta A · v1 · propuesta para aprobar", 24, 80, 165)
    p.append(f'<path d="{sub}" fill="{GRIS_TEXTO}"/>')
    colores = [
        ("Negro", NEGRO, "Fondo principal", BLANCO),
        ("Blanco", BLANCO, "Textos", NEGRO),
        ("Lima", LIMA, "Color de marca", NEGRO),
        ("Magenta", MAGENTA, "Solo EN VIVO y alertas", NEGRO),
        ("Gris", GRIS, "Paneles y zócalos", BLANCO),
    ]
    sw = 260
    for i, (nombre, hexa, uso, ct) in enumerate(colores):
        x = 80 + i * (sw + 20)
        borde = f' stroke="{GRIS}" stroke-width="2"' if hexa == NEGRO else ""
        p.append(f'<rect x="{x}" y="220" width="{sw}" height="260" rx="18" fill="{hexa}"{borde}/>')
        a, _ = texto(INTER_XB, nombre.upper(), 30, x + 24, 400)
        b, _ = texto(INTER_SEMI, hexa, 24, x + 24, 445)
        c, _ = texto(INTER, uso, 22, x, 525)
        p += [f'<path d="{a}" fill="{ct}"/>', f'<path d="{b}" fill="{ct}"/>', f'<path d="{c}" fill="{GRIS_TEXTO}"/>']
    # Tipografías
    y0 = 640
    l1, _ = texto(INTER_SEMI, "TÍTULOS · Archivo Black (SIL OFL, gratis)", 24, 80, y0)
    m1, _ = texto(ARCHIVO, "HACEMOS RUIDO 0123", 86, 80, y0 + 100)
    l2, _ = texto(INTER_SEMI, "TEXTOS Y ZÓCALOS · Inter (SIL OFL, gratis)", 24, 80, y0 + 180)
    m2, _ = texto(INTER, "Sábado de 14 a 18 hs · Noticias, fútbol, humor y entrevistas", 40, 80, y0 + 240)
    p += [f'<path d="{l1}" fill="{LIMA}"/>', f'<path d="{m1}" fill="{BLANCO}"/>',
          f'<path d="{l2}" fill="{LIMA}"/>', f'<path d="{m2}" fill="{BLANCO}"/>']
    guardar(f"marca/03-paleta-y-tipografias/{VERSION}/ficha-paleta-tipografias.svg", svg(W, H, "".join(p), NEGRO))


def redes():
    carpeta = f"marca/05-redes-sociales/{VERSION}"
    # Foto de perfil 1080x1080: isotipo sobre negro (las redes recortan en círculo)
    guardar(f"{carpeta}/avatar-1080.svg", svg(1080, 1080, isotipo(540, 540, 640), NEGRO))

    # Banner de YouTube 2560x1440. Zona segura (se ve en todos los dispositivos): 1546x423 al centro.
    W, H = 2560, 1440
    p = [onda(80, H / 2, W - 160, 520, "#1C2600", n=90)]
    size = 175
    cuerpo, w, h = logo_principal(0, 0, size, "negativo")
    gap = 60
    l1, w1 = texto(INTER_XB, "HACEMOS RUIDO.", 56, 0, 0, tracking=0.01)
    l2, w2 = texto(INTER_SEMI, "STREAMING · TUCUMÁN · ARGENTINA", 26, 0, 0, tracking=0.04)
    bloque_w = w + gap + max(w1, w2 + 44)
    x0 = (W - bloque_w) / 2
    y0 = (H - h) / 2
    p.append(f'<g transform="translate({x0:.2f},{y0:.2f})">{cuerpo}</g>')
    tx = x0 + w + gap
    p.append(f'<path d="{l1}" fill="{LIMA}" transform="translate({tx:.2f},{H/2 + 5:.2f})"/>')
    p.append(punto_vivo(tx + 10, H / 2 + 47, 10))
    p.append(f'<path d="{l2}" fill="{BLANCO}" transform="translate({tx + 34:.2f},{H/2 + 56:.2f})"/>')
    guardar(f"{carpeta}/banner-youtube-2560x1440.svg", svg(W, H, "".join(p), NEGRO))

    # Guía con la zona segura marcada (solo para revisar, no para subir)
    guia = "".join(p) + (
        f'<rect x="{(W-1546)/2}" y="{(H-423)/2}" width="1546" height="423" fill="none" '
        f'stroke="{MAGENTA}" stroke-width="4" stroke-dasharray="16 10"/>'
    )
    guardar(f"{carpeta}/banner-youtube-GUIA-zona-segura.svg", svg(W, H, guia, NEGRO))


def zocalo_obs():
    """Zócalo (lower third) 1920x1080 con fondo transparente, para OBS."""
    W, H = 1920, 1080
    x, y = 96, 846
    alto = 128
    nombre, wn = texto(INTER_XB, "NOMBRE DEL CONDUCTOR", 46, 0, 0, tracking=0.01)
    rol, wr = texto(INTER_SEMI, "Rol o tema · EJEMPLO, reemplazar por datos reales", 28, 0, 0)
    ancho = 150 + max(wn, wr) + 60
    p = [
        f'<rect x="{x}" y="{y}" width="{ancho:.2f}" height="{alto}" rx="14" fill="{GRIS}"/>',
        isotipo(x + 70, y + alto / 2, 92, angulo=0),
        f'<path d="{nombre}" fill="{BLANCO}" transform="translate({x + 140},{y + 62})"/>',
        f'<path d="{rol}" fill="{LIMA}" transform="translate({x + 140},{y + 104})"/>',
    ]
    # Etiqueta EN VIVO arriba del zócalo
    vivo, wv = texto(INTER_XB, "EN VIVO", 26, 0, 0, tracking=0.06)
    vw = wv + 70
    p += [
        f'<rect x="{x}" y="{y - 58}" width="{vw:.2f}" height="44" rx="10" fill="{MAGENTA}"/>',
        punto_vivo(x + 24, y - 36, 8, BLANCO),
        f'<path d="{vivo}" fill="{BLANCO}" transform="translate({x + 44},{y - 26})"/>',
    ]
    # Marca de agua arriba a la derecha
    p.append(f'<g opacity="0.85">{isotipo(W - 110, 110, 96)}</g>')
    guardar(f"marca/08-graficos-obs/{VERSION}/zocalo-conductor-1920x1080.svg", svg(W, H, "".join(p)))


if __name__ == "__main__":
    print("Generando SVG:")
    logos()
    ficha_paleta()
    redes()
    zocalo_obs()
