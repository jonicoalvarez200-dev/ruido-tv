// Exporta la portada de Facebook a PNG. Uso: node marca/05-redes-sociales/v1/facebook/exportar.js
const { chromium } = require('playwright'); const path = require('path'); const { pathToFileURL } = require('url');
(async () => {
  const b = await chromium.launch();
  for (const [q, nombre] of [['', 'portada-facebook-1640x924.png'], ['?guia=1', 'portada-facebook-GUIA-zona-segura.png']]) {
    const p = await b.newPage({ viewport: { width: 1640, height: 924 } });
    const u = pathToFileURL(path.join(__dirname, 'facebook.html')); u.search = q;
    await p.goto(u.href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(__dirname, nombre) }); await p.close(); console.log('  ', nombre);
  }
  await b.close();
})();
