OSC, A1, BL, RO, VE, AZ = (22, 24, 40), (255, 210, 63), (255, 255, 255), (214, 40, 54), (60, 176, 96), (44, 96, 220)
def grad(n, cs, w=1200, h=1600, extra=None):
    y = np.linspace(0, 1, h); im = np.stack([np.interp(y, [c[0] for c in cs], [c[1][k] for c in cs]) for k in range(3)], 1)[:, None, :].repeat(w, 1); im = Image.fromarray(im.astype(np.uint8)); d = ImageDraw.Draw(im); extra and extra(d); im.save(f"{T}/{n}.png")
grad("x_gris", [(0, (120, 130, 146)), (1, (184, 192, 204))]); grad("x_dia", [(0, (90, 170, 240)), (1, (230, 244, 250))]); grad("x_teatro", [(0, (60, 20, 40)), (1, (110, 40, 60))])
def reja(d):
    [d.line([(x, 0), (x, 1600)], fill=(40, 60, 120), width=3) for x in range(0, 1200, 60)]; [d.line([(0, y), (1200, y)], fill=(40, 60, 120), width=3) for y in range(0, 1600, 60)]
grad("x_vacio", [(0, (6, 8, 20)), (1, (14, 20, 44))], extra=reja)
cartel("x_98", 700, 330, BL, ["1998"], OSC, 250); cartel("x_nohay", 1100, 330, RO, ["NO HAY CALLE"], BL, 150); cartel("x_golpe", 900, 330, A1, ["¡POP!"], OSC, 250); cartel("x_niebla", 1000, 330, BL, ["¿NIEBLA?"], OSC, 200); cartel("x_deco", 1100, 330, RO, ["SE VE TODO"], BL, 180); cartel("x_nueva", 1100, 330, A1, ["VERSIÓN NUEVA"], OSC, 130); cartel("x_atrezo", 700, 300, (240, 226, 190), ["ATREZO"], (120, 80, 50), 150)
im, d = lienzo(1024, 1024, (74, 78, 88)); [d.rectangle([0, y, 1024, y + 6], fill=(68, 72, 82)) for y in range(0, 1024, 64)]; im.save(T + "/x_asfalto.png"); ruido("x_carton", 1024, 1024, (196, 150, 100), (214, 170, 118), 60, 60, 3).save(T + "/x_carton.png")
def fach(n, c, v):
    im, d = lienzo(900, 1200, c); [d.rectangle([0, y, 900, y + 5], fill=tuple(int(q * .9) for q in c)) for y in range(0, 1200, 60)]; [(d.rectangle([x, y, x + 190, y + 240], fill=BL), d.rectangle([x + 18, y + 18, x + 172, y + 222], fill=v), d.line([(x + 95, y), (x + 95, y + 240)], fill=BL, width=12)) for x in (110, 600) for y in (160, 520)]; d.rectangle([340, 760, 560, 1200], fill=BL); d.rectangle([362, 784, 538, 1200], fill=(120, 60, 44)); d.ellipse([500, 980, 524, 1004], fill=A1); im.save(f"{T}/{n}.png")
fach("x_f1", (206, 120, 96), (90, 110, 140)); fach("x_f2", (120, 160, 150), (90, 110, 140)); fach("x_f3", (214, 186, 120), (90, 110, 140)); fach("x_f4", (140, 130, 180), (90, 110, 140))
