# Marcos con movimiento v2 — cómo usarlos

| Archivo | Para qué |
|---|---|
| `marco-estudio-animado-1920x1080.mp4` | Marco horizontal animado (YouTube, Kick, Twitch, Facebook) |
| `marco-tiktok-animado-1080x1920.mp4` | Marco vertical animado para TikTok |
| `*-GUIA.png` | Muestran dónde va cada cosa, con medidas. **No** van en la transmisión |
| `*.html` | La misma animación para OBS como fuente "Navegador" (más liviana que el video) |

Los dos videos duran 10 s y se repiten sin que se note el corte.

## La idea: el marco va ABAJO de todo
Como es un video, el marco **no tiene huecos transparentes**: se pone como **fondo**, y la cámara, la radio y el chat se ponen **encima**, justo en sus zonas. Así funciona en cualquier programa (OBS o TikTok LIVE Studio).

## Horizontal (OBS)
De abajo hacia arriba:
1. **Fuente multimedia** → `marco-estudio-animado-1920x1080.mp4` → tildar **Repetir** → Ctrl+F (ajustar a la pantalla).
2. **Cámara** → posición 330, 140 · tamaño 1260 × 709.
3. **Chat** (Navegador) → 1610, 200 · 290 × 649.
4. **Donaciones** (Navegador) → 20, 200 · 290 × 649.

Las medidas se ponen con clic derecho → Transformar → Editar transformación (Ctrl+E).

Opción más liviana: en vez del video, una fuente **Navegador** → tildar "Archivo local" → `marco-estudio-animado.html`, en 1920×1080.

## Vertical para TikTok
Zonas (canvas de 1080 × 1920):
| Zona | Posición (x, y) | Tamaño |
|---|---|---|
| Transmisión de la radio | 20, 160 | 1040 × 585 |
| Cámara | 20, 900 | 1040 × 585 |
| Espacio libre (comentarios y regalos de TikTok) | desde y 1530 hasta abajo | — |

**En TikTok LIVE Studio:**
1. Agregá el video `marco-tiktok-animado-1080x1920.mp4` como fuente de video, con repetición si el programa lo permite, y estiralo a toda la pantalla vertical.
2. Encima: la **transmisión de la radio** (captura de ventana del reproductor de LV7, o la salida de OBS con la "cámara virtual") en la zona de arriba.
3. Encima: la **cámara** en la zona del medio.
⚠️ Sin probar: no está confirmado que LIVE Studio repita los videos en bucle. Si no lo hace, avisá y lo resolvemos (por ejemplo, armando la escena vertical en OBS y mandándola a LIVE Studio con la cámara virtual).

**Ojo con la cámara:** en general una cámara **no puede abrirse en dos programas a la vez**. Si OBS ya está usando la cámara, TikTok LIVE Studio no la va a poder abrir. Para usarla en los dos, se arma la escena vertical en OBS y se manda a LIVE Studio con la "cámara virtual" de OBS.

**Ojo con los comentarios:** en TikTok los comentarios y los regalos aparecen sobre la parte de abajo de la pantalla y pueden tapar un poco la parte baja de la cámara. Si molesta, se puede achicar la cámara.
