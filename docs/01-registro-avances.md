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

## 2026-12-13 — Clips de Sábado de Glorias para YouTube (v1, propuesta)
- Se revisaron los 20 clips de la carpeta "Sábados de Gloria" en Drive (imagen y audio, con transcripción automática). En la mayoría Charly cuenta la historia de una canción, con el tema sonando de fondo.
- Se armaron **9 shorts verticales** y **1 video largo** con las historias (Camilo Sesto, Grupo Caricia, Elvis, Live is Life y Maradona, San Francisco, Stand by Me de Lennon, Sandro, Los Iracundos, La ardillita).
- Se sacó la música con derechos: voz separada con Demucs y cortes donde sonaba la canción sola. Fondo de marca nuevo, sin "EN VIVO".
- Textos para YouTube (títulos, descripciones, etiquetas, capítulos y subtítulos .srt). Nada publicado. `contenido/clips/youtube-v1/`.
- "NICO RETADA" no tiene sonido.
- El dueño aprobó los videos. Calendario de la semana del 14 al 18/12: `redes/calendario/youtube-semana-2026-12-14.md`. La programación en YouTube la hace él.
- Usuario de Kick confirmado: radiotv_ok (pasa a RUIDO TV en unos 50 días). Agregado a las descripciones de YouTube.

## 2026-12-14 — Portadas de YouTube
- 10 portadas para los videos de Sábado de Glorias (9 shorts verticales + 1 horizontal del video largo). Se generan por código: `contenido/clips/youtube-v1/herramientas/portadas.py`. Las imágenes no van al repositorio porque muestran a Charly.
- Nueva regla del dueño: todo video que se haga sale con portada (agregada a `CLAUDE.md`).

## 2026-12-14 — Clips v2: Karicia, fotos y nuevo final
- Se corrigió el nombre del grupo: **Karicia** (con K) en el short de Quinceañera, el video largo, la portada y los textos de YouTube.
- Pedido del dueño: que se vea lo que cuenta Charly. Se buscaron fotos libres (dominio público o Creative Commons) en Wikimedia Commons y se intercalan sobre la cámara cuando Charly habla del tema, sin música. Los créditos no van en el video: van en un comentario fijado (`contenido/clips/youtube-v1/creditos-imagenes.md`).
- No había fotos libres de Grupo Karicia, Scott McKenzie ni Mark James: en esos tramos queda Charly. Se descartaron fotos de homónimos.
- Video largo: nuevo cierre (despedida de Charly + placa final con horario, Kick y "Suscribite").
- Herramientas nuevas: `buscar_imagenes.py`, `inserts.json` (dónde va cada foto) y `creditos.py`.
