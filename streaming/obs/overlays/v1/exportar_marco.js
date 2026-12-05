// Exporta el marco a PNG (fondo transparente en el hueco de la cámara) y una versión GUÍA con las zonas marcadas.
// Uso: node streaming/obs/overlays/v1/exportar_marco.js
const { chromium } = require('playwright'); const path = require('path'); const { pathToFileURL } = require('url');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const [hash, out] of [['', 'marco-sabado-de-glorias-1920x1080.png'], ['?guia', 'marco-GUIA-zonas.png']]) {
    const u = pathToFileURL(path.join(__dirname, 'marco-sabado-de-glorias.html')); u.search = hash; await p.goto(u.href);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(__dirname, out), omitBackground: true }); console.log('  ', out);
  }
  await b.close();
})();
