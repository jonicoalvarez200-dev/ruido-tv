# Genera el HTML del carrusel "El finde en Tucumán" (RUIDO TV).
# Uso: python3 generar.py <carpeta_fotos> <salida.html>
# Las fotos NO están en el repositorio (son de otros medios y de personas): van en Google Drive.
import sys, random, html
from pathlib import Path

FOTOS = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2])
RAIZ = Path(__file__).resolve().parents[3]
FUENTES = RAIZ / "assets" / "fuentes"
LOGO = RAIZ / "marca" / "02-logos" / "v1" / "logo-principal-transparente-para-fondo-oscuro.svg"
TOTAL = 11
W, H = 1080, 1350


def foto(nombre):
    return (FOTOS / nombre).as_uri()


def onda(seed, ancho, base, amp):
    """Borde inferior de la foto con forma de onda de sonido (la firma del resumen)."""
    rnd = random.Random(seed)
    pts, x = [], 0
    while x <= ancho:
        pico = amp * (2.4 if rnd.random() < 0.12 else 1)
        pts.append((x, base + rnd.uniform(-pico, pico)))
        x += rnd.choice([14, 18, 22, 26])
    pts[-1] = (ancho, pts[-1][1])
    return pts


def bloque_foto(seed, imgs, alto=560, top=96):
    """imgs: lista de (archivo, object-position). Varias fotos = cortes verticales."""
    pts = onda(seed, W, alto - 34, 16)
    poly = ", ".join([f"0px 0px", f"{W}px 0px"] + [f"{x:.0f}px {y:.0f}px" for x, y in reversed(pts)])
    linea = " ".join(f"{x:.0f},{y + 14:.0f}" for x, y in pts)
    n = len(imgs)
    capas = "".join(
        f'<div class="corte" style="left:{i * W / n:.0f}px;width:{W / n + 1:.0f}px;'
        f"background-image:url('{foto(a)}');background-position:{pos}\"></div>"
        for i, (a, pos) in enumerate(imgs)
    )
    return (
        f'<div class="foto" style="top:{top}px;height:{alto + 20}px;clip-path:polygon({poly})">{capas}'
        f'<div class="scan"></div></div>'
        f'<svg class="onda" style="top:{top}px" width="{W}" height="{alto + 40}">'
        f'<polyline points="{linea}" fill="none" stroke="#D7FF1F" stroke-width="5" stroke-linejoin="bevel"/></svg>'
    )


def barra(n):
    return (
        f'<div class="barra"><img class="logo" src="{LOGO.as_uri()}">'
        f'<div class="meta"><span>EL FINDE · 5–6 DIC</span><b>{n:02d}/{TOTAL}</b></div></div>'
    )


def pie(texto="Deslizá →"):
    return f'<div class="pie"><span>Hacemos ruido.</span><span>{texto}</span></div>'


def resaltar(t):
    # *palabra* -> lima
    partes = t.split("*")
    return "".join(f'<em>{p}</em>' if i % 2 else p for i, p in enumerate(partes))


def nota(n, tag, titulo, puntos, imgs, alerta=False, extra="", alto=560, seed=None):
    lis = "".join(f"<li>{resaltar(p)}</li>" for p in puntos)
    cls = "tag alerta" if alerta else "tag"
    return (
        f'<section class="slide">{bloque_foto(seed or n * 7, imgs, alto)}{barra(n)}'
        f'<div class="cuerpo" style="top:{96 + alto + 8}px"><div class="{cls}">{tag}</div>'
        f'<h1>{resaltar(titulo)}</h1><ul>{lis}</ul>{extra}</div>{pie()}</section>'
    )


S = []

