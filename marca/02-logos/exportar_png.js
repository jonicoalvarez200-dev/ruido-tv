// Convierte a PNG todos los SVG de la versión indicada (por defecto v1).
// Uso: node marca/02-logos/exportar_png.js [v1]
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const raiz = path.resolve(__dirname, '..', '..');
const version = process.argv[2] || 'v1';
const carpetas = ['marca/02-logos', 'marca/03-paleta-y-tipografias', 'marca/05-redes-sociales', 'marca/08-graficos-obs']
  .map(c => path.join(raiz, c, version)).filter(fs.existsSync);
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const dir of carpetas) for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.svg'))) {
    const svg = fs.readFileSync(path.join(dir, f), 'utf8');
    const w = +svg.match(/width="(\d+)/)[1], h = +svg.match(/height="(\d+)/)[1];
    await page.setViewportSize({ width: w, height: h });
    await page.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
    await page.screenshot({ path: path.join(dir, f.replace('.svg', '.png')), omitBackground: true, clip: { x: 0, y: 0, width: w, height: h } });
    console.log('  ', path.relative(raiz, path.join(dir, f.replace('.svg', '.png'))));
  }
  await browser.close();
})();
