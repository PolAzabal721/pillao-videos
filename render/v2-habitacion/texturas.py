OSC, A1, BL, RO, VE, AZ = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96), (44, 96, 220)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
grad("x_noche", [(0, (14, 16, 54)), (1, (70, 50, 130))])
def lad(n, a, b, w=1024, h=1024, nx=6, ny=12, s=5):
    im, d = lienzo(w, h, a); r = random.Random(s); bw, bh = w / nx, h / ny
    for j in range(ny + 1):
        for i in range(-1, nx + 1): x = i * bw + (j % 2) * bw / 2; c = tuple(int(q + r.randint(-12, 12)) for q in b); d.rounded_rectangle([x + 4, j * bh + 4, x + bw - 4, j * bh + bh - 4], 8, fill=c)
    im.save(f"{T}/{n}.png")
lad("x_lad", (70, 50, 60), (150, 82, 74)); lad("x_edi", (60, 56, 90), (92, 84, 132), nx=8, ny=16)
im, d = lienzo(1024, 1024, (92, 104, 96)); [d.line([(0, y), (1024, y)], fill=(84, 96, 88), width=3) for y in range(0, 1024, 40)]; d.rectangle([0, 700, 1024, 1024], fill=(74, 60, 50)); [d.rectangle([x + 14, 740, x + 156, 990], outline=(94, 78, 64), width=10) for x in range(0, 1024, 170)]; d.rectangle([0, 690, 1024, 712], fill=(110, 90, 70)); im.save(T + "/x_desp.png")
def plan(n, tit, sem):
    im, d = lienzo(1400, 1000, (28, 74, 158)); r = random.Random(sem); L = (210, 232, 255)
    [d.line([(x, 0), (x, 1000)], fill=(44, 92, 178), width=2) for x in range(0, 1400, 40)]; [d.line([(0, y), (1400, y)], fill=(44, 92, 178), width=2) for y in range(0, 1000, 40)]; d.rectangle([24, 24, 1376, 976], outline=L, width=8)
    for _ in range(26): x, y = r.randint(70, 1100), r.randint(170, 780); w, h = r.randint(60, 200), r.randint(50, 150); d.rectangle([x, y, x + w, y + h], outline=L, width=5); r.random() < .4 and d.line([(x, y), (x + w, y + h)], fill=L, width=3)
    d.line([(60, 640), (420, 560), (820, 690), (1340, 480)], fill=L, width=22); d.ellipse([930, 200, 1290, 560], outline=(255, 210, 63), width=12); d.line([(1110, 300), (1110, 460)], fill=(255, 210, 63), width=10); d.line([(1030, 380), (1190, 380)], fill=(255, 210, 63), width=10); centro(d, 700, 96, tit, 84, BL); im.save(f"{T}/{n}.png")
plan("x_plano", "PRÓXIMO JUEGO", 4); plan("x_plano2", "CIUDAD NUEVA", 9)
for i in range(6): cartel(f"x_mes{i}", 500, 560, BL, [("AGOSTO", "SEPTIEMBRE", "OCTUBRE", "NOVIEMBRE", "DICIEMBRE", "ENERO")[i]], OSC, 74, lambda d: (d.rectangle([0, 0, 500, 120], fill=RO), [d.rectangle([60 + 80 * (k % 5), 370 + 60 * (k // 5), 100 + 80 * (k % 5), 405 + 60 * (k // 5)], fill=(200, 204, 214)) for k in range(15)]))
cartel("x_2009", 700, 330, BL, ["2009"], OSC, 250); cartel("x_mill", 900, 330, A1, ["MILLONES"], OSC, 180); cartel("x_nadie", 900, 330, RO, ["NADIE"], BL, 230); cartel("x_prensa", 1100, 420, AZ, ["ENTREVISTA"], BL, 190); cartel("x_123", 600, 330, A1, ["¡X3!"], OSC, 240); cartel("x_medio", 1000, 330, BL, ["6 MESES CALLADOS"], OSC, 108); cartel("x_cuant", 1000, 330, A1, ["¿CUÁNTAS?"], OSC, 190)
