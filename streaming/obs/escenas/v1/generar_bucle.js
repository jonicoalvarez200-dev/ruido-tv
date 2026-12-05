// Genera espera-bucle-1920x1080.mp4 a partir de espera-bucle.html (10 s, 30 cuadros/s).
// Uso: node streaming/obs/escenas/v1/generar_bucle.js   (requiere Playwright y ffmpeg)
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), os = require('os'), path = require('path');
const FPS = 30, DUR = 10;
(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'bucle-'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.goto('file://' + path.join(__dirname, 'espera-bucle.html') + '#render');
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  for (let f = 0; f < FPS * DUR; f++) {
    await page.evaluate(t => window.dibujar(t), f / FPS);
    await page.screenshot({ path: path.join(tmp, String(f).padStart(4, '0') + '.png') });
  }
  await browser.close();
  const out = path.join(__dirname, 'espera-bucle-1920x1080.mp4');
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%04d.png'),
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'slow', '-movflags', '+faststart', out]);
  fs.rmSync(tmp, { recursive: true });
  console.log('Listo:', out);
})();
