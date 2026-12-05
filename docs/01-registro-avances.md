# Registro de avances

## 2026-12-04/05 — Sesión inicial (chat anterior, cuentas "Pixel Rescate")
- Se creó esta estructura de carpetas y el archivo `CLAUDE.md` con las reglas del proyecto.
- Se guardó el brief completo en `docs/00-brief.md`.
- Se hicieron **propuestas previas, no aprobadas**, de logo, foto de perfil y banner con el nombre de trabajo "RUIDO TV" (`marca/00-propuestas-previas/`). Son solo un punto de partida para la Etapa 2.
- Se prepararon 3 videos teaser (cuenta regresiva 48 h, 24 h y lanzamiento) en vidIQ. **Quedaron como borradores, sin publicar**, hasta que se apruebe el nombre definitivo.
- Las redes actuales (TikTok @pixel.rescate, Instagram @pixelrescate_sos, YouTube @pixelrescate) siguen con su contenido; no se borra nada por ahora.

## 2026-12-05 — Clips del live de Charly Moreno
- Origen: Drive › Pixel Rescate › Carpeta sin título › `LIVE+sin+nombre.mp4` (9:05, vertical 720x1280).
- Se sacaron 2 clips, solo con Charly en cámara (se dejó afuera el arranque con otras personas y la pantalla dividida con invitados del final):
  - `Charly_invitacion_corto.mp4` — 52 s (del 6:24,75 al 7:16,9 del live): "volvemos más renovados… Sábado de Gloria, sábado 5 de diciembre de 14 a 18 por LV7 Radio Tucumán".
  - `Charly_contenido_largo.mp4` — 3:17 (del 4:11 al 7:27,85): desde "Bueno, aquí estamos" hasta "una cita con el ayer". Incluye la mención a RUIDO TV como vía de transmisión.
- Los clips no se pudieron subir a Drive desde la sesión (límite de 10 MB del conector); se entregaron directo al dueño para que los suba él. No se guardan en el repo (video pesado va en Drive).

## 2026-12-05 — Edición del clip corto de Charly (v1)
- Referencia pedida por el dueño: short de YouTube con títulos "cinematográficos". No se pudo ver completo (YouTube bloquea la descarga desde acá y vidIQ no tiene créditos), así que el estilo se tomó de la miniatura: frases en serif blanca cursiva + palabras clave gigantes en rojo condensado, imagen cálida y oscurecida abajo.
- Resultado: `Charly_invitacion_editado_v1.mp4` (51 s, 1080x1920, 30 fps). Entregado al dueño; falta subirlo a Drive.
  - Cortes: se sacó la frase poco clara "a partir de… horas nada más" y un "¿eh?".
  - Zoom alternado en cada frase, corrección de color cálida, viñeta y grano suave.
  - Títulos sincronizados palabra por palabra (tipografías Anton y Playfair Display, licencia libre OFL).
  - Placa final de 3,6 s: Sábado de Glorias · sábado 5/12 · 14 a 18 h · LV7 Radio Tucumán · 102.7 FM / AM 930 (todo dicho por Charly en el audio).
  - Sin música: no hay música con licencia en el proyecto todavía.
- El script de edición quedó en `contenido/clips/charly-moreno/editar_clip_corto.py` para repetir el estilo.

## 2026-12-05 — Clip corto de Charly v2
- Pedido del dueño: el programa se llama **"Sábado de Glorias"** (con S), y menos zooms.
- Se corrigió el nombre en todos los títulos y en la placa final.
- Zoom: ahora el plano queda fijo; solo hay un acercamiento suave (8 %) en el tramo entre los dos cortes, para disimular el salto de imagen.
- Entregado `Charly_invitacion_editado_v2.mp4` (51 s, 1080x1920). Falta subirlo a Drive.
