#!/bin/bash
# uso: render2.sh palabras.json video.mp4 inicio_audio fin_audio desfase "RESALTADOS" salida
# desfase: segundos que la voz va ADELANTADA respecto de la imagen
set -e
P=$(cd "$(dirname "$0")" && pwd)
cd "${TRABAJO:-.}"
python3 -I $P/armar_placa_y_subtitulos.py $1 x $7 "$6"
D=$(python3 -c "print($4-$3)"); VS=$(python3 -c "print($3+$5)")
ffmpeg -nostdin -v error -y -ss $VS -t $D -i $2 -ss $3 -t $D -i $2 -i $7_placa.png -filter_complex "\
[0:v]split[a][b];[a]crop=720:536:494:270,scale=1080:804[top];[b]crop=720:536:1448:270,scale=1080:804[bot];\
color=c=0x0A0A0A:s=1080x1920:r=30[bg];[bg][top]overlay=0:160:shortest=1[t1];[t1][bot]overlay=0:964[t2];[t2][2:v]overlay=0:0,\
ass=$7.ass:fontsdir=$(cd "$P/../../.." && pwd)/assets/fuentes,format=yuv420p[v];[1:a]loudnorm=I=-14:TP=-1.5,afade=t=in:d=0.15,afade=t=out:st=$(python3 -c "print($D-0.4)"):d=0.4[au]" \
-map "[v]" -map "[au]" -t $D -c:v libx264 -preset medium -crf 20 -r 30 -c:a aac -b:a 160k -ar 48000 -movflags +faststart $7.mp4
echo "ok $7"
