OSC, A1, BL, RO, VE = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
grad("x_noche", [(0, (10, 14, 48)), (.6, (34, 44, 104)), (1, (70, 70, 130))]); grad("x_gris", [(0, (74, 88, 110)), (.6, (120, 134, 154)), (1, (164, 174, 186))]); grad("x_mar", [(0, (74, 150, 232)), (.6, (170, 214, 246)), (1, (255, 232, 200))])
im, d = lienzo(1024, 1024, (74, 158, 84)); [d.rectangle([0, y * 256, 1024, y * 256 + 128], fill=(90, 176, 98)) for y in range(4)]; im.save(T + "/x_campo.png")
im, d = lienzo(1024, 512, (40, 48, 92)); r = random.Random(5)
for f in range(12):
    for c in range(30): x, y = c * 34 + (17 if f % 2 else 0), 20 + f * 42; q = r.choice(((232, 90, 80), (255, 210, 90), (240, 240, 250), (90, 160, 240), (120, 90, 200))); d.ellipse([x + 8, y, x + 24, y + 16], fill=(240, 200, 160)); d.rounded_rectangle([x + 4, y + 16, x + 28, y + 38], 6, fill=q)
im.save(T + "/x_grada.png")
def tac(n, form, txt, c=(44, 130, 70)):
    im, d = lienzo(960, 720, c); d.rectangle([40, 40, 920, 680], outline=BL, width=8); d.line([(480, 40), (480, 680)], fill=BL, width=6); d.ellipse([390, 270, 570, 450], outline=BL, width=6)
    for x, y in form: d.ellipse([x - 30, y - 30, x + 30, y + 30], fill=(230, 60, 70), outline=BL, width=6)
    d.rounded_rectangle([250, 20, 710, 120], 24, fill=OSC); centro(d, 480, 68, txt, 74, A1); im.save(f"{T}/{n}.png")
tac("x_tac", [(110, 360), (260, 160), (260, 290), (260, 430), (260, 560), (430, 220), (430, 360), (430, 500), (620, 200), (650, 360), (620, 520)], "4-3-3"); tac("x_gana", [(110, 360), (300, 200), (300, 520), (500, 360), (700, 200), (740, 360), (700, 520)], "¡CAMPEÓN!", (60, 90, 190))
for k in (2002, 2005, 2008, 2012): im, d = lienzo(700, 560, BL); d.rectangle([0, 0, 700, 130], fill=RO); centro(d, 350, 350, str(k), 270, OSC); im.save(f"{T}/x_{k}.png")
cartel("x_asesor", 760, 340, A1, ["ASESOR"], OSC, 190); cartel("x_mister", 760, 340, VE, ["MÍSTER"], BL, 190); cartel("x_exp", 760, 1000, BL, ["CV"], OSC, 220, lambda d: ([d.rounded_rectangle([80, 640 + k * 70, 680, 666 + k * 70], 10, fill=(190, 196, 212)) for k in range(5)], d.ellipse([260, 80, 500, 320], fill=(242, 199, 155)))); cartel("x_club", 620, 760, (40, 70, 160), ["FC"], BL, 260, lambda d: d.polygon([(40, 40), (580, 40), (580, 460), (310, 720), (40, 460)], outline=A1, width=22)); cartel("x_audi", 1100, 320, OSC, ["SE BUSCA MÍSTER"], A1, 130)
im, d = lienzo(1024, 1024, (56, 66, 120)); [d.line([(x * 128, 0), (x * 128, 1024)], fill=(66, 78, 138), width=20) for x in range(9)]; im.save(T + "/x_pared.png"); im, d = lienzo(1024, 1024, (240, 214, 178)); [d.ellipse([x * 128 + 48, y * 128 + 48, x * 128 + 80, y * 128 + 80], fill=(226, 170, 130)) for x in range(8) for y in range(8)]; im.save(T + "/x_salon.png")
im, d = lienzo(500, 900, OSC); d.rounded_rectangle([20, 20, 480, 880], 40, fill=(90, 176, 98)); d.polygon([(190, 340), (190, 560), (360, 450)], fill=BL); im.save(T + "/x_movil.png")
