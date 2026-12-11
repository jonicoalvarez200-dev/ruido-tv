#!/bin/bash
# Una sola cámara: render3.sh palabras.json video.mp4 inicio_audio fin_audio desfase "RESALTADOS" salida
set -e
cd "${TRABAJO:-.}"
P=$(cd "$(dirname "$0")" && pwd)
LAYOUT=single python3 -I $P/armar_placa_y_subtitulos.py $1 x $7 "$6"
D=$(python3 -c "print($4-$3)"); VS=$(python3 -c "print($3+$5)")
ffmpeg -nostdin -v error -y -ss $VS -t $D -i $2 -ss $3 -t $D -i $2 -i $7_placa.png -filter_complex "\
[0:v]crop=1248:702:606:142,split[a][b];\
[a]scale=-2:1608,crop=1080:1608,boxblur=30:2,eq=brightness=-0.25[bgc];\
[b]scale=-2:1000,crop=1080:1000:(iw-1080)*${FGX:-0.55}:0[fg];\
color=c=0x0A0A0A:s=1080x1920:r=30[bg];[bg][bgc]overlay=0:160:shortest=1[t1];[t1][fg]overlay=0:300[t2];[t2][2:v]overlay=0:0,\
drawbox=x=0:y=298:w=1080:h=4:color=0xD7FF1F:t=fill,drawbox=x=0:y=1300:w=1080:h=4:color=0xD7FF1F:t=fill,\
ass=$7.ass:fontsdir=$(cd "$P/../../.." && pwd)/assets/fuentes,format=yuv420p[v];[1:a]loudnorm=I=-14:TP=-1.5,afade=t=in:d=0.15,afade=t=out:st=$(python3 -c "print($D-0.4)"):d=0.4[au]" \
-map "[v]" -map "[au]" -t $D -c:v libx264 -preset medium -crf 20 -r 30 -c:a aac -b:a 160k -ar 48000 -movflags +faststart $7.mp4
echo "ok $7"
