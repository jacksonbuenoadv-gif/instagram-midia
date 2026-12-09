# Copie para a pasta do episódio. SKILL = pasta scripts/ da skill.
import os as _o, sys as _sy
SKILL = _o.environ.get("SKILL_SCRIPTS", "/home/claude/skill/video-personagem-jackson-bueno/scripts")
_sy.path.insert(0, SKILL)
__file__ = _o.path.join(SKILL, "cabecalho.py")
exec(open(__file__).read())
from props import *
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

# -------- cenas --------
def S0(t, b):
    img = BRAND.copy(); sc = FAC.copy()
    put(sc, joao(t, 0, 0, mood="dor"), 300, 1420, 1.3); money_tiles(sc, t, b)
    stage(img, sc)
    title(img, "Me machuquei no trabalho. *Quem paga?*", 0.0, t, kicker="ACIDENTE DE TRABALHO", size=78)
    return img

def S1(t, b):   # acidentes do dia a dia
    img = BRAND.copy()
    k = [kt(b, "queda", 0.2), kt(b, "mão", 1.6), kt(b, "escorregão", 3.2), kt(b, "coluna", 5.0)]
    i = max([j for j in range(4) if t >= k[j] - 0.15] or [0]); lt = t - k[i]
    if i == 0:
        sc = WH.copy(); put(sc, LADDER, 640, 1420, 0.8)
        p = cl((lt - 0.5) / 0.6)
        if p <= 0: put(sc, CA.render(mood="neutro", armL=150, armR=150, blink=blink(t)), 640, 1110, 0.85)
        else:
            put(sc, CA.render(mood="dor", armL=160, armR=120), 640 - 260 * eo(p), 1110 + 330 * (p ** 2), 0.85, rot=80 * eo(p))
            burst(sc, 420, 1250, k[0] + 1.1, t, "PÁ!")
        chipst(sc, "QUEDA DA ESCADA", k[0] - 0.15, t)
    elif i == 1:
        sc = FAC.copy(); put(sc, CA.render(mood="dor" if lt > 0.6 else "neutro", armR=95, look=30, blink=blink(t)), 520, 1420, 1.2)
        if lt > 0.6: burst(sc, 780, 940, k[1] + 0.6, t, "AI!")
        chipst(sc, "MÃO PRESA NA MÁQUINA", k[1] - 0.15, t)
    elif i == 2:
        sc = WH.copy(); d = ImageDraw.Draw(sc); d.ellipse((330, 1360, 830, 1440), fill=(140, 190, 235, 200))
        put(sc, WET, 880, 1430)
        p = cl((lt - 0.3) / 0.5)
        put(sc, CAR.render(mood="dor" if p > 0.5 else "neutro", armL=60 + 90 * p, armR=60 + 90 * p, legR=-40 * p, blink=blink(t)), 560 + 80 * p, 1420 + 20 * p, 1.1, rot=-60 * eo(p))
        if p >= 1: burst(sc, 520, 1200, k[2] + 0.8, t, "OPA!")
        chipst(sc, "ESCORREGÃO NO PISO MOLHADO", k[2] - 0.15, t)
    else:
        sc = WH.copy(); ch = NOHELM.render(mood="dor" if lt > 0.5 else "neutro", armL=-8, armR=-8, bob=0, blink=blink(t))
        put(sc, ch, 540, 1420, 1.2); put(sc, BOX, 540, 1250, 1.2)
        if lt > 0.5: bolt(sc, 660, 1060, t); bolt(sc, 380, 1080, t + 0.3)
        chipst(sc, "COLUNA TRAVADA COM PESO", k[3] - 0.15, t)
    stage(img, sc)
    title(img, "Acontece *todo dia*", 0.0, t, kicker="ACIDENTES DO DIA A DIA")
    return img

def S2(t, b):
    img = BRAND.copy(); sc = RH_BG.copy(); calendar(sc, 520, 560, "15 DIAS")
    put(sc, RH.render(mouth=mouth(b, t), blink=blink(t, 1), mood="neutro", bob=math.sin(t * 2) * 3, armL=8, armR=8), 780, 1290, 1.05)
    put(sc, MON, 640, 1110); ImageDraw.Draw(sc).rectangle((630, 1110, 650, 1140), fill=(60, 60, 66))
    sc.alpha_composite(DESK_TOP, (480, 1120)); sc.alpha_composite(DESK, (500, 1160))
    put(sc, joao(t, 0, 0, mood="triste"), 250, 1440, 1.2)
    btile(sc, "💰", "SALÁRIO INTEGRAL", 330, 640, kt(b, "integral", 2.5), t, w=480, h=120)
    stage(img, sc)
    title(img, "Os primeiros *15 dias*", 0.0, t, kicker="QUEM PAGA O SALÁRIO")
    src(img, "Art. 60, § 3º, da Lei 8.213/91", 1.2, t)
    return img

