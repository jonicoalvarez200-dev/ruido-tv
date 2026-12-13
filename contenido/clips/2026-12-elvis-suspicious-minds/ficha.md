# Clip: "El tema de Elvis que habla de una relación tóxica" — v2

- **Programa:** Sábado de Glorias (Charly Moreno), grabación del vivo.
- **Fuente:** Google Drive, `elvis2.mp4` (4 min 11 s). También está `elvis 1.mp4` (3 min), que es la previa tipo adivinanza ("el blanco con voz de negro") y termina con la canción sonando: no se usó.
- **Resultado:** vertical 1080x1920, 30 fps, 1 min 20 s (77 s de Charly + 3,5 s de placa final). Pesa ~27 MB. **El MP4 no va en el repositorio**: subirlo al Drive.
- **Estado:** v1 aprobada por el dueño ("está perfecto"). v2 = v1 + final con Elvis en vivo (pedido del dueño), esperando visto bueno. No se publicó en ningún lado.

## v2 (2026-12-13)
- Después de "la leyenda Elvis Presley" entran 28,5 s de Elvis cantando "Suspicious Minds" en vivo (video que mandó el dueño por WhatsApp; es un repost de la cuenta de TikTok @rockelvispresley).
- Se borró la marca de agua de TikTok (arriba a la izquierda hasta el segundo 5, después abajo a la derecha) y se cortó la placa final de TikTok.
- Subtítulos en español de la letra (traducción propia): "No podemos seguir juntos / con mentes desconfiadas / Y no podemos construir nuestros sueños / sobre mentes desconfiadas / Ay, que nuestro amor sobreviva / voy a secar las lágrimas de tus ojos".
- Horario corregido a "14 a 18 hs".
- Duración total: 1 min 49 s (77 s Charly + 28,5 s Elvis + 3,5 s placa). Pasos: `edit.py` con `OUTRO=0` (parte de Charly), `elvis.ass` + comando de ffmpeg con `delogo` (parte de Elvis), placa y unión.
- **Ojo derechos:** la v2 SÍ tiene música y video con derechos (grabación original de Elvis y la filmación del recital). En YouTube y Facebook es casi seguro que lo detecten (pueden silenciarlo, ponerle publicidad a favor del dueño de los derechos o bloquearlo); en TikTok e Instagram puede pasar o quedar silenciado. Para YouTube y Facebook conviene usar la v1, que no tiene música.

## Qué se hizo
- Se eligió la parte donde Charly cuenta la historia real de "Suspicious Minds" (Mark James, 1968, triángulo amoroso). Gancho: "relación tóxica", que es lo que hace frenar a alguien que scrollea.
- 9 cortes del original (en segundos de `elvis2.mp4`): 94,6–112,0 · 113,05–119,3 · 122,6–133,9 · 139,35–143,8 · 151,55–163,75 · 168,5–173,8 · 174,55–179,3 · 197,05–207,2 · 238,8–244,2.
- Cámara recortada del marco del vivo y ampliada; un corte sí y uno no con un acercamiento leve, para que los saltos no se noten.
- Subtítulos grandes, palabra por palabra (la palabra que suena se pinta de lima). Se corrigió lo que Charly pronuncia como "Se spice Joe's Minds" → **SUSPICIOUS MINDS** en pantalla.
- Encabezado fijo arriba, logo y horario abajo, placa final con logo, programa y horario. Colores y fuentes de la marca (Archivo Black + Inter).
- Se dejó libre la franja de abajo (unos 350 px) porque ahí TikTok/Instagram ponen sus botones y textos.

## Música y derechos
- Mientras Charly habla **no suena música de fondo** (se midió: lo que se escucha en las pausas es ruido de sala).
- La canción original arranca en los últimos 4 segundos del corte (desde el segundo 240). En ese tramo se separó la voz de Charly de la música (con la herramienta libre Demucs) y se quitó la música.
- Resultado: **el clip no tiene música con derechos**; sirve para TikTok, Instagram, YouTube Shorts y Facebook. Si se quiere música, conviene agregarla desde la biblioteca de cada red.

## Texto sugerido para la publicación (borrador)
> ¿Sabías que "Suspicious Minds" no la escribió Elvis? 🎙️ Charly Moreno cuenta la historia real detrás del tema en #SábadoDeGlorias. Sábados de 14 a 18 hs, también en LV7 Radio Tucumán. #Elvis #ElvisPresley #MúsicaDelRecuerdo #Tucumán #RuidoTV

## Cómo regenerarlo
En `fuente/`: `node shot.js` (gráficos) y `python3 edit.py <audio> <salida.mp4>`. Los scripts esperan los videos de Drive y la transcripción en una carpeta `../elvis/` (ver rutas al principio de `edit.py`); la transcripción se hizo con faster-whisper (modelo "small").
