#!/usr/bin/env bash
# Video "Fe de erratas" (Sábado de Glorias, 12/12/2026).
# Uso: PIIIP="149.1-149.75 306.2-306.95" TRAMOS="147.5-152.5 286-312 455.3-513" RECORTE="836:476:222:92" bash generar.sh <entrada> <salida.mp4>
# Todos los sonidos (rebobinado, golpe) se generan acá mismo: sin música con derechos.
set -euo pipefail
IN="$1"; OUT="$2"
REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
F_TIT="$REPO/assets/fuentes/ArchivoBlack-Regular.ttf"
F_TXT="$REPO/assets/fuentes/Inter-ExtraBold.ttf"
LOGO="$REPO/marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.png"
LIMA="0xD7FF1F"; NEGRO="0x0A0A0A"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
W=1080; H=1920; FPS=30
ENC="-c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -r $FPS -c:a aac -b:a 160k -ar 48000 -ac 2"

# --- Sonido de rebobinado (cinta VHS) ---
rebobinado() { # $1 = duración
  ffmpeg -v error -y \
    -f lavfi -i "aevalsrc='0.25*sin(2*PI*(300*t+900*t*t))*(0.6+0.4*sin(2*PI*31*t))':s=48000:d=$1" \
    -f lavfi -i "anoisesrc=d=$1:c=pink:a=0.35:r=48000" \
    -filter_complex "[1]highpass=f=1500,lowpass=f=7000,tremolo=f=22:d=0.8[n];[0][n]amix=inputs=2:normalize=0,afade=t=in:d=0.05,afade=t=out:st=$(awk "BEGIN{print $1-0.15}"):d=0.15,aformat=channel_layouts=stereo" "$2"
}

# 1) INTRO: FE DE ERRATAS (2.4 s)
rebobinado 2.4 "$T/a_intro.wav"
ffmpeg -v error -y -f lavfi -i "color=c=$NEGRO:s=${W}x${H}:r=$FPS:d=2.4" -i "$T/a_intro.wav" \
  -vf "drawtext=fontfile=$F_TXT:text='<<  REBOBINANDO':fontcolor=white:fontsize=48:x=70:y=110:enable='lt(mod(t,0.6),0.4)',
       drawtext=fontfile=$F_TIT:text='FE DE':fontcolor=white:fontsize=120:x=(w-tw)/2:y=h/2-260,
       drawtext=fontfile=$F_TIT:text='ERRATAS':fontcolor=$LIMA:fontsize=190:x=(w-tw)/2+6*sin(t*40):y=h/2-90,
       noise=alls=35:allf=t,rgbashift=rh=8:bh=-8,
       drawbox=y='mod(t*900,ih)':w=iw:h=14:color=white@0.25:t=fill" \
  -shortest $ENC "$T/1.mp4"

