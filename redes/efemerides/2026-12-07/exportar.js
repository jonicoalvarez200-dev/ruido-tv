// Exporta las 5 placas a PNG 1080x1350. Uso: node redes/efemerides/2026-12-07/exportar.js
const { chromium } = require('playwright'); const path = require('path'); const { pathToFileURL } = require('url');
(async () => {
  const b = await chromium.launch();
  for (let i = 1; i <= 5; i++) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
    const u = pathToFileURL(path.join(__dirname, 'carrusel.html')); u.search = '?placa=' + i;
    await p.goto(u.href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(__dirname, `placa-${i}.png`) }); await p.close(); console.log('  placa', i);
  }
  await b.close();
})();
