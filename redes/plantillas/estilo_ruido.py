# Estilo fijo de los carruseles de RUIDO TV (el de las efemérides del 07/12 y el resumen del finde):
# barra con logo arriba, foto real con líneas de TV, borde inferior en onda de sonido lima,
# contenido sobre negro y "Hacemos ruido." al pie. Lo usan los generar.py de cada carrusel.
import math
import random
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
FUENTES = RAIZ / "assets" / "fuentes"
LOGO = RAIZ / "marca" / "02-logos" / "v1" / "logo-principal-transparente-para-fondo-oscuro.svg"
W, H = 1080, 1350


class Carrusel:
    def __init__(self, fotos: Path, rotulo: str, total: int):
        self.fotos, self.rotulo, self.total, self.S = Path(fotos), rotulo, total, []

    def foto(self, nombre):
        return (self.fotos / nombre).as_uri()

    # ---------- piezas ----------
    def capas(self, imgs, ancho=W):
        n = len(imgs)
        return "".join(
            f'<div class="corte" style="left:{i * ancho / n:.0f}px;width:{ancho / n + 1:.0f}px;'
            f"background-image:url('{self.foto(a)}');background-position:{pos}\"></div>"
            for i, (a, pos) in enumerate(imgs))

    def bloque_foto(self, seed, imgs, alto=560, top=96):
        pts = onda(seed, W, alto - 34, 16)
        poly = ", ".join(["0px 0px", f"{W}px 0px"] + [f"{x:.0f}px {y:.0f}px" for x, y in reversed(pts)])
        linea = " ".join(f"{x:.0f},{y + 14:.0f}" for x, y in pts)
        return (
            f'<div class="foto" style="top:{top}px;height:{alto + 20}px;clip-path:polygon({poly})">{self.capas(imgs)}'
            f'<div class="scan"></div></div>'
            f'<svg class="onda" style="top:{top}px" width="{W}" height="{alto + 40}">'
            f'<polyline points="{linea}" fill="none" stroke="#0A0A0A" stroke-width="13" stroke-linejoin="bevel" transform="translate(0 -5)"/>'
            f'<polyline points="{linea}" fill="none" stroke="#D7FF1F" stroke-width="5" stroke-linejoin="bevel"/></svg>')

    def barra(self, n):
        return (f'<div class="barra"><img class="logo" src="{LOGO.as_uri()}">'
                f'<div class="meta"><span>{self.rotulo}</span><b>{n:02d}/{self.total:02d}</b></div></div>')

    def portada(self, arriba, abajo, tag_izq, tag_der, chico, linea1, linea2):
        """Portada con banda diagonal de bordes en onda (igual a la del 07/12)."""
        X0, Y0, X1, Y1 = -40, 860, W + 40, 460
        ang = math.degrees(math.atan2(Y1 - Y0, X1 - X0))
        media = 128
        nx, ny = -(Y1 - Y0), (X1 - X0)
        L = math.hypot(nx, ny); nx, ny = nx / L, ny / L
        sup = onda_diagonal(4, X0 - nx * media, Y0 - ny * media, X1 - nx * media, Y1 - ny * media, 14)
        inf = onda_diagonal(9, X0 + nx * media, Y0 + ny * media, X1 + nx * media, Y1 + ny * media, 14)
        P = lambda pts: " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
        cx, cy = (X0 + X1) / 2, (Y0 + Y1) / 2
        a = self.capas(arriba).replace('class="corte" style="', 'class="corte" style="top:96px;height:560px;bottom:auto;')
        b = self.capas(abajo).replace('class="corte" style="', 'class="corte" style="top:640px;height:620px;bottom:auto;')
        self.S.append(
            f'<section class="slide">{a}{b}<div class="scan" style="top:96px;bottom:90px"></div>'
            f'<svg class="onda" style="top:0;z-index:2" width="{W}" height="{H}">'
            f'<polygon points="{P(sup + list(reversed(inf)))}" fill="#0A0A0A"/>'
            f'<polyline points="{P(sup)}" fill="none" stroke="#D7FF1F" stroke-width="6" stroke-linejoin="bevel"/>'
            f'<polyline points="{P(inf)}" fill="none" stroke="#D7FF1F" stroke-width="6" stroke-linejoin="bevel"/></svg>'
            f'{self.barra(1)}'
            f'<div class="tag lado" style="left:56px;top:130px">{tag_izq}</div>'
            f'<div class="tag lado" style="right:56px;top:1176px">{tag_der}</div>'
            f'<div class="diag" style="left:{cx - 600:.0f}px;top:{cy - 120:.0f}px;transform:rotate({ang:.1f}deg)">'
            f'<small>{chico}</small><b>{linea1}</b><b><em>{linea2}</em></b></div>{pie()}</section>')

    def placa(self, tag, titulo, cuerpo, imgs, alto=600, seed=None, pie_txt="Deslizá →", alerta=False):
        n = len(self.S) + 1
        cls = "tag alerta" if alerta else "tag"
        self.S.append(
            f'<section class="slide">{self.bloque_foto(seed or n * 7, imgs, alto)}{self.barra(n)}'
            f'<div class="cuerpo" style="top:{96 + alto + 8}px"><div class="{cls}">{tag}</div>'
            f'<h1>{resaltar(titulo)}</h1>{cuerpo}</div>{pie(pie_txt)}</section>')

    def guardar(self, salida: Path, titulo):
        salida.write_text(
            f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{titulo} · RUIDO TV</title>'
            f"<style>{CSS}</style></head><body>{''.join(self.S)}</body></html>", encoding="utf-8")
        print("OK", len(self.S), "placas")


