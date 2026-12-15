// Motor de los vídeos del lote 3 (Pillao Juegos, dic 2026). Canvas 1080x1920, determinista por tiempo: window.renderAt(t).
// Cada vídeo trae DATOS (frases con escena, tiempos y palabras, gancho, juegos y precio). Escenas en escenas.js.
"use strict";
const W = 1080, H = 1920;
const cv = document.getElementById("c"); let g = cv.getContext("2d");
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t;
const sg = (t, a, b) => cl((t - a) / (b - a));
const eo = x => 1 - Math.pow(1 - x, 3), ei = x => x * x * x, eio = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const eb = x => { const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const ee = x => x === 0 ? 0 : x === 1 ? 1 : Math.pow(2, -10 * x) * Math.sin((x * 10 - .75) * (2 * Math.PI) / 3) + 1;
let SEED = 1;
function hash(s) { let h = 2166136261; for (const c of String(s)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return (h >>> 0) / 4294967296; }
function rnd(n) { const x = Math.sin(n * 127.1 + SEED * 311.7) * 43758.5453; return x - Math.floor(x); }
const TAU = Math.PI * 2;

// ---------------- paletas (cada escena coge una según el vídeo y su posición, para no repetir) ----------------
const PALETAS = [
  { n: "noche", a: "#0b1030", b: "#27306b", c: "#ff6b8b", d: "#ffd166", e: "#7bdff2", s: "#0a0c1e", t: "#f6f1ff" },
  { n: "atardecer", a: "#2b1055", b: "#d53369", c: "#ffb347", d: "#ffe29a", e: "#5ee7df", s: "#1a0b2e", t: "#fff6ea" },
  { n: "menta", a: "#06283d", b: "#1363df", c: "#47b5ff", d: "#dff6ff", e: "#ffd23f", s: "#031b2b", t: "#f2fbff" },
  { n: "bosque", a: "#0f2a1d", b: "#2f6b45", c: "#a7d676", d: "#f3e9a6", e: "#ff8c42", s: "#0a1a12", t: "#f4fff0" },
  { n: "lava", a: "#1b0a0a", b: "#6b1414", c: "#ff4d1c", d: "#ffc23d", e: "#ffe8c2", s: "#120606", t: "#fff2e6" },
  { n: "hielo", a: "#0d1b2a", b: "#1b3a5c", c: "#8ecae6", d: "#e0fbfc", e: "#ff7096", s: "#08121d", t: "#f1fbff" },
  { n: "neon", a: "#0a0118", b: "#2d0a52", c: "#ff2fb3", d: "#00e5ff", e: "#f7ff3c", s: "#06000f", t: "#fdf3ff" },
  { n: "desierto", a: "#3b1f0b", b: "#b5602c", c: "#f2a65a", d: "#ffe0a3", e: "#2ec4b6", s: "#24130a", t: "#fff7ec" },
  { n: "papel", a: "#f4ecd8", b: "#e2cfa4", c: "#c0392b", d: "#2c3e50", e: "#e67e22", s: "#3a2c1a", t: "#2b2116", claro: 1 },
  { n: "chicle", a: "#ffd6e8", b: "#ff8fc4", c: "#7b2cbf", d: "#3a0ca3", e: "#ffe066", s: "#4a1d5a", t: "#2a0a3a", claro: 1 },
  { n: "terminal", a: "#020a05", b: "#06281a", c: "#39ff88", d: "#b8ffd5", e: "#ffde59", s: "#010503", t: "#e6fff0" },
  { n: "oceano", a: "#011627", b: "#03396c", c: "#00b4d8", d: "#90e0ef", e: "#ffb703", s: "#010d17", t: "#eafaff" },
  { n: "otono", a: "#2a1608", b: "#7f3b08", c: "#e09f3e", d: "#fff3b0", e: "#9e2a2b", s: "#1a0d04", t: "#fff8e8" },
  { n: "violeta", a: "#10002b", b: "#3c096c", c: "#9d4edd", d: "#e0aaff", e: "#ffd60a", s: "#08001a", t: "#f8efff" },
  { n: "cielo", a: "#87c5ff", b: "#d4ecff", c: "#ff7b54", d: "#ffd56b", e: "#2b59c3", s: "#24446b", t: "#10233d", claro: 1 },
  { n: "acero", a: "#111418", b: "#2b3038", c: "#ff3b3b", d: "#e8e8e8", e: "#ffb000", s: "#07090b", t: "#f5f5f5" },
];
const pal = (n) => PALETAS[((n % PALETAS.length) + PALETAS.length) % PALETAS.length];
const rgba = (hex, a) => { const h = hex.replace("#", ""); const v = parseInt(h.length === 3 ? h.split("").map(c => c + c).join("") : h, 16); return `rgba(${v >> 16 & 255},${v >> 8 & 255},${v & 255},${a})`; };
function mezcla(h1, h2, t) { const a = parseInt(h1.slice(1), 16), b = parseInt(h2.slice(1), 16);
  const r = Math.round(lerp(a >> 16 & 255, b >> 16 & 255, t)), gg = Math.round(lerp(a >> 8 & 255, b >> 8 & 255, t)), bl = Math.round(lerp(a & 255, b & 255, t));
  return "#" + ((1 << 24) | (r << 16) | (gg << 8) | bl).toString(16).slice(1); }

// ---------------- primitivas ----------------
// Estilo de dibujo animado: borde oscuro grueso en las formas (se quita en fondos, partículas y estrellas)
let OUT = 7; const OUTC = "#170f26";
function borde() { if (OUT > 0) { g.lineWidth = OUT; g.strokeStyle = OUTC; g.lineJoin = "round"; g.stroke(); } }
function sinBorde(fn) { const o = OUT; OUT = 0; try { fn(); } finally { OUT = o; } }
function fondo(c1, c2, ang = 0) { const gr = g.createLinearGradient(0, 0, Math.sin(ang) * W, H); gr.addColorStop(0, c1); gr.addColorStop(1, c2); g.fillStyle = gr; g.fillRect(-400, -400, W + 800, H + 800); }
function radial(x, y, r, c, a = 1) { const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, rgba(c, a)); gr.addColorStop(1, rgba(c, 0)); g.fillStyle = gr; g.fillRect(x - r, y - r, r * 2, r * 2); }
function circulo(x, y, r, c) { g.beginPath(); g.arc(x, y, Math.max(0, r), 0, TAU); g.fillStyle = c; g.fill(); if (r > 14) borde(); }
function anillo(x, y, r, c, w) { g.beginPath(); g.arc(x, y, Math.max(0, r), 0, TAU); g.strokeStyle = c; g.lineWidth = w; g.stroke(); }
function rect(x, y, w, h, c) { g.fillStyle = c; g.fillRect(x, y, w, h); }
function rr(x, y, w, h, r, c, bc, bw = 6) { g.beginPath(); g.roundRect(x, y, w, h, Math.max(0, Math.min(r, Math.abs(w) / 2, Math.abs(h) / 2))); if (c) { g.fillStyle = c; g.fill(); if (!bc && Math.min(Math.abs(w), Math.abs(h)) > 18) borde(); } if (bc) { g.strokeStyle = bc; g.lineWidth = bw; g.stroke(); } }
function poli(pts, c, bc, bw = 4) { g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); if (c) { g.fillStyle = c; g.fill(); if (!bc) borde(); } if (bc) { g.strokeStyle = bc; g.lineWidth = bw; g.stroke(); } }
function linea(x1, y1, x2, y2, c, w = 6, cap = "round") { g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2, y2); g.strokeStyle = c; g.lineWidth = w; g.lineCap = cap; g.stroke(); }
function sombra(x, y, w, a = .35) { g.save(); g.translate(x, y); g.scale(1, .22); radial(0, 0, w, "#000000", a); g.restore(); }
function conBrillo(c, b, fn) { g.save(); g.shadowColor = c; g.shadowBlur = b; fn(); g.restore(); }
function alfa(a, fn) { if (a <= 0) return; g.save(); g.globalAlpha *= a; fn(); g.restore(); }
function en(x, y, s, r, fn) { g.save(); g.translate(x, y); if (r) g.rotate(r); if (s !== 1) g.scale(s, s); fn(); g.restore(); }
function estrella(x, y, r1, r2, n, c, rot = 0) { const p = []; for (let i = 0; i < n * 2; i++) { const r = i % 2 ? r2 : r1, a = rot + i * Math.PI / n - Math.PI / 2; p.push([x + Math.cos(a) * r, y + Math.sin(a) * r]); } poli(p, c); }
function texto(t, x, y, tam, c, peso = 900, al = "center", fuente = "Inter Display") { g.font = `${peso} ${tam}px "${fuente}"`; g.textAlign = al; g.textBaseline = "middle"; g.fillStyle = c; g.fillText(t, x, y); }
function textoAncho(t, tam, peso = 900, fuente = "Inter Display") { g.font = `${peso} ${tam}px "${fuente}"`; return g.measureText(t).width; }
function textoCaja(t, x, y, maxW, tam, c, peso = 900, al = "center", fuente = "Inter Display", interl = 1.08) {
  g.font = `${peso} ${tam}px "${fuente}"`; const pal_ = String(t).split(" "), lin = []; let cur = "";
  for (const p of pal_) { const pr = cur ? cur + " " + p : p; if (g.measureText(pr).width > maxW && cur) { lin.push(cur); cur = p; } else cur = pr; } if (cur) lin.push(cur);
  lin.forEach((l, i) => texto(l, x, y + (i - (lin.length - 1) / 2) * tam * interl, tam, c, peso, al, fuente)); return lin.length; }
