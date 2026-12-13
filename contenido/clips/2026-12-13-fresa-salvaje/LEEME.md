# Clip "Fresa salvaje" (Camilo Sesto) — Sábado de Glorias

Video para redes armado el 2026-12-13. **v1, en revisión del dueño. No publicado.**

- Archivo final (no se sube al repo, va a Drive): `redes/exportados/sabado-de-glorias_fresa-salvaje_v1.mp4` — 1920x1080, 4:30.
- Fuentes:
  - `camilo sesto.mp4` (Drive, carpeta "Sábados de Gloria"): grabación del programa con el marco v2.
  - Clip de TikTok de @rockolavideobar (Camilo Sesto en vivo, blanco y negro), enviado por WhatsApp.

## Cortes
| Parte | Desde | Hasta | Qué es |
|---|---|---|---|
| 1 | 1:04.8 | 1:43.6 | "Camilo Sesto estaba a punto de subir al escenario…" |
| 2 | 2:14.5 | 5:46.0 | "Esta canción tiene algo diferente…" hasta "Fresa salvaje en Sábados de Glorias" |
| 3 | clip 0:12.2 | clip 0:32.2 | Camilo cantando el estribillo, dentro del recuadro de la cámara |

Se sacó: el saludo a Macarena (0:00–1:04), "Escuchá Macarena y escuchen todos" y la intro instrumental (1:43–2:14), y la canción del final del programa (reemplazada por el clip).
Del clip se recortaron el logo de TikTok, la cuenta, el disco "Rockola" y el cierre de TikTok.
Audio nivelado a −14 LUFS.

## Cuidado
- La canción y las imágenes tienen derechos. Según la decisión del 2026-12-05, va solo a plataformas donde el dueño asume el riesgo.
- Recomendado: dar crédito en el texto de la publicación ("Video: @rockolavideobar").
- Dura más de 3 minutos: en Instagram Reels no entra entero.

Para regenerarlo: `bash armar.sh` (necesita ffmpeg y los dos videos en la misma carpeta, como `camilo.mp4` e `in.mp4`).

## v2 — vertical para redes (2026-12-13), a pedido del dueño
- Archivo: `redes/exportados/sabado-de-glorias_fresa-salvaje_vertical_v2.mp4` — 1080x1920, 1:22.
- Título fijo arriba ("La historia de FRESA SALVAJE"), cámara de Charly recortada al medio, zócalo con nombre, subtítulos grandes con la palabra que se dice en lima, placa final con el logo.
- Fragmentos del programa: 2:47.7–3:18.7 (compuso la canción, nombre real, 1972, "Solo un hombre"), 4:20.7–4:44.3 (la curiosidad de la versión de Santiago), 5:41.3–5:46.0 ("Fresa salvaje en Sábados de Glorias"). Después, 20 s del clip y 2,5 s de placa final.
- Subtítulos sacados de la voz con reconocimiento automático (`palabras.json`). Revisar nombres propios.
- Regenerar: `python3 armar_vertical.py` (rutas dentro del script).

## v3 — sin el dato de "Santiago" (2026-12-13)
- Archivo: `redes/exportados/sabado-de-glorias_fresa-salvaje_vertical_v3.mp4` — 1:20.
- Se sacó el fragmento 4:20.7–4:44.3 (que otro cantante español, "Santiago", grabó la canción en 1972 con producción y coros de Camilo Sesto): no se pudo confirmar en ninguna fuente.
- En su lugar va 5:03.2–5:24.5: el significado del título ("la fresa representa algo dulce… lo salvaje sugiere libertad").
- Datos verificados en Discogs: autor Camilo Blanes, simple de 1972 (Ariola), del LP "Solo un hombre", producción de Juan Pardo.

## v4 (2026-12-13)
- Horario escrito "14 A 18 HS" (antes "14 a 18 h"), a pedido del dueño. Archivo: `redes/exportados/sabado-de-glorias_fresa-salvaje_vertical_v4.mp4`.
