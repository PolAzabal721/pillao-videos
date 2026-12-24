OSC, A1, BL, RO, VE, AZ = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96), (44, 96, 220)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
rq = random.Random(9)
def sky(col, ven, n=9, h0=300, h1=760):
    def f(d):
        x = 0
        while x < 1200:
            w = rq.randint(90, 170); h = rq.randint(h0, h1); d.rectangle([x, 1600 - h, x + w, 1600], fill=col); [d.rectangle([x + 14 + 30 * i, 1620 - h + 44 * j, x + 28 + 30 * i, 1642 - h + 44 * j], fill=ven) for i in range((w - 20) // 30) for j in range(h // 44) if rq.random() < .45]; x += w + rq.randint(0, 14)
    return f
grad("x_neon", [(0, (24, 10, 60)), (.55, (120, 30, 130)), (.8, (255, 96, 120)), (1, (255, 170, 110))], extra=sky((30, 14, 58), (255, 214, 120)))
grad("x_prado", [(0, (120, 180, 230)), (.7, (214, 236, 244)), (1, (236, 246, 236))]); grad("x_tarde", [(0, (255, 176, 90)), (.6, (255, 220, 150)), (1, (255, 240, 200))], extra=sky((232, 140, 90), (255, 226, 160), h1=620)); grad("x_azotea", [(0, (40, 60, 150)), (.6, (240, 130, 150)), (1, (255, 200, 140))], extra=sky((60, 44, 110), (255, 220, 130), h0=160, h1=420))
cartel("x_1995", 700, 330, BL, ["1995"], OSC, 250); cartel("x_escocia", 1000, 330, AZ, ["ESCOCIA"], BL, 210); cartel("x_zzz", 800, 330, A1, ["ZZZZ…"], OSC, 230); cartel("x_acabo", 1100, 340, RO, ["CANCELADO"], BL, 190); cartel("x_fallo", 900, 330, RO, ["FALLO"], BL, 250); cartel("x_huir", 900, 330, A1, ["¡HUIR!"], OSC, 250); cartel("x_poli", 900, 300, (240, 244, 250), ["POLICÍA"], AZ, 200); cartel("x_viejo", 1300, 330, (226, 214, 190), ["PERSECUCIONES S.A."], (110, 90, 70), 120)
cartel("x_nuevo", 1300, 620, OSC, ["GRAND", "THEFT AUTO"], A1, 200)
# pantalla del juego aburrido y del divertido, vistas desde arriba (inventadas)
def pant(n, col, pol):
    im, d = lienzo(960, 720, col); d.rectangle([330, 0, 630, 720], fill=(80, 84, 96)); [d.rectangle([472, y, 488, y + 60], fill=(240, 240, 200)) for y in range(0, 720, 110)]; [d.rectangle([x, y, x + 200, y + 170], fill=c, outline=OSC, width=8) for x, y, c in ((60, 40, (200, 120, 90)), (60, 300, (120, 150, 200)), (60, 540, (190, 170, 90)), (700, 90, (150, 190, 120)), (700, 380, (210, 140, 170)))]; d.rounded_rectangle([440, 330, 520, 470], 18, fill=(255, 122, 46), outline=OSC, width=6)
    for x, y in pol: d.rounded_rectangle([x, y, x + 80, y + 140], 18, fill=BL, outline=(30, 70, 200), width=10); d.ellipse([x + 12, y + 50, x + 36, y + 74], fill=RO); d.ellipse([x + 44, y + 50, x + 68, y + 74], fill=AZ)
    im.save(f"{T}/{n}.png")
pant("x_pant1", (96, 150, 96), [(440, 560)]); pant("x_pant2", (190, 120, 96), [(350, 480), (530, 440), (340, 180), (540, 170), (440, 560)])
im, d = lienzo(1024, 1024, (74, 78, 92)); [d.rectangle([0, y, 1024, y + 6], fill=(68, 72, 86)) for y in range(0, 1024, 64)]; im.save(T + "/x_asfalto.png"); ruido("x_cesped", 1024, 1024, (90, 160, 80), (120, 190, 96), 30, 30, 4).save(T + "/x_cesped.png")
im = Image.new("RGBA", (700, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(im); import math as _m
pts = lambda r: [(350 + r * _m.cos(_m.pi / 8 + k * _m.pi / 4), 350 + r * _m.sin(_m.pi / 8 + k * _m.pi / 4)) for k in range(8)]
im, d = lienzo(700, 700, (214, 40, 54)); d.rounded_rectangle([24, 24, 676, 676], 60, outline=BL, width=26); centro(d, 350, 350, "STOP", 230, BL); im.save(T + "/x_stop.png")
