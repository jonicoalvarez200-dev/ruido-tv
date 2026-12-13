# Clip "La ardillita" — Sábado de Glorias (v2, BORRADOR sin publicar)

**Origen:** `La ardillita.mp4` del Google Drive (grabación del vivo con el marco v2, 1:41).
**Resultado:** `ruido-tv_la-ardillita_vertical_v2.mp4` — vertical 1080x1920, 1:21, para Reels, TikTok y Shorts.
El MP4 no se sube al repositorio (es pesado y el repo es público): guardarlo en el Drive.

## Qué tiene
- **Gancho fijo arriba:** "¿DE DÓNDE SALIÓ “LA ARDILLITA”?" — se lee en el primer segundo, sin sonido.
- **Subtítulos grandes palabra por palabra** (la palabra que se dice se pinta en lima). La mayoría mira sin audio.
- **Recorte a 1:12:** la historia completa (Enrique Delgado y Los Destellos → cumbia peruana/chicha → la versión con arpa de Hugo Blanco) y el cierre "Señoras y señores, Hugo Blanco y la ardillita". Se sacó la parte más repetitiva del medio (seg. 64 a 90 del original).
- **"Golpe" de zoom** en cada corte para darle ritmo.
- **Zócalo** Charly Moreno + "SÁBADOS DE 14 A 18 HS · Música del recuerdo · LV7 Radio Tucumán".
- **Placa final animada (12 s, MUDA):** "AHORA SUENA · LA ARDILLITA · HUGO BLANCO" con un ecualizador que se mueve, más Sábado de Glorias, SÁBADOS DE 14 A 18 HS, "Hacemos ruido."
  Arranca en el segundo **1:09**. Está muda a propósito: **la canción se agrega desde la app** (botón "Música" de Instagram / "Sonidos" de TikTok), que tiene licencia y no genera reclamos. No pegar la grabación de Hugo Blanco dentro del video.
- Abajo queda espacio libre para los botones y el texto de TikTok/Instagram.
- **Solo la voz de Charly**, sin la canción: no hay riesgo de reclamo por derechos de autor.

## Texto sugerido para la publicación
> ¿Sabías de dónde salió "La ardillita"? 🐿️ Charly Moreno te cuenta cómo un tema de la cumbia peruana llegó al arpa de Hugo Blanco.
> 📻 Sábado de Glorias · Música del recuerdo
> 🕑 Sábados de 14 a 18 HS por RUIDO TV y LV7 Radio Tucumán
> #SabadoDeGlorias #RuidoTV #HugoBlanco #LaArdillita #MusicaDelRecuerdo #CumbiaPeruana #Tucuman #LV7

## Cómo regenerarlo
```
python3 armar_clip.py "La ardillita.mp4" transcripcion.json salida/   # sale con nombre _v1: renombrar
```
`transcripcion.json` se sacó automáticamente (faster-whisper); el script corrige "destellos" → "Destellos" y "a agrupación" → "agrupación".
