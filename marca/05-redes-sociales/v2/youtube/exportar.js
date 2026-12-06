// Exporta la portada de YouTube v2. Uso: node marca/05-redes-sociales/v2/youtube/exportar.js
const { chromium } = require('playwright'); const path = require('path'); const { pathToFileURL } = require('url');
(async () => {
  const b = await chromium.launch();
  for (const [q, nombre] of [['', 'portada-youtube-2560x1440.png'], ['?guia=1', 'portada-youtube-GUIA-zona-segura.png']]) {
    const p = await b.newPage({ viewport: { width: 2560, height: 1440 } });
    const u = pathToFileURL(path.join(__dirname, 'youtube.html')); u.search = q;
    await p.goto(u.href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(__dirname, nombre) }); await p.close(); console.log('  ', nombre);
  }
  await b.close();
})();
