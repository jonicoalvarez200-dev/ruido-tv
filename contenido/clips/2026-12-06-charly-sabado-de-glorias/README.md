# Short "¿Dónde está Charly?" — Sábado de Glorias · v2 (BORRADOR)

- **Original:** Drive › Pixel Rescate › Carpeta sin título › `VID_20261205_180822340.mp4` (42,9 s; vertical, grabado con el celular girado).
- **Qué es:** sketch en el patio de LV7. Alguien busca a "Charly" y despierta al gato; después aparece Charly Moreno, avisa que el programa ya terminó e invita al próximo sábado.
- **Resultado:** `Charly_SabadoDeGlorias_v1_BORRADOR.mp4`, de 48,2 s (42,9 s de video y 5,3 s de cierre), 1080x1920, a 30 fps y con audio a -14 LUFS. Se entregó en el chat. **No está publicado ni subido a Drive.**

## Qué se hizo (mismo método que Bomberos Yerba Buena, con colores de RUIDO TV)
- **Subtítulos:** de 1 a 4 palabras, en Inter Display Black blanca con borde negro, y la palabra que se dice en **lima** (#D7FF1F, el color de la marca; en bomberos era amarillo). Entran con un efecto "pop".
- **Placas:** negras con franja lima. Entran desde la izquierda, a media altura (y = 760), porque la cara de Charly está arriba del cuadro:
  - "RUIDO TV presenta / Sábado de Glorias"
  - "El conductor / Charly Moreno"
  - "Son más de las 18 h / ¡Ya terminó!"
  - "El programa arranca / a las 14 h"
  - "Próximo sábado / de 14 a 18 h"
  - "Desde / LV7 Radio Tucumán"
  - "Con Charly Moreno / Sábado de Glorias"
  - "Todos los sábados / de 14 a 18 h"
- **Movimiento:**
  - Es una sola toma con la cámara en mano. Tiene un solo corte real, a los 2,17 s, con zoom de golpe y destello.
  - El zoom va saltando en cada frase y siempre queda fijo sobre la cara.
  - Hay un zoom extra en las palabras clave: Charly, terminó, 14, LV7, Sábado de Glorias, sábados, recuerdo y pasado.
- **No se recortó nada.** Las imágenes del gato y del paneo por el patio son parte del chiste y quedaron enteras.
- **Detalles:**
  - logo de RUIDO TV chico arriba a la derecha, sobre un fondo oscuro, porque las paredes del patio son blancas;
  - barra de progreso lima arriba;
  - colores un poco más vivos y viñeta.
- **Cierre:**
  - "TE ESPERAMOS" abajo, sobre la última toma;
  - después, 5,5 s con: logo grande, "Hacemos ruido.", "Sábado de Glorias / con Charly Moreno", "Todos los sábados de 14 a 18 h" y "LV7 Radio Tucumán · 102.7 FM · AM 930".
  - Las frecuencias son las que dice Charly en el clip del 05/12.
  - No lleva web: ruidotv.com todavía se está diseñando. Tampoco lleva usuarios de redes ni WhatsApp, porque no hay datos confirmados.
- Sin música (no hay música con licencia en `assets/`).

## Cambios en la v2 (pedido del dueño)
- Se sumó al cierre "TAMBIÉN EN STREAMING / EN TODAS LAS REDES / COMO RUIDO TV".
- El cierre pasa a durar 6,5 s y el video, 49,2 s. El bloque se subió un poco para que no quede debajo de los textos de la app.
- El texto para Instagram suma la misma línea.

## Portada (v1, BORRADOR)
- Imagen de 1080x1920 hecha con `portada.py`. Muestra a Charly sonriendo (cuadro de los 41,5 s), el gato en un círculo lima con "¿ÉL?" y el logo de RUIDO TV.
- Textos: "¿DÓNDE ESTÁ CHARLY?", "SÁBADO DE GLORIAS" y "SÁBADOS 14 A 18 H · LV7".
- Los textos están entre y=285 e y=1635, así también se ven en el recorte 4:5 de la grilla de Instagram.
- La imagen no se guarda en el repo (tiene la cara de Charly y el repo es público); se entregó en el chat.

## Para confirmar con el dueño
- A los 9,1 s Whisper entendió "mi otro cuatro, hermano". No tiene sentido, así que en pantalla solo dice "HERMANO".
- A los 23,5 s entendió "por la cámara, allá". No es seguro y no se muestra.
- "Pará, hermano, ¿qué Charly? ¿Qué Charly?": Whisper agregó un "para" de más, que se sacó.

## Cómo regenerarlo
1. Bajar el original y pasarlo a 1080x1920 a 30 fps en `src/v.mp4`.
2. Copiar el logo `marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png` como `assets/logo.png`.
3. Desde esa carpeta de trabajo, ejecutar `python3 <ruta>/render.py salida.mp4`. Tarda unos 3,5 minutos.

Los tiempos de cada palabra están en `words.json` y salen de `transcribir.py`, que usa Whisper "medium".
