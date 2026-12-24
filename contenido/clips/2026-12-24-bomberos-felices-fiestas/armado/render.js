const {chromium}=require('playwright'),{spawn}=require('child_process');const [,,mode,...r]=process.argv,D=15.4,FPS=30;
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('E',e.message));
await p.goto('http://127.0.0.1:8123/index.html');await p.waitForFunction('document.title!=""');if(await p.title()!='ok'){console.log(await p.title());process.exit(1)}
if(mode=='prev')for(const t of r){await p.evaluate(x=>frame(x),+t);await p.screenshot({path:`prev3/${t.padStart(5,'0')}.jpg`,type:'jpeg',quality:80})}
else{const [i,n]=r.map(Number),N=Math.round(D*FPS),a=Math.floor(N*i/n),z=Math.floor(N*(i+1)/n),f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-c:v','libx264','-preset','veryfast','-threads','1','-crf','18','-pix_fmt','yuv420p',`out/${i}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let k=a;k<z;k++){await p.evaluate(x=>frame(x),k/FPS);const s=await p.screenshot({type:'jpeg',quality:94});if(!f.stdin.write(s))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}
await br.close()})()
