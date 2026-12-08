# Carrusel de efemérides del martes 8/12. Estilo fijo: redes/plantillas/estilo_ruido.py
# Uso: python3 generar.py && node ../../plantillas/exportar_carrusel.js .
# fotos/arbolito.jpg es de La Nación (medio): no se sube al repositorio (.gitignore). Ver texto-publicacion.md
import sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "plantillas"))
from estilo_ruido import Carrusel, lista, hitos

c = Carrusel(AQUI / "fotos", "EFEMÉRIDES · MAR 8 DIC", 6)

# 01 PORTADA
c.portada([("inmaculada.jpg", "50% 9%")], [("arbolito.jpg", "40% 55%")],
          "🙏 INMACULADA CONCEPCIÓN", "🎄 ARMADO DEL ARBOLITO",
          "MARTES 8 · HOY CELEBRAMOS", "LA VIRGEN Y", "EL ARBOLITO")

# 02 INMACULADA · SALUDO
c.placa("🙏 INMACULADA CONCEPCIÓN", "¡FELIZ DÍA DE LA *VIRGEN*!", lista([
    "Hoy es *feriado nacional* por el Día de la *Inmaculada Concepción de María*.",
    "En el norte se vive a lo grande: es el día central de la fiesta de la *Virgen del Valle* en Catamarca, con miles de peregrinos, muchos de ellos *tucumanos*.",
]), [("inmaculada.jpg", "50% 11%")], alto=640, seed=21)

# 03 INMACULADA · HISTORIA
c.placa("🙏 ¿POR QUÉ HOY?", "UN DOGMA DE *1854*", hitos([
    ("1854", "El *8 de diciembre*, el papa *Pío IX* proclamó el dogma de la *Inmaculada Concepción*: la Iglesia afirma que María nació sin pecado original."),
    ("HOY", "La fecha es *feriado nacional inamovible* en la Argentina."),
    ("NOA", "En Catamarca, la *Misa a las 9* y la *procesión* de la tarde cierran las fiestas de la *Virgen del Valle*."),
]), [("basilica-catamarca.jpg", "50% 55%")], alto=470, seed=33)

# 04 ARBOLITO · SALUDO
c.placa("🎄 ARMADO DEL ARBOLITO", "¡HOY SE ARMA EL *ARBOLITO*!", lista([
    "Es tradición: cada *8 de diciembre* las familias argentinas arman el *árbol de Navidad* y muchas, también el *pesebre*.",
    "Luces, guirnaldas, la estrella arriba... *¿ya armaste el tuyo?*",
    "*Mandanos la foto* o etiquetanos: compartimos los más lindos. 📸",
]), [("arbolito.jpg", "40% 50%")], alto=600, seed=47)

# 05 ARBOLITO · HISTORIA
c.placa("🎄 ¿POR QUÉ HOY?", "UNA COSTUMBRE CON *MUCHA HISTORIA*", hitos([
    ("ANTES", "El árbol viene de antiguos *ritos europeos del solsticio de invierno*, que después el cristianismo hizo propios."),
    ("1807", "Se dice que ese año un *inmigrante irlandés* armó el primer árbol de Navidad en la Argentina."),
    ("8 / 12", "No hay un origen confirmado para la fecha: se la asocia con la *Inmaculada Concepción*, la madre de Jesús."),
]), [("arbol-plaza-de-mayo.jpg", "50% 30%")], alto=470, seed=59)

# 06 UN DÍA COMO HOY + CIERRE
c.placa("📅 UN DÍA COMO HOY", "TAMBIÉN PASÓ UN *8 DE DICIEMBRE*", hitos([
    ("1980", "Asesinan a *John Lennon* en Nueva York, frente al edificio *Dakota*. Tenía 40 años."),
    ("1985", "*Argentinos Juniors* empata 2-2 con la *Juventus* en la final Intercontinental de Tokio; pierde por penales."),
    ("2020", "Muere *Alejandro Sabella*, técnico de la Selección subcampeona del *Mundial 2014*."),
]) + '<div class="cierre">¡FELIZ DÍA A TODOS!</div>',
    [("lennon.jpg", "50% 30%"), ("sabella.jpg", "50% 25%")], alto=440, seed=71, pie_txt="Seguinos para más 🔊")

c.guardar(AQUI / "carrusel.html", "Efemérides 08/12")
