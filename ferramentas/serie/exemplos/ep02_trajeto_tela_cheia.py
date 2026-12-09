import os as _o
_H = _o.environ.get("SKILL_SCRIPTS", _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "scripts"))
import sys; sys.path.insert(0, _H)
exec(open(_o.path.join(_H, "cab.py")).read())
from props import *
exec(open(_o.path.join(_H, 'full.py')).read())
MED = medica()
NOHELM = Char("joao"); NOHELM.helmet = Image.new("RGBA", (1, 1), (0, 0, 0, 0))
CAR = Char("carlos")

def plain_wh():
    im = vgrad(W, H, (210, 214, 220), (176, 182, 192)); d = ImageDraw.Draw(im)
    fl = vgrad(W, H - 1250, (150, 152, 156), (112, 114, 118)); im.alpha_composite(fl, (0, 1250))
    for x in range(0, W, 220): d.rectangle((x, 560, x + 160, 1240), fill=(150, 120, 80)); d.rectangle((x, 760, x + 160, 776), fill=(110, 86, 56)); d.rectangle((x, 980, x + 160, 996), fill=(110, 86, 56))
    for x in range(10, W, 220):
        for y in (690, 910, 1130): d.rectangle((x + 10, y, x + 80, y + 70), fill=(196, 150, 96)); d.rectangle((x + 84, y + 10, x + 140, y + 70), fill=(176, 134, 86))
    return im
WH = plain_wh()
def road_bg():
    im = vgrad(W, H, (150, 196, 236), (226, 236, 246)); d = ImageDraw.Draw(im)
    d.polygon([(0, 1100), (300, 900), (620, 1080), (900, 920), (1080, 1040), (1080, 1250), (0, 1250)], fill=(120, 170, 120))
    rd = vgrad(W, H - 1250, (80, 82, 90), (56, 58, 64)); im.alpha_composite(rd, (0, 1250))
    return im
ROAD = road_bg()

def chipst(img, text, t0, t):   # rótulo da situação no alto do palco
    chip(img, None, text, W / 2, 560, t0, t, size=38)

def jbs(t, b, x=300, armR=55, foot=1470, scale=1.25):
    sc = JBO0.copy(); e = 1 - eo(t / 0.5); m = mouth(b, t)
    put(sc, JB.render(mouth=m, blink=blink(t, 2), armR=armR + math.sin(t * 3) * 6 + 40 * (m > 0.4) * abs(math.sin(t * 5)), armL=12 + 10 * math.sin(t * 2), bob=math.sin(t * 2.4) * 4), x - 420 * e, foot, scale)
    return sc


CARL = CAR
def mini(img, x, y, lbl, t0, t, **k): btile(img, None, lbl, x, y, t0, t, **k)
def T(img, text, kicker, **k): title(img, text, 0.0, 0.0 + CUR["t"], kicker=kicker, **k)

def S0(t, b):
    img = BRAND.copy(); sc = street(t * 0.2)
    put(sc, MOTO, 640, 1440, 0.95, rot=-74); sparks(sc, 560, 1330, t, 8)
    put(sc, CARL.render(mood="dor", sling=True, look=10, blink=blink(t), bob=math.sin(t * 2.4) * 3), 260, 1440, 1.25)
    p = eb((t - 0.5) / 0.4)
    if p > 0: bubble(sc, "FOI NA RUA!", 720, 760, 0.5, t, tail=(0, 1), size=64)
    stamp(sc, "ACIDENTE DE TRABALHO", 600, 1100, kt(b, "Escuta", 3.2), t, color=(210, 40, 40), rot=-8, size=62)
    stage(img, sc)
    title(img, "Caí de moto indo pro trabalho. *É acidente?*", 0.0, t, kicker="ACIDENTE DE TRAJETO", size=72)
    return img

