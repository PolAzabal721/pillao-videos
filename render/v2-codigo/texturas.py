OSC, A1, BL, RO, VE, AZ = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96), (44, 96, 220)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
def neb(d):
    q = random.Random(4)
    for _ in range(60): x, y, r = q.randint(0, 1200), q.randint(0, 1600), q.randint(60, 220); c = q.choice([(40, 30, 96), (70, 30, 100), (24, 50, 110)]); d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    [d.ellipse([x, y, x + 4, y + 4], fill=BL) for x, y in [(q.randint(0, 1199), q.randint(0, 1599)) for _ in range(300)]]
grad("x_esp", [(0, (14, 12, 48)), (1, (50, 24, 90))], extra=neb); grad("x_noche", [(0, (10, 14, 50)), (1, (70, 60, 140))]); grad("x_disco", [(0, (28, 12, 70)), (1, (120, 30, 130))])
im, d = lienzo(900, 640, (12, 14, 40)); r = random.Random(2); [d.rectangle([x, y, x + 5, y + 5], fill=BL) for x, y in [(r.randint(0, 890), r.randint(0, 630)) for _ in range(120)]]; d.polygon([(130, 290), (290, 320), (130, 350)], fill=(255, 210, 63)); [d.ellipse([x, y, x + 60, y + 60], fill=(230, 80, 90)) for x, y in ((560, 160), (680, 330), (520, 460), (760, 220))]; im.save(T + "/x_juego.png")
im, d = lienzo(900, 640, (120, 16, 26)); centro(d, 450, 320, "FIN", 260, BL); im.save(T + "/x_fin.png")
im, d = lienzo(512, 512, (255, 232, 96)); centro(d, 256, 190, "¡QUITAR", 104, (40, 30, 60)); centro(d, 256, 330, "TRUCO!", 104, (214, 40, 54)); im.save(T + "/x_postit.png")
cartel("x_1986", 700, 330, BL, ["1986"], OSC, 250); cartel("x_tramp", 1000, 330, RO, ["TRAMPAS"], BL, 210); cartel("x_ni1", 1000, 330, BL, ["NIVEL 1"], OSC, 210); cartel("x_arma", 1100, 330, A1, ["¡TODAS!"], OSC, 230); cartel("x_venta", 1000, 330, A1, ["¡A LA VENTA!"], OSC, 155); cartel("x_30", 1000, 330, A1, ["30 VIDAS"], OSC, 210); cartel("x_desp", 1200, 330, RO, ["UN DESPISTE"], BL, 185); cartel("x_todo", 800, 330, VE, ["¿TODO?"], BL, 200)
