OSC, A1, BL = (24, 18, 32), (255, 210, 63), (255, 255, 255)
rojo = lambda d: d.rectangle([0, 0, 700, 150], fill=(224, 48, 56))
cartel("x_2015", 700, 700, BL, ["2015"], (30, 34, 50), 250, rojo); cartel("x_4d", 900, 420, (34, 40, 84), ["4 DÍAS"], A1, 230); cartel("x_2a", 900, 420, (150, 30, 60), ["2 AÑOS"], BL, 230)
for k in range(1, 5): cartel(f"x_d{k}", 760, 300, (34, 40, 84), [f"DÍA {k}"], A1, 190)
cartel("x_gratis", 900, 330, (34, 160, 90), ["GRATIS"], BL, 220); cartel("x_medio", 1100, 330, (30, 60, 130), ["500.000"], A1, 240); cartel("x_noex", 900, 330, (214, 34, 46), ["NO EXISTE"], BL, 165)
def pix(n, w, h, esc, dib):
    im = Image.new("RGB", (w, h)); dib(ImageDraw.Draw(im), im); im.resize((w * esc, h * esc), Image.NEAREST).save(f"{T}/{n}.png")
def monte(d, im, noche=False):
    d.rectangle([0, 0, 64, 64], fill=(20, 24, 60)); random.seed(5); [d.point((random.randrange(64), random.randrange(40)), fill=BL) for _ in range(26)]
    d.polygon([(4, 63), (34, 10), (63, 63)], fill=(90, 100, 170)); d.polygon([(25, 26), (34, 10), (43, 26), (38, 23), (34, 28), (30, 23)], fill=BL)
    for x, y in ((14, 52), (24, 42), (36, 34), (44, 46)): d.rectangle([x, y, x + 8, y + 1], fill=(130, 230, 160))
    d.rectangle([17, 47, 20, 51], fill=(255, 190, 60)); d.rectangle([17, 45, 20, 47], fill=(255, 220, 180))
pix("x_monte", 64, 64, 14, monte)
im, d = lienzo(960, 720, (12, 16, 40)); m = Image.open(T + "/x_monte.png").resize((700, 700)); im.paste(m, (130, 10)); im.save(T + "/x_pant.png")
im, d = lienzo(960, 720, (12, 16, 40)); centro(d, 480, 250, "¡HECHO!", 200, (120, 255, 170)); centro(d, 480, 470, "DÍA 4", 150, A1); im.save(T + "/x_hecho.png")
im, d = lienzo(960, 720, (10, 14, 26)); centro(d, 480, 360, "?", 460, A1); im.save(T + "/x_inter.png")
def cielo(n, a, b, est):
    px = np.linspace(0, 1, 1200)[:, None, None]; im = Image.fromarray((np.array(a) * (1 - px) + np.array(b) * px).repeat(1200, 1).astype(np.uint8)); d = ImageDraw.Draw(im); random.seed(3)
    for _ in range(est): x, y, r = random.random() * 1200, random.random() * 900, random.random() * 2 + .6; d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 245))
    im.save(f"{T}/{n}.png")
cielo("x_noche", (14, 16, 62), (126, 74, 158), 260); cielo("x_alba", (74, 120, 220), (255, 196, 158), 0); cielo("x_torm", (30, 34, 70), (92, 100, 150), 0)
