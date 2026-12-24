OSC, A1, BL, RO, VE = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
rq = random.Random(4)
def ruinas(d):
    for lay, col in ((0, (186, 170, 130)), (1, (150, 134, 104))):
        x = 0
        while x < 1200:
            w = rq.randint(70, 150); h = rq.randint(260, 560) - 120 * lay; pts = [(x, 1600)] + [(x + w * k / 4, 1600 - h + rq.randint(-40, 60)) for k in range(5)] + [(x + w, 1600)]; d.polygon(pts, fill=col); [d.rectangle([x + 14 + 32 * i, 1660 - h + 50 * j, x + 30 + 32 * i, 1684 - h + 50 * j], fill=tuple(int(c * .7) for c in col)) for i in range((w - 20) // 32) for j in range(7) if rq.random() < .6]; x += w + rq.randint(0, 40)
grad("x_yermo", [(0, (140, 160, 140)), (.5, (206, 200, 150)), (1, (240, 214, 150))], extra=ruinas); grad("x_ciudad", [(0, (110, 170, 230)), (1, (240, 226, 200))]); grad("x_naranja", [(0, (255, 150, 90)), (1, (255, 214, 140))])
im, d = lienzo(1200, 1200, (236, 238, 230)); [d.rounded_rectangle([x * 150 + 4, y * 75 + 4, x * 150 + 146, y * 75 + 71], 8, fill=rq.choice(((236, 240, 232), (226, 232, 224), (214, 226, 220)))) for x in range(8) for y in range(16)]; im.save(T + "/x_azulejo.png"); ruido("x_tierra", 1024, 1024, (170, 146, 100), (200, 176, 126), 40, 40, 4).save(T + "/x_tierra.png"); ruido("x_roca", 1024, 1024, (62, 58, 78), (88, 82, 106), 30, 30, 4).save(T + "/x_roca.png")
cartel("x_noexiste", 1000, 330, RO, ["NO EXISTE"], BL, 190); cartel("x_ruedas", 1000, 330, RO, ["SIN RUEDAS"], BL, 180); cartel("x_idea", 900, 330, A1, ["¡GENTE!"], OSC, 200); cartel("x_6", 900, 330, BL, ["6 AÑOS"], OSC, 230); cartel("x_anden", 1000, 260, (30, 60, 120), ["ANDÉN 3"], BL, 160); cartel("x_erestu", 1000, 330, A1, ["ERES TÚ"], OSC, 210)
# plano azul del tren
im, d = lienzo(1400, 900, (36, 78, 160)); [d.line([(x, 0), (x, 900)], fill=(56, 98, 180), width=2) for x in range(0, 1400, 50)]; [d.line([(0, y), (1400, y)], fill=(56, 98, 180), width=2) for y in range(0, 900, 50)]; d.rounded_rectangle([200, 300, 1200, 620], 50, outline=BL, width=10); [d.rectangle([270 + 150 * k, 360, 380 + 150 * k, 460], outline=BL, width=8) for k in range(6)]; [d.ellipse([300 + 260 * k, 590, 400 + 260 * k, 690], outline=BL, width=10) for k in range(4)]; [d.line([(290 + 260 * k, 580), (410 + 260 * k, 700)], fill=(255, 90, 90), width=14) for k in range(4)]; [d.line([(410 + 260 * k, 580), (290 + 260 * k, 700)], fill=(255, 90, 90), width=14) for k in range(4)]; centro(d, 700, 150, "¿¿TREN??", 150, BL); im.save(T + "/x_plano.png")
