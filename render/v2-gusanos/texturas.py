OSC, A1, BL, RO, VE = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
grad("x_isla", [(0, (60, 60, 170)), (.5, (240, 120, 150)), (1, (255, 214, 130))]); grad("x_londres", [(0, (120, 140, 176)), (.6, (190, 200, 216)), (1, (226, 222, 214))]); grad("x_cielo", [(0, (70, 140, 230)), (.6, (168, 212, 248)), (1, (255, 238, 206))]); grad("x_teal", [(0, (24, 90, 110)), (1, (90, 200, 180))])
cartel("x_pro", 1000, 380, RO, ["PROHIBIDO"], BL, 190); cartel("x_mill", 1000, 380, A1, ["MILLONES"], OSC, 200); cartel("x_no", 560, 420, RO, ["NO"], BL, 300); cartel("x_fich", 900, 340, VE, ["¡FICHADO!"], BL, 180); cartel("x_num", 1000, 340, BL, ["¿SU NÚMERO?"], RO, 150); cartel("x_feria", 1100, 320, (30, 40, 90), ["FERIA DE JUEGOS"], A1, 126); cartel("x_revista", 900, 300, (240, 90, 60), ["LA REVISTA"], BL, 150)
# pizarra con cuentas y dibujos de gusanos
im, d = lienzo(1600, 900, (34, 84, 66)); d.rectangle([0, 0, 1599, 899], outline=(164, 110, 62), width=40); r = random.Random(3)
for k in range(5): d.text((90, 90 + 130 * k), ("7 × 8 = 56", "2x + 5 = 11", "x = 3", "a² + b² = c²", "DEBERES: pág. 42")[k], font=fn(84), fill=(236, 244, 236))
for k in range(3): x = 1000 + 180 * k; d.line([(x, 640), (x, 500), (x + 30, 440)], fill=(255, 170, 190), width=34); d.ellipse([x, 380, x + 84, 464], fill=(255, 170, 190))
im.save(T + "/x_pizarra.png")
# pantalla de calculadora, tapa de revista y página de premios
im, d = lienzo(1200, 700, (168, 188, 150)); [d.line([(0, y), (1200, y)], fill=(158, 178, 140), width=2) for y in range(0, 700, 12)]; im.save(T + "/x_lcd.png")
im, d = lienzo(900, 1240, (252, 246, 232)); centro(d, 450, 90, "CONCURSO", 120, RO); centro(d, 450, 190, "LOS GANADORES", 64, OSC); r = random.Random(5)
for k in range(10):
    y = 270 + 92 * k; d.rounded_rectangle([50, y, 850, y + 78], 12, fill=((255, 214, 90), (214, 220, 232), (232, 176, 120))[k] if k < 3 else (236, 230, 214)); d.text((74, y + 6), f"{k + 1}.º", font=fn(60), fill=OSC); d.rounded_rectangle([200, y + 24, 200 + r.randint(300, 560), y + 52], 10, fill=(120, 124, 146))
im.save(T + "/x_premios.png")
im, d = lienzo(900, 1240, (240, 90, 60)); centro(d, 450, 150, "LA REVISTA", 140, BL); d.ellipse([200, 380, 700, 880], fill=A1); centro(d, 450, 630, "¡GRAN", 120, OSC); centro(d, 450, 740, "CONCURSO!", 96, OSC); centro(d, 450, 1080, "MANDA TU JUEGO", 80, BL); im.save(T + "/x_tapa.png")
# taquillas y ladrillo
im, d = lienzo(1200, 1200, (64, 128, 196))
for x in range(6): d.rectangle([x * 200 + 6, 6, x * 200 + 194, 1194], outline=(38, 84, 140), width=10); [d.rectangle([x * 200 + 50, 120 + 40 * k, x * 200 + 150, 136 + 40 * k], fill=(38, 84, 140)) for k in range(4)]; d.rectangle([x * 200 + 150, 580, x * 200 + 172, 680], fill=(230, 234, 240))
im.save(T + "/x_taquilla.png")
im, d = lienzo(1200, 1600, (196, 206, 222)); r = random.Random(9)
for lay, col in ((0, (164, 174, 196)), (1, (126, 136, 164))):
    x = 0
    while x < 1200: w = r.randint(90, 170); h = r.randint(260, 520) - 90 * lay; d.rectangle([x, 1600 - h - 200 * (1 - lay), x + w, 1600], fill=col); [d.rectangle([x + 16 + 34 * i, 1640 - h - 200 * (1 - lay) + 44 * j, x + 32 + 34 * i, 1662 - h - 200 * (1 - lay) + 44 * j], fill=(236, 226, 180)) for i in range((w - 20) // 34) for j in range(7) if r.random() < .6]; x += w + 6
im.save(T + "/x_ciudad.png")
im, d = lienzo(1000, 760, (40, 60, 130)); d.ellipse([620, 60, 820, 260], fill=(255, 230, 150)); d.polygon([(0, 760), (0, 520), (180, 430), (360, 540), (560, 400), (760, 520), (1000, 440), (1000, 760)], fill=(120, 190, 80)); [(d.line([(x, y), (x, y - 60)], fill=(255, 170, 190), width=26), d.ellipse([x - 24, y - 100, x + 24, y - 52], fill=(255, 170, 190))) for x, y in ((180, 440), (560, 410), (820, 500))]; [d.ellipse([220 + 40 * k - 6, 330 - int(140 * math.sin(k / 8 * math.pi)) - 6, 220 + 40 * k + 6, 336 - int(140 * math.sin(k / 8 * math.pi))], fill=BL) for k in range(9)]; im.save(T + "/x_juego.png")
