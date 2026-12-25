"""EP03 'Voltou do INSS e foi demitido' no padrão cinema. Rodar na pasta do episódio (voz.wav, beats.json). --folha = só quadros de conferência."""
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
# ----- planos: (início, cenário, desenho, câmera de, câmera até, extras) -----
def p_hook(c, t, p): person(c, "carlos", 540, 1400, 1.25, "triste", hold="caixa", look=(0, .5 - .5 * eio((t - .7) / .5)), blink=bl(t, 1.6), bob=br(t), tilt=-3); chuva(c, t)
def p_hook2(c, t, p): person(c, "carlos", 540, 1440, .95, "triste", hold="caixa", look=(0, .7), bob=br(t)); chuva(c, t)
def p_cal(c, t, p):
    rr(c, 250, 560, 580, 600, 30); vol(c, (250, 246, 238), 250, 560, 580, 600); rr(c, 250, 560, 580, 130, 30); fill(c, RED); ctext(c, "MESMA SEMANA", 540, 625, 58, WHITE)
    for i, d in enumerate("STQQS"):
        X = 322 + i * 109; ctext(c, d, X, 760, 50, (90, 96, 112)); k = eb((t - 3.40 - i * .14) / .25)
        if k > 0 and i < 4: c.save(); c.translate(X, 890); c.scale(k, k); c.move_to(-22, 0); c.line_to(-6, 18); c.line_to(24, -20); stroke(c, GREEN, 13); c.restore()
        if k > 0 and i == 4: c.save(); c.translate(X, 890); c.scale(k * 1.15, k * 1.15); c.move_to(-24, -24); c.line_to(24, 24); c.move_to(24, -24); c.line_to(-24, 24); stroke(c, RED, 16); c.restore()
    ctext(c, "DEMITIDO", 540, 1060, 74, RED, a=cl((t - 4.0) / .15))
def p_moto(c, t, p): person(c, "carlos", 540, 1250 + 4 * math.sin(t * 24), 1.12, "feliz", helmet=True, shadow=False, aL=(46, -10), aR=(46, -10), blink=bl(t), look=(0, 0)); moto_frente(c, 540, 1420 + 4 * math.sin(t * 24), 1.35)
def p_queda(c, t, p):
    q = cl((t - 6.28) / .36) ** 2; c.save(); c.translate(540 - 300 * q, 1420); c.rotate(math.radians(74 * q + (4 * math.sin((t - 6.64) * 20) * math.exp(-(t - 6.64) * 6) if t > 6.64 else 0))); c.translate(-540, -1420); person(c, "carlos", 540, 1250, 1.12, "susto" if t < 6.6 else "dor", helmet=True, shadow=False, aL=(46, -10), aR=(46 + 50 * q, -10)); moto_frente(c, 540, 1420, 1.35); c.restore()
    for i in range(14): A = i * .449 + .3; d = 150 + 330 * eo((t - 6.62) / .5); a_ = cl(1 - (t - 6.62) / .8); c.move_to(620 + d * math.cos(A), 1330 + d * .7 * math.sin(A)); c.line_to(620 + (d + 40) * math.cos(A), 1330 + (d + 40) * .7 * math.sin(A)); stroke(c, (255, 220, 120), 9, a_ if t > 6.62 else 0)
