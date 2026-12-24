OSC, A1, BL = (26, 20, 34), (255, 210, 63), (255, 255, 255)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
grad("x_dia", [(0, (76, 140, 226)), (.6, (170, 214, 246)), (1, (255, 232, 200))]); grad("x_plaga", [(0, (30, 44, 58)), (.5, (70, 106, 84)), (.8, (150, 180, 90)), (1, (196, 210, 120))]); grad("x_campo", [(0, (255, 150, 90)), (.5, (255, 196, 130)), (1, (255, 236, 190))], extra=lambda d: d.ellipse([572, 760, 688, 1020], fill=(255, 250, 226)))
im = ruido("x_adoq", 1024, 1024, (150, 138, 146), (180, 168, 170), 60, 60, 3); d = ImageDraw.Draw(im)
for f in range(16):
    for k in range(-1, 9): x = k * 128 + (64 if f % 2 else 0); d.rounded_rectangle([x + 3, f * 64 + 3, x + 125, f * 64 + 61], 18, outline=(108, 98, 112), width=7)
im.save(T + "/x_adoq.png")
def piedra(n, a, b, j, nx, ny):
    im = ruido(n, 1024, 1024, a, b, 90, 90, 4); d = ImageDraw.Draw(im); q, p = 1024 // nx, 1024 // ny
    for f in range(ny):
        d.line([0, f * p, 1024, f * p], fill=j, width=9)
        for k in range(nx + 1): x = k * q + (q // 2 if f % 2 else 0); d.line([x, f * p, x, f * p + p], fill=j, width=9)
    im.save(f"{T}/{n}.png")
piedra("x_templo", (74, 92, 66), (112, 130, 84), (38, 50, 40), 4, 8); piedra("x_muro", (120, 112, 128), (156, 146, 156), (78, 72, 90), 4, 8); ruido("x_prado", 1024, 1024, (150, 168, 74), (190, 200, 96), 60, 60, 4).save(T + "/x_prado.png")
cartel("x_cuar", 1100, 420, A1, ["CUARENTENA"], OSC, 168); cartel("x_2005", 700, 300, BL, ["2005"], OSC, 230); cartel("x_reinicio", 960, 420, (214, 40, 54), ["REINICIAR"], BL, 176); cartel("x_seguro", 760, 380, (60, 176, 96), ["SOLO AQUÍ"], BL, 136)
im, d = lienzo(1200, 800, (240, 246, 250)); d.line([(110, 690), (1120, 690)], fill=OSC, width=10); d.line([(110, 690), (110, 80)], fill=OSC, width=10); d.line([(110 + 10 * k, 690 - 560 / (1 + math.exp(-(k - 50) / 8))) for k in range(100)], fill=(214, 40, 54), width=20, joint="curve"); [d.ellipse([200 + 110 * k - 30, 200 - (k % 3) * 40, 200 + 110 * k + 30, 260 - (k % 3) * 40], fill=(120, 200, 80)) for k in range(4)]; centro(d, 640, 750, "CONTAGIOS", 76, OSC); im.save(T + "/x_graf.png")
im, d = lienzo(960, 720, (130, 190, 230)); d.rectangle([0, 460, 960, 720], fill=(160, 150, 156)); [d.rectangle([x, 260 - (x % 3) * 40, x + 150, 470], fill=(236, 214, 176)) for x in (20, 210, 610, 790)]; [d.polygon([(x - 20, 262 - (x % 3) * 40), (x + 75, 150 - (x % 3) * 40), (x + 170, 262 - (x % 3) * 40)], fill=(176, 80, 58)) for x in (20, 210, 610, 790)]; [d.ellipse([x, 540 + (x % 5) * 14, x + 56, 596 + (x % 5) * 14], fill=(244, 239, 223)) for x in range(60, 900, 88)]; im.save(T + "/x_ciudad.png")
