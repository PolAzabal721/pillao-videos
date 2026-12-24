im = Image.new("RGBA", (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im); pts = [(256 + (12 + 5.6 * a) * math.cos(a), 256 + (12 + 5.6 * a) * math.sin(a)) for a in [k * .08 for k in range(480)]]; d.line(pts, fill=(20, 16, 28, 255), width=30, joint="curve"); im.save(T + "/x_espiral.png")
cartel("x_nop", 900, 420, (232, 48, 70), ["NO PULSAR"], (255, 255, 255), 150)
