const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [h,o,t] of [['overlay.html','overlay.png',true],['outro.html','outro.png',false]]){
await p.goto('file://'+process.cwd()+'/'+h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:o,omitBackground:t});}
await b.close();})();
