// Exporta los carruseles a PNG 1080x1350. Uso: node redes/carruseles/2026-12-08/exportar.js
const { chromium } = require('playwright'); const path = require('path'); const { pathToFileURL } = require('url');
const carr = [['noticias', 8], ['efemerides', 8]];
(async () => {
  const b = await chromium.launch();
  for (const [c, total] of carr) for (let s = 1; s <= total; s++) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
    const u = pathToFileURL(path.join(__dirname, 'carruseles.html')); u.search = `?c=${c}&s=${s}`;
    await p.goto(u.href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(__dirname, c, `${c}-${String(s).padStart(2, '0')}.png`) }); await p.close();
  }
  await b.close(); console.log('listo');
})();
