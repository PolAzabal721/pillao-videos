// Motor 3D de las historias de Pillao Cartas (dic 2026). Three.js con sombreado de dibujo animado, personajes de palo con sudadera,
// accesorios de cartas (sobres, cartas brillantes, cajas, latas…), iconos que saltan y subtítulos por palabra.
// Determinista: window.renderAt(t) pinta el instante t en el canvas #c (1080x1920). Datos en window.DATOS y voz en window.VOZ.
import * as THREE from "./three.module.js";
import { RoundedBoxGeometry } from "./RoundedBoxGeometry.js";
import { RoomEnvironment } from "./RoomEnvironment.js";
import { ESCENARIOS } from "./escenarios.js";

const W = 1080, H = 1920, FPS = 30;
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t, sg = (t, a, b) => cl((t - a) / (b - a));
const eo = x => 1 - Math.pow(1 - x, 3), eio = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const eb = x => { const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const TAU = Math.PI * 2;
function rnd(n) { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

// ---------------- renderer ----------------
const gl = document.createElement("canvas"); gl.width = W; gl.height = H;
const R = new THREE.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true });
R.setPixelRatio(1); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.05;
const cv = document.getElementById("c"), g = cv.getContext("2d");
const S = new THREE.Scene(), CAM = new THREE.PerspectiveCamera(42, W / H, .05, 200);
{ const pm = new THREE.PMREMGenerator(R); S.environment = pm.fromScene(new RoomEnvironment(), .04).texture; S.environmentIntensity = .9; }

