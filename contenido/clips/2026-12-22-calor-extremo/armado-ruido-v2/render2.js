const {chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs');
const [,,b,mode,...r]=process.argv;const D={ruido:104,bomberos:108,r2:86}[b],FPS=25;
(async()=>{const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('E',e.message));
await p.goto(`http://127.0.0.1:8123/${b=='r2'?'r2':'index'}.html?b=${b}&d=${D}`);await p.waitForFunction('document.title!=""');const ti=await p.title();if(ti!='ok'){console.log(ti);process.exit(1)}
if(mode=='prev'){for(const t of r){await p.evaluate(x=>frame(x),+t);await p.screenshot({path:`prev/f_${b}_${t.padStart(6,'0')}.jpg`,type:'jpeg',quality:80})}}
else{const [i,n]=r.map(Number),N=D*FPS,a=Math.floor(N*i/n),z=Math.floor(N*(i+1)/n);const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-c:v','libx264','-preset','veryfast','-threads','1','-crf','19','-pix_fmt','yuv420p',`out/${b}_${i}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let k=a;k<z;k++){await p.evaluate(x=>frame(x),k/FPS);const s=await p.screenshot({type:'jpeg',quality:93});if(!f.stdin.write(s))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}
await br.close()})()
