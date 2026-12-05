// Exporta las piezas de Kick a PNG en su medida exacta. Uso: node marca/05-redes-sociales/v1/kick/exportar.js
const { chromium } = require('playwright'); const path = require('path'); const { pathToFileURL } = require('url');
const piezas = [['banner-en-linea', 1200, 134], ['banner-fuera-de-linea', 1200, 675], ['avatar', 1080, 1080]];
(async () => {
  const b = await chromium.launch();
  for (const [n, w, h] of piezas) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    const u = pathToFileURL(path.join(__dirname, 'kick.html')); u.search = '?pieza=' + n;
    await p.goto(u.href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(__dirname, `kick-${n}-${w}x${h}.png`) }); await p.close(); console.log('  ', n);
  }
  await b.close();
})();
