// Montaje: cámara por escena, transiciones, subtítulos palabra a palabra, gancho y final. Usa motor.js + escenas.js + DATOS.
"use strict";
const D = window.DATOS;
// Voz grabada (voz.js): duración real y tiempos de cada palabra
if (window.VOZ && VOZ.frases) VOZ.frases.forEach((v, i) => { const f = D.frases[i]; if (f && v) { f.d = v.d; f.w = v.w; } });
D.frases = D.frases.filter(f => f.e !== "precio");
SEED = Math.floor(hash(D.id) * 1e6) % 10007 + 1;
const IMGS = {}; let listo = false;
const CAMS = ["acerca", "aleja", "izq", "der", "sube", "baja", "fija_viva", "diagonal"]; // prueba fluida: sin giros ni acercones bruscos
const TRANS = ["zoom", "empuje", "iris", "diagonal", "zoom", "empuje"]; // prueba fluida: solo transiciones suaves

// Tiempos: si no hay voz, se estiman (14 caracteres por segundo)
(function tiempos() {
  let t = 0.35;
  D.frases.forEach((f, i) => { const limpio = f.f.replace(/\*/g, "");
    if (!f.d) f.d = Math.max(1.6, limpio.length / 14.5);
    f.t0 = (f.t0 != null) ? f.t0 : t; t = f.t0 + f.d + (f.pausa != null ? f.pausa : .28);
    const pal_ = limpio.split(/\s+/).filter(Boolean);
    if (!f.w || !f.w.length) { const tot = pal_.reduce((a, w) => a + w.length + 1, 0); let acc = 0; f.w = pal_.map(w => { const a = acc / tot * f.d; acc += w.length + 1; return [w, a, acc / tot * f.d]; }); }
    // palabras clave (*...*)
    const claves = new Set(); (f.f.match(/\*([^*]+)\*/g) || []).forEach(m => m.replace(/\*/g, "").split(/\s+/).forEach(x => claves.add(x.toLowerCase().replace(/[.,:;!?¿¡«»"]/g, ""))));
    f.w.forEach(w => w[3] = claves.has(w[0].toLowerCase().replace(/[.,:;!?¿¡«»"]/g, "")));
    f.cam = CAMS[Math.floor(rnd(i * 17 + 3) * CAMS.length)]; f.trans = TRANS[Math.floor(rnd(i * 29 + 5) * TRANS.length)];
    f.pal = Math.floor(rnd(i * 13 + 1) * PALETAS.length);
  });
  window.DUR = Math.ceil((t + 1.9) * 30) / 30; D.DUR = window.DUR;
})();
// Mascota: sale en algunas escenas (no en portadas ni A/B), alternando lado, con gesto según la frase
const SIN_MASCOTA = new Set(["portada", "pregunta", "comparativa", "comparativa_b", "ab", "titular", "pantalla_partida", "glitch", "linterna", "revelado", "chat_movil", "precio"]);
D.frases.forEach((f, i) => { const txt = f.f;
  f.masc = !SIN_MASCOTA.has(f.e) && !f.e.startsWith("c:") && (f.mascota != null ? f.mascota : rnd(i * 23 + 7) < .55);
  f.gesto = f.gesto || (/\?/.test(txt) ? "piensa" : /miedo|terror|oscur|zombi|muert|robar|robo/i.test(txt) ? "miedo" : /fracas|hundi|cay|perd|desastre|fatal|mal\b/i.test(txt) ? "triste" : /premio|récord|record|millon|vendi|arras|gan/i.test(txt) ? "celebra" : /\d|\*/.test(txt) ? "sorpresa" : ["feliz", "senala", "guino"][Math.floor(rnd(i * 5) * 3)]);
  f.lado = (i % 2) ? 1 : -1; });
function mascotaEscena(f, lt) { if (!f.masc) return; const ent = eb(cl(lt / .45)), sal = 1 - sg(lt, f.d + .05, f.d + .28); const x = f.lado > 0 ? 790 : 180;
  alfa(sal, () => mascota(x, 1215 + (1 - ent) * 500, .82, f.gesto, lt, -f.lado)); }
// paletas: que dos escenas seguidas no compartan paleta, y que las escenas pidan su ambiente si lo tienen
D.frases.forEach((f, i) => { const pref = (window.PREF_PAL || {})[f.e]; if (pref) f.pal = PALETAS.findIndex(p => p.n === pref[Math.floor(rnd(i * 41 + 2) * pref.length)]); if (i && f.pal === D.frases[i - 1].pal) f.pal = (f.pal + 5) % PALETAS.length; });

// Imágenes (portadas)
const cargas = (D.juegos || []).map((j, i) => new Promise(res => { if (!j.img) return res(); const im = new Image(); im.onload = () => { IMGS[i] = im; res(); }; im.onerror = () => res(); im.src = j.img; }));
Promise.all([document.fonts.ready, ...cargas]).then(() => { listo = true; window.__ready = true; });

const SUBIR = new Set(["ordenador_viejo", "fogata", "casa_noche", "isla", "campo", "llanura", "desierto_noche", "sofa", "laboratorio", "oficina", "garaje", "banco", "juzgado", "carretera", "estadio", "dados", "ladron", "zombis", "puerta_magica", "revelado", "linterna", "bosque", "nieve", "volcan", "planeta_alien", "ciudad_sumergida", "oficina_noche", "ciudad_noche", "ciudad_dia", "ciudad_crece", "ciudad_pixel", "pizarra", "cohete", "llamas", "zombis", "aldea_japonesa", "cueva", "rascacielos", "servidores", "monedas"]);
function camara(f, lt) {
  const p = cl(lt / Math.max(1, f.d + .3)), e = eio(p); let z = 1, x = 0, y = 0, r = 0;
  switch (f.cam) {
    case "acerca": z = 1.04 + .1 * e; break; case "aleja": z = 1.16 - .1 * e; break;
    case "izq": z = 1.12; x = 50 - 100 * e; break; case "der": z = 1.12; x = -50 + 100 * e; break;
    case "sube": z = 1.12; y = 60 - 120 * e; break; case "baja": z = 1.12; y = -60 + 120 * e; break;
    case "giro": z = 1.12 + .04 * e; r = (-.025 + .05 * e); break; case "fija_viva": z = 1.06 + Math.sin(lt * 1.3) * .01; x = Math.sin(lt * .9) * 8; y = Math.cos(lt * .7) * 8; break;
    case "acerca_rapido": z = 1.02 + .14 * eo(cl(lt / 1.2)); break; case "diagonal": z = 1.12; x = -40 + 80 * e; y = 40 - 80 * e; break; }
  if (SUBIR.has(f.e)) y -= 130;
  g.translate(W / 2 + x, H / 2 + y); g.rotate(r); g.scale(z, z); g.translate(-W / 2, -H / 2);
}
function dibujaEscena(i, lt) {
  const f = D.frases[i]; const fn = f.e.startsWith("c:") ? ((a, b, c, d) => ESC.__comp(a, b, c, d, f.e.slice(2))) : (ESC[f.e] || ESC.portada);
  g.save(); camara(f, lt); try { fn(lt, f.d, pal(f.pal), { i, f, n: Math.floor(rnd(i * 7 + 11) * 1000), juegos: D.juegos, IMGS }); } catch (e) { console.log("escena", f.e, e.message); } g.restore();
  mascotaEscena(f, lt);
}
const lienzos = [document.createElement("canvas"), document.createElement("canvas")]; lienzos.forEach(c => { c.width = W; c.height = H; });
function enLienzo(k, fn) { const prev = g; g = lienzos[k].getContext("2d"); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, W, H); fn(); g = prev; return lienzos[k]; }

function transicion(tipo, p, A, B) { // A = escena anterior, B = nueva; p de 0 a 1
  const e = eio(p);
  switch (tipo) {
    case "flash": g.drawImage(p < .5 ? A : B, 0, 0); alfa(1 - Math.abs(p - .5) * 2, () => rect(0, 0, W, H, "#ffffff")); break;
    case "zoom": alfa(1 - e, () => en(W / 2, H / 2, 1 + e * .6, 0, () => g.drawImage(A, -W / 2, -H / 2))); alfa(e, () => en(W / 2, H / 2, 1.4 - .4 * e, 0, () => g.drawImage(B, -W / 2, -H / 2))); break;
    case "barrido": { const dx = W * e; for (let k = 0; k < 5; k++) alfa(.22, () => { g.drawImage(A, -dx - k * 40, 0); g.drawImage(B, W - dx - k * 40, 0); }); g.drawImage(A, -dx, 0); g.drawImage(B, W - dx, 0); break; }
    case "glitch": g.drawImage(p < .5 ? A : B, 0, 0); for (let k = 0; k < 14; k++) { const y = rnd(k + Math.floor(p * 20)) * H, h = 20 + rnd(k * 3 + Math.floor(p * 30)) * 120, dx = (rnd(k * 5 + Math.floor(p * 40)) - .5) * 260 * Math.sin(p * Math.PI);
      g.drawImage(p < .5 ? B : A, 0, y, W, h, dx, y, W, h); } alfa(.35 * Math.sin(p * Math.PI), () => { g.globalCompositeOperation = "screen"; g.drawImage(B, 14, 0); }); break;
    case "iris": g.drawImage(A, 0, 0); g.save(); g.beginPath(); g.arc(W / 2, H / 2, e * H * .62, 0, TAU); g.clip(); g.drawImage(B, 0, 0); g.restore(); anillo(W / 2, H / 2, e * H * .62, "#ffffff", 14 * (1 - e)); break;
    case "diagonal": g.drawImage(A, 0, 0); g.save(); g.beginPath(); const k2 = e * (W + H) * 1.1; g.moveTo(0, 0); g.lineTo(k2, 0); g.lineTo(k2 - H, H); g.lineTo(0, H); g.closePath(); g.clip(); g.drawImage(B, 0, 0); g.restore(); break;
    case "persiana": g.drawImage(A, 0, 0); for (let k = 0; k < 10; k++) { const h = H / 10, pk = cl(e * 1.6 - k * .06); g.drawImage(B, 0, k * h, W, h * pk, 0, k * h, W, h * pk); } break;
    case "empuje": g.drawImage(A, 0, -H * e); g.drawImage(B, 0, H - H * e); break;
    case "giro": alfa(1 - e, () => en(W / 2, H / 2, 1 - e * .3, e * .6, () => g.drawImage(A, -W / 2, -H / 2))); alfa(e, () => en(W / 2, H / 2, .7 + .3 * e, (e - 1) * .6, () => g.drawImage(B, -W / 2, -H / 2))); break;
    case "pixel": { const s = Math.max(1, Math.round(60 * Math.sin(p * Math.PI))); const src = p < .5 ? A : B; const tmp = lienzos[2] || (lienzos[2] = Object.assign(document.createElement("canvas"), { width: W, height: H }));
      const tc = tmp.getContext("2d"); tc.imageSmoothingEnabled = false; tc.clearRect(0, 0, W, H); tc.drawImage(src, 0, 0, W / s, H / s); g.imageSmoothingEnabled = false; g.drawImage(tmp, 0, 0, W / s, H / s, 0, 0, W, H); g.imageSmoothingEnabled = true; break; }
    case "tinta": g.drawImage(A, 0, 0); g.save(); g.beginPath(); for (let k = 0; k < 9; k++) { const x = rnd(k + 3) * W, y = rnd(k * 7 + 3) * H; g.moveTo(x, y); g.arc(x, y, e * (380 + rnd(k) * 380), 0, TAU); } g.clip(); g.drawImage(B, 0, 0); g.restore(); break;
    case "sacudida": { const s = (1 - e) * 40; g.drawImage(B, (rnd(Math.floor(p * 30)) - .5) * s, (rnd(Math.floor(p * 30) + 5) - .5) * s); alfa((1 - e) * .5, () => rect(0, 0, W, H, "#000000")); break; }
    default: g.drawImage(B, 0, 0);
  }
}

// ---------------- subtítulos (2-4 palabras por golpe) ----------------
function trozos(f) { if (f._tr) return f._tr; const out = []; let cur = [];
  f.w.forEach((w, k) => { cur.push(w); const largo = cur.map(x => x[0]).join(" ").length; const fin = /[.,:;!?»]$/.test(w[0]);
    if (largo > 15 || cur.length >= 4 || (fin && largo > 6) || k === f.w.length - 1) { out.push(cur); cur = []; } });
  if (cur.length) out.push(cur); f._tr = out; return out; }
function subtitulos(f, lt) {
  if (D.sinSubs) return; const tr = trozos(f); let tz = tr.find(c => lt >= c[0][1] - .05 && lt <= c[c.length - 1][2] + .2) || null;
  if (!tz) { const prev = tr.filter(c => c[0][1] <= lt); tz = prev[prev.length - 1]; if (!tz || lt > tz[tz.length - 1][2] + .5) return; }
  const t0 = tz[0][1], aparece = eb(cl((lt - t0) / .18)); const tam = 92, y = 1385;
  const anchos = tz.map(w => textoAncho(w[0], tam)); const esp = 48; let tot = anchos.reduce((a, b) => a + b, 0) + esp * (tz.length - 1);
  // si no cabe en una línea, dos líneas
  let lineas = [tz]; if (tot > 900 && tz.length > 1) { const m = Math.ceil(tz.length / 2); lineas = [tz.slice(0, m), tz.slice(m)]; }
  lineas.forEach((ln, li) => { const an = ln.map(w => textoAncho(w[0], tam)); const tw = an.reduce((a, b) => a + b, 0) + esp * (ln.length - 1); let x = W / 2 - tw / 2; const yy = y + (li - (lineas.length - 1) / 2) * tam * 1.12;
    ln.forEach((w, k) => { const activo = lt >= w[1] - .03; const ya = lt >= w[1] - .03; const pop = activo ? eb(cl((lt - w[1]) / .16)) : 0; const s = .9 + .1 * aparece + (activo && lt < w[2] ? .06 * pop : 0);
      const col = w[3] ? "#ffd23f" : "#ffffff";
      en(x + an[k] / 2, yy, s, 0, () => { g.font = `900 ${tam}px "Inter Display"`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; g.lineWidth = 20; g.strokeStyle = "rgba(0,0,0,.92)"; g.strokeText(w[0], 0, 0);
        g.fillStyle = ya ? col : "rgba(255,255,255,.55)"; g.fillText(w[0], 0, 0); });
      x += an[k] + esp; }); });
}
// ---------------- gancho (0–2,6 s) ----------------
function gancho(t) {
  if (!D.gancho || t > 2.9) return; const ent = eb(cl(t / .32)), sal = 1 - sg(t, 2.45, 2.9); const sh = t < .45 ? (1 - t / .45) * 18 : 0;
  alfa(sal, () => en(W / 2 + (rnd(Math.floor(t * 30)) - .5) * sh, 470 + (rnd(Math.floor(t * 30) + 9) - .5) * sh, .4 + .6 * ent, (1 - ent) * -.08, () => {
    g.font = `900 112px "Inter Display"`; const lin = []; let cur = ""; for (const p of D.gancho.split(" ")) { const pr = cur ? cur + " " + p : p; if (g.measureText(pr).width > 880 && cur) { lin.push(cur); cur = p; } else cur = pr; } lin.push(cur);
    const alto = lin.length * 124 + 60, ancho = Math.max(...lin.map(l => g.measureText(l).width)) + 90;
    g.save(); g.shadowColor = "rgba(0,0,0,.55)"; g.shadowBlur = 40; g.shadowOffsetY = 16; rr(-ancho / 2, -alto / 2, ancho, alto, 34, "#ffd23f"); g.restore();
    lin.forEach((l, k) => texto(l, 0, (k - (lin.length - 1) / 2) * 124 + 6, 112, "#111111")); })); }
// ---------------- marca discreta ----------------
function marcaFinal(t) { const ult = D.frases[D.frases.length - 1]; const t1 = ult.t0 + ult.d + .15; const a = sg(t, t1, t1 + .35); if (a <= 0) return;
  alfa(a * .78, () => rect(0, 0, W, H, "#0b0b14")); const s = eb(cl((t - t1) / .5));
  en(W / 2, 860, .6 + .4 * s, 0, () => { g.save(); g.shadowColor = "rgba(0,0,0,.5)"; g.shadowBlur = 40; rr(-400, -120, 800, 240, 60, "#ffd23f"); g.restore(); texto("pillaojuegos.com", 0, 4, 84, "#111111"); });
  alfa(a, () => texto("Síguenos para más historias", W / 2, 1080, 46, "#ffffff", 800)); }
window.renderAt = function (t) {
  g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, W, H);
  let i = D.frases.findIndex((f, k) => t < (D.frases[k + 1] ? D.frases[k + 1].t0 : 1e9)); if (i < 0) i = D.frases.length - 1;
  const f = D.frases[i]; const lt = t - (i === 0 ? 0 : f.t0); const TD = .5;
  if (i > 0 && lt < TD && f.trans) { const prev = D.frases[i - 1]; const A = enLienzo(0, () => dibujaEscena(i - 1, t - (i - 1 === 0 ? 0 : prev.t0)));
    const B = enLienzo(1, () => dibujaEscena(i, lt)); transicion(f.trans, lt / TD, A, B); }
  else dibujaEscena(i, lt);
  vineta(.42); grano(t);
  subtitulos(f, t - f.t0);
  gancho(t); marcaFinal(t);
};
window.render = window.renderAt;