// sombreado de dibujo animado: 3 tonos
const GRAD = (() => { const d = new Uint8Array([110, 110, 110, 255, 185, 185, 185, 255, 255, 255, 255, 255]); const t = new THREE.DataTexture(d, 3, 1); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();
const MATS = {};
export function mat(c, o = {}) {
  const k = c + JSON.stringify(o); if (MATS[k] && !o.unico) return MATS[k];
  const m = o.metal ? new THREE.MeshStandardMaterial({ color: c, metalness: o.metal, roughness: o.rough ?? .3, emissive: o.emis || 0x000000, emissiveIntensity: o.ei ?? 1 })
    : new THREE.MeshToonMaterial({ color: c, gradientMap: GRAD, emissive: o.emis || 0x000000, emissiveIntensity: o.ei ?? 1, transparent: !!o.op, opacity: o.op ?? 1 });
  if (o.map) m.map = o.map;
  return (MATS[k] = m);
}
const NEGRO = new THREE.MeshBasicMaterial({ color: 0x15101f, side: THREE.BackSide });
export function contorno(mesh, w = .035) { const o = new THREE.Mesh(mesh.geometry, NEGRO); o.scale.setScalar(1 + w / Math.max(.1, mesh.geometry.boundingSphere?.radius || (mesh.geometry.computeBoundingSphere(), mesh.geometry.boundingSphere.radius))); mesh.add(o); return mesh; }
export function caja(w, h, d, c, o = {}) { const m = new THREE.Mesh(o.r ? new RoundedBoxGeometry(w, h, d, 3, o.r) : new THREE.BoxGeometry(w, h, d), o.m || mat(c, o)); m.castShadow = o.sombra !== false; m.receiveShadow = true; if (o.borde) contorno(m, o.borde); return m; }
export function cil(rt, rb, h, c, o = {}) { const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, o.seg || 24, 1, !!o.abierto), o.m || mat(c, o)); m.castShadow = o.sombra !== false; m.receiveShadow = true; if (o.borde) contorno(m, o.borde); return m; }
export function bola(r, c, o = {}) { const m = new THREE.Mesh(new THREE.SphereGeometry(r, o.seg || 28, o.seg ? o.seg / 2 : 18), o.m || mat(c, o)); m.castShadow = o.sombra !== false; m.receiveShadow = true; if (o.borde) contorno(m, o.borde); return m; }
export function en(obj, x, y, z, ry = 0, padre = S) { obj.position.set(x, y, z); obj.rotation.y = ry; padre.add(obj); return obj; }
export function plano(w, h, mapOrColor, o = {}) {
  const m = typeof mapOrColor === "number" || typeof mapOrColor === "string" ? mat(mapOrColor, o) : new THREE.MeshBasicMaterial({ map: mapOrColor, transparent: true, side: o.doble ? THREE.DoubleSide : THREE.FrontSide, blending: o.suma ? THREE.AdditiveBlending : THREE.NormalBlending, depthWrite: !o.suma, opacity: o.op ?? 1, toneMapped: false });
  const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); p.receiveShadow = !o.suma; return p;
}
export function lienzo(w, h, fn) { const c = document.createElement("canvas"); c.width = w; c.height = h; const x = c.getContext("2d"); fn(x, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; }

// ---------------- personaje (cabeza grande, sudadera, brazos y piernas de palo) ----------------
const PIEL = 0xf2c79a;
export class Persona {
  constructor(o = {}) {
    this.o = o; const G = this.g = new THREE.Group(); this.pose = "quieto"; this.poseAnt = "quieto"; this.tPose = -9; this.cara = o.cara || "feliz";
    const ropa = o.ropa ?? 0x2b3fd1, palo = o.palo ?? 0x1f2a6e;
    // cuerpo: sudadera con capucha y cordones
    const cuerpo = this.cuerpo = new THREE.Group(); cuerpo.position.y = 1.18; G.add(cuerpo);
    const tronco = new THREE.Mesh(new THREE.CapsuleGeometry(.34, .42, 8, 20), mat(ropa)); tronco.castShadow = true; tronco.scale.set(1, 1, .82); contorno(tronco, .03); cuerpo.add(tronco);
    if (o.vestido) { const v = cil(.26, .5, .55, ropa, { seg: 28 }); v.position.y = -.42; cuerpo.add(v); }
    const capucha = new THREE.Mesh(new THREE.TorusGeometry(.2, .07, 10, 24), mat(ropa)); capucha.position.set(0, .4, -.08); capucha.rotation.x = 1.25; cuerpo.add(capucha);
    if (!o.sinCordones) for (const s of [-1, 1]) { const c = cil(.012, .012, .2, 0xffffff, { sombra: false }); c.position.set(s * .07, .2, .29); cuerpo.add(c); const p = bola(.022, 0xffffff, { sombra: false }); p.position.set(s * .07, .09, .29); cuerpo.add(p); }
    if (o.dibujo) { const d = plano(.3, .3, lienzo(128, 128, o.dibujo), { suma: false }); d.position.set(0, .02, .29); cuerpo.add(d); }
    // cabeza
    const cab = this.cab = new THREE.Group(); cab.position.y = 2.02; G.add(cab);
    const cr = bola(.5, o.piel ?? PIEL, { seg: 36 }); contorno(cr, .03); cab.add(cr);
    this.pelo(cab, o);
    // cara
    const caraG = this.caraG = new THREE.Group(); cab.add(caraG);
    const NEG = mat(0x1a1222);
    this.ojos = []; this.ojosArco = [];
    for (const s of [-1, 1]) {
      const a = new THREE.Mesh(new THREE.TorusGeometry(.065, .018, 8, 16, Math.PI), NEG); a.position.set(s * .17, .05, .47); a.rotation.z = 0; caraG.add(a); this.ojosArco.push(a);
      const e = bola(.055, 0x1a1222, { sombra: false }); e.position.set(s * .17, .05, .455); e.scale.z = .5; caraG.add(e); this.ojos.push(e);
      const b = bola(.017, 0xffffff, { sombra: false }); b.position.set(.02, .02, .03); e.add(b);
      if (o.mejillas !== false) { const m = new THREE.Mesh(new THREE.CircleGeometry(.06, 16), mat(0xff8f8f, { op: .45 })); m.position.set(s * .27, -.08, .43); m.rotation.y = s * .45; caraG.add(m); }
    }
    this.boca = new THREE.Mesh(new THREE.TorusGeometry(.11, .02, 8, 20, Math.PI), NEG); this.boca.position.set(0, -.12, .47); this.boca.rotation.z = Math.PI; caraG.add(this.boca);
    this.bocaA = new THREE.Mesh(new THREE.CircleGeometry(.09, 20), mat(0x5a1830)); this.bocaA.position.set(0, -.15, .49); caraG.add(this.bocaA);
    if (o.gafas) for (const s of [-1, 1]) { const r = new THREE.Mesh(new THREE.TorusGeometry(.1, .018, 8, 24), NEG); r.position.set(s * .17, .05, .5); caraG.add(r); }
    if (o.barba) { const b = bola(.36, o.barba, { seg: 20 }); b.scale.set(1, .7, .6); b.position.set(0, -.3, .25); cab.add(b); }
    // brazos y piernas: articulaciones
    const L = (len, c) => { const p = new THREE.Group(); const m = cil(.042, .042, len, c, { seg: 10 }); m.position.y = -len / 2; p.add(m); const j = bola(.045, c, { seg: 10 }); j.position.y = -len; p.add(j); return p; };
    this.br = []; this.pi = [];
    for (const s of [-1, 1]) {
      const hom = new THREE.Group(); hom.position.set(s * .36, 1.5, 0); G.add(hom); const sup = L(.42, palo); hom.add(sup);
      const codo = new THREE.Group(); codo.position.y = -.42; sup.add(codo); const inf = L(.4, palo); codo.add(inf);
      const mano = new THREE.Group(); mano.position.y = -.42; inf.add(mano); const mb = bola(.065, o.guantes ?? PIEL, { seg: 12 }); mano.add(mb);
      this.br.push({ hom, codo, mano, s });
      const cad = new THREE.Group(); cad.position.set(s * .15, .82, 0); G.add(cad); const ps = L(.42, palo); cad.add(ps);
      const rod = new THREE.Group(); rod.position.y = -.42; ps.add(rod); const pinf = L(.38, palo); rod.add(pinf);
      const zap = caja(.15, .1, .26, o.zapas ?? 0xf4f4f4, { r: .04 }); zap.position.set(0, -.41, .06); rod.add(zap);
      this.pi.push({ cad, rod, s });
    }
    G.traverse(m => { if (m.isMesh) { m.castShadow = m.material !== NEGRO; m.receiveShadow = false; } });
    this.manoD = this.br[1].mano; this.manoI = this.br[0].mano;
    this.taburete = cil(.32, .28, .5, o.taburete ?? 0x8d5a3b, { borde: .015 }); this.taburete.visible = false; G.add(this.taburete);
  }
  pelo(cab, o) {
    const c = o.pelo ?? 0x1b1726, t = o.peinado || "flequillo", M = mat(c);
    const casco = new THREE.Mesh(new THREE.SphereGeometry(.53, 32, 16, 0, TAU, 0, Math.PI * (t === "calvo" ? .22 : .46)), M); casco.rotation.x = .12; casco.position.set(0, .06, -.02); contorno(casco, .025); cab.add(casco);
    if (t === "flequillo" || t === "coleta" || t === "mono" || t === "largo") { const f = new THREE.Mesh(new THREE.SphereGeometry(.53, 24, 10, -1.2, 2.4, .5, .55), M); f.position.set(0, .03, .01); cab.add(f); }
    if (t === "coleta") { const k = bola(.17, c); k.position.set(0, .05, -.55); k.scale.set(.8, 1.4, .8); cab.add(k); }
    if (t === "mono") { const k = bola(.2, c); k.position.set(0, .5, -.2); cab.add(k); }
    if (t === "largo") { const k = new THREE.Mesh(new THREE.CylinderGeometry(.53, .58, .85, 24, 1, true, Math.PI * .55, Math.PI * .9), M.clone()); k.material.side = THREE.DoubleSide; k.position.set(0, -.25, -.04); k.castShadow = true; cab.add(k); }
    if (t === "pinchos") for (let i = 0; i < 7; i++) { const k = new THREE.Mesh(new THREE.ConeGeometry(.1, .28, 8), M); const a = -1.2 + i * .4; k.position.set(Math.sin(a) * .38, .38, Math.cos(a) * .2 - .1); k.rotation.set(-.3 + Math.cos(a) * .2, 0, -Math.sin(a) * .7); cab.add(k); }
    if (o.gorra) { const g2 = new THREE.Mesh(new THREE.SphereGeometry(.585, 28, 12, 0, TAU, 0, Math.PI * .4), mat(o.gorra)); g2.rotation.x = .12; g2.position.y = .04; contorno(g2, .02); cab.add(g2); const v = caja(.56, .035, .34, o.gorra, { r: .015 }); v.position.set(0, .3, .5); v.rotation.x = .18; cab.add(v); }
    if (o.gorro) { const g2 = new THREE.Mesh(new THREE.SphereGeometry(.59, 28, 12, 0, TAU, 0, Math.PI * .43), mat(o.gorro)); g2.rotation.x = .1; g2.position.y = .04; contorno(g2, .02); cab.add(g2); const bd = new THREE.Mesh(new THREE.TorusGeometry(.5, .07, 10, 32), mat(0xffffff)); bd.rotation.x = Math.PI / 2 - .1; bd.position.y = .24; cab.add(bd); const p = bola(.13, 0xffffff); p.position.set(0, .66, -.02); cab.add(p); }
  }
  // poses: ángulos [hombroX, hombroZ, codo] por brazo, cadera/rodilla por pierna, inclinación de cabeza, salto
  angulos(p, t) {
    const sw = Math.sin(t * 2.2), A = { b: [[.05, -.18, .15], [.05, .18, .15]], l: [[0, 0], [0, 0]], cab: [0, 0, 0], y: 0, rot: 0, tr: [0, 0] };
    const brazo = (i, x, z, c) => A.b[i] = [x, z, c];
    switch (p) {
      case "quieto": A.cab[2] = sw * .03; break;
      case "saluda": brazo(1, -.2, 2.6 + Math.sin(t * 9) * .25, .5); A.cab[2] = -.08; break;
      case "senala": brazo(1, -1.3, .9, .05); A.cab[1] = .35; break;
      case "senalaI": brazo(0, -1.3, -.9, .05); A.cab[1] = -.35; break;
      case "piensa": brazo(1, -1.2, .35, -2.3); brazo(0, -.3, -.25, -1.6); A.cab[2] = .15; A.cab[0] = -.1; break;
      case "hombros": brazo(0, -.4, -1.2, -1.6); brazo(1, -.4, 1.2, -1.6); A.cab[2] = Math.sin(t * 3) * .1; break;
      case "celebra": { const j = Math.abs(Math.sin(t * 7)); brazo(0, 0, -2.6, -.2); brazo(1, 0, 2.6, -.2); A.y = j * .35; A.l = [[-.3 * j, .6 * j], [-.3 * j, .6 * j]]; A.cab[0] = -.15; break; }
      case "sorpresa": brazo(0, -.6, -1.9, -2.2); brazo(1, -.6, 1.9, -2.2); A.cab[0] = -.12; A.y = Math.max(0, Math.sin(cl(t * 4) * Math.PI)) * .15; break;
      case "sujeta": brazo(0, -1.15, -.35, -.75); brazo(1, -1.15, .35, -.75); A.cab[0] = .2; break;
      case "ensena": brazo(1, -1.5, .25, -.35); brazo(0, -.1, -.2, .2); A.cab[0] = .05; A.cab[1] = .15; break;
      case "abre": { const k = cl(t / 1.2); brazo(0, -1.2, -.35 - k * .5, -.8 + k * .3); brazo(1, -1.2, .35 + k * .5, -.8 + k * .3); A.cab[0] = .25; break; }
      case "triste": brazo(0, .05, -.1, .1); brazo(1, .05, .1, .1); A.cab[0] = .35; A.tr = [.15, 0]; break;
      case "anda": { const f = Math.sin(t * 7); A.l = [[f * .5, Math.max(0, -f) * .6], [-f * .5, Math.max(0, f) * .6]]; brazo(0, -f * .5, -.15, .3); brazo(1, f * .5, .15, .3); A.y = Math.abs(Math.cos(t * 7)) * .05; break; }
      case "corre": { const f = Math.sin(t * 11); A.l = [[f * .9, Math.max(0, -f) * 1.2], [-f * .9, Math.max(0, f) * 1.2]]; brazo(0, -f * .9, -.2, -1.2); brazo(1, f * .9, .2, -1.2); A.y = Math.abs(Math.cos(t * 11)) * .12; A.tr = [.15, 0]; break; }
      case "sentado": A.l = [[-1.5, 1.5], [-1.5, 1.5]]; A.y = -.42; brazo(0, -.6, -.2, -.9); brazo(1, -.6, .2, -.9); break;
      case "escribe": A.l = [[-1.5, 1.5], [-1.5, 1.5]]; A.y = -.42; brazo(0, -.9, -.25, -1.0 + Math.sin(t * 12) * .1); brazo(1, -.9, .25, -1.0 + Math.cos(t * 13) * .1); A.cab[0] = .25; break;
      case "puno": brazo(1, -.2, 1.0, -2.4 + Math.sin(t * 8) * .2); A.cab[0] = -.05; break;
      case "llama": brazo(1, -1.0, .6, -2.2); brazo(0, -.2, -.15, .1); A.cab[1] = .2; break;
      case "agacha": A.l = [[-1.1, 1.9], [-1.1, 1.9]]; A.y = -.55; A.tr = [.35, 0]; brazo(0, -1.4, -.2, -.3); brazo(1, -1.4, .2, -.3); A.cab[0] = .3; break;
      case "lanza": { const k = cl(t / .6); brazo(1, lerp(-2.8, -1.0, eo(k)), .4, lerp(-1.5, 0, k)); A.tr = [lerp(-.1, .15, k), 0]; break; }
      case "tumbado": A.rot = 1; break;
    }
    return A;
  }
  aplicar(tg, tl) {
    const a = this.angulos(this.pose, tl), b = this.angulos(this.poseAnt, tl + 1), k = eio(cl((tg - this.tPose) / .35));
    const L = (x, y) => lerp(y, x, k);
    for (let i = 0; i < 2; i++) {
      const B = this.br[i]; B.hom.rotation.x = L(a.b[i][0], b.b[i][0]); B.hom.rotation.z = L(a.b[i][1], b.b[i][1]); B.codo.rotation.x = L(a.b[i][2], b.b[i][2]);
      const P = this.pi[i]; P.cad.rotation.x = L(a.l[i][0], b.l[i][0]); P.rod.rotation.x = L(a.l[i][1], b.l[i][1]);
    }
    const resp = Math.sin(tg * 2.4) * .015;
    this.cab.rotation.set(L(a.cab[0], b.cab[0]), L(a.cab[1], b.cab[1]), L(a.cab[2], b.cab[2]));
    this.cuerpo.rotation.x = L(a.tr[0], b.tr[0]); this.cab.position.y = 2.02 + resp + this.cuerpo.rotation.x * -.1; this.cab.position.z = this.cuerpo.rotation.x * .3;
    this.g.position.y = (this.y0 || 0) + L(a.y, b.y);
    this.g.rotation.z = L(a.rot, b.rot) * -1.5; if (a.rot) this.g.position.y += .35;
    const sent = this.pose === "sentado" || this.pose === "escribe"; this.taburete.visible = sent && k > .3; this.taburete.position.set(0, .57, -.12);
    // cara
    const c = this.cara, parp = (Math.floor(tg * 10) % 37 === 0);
    const arco = c === "feliz" || c === "cerrados" || (parp && c !== "sorpresa");
    this.ojosArco.forEach(o => { o.visible = arco; o.rotation.z = c === "cerrados" ? Math.PI : 0; });
    this.ojos.forEach(o => { o.visible = !arco; o.scale.setScalar(c === "sorpresa" ? 1.35 : 1); o.scale.z = .5; });
    this.boca.visible = c === "feliz" || c === "normal" || c === "triste" || c === "cerrados"; this.boca.rotation.z = c === "triste" ? 0 : Math.PI; this.boca.position.y = c === "triste" ? -.2 : -.12;
    this.boca.scale.setScalar(c === "normal" ? .6 : 1);
    this.bocaA.visible = c === "sorpresa" || c === "grita"; this.bocaA.scale.set(c === "grita" ? 1.3 : .7, c === "grita" ? 1.1 : 1, 1);
  }
  ponPose(p, tg, cara) { if (p && p !== this.pose) { this.poseAnt = this.pose; this.pose = p; this.tPose = tg; } if (cara) this.cara = cara; }
}

// ---------------- cartas, sobres y demás ----------------
const PAL_CARTA = [["#ffd23f", "#ff8c42"], ["#5ee7df", "#3a86ff"], ["#ff5d8f", "#9d4edd"], ["#7bd389", "#2d6a4f"], ["#f4f1de", "#e07a5f"], ["#a0c4ff", "#bdb2ff"], ["#ffadad", "#ff006e"], ["#caffbf", "#38b000"]];
export function dibujaCriatura(x, w, h, n) {
  const r = (k) => rnd(n * 13 + k), cx = w / 2, cy = h / 2;
  const col = ["#ff6b6b", "#4ecdc4", "#ffe66d", "#a06cd5", "#ff9f1c", "#2ec4b6", "#e71d36", "#5390d9"][Math.floor(r(1) * 8)];
  x.fillStyle = col; x.strokeStyle = "#1a1222"; x.lineWidth = w * .03;
  const tipo = Math.floor(r(2) * 4);
  x.beginPath();
  if (tipo === 0) x.ellipse(cx, cy + h * .05, w * .3, h * .28, 0, 0, TAU);
  else if (tipo === 1) { x.moveTo(cx, cy - h * .35); x.quadraticCurveTo(cx + w * .42, cy, cx, cy + h * .33); x.quadraticCurveTo(cx - w * .42, cy, cx, cy - h * .35); }
  else if (tipo === 2) x.roundRect(cx - w * .28, cy - h * .25, w * .56, h * .55, w * .2);
  else { for (let i = 0; i < 10; i++) { const a = i / 10 * TAU, rr = (i % 2 ? .22 : .34) * w; x.lineTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr * 1.05); } x.closePath(); }
  x.fill(); x.stroke();
  // orejas/cuernos
  for (const s of [-1, 1]) { x.beginPath(); x.moveTo(cx + s * w * .12, cy - h * .2); x.lineTo(cx + s * w * (.22 + r(3) * .1), cy - h * (.38 + r(4) * .08)); x.lineTo(cx + s * w * .25, cy - h * .12); x.fill(); x.stroke(); }
  for (const s of [-1, 1]) { x.fillStyle = "#fff"; x.beginPath(); x.arc(cx + s * w * .1, cy - h * .02, w * .065, 0, TAU); x.fill(); x.stroke(); x.fillStyle = "#1a1222"; x.beginPath(); x.arc(cx + s * w * .1 + w * .015, cy, w * .03, 0, TAU); x.fill(); }
  x.beginPath(); x.arc(cx, cy + h * .1, w * .07, .1, Math.PI - .1); x.stroke();
}
const NOMBRES = ["Brasalón", "Nubicol", "Gromito", "Escarcho", "Voltina", "Musgón", "Pirokit", "Aquavel", "Rocafín", "Sombrix", "Lunaré", "Chispón", "Fanguín", "Ventisco", "Dracolí", "Petalia"];
export function texCarta(n, o = {}) {
  return lienzo(256, 358, (x, w, h) => {
    const [a, b] = o.colores || PAL_CARTA[n % PAL_CARTA.length];
    x.fillStyle = o.marco || "#f1c40f"; x.beginPath(); x.roundRect(0, 0, w, h, 16); x.fill();
    const gr = x.createLinearGradient(0, 0, w, h); gr.addColorStop(0, a); gr.addColorStop(1, b); x.fillStyle = gr; x.beginPath(); x.roundRect(12, 12, w - 24, h - 24, 10); x.fill();
    x.fillStyle = "#fff8"; x.fillRect(22, 46, w - 44, 150); x.strokeStyle = "#1a1222"; x.lineWidth = 4; x.strokeRect(22, 46, w - 44, 150);
    x.save(); x.beginPath(); x.rect(22, 46, w - 44, 150); x.clip();
    if (o.arte) o.arte(x, w, h); else { x.translate(22, 46); dibujaCriatura(x, w - 44, 150, n); }
    x.restore();
    x.fillStyle = "#1a1222"; x.font = "800 22px Inter, sans-serif"; x.textBaseline = "middle"; x.fillText(o.nombre || NOMBRES[n % NOMBRES.length], 24, 30);
    if (!o.sinPS) { x.textAlign = "right"; x.fillText((60 + (n * 37) % 120) + " PS", w - 22, 30); x.textAlign = "left"; }
    x.fillStyle = "#fff9"; x.fillRect(22, 210, w - 44, 120); x.fillStyle = "#1a1222"; x.font = "700 15px Inter, sans-serif";
    for (let i = 0; i < 4; i++) { x.fillRect(32, 228 + i * 24, (w - 64) * (.5 + rnd(n + i) * .5), 6); }
    if (o.sello) { x.fillStyle = "#1a1222"; x.font = "900 18px Inter, sans-serif"; x.fillText(o.sello, 26, h - 22); }
  });
}
export function texDorso() {
  return lienzo(256, 358, (x, w, h) => {
    x.fillStyle = "#1d2b64"; x.beginPath(); x.roundRect(0, 0, w, h, 16); x.fill();
    x.strokeStyle = "#f8c537"; x.lineWidth = 8; x.beginPath(); x.roundRect(14, 14, w - 28, h - 28, 10); x.stroke();
    const gr = x.createRadialGradient(w / 2, h / 2, 10, w / 2, h / 2, 110); gr.addColorStop(0, "#4a6cf7"); gr.addColorStop(1, "#1d2b64"); x.fillStyle = gr; x.beginPath(); x.arc(w / 2, h / 2, 95, 0, TAU); x.fill();
    x.fillStyle = "#f8c537"; x.beginPath(); for (let i = 0; i < 16; i++) { const a = i / 16 * TAU, r = i % 2 ? 30 : 70; x.lineTo(w / 2 + Math.cos(a) * r, h / 2 + Math.sin(a) * r); } x.closePath(); x.fill();
  });
}
const DORSO = (() => { let t; return () => t || (t = texDorso()); })();
const HOLO = (() => { let t; return () => t || (t = (() => { const tx = lienzo(512, 64, (x, w, h) => { const gr = x.createLinearGradient(0, 0, w, 0); ["#ff000000", "#ff3b3b88", "#ffd23f88", "#3bff8688", "#3bb8ff88", "#b63bff88", "#ff000000"].forEach((c, i, A) => gr.addColorStop(i / (A.length - 1), c)); x.fillStyle = gr; x.fillRect(0, 0, w, h); }); tx.wrapS = THREE.RepeatWrapping; return tx; })()); })();
export function carta(n = 0, o = {}) {
  const G = new THREE.Group(), w = .63 * (o.esc || 1), h = .88 * (o.esc || 1);
  const cuerpo = new THREE.Mesh(new RoundedBoxGeometry(w, h, .012, 2, .03), [mat(0xf0f0f0), mat(0xf0f0f0), mat(0xf0f0f0), mat(0xf0f0f0),
    new THREE.MeshToonMaterial({ map: o.tex || texCarta(n, o), gradientMap: GRAD }), new THREE.MeshToonMaterial({ map: DORSO(), gradientMap: GRAD })]);
  cuerpo.castShadow = true; G.add(cuerpo);
  if (o.holo) { const hm = new THREE.MeshBasicMaterial({ map: HOLO().clone(), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }); hm.map.needsUpdate = true; hm.map.repeat.set(.6, 1);
    const p = new THREE.Mesh(new THREE.PlaneGeometry(w * .96, h * .96), hm); p.position.z = .008; G.add(p); G.userData.holo = hm.map; }
  if (o.funda) { const f = caja(w + .16, h + .3, .07, 0xdfefff, { op: .35, sombra: false }); f.position.y = .07; G.add(f); const et = plano(w, .18, lienzo(256, 72, (x, ww, hh) => { x.fillStyle = "#e63946"; x.fillRect(0, 0, ww, hh); x.fillStyle = "#fff"; x.font = "900 40px Inter, sans-serif"; x.textBaseline = "middle"; x.fillText(o.funda, 14, hh / 2 + 2); x.textAlign = "right"; x.font = "900 52px Inter, sans-serif"; x.fillText(o.nota || "10", ww - 14, hh / 2 + 3); })); et.position.set(0, h / 2 + .12, .04); G.add(et); }
  G.userData.tick = (t) => { if (G.userData.holo) G.userData.holo.offset.x = (t * .35) % 1; };
  return G;
}
export function texSobre(o = {}) {
  return lienzo(256, 420, (x, w, h) => {
    const gr = x.createLinearGradient(0, 0, w, h); gr.addColorStop(0, o.a || "#ff4d6d"); gr.addColorStop(.5, o.b || "#ffb703"); gr.addColorStop(1, o.c || "#7b2cbf"); x.fillStyle = gr; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 18; i++) { x.strokeStyle = "#ffffff22"; x.lineWidth = 10; x.beginPath(); x.moveTo(-40 + i * 30, 0); x.lineTo(-200 + i * 30, h); x.stroke(); }
    x.fillStyle = "#fff"; x.strokeStyle = "#1a1222"; x.lineWidth = 6; x.beginPath(); for (let i = 0; i < 20; i++) { const a = i / 20 * TAU, r = i % 2 ? 50 : 90; x.lineTo(w / 2 + Math.cos(a) * r, 175 + Math.sin(a) * r); } x.closePath(); x.fill(); x.stroke();
    x.save(); x.translate(w / 2 - 55, 120); dibujaCriatura(x, 110, 110, o.n || 3); x.restore();
    x.fillStyle = "#1a1222"; x.fillRect(0, h - 95, w, 70); x.fillStyle = "#fff"; x.font = "900 40px Inter, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(o.texto || "CARTAS", w / 2, h - 60);
  });
}
export function sobre(o = {}) {
  const G = new THREE.Group(), w = .62, h = 1.0;
  const tex = texSobre(o), fm = new THREE.MeshStandardMaterial({ map: tex, metalness: .55, roughness: .28 });
  const cuerpo = new THREE.Mesh(new RoundedBoxGeometry(w, h, .05, 2, .02), [fm, fm, fm, fm, fm, fm]); cuerpo.castShadow = true; G.add(cuerpo);
  const ond = (y) => { const c = caja(w + .02, .07, .04, 0xd9d9e8, { metal: .8, rough: .25 }); c.position.y = y; return c; };
  const arriba = ond(h / 2 + .02), abajo = ond(-h / 2 - .02); G.add(arriba, abajo); G.userData.tapa = arriba;
  return G;
}
export function cajaSobres(o = {}) {
  const G = new THREE.Group(); const tex = texSobre({ ...o, texto: o.texto || "36 SOBRES" });
  const m = new THREE.MeshToonMaterial({ map: tex, gradientMap: GRAD }), lado = mat(o.lado ?? 0x2b2d42);
  const c = new THREE.Mesh(new RoundedBoxGeometry(1.1, .7, .6, 2, .04), [lado, lado, lado, lado, m, lado]); c.castShadow = true; c.position.y = .35; contorno(c, .02); G.add(c);
  if (o.precinto !== false) { const p = caja(1.12, .05, .62, 0xffffff, { op: .5, sombra: false }); p.position.y = .55; G.add(p); }
  return G;
}
export function lata(o = {}) {
  const G = new THREE.Group(); const c = cil(.42, .42, .55, o.color ?? 0xe63946, { metal: .7, rough: .3 }); c.position.y = .28; G.add(c);
  const t = cil(.44, .44, .08, 0xd9d9e8, { metal: .8, rough: .2 }); t.position.y = .58; G.add(t); return G;
}
export function carpeta(o = {}) {
  const G = new THREE.Group(); const tapa = caja(1.0, 1.25, .1, o.color ?? 0x3a0ca3, { r: .04, borde: .02 }); G.add(tapa);
  const an = cil(.06, .06, .9, 0xcfcfcf, { metal: .6 }); an.position.set(-.48, 0, .06); G.add(an); G.userData.plano = true; return G;
}
export function moneda(c = 0xffc93c) { const m = cil(.12, .12, .03, c, { metal: .9, rough: .25, seg: 24 }); m.rotation.x = Math.PI / 2; return m; }
export function movil(fnPantalla) {
  const G = new THREE.Group(); G.add(caja(.36, .7, .04, 0x1a1a24, { r: .04 })); if (fnPantalla) { const p = plano(.32, .62, lienzo(256, 496, fnPantalla)); p.position.z = .022; G.add(p); } return G;
}
export function lupa() { const G = new THREE.Group(); const a = new THREE.Mesh(new THREE.TorusGeometry(.2, .035, 10, 28), mat(0x333344)); G.add(a); const v = new THREE.Mesh(new THREE.CircleGeometry(.19, 24), mat(0xbfe9ff, { op: .4 })); G.add(v); const m = cil(.04, .04, .4, 0x7a4b2a); m.position.y = -.38; G.add(m); return G; }
export function cartel(texto, o = {}) {
  const t = lienzo(o.pw || 512, o.ph || 128, (x, w, h) => { x.fillStyle = o.fondo || "#fff4d6"; x.fillRect(0, 0, w, h); x.strokeStyle = "#1a1222"; x.lineWidth = 10; x.strokeRect(0, 0, w, h); x.fillStyle = o.color || "#1a1222"; x.font = `900 ${o.tam || 64}px Inter, sans-serif`; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(texto, w / 2, h / 2 + 4); });
  return plano(o.w || 2, o.h || .5, t);
}
export function rayos(color = "#ffd23f") { const t = lienzo(512, 512, (x, w, h) => { for (let i = 0; i < 24; i++) { const a = i / 24 * TAU; const gr = x.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); gr.addColorStop(0, color + "cc"); gr.addColorStop(1, color + "00"); x.fillStyle = gr; x.beginPath(); x.moveTo(w / 2, h / 2); x.arc(w / 2, h / 2, w / 2, a, a + TAU / 48); x.closePath(); x.fill(); } }); return plano(4, 4, t, { suma: true }); }

