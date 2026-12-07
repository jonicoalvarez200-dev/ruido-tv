# Resumen "El finde en Tucumán" (sáb 5 y dom 6 de diciembre de 2026) — v1

**Estado:** borrador para aprobar. No publicado.
**Formato:** carrusel de 11 placas, 1080x1350 (Instagram / Facebook / TikTok foto).
**Estilo:** "la foto cortada por el ruido": cada foto termina en una onda de sonido con línea lima; tipografía Archivo Black, etiquetas por sección (lima; magenta solo para policiales y alertas), textura de TV.
**Fuentes:** NO aparecen en las placas (pedido del dueño). Quedan registradas acá, para uso interno y para responder si alguien pregunta.

Las placas y las fotos **no se suben al repositorio** (es público y tienen fotos de personas y de otros medios). Para regenerarlas: tener las fotos en una carpeta y correr
`python3 generar.py <carpeta_fotos> carrusel.html` y `node exportar.js carrusel.html placas/`.

---

## Texto para la publicación de Instagram (v2)

```
EL FINDE EN TUCUMÁN 📡 Todo lo que pasó, en 11 placas.

🌩️ Calor y tormentas: el lunes llega a 34° y el martes se larga.
⚖️ La Corte Suprema se mete en la reelección de Jaldo.
🕯️ Mataron a Constanza, brigadista de Burruyacu. Tenía 22 años.
🚨 Un muerto en La Bombilla y un joven apuñalado en Trancas.
👮 5.000 policías para las fiestas y una estafa millonaria con encomiendas.
🥇 Oro tucumano: Valentina Velárdez y Joaquín Cisneros, campeones.
🛒 La mesa navideña, 21% más cara.
⚽ ¿Vuelve el clásico Atlético – San Martín?
🎭 La agenda: teatro, Cascanueces, Eruca Sativa y lluvia de estrellas.

Deslizá ➡️ y contanos en los comentarios qué pasó en tu barrio.
Guardalo para tener la agenda a mano y compartilo con quien no se quiere perder nada.

Justicia por Coti. #NiUnaMenos

RUIDO TV · Hacemos ruido.

#Tucumán #SanMiguelDeTucumán #NoticiasTucumán #RuidoTV #HacemosRuido #ResumenSemanal #NiUnaMenos
```

---

## Verificación por placa (dato → fuente)

### 02 Clima — fuente: SMN (smn.gob.ar, San Miguel de Tucumán)
- Pronóstico de lunes 7 a domingo 13: capturas del sitio del SMN que mandó el dueño el 07/12 a las 8.45.
  - Lun 7: 34°/22°, tormentas tarde y noche (10–40 %). Mar 8: 27°/22°, tormentas (40–70 % a la mañana). Mié 9: 30°/20°. Jue 10: 29°/21°. Vie 11: 27°/22°, nublado. Sáb 12: 29°/21°. Dom 13: 26°/22°.
- El finde que pasó: sáb 5 máx 27° (Quediario) y dom 6 máx 32° (SMN, citado por Examedia y Contexto).
- Los íconos los dibujamos nosotros con los colores de la marca, según el estado del cielo que informa el SMN.

### 03 Política — Corte y reelección de Jaldo
- Viernes 4: la Corte (Rosatti, Rosenkrantz, Lorenzetti) declaró su competencia originaria sobre la demanda contra el art. 90. Demandantes: Cambia Tucumán, PRO, Fuerza Republicana (Creo desistió el 9/11). No decidió el fondo. 10 días hábiles para el informe. Listas: 9/4/2027; elección: 9/5/2027.
- https://www.perfil.com/politica/la-corte-asumio-el-planteo-contra-jaldo-aM6rP8g5ZZUs
- https://www.contextotucuman.com/nota/430320/la-corte-suprema-de-la-nacion-intervendra-en-el-conflicto-por-la-impugnacion-de-la-reeleccion-de-osvaldo-jaldo-en-tucuman.html
- https://www.lagaceta.com.ar/nota/1165925/politica/pj-prepara-defensa-ante-corte-nacional-reeleccion-jaldo-cuales-son-plazos.html
- https://www.lanacion.com.ar/politica/la-corte-suprema-de-justicia-tomo-la-causa-para-decidir-sobre-una-eventual-reeleccion-de-jaldo-en-nid04122026/

