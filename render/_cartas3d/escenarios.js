// Escenarios de las historias de Pillao Cartas: uno distinto por vídeo. Cada uno monta su sitio con piezas sencillas y devuelve
// dónde va el protagonista (prota), otros personajes (pos), la mesa o el punto donde se dejan las cosas (mesa) y la luz.
const TAU = Math.PI * 2;
function r(n) { const x = Math.sin(n * 91.7 + 17.3) * 43758.5453; return x - Math.floor(x); }

// ---------- piezas comunes ----------
function suelo(c, color, o = {}) { const p = c.plano(o.w || 30, o.d || 30, color); p.rotation.x = -Math.PI / 2; p.receiveShadow = true; c.S.add(p); return p; }
function pared(c, color, x, z, w, h, ry = 0) { const p = c.caja(w, h, .2, color, { sombra: false }); c.en(p, x, h / 2, z, ry); return p; }
function sala(c, o) {
  suelo(c, o.suelo, { w: o.w || 14, d: o.d || 14 });
  pared(c, o.pared, 0, o.fondo ?? -3.2, o.w || 14, o.h || 11);
  if (o.lados !== false) { pared(c, o.pared2 ?? o.pared, -(o.w || 14) / 2 + .3, 2, 12, o.h || 11, Math.PI / 2); pared(c, o.pared2 ?? o.pared, (o.w || 14) / 2 - .3, 2, 12, o.h || 11, Math.PI / 2); }
  if (o.zocalo) { const z = c.caja(o.w || 14, .3, .25, o.zocalo, { sombra: false }); c.en(z, 0, .15, (o.fondo ?? -3.2) + .05); }
}
function mesa(c, x, z, w, d, h, color, o = {}) {
  const G = new c.THREE.Group(); const t = c.caja(w, .1, d, color, { r: .03, borde: .015 }); t.position.y = h; G.add(t);
  if (!o.sinPatas) for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const p = c.cil(.05, .05, h, o.patas ?? 0x3d2b1f); p.position.set(a * (w / 2 - .12), h / 2, b * (d / 2 - .12)); G.add(p); }
  if (o.mantel) { const m = c.caja(w + .1, .02, d + .1, o.mantel, { sombra: false }); m.position.y = h + .06; G.add(m); }
  return c.en(G, x, 0, z);
}
function silla(c, x, z, ry, color) { const G = new c.THREE.Group(); const s = c.caja(.55, .08, .55, color, { r: .02 }); s.position.y = .55; G.add(s); const re = c.caja(.55, .7, .08, color, { r: .02 }); re.position.set(0, .9, -.24); G.add(re); for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const p = c.cil(.03, .03, .55, 0x2b2b2b); p.position.set(a * .22, .27, b * .22); G.add(p); } return c.en(G, x, 0, z, ry); }
function ventana(c, x, y, z, w, h, cielo, o = {}) {
  const G = new c.THREE.Group(); const v = c.plano(w, h, cielo, { emis: cielo, ei: o.brillo ?? .9 }); G.add(v);
  if (o.pintar) { const t = c.lienzo(256, 256, o.pintar); const p = c.plano(w, h, t); p.position.z = .01; G.add(p); }
  const mc = o.marco ?? 0xffffff; for (const [a, b, ww, hh] of [[0, h / 2, w + .2, .12], [0, -h / 2, w + .2, .12], [-w / 2, 0, .12, h], [w / 2, 0, .12, h], [0, 0, .08, h], [0, 0, w, .08]]) { const m = c.caja(ww, hh, .08, mc, { sombra: false }); m.position.set(a, b, .05); G.add(m); }
  return c.en(G, x, y, z, o.ry || 0);
}
function estanteria(c, x, z, w, h, color, cosas, ry = 0, seed = 1) {
  const G = new c.THREE.Group(); const n = Math.max(2, Math.round(h / .6));
  for (let i = 0; i <= n; i++) { const b = c.caja(w, .06, .45, color); b.position.y = i * h / n + .03; G.add(b); }
  for (const s of [-1, 1]) { const l = c.caja(.06, h, .45, color); l.position.set(s * w / 2, h / 2, 0); G.add(l); }
  for (let i = 0; i < n; i++) { let xx = -w / 2 + .1; while (xx < w / 2 - .25) { const k = r(seed + i * 17 + xx * 13); const ww = .12 + k * .25, hh = .25 + r(seed + xx * 7 + i) * .25;
    const col = cosas[Math.floor(r(seed * 3 + xx * 31 + i) * cosas.length)]; const o = c.caja(ww, hh, .3, col, { r: .015 }); o.position.set(xx + ww / 2, i * h / n + .06 + hh / 2, 0); G.add(o); xx += ww + .03 + r(i + xx) * .08; } }
  return c.en(G, x, 0, z, ry);
}
function planta(c, x, z, s = 1) { const G = new c.THREE.Group(); const m = c.cil(.22 * s, .17 * s, .4 * s, 0xc96b3c, { borde: .02 }); m.position.y = .2 * s; G.add(m); for (let i = 0; i < 5; i++) { const h = c.bola(.22 * s, [0x3a9d5d, 0x52b788, 0x2d6a4f][i % 3], { seg: 14 }); h.position.set(Math.sin(i * 1.3) * .15 * s, .55 * s + (i % 3) * .14 * s, Math.cos(i * 1.3) * .15 * s); G.add(h); } return c.en(G, x, 0, z); }
function cuadro(c, x, y, z, w, h, fn, ry = 0) { const G = new c.THREE.Group(); const m = c.caja(w + .12, h + .12, .05, 0x3d2b1f, { sombra: false }); G.add(m); const p = c.plano(w, h, c.lienzo(256, Math.round(256 * h / w), fn)); p.position.z = .03; G.add(p); return c.en(G, x, y, z, ry); }
function arbol(c, x, z, s = 1, col = 0x3a9d5d) { const G = new c.THREE.Group(); const t = c.cil(.12 * s, .16 * s, 1.4 * s, 0x7a4b2a); t.position.y = .7 * s; G.add(t); for (let i = 0; i < 3; i++) { const b = c.bola((.7 - i * .12) * s, col, { seg: 16, borde: .02 }); b.position.set((i - 1) * .3 * s, (1.6 + i * .35) * s, (i % 2) * .2 * s); G.add(b); } return c.en(G, x, 0, z); }
function lampara(c, x, y, z, color = 0xfff1c1) { const G = new c.THREE.Group(); const cable = c.cil(.01, .01, 1.5, 0x222222); cable.position.y = .75; G.add(cable); const pan = c.cil(.12, .4, .3, 0x2b2d42, { abierto: true }); G.add(pan); const b = c.bola(.11, color, { emis: color, ei: 2 }); b.position.y = -.1; G.add(b); return c.en(G, x, y, z); }
function estrellas(c, n, z = -20, w = 30, h = 20, y0 = 3) { for (let i = 0; i < n; i++) { const s = c.bola(.03 + r(i) * .05, 0xffffff, { emis: 0xffffff, ei: 3, seg: 6, sombra: false }); c.en(s, (r(i * 3) - .5) * w, y0 + r(i * 7) * h, z - r(i * 5) * 4); } }
function texto2(c, t, x, y, z, o = {}) { const p = c.cartel(t, o); c.en(p, x, y, z, o.ry || 0); return p; }
function rejilla(c, x, y, z, cols, filas, tam, colores, ry = 0) { const G = new c.THREE.Group(); for (let i = 0; i < cols; i++) for (let j = 0; j < filas; j++) { const k = c.caja(tam * .92, tam * .92, .12, colores[(i * 3 + j * 5) % colores.length], { r: .04, sombra: false }); k.position.set((i - (cols - 1) / 2) * tam, j * tam, 0); G.add(k); } return c.en(G, x, y, z, ry); }

