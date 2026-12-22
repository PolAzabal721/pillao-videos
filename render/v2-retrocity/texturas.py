OSC, A1, BL = (24, 18, 32), (255, 210, 63), (255, 255, 255)
def pix(n, w, h, esc, dib):
    im = Image.new("RGB", (w, h)); dib(ImageDraw.Draw(im), im); im.resize((w * esc, h * esc), Image.NEAREST).save(f"{T}/{n}.png")
def ciudadpix(d, im):
    d.rectangle([0, 0, 96, 72], fill=(56, 60, 70)); random.seed(9)
    for x in (0, 26, 62, 88):
        for y in (0, 24, 52): d.rectangle([x, y, x + 18, y + 16], fill=random.choice([(200, 90, 60), (90, 150, 210), (230, 190, 90), (120, 180, 110)])); [d.point((x + a, y + b), fill=(255, 245, 190)) for a in range(3, 17, 4) for b in range(3, 15, 4)]
    for x in range(0, 96, 8): d.line([x, 45, x + 3, 45], fill=(240, 230, 140))
    for x, y, c in ((30, 43, (230, 40, 50)), (52, 47, (60, 120, 240)), (70, 43, (255, 210, 60))): d.rectangle([x, y, x + 6, y + 3], fill=c)
pix("x_ciudad", 96, 72, 10, ciudadpix)
def caja_(d, im): ciudadpix(d, im); d.rectangle([10, 24, 86, 50], fill=(20, 16, 40)); d.rectangle([12, 26, 84, 48], outline=(255, 210, 60))
pix("x_titulo0", 96, 72, 10, caja_); im = Image.open(T + "/x_titulo0.png"); d = ImageDraw.Draw(im); centro(d, 480, 340, "GRAND", 120, BL); centro(d, 480, 430, "THEFTENDO", 116, A1); im.save(T + "/x_titulo.png")
cartel("x_no", 700, 300, (214, 34, 46), ["IMPOSIBLE"], BL, 120); cartel("x_2002", 700, 700, BL, ["2002"], (30, 34, 50), 250, lambda d: d.rectangle([0, 0, 700, 150], fill=(224, 48, 56)))
for k, a in enumerate((2003, 2004, 2006, 2008, 2010, 2012)): cartel(f"x_a{k}", 420, 420, BL, [str(a)], OSC, 170, lambda d: d.rectangle([0, 0, 420, 90], fill=(224, 48, 56)))
cartel("x_disq", 420, 260, BL, ["JUEGO", "1,44 MB"], OSC, 88); cartel("x_carga", 960, 720, (0, 0, 0), ["C:\\> JUGAR", "¡FUNCIONA!"], (120, 255, 150), 130); cartel("x_dir", 960, 720, (0, 0, 0), ["C:\\> _"], (120, 255, 150), 150)