### 04 Femicidio de Constanza Navarro (Burruyacu)
- 22 años, Defensa Civil de Burruyacu (brigadista). Atacada al salir del trabajo, con dos compañeros. Sospechoso: su expareja Juan Manuel Ponce; se disparó y está internado. Fiscalía de Homicidios II (Carlos Sale). Despedida: "Hasta siempre, Coti querida".
- **Ojo con la fecha:** Infobae y la primera nota de La Gaceta (publicada el viernes 4 a las 14.24) ubican el crimen el **viernes 4 al mediodía**. Una nota posterior de La Gaceta dice "el miércoles": la tomamos como error. En la placa dice "el viernes".
- https://www.infobae.com/sociedad/policiales/2026/12/04/femicidio-en-tucuman-salio-de-trabajar-su-ex-la-siguio-y-le-disparo-desde-el-interior-de-un-auto/
- https://www.lagaceta.com.ar/nota/1165641/seguridad/femicidio-burruyacu-asesino-ex-pareja-disparo-luego-intento-quitarse-vida.html
- https://www.lagaceta.com.ar/nota/1165727/seguridad/acusado-asesinar-expareja-habria-acosado-constantemente-tras-separacion.html
- Foto de Constanza: aportada por el dueño del proyecto (origen sin verificar por nosotros).

### 05 Policiales
- La Bombilla: Hugo Gerónimo Herrera (39), hallado muerto el dom 6 en calle Italia al 2200; pelea del sáb 5 ~23 h en pasaje Murga y Uruguay; golpe con un palo; aprehendido de 22 años.
  - https://www.lagaceta.com.ar/nota/1165848/seguridad/hallaron-muerto-hombre-39-anos-tras-pelea-barrio-juan-xxiii.html
  - https://www.contextotucuman.com/nota/430448/hallaron-muerto-a-un-hombre-de-39-anos-en-una-casa-de-calle-italia-y-detuvieron-a-sospechoso-de-22-anos.html
- Trancas: joven de 23 apuñalado en la espalda, dom 6 ~6.30, tras una bailanta en el Club Libertad; dos aprehendidos (20 y 22).
  - https://www.lagaceta.com.ar/nota/1165864/seguridad/trancas-joven-23-anos-fue-apunalado-espalda-hay-dos-aprehendidos.html (fuente única)

### 06 Seguridad
- Operativo "Felices Fiestas": +5.000 efectivos; se suman 1.200 policías en formación (Gustavo Vizcarra, secretario de Seguridad).
  - https://www.lv12.com.ar/microcentro/mas-5000-efectivos-resguardaran-el-microcentro-y-los-supermercados-diciembre-n207411
- Encomiendas: casi $21 millones ($15 M + casi $6 M) retirados con identidades falsas; imputados por estafa; banda de al menos cinco.
  - https://www.lagaceta.com.ar/nota/1165887/seguridad/nueva-mejicaneada-roban-encomiendas-millonarias-exponen-vulnerabilidad-correos.html

### 07 Deportes
- Valentina Velárdez: campeona sudamericana U20 de cross country, Asunción, 6 km en 22:27.99.
  - https://www.lagaceta.com.ar/nota/1165863/deportes/tucumana-valentina-velardez-se-consagro-campeona-sudamericana-u20-cross-country-paraguay.html
- Joaquín Cisneros: campeón nacional Seniors, 121/125 en clasificación.
  - https://www.lagaceta.com.ar/nota/1165876/deportes/tucumano-joaquin-cisneros-se-consagro-campeon-nacional-tiro-cerro-ano-inolvidable.html
- Liga Tucumana, cuartos del Clausura; Graneros eliminado.
  - https://www.lagaceta.com.ar/nota/1165902/deportes/asi-seran-cuartos-final-clausura-liga-tucumana.html

### 08 Bolsillo
- Canasta navideña $115.853 (+21 %), espumantes hasta +55 %, budines +42 % (Focus Market).
  - https://www.lagaceta.com.ar/nota/1165929/economia/canasta-navidena-algunos-productos-aumentaron-hasta-55porciento-respecto-ano-pasado.html
- Jubilación mínima con bono y medio aguinaldo: $750.695,05 brutos (+2,17 %).
  - LV12 (nota del clima, arriba) y https://perfil.com/economia/jubilados-de-la-minima-cobraran-750.695-en-diciembre-anses-confirmo-el-aumento-el-bono-y-el-aguinaldo-aeN1r3H9g0CN
- Feriados y servicios: lunes no laborable, martes feriado, colectivos con frecuencia de domingo, martes sin recolección.
  - https://www.enteratenoticias.com.ar/actualidad/fin-de-semana-largo-como-funcionaran-colectivos-residuos-hospitales-y-museos-lunes-7-martes-8/
  - https://quediario.com.ar/2026/12/05/fin-de-semana-largo-en-tucuman-cuando-llegan-las-tormentas-y-que-temperatura-se-espera