# 01 PORTADA
S.append(
    f'<section class="slide portada">{bloque_foto(3, [("constanza.jpg","22% 30%"),("jaldo.webp","48% 30%"),("velardez.jpg","62% 25%"),("cascanueces.jpg","50% 50%")], alto=760)}'
    f'{barra(1)}<div class="cuerpo" style="top:880px"><div class="tag">RESUMEN · TUCUMÁN</div>'
    f'<h1 class="gigante">EL FINDE<br><em>EN 11 PLACAS</em></h1>'
    f'<p class="bajada">Lo que pasó el sábado 5 y el domingo 6, el clima de la semana y lo que se viene.</p></div>'
    f'{pie("Deslizá →")}</section>'
)

# 02 CLIMA — datos del SMN (smn.gob.ar, San Miguel de Tucumán, consultado el 07/12)
def _sol(cx, cy, r=13):
    rayos = "".join(
        f'<line x1="{cx+(r+6)*c:.1f}" y1="{cy+(r+6)*s:.1f}" x2="{cx+(r+12)*c:.1f}" y2="{cy+(r+12)*s:.1f}" '
        f'stroke="#FFD21F" stroke-width="5" stroke-linecap="round"/>'
        for c, s in [(1,0),(-1,0),(0,-1),(0,1),(.71,-.71),(-.71,-.71),(.71,.71),(-.71,.71)])
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFD21F"/>' + rayos

def _nube(color, dx=0, dy=0, s=1):
    return (f'<g transform="translate({dx} {dy}) scale({s})" fill="{color}">'
            '<circle cx="32" cy="54" r="14"/><circle cx="52" cy="44" r="19"/><circle cx="70" cy="56" r="12"/>'
            '<rect x="32" y="52" width="38" height="16"/></g>')

def _gotas(xs):
    return "".join(f'<line x1="{x}" y1="76" x2="{x-6}" y2="90" stroke="#7FD3FF" stroke-width="5" stroke-linecap="round"/>' for x in xs)

RAYO = '<path d="M54 66 42 84h10l-6 14 18-21H54l6-11z" fill="#D7FF1F"/>'
ICONOS = {
    "sol-nube": _sol(34, 30) + _nube("#F2F2F2", 10, 8, .9),
    "nube": _nube("#8C8C8C", -10, -10, .85) + _nube("#F2F2F2", 4, 4, .92),
    "lluvia": _nube("#D9D9D9") + _gotas((38, 54, 70)),
    "tormenta": _nube("#9A9A9A") + _gotas((34, 76)) + RAYO,
}
def icono(k):
    return f'<svg class="ico" viewBox="0 0 100 100" width="80" height="80">{ICONOS[k]}</svg>'

dias = [  # (día, ícono, máx, mín, texto, lluvia)
    ("LUN 7", "tormenta", 34, 22, "Calor y tormentas desde la tarde", "10–40%"),
    ("MAR 8", "tormenta", 27, 22, "Tormentas, más fuertes a la mañana", "hasta 70%"),
    ("MIÉ 9", "sol-nube", 30, 20, "Nublado, después sale el sol", ""),
    ("JUE 10", "sol-nube", 29, 21, "Parcialmente nublado", ""),
    ("VIE 11", "nube", 27, 22, "Nublado", ""),
    ("SÁB 12", "sol-nube", 29, 21, "Sol y algunas nubes", ""),
    ("DOM 13", "sol-nube", 26, 22, "Parcialmente nublado", ""),
]
filas = ""
for d, ic, mx, mn, txt, ll in dias:
    lluvia = f'<span class="ll">Lluvia {ll}</span>' if ll else ""
    filas += (f'<div class="dia"><b>{d}</b>{icono(ic)}<strong>{mx}°</strong><small>{mn}°</small>'
              f'<p>{txt}{lluvia}</p></div>')
S.append(
    f'<section class="slide">{bloque_foto(11, [("clima-c3.jpg","50% 60%")], alto=270)}{barra(2)}'
    f'<div class="cuerpo" style="top:378px"><div class="tag">CLIMA</div>'
    f'<h1>CALOR Y <em>TORMENTAS</em></h1>'
    f'<div class="finde">EL FINDE QUE PASÓ <span>SÁB 5 · 27°</span><span>DOM 6 · 32°</span></div>'
    f'<div class="clima">{filas}</div></div>{pie()}</section>'
)

