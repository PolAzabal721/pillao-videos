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
