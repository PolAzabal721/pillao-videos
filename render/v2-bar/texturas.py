OSC, A1, BL, RO, VE, AZ = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96), (44, 96, 220)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
def sol(d):
    for k, r in enumerate(range(330, 60, -18)): d.ellipse([600 - r, 900 - r, 600 + r, 900 + r], fill=(255, 150 + k * 6, 70 + k * 7))
    [d.rectangle([260, 960 + 44 * k, 940, 968 + 44 * k + k * 3], fill=(248, 120 - k * 4, 96)) for k in range(6)]
grad("x_cali", [(0, (70, 40, 120)), (.45, (240, 90, 120)), (.75, (255, 180, 90)), (1, (255, 214, 130))], extra=sol); grad("x_noche", [(0, (14, 14, 50)), (1, (80, 50, 120))])
im, d = lienzo(1024, 1024, (112, 60, 36)); r = random.Random(4); [d.rectangle([x * 128 + 3, 0, x * 128 + 125, 1024], fill=tuple(int(c * r.uniform(.88, 1.1)) for c in (126, 70, 42))) for x in range(8)]; im.save(T + "/x_mad.png")
im, d = lienzo(1024, 1024, (170, 70, 60)); r = random.Random(8); [d.rounded_rectangle([x * 146 - (y % 2) * 73 + 4, y * 73 + 4, x * 146 - (y % 2) * 73 + 142, y * 73 + 69], 6, fill=tuple(int(c * r.uniform(.88, 1.1)) for c in (188, 84, 70))) for x in range(8) for y in range(14)]; im.save(T + "/x_lad.png")
def pong(n, a, b, x, y, s):
    im, d = lienzo(900, 700, (6, 8, 12)); [d.rectangle([444, k * 50 + 10, 456, k * 50 + 36], fill=BL) for k in range(14)]; d.rectangle([60, a, 84, a + 140], fill=BL); d.rectangle([816, b, 840, b + 140], fill=BL); d.rectangle([x, y, x + 26, y + 26], fill=BL); im.save(f"{T}/{n}.png")
for i, q in enumerate(((200, 300, 300, 250), (260, 240, 560, 320), (320, 300, 760, 380), (380, 360, 430, 470))): pong(f"x_p{i}", *q, 0)
cartel("x_1972", 1000, 420, BL, ["CALIFORNIA", "1972"], OSC, 160); cartel("x_ten", 900, 330, BL, ["¿TENIS?"], OSC, 190); cartel("x_masm", 1000, 330, A1, ["MÁS O MENOS"], OSC, 145); cartel("x_roto", 900, 330, RO, ["¡ROTO!"], BL, 230); cartel("x_lleno", 1000, 330, A1, ["¡LLENO!"], OSC, 230); cartel("x_bar", 700, 420, (30, 14, 40), ["BAR"], (255, 90, 170), 300); cartel("x_todo", 1200, 330, A1, ["TODO ESTO"], OSC, 200); cartel("x_dinero", 1000, 330, A1, ["¡DINERO!"], OSC, 210); cartel("x_pong", 900, 420, (6, 8, 12), ["PONG"], BL, 290)
