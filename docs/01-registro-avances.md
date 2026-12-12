# Registro de avances

## 2026-12-04/05 — Sesión inicial (chat anterior, cuentas "Pixel Rescate")
- Se creó esta estructura de carpetas y el archivo `CLAUDE.md` con las reglas del proyecto.
- Se guardó el brief completo en `docs/00-brief.md`.
- Se hicieron **propuestas previas, no aprobadas**, de logo, foto de perfil y banner con el nombre de trabajo "RUIDO TV" (`marca/00-propuestas-previas/`). Son solo un punto de partida para la Etapa 2.
- Se prepararon 3 videos teaser (cuenta regresiva 48 h, 24 h y lanzamiento) en vidIQ. **Quedaron como borradores, sin publicar**, hasta que se apruebe el nombre definitivo.
- Las redes actuales (TikTok @pixel.rescate, Instagram @pixelrescate_sos, YouTube @pixelrescate) siguen con su contenido; no se borra nada por ahora.

## 2026-12-05 — Etapa 1: análisis de nombres
- Se analizaron las 7 opciones de nombre: dominios (consulta real a los registros), marcas parecidas (búsqueda web) y fuerza de marca (criterio propio).
- Documento: `marca/01-nombre-y-eslogan/analisis-nombres-v1.md`. Recomendación: Ruido TV, alternativa Otra Frecuencia. **Esperando aprobación.**
- No se pudieron verificar desde acá los usuarios en redes ni el INPI.
- **Nombre aprobado por el dueño: RUIDO TV.**
- Eslogan aprobado: "Hacemos ruido." · Dominio ruidotv.com confirmado como propio.
- Se revisaron los bocetos previos y se presentó la propuesta de identidad (2 rutas): `marca/02-logos/propuesta-identidad-v1.md`. **Esperando elección.**
- El dueño eligió la **Ruta A**. Se generaron las piezas v1: logos (principal, secundario, isotipo, en positivo/negativo/monocromo), ficha de paleta y tipografías, avatar, banner de YouTube y zócalo de OBS. SVG + PNG.
- Se descargaron las fuentes Archivo Black e Inter (licencia libre) a `assets/fuentes/`.
- Se cargó la ficha real de "Sábado de Glorias" (dato del conductor, Carlos Moreno): música del recuerdo, sábados 14 a 18 h por LV7. `contenido/programas/sabado-de-glorias/ficha.md`.
- Se detectó un riesgo: derechos de la música al transmitir en plataformas de video.
- Investigación sobre música libre y derechos para "Sábado de Glorias": `contenido/programas/sabado-de-glorias/musica-y-derechos.md`. Conclusión: Spotify y YouTube no sirven como fuente; la música del recuerdo famosa no es libre; se recomienda que la música vaya solo por la radio (A) y usar música libre para el fondo (B).
- LV7 autorizó la retransmisión de Sábado de Glorias. Se discutió el riesgo de pasar música con derechos por plataforma.
- Plan técnico de OBS para Sábado de Glorias (audio separado por plataforma) y checklist de cada sábado. Sin probar todavía. `streaming/obs/plan-tecnico-sabado-de-glorias-v1.md`, `streaming/checklists/sabado-de-glorias.md`.
- Video de espera en bucle (MP4 10 s + versión HTML) y marco de cámara para "Sábado de Glorias", con instrucciones para OBS. Se usó la foto de Carlos solo para una vista previa, sin subirla al repositorio.
- Se cambió el nombre en pantalla a "Charly Moreno" (video de espera y marco de cámara).
- Marcos con movimiento v2: horizontal (cámara + chat + donaciones) y vertical para TikTok (radio arriba, cámara al medio, espacio libre abajo). MP4 en bucle de 10 s + versión HTML + guías con medidas. `streaming/obs/overlays/v2/`.
- "EN VIVO" de los marcos v2 ahora parpadea (prendido 0,6 s / apagado 0,4 s), a pedido del dueño.
- Se agregaron versiones del logo con fondo transparente (para fondo oscuro y claro).
- Piezas para el perfil de Kick (avatar 1080x1080, banner en línea 1200x134, banner fuera de línea 1200x675): `marca/05-redes-sociales/v1/kick/`.
- Textos de KickBot (3 mensajes programados y 5 comandos) para RUIDO TV: `redes/plantillas/kickbot-v1.md`.

