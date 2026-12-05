# Plan técnico OBS — Sábado de Glorias (v1, propuesta)

Fecha: 2026-12-05 · Estado: **aprobado el esquema general; NADA de esto está probado todavía en la PC.** Se marca ✅ cuando se pruebe.

## 1. Idea general
Una sola transmisión desde OBS que sale a varias plataformas a la vez, **con un sonido distinto según la plataforma**:

| Destino | Sonido | Pista de audio de OBS |
|---|---|---|
| Kick y Twitch | Programa completo, con música | Pista 1 "COMPLETO" |
| YouTube y Facebook | Charla y fondo libre, **sin música con derechos** | Pista 2 "SEGURO" |
| Grabación local (PC) | Las dos pistas por separado | Pistas 1 y 2 |

Herramienta: complemento gratuito **Multiple RTMP Outputs** (obs-multi-rtmp) para OBS. Permite agregar destinos extra y elegir qué pista de audio usa cada uno. ⚠️ Hay que verificarlo al instalarlo, con la versión de OBS que tengas.

## 2. Pregunta clave antes de armar todo: ¿cómo llega el audio de LV7?
Todo depende de esto:

**Caso 1: la voz y la música llegan por separado** (por ejemplo, dos salidas de la consola de LV7, o la música sale de una PC nuestra).
- Fácil: la música va solo a la pista 1 y los micrófonos a las dos pistas.
- YouTube nunca recibe la música, sin que nadie tenga que tocar nada.

**Caso 2: llega todo mezclado** (una sola señal de aire de LV7, con voz y música juntas).
- Solo se puede separar a mano. Se carga dos veces la misma entrada de audio: una en la pista 1 y otra en la pista 2.
- A la copia de la pista 2 se le pone un **atajo de teclado para silenciarla**. Cuando arranca un tema, el operador la silencia y aparecen la placa "🎵 Está sonando" y el fondo libre. Cuando el tema termina, la vuelve a activar.
- Requiere una persona atenta todo el programa. ⚠️ Hay que probar que Windows deje usar la misma entrada dos veces.

**→ Hay que preguntarle al técnico de LV7 si puede darnos la voz por un lado y la música por otro.**

## 3. Configuración sugerida para tu PC (Ryzen 7 8700G + Radeon 780M)
- Codificador de video: **AMD AMF H.264** (usa la parte de video del procesador y deja libre al resto).
- Resolución: **1920x1080 a 30 cuadros**. Bitrate de video: **6000 kbps CBR**. Intervalo de fotogramas clave: **2 s**.
- Esa misma configuración sirve para YouTube, Kick, Twitch y Facebook, así que se puede usar **un solo codificador de video para todos**. Solo cambia el audio, que casi no consume. Así la PC no se sobrecarga.
- Audio: 160 kbps AAC, 48 kHz.
- Grabación local: en la misma PC, formato **MKV** (si se corta la luz, el archivo no se pierde) con las pistas 1 y 2. Después se pasa a MP4 y se sube a Google Drive, no a este repositorio.

### Internet: lo que más hay que medir
Cada plataforma recibe su propia copia del video. Con 4 destinos a 6000 kbps hacen falta **unos 25 Mbps de subida estables**, más margen: ideal **35 Mbps o más**.
- Hacé un test de velocidad (fast.com o speedtest.net) mirando la **subida**, no la bajada, y pasame el número.
- Si no alcanza: arrancar con menos destinos (por ejemplo Kick + YouTube) o bajar a 720p a 4500 kbps.
- Usar **cable de red**, no WiFi.

## 4. Escenas de OBS (con una cámara)
| Escena | Qué se ve | Cuándo |
|---|---|---|
| 1. Espera | Fondo de marca + cuenta regresiva + "Empieza 14:00" | 10 min antes |
| 2. Estudio | Cámara + zócalo de Carlos + isotipo | Mientras se habla |
| 3. Está sonando | Cámara (o foto/placa) + placa "🎵 Está sonando: [tema] — completo en LV7" | Mientras suena un tema |
| 4. Tanda | Placas de anunciantes (cuando haya; nada inventado) | Cortes |
| 5. Problemas técnicos | Placa "Volvemos enseguida" | Si se cae algo |
| 6. Cierre | Logo + "Próximo sábado 14 h" + redes | Al final |

Las placas se arman con la identidad de RUIDO TV (`marca/`) cuando se aprueben los logos v1.

## 5. Para bajar riesgos con la música (Kick y Twitch)
- **Twitch:** no guardar los vivos en el canal (o guardarlos sin la pista de música) y no hacer clips de los momentos con temas. Los reclamos suelen llegar después, sobre las grabaciones.
- **Kick:** hoy es más permisivo, pero sus reglas igual lo prohíben. Puede cambiar.
- **Clips para redes:** cortarlos de la **pista 2** (sin música). Si hace falta música, sumarla desde la biblioteca de la app (Instagram, TikTok, YouTube Shorts).

## 6. Pendientes para poder probar
- [ ] Saber cómo llega el audio de LV7 (caso 1 o 2)
- [ ] Saber dónde va la cámara: ¿en el estudio de LV7 o en otro lugar?
- [ ] Test de velocidad de subida
- [ ] Versión de OBS instalada
- [ ] Instalar y probar Multiple RTMP Outputs
- [ ] Transmisión de prueba privada (YouTube "no listado") de 30 minutos, mirando la carga de la PC y los cuadros perdidos