def onda(seed, ancho, base, amp):
    rnd = random.Random(seed)
    pts, x = [], 0
    while x <= ancho:
        pico = amp * (2.4 if rnd.random() < 0.12 else 1)
        pts.append((x, base + rnd.uniform(-pico, pico)))
        x += rnd.choice([14, 18, 22, 26])
    pts[-1] = (ancho, pts[-1][1])
    return pts


def onda_diagonal(seed, x0, y0, x1, y1, amp):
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


def pie(texto="Deslizá →"):
    return f'<div class="pie"><span>Hacemos ruido.</span><span>{texto}</span></div>'


def resaltar(t):
    partes = t.split("*")
    return "".join(f"<em>{p}</em>" if i % 2 else p for i, p in enumerate(partes))


def lista(items):
    return "<ul>" + "".join(f"<li>{resaltar(i)}</li>" for i in items) + "</ul>"


def hitos(items):
    return '<div class="hitos">' + "".join(
        f'<div class="hito"><b>{a}</b><p>{resaltar(t)}</p></div>' for a, t in items) + "</div>"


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
.onda{{position:absolute;left:0;pointer-events:none;z-index:1}}
.barra{{position:absolute;top:0;left:0;right:0;height:96px;display:flex;align-items:center;justify-content:space-between;padding:0 44px;z-index:3;background:#0A0A0A}}
.logo{{height:46px}}
.meta{{display:flex;gap:18px;align-items:center;font-weight:800;font-size:22px;letter-spacing:.08em}}
.meta span{{color:#D7FF1F}} .meta b{{background:#fff;color:#0A0A0A;padding:6px 12px;font-family:Archivo;font-weight:400}}
.cuerpo{{position:absolute;left:56px;right:56px;z-index:2}}
.tag{{display:inline-block;background:#D7FF1F;color:#0A0A0A;font-weight:800;font-size:22px;letter-spacing:.14em;padding:8px 16px;margin-bottom:18px;transform:skewX(-8deg)}}
.tag.alerta{{background:#FF3B8B;color:#fff}}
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
.franjas{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:22px}}
.franja{{border-top:5px solid #D7FF1F;background:#141414;padding:14px 18px 18px}}
.franja b{{font-weight:800;font-size:22px;letter-spacing:.12em;color:#9A9A9A}}
.franja strong{{display:block;font-family:Archivo;font-weight:400;font-size:64px;color:#D7FF1F;line-height:1.1}}
.franja p{{font-size:24px;line-height:1.25;color:#E8E8E8}}
.franja .ll{{display:block;font-size:20px;font-weight:800;color:#7FD3FF;margin-top:6px}}
.ico{{display:block;margin:4px 0}}
"""


# Íconos de clima propios (mismos del resumen del finde)
def _nube(color, dx=0, dy=0, s=1):
    return (f'<g transform="translate({dx} {dy}) scale({s})" fill="{color}">'
            '<circle cx="32" cy="54" r="14"/><circle cx="52" cy="44" r="19"/><circle cx="70" cy="56" r="12"/>'
            '<rect x="32" y="52" width="38" height="16"/></g>')


def _gotas(xs):
    return "".join(f'<line x1="{x}" y1="76" x2="{x-6}" y2="90" stroke="#7FD3FF" stroke-width="5" stroke-linecap="round"/>' for x in xs)


_RAYO = '<path d="M54 66 42 84h10l-6 14 18-21H54l6-11z" fill="#D7FF1F"/>'
ICONOS = {"lluvia": _nube("#D9D9D9") + _gotas((38, 54, 70)),
          "tormenta": _nube("#9A9A9A") + _gotas((34, 76)) + _RAYO,
          "parcial": '<circle cx="66" cy="34" r="16" fill="#D7FF1F"/>' + _nube("#D9D9D9", 0, 10)}


def icono(k, tam=70):
    return f'<svg class="ico" viewBox="0 0 100 100" width="{tam}" height="{tam}">{ICONOS[k]}</svg>'