# 03 POLÍTICA
S.append(nota(3, "POLÍTICA", "LA CORTE SE METE EN LA *REELECCIÓN DE JALDO*", [
    "El viernes, la Corte Suprema aceptó tratar la demanda contra el *artículo 90* de la Constitución tucumana. La presentaron Cambia Tucumán, el PRO y Fuerza Republicana.",
    "*Todavía no decidió nada de fondo:* la Provincia tiene 10 días hábiles para responder desde que la notifiquen.",
    "El reloj corre: las listas se cierran el *9 de abril* y se vota el *9 de mayo de 2027*.",
], [("jaldo.webp", "60% 30%")]))

# 04 FEMICIDIO
S.append(nota(4, "FEMICIDIO · BURRUYACU", "MATARON A *CONSTANZA*, BRIGADISTA DE 22 AÑOS", [
    "Constanza Navarro trabajaba en *Defensa Civil de Burruyacu*. El viernes al mediodía salía del trabajo con dos compañeros.",
    "El principal sospechoso es su expareja, *Juan Manuel Ponce*: la habría seguido en auto y le disparó. Después intentó quitarse la vida y está internado.",
    "Sus compañeros la despidieron: <i>“Hasta siempre, Coti querida”</i>.",
], [("constanza.jpg", "15% 20%")], alerta=True,
    extra='<div class="ayuda">#NiUnaMenos · Si sufrís violencia: <b>Línea 144</b>, gratis, las 24 h</div>'))

# 05 POLICIALES
S.append(nota(5, "POLICIALES", "DOS PELEAS: *UN MUERTO* Y UN HERIDO GRAVE", [
    "*Barrio Juan XXIII (La Bombilla):* Hugo Gerónimo Herrera, de 39 años, apareció muerto el domingo en una casa de calle Italia al 2200. Investigan una pelea del sábado a la noche: lo habrían golpeado con un palo. Hay un aprehendido de 22 años.",
    "*Trancas:* un joven de 23 fue apuñalado en la espalda el domingo a las 6.30, después de una bailanta. Hay dos aprehendidos de 20 y 22 años.",
], [("juan23.jpg", "40% 40%"), ("trancas.jpg", "30% 50%")], alerta=True))

# 06 SEGURIDAD
S.append(nota(6, "SEGURIDAD", "*5.000 POLICÍAS* PARA LAS FIESTAS", [
    "Arrancó el operativo <b>Felices Fiestas</b>: más de 5.000 efectivos en el microcentro y los supermercados. Se van a sumar *1.200 policías* que terminan su formación.",
    "*Ojo con las encomiendas:* dos hombres retiraron envíos por casi *$21 millones* con identidades falsas. Están imputados por estafa y se busca a una banda de al menos cinco.",
], [("operativo.png", "60% 30%"), ("encom.jpg", "35% 60%")], alto=640))

# 07 DEPORTES
S.append(nota(7, "DEPORTES", "ORO <em>TUCUMANO</em>", [
    "*Valentina Velárdez* (19 años, Concepción) es campeona sudamericana U20 de cross country: 6 km en 22:27, en Asunción.",
    "*Joaquín Cisneros* ganó el Nacional de tiro (Seniors) con 121 de 125 platos y quedó en carrera para competir afuera.",
    "*Liga Tucumana:* ya están los cuartos del Clausura y habrá un campeón distinto al del Apertura.",
], [("velardez.jpg", "55% 20%"), ("cisneros.jpeg", "50% 40%")], alto=660))

# 08 BOLSILLO
S.append(nota(8, "TU BOLSILLO", "LA MESA NAVIDEÑA, <em>21% MÁS CARA</em>", [
    "La canasta navideña cuesta *$115.853*. Lo que más subió: espumantes (hasta 55%) y budines (hasta 42%).",
    "*Jubilados:* en diciembre la mínima, con bono de $70.000 y medio aguinaldo, llega a *$750.695* brutos.",
    "*Feriado:* el lunes es no laborable (en privados decide el empleador) y el martes 8 es feriado. El martes no hay recolección: sacá la basura el miércoles.",
], [("canasta.jpg", "50% 55%")], alto=600))

