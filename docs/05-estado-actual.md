# Estado actual del proyecto — LEER PRIMERO (actualizado 2026-12-06)

Resumen para que cualquier chat nuevo arranque con todo el contexto. El detalle está en `01-registro-avances.md`, `02-decisiones.md`, `03-pendientes.md` y `04-versiones.md`.

## Marca (aprobado)
- **Nombre:** RUIDO TV · **Eslogan:** "Hacemos ruido." · **Dominio:** ruidotv.com (es del dueño).
- **Identidad visual:** Ruta A "Evolución", versión v1. Se está usando en redes y en el vivo; antes de imprimir, confirmar con el dueño.
  - Logos: `marca/02-logos/v1/` (ver `LEEME.md`). Los más usados:
    - `logo-principal-transparente-para-fondo-oscuro.png` (sin fondo, letras blancas)
    - `logo-principal-transparente-para-fondo-claro.png` (sin fondo, letras negras)
    - `isotipo-transparente.png` (la R sola)
    - Versiones SVG (se agrandan sin perder calidad) en la misma carpeta.
  - Paleta: negro `#0A0A0A`, blanco `#FFFFFF`, lima `#D7FF1F` (marca), magenta `#FF3B8B` (solo EN VIVO y alertas), gris `#2A2A2A`.
  - Tipografías gratis (SIL OFL) en `assets/fuentes/`: Archivo Black (títulos) e Inter (textos).
  - Todo se regenera por código: `python3 marca/02-logos/generar_identidad.py` + `node marca/02-logos/exportar_png.js`.
- Análisis de nombres: `marca/01-nombre-y-eslogan/analisis-nombres-v1.md`.

## Programa: Sábado de Glorias (datos reales)
- Conductor: Carlos Moreno; **en pantalla figura como "Charly Moreno"**.
- Sábados de 14 a 18 h, por LV7 Radio Tucumán. Música del recuerdo, poco fútbol; se va a ampliar.
- **LV7 autorizó** retransmitir el programa en video (falta tenerlo por escrito).
- Ficha: `contenido/programas/sabado-de-glorias/ficha.md`.
- Música y derechos: `contenido/programas/sabado-de-glorias/musica-y-derechos.md`. Spotify y YouTube no sirven como fuente; la música del recuerdo famosa no es libre.
- **Decisión del dueño:** audio separado por plataforma. Con música en Kick y Twitch (el dueño asume el riesgo); sin música con derechos en YouTube y Facebook.

## Transmisión (OBS)
- Plan técnico: `streaming/obs/plan-tecnico-sabado-de-glorias-v1.md`. Checklist de cada sábado: `streaming/checklists/sabado-de-glorias.md`. **Sin probar todavía.**
- Video de espera en bucle: `streaming/obs/escenas/v1/` (MP4 + HTML + `COMO-USAR-EN-OBS.md`).
- Marcos de cámara:
  - v1, estático con hueco transparente: `streaming/obs/overlays/v1/`
  - **v2, con movimiento** (horizontal 1920x1080 y vertical TikTok 1080x1920; "EN VIVO" parpadea): `streaming/obs/overlays/v2/` (ver `COMO-USAR.md`). Se usan como **fondo**, con la cámara, la radio y el chat encima.
- Diseño horizontal: título arriba, donaciones a la izquierda, cámara al centro, chat a la derecha, zócalo de Charly abajo.
- Diseño TikTok: radio arriba, cámara al medio, espacio libre abajo para los comentarios.

## Redes
- **Activas como RUIDO TV (2026-12-06):** Instagram, Facebook, TikTok, WhatsApp Business ("Cuenta de empresa") y Twitch. Primer reel publicado: "¿Dónde está Charly?" (Sábado de Glorias), en IG, FB y TikTok.
- **Faltan:** X (crear), Threads (crear desde Instagram) y YouTube (se va a reutilizar el canal de Pixel Rescate más adelante).
- Kick: cuenta de Pixel Rescate (Nico_Pompier), pendiente de renombrar.
- Estrategia de contenido semanal **propuesta, esperando el sí del dueño** (clips del programa + "La semana en Tucumán" + "Finde en Tucumán" + "RUIDO Alerta" de emergencias + martes de prevención). Ver `docs/01-registro-avances.md` del 2026-12-06.
- Piezas de Kick (avatar 1080x1080, banner en línea 1200x134, banner fuera de línea 1200x675): `marca/05-redes-sociales/v1/kick/`.
- Avatar y banner de YouTube: `marca/05-redes-sociales/v1/`.
- Textos de KickBot (3 mensajes programados + 5 comandos): `redes/plantillas/kickbot-v1.md`.
- Publicaciones programadas pausadas (ver registro del 2026-12-05).

## Pendientes principales
1. Confirmar cómo llega el audio de LV7 (voz y música separadas o mezcladas), la velocidad de subida y la versión de OBS.
2. Cámara en 16:9 (hoy se ve en 4:3). Apagar o cambiar el televisor de fondo del estudio, que muestra otro programa de LV7.
3. Elegir el servicio de donaciones y probar Social Stream Ninja para el chat.
4. Probar los marcos v2 en OBS y en TikTok LIVE Studio.
5. Verificar usuarios libres en redes y la marca en el INPI.
6. **El repositorio es PÚBLICO:** pasarlo a privado antes de cargar contratos, precios o datos de clientes. Las fotos de personas no se suben al repositorio.

## Cómo trabajar
- Seguir `CLAUDE.md`: pedir aprobación antes de los cambios grandes, nada de datos inventados, costos mínimos y registro al día.
- Video y audio pesado van a Google Drive, no al repositorio.
