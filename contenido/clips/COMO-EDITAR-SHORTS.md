# Cómo editamos un short (método probado)

Primer caso: `2026-12-05-bomberos-yerba-buena/`, que tiene el programa de edición (`render.py`), la transcripción y las notas de cada versión.

## Estilo acordado con el dueño
- **Subtítulos** de 1 a 4 palabras, en mayúsculas, con letra gruesa (Inter Display Black, 104 px). Van en blanco con borde negro grueso y la palabra que se está diciendo en **amarillo**. Entran con un "pop" chico. Van en la parte baja del medio (y ≈ 1390 de 1920), lejos de los botones de la app.
- **Placas rojas** (rojo bombero, con una franja amarilla) que entran desde la izquierda y refuerzan lo que se dice, por ejemplo "Escuela de cadetes / de 14 a 17 años". Arriba va una línea chica en amarillo y abajo el texto grande en blanco.
- **Movimiento:**
  - un zoom de golpe con destello blanco corto en cada corte;
  - un acercamiento lento dentro de cada toma;
  - un zoom extra en las palabras clave.
- **Color:** un poco más saturado y con más contraste, más viñeta.
- **Detalles:**
  - barra roja de progreso arriba;
  - logo del cliente chico arriba a la derecha;
  - audio normalizado a -14 LUFS.
- **Cierre:** primero "TE ESPERAMOS" sobre la última toma. Después, unos 5 s de placa sobre la última imagen desenfocada, con el logo grande y los contactos.
- **Texto para redes:** máximo 5 hashtags y tono general, sin dirigirse a un grupo en particular salvo que se pida.

## Pasos
1. **Bajar el video de Drive.** El conector de Drive no baja archivos de más de 10 MB. Si el archivo está compartido por enlace, se baja con
   `curl -L -o v.mp4 "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"`.
2. **Ver el video antes de editar.** Hacer una hoja de cuadros (`ffmpeg ... fps=1,tile`) con una grilla horizontal. Anotar en qué altura está la cara en cada toma.
3. **Detectar los cortes** con `select='gt(scene,0.3)'`.
4. **Transcribir toma por toma** con faster-whisper "medium" (`transcribir_tomas.py`). Así los tiempos de cada palabra salen más precisos que transcribiendo todo junto. Corregir a mano los nombres propios (Whisper escribió "Genoa" por "Yerba Buena"). Si una palabra no se entiende, no inventarla: se saca del subtítulo y se le pregunta al dueño.
5. **Armar `render.py`:**
   - grupos de palabras;
   - placas con la altura elegida en cada toma para no tapar caras;
   - `FOCUS` por toma (el zoom queda fijo sobre la cara);
   - cierre con datos reales que haya pasado el dueño.
6. **Renderizar** (unos 3 minutos para 35 s de video) y **revisar cuadros sueltos** antes de entregar.
7. Entregar como **BORRADOR** en el chat. Subir a Drive o publicar solo con el "sí" del dueño.

## Errores que ya cometimos (no repetir)
- Recortar un "silencio" sin mirar la imagen: ahí estaba el chorro de agua, que era el mejor momento. **Antes de recortar algo, mirarlo.**
- Poner las placas siempre arriba: tapaban caras cuando la persona estaba arriba del cuadro.
- Hacer zoom al centro: cortaba la cara de quien estaba arriba.
- Placas de una sola línea muy larga: se salían del cuadro. Usar dos líneas.

## Herramientas
- Hace falta ffmpeg, Python con numpy, Pillow y faster-whisper (`pip install faster-whisper`).
- Con la versión de `av` que viene instalada, faster-whisper no puede abrir el audio directamente. Se le pasan las muestras crudas: un WAV mono de 16 kHz leído con numpy.
- No se pudo usar vidIQ para ver el short de referencia (no tenía créditos), y YouTube bloquea la descarga desde el servidor.
- Música y efectos: solo con licencia. Por ahora no hay ninguna en `assets/`.