# 09 OTRAS NOTICIAS
S.append(nota(9, "OTRAS NOTICIAS", "OTRAS QUE <em>HICIERON RUIDO</em>", [
    "*¿Vuelve el clásico?* Atlético y San Martín podrían enfrentarse en enero, después de ocho años. La necesidad de recaudar aparece como uno de los motivos.",
    "*Drones en la UNT:* la universidad sumó 4 drones con cámaras térmicas y visión nocturna para patrullar sus predios, y un centro de monitoreo con 22 cámaras.",
    "*Ruta 9:* Nación y Santiago firmaron la autovía de 14,7 km entre Termas y el límite con Tucumán. De este lado ya se trabaja en el Acceso Sur (2,85 km, más de $40.000 millones).",
], [("clasico.jpg", "8% 50%"), ("drones.jpg", "40% 50%"), ("ruta9.jpg", "45% 40%")], alto=540))

# 09 AGENDA
agenda = [
    ("LUN 7", "21 h", "<b>“Castelli, el rayo”</b> · Teatro Alberdi (Jujuy 92) · $15.000 a $40.000"),
    ("MAR 8", "15 h", "<b>Mercado Navideño</b> en plaza Independencia. A la noche se encienden el Paseo de calle Congreso y el árbol del lago San Miguel"),
    ("VIE 11", "21 h", "<b>Coro de niños del Ente Cultural</b> · Teatro Orestes Caviglia · $10.000 (2x1)"),
    ("VIE 11", "", "<b>Eruca Sativa</b> · Teatro Puerto Libertad · gira por el NOA"),
    ("SÁB 12 · DOM 13", "21 h · 20 h", "<b>“El Cascanueces”</b> · Ballet y Orquesta Estables · Teatro San Martín"),
    ("DOM 13 → LUN 14", "madrugada", "<b>Lluvia de estrellas Gemínidas:</b> hasta 120 por hora, lejos de las luces de la ciudad"),
]
filas = "".join(f'<div class="ev"><div class="cuando"><b>{d}</b><small>{h}</small></div><p>{t}</p></div>' for d, h, t in agenda)
S.append(
    f'<section class="slide">{bloque_foto(91, [("castelli.jpg","50% 40%"),("navidad.jpg","45% 40%"),("cascanueces.jpg","30% 50%"),("geminidas.png","50% 50%")], alto=300)}{barra(10)}'
    f'<div class="cuerpo" style="top:410px"><div class="tag">AGENDA</div><h1>LO QUE <em>SE VIENE</em></h1>'
    f'<div class="agenda">{filas}</div></div>{pie()}</section>'
)

