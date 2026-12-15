# "Live is Life" — resumen para redes (v6) · PARA REVISAR

- **Origen:** `live is life.mp4` (Google Drive, 2 min, Sábado de Glorias con Charly Moreno).
- **Resultado:** `ruido-tv-live-is-life-resumen-v6.mp4`, vertical 1080x1920, 30 fps, 97 s, audio a -14 LUFS. Una sola versión, con la canción (los créditos van en el comentario).
  El MP4 **no va en este repositorio**: subirlo a Google Drive.

## Descripción de la publicación (propuesta, en revisión)
> Cómo nació «Live is Life» y cómo Diego la hizo eterna en el precalentamiento de 1989. Lo cuenta Charly Moreno en Sábado de Glorias. ⚽🎶
>
> Sábados de 14 a 18 h por LV7 Radio Tucumán y en vivo por Kick: RadioTV_ok
>
> #Maradona #LiveIsLife #Diego10 #Napoli #MusicaDelRecuerdo #SabadoDeGlorias #RuidoTV #Tucuman

## Primer comentario (créditos) — pegar al publicar
> 🎵 "Live Is Life" — Opus (1984).
> 🎥 Imágenes del precalentamiento de Diego Maradona con el Napoli (19/04/1989), tomadas de @AFASeleccionEN en TikTok.
> 🎙️ Charly Moreno en Sábado de Glorias, sábados de 14 a 18 h por LV7 Radio Tucumán y en kick.com/RadioTV_ok.
> Los derechos de la música y las imágenes pertenecen a sus dueños.

## Cómo está armado
1. **Gancho (0–6 s):** "Y Diego empezó a hacer jueguitos, a bailar… con los cordones desatados" + título "La canción que Maradona hizo eterna". Golpe de sonido y destello blanco para pasar a la historia.
2. **Historia en 6 capítulos**, en orden: cómo nació la canción · 1984 Austria · la falla de la cinta que la hizo histórica · 1985 éxito mundial · 19/04/1989 · el baile de Diego. Cierra con "lo siguen haciendo" y la placa final (logo, "Hacemos ruido.", Sábado de Glorias, sábados 14 a 18 h, LV7).
3. **Cortes que no se notan:** cada corte cae en un silencio entre palabras (medido en el audio), con fundido de sonido de 12 ms y fundido de imagen de 0,2 s. Además cada tramo tiene un encuadre distinto (acercamiento suave hacia la cara), así parece otra cámara.
4. **Diseño:** fondo lima de marca con "HACEMOS RUIDO" en movimiento (sin negro), cámara con borde negro, zócalo de Charly Moreno, subtítulos palabra por palabra (Archivo Black), barras de audio que siguen la voz real y barra de progreso.
5. **Sonido de fondo:** acorde grave y latido sintetizados por código (propios, sin derechos). No se usó la canción "Live is Life" (tiene derechos).

## Cambios v2 (pedido del dueño, 2026-12-13)
- Placa final: se agregó **KICK · kick.com/RadioTV_ok**.
- Subtítulos y título: "Life is Life" → **"Live is Life"** (nombre correcto de la canción).
- Al final, 10,5 s del video de Diego en el precalentamiento (archivo de WhatsApp que pasó el dueño, segundos 55 a 65,5; va en `trabajo/wa/clip.mp4`). Se usa a pantalla completa y **sin los créditos ni la placa de TikTok**: las marcas de agua (TikTok y AFA, fijas en ese tramo) quedan tapadas por dos carteles de RUIDO TV ("19.04 1989 · Napoli vs. Bayern" y "Live is Life"). Sin el audio original (es la canción con derechos); suena el latido propio.

## Cambios v6 (2026-12-13)
- Se sacaron los carteles "19.04 1989" y "Live is Life" (al dueño no le gustaron). Las marcas de TikTok y AFA ahora se **borran de la imagen**: se rellenan las letras con la imagen de alrededor (OpenCV, cuadro por cuadro) usando `mascara-marcas-de-agua.png` (copiar a `trabajo/wa/mask2.png`). Requiere `opencv-python-headless`.

## Cambios v5 (2026-12-13)
- Lleva la canción: baja debajo de la voz de Charly en el arranque y completa en el video de Diego del final. Una sola versión.
- Textos más limpios: sin "Capítulo N", sin "lo que nadie te contó", sin "adelanto", sin fondo con "HACEMOS RUIDO" repetido. Títulos cortos: Maradona y «Live is Life» · Ibiza · Austria, 1984 · La grabación · 1985 · 19 de abril de 1989 · Napoli vs. Bayern.
- Los carteles que tapan las marcas de agua ahora solo dicen "19.04 1989" y "Live is Life".

## Cambios v4 (2026-12-13)
- Se sacó la placa "Empecemos por el principio" (no le gustó al dueño). Del adelanto con Diego se pasa a la historia con el destello blanco del primer video.

## Cambios v3 (pedido del dueño, 2026-12-13)
- El gancho ahora se nota como **adelanto**: imágenes de Diego a pantalla completa (pelota en la cabeza y después los cordones desatados, coinciden con lo que dice Charly), cartel "ADELANTO DEL FINAL · miralo completo", punto que titila y subtítulos sobre el video. Las marcas de TikTok/AFA quedan tapadas igual que al final.
- Placa de 1,3 s "⏪ EMPECEMOS POR EL PRINCIPIO" con sonido de rebobinado, y recién ahí arranca la historia.
- Versión TikTok: en el video de Diego suena el audio original (la canción) y se apaga en la placa final.

## Tramos usados (segundos del original)
99.2–105.2 (gancho) · 0.0–1.4 · 3.0–4.5 · 4.5–9.9 · 24.7–27.5 · 29.3–35.6 · 35.6–42.2 · 46.0–55.1 · 66.3–70.9 · 76.0–82.2 · 82.5–97.0 · 97.4–107.7 · 108.8–116.0

Subtítulos corregidos a mano: "Cueva de Agüefa" → "Copa UEFA", "el ritmo" → "al ritmo".

## Cómo regenerarlo
Requiere ffmpeg, Python con Pillow, numpy y faster-whisper.
```
mkdir -p trabajo/src trabajo/out   # poner el video como trabajo/src/live.mp4
ffmpeg -i trabajo/src/live.mp4 -vn -ac 1 -ar 16000 trabajo/src/audio.wav
python3 transcribir.py trabajo/src/audio.wav trabajo/src/tr.json
(cd trabajo && python3 ../silencios.py -38)
TRABAJO=trabajo python3 render.py           # "preview" para ver 8 cuadros sueltos
# (para TikTok usar trabajo/out/audio_tiktok.wav)
ffmpeg -i trabajo/out/video_only.mp4 -i trabajo/out/audio.wav -map 0:v -map 1:a -c:v copy \
  -af "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=10:release=150,loudnorm=I=-14:TP=-1.5:LRA=9" \
  -c:a aac -b:a 192k -movflags +faststart -shortest ruido-tv-live-is-life-resumen-v1.mp4
```
