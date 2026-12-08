// Exporta cada placa de un carrusel a PNG 1080x1350.
// Uso: node redes/plantillas/exportar_carrusel.js <carpeta del carrusel>  (lee carrusel.html, escribe png/placa-NN.png)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const dir = path.resolve(process.argv[2]); const out = path.join(dir, 'png'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 1400 } });
  await p.goto('file://' + path.join(dir, 'carrusel.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  const s = await p.$$('.slide');
  for (let i = 0; i < s.length; i++) await s[i].screenshot({ path: path.join(out, `placa-${String(i + 1).padStart(2, '0')}.png`) });
  console.log(s.length, 'placas en', out); await b.close();
})();
