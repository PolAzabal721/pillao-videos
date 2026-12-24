OSC, A1, BL, RO, VE, AZ = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96), (44, 96, 220)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
def sky(col, ven, h0=300, h1=760, s=4):
    def f(d):
        q = random.Random(s); x = 0
        while x < 1200:
            w = q.randint(90, 170); h = q.randint(h0, h1); d.rectangle([x, 1600 - h, x + w, 1600], fill=col); [d.rectangle([x + 14 + 30 * i, 1620 - h + 44 * j, x + 28 + 30 * i, 1642 - h + 44 * j], fill=ven) for i in range((w - 20) // 30) for j in range(h // 44) if q.random() < .45]; x += w + q.randint(0, 14)
    return f
grad("x_costa", [(0, (70, 180, 220)), (.6, (255, 190, 190)), (1, (255, 224, 170))], extra=sky((110, 120, 190), (255, 236, 180), 200, 460)); grad("x_dentro", [(0, (10, 16, 40)), (1, (30, 60, 110))]); grad("x_dia", [(0, (90, 170, 240)), (1, (230, 244, 250))], extra=sky((150, 180, 214), (240, 246, 250), 180, 400, 6))
def bar(n, p, col, fondo):
    im, d = lienzo(960, 540, fondo); centro(d, 480, 170, "CARGANDO…", 104, BL); d.rounded_rectangle([110, 290, 850, 380], 40, outline=BL, width=10); d.rounded_rectangle([126, 306, 126 + int(708 * p), 364], 28, fill=col); centro(d, 480, 460, f"{int(p * 100)} %", 70, BL); im.save(f"{T}/{n}.png")
bar("x_c1", .12, A1, (34, 30, 60)); bar("x_c2", .13, A1, (34, 30, 60)); bar("x_c3", 1.0, (90, 220, 130), (20, 60, 50))
cartel("x_6", 900, 420, OSC, ["6:00"], (255, 90, 80), 330); cartel("x_2", 900, 420, OSC, ["1:50"], (110, 240, 150), 330); cartel("x_7", 1000, 330, RO, ["7 AÑOS"], BL, 220); cartel("x_63", 1100, 330, A1, ["63.000"], OSC, 250); cartel("x_vez", 1100, 330, RO, ["¡OTRA VEZ!"], BL, 200); cartel("x_razon", 1100, 330, VE, ["TIENE RAZÓN"], BL, 160); cartel("x_no", 900, 330, BL, ["NO TOCAR"], RO, 170)
im, d = lienzo(1600, 760, (226, 246, 230)); d.rounded_rectangle([20, 20, 1580, 740], 40, outline=(40, 120, 80), width=14); centro(d, 800, 150, "PÁGUESE AL CHICO DE LAS ZAPATILLAS", 74, (40, 120, 80)); centro(d, 800, 420, "10.000 $", 330, OSC); d.line([(900, 660), (1480, 660)], fill=(40, 120, 80), width=8); im.save(T + "/x_cheque.png")
im, d = lienzo(1200, 900, (250, 250, 252)); centro(d, 600, 100, "ASÍ SE ARREGLA", 90, OSC); [d.rounded_rectangle([90, 200 + 74 * k, 90 + w, 236 + 74 * k], 16, fill=c) for k, (w, c) in enumerate(((900, (200, 206, 220)), (760, (200, 206, 220)), (980, (255, 200, 190)), (820, (200, 236, 206)), (640, (200, 206, 220)), (900, (200, 206, 220)), (500, (200, 206, 220))))]; d.line([(930, 700), (1000, 780), (1120, 600)], fill=VE, width=40); im.save(T + "/x_informe.png")
im, d = lienzo(1024, 1024, (90, 94, 108)); [d.rectangle([0, y, 1024, y + 6], fill=(82, 86, 100)) for y in range(0, 1024, 64)]; im.save(T + "/x_asfalto.png"); im, d = lienzo(1024, 1024, (150, 220, 226)); [d.rectangle([x * 128 + 4, y * 128 + 4, x * 128 + 124, y * 128 + 124], fill=(176, 236, 238) if (x + y) % 2 else (200, 244, 244)) for x in range(8) for y in range(8)]; im.save(T + "/x_bano.png")
