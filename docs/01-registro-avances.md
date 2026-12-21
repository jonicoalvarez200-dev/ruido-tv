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

## 2026-12-20 — Etapa 7: automatización de redes (propuesta)
- El dueño pidió automatizar las redes en **Instagram, TikTok, YouTube y Facebook**.
- Revisión de conexiones: vidIQ publica en YouTube (@ruidotv_ok) y TikTok; Instagram tiene la conexión vencida; Facebook no está conectado. En Metricool (marca "pixelrescate_sos") hay TikTok y YouTube.
- Borradores v1: plantillas de textos (`redes/plantillas/publicaciones-semanales-v1.md`) y calendario semanal (`redes/calendario/semanal-v1.md`). **Esperando aprobación.** No se programó ni publicó nada.
- Se creó en Google Drive la carpeta `Ruido tv/Redes/` con subcarpetas: grabaciones del vivo, TikTok, Instagram, Facebook, X (a futuro) —todas con música— y YouTube (sin música).
- Comprobado: Metricool (marca "ruidotv") tiene conectadas Instagram @ruidotv_ok, Facebook, TikTok ruido_tv y YouTube @ruidotv_ok. En vidIQ, Instagram sigue vencido.
- El dueño dejó autorización permanente para publicar en redes (registrada en `docs/02-decisiones.md`).
- Placa de anuncio de Sábado de Glorias v1 (cuadrada y vertical) con generador por código: `marca/07-placas-publicitarias/v1/`.
- Regla nueva: Charly Moreno como colaborador en todas las publicaciones de IG y FB (ver plantillas).
- Instagram de Charly Moreno confirmado: @charly_moreno86.

## 2026-12-21
- Facebook de Charly Moreno: perfil personal "Charly Moreno" (creador digital).
- Confirmado: vivo de Facebook sin música; Reels de Facebook con música.
- La integración de Google Drive en Metricool es de plan pago (Starter o superior, según la ayuda oficial). Queda por decidir cómo se suben los videos.
- Guía para el chat que edita los clips: `redes/plantillas/entrega-de-clips-v1.md` (dos versiones, nombres de archivo, carpetas).
- vidIQ: Instagram @ruidotv_ok reconectado y con permiso para publicar. Facebook dio error al conectar; se generó un link nuevo.
- vidIQ: página de Facebook "Ruido Tv" (id 500389196501643, la misma que en Metricool) conectada. Las 4 redes pueden publicar desde vidIQ.
- Ajustes fijos de publicación definidos (TikTok público con comentarios, Shorts públicos, sin créditos de origen).