def p_braco(c, t, p): person(c, "carlos", 540, 1330, 1.3, "dor", sling=True, bob=br(t) * 1.5, sweat=2, tilt=-4)
def p_meses(c, t, p): person(c, "carlos", 540, 1330, 1.2, "triste", sling=True, bob=br(t), look=(.7 * math.sin(t * 2.4), 0), blink=bl(t))
def p_volta(c, t, p): person(c, "carlos", 540, 1330 + 90 * p, .72 + .34 * p, "feliz", walk=t * 9, bob=-abs(math.sin(t * 9)) * 7, look=(0, 0), blink=bl(t))
def p_rh(c, t, p): person(c, "rh", 540, 1390, 1.35, "firme", mouth=0, blink=bl(t, .4), bob=br(t), look=(0, .1), aL=(14, 30), aR=(60 * eo((t - 12.4) / .4), 80 * eo((t - 12.4) / .4) + 6)); mesa(c, 1290)
def p_rh2(c, t, p): person(c, "rh", 540, 1390, 1.35, "neutro", mouth=mo(t), blink=bl(t, .4), bob=br(t), look=(.3 * math.sin(t * 3), 0), aL=(26, 40), aR=(26, 40)); mesa(c, 1290)
def p_assina(c, t, p): q = eo((t - 15.35) / .45); papel(c, 540, 900 + 700 * (1 - q), 620, 800, "RESCISÃO", -2 * (1 - q)); c.move_to(330, 1200); c.line_to(750, 1200); stroke(c, (90, 94, 110), 5, q); caneta(c, 790 + 300 * (1 - q), 1190, 32)
def p_quase(c, t, p): papel(c, 540, 900, 620, 800, "RESCISÃO"); c.move_to(330, 1200); c.line_to(750, 1200); stroke(c, (90, 94, 110), 5); j = math.sin(t * 38) * 3; caneta(c, 430 + j, 1160 - 60 * eo((t - 17.45) / .3) + 26 * cl((t - 16.6) / .7) + j, 30)
def p_duvida(c, t, p): person(c, "carlos", 540, 1330, 1.35, "susto", sweat=1, look=(0, .1), blink=bl(t, .8), bob=br(t))
def p_jb(c, t, p): q = eo((t - 20.35) / .4); person(c, "jackson", 540, 1400 + 60 * (1 - q), 1.32, "neutro", mouth=mo(t), blink=bl(t), bob=br(t), aL=(16, 40 + 8 * math.sin(t * 3)), aR=(38, 78 + 10 * math.sin(t * 4)))
def carta(c, y, tit, sub, col, flip=1.):
    c.save(); c.translate(540, y); c.scale(max(.03, abs(flip)), 1); rr(c, -290 + 10, -200 + 18, 580, 400, 34); fill(c, (4, 6, 14), .5); rr(c, -290, -200, 580, 400, 34); fill(c, lin(-290, -200, 290, 200, [(0, lt(col, .16)), (1, lt(col, -.35))])); rr(c, -274, -184, 548, 368, 26); stroke(c, GOLD, 4); ctext(c, tit, 0, -36, 190, WHITE, 800); ctext(c, sub, 0, 112, 36, GOLD, 700); c.restore()
