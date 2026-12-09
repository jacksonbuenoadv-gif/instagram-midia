import os as _o, sys
_H = _o.path.dirname(_o.path.abspath(__file__))
exec(open(_o.path.join(_H, "cab.py")).read())
from props import *
exec(open(_o.path.join(_H, "full.py")).read())
CAR = Char("carlos"); NOHELM = Char("joao"); NOHELM.helmet = Image.new("RGBA", (1, 1), (0, 0, 0, 0))

def cena(ep):
    if ep == 1:
        sc = street(0); put(sc, MOTO, 760, 1580, 1.35, rot=-74); sparks(sc, 650, 1440, 0.3, 10)
        put(sc, CAR.render(mood="dor", sling=True, look=10), 300, 1580, 1.18)
        burst(sc, 790, 1130, 0, 0.5, "PÁ!")
    else:
        sc = FAC.copy(); put(sc, joao_c(), 400, 1580, 1.25); sparks(sc, 820, 1100, 0.4, 14)
    return sc
def joao_c(): return CA.render(mood="dor", sling=True, look=10)

def capa(out, ep, linhas, size=150):
    sc = cena(ep).convert("RGBA"); img = sc.copy()
    g = Image.new("L", (1, 1050)); g.putdata([int(250 * (1 - (y / 1050) ** 1.5)) for y in range(1050)]); g = g.resize((W, 1050))
    top = Image.new("RGBA", (W, 1050), (5, 8, 18, 255)); top.putalpha(g); img.alpha_composite(top, (0, 0))
    g2 = Image.new("L", (1, 380)); g2.putdata([int(235 * (y / 380) ** 1.3) for y in range(380)]); g2 = g2.resize((W, 380))
    bt = Image.new("RGBA", (W, 380), (5, 8, 18, 255)); bt.putalpha(g2); img.alpha_composite(bt, (0, H - 380))
    d = ImageDraw.Draw(img)
    txt = f"CASOS DO DR. JACKSON · EP. {ep:02d}"; f = F(800, 28); tw = d.textlength(txt, font=f)
    d.rounded_rectangle((W / 2 - tw / 2 - 34, 270, W / 2 + tw / 2 + 34, 322), 26, fill=GOLD); d.text((W / 2, 296), txt, font=f, fill=TOGA, anchor="mm")
    def wid(ln, sz): return sum(d.textlength(w + " ", font=PF(800, sz, it)) for w, it in parse(ln))
    while max(wid(l, size) for l in linhas) > 930: size -= 4
    y = 430
    for ln in linhas:
        words = parse(ln); f1 = lambda it: PF(800, size, it)
        tw_ = sum(d.textlength(w + " ", font=f1(it)) for w, it in words) - d.textlength(" ", font=f1(False)); x = W / 2 - tw_ / 2
        for w, it in words:
            d.text((x, y), w, font=f1(it), fill=(255, 205, 70) if it else WHITE, anchor="lm", stroke_width=8, stroke_fill=(5, 8, 18)); x += d.textlength(w + " ", font=f1(it))
        y += int(size * 1.14)
    d.text((W / 2, 1700), "jacksonbueno.adv.br", font=F(800, 36), fill=GOLD, anchor="mm")
    img.convert("RGB").save(out, quality=94)

if __name__ == "__main__":
    capa("capa_ep01.jpg", 1, ["Caiu de moto", "*indo trabalhar?*"])
    capa("capa_ep02.jpg", 2, ["Me machuquei.", "*Quem paga?*"], size=150)
