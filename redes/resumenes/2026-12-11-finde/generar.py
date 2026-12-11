# Carrusel del viernes 11/12: lo que pasó en la semana + clima del finde. Estilo fijo: redes/plantillas/estilo_ruido.py
# Uso: python3 generar.py && node ../../plantillas/exportar_carrusel.js .
# Las fotos de medios NO se suben al repositorio (ver .gitignore y fuentes-y-texto.md)
import sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "plantillas"))
from estilo_ruido import Carrusel, lista, icono

c = Carrusel(AQUI / "fotos", "VIE 11 DIC", 8)

# 01 PORTADA
c.portada([("clima-finde.jpg", "50% 40%"), ("final.jpg", "50% 35%")],
          [("presupuesto.jpg", "50% 60%"), ("duki.jpg", "40% 30%")],
          "⛅ EL CLIMA DEL FINDE", "⚽ SÁBADO DE FINAL",
          "VIERNES 11 DE DICIEMBRE", "LA SEMANA", "Y EL FINDE")

# 02 CLIMA (SMN vía La Nación y El Ocho para hoy; finde: Cadena 3, Los Primeros, Ruralnet)
fr = [("HOY VIE", "lluvia", "28°", "Chaparrones y tormentas débiles", "10–40%"),
      ("SÁBADO", "parcial", "29°", "Calor y algunas nubes", ""),
      ("DOMINGO", "tormenta", "29°", "Vuelven las tormentas desde la tarde", "")]
franjas = '<div class="franjas">' + "".join(
    f'<div class="franja"><b>{k}</b>{icono(i)}' + (f"<strong>{t}</strong>" if t else "") + f"<p>{d}"
    + (f'<span class="ll">Lluvia {ll}</span>' if ll else "") + "</p></div>" for k, i, t, d, ll in fr) + "</div>"
c.placa("⛅ CLIMA · TUCUMÁN", "EL *FINDE*, DÍA POR DÍA", franjas + lista([
    "El jueves rigió la *alerta amarilla* por tormentas en gran parte de la provincia.",
    "El *sábado* es el día más lindo. El *lunes* sigue inestable, con más lluvias.",
]), [("clima-finde.jpg", "50% 45%"), ("lluvia.jpg", "50% 50%")], alto=300, seed=13)

# 03 PRESUPUESTO 2027
c.placa("🏛 TUCUMÁN · LEGISLATURA", "SE APROBÓ EL *PRESUPUESTO 2027*", lista([
    "Fue el *jueves 10*: *40 votos a favor y 7 en contra*.",
    "Prevé gastos por *$7,35 billones* para el año que viene.",
    "También se prorrogaron hasta fines de 2027 las *leyes de emergencia*, entre ellas la hídrica y social y la del sistema eléctrico.",
]), [("presupuesto.jpg", "50% 55%")], alto=560, seed=29)

# 04 MILEI, TRES AÑOS
c.placa("🇦🇷 PAÍS · POLÍTICA", "MILEI CUMPLIÓ *TRES AÑOS* EN LA PRESIDENCIA", lista([
    "Lo celebró el *jueves 10* sin cadena nacional: con un *acto de La Libertad Avanza en Pilar*.",
    "Fueron *más de 2.000 dirigentes*. El encuentro funcionó como el arranque de la campaña por la *provincia de Buenos Aires* en 2027.",
]), [("milei.jpg", "45% 40%")], alto=600, seed=43)

# 05 DUKI
c.placa("🎤 MÚSICA · HOY 16 H", "SALEN LAS ENTRADAS PARA *DUKI*", lista([
    "Hoy a las *16* arranca la *venta general*, en la web oficial de Duki.",
    "Toca el *domingo 4 de abril de 2027* en el *Palacio de los Deportes*.",
    "Elegí la fecha *San Miguel de Tucumán, 4 de abril*.",
]), [("duki.jpg", "40% 25%")], alto=600, seed=57)

# 06 LA FINAL
c.placa("⚽ FÚTBOL · MAÑANA", "*RIVER* VS. *CENTRAL*: LA FINAL DEL CLAUSURA", lista([
    "*Sábado 12 a las 19*, en el *Estadio Único de La Plata*.",
    "Lo pasan *ESPN Premium* y *TNT Sports*. Arbitra *Yael Falcón Pérez*.",
    "Si terminan empatados, hay *alargue*. *¿Quién sale campeón?* 👇",
]), [("final.jpg", "50% 35%")], alto=600, seed=61)

# 07 AGENDA
c.placa("🎭 AGENDA DEL FINDE", "PLANES PARA *SÁBADO Y DOMINGO*", lista([
    "*El Cascanueces*: sáb 21 h y dom 20 h, Teatro San Martín.",
    "*Orquestas Populares*: sáb 19 h, Complejo Ledesma. Gratis.",
    "*Ciclo Esquinas* (rap, freestyle, arte urbano): dom 17 h, Casa de la Cultura. Gratis.",
    "*Lluvia de estrellas*: la noche del domingo es la mejor para ver las Gemínidas.",
]), [("cascanueces.jpg", "50% 50%"), ("agenda.jpg", "50% 30%")], alto=470, seed=71)

# 08 CIERRE
c.placa("🔊 RUIDO TV", "BUEN *FINDE*, TUCUMÁN", lista([
    "¿Qué planes tenés para el sábado y el domingo? *Contanos en los comentarios.*",
    "Guardalo y *pasáselo* a quien lo necesite.",
]), [("clima-finde.jpg", "50% 40%"), ("final.jpg", "50% 35%"), ("cascanueces.jpg", "50% 50%")], alto=640, seed=83,
    pie_txt="Seguinos para más 🔊")

c.guardar(AQUI / "carrusel.html", "La semana y el finde · 11 de diciembre")
