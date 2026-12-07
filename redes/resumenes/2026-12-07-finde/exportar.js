// Exporta cada placa del carrusel a PNG 1080x1350.
// Uso: node exportar.js <carrusel.html> <carpeta_salida>
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const [html, out] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 1400 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  const slides = await page.$$('.slide');
  for (let i = 0; i < slides.length; i++) {
    const f = path.join(out, `placa-${String(i + 1).padStart(2, '0')}.png`);
    await slides[i].screenshot({ path: f });
    console.log(f);
  }
  await browser.close();
})();
