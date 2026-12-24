OSC, A1, BL = (24, 18, 32), (255, 210, 63), (255, 255, 255)
# cielo de atardecer con un sol enorme
h, w = 2400, 2400; y = np.linspace(0, 1, h)[:, None]; c = [(0, (30, 22, 78)), (.24, (58, 38, 112)), (.40, (160, 62, 128)), (.53, (255, 118, 82)), (.61, (255, 190, 104)), (1, (255, 214, 140))]
im = np.stack([np.interp(y[:, 0], [q[0] for q in c], [q[1][k] for q in c]) for k in range(3)], 1)[:, None, :].repeat(w, 1); yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot(xx - 1200, yy - 1200)
gl = np.clip(1 - r / 900, 0, 1)[..., None] ** 2.2; im = im * (1 - gl * .55) + np.array((255, 214, 140)) * gl * .55; so = np.clip((236 - r) / 4, 0, 1)[..., None]; im = im * (1 - so) + np.array((255, 244, 214)) * so
rs = np.random.RandomState(5)
for k in range(13):   # nubes alargadas
    cy, cx, a, b = rs.uniform(820, 1330), rs.uniform(500, 1900), rs.uniform(200, 520), rs.uniform(7, 19); m = (np.clip(1 - ((xx - cx) / a) ** 2 - ((yy - cy) / b) ** 2, 0, 1) ** .7)[..., None] * .75; im = im * (1 - m) + np.array((255, 170, 130) if k % 2 else (120, 60, 130)) * m
Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(T + "/x_ocaso.png")
# noche verde azulada con auroras
im = np.array((8, 14, 38)) * (1 - y[..., None]) + np.array((20, 70, 88)) * y[..., None]; im = im.repeat(w, 1)
for k, (co, y0) in enumerate((((60, 240, 190), 820), ((90, 140, 255), 1050), ((190, 90, 255), 640))):
    lin = y0 + 90 * np.sin(xx[0] / 210 + k * 2) + 40 * np.sin(xx[0] / 77 + k); q = np.clip(1 - np.abs(yy - lin) / 170, 0, 1)[..., None] ** 2 * (.55 + .2 * np.sin(xx / 23 + k))[..., None]; im = im * (1 - q * .7) + np.array(co) * q * .7
im = Image.fromarray(im.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); [d.ellipse([a - q, b - q, a + q, b + q], fill=(235, 245, 255)) for a, b, q in ((rs.uniform(0, w), rs.uniform(0, 1700), rs.uniform(.8, 3)) for _ in range(420))]; im.save(T + "/x_aurora.png")
# piedra: losas y muro
def piedra(n, a, b, j, nx, ny, desf):
    im = ruido(n, 1024, 1024, a, b, 90, 90, 4); d = ImageDraw.Draw(im); q, p = 1024 // nx, 1024 // ny
    for f in range(ny):
        d.line([0, f * p, 1024, f * p], fill=j, width=9)
        for k in range(nx + 1): x = k * q + (q // 2 if desf and f % 2 else 0); d.line([x, f * p, x, f * p + p], fill=j, width=9)
    im.save(f"{T}/{n}.png")
piedra("x_suelo", (74, 88, 112), (112, 128, 150), (40, 48, 70), 4, 4, False); piedra("x_muro", (52, 62, 92), (84, 96, 128), (28, 34, 58), 4, 8, True); ruido("x_marmol", 512, 512, (128, 112, 150), (186, 168, 196), 60, 200, 4).save(T + "/x_marmol.png")
for n in ("10", "100", "200", "242"): im, d = lienzo(900, 640, (255, 210, 63) if n == "242" else (252, 248, 238)); d.rectangle([0, 0, 900, 190], fill=(30, 22, 40)); centro(d, 450, 92, "INTENTO", 150, (255, 255, 255)); centro(d, 450, 404, n, 440, (30, 22, 40) if n == "242" else (214, 30, 48)); im.save(f"{T}/x_i{n}.png")

# segunda mitad: pueblo, cielo, adoquines, cuadro, cocina
def cielo(n, a, b, nub):
    im = Image.fromarray((np.array(a) * (1 - np.linspace(0, 1, 1400)[:, None, None]) + np.array(b) * np.linspace(0, 1, 1400)[:, None, None]).repeat(1400, 1).astype(np.uint8)); d = ImageDraw.Draw(im); q = np.random.RandomState(8)
    for _ in range(nub):
        x, y_ = q.uniform(0, 1400), q.uniform(250, 1000)
        for _ in range(9): r_ = q.uniform(20, 58); a_, b_ = x + q.uniform(-120, 120), y_ + q.uniform(-18, 18); d.ellipse([a_ - r_ * 1.5, b_ - r_, a_ + r_ * 1.5, b_ + r_], fill=(255, 255, 255))
    im.filter(ImageFilter.GaussianBlur(5)).save(f"{T}/{n}.png")
cielo("x_pueblo", (92, 150, 238), (255, 214, 170), 9); cielo("x_cielo", (72, 158, 246), (206, 236, 255), 8)
im = ruido("x_adoq", 1024, 1024, (176, 160, 160), (206, 190, 182), 60, 60, 3); d = ImageDraw.Draw(im)
for f in range(16):
    for k in range(-1, 9): x = k * 128 + (64 if f % 2 else 0); d.rounded_rectangle([x + 3, f * 64 + 3, x + 125, f * 64 + 61], 18, outline=(132, 116, 126), width=7)
im.save(T + "/x_adoq.png")
im, d = lienzo(700, 800, (120, 205, 235)); d.rectangle([0, 600, 700, 800], fill=(110, 190, 110)); d.rounded_rectangle([210, 300, 490, 560], 60, fill=(242, 199, 155)); d.rounded_rectangle([170, 130, 530, 330], 30, fill=(255, 106, 61)); d.rectangle([150, 310, 550, 345], fill=(35, 28, 48)); [d.ellipse([x - 34, 380, x + 34, 460], fill=BL) for x in (290, 410)]; [d.ellipse([x - 14, 405, x + 14, 440], fill=OSC) for x in (290, 410)]; d.arc([300, 440, 400, 520], 20, 160, fill=OSC, width=10); d.rectangle([260, 560, 440, 700], fill=(242, 199, 155)); im.save(T + "/x_cuadro.png")
im, d = lienzo(1200, 520, A1); centro(d, 600, 190, "1.000", 330, (30, 22, 40)); centro(d, 600, 430, "VICTORIAS", 130, (214, 30, 48)); im.save(T + "/x_mil.png")
im, d = lienzo(1024, 1024, (250, 240, 222)); [d.rectangle([x * 256, y_ * 256, x * 256 + 256, y_ * 256 + 256], fill=(226, 128, 92)) for x in range(4) for y_ in range(4) if (x + y_) % 2]; im.save(T + "/x_baldosa.png")
im, d = lienzo(1024, 512, (214, 224, 226))
for x in range(8):
    for y_ in range(4): d.rounded_rectangle([x * 128 + 4, y_ * 128 + 4, x * 128 + 124, y_ * 128 + 124], 10, fill=(244, 250, 250) if (x + y_) % 2 else (150, 214, 216)); (x + y_) % 2 and d.regular_polygon((x * 128 + 64, y_ * 128 + 64, 30), 4, 45, fill=(255, 170, 90))
im.save(T + "/x_azulejo.png")