function nubes(y, n, esc, vel, t, c, a = .9, semilla = 0) {
  for (let i = 0; i < n; i++) { const w = (160 + rnd(i + semilla) * 220) * esc, x = ((rnd(i * 3 + semilla) * (W + 600) + t * vel * (0.5 + rnd(i + 7)) ) % (W + 600)) - 300, yy = y + rnd(i * 5 + semilla) * 260;
    alfa(a, () => { circulo(x, yy, w * .32, c); circulo(x + w * .3, yy - w * .12, w * .28, c); circulo(x + w * .58, yy, w * .3, c); rr(x - w * .1, yy - 4, w * .8, w * .3, w * .15, c); }); } }
function estrellas(n, t, c = "#ffffff", ymax = H, semilla = 3) { const o = OUT; OUT = 0; for (let i = 0; i < n; i++) { const x = rnd(i + semilla) * W, y = rnd(i * 7 + semilla) * ymax, r = .8 + rnd(i * 3) * 2.6, tw = .45 + .55 * Math.sin(t * (1 + rnd(i) * 3) + i);
  alfa(tw, () => circulo(x, y, r, c)); } OUT = o; }
function montanas(base, alto, c, semilla, t = 0, vel = 0, picos = 7) { g.beginPath(); g.moveTo(-300, H + 300); const off = t * vel;
  for (let i = 0; i <= picos * 4; i++) { const x = -300 + i * (W + 600) / (picos * 4), k = (i + Math.floor(off / 60)) ; const h = alto * (.35 + .65 * Math.abs(Math.sin(i * 1.7 + semilla) * Math.cos(i * .63 + semilla * 2)));
    g.lineTo(x - (off % 60), base - h); } g.lineTo(W + 300, H + 300); g.closePath(); g.fillStyle = c; g.fill(); borde(); }
