# Clip: "¿Cómo nació San Francisco?" — Charly Moreno (Sábado de Glorias)

Video resumen vertical 9:16 (1080x1920). v1: 86 s, solo Charly. **v2: 99 s, con el videoclip y la placa final** para Reels, TikTok y Shorts. Armado el 2026-12-13.
**El MP4 no está en este repositorio** (es pesado): se entregó por el chat y va a Google Drive.

## Fuentes (Google Drive, carpeta de los videos del programa)
- `san francisco1.mp4` (57 s): la presentación de la canción.
- `san francisco 2.mp4` (3 min): la historia de la canción.
- `San francisco 2 scott mckenzie.mp4` es una copia exacta del anterior (mismo tamaño al byte), así que no se usó.

## Guion (frases reales de Charly, en este orden)
1. **Gancho:** "...mucho más que un éxito musical, es prácticamente el himno de una generación que soñaba con cambiar el mundo." (video 2)
2. "Quizás más de uno que está del otro lado se siente identificado con esta canción." (video 1)
3. "Aunque la cantó Scott McKenzie, la canción fue escrita por su amigo John Phillips."
4. "Pero en 1967 John Phillips estaba organizando el Monterey Internacional Festival Pop."
5. "Existía cierta preocupación entre las autoridades locales, ¿saben por qué? Por la llegada masiva de los hippies."
6. "Entonces Phillips tuvo una idea... Según contó el propio Phillips, escribió la canción en aproximadamente, ¿saben cuánto? 20 minutos. Sí, así nació San Francisco."
7. "Un detalle precioso: ...una corona [de flores] que Scott llevó mientras cantaba. La imagen terminó convirtiéndose en una representación visual de toda una época."
8. **Cierre:** "San Francisco, Scott McKenzie, suena en Sábado de Glorias." → acá se suma la canción.

## Diseño
- Arriba: logo RUIDO TV, etiqueta "SÁBADO DE GLORIAS" y título "¿CÓMO NACIÓ SAN FRANCISCO?".
- Centro: la cámara de Charly, recortada del marco horizontal del vivo. El encuadre alterna entre abierto y cerrado en cada corte para disimular los saltos.
- Subtítulos grandes con la palabra que se está diciendo en lima.
- Abajo: zócalo "CHARLY MORENO · Sábado de Glorias · Sábados 14 a 18 h · LV7" y "Hacemos ruido."
- Audio nivelado a volumen de redes (aprox. -15 LUFS).

## Cómo regenerarlo
1. Bajar los dos videos a `src/sf1.mp4` y `src/sf2.mp4` (en la misma carpeta que los scripts) y pasarlos a `sf1.wav`/`sf2.wav` (mono, 16 kHz).
2. `pip install faster-whisper` y correr `python3 transcribir.py` (crea `sf1.json`/`sf2.json` con los tiempos de cada palabra).
3. `python3 armar_video.py` → `out/charly-san-francisco-vertical.mp4`. Los cortes están en la lista `SEGS`.

## Ojo con la música
"San Francisco" (Scott McKenzie) tiene derechos. Si se le pega la canción al final: en TikTok e Instagram conviene usar su biblioteca de música; en YouTube y Facebook puede llevar reclamo.

## v2 (2026-12-13): videoclip + placa final
Fuente extra: un clip vertical de "San Francisco" con imágenes de 1967 que mandó el dueño (de TikTok, cuenta @franklafey; tiene la marca de agua de TikTok).
- **Primera parte:** Charly sigue hablando y en momentos puntuales entran imágenes de 1967 dentro del cuadro: "himno de una generación", "Monterey", "llegada de los hippies", "viajar a California", las flores y la corona, "toda una época".
- **La canción entra justo cuando Charly dice "así nació San Francisco"** y queda bajita debajo de su voz. El "be sure to wear some flowers in your hair" coincide con la historia de la corona de flores.
- **Cuando Charly termina** (en el segundo 86), la canción sube a pleno y el videoclip pasa a pantalla completa, con "Scott McKenzie · San Francisco · 1967" y la letra traducida ("Vas a conocer gente amable allá").
- **Placa final** (desde el segundo 94): logo, "Hacemos ruido.", Sábado de Glorias, sábados 14 a 18 h, también en LV7 Radio Tucumán, "Seguinos para más historias".
- La música no suena en toda la primera mitad porque el clip trae solo 41 segundos de canción.
- Script: `armar_video_v2.py` (necesita además `clip/vc.mp4`).

## v3 (2026-12-13): pedido de cambios del dueño
- Se sacaron las marcas de agua de TikTok del clip y el sonido de TikTok del final. La música útil del clip termina en el segundo 40,85.
- **La canción suena bajita durante todo el video.** El clip trae 40 s, así que se repite en 3 vueltas, empalmadas donde termina la canción y vuelve a empezar. La última vuelta arranca justo en "así nació San Francisco" y termina a pleno cuando Charly se despide.
- **Fondo:** detrás de Charly va el videoclip desenfocado y oscurecido, en lugar del negro.
- **Más imágenes de 1967** dentro del cuadro mientras habla Charly, con sus subtítulos: cubren aprox. la mitad del tiempo.
- En la placa final quedó un crédito chico: "Imágenes de archivo: edición de @franklafey", porque la edición del clip es de esa persona.
- Duración: 98 s. Script: `armar_video_v3.py`.

## v4 (2026-12-13): voz de Charly clara
- Problema de la v3: bajo Charly sonaba la canción completa, con la voz de Scott McKenzie, que se pisaba con la de Charly y además se notaba que se repetía.
- Se comprobó que el audio original de Charly no trae música de fondo (en las pausas solo hay ambiente del estudio).
- Arreglo: con demucs (separador de voces gratuito) se sacó la voz de Scott y quedó solo la música. Bajo Charly va **solo el instrumental**, unos 14 dB más bajo que su voz. Cuando Charly termina, pasa sin corte a la canción completa a pleno.
- Para regenerar: `pip install demucs` y `python3 -m demucs -n htdemucs --two-stems=vocals -o sep/out sep/cancion.wav` (donde `cancion.wav` es el audio del clip limpio). Script: `armar_video_v4.py`.

## v5 (2026-12-13): Kick en la placa final — versión final
- Se sumó "Seguinos en vivo en Kick" + kick.com/nico_pompier (botón verde) en la placa final. Es el canal real; cuando se renombre la cuenta a RUIDO TV, cambiar `KICK_URL` en `armar_video_v5.py` y volver a generar.
