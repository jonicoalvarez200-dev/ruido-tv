# Carrusel de noticias del miércoles 9/12 + clima. Estilo fijo: redes/plantillas/estilo_ruido.py
# Uso: python3 generar.py && node ../../plantillas/exportar_carrusel.js .
# Las fotos de medios NO se suben al repositorio (ver .gitignore y fuentes-y-texto.md)
import sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "plantillas"))
from estilo_ruido import Carrusel, lista, icono

c = Carrusel(AQUI / "fotos", "HOY · MIÉ 9 DIC", 7)

# 01 PORTADA
c.portada([("temporal.jpg", "50% 60%"), ("duki.jpg", "35% 30%")],
          [("milei.jpg", "50% 25%"), ("final.jpg", "50% 30%")],
          "⛈ SIGUE LA ALERTA", "🎤 DUKI VUELVE A TUCUMÁN",
          "MIÉRCOLES 9 DE DICIEMBRE", "LO QUE TENÉS", "QUE SABER HOY")

# 02 CLIMA (SMN vía La Nación, Examedia, Entérate, Primera Fuente)
fr = [("MAÑANA", "tormenta", "20°", "Tormentas, algunas fuertes", "40–70%"),
      ("TARDE", "parcial", "~30°", "Mejora: parcialmente nublado", ""),
      ("JUEVES", "lluvia", "", "Vuelven las lluvias", "")]
franjas = '<div class="franjas">' + "".join(
    f'<div class="franja"><b>{k}</b>{icono(i)}' + (f"<strong>{t}</strong>" if t else "") + f"<p>{d}"
    + (f'<span class="ll">Lluvia {ll}</span>' if ll else "") + "</p></div>" for k, i, t, d, ll in fr) + "</div>"
c.placa("⚠ ALERTA AMARILLA · TUCUMÁN", "MIÉRCOLES *INESTABLE*", franjas + lista([
    "Rige la alerta por tormentas en Capital y gran parte de la provincia: *20 a 40 mm* y ráfagas de *más de 60 km/h*.",
    "El temporal del lunes dejó *72 emergencias*: árboles caídos y cortes de luz, sobre todo en la Capital.",
]), [("temporal.jpg", "50% 55%"), ("cielo.jpg", "50% 50%")], alto=330, seed=13, alerta=True)

# 03 DUKI
c.placa("🎤 MÚSICA · TUCUMÁN", "*DUKI* VUELVE AL PALACIO DE LOS DEPORTES", lista([
    "Toca el *domingo 4 de abril de 2027*, dentro de su gira por las *23 provincias*.",
    "Preventa: *mañana jueves 10 a las 16*, solo con Mastercard del Banco Nación.",
    "Venta general: *viernes 11 a las 16*, en la web oficial de Duki. Precios: todavía sin anunciar.",
]), [("duki.jpg", "35% 25%")], alto=600, seed=29)

# 04 BANCO CENTRAL
c.placa("🏛 PAÍS · ECONOMÍA", "MILEI PROMULGA LA *REFORMA DEL BANCO CENTRAL*", lista([
    "Hoy encabeza un acto en el *BCRA* para promulgar la nueva *Carta Orgánica*, que aprobó el Congreso.",
    "El cambio central: el Banco Central *ya no podrá financiar al Tesoro*.",
    "Mañana, *10 de diciembre*, se cumplen *tres años* de su llegada a la Presidencia.",
]), [("milei.jpg", "50% 22%"), ("bcra.jpg", "50% 45%")], alto=580, seed=43)

# 05 LA FINAL
c.placa("⚽ FÚTBOL · EL SÁBADO", "*RIVER* VS. *CENTRAL*: YA HAY ÁRBITRO", lista([
    "La final la dirige *Yael Falcón Pérez*. Sábado 12 a las *19*, en el *Estadio Único de La Plata*.",
    "Entradas *solo online* (Deportick): no habrá venta en boleterías el día del partido.",
    "Si terminan empatados, se juega *alargue de 30 minutos*.",
]), [("final.jpg", "50% 30%")], alto=600, seed=57)

# 06 CLÁSICO TUCUMANO
c.placa("⚽ ATLÉTICO · SAN MARTÍN", "¿VUELVE EL *CLÁSICO TUCUMANO*?", lista([
    "Los dos clubes negocian con el Gobierno *dos amistosos en enero* para recaudar fondos.",
    "No se cruzan desde el *1 de diciembre de 2018*. Falta el OK de los cuerpos técnicos, en plena pretemporada.",
    "*¿Vos irías?* Contanos en los comentarios. 👇",
]), [("monumental.jpg", "50% 55%"), ("ciudadela.jpg", "50% 50%")], alto=600, seed=61)

# 07 CIERRE
c.placa("🔊 RUIDO TV", "PARAGUAS A MANO Y *BUEN MIÉRCOLES*", lista([
    "¿Cómo está el cielo en tu barrio? *Contanos en los comentarios.*",
    "Guardalo y *pasáselo* a quien lo necesite.",
]), [("temporal.jpg", "50% 50%"), ("duki.jpg", "35% 30%"), ("final.jpg", "50% 30%")], alto=640, seed=71,
    pie_txt="Seguinos para más 🔊")

c.guardar(AQUI / "carrusel.html", "Hoy · 9 de diciembre")
