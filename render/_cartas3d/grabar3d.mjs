// Graba una historia de Pillao Cartas en 3D: pinta cada fotograma (WebGL por software) y lo pasa a ffmpeg. Escribe video.mp4 y t0.json.
import { chromium } from "playwright";
import { spawn } from "child_process";
import { writeFileSync } from "fs";
const FPS = 30, PUERTO = process.env.PUERTO || "8744", P = process.env.PROYECTO;
const b = await chromium.launch({ args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--disable-web-security"] });
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on("pageerror", e => { console.log("ERROR página:", e.message); process.exitCode = 1; });
await p.goto(`http://localhost:${PUERTO}/${P}/index.html`); await p.waitForFunction(() => window.__ready === true, null, { timeout: 90000 });
const DUR = await p.evaluate(() => window.DUR); writeFileSync("t0.json", JSON.stringify(await p.evaluate(() => DATOS.frases.map(f => ({ t0: f.t0, e: f.e })))));
console.log("duración", DUR);
const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "video.mp4"], { stdio: ["pipe", "inherit", "inherit"] });
const N = Math.round(DUR * FPS), t1 = Date.now();
for (let i = 0; i < N; i++) {
  const url = await p.evaluate(t => { window.renderAt(t); return document.getElementById("c").toDataURL("image/jpeg", .92); }, i / FPS);
  const buf = Buffer.from(url.split(",")[1], "base64"); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once("drain", r));
  if (i % 300 === 0) console.log("fotograma", i, "/", N, Math.round((Date.now() - t1) / 1000) + " s");
}
ff.stdin.end(); await new Promise(r => ff.on("close", r)); await b.close();