function colina(base, amp, c, semilla, fase = 0) { g.beginPath(); g.moveTo(-300, H + 300); for (let x = -300; x <= W + 300; x += 30) g.lineTo(x, base - amp * (.5 + .5 * Math.sin(x / 260 + semilla + fase) * Math.cos(x / 410 + semilla * 2))); g.lineTo(W + 300, H + 300); g.closePath(); g.fillStyle = c; g.fill(); borde(); }
function olas(y, amp, c, t, vel = 1, lon = 180, semilla = 0) { g.beginPath(); g.moveTo(-300, H + 300); for (let x = -300; x <= W + 300; x += 20) g.lineTo(x, y + Math.sin(x / lon + t * vel + semilla) * amp + Math.sin(x / (lon * .43) - t * vel * 1.3) * amp * .35); g.lineTo(W + 300, H + 300); g.closePath(); g.fillStyle = c; g.fill(); borde(); }
function edificios(base, n, hmin, hmax, c, ventanas, t, semilla, ancho = 1) {
  let x = -200; let i = 0; while (x < W + 200) { const w = (90 + rnd(i * 2 + semilla) * 120) * ancho, h = hmin + rnd(i * 5 + semilla) * (hmax - hmin);
    rr(x, base - h, w - 8, h + 400, 6, c);
    if (ventanas) for (let yy = base - h + 30; yy < base - 20; yy += 46) for (let xx = x + 16; xx < x + w - 30; xx += 36) { const k = rnd(xx * .13 + yy * .7 + semilla); if (k > .55) alfa(.55 + .45 * Math.sin(t * 2 + k * 30), () => rect(xx, yy, 16, 22, ventanas)); }
    x += w; i++; } }
