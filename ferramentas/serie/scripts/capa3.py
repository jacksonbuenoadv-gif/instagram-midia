import os as _o, sys
_H = _o.path.dirname(_o.path.abspath(__file__))
exec(open(_o.path.join(_H, "capa2.py")).read().split("def capa(")[0])
def grad(img, y0, h, a0, a1, up=True):
    g = Image.new("L", (1, h)); g.putdata([int(a0 + (a1 - a0) * (y / h)) for y in range(h)]); g = g.resize((W, h))
    lay = Image.new("RGBA", (W, h), (4, 7, 16, 255)); lay.putalpha(g); img.alpha_composite(lay, (0, y0))
def fit(d, txt, wmax, size, weight=900):
    while d.textlength(txt, font=F(weight, size)) > wmax and size > 40: size -= 4
    return size
def capa(out, ep, l1, l2, op):
    img = cena(1 if ep == "trajeto" else 2).convert("RGBA"); num = 2 if ep == "trajeto" else 1
    d = ImageDraw.Draw(img)
    if op == "A":
        grad(img, 0, 1100, 250, 0); grad(img, H - 420, 420, 0, 240); d = ImageDraw.Draw(img)
        tag = f"CASOS DO DR. JACKSON · EP. {num:02d}"; f = F(800, 28); tw = d.textlength(tag, font=f)
        d.rounded_rectangle((W / 2 - tw / 2 - 34, 270, W / 2 + tw / 2 + 34, 322), 26, outline=GOLD, width=3); d.text((W / 2, 296), tag, font=f, fill=GOLD, anchor="mm")
        s1 = fit(d, l1, 940, 150); d.text((W / 2, 450), l1, font=F(900, s1), fill=WHITE, anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0))
        s2 = fit(d, l2, 880, 170); f2 = F(900, s2); tw = d.textlength(l2, font=f2); by = 450 + s1 * 0.5 + 40
        d.rounded_rectangle((W / 2 - tw / 2 - 44, by, W / 2 + tw / 2 + 44, by + s2 * 1.18), 30, fill=(255, 196, 30))
        d.text((W / 2, by + s2 * 0.6), l2, font=f2, fill=(10, 16, 30), anchor="mm")
    else:
        img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 70))); grad(img, 0, 1150, 255, 0); grad(img, H - 420, 420, 0, 245); d = ImageDraw.Draw(img)
        tag = f"CASOS DO DR. JACKSON · EP. {num:02d}"; f = F(800, 28); tw = d.textlength(tag, font=f)
        d.rounded_rectangle((W / 2 - tw / 2 - 34, 270, W / 2 + tw / 2 + 34, 322), 26, fill=(200, 30, 30)); d.text((W / 2, 296), tag, font=f, fill=WHITE, anchor="mm")
        s1 = fit(d, l1, 940, 130); d.text((W / 2, 440), l1, font=F(900, s1), fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=(0, 0, 0))
        s2 = fit(d, l2, 960, 230); d.text((W / 2 + 6, 440 + s1 * 0.5 + s2 * 0.62 + 6), l2, font=F(900, s2), fill=(0, 0, 0), anchor="mm", stroke_width=16, stroke_fill=(0, 0, 0))
        d.text((W / 2, 440 + s1 * 0.5 + s2 * 0.62), l2, font=F(900, s2), fill=(255, 224, 0), anchor="mm", stroke_width=12, stroke_fill=(0, 0, 0))
    d.text((W / 2, 1700), "jacksonbueno.adv.br", font=F(800, 36), fill=GOLD if op == "A" else WHITE, anchor="mm")
    img.convert("RGB").save(out, quality=94)
if __name__ == "__main__":
    for op in "AB":
        capa(f"op{op}_quempaga.jpg", "paga", "ME MACHUQUEI", "QUEM PAGA?", op)
        capa(f"op{op}_trajeto.jpg", "trajeto", "CAIU DE MOTO", "INDO TRABALHAR?", op)
