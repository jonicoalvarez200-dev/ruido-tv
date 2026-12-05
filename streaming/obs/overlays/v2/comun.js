// Animaciones compartidas por los marcos v2. Todo es periódico en DUR segundos para que el bucle no tenga corte.
const DUR = 10;
const NS = 'http://www.w3.org/2000/svg';
function el(tag, attrs, padre) { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (padre) padre.appendChild(e); return e; }
// Onda de audio: N barras a lo ancho, centradas en y (cy), alto máximo hmax
function crearOnda(svg, ancho, cy, hmax, N, opacidad) {
  const g = el('g', { opacity: opacidad }, svg), paso = ancho / N, bw = paso * 0.5, barras = [];
  for (let i = 0; i < N; i++) barras.push(el('rect', { x: i * paso + (paso - bw) / 2, width: bw, rx: bw / 2, fill: '#D7FF1F' }, g));
  return t => { const w = 2 * Math.PI * t / DUR; barras.forEach((r, i) => {
    const a = Math.abs(0.5 + 0.5 * Math.sin(w * 2 + i * 0.45) * Math.sin(w + i * 0.13));
    const h = hmax * 0.12 + a * hmax * 0.88; r.setAttribute('y', cy - h / 2); r.setAttribute('height', h); }); };
}
// Borde de una zona (cámara, radio) con una luz que recorre el contorno
function crearBorde(svg, x, y, w, h) {
  el('rect', { x: x - 3, y: y - 3, width: w + 6, height: h + 6, rx: 16, fill: 'none', stroke: '#D7FF1F', 'stroke-width': 4 }, svg);
  const per = 2 * (w + h + 12), luz = 260;
  const r = el('rect', { x: x - 3, y: y - 3, width: w + 6, height: h + 6, rx: 16, fill: 'none', stroke: '#FFFFFF', 'stroke-width': 6,
    'stroke-linecap': 'round', 'stroke-dasharray': `${luz} ${per - luz}`, opacity: 0.9 }, svg);
  return t => r.setAttribute('stroke-dashoffset', -per * t / DUR);
}
// Hueco: en modo "hueco" (?hueco) la zona queda transparente, para usar el marco ENCIMA de la cámara.
function agujero(svg, x, y, w, h) {
  if (location.search.includes('hueco')) el('rect', { x, y, width: w, height: h, rx: 14, fill: '#000' }, document.getElementById('m'));
  else el('rect', { x, y, width: w, height: h, rx: 14, fill: '#000' }, svg);
}
function iniciar(dibujar) {
  window.dibujar = dibujar;
  if (location.hash.includes('render')) { dibujar(0); return; }
  const t0 = performance.now();
  (function loop() { dibujar(((performance.now() - t0) / 1000) % DUR); requestAnimationFrame(loop); })();
}