// ---------------- efectos con física sencilla (deterministas) ----------------
export function lluvia(padre, fabrica, n, o = {}) {
  const items = []; const suelo = o.suelo ?? 0, area = o.area || 2.2, alto = o.alto || 5;
  for (let i = 0; i < n; i++) { const m = fabrica(i); m.visible = false; padre.add(m); items.push({ m, x: (rnd(i * 3 + 1) - .5) * area, z: (rnd(i * 3 + 2) - .5) * area * .6, y0: alto + rnd(i * 3 + 3) * 2.5, d: i * (o.paso ?? .045), rx: rnd(i) * 6, ry: rnd(i + 9) * 6, h: suelo + i * (o.capa ?? .004) }); }
  return (t) => { for (const it of items) { const tt = t - it.d; it.m.visible = tt > 0; if (tt <= 0) continue; const gg = 7.5, tf = Math.sqrt(2 * (it.y0 - it.h) / gg); let y, k;
    if (tt < tf) { y = it.y0 - .5 * gg * tt * tt; k = tt / tf; } else { const tb = tt - tf; y = it.h + Math.max(0, Math.sin(Math.min(tb, .25) / .25 * Math.PI) * .12 * Math.exp(-tb * 4)); k = 1; }
    it.m.position.set(it.x + (o.viento || 0) * tt, y, it.z); const asent = cl((tt - tf) * 3); it.m.rotation.set(lerp(it.rx * (1 - k) + it.rx, -Math.PI / 2, asent), lerp(it.ry * k, it.ry * .3, asent), 0); } };
}

