# Carrusel de efemérides del miércoles 9/12. Estilo fijo: redes/plantillas/estilo_ruido.py
# Uso: python3 generar.py && node ../../plantillas/exportar_carrusel.js .
# Fotos de Wikimedia Commons (dominio público), salvo independiente.jpg (Infobae, no se sube) (ver texto-publicacion.md)
import sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "plantillas"))
from estilo_ruido import Carrusel, lista, hitos

c = Carrusel(AQUI / "fotos", "EFEMÉRIDES · MIÉ 9 DIC", 6)

# 01 PORTADA
c.portada([("hopper.jpg", "50% 30%")], [("ayacucho.jpg", "50% 45%")],
          "💻 DÍA DE LA INFORMÁTICA", "⚔ BATALLA DE AYACUCHO",
          "MIÉRCOLES 9 · HOY RECORDAMOS", "LA INFORMÁTICA", "Y AYACUCHO")

# 02 INFORMÁTICA · SALUDO
c.placa("💻 DÍA DE LA INFORMÁTICA", "¡FELIZ DÍA A LOS QUE *HACEN ANDAR TODO*!", lista([
    "Hoy es el *Día de la Informática*: va para programadores, técnicos y para el que te arregla la compu.",
    "Y también para el que configura el *wifi de toda la familia*. 😅",
    "*Etiquetá* a tu informático de confianza. 💻",
]), [("hopper.jpg", "50% 16%")], alto=620, seed=19)

# 03 INFORMÁTICA · ¿POR QUÉ HOY?
c.placa("💻 ¿POR QUÉ HOY?", "POR *GRACE HOPPER*, PIONERA DE LAS COMPUS", hitos([
    ("1906", "Nace en Nueva York *Grace Hopper*, matemática y pionera de la programación."),
    ("1947", "Su equipo encontró una *polilla* trabada en la computadora Mark II y la pegó en el cuaderno: un *“bug”* de verdad."),
    ("1983", "En el *Primer Encuentro de Profesionales Informáticos* se eligió su cumpleaños como el día de la informática."),
]), [("bug.jpg", "50% 40%")], alto=440, seed=31)

# 04 AYACUCHO
c.placa("⚔ 9 DE DICIEMBRE DE 1824", "AYACUCHO: LA BATALLA QUE *SELLÓ LA INDEPENDENCIA*", lista([
    "En la *pampa de Quinua* (Perú), el ejército patriota de *Antonio José de Sucre* venció al del virrey *José de La Serna*.",
    "El virrey cayó prisionero. Fue el *golpe final* al dominio español en Sudamérica.",
]), [("ayacucho.jpg", "50% 45%"), ("sucre.jpg", "50% 15%")], alto=600, seed=37)

# 05 JUICIO A LAS JUNTAS
c.placa("⚖ 9 DE DICIEMBRE DE 1985", "LA SENTENCIA DEL *JUICIO A LAS JUNTAS*", lista([
    "La Cámara Federal condenó a *Videla* y *Massera* a *reclusión perpetua*; a *Viola*, a 17 años; a *Lambruschini*, a 8, y a *Agosti*, a 4 y medio.",
    "Un juicio histórico: la *Justicia civil* juzgó a los jefes de la última dictadura. *Nunca más.*",
]), [("juntas.jpg", "50% 40%")], alto=560, seed=49)

# 06 UN DÍA COMO HOY + CIERRE
c.placa("📅 UN DÍA COMO HOY", "TAMBIÉN PASÓ UN *9 DE DICIEMBRE*", hitos([
    ("1984", "*Independiente* le gana *1 a 0 al Liverpool* en Tokio, con gol de *Percudani*, y es campeón Intercontinental."),
    ("2003", "Se firma en México la *Convención de la ONU contra la Corrupción*: por eso hoy es su *Día Internacional*."),
]) + '<div class="cierre">¡FELIZ MIÉRCOLES!</div>',
    [("independiente.jpg", "50% 40%")], alto=500, seed=67, pie_txt="Seguinos para más 🔊")

c.guardar(AQUI / "carrusel.html", "Efemérides 09/12")
