OSC, A1, BL = (24, 18, 32), (255, 210, 63), (255, 255, 255)
cartel("x_2005", 700, 700, BL, ["2005"], (30, 34, 50), 250, lambda d: d.rectangle([0, 0, 700, 150], fill=(224, 48, 56))); cartel("x_proy", 1200, 420, (34, 70, 60), ["PROYECTO", "FINAL"], BL, 170)
cartel("x_feria", 1500, 260, (40, 60, 150), ["FERIA DE EMPLEO"], A1, 150); cartel("x_contr", 900, 330, (34, 160, 90), ["CONTRATADOS"], BL, 118); cartel("x_15", 700, 300, (12, 14, 24), ["15:00"], (255, 90, 80), 230)
cartel("x_nota", 700, 700, (252, 250, 240), ["10"], (214, 34, 46), 460, lambda d: [d.line([0, 90 + k * 88, 700, 90 + k * 88], fill=(190, 210, 235), width=5) for k in range(7)]); cartel("x_parte2", 900, 330, (34, 40, 84), ["PARTE 2"], A1, 210); cartel("x_esc", 1200, 260, (92, 40, 120), ["LA MISMA ESCUELA"], BL, 120)
def pant(n, a, b):
    im, d = lienzo(960, 720, (22, 26, 48)); d.rectangle([0, 520, 960, 720], fill=(60, 66, 110)); d.ellipse([110, 210, 290, 540], fill=a, outline=BL, width=10); d.ellipse([670, 210, 850, 540], fill=b, outline=BL, width=10); d.rounded_rectangle([440, 380, 530, 560], 24, fill=(255, 190, 60)); d.ellipse([440, 290, 530, 390], fill=(255, 220, 180)); d.line([(560, 440), (640, 400)], fill=BL, width=10); im.save(f"{T}/{n}.png")
pant("x_juego", (60, 220, 130), (240, 80, 190)); im, d = lienzo(960, 720, (20, 24, 40)); d.rectangle([330, 200, 430, 520], fill=BL); d.rectangle([530, 200, 630, 520], fill=BL); im.save(T + "/x_pausa.png")
def losa(n, c, j):
    im, d = lienzo(1024, 1024, j)
    for x in range(4):
        for y in range(4): d.rounded_rectangle([x * 256 + 5, y * 256 + 5, x * 256 + 251, y * 256 + 251], 12, fill=tuple(min(255, q + ((x * 7 + y * 5) % 4) * 3) for q in c))
    im.save(f"{T}/{n}.png")
losa("x_losa", (196, 206, 224), (128, 138, 164)); losa("x_losa2", (120, 132, 168), (80, 90, 126))
