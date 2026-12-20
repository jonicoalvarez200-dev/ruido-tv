// Placa de anuncio semanal "Sábado de Glorias" (cuadrada 1080x1080 y vertical 1080x1920).
// Uso: node marca/07-placas-publicitarias/v1/generar_placa_anuncio.js ["SÁBADO 27/12"] ["Tema o invitado"]
// Sin argumentos genera la versión genérica ("TODOS LOS SÁBADOS").
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const raiz = path.resolve(__dirname, '..', '..', '..');
const fuentes = path.join(raiz, 'assets/fuentes');
const logo = fs.readFileSync(path.join(raiz, 'marca/02-logos/v1/logo-principal-transparente-para-fondo-oscuro.svg'), 'utf8');
const dia = process.argv[2] || 'TODOS LOS SÁBADOS';
const extra = process.argv[3] || '';
const sufijo = process.argv[2] ? '-' + process.argv[2].toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') : '-generica';

const html = (w, h) => `<html><head><style>
@font-face{font-family:A;src:url(file://${fuentes}/ArchivoBlack-Regular.ttf)}
@font-face{font-family:I;src:url(file://${fuentes}/Inter-SemiBold.ttf)}
@font-face{font-family:IX;src:url(file://${fuentes}/Inter-ExtraBold.ttf)}
*{margin:0;box-sizing:border-box}
body{width:${w}px;height:${h}px;background:#0A0A0A;color:#fff;font-family:I;overflow:hidden;position:relative}
.ondas{position:absolute;inset:0;background:
 repeating-radial-gradient(circle at 100% 0%, transparent 0 38px, rgba(215,255,31,.07) 38px 42px);}
.barra{position:absolute;left:0;top:0;width:24px;height:100%;background:#D7FF1F}
.wrap{position:absolute;inset:0;padding:${h>w?'150px 90px':'80px 90px'};display:flex;flex-direction:column;justify-content:space-between}
.logo svg{width:${h>w?420:340}px;height:auto}
.pre{font-family:IX;color:#D7FF1F;letter-spacing:.18em;font-size:${h>w?40:34}px;margin-bottom:24px}
h1{font-family:A;font-size:${h>w?150:128}px;line-height:.92;text-transform:uppercase}
.con{font-size:${h>w?52:44}px;margin-top:34px}
.con b{font-family:IX;color:#D7FF1F}
.extra{font-size:${h>w?40:34}px;margin-top:26px;opacity:.85}
.dia{display:inline-block;background:#D7FF1F;color:#0A0A0A;font-family:A;font-size:${h>w?64:54}px;padding:14px 28px;text-transform:uppercase}
.hora{font-family:A;font-size:${h>w?110:92}px;margin-top:18px}
.donde{font-size:${h>w?36:30}px;margin-top:20px;opacity:.85}
.esl{font-family:IX;color:#D7FF1F;font-size:${h>w?36:30}px;margin-top:${h>w?60:30}px}
</style></head><body><div class="ondas"></div><div class="barra"></div><div class="wrap">
<div class="logo">${logo}</div>
<div><div class="pre">📻 PROGRAMA EN VIVO</div><h1>Sábado<br>de Glorias</h1>
<div class="con">con <b>Charly Moreno</b></div>${extra?`<div class="extra">${extra}</div>`:''}</div>
<div><div class="dia">${dia}</div><div class="hora">14 a 18 h</div>
<div class="donde">En vivo por RUIDO TV y LV7 Radio Tucumán</div><div class="esl">Hacemos ruido.</div></div>
</div></body></html>`;

(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  for (const [w, h, n] of [[1080, 1080, 'cuadrada'], [1080, 1920, 'vertical']]) {
    await p.setViewportSize({ width: w, height: h });
    const tmp = path.join(__dirname, '.tmp.html'); fs.writeFileSync(tmp, html(w, h));
    await p.goto('file://' + tmp); await p.waitForTimeout(300);
    const out = path.join(__dirname, `placa-anuncio-${n}${sufijo}.png`);
    await p.screenshot({ path: out }); fs.unlinkSync(tmp); console.log(path.relative(raiz, out));
  }
  await b.close();
})();