INSS_B = building("INSS", sign=(20, 90, 170))
def S3(t, b):
    img = BRAND.copy(); sc = vgrad(W, H, (160, 204, 240), (226, 236, 246)); d = ImageDraw.Draw(sc)
    sc.alpha_composite(vgrad(W, H - 1260, (190, 190, 186), (150, 150, 146)), (0, 1260))
    put(sc, INSS_B, 700, 1300, 1.0)
    p = eo(cl(t / 2.0)); s_ = math.sin(t * 12) * 20 * (1 - p)
    put(sc, joao(t, 0, 0, mood="neutro", legL=s_, legR=-s_), 120 + 220 * p, 1440, 1.1)
    chip(sc, "📅", "DO 16º DIA EM DIANTE", W / 2, 560, kt(b, "décimo", 0.6), t, size=38)
    stage(img, sc)
    title(img, "Depois, *o INSS*", 0.0, t, kicker="QUEM PAGA O AFASTAMENTO")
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

def S4(t, b):
    img = BRAND.copy(); sc = jbs(t, b, x=230, armR=60)
    bcard(sc, 700, 960, "B91", "ACIDENTÁRIO", [(True, "Não exige carência", kt(b, "carência", 2.5)), (True, "12 meses de estabilidade", kt(b, "doze", 3.8))], kt(b, "B91", 1.0), t)
    stage(img, sc)
    title(img, "O certo é *o B91*", 0.0, t, kicker="NO ACIDENTE DE TRABALHO")
    src(img, "Arts. 26, II, e 118 da Lei 8.213/91", kt(b, "carência", 2.5), t)
    return img

def S5(t, b):
    img = BRAND.copy(); sc = jbs(t, b, x=230, armR=60)
    bcard(sc, 700, 900, "B31", "COMUM", [(True, "Também paga o afastamento", kt(b, "também", 1.5)), (False, "Em regra, sem estabilidade", kt(b, "estabilidade", 3.5))], kt(b, "B31", 0.3), t, ok=False)
    btile(sc, "🔄", "VEIO B31? PEÇA A CORREÇÃO", 700, 1250, kt(b, "correção", 5.5), t, w=620, h=120)
    stage(img, sc)
    title(img, "Cuidado com *o B31*", 0.0, t, kicker="BENEFÍCIO COMUM")
    return img

HOSP = building("HOSPITAL", sign=(200, 50, 50), cross=True)
def S6(t, b):
    img = BRAND.copy(); sc = vgrad(W, H, (160, 204, 240), (226, 236, 246))
    sc.alpha_composite(vgrad(W, H - 1260, (190, 190, 186), (150, 150, 146)), (0, 1260))
    put(sc, HOSP, 720, 1300)
    put(sc, MED.render(mouth=0, blink=blink(t, 3), mood="neutro", armR=40), 560, 1440, 1.0)
    put(sc, joao(t, 0, 0, mood="neutro"), 220, 1440, 1.1)
    btile(sc, "🏥", "SUS: DE GRAÇA", 330, 620, kt(b, "SUS", 2.2), t, w=440, h=110, mark="ok")
    btile(sc, "🩺", "PLANO DA EMPRESA", 760, 620, kt(b, "plano", 3.5), t, w=460, h=110, mark="ok")
    stage(img, sc)
    title(img, "E os *remédios?*", 0.0, t, kicker="REMÉDIOS E TRATAMENTO")
    return img

def S7(t, b):
    img = BRAND.copy(); sc = jbs(t, b, x=230, armR=60)
    for k_ in range(6):   # recibos caindo
        tt_ = (t * 0.6 + k_ * 0.17) % 1
        e = emoji(["🧾", "💊", "🧾", "💉", "🧾", "💊"][k_], 70)
        put(sc, e, 480 + k_ * 95, 620 + tt_ * 700, 1.0, rot=math.sin(t * 2 + k_) * 25, alpha=0.9)
    btile(sc, "↩️", "REEMBOLSO DOS GASTOS", 700, 760, kt(b, "reembolsar", 2.0), t, w=600, h=125, mark="ok")
    btile(sc, "🩹", "TRATAMENTO NECESSÁRIO", 700, 920, kt(b, "tratamento", 4.0), t, w=600, h=125, mark="ok")
    stage(img, sc)
    title(img, "A empresa *pode pagar*", 0.0, t, kicker="SE ELA FOR RESPONSÁVEL")
    src(img, "Art. 949 do Código Civil", 1.0, t)
    return img

