# Carrusel de noticias del martes 8/12 (feriado) + clima. Estilo fijo: redes/plantillas/estilo_ruido.py
# Uso: python3 generar.py && node ../../plantillas/exportar_carrusel.js .
# Las fotos de medios NO se suben al repositorio (carpeta fotos/ en .gitignore): ver fuentes-y-texto.md
import sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "plantillas"))
from estilo_ruido import Carrusel, lista, icono

c = Carrusel(AQUI / "fotos", "HOY · MAR 8 DIC", 7)

# 01 PORTADA
c.portada([("clima.jpg", "50% 60%"), ("peregrinos.jpg", "50% 45%")],
          [("nava.jpg", "45% 30%"), ("final.jpg", "60% 40%")],
          "⛈ ALERTA POR TORMENTAS", "⚽ SE VIENE LA FINAL",
          "MARTES 8 DE DICIEMBRE", "LO QUE TENÉS", "QUE SABER HOY")

# 02 CLIMA (SMN vía La Gaceta y Canal 10)
fr = [("MAÑANA", "lluvia", "24°", "Lluvias aisladas", "10–40%"),
      ("TARDE", "tormenta", "27°", "Tormentas aisladas", ""),
      ("NOCHE", "tormenta", "23°", "Posibles tormentas fuertes", "40–70%")]
franjas = '<div class="franjas">' + "".join(
    f'<div class="franja"><b>{k}</b>{icono(i)}<strong>{t}</strong><p>{d}'
    + (f'<span class="ll">Lluvia {ll}</span>' if ll else "") + "</p></div>" for k, i, t, d, ll in fr) + "</div>"
c.placa("⚠ ALERTA AMARILLA · TUCUMÁN", "FERIADO *PASADO POR AGUA*", franjas + lista([
    "Pueden caer *20 a 40 mm*, con mucha actividad eléctrica, *granizo* y ráfagas de *más de 60 km/h*.",
    "Alcanza a Capital, Yerba Buena, Cruz Alta, Burruyacú, Famaillá, Leales, Simoca y más departamentos.",
]), [("clima.jpg", "50% 55%")], alto=330, seed=11, alerta=True)

# 03 VIRGEN DEL VALLE
c.placa("🙏 FE · CATAMARCA", "HOY ES EL DÍA DE LA *VIRGEN DEL VALLE*", lista([
    "Miles de peregrinos llegaron a Catamarca caminando o en bici; muchos acamparon en el *parque Adán Quiroga*.",
    "Hoy es la jornada central: *misa a las 9* y, por la tarde, la gran *procesión* que cierra las fiestas.",
    "En el camino, hay tucumanos que esperan a los peregrinos al costado de la ruta con *agua, comida y un lugar para descansar*.",
]), [("peregrinos.jpg", "50% 50%"), ("basilica-catamarca.jpg", "50% 60%")], alto=560, seed=23)

# 04 LA FINAL
c.placa("⚽ FÚTBOL · EL SÁBADO", "*RIVER* VS. *ROSARIO CENTRAL*: LA FINAL", lista([
    "Se juega el *sábado 12 a las 19*, a partido único, en el *Estadio Único de La Plata*.",
    "River llegó tras golear *6 a 1 a Independiente*; Central eliminó a *Boca 2 a 0*.",
    "La pasan *ESPN Premium* y *TNT Sports*. El campeón jugará contra *Belgrano* el Trofeo de Campeones.",
]), [("final.jpg", "55% 40%")], alto=600, seed=37)

# 05 MILEI
c.placa("🏛 PAÍS · ECONOMÍA", "MILEI: “TENEMOS *LOS DÓLARES* PARA 2027”", lista([
    "En una entrevista con *CNN en Español*, el Presidente aseguró que tiene el *financiamiento cerrado* para enfrentar turbulencias el año que viene.",
    "También admitió un error: dijo que *subestimó cuánto iba a durar el conflicto en Medio Oriente* y cómo pegaba en la economía.",
]), [("milei-lg.jpg", "60% 30%")], alto=600, seed=41)

# 06 SILVIO NAVA
c.placa("🖤 ATLÉTICO TUCUMÁN", "ADIÓS A *SILVIO NAVA*", lista([
    "El histórico jefe de prensa del Decano murió a los *59 años*. Según el club, habría sufrido un *infarto*.",
    "Estaba al frente de la prensa desde *2004*: acompañó al club desde el Argentino A hasta Primera.",
    "Fue autor del libro *“La hazaña de Quito”*. Nuestro abrazo a su familia y a todo el mundo Decano.",
]), [("nava.jpg", "50% 25%")], alto=600, seed=53)

# 07 CIERRE
c.placa("🔊 RUIDO TV", "CUIDATE DE LA TORMENTA Y *DISFRUTÁ EL FERIADO*", lista([
    "¿Cómo está el cielo en tu barrio? *Contanos en los comentarios.*",
    "Guardalo y *pasáselo* a quien lo necesite.",
]), [("basilica-catamarca.jpg", "50% 55%"), ("clima.jpg", "50% 50%"), ("final.jpg", "60% 40%")], alto=640, seed=67,
    pie_txt="Seguinos para más 🔊")

c.guardar(AQUI / "carrusel.html", "Hoy · 8 de diciembre")
