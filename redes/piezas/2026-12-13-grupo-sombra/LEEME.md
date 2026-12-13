# Reel "Grupo Sombras" — Sábado de Glorias (v1, 2026-12-13)

- **Fuente:** `Grupo sombra 1.mp4` (Google Drive, 3 min 35 s, grabación del vivo con el marco v2).
- **Salida:** vertical 1080x1920, 32 s, MP4 H.264 + AAC, volumen normalizado a -14 LUFS (estándar de Reels/TikTok/Shorts). El MP4 **no** se sube al repositorio: va al Drive.
- **Guion del corte (tiempos del video original):** 162,7 a 186,7 s ("Damas y caballeros, les traigo una canción que habla de... una guerra... pero no de un conflicto bélico, sino una lucha amorosa. ¿De qué estoy hablando?") + 190,3 a 199,2 s ("Empiecen a escuchar... esta guerra de amores que suena así"). Se recortaron los silencios largos y se alterna plano abierto / plano cerrado en cada corte para que no se noten los saltos.
- **Gancho arriba:** "UNA CANCIÓN SOBRE UNA GUERRA" → "PERO NO ES LA GUERRA QUE ESTÁS PENSANDO" → "ES UNA GUERRA DE AMORES" → "CUMBIA DE LOS 90 · GRUPO SOMBRAS".
- **Subtítulos** palabra por palabra (la palabra que se dice va en lima), generados con transcripción automática (faster-whisper).
- **Cierre (3,6 s):** "¿YA SABÉS QUÉ TEMA ES? Dejalo en los comentarios" + "Sábado de Glorias · Sábados de 14 a 18 HS · LV7 Radio Tucumán + RUIDO TV".
- No lleva la canción (derechos de autor) ni la etiqueta "EN VIVO" (es un recorte grabado).
- Horarios en textos de redes: siempre **"14 a 18 HS"**.

Scripts: `cut.py` (corta y recorta) y `render.py` (gráficos). Usan rutas relativas a una carpeta de trabajo con `../dl/sombra.mp4` y `../trans.json`.
- v1.1 (2026-12-13): se corrigió el nombre de la banda a **Grupo Sombras** (con "s"), confirmado por el dueño.
