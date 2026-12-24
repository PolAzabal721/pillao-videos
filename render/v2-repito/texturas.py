OSC, A1, BL, RO, VE, AZ = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96), (44, 96, 220)
im, d = lienzo(1024, 1024, (60, 50, 96)); [(d.polygon([(x, y), (x + 128, y), (x + 64, y + 64)], fill=(92, 78, 140)), d.polygon([(x, y), (x, y + 128), (x + 64, y + 64)], fill=(76, 64, 120)), d.polygon([(x + 128, y), (x + 128, y + 128), (x + 64, y + 64)], fill=(54, 44, 90)), d.polygon([(x, y + 128), (x + 128, y + 128), (x + 64, y + 64)], fill=(42, 34, 74))) for x in range(0, 1024, 128) for y in range(0, 1024, 128)]; im.save(T + "/x_espuma.png")
r = random.Random(4)
def templo(n, a, b, c):
    im, d = lienzo(1024, 1024, a); [d.rectangle([x * 256 - (y % 2) * 128 + 5, y * 128 + 5, x * 256 - (y % 2) * 128 + 250, y * 128 + 122], fill=tuple(int(k + r.randint(-8, 8)) for k in b)) for x in range(6) for y in range(8)]; im.save(f"{T}/{n}.png")
templo("x_tem1", (92, 96, 90), (120, 124, 114), 0); templo("x_tem2", (150, 120, 84), (206, 178, 130), 0)
def vid(n, cs):
    im, d = lienzo(512, 1024, (30, 24, 40)); q = random.Random(9)
    for y in range(8):
        for x in range(4): d.polygon([(x * 128 + 6, y * 128 + 64), (x * 128 + 64, y * 128 + 6), (x * 128 + 122, y * 128 + 64), (x * 128 + 64, y * 128 + 122)], fill=q.choice(cs)); [d.polygon([(x * 128 + a, y * 128 + b), (x * 128 + a + (52 if a < 64 else -52), y * 128 + b), (x * 128 + a, y * 128 + b + (52 if b < 64 else -52))], fill=q.choice(cs)) for a in (6, 122) for b in (6, 122)]
    im.save(f"{T}/{n}.png")
vid("x_vid", [(255, 90, 110), (95, 200, 255), (255, 210, 63), (140, 230, 150), (190, 130, 255)]); vid("x_vid0", [(90, 96, 104), (110, 118, 124), (76, 84, 92)])
cartel("x_2006", 700, 330, BL, ["2006"], OSC, 250); cartel("x_2025", 700, 330, A1, ["2025"], OSC, 250); cartel("x_miles", 1100, 330, A1, ["MILES DE FRASES"], OSC, 130); cartel("x_toma", 700, 330, RO, ["TOMA 2"], BL, 170); cartel("x_corta", 800, 330, RO, ["SE CORTA"], BL, 170); cartel("x_casi", 900, 330, A1, ["CASI SIEMPRE"], OSC, 130); cartel("x_ahi", 1000, 330, A1, ["¡AHÍ SIGUE!"], OSC, 170); cartel("x_notoc", 1000, 330, RO, ["NO SE TOCA"], BL, 165); cartel("x_ups", 700, 330, RO, ["¡UPS!"], BL, 230); cartel("x_abc", 1000, 330, BL, ["A, B, C, D…"], OSC, 165); cartel("x_quien", 900, 330, A1, ["¿CON QUIÉN?"], OSC, 140)
im, d = lienzo(500, 700, (250, 248, 240)); [d.rectangle([50, 90 + 44 * k, 450 - (k * 57) % 140, 106 + 44 * k], fill=(150, 154, 170)) for k in range(13)]; im.save(T + "/x_hoja.png")
