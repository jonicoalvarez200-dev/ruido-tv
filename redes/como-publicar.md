# Cómo publicar videos en redes (guía para cualquier chat)

Probado el 2026-12-21 con el clip de San Francisco (Instagram, Facebook y TikTok).

## Reglas (siempre)
1. **Nunca publicar sin el "sí" del dueño** después de mostrarle el borrador (cuentas, textos y opciones). Que pida "subilo" alcanza para armar el borrador, no para publicar.
2. **Sin créditos, etiquetas ni menciones (@)** en videos, fotos ni descripciones. Los créditos van aparte en `creditos.md` (en la carpeta del clip) y se los pasás al dueño para que los agregue él a mano.
3. Los textos salen de `textos-redes.md` (en la carpeta del clip).
4. Todo lo que se le muestre al dueño va **en español**, incluidos los resúmenes y botones.

## Herramienta: vidIQ (conector de Claude)
Cuentas conectadas para publicar (ver con `vidiq_social_account_list`):

| Red | Cuenta | platformAccountId |
|---|---|---|
| Instagram | @ruidotv_ok (Ruido TV) | `29064845226517640` |
| Facebook | página "Ruido Tv" | `500389196501643` |
| TikTok | @ruido_tv (en vidIQ figura "Pixel Rescate") | `_000r00VnORahVRFu7vhUbKacH56rESSDL85` |
| YouTube | "Ruido TV" (@ruidotv_ok) | `UCgTHm7efbeC8kZ_Ep8VUpvw` |

Kick (**kick.com/RadioTV_ok**) no se publica desde acá: es el canal del vivo.
YouTube: preguntar siempre. El clip de San Francisco no se subió por decisión del dueño (riesgo de reclamo por la música).

## Pasos
1. **Revisar conexiones:** `vidiq_social_account_list`. Si una cuenta dice `canPublish: false`, usar `vidiq_social_account_connect` con su `platformAccountId` y pasarle el link al dueño para que la reconecte con su usuario. Esperar a que avise.
2. **Subir el video a vidIQ:** `vidiq_video_upload` con `localFile` (ruta, tamaño en bytes con `wc -c` y `video/mp4`). Correr en Bash el comando que devuelve y después llamar de nuevo con el `uploadId` hasta que diga `ready`.
3. **Armar el borrador:** `vidiq_social_post_draft_create` con el video (`media: [{type: video, id: uploadId}]`) y un destino por red, cada uno con su texto de `textos-redes.md`.
   - **TikTok** necesita 3 cosas que elige el dueño, nunca vos: visibilidad (`privacyLevel`), comentarios (`allowComment`) y aceptar la confirmación de uso de música (`musicUsageConfirmed`). La última vez eligió: público, con comentarios y música aceptada.
   - **YouTube** necesita título y visibilidad (`privacyStatus`), también elegida por el dueño.
4. **Mostrar el borrador** al dueño (red, cuenta, texto, cuándo) y preguntar: "¿Lo publico ahora?".
5. **Publicar** con `vidiq_social_post_publish` (postId + revision). Si hay un destino que no va, dejarlo afuera con `publicationIds`.
6. **Confirmar:** `vidiq_social_post_status` hasta que todos digan `completed` (tarda unos minutos) y pasarle los links al dueño. En TikTok, "completed" significa entregado: pedirle que confirme que se ve público.
7. **Registrar** en `docs/01-registro-avances.md` (fecha y links) y en `docs/04-versiones.md`.

## Alternativa: Metricool
También está conectado (marca "pixelrescate_sos", zona horaria Tucumán) con TikTok @ruido_tv y YouTube. Instagram y Facebook no figuraban ahí la última vez; para esas redes usar vidIQ.
