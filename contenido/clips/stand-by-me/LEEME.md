# Clip "Stand by Me": la historia contada por Charly (v2, BORRADOR)

- **Fuente:** `Stand by me.mp4` en Google Drive (6 min 12 s, Sábado de Glorias). El video **no incluye la canción**: termina cuando Charly dice "...así como la vamos a disfrutar por LV7 Radio Tucumán".
- **Resultado:** `stand-by-me-reel-v2.mp4` (la v1 tenía otro gancho), vertical 1080x1920, 1 min 29 s. Pesa 20 MB, así que va en Drive y no en el repositorio.
- **Estructura:** gancho elegido por el dueño ("Cuando llegan los momentos difíciles... necesitamos a alguien que permanezca a nuestro lado") → "¿A quién no le gustaría que una leyenda como John Lennon cante tu canción?" → no la escribió Lennon → la original es de 1961, de Ben E. King → el disco *Rock and Roll* de Lennon → era una de sus favoritas de los bailes de Liverpool → "la vamos a disfrutar por LV7" → placa final "John Lennon · Stand by Me" (6 s, sin audio).
- **Cierre con la canción:** queda pendiente. Lo más seguro es agregar el tema desde la biblioteca de música de Instagram o TikTok, sobre la placa final.
- **Subtítulos:** salen de la transcripción automática, con correcciones a mano ("a quién no", "Ben E. King", "un homenaje").

## Cortes (segundos del video original)
265,00–269,32 · 275,18–285,10 (gancho) · 106,95–120,98 · 195,45–197,06 · 198,38–202,98 · 238,40–242,25 · 245,05–249,78 · 317,45–330,90 · 331,38–348,62 · 358,20–367,35

## Cómo volver a armarlo
`armar_reel.py` (necesita ffmpeg con libass, `words.json` de faster-whisper y el MP4 original). Las rutas de las carpetas de trabajo están escritas al principio del script: cambialas antes de usarlo.
