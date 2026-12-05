// Genera, para cada marco v2: video MP4 en bucle (10 s, 30 cuadros/s) + PNG de guía con medidas.
// Uso: node streaming/obs/overlays/v2/generar.js   (requiere Playwright y ffmpeg)
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), os = require('os'), path = require('path'), { pathToFileURL } = require('url');
const FPS = 30, DUR = 10;
const marcos = [['marco-estudio-animado', 1920, 1080], ['marco-tiktok-animado', 1080, 1920]];
(async () => {
  const b = await chromium.launch();
  for (const [nombre, W, H] of marcos) {
    const p = await b.newPage({ viewport: { width: W, height: H } });
    const url = s => { const u = pathToFileURL(path.join(__dirname, nombre + '.html')); u.search = s; u.hash = 'render'; return u.href; };
    await p.goto(url('?guia')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.evaluate(() => dibujar(2));
    await p.screenshot({ path: path.join(__dirname, `${nombre}-GUIA.png`) });
    await p.goto(url('')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'marco-'));
    for (let f = 0; f < FPS * DUR; f++) {
      await p.evaluate(t => dibujar(t), f / FPS);
      await p.screenshot({ path: path.join(tmp, String(f).padStart(4, '0') + '.png') });
    }
    const out = path.join(__dirname, `${nombre}-${W}x${H}.mp4`);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%04d.png'),
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'slow', '-movflags', '+faststart', out]);
    fs.rmSync(tmp, { recursive: true }); await p.close(); console.log('  ', path.basename(out));
  }
  await b.close();
})();
