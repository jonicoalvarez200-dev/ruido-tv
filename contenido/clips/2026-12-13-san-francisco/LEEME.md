# Clip: "¿Cómo nació San Francisco?" — Charly Moreno (Sábado de Glorias)

Video resumen vertical 9:16 (1080x1920, 86 s) para Reels, TikTok y Shorts. Armado el 2026-12-13.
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
