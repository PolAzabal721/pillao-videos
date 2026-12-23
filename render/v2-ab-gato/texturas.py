im, d = lienzo(1024, 1024, (236, 214, 176))
for y in range(-1, 9):
    for x in range(-1, 9):
        cx, cy = x * 128 + (64 if y % 2 else 0) + 64, y * 128 + 64
        for k in range(5): a = k * 1.257; d.ellipse([cx + 13 * math.cos(a) - 9, cy + 13 * math.sin(a) - 9, cx + 13 * math.cos(a) + 9, cy + 13 * math.sin(a) + 9], fill=(214, 122, 110))
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 210, 90))
im.save(T + "/x_flores.png")
im, d = lienzo(1024, 1024, (250, 246, 236))
for k in range(8): d.rectangle([k * 128, 0, k * 128 + 63, 1024], fill=(222, 62, 66)); 
o = Image.new("L", (1024, 1024), 0); q = ImageDraw.Draw(o); [q.rectangle([0, k * 128, 1024, k * 128 + 63], fill=120) for k in range(8)]; im.paste(Image.new("RGB", (1024, 1024), (222, 62, 66)), (0, 0), o); im.save(T + "/x_mantel.png")
im, d = lienzo(600, 740, (120, 170, 200)); d.rectangle([0, 470, 600, 740], fill=(110, 150, 90)); d.ellipse([190, 170, 410, 420], fill=(242, 200, 160)); d.pieslice([170, 130, 430, 420], 180, 360, fill=(120, 110, 110)); d.rounded_rectangle([150, 410, 450, 760], 60, fill=(80, 90, 130)); d.ellipse([245, 270, 265, 300], fill=(30, 20, 20)); d.ellipse([335, 270, 355, 300], fill=(30, 20, 20)); d.arc([260, 310, 340, 370], 20, 160, fill=(120, 50, 40), width=8); im.save(T + "/x_abuelo.png")
im, d = lienzo(740, 600, (250, 200, 120)); d.polygon([(0, 600), (220, 230), (430, 600)], fill=(120, 140, 170)); d.polygon([(260, 600), (520, 160), (760, 600)], fill=(90, 110, 150)); d.ellipse([520, 60, 640, 180], fill=(255, 245, 210)); im.save(T + "/x_monte.png")
cartel("x_tres", 600, 260, (20, 10, 14), ["3:00"], (255, 70, 60), 210)
