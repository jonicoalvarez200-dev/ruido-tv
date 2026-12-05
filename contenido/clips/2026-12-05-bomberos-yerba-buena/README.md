# Video inscripciones Bomberos Yerba Buena — edición v2 (BORRADOR)

- **Original:** Drive › Pixel Rescate › Carpeta sin título › `120501_1796484282354.mp4` (34,6 s, 1080×1920).
- **Pedido:** edición estilo short ("nivel cinematográfico"), subtítulos fáciles de leer y cambios de imagen acordes a lo que se dice.
- **Estado:** borrador v1, entregado en el chat. No está publicado ni subido a Drive.

## Qué se hizo
- Subtítulos de 1 a 4 palabras, letra gruesa (Inter Display Black) blanca con borde negro, y la palabra que se dice en amarillo. Aparecen con un efecto "pop".
- Placas rojas que entran desde la izquierda según lo que se dice: "Los bomberos de Yerba Buena", "Inscripciones ¡abiertas!", "Escuela de cadetes, de 14 a 17 años", "Aspirante a bombero, +18 años", "¿Sos mujer? ¡Sumate!".
- Zoom de golpe en cada corte, zoom lento dentro de cada toma, más zoom en las palabras clave. Destello blanco corto en los cortes.
- Colores un poco más vivos y bordes oscurecidos (viñeta).
- Placa final "TE ESPERAMOS · Bomberos Yerba Buena · Inscripciones abiertas en el cuartel".
- Barra roja de progreso arriba. Audio normalizado a -14 LUFS (volumen estándar de redes).
- Sin música ni efectos de sonido (no hay música con licencia en `assets/`).

## Cambios en la v2 (pedido del dueño)
- Se volvió a poner el tramo que la v1 había recortado como "silencio" (10,1 a 11,5 s). Era el momento en que sale el chorro de agua. El video vuelve a durar 34,6 s.
- Las placas ya no tapan caras: en las tomas con la cara arriba (sentado sobre el autobomba, chico en la cabina, chica con el mate) van a la mitad del cuadro.
- El zoom queda fijo sobre la cara de cada toma, así no la corta.
- Placa final: "TE ESPERAMOS" arriba (sobre el cielo) y los datos abajo. La persona del centro queda a la vista.
- Durante el chorro no hay subtítulos ni placas.

## Para confirmar con el dueño
- En "te invito a que te ___ a la escuela de cadetes" el verbo no se entiende bien en el audio. En pantalla se muestra "TE INVITO / A LA ESCUELA / DE CADETES" sin ese verbo.
- La frase "Y sí, acá todos hacemos lo mismo" se escucha dos veces (en la toma de la chica y en la de la escoba). Se subtituló las dos veces.
- No se agregaron teléfono, dirección ni horarios porque no los tenemos. Si se pasan, se suman a la placa final.

## Cómo regenerarlo
Hace falta ffmpeg, Python con numpy y Pillow, y el original en `src/v.mp4`. Ejecutar `python3 render.py salida.mp4` desde la carpeta de trabajo. Los tiempos de cada palabra están en `words_shots.json` y se sacaron con Whisper "medium", transcribiendo toma por toma.