## 2026-12-05 — Pausa de publicaciones
- Por pedido del dueño se cancelaron **todas** las publicaciones programadas en TikTok e Instagram (remasters de Pixel Rescate del 5 al 10/12 y la serie GTA partes 1 y 2). Quedaron como borradores en vidIQ, sin fecha.
- Los teasers de "Ruido TV" siguen como borradores sin publicar.
- YouTube: los remasters EP08 a EP14 ya estaban subidos a YouTube como privados con fecha de publicación (5 al 10/12). vidIQ no los puede cancelar sin créditos: hay que pasarlos a "Privado" sin fecha desde YouTube Studio.
- Se creó `docs/05-estado-actual.md` (resumen para chats nuevos) y se enlazó desde `CLAUDE.md`.

## 2026-12-12 — Material del programa y video "Fe de erratas"
- El dueño subió a Drive (Ruido tv › Sábados de Gloria) 29 videos del programa del 12/12 (14:30 a 17:56) y 6 de los días 4 y 5/12. Hay 2 duplicados ("San francisco…" = "15-49-10", "Stand by me" = "15-57-45"). Además, "2026-12-05 17-36-14" pesa 1,7 KB (está vacío) y "14-49-58" es una prueba de unos segundos.
- Se armó la edición del video "Fe de erratas" (vertical 1080x1920): intro "FE DE ERRATAS" con rebobinado VHS, clip "Nico, retada" con etiqueta BLOOPER, rebobinado y cierre con el mensaje "en Kick por los próximos 55 días vamos a figurar como RADIO TV, pero somos RUIDO TV. ¡Volvimos con Charly, volvimos haciendo ruido!". Los sonidos se generan por código, sin música con derechos. Script: `contenido/clips/2026-12-12-fe-de-erratas/generar.sh`. Render v1 (1:52) con la grabación con audio "NICO RETADA AUDIO COB.mkv": tramos 2:27-2:32, 4:46-5:20 y 7:32-8:33, transcriptos con Whisper (gratis, en la nube de la sesión) para elegir los cortes. Comando: `PIIIP="149.1-149.75 306.2-306.95" TRAMOS="147.4-152.6 285.8-319.6 451.9-512.9" RECORTE="836:476:222:92" bash generar.sh entrada.mkv salida.mp4`.
- **Problema detectado:** "NICO RETADA.mp4" (grabación de OBS, 8 min) tiene la pista de audio vacía. Revisar en OBS qué pista graba la salida de grabación.
- v2: a pedido del dueño, el apellido del dueño se tapa con un "piiip" (2 veces; verificado volviendo a transcribir) y el cierre explica la fe de erratas: "Perdón, Charly, los dos tenían razón: en Kick, por los próximos 55 días, el canal va a figurar como RADIO TV, pero somos RUIDO TV".
- Versión de 1 minuto (0:53), sin la parte de Florencia (pedido del dueño): `PIIIP="149.1-149.75 306.2-306.95" TRAMOS="147.4-152.6 294.8-312.0 461.1-472.5 503.7-508.4"`. Mismo cierre con el perdón.
- Subtítulos para la versión de 1 minuto: palabra por palabra, en mayúsculas, la palabra que se dice va en lima; el apellido figura como "[PIIIP]". Tiempos sacados con Whisper y texto corregido a mano: `palabras-1min.txt` → `python3 subtitular.py palabras-1min.txt sub.ass` → ffmpeg `subtitles=sub.ass:fontsdir=assets/fuentes`.
