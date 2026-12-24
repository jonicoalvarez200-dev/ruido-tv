D=15.4
ffmpeg -v error -y -i v/l.wav -af "highpass=f=75,loudnorm=I=-15:TP=-2,aresample=48000" -ac 2 v/ln.wav
ffmpeg -v error -y -i v/ln.wav -i src/musica.mp3 -filter_complex "[0]adelay=300:all=1,apad=whole_dur=$D,asplit[v][k];[1]aresample=48000,aformat=channel_layouts=stereo,atrim=0:$D,loudnorm=I=-21:TP=-3,aresample=48000,volume=-3dB,afade=t=in:d=0.3,afade=t=out:st=12.9:d=2.4[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=450[q];[v][q]amix=2:normalize=0:duration=longest,atrim=0:$D,volume=1dB,alimiter=limit=0.84:level=0[o]" -map "[o]" -ar 48000 mix.wav
ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"