def S1(t, b):
    img = BRAND.copy(); kc = kt(b, "caiu", 0.5)
    sc = street(t * (1.6 if t < kc else 0.2)) if True else None
    if t < kc:
        x = -300 + (t / kc) * 640; put(sc, MOTO, x, 1440, 0.95); put(sc, CARL.render(mood="neutro", armL=60, armR=60, blink=blink(t)), x + 10, 1250, 0.85)
    else:
        q = cl((t - kc) / 0.5); put(sc, MOTO, 640 + 40 * eo(q), 1440, 0.95, rot=-74 * eo(q)); put(sc, CARL.render(mood="dor", sling=True, blink=blink(t), look=10), 330 - 40 * (1 - eo(q)), 1440, 1.2)
        burst(sc, 620, 1150, kc + 0.3, t, "PÁ!")
    if t > kt(b, "RH", 4.0) - 0.2:
        put(sc, RH.render(mouth=0.3, blink=blink(t, 1), mood="neutro", armL=8, armR=8), 900, 1440, 1.05)
        bubble(sc, "NÃO É ACIDENTE DE TRABALHO!", 640, 780, kt(b, "respondeu", 4.4), t, tail=(1, 1), size=44)
    stage(img, sc)
    title(img, "O RH *negou.*", 0.0, t, kicker="O CASO DO CARLOS")
    return img

def S2(t, b):
    img = BRAND.copy(); sc = jbs(t, b, x=300)
    stamp(sc, "ERRADO!", 700, 820, kt(b, "Errado", 0.3), t, color=(210, 40, 40), rot=-10, size=120)
    btile(sc, "⚖️", "TRAJETO = ACIDENTE DE TRABALHO", 640, 1020, kt(b, "trajeto", 3.0), t, w=700, h=125, mark="ok")
    stage(img, sc)
    title(img, "Errado! É *acidente de trabalho*", 0.0, t, kicker="O QUE DIZ A LEI", size=70)
    src(img, "Lei 8.213/91, art. 21, IV, d", kt(b, "Lei", 1.0), t)
    return img

def S3(t, b):
    img = BRAND.copy(); sc = street(t * 0.6)
    p = eo(cl(t / 2.0)); s_ = math.sin(t * 12) * 20 * (1 - p)
    put(sc, CARL.render(mood="neutro", legL=s_, legR=-s_, blink=blink(t)), 160 + 260 * p, 1440, 1.1)
    for i, (e, l, k) in enumerate([("🏠", "IDA E VOLTA DE CASA", "ida"), ("🏢", "ENTRE UNIDADES", "unidades"), ("🤝", "IDA ATÉ O CLIENTE", "cliente")]):
        btile(sc, e, l, 700, 620 + i * 140, kt(b, k, 0.8 + i * 1.6), t, w=560, h=118, mark="ok")
    for j, (e, k) in enumerate([("🏍️", "qualquer"), ("🚗", "qualquer"), ("🚌", "qualquer"), ("🚐", "qualquer")]):
        tt_ = kt(b, "transporte", 5.0) + j * 0.18
        q = eb((t - tt_) / 0.3)
        if q > 0: put(sc, emoji(e, 110), 330 + j * 140, 1080 - 20 * math.sin(t * 3 + j), 0.5 + 0.5 * q)
    stage(img, sc)
    title(img, "O que *conta* como trajeto", 0.0, t, kicker="ACIDENTE DE TRAJETO", size=72)
    return img

def S4(t, b):
    img = BRAND.copy(); sc = jbs(t, b, x=300)
    btile(sc, "📄", "CAT EMITIDA PELA EMPRESA", 690, 700, kt(b, "CAT", 0.8), t, w=640, h=125, mark="ok")
    bcard(sc, 700, 1010, "B91", "INSS", [(True, "Afastado mais de 15 dias", kt(b, "quinze", 3.0))], kt(b, "benefício", 2.2), t)
    stage(img, sc)
    title(img, "Seus direitos: *CAT e B91*", 0.0, t, kicker="NO ACIDENTE DE TRAJETO", size=72)
    src(img, "Arts. 21, IV, d, e 26, II, da Lei 8.213/91", kt(b, "benefício", 2.2), t)
    return img

