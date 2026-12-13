set -e
P=camilo.mp4; T=in.mp4
ffmpeg -y -v error -i $P -i $T -filter_complex "
[0:v]trim=64.8:103.6,setpts=PTS-STARTPTS,fps=30,format=yuv420p[va];
[0:a]atrim=64.8:103.6,asetpts=PTS-STARTPTS,aresample=48000,afade=t=out:st=38.55:d=0.25[aa];
[0:v]trim=134.5:346.0,setpts=PTS-STARTPTS,fps=30,format=yuv420p[vb];
[0:a]atrim=134.5:346.0,asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.4,afade=t=out:st=211.2:d=0.3[ab];
[0:v]trim=start=200:duration=0.04,setpts=PTS-STARTPTS,fps=30,loop=loop=-1:size=1,trim=duration=20,format=yuv420p[bg];
[1:v]trim=12.2:32.2,setpts=PTS-STARTPTS,fps=30,crop=576:550:0:190,split[c1][c2];
[c2]scale=714:403:force_original_aspect_ratio=increase,crop=714:403,boxblur=20:2,eq=brightness=-0.15[cb];
[c1]scale=-2:403[cf];
[cb][cf]overlay=(W-w)/2:0[win];
[bg][win]overlay=189:80,format=yuv420p,fade=t=in:d=0.4,fade=t=out:st=19:d=1[vc];
[1:a]atrim=12.2:32.2,asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.3,afade=t=out:st=18.5:d=1.5[ac];
[aa]loudnorm=I=-14:TP=-1.5[aan];[ab]loudnorm=I=-14:TP=-1.5[abn];[ac]loudnorm=I=-14:TP=-1.5[acn];
[aan]aresample=48000[a1];[abn]aresample=48000[a2];[acn]aresample=48000[a3];
[va][a1][vb][a2][vc][a3]concat=n=3:v=1:a=1[v][a];
[v]scale=1920:1080:flags=lanczos,setsar=1[vo]
" -map "[vo]" -map "[a]" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 -movflags +faststart out.mp4
