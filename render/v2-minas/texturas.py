OSC, A1, BL, RO = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
rq = random.Random(11)
def est(n=380):
    def f(d):
        for _ in range(n): x, y, r = rq.random() * 1200, rq.random() * 1600, rq.random() * 2.6 + .5; d.ellipse([x - r, y - r, x + r, y + r], fill=BL)
    return f
grad("x_gal", [(0, (10, 10, 40)), (.5, (32, 22, 86)), (1, (84, 36, 110))], extra=est()); grad("x_rojo", [(0, (70, 20, 40)), (.5, (176, 60, 50)), (1, (255, 160, 90))]); grad("x_azul", [(0, (26, 40, 96)), (.5, (70, 120, 180)), (.8, (190, 200, 190)), (1, (255, 214, 160))])
for n, a, b in (("x_p1", (168, 60, 44), (226, 120, 66)), ("x_p2", (66, 130, 170), (190, 226, 230)), ("x_p3", (120, 90, 180), (190, 150, 230)), ("x_p4", (90, 160, 100), (190, 210, 130))): ruido(n, 1024, 512, a, b, 240, 70, 4).save(f"{T}/{n}.png")
ruido("x_s1", 1024, 1024, (150, 62, 46), (198, 96, 62), 60, 60, 4).save(T + "/x_s1.png"); ruido("x_s2", 1024, 1024, (112, 126, 142), (160, 170, 178), 60, 60, 4).save(T + "/x_s2.png")
def mapa(n, m, h_):
    im, d = lienzo(1400, 900, (12, 18, 48)); [d.line([(x, 0), (x, 900)], fill=(24, 40, 90), width=3) for x in range(0, 1400, 100)]; [d.line([(0, y), (1400, y)], fill=(24, 40, 90), width=3) for y in range(0, 900, 100)]; d.ellipse([170, 230, 470, 530], fill=(206, 92, 60)); d.ellipse([930, 230, 1230, 530], fill=(96, 176, 206)); centro(d, 320, 610, "MINAS", 90, BL); centro(d, 1080, 610, "HOSPITAL", 90, BL); r = random.Random(3)
    for cx, q in ((320, m), (1080, h_)):
        for _ in range(q): a, s = r.random() * 6.28, r.uniform(20, 230); x, y = cx + math.cos(a) * s, 380 + math.sin(a) * s; d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=A1)
    centro(d, 320, 740, f"{int(100 * m / (m + h_))} %", 130, A1); centro(d, 1080, 740, f"{int(100 * h_ / (m + h_))} %", 130, A1); im.save(f"{T}/{n}.png")
mapa("x_m0", 40, 40); mapa("x_m1", 40, 90); mapa("x_m2", 24, 220); mapa("x_m3", 9, 460)
cartel("x_4311", 1000, 440, A1, ["4.311"], OSC, 330); cartel("x_2024", 700, 300, BL, ["2024"], OSC, 230); cartel("x_libre", 980, 360, (60, 176, 96), ["LIBRE"], BL, 250); cartel("x_sinp", 900, 360, BL, ["SIN PREMIO"], RO, 150); cartel("x_fijo", 700, 340, RO, ["FIJO"], BL, 230)
im, d = lienzo(1500, 700, (236, 250, 236)); d.rectangle([24, 24, 1476, 676], outline=(60, 176, 96), width=14); centro(d, 750, 130, "PARA NIÑOS DE VERDAD", 96, (40, 130, 70)); centro(d, 750, 370, "4.311 $", 260, OSC); d.line([(900, 590), (1380, 590)], fill=OSC, width=8); d.line([(930, 580), (1000, 520), (1050, 585), (1130, 500), (1200, 580), (1300, 530)], fill=(60, 90, 200), width=9, joint="curve"); im.save(T + "/x_cheque.png")
im, d = lienzo(700, 700, BL); d.rectangle([260, 70, 440, 630], fill=(230, 50, 64)); d.rectangle([70, 260, 630, 440], fill=(230, 50, 64)); im.save(T + "/x_cruz.png")
im, d = lienzo(700, 560, (255, 250, 236)); d.ellipse([240, 60, 460, 280], fill=(255, 206, 60)); [d.line([(x, 400), (x + 30, 300), (x + 60, 400)], fill=(60, 90, 200), width=12) for x in (60, 560)]; [(d.ellipse([x, 250, x + 90, 340], fill=c), d.rectangle([x + 20, 340, x + 70, 470], fill=c)) for x, c in ((180, (230, 90, 90)), (310, (60, 130, 230)), (430, (90, 190, 110)))]; centro(d, 350, 520, "GRACIAS", 80, RO); im.save(T + "/x_dibujo.png")
im, d = lienzo(1024, 1024, (52, 88, 82)); [d.rounded_rectangle([x * 128 + 6, y * 256 + (128 if x % 2 else 0) + 6, x * 128 + 122, y * 256 + (128 if x % 2 else 0) + 250], 20, fill=(60, 100, 92)) for x in range(8) for y in range(-1, 4)]; im.save(T + "/x_pared.png")