// ---------------- iconos (capa 2D) ----------------
const IC = {
  euro: (x) => { x.lineWidth = 12; x.beginPath(); x.arc(8, 0, 34, .7, TAU - .7); x.stroke(); x.beginPath(); x.moveTo(-40, -10); x.lineTo(20, -10); x.moveTo(-40, 10); x.lineTo(20, 10); x.stroke(); },
  dolar: (x) => { x.font = "900 96px Inter"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText("$", 0, 6); },
  reloj: (x) => { x.lineWidth = 10; x.beginPath(); x.arc(0, 0, 40, 0, TAU); x.stroke(); x.beginPath(); x.moveTo(0, 0); x.lineTo(0, -26); x.moveTo(0, 0); x.lineTo(20, 10); x.stroke(); },
  estrella: (x) => { x.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 20 : 44; x.lineTo(Math.cos(a) * r, Math.sin(a) * r); } x.closePath(); x.fill(); },
  aviso: (x) => { x.beginPath(); x.moveTo(0, -42); x.lineTo(44, 36); x.lineTo(-44, 36); x.closePath(); x.lineWidth = 9; x.lineJoin = "round"; x.stroke(); x.fillRect(-5, -14, 10, 30); x.fillRect(-5, 22, 10, 9); },
  corazon: (x) => { x.beginPath(); x.moveTo(0, 36); x.bezierCurveTo(-60, -8, -24, -50, 0, -18); x.bezierCurveTo(24, -50, 60, -8, 0, 36); x.fill(); },
  lupa: (x) => { x.lineWidth = 11; x.beginPath(); x.arc(-8, -8, 26, 0, TAU); x.stroke(); x.beginPath(); x.moveTo(12, 12); x.lineTo(38, 38); x.stroke(); },
  camion: (x) => { x.fillRect(-44, -24, 52, 38); x.fillRect(10, -10, 30, 24); x.beginPath(); x.arc(-26, 22, 11, 0, TAU); x.arc(24, 22, 11, 0, TAU); x.fill(); },
  casa: (x) => { x.beginPath(); x.moveTo(-44, 0); x.lineTo(0, -40); x.lineTo(44, 0); x.closePath(); x.fill(); x.fillRect(-30, 0, 60, 38); },
  colegio: (x) => { x.beginPath(); x.moveTo(-46, -8); x.lineTo(0, -38); x.lineTo(46, -8); x.closePath(); x.fill(); x.fillRect(-36, -4, 72, 40); x.fillStyle = "#fff"; x.fillRect(-8, 12, 16, 24); },
  trofeo: (x) => { x.beginPath(); x.moveTo(-30, -36); x.lineTo(30, -36); x.lineTo(22, 4); x.quadraticCurveTo(0, 22, -22, 4); x.closePath(); x.fill(); x.fillRect(-6, 10, 12, 18); x.fillRect(-22, 28, 44, 10); x.lineWidth = 7; x.beginPath(); x.arc(-32, -18, 12, Math.PI * .5, Math.PI * 1.5); x.stroke(); x.beginPath(); x.arc(32, -18, 12, -Math.PI * .5, Math.PI * .5); x.stroke(); },
  pregunta: (x) => { x.font = "900 100px Inter"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText("?", 0, 6); },
  rayo: (x) => { x.beginPath(); x.moveTo(8, -44); x.lineTo(-26, 6); x.lineTo(-2, 6); x.lineTo(-10, 44); x.lineTo(26, -8); x.lineTo(2, -8); x.closePath(); x.fill(); },
  fuego: (x) => { x.beginPath(); x.moveTo(0, -44); x.bezierCurveTo(40, -6, 36, 40, 0, 40); x.bezierCurveTo(-36, 40, -40, 0, -10, -20); x.bezierCurveTo(-6, -2, 4, -10, 0, -44); x.fill(); },
  regalo: (x) => { x.fillRect(-38, -12, 76, 48); x.fillRect(-42, -26, 84, 16); x.fillStyle = "#fff"; x.fillRect(-6, -26, 12, 62); },
  candado: (x) => { x.fillRect(-32, -6, 64, 46); x.lineWidth = 10; x.beginPath(); x.arc(0, -10, 22, Math.PI, 0); x.stroke(); },
  camara: (x) => { x.fillRect(-44, -22, 88, 56); x.fillRect(-16, -34, 32, 14); x.fillStyle = "#fff"; x.beginPath(); x.arc(0, 6, 18, 0, TAU); x.fill(); },
  sube: (x) => { x.lineWidth = 10; x.lineJoin = "round"; x.beginPath(); x.moveTo(-42, 30); x.lineTo(-12, 0); x.lineTo(8, 16); x.lineTo(40, -26); x.stroke(); x.beginPath(); x.moveTo(40, -26); x.lineTo(20, -26); x.moveTo(40, -26); x.lineTo(40, -6); x.stroke(); },
  baja: (x) => { x.lineWidth = 10; x.lineJoin = "round"; x.beginPath(); x.moveTo(-42, -26); x.lineTo(-12, 4); x.lineTo(8, -12); x.lineTo(40, 26); x.stroke(); },
  libro: (x) => { x.fillRect(-40, -32, 36, 64); x.fillRect(4, -32, 36, 64); },
  sobre: (x) => { x.fillRect(-26, -40, 52, 80); x.fillStyle = "#fff"; x.fillRect(-26, -40, 52, 8); x.fillRect(-26, 32, 52, 8); x.beginPath(); x.arc(0, -2, 12, 0, TAU); x.fill(); },
  martillo: (x) => { x.save(); x.rotate(-.6); x.fillRect(-26, -34, 52, 24); x.fillRect(-6, -12, 12, 52); x.restore(); },
  mundo: (x) => { x.lineWidth = 7; x.beginPath(); x.arc(0, 0, 38, 0, TAU); x.stroke(); x.beginPath(); x.ellipse(0, 0, 16, 38, 0, 0, TAU); x.stroke(); x.beginPath(); x.moveTo(-38, 0); x.lineTo(38, 0); x.stroke(); },
  calendario: (x) => { x.fillRect(-38, -30, 76, 66); x.fillStyle = "#fff"; for (let i = 0; i < 6; i++) x.fillRect(-28 + (i % 3) * 22, -6 + Math.floor(i / 3) * 20, 14, 12); },
  cartas: (x) => { x.save(); x.rotate(-.25); x.fillRect(-34, -40, 44, 64); x.restore(); x.save(); x.rotate(.2); x.fillStyle = "#fff"; x.fillRect(-10, -36, 44, 64); x.strokeRect(-10, -36, 44, 64); x.restore(); },
  bombilla: (x) => { x.beginPath(); x.arc(0, -8, 30, 0, TAU); x.fill(); x.fillRect(-14, 18, 28, 20); },
  tijeras: (x) => { x.lineWidth = 8; x.beginPath(); x.arc(-18, 22, 12, 0, TAU); x.arc(18, 22, 12, 0, TAU); x.stroke(); x.beginPath(); x.moveTo(-10, 12); x.lineTo(24, -40); x.moveTo(10, 12); x.lineTo(-24, -40); x.stroke(); },
  hospital: (x) => { x.fillRect(-12, -40, 24, 80); x.fillRect(-40, -12, 80, 24); },
  tren: (x) => { x.beginPath(); x.roundRect(-34, -40, 68, 66, 14); x.fill(); x.fillStyle = "#fff"; x.fillRect(-24, -28, 48, 22); x.beginPath(); x.arc(-16, 14, 7, 0, TAU); x.arc(16, 14, 7, 0, TAU); x.fill(); x.fillStyle = "#1a1222"; x.fillRect(-30, 28, 12, 12); x.fillRect(18, 28, 12, 12); },
  ola: (x) => { x.lineWidth = 9; for (let k = 0; k < 2; k++) { x.beginPath(); for (let i = -44; i <= 44; i += 4) x.lineTo(i, k * 24 - 10 + Math.sin(i / 10) * 8); x.stroke(); } },
  luna: (x) => { x.beginPath(); x.arc(0, 0, 38, .5, TAU - .5); x.arc(18, -8, 30, TAU - .9, .9, true); x.fill(); },
  bici: (x) => { x.lineWidth = 7; x.beginPath(); x.arc(-26, 14, 20, 0, TAU); x.stroke(); x.beginPath(); x.arc(26, 14, 20, 0, TAU); x.stroke(); x.beginPath(); x.moveTo(-26, 14); x.lineTo(-4, -16); x.lineTo(20, -16); x.lineTo(26, 14); x.moveTo(-4, -16); x.lineTo(0, 14); x.stroke(); },
  botella: (x) => { x.beginPath(); x.roundRect(-20, -14, 40, 56, 10); x.fill(); x.fillRect(-9, -40, 18, 28); },
  lavadora: (x) => { x.beginPath(); x.roundRect(-36, -40, 72, 80, 10); x.fill(); x.fillStyle = "#fff"; x.beginPath(); x.arc(0, 6, 22, 0, TAU); x.fill(); },
  tienda: (x) => { x.fillRect(-40, -10, 80, 48); x.beginPath(); x.moveTo(-46, -10); x.lineTo(-36, -38); x.lineTo(36, -38); x.lineTo(46, -10); x.closePath(); x.fill(); },
  tormenta: (x) => { x.beginPath(); x.arc(-14, -10, 22, 0, TAU); x.arc(14, -14, 26, 0, TAU); x.arc(30, 0, 16, 0, TAU); x.fill(); x.beginPath(); x.moveTo(4, 10); x.lineTo(-10, 40); x.lineTo(2, 36); x.lineTo(-4, 52); x.lineTo(16, 24); x.lineTo(6, 26); x.closePath(); x.fill(); },
  tele: (x) => { x.beginPath(); x.roundRect(-44, -30, 88, 60, 8); x.fill(); x.fillStyle = "#fff"; x.beginPath(); x.moveTo(-8, -12); x.lineTo(14, 0); x.lineTo(-8, 12); x.fill(); },
  hamburguesa: (x) => { x.beginPath(); x.arc(0, -4, 38, Math.PI, 0); x.fill(); x.fillRect(-40, 4, 80, 10); x.fillRect(-38, 20, 76, 14); },
  carro: (x) => { x.lineWidth = 8; x.beginPath(); x.moveTo(-44, -30); x.lineTo(-30, -30); x.lineTo(-20, 16); x.lineTo(32, 16); x.lineTo(40, -14); x.lineTo(-26, -14); x.stroke(); x.beginPath(); x.arc(-14, 30, 7, 0, TAU); x.arc(26, 30, 7, 0, TAU); x.fill(); },
  dibujo: (x) => { x.save(); x.rotate(.7); x.fillRect(-8, -44, 16, 70); x.beginPath(); x.moveTo(-8, 26); x.lineTo(0, 44); x.lineTo(8, 26); x.fill(); x.restore(); },
  flor: (x) => { for (let i = 0; i < 6; i++) { x.save(); x.rotate(i / 6 * TAU); x.beginPath(); x.ellipse(0, -22, 12, 22, 0, 0, TAU); x.fill(); x.restore(); } x.fillStyle = "#ffd23f"; x.beginPath(); x.arc(0, 0, 12, 0, TAU); x.fill(); },
  anillo: (x) => { x.lineWidth = 12; x.beginPath(); x.ellipse(0, 6, 34, 26, 0, 0, TAU); x.stroke(); x.beginPath(); x.moveTo(-12, -20); x.lineTo(0, -38); x.lineTo(12, -20); x.fill(); },
  dados: (x) => { x.beginPath(); x.roundRect(-38, -38, 76, 76, 14); x.fill(); x.fillStyle = "#fff"; for (const [a, b] of [[-18, -18], [18, 18], [0, 0], [18, -18], [-18, 18]]) { x.beginPath(); x.arc(a, b, 7, 0, TAU); x.fill(); } },
};
const COL_IC = { euro: "#2ec27e", dolar: "#2ec27e", sube: "#2ec27e", baja: "#e5484d", aviso: "#ff9f1c", fuego: "#ff6b35", corazon: "#ff4d6d", candado: "#7c5cff", trofeo: "#ffb703", estrella: "#ffb703", rayo: "#ffd23f", hospital: "#e5484d", luna: "#6c63ff", tormenta: "#5c7cfa" };
function icono(id, cx, cy, s, rot) {
  g.save(); g.translate(cx, cy); g.rotate(rot); g.scale(s, s);
  g.shadowColor = "#0006"; g.shadowBlur = 18; g.shadowOffsetY = 8;
  g.fillStyle = "#fff8ee"; g.beginPath(); g.roundRect(-78, -78, 156, 156, 34); g.fill(); g.shadowColor = "transparent";
  g.lineWidth = 7; g.strokeStyle = "#1a1222"; g.stroke();
  const c = COL_IC[id] || "#4a7cff"; g.fillStyle = c + "33"; g.beginPath(); g.roundRect(-64, -64, 128, 128, 26); g.fill();
  g.fillStyle = c; g.strokeStyle = c; g.lineCap = "round"; (IC[id] || IC.pregunta)(g); g.restore();
}
function chip(txt, cx, cy, s, col = "#2ec27e") {
  g.save(); g.translate(cx, cy); g.scale(s, s); g.font = "900 54px 'Inter Display'"; const w = g.measureText(txt).width + 70;
  g.fillStyle = "#14301f"; g.strokeStyle = col; g.lineWidth = 7; g.beginPath(); g.roundRect(-w / 2, -44, w, 88, 44); g.fill(); g.stroke();
  g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 0, 4); g.restore();
}