def S5(t, b):
    img = BRAND.copy(); sc = jbs(t, b, x=300)
    btile(sc, "🛡️", "12 MESES DE ESTABILIDADE", 700, 700, kt(b, "doze", 1.5), t, w=620, h=125, mark="ok")
    btile(sc, "🏦", "FGTS CONTINUA DEPOSITADO", 700, 860, kt(b, "FGTS", 3.2), t, w=620, h=125, mark="ok")
    stage(img, sc)
    title(img, "Na volta: *estabilidade*", 0.0, t, kicker="QUANDO VOCÊ RETORNA", size=72)
    src(img, "Art. 118 da Lei 8.213/91", kt(b, "doze", 1.5), t)
    return img

def S6(t, b):
    img = BRAND.copy(); sc = street(t * 0.1); sc.alpha_composite(Image.new("RGBA", (W, H), (10, 16, 30, 120)))
    put(sc, CARL.render(mood="dor", sling=True, blink=blink(t), look=10, bob=math.sin(t * 2.4) * 3), 250, 1440, 1.2)
    for i, (e, l, k) in enumerate([("😢", "DANOS MORAIS", "morais"), ("🔧", "DANOS MATERIAIS", "materiais"), ("✨", "DANOS ESTÉTICOS", "estéticos"), ("💸", "PENSÃO MENSAL (SEQUELA)", "pensão")]):
        btile(sc, e, l, 700, 640 + i * 140, kt(b, k, 1.0 + i * 1.5), t, w=600, h=118, mark="ok")
    stage(img, sc)
    title(img, "Se houver culpa: *indenização*", 0.0, t, kicker="EMPRESA OU TERCEIRO", size=70)
    src(img, "Art. 927 do Código Civil · Art. 7º, XXVIII, da CF", kt(b, "indenização", 1.5), t)
    return img

def S7(t, b):
    img = BRAND.copy(); sc = ROAD.copy(); d = ImageDraw.Draw(sc)
    so = int(t * 500) % 260
    for x in range(-260, W + 260, 260): d.rounded_rectangle((x - so, 1380, x - so + 150, 1396), 8, fill=(250, 220, 90))
    put(sc, TRUCK, 330 + math.sin(t * 20) * 2, 1440, 0.95)
    sparks(sc, 150, 1330, t, 8)
    for i, (e, l, k) in enumerate([("🚐", "VAN SEM MANUTENÇÃO OU CINTO", "fretada"), ("⏱️", "JORNADA EXAUSTIVA", "jornada"), ("🕵️", "NÃO FISCALIZA O TERCEIRIZADO", "fiscaliza")]):
        btile(sc, e, l, 600, 640 + i * 140, kt(b, k, 1.5 + i * 2.0), t, w=840, h=118, mark="x")
    stage(img, sc)
    title(img, "Quando a empresa *tem culpa*", 0.0, t, kicker="PODE HAVER INDENIZAÇÃO", size=70)
    return img

def S8(t, b):
    img = BRAND.copy(); sc = jbs(t, b, x=290)
    for i, (e, l, k) in enumerate([("📄", "BOLETIM DE OCORRÊNCIA", "boletim"), ("🗺️", "GOOGLE MAPS OU WAZE", "Maps"), ("🕘", "PONTO ELETRÔNICO", "ponto"), ("📸", "FOTOS E TESTEMUNHAS", "fotos"), ("🏥", "FICHA DO HOSPITAL OU SAMU", "hospital")]):
        btile(sc, e, l, 710, 600 + i * 128, kt(b, k, 0.8 + i * 1.5), t, w=600, h=108, mark="ok")
    stage(img, sc)
    title(img, "Como *provar*", 0.0, t, kicker="GUARDE TUDO", size=76)
    return img

def S9(t, b):
    img = BRAND.copy(); sc = jbs(t, b, x=290)
    btile(sc, "⚠️", "VOCÊ TAMBÉM ERROU UM POUCO?", 700, 700, kt(b, "contribuído", 0.8), t, w=640, h=118)
    btile(sc, "✅", "O DIREITO CONTINUA", 700, 850, kt(b, "continua", 3.0), t, w=640, h=118, mark="ok")
    btile(sc, "📉", "SÓ PODE REDUZIR A INDENIZAÇÃO", 700, 1000, kt(b, "reduzir", 4.2), t, w=640, h=118)
    stage(img, sc)
    title(img, "Culpa parcial *não anula*", 0.0, t, kicker="SE VOCÊ CONTRIBUIU", size=72)
    return img

