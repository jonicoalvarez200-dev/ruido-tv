const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/site/foto2.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'../bomberos-yerba-buena-felices-fiestas-instagram-v2.jpg',type:'jpeg',quality:95});await b.close()})()