function pino(x, y, s, c, c2) { for (let k = 0; k < 3; k++) poli([[x, y - s * (1.9 - k * .45)], [x - s * (.62 - k * .1), y - s * (.7 - k * .45)], [x + s * (.62 - k * .1), y - s * (.7 - k * .45)]], k ? c : c2 || c); rect(x - s * .07, y - s * .3, s * .14, s * .3, "#3b2516"); }
function arbol(x, y, s, c, c2) { rect(x - s * .08, y - s * .7, s * .16, s * .7, "#4a2f1d"); circulo(x, y - s * 1.05, s * .5, c); circulo(x - s * .35, y - s * .8, s * .36, c2 || c); circulo(x + s * .36, y - s * .82, s * .38, c); }
function particulas(n, t, tipo, c, semilla = 9, area = [0, 0, W, H]) {
  const [x0, y0, w, h] = area; const o_ = OUT; OUT = 0;
  for (let i = 0; i < n; i++) { const r0 = rnd(i + semilla), r1 = rnd(i * 3 + semilla), r2 = rnd(i * 7 + semilla);
    if (tipo === "nieve") { const y = (y0 + ((r1 * h + t * (60 + r2 * 90)) % h)), x = x0 + r0 * w + Math.sin(t + i) * 20; alfa(.8, () => circulo(x, y, 2 + r2 * 5, c)); }
    else if (tipo === "lluvia") { const y = (y0 + ((r1 * h + t * (900 + r2 * 500)) % h)), x = x0 + r0 * w - (y - y0) * .12; linea(x, y, x - 8, y + 40, c, 2.4); }
    else if (tipo === "chispas") { const ciclo = (t * (.5 + r2) + r1) % 1, x = x0 + w / 2 + (r0 - .5) * w * .5 + Math.sin(ciclo * 6 + i) * 40 * ciclo, y = y0 + h - ciclo * h; alfa(1 - ciclo, () => circulo(x, y, 2 + r2 * 4, c)); }
    else if (tipo === "burbujas") { const ciclo = (t * (.12 + r2 * .15) + r1) % 1, x = x0 + r0 * w + Math.sin(t * 2 + i) * 16, y = y0 + h - ciclo * h; alfa(.7 * (1 - ciclo * .5), () => anillo(x, y, 4 + r2 * 14, c, 2.5)); }
    else if (tipo === "polvo") { const x = x0 + ((r0 * w + t * (12 + r2 * 20)) % w), y = y0 + r1 * h + Math.sin(t + i) * 12; alfa(.25 + .4 * Math.sin(t * 2 + i), () => circulo(x, y, 1.5 + r2 * 3, c)); }
    else if (tipo === "luciernagas") { const x = x0 + r0 * w + Math.sin(t * .7 + i) * 50, y = y0 + r1 * h + Math.cos(t * .9 + i * 2) * 40; alfa(.35 + .65 * Math.max(0, Math.sin(t * 3 + i * 1.7)), () => { radial(x, y, 26, c, .6); circulo(x, y, 3.5, "#ffffff"); }); }
    else if (tipo === "confeti") { const ciclo = (t * (.25 + r2 * .2) + r1) % 1, x = x0 + r0 * w + Math.sin(t * 3 + i) * 30, y = y0 - 40 + ciclo * (h + 80); en(x, y, 1, t * 4 + i, () => rect(-8, -14, 16, 28, [c, "#ffffff", "#ffd166", "#ff6b8b", "#7bdff2"][i % 5])); }
    else if (tipo === "petalos") { const ciclo = (t * (.12 + r2 * .1) + r1) % 1, x = x0 + r0 * w + Math.sin(t * 1.5 + i) * 60, y = y0 - 40 + ciclo * (h + 80); en(x, y, 1, t * 2 + i, () => { g.beginPath(); g.ellipse(0, 0, 14, 8, 0, 0, TAU); g.fillStyle = c; g.fill(); }); }
    else if (tipo === "brasas") { const ciclo = (t * (.3 + r2 * .4) + r1) % 1, x = x0 + r0 * w + Math.sin(ciclo * 8 + i) * 30, y = y0 + h - ciclo * h; alfa((1 - ciclo) * .9, () => { radial(x, y, 14, c, .8); circulo(x, y, 2.5, "#fff3c4"); }); }
  } OUT = o_; }
