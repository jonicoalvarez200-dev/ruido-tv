# Clip "Saludo": cierre de Sábado de Glorias (v3, BORRADOR)

- **Fuente:** `Saludo.mp4` en Google Drive (3 min 42 s). Es la despedida de Charly al final del programa.
- **Resultado:** `saludo-reel-v3.mp4`, vertical 1080x1920, 1 min 32 s. Pesa 25 MB, así que va en Drive y no en el repositorio.

## Orden (v2, pedido del dueño)
1. **Gancho = la invitación:** "El próximo sábado te invito a vos, a vos, a todos, a partir de las dos de la tarde... FM 102.7, AM 930, a través de Kick, RadioTV_ok. Allí nos vas a escuchar, mirar, encontrar." Arriba: cartel "TE INVITA CHARLY MORENO" y título "EL PASADO VUELVE CADA SÁBADO".
2. "Aquí somos Sábado de Glorias, donde las glorias de la música mundial y de la historia cobran vida."
3. "Solamente en Sábado de Glorias traemos de regreso el pasado y lo vivimos como presente. Gracias a todo el equipo, gracias a la audiencia de LV7 Radio Tucumán."
4. "Mi nombre es Charly Moreno y te espero el próximo sábado a las dos de la tarde para hacer sábado, sábado, sábado...". **El "sábado, sábado" va entero: es parte de la identidad del programa.**
5. Mientras sigue el "sábado, sábado" entra la placa con toda la info: Sábado de Glorias · Música del recuerdo con Charly Moreno · Sábados de 14 a 18 h · LV7 Radio Tucumán (FM 102.7 · AM 930) · En vivo por Kick: RadioTV_ok.

## Decisiones
- Los agradecimientos con nombres quedan afuera (el dueño está de acuerdo).
- **Usuario de Kick: RadioTV_ok** (confirmado por el dueño).
- **Estilo v3 (según una referencia del dueño):** fondo lima con el texto "• HACEMOS RUIDO" que se desplaza despacio; arriba el logo, el cartel negro "SÁBADO DE GLORIAS · LV7 RADIO TUCUMÁN", un cartel blanco y un título grande en negro; la cámara con borde negro redondeado y sombra; subtítulos negros con la palabra que se está diciendo resaltada (caja negra, letra lima); abajo, barras de ecualizador que se mueven con el audio. La placa final también va sobre el fondo lima.
- Los gráficos fijos salen de `graficos.py`. El video se arma en tres pasos para no quedarse sin memoria: cortes, ecualizador y composición final.
- Cortes disimulados como en "Stand by Me": cambios de plano (también dentro de los tramos largos), acercamiento lento y audio fundido en las uniones.

## Descripción para publicar (v3)
El pasado vuelve cada sábado 🎶
"Solamente en Sábado de Glorias traemos de regreso el pasado y lo vivimos como presente." Charly Moreno te invita: el próximo sábado te esperamos para hacer sábado, sábado, sábado 🙌

📻 Sábado de Glorias, música del recuerdo
🕑 Sábados de 14 a 18 h
📡 LV7 Radio Tucumán (FM 102.7 · AM 930)
🔴 En vivo por Kick: RadioTV_ok

¿Qué canción querés escuchar este sábado? Dejala en los comentarios 👇

#SabadoDeGlorias #MusicaDelRecuerdo #RadioEnVivo #LV7 #Tucuman

## Versiones cortas (v1, mismo estilo lima)
- **Historias, `saludo-historias-60s-v1.mp4` (59 s):** "El próximo sábado te invito... RadioTV_ok. Allí nos vas a escuchar, mirar, encontrar" → "Solamente en Sábado de Glorias traemos de regreso el pasado..." → "Mi nombre es Charly Moreno... para hacer sábado, sábado" → placa con la info. Se arma con `armar_historias_60s.py`.
- **Corta, `saludo-corto-25s-v1.mp4` (28 s):** gancho "Solamente en Sábado de Glorias traemos de regreso el pasado..." → "El próximo sábado te invito... a partir de las dos de la tarde" → "para hacer sábado, sábado, sábado" → placa. Se arma con `armar_corto_25s.py`.
- En historias, la parte de arriba (logo y cartel) puede quedar tapada por el nombre de la cuenta. Hay que revisarlo al subirla.
