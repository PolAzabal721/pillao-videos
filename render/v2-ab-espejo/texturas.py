def azul(n, c, j, k=8, bl=True):
    im, d = lienzo(1024, 1024, j); q = 1024 // k
    for x in range(k):
        for y in range(k): v = random.random() * 14 - 7; d.rounded_rectangle([x * q + 3, y * q + 3, x * q + q - 3, y * q + q - 3], 9, fill=tuple(int(max(0, min(255, z + v))) for z in c))
    im.save(f"{T}/{n}.png")
azul("x_azul", (126, 206, 200), (232, 244, 240)); azul("x_suelo", (238, 240, 246), (150, 160, 176), 6)
