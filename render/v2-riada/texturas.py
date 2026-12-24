OSC, A1, BL = (24, 24, 44), (255, 210, 63), (255, 255, 255)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
rq = random.Random(6)
def neb(d):
    for _ in range(60): x, y, r = rq.random() * 1200, rq.random() * 900, rq.random() * 120 + 40; c = rq.choice(((58, 66, 104), (48, 56, 92), (70, 78, 118))); d.ellipse([x - r * 1.8, y - r * .5, x + r * 1.8, y + r * .5], fill=c)
grad("x_tormenta", [(0, (30, 36, 66)), (.6, (54, 64, 104)), (1, (92, 104, 142))], extra=neb)
def cosmos(d):
    for _ in range(500): x, y, r = rq.random() * 1200, rq.random() * 1600, rq.random() * 2.6 + .6; d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 246, 230))
grad("x_cosmos", [(0, (32, 14, 84)), (.4, (120, 40, 140)), (.7, (240, 104, 128)), (1, (255, 186, 120))], extra=cosmos); grad("x_nieve", [(0, (14, 20, 62)), (.6, (52, 60, 124)), (1, (120, 116, 170))])
im, d = lienzo(1400, 900, (40, 18, 96)); [d.ellipse([rq.random() * 1400, rq.random() * 900, 0, 0]) if False else None for _ in range(1)]
for _ in range(220): x, y, r = rq.random() * 1400, rq.random() * 620, rq.random() * 4 + 1; d.ellipse([x - r, y - r, x + r, y + r], fill=BL)
d.ellipse([820, 90, 1220, 490], fill=(255, 132, 98)); d.ellipse([700, 260, 1340, 330], outline=(255, 214, 140), width=16); d.ellipse([140, 150, 300, 310], fill=(96, 220, 210)); d.rectangle([0, 620, 1400, 900], fill=(62, 178, 160)); [d.polygon([(x, 640), (x + 70, 420 + (x % 90)), (x + 140, 640)], fill=(44, 132, 140)) for x in range(-20, 1400, 170)]; [d.ellipse([x, 590, x + 110, 660], fill=(255, 104, 160)) for x in range(60, 1400, 260)]; im.save(T + "/x_univ.png")
cartel("x_no", 1000, 560, BL, ["SEGURO:", "NO CUBRE"], (214, 40, 54), 190); cartel("x_retraso", 900, 360, BL, ["¿SE RETRASA?"], OSC, 132); cartel("x_nihablar", 1000, 420, A1, ["¡NI HABLAR!"], OSC, 178); cartel("x_24", 640, 640, BL, ["24"], (214, 40, 54), 400, lambda d: d.rectangle([0, 0, 640, 130], fill=(214, 40, 54))); cartel("x_cerrado", 800, 320, (178, 40, 52), ["FELICES FIESTAS"], BL, 96)
cartel("x_gratis", 760, 340, (60, 176, 96), ["GRATIS"], BL, 200); im, d = lienzo(1024, 1024, (62, 84, 120)); [d.rectangle([x * 256, y * 128, x * 256 + 250, y * 128 + 122], fill=(74, 98, 138)) for x in range(4) for y in range(8)]; im.save(T + "/x_pared.png")
im, d = lienzo(1024, 1024, (150, 78, 66))
for f in range(16): [d.rounded_rectangle([k * 128 + (64 if f % 2 else 0) + 4, f * 64 + 4, k * 128 + (64 if f % 2 else 0) + 124, f * 64 + 60], 8, fill=(176 + (k * 7 + f * 3) % 22, 92, 74)) for k in range(-1, 9)]
im.save(T + "/x_ladrillo.png")
for n, a, b in (("x_p1", (255, 128, 92), (255, 190, 110)), ("x_p2", (70, 200, 190), (190, 250, 210)), ("x_p3", (150, 96, 240), (240, 150, 250)), ("x_p4", (255, 206, 80), (255, 246, 180)), ("x_p5", (90, 160, 255), (220, 240, 255))): ruido(n, 1024, 512, a, b, 260, 60, 4).save(f"{T}/{n}.png")