# 2) CLIP: los tramos elegidos, recortando la cámara del marco del vivo (grabación 1280x720)
# TRAMOS="inicio-fin inicio-fin ..." en segundos; RECORTE = cámara dentro del marco (ancho:alto:x:y)
TRAMOS="${TRAMOS:-0-9999}"; PIIIP="${PIIIP:-}"; RECORTE="${RECORTE:-iw:ih:0:0}"
rebobinado 0.5 "$T/a_rew_corto.wav"
rebobinado 1.0 "$T/a_rew.wav"
glitch() { # $1 = video de entrada, $2 = duración final, $3 = audio, $4 = salida  (últimos segundos al revés, a 3x)
  local D; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
  local ST; ST=$(awk "BEGIN{d=$D-$2*3; print (d>0?d:0)}")
  ffmpeg -v error -y -ss "$ST" -i "$1" -i "$3" -filter_complex "
    [0:v]reverse,setpts=PTS/3,noise=alls=40:allf=t,rgbashift=rh=12:bh=-12,eq=saturation=0.6,
    drawbox=y='mod(t*1800,ih)':w=iw:h=24:color=white@0.3:t=fill,
    drawtext=fontfile=$F_TIT:text='<<':fontcolor=white:fontsize=140:x=70:y=h-420,fps=$FPS[v]" \
    -map "[v]" -map 1:a -t "$2" $ENC "$4"
}
N=0; LISTA_CLIP=""
for tramo in $TRAMOS; do
  N=$((N+1)); A=${tramo%-*}; B=${tramo#*-}
  # Arma el "piiip" de este tramo (tiempos relativos al inicio del tramo)
  COND="0"
  for p in $PIIIP; do
    PA=${p%-*}; PB=${p#*-}
    COND="$COND+between(t,$(awk "BEGIN{print $PA-$A}"),$(awk "BEGIN{print $PB-$A}"))"
  done
  ffmpeg -v error -y -ss "$A" -to "$B" -i "$IN" -f lavfi -i "aevalsrc='0.35*sin(2*PI*1000*t)*gt($COND,0)':s=48000" -filter_complex "
    [0:a]volume=0:enable='gt($COND,0)',aformat=channel_layouts=stereo,aresample=48000[voz];
    [1:a]aformat=channel_layouts=stereo[pi];
    [voz][pi]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5,aresample=48000[a];
    [0:v]crop=$RECORTE,split[c1][c2];
    [c1]scale=$W:$H:force_original_aspect_ratio=increase,crop=$W:$H,boxblur=30:2,eq=brightness=-0.3[fondo];
    [c2]scale=$W:-2[frente];
    [fondo][frente]overlay=(W-w)/2:(H-h)/2,
    drawbox=x=70:y=150:w=360:h=90:color=$LIMA:t=fill,
    drawtext=fontfile=$F_TIT:text='BLOOPER':fontcolor=$NEGRO:fontsize=58:x=90:y=163,
    drawtext=fontfile=$F_TIT:text='NICO, RETADA':fontcolor=white:fontsize=92:x=70:y=270:borderw=4:bordercolor=$NEGRO,
    drawtext=fontfile=$F_TXT:text='SÁBADO DE GLORIAS · 12/12':fontcolor=white:fontsize=40:x=70:y=390,
    drawtext=fontfile=$F_TIT:text='CHARLY MORENO':fontcolor=white:fontsize=54:x=70:y=1330,
    drawtext=fontfile=$F_TXT:text='Conducción':fontcolor=$LIMA:fontsize=40:x=70:y=1400[v0];
    movie=$LOGO,scale=360:-1[logo];[v0][logo]overlay=(W-w)/2:H-h-150,fps=$FPS[v]" \
    -map "[v]" -map "[a]" $ENC "$T/2_$N.mp4"
  [ -n "$LISTA_CLIP" ] && LISTA_CLIP="$LISTA_CLIP $T/g_$((N-1)).mp4"
  LISTA_CLIP="$LISTA_CLIP $T/2_$N.mp4"
  glitch "$T/2_$N.mp4" 0.5 "$T/a_rew_corto.wav" "$T/g_$N.mp4"
done

# 3) REBOBINADO final: últimos 3 s del último tramo, al revés y a 3x
glitch "$T/2_$N.mp4" 1.0 "$T/a_rew.wav" "$T/3.mp4"

# 4) CIERRE: fe de erratas + logo (10 s)
ffmpeg -v error -y -f lavfi -i "aevalsrc='0.6*sin(2*PI*55*t)*exp(-4*t)':s=48000:d=10" -af "adelay=5600|5600,aformat=channel_layouts=stereo,atrim=0:10" "$T/a_fin.wav"
ffmpeg -v error -y -f lavfi -i "color=c=$NEGRO:s=${W}x${H}:r=$FPS:d=10" -i "$T/a_fin.wav" -i "$LOGO" -filter_complex "
  [2]scale=700:-1[logo];
  [0]drawbox=x=(iw-700)/2:y=200:w=700:h=110:color=$LIMA:t=fill,
  drawtext=fontfile=$F_TIT:text='FE DE ERRATAS':fontcolor=$NEGRO:fontsize=72:x=(w-tw)/2:y=220,
  drawtext=fontfile=$F_TIT:text='PERDÓN, CHARLY':fontcolor=white:fontsize=66:x=(w-tw)/2:y=390:enable='gte(t,0.4)',
  drawtext=fontfile=$F_TIT:text='LOS DOS TENÍAN RAZÓN':fontcolor=white:fontsize=66:x=(w-tw)/2:y=470:enable='gte(t,0.9)',
  drawtext=fontfile=$F_TXT:text='En Kick, por los próximos 55 días,':fontcolor=white:fontsize=50:x=(w-tw)/2:y=620:enable='gte(t,1.8)',
  drawtext=fontfile=$F_TXT:text='el canal va a figurar como':fontcolor=white:fontsize=50:x=(w-tw)/2:y=690:enable='gte(t,1.8)',
  drawtext=fontfile=$F_TIT:text='RADIO TV':fontcolor=white@0.6:fontsize=120:x=(w-tw)/2:y=780:enable='gte(t,2.6)',
  drawtext=fontfile=$F_TXT:text='pero somos':fontcolor=white:fontsize=60:x=(w-tw)/2:y=980:enable='gte(t,4.6)'[t];
  [t][logo]overlay=(W-w)/2:1070:enable='gte(t,5.6)',
  drawtext=fontfile=$F_TIT:text='¡VOLVIMOS CON CHARLY!':fontcolor=white:fontsize=64:x=(w-tw)/2:y=1500:enable='gte(t,6.8)',
  drawtext=fontfile=$F_TIT:text='¡VOLVIMOS HACIENDO RUIDO!':fontcolor=$LIMA:fontsize=60:x=(w-tw)/2:y=1600:enable='gte(t,7.6)',
  fade=t=out:st=9.6:d=0.4[v]" -map "[v]" -map 1:a -t 10 $ENC "$T/4.mp4"

# Unir todo
printf "file '%s'\n" "$T/1.mp4" $LISTA_CLIP "$T/3.mp4" "$T/4.mp4" > "$T/lista.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$T/lista.txt" -c copy -movflags +faststart "$OUT"
echo "Listo: $OUT"
