const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1100}});
for(const f of fs.readdirSync(process.argv[2]).filter(f=>f.endsWith('.svg'))){const s=fs.readFileSync(path.join(process.argv[2],f),'utf8');
await p.setContent(`<html><body style="margin:0;background:transparent">${s}</body></html>`);
await p.screenshot({path:path.join(process.argv[2],f.replace('.svg','.png')),omitBackground:true,clip:{x:0,y:0,width:1080,height:1100}});}
await b.close();})();
