OSC, A1, BL, RO, VE, AZ = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96), (44, 96, 220)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
def pap(d):
    for i in range(9):
        for j in range(12): x, y = 70 + i * 134 + (j % 2) * 66, 60 + j * 134; d.ellipse([x - 52, y - 52, x + 52, y + 52], fill=(232, 120, 50)); d.ellipse([x - 32, y - 32, x + 32, y + 32], fill=(250, 190, 90)); d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(140, 70, 40))
grad("x_retro", [(0, (178, 92, 44)), (1, (158, 78, 40))], extra=pap)
def cas(d): d.polygon([(0, 1600), (0, 1240), (300, 1100), (620, 1260), (900, 1120), (1200, 1250), (1200, 1600)], fill=(70, 150, 120)); d.ellipse([830, 330, 1010, 510], fill=(255, 250, 220))
grad("x_campo", [(0, (60, 130, 200)), (.75, (170, 220, 220)), (1, (240, 240, 200))], extra=cas); grad("x_ocaso", [(0, (80, 60, 140)), (.6, (240, 130, 110)), (1, (255, 210, 140))]); grad("x_prado", [(0, (110, 190, 250)), (1, (220, 245, 255))])
cartel("x_nada", 900, 330, RO, ["SIN NOMBRE"], BL, 160); cartel("x_78", 900, 300, BL, ["ATARI, AÑOS 70"], OSC, 118); cartel("x_venta", 900, 300, A1, ["¡A LA VENTA!"], OSC, 140); cartel("x_15", 800, 330, A1, ["15 AÑOS"], OSC, 190); cartel("x_caro", 900, 330, RO, ["CARÍSIMO"], BL, 170); cartel("x_queda", 900, 330, VE, ["SE QUEDA"], BL, 180); cartel("x_egg", 1200, 330, A1, ["EASTER EGGS"], OSC, 190); cartel("x_ssh", 700, 330, OSC, ["SHHH…"], BL, 190)
im, d = lienzo(1024, 1024, (150, 152, 162)); r = random.Random(3); [d.rectangle([x * 205 - (y % 2) * 100, y * 128, x * 205 - (y % 2) * 100 + 198, y * 128 + 121], fill=(152 + r.randint(-7, 7),) * 3) for x in range(7) for y in range(8)]; im.save(T + "/x_piedra.png")
im, d = lienzo(1024, 1024, (110, 70, 40)); [d.rectangle([x * 128 + 6, y * 128 + 6, x * 128 + 122, y * 128 + 122], fill=((206, 120, 52), (150, 84, 40))[(x + y) % 2]) for x in range(8) for y in range(8)]; im.save(T + "/x_moq.png")
