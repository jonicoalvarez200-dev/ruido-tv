U=$(echo /root/.claude/uploads/*/)
VF="highpass=f=90,afftdn=nr=10:nf=-32"
cut(){ ffmpeg -v error -y -ss $3 -t $4 -i "$2" -vn -af "$VF,loudnorm=I=-15:TP=-2,aresample=48000,afade=t=in:d=0.04,afade=t=out:st=$(python3 -c "print($4-.08)"):d=0.08" -ac 2 v/$1.wav; }
cut a $U/20189295* 2.1 3.1; cut c1 $U/853dcc19* 1.8 5.55; cut c2 $U/853dcc19* 7.75 1.3; cut d $U/c8896f2f* 1.15 6.95
for i in l1 l2; do ffmpeg -v error -y -i v/$i.wav -af "highpass=f=75,loudnorm=I=-15:TP=-2,aresample=48000" -ac 2 v/${i}n.wav; done
D=37.2
ffmpeg -v error -y -i v/a.wav -i v/l1n.wav -i v/c1.wav -i v/c2.wav -i v/d.wav -i v/l2n.wav -i src/musica.mp3 -filter_complex "[0]adelay=0:all=1[a];[1]adelay=3200:all=1[b];[2]adelay=9400:all=1[c];[3]adelay=14950:all=1[d];[4]adelay=16250:all=1[e];[5]adelay=23350:all=1[f];[a][b][c][d][e][f]amix=6:normalize=0:duration=longest,apad=whole_dur=$D,asplit[v][k];[6]aresample=48000,aformat=channel_layouts=stereo,atrim=0:$D,loudnorm=I=-23:TP=-3,aresample=48000,volume=-4dB,afade=t=in:d=0.4,afade=t=out:st=34.4:d=2.8[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=450[q];[v][q]amix=2:normalize=0:duration=longest,atrim=0:$D,volume=1dB,alimiter=limit=0.84:level=0[o]" -map "[o]" -ar 48000 mix.wav
ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"
