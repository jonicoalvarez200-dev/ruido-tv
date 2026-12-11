# Clips de Sábado de Glorias

Los videos van a Google Drive (carpeta Ruido TV / Sábados de Gloria), no a este repositorio.

## Formato vertical v1 (TikTok / Reels / Shorts, 1080x1920)
- Arriba: logo RUIDO TV + "SÁBADO DE GLORIAS".
- Las dos cámaras del estudio, una arriba de la otra, con una línea lima en el medio.
- Subtítulos grandes en Archivo Black, blanco con borde negro; la palabra clave en lima.
- Abajo: "CHARLY MORENO" en lima + "Sábados 14 a 18 h · LV7 Radio Tucumán · Kick · TikTok".
- Audio normalizado a -14 LUFS (volumen estándar de redes).

## Cómo se arma (para repetirlo)
1. Pasar el tramo a texto con tiempos por palabra (faster-whisper, modelo `small`, español) → archivo JSON `[inicio, fin, palabra]`. **Revisar a mano** los nombres propios.
2. `python3 armar_placa_y_subtitulos.py palabras.json x clipN "PALABRA1,PALABRA2"` (las palabras van resaltadas en lima) → genera `clipN_placa.png` y `clipN.ass`.
3. Componer con ffmpeg (recortes calculados para la grabación de pantalla 2352x1080 del 2026-12-05):
```
ffmpeg -ss INICIO -to FIN -i video.mp4 -i clipN_placa.png -filter_complex "\
[0:v]split[a][b];[a]crop=720:536:494:270,scale=1080:804[top];[b]crop=720:536:1448:270,scale=1080:804[bot];\
color=c=0x0A0A0A:s=1080x1920:r=30[bg];[bg][top]overlay=0:160:shortest=1[t1];[t1][bot]overlay=0:964[t2];[t2][1:v]overlay=0:0,\
ass=clipN.ass:fontsdir=assets/fuentes,format=yuv420p[v];[0:a]loudnorm=I=-14:TP=-1.5[au]" \
-map "[v]" -map "[au]" -c:v libx264 -crf 20 -r 30 -c:a aac -b:a 160k -ar 48000 -movflags +faststart clipN.mp4
```
Si cambia el marco de OBS o la fuente del video, hay que volver a medir los recortes.

## Programa 1 (2026-12-05) — charla de cierre con Charly (grabación de 11 min)
| # | Momento | Desde–hasta | Estado |
|---|---|---|---|
| 1 | "Se siente volver a casa" | 01:02–01:57 | Hecho (55 s) |
| 2 | "Siempre hay revancha" | 03:22–04:13 | Aprobado como formato · hecho (51 s) |
| 3 | "Lo disfruto como si fuera el último programa" | 04:47–05:37 | Hecho (50 s) |
| 4 | "Gracias de corazón" | 06:05–07:18 | Hecho (73 s) · consultar con Charly |
| 5 | Promo: dónde ver el programa | 07:20–08:24 | Pendiente: confirmar usuario de Kick para el subtítulo |
| 6 | "Simplemente feliz" | 09:41–10:00 | Hecho (19 s) |

| 7 | Despedida al aire: "¡Vamos a cuartetear!" | 10:00–10:34 | Hecho (34 s). Corta justo al anunciar el tema |

- 02:46–03:20: tema personal de Charly. **No usar sin su permiso.**
- Desde 10:28 suena música con derechos: no usar.

- En el clip 5 Charly dice el usuario de Kick de memoria; el canal de Kick hoy se llama radiotv-ok y se va a cambiar a Ruido TV. Confirmar el usuario final antes de subtitular.
- Faltan momentos "al aire" (más entretenidos): "sábado, sábado, sábado" y "y mueve, y mueve". Están en el vivo completo de Kick, no en esta grabación. El dueño va a grabar esos tramos y subirlos a Drive.
- Nombre del operador de LV7 que saluda Charly: sin confirmar; se dejó fuera de los subtítulos.

## Videos del 2026-12-11 (grabaciones de pantalla del vivo en Kick)
**Ojo: en estas grabaciones la voz va adelantada respecto de la imagen.** Se midió entre 2,5 y 3,5 s (varía). Se corrigió atrasando la voz: 3,0 s en el video largo y 3,4 s en los otros. Si en algún clip se nota, ajustar el número y volver a armarlo.

Durante el programa cambia el diseño de pantalla: a veces dos cámaras, a veces una sola (recuadro x 606, y 142, 1248x702) y a veces una cámara agrandada. Para una sola cámara se usa `render_una_camara.sh` (cámara grande en el centro, fondo desenfocado y subtítulos abajo). Para dos cámaras se usa `render_dos_camaras.sh`.

| # | Momento | Video | Duración | Música con derechos |
|---|---|---|---|---|
| 8 | "Bienvenidos a ¡sábado, sábado, sábado!" (cierre) | largo | 36 s | Revisar |
| 9 | "Del exilio he regresado" | largo | 36 s | Revisar |
| 10 | Promo "un viaje imaginario" | largo | 28 s | Revisar |
| 11 | "A ver las palmas, ¡arriba!" (cuarteto de Gary) | largo | 35 s | **Sí: solo Kick/TikTok** |
| 12 | "El cassette y las cartas a la radio" | 2:49 | 47 s | Revisar (cortina de fondo) |
| 13 | "Ya se vienen los lentos" | 2:10 | 26 s | Revisar |

- El video de 21 s (Charly cantando) no tiene voz que se pueda transcribir: es música. Falta encontrar "y mueve, y mueve".