function grano(t) { const k = Math.floor(t * 24); alfa(.05, () => { for (let i = 0; i < 260; i++) { const x = rnd(i + k * 13) * W, y = rnd(i * 3 + k * 7) * H; rect(x, y, 3, 3, i % 2 ? "#ffffff" : "#000000"); } }); }
function vineta(a = .55) { const gr = g.createRadialGradient(W / 2, H / 2, H * .25, W / 2, H / 2, H * .75); gr.addColorStop(0, "rgba(0,0,0,0)"); gr.addColorStop(1, `rgba(0,0,0,${a})`); g.fillStyle = gr; g.fillRect(0, 0, W, H); }

// Persona estilizada (sin cara realista): cuerpo de cápsula y cabeza redonda, en pose sencilla
function persona(x, y, s, ropa, piel = "#f1c27d", pose = 0, t = 0, pelo = "#2b1b10") {
  en(x, y, s, 0, () => { const bob = Math.sin(t * 4) * 4 * (pose === 1 ? 1 : .3);
    sombra(0, 0, 90, .3);
    rr(-34, -150 + bob, 28, 150, 14, mezcla(ropa, "#000000", .35)); rr(6, -150 + bob, 28, 150, 14, mezcla(ropa, "#000000", .35));
    rr(-56, -330 + bob, 112, 200, 50, ropa);
    const br = pose === 2 ? -1.1 + Math.sin(t * 6) * .2 : pose === 1 ? Math.sin(t * 4) * .5 : .15;
    en(-50, -300 + bob, 1, br, () => rr(-14, 0, 28, 130, 14, ropa)); en(50, -300 + bob, 1, -br * (pose === 2 ? -.2 : 1), () => rr(-14, 0, 28, 130, 14, ropa));
    circulo(0, -385 + bob, 58, piel); g.beginPath(); g.arc(0, -395 + bob, 60, Math.PI, TAU); g.fillStyle = pelo; g.fill(); }); }
function silueta(x, y, s, c, t = 0, cojea = 0) { en(x, y, s, Math.sin(t * 2.5 + x) * .06 * (1 + cojea), () => { rr(-30, -150, 24, 150, 12, c); rr(6, -150, 24, 150, 12, c); rr(-50, -320, 100, 190, 44, c); circulo(0, -370, 52, c); en(-46, -300, 1, -1.2 + Math.sin(t * 3 + x) * .2, () => rr(-12, 0, 24, 130, 12, c)); en(46, -300, 1, -1.3 + Math.cos(t * 3 + x) * .2, () => rr(-12, 0, 24, 130, 12, c)); }); }

