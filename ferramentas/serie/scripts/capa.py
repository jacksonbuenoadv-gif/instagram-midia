"""Capa padrão da série "Casos do Dr. Jackson" (1080x1920; tudo importante dentro da área 3:4, y 240-1680).
uso: python3 capa.py saida.jpg EP "Título com *itálico dourado*" cena
cenas: moto | maquina | (adicione outras em CENAS)"""
import sys, math
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modelo_episodio as R
from modelo_episodio import *
import toon

def cena_moto(sc):
    car = toon.Char("carlos")
    put(sc, MOTO, 590, 1430, 0.95, rot=-72)
    burst(sc, 600, 950, 0, 0.4, "PÁ!")
    put(sc, car.render(mood="dor", sling=True, look=10), 240, 1440, 1.2)
def cena_maquina(sc):
    put(sc, CA.render(mood="dor", sling=True, look=10), 230, 1440, 1.15)
    for i, (e, l) in enumerate([("💵", "SALÁRIO?"), ("💊", "REMÉDIOS?"), ("🏥", "TRATAMENTO?")]):
        btile(sc, e, l, 600, 780 + i * 160, 0, 1, w=400, h=125)
CENAS = {"moto": (cena_moto, lambda: street(0)), "maquina": (cena_maquina, lambda: FAC.copy())}

def capa(out, ep, titulo, cena):
    img = BRAND.copy(); d = ImageDraw.Draw(img)
    # selo da série
    lab = f"CASOS DO DR. JACKSON  ·  EP. {int(ep):02d}"
    f = F(800, 30); tw = d.textlength(lab, font=f)
    d.rounded_rectangle((W / 2 - tw / 2 - 40, 262, W / 2 + tw / 2 + 40, 322), 30, fill=GOLD)
    d.text((W / 2, 292), lab, font=f, fill=TOGA, anchor="mm")
    # título centralizado
    size = 96; words = parse(titulo); lines = [[]]; x = 0
    for w, it in words:
        ww_ = d.textlength(w + " ", font=PF(800, size, it))
        if x + ww_ > W - 160 and lines[-1]: lines.append([]); x = 0
        lines[-1].append((w, it)); x += ww_
    y = 360
    for ln in lines:
        lw = sum(d.textlength(w + " ", font=PF(800, size, it)) for w, it in ln) - d.textlength(" ", font=PF(800, size))
        x = W / 2 - lw / 2
        for w, it in ln:
            fnt = PF(800, size, it); d.text((x, y + size / 2), w, font=fnt, fill=GOLD if it else WHITE, anchor="lm"); x += d.textlength(w + " ", font=fnt)
        y += int(size * 1.12)
    # palco com a cena (o problema à esquerda, o advogado à direita)
    fn, bgf = CENAS[cena]; sc = bgf(); fn(sc)
    put(sc, JB.render(armR=12, armL=60, mood="firme", mouth=0.35), 930, 1480, 0.95)
    top = max(y + 30, 640)
    s = Image.new("L", (960, 1600 - top), 0); ImageDraw.Draw(s).rounded_rectangle((0, 0, 959, 1600 - top - 1), 40, fill=255)
    hh = 1600 - top; crop_h = int(1080 * hh / 960)
    scn = sc.crop((0, 1445 - crop_h, 1080, 1445)).resize((960, hh), Image.LANCZOS)
    img.paste(scn.convert("RGB"), (60, top), s)
    d = ImageDraw.Draw(img); d.rounded_rectangle((60, top, 1020, 1600), 40, outline=GOLD, width=4)
    # faixa "assista"
    d.rounded_rectangle((W / 2 - 230, 1570, W / 2 + 230, 1640), 35, fill=WGREEN)
    d.polygon([(W / 2 - 180, 1588), (W / 2 - 180, 1622), (W / 2 - 152, 1605)], fill=WHITE)
    d.text((W / 2 + 18, 1605), "ASSISTA ATÉ O FIM", font=F(800, 30), fill=WHITE, anchor="mm")
    img.convert("RGB").save(out, quality=93)

if __name__ == "__main__":
    capa(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