def S10(t, b):
    img = BRAND.copy(); sc = street(t * 0.5)
    p = eo(cl(t / 2.0)); s_ = math.sin(t * 12) * 20
    put(sc, CARL.render(mood="neutro", legL=s_, legR=-s_, blink=blink(t)), 160 + 200 * p, 1440, 1.1)
    btile(sc, "🏫", "BUSCAR O FILHO NA ESCOLA: ACEITO", 600, 660, kt(b, "filho", 1.5), t, w=800, h=118, mark="ok")
    btile(sc, "🛣️", "DESVIO LONGO PODE DESCARACTERIZAR", 600, 810, kt(b, "longo", 5.0), t, w=780, h=118, mark="x")
    stage(img, sc)
    title(img, "E se eu *desviei?*", 0.0, t, kicker="DESVIO NO CAMINHO", size=76)
    src(img, "Cada caso precisa ser analisado", kt(b, "Cada", 7.0), t)
    return img

def S11(t, b):
    img = BRAND.copy(); sc = street(t * 1.4)
    x = 330 + math.sin(t * 2) * 10
    put(sc, MOTO, x, 1440, 0.95); put(sc, CARL.render(mood="neutro", armL=60, armR=60, blink=blink(t)), x + 10, 1250, 0.85); put(sc, BOX, x - 150, 1330, 0.45)
    for i, (e, l, k) in enumerate([("🏍️", "MOTOBOY", "Motoboy"), ("📦", "ENTREGADOR", "entregador"), ("📱", "MOTORISTA DE APP", "aplicativo")]):
        btile(sc, e, l, 700, 620 + i * 130, kt(b, k, 0.4 + i * 0.9), t, w=520, h=112, mark="ok")
    stage(img, sc)
    title(img, "Motoboy e *app* também", 0.0, t, kicker="TAMBÉM PODEM TER ESSES DIREITOS", size=70)
    return img

def bcard(img, x, y, code, tag, items, t0, t, ok=True, w=600):
    p = eb((t - t0) / 0.35)
    if p <= 0: return
    h = 150 + 78 * len(items)
    lay = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((10, 10, w + 10, h + 10), 28, fill=(15, 22, 36, 245), outline=GOLD if ok else (110, 116, 130), width=5 if ok else 3)
    d.text((44, 80), code, font=PF(800, 96), fill=GOLD if ok else WHITE, anchor="lm")
    d.text((44 + d.textlength(code, font=PF(800, 96)) + 24, 80), tag, font=F(800, 26), fill=MUTED, anchor="lm")
    for k_, (good, txt, tk) in enumerate(items):
        if t < tk: continue
        yy = 175 + k_ * 78; col = (46, 160, 90) if good else (220, 70, 60)
        d.ellipse((44, yy - 24, 92, yy + 24), fill=col)
        if good: d.line((56, yy, 65, yy + 10, 80, yy - 10), fill=WHITE, width=6, joint="curve")
        else: d.line((58, yy - 10, 78, yy + 10), fill=WHITE, width=6); d.line((58, yy + 10, 78, yy - 10), fill=WHITE, width=6)
        f = F(700, 44)
        while d.textlength(txt, font=f) > w - 130: f = F(700, f.size - 2)
        d.text((112, yy), txt, font=f, fill=WHITE, anchor="lm")
    sc = 0.6 + 0.4 * p; lay = lay.resize((int(lay.width * sc), int(lay.height * sc)), Image.BILINEAR)
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

def wbub(sc, x, y, text, t0, t, mine=False, w=560):
    p = eb((t - t0) / 0.35)
    if p <= 0: return
    h = 112; lay = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((10, 10, w + 10, h + 10), 30, fill=(220, 248, 198) if mine else (255, 255, 255), outline=(0, 99, 54) if mine else (200, 200, 205), width=3)
    f = F(700, 38)
    while d.textlength(text, font=f) > w - 50 and f.size > 22: f = F(700, f.size - 2)
    d.text((34, 10 + h / 2), text, font=f, fill=(20, 30, 40), anchor="lm")
    s_ = 0.6 + 0.4 * p; lay = lay.resize((int(lay.width * s_), int(lay.height * s_)), Image.BILINEAR)
    sc.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2 + (1 - p) * 30)))
