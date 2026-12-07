# Genera el HTML del carrusel de efemérides del 07/12 (RUIDO TV), con el estilo del resumen del finde:
# foto real arriba con líneas de TV y borde en forma de onda de sonido lima, contenido abajo sobre negro.
# Uso: python3 generar.py   (lee fotos/ y escribe carrusel.html; después: node exportar.js)
import random
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FOTOS = AQUI / "fotos"
RAIZ = AQUI.parents[2]
FUENTES = RAIZ / "assets" / "fuentes"
LOGO = RAIZ / "marca" / "02-logos" / "v1" / "logo-principal-transparente-para-fondo-oscuro.svg"
TOTAL = 5
W, H = 1080, 1350


def foto(nombre):
    return (FOTOS / nombre).as_uri()


def onda(seed, ancho, base, amp):
    """Línea con forma de onda de sonido, de picos irregulares (la firma visual)."""
    rnd = random.Random(seed)
    pts, x = [], 0
    while x <= ancho:
        pico = amp * (2.4 if rnd.random() < 0.12 else 1)
        pts.append((x, base + rnd.uniform(-pico, pico)))
        x += rnd.choice([14, 18, 22, 26])
    pts[-1] = (ancho, pts[-1][1])
    return pts


def capas(imgs, ancho):
    n = len(imgs)
    return "".join(
        f'<div class="corte" style="left:{i * ancho / n:.0f}px;width:{ancho / n + 1:.0f}px;'
        f"background-image:url('{foto(a)}');background-position:{pos}\"></div>"
        for i, (a, pos) in enumerate(imgs)
    )


def bloque_foto(seed, imgs, alto=560, top=96):
    """Foto arriba con borde inferior de onda. imgs: [(archivo, posición)]; varias = cortes verticales."""
    pts = onda(seed, W, alto - 34, 16)
    poly = ", ".join(["0px 0px", f"{W}px 0px"] + [f"{x:.0f}px {y:.0f}px" for x, y in reversed(pts)])
    linea = " ".join(f"{x:.0f},{y + 14:.0f}" for x, y in pts)
    return (
        f'<div class="foto" style="top:{top}px;height:{alto + 20}px;clip-path:polygon({poly})">{capas(imgs, W)}'
        f'<div class="scan"></div></div>'
        f'<svg class="onda" style="top:{top}px" width="{W}" height="{alto + 40}">'
        f'<polyline points="{linea}" fill="none" stroke="#0A0A0A" stroke-width="13" stroke-linejoin="bevel" transform="translate(0 -5)"/>'
        f'<polyline points="{linea}" fill="none" stroke="#D7FF1F" stroke-width="5" stroke-linejoin="bevel"/></svg>'
    )


def onda_diagonal(seed, x0, y0, x1, y1, amp):
    """Onda a lo largo de una diagonal: devuelve puntos (x, y) desplazados en perpendicular."""
    import math
    rnd = random.Random(seed)
    largo = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / largo, (y1 - y0) / largo
    nx, ny = -uy, ux
    pts, d = [], 0
    while d <= largo:
        pico = amp * (2.4 if rnd.random() < 0.12 else 1)
        o = rnd.uniform(-pico, pico)
        pts.append((x0 + ux * d + nx * o, y0 + uy * d + ny * o))
        d += rnd.choice([14, 18, 22, 26])
    pts.append((x1, y1))
    return pts


def barra(n):
    return (
        f'<div class="barra"><img class="logo" src="{LOGO.as_uri()}">'
        f'<div class="meta"><span>EFEMÉRIDES · LUN 7 DIC</span><b>{n:02d}/{TOTAL:02d}</b></div></div>'
    )


def pie(texto="Deslizá →"):
    return f'<div class="pie"><span>Hacemos ruido.</span><span>{texto}</span></div>'


def resaltar(t):
    partes = t.split("*")
    return "".join(f"<em>{p}</em>" if i % 2 else p for i, p in enumerate(partes))


S = []

