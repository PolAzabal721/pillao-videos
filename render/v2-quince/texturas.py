OSC, A1, BL, RO, VE = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
r0 = random.Random(6)
def ciudad(d):
    for lay, col in ((0, (120, 50, 110)), (1, (74, 32, 92))):
        x = 0
        while x < 1200: w = r0.randint(80, 170); h = r0.randint(300, 620) - 130 * lay; d.rectangle([x, 1600 - h, x + w, 1600], fill=col); [d.rectangle([x + 14 + 30 * i, 1620 - h + 40 * j, x + 28 + 30 * i, 1640 - h + 40 * j], fill=(255, 210, 120)) for i in range((w - 20) // 30) for j in range(9) if r0.random() < .45]; x += w + 4
grad("x_tarde", [(0, (50, 24, 100)), (.45, (210, 70, 120)), (.75, (255, 150, 80)), (1, (255, 210, 120))], extra=ciudad); grad("x_playa", [(0, (60, 150, 230)), (.55, (150, 214, 240)), (1, (255, 236, 196))]); grad("x_noche", [(0, (12, 16, 50)), (.6, (34, 40, 100)), (1, (70, 60, 130))])
cartel("x_2004", 700, 300, A1, ["2004"], OSC, 230); cartel("x_ko", 700, 420, RO, ["K. O."], A1, 300); cartel("x_quince", 900, 340, RO, ["15 GOLPES"], BL, 180); cartel("x_rozar", 1000, 330, BL, ["NO LO TOQUES"], RO, 150); cartel("x_torneo", 1100, 280, OSC, ["TORNEO"], A1, 190); cartel("x_nov", 1000, 340, RO, ["CUBRIRSE: NO"], BL, 150)
# suelo de azotea, y pantalla de la jugada
ruido("x_azotea", 1024, 1024, (96, 84, 110), (128, 110, 140), 40, 40, 3).save(T + "/x_azotea.png")
im, d = lienzo(640, 480, (240, 120, 90)); d.rectangle([0, 360, 640, 480], fill=(90, 60, 110)); d.rectangle([20, 20, 300, 50], fill=(60, 30, 60)); d.rectangle([340, 20, 620, 50], fill=(110, 220, 90)); d.rectangle([20, 20, 30, 50], fill=RO)
for x, c in ((210, (70, 130, 240)), (420, (255, 200, 60))): d.rounded_rectangle([x - 40, 200, x + 40, 300], 16, fill=c); d.ellipse([x - 34, 130, x + 34, 200], fill=(240, 196, 150)); d.rectangle([x - 34, 300, x - 6, 372], fill=(50, 40, 80)); d.rectangle([x + 6, 300, x + 34, 372], fill=(50, 40, 80))
d.polygon([(380, 250), (290, 220), (290, 246), (380, 280)], fill=(50, 40, 80)); d.ellipse([256, 200, 316, 260], outline=BL, width=8); im.save(T + "/x_jugada.png")
