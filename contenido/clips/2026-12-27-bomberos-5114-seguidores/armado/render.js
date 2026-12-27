// node render.js prev 0.5 3 ...  |  node render.js todo salida.mp4 musica.wav [parte total]
const {chromium}=require('playwright'),{spawn}=require('child_process'),path=require('path');const [,,mode,...r]=process.argv,D=12,FPS=30;
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('E',e.message));
await p.goto('file://'+path.join(__dirname,'index.html'));await p.waitForFunction('document.title=="ok"');
if(mode=='prev')for(const t of r.slice(1)){await p.evaluate(t=>frame(t),+t);await p.screenshot({path:`${r[0]}/p${t.padStart(5,'0')}.jpg`,type:'jpeg'})}
else{const i=+(r[2]||0),n=+(r[3]||1),A=Math.round(D*FPS*i/n),B=Math.round(D*FPS*(i+1)/n);const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-',...(n>1?[]:['-i',r[1]]),'-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-t',D,'-movflags','+faststart',r[0]],{stdio:['pipe','inherit','inherit']});
for(let k=A;k<B;k++){await p.evaluate(t=>frame(t),k/FPS);const s=await p.screenshot({type:'jpeg',quality:96});if(!f.stdin.write(s))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}
await b.close()})()