// ---------------- datos, voz y tiempos ----------------
const D = window.DATOS, V = window.VOZ;
const FR = D.frases.map((f, i) => {
  const tokens = f.f.split(/\s+/).filter(Boolean); let dentro = false;
  const marcas = tokens.map(w => { if (w.startsWith("*")) dentro = true; const m = dentro; if (/\*[^\p{L}\p{N}]*$/u.test(w) && (w.length > 1 || !w.startsWith("*"))) dentro = false; return m; });
  const v = V && V.frases && V.frases[i]; const dur = v ? v.d : Math.max(1.6, f.f.replace(/\*/g, "").length * .062);
  const words = v ? v.w : (() => { let t = .05; return tokens.map(w => { const d = Math.max(.18, w.replace(/\*/g, "").length * .06); const r = [w.replace(/\*/g, ""), t, t + d]; t += d + .03; return r; }); })();
  return { ...f, dur, words: words.map((w, k) => ({ w: w[0], t0: w[1], t1: w[2], k: !!marcas[k] })) };
});
let T = .3; for (const f of FR) { f.t0 = T; T += f.dur + .14; }
const FIN = 1.6; window.DUR = T + FIN; window.DATOS.frases.forEach((f, i) => { const fx = [].concat(f.fx || []).join(" "); f.t0 = FR[i].t0; f.trans = 0;
  f.e = f.anim === "abrir" ? "sobre" : /monedas/.test(fx) ? "monedas" : /lluvia/.test(fx) ? "cartas" : /confeti/.test(fx) ? "aplausos" : /rayos/.test(fx) ? "brillo" : f.chip ? "subida" : f.icono ? "pop" : ""; });