def S8(t, b):
    img = BRAND.copy(); sc = FAC.copy()
    put(sc, NOHELM.render(mood="triste", armL=8, armR=30, blink=blink(t), look=20), 330, 1420, 1.2)
    sparks(sc, 800, 940, t)
    for i, (e, l, k) in enumerate([("⛑️", "FALTA DE EPI", "EPI"), ("📋", "FALTA DE TREINAMENTO", "treinamento"), ("⚙️", "MÁQUINA SEM PROTEÇÃO", "máquina")]):
        btile(sc, e, l, 700, 620 + i * 145, kt(b, k, 2 + i), t, w=600, h=120, mark="x")
    stage(img, sc)
    title(img, "Quando houve *culpa*", 0.0, t, kicker="QUANDO A EMPRESA RESPONDE")
    src(img, "Art. 7º, XXVIII, da Constituição", 1.5, t)
    return img

def S9(t, b):
    img = BRAND.copy(); sc = ROAD.copy(); d = ImageDraw.Draw(sc)
    so = int(t * 700) % 260
    for x in range(-260, W + 260, 260): d.rounded_rectangle((x - so, 1380, x - so + 150, 1396), 8, fill=(250, 220, 90))
    put(sc, TRUCK, 380 + math.sin(t * 20) * 2, 1440, 0.95)
    put(sc, POLE, 900, 1300, 0.75)
    put(sc, joao(t, 0, 0, mood="neutro", armL=150, armR=150), 900, 950, 0.55)
    sparks(sc, 860, 780, t, 10)
    btile(sc, "⚠️", "MESMO SEM CULPA", 400, 640, kt(b, "mesmo", 2.0), t, w=520, h=120)
    stage(img, sc)
    title(img, "Atividade *de risco*", 0.0, t, kicker="QUANDO A EMPRESA RESPONDE")
    src(img, "STF, Tema 932 · cada caso precisa ser analisado", kt(b, "mesmo", 2.0), t)
    return img

def S10(t, b):
    img = BRAND.copy(); sc = jbs(t, b, x=230, armR=60)
    for i, (e, l, k) in enumerate([("🧾", "NOTAS E RECIBOS", "notas"), ("💊", "RECEITAS", "receitas"), ("📄", "LAUDOS E ATESTADOS", "laudos"), ("📱", "FOTOS E TESTEMUNHAS", "fotos")]):
        btile(sc, e, l, 700, 640 + i * 145, kt(b, k, 0.8 + i * 1.5), t, w=600, h=120, mark="ok")
    stage(img, sc)
    title(img, "Guarde *tudo*", 0.0, t, kicker="PARA COMPROVAR")
    return img