# 01 PORTADA — foto de aviación arriba, foto de distribución abajo y una banda diagonal
# con bordes de onda (la misma firma de líneas irregulares) que lleva el título.
import math
X0, Y0, X1, Y1 = -40, 860, W + 40, 460      # eje de la banda
ANG = math.degrees(math.atan2(Y1 - Y0, X1 - X0))
MEDIA = 128                                  # media altura de la banda
nx, ny = -(Y1 - Y0), (X1 - X0)
L = math.hypot(nx, ny); nx, ny = nx / L, ny / L   # normal (apunta hacia abajo)
borde_sup = onda_diagonal(4, X0 - nx * MEDIA, Y0 - ny * MEDIA, X1 - nx * MEDIA, Y1 - ny * MEDIA, 14)
borde_inf = onda_diagonal(9, X0 + nx * MEDIA, Y0 + ny * MEDIA, X1 + nx * MEDIA, Y1 + ny * MEDIA, 14)
P = lambda pts: " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
banda = P(borde_sup + list(reversed(borde_inf)))
CX, CY = (X0 + X1) / 2, (Y0 + Y1) / 2
S.append(
    '<section class="slide">'
    f'<div class="corte" style="left:0;width:{W}px;top:96px;height:560px;background-image:url(\'{foto("avion-despegando.jpg")}\');background-position:50% 100%;background-size:100%"></div>'
    f'<div class="corte" style="left:0;width:{W}px;top:640px;height:620px;background-image:url(\'{foto("camion-reparto.jpg")}\');background-position:45% 55%"></div>'
    '<div class="scan" style="top:96px;bottom:90px"></div>'
    f'<svg class="onda" style="top:0;z-index:2" width="{W}" height="{H}">'
    f'<polygon points="{banda}" fill="#0A0A0A"/>'
    f'<polyline points="{P(borde_sup)}" fill="none" stroke="#D7FF1F" stroke-width="6" stroke-linejoin="bevel"/>'
    f'<polyline points="{P(borde_inf)}" fill="none" stroke="#D7FF1F" stroke-width="6" stroke-linejoin="bevel"/></svg>'
    f'{barra(1)}'
    '<div class="tag lado" style="left:56px;top:130px">✈ AVIACIÓN CIVIL</div>'
    '<div class="tag lado" style="right:56px;top:1176px">📦 DISTRIBUIDOR MAYORISTA</div>'
    f'<div class="diag" style="left:{CX - 600:.0f}px;top:{CY - 120:.0f}px;transform:rotate({ANG:.1f}deg)">'
    '<small>LUNES 7 DE DICIEMBRE</small><b>HOY SALUDAMOS</b><b><em>EN SU DÍA</em></b></div>'
    f'{pie()}</section>'
)


def placa(n, tag, titulo, cuerpo, imgs, alto=600, seed=None, pie_txt="Deslizá →"):
    return (
        f'<section class="slide">{bloque_foto(seed or n * 7, imgs, alto)}{barra(n)}'
        f'<div class="cuerpo" style="top:{96 + alto + 8}px"><div class="tag">{tag}</div>'
        f'<h1>{resaltar(titulo)}</h1>{cuerpo}</div>{pie(pie_txt)}</section>'
    )


def lista(items):
    return "<ul>" + "".join(f"<li>{resaltar(i)}</li>" for i in items) + "</ul>"


def hitos(items):
    return '<div class="hitos">' + "".join(
        f'<div class="hito"><b>{a}</b><p>{resaltar(t)}</p></div>' for a, t in items) + "</div>"


# 02 AVIACIÓN · SALUDO
S.append(placa(2, "✈ DÍA DE LA AVIACIÓN CIVIL", "¡FELIZ DÍA A QUIENES HACEN *VOLAR* AL MUNDO!", lista([
    "*Pilotos* y *tripulantes de cabina*.",
    "*Controladores aéreos*, *mecánicos* y *personal de tierra*.",
    "Y a toda la gente que trabaja en el *Aeropuerto Benjamín Matienzo* de Tucumán.",
]), [("avion-despegando.jpg", "50% 45%")], alto=640, seed=21))

# 03 AVIACIÓN · HISTORIA
S.append(placa(3, "✈ ¿POR QUÉ HOY?", "TODO EMPEZÓ EN *CHICAGO*, EN 1944", hitos([
    ("1944", "El *7 de diciembre*, 52 países firmaron el *Convenio sobre Aviación Civil Internacional*: reglas comunes para volar entre países. De ahí nació la *OACI*."),
    ("1994", "A 50 años de la firma, la OACI creó el *Día Internacional de la Aviación Civil*."),
    ("1996", "Las *Naciones Unidas* lo reconocieron oficialmente."),
    ("HOY", "*193 países* forman parte del Convenio."),
]), [("firma-oaci.jpg", "50% 30%")], alto=470, seed=33))

# 04 DISTRIBUIDOR · SALUDO
S.append(placa(4, "📦 DÍA DEL DISTRIBUIDOR MAYORISTA", "¡FELIZ DÍA A QUIENES HACEN *LLEGAR* LA MERCADERÍA!", lista([
    "*Choferes* y *repartidores*, que salen bien temprano.",
    "*Preventistas*, *gente de depósito* y *administración*.",
    "Gracias a ellos, el *almacén*, el *kiosco* y el *súper* del barrio tienen todo en sus estantes.",
]), [("camion-reparto.jpg", "40% 60%")], alto=600, seed=47))

# 05 DISTRIBUIDOR · HISTORIA + CIERRE
S.append(placa(5, "📦 ¿POR QUÉ HOY?", "UNA FECHA QUE NACIÓ EN *1954*", hitos([
    ("1954", "El *7 de diciembre*, en Buenos Aires, se fundó la *Federación Argentina del Comercio Mayorista* de Comestibles, Bebidas y Afines."),
    ("HOY", "Cada 7 de diciembre se saluda a quienes trabajan en la *distribución mayorista*: el puente entre las fábricas y los comercios."),
]) + '<div class="cierre">¡FELIZ DÍA A TODOS!</div>',
    [("almacen.jpg", "50% 55%")], alto=520, seed=59, pie_txt="Seguinos para más 🔊"))

