# Clip: "El tema de Elvis que habla de una relación tóxica" — v1 (PROPUESTA)

- **Programa:** Sábado de Glorias (Charly Moreno), grabación del vivo.
- **Fuente:** Google Drive, `elvis2.mp4` (4 min 11 s). También está `elvis 1.mp4` (3 min), que es la previa tipo adivinanza ("el blanco con voz de negro") y termina con la canción sonando: no se usó.
- **Resultado:** vertical 1080x1920, 30 fps, 1 min 20 s (77 s de Charly + 3,5 s de placa final). Pesa ~27 MB. **El MP4 no va en el repositorio**: subirlo al Drive.
- **Estado:** propuesta, esperando aprobación del dueño. No se publicó en ningún lado.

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
> ¿Sabías que "Suspicious Minds" no la escribió Elvis? 🎙️ Charly Moreno cuenta la historia real detrás del tema en #SábadoDeGlorias. Sábados de 14 a 18 h, también en LV7 Radio Tucumán. #Elvis #ElvisPresley #MúsicaDelRecuerdo #Tucumán #RuidoTV

## Cómo regenerarlo
En `fuente/`: `node shot.js` (gráficos) y `python3 edit.py <audio> <salida.mp4>`. Los scripts esperan los videos de Drive y la transcripción en una carpeta `../elvis/` (ver rutas al principio de `edit.py`); la transcripción se hizo con faster-whisper (modelo "small").
