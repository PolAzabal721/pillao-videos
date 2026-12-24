OSC, A1, BL = (28, 24, 44), (255, 210, 63), (255, 255, 255)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
grad("x_cielo", [(0, (58, 132, 232)), (.6, (150, 208, 250)), (1, (236, 246, 255))]); grad("x_alto", [(0, (24, 40, 120)), (.45, (90, 130, 226)), (.7, (255, 190, 160)), (1, (255, 226, 190))], extra=lambda d: d.ellipse([240, 940, 420, 1120], fill=(255, 248, 224)))
im = ruido("x_cesped", 1024, 1024, (92, 176, 92), (128, 206, 112), 90, 90, 4); im.save(T + "/x_cesped.png")
def mapa(n, num, w=1200, h=900):
    im, d = lienzo(w, h, (236, 240, 226)); r = random.Random(4)
    for k in range(5): d.rectangle([0, 90 + k * 190, w, 128 + k * 190], fill=BL)
    for k in range(6): d.rectangle([60 + k * 220, 0, 98 + k * 220, h], fill=BL)
    for a in range(6):
        for b in range(5):
            for q in range(4): x, y = 112 + a * 220 + (q % 2) * 82, 142 + b * 190 + (q // 2) * 66; d.rectangle([x, y, x + 62, y + 48], fill=(214, 200, 184), outline=(180, 164, 150), width=3)
    d.rectangle([552, 332, 614, 380], fill=(255, 106, 61), outline=(180, 50, 20), width=6); d.rounded_rectangle([640, 180, 1160, 700], 34, fill=BL, outline=(70, 90, 150), width=8); d.rounded_rectangle([640, 180, 1160, 290], 34, fill=(70, 100, 214)); centro(d, 900, 236, "CASA", 84, BL)
    centro(d, 900, 356, "PISOS", 82, OSC); d.rounded_rectangle([690, 410, 1110, 560], 20, fill=(255, 246, 206) if num else (240, 240, 244), outline=(214, 30, 48) if num == "212" else (120, 130, 160), width=9); num and centro(d, 900, 482, num, 140, (214, 30, 48) if num == "212" else OSC); d.rounded_rectangle([740, 592, 1060, 676], 26, fill=(60, 176, 96)); centro(d, 900, 632, "ENVIAR", 64, BL); im.save(f"{T}/{n}.png")
mapa("x_m0", ""); mapa("x_m2", "2"); mapa("x_m212", "212")
im, d = lienzo(960, 720, (120, 190, 250)); d.rectangle([0, 500, 960, 720], fill=(110, 186, 100)); d.polygon([(440, 560), (456, 60), (480, 20), (504, 60), (520, 560)], fill=(210, 220, 236)); [d.rectangle([x, 500, x + 60, 560], fill=(240, 220, 200)) for x in (60, 170, 280, 620, 730, 840)]; im.save(T + "/x_tele.png")
im, d = lienzo(1024, 512, (64, 140, 224)); r = random.Random(9)
for a, b, s in ((180, 150, 120), (260, 320, 90), (520, 170, 130), (560, 330, 90), (790, 160, 150), (880, 350, 70)):
    for _ in range(26): x, y, q = a + r.gauss(0, s * .45), b + r.gauss(0, s * .36), r.uniform(18, 46); d.ellipse([x - q, y - q * .8, x + q, y + q * .8], fill=(104, 190, 104))
d.rectangle([0, 0, 1024, 26], fill=BL); d.rectangle([0, 488, 1024, 512], fill=BL); im.save(T + "/x_tierra.png")
cartel("x_212", 900, 430, A1, ["212 PISOS"], OSC, 190); cartel("x_2", 760, 380, BL, ["2 PISOS"], (60, 176, 96), 190); cartel("x_seg", 1000, 420, A1, ["2.ª DEL MUNDO"], OSC, 128); cartel("x_uni", 520, 720, (58, 92, 190), ["UNI"], BL, 210, lambda d: d.ellipse([110, 60, 410, 230], outline=BL, width=14))
im, d = lienzo(512, 1024, (206, 216, 234))
for f in range(16): [d.rectangle([20 + c * 82, 12 + f * 64, 80 + c * 82, 52 + f * 64], fill=(108, 164, 224) if (f * 7 + c * 3) % 5 else (255, 226, 150)) for c in range(6)]
im.save(T + "/x_vent.png"); im, d = lienzo(1024, 1024, (62, 70, 110)); [d.ellipse([x * 128 + 40, y * 128 + 40, x * 128 + 84, y * 128 + 84], fill=(84, 94, 142)) for x in range(8) for y in range(8)]; im.save(T + "/x_pared.png")