// Pantallas, dispositivos y cosas comunes
function monitor(x, y, w, h, p, t, dentro, viejo = false) {
  if (viejo) { rr(x - 30, y - 30, w + 60, h + 90, 26, "#d8cfb8", "#9c9277", 4); rr(x + w * .3, y + h + 60, w * .4, 70, 8, "#c9bfa6"); rr(x - 60, y + h + 120, w + 120, 50, 12, "#d8cfb8"); }
  else { rr(x - 16, y - 16, w + 32, h + 32, 18, "#14161c"); rect(x + w / 2 - 20, y + h + 16, 40, 80, "#22252d"); rr(x + w / 2 - 120, y + h + 90, 240, 24, 10, "#22252d"); }
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, viejo ? 30 : 6); g.clip(); rect(x, y, w, h, viejo ? "#0d1a12" : "#0b0e17"); if (dentro) dentro(x, y, w, h);
  if (viejo) { alfa(.18, () => { for (let yy = y; yy < y + h; yy += 6) rect(x, yy, w, 2, "#000"); }); radial(x + w / 2, y + h / 2, w * .8, "#9fffbf", .08); }
  alfa(.08, () => poli([[x, y], [x + w * .5, y], [x + w * .2, y + h], [x, y + h]], "#ffffff")); g.restore(); }
function movil(x, y, w, p, dentro) { const h = w * 2.05; rr(x - 14, y - 14, w + 28, h + 28, 56, "#111318", "#3a3f4a", 3); g.save(); g.beginPath(); g.roundRect(x, y, w, h, 44); g.clip(); rect(x, y, w, h, "#f4f5f8"); if (dentro) dentro(x, y, w, h); g.restore(); rr(x + w / 2 - 60, y + 14, 120, 30, 15, "#111318"); }
function mando(x, y, s, c) { en(x, y, s, 0, () => { rr(-150, -60, 300, 130, 64, c); circulo(-90, 10, 54, c); circulo(90, 10, 54, c); rect(-104, -8, 44, 14, "#111"); rect(-89, -23, 14, 44, "#111"); ["#ff5c5c", "#5cd65c", "#5c9dff", "#ffd65c"].forEach((k, i) => circulo(84 + [0, 22, 0, -22][i], -2 + [-22, 0, 22, 0][i], 9, k)); }); }
function cartucho(x, y, s, c, etiqueta) { en(x, y, s, 0, () => { rr(-110, -140, 220, 280, 12, c); rect(-110, 100, 220, 40, mezcla(c, "#000000", .25)); for (let i = 0; i < 6; i++) rect(-90 + i * 32, -150, 14, 18, mezcla(c, "#000", .3)); rr(-80, -110, 160, 150, 8, etiqueta || "#ff5a5a"); }); }
function moneda(x, y, r, giro = 1) { g.save(); g.translate(x, y); g.scale(Math.max(.08, Math.abs(giro)), 1); circulo(0, 0, r, "#f5b301"); circulo(0, 0, r * .78, "#ffd34d"); texto("€", 0, r * .05, r * 1.05, "#c98700", 900); g.restore(); }
function billete(x, y, s, r) { en(x, y, s, r, () => { rr(-130, -60, 260, 120, 10, "#7fc8a9", "#3d8b6d", 5); circulo(0, 0, 36, "#3d8b6d"); texto("€", 0, 2, 50, "#e8fff4"); }); }
function reloj(x, y, r, t, c = "#ffffff", fondo_ = "#1b1f2e", vel = 1) { circulo(x, y, r + 14, mezcla(fondo_, "#000", .4)); circulo(x, y, r, fondo_); for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; linea(x + Math.cos(a) * r * .82, y + Math.sin(a) * r * .82, x + Math.cos(a) * r * .92, y + Math.sin(a) * r * .92, c, i % 3 ? 4 : 9); }
  const a1 = t * vel * 2.2 - Math.PI / 2, a2 = t * vel * .18 - Math.PI / 2; linea(x, y, x + Math.cos(a2) * r * .5, y + Math.sin(a2) * r * .5, c, 14); linea(x, y, x + Math.cos(a1) * r * .78, y + Math.sin(a1) * r * .78, "#ff5c5c", 7); circulo(x, y, 14, c); }
