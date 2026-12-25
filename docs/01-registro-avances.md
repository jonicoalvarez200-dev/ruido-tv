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

## 2026-12-13 — Clip para redes: Charly y "San Francisco"
- Se armó un video resumen vertical 9:16 (86 s) con dos videos de Charly hablando de "San Francisco" (Scott McKenzie), tomados de Google Drive. Gancho, historia y cierre que lleva a la canción, con subtítulos y la marca RUIDO TV. Detalle y guion: `contenido/clips/2026-12-13-san-francisco/LEEME.md`.
- De los "tres" videos, dos eran el mismo archivo duplicado; se usaron los dos distintos.
- El MP4 no se subió al repositorio (es pesado). Falta sumarle la canción al final y publicarlo.
- v2 del clip: se sumó el videoclip de "San Francisco" que mandó el dueño (imágenes de 1967 que entran mientras habla Charly, la canción desde "así nació San Francisco", final a pleno con la letra traducida) y la placa de RUIDO TV al cierre. 99 s.
- v3 del clip (pedido del dueño): sin marcas ni sonido de TikTok, canción bajita en todo el video (en loop), fondo con el videoclip desenfocado y más imágenes de 1967 mientras habla Charly. 98 s.
- v4 del clip: bajo la voz de Charly suena solo la música de la canción (se le sacó la voz de Scott McKenzie con demucs), más baja; al final entra la canción completa. Voz clara y sin la sensación de canciones encimadas.
- v5 del clip: se agregó el canal de Kick (kick.com/RadioTV_ok, confirmado por el dueño; se había puesto por error el viejo Nico_Pompier) en la placa final. El dueño dio el visto bueno al resto.
- Textos para publicar el clip de San Francisco (TikTok, Instagram, YouTube Shorts, Facebook): `contenido/clips/2026-12-13-san-francisco/textos-redes.md`.

## 2026-12-21 — Publicación del clip de San Francisco
- Con la aprobación del dueño, se publicó la v5 del clip "¿Cómo nació San Francisco?" desde vidIQ en Instagram (@ruidotv_ok), Facebook (página "Ruido Tv") y TikTok (público, con comentarios). En YouTube no se subió, por decisión del dueño.
- Los textos usados son los de `contenido/clips/2026-12-13-san-francisco/textos-redes.md`.
- Links: Instagram https://www.instagram.com/reel/DhMKfe8CUsb/ · Facebook https://www.facebook.com/reel/1221395873547510 · TikTok https://www.tiktok.com/@ruido_tv/video/7721543557609311508 (la cuenta de TikTok es @ruido_tv).
- Guía para publicar en redes desde cualquier chat: `redes/como-publicar.md` (enlazada desde `CLAUDE.md` y `docs/05-estado-actual.md`).

## 2026-12-25 — Video de alerta por tormentas para Bomberos Yerba Buena
- Video vertical de 1:26 en una sola versión, con la noche del viernes 25 en amarilla (dato publicado). **Sin publicar.**
- Textos y créditos: `contenido/clips/2026-12-25-alerta-bomberos-yerba-buena/`.
- La nota de El Tucumano (18:59), que cita al SMN, da amarilla a la noche, roja a la madrugada y naranja a la mañana. No se pudo abrir el mapa del SMN para confirmarlo.
- v2 (1:39): todas las alertas juntas (se suma la amarilla por viento), locutor "Charon" y música. Reemplaza a la v1. **Sin publicar.**
- v3: se saca la alerta de viento; quedan tres alertas, una por franja. Reemplaza a la v2. **Sin publicar.**
- Historia de 20 s con mapa satelital, sólo de la alerta roja, para Bomberos Yerba Buena. **Sin publicar.**
