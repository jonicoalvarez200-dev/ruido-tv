date; seq 0 15 | xargs -P4 -I{} node render2.js r2 r {} 16
for i in $(seq 0 15); do echo "file 'r2_$i.mp4'"; done > out/r2.txt
ffmpeg -v error -y -i voz/ruido2.wav -ss 0 -t 86 -i music/Echoes_of_Time_v2.mp3 -filter_complex "[0]aresample=48000,highpass=f=75,loudnorm=I=-15:TP=-2,aresample=48000,apad=whole_dur=86,aformat=channel_layouts=stereo,asplit[v][k];[1]loudnorm=I=-22:TP=-3,aresample=48000,volume=-3dB,afade=t=in:d=0.6,afade=t=out:st=83:d=3[m];[m][k]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=500[d];[v][d]amix=2:normalize=0:duration=longest,atrim=0:86,volume=1.3dB,alimiter=limit=0.84:level=0[o]" -map "[o]" -ar 48000 out/r2.wav
ffmpeg -v error -y -f concat -i out/r2.txt -i out/r2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart out/calor-extremo-RUIDO-TV-v2.mp4
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of csv out/calor-extremo-RUIDO-TV-v2.mp4; ls -la out/*v2.mp4
ffmpeg -hide_banner -i out/calor-extremo-RUIDO-TV-v2.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"
ffmpeg -v error -y -i out/calor-extremo-RUIDO-TV-v2.mp4 -vf "fps=1/2,scale=150:-1,tile=11x4" -frames:v 1 out/hoja_r2.png; date
