OSC, A1, BL, RO, VE, AZ = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96), (44, 96, 220)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
def ray(d):
    import math as m
    [d.polygon([(600, 900), (600 + 2200 * m.cos(a), 900 + 2200 * m.sin(a)), (600 + 2200 * m.cos(a + .13), 900 + 2200 * m.sin(a + .13))], fill=(255, 150, 90)) for a in [k * .262 for k in range(24)]]
grad("x_rayos", [(0, (240, 96, 80)), (1, (250, 120, 80))], extra=ray); grad("x_dia", [(0, (90, 180, 250)), (1, (224, 246, 255))]); grad("x_tarde", [(0, (96, 90, 170)), (.6, (240, 150, 140)), (1, (255, 214, 170))]); grad("x_noche", [(0, (12, 14, 50)), (1, (60, 44, 120))]); grad("x_templo", [(0, (24, 14, 40)), (1, (96, 50, 60))])
im, d = lienzo(1024, 1024, (110, 190, 90)); [d.rectangle([x * 128, y * 128, x * 128 + 127, y * 128 + 127], fill=(122, 206, 100)) for x in range(8) for y in range(8) if (x + y) % 2]; im.save(T + "/x_ced.png")
im, d = lienzo(700, 1100, (26, 28, 44)); r = random.Random(7); d.rectangle([0, 0, 700, 120], fill=(120, 70, 220)); centro(d, 350, 60, "CHAT", 80, BL)
FL = ["izquierda", "ABAJO", "arriba", "A", "B", "arriba", "IZQUIERDA", "abajo", "start", "derecha", "arriba", "B", "abajo"]
for i, s in enumerate(FL): y = 170 + i * 70; c = [(255, 110, 130), (110, 200, 255), (255, 210, 90), (140, 230, 150), (200, 150, 255)][i % 5]; d.rounded_rectangle([40, y, 90, y + 46], 12, fill=c); d.rounded_rectangle([110, y, 200 + 30 * len(s), y + 46], 14, fill=(52, 56, 84)); centro(d, 155 + 15 * len(s), y + 23, s, 36, c)
im.save(T + "/x_chat.png")
im, d = lienzo(1024, 1024, (170, 160, 150)); r = random.Random(2); [d.rounded_rectangle([x * 205 - (y % 2) * 100 + 5, y * 146 + 5, x * 205 - (y % 2) * 100 + 200, y * 146 + 141], 12, fill=(186 + r.randint(-12, 12),) * 3) for x in range(7) for y in range(7)]; im.save(T + "/x_muro.png")
cartel("x_millon", 1100, 330, A1, ["+1 MILLÓN"], OSC, 215); cartel("x_2014", 700, 330, BL, ["2014"], OSC, 250); cartel("x_horas", 800, 330, RO, ["HORAS"], BL, 220); cartel("x_otra", 1000, 330, A1, ["¿¡OTRA VEZ!?"], OSC, 155); cartel("x_doce", 900, 330, RO, ["ADIÓS A 12"], BL, 160); cartel("x_16", 900, 330, A1, ["16 DÍAS"], OSC, 220); cartel("x_imp", 1100, 330, RO, ["IMPOSIBLE"], BL, 190)
