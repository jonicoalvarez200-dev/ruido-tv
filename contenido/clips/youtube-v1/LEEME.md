# Clips de Sábado de Glorias para YouTube — v1 (PROPUESTA, sin publicar)

## Qué hay
- **9 shorts** verticales (1080x1920), de 38 a 80 segundos, uno por historia de canción.
- **1 video largo** horizontal (1920x1080, 32 min) con todas las historias. Capítulos: `video-largo-historias-vol1-capitulos.txt`. Subtítulos: `video-largo-historias-vol1.srt`.
- Los textos para subir (títulos, descripciones, etiquetas): `textos-youtube.md`.
- **10 portadas**: 9 verticales 1080x1920 (una por short) y 1 horizontal 1280x720 (video largo). Mismos nombres que los videos, en .jpg. Llevan la cara de Charly, así que no se suben al repositorio; se generan con `herramientas/portadas.py` y `herramientas/portadas.json`.

Los videos **no están en el repositorio** (son pesados). Se entregaron por el chat y van a Google Drive, carpeta "Sábados de Gloria".

## De dónde salen
Clips del 12/12 en Drive ("Sábados de Gloria"): camilo sesto, caricia1, elvis 1 y 2, live is life, san francisco 1 y 2, stand by me 2, Sandro 2, Los iracundos, La ardillita y Saludo.
Quedaron afuera: las pruebas de micrófono del 4/12, "Grupo sombra 1" (presenta el tema pero no cuenta la historia), "Sandro 1" (casi todo canción), "Retada a nico", el comentario del micrófono abierto y "NICO RETADA" (no tiene sonido).

## Cómo se armaron (y por qué)
1. **Sin la canción original.** Debajo de la voz de Charly sonaba el tema completo. Con Demucs (programa gratuito) se separó la voz de la música y se usó solo la voz. Además se cortaron los tramos en los que no habla Charly (ahí sonaba la canción sola). Así se cumple la decisión del 2026-12-05: sin música con derechos en YouTube.
2. **Sin "EN VIVO" ni paneles vacíos.** Se recortó solo la cámara del marco v2 y se puso sobre un fondo de marca nuevo (negro, lima, Archivo Black e Inter). Un video subido después no es "en vivo".
3. **Subtítulos.** En los shorts van grabados en el video, palabra por palabra (la que suena se marca en lima). En el largo van aparte (`.srt`) para que YouTube los indexe. Salen de una transcripción automática (Whisper): pueden tener algún error.
4. Al sacar los silencios hay **cortes salteados** (la imagen salta un poco entre frase y frase). Es normal en este formato.

## Riesgos y cosas a revisar antes de publicar
- **Content ID:** sin la canción el riesgo baja mucho, pero no es cero (puede quedar algún resto de la música). Si YouTube reclama, se puede recortar el tramo desde YouTube Studio.
- El televisor del fondo del estudio muestra otro programa de LV7 (pendiente ya anotado).
- Que Charly confirme los títulos de los temas (sobre todo el de Sandro) y los datos de las historias.
- Kick: las descripciones dicen kick.com/radiotv_ok. Cuando la cuenta pase a RUIDO TV, corregirlo en todos los videos.

## Rehacerlos
Herramientas en `herramientas/`:
- `fondos.py` genera los fondos de marca.
- `plan.json` dice qué tramo de cada clip va en cada video.
- `render.py` arma todo (necesita ffmpeg, faster-whisper y demucs; los pasos están explicados al principio del archivo).