// ---------------- escena del vídeo ----------------
const ESC = ESCENARIOS[D.escenario]; if (!ESC) throw new Error("escenario desconocido " + D.escenario);
const ctx = { S, THREE, mat, caja, cil, bola, en, plano, lienzo, cartel, contorno, Persona, carta, sobre, cajaSobres, lata, carpeta, moneda, movil, lupa, rayos, texCarta, lluvia, rnd, lerp, cl, eo, eio };
const E = ESC(ctx, D);  // { prota:{x,y,z,ry}, npc?, mesa:{x,y,z}, luz:{...}, tick(t) }
// luces
const L = E.luz || {};
S.add(new THREE.HemisphereLight(L.cielo ?? 0xfff1e0, L.suelo ?? 0x40324a, L.hemi ?? 1.5));
const sol = new THREE.DirectionalLight(L.sol ?? 0xffe2c4, L.fuerza ?? 2.4); sol.position.set(...(L.dir || [4, 9, 6])); sol.castShadow = true;
sol.shadow.mapSize.set(1024, 1024); sol.shadow.camera.left = -8; sol.shadow.camera.right = 8; sol.shadow.camera.top = 8; sol.shadow.camera.bottom = -8; sol.shadow.camera.far = 40; sol.shadow.bias = -.0006; sol.shadow.normalBias = .02; S.add(sol); S.add(sol.target);
const borde = new THREE.DirectionalLight(L.borde ?? 0x9ec5ff, L.fuerzaBorde ?? 1.2); borde.position.set(-5, 4, -4); S.add(borde);
if (L.fondo !== undefined) S.background = new THREE.Color(L.fondo);
if (L.niebla) S.fog = new THREE.Fog(L.niebla[0], L.niebla[1], L.niebla[2]);
// personajes
const PJ = {}; const prota = PJ.prota = new Persona(D.prota || {}); en(prota.g, E.prota.x, E.prota.y || 0, E.prota.z, E.prota.ry || 0); prota.y0 = E.prota.y || 0;
for (const [k, o] of Object.entries(D.otros || {})) { const p = PJ[k] = new Persona(o); const pos = (E.pos && E.pos[k]) || E.npc || { x: E.prota.x + 1.6, z: E.prota.z - .4, ry: -.4 }; en(p.g, pos.x, pos.y || 0, pos.z, pos.ry || 0); p.y0 = pos.y || 0; }
// accesorios: se crean una vez, se muestran por frase
const PROPS = {};
function crearProp(spec) {
  const [tipo, arg] = String(spec).split(":"); const n = +(arg || 0);
  const o = (D.props && D.props[spec]) || {};
  switch (tipo) {
    case "carta": return carta(n, o); case "holo": return carta(n, { holo: true, ...o }); case "slab": return carta(n, { funda: o.funda || "PSA", nota: o.nota || "10", holo: o.holo, ...o });
    case "sobre": return sobre(o); case "caja": return cajaSobres(o); case "lata": return lata(o); case "carpeta": return carpeta(o); case "lupa": return lupa();
    case "movil": return movil(o.pantalla ? (x, w, h) => { x.fillStyle = o.fondo || "#0f1022"; x.fillRect(0, 0, w, h); x.fillStyle = "#fff"; x.font = "800 34px Inter"; x.textAlign = "center"; o.pantalla.split("|").forEach((l, i) => x.fillText(l, w / 2, 140 + i * 56)); } : null);
    case "moneda": return moneda();
    case "botella": { const G = new THREE.Group(); const b = cil(.13, .13, .45, 0x2d8a4e, { op: .75 }); G.add(b); const cu = cil(.05, .07, .16, 0x2d8a4e, { op: .75 }); cu.position.y = .3; G.add(cu); const co = cil(.045, .045, .07, 0x8d5a3b); co.position.y = .41; G.add(co); const pap = cil(.05, .05, .3, 0xf4f1de); pap.rotation.z = .3; G.add(pap); return G; }
    default: { if (E.props && E.props[tipo]) return E.props[tipo](ctx, n, o); return new THREE.Group(); }
  }
}
const ESC_MANO = (spec) => /^caja/.test(spec) ? .5 : /^lata/.test(spec) ? .55 : /^carpeta/.test(spec) ? .6 : .9;
function prop(spec) { if (!PROPS[spec]) { const p = crearProp(spec); p.visible = false; S.add(p); PROPS[spec] = p; } return PROPS[spec]; }
FR.forEach(f => [].concat(f.prop || []).forEach(prop));
// efectos por frase
const FX = FR.map((f, i) => {
  const fx = [].concat(f.fx || []); const out = [];
  for (const x of fx) {
    const [tipo0, en2] = x.split("@"), [tipo, arg] = tipo0.split(":"); const anc = en2 === "mesa" ? E.mesa : { x: E.prota.x, y: E.prota.y || 0, z: E.prota.z + .3 };
    if (tipo === "lluvia" || tipo === "monedas" || tipo === "confeti") {
      const G = new THREE.Group(); G.position.set(anc.x, 0, anc.z); S.add(G); G.visible = false;
      const fab = tipo === "monedas" ? () => moneda() : tipo === "confeti" ? (k) => { const c = caja(.08, .01, .12, [0xff4d6d, 0xffd23f, 0x3a86ff, 0x2ec27e, 0x9d4edd][k % 5], { sombra: false }); return c; } : (k) => carta(k + i * 7, { holo: k % 4 === 0 });
      const tick = lluvia(G, fab, +(arg || (tipo === "confeti" ? 60 : 18)), { suelo: anc.y ?? 0, area: tipo === "confeti" ? 4 : 2.4, paso: tipo === "confeti" ? .015 : .05, capa: tipo === "monedas" ? .03 : .004 });
      out.push({ G, tick });
    }
    if (tipo === "rayos") { const r = rayos(arg ? "#" + arg : "#ffd23f"); r.visible = false; S.add(r); out.push({ rayos: r }); }
  }
  return out;
});
// cartel final
const FINAL = { url: D.url || "pillaocartas.com" };

