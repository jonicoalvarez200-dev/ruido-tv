# Clip de redes: Sandro en Sábado de Glorias (v1, para revisar)

- **Origen:** "Sandro 1.mp4" y "Sandro 2.mp4" (grabaciones del vivo, en Google Drive).
- **Formato:** vertical 1080x1920, 1:19, para Reels, TikTok y Shorts. Audio normalizado a -14 LUFS.
- **El video no está en el repositorio** (es pesado). Se regenera con:
  `python3 armar_video.py CARPETA_CON_LOS_VIDEOS CARPETA_DE_SALIDA`

## Guion (todo dicho por Charly al aire; subtítulos corregidos a mano)
| # | Cartel de arriba | Fragmento |
|---|---|---|
| 1 | La historia detrás de esta canción de Sandro | Sandro 1, 0:00–0:06 — "Es argentino, es tan nuestro…" |
| 2 | ¿Te pasó alguna vez? | Sandro 1, 0:20–0:45 — "Viste cuando conocés a alguien… hecha a mi medida, como dice esta canción" |
| 3 | ¿Cuándo nació esta canción? | Sandro 2, 0:31–0:46 — álbum *Te Espero*, 12/07/1971, con Oscar Anderle |
| 4 | ¿Qué cuenta la canción? | Sandro 2, 1:59–2:16 — "una declaración de amor sin reservas…" |
| 5 | Sandro, el gitano | Sandro 2, 2:49–3:00 — "Roberto Sánchez, simplemente conocido como Sandro…" |
| 6 | Placa final RUIDO TV | Hacemos ruido · Sábado de Glorias con Charly Moreno · Sábados de 14 a 18 hs · También en LV7 · Seguí a RUIDO TV |

## Decisiones
- **Sin la grabación original de Sandro:** se corta justo antes de que arranque el tema, así se puede subir a YouTube y Facebook sin reclamos de derechos.
- La placa final **no** muestra usuarios ni ruidotv.com: las cuentas todavía no se renombraron y la web no está hecha.
- Los datos del tema (álbum y fecha) son los que dijo Charly al aire; no los verificamos por otra fuente.
- La tele del fondo del estudio (que muestra otro programa de LV7) queda casi afuera del recorte.

## v2 (2026-12-13) — pedido del dueño
- **Escenas de la película de Sandro** (video que mandó el dueño por WhatsApp, bajado de TikTok) intercaladas en 6 momentos mientras habla Charly. Su voz sigue de fondo y el zócalo "Charly Moreno" se oculta en esas escenas.
- **El logo de TikTok no aparece:** se usa un recorte que deja afuera las dos posiciones del logo y nunca se usa la placa de TikTok del final.
- **Tema de fondo** debajo de Charly solo en los dos primeros tramos (los de "Sandro 1"). En los de "Sandro 2" Charly ya tiene el tema sonando, así que no se agrega para no encimar.
- **Final:** "Tú naciste hecha a mi medida…" con la escena de la película y la letra en pantalla, y después la placa de RUIDO TV con el tema que se va apagando. Dura 1:28.
- **Derechos:** esta versión **sí tiene** la grabación original y escenas de la película. Es probable que YouTube y Facebook la reclamen o la silencien, y que Instagram o TikTok le saquen el audio. La v1 (sin el tema) es la segura para YouTube y Facebook.
- En `armar_video.py`, el archivo de la película se tiene que llamar `sandro-pelicula.mp4`.
