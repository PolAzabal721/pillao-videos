// Voz de Marcos (ElevenLabs) con tiempos por palabra para un proyecto del lote 3. Se ejecuta en la carpeta del proyecto.
// Escribe voz/NN.mp3 y voz.js (window.VOZ = {frases:[{d, w:[[palabra, t0, t1], ...]}]}). Si ya existe voz.js con voz, no gasta nada.
import { readFileSync, writeFileSync, mkdirSync, existsSync } from "fs";
import { execFileSync } from "child_process";
const K = process.env.ELEVENLABS_API_KEY, NOM = (process.env.VOZ_NOMBRE || "Marcos The Agent").toLowerCase(), H = { "xi-api-key": K };
if (existsSync("voz.js") && /window\.VOZ/.test(readFileSync("voz.js", "utf8")) && process.env.REHACER !== "1") { console.log("ya tiene voz"); process.exit(0); }
const window = {}; eval(readFileSync("datos.js", "utf8")); const D = window.DATOS;
const j = async (u) => { const r = await fetch("https://api.elevenlabs.io" + u, { headers: H }); if (!r.ok) throw new Error(u + " " + r.status + " " + (await r.text()).slice(0, 200)); return r.json(); };
let voz = null;
try { const v = await j("/v2/voices?page_size=100&search=" + encodeURIComponent(NOM.split(" ")[0])); voz = (v.voices || []).find(x => x.name.toLowerCase().includes(NOM)) || (v.voices || [])[0]; } catch (e) { console.log("voces:", e.message); }
if (!voz) throw new Error("No encuentro la voz " + NOM);
console.log("voz:", voz.name);
const modelos = [process.env.VOZ_MODELO || "eleven_multilingual_v2", "eleven_multilingual_v2"];
mkdirSync("voz", { recursive: true }); const out = [];
for (let i = 0; i < D.frases.length; i++) {
  const texto = D.frases[i].f.replace(/\*/g, ""); let r, data = null;
  for (const modelo of modelos) {
    for (let n = 0; n < 30; n++) {
      r = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voz.voice_id}/with-timestamps?output_format=mp3_44100_128`, { method: "POST", headers: { ...H, "content-type": "application/json" },
        body: JSON.stringify({ text: texto, model_id: modelo, voice_settings: { stability: .45, similarity_boost: .8, style: .35, use_speaker_boost: true } }) });
      if (r.status !== 429 && r.status < 500) break; console.log("ocupado", r.status); await new Promise(z => setTimeout(z, 4000 + Math.random() * 8000)); }
    if (r.ok) { data = await r.json(); break; } console.log("modelo", modelo, r.status, (await r.text()).slice(0, 200));
  }
  if (!data) throw new Error("TTS sin respuesta en la frase " + i);
  const f = `voz/${String(i).padStart(2, "0")}.mp3`; writeFileSync(f, Buffer.from(data.audio_base64, "base64"));
  const dur = +execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).toString().trim();
  const a = data.alignment || data.normalized_alignment; const ws = []; let cur = "", t0 = null, t1 = 0;
  a.characters.forEach((ch, k) => { if (/\s/.test(ch)) { if (cur) ws.push([cur, t0, t1]); cur = ""; t0 = null; } else { if (t0 == null) t0 = a.character_start_times_seconds[k]; cur += ch; t1 = a.character_end_times_seconds[k]; } });
  if (cur) ws.push([cur, t0, t1]);
  out.push({ d: +dur.toFixed(3), w: ws.map(w => [w[0], +w[1].toFixed(3), +w[2].toFixed(3)]) }); console.log(i, dur.toFixed(2), texto);
}
writeFileSync("voz.js", "window.VOZ = " + JSON.stringify({ frases: out }) + ";\n");