export const ESCENARIOS = {
  // 1. Redacción de una revista de 1998
  redaccion(c) {
    sala(c, { suelo: 0x8d99ae, pared: 0xe9d8a6, pared2: 0xd4c391, zocalo: 0x6d597a });
    ventana(c, -2.6, 3, -3.05, 2.2, 1.6, 0x9ad1ff);
    const tablon = c.caja(2.6, 1.6, .06, 0xb08968, { sombra: false }); c.en(tablon, 2.1, 3.1, -3.05);
    for (let i = 0; i < 6; i++) cuadro(c, 1.3 + (i % 3) * .75, 2.75 + Math.floor(i / 3) * .7, -3.0, .5, .5, (x, w, h) => { x.fillStyle = ["#fff", "#ffe8a3", "#cdeafe"][i % 3]; x.fillRect(0, 0, w, h); x.save(); x.translate(10, 10); c.texCarta && 0; x.restore(); x.strokeStyle = "#333"; x.lineWidth = 6; x.beginPath(); for (let k = 0; k < 6; k++) x.lineTo(30 + r(i * 9 + k) * 196, 30 + r(i * 5 + k) * 196); x.stroke(); });
    mesa(c, 0, -.9, 2.6, 1.1, .95, 0xc9a66b);
    const crt = c.caja(.8, .65, .7, 0xe8e1cf, { r: .05, borde: .015 }); c.en(crt, -.7, 1.35, -1.05); const pan = c.plano(.6, .45, 0x2a6f97, { emis: 0x2a6f97, ei: .6 }); c.en(pan, -.7, 1.37, -.69);
    for (let i = 0; i < 4; i++) { const rv = c.caja(.5, .04, .68, [0xff595e, 0xffca3a, 0x1982c4, 0x8ac926][i], { sombra: false }); c.en(rv, .7, 1.02 + i * .04, -.9, r(i) * .3); }
    estanteria(c, -4.2, -2.6, 1.6, 2.4, 0x6d597a, [0xff595e, 0xffca3a, 0x1982c4, 0xf1faee], 0, 3);
    planta(c, 4.2, -2.5);
    return { prota: { x: .2, z: .4 }, npc: { x: 1.9, z: -.1, ry: -.5 }, mesa: { x: .5, y: 1.02, z: -.75 }, luz: { cielo: 0xfff4e0, suelo: 0x6d597a, sol: 0xfff0d6, dir: [-3, 8, 6] } };
  },
  // 2. Sala de subastas
  subasta(c) {
    sala(c, { suelo: 0x5c1a1b, pared: 0x2b1a2f, w: 16, d: 18, fondo: -4 });
    for (const s of [-1, 1]) { const cort = c.caja(2.2, 6, .3, 0xb5172f, { sombra: false }); c.en(cort, s * 6, 3, -3.7); for (let i = 0; i < 6; i++) { const p = c.cil(.12, .12, 6, 0x9b0f25, { seg: 8, sombra: false }); c.en(p, s * 6 + (i - 2.5) * .36, 3, -3.5); } }
    const tarima = c.caja(8, .4, 3.2, 0x3d2b1f, { r: .03 }); c.en(tarima, 0, .2, -2.3);
    const atril = c.caja(.8, 1.2, .6, 0x6f4518, { r: .04, borde: .015 }); c.en(atril, 2.4, 1.0, -2.0);
    const pant = c.caja(3.2, 2.0, .1, 0x111111, { sombra: false }); c.en(pant, -1.2, 3.4, -3.7); const pp = c.plano(3.0, 1.8, 0x1d2b64, { emis: 0x1d2b64, ei: .5 }); c.en(pp, -1.2, 3.4, -3.64);
    for (let f = 0; f < 3; f++) for (let i = 0; i < 6; i++) silla(c, (i - 2.5) * 1.1, 2.6 + f * 1.3, Math.PI, [0xb5172f, 0x9b0f25][f % 2]);
    const pedestal = c.cil(.35, .45, 1.1, 0xf1e9da, { borde: .02 }); c.en(pedestal, -1.0, .95, -2.0);
    const vitrina = c.caja(.8, .8, .8, 0xdff1ff, { op: .25, sombra: false }); c.en(vitrina, -1.0, 1.9, -2.0);
    return { prota: { x: .5, y: .4, z: -1.6 }, npc: { x: 2.4, y: .4, z: -1.5, ry: -.3 }, mesa: { x: -1.0, y: 1.5, z: -2.0 }, luz: { cielo: 0xffd6a5, suelo: 0x2b1a2f, hemi: 1.0, sol: 0xffe0b0, fuerza: 3.2, dir: [2, 10, 5], fondo: 0x120810 } };
  },
  // 3. Salón con chimenea y nieve fuera
  cabana_nieve(c) {
    sala(c, { suelo: 0x7f5539, pared: 0x9c6644, pared2: 0x8a5a3b });
    for (let i = 0; i < 14; i++) { const t = c.cil(.16, .16, 14, 0x7f4f24, { seg: 10, sombra: false }); t.rotation.z = Math.PI / 2; c.en(t, 0, .25 + i * .42, -3.02); }
    ventana(c, -2.4, 3.0, -2.9, 1.9, 1.6, 0xdfefff, { marco: 0x5e3b1e, pintar: (x, w, h) => { for (let i = 0; i < 70; i++) { x.fillStyle = "#fff"; x.beginPath(); x.arc(r(i) * w, r(i + 50) * h, 2 + r(i + 9) * 4, 0, TAU); x.fill(); } x.fillStyle = "#fff"; x.fillRect(0, h * .8, w, h * .2); } });
    const chim = c.caja(2.2, 2.6, .9, 0x8d99ae, { r: .05, borde: .015 }); c.en(chim, 2.3, 1.3, -2.7); const hueco = c.caja(1.2, 1.0, .2, 0x1b1b1b, { sombra: false }); c.en(hueco, 2.3, .7, -2.22);
    const fuego = c.bola(.35, 0xff7b00, { emis: 0xff5400, ei: 2.5, seg: 12, sombra: false }); fuego.scale.set(1, 1.3, .6); c.en(fuego, 2.3, .55, -2.15);
    const luzF = new c.THREE.PointLight(0xff8c42, 6, 7, 1.6); luzF.position.set(2.3, 1, -1.6); c.S.add(luzF);
    const sofa = c.caja(2.2, .6, .9, 0x386641, { r: .12, borde: .015 }); c.en(sofa, -2.4, .4, -1.5); const resp = c.caja(2.2, .8, .3, 0x386641, { r: .12 }); c.en(resp, -2.4, .9, -1.95);
    const alf = c.cil(1.8, 1.8, .03, 0xbc4749, { seg: 40, sombra: false }); c.en(alf, 0, .02, .3);
    mesa(c, -.9, .2, 1.0, .7, .55, 0x6f4518);
    return { prota: { x: .6, z: .6 }, npc: { x: -2.2, z: -.6, ry: .5 }, mesa: { x: -.9, y: .61, z: .2 }, luz: { cielo: 0xffe5c2, suelo: 0x5e3b1e, hemi: 1.2, sol: 0xffc48a, fuerza: 1.8 }, tick: (t) => { fuego.scale.y = 1.3 + Math.sin(t * 11) * .12 + Math.sin(t * 17) * .08; luzF.intensity = 6 + Math.sin(t * 13) * 1.2; } };
  },
  // 4. Habitación de hospital alegre
  hospital(c) {
    sala(c, { suelo: 0xdee2e6, pared: 0xbde0fe, pared2: 0xa2d2ff, zocalo: 0x8ecae6 });
    ventana(c, 2.4, 3.0, -3.05, 2.0, 1.7, 0xfff3b0, { pintar: (x, w, h) => { x.fillStyle = "#ffd23f"; x.beginPath(); x.arc(w * .7, h * .3, 34, 0, TAU); x.fill(); x.fillStyle = "#8ac926"; x.fillRect(0, h * .78, w, h); } });
    const cama = c.caja(1.4, .55, 2.6, 0xffffff, { r: .08, borde: .015 }); c.en(cama, -2.3, .55, -1.3); const sab = c.caja(1.42, .12, 1.6, 0x9bf6ff, { r: .05 }); c.en(sab, -2.3, .86, -.9); const alm = c.caja(1.0, .2, .5, 0xffffff, { r: .1 }); c.en(alm, -2.3, .92, -2.3);
    const cab = c.caja(1.5, 1.2, .12, 0x8ecae6, { r: .05 }); c.en(cab, -2.3, 1.0, -2.65);
    const pie = c.cil(.03, .03, 2.0, 0xadb5bd); c.en(pie, -3.3, 1.0, -.6); const bolsa = c.caja(.25, .35, .08, 0xe9f5ff, { op: .7 }); c.en(bolsa, -3.3, 1.9, -.6);
    for (let i = 0; i < 3; i++) { const gl = c.bola(.3, [0xff4d6d, 0xffd23f, 0x3a86ff][i], { borde: .02 }); c.en(gl, -1.2 + i * .35, 3.0 + r(i) * .4, -2.4); const h = c.cil(.005, .005, 2, 0x666666, { sombra: false }); c.en(h, -1.2 + i * .35, 1.9, -2.4); }
    mesa(c, .6, -1.6, 1.0, .6, .8, 0xf8f9fa);
    planta(c, 4.2, -2.3);
    return { prota: { x: .2, z: .5 }, npc: { x: -1.3, z: -.6, ry: .4 }, mesa: { x: .6, y: .87, z: -1.6 }, luz: { cielo: 0xfff6ea, suelo: 0x5c7cfa, hemi: 1.15, sol: 0xfffbe6, fuerza: 2.0, dir: [5, 8, 4] } };
  },
  // 5. Aula de colegio de los 90
  aula(c) {
    sala(c, { suelo: 0xc8a97e, pared: 0xf1e3c6, pared2: 0xe5d3b3, zocalo: 0x7a9e7e });
    const pizarra = c.caja(4.5, 1.8, .08, 0x2f5d50, { sombra: false }); c.en(pizarra, -.3, 2.6, -3.06); const marco = c.caja(4.7, 2.0, .05, 0x8b5e34, { sombra: false }); c.en(marco, -.3, 2.6, -3.1);
    const tiza = c.plano(4.2, 1.5, c.lienzo(512, 180, (x, w, h) => { x.strokeStyle = "#ffffffcc"; x.lineWidth = 5; x.font = "700 46px Inter"; x.fillStyle = "#ffffffdd"; x.fillText("2 + 2 = 4", 30, 60); x.fillText("Lunes", 330, 60); x.beginPath(); x.moveTo(30, 120); x.lineTo(300, 120); x.stroke(); }));
    c.en(tiza, -.3, 2.6, -3.0);
    const reloj = c.cil(.35, .35, .06, 0xffffff, { borde: .02 }); reloj.rotation.x = Math.PI / 2; c.en(reloj, 3.2, 4.2, -3.0);
    for (let f = 0; f < 2; f++) for (let i = 0; i < 3; i++) { mesa(c, -2.6 + i * 2.6, 1.6 + f * 1.8, 1.2, .7, .75, 0x9c6644, { patas: 0x555b6e }); silla(c, -2.6 + i * 2.6, 2.3 + f * 1.8, Math.PI, 0x3a86ff); }
    ventana(c, -6.85, 3, 0, 2.6, 1.8, 0xa9def9, { ry: Math.PI / 2 });
    mesa(c, 1.6, -1.4, 1.6, .8, .85, 0x6f4518);
    return { prota: { x: -.2, z: .2 }, npc: { x: 2.2, z: -.6, ry: -.6 }, mesa: { x: 1.6, y: .91, z: -1.4 }, luz: { cielo: 0xfff7e6, suelo: 0xc8a97e, sol: 0xfff0d0, dir: [-6, 8, 3] } };
  },
  // 6. Plató de directo con pared de luces
  plato_tv(c) {
    suelo(c, 0x1b1d2a, { w: 16, d: 16 });
    rejilla(c, 0, 0, -3.3, 9, 7, .85, [0xff5d8f, 0x7b2cbf, 0x3a86ff, 0x2ec4b6, 0xffbe0b, 0x1b1d2a]);
    const panel = c.caja(3.2, 1.9, .1, 0x0b0c14, { sombra: false }); c.en(panel, -1.4, 3.6, -3.1); const pp = c.plano(3.0, 1.7, 0xff006e, { emis: 0xff006e, ei: .7 }); c.en(pp, -1.4, 3.6, -3.04);
    texto2(c, "EN DIRECTO", -1.4, 3.6, -3.02, { w: 2.6, h: .6, fondo: "#e63946", color: "#ffffff" });
    mesa(c, .8, -.9, 2.4, 1.0, .95, 0x22223b, { mantel: 0x4a4e69 });
    for (const s of [-1, 1]) { const a = new c.THREE.Mesh(new c.THREE.TorusGeometry(.45, .05, 8, 32), c.mat(0xffffff, { emis: 0xffffff, ei: 2 })); c.en(a, s * 3.4, 2.4, -1.5, s * .5); const p = c.cil(.03, .03, 2.0, 0x333333); c.en(p, s * 3.4, 1.0, -1.5); }
    return { prota: { x: -.3, z: .4 }, npc: { x: 1.8, z: .1, ry: -.4 }, mesa: { x: .8, y: 1.02, z: -.9 }, luz: { cielo: 0xd0c4ff, suelo: 0x1b1d2a, hemi: 1.2, sol: 0xffffff, fuerza: 2.0, fondo: 0x0b0c14 } };
  },
  // 7. Sala de reuniones de los 90
  reunion90(c) {
    sala(c, { suelo: 0x6b705c, pared: 0xd8cfc4, pared2: 0xc9bfb3, zocalo: 0x7f6a5a });
    const pizarra = c.caja(3.0, 1.6, .06, 0xfafafa, { sombra: false }); c.en(pizarra, 1.8, 2.7, -3.05);
    const garabato = c.plano(2.8, 1.4, c.lienzo(400, 200, (x, w, h) => { x.strokeStyle = "#1982c4"; x.lineWidth = 6; x.beginPath(); x.moveTo(20, 170); x.lineTo(120, 110); x.lineTo(220, 130); x.lineTo(370, 30); x.stroke(); x.fillStyle = "#e63946"; x.font = "800 36px Inter"; x.fillText("¿SÍ?", 260, 170); })); c.en(garabato, 1.8, 2.7, -3.0);
    const larga = mesa(c, -.2, -1.1, 4.2, 1.3, .85, 0x8b5e34);
    for (let i = 0; i < 3; i++) silla(c, -1.6 + i * 1.4, -2.1, 0, 0x2b2d42);
    const carro = c.caja(1.0, .8, .7, 0x3d405b, { r: .03 }); c.en(carro, -3.3, .5, -2.2); const tv = c.caja(1.0, .85, .8, 0x2b2b2b, { r: .08, borde: .015 }); c.en(tv, -3.3, 1.35, -2.2); const tp = c.plano(.75, .55, 0x5390d9, { emis: 0x5390d9, ei: .7 }); c.en(tp, -3.3, 1.37, -1.79);
    planta(c, 4.4, -2.4, 1.2);
    ventana(c, -6.85, 3, 0, 2.4, 1.6, 0xbde0fe, { ry: Math.PI / 2 });
    return { prota: { x: .3, z: .5 }, npc: { x: -1.6, z: .2, ry: .5 }, mesa: { x: -.2, y: .91, z: -1.0 }, luz: { cielo: 0xfff5e1, suelo: 0x6b705c, sol: 0xfff1d6, dir: [-4, 9, 5] } };
  },
  // 8. Sótano de partidas con mesa de tapete verde
  sotano(c) {
    sala(c, { suelo: 0x4a4e69, pared: 0x9a3412, pared2: 0x7c2d12 });
    for (let j = 0; j < 14; j++) for (let i = 0; i < 12; i++) { const l = c.caja(1.1, .32, .05, (i + j) % 3 ? 0xb45309 : 0x9a3412, { sombra: false }); c.en(l, -6.3 + i * 1.16 + (j % 2) * .58, .2 + j * .36, -3.06); }
    const mesaR = c.cil(1.5, 1.5, .12, 0x2d6a4f, { seg: 40, borde: .015 }); c.en(mesaR, 0, .9, -1.0); const pata = c.cil(.15, .3, .9, 0x3d2b1f); c.en(pata, 0, .45, -1.0);
    lampara(c, 0, 3.3, -1.0, 0xffd6a5); const luzL = new c.THREE.PointLight(0xffc078, 7, 8, 1.4); luzL.position.set(0, 3.0, -1.0); c.S.add(luzL);
    estanteria(c, -3.8, -2.6, 2.2, 2.6, 0x3d2b1f, [0xe63946, 0x457b9d, 0xf1faee, 0xffb703, 0x2a9d8f], 0, 8);
    for (let i = 0; i < 4; i++) { const d = c.caja(.18, .18, .18, 0xffffff, { r: .03, borde: .02 }); c.en(d, -.6 + i * .3, 1.06, -.4 + (i % 2) * .2, i); }
    return { prota: { x: .9, z: .5, ry: -.2 }, npc: { x: -1.6, z: -.2, ry: .7 }, mesa: { x: 0, y: .97, z: -1.0 }, luz: { cielo: 0xffd8a8, suelo: 0x2b2d42, hemi: .8, sol: 0xffc078, fuerza: 1.3, dir: [1, 9, 3] } };
  },
  // 9. Hamburguesería de barrio
  hamburgueseria(c) {
    sala(c, { suelo: 0xffffff, pared: 0xfff3b0, pared2: 0xffe169, w: 14 });
    for (let i = 0; i < 12; i++) for (let j = 0; j < 12; j++) if ((i + j) % 2) { const b = c.caja(1.16, .01, 1.16, 0x22223b, { sombra: false }); c.en(b, -6.4 + i * 1.16, .005, -3 + j * 1.16); }
    const mostr = c.caja(5, 1.1, .9, 0xe63946, { r: .05, borde: .015 }); c.en(mostr, 0, .55, -2.3); const enc = c.caja(5.1, .08, 1.0, 0xf1faee); c.en(enc, 0, 1.13, -2.3);
    for (let i = 0; i < 3; i++) { const m = c.caja(1.4, .9, .06, 0x1d3557, { sombra: false }); c.en(m, -1.6 + i * 1.6, 3.4, -3.05); const t = c.plano(1.25, .75, c.lienzo(256, 160, (x, w, h) => { x.fillStyle = "#1d3557"; x.fillRect(0, 0, w, h); x.fillStyle = "#ffd23f"; x.font = "800 30px Inter"; ["MENÚ " + (i + 1), "Burger", "Patatas"].forEach((l, k) => x.fillText(l, 16, 40 + k * 46)); })); c.en(t, -1.6 + i * 1.6, 3.4, -3.0); }
    const neon = texto2(c, "BURGER", 2.6, 2.3, -3.0, { w: 1.6, h: .45, fondo: "#e63946", color: "#fff1c1" });
    for (const s of [-1, 1]) { const b = c.caja(1.6, .5, .8, 0xe63946, { r: .1 }); c.en(b, s * 3.6, .35, .6); const t = mesa(c, s * 3.6, 1.5, 1.2, .8, .8, 0xf1faee, { patas: 0xadb5bd }); }
    return { prota: { x: .2, z: -.8 }, npc: { x: -.6, z: -3.0, ry: 0 }, mesa: { x: 1.0, y: 1.17, z: -2.2 }, luz: { cielo: 0xfffbe6, suelo: 0xe63946, hemi: 1.6, sol: 0xffffff, fuerza: 2.2 } };
  },
  // 10. Pasillo de supermercado
  supermercado(c) {
    suelo(c, 0xe9ecef, { w: 16, d: 20 });
    const fondo = pared(c, 0xf8f9fa, 0, -6, 16, 6);
    for (const s of [-1, 1]) for (let k = 0; k < 2; k++) { const e = estanteria(c, s * 2.6, -1 - k * 3.2, 2.8, 2.4, 0xdee2e6, [0xe63946, 0xffb703, 0x219ebc, 0x8ac926, 0xff70a6, 0xf8f9fa], s * Math.PI / 2, 20 + s * 7 + k); }
    for (let i = 0; i < 4; i++) { const l = c.caja(2.2, .06, .3, 0xffffff, { emis: 0xffffff, ei: 2, sombra: false }); c.en(l, 0, 4.4, 2 - i * 2.4); }
    const expo = c.caja(1.4, 1.6, .6, 0xffb703, { r: .05, borde: .015 }); c.en(expo, 0, .8, -3.4); texto2(c, "CARTAS", 0, 1.95, -3.05, { w: 1.2, h: .35, fondo: "#1d3557", color: "#ffd23f" });
    const carro = new c.THREE.Group(); const cesta = c.caja(.9, .55, 1.2, 0xadb5bd, { op: .7 }); cesta.position.y = .8; carro.add(cesta); for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const rd = c.bola(.08, 0x222222); rd.position.set(a * .35, .08, b * .5); carro.add(rd); } c.en(carro, -1.0, 0, .6, .4);
    return { prota: { x: .3, z: .4 }, npc: { x: 1.4, z: -1.6, ry: -.5 }, mesa: { x: 0, y: 1.62, z: -3.4 }, luz: { cielo: 0xf1f7ff, suelo: 0xadb5bd, hemi: 1.9, sol: 0xffffff, fuerza: 1.8, dir: [0, 10, 3], fondo: 0xf8f9fa } };
  },
  // 11. Desván con vigas y polvo
  desvan(c) {
    suelo(c, 0x7f5539, { w: 14, d: 14 });
    for (const s of [-1, 1]) { const t = c.caja(6.5, .2, 5, 0x6f4518, { sombra: false }); t.rotation.z = s * .55; c.en(t, s * 3.6, 4.3, -1.0); }
    for (let i = 0; i < 3; i++) { const v = c.caja(.22, .22, 7, 0x5e3b1e, { sombra: false }); v.rotation.y = Math.PI / 2; c.en(v, 0, 5.4, -3 + i * 1.0); }
    pared(c, 0x8d6346, 0, -3.3, 12, 6);
    const ojo = c.cil(.7, .7, .1, 0xfff1c1, { emis: 0xffe8a3, ei: 1.5, sombra: false }); ojo.rotation.x = Math.PI / 2; c.en(ojo, 0, 3.4, -3.15);
    const haz = c.cil(.7, 1.6, 4.5, 0xfff1c1, { op: .12, sombra: false, abierto: true }); haz.material.depthWrite = false; haz.rotation.x = -.55; c.en(haz, 0, 2.1, -1.6);
    for (let i = 0; i < 7; i++) { const b = c.caja(.6 + r(i) * .5, .4 + r(i + 3) * .4, .6, [0xc9a66b, 0xb08968, 0xa47148][i % 3], { r: .02, borde: .012 }); c.en(b, -3.2 + (i % 4) * .7, .25 + Math.floor(i / 4) * .55, -2.4 + r(i + 7) * .4, r(i) * .5); }
    const baul = c.caja(1.4, .7, .8, 0x6a4c93, { r: .05, borde: .015 }); c.en(baul, 2.2, .35, -1.6, -.2); const tapa = c.caja(1.42, .2, .82, 0x5a3e83, { r: .05 }); c.en(tapa, 2.2, .8, -1.6, -.2);
    return { prota: { x: .3, z: .7 }, npc: { x: -1.4, z: .1, ry: .5 }, mesa: { x: 2.2, y: .92, z: -1.4 }, luz: { cielo: 0xffd8a8, suelo: 0x3d2b1f, hemi: .9, sol: 0xffe0a8, fuerza: 2.4, dir: [0, 7, -6], fondo: 0x2b1a12 } };
  },
  // 12. Parque con árboles y banco
  parque(c) {
    suelo(c, 0x80b918, { w: 40, d: 40 });
    const camino = c.caja(3, .02, 40, 0xe9c46a, { sombra: false }); c.en(camino, -1, .01, 0, .3);
    for (let i = 0; i < 9; i++) arbol(c, (r(i) - .5) * 18, -4 - r(i + 4) * 8, .9 + r(i + 2) * .6, [0x2d6a4f, 0x40916c, 0x52b788][i % 3]);
    const banco = new c.THREE.Group(); for (let i = 0; i < 3; i++) { const l = c.caja(2.0, .07, .16, 0xbc6c25); l.position.set(0, .55, -.2 + i * .2); banco.add(l); } for (let i = 0; i < 2; i++) { const l = c.caja(2.0, .16, .06, 0xbc6c25); l.position.set(0, .85 + i * .22, -.35); banco.add(l); } for (const s of [-1, 1]) { const p = c.caja(.08, .55, .5, 0x283618); p.position.set(s * .85, .27, -.1); banco.add(p); } c.en(banco, 2.2, 0, -1.4, -.2);
    const farola = c.cil(.06, .08, 3.6, 0x283618); c.en(farola, 3.8, 1.8, -2.2); const bombi = c.bola(.2, 0xfff1c1, { emis: 0xfff1c1, ei: 1.5 }); c.en(bombi, 3.8, 3.7, -2.2);
    for (let i = 0; i < 4; i++) { const n = c.bola(.9 + r(i) * .6, 0xffffff, { seg: 14, sombra: false }); n.scale.y = .5; c.en(n, -6 + i * 4.5, 7 + r(i + 1) * 1.5, -14); }
    return { prota: { x: 0, z: .3 }, npc: { x: 1.8, z: -.6, ry: -.5 }, mesa: { x: 2.2, y: .6, z: -1.3 }, luz: { cielo: 0xbde0fe, suelo: 0x80b918, hemi: 1.7, sol: 0xfff1d0, fuerza: 2.8, dir: [6, 10, 4], fondo: 0x8ecae6 } };
  },
  // 13. Tienda de cartas de barrio
  tienda(c) {
    sala(c, { suelo: 0x6c584c, pared: 0x2a9d8f, pared2: 0x264653 });
    for (let k = 0; k < 3; k++) estanteria(c, -3.6 + k * 2.2, -2.8, 2.0, 2.6, 0x3d2b1f, [0xe63946, 0xffb703, 0x8338ec, 0x3a86ff, 0xfb5607, 0xff006e], 0, 30 + k);
    const mostr = c.caja(3.4, 1.0, .9, 0x3d2b1f, { r: .03, borde: .015 }); c.en(mostr, .9, .5, -.9); const cristal = c.caja(3.3, .05, .85, 0xcaf0f8, { op: .5 }); c.en(cristal, .9, 1.03, -.9);
    for (let i = 0; i < 6; i++) { const ct = c.carta(i + 40, { esc: .5 }); ct.rotation.x = -Math.PI / 2; c.en(ct, -.3 + i * .45, .92, -.9); }
    texto2(c, "ABIERTO", 3.6, 3.4, -3.05, { w: 1.6, h: .45, fondo: "#2ec27e", color: "#ffffff" });
    const caja1 = c.cajaSobres({ texto: "36 SOBRES" }); c.en(caja1, 2.2, 1.06, -1.0, -.3);
    return { prota: { x: -.6, z: .7, ry: .2 }, npc: { x: 1.4, z: -1.9, ry: 0 }, mesa: { x: .4, y: 1.06, z: -.8 }, luz: { cielo: 0xfff1e6, suelo: 0x264653, sol: 0xfff0d6, fuerza: 2.2 } };
  },
  // 14. Dormitorio de dos hermanos con litera, de noche
  dormitorio(c) {
    sala(c, { suelo: 0x9c6644, pared: 0x5e60ce, pared2: 0x5390d9 });
    ventana(c, 2.6, 3.0, -3.05, 1.8, 1.6, 0x0b1030, { brillo: .5, pintar: (x, w, h) => { for (let i = 0; i < 40; i++) { x.fillStyle = "#fff"; x.fillRect(r(i) * w, r(i + 40) * h, 3, 3); } x.fillStyle = "#ffe29a"; x.beginPath(); x.arc(w * .3, h * .3, 28, 0, TAU); x.fill(); } });
    const lit = new c.THREE.Group(); for (const y of [.5, 1.9]) { const cm = c.caja(1.2, .25, 2.3, 0xffffff, { r: .05 }); cm.position.y = y; lit.add(cm); const sab = c.caja(1.22, .12, 1.4, y > 1 ? 0xff006e : 0xffbe0b, { r: .04 }); sab.position.set(0, y + .17, .4); lit.add(sab); } for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const p = c.caja(.1, 2.8, .1, 0x8d5a3b); p.position.set(a * .6, 1.4, b * 1.15); lit.add(p); } c.en(lit, -2.8, 0, -1.6);
    mesa(c, 1.2, -2.2, 1.6, .7, .8, 0xffffff); const lamp = c.bola(.18, 0xfff1c1, { emis: 0xffd166, ei: 2 }); c.en(lamp, 1.8, 1.15, -2.3); const luzL = new c.THREE.PointLight(0xffd166, 4, 6, 1.5); luzL.position.set(1.8, 1.5, -2.0); c.S.add(luzL);
    for (let i = 0; i < 3; i++) cuadro(c, -.6 + i * 1.1, 3.4, -3.05, .8, 1.0, (x, w, h) => { x.fillStyle = ["#ff006e", "#ffbe0b", "#3a86ff"][i]; x.fillRect(0, 0, w, h); x.save(); x.translate(w * .15, h * .2); c.texCarta; x.restore(); x.fillStyle = "#fff"; x.beginPath(); x.arc(w / 2, h / 2, w * .25, 0, TAU); x.fill(); });
    const alf = c.cil(1.4, 1.4, .03, 0x80ffdb, { seg: 32, sombra: false }); c.en(alf, .3, .02, .3);
    return { prota: { x: .3, z: .4 }, npc: { x: -1.5, z: -.1, ry: .5 }, mesa: { x: .9, y: .87, z: -2.2 }, luz: { cielo: 0x9fa8ff, suelo: 0x3f37c9, hemi: 1.0, sol: 0xb8c0ff, fuerza: 1.4, fondo: 0x0b1030 } };
  },
  // 15. Playa al atardecer
  playa(c) {
    suelo(c, 0xf4d58d, { w: 40, d: 40 });
    const mar = new c.THREE.Mesh(new c.THREE.PlaneGeometry(60, 30, 60, 30), c.mat(0x00b4d8)); mar.rotation.x = -Math.PI / 2; mar.position.set(0, .05, -19); c.S.add(mar);
    const sol = c.bola(2.2, 0xffd166, { emis: 0xff9e00, ei: 2, sombra: false }); c.en(sol, 4, 3.5, -34);
    const som = new c.THREE.Group(); const palo = c.cil(.04, .04, 2.6, 0xffffff); palo.position.y = 1.3; som.add(palo); const tela = new c.THREE.Mesh(new c.THREE.ConeGeometry(1.4, .6, 10), c.mat(0xff5d8f)); tela.position.y = 2.6; som.add(tela); c.en(som, -2.5, 0, -1.6);
    const toalla = c.caja(1.0, .02, 1.9, 0x3a86ff, { sombra: false }); c.en(toalla, -1.6, .02, -.6, .3);
    for (let i = 0; i < 5; i++) { const conc = c.bola(.08, 0xffe5ec, { seg: 8 }); c.en(conc, -1 + r(i) * 4, .05, .6 + r(i + 3) * 1.5); }
    const cubo = c.cil(.18, .14, .3, 0xff006e); c.en(cubo, 1.6, .15, .3);
    return { prota: { x: .2, z: .3 }, npc: { x: 1.8, z: -.8, ry: -.4 }, mesa: { x: .9, y: .02, z: -.6 }, luz: { cielo: 0xffcdb2, suelo: 0xf4d58d, hemi: 1.5, sol: 0xffb07c, fuerza: 2.8, dir: [3, 5, -8], fondo: 0xffb4a2, niebla: [0xffb4a2, 20, 45] },
      tick: (t) => { const p = mar.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i); p.setZ(i, Math.sin(x * .6 + t * 1.5) * .08 + Math.cos(y * .8 + t) * .06); } p.needsUpdate = true; } };
  },
  // 16. Lavandería automática
  lavanderia(c) {
    sala(c, { suelo: 0xdee2e6, pared: 0x90e0ef, pared2: 0x48cae4, zocalo: 0x0077b6 });
    const tambores = [];
    for (let i = 0; i < 5; i++) { const m = c.caja(1.0, 1.1, .9, 0xf8f9fa, { r: .06, borde: .015 }); c.en(m, -3.4 + i * 1.15, .55, -2.6); const ojo = c.cil(.34, .34, .06, 0x48cae4, { op: .7 }); ojo.rotation.x = Math.PI / 2; c.en(ojo, -3.4 + i * 1.15, .55, -2.12); const ropa = c.caja(.35, .35, .02, [0xff006e, 0xffbe0b, 0x8338ec][i % 3], { sombra: false }); c.en(ropa, -3.4 + i * 1.15, .55, -2.14); tambores.push(ropa); }
    for (let i = 0; i < 5; i++) { const m = c.caja(1.0, 1.0, .9, 0xe9ecef, { r: .06 }); c.en(m, -3.4 + i * 1.15, 1.65, -2.6); }
    const banco = c.caja(2.4, .45, .6, 0xff9f1c, { r: .05 }); c.en(banco, 2.8, .25, -.4, -.3);
    const cesto = c.cil(.35, .28, .5, 0xffffff, { borde: .02 }); c.en(cesto, 1.2, .25, -.6);
    texto2(c, "LAVANDERÍA", 0, 3.6, -3.05, { w: 3.0, h: .55, fondo: "#0077b6", color: "#ffffff" });
    return { prota: { x: .3, z: .5 }, npc: { x: 2.6, z: -.3, ry: -.3 }, mesa: { x: 1.2, y: .52, z: -.6 }, luz: { cielo: 0xeafcff, suelo: 0x0077b6, hemi: 1.7, sol: 0xffffff, fuerza: 2.0 }, tick: (t) => tambores.forEach((m, i) => m.rotation.z = t * (2 + i * .5)) };
  },
  // 17. Gimnasio del colegio con torneo
  gimnasio(c) {
    suelo(c, 0xd4a373, { w: 20, d: 20 });
    for (let i = -3; i <= 3; i++) { const l = c.caja(.06, .01, 20, 0xffffff, { sombra: false }); c.en(l, i * 3, .006, 0); }
    const circ = new c.THREE.Mesh(new c.THREE.RingGeometry(1.6, 1.68, 48), c.mat(0xffffff)); circ.rotation.x = -Math.PI / 2; c.en(circ, 0, .008, .5);
    pared(c, 0xcad2c5, 0, -4, 20, 12);
    for (let f = 0; f < 4; f++) { const g = c.caja(14, .35, .7, 0x7f8c8d); c.en(g, 0, .2 + f * .45, -3.4 + f * -.0, 0); g.position.z = -3.6 + f * .0; g.position.y = .2 + f * .45; g.scale.z = 1; }
    const tablero = c.caja(1.8, 1.1, .08, 0xffffff, { borde: .015 }); c.en(tablero, 0, 4.2, -3.8); const aro = new c.THREE.Mesh(new c.THREE.TorusGeometry(.3, .03, 8, 24), c.mat(0xff6b35)); aro.rotation.x = Math.PI / 2; c.en(aro, 0, 3.75, -3.45);
    texto2(c, "TORNEO", -3.6, 3.2, -3.85, { w: 2.4, h: .6, fondo: "#ffbe0b", color: "#1a1222" });
    for (let i = 0; i < 3; i++) mesa(c, -3 + i * 3, -1.4, 1.6, .9, .8, 0x2b2d42, { mantel: 0x2d6a4f });
    return { prota: { x: -.2, z: .4 }, npc: { x: 1.6, z: -.5, ry: -.5 }, mesa: { x: 0, y: .92, z: -1.4 }, luz: { cielo: 0xfff8e7, suelo: 0xd4a373, hemi: 1.6, sol: 0xffffff, fuerza: 2.0, dir: [2, 12, 4], fondo: 0xcad2c5 } };
  },
  // 18. Calle con camión de mudanza
  mudanza(c) {
    suelo(c, 0x6c757d, { w: 40, d: 40 });
    const acera = c.caja(30, .18, 3, 0xced4da); c.en(acera, 0, .09, -2.6);
    const fach = pared(c, 0xf4a261, 0, -4.2, 30, 9);
    for (let i = 0; i < 6; i++) for (let j = 0; j < 2; j++) ventana(c, -6 + i * 2.4, 2.6 + j * 2.6, -4.08, 1.1, 1.5, 0x8ecae6, { marco: 0xffffff, brillo: .5 });
    const puerta = c.caja(1.3, 2.3, .1, 0x6d4c41, { sombra: false }); c.en(puerta, 1.2, 1.15, -4.05);
    const cam = new c.THREE.Group(); const caj = c.caja(2.4, 2.2, 4.6, 0xf8f9fa, { r: .08, borde: .015 }); caj.position.set(0, 1.5, 0); cam.add(caj); const cab = c.caja(2.3, 1.6, 1.5, 0x3a86ff, { r: .15, borde: .015 }); cab.position.set(0, 1.2, 3.0); cam.add(cab); for (const [a, b] of [[-1, -1.5], [1, -1.5], [-1, 3], [1, 3]]) { const rd = c.cil(.4, .4, .3, 0x222222); rd.rotation.z = Math.PI / 2; rd.position.set(a * 1.15, .4, b); cam.add(rd); } c.en(cam, -3.6, 0, -.4, .2);
    for (let i = 0; i < 5; i++) { const b = c.caja(.6, .5, .6, 0xc9a66b, { r: .02, borde: .012 }); c.en(b, 1.6 + (i % 3) * .62, .43 + Math.floor(i / 3) * .5, -1.8, r(i) * .3); }
    return { prota: { x: .3, z: .6 }, npc: { x: 2.4, z: -.4, ry: -.6 }, mesa: { x: 2.2, y: 1.2, z: -1.7 }, luz: { cielo: 0xcaf0f8, suelo: 0x6c757d, hemi: 1.6, sol: 0xfff3e0, fuerza: 2.8, dir: [6, 10, 6], fondo: 0x90e0ef } };
  },
  // 19. Mercadillo con toldos
  mercadillo(c) {
    suelo(c, 0xadb5bd, { w: 40, d: 40 });
    for (let k = 0; k < 3; k++) { const x = -4 + k * 4; mesa(c, x, -1.8, 2.6, 1.0, .8, 0x8d6346, { mantel: [0xffbe0b, 0x3a86ff, 0xff006e][k] });
      for (let i = 0; i < 6; i++) { const t = c.caja(.44, .5, .08, i % 2 ? [0xff006e, 0xffbe0b, 0x3a86ff][k] : 0xffffff, { sombra: false }); t.rotation.x = .25; c.en(t, x - 1.1 + i * .44, 3.0, -1.4); }
      for (let s of [-1, 1]) { const p = c.cil(.04, .04, 3, 0x6c584c); c.en(p, x + s * 1.3, 1.5, -1.2); }
      for (let i = 0; i < 4; i++) { const o = c.caja(.35, .25 + r(i + k) * .3, .35, [0xe63946, 0x8ac926, 0xffd23f, 0x9d4edd][(i + k) % 4], { r: .03 }); c.en(o, x - .9 + i * .6, .97, -1.9); } }
    for (let i = 0; i < 16; i++) { const b = c.bola(.07, [0xffd23f, 0xff5d8f, 0x80ffdb][i % 3], { emis: [0xffd23f, 0xff5d8f, 0x80ffdb][i % 3], ei: 1.5, seg: 8, sombra: false }); c.en(b, -7 + i * .9, 3.9 + Math.sin(i * .7) * .2, -2.5); }
    pared(c, 0xe5989b, 0, -5, 30, 7);
    const caja2 = c.caja(.7, .45, .5, 0xa47148, { r: .02, borde: .012 }); c.en(caja2, 0.4, 1.02, -1.8);
    return { prota: { x: .3, z: .6 }, npc: { x: .3, z: -2.8, ry: 0 }, mesa: { x: .4, y: 1.25, z: -1.8 }, luz: { cielo: 0xfff1e6, suelo: 0x8d99ae, hemi: 1.6, sol: 0xffe8c2, fuerza: 2.6, dir: [-5, 10, 5], fondo: 0xffcad4 } };
  },
  // 20. Andén de estación
  anden(c) {
    suelo(c, 0x495057, { w: 40, d: 40 });
    const and = c.caja(30, .6, 5, 0xadb5bd); c.en(and, 0, .3, .5); const linea = c.caja(30, .02, .2, 0xffd23f, { sombra: false }); c.en(linea, 0, .61, -1.7);
    for (const z of [-2.8, -3.8]) { const v = c.caja(30, .1, .15, 0x6c757d); c.en(v, 0, .05, z); }
    const tren = new c.THREE.Group(); const cu = c.caja(12, 2.6, 2.6, 0xe63946, { r: .2, borde: .012 }); cu.position.y = 1.7; tren.add(cu); for (let i = 0; i < 6; i++) { const v = c.plano(1.2, .8, 0xcaf0f8, { emis: 0x90e0ef, ei: .5 }); v.position.set(-5 + i * 2, 2.2, 1.31); tren.add(v); } const fr = c.caja(12.02, .25, 2.62, 0xffffff); fr.position.y = 1.2; tren.add(fr); c.en(tren, -1.5, 0, -3.3);
    for (const s of [-1, 1]) { const col = c.cil(.15, .15, 4, 0x343a40); c.en(col, s * 3.4, 2.6, .2); }
    const techo = c.caja(30, .2, 5, 0xced4da, { sombra: false }); c.en(techo, 0, 5.4, .5);
    const reloj = c.cil(.4, .4, .1, 0xffffff, { borde: .02 }); reloj.rotation.x = Math.PI / 2; c.en(reloj, -3.4, 3.9, -1.2);
    const banco = c.caja(1.8, .45, .5, 0x2b2d42, { r: .05 }); c.en(banco, 2.4, .85, 1.6);
    return { prota: { x: -.3, y: .6, z: .7 }, npc: { x: 1.6, y: .6, z: .2, ry: -.5 }, mesa: { x: 2.4, y: 1.08, z: 1.6 }, luz: { cielo: 0xe0e1dd, suelo: 0x495057, hemi: 1.5, sol: 0xfff3e0, fuerza: 2.2, dir: [5, 10, 7], fondo: 0xa9d6e5 }, tick: (t, idx) => { tren.position.x = -1.5 + (idx === 0 ? 0 : 0); } };
  },
  // 21. Bosque de noche con tienda de campaña y hoguera
  bosque_noche(c) {
    suelo(c, 0x1b4332, { w: 40, d: 40 });
    for (let i = 0; i < 14; i++) { const x = (r(i) - .5) * 20, z = -3 - r(i + 9) * 10; const G = new c.THREE.Group(); const t = c.cil(.12, .16, 1.2, 0x4a2c16); t.position.y = .6; G.add(t); for (let k = 0; k < 3; k++) { const cono = new c.THREE.Mesh(new c.THREE.ConeGeometry(1.1 - k * .25, 1.4, 10), c.mat(0x2d6a4f)); cono.castShadow = true; cono.position.y = 1.5 + k * .8; G.add(cono); } G.scale.setScalar(1 + r(i + 4) * .8); c.en(G, x, 0, z); }
    const tienda = new c.THREE.Mesh(new c.THREE.ConeGeometry(1.6, 1.9, 4), c.mat(0xff9f1c, { emis: 0xff9f1c, ei: .35 })); tienda.castShadow = true; c.en(tienda, -2.4, .95, -1.6, Math.PI / 4);
    const hog = new c.THREE.Group(); for (let i = 0; i < 6; i++) { const l = c.cil(.07, .07, .8, 0x5e3b1e); l.rotation.z = Math.PI / 2; l.rotation.y = i * Math.PI / 3; l.position.y = .08; hog.add(l); } const fuego = c.bola(.35, 0xff6d00, { emis: 0xff5400, ei: 3, seg: 12, sombra: false }); fuego.scale.set(1, 1.6, 1); fuego.position.y = .45; hog.add(fuego); c.en(hog, 1.2, 0, -.6);
    const luzF = new c.THREE.PointLight(0xff8c42, 9, 10, 1.4); luzF.position.set(1.2, 1.0, -.6); c.S.add(luzF);
    const luna = c.bola(1.2, 0xfff3c4, { emis: 0xfff3c4, ei: 1.6, sombra: false }); c.en(luna, -6, 9, -22);
    estrellas(c, 90, -18, 40, 14, 4);
    const tronco = c.cil(.3, .3, 1.8, 0x6f4518); tronco.rotation.z = Math.PI / 2; c.en(tronco, 1.0, .3, .7);
    return { prota: { x: .2, z: .6 }, npc: { x: 2.4, z: -.2, ry: -.7 }, mesa: { x: 1.0, y: .62, z: .7 }, luz: { cielo: 0x3a4a8c, suelo: 0x081c15, hemi: .9, sol: 0x9fb4ff, fuerza: 1.0, dir: [-4, 9, -6], fondo: 0x0b1026, niebla: [0x0b1026, 14, 34] }, tick: (t) => { fuego.scale.y = 1.6 + Math.sin(t * 12) * .2 + Math.sin(t * 19) * .1; luzF.intensity = 9 + Math.sin(t * 14) * 1.6; } };
  },
};
