# Cómo cargar las escenas de "Sábado de Glorias" en OBS (v1)

Archivos:
- Video de espera en bucle: `streaming/obs/escenas/v1/espera-bucle-1920x1080.mp4` (10 s; se repite sin que se note el corte)
- Marco de la cámara: `streaming/obs/overlays/v1/marco-sabado-de-glorias-1920x1080.png` (con hueco transparente para la cámara)
- Guía con las medidas: `streaming/obs/overlays/v1/marco-GUIA-zonas.png` (solo para armar; **no** va en la transmisión)

Antes que nada: en **Ajustes → Video**, poné la resolución base y la de salida en **1920x1080**.

## Escena 1: "Espera"
1. Agregá **Fuente multimedia** → elegí `espera-bucle-1920x1080.mp4`.
2. Tildá **Repetir** (bucle). Si querés, también "Reiniciar la reproducción cuando la fuente se active".
3. Clic derecho → Transformar → **Ajustar a la pantalla** (Ctrl+F).

Alternativa sin video: **Navegador** → tildar "Archivo local" → `espera-bucle.html`, en 1920x1080. Se anima sola y consume muy poco.

## Escena 2: "Estudio" (en este orden, de abajo hacia arriba)
| Orden | Fuente | Posición (x, y) | Tamaño |
|---|---|---|---|
| 1 (abajo) | Cámara (Dispositivo de captura de video) | 330, 140 | 1260 × 709 |
| 2 | Imagen → `marco-sabado-de-glorias-1920x1080.png` | 0, 0 | 1920 × 1080 |
| 3 | Navegador → chat | 1610, 200 | 290 × 649 |
| 4 (arriba) | Navegador → donaciones | 20, 200 | 290 × 649 |

Para poner las medidas exactas: clic derecho en la fuente → **Transformar → Editar transformación** (Ctrl+E). Ahí escribís la posición y el tamaño.

### La cámara
- En las propiedades de la cámara, elegí una resolución **16:9**: 1280x720 o 1920x1080, si la cámara la permite. En tu captura se ve una imagen más cuadrada (4:3), y así no llena el hueco.
- Si la cámara solo da 4:3: en Editar transformación, usá el cuadro delimitador de 1260 × 709 con la opción de **escalar a los límites exteriores** y recortar. Así llena el hueco y recorta un poco arriba y abajo.
- Encuadre: Carlos de la cintura para arriba, centrado y con la cámara a la altura de los ojos.

### El chat (todas las plataformas juntas)
- Recomendación: **Social Stream Ninja**. Es gratis y junta en una sola lista el chat de YouTube, Twitch, Kick y Facebook, y te da un enlace para cargar en OBS como Navegador. ⚠️ Hay que verificarlo al instalarlo.
- Alternativa simple: el chat emergente de una sola plataforma. Kick: `https://kick.com/popout/TU_CANAL/chat` · Twitch: `https://www.twitch.tv/popout/TU_CANAL/chat?popout=`

### Donaciones
- Todavía no está definido qué servicio usar. Cuando lo definas, ese servicio te da un enlace de "alertas" o "widget" que se pega como Navegador en ese espacio.
- Mientras tanto, se puede poner un **QR o alias real** de cobro (nunca uno de ejemplo).

## Antes del vivo
- Probá todo con una grabación de 1 minuto y mirala completa.
- Revisá que el chat se lea bien (letras de 20 px o más, fondo transparente).