def S11(t, b):
    img = BRAND.copy(); sc = JBO0.copy()
    put(sc, JB.render(mouth=mouth(b, t), blink=blink(t, 2), armR=60 + math.sin(t * 3) * 6, armL=12, bob=math.sin(t * 2.4) * 3), 230, 1470, 1.1)
    p = eb((t - kt(b, "CAT", 0.6)) / 0.4)
    if p > 0:
        doc = Image.new("RGBA", (420, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(doc)
        d.rounded_rectangle((0, 0, 419, 519), 18, fill=(255, 255, 255), outline=(200, 200, 200), width=3)
        d.text((210, 80), "CAT", font=PF(800, 96), fill=TOGA, anchor="mm")
        d.text((210, 150), "Comunicação de", font=F(600, 26), fill=(90, 90, 100), anchor="mm"); d.text((210, 182), "Acidente de Trabalho", font=F(600, 26), fill=(90, 90, 100), anchor="mm")
        for k_ in range(5): d.rounded_rectangle((50, 240 + k_ * 50, 370, 256 + k_ * 50), 6, fill=(220, 222, 228))
        sc_ = 0.5 + 0.5 * p; doc = doc.resize((int(420 * sc_), int(520 * sc_)), Image.BILINEAR)
        put(sc, doc, 720, 1260, 1.0, rot=-4)
    if t > kt(b, "primeiro", 2.5): calendar(sc, 820, 600, "1º DIA ÚTIL")
    stage(img, sc)
    title(img, "Confira *a CAT*", 0.0, t, kicker="PRAZO DA EMPRESA")
    src(img, "Art. 22 da Lei 8.213/91", kt(b, "primeiro", 2.5), t)
    return img

def S12(t, b):
    img = BRAND.copy(); sc = JBO.copy()
    put(sc, JB.render(mouth=mouth(b, t), blink=blink(t, 2), armR=150 + math.sin(t * 9) * 18, armL=12, bob=math.sin(t * 2.4) * 3), W / 2 + 100, 1470, 1.1)
    stage(img, sc)
    title(img, "Sua saúde *vem primeiro.*", 0.0, t, kicker="FICOU COM DÚVIDA?")
    tw = kt(b, "whatsapp", 2.5); p = eb((t - tw) / 0.35)
    if p > 0:
        pul = 1 + 0.03 * math.sin(t * 7)
        lay = Image.new("RGBA", (800, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rounded_rectangle((0, 0, 799, 129), 65, fill=WGREEN); e = emoji("💬", 60); lay.alpha_composite(e, (60, 35))
        d.text((430, 65), "Fale com o escritório", font=F(800, 44), fill=WHITE, anchor="mm")
        s_ = (0.5 + 0.5 * p) * pul; lay = lay.resize((int(800 * s_), int(130 * s_)), Image.BILINEAR)
        img.alpha_composite(lay, (int(W / 2 - lay.width / 2), int(1540 - lay.height / 2)))
    p2 = eo((t - kt(b, "link", 3.5)) / 0.4)
    if p2 > 0:
        lay = Image.new("RGBA", (W, 60), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((W / 2, 30), "Link no perfil · atendimento em todo o Brasil", font=F(600, 30), fill=WHITE, anchor="mm")
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * p2))); img.alpha_composite(lay, (0, 1650))
    return img

SCENES = [S0, S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]
TAIL = [0.3, 0.4, 0.3, 0.3, 0.35, 0.35, 0.3, 0.3, 0.35, 0.35, 0.3, 0.35, 2.2]

def build(preview=False):
    t_acc = 0
    for i, b in enumerate(B):
        b["_ch"] = chunks(b["words"]); b["T"] = OFF + b["dur"] + TAIL[i]; b["start"] = t_acc; t_acc += b["T"]
    def frame(i, t):
        b = B[i]; img = SCENES[i](t, b)
        if i != len(B) - 1: captions2(img, b, t)
        if i > 0 and t < 0.14:
            z = 1 + 0.05 * (1 - eo(t / 0.14)); sw, sh = int(W * z), int(H * z)
            img = img.resize((sw, sh), Image.BILINEAR).crop(((sw - W) // 2, (sh - H) // 2, (sw - W) // 2 + W, (sh - H) // 2 + H))
        return img.convert("RGB")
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
    pr.stdin.close(); pr.wait()
    ev = []
    def at(i, key, kind, d=0.3): ev.append((kind, B[i]["start"] + kt(B[i], key, d)))
    for i in range(1, len(B)): ev.append(("whoosh", B[i]["start"]))
    for k in ("salário", "remédios", "tratamento"): at(0, k, "pop")
    ev.append(("crash", B[1]["start"] + kt(B[1], "queda", 0.2) + 1.1)); ev.append(("crash", B[1]["start"] + kt(B[1], "mão", 1.6) + 0.6))
    ev.append(("thump", B[1]["start"] + kt(B[1], "escorregão", 3.2) + 0.8)); ev.append(("thump", B[1]["start"] + kt(B[1], "coluna", 5) + 0.5))
    at(2, "integral", "pop"); at(3, "décimo", "pop"); at(4, "B91", "pop"); at(4, "carência", "ding"); at(4, "doze", "ding")
    at(5, "B31", "pop"); at(5, "estabilidade", "thump"); at(5, "correção", "pop"); at(6, "SUS", "ding"); at(6, "plano", "ding")
    at(7, "reembolsar", "ding"); at(7, "tratamento", "ding")
    for k in ("EPI", "treinamento", "máquina"): at(8, k, "thump")
    at(9, "mesmo", "pop")
    for k in ("notas", "receitas", "laudos", "fotos"): at(10, k, "ding")
    at(11, "CAT", "pop"); at(11, "primeiro", "pop"); at(12, "whatsapp", "pop", 2.5)
    json.dump({"beats": [{"file": b["file"], "start": b["start"], "T": b["T"]} for b in B], "events": ev, "total": t_acc, "off": OFF}, open("out/timeline.json", "w"))
    print("total", t_acc)

if __name__ == "__main__":
    build(preview="--preview" in sys.argv)