### 09 Otras noticias
- Clásico Atlético – San Martín podría volver en enero tras ocho años; la recaudación aparece como motivo → https://www.lagaceta.com.ar/nota/1165832/opinion/clasico-tucumano-vuelve-hinchas-o-boleterias.html (nota de opinión: se presenta como posibilidad, no como confirmado)
- UNT: 4 drones DJI Matrice 4T con cámaras térmicas y visión nocturna, centro de monitoreo con 22 cámaras, 10 pilotos → https://www.lagaceta.com.ar/nota/1165906/sociedad/drones-ia-patrullaran-predios-edificios-unt.html
- Ruta 9: autovía de 14,68 km Termas–límite con Tucumán (Nación y Santiago, 50 y 50); Acceso Sur del lado tucumano desde el 1/12, 2,85 km, más de $40.000 millones → https://www.lagaceta.com.ar/nota/1165706/politica/ruta-9-reactivaran-trabajos-autovia-entre-termas-rio-hondo-limite-tucuman.html

### 10 Agenda
- "Castelli, el rayo": lun 7, 21 h, Teatro Alberdi, $15.000 a $40.000 → https://www.lagaceta.com.ar/nota/1165908/espectaculos/castelli-rayo-llega-al-teatro-alberdi.html
- Mercado Navideño (mar 8, 15 h) y encendido del Paseo de calle Congreso y el árbol del lago → https://tucumanalas7.com.ar/local/la-municipalidad-presento-una-agenda-gratuita-para-el-fin-de-semana-largo/
- Coro de niños del Ente Cultural: vie 11, 21 h, Teatro Orestes Caviglia, $10.000 (2x1) → https://culturadetucuman.entradanet.com/tc-events/
- Eruca Sativa: vie 11, Teatro Puerto Libertad → https://elevenflow.app/recitales-en-tucuman ; la gira por el NOA que incluye Tucumán la confirma https://diariopanorama.com/noticia/573960/eruca-sativa-regresa-madre-ciudades-para-noche-puro-rock . **Fecha y sala en una sola fuente: confirmar antes de publicar.**
- "El Cascanueces": sáb 12 (21 h) y dom 13 (20 h), Teatro San Martín → https://contextotucuman.com/nota/429972/tradicion-navidena-el-ballet-y-la-orquesta-estables-presentan-el-cascanueces-con-un-bailarin-invitado-del-bolshoi-de-brasil.html y cartelera de Cultura de Tucumán.
- Gemínidas: pico la noche del dom 13 a la madrugada del lun 14; 120 a 150 por hora en condiciones ideales → https://www.lagaceta.com.ar/nota/1165850/sociedad/geminidas-superluna-2026-como-ver-doble-espectaculo-cielo-diciembre.html

## Fotos usadas (origen)
| Placa | Foto | Medio |
|---|---|---|
| 01, 04, 10 | Constanza Navarro | aportada por el dueño |
| 01, 03, 10 | Jaldo con micrófono | Perfil (CEDOC) |
| 02 | Paisaje de Tucumán | Cadena 3 |
| 05 | Peritos en calle Italia / cartel MPF | La Gaceta |
| 06 | Policía / encomiendas | LV12 / La Gaceta |
| 07 | Velárdez / Cisneros | La Gaceta |
| 08 | Canasta navideña | La Gaceta |
| 09 | Clásico / centro de monitoreo UNT / firma Ruta 9 | La Gaceta |
| 10 | Castelli / Navidad / Cascanueces / cielo | La Gaceta, Contexto |

**Riesgo (decisión del dueño):** las fotos son de otros medios y se usan sin su permiso y sin crédito. Puede haber reclamos o bajadas de la publicación. Alternativa más segura a futuro: priorizar fotos de prensa oficiales (Gobierno, Municipalidad, MPF) o propias.

## Descartado
- Nota de Diario Panorama sobre un operativo policial: era del feriado del 20/11, no de este finde.
- Paisaje con tormenta de Quediario: parece imagen generada por computadora.
- Foto de Infobae de la víctima con un emoji tapando la cara.
- DT de Atlético (Troglio): una sola fuente y sin fecha clara.
- Policiales que quedaron afuera por espacio (Barrelier, "maestra hot", juicio Rika Álvarez, 8,5 kg de cocaína en Ruta 9, condena por golpear a un hijo, baleado en Juan XXIII): el dueño eligió sumar solo "otras noticias".