def p_b91(c, t, p): q = max(.02, eb((t - 22.2) / .4)); c.save(); c.translate(540, 860); c.scale(q, q); c.translate(-540, -860); carta(c, 860 + 8 * math.sin(t * 2), "B91", "BENEFÍCIO ACIDENTÁRIO", (22, 104, 78)); c.restore()
def p_nao(c, t, p): person(c, "jackson", 540, 1400, 1.32, "firme", mouth=mo(t), blink=bl(t, .5), bob=br(t), aL=(16, 30), aR=(30, 128 + 14 * math.sin(t * 9)))
MES = ["JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]
def p_12(c, t, p):
    for i, m in enumerate(MES):
        X, Y = 540 + (i % 3 - 1) * 236, 560 + (i // 3) * 172; q = eb((t - 27.0 - i * .115) / .22); on = q > 0; rr(c, X - 104, Y - 70, 208, 140, 22); fill(c, (30, 42, 70)); 
        if on: c.save(); c.translate(X, Y); c.scale(q, q); rr(c, -104, -70, 208, 140, 22); c.set_source(lin(0, -70, 0, 70, [(0, (255, 214, 120)), (1, (206, 146, 50))])); c.fill(); c.restore()
        ctext(c, m, X, Y, 50, (18, 24, 42) if on else (110, 122, 150))
def p_doze(c, t, p): q = max(.02, eb((t - 28.62) / .35)); c.save(); c.translate(540, 830); c.scale(q, q); ctext(c, "12", 0, -60, 420, GOLD, 800); ctext(c, "MESES", 0, 190, 128, WHITE, 800); c.restore()
def p_lei(c, t, p):
    c.save(); c.translate(540, 860); c.rotate(math.radians(-2 + 2 * p)); rr(c, -236, -300, 500, 640, 20); fill(c, (4, 6, 14), .5); rr(c, -250, -320, 500, 640, 18); vol(c, (118, 26, 34), -250, -320, 500, 640); c.rectangle(-250, -320, 44, 640); fill(c, (70, 14, 22)); rr(c, -186, -296, 412, 592, 10); stroke(c, GOLD, 4); ctext(c, "LEI", 20, -130, 130, GOLD, 800, True); ctext(c, "8.213/91", 20, 10, 74, WHITE, 800); ctext(c, "ART. 118", 20, 120, 56, GOLD, 700); c.restore()
def p_mesmo(c, t, p): person(c, "carlos", 540, 1400, 1.3, "triste" if t < 32.0 else "susto", hold="caixa", look=(0, .7 - 1.0 * eio((t - 31.3) / .5)), blink=bl(t, .3), bob=br(t))
def p_cracha(c, t, p):
    c.save(); c.translate(540, 330); c.rotate(math.radians(9 * math.exp(-(t - 32.6) * 1.6) * math.cos((t - 32.6) * 7))); c.move_to(-90, -400); c.line_to(0, 190); c.line_to(90, -400); stroke(c, (206, 46, 46), 20); rr(c, -186 + 10, 200 + 16, 372, 540, 30); fill(c, (4, 6, 14), .5); rr(c, -186, 200, 372, 540, 30); vol(c, (250, 248, 242), -186, 200, 372, 540); rr(c, -186, 200, 372, 92, 30); fill(c, (38, 100, 176)); rr(c, -44, 216, 88, 18, 9); fill(c, (20, 30, 50))
    c.save(); rr(c, -112, 318, 224, 224, 20); c.clip(); c.rectangle(-112, 318, 224, 224); fill(c, (196, 214, 236)); person(c, "carlos", 0, 820, .78, "feliz", shadow=False); c.restore(); ctext(c, "CARLOS", 0, 600, 58, (20, 30, 50)); ctext(c, "DE VOLTA", 0, 668, 40, GREEN); c.restore()
def p_sal(c, t, p):
    for i in range(9):
        q = eb((t - 33.95 - i * .13) / .25)
        if q <= 0: continue
        Y = 1160 - i * 62 - 500 * (1 - cl(q)); X = 540 + (-1) ** i * 9; rr(c, X - 230, Y - 40, 460, 84, 14); vol(c, (38, 128, 84), X - 230, Y - 40, 460, 84); c.rectangle(X - 48, Y - 40, 96, 84); fill(c, (246, 240, 220)); ctext(c, "R$", X, Y + 2, 44, (24, 92, 60))
def p_b31(c, t, p):
    k = math.cos(math.pi * eio((t - 38.95) / .45)); v = k < 0; carta(c, 860, "B91" if v else "B31", "ACIDENTE DE TRABALHO" if v else "DOENÇA COMUM", (22, 104, 78) if v else (116, 44, 48), k)
def p_just(c, t, p):
    A = 7 * math.sin(t * 2.1) * (1 - .6 * p); c.save(); c.translate(540, 560); limb(c, [(0, 0), (0, 600)], 26, GOLD); rr(c, -150, 590, 300, 44, 18); vol(c, GOLD, -150, 590, 300, 44); c.rotate(math.radians(A)); limb(c, [(-270, 0), (270, 0)], 20, GOLD); ell(c, 0, 0, 34, 34); vol(c, GOLD, -34, -34, 68, 68); c.restore()
    for sg in (-1, 1):
        X = 540 + sg * 270 * math.cos(math.radians(A)); Y = 560 + sg * 270 * math.sin(math.radians(A)); c.move_to(X, Y); c.line_to(X - 100, Y + 260); c.move_to(X, Y); c.line_to(X + 100, Y + 260); stroke(c, (226, 196, 130), 5); c.save(); c.translate(X, Y + 256); c.scale(1, .5); c.new_sub_path(); c.arc(0, 0, 124, 0, math.pi); c.close_path(); c.restore(); vol(c, GOLD, X - 124, Y + 256, 248, 64)
def p_2anos(c, t, p):
    c.save(); c.translate(540, 860)
    for sg in (-1, 1): rr(c, -210, sg * 340 - 26, 420, 52, 20); vol(c, (150, 96, 54), -210, sg * 340 - 26, 420, 52)
    def vid(): c.move_to(-160, -314); c.curve_to(-160, -110, -24, -60, -14, 0); c.curve_to(-24, 60, -160, 110, -160, 314); c.line_to(160, 314); c.curve_to(160, 110, 24, 60, 14, 0); c.curve_to(24, -60, 160, -110, 160, -314); c.close_path()
    vid(); fill(c, (190, 214, 246), .20); c.save(); vid(); c.clip(); q = .25 + .55 * p; c.rectangle(-170, -314 + 300 * q, 340, 314 - 300 * q); fill(c, GOLD); ell(c, 0, 330, 210, 230 * q); fill(c, GOLD); c.rectangle(-4, 0, 8, 300); fill(c, (255, 224, 140)); c.restore(); vid(); stroke(c, (226, 236, 255), 7, .8); c.restore()
def fone(c, x, y, s=1, rot=0):
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(s, s); rr(c, -240, -440, 500, 920, 60); fill(c, (4, 6, 14), .5); rr(c, -250, -460, 500, 920, 60); vol(c, (30, 32, 42), -250, -460, 500, 920); rr(c, -228, -438, 456, 876, 44); fill(c, lin(0, -438, 0, 438, [(0, (232, 224, 212)), (1, (214, 206, 194))])); rr(c, -228, -438, 456, 110, 44); fill(c, (14, 96, 76)); c.rectangle(-228, -380, 456, 52); fill(c, (14, 96, 76))
def balao(c, y, txt, meu, k, w=360):
    if k <= 0: return
    x = 208 - w if meu else -208; c.save(); c.translate(x + w / 2, y + 45); c.scale(k, k); rr(c, -w / 2, -45, w, 90, 24); fill(c, (214, 248, 198) if meu else (255, 255, 255)); ctext(c, txt, 0, 0, min(33, (w - 44) / font(700, 100).getlength(txt) * 100), (24, 32, 40), 700); c.restore()
def p_manda(c, t, p):
    fone(c, 540, 850, .95, 0); ctext(c, "Família", 0, -374, 42, WHITE, 700); q = eb((t - 44.45) / .3)
    if q > 0: c.save(); c.translate(48, -140); c.scale(q, q); rr(c, -160, -150, 320, 330, 24); fill(c, (214, 248, 198)); rr(c, -144, -134, 288, 250, 16); fill(c, (20, 28, 50)); c.save(); rr(c, -144, -134, 288, 250, 16); c.clip(); person(c, "carlos", 0, 180, .5, "triste", hold="caixa", shadow=False); c.restore(); ell(c, 0, -10, 44, 44); fill(c, WHITE, .9); poly(c, [(-13, -34), (-13, 14), (26, -10)]); fill(c, (20, 28, 50)); ctext(c, "Vê isso!", 0, 146, 34, (24, 32, 40), 700); c.restore()
    balao(c, 120, "Obrigado, precisava!", False, eb((t - 45.35) / .3), 400); c.restore()
def p_medo(c, t, p): person(c, "maria", 540, 1390, 1.35, "triste", look=(.9 * math.sin(t * 2.6), 0), blink=bl(t), bob=br(t))
def p_jb2(c, t, p): person(c, "jackson", 540, 1400, 1.32, "firme" if t < 50.6 else "neutro", mouth=mo(t), blink=bl(t, .9), bob=br(t), look=(0, 0), aL=(18, 36), aR=(30, 128 + 12 * math.sin(t * 8)) if t < 50.6 else (40, 70))
def p_zap(c, t, p):
    fone(c, 540, 850, .95, 0); ctext(c, "Jackson Bueno Advogados", 0, -374, 30, WHITE, 700); balao(c, -250, "Voltei do INSS e me demitiram", True, eb((t - 50.95) / .3), 410); balao(c, -130, "Me conta o que aconteceu", False, eb((t - 51.6) / .3), 390); balao(c, -10, "Vamos analisar o seu caso", False, eb((t - 52.3) / .3), 380); c.restore()
def p_fim(c, t, p):
    a_ = eo((t - VOZ) / .5); ell(c, 540, 640, 116, 116); stroke(c, GOLD, 6, a_); ctext(c, "JB", 540, 636, 108, GOLD, 700, True, a_); ctext(c, "Jackson Bueno Advogados", 540, 850, 58, WHITE, 800, True, a_); ctext(c, "Acidente de trabalho · BH/MG e todo o Brasil", 540, 930, 34, (206, 212, 226), 600, False, a_); ctext(c, "jacksonbueno.adv.br", 540, 1310, 44, GOLD, 800, False, a_); ctext(c, "PRÓXIMO EPISÓDIO: QUARTA, 12H", 540, 1040, 40, WHITE, 800, False, a_); rr(c, 200, 1120, 680, 110, 55); fill(c, GREEN, a_); ctext(c, "WhatsApp (31) 99979-2020", 540, 1175, 42, WHITE, 800, False, a_)
X = dict
P = [(0, empresa, p_hook, (540, 900, 1.75), (540, 880, 1.95), X(blur=10)), (1.93, empresa, p_hook2, (540, 1010, 1.0), (540, 1030, 1.12), X(flash=1, shake=1)), (3.32, palco, p_cal, (540, 960, 1.0), (540, 940, 1.10), {}),
 (4.95, rua, p_moto, (540, 960, 1.0), (540, 960, 1.16), X(blur=5)), (6.20, rua, p_queda, (540, 960, 1.0), (540, 1060, 1.12), X(flash=1, shake=1, ft=6.62)), (7.86, casa, p_braco, (540, 940, 1.45), (540, 960, 1.6), X(blur=9)), (8.76, casa, p_meses, (540, 960, 1.05), (540, 960, 1.18), X(blur=5)),
 (10.60, empresa_dia, p_volta, (540, 960, 1.0), (540, 990, 1.12), {}), (12.12, rh_sala, p_rh, (540, 960, 1.0), (540, 940, 1.12), X(blur=5)), (13.62, rh_sala, p_rh2, (540, 860, 1.45), (540, 850, 1.58), X(blur=9)), (15.30, palco, p_assina, (540, 960, 1.0), (540, 960, 1.05), X(shake=1)), (16.42, palco, p_quase, (540, 1120, 1.5), (520, 1140, 1.75), {}),
 (18.05, rh_sala, p_duvida, (540, 850, 1.25), (540, 790, 2.05), X(blur=11)), (20.30, escritorio, p_jb, (540, 975, 1.06), (540, 965, 1.20), X(blur=3)), (22.25, palco, p_b91, (540, 900, 1.22), (540, 890, 1.36), {}), (24.62, escritorio, p_nao, (540, 925, 1.42), (540, 920, 1.56), X(blur=9)), (26.95, palco, p_12, (540, 960, 1.0), (540, 940, 1.06), {}),
 (28.68, palco, p_doze, (540, 900, 1.08), (540, 880, 1.22), X(flash=1, shake=1)), (29.95, palco, p_lei, (540, 900, 1.12), (540, 890, 1.24), {}), (30.98, empresa, p_mesmo, (540, 880, 1.5), (540, 850, 1.75), X(blur=9)), (32.62, palco, p_cracha, (540, 940, 1.0), (540, 900, 1.08), {}), (33.92, palco, p_sal, (540, 960, 1.0), (540, 920, 1.10), {}),
 (35.85, palco, p_b31, (540, 900, 1.22), (540, 890, 1.36), X(ft=39.15, flash=.5)), (39.88, palco, p_just, (540, 960, 1.0), (540, 930, 1.10), {}), (42.0, palco, p_2anos, (540, 940, 1.0), (540, 910, 1.10), {}), (44.32, casa, p_manda, (540, 940, 1.0), (540, 910, 1.10), X(blur=12)), (46.12, casa, p_medo, (540, 880, 1.35), (540, 860, 1.5), X(blur=9)),
 (48.10, escritorio, p_jb2, (540, 925, 1.40), (540, 920, 1.54), X(blur=8)), (50.80, escritorio, p_zap, (540, 940, 1.0), (540, 910, 1.08), X(blur=12)), (VOZ, palco, p_fim, (540, 960, 1.0), (540, 950, 1.05), {})]
HI = "inss demitido trabalho braco tres meses rh aqui quase ninguem acidente beneficio acidentario nao pode doze lei emprego volta salarios b91 justica dois anos manda medo nada whatsapp perfil semana moto".split()
Y0 = 1390; T = []   # (ini, fim, linhas, tamanho, y, dourado)
T.append((0, 3.40, ["VOLTOU DO INSS", "E FOI DEMITIDO"], 98, Y0 - 10, ["DEMITIDO"]))
SEM = [(28.60, 30.98)]   # a própria cena já escreve a frase
BL = """Lembra dele?|Caiu de moto,|indo pro trabalho.|Quebrou o braço.|Ficou três meses|parado.|No primeiro dia|de volta,|o RH chamou.|A empresa tá|cortando gente.|Assina aqui.|Ele quase|assinou.|Só que tem|uma coisa|que ninguém contou|pro Carlos.|Quem sofre|acidente de trabalho|e recebe o benefício|acidentário do INSS|não pode ser|demitido|sem justa causa|por doze meses,|depois da alta.|Doze meses!|Tá na lei.|Foi demitido|mesmo assim?|Dá pra pedir|o emprego de volta,|ou os salários|desse período.|E se o INSS|colocou B31|no lugar do B91?|Ainda dá|pra discutir|na Justiça.|Só não deixa|passar de dois anos|da saída.|Manda esse vídeo|pra quem voltou|do INSS|com medo de perder|o emprego.|E se aconteceu|com você,|não assina nada.|Conta o seu caso|no WhatsApp.|O link|tá no perfil.""".split("|")
t0 = 0; PAL = []
for b in B: PAL += [(w, t0 + s, t0 + e) for w, s, e in b["words"]]; t0 += b["dur"]
PAL = PAL[len(B[0]["words"]):]; CH_ = []; k = 0
for x in BL: m = len(x.split()); assert [norm(w[0]) for w in PAL[k:k + m]] == [norm(w) for w in x.split()], x; CH_.append(PAL[k:k + m]); k += m
for j, ck in enumerate(CH_):
    s = ck[0][1] - .04; e = min(CH_[j + 1][0][1] - .04 if j + 1 < len(CH_) else 99, ck[-1][2] + .5)
    if any(x <= s < y for x, y in SEM): continue
    tx = " ".join(x[0] for x in ck).upper().rstrip(".,"); ws = tx.split(); ls = [tx]
    if len(tx) > 14 and len(ws) > 1: k = min(range(1, len(ws)), key=lambda k: abs(len(" ".join(ws[:k])) - len(" ".join(ws[k:])))); ls = [" ".join(ws[:k]), " ".join(ws[k:])]
    T.append((s, e, ls, 92, Y0, [w for w in ws if norm(w) in HI]))
def quadro(n):
    t = n / FPS; k = [i for i, q in enumerate(P) if q[0] <= t + 1e-6][-1]; s, st, dr, c0, c1, o = P[k]; e = P[k + 1][0] if k + 1 < len(P) else END; p = cl((t - s) / (e - s)); q = 1 - (1 - p) ** 1.7
    d = t - o.get("ft", s); hit = d >= 0; punch = .07 * (1 - eo((t - s) / .28)) if k else 0
    cam = [c0[i] + (c1[i] - c0[i]) * q for i in range(3)]; cam[2] += punch
    f = frame(st, dr, t, p, cam, o.get("blur", 0), (22 * math.exp(-d * 9) if hit and o.get("shake") else 0), (.75 * o.get("flash", 0) * (1 - d / .13) if 0 <= d < .13 else 0), n)
    for a_, b_, ls, sz, y, hi in T:
        if a_ <= t < b_: g = 1 if a_ == 0 else eb((t - a_) / .16); paste(f, text(ls, sz, y, hi=hi), a=cl(.35 + g), sc=1 if g >= .999 else .86 + .14 * g)
    if t < VOZ and t > 3.4: paste(f, text(["jacksonbueno.adv.br"], 34, 1570, (226, 230, 240), w=600), .85)
    return f
if __name__ == "__main__":
    if "--capa" in sys.argv:
        def capa(l1, l2, tag, y0=0):
            g = frame(empresa, p_hook, .3, .5, (540, 760, 1.32), 7, n=0); g = cv2.multiply(g, cv2.merge([np.clip(((yy - 330) / 420) * 190 + 65, 65, 255).astype(np.uint8)] * 3), scale=1 / 255); im = Image.fromarray(g[..., ::-1]); d = ImageDraw.Draw(im); f = font(800, 30); w = f.getlength(tag); d.rounded_rectangle((540 - w / 2 - 34, 268, 540 + w / 2 + 34, 324), 28, outline=GOLD, width=3); d.text((540, 296), tag, font=f, fill=GOLD, anchor="mm")
            z = 150
            while font(800, z).getlength(l1) > 840: z -= 2
            d.text((540, 432), l1, font=font(800, z), fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=(4, 6, 14)); z2 = 150
            while font(800, z2).getlength(l2) > 720: z2 -= 2
            w = font(800, z2).getlength(l2); d.rounded_rectangle((540 - w / 2 - 44, 510, 540 + w / 2 + 44, 510 + z2 * 1.22), 30, fill=(255, 196, 30)); d.text((540, 510 + z2 * .6), l2, font=font(800, z2), fill=(10, 16, 30), anchor="mm"); d.text((540, 1640), "jacksonbueno.adv.br", font=font(800, 42), fill=GOLD, anchor="mm", stroke_width=9, stroke_fill=(10, 14, 26)); return im
        capa("VOLTOU DO INSS", "FOI DEMITIDO?", "CASOS DO DR. JACKSON · EP. 03").save("capa.jpg", quality=94); capa("VOLTOU DO INSS", "FOI DEMITIDO?", "NOVO VÍDEO NO PERFIL").save("story.jpg", quality=94); sys.exit()
    if "--folha" in sys.argv:
        im = Image.new("RGB", (10 * 200, 6 * 356)); ts = []
        for i, q in enumerate(P): e = P[i + 1][0] if i + 1 < len(P) else END; ts += [q[0] + .25 * (e - q[0]), q[0] + .85 * (e - q[0])]
        ts[0] = 0
        for i, t in enumerate(ts): im.paste(Image.fromarray(quadro(int(t * FPS))[..., ::-1]).resize((198, 352)), ((i % 10) * 200, (i // 10) * 356))
        im.save("folha.jpg", quality=88); sys.exit()
    os.makedirs("out", exist_ok=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "out/video.mp4"], stdin=subprocess.PIPE)
    from multiprocessing import Pool
    with Pool(2) as po:
        for f in po.imap(quadro_rgb := globals()["quadro"], range(int(END * FPS)), chunksize=8): pr.stdin.write(cv2.cvtColor(f, cv2.COLOR_BGR2RGB).tobytes())
    pr.stdin.close(); pr.wait()
    ev = [("whoosh", q[0] + .1) for q in P[1:]] + [("thump", 1.95), ("crash", 6.62), ("thump", 15.6), ("ding", 22.5), ("thump", 28.75), ("thump", 30.1), ("ding", 39.2), ("pop", 44.5), ("pop", 45.4), ("pop", 51.0), ("pop", 51.65), ("pop", 52.35), ("thump", 4.0)] + [("pop", 27.0 + i * .115) for i in range(12)] + [("pop", 34.0 + i * .13) for i in range(9)]
    json.dump({"beats": [{"file": "voz.wav", "start": 0, "T": VOZ}], "events": ev, "total": END, "off": 0}, open("out/timeline.json", "w"))