# 10 CIERRE
S.append(
    f'<section class="slide cierre">{barra(11)}<div class="cuerpo" style="top:150px">'
    f'<div class="tag">RUIDO TV</div><h1 class="gigante">ESTO FUE<br>EL FINDE.<br><em>HACEMOS<br>RUIDO.</em></h1>'
    f'<p class="bajada">¿Qué pasó en tu barrio? Contanos en los comentarios.<br>Guardalo y compartilo.</p></div>'
    f'{bloque_foto(5, [("constanza.jpg","20% 25%"),("jaldo.webp","55% 30%"),("operativo.png","60% 30%"),("velardez.jpg","55% 20%"),("cascanueces.jpg","50% 50%")], alto=260, top=930)}{pie("ruidotv.com")}</section>'
)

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
.onda{{position:absolute;left:0;pointer-events:none}}
.barra{{position:absolute;top:0;left:0;right:0;height:96px;display:flex;align-items:center;justify-content:space-between;padding:0 44px;z-index:3}}
.logo{{height:46px}}
.meta{{display:flex;gap:18px;align-items:center;font-weight:800;font-size:22px;letter-spacing:.08em}}
.meta span{{color:#D7FF1F}} .meta b{{background:#fff;color:#0A0A0A;padding:6px 12px;font-family:Archivo;font-weight:400}}
.cuerpo{{position:absolute;left:56px;right:56px;z-index:2}}
.tag{{display:inline-block;background:#D7FF1F;color:#0A0A0A;font-weight:800;font-size:22px;letter-spacing:.14em;padding:8px 16px;margin-bottom:18px;transform:skewX(-8deg)}}
.tag.alerta{{background:#FF3B8B;color:#fff}}
h1{{font-family:Archivo;font-weight:400;font-size:66px;line-height:1.0;text-transform:uppercase;letter-spacing:-.01em;margin-bottom:24px}}
h1 em,li em{{font-style:normal;color:#D7FF1F}}
h1.gigante{{font-size:112px;line-height:.95}}
ul{{list-style:none;display:flex;flex-direction:column;gap:16px}}
li{{font-size:29px;line-height:1.32;padding-left:30px;position:relative;color:#E8E8E8}}
li::before{{content:"";position:absolute;left:0;top:13px;width:14px;height:14px;background:#D7FF1F}}
li em{{font-weight:800}}
.bajada{{font-size:32px;line-height:1.3;color:#E8E8E8;max-width:900px}}
.ayuda{{margin-top:20px;border:3px solid #FF3B8B;padding:14px 18px;font-size:24px;font-weight:600}}
.ayuda b{{color:#FF3B8B}}
.nota{{margin-top:16px;font-size:20px;color:#9A9A9A}}
.pie{{position:absolute;left:56px;right:56px;bottom:34px;display:flex;justify-content:space-between;font-weight:800;font-size:22px;letter-spacing:.04em;color:#9A9A9A;z-index:3}}
.pie span:first-child{{color:#fff;font-family:Archivo;font-weight:400}}
.clima{{display:flex;flex-direction:column;gap:10px}}
.dia{{display:grid;grid-template-columns:150px 84px 92px 64px 1fr;align-items:center;gap:14px;border-bottom:1px solid #2A2A2A;padding:2px 0 4px}}
.dia b{{font-family:Archivo;font-weight:400;font-size:30px}}
.dia strong{{font-family:Archivo;font-weight:400;font-size:44px;color:#D7FF1F}}
.dia small{{font-size:28px;color:#9A9A9A;font-weight:600}}
.dia p{{font-size:24px;line-height:1.2;color:#E8E8E8}}
.ll{{display:block;font-size:20px;font-weight:800;color:#7FD3FF;margin-top:2px}}
.finde{{display:flex;gap:14px;align-items:center;font-weight:800;font-size:20px;letter-spacing:.1em;color:#9A9A9A;margin:-6px 0 14px}}
.finde span{{border:2px solid #D7FF1F;color:#fff;padding:5px 12px;letter-spacing:.04em;font-size:22px}}
.agenda{{display:flex;flex-direction:column;gap:12px}}
.ev{{display:grid;grid-template-columns:290px 1fr;gap:20px;align-items:start;border-left:6px solid #D7FF1F;padding:6px 0 6px 18px;background:linear-gradient(90deg,#161616,transparent)}}
.cuando b{{display:block;font-family:Archivo;font-weight:400;font-size:26px;line-height:1.1}}
.cuando small{{font-size:20px;color:#D7FF1F;font-weight:800}}
.ev p{{font-size:23px;line-height:1.3;color:#E8E8E8}}
.ev p b{{color:#fff}}
.cierre{{background:radial-gradient(circle at 80% 20%,#1d2400 0,#0A0A0A 55%)}}
"""

OUT.write_text(
    f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>El finde en Tucumán · RUIDO TV</title>'
    f"<style>{CSS}</style></head><body>{''.join(S)}</body></html>",
    encoding="utf-8",
)
print("OK", OUT, len(S), "placas")
