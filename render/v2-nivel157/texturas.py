OSC, A1, BL, RO, VE = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
rq = random.Random(4)
grad("x_menta", [(0, (40, 120, 150)), (.6, (110, 200, 190)), (1, (230, 240, 200))]); grad("x_sube", [(0, (10, 10, 40)), (.3, (40, 40, 130)), (.6, (110, 150, 230)), (1, (190, 226, 250))], 1000, 3000, extra=lambda d: [d.ellipse([x, y, x + 6, y + 6], fill=BL) for x, y in ((rq.random() * 1000, rq.random() * 1100) for _ in range(140))]); grad("x_nevada", [(0, (16, 22, 60)), (1, (70, 90, 150))], 600, 800, extra=lambda d: [d.ellipse([x, y, x + 9, y + 9], fill=BL) for x, y in ((rq.random() * 600, rq.random() * 800) for _ in range(60))]); grad("x_cielo", [(0, (240, 130, 90)), (.6, (255, 190, 120)), (1, (255, 232, 180))])
for n in (1989, 1998, 2007, 2016, 2023): cartel(f"x_a{n}", 800, 340, BL if n < 2023 else A1, [str(n)], OSC, 260)
for n in (100, 120, 150, 157): cartel(f"x_n{n}", 1000, 330, (30, 40, 90) if n < 157 else RO, [f"NIVEL {n}"], A1 if n < 157 else BL, 180)
cartel("x_29", 900, 640, A1, ["NIVEL", "29"], OSC, 250); cartel("x_imp", 1000, 330, RO, ["IMPOSIBLE"], BL, 190); cartel("x_truco", 1000, 330, VE, ["¡POR DETRÁS!"], BL, 160); cartel("x_gana", 1000, 340, A1, ["¡HA GANADO!"], OSC, 160); cartel("x_dic", 1000, 320, (30, 40, 90), ["DICIEMBRE 2023"], BL, 126)
# ladrillo, pantalla de tele con pozo de gominolas y carteles de pelis inventadas
im, d = lienzo(1200, 1200, (150, 70, 60)); [d.rounded_rectangle([x * 200 + (100 if y % 2 else 0) + 5, y * 100 + 5, x * 200 + (100 if y % 2 else 0) + 195, y * 100 + 95], 10, fill=rq.choice(((196, 92, 74), (184, 84, 68), (206, 102, 82)))) for x in range(-1, 6) for y in range(12)]; im.save(T + "/x_ladrillo.png")
CC = ((255, 122, 176), (79, 195, 255), (255, 210, 63), (125, 224, 122), (164, 88, 255), (255, 138, 47))
def pozo(n, hielo=False, seed=2):
    im, d = lienzo(800, 640, (18, 20, 44)); d.rectangle([220, 20, 580, 620], fill=(8, 8, 22), outline=(120, 140, 220), width=8); r = random.Random(seed)
    for y in range(14):
        for x in range(9):
            if y > 8 and r.random() < .82 or (y == 4 and x in (3, 4, 5)) or (y == 3 and x == 4): c = r.choice(CC); c = tuple(int(q * .4 + p * .6) for q, p in zip(c, (180, 226, 255))) if hielo else c; d.rounded_rectangle([230 + x * 38, 30 + y * 41, 264 + x * 38, 67 + y * 41], 8, fill=c)
    d.text((30, 60), "NIVEL", font=fn(56), fill=BL); d.text((30, 120), "157" if hielo else "148", font=fn(90), fill=A1); im.save(f"{T}/{n}.png")
pozo("x_tele"); pozo("x_tele2", True, 5)
for k in range(8):
    c1, c2 = CC[k % 6], CC[(k + 2) % 6]; im, d = lienzo(500, 720, c1); d.ellipse([90, 160, 410, 480], fill=c2); d.polygon([(250, 200), (360, 430), (140, 430)] if k % 2 else [(150, 260), (350, 260), (350, 400), (150, 400)], fill=BL); centro(d, 250, 590, ("OVNIS", "EL PATO", "GRITO", "BODA 2", "TORO", "HIELO", "RISAS", "NUBE")[k], 92, OSC); im.save(f"{T}/x_p{k}.png")
