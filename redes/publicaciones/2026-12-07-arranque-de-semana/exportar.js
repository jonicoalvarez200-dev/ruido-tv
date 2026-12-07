// Exporta cada placa del carrusel (.placa) a PNG 1080x1350 (formato 4:5 de Instagram).
// Uso: node redes/publicaciones/2026-12-07-arranque-de-semana/exportar.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const dir = __dirname;
  const salida = path.join(dir, 'png');
  fs.mkdirSync(salida, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(dir, 'carrusel.html'));
  await page.evaluate(() => document.fonts.ready);
  const placas = await page.$$('.placa');
  for (let i = 0; i < placas.length; i++) {
    const n = String(i + 1).padStart(2, '0');
    await placas[i].screenshot({ path: path.join(salida, `placa-${n}.png`) });
  }
  console.log(`Exportadas ${placas.length} placas en ${salida}`);
  await browser.close();
})();
