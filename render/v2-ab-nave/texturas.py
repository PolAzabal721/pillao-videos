def bola_mundo(n, mar, tie, nub):
    a = np.asarray(ruido(n + "a", 2048, 1024, (0, 0, 0), (255, 255, 255), 420, 260, 5))[..., 0] / 255.; b = np.asarray(ruido(n + "nube", 2048, 1024, (0, 0, 0), (255, 255, 255), 300, 120, 5))[..., 0] / 255.
    c = np.where((a > .52)[..., None], np.array(tie) * (.75 + .5 * a[..., None]), np.array(mar) * (.8 + .4 * a[..., None])); k = np.clip((b - .5) * 3.2, 0, 1)[..., None]; c = c * (1 - k) + np.array(nub) * k; Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(f"{T}/{n}.png")
bola_mundo("x_tierra", (36, 104, 214), (86, 164, 82), (255, 255, 255))
cartel("x_alba", 520, 140, (255, 255, 255), ["ALBA"], (30, 40, 70), 120); cartel("x_o2", 700, 420, (8, 12, 22), ["O2"], (110, 230, 255), 200)
im, d = lienzo(960, 720, (6, 14, 24)); [d.line([(0, k * 48), (960, k * 48)], fill=(12, 40, 54), width=2) for k in range(15)]; d.rounded_rectangle([330, 150, 630, 420], 80, fill=(210, 220, 232)); d.rounded_rectangle([372, 196, 588, 376], 50, fill=(244, 206, 168)); d.ellipse([418, 250, 462, 310], fill=(20, 16, 20)); d.ellipse([498, 250, 542, 310], fill=(20, 16, 20)); d.ellipse([460, 326, 500, 362], fill=(90, 30, 40)); d.rounded_rectangle([290, 430, 670, 760], 70, fill=(210, 220, 232)); d.ellipse([40, 40, 74, 74], fill=(255, 60, 60)); d.text((90, 34), "CÁMARA 1", font=fn(48), fill=(255, 255, 255)); [d.line([(0, y), (960, y)], fill=(0, 0, 0), width=1) for y in range(0, 720, 6)]; im.save(T + "/x_cam.png")
def panel(n, base):
    im, d = lienzo(960, 540, base)
    for k in range(5): d.rounded_rectangle([40, 50 + k * 92, 40 + random.randint(260, 560), 100 + k * 92], 14, fill=random.choice([(60, 220, 190), (255, 190, 70), (90, 150, 255)]))
    pts = [(620 + k * 16, 300 + 90 * math.sin(k * .8) * random.random()) for k in range(19)]; d.line(pts, fill=(255, 110, 120), width=8); d.ellipse([660, 60, 880, 280], outline=(110, 230, 255), width=10); im.save(f"{T}/{n}.png")
panel("x_p1", (8, 18, 34)); panel("x_p2", (10, 14, 40)); cartel("x_base", 1200, 240, (18, 30, 64), ["BASE EN TIERRA"], (255, 210, 63), 130); cartel("x_hace", 700, 420, (255, 255, 255), ["HACE", "3 DÍAS"], (214, 40, 60), 150)
im = ruido("chapa1", 1024, 1024, (196, 204, 220), (222, 228, 240), 600, 600, 3); d = ImageDraw.Draw(im)
for k in range(5): d.line([(0, k * 256), (1024, k * 256)], fill=(120, 130, 156), width=8); d.line([(k * 256, 0), (k * 256, 1024)], fill=(120, 130, 156), width=8)
[d.ellipse([x * 256 + a - 7, y * 256 + b - 7, x * 256 + a + 7, y * 256 + b + 7], fill=(140, 150, 176)) for x in range(4) for y in range(4) for a in (28, 228) for b in (28, 228)]; im.save(T + "/x_chapa.png")