// ---------------- cámara ----------------
const tmpV = new THREE.Vector3();
function objetivo(nombre) { if (nombre === "mesa" || nombre === "detalle") return new THREE.Vector3(E.mesa.x, (E.mesa.y || 0) + .35, E.mesa.z); const p = PJ[nombre] || prota; return new THREE.Vector3(p.g.position.x, 1.45, p.g.position.z); }
function camara(f, k, idx) {
  const plan = f.cam || "plano", foco = f.foco || (plan === "detalle" ? "mesa" : "prota"); const c = objetivo(foco); const fp = PJ[foco] || prota; const ry = foco === "mesa" ? (prota.g.rotation.y) : fp.g.rotation.y;
  if (foco !== "mesa") c.y = fp.g.position.y + 1.6; else c.y += .2;
  const fwd = new THREE.Vector3(Math.sin(ry), 0, Math.cos(ry)), der = new THREE.Vector3(Math.cos(ry), 0, -Math.sin(ry));
  // [derecha, altura de la cámara, distancia, altura a la que mira]
  const P = { plano: [0, .3, 6.2, 0], cerca: [.2, .4, 4.3, .3], lado: [3.6, .4, 4.6, 0], ladoI: [-3.6, .4, 4.6, 0], alto: [.6, 3.6, 5.0, -.3], abierto: [0, 1.0, 10.5, .2], bajo: [.4, -1.0, 4.6, .3], detalle: [0, 1.1, 2.0, -.15], dos: [1.4, .4, 7.4, 0], espalda: [1.4, .7, -4.2, 0] }[plan] || [0, .3, 6.2, 0];
  const dolly = 1 - .08 * eio(k), lado = (idx % 2 ? 1 : -1) * .3 * k;
  const pos = c.clone().addScaledVector(der, P[0] + lado).addScaledVector(fwd, P[2] * dolly); pos.y = c.y + P[1];
  if (f.camOff) pos.add(new THREE.Vector3(...f.camOff));
  const mira = c.clone(); mira.y += P[3];
  if (plan === "dos") { const otro = PJ[f.con || Object.keys(PJ).find(q => q !== "prota")]; if (otro) { mira.x = (mira.x + otro.g.position.x) / 2; mira.z = (mira.z + otro.g.position.z) / 2; pos.x += (otro.g.position.x - c.x) / 2; } }
  CAM.position.copy(pos); CAM.lookAt(mira);
  CAM.fov = plan === "abierto" ? 48 : plan === "detalle" ? 36 : 42; CAM.updateProjectionMatrix();
}

