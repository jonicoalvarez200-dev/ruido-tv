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

## 2026-12-12 — Clip "Stand by Me" (Sábado de Glorias)
- Se armó un recorte vertical de 1 min 29 s a partir de `Stand by me.mp4` (Drive), con los momentos clave de la historia que cuenta Charly. Arranca con un gancho y tiene subtítulos y la marca de RUIDO TV. Detalle: `contenido/clips/stand-by-me/LEEME.md`.
- El video original no tiene la canción. El cierre es una placa "John Lennon · Stand by Me" sin audio, a la espera de que el dueño decida cómo poner el tema.
- No se pudo subir el resultado a Drive desde acá (el límite es de 7 MB). Se le entregó al dueño por el chat.
- v2 del clip: a pedido del dueño, el gancho pasó a ser la parte de "cuando llegan los momentos difíciles... necesitamos a alguien que permanezca a nuestro lado" (antes estaba en el 0:34). Misma duración (1 min 29 s).
- v3 del clip: cierra con unos 20 s de "Stand by Me" (de un video de TikTok que mandó el dueño, con crédito a @chierryss). Para disimular los cortes se alterna el encuadre en cada corte y el audio entra y sale suave. Dura 1 min 43 s.
- v4 del clip: se rearmó con un orden que sigue la historia. Arranca con el gancho "¿a quién no le gustaría que John Lennon cante tu canción?" y un cartel "Stand by Me no es de John Lennon". Sigue con: quién la compuso, el mensaje, por qué la grabó Lennon y el remate con la canción. La canción quedó en 13 s, sin la marca de TikTok. Para disimular los cortes se alternan planos, se suma un acercamiento lento y las uniones de audio se funden. Dura 1 min 36 s.
- v5 del clip: se sacó del video el crédito "@chierryss". El dueño lo va a poner en la descripción al publicar.

## 2026-12-13 — Clip "Saludo" (cierre de Sábado de Glorias)
- Resumen vertical de 1 min 21 s a partir de `Saludo.mp4` (Drive). Tiene gancho, qué es el programa, agradecimiento, invitación al próximo sábado y una placa final. Detalle y dudas para confirmar: `contenido/clips/saludo/LEEME.md`.
- v2 del clip "Saludo": arranca con la invitación, deja entero el "sábado, sábado, sábado" del final (identidad del programa) y cierra con una placa con toda la info (horario, LV7 FM 102.7 / AM 930, Kick RadioTV_ok). El fondo dejó de ser negro: ahora es la imagen del estudio desenfocada. Dura 1 min 32 s.
- v3 del clip "Saludo" con el estilo que pasó el dueño de referencia: fondo lima con "HACEMOS RUIDO", carteles negros, cámara con borde redondeado y sombra, subtítulos con la palabra resaltada y ecualizador abajo que sigue el audio.
- Versiones cortas del clip "Saludo": una para historias (59 s) y una corta (28 s), con el estilo lima de la v3.