def S12(t, b):
    img = BRAND.copy(); sc = JBO.copy(); m = mouth(b, t); e = 1 - eo(t / 0.5)
    put(sc, JB.render(mouth=m, blink=blink(t, 2), armR=150 + math.sin(t * 9) * 14, armL=12 + 6 * math.sin(t * 2), bob=math.sin(t * 2.4) * 4), 260 - 400 * e, 1500, 1.35)
    wbub(sc, 720, 780, "Conte a sua história", kt(b, "história", 5.0), t, mine=False)
    wbub(sc, 740, 910, "Orientação sobre o seu caso", kt(b, "orientação", 7.0), t, mine=True, w=600)
    wbub(sc, 720, 1040, "Online em todo o Brasil", kt(b, "Brasil", 7.5), t, mine=False)
    stage(img, sc)
    title(img, "Isso aconteceu *com você?*", 0.0, t, kicker="FALE COM O ESCRITÓRIO", y=190, size=74)
    p0 = eb((t - kt(b, "assine", 2.0)) / 0.4)
    if p0 > 0:
        lay = Image.new("RGBA", (960, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rounded_rectangle((0, 0, 959, 139), 30, fill=(150, 25, 25), outline=GOLD, width=4)
        d.text((480, 44), "NÃO ASSINE NADA", font=F(800, 58), fill=WHITE, anchor="mm"); d.text((480, 100), "antes de falar com um advogado", font=F(700, 36), fill=GOLD, anchor="mm")
        s_ = 0.6 + 0.4 * p0; lay = lay.resize((int(960 * s_), int(140 * s_)), Image.BILINEAR)
        img.alpha_composite(lay, (int(W / 2 - lay.width / 2), int(440 - lay.height / 2)))
    tw = kt(b, "whatsapp", 6.5); p = eb((t - tw) / 0.35)
    if p > 0:
        pul = 1 + 0.04 * math.sin(t * 8)
        lay = Image.new("RGBA", (860, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rounded_rectangle((0, 0, 859, 149), 75, fill=WGREEN, outline=WHITE, width=4); e_ = emoji("💬", 70); lay.alpha_composite(e_, (60, 40))
        d.text((480, 75), "Fale com o escritório", font=F(800, 50), fill=WHITE, anchor="mm")
        s_ = (0.5 + 0.5 * p) * pul; lay = lay.resize((int(860 * s_), int(150 * s_)), Image.BILINEAR)
        img.alpha_composite(lay, (int(W / 2 - lay.width / 2), int(1560 - lay.height / 2)))
    p2 = eo((t - kt(b, "link", 11.0)) / 0.4)
    if p2 > 0:
        lay = Image.new("RGBA", (W, 70), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((W / 2, 35), "Link no perfil · atendimento online em todo o Brasil", font=F(700, 31), fill=GOLD, anchor="mm", stroke_width=4, stroke_fill=(6, 10, 20))
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * p2))); img.alpha_composite(lay, (0, 1690))
    return img


OUT_T = 3.0
def outro(t):
    im = vgrad(W, H, (16, 24, 40), (6, 9, 18)); d = ImageDraw.Draw(im)
    d.ellipse((W / 2 - 110, 640, W / 2 + 110, 860), outline=GOLD, width=6); d.text((W / 2, 750), "JB", font=PF(700, 110), fill=GOLD, anchor="mm")
    d.text((W / 2, 960), "Jackson Bueno", font=PF(800, 92), fill=WHITE, anchor="mm"); d.text((W / 2, 1050), "Advogados", font=PF(800, 92), fill=WHITE, anchor="mm")
    d.text((W / 2, 1150), "D I R E I T O   D O   A C I D E N T A D O", font=F(700, 28), fill=GOLD, anchor="mm")
    d.text((W / 2, 1230), "OAB/MG 211.217", font=F(600, 30), fill=(170, 176, 190), anchor="mm")
    d.text((W / 2, 1620), "jacksonbueno.adv.br", font=F(800, 38), fill=GOLD, anchor="mm")
    a = min(eo(t / 0.7), 1 - eo((t - (OUT_T - 0.9)) / 0.9))
    out = Image.new("RGB", (W, H), (0, 0, 0)); return Image.blend(out, im.convert("RGB"), cl(a))

SCENES = [S0, S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]
TAIL = [0.1] * 12 + [0.8]

def build(preview=False):
    t_acc = 0
    for i, b in enumerate(B):
        b["_ch"] = chunks(b["words"]); b["T"] = OFF + b["dur"] + TAIL[i]; b["start"] = t_acc; t_acc += b["T"]
    SHKE = {0: [("Escuta", 0.3, 0.0)], 1: [("caiu", 0.5, 0.2)], 2: [("Errado", 0.2, 0.0)], 7: [("fretada", 0.5, 0.0)]}
    FOCUS = {0: (540, 1100), 1: (540, 1150), 12: (540, 1050)}
    def frame(i, t, nested=False):
        b = B[i]; CUR["t"] = t; CUR["T"] = b["T"]; CUR["fx"] = FOCUS.get(i, (560, 1000))
        CUR["shk"] = [kt(b, k, d0) + dd for k, d0, dd in SHKE.get(i, [])]
        img = SCENES[i](t, b)
        if i != len(B) - 1: captions2(img, b, t)
        img = img.convert("RGB")
        if i > 0 and t < 0.3 and not nested:   # empurrão lateral entre cenas
            p = eo(t / 0.3); prev = frame(i - 1, B[i - 1]["T"] - 0.04, True)
            can = Image.new("RGB", (W, H)); off = int(W * p)
            can.paste(prev, (-off, 0)); can.paste(img, (W - off, 0))
            can = can.crop((0, 0, W, H)); img = can if p < 1 else img
            if p < 1:
                from PIL import ImageFilter as _IF
                img = img.filter(_IF.BoxBlur(int(10 * (1 - p)))) if False else img
        return img
    if preview:
        os.makedirs("prev", exist_ok=True)
        pts = sys.argv[2:] if len(sys.argv) > 2 else None
        for i, b in enumerate(B):
            fr = [0.85] if i != 1 else [0.15, 0.4, 0.62, 0.9]
            for f_ in fr: frame(i, b["T"] * f_).resize((540, 960)).save(f"prev/s{i:02d}_{int(f_*100)}.jpg", quality=80)
        print("total", t_acc); return
    os.makedirs("out", exist_ok=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "out/video.mp4"], stdin=subprocess.PIPE)
    for i, b in enumerate(B):
        for k in range(int(round(b["T"] * FPS))): pr.stdin.write(frame(i, k / FPS).tobytes())
        print("cena", i, flush=True)
    for k in range(int(OUT_T * FPS)): pr.stdin.write(outro(k / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    ev = []
    def at(i, key, kind, d=0.3): ev.append((kind, B[i]["start"] + kt(B[i], key, d)))
    for i in range(1, len(B)): ev.append(("whoosh", B[i]["start"] + 0.1))
    ev.append(("crash", B[1]["start"] + kt(B[1], "caiu", 0.5) + 0.3)); at(0, "Escuta", "thump"); at(2, "Errado", "thump"); at(2, "trajeto", "ding")
    at(3, "ida", "pop"); at(3, "unidades", "pop"); at(3, "cliente", "pop"); at(4, "CAT", "pop"); at(4, "B91", "ding"); at(5, "doze", "ding"); at(5, "FGTS", "pop")
    for k in ("morais", "materiais", "estéticos", "pensão"): at(6, k, "pop")
    for k in ("fretada", "jornada", "fiscaliza"): at(7, k, "thump")
    for k in ("boletim", "Maps", "ponto", "fotos", "hospital"): at(8, k, "ding")
    at(9, "reduzir", "pop"); at(10, "filho", "pop"); at(10, "longo", "thump"); at(11, "Motoboy", "pop"); at(12, "whatsapp", "pop", 6.5)
    json.dump({"beats": [{"file": b["file"], "start": b["start"], "T": b["T"]} for b in B], "events": ev, "total": t_acc + OUT_T, "off": OFF}, open("out/timeline.json", "w"))
    print("total", t_acc)

if __name__ == "__main__":
    build(preview="--preview" in sys.argv)