// ---------------- subtítulos ----------------
function subtitulos(t) {
  const f = FR.find(x => t >= x.t0 - .05 && t < x.t0 + x.dur + .14); if (!f) return;
  const lt = t - f.t0, W3 = []; let grupo = [];
  f.words.forEach((w, k) => { grupo.push(w); const fin = /[.,!?;:…]$/.test(w.w) || grupo.length === 3; if (fin || k === f.words.length - 1) { W3.push(grupo); grupo = []; } });
  const gi = W3.findIndex(gr => lt < gr[gr.length - 1].t1 + .05); const gr = W3[gi < 0 ? W3.length - 1 : gi]; if (!gr) return;
  const t0g = gr[0].t0, ap = eb(cl((lt - t0g + .04) / .16));
  g.save(); g.translate(W / 2, 1390); g.scale(.85 + .15 * ap, .85 + .15 * ap);
  g.font = "900 82px 'Inter Display'"; g.textBaseline = "middle"; g.lineJoin = "round";
  const pal = gr.map(w => w.w.toUpperCase().replace(/[.,;:]+$/, "")), anchos = pal.map(p => g.measureText(p).width), esp = 22, total = anchos.reduce((a, b) => a + b, 0) + esp * (pal.length - 1);
  if (total > 960) { const k = 960 / total; g.scale(k, k); }
  let x = -total / 2;
  pal.forEach((p, k) => { const dicha = lt >= gr[k].t0 - .02; g.lineWidth = 16; g.strokeStyle = "#140d1c"; g.strokeText(p, x, 0); g.fillStyle = gr[k].k ? "#ffd23f" : (dicha ? "#ffffff" : "#ffffffd9"); g.fillText(p, x, 0); x += anchos[k] + esp; });
  g.restore();
}

// ---------------- pintar ----------------
window.renderAt = (t) => {
  const idx = Math.max(0, FR.findIndex((f, i) => t < (FR[i + 1] ? FR[i + 1].t0 : 1e9))); const f = FR[idx], lt = t - f.t0, k = cl(lt / (f.dur + .14));
  // poses de cada frase (se mantienen hasta que otra frase las cambie)
  for (let i = 0; i <= idx; i++) { const fi = FR[i]; const ps = fi.pose || {}; for (const [quien, v] of Object.entries(typeof ps === "string" ? { prota: ps } : ps)) { const [p, cara] = v.split("/"); PJ[quien] && PJ[quien].ponPose(p, i === idx ? fi.t0 : FR[i].t0, cara); } }
  for (const p of Object.values(PJ)) p.aplicar(t, t - p.tPose);
  // movimiento de los personajes (andar de un sitio a otro)
  if (f.mover) for (const [quien, m] of Object.entries(f.mover)) { const p = PJ[quien]; if (!p) continue; const kk = eio(cl(lt / (m.d || f.dur))); p.g.position.x = lerp(m.de[0], m.a[0], kk); p.g.position.z = lerp(m.de[1], m.a[1], kk); if (m.ry !== undefined) p.g.rotation.y = m.ry; }
  // accesorios visibles en esta frase
  for (const [spec, obj] of Object.entries(PROPS)) obj.visible = false;
  [].concat(f.prop || []).forEach((spec, j) => {
    const o = PROPS[spec]; o.visible = true; const donde = (Array.isArray(f.donde) ? f.donde[j] : f.donde) || "mano";
    if (donde === "mano" || donde === "manoI") { const m = donde === "mano" ? prota.manoD : prota.manoI; m.updateWorldMatrix(true, false); o.position.setFromMatrixPosition(m.matrixWorld); o.position.y += .3; o.position.z += .08; o.rotation.set(0, prota.g.rotation.y, 0); o.scale.setScalar(ESC_MANO(spec)); }
    else if (donde === "dos") { prota.manoD.updateWorldMatrix(true, false); prota.manoI.updateWorldMatrix(true, false); const a = new THREE.Vector3().setFromMatrixPosition(prota.manoD.matrixWorld), b = new THREE.Vector3().setFromMatrixPosition(prota.manoI.matrixWorld); o.position.copy(a.add(b).multiplyScalar(.5)); o.position.y += .25; o.position.z += .12; o.rotation.set(0, prota.g.rotation.y, 0); o.scale.setScalar(ESC_MANO(spec) * 1.1); if (/^(caja|lata|carpeta)/.test(spec)) o.position.y -= .35; }
    else if (donde === "mesa") { o.position.set(E.mesa.x + j * .75 - ([].concat(f.prop).length - 1) * .37, (E.mesa.y || 0) + .02, E.mesa.z); o.rotation.set(o.userData.plano ? -Math.PI / 2 : 0, 0, 0); o.scale.setScalar(1); }
    else if (donde === "flota") { const ry = prota.g.rotation.y; o.position.set(prota.g.position.x + Math.sin(ry) * .9 + Math.cos(ry) * .75, prota.g.position.y + 2.15 + Math.sin(t * 2) * .06, prota.g.position.z + Math.cos(ry) * .9 - Math.sin(ry) * .75); o.rotation.set(0, Math.sin(t * 1.3) * .5, 0); o.scale.setScalar(eb(cl(lt / .4)) * 1.3 * (ESC_MANO(spec) / .9)); }
    else if (donde.startsWith("pj:")) { const p = PJ[donde.slice(3)]; p.manoD.updateWorldMatrix(true, false); o.position.setFromMatrixPosition(p.manoD.matrixWorld); o.position.y += .3; o.rotation.set(0, p.g.rotation.y, 0); o.scale.setScalar(.9); }
    if (f.anim === "abrir" && o.userData.tapa) { const kk = cl((lt - .5) / .5); o.userData.tapa.position.y = .52 + kk * .5; o.userData.tapa.position.x = kk * .4; o.userData.tapa.rotation.z = -kk * 1.2; o.userData.tapa.visible = kk < .99; }
    if (f.anim === "girar") o.rotation.y += eio(cl(lt / .9)) * Math.PI * 2;
    if (o.userData.tick) o.userData.tick(t);
  });
  // efectos
  FX.forEach((lista, i) => lista.forEach(x => { const act = i <= idx && (i === idx || !!FR[i].fxQueda); if (x.G) { x.G.visible = act; if (act) x.tick(t - FR[i].t0 - .15); } if (x.rayos) { x.rayos.visible = i === idx; if (i === idx) { x.rayos.position.set(E.prota.x, (E.prota.y || 0) + 1.8, E.prota.z - .8); x.rayos.lookAt(CAM.position); x.rayos.rotateZ(t * .4); x.rayos.scale.setScalar(eo(cl(lt / .5)) * 1.1); } } }));
  if (E.tick) E.tick(t, idx, lt);
  // planos de detalle: solo las cosas (los personajes se esconden para que no tapen)
  for (const p of Object.values(PJ)) p.g.visible = f.cam !== "detalle";
  camara(f, k, idx);
  R.render(S, CAM);
  // capa 2D
  g.clearRect(0, 0, W, H); g.drawImage(gl, 0, 0);
  // viñeta suave
  const vg = g.createRadialGradient(W / 2, H * .45, H * .3, W / 2, H * .5, H * .75); vg.addColorStop(0, "#0000"); vg.addColorStop(1, "#0006"); g.fillStyle = vg; g.fillRect(0, 0, W, H);
  // icono y chip de la frase
  if (f.icono) { const ap = eb(cl(lt / .35)); const [id, pos] = String(f.icono).split("@"); const px = pos === "c" ? W / 2 : pos === "d" ? 830 : 250; icono(id, px, 300 + Math.sin(t * 2.2) * 8, ap * 1.05, Math.sin(t * 1.7) * .05); }
  if (f.chip) { const ap = eb(cl((lt - .25) / .35)); if (ap > 0) chip(f.chip, W / 2, 560, ap, f.chipCol || "#2ec27e"); }
  subtitulos(t);
  // final discreto
  const tf = t - (window.DUR - FIN - .2); if (tf > 0) { const a = eo(cl(tf / .5)); g.save(); g.globalAlpha = a; g.fillStyle = "#140d1cdd"; g.beginPath(); g.roundRect(W / 2 - 290, 1500, 580, 110, 55); g.fill(); g.fillStyle = "#ffd23f"; g.font = "900 58px 'Inter Display'"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(FINAL.url, W / 2, 1557); g.restore(); }
  // barra de progreso
  g.fillStyle = "#ffffff30"; g.fillRect(0, H - 10, W, 10); g.fillStyle = "#ffd23f"; g.fillRect(0, H - 10, W * cl(t / window.DUR), 10);
};
document.fonts.ready.then(() => { window.renderAt(0); window.__ready = true; });
