# Proyecto: canal de streaming y productora audiovisual (Tucumán, Argentina)

Nombre: **RUIDO TV** (aprobado el 2026-12-05; ver `docs/02-decisiones.md`).
Brief completo del dueño del proyecto: `docs/00-brief.md`. Leerlo antes de trabajar.
**Estado actual y dónde está cada cosa (logos, marcos, OBS, redes): `docs/05-estado-actual.md`. Leerlo primero.**

## Reglas de trabajo (obligatorias)
1. **Aprobación previa.** Antes de cualquier cambio importante, diseño definitivo o publicación en redes: presentar la propuesta, explicar las decisiones y esperar el "sí".
2. **Nada falso.** No usar datos ficticios como si fueran reales (audiencias, clientes, precios, conductores) ni funciones que solo aparenten funcionar. Si algo es un ejemplo, se marca como EJEMPLO.
3. **Costos mínimos** en las primeras etapas: priorizar planes gratuitos (Vercel Hobby, Supabase Free) y herramientas que ya existen (OBS Studio).
4. **Registro al día.** Al terminar cada sesión, actualizar:
   - `docs/01-registro-avances.md` (qué se hizo, con fecha)
   - `docs/02-decisiones.md` (qué se decidió y por qué)
   - `docs/03-pendientes.md` (qué falta)
   - `docs/04-versiones.md` (versiones de entregables)
5. Escribir en español rioplatense (vos), claro y sin jerga técnica innecesaria.
6. **Créditos y derechos: siempre en los comentarios de la publicación, nunca dentro del video.** No poner textos de créditos, fuentes ni marcas de otros (TikTok, canales, etc.) en pantalla. Los videos pueden llevar la música original; el crédito (canción, artista, fuente de las imágenes) va en el primer comentario. Decisión del dueño, 2026-12-13.
7. **Textos en pantalla limpios y cortos, que no parezcan hechos con IA:** nada de frases gancho exageradas ("lo que nadie te contó"), ni rótulos de más ("capítulo 1"). Pocos textos, concretos.

## Etapas (ver estado en docs/03-pendientes.md)
1 Concepto y nombre · 2 Identidad visual · 3 UX · 4 Web · 5 Panel admin · 6 OBS y plataformas · 7 Automatización · 8 Comercial · 9 Pruebas y lanzamiento · 10 Expansión

## Mapa de carpetas
- `docs/` brief, registro, decisiones, pendientes, versiones, estado actual (`05-estado-actual.md`)
- `marca/` identidad visual por etapas (nombre, logos, paleta, manual, redes, animaciones, placas, gráficos OBS, identidad por programa)
- `apps/web` sitio público · `apps/admin` panel privado · `packages/ui` componentes compartidos · `supabase/` base de datos y migraciones
- `streaming/` OBS (escenas, overlays HTML, perfiles), notas por plataforma, checklists de transmisión
- `contenido/` programas, invitados, guiones, clips
- `redes/` calendario, plantillas, métricas
- `comercial/` tarifario, propuestas, contratos modelo, clientes
- `operaciones/` equipamiento (inventario), finanzas
- `assets/` fuentes y música con licencia. **Video/audio pesado va en Google Drive**, no en este repositorio.

## Equipo disponible (para dimensionar todo)
PC Ryzen 7 8700G con Radeon 780M integrada, 32 GB DDR5, SSD 1 TB · 3 notebooks · 1 cámara · micrófonos · internet de alta velocidad · OBS Studio.
