"""EP04 'A empresa não quis fazer a CAT' no padrão cinema (02/01/2027). Rodar na pasta do episódio (voz.wav, beats.json). --folha = quadros de conferência; --capa."""
import sys, json, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cinema import *
import soundfile as sf
B = json.load(open("beats.json")); a, sr = sf.read("voz.wav", dtype="float32"); a = a if a.ndim == 1 else a.mean(1)
VOZ = len(a) / sr; FIM = 2.3; END = VOZ + FIM; h = sr // FPS
E_ = np.array([np.sqrt((a[i * h:(i + 1) * h] ** 2).mean()) for i in range(len(a) // h)]); E_ = np.clip((np.convolve(E_ / np.percentile(E_, 95), [.25, .5, .25], "same") - .12) * 1.25, 0, 1)
mo = lambda t: float(E_[int(t * FPS)]) if 0 <= int(t * FPS) < len(E_) else 0.
bl = lambda t, s=0: 1 if (t + s) % 2.9 < .11 else 0
br = lambda t: math.sin(t * 2.3) * 3
def chuva(c, t):
    r = np.random.default_rng(1)
    for i in range(120):
        x, y, v = r.uniform(-60, 1140), r.uniform(0, 1920), r.uniform(1500, 2300); Y = (y + t * v) % 2000 - 60; X = x - (Y * .06); c.move_to(X, Y); c.line_to(X - 3, Y + 46); stroke(c, (190, 210, 240), 2.2, .28)
def papel(c, x, y, w=520, h_=680, tit="", rot=0, linhas=8):
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); rr(c, -w / 2 + 12, -h_ / 2 + 20, w, h_, 14); fill(c, (4, 6, 14), .45); rr(c, -w / 2, -h_ / 2, w, h_, 12); fill(c, lin(-w / 2, -h_ / 2, w / 2, h_ / 2, [(0, (255, 253, 246)), (1, (222, 214, 200))]))
    if tit: ctext(c, tit, 0, -h_ / 2 + 88, 52, (150, 30, 34), 800)
    for i in range(linhas): rr(c, -w / 2 + 56, -h_ / 2 + 160 + i * 42, (w - 112) * (1 if i % 3 != 2 else .62), 9, 4); fill(c, (150, 154, 168), .75)
    c.restore()
def caneta(c, x, y, rot, s=1):
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(s, s); poly(c, [(0, 0), (-13, -40), (13, -40)]); fill(c, GOLD); rr(c, -16, -290, 32, 254, 12); vol(c, (30, 44, 84), -16, -290, 32, 254); c.rectangle(-16, -92, 32, 12); fill(c, GOLD); c.restore()
def mesa(c, y, col=(96, 62, 44)): c.rectangle(-60, y, 1200, 26); fill(c, lt(col, .16)); c.rectangle(-60, y + 26, 1200, 900); fill(c, lin(0, y, 0, y + 500, [(0, col), (1, lt(col, -.6))]))
def carta(c, y, tit, sub, col, flip=1.):
    c.save(); c.translate(540, y); c.scale(max(.03, abs(flip)), 1); rr(c, -290 + 10, -200 + 18, 580, 400, 34); fill(c, (4, 6, 14), .5); rr(c, -290, -200, 580, 400, 34); fill(c, lin(-290, -200, 290, 200, [(0, lt(col, .16)), (1, lt(col, -.35))])); rr(c, -274, -184, 548, 368, 26); stroke(c, GOLD, 4); ctext(c, tit, 0, -36, 190, WHITE, 800); ctext(c, sub, 0, 112, 36, GOLD, 700); c.restore()
def fone(c, x, y, s=1, rot=0):
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(s, s); rr(c, -240, -440, 500, 920, 60); fill(c, (4, 6, 14), .5); rr(c, -250, -460, 500, 920, 60); vol(c, (30, 32, 42), -250, -460, 500, 920); rr(c, -228, -438, 456, 876, 44); fill(c, lin(0, -438, 0, 438, [(0, (232, 224, 212)), (1, (214, 206, 194))])); rr(c, -228, -438, 456, 110, 44); fill(c, (14, 96, 76)); c.rectangle(-228, -380, 456, 52); fill(c, (14, 96, 76))
def balao(c, y, txt, meu, k, w=360):
    if k <= 0: return
    x = 208 - w if meu else -208; c.save(); c.translate(x + w / 2, y + 45); c.scale(k, k); rr(c, -w / 2, -45, w, 90, 24); fill(c, (214, 248, 198) if meu else (255, 255, 255)); ctext(c, txt, 0, 0, min(33, (w - 44) / font(700, 100).getlength(txt) * 100), (24, 32, 40), 700); c.restore()
def carimbo(c, x, y, txt, col, k, rot=-14, sz=84):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(1 + 1.2 * (1 - k), 1 + 1.2 * (1 - k)); w = font(800, sz).getlength(txt) / 2 + 34; rr(c, -w, -sz * .72, 2 * w, sz * 1.44, 14); fill(c, (255, 255, 255), .86 * cl(k)); rr(c, -w, -sz * .72, 2 * w, sz * 1.44, 14); stroke(c, col, 10, cl(k)); ctext(c, txt, 0, 2, sz, col, 800, False, cl(k)); c.restore()
def lagrima(c, x, y, t):
    k = (t * .8) % 1; c.move_to(x, y + k * 60 - 14); c.curve_to(x + 12, y + k * 60 + 4, x + 9, y + k * 60 + 15, x, y + k * 60 + 15); c.curve_to(x - 9, y + k * 60 + 15, x - 12, y + k * 60 + 4, x, y + k * 60 - 14); fill(c, (170, 220, 255), .95 * (1 - k * .5))
def placa(c, x, y, s=1):
    c.save(); c.translate(x, y); c.scale(s, s); poly(c, [(-70, 0), (-34, -230), (34, -230), (70, 0)]); vol(c, (246, 196, 40), -70, -230, 140, 230); poly(c, [(0, -196), (34, -132), (-34, -132)]); fill(c, (30, 30, 36)); ctext(c, "!", 0, -152, 44, (246, 196, 40)); ctext(c, "PISO", 0, -96, 32, (30, 30, 36)); ctext(c, "MOLHADO", 0, -58, 22, (30, 30, 36)); c.restore()
def poca(c, x, y): ell(c, x, y, 300, 44); c.set_source(rad(x, y, 300, [(0, (190, 220, 246), .75), (.7, (130, 176, 220), .55), (1, (130, 176, 220), .1)])); c.fill(); ell(c, x - 70, y - 10, 90, 9); fill(c, WHITE, .6)
def check(c, x, y, k, s=1, col=GREEN):
    if k > 0: c.save(); c.translate(x, y); c.scale(k * s, k * s); ell(c, 0, 0, 46, 46); fill(c, col); c.move_to(-20, 2); c.line_to(-5, 17); c.line_to(22, -15); stroke(c, WHITE, 11); c.restore()
# ----- planos -----
def p_hook(c, t, p): person(c, "maria", 540, 1390, 1.35, "dor" if t < .55 else "triste", sling=True, sweat=1, blink=bl(t, 1), bob=br(t), tilt=-3, look=(0, .2)); lagrima(c, 490, 860, t)
def p_hook2(c, t, p): person(c, "rh", 540, 1400, 1.38, "bravo", bob=br(t), look=(.8 * math.sin((t - 1.4) * 9), 0), aL=(20, 40), aR=(34, 128 + 16 * math.sin(t * 12))); mesa(c, 1300)
def p_neg(c, t, p): papel(c, 540, 880, 600, 760, "CAT", 2 * math.sin(t)); ctext(c, "COMUNICAÇÃO DE ACIDENTE DE TRABALHO", 540, 632, 22, (70, 76, 92), 700); carimbo(c, 540, 960, "NEGADA", RED, eo((t - 2.62) / .16))
def p_carlos(c, t, p): person(c, "carlos", 540, 1390, 1.3, "feliz", blink=bl(t), bob=br(t), aL=(14, 10), aR=(40 * eo((t - 3.8) / .3) + 10, 120 + 16 * math.sin(t * 11)))
def p_dupla(c, t, p): person(c, "carlos", 330, 1390, 1.0, "feliz", blink=bl(t), bob=br(t), look=(.6, 0)); person(c, "maria", 750, 1390, 1.0, "feliz", blink=bl(t, 1), bob=br(t + 1), look=(-.6, 0))
def p_piso(c, t, p):
    placa(c, 850, 1330, .9); poca(c, 520, 1412); q = cl((t - 6.80) / .34) ** 1.6
    if q <= 0: person(c, "maria", 540 - 120 * (6.8 - t), 1400, 1.05, "neutro", walk=t * 11, bob=-abs(math.sin(t * 11)) * 7)
    else: c.save(); c.translate(540 + 300 * q, 1400 - 130 * math.sin(math.pi * q) * .8); c.rotate(math.radians(-80 * q)); person(c, "maria", 0, 0, 1.05, "susto" if q < 1 else "dor", shadow=False, aL=(80, 20), aR=(90, 20)); c.restore()
    for i in range(12): A = math.pi + i * .285; d = 120 + 300 * eo((t - 7.12) / .4); c.move_to(420 + d * math.cos(A), 1400 + d * .8 * math.sin(A)); c.line_to(420 + (d + 36) * math.cos(A), 1400 + (d + 36) * .8 * math.sin(A)); stroke(c, (190, 226, 255), 9, cl(1 - (t - 7.12) / .5) if t > 7.12 else 0)
def p_punho(c, t, p): person(c, "maria", 540, 1390, 1.35, "dor", sling=True, sweat=2, bob=br(t) * 1.5, tilt=-4)
def p_pede(c, t, p):
    person(c, "rh", 770, 1290, .98, "neutro" if t < 10.2 else "firme", blink=bl(t), bob=br(t), look=(-.8, .1)); mesa(c, 1240); person(c, "maria", 300, 1470, 1.12, "triste", sling=True, look=(.8, -.1), blink=bl(t, 1), bob=br(t)); q = eo((t - 9.6) / .4)
    if q > 0: c.save(); c.translate(560, 1190 - 60 * q); c.scale(.42 * q, .42 * q); papel(c, 0, 0, 460, 560, "CAT", 5, 6); c.restore()
def p_rh(c, t, p): person(c, "rh", 540, 1400, 1.38, "firme", mouth=mo(t), blink=bl(t, .4), bob=br(t), look=(.3 * math.sin(t * 3), 0), aL=(26, 40), aR=(26, 40)); mesa(c, 1300)
def p_rh2(c, t, p): person(c, "rh", 540, 1400, 1.38, "bravo", mouth=mo(t), bob=br(t), aL=(20, 40), aR=(66 + 6 * math.sin(t * 14), 70)); mesa(c, 1300)
def p_sai(c, t, p): person(c, "maria", 540, 1330 + 90 * p, .80 + .26 * p, "triste", sling=True, walk=t * 7, bob=-abs(math.sin(t * 7)) * 6, look=(0, .7)); chuva(c, t)
def p_culpa(c, t, p): person(c, "maria", 540, 1390, 1.35, "triste", sling=True, look=(0, .6), blink=bl(t), bob=br(t), tilt=-4); lagrima(c, 490, 870, t)
def p_jb(c, t, p): q = eo((t - 16.5) / .35); person(c, "jackson", 540, 1400 + 60 * (1 - q), 1.32, "firme", mouth=mo(t), blink=bl(t, .5), bob=br(t), aL=(16, 30), aR=(30, 128 + 14 * math.sin(t * 9)))
def p_lei(c, t, p):
    c.save(); c.translate(540, 860); c.rotate(math.radians(-2 + 2 * p)); rr(c, -236, -300, 500, 640, 20); fill(c, (4, 6, 14), .5); rr(c, -250, -320, 500, 640, 18); vol(c, (118, 26, 34), -250, -320, 500, 640); c.rectangle(-250, -320, 44, 640); fill(c, (70, 14, 22)); rr(c, -186, -296, 412, 592, 10); stroke(c, GOLD, 4); ctext(c, "LEI", 20, -130, 130, GOLD, 800, True); ctext(c, "8.213/91", 20, 10, 74, WHITE, 800); ctext(c, "ART. 22", 20, 120, 56, GOLD, 700); c.restore()
def p_dia(c, t, p):
    rr(c, 230, 560, 620, 600, 30); vol(c, (250, 246, 238), 230, 560, 620, 600); rr(c, 230, 560, 620, 130, 30); fill(c, (30, 44, 84)); ctext(c, "PRAZO DA EMPRESA", 540, 625, 50, WHITE)
    for i, (a_, b_, col) in enumerate((("HOJE", "ACIDENTE", RED), ("DIA ÚTIL", "SEGUINTE", GREEN))):
        X = 390 + i * 300; k = eb((t - 20.1 - i * .75) / .28)
        if k > 0: c.save(); c.translate(X, 900); c.scale(k, k); rr(c, -128, -150, 256, 330, 24); fill(c, col, .14); rr(c, -128, -150, 256, 330, 24); stroke(c, col, 7); ctext(c, a_, 0, -92, 42, (40, 46, 62)); ctext(c, b_, 0, -44, 34, (90, 96, 112), 700); c.restore()
    k = eb((t - 20.35) / .25)
    if k > 0: c.save(); c.translate(390, 980); c.scale(k, k); c.move_to(-36, -36); c.line_to(36, 36); c.move_to(36, -36); c.line_to(-36, 36); stroke(c, RED, 18); c.restore()
    k = eb((t - 21.2) / .28)
    if k > 0: ctext(c, "CAT", 690, 940, 62, GREEN, 800, False, cl(k)); check(c, 690, 1024, k, .9)
def p_naofez(c, t, p): person(c, "rh", 540, 1400, 1.38, "neutro", bob=br(t), look=(.9, -.4), blink=bl(t), aL=(50, 90), aR=(50, 90)); mesa(c, 1300)
def p_voce(c, t, p): person(c, "maria", 540, 1390, 1.32, "feliz", sling=True, blink=bl(t, .7), bob=br(t), aL=(150, 20)); check(c, 800, 640, eb((t - 23.9) / .3), 1.4)
def p_med(c, t, p): person(c, "medico", 540, 1390, 1.32, "feliz", blink=bl(t), bob=br(t), aL=(16, 20), aR=(44, 110)); check(c, 800, 640, eb((t - 25.1) / .3), 1.4)
def p_sind(c, t, p): person(c, "sindicato", 540, 1390, 1.32, "feliz", blink=bl(t), bob=br(t), aL=(16, 20), aR=(44, 110)); check(c, 800, 640, eb((t - 26.0) / .3), 1.4)
def tela(c, ok):
    ctext(c, "Registrar CAT", 0, -372, 42, WHITE, 700)
    for i, l in enumerate(("Quem se machucou", "Quando e onde", "O que aconteceu")): Y = -262 + i * 122; ctext(c, l, 0, Y, 27, (92, 98, 112), 700); rr(c, -190, Y + 22, 380, 56, 12); fill(c, WHITE); rr(c, -172, Y + 44, 250 - i * 40, 12, 6); fill(c, (150, 156, 170))
    rr(c, -190, 130, 380, 90, 45); fill(c, GREEN); ctext(c, "ENVIAR", 0, 175, 40, WHITE); ctext(c, "GRÁTIS", 0, 270, 44, (22, 110, 72))
    if ok > 0: rr(c, -228, -326, 456, 764, 30); fill(c, (232, 248, 238), cl(ok)); check(c, 0, -60, ok, 2.4); ctext(c, "CAT registrada!", 0, 110, 48, (22, 100, 66), 800, False, cl(ok))
def p_net(c, t, p):
    fone(c, 540, 850, .95, 0); tela(c, 0); k = eo((t - 27.3) / .5); ell(c, 120 - 60 * k, 330 - 140 * k, 30, 30); fill(c, (20, 30, 50), .35); c.restore()
def p_hoje(c, t, p): person(c, "carlos", 540, 1390, 1.32, "susto" if t > 29.0 else "triste", look=(0, -.2), blink=bl(t, .8), bob=br(t), aL=(20, 30), aR=(40, 120)); [ctext(c, "?", X, Y + 10 * math.sin(t * 3 + i), 130, GOLD, 800, False, eb((t - 28.6 - i * .25) / .3) if t > 28.6 + i * .25 else 0) for i, (X, Y) in enumerate(((230, 640), (850, 600), (800, 820)))]
def p_nperde(c, t, p): person(c, "jackson", 540, 1400, 1.32, "neutro", mouth=mo(t), blink=bl(t), bob=br(t), aL=(40, 76 + 8 * math.sin(t * 4)), aR=(40, 76 + 8 * math.sin(t * 4 + 1)))
def p_provas(c, t, p):
    for i, (n_, t0, col) in enumerate((("EXAME", 32.5, (40, 110, 170)), ("FOTO", 33.28, (150, 84, 30)), ("MENSAGEM", 33.86, (22, 120, 84)), ("TESTEMUNHA", 34.6, (120, 40, 90)))):
        k = eb((t - t0) / .28); X, Y = 366 + (i % 2) * 348, 640 + (i // 2) * 350
        rr(c, X - 160, Y - 160, 320, 320, 34); fill(c, (30, 42, 70), .8)
        if k <= 0: continue
        c.save(); c.translate(X, Y); c.scale(k, k); rr(c, -160, -160, 320, 320, 34); fill(c, lin(-160, -160, 160, 160, [(0, lt(col, .22)), (1, lt(col, -.3))])); rr(c, -160, -160, 320, 320, 34); stroke(c, GOLD, 5)
        if i == 0: rr(c, -58, -122, 116, 150, 10); fill(c, WHITE); [(rr(c, -40, -98 + j * 24, 80 - 24 * (j % 2), 8, 4), fill(c, (150, 160, 176))) for j in range(3)]; c.move_to(-42, 0); [c.line_to(a, b) for a, b in ((-18, 0), (-6, -24), (8, 14), (18, 0), (42, 0))]; stroke(c, RED, 6)
        if i == 1: rr(c, -84, -92, 168, 116, 18); fill(c, WHITE); rr(c, -30, -112, 60, 30, 8); fill(c, WHITE); ell(c, 0, -34, 42, 42); fill(c, (40, 48, 66)); ell(c, 0, -34, 25, 25); fill(c, (130, 180, 226))
        if i == 2: rr(c, -90, -112, 180, 116, 28); fill(c, WHITE); poly(c, [(-54, -4), (-10, -4), (-60, 34)]); fill(c, WHITE); [(ell(c, -42 + j * 42, -54, 11, 11), fill(c, col)) for j in range(3)]
        if i == 3: [(ell(c, sx, -72, 32, 32), fill(c, WHITE), rr(c, sx - 48, -34, 96, 70, 34), fill(c, WHITE)) for sx in (-52, 52)]
        ctext(c, n_, 0, 98, 38 if len(n_) > 8 else 44, WHITE); c.restore()
def p_porque(c, t, p): person(c, "maria", 540, 1390, 1.32, "neutro", sling=True, look=(.7 * math.sin(t * 2.6), -.2), blink=bl(t), bob=br(t))
def p_rec(c, t, p): papel(c, 540, 880, 600, 760, "CAT", 0); ctext(c, "COMUNICAÇÃO DE ACIDENTE DE TRABALHO", 540, 632, 22, (70, 76, 92), 700); carimbo(c, 540, 960, "RECONHECIDO", GREEN, eo((t - 37.95) / .16), sz=62)
MES = ["JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]
def p_12(c, t, p):
    for i, m in enumerate(MES):
        X, Y = 540 + (i % 3 - 1) * 236, 560 + (i // 3) * 172; q = eb((t - 38.75 - i * .11) / .22); on = q > 0; rr(c, X - 104, Y - 70, 208, 140, 22); fill(c, (30, 42, 70))
        if on: c.save(); c.translate(X, Y); c.scale(q, q); rr(c, -104, -70, 208, 140, 22); c.set_source(lin(0, -70, 0, 70, [(0, (255, 214, 120)), (1, (206, 146, 50))])); c.fill(); c.restore()
        ctext(c, m, X, Y, 50, (18, 24, 42) if on else (110, 122, 150))
def p_cracha(c, t, p):
    c.save(); c.translate(540, 330); c.rotate(math.radians(9 * math.exp(-(t - 40.62) * 1.6) * math.cos((t - 40.62) * 7))); c.move_to(-90, -400); c.line_to(0, 190); c.line_to(90, -400); stroke(c, (206, 46, 46), 20); rr(c, -176, 216, 372, 540, 30); fill(c, (4, 6, 14), .5); rr(c, -186, 200, 372, 540, 30); vol(c, (250, 248, 242), -186, 200, 372, 540); rr(c, -186, 200, 372, 92, 30); fill(c, (30, 122, 110)); rr(c, -44, 216, 88, 18, 9); fill(c, (20, 30, 50))
    c.save(); rr(c, -112, 318, 224, 224, 20); c.clip(); c.rectangle(-112, 318, 224, 224); fill(c, (196, 214, 236)); person(c, "maria", 0, 820, .78, "feliz", shadow=False); c.restore(); ctext(c, "MARIA", 0, 600, 58, (20, 30, 50)); ctext(c, "EMPREGO PROTEGIDO", 0, 668, 27, GREEN); c.restore()
def p_noite(c, t, p):
    person(c, "maria", 540, 1390, 1.3, "feliz", sling=True, look=(-.6, .5), blink=bl(t), bob=br(t), aL=(30, 96)); glow(c, 330, 1010, 260, (170, 210, 255), .5); c.save(); c.translate(322, 960); c.rotate(math.radians(-10)); rr(c, -56, -96, 112, 192, 18); vol(c, (30, 32, 42), -56, -96, 112, 192); rr(c, -46, -84, 92, 168, 10); fill(c, (214, 232, 250)); c.restore()
def p_feita(c, t, p): fone(c, 540, 850, .95, 0); tela(c, eb((t - 43.95) / .3)); c.restore()
def p_manda(c, t, p):
    fone(c, 540, 850, .95, 0); ctext(c, "Colegas do trabalho", 0, -374, 36, WHITE, 700); q = eb((t - 45.3) / .3)
    if q > 0: c.save(); c.translate(48, -140); c.scale(q, q); rr(c, -160, -150, 320, 330, 24); fill(c, (214, 248, 198)); rr(c, -144, -134, 288, 250, 16); fill(c, (20, 28, 50)); c.save(); rr(c, -144, -134, 288, 250, 16); c.clip(); person(c, "maria", 0, 180, .5, "triste", sling=True, shadow=False); c.restore(); ell(c, 0, -10, 44, 44); fill(c, WHITE, .9); poly(c, [(-13, -34), (-13, 14), (26, -10)]); fill(c, (20, 28, 50)); ctext(c, "Olha isso!", 0, 146, 34, (24, 32, 40), 700); c.restore()
    balao(c, 120, "Foi igual comigo!", False, eb((t - 46.1) / .3), 350); c.restore()
def p_nao(c, t, p): person(c, "carlos", 540, 1390, 1.32, "triste", sling=True, bob=br(t), look=(0, .2), blink=bl(t)); balao2(c, t)
def balao2(c, t):
    k = eb((t - 46.95) / .25)
    if k > 0: c.save(); c.translate(770, 610); c.scale(k, k); rr(c, -130, -80, 260, 150, 40); fill(c, RED); poly(c, [(-70, 60), (-10, 60), (-90, 120)]); fill(c, RED); ctext(c, "NÃO", 0, -6, 92, WHITE); c.restore()
def p_jb2(c, t, p): person(c, "jackson", 540, 1400, 1.32, "neutro", mouth=mo(t), blink=bl(t, .9), bob=br(t), aL=(18, 36), aR=(44, 80 + 10 * math.sin(t * 4)))
def p_zap(c, t, p):
    fone(c, 540, 850, .95, 0); ctext(c, "Jackson Bueno Advogados", 0, -374, 30, WHITE, 700); balao(c, -250, "A empresa não fez a minha CAT", True, eb((t - 49.45) / .3), 410); balao(c, -130, "Me conta o que aconteceu", False, eb((t - 50.1) / .3), 390); balao(c, -10, "Vamos analisar o seu caso", False, eb((t - 50.75) / .3), 380); c.restore()
def p_fim(c, t, p):
    a_ = eo((t - VOZ) / .5); ell(c, 540, 640, 116, 116); stroke(c, GOLD, 6, a_); ctext(c, "JB", 540, 636, 108, GOLD, 700, True, a_); ctext(c, "Jackson Bueno Advogados", 540, 850, 58, WHITE, 800, True, a_); ctext(c, "Acidente de trabalho · BH/MG e todo o Brasil", 540, 930, 34, (206, 212, 226), 600, False, a_); ctext(c, "jacksonbueno.adv.br", 540, 1310, 44, GOLD, 800, False, a_); ctext(c, "PRÓXIMO VÍDEO: QUARTA, 12H", 540, 1040, 40, WHITE, 800, False, a_); rr(c, 200, 1120, 680, 110, 55); fill(c, GREEN, a_); ctext(c, "WhatsApp (31) 99979-2020", 540, 1175, 42, WHITE, 800, False, a_)
X = dict; Q = (540, 900, 1.35); R = (540, 880, 1.52)
P = [(0, fabrica, p_hook, (540, 880, 1.45), (540, 860, 1.65), X(blur=9)), (1.38, rh_sala, p_hook2, (540, 880, 1.2), (540, 870, 1.32), X(blur=6)), (2.40, palco, p_neg, (540, 940, 1.05), (540, 930, 1.2), X(ft=2.72, flash=.6, shake=1)),
 (3.66, fabrica, p_carlos, (540, 940, 1.15), (540, 930, 1.25), X(blur=6)), (4.80, fabrica, p_dupla, (540, 1000, 1.05), (540, 990, 1.18), X(blur=3)), (6.10, fabrica, p_piso, (540, 1060, 1.0), (540, 1130, 1.14), X(ft=7.12, flash=.7, shake=1)), (7.54, fabrica, p_punho, Q, R, X(blur=9)),
 (8.60, rh_sala, p_pede, (540, 1000, 1.0), (540, 990, 1.12), X(blur=3)), (10.98, rh_sala, p_rh, (540, 900, 1.25), (540, 890, 1.36), X(blur=7)), (12.45, rh_sala, p_rh2, (540, 860, 1.5), (540, 850, 1.62), X(blur=9, shake=1)), (13.95, empresa, p_sai, (540, 960, 1.0), (540, 990, 1.12), {}), (14.98, casa_noite, p_culpa, Q, R, X(blur=9)),
 (16.45, escritorio, p_jb, (540, 975, 1.06), (540, 965, 1.20), X(blur=3)), (18.50, palco, p_lei, (540, 900, 1.12), (540, 890, 1.24), {}), (20.00, palco, p_dia, (540, 960, 1.0), (540, 930, 1.10), {}), (22.35, rh_sala, p_naofez, (540, 900, 1.25), (540, 890, 1.36), X(blur=7)), (23.28, casa, p_voce, (540, 930, 1.08), (540, 920, 1.18), X(blur=7)),
 (24.70, rh_sala, p_med, (540, 930, 1.08), (540, 920, 1.18), X(blur=9)), (25.72, empresa_dia, p_sind, (540, 930, 1.08), (540, 920, 1.18), X(blur=7)), (26.72, casa_noite, p_net, (540, 940, 1.0), (540, 910, 1.12), X(blur=12)), (28.30, casa, p_hoje, (540, 930, 1.08), (540, 910, 1.22), X(blur=9)), (30.30, escritorio, p_nperde, (540, 925, 1.40), (540, 920, 1.54), X(blur=8)),
 (31.75, palco, p_provas, (540, 880, .98), (540, 880, 1.06), {}), (35.62, casa, p_porque, Q, R, X(blur=9)), (37.18, palco, p_rec, (540, 920, 1.08), (540, 920, 1.2), X(ft=38.05, flash=.5, shake=1)), (38.62, palco, p_12, (540, 960, 1.0), (540, 940, 1.06), {}), (40.62, palco, p_cracha, (540, 940, 1.0), (540, 900, 1.08), {}),
 (42.62, casa_noite, p_noite, (540, 930, 1.12), (540, 920, 1.24), X(blur=5)), (43.80, casa_noite, p_feita, (540, 940, 1.05), (540, 910, 1.16), X(blur=12)), (45.00, fabrica, p_manda, (540, 940, 1.0), (540, 910, 1.10), X(blur=12)), (46.70, rh_sala, p_nao, (540, 920, 1.12), (540, 910, 1.24), X(blur=9)), (47.80, escritorio, p_jb2, (540, 925, 1.30), (540, 920, 1.42), X(blur=8)), (49.22, escritorio, p_zap, (540, 940, 1.0), (540, 910, 1.08), X(blur=12)), (VOZ, palco, p_fim, (540, 960, 1.0), (540, 950, 1.05), {})]
HI = "maria punho cat distracao culpa empresa lei util voce medico sindicato graca direito exame foto mensagem testemunha doze meses reconhecido noite manda nao whatsapp perfil molhado carlos".split()
Y0 = 1390; T = []
T.append((0, 3.66, ["A EMPRESA", "NÃO QUIS", "FAZER A CAT?"], 104, Y0 - 20, ["CAT"]))
SEM = [(32.5, 35.6)]   # a própria cena já escreve as palavras
BL = """Lembra do Carlos?|Ela trabalha|com ele.|Escorregou|no piso molhado.|Quebrou o punho.|Foi no RH,|pediu a CAT...|e ouviu:|Aqui a gente|não faz isso.|Foi distração sua.|Ela voltou pra casa|achando que|a culpa era dela.|Só que não é|a empresa que decide.|Pela lei,|a empresa tem que|fazer a CAT|até o dia útil|seguinte.|Não fez?|Você mesmo|pode fazer.|Ou o seu médico.|Ou o sindicato.|É de graça,|pela internet.|E se ninguém fez|até hoje...|você não perdeu|o seu direito.|Dá pra provar|com exame,|foto,|mensagem|e testemunha.|Por que isso|importa tanto?|Porque o acidente|reconhecido|pode garantir|doze meses|de emprego,|depois da alta|do INSS.|A Maria fez a dela.|Naquela mesma|noite.|Manda esse vídeo|pra quem|se machucou...|e ouviu um não.|E se aconteceu|com você,|conta o seu caso|no WhatsApp.|O link|tá no perfil.""".split("|")
t0 = 0; PAL = []
for b in B: PAL += [(w, t0 + s, t0 + e) for w, s, e in b["words"]]; t0 += b["dur"]
PAL = PAL[len(B[0]["words"]):]; CH_ = []; k = 0
for x in BL: m = len(x.split()); assert [norm(w[0]) for w in PAL[k:k + m]] == [norm(w) for w in x.split()], x; CH_.append(PAL[k:k + m]); k += m
for j, ck in enumerate(CH_):
    s = ck[0][1] - .04; e = min(CH_[j + 1][0][1] - .04 if j + 1 < len(CH_) else 99, ck[-1][2] + .5)
    if any(x <= s < y for x, y in SEM): continue
    tx = " ".join(x[0] for x in ck).upper().rstrip(".,:"); ws = tx.split(); ls = [tx]
    if len(tx) > 14 and len(ws) > 1: k = min(range(1, len(ws)), key=lambda k: abs(len(" ".join(ws[:k])) - len(" ".join(ws[k:])))); ls = [" ".join(ws[:k]), " ".join(ws[k:])]
    T.append((s, e, ls, 92, Y0, [w for w in ws if norm(w) in HI]))
def quadro(n):
    t = n / FPS; k = [i for i, q in enumerate(P) if q[0] <= t + 1e-6][-1]; s, st, dr, c0, c1, o = P[k]; e = P[k + 1][0] if k + 1 < len(P) else END; p = cl((t - s) / (e - s)); q = 1 - (1 - p) ** 1.7
    d = t - o.get("ft", s); hit = d >= 0; punch = .07 * (1 - eo((t - s) / .28)) if k else 0
    cam = [c0[i] + (c1[i] - c0[i]) * q for i in range(3)]; cam[2] += punch
    f = frame(st, dr, t, p, cam, o.get("blur", 0), (22 * math.exp(-d * 9) if hit and o.get("shake") else 0), (.75 * o.get("flash", 0) * (1 - d / .13) if 0 <= d < .13 else 0), n)
    for a_, b_, ls, sz, y, hi in T:
        if a_ <= t < b_: g = 1 if a_ == 0 else eb((t - a_) / .16); paste(f, text(ls, sz, y, hi=hi), a=cl(.35 + g), sc=1 if g >= .999 else .86 + .14 * g)
    if t < VOZ and t > 3.7: paste(f, text(["jacksonbueno.adv.br"], 34, 1570, (226, 230, 240), w=600), .85)
    return f
if __name__ == "__main__":
    if "--capa" in sys.argv:
        def capa(l1, l2, tag, y0=0):
            g = frame(fabrica, p_hook, .7, .5, (540, 760, 1.32), 7, n=0); g = cv2.multiply(g, cv2.merge([np.clip(((yy - 330) / 420) * 190 + 65, 65, 255).astype(np.uint8)] * 3), scale=1 / 255); im = Image.fromarray(g[..., ::-1]); d = ImageDraw.Draw(im); f = font(800, 30); w = f.getlength(tag); d.rounded_rectangle((540 - w / 2 - 34, 268, 540 + w / 2 + 34, 324), 28, outline=GOLD, width=3); d.text((540, 296), tag, font=f, fill=GOLD, anchor="mm")
            z = 150
            while font(800, z).getlength(l1) > 840: z -= 2
            d.text((540, 432), l1, font=font(800, z), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=(4, 6, 14)); z2 = 150
            while font(800, z2).getlength(l2) > 720: z2 -= 2
            w = font(800, z2).getlength(l2); d.rounded_rectangle((540 - w / 2 - 44, 510, 540 + w / 2 + 44, 510 + z2 * 1.22), 30, fill=(255, 196, 30)); d.text((540, 510 + z2 * .6), l2, font=font(800, z2), fill=(10, 16, 30), anchor="mm"); d.text((540, 1640), "jacksonbueno.adv.br", font=font(800, 42), fill=GOLD, anchor="mm", stroke_width=9, stroke_fill=(10, 14, 26)); return im
        capa("A EMPRESA NÃO", "FEZ A CAT?", "CASOS DO DR. JACKSON · EP. 04").save("capa.jpg", quality=94); capa("A EMPRESA NÃO", "FEZ A CAT?", "NOVO VÍDEO NO PERFIL").save("story.jpg", quality=94); sys.exit()
    if "--folha" in sys.argv:
        im = Image.new("RGB", (12 * 160, 6 * 285)); ts = []
        for i, q in enumerate(P): e = P[i + 1][0] if i + 1 < len(P) else END; ts += [q[0] + .25 * (e - q[0]), q[0] + .85 * (e - q[0])]
        ts[0] = 0
        for i, t in enumerate(ts): im.paste(Image.fromarray(quadro(int(t * FPS))[..., ::-1]).resize((158, 281)), ((i % 12) * 160, (i // 12) * 285))
        im.save("folha.jpg", quality=88); sys.exit()
    os.makedirs("out", exist_ok=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "out/video.mp4"], stdin=subprocess.PIPE)
    from multiprocessing import Pool
    with Pool(2) as po:
        for f in po.imap(quadro_rgb := globals()["quadro"], range(int(END * FPS)), chunksize=8): pr.stdin.write(cv2.cvtColor(f, cv2.COLOR_BGR2RGB).tobytes())
    pr.stdin.close(); pr.wait()
    ev = [("whoosh", q[0] + .1) for q in P[1:]] + [("thump", 2.72), ("crash", 7.12), ("thump", 12.5), ("thump", 18.6), ("pop", 20.1), ("thump", 20.4), ("ding", 21.25), ("ding", 23.95), ("ding", 25.15), ("ding", 26.05), ("pop", 27.75), ("thump", 38.05), ("ding", 44.0), ("pop", 45.35), ("pop", 46.15), ("thump", 47.0), ("pop", 49.5), ("pop", 50.15), ("pop", 50.8)] + [("pop", x) for x in (32.55, 33.33, 33.9, 34.65)] + [("pop", 38.75 + i * .11) for i in range(12)]
    json.dump({"beats": [{"file": "voz.wav", "start": 0, "T": VOZ}], "events": ev, "total": END, "off": 0}, open("out/timeline.json", "w"))
