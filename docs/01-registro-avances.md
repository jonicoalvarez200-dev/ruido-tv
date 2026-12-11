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

## 2026-12-08 — Carruseles del día: noticias + clima y efemérides
- v1 (solo texto, sin fotos): **rechazada por el dueño**. Ya había dicho el 7/12 que no acepta piezas sin imágenes reales; esa regla estaba en otras ramas y no había llegado a `main`. Se borró.
- v2 con el estilo fijo de las efemérides del 7/12 (foto real, líneas de TV, borde en onda lima). Ese estilo ahora es una plantilla común: `redes/plantillas/estilo_ruido.py` + `exportar_carrusel.js`.
- Noticias generales (como el lunes), 7 placas: `redes/resumenes/2026-12-08-feriado/`. Clima (alerta SMN), Virgen del Valle, final River–Central del sábado, Milei, Silvio Nava. Se sacaron el paro docente, la avenida Roca y los operativos (una sola fuente).
- Efemérides, 6 placas: `redes/efemerides/2026-12-08/`. Inmaculada Concepción, armado del arbolito (pedido del dueño) y "un día como hoy".
- Fotos: Wikimedia Commons cuando hay una que coincida; si no, la foto de la nota del medio (pedido del dueño). Las fotos de medios y los PNG no se suben al repositorio.
- **Aprobados por el dueño (v2).** Los publica él.

## 2026-12-09 — Carruseles del día: noticias + clima y efemérides
- Noticias, 7 placas: `redes/resumenes/2026-12-09/`. Clima (sigue la alerta amarilla), Duki en el Palacio de los Deportes (4/4/2027), reforma del Banco Central, árbitro y entradas de la final River–Central, posible clásico tucumano en enero.
- Efemérides, 6 placas: `redes/efemerides/2026-12-09/`. Día de la Informática (Grace Hopper), Batalla de Ayacucho (1824), sentencia del Juicio a las Juntas (1985), Independiente campeón Intercontinental (1984) y Día contra la Corrupción.
- Pedidos del dueño: **sin créditos de fotos** en el texto de la publicación y **evitar fotos de La Gaceta** (solo si no hay otra). Hoy no se usó ninguna de La Gaceta.
- Se agregó el ícono "parcialmente nublado" a la plantilla.
- Estado: **borrador v1, esperando aprobación.**

## 2026-12-11 — Juntada de la semana + clima del finde
- El dueño avisó que el miércoles 9 y el jueves 10 no se publicó nada; solo lo del martes 8.
- Carrusel de 8 placas que junta lo de la semana y el finde: `redes/resumenes/2026-12-11-finde/`. Clima del finde (hoy 28°, sábado 29° con calor, domingo 29° con tormentas desde la tarde), Presupuesto 2027 aprobado, tres años de Milei, entradas de Duki hoy a las 16, final River–Central, agenda del finde (Cascanueces, Orquestas Populares, Ciclo Esquinas, Gemínidas) y cierre.
- Todas las fotos son reales, de las notas de los medios (Wikimedia no dejó descargar). Ninguna de La Gaceta. Se cortó el logo de Los Primeros de su foto.
- El sitio del SMN no se pudo leer desde acá: el clima del finde sale de La Nación y El Ocho (citan al SMN) y de Cadena 3, Los Primeros y Ruralnet.
- Quedó afuera el Operativo Felices Fiestas (por ahora solo lo publicó el Gobierno).
- Estado: **borrador v1, esperando aprobación.**