function portada(img, x, y, w, rot = 0, brillo_ = "#ffffff", sombraA = .5) { if (!img || !img.width) { rr(x - w / 2, y - w * .75, w, w * 1.5, 18, "#333", "#fff", 4); return; } const h = w * img.height / img.width;
  en(x, y, 1, rot, () => { g.save(); g.shadowColor = `rgba(0,0,0,${sombraA})`; g.shadowBlur = 60; g.shadowOffsetY = 30; rr(-w / 2, -h / 2, w, h, 22, "#000"); g.restore(); g.save(); g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 22); g.clip(); g.drawImage(img, -w / 2, -h / 2, w, h);
    const gr = g.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); gr.addColorStop(0, "rgba(255,255,255,.18)"); gr.addColorStop(.4, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(-w / 2, -h / 2, w, h); g.restore(); rr(-w / 2, -h / 2, w, h, 22, null, rgba(brillo_, .5), 3); }); }
function chapa(txt, x, y, tam, fondo_, tinta, rot = 0, pad = 26) { const w = textoAncho(txt, tam) + pad * 2; en(x, y, 1, rot, () => { rr(-w / 2, -tam * .75, w, tam * 1.5, tam * .35, fondo_); texto(txt, 0, tam * .04, tam, tinta); }); }

// Mascota de Pillao: «Pilli», una etiqueta de precio amarilla con gorra. Gestos: feliz, sorpresa, piensa, senala, celebra, miedo, triste, guino
function mascota(x, y, s, gesto = "feliz", t = 0, mira = 1) {
  en(x, y, s, 0, () => { const bote = gesto === "celebra" ? -Math.abs(Math.sin(t * 7)) * 40 : Math.sin(t * 3) * 6; const tiemb = gesto === "miedo" ? Math.sin(t * 50) * 4 : 0;
    sinBorde(() => sombra(0, 0, 110, .3));
    g.save(); g.translate(tiemb, bote); g.scale(mira, 1);
    // piernas y brazos
    rr(-50, -60, 30, 64, 15, "#ffb000"); rr(20, -60, 30, 64, 15, "#ffb000"); rr(-62, -8, 50, 22, 11, "#3b2a5a"); rr(14, -8, 50, 22, 11, "#3b2a5a");
    const bI = gesto === "celebra" ? -2.4 + Math.sin(t * 9) * .3 : gesto === "miedo" ? -2.6 : gesto === "piensa" ? -2.2 : .4 + Math.sin(t * 2) * .1;
    const bD = gesto === "senala" ? -1.4 : gesto === "celebra" ? 2.4 - Math.sin(t * 9) * .3 : gesto === "miedo" ? 2.6 : gesto === "sorpresa" ? 2.3 : -.4 - Math.sin(t * 2) * .1;
    en(-88, -200, 1, bI, () => { rr(-14, 0, 28, 100, 14, "#ffb000"); circulo(0, 104, 20, "#ffb000"); });
    en(88, -200, 1, bD, () => { rr(-14, 0, 28, 100, 14, "#ffb000"); circulo(0, 104, 20, "#ffb000"); if (gesto === "senala") rr(-6, 110, 12, 40, 6, "#ffb000"); });
    // cuerpo: etiqueta
    g.beginPath(); g.moveTo(-100, -60); g.lineTo(100, -60); g.lineTo(100, -250); g.lineTo(0, -330); g.lineTo(-100, -250); g.closePath(); g.fillStyle = "#ffd23f"; g.fill(); borde();
    sinBorde(() => { g.beginPath(); g.moveTo(-100, -60); g.lineTo(100, -60); g.lineTo(100, -110); g.lineTo(-100, -110); g.fillStyle = "rgba(0,0,0,.08)"; g.fill(); });
    anillo(0, -268, 16, OUTC, 7); circulo(0, -268, 9, "#fff6d6");
    // gorra
    g.beginPath(); g.ellipse(0, -300, 70, 34, 0, Math.PI, TAU); g.fillStyle = "#2b59c3"; g.fill(); borde(); rr(10, -306, 90, 16, 8, "#2b59c3");
    // cara
    const pest = (Math.floor(t * 1.6 + x) % 5 === 0 && (t * 1.6 % 1) < .12) || gesto === "guino";
    const ojo = (ox, cerrado) => { if (cerrado) { linea(ox - 18, -200, ox + 18, -200, OUTC, 8); return; } const ab = gesto === "sorpresa" || gesto === "miedo" ? 1.25 : 1; circulo(ox, -200, 26 * ab, "#ffffff"); sinBorde(() => { circulo(ox + 6 * (gesto === "piensa" ? -1 : 1), -196 - (gesto === "piensa" ? 10 : 0), 14, OUTC); circulo(ox + 11, -204, 5, "#ffffff"); }); };
    ojo(-40, pest && gesto !== "guino"); ojo(40, pest);
    if (gesto === "triste") { linea(-62, -238, -22, -226, OUTC, 7); linea(62, -238, 22, -226, OUTC, 7); }
    if (gesto === "piensa") { linea(-60, -240, -22, -246, OUTC, 7); linea(22, -236, 60, -246, OUTC, 7); }
    sinBorde(() => { circulo(-66, -158, 14, "rgba(255,110,110,.45)"); circulo(66, -158, 14, "rgba(255,110,110,.45)"); });
    g.lineCap = "round";
    if (gesto === "sorpresa" || gesto === "miedo") { g.beginPath(); g.ellipse(0, -140, 18, 24, 0, 0, TAU); g.fillStyle = "#7a1f2b"; g.fill(); borde(); }
    else if (gesto === "triste") { g.beginPath(); g.arc(0, -128, 22, Math.PI + .4, TAU - .4); g.strokeStyle = OUTC; g.lineWidth = 7; g.stroke(); }
    else if (gesto === "piensa") linea(-16, -142, 18, -146, OUTC, 7);
    else { g.beginPath(); g.arc(0, -158, 30, .25, Math.PI - .25); g.fillStyle = "#7a1f2b"; g.fill(); g.strokeStyle = OUTC; g.lineWidth = 7; g.stroke(); }
    g.restore();
    if (gesto === "piensa") alfa(.9, () => { [[110, -360, 12], [140, -410, 18], [190, -480, 50]].forEach(([a, b, r]) => circulo(a * mira, b, r, "#ffffff")); texto("?", 190 * mira, -476, 60, OUTC); });
    if (gesto === "sorpresa") alfa(.9, () => texto("!", 150 * mira, -380, 110, "#ffffff", 900));
    if (gesto === "celebra") sinBorde(() => { for (let i = 0; i < 6; i++) estrella(Math.cos(i + t * 2) * 190, -260 + Math.sin(i * 2 + t * 2) * 160, 16, 7, 4, "#ffffff", t); });
  });
}
function rayos(cx, cy, c, a = .14, n = 18, t = 0) { sinBorde(() => { for (let i = 0; i < n; i++) en(cx, cy, 1, i * TAU / n + t * .15, () => alfa(a, () => poli([[0, 0], [90, -2200], [-90, -2200]], c))); }); }
function destellos(n, t, c = "#ffffff", semilla = 2, area = [0, 0, W, H]) { sinBorde(() => { for (let i = 0; i < n; i++) { const x = area[0] + rnd(i + semilla) * area[2], y = area[1] + rnd(i * 5 + semilla) * area[3], s = Math.max(0, Math.sin(t * 3 + i * 1.7)); estrella(x, y, 22 * s, 6 * s, 4, c, 0); } }); }
