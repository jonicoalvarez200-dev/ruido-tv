// Exporta cada placa a PNG 1080x1350. Uso: python3 generar.py && node exportar.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 1400 } });
  await p.goto('file://' + path.join(__dirname, 'carrusel.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  const s = await p.$$('.slide');
  for (let i = 0; i < s.length; i++) { const f = path.join(__dirname, `placa-${String(i + 1).padStart(2, '0')}.png`); await s[i].screenshot({ path: f }); console.log(f); }
  await b.close();
})();