CSS = f"""
@font-face{{font-family:Archivo;src:url('{(FUENTES/'ArchivoBlack-Regular.ttf').as_uri()}')}}
@font-face{{font-family:Inter;font-weight:400;src:url('{(FUENTES/'Inter-Regular.ttf').as_uri()}')}}
@font-face{{font-family:Inter;font-weight:600;src:url('{(FUENTES/'Inter-SemiBold.ttf').as_uri()}')}}
@font-face{{font-family:Inter;font-weight:800;src:url('{(FUENTES/'Inter-ExtraBold.ttf').as_uri()}')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#222;display:flex;flex-direction:column;gap:40px;padding:40px;align-items:center}}
.slide{{position:relative;width:{W}px;height:{H}px;background:#0A0A0A;overflow:hidden;color:#fff;font-family:Inter}}
.slide::after{{content:"";position:absolute;inset:0;pointer-events:none;opacity:.10;mix-blend-mode:screen;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}}
.foto{{position:absolute;left:0;width:{W}px}}
.corte{{position:absolute;top:0;bottom:0;background-size:cover;filter:contrast(1.08) saturate(1.08);border-right:6px solid #0A0A0A}}
.corte:last-of-type{{border-right:0}}
.scan{{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.16) 0 2px,transparent 2px 5px),
 linear-gradient(180deg,rgba(10,10,10,.75) 0,rgba(10,10,10,0) 22%)}}
.scan.inv{{background:repeating-linear-gradient(0deg,rgba(0,0,0,.16) 0 2px,transparent 2px 5px),
 linear-gradient(0deg,rgba(10,10,10,.8) 0,rgba(10,10,10,0) 20%)}}
.onda{{position:absolute;left:0;pointer-events:none;z-index:1}}
.barra{{position:absolute;top:0;left:0;right:0;height:96px;display:flex;align-items:center;justify-content:space-between;padding:0 44px;z-index:3;background:#0A0A0A}}
.logo{{height:46px}}
.meta{{display:flex;gap:18px;align-items:center;font-weight:800;font-size:22px;letter-spacing:.08em}}
.meta span{{color:#D7FF1F}} .meta b{{background:#fff;color:#0A0A0A;padding:6px 12px;font-family:Archivo;font-weight:400}}
.cuerpo{{position:absolute;left:56px;right:56px;z-index:2}}
.tag{{display:inline-block;background:#D7FF1F;color:#0A0A0A;font-weight:800;font-size:22px;letter-spacing:.14em;padding:8px 16px;margin-bottom:18px;transform:skewX(-8deg)}}
.tag.lado{{position:absolute;z-index:2;margin:0}}
h1{{font-family:Archivo;font-weight:400;font-size:66px;line-height:1.0;text-transform:uppercase;letter-spacing:-.01em;margin-bottom:26px}}
h1 em,li em,.hito em{{font-style:normal;color:#D7FF1F}}
ul{{list-style:none;display:flex;flex-direction:column;gap:16px}}
li{{font-size:30px;line-height:1.32;padding-left:30px;position:relative;color:#E8E8E8}}
li::before{{content:"";position:absolute;left:0;top:14px;width:14px;height:14px;background:#D7FF1F}}
li em,.hito em{{font-weight:800}}
.hitos{{display:flex;flex-direction:column}}
.hito{{display:grid;grid-template-columns:150px 1fr;gap:20px;align-items:baseline;border-bottom:1px solid #2A2A2A;padding:12px 0}}
.hito b{{font-family:Archivo;font-weight:400;font-size:40px;color:#D7FF1F}}
.hito p{{font-size:28px;line-height:1.3;color:#E8E8E8}}
.cierre{{margin-top:26px;font-family:Archivo;font-size:52px;color:#D7FF1F}}
.diag{{position:absolute;width:1200px;height:240px;z-index:3;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.diag small{{font-weight:800;font-size:26px;letter-spacing:.22em;color:#9A9A9A}}
.diag b{{font-family:Archivo;font-weight:400;font-size:92px;line-height:1}}
.diag em{{font-style:normal;color:#D7FF1F}}
.pie{{position:absolute;left:56px;right:56px;bottom:34px;display:flex;justify-content:space-between;font-weight:800;font-size:22px;letter-spacing:.04em;color:#9A9A9A;z-index:3}}
.pie span:first-child{{color:#fff;font-family:Archivo;font-weight:400}}
"""

(AQUI / "carrusel.html").write_text(
    f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Efemérides 07/12 · RUIDO TV</title>'
    f"<style>{CSS}</style></head><body>{''.join(S)}</body></html>",
    encoding="utf-8",
)
print("OK", len(S), "placas")
