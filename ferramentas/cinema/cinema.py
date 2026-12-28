"""Motor CINEMA (aprovado pelo titular em 25/12/2026): personagens vetoriais (cairo), nítidos em qualquer close,
câmera, profundidade de campo, luz, cor única, um texto por vez. Uso: from cinema import *; ver ep03.py."""
import os, math, subprocess, unicodedata, numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FM = ROOT + "/node_modules/@fontsource/montserrat/files/montserrat-latin-%d-normal.woff"
FP = ROOT + "/node_modules/@fontsource/playfair-display/files/playfair-display-latin-%d-normal.woff"
GOLD = (240, 190, 80); WHITE = (255, 255, 255); NAVY = (13, 20, 36); RED = (206, 46, 46); GREEN = (22, 140, 84); PERG = (247, 240, 226)
cl = lambda x, a=0., b=1.: max(a, min(b, x))
eo = lambda t: 1 - (1 - cl(t)) ** 3
eio = lambda t: (lambda x: x * x * (3 - 2 * x))(cl(t))
def eb(t): t = cl(t); return 1 + 2.7 * (t - 1) ** 3 + 1.7 * (t - 1) ** 2
def mixc(a, b, k): return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))
def lt(c, k): return mixc(c, (255, 255, 255), k) if k > 0 else mixc(c, (8, 8, 22), -k)
def rgb(c, a=None): return tuple(v / 255 for v in c[:3]) + ((1 if a is None else a),)
# ---------- desenho ----------
def lin(x0, y0, x1, y1, st):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for p, c, *a in st: g.add_color_stop_rgba(p, *rgb(c, a[0] if a else 1))
    return g
def rad(x, y, r, st, fx=None, fy=None):
    g = cairo.RadialGradient(x if fx is None else fx, y if fy is None else fy, 0, x, y, r)
    for p, c, *a in st: g.add_color_stop_rgba(p, *rgb(c, a[0] if a else 1))
    return g
def rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def poly(c, pts):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
def fill(c, col, a=1):
    c.set_source(col) if isinstance(col, cairo.Pattern) else c.set_source_rgba(*rgb(col, a)); c.fill()
def stroke(c, col, w, a=1):
    c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.set_source(col) if isinstance(col, cairo.Pattern) else c.set_source_rgba(*rgb(col, a)); c.stroke()
def vol(c, col, x, y, w, h, rim=(255, 214, 150), k=.24):
    """preenche o caminho atual com volume: luz de cima à esquerda, sombra embaixo e contraluz quente à direita"""
    p = c.copy_path(); R = max(w, h)
    c.set_source(rad(x + w * .45, y + h * .45, R * .85, [(0, lt(col, .20)), (.45, col), (1, lt(col, -.52))], x + w * .30, y + h * .22)); c.fill()
    c.save(); c.append_path(p); c.clip(); c.set_source(lin(x + w * .55, 0, x + w, 0, [(0, rim, 0), (.6, rim, k * .25), (1, rim, k)])); c.paint()
    c.set_source(lin(0, y + h * .72, 0, y + h, [(0, (8, 8, 24), 0), (1, (8, 8, 24), .34)])); c.paint(); c.restore()
def limb(c, pts, w, col):
    def go(): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
    go(); stroke(c, lt(col, -.42), w)
    c.save(); c.translate(-w * .06, -w * .04); go(); stroke(c, col, w * .80); c.restore()
    c.save(); c.translate(-w * .15, -w * .08); go(); stroke(c, lt(col, .22), w * .26, .55); c.restore()
# ---------- personagens (pés em 0,0; ~600 de altura) ----------
CH = dict(carlos=dict(skin=(224, 166, 122), hair=(66, 40, 26), top=(38, 100, 176), leg=(50, 54, 66), shoe=(40, 32, 28)),
          rh=dict(skin=(236, 190, 156), hair=(52, 30, 30), top=(140, 34, 58), leg=(40, 40, 52), shoe=(28, 22, 24)),
          jackson=dict(skin=(146, 94, 64), hair=(26, 20, 20), top=(30, 44, 78), leg=(26, 36, 62), shoe=(22, 18, 18)),
          maria=dict(skin=(150, 98, 70), hair=(34, 24, 24), top=(30, 122, 110), leg=(46, 52, 68), shoe=(36, 30, 30)),
          medico=dict(skin=(230, 184, 148), hair=(120, 122, 130), top=(236, 240, 246), leg=(60, 90, 130), shoe=(40, 40, 46)),
          sindicato=dict(skin=(120, 78, 54), hair=(38, 30, 28), top=(196, 60, 44), leg=(50, 54, 66), shoe=(34, 28, 26)))
def person(c, who, x, y, s=1., mood="neutro", mouth=0, blink=0, look=(0, 0), aL=(10, 6), aR=(10, 6), sling=False, bob=0, tilt=0, hold=None, sweat=0, walk=0, shadow=True, helmet=False):
    P = CH[who]; sk = P["skin"]; c.save(); c.translate(x, y); c.scale(s, s)
    if shadow: ell(c, 0, -2, 170, 22); c.set_source(rad(0, 0, 170, [(0, (4, 6, 16), .55), (1, (4, 6, 16), 0)])); c.fill()
    for sg in (-1, 1):
        k = math.sin(walk + (0 if sg < 0 else math.pi)) * 26 if walk else 0; up = max(0, k) * .5
        limb(c, [(sg * 42, -168), (sg * 44 + k * .3, -36 - up)], 60, P["leg"]); ell(c, sg * 52 + k * .4, -20 - up, 44, 22); vol(c, P["shoe"], sg * 52 - 44, -42 - up, 88, 44)
    c.translate(0, bob)
    def arm(sg, a, front=False):
        sh = (sg * 92, -292); a1, a2 = math.radians(a[0]), math.radians(a[0] + a[1])
        el = (sh[0] + sg * math.sin(a1) * 78, sh[1] + math.cos(a1) * 78); hd = (el[0] + sg * math.sin(a2) * 74, el[1] + math.cos(a2) * 74)
        limb(c, [sh, el, hd], 48, P["top"]); hx, hy = hd[0] + sg * math.sin(a2) * 18, hd[1] + math.cos(a2) * 18
        ell(c, hx, hy, 27, 27); vol(c, sk, hx - 27, hy - 27, 54, 54); return hx, hy
    if not hold: arm(-1, aL)
    if not hold and not sling: arm(1, aR)
    # tronco
    rr(c, -106, -340, 212, 224, 74); vol(c, P["top"], -106, -340, 212, 224)
    if who == "jackson":
        poly(c, [(-52, -334), (52, -334), (0, -196)]); fill(c, (238, 238, 242)); poly(c, [(-13, -330), (13, -330), (19, -214), (0, -190), (-19, -214)]); fill(c, lin(-19, 0, 19, 0, [(0, (196, 44, 48)), (1, (120, 18, 28))]))
        for sg in (-1, 1): poly(c, [(sg * 54, -336), (sg * 82, -318), (sg * 46, -250), (0, -176)]); fill(c, lt(P["top"], -.25 if sg > 0 else .07))
        ell(c, 0, -152, 6, 6); fill(c, (14, 20, 38))
        # crachá (ordem do titular, 25/12/2026): sempre legível, em todo plano do personagem Dr. Jackson
        for sg in (-1, 1): c.move_to(sg * 50, -338); c.line_to(sg * 12, -300); stroke(c, GOLD, 7)
        rr(c, -72, -300, 144, 104, 12); c.save(); c.translate(3, 5); c.restore(); fill(c, (6, 8, 18), .45); rr(c, -74, -304, 148, 104, 12); fill(c, (252, 250, 244)); rr(c, -74, -304, 148, 104, 12); stroke(c, GOLD, 4)
        ctext(c, "JACKSON", 0, -282, 27, (16, 24, 44), 800); ctext(c, "BUENO", 0, -254, 27, (16, 24, 44), 800); c.rectangle(-72, -234, 144, 32); fill(c, (16, 24, 44)); ctext(c, "ADVOGADO", 0, -219, 21, GOLD, 800)
    elif who == "rh":
        poly(c, [(-36, -336), (36, -336), (0, -274)]); fill(c, lt(sk, -.12)); ell(c, 0, -268, 8, 8); fill(c, GOLD)
    elif who == "medico":
        poly(c, [(-40, -338), (40, -338), (0, -250)]); fill(c, (92, 150, 196)); c.move_to(0, -250); c.line_to(0, -122); stroke(c, (176, 186, 202), 4)
        c.move_to(-56, -334); c.curve_to(-62, -270, -40, -236, 0, -232); c.curve_to(40, -236, 62, -270, 56, -334); stroke(c, (44, 52, 70), 9); ell(c, 34, -214, 17, 17); vol(c, (190, 198, 212), 17, -231, 34, 34); c.move_to(20, -236); c.line_to(34, -222); stroke(c, (44, 52, 70), 8); rr(c, -82, -236, 44, 8, 4); fill(c, (210, 50, 54)); rr(c, -64, -254, 8, 44, 4); fill(c, (210, 50, 54))
    elif who == "sindicato":
        poly(c, [(-40, -336), (40, -336), (0, -270)]); fill(c, (246, 244, 238)); rr(c, -70, -236, 140, 44, 8); fill(c, (246, 244, 238)); ctext(c, "SINDICATO", 0, -214, 22, (150, 34, 26), 800)
    else:
        poly(c, [(-40, -336), (40, -336), (0, -286)]); fill(c, lt(P["top"], -.35))
        c.save(); rr(c, -106, -340, 212, 224, 74); c.clip(); c.rectangle(-106, -226, 212, 24); fill(c, (240, 140, 40)); c.rectangle(-106, -219, 212, 10); fill(c, (246, 244, 232)); c.restore()
    if sling:
        c.move_to(84, -330); c.line_to(-26, -216); stroke(c, (236, 238, 244), 16); rr(c, -34, -244, 156, 58, 28); vol(c, (240, 242, 246), -34, -244, 156, 58); ell(c, -38, -214, 25, 25); vol(c, sk, -63, -239, 50, 50)
    # pescoço em sombra e cabeça
    c.save(); c.translate(0, -345); c.rotate(math.radians(tilt)); c.translate(0, 345)
    ell(c, 0, -338, 58, 18); fill(c, (6, 8, 22), .34)
    for sg in (-1, 1): ell(c, sg * 112, -442, 22, 28); vol(c, lt(sk, -.08), sg * 112 - 22, -470, 44, 56)
    if who in ("rh", "maria"):
        if who == "rh": ell(c, 0, -590, 46, 42); vol(c, P["hair"], -46, -632, 92, 84)
        rr(c, -134, -560, 268, 210, 96); vol(c, P["hair"], -134, -560, 268, 210)
    ell(c, 0, -450, 114, 114); vol(c, sk, -114, -564, 228, 228)
    lx, ly = look; fx, fy = lx * 14, -440 + ly * 10
    for sg in (-1, 1): c.set_source(rad(fx + sg * 66, fy + 34, 34, [(0, (226, 90, 80), .30), (1, (226, 90, 80), 0)])); ell(c, fx + sg * 66, fy + 34, 34, 26); c.fill()
    for sg in (-1, 1):
        ex = fx + sg * 40
        if blink > .5 or mood == "dor": c.arc(ex, fy - 4, 15, .15 * math.pi, .85 * math.pi) if mood != "dor" else (c.move_to(ex - 15, fy - 8 + sg * 5), c.line_to(ex + 15, fy - 8 - sg * 5)); stroke(c, (40, 24, 22), 7)
        else:
            big = 1.16 if mood == "susto" else 1
            ell(c, ex, fy, 21 * big, 25 * big); fill(c, (252, 250, 246)); px, py = ex + lx * 7, fy + ly * 7
            ell(c, px, py, 13, 16); fill(c, (34, 22, 20)); ell(c, px - 4, py - 6, 5, 6); fill(c, WHITE); ell(c, px + 5, py + 6, 2.6, 3); fill(c, WHITE, .7)
            c.save(); ell(c, ex, fy, 21 * big, 25 * big); c.clip(); lid = {"triste": 13, "firme": 11, "bravo": 13, "neutro": 6, "feliz": 6}.get(mood, 0); c.rectangle(ex - 30, fy - 40, 60, 15 + lid); fill(c, lt(sk, -.14)); c.restore()
        d = {"triste": -9, "dor": -9, "susto": -4, "firme": 8, "bravo": 11}.get(mood, 0); by = fy - 42 - (10 if mood == "susto" else 0)
        d = -d; c.move_to(ex - 21, by - sg * d); c.curve_to(ex - 8, by - 7 - sg * d * .4, ex + 8, by - 7 + sg * d * .4, ex + 21, by + sg * d); stroke(c, lt(P["hair"], -.1), 9)
    c.move_to(fx - 4, fy + 20); c.curve_to(fx - 9, fy + 33, fx + 8, fy + 35, fx + 9, fy + 27); stroke(c, lt(sk, -.35), 5, .8)
    my = fy + 58
    if mouth > .10:
        ell(c, fx, my, 21 + mouth * 5, 5 + mouth * 17); fill(c, (92, 26, 32)); c.save(); ell(c, fx, my, 21 + mouth * 5, 5 + mouth * 17); c.clip(); c.rectangle(fx - 18, my - 24, 36, 12 + 8 * mouth); fill(c, WHITE, .95); ell(c, fx, my + 16, 15, 9); fill(c, (214, 90, 96)); c.restore()
    elif mood in ("triste", "dor", "susto"): c.move_to(fx - 19, my + 7); c.curve_to(fx - 9, my - 7, fx + 9, my - 7, fx + 19, my + 7); stroke(c, (92, 34, 34), 7)
    elif mood in ("firme", "bravo"): c.move_to(fx - 17, my); c.line_to(fx + 17, my); stroke(c, (92, 34, 34), 7)
    else: c.move_to(fx - 22, my - 5); c.curve_to(fx - 9, my + 10, fx + 9, my + 10, fx + 22, my - 5); stroke(c, (92, 34, 34), 7)
    hx = lx * 5
    if helmet:
        c.arc(hx, -486, 130, math.pi, 2 * math.pi); c.line_to(hx + 126, -482); c.line_to(hx - 126, -482); c.close_path(); vol(c, (210, 44, 44), -132, -596, 264, 160); rr(c, hx - 128, -506, 256, 26, 13); vol(c, (40, 42, 50), hx - 128, -506, 256, 26)
    elif who in ("carlos", "medico", "sindicato"):
        c.move_to(hx - 122, -438); c.curve_to(hx - 142, -590, hx - 40, -604, hx + 6, -596); c.curve_to(hx + 92, -606, hx + 140, -560, hx + 122, -438)
        c.curve_to(hx + 112, -470, hx + 104, -492, hx + 92, -506); c.curve_to(hx + 40, -496, hx + 10, -510, hx - 14, -528); c.curve_to(hx - 24, -506, hx - 60, -500, hx - 92, -502); c.curve_to(hx - 106, -484, hx - 112, -466, hx - 122, -438); c.close_path(); vol(c, P["hair"], -134, -606, 268, 190)
    elif who == "jackson":
        r = np.random.default_rng(4)
        for i in range(74):
            a = r.uniform(1.0, 2.0) * math.pi; q = r.uniform(70, 122); X, Y = hx + math.cos(a) * q * 1.0, -478 + math.sin(a) * q * .98
            if Y > -512 and abs(X - hx) < 92: Y = -520 - r.uniform(0, 30)
            R = r.uniform(17, 27); ell(c, X, Y, R, R); c.set_source(rad(X, Y, R, [(0, lt(P["hair"], .17)), (.55, P["hair"]), (1, lt(P["hair"], -.4))], X - R * .3, Y - R * .4)); c.fill()
        for sg in (-1, 1): ell(c, fx + sg * 40, fy, 34, 34); stroke(c, (206, 214, 226), 5.5); ell(c, fx + sg * 40, fy, 32, 32); fill(c, (210, 226, 255), .10)
        c.move_to(fx - 7, fy - 4); c.line_to(fx + 7, fy - 4); stroke(c, (206, 214, 226), 5)
    else:
        c.move_to(hx - 122, -420); c.curve_to(hx - 142, -590, hx - 30, -592, hx, -590); c.curve_to(hx + 40, -592, hx + 142, -590, hx + 122, -420); c.curve_to(hx + 112, -500, hx + 60, -526, hx - 30, -532); c.curve_to(hx - 70, -524, hx - 108, -500, hx - 122, -420); c.close_path(); vol(c, P["hair"], -134, -592, 268, 190)
    for i in range(sweat): X, Y = hx + 84 - i * 176, -506 + i * 22; c.move_to(X, Y - 15); c.curve_to(X + 13, Y + 5, X + 9, Y + 15, X, Y + 15); c.curve_to(X - 9, Y + 15, X - 13, Y + 5, X, Y - 15); fill(c, (170, 220, 255), .9)
    c.restore()
    if hold == "caixa":
        rr(c, -128, -262, 256, 150, 8); vol(c, (190, 142, 88), -128, -262, 256, 150); poly(c, [(-128, -262), (128, -262), (112, -238), (-112, -238)]); fill(c, (112, 78, 46)); c.rectangle(-22, -238, 44, 126); fill(c, (222, 186, 130), .7)
        rr(c, -84, -322, 58, 74, 6); vol(c, (246, 246, 240), -84, -322, 58, 74); c.save(); c.translate(56, -262); [(ell(c, dx, -44, 15, 34), fill(c, (54, 136 + i * 12, 76))) for i, dx in enumerate((-20, 0, 20))]; rr(c, -26, -24, 52, 40, 6); vol(c, (190, 82, 52), -26, -24, 52, 40); c.restore()
        c.rectangle(-128, -248, 256, 14); fill(c, (212, 164, 106))
        for sg in (-1, 1): limb(c, [(sg * 96, -292), (sg * 136, -214), (sg * 116, -160)], 46, P["top"]); ell(c, sg * 112, -150, 27, 27); vol(c, sk, sg * 112 - 27, -177, 54, 54)
    c.restore()
def moto(c, x, y, s=1, rot=0, spin=0):
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(s, s)
    for wx in (-150, 160):
        ell(c, wx, -78, 78, 78); vol(c, (30, 30, 36), wx - 78, -156, 156, 156); ell(c, wx, -78, 52, 52); fill(c, (92, 98, 110)); ell(c, wx, -78, 44, 44); fill(c, (28, 30, 38))
        for i in range(6): a = spin + i * math.pi / 3; c.move_to(wx, -78); c.line_to(wx + 48 * math.cos(a), -78 + 48 * math.sin(a)); stroke(c, (170, 176, 188), 5)
    limb(c, [(160, -78), (108, -270)], 16, (150, 156, 168)); limb(c, [(-150, -78), (-20, -110)], 18, (110, 116, 128)); rr(c, -60, -170, 130, 96, 20); vol(c, (84, 90, 102), -60, -170, 130, 96)
    c.move_to(-190, -214); c.curve_to(-120, -240, -40, -216, 0, -206); c.curve_to(40, -268, 104, -262, 122, -214); c.line_to(70, -156); c.line_to(-90, -168); c.close_path(); vol(c, (206, 40, 40), -190, -268, 312, 112)
    rr(c, -176, -250, 176, 36, 18); vol(c, (34, 34, 42), -176, -250, 176, 36); limb(c, [(104, -262), (70, -312), (36, -306)], 13, (60, 62, 72)); ell(c, 138, -236, 25, 25); vol(c, (255, 236, 170), 113, -261, 50, 50); c.restore()
def moto_frente(c, x, y, s=1):
    c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 150, 20); fill(c, (6, 8, 18), .45)
    rr(c, -26, -150, 52, 154, 26); vol(c, (30, 30, 36), -26, -150, 52, 154)
    for i in range(6): c.move_to(-20, -128 + i * 24); c.line_to(20, -120 + i * 24); stroke(c, (56, 58, 66), 4)
    for sg in (-1, 1): limb(c, [(sg * 38, -70), (sg * 44, -250)], 15, (150, 156, 168))
    c.move_to(-60, -150); c.curve_to(-70, -260, -56, -320, 0, -330); c.curve_to(56, -320, 70, -260, 60, -150); c.curve_to(30, -176, -30, -176, -60, -150); c.close_path(); vol(c, (206, 40, 40), -66, -330, 132, 180)
    limb(c, [(-150, -330), (-60, -318), (60, -318), (150, -330)], 15, (60, 62, 72)); [rr(c, sg * 150 - 24, -342, 48, 24, 12) or fill(c, (28, 28, 34)) for sg in (-1, 1)]
    for sg in (-1, 1): limb(c, [(sg * 104, -326), (sg * 124, -394)], 7, (70, 72, 82)); ell(c, sg * 130, -408, 30, 20); vol(c, (54, 56, 66), sg * 130 - 30, -428, 60, 40)
    ell(c, 0, -258, 40, 40); fill(c, (60, 62, 72)); ell(c, 0, -258, 34, 34); c.set_source(rad(0, -258, 34, [(0, (255, 255, 240)), (1, (255, 214, 130))])); c.fill(); glow(c, 0, -258, 150, (255, 236, 180), .55); c.restore()
# ---------- cenários: desenhados 1x em 1,5 e reaproveitados ----------
K = 1.5; _bg = {}
def bgsurf(fn):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, int(W * K), int(H * K)); c = cairo.Context(s); c.scale(K, K); fn(c); s.flush()
    return np.ndarray((int(H * K), int(W * K), 4), np.uint8, s.get_data())[..., :3].copy()
def bg(fn, blur=0):
    k = (fn.__name__, blur)
    if k not in _bg:
        im = bgsurf(fn)
        if blur: im = cv2.resize(cv2.GaussianBlur(cv2.resize(im, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), blur / 4 * K), (int(W * K), int(H * K)), interpolation=cv2.INTER_CUBIC)
        _bg[k] = im
    return _bg[k]
def glow(c, x, y, r, col, a): c.set_source(rad(x, y, r, [(0, col, a), (1, col, 0)])); c.rectangle(x - r, y - r, 2 * r, 2 * r); c.fill()
def floor(c, y, a, b): c.rectangle(0, y, W, H - y); fill(c, lin(0, y, 0, H, [(0, a), (1, b)]))
def empresa(c, noite=True):
    s0, s1 = ((28, 38, 62), (86, 98, 128)) if noite else ((94, 160, 214), (255, 220, 170)); c.rectangle(0, 0, W, H); fill(c, lin(0, 0, 0, 1300, [(0, s0), (1, s1)]))
    w = (54, 62, 84) if noite else (150, 140, 134); c.rectangle(90, 300, 900, 960); fill(c, lin(90, 0, 990, 0, [(0, lt(w, -.25)), (.5, lt(w, .1)), (1, lt(w, -.25))]))
    for r in range(3):
        for i in range(6):
            if i in (2, 3) and r == 2: continue
            X = 140 + i * 138; on = (i * 3 + r) % 4 == 1; c.rectangle(X, 390 + r * 200, 100, 130); fill(c, lin(0, 390 + r * 200, 0, 520 + r * 200, [(0, (255, 214, 140) if on else lt(w, .16)), (1, (230, 160, 80) if on else lt(w, -.2))]))
    c.rectangle(330, 760, 420, 500); fill(c, lt(w, -.45)); c.rectangle(350, 800, 380, 460); fill(c, lin(350, 0, 730, 0, [(0, (200, 150, 84)), (.5, (255, 224, 158)), (1, (200, 150, 84))])); c.rectangle(536, 800, 8, 460); fill(c, lt(w, -.5))
    c.rectangle(290, 740, 500, 40); fill(c, lt(w, -.55)); glow(c, 540, 1000, 460, (255, 200, 120), .35)
    floor(c, 1260, (62, 68, 88) if noite else (176, 164, 152), (18, 22, 36) if noite else (104, 98, 96)); poly(c, [(350, 1260), (730, 1260), (900, 1700), (180, 1700)]); fill(c, lin(0, 1260, 0, 1700, [(0, (255, 206, 130), .45), (1, (255, 206, 130), 0)]))
def empresa_dia(c): empresa(c, False)
def rua(c):
    c.rectangle(0, 0, W, H); fill(c, lin(0, 0, 0, 1240, [(0, (70, 120, 184)), (.6, (240, 180, 140)), (1, (255, 214, 156))])); glow(c, 540, 1000, 520, (255, 240, 190), .8); r = np.random.default_rng(3)
    for lay, col in ((0, (150, 132, 150)), (1, (92, 86, 116))):
        for sg in (-1, 1):
            x = 540 + sg * (150 - lay * 10)
            for i in range(5):
                w = r.integers(110, 170); h = r.integers(260, 420) + i * 110 + lay * 60; X = x if sg > 0 else x - w; c.rectangle(X, 1240 - h, w, h); fill(c, lin(0, 1240 - h, 0, 1240, [(0, lt(col, -.12)), (1, lt(col, .15))]))
                for yy in range(int(1240 - h + 30), 1190, 62):
                    for xx in range(int(X + 18), int(X + w - 24), 42): c.rectangle(xx, yy, 20, 30); fill(c, (255, 222, 150), .55 if r.random() < .35 else .10)
                x += sg * (w + 8)
    floor(c, 1240, (88, 84, 98), (34, 34, 46)); [(poly(c, [(540 - 5 - k, 1240 + a), (540 + 5 + k, 1240 + a), (540 + 9 + k * 1.5, 1240 + b), (540 - 9 - k * 1.5, 1240 + b)]), fill(c, (246, 216, 130), .85)) for a, b, k in ((20, 60, 2), (100, 170, 5), (240, 350, 10), (450, 640, 18))]
def casa(c):
    c.rectangle(0, 0, W, H); fill(c, lin(0, 0, 0, 1260, [(0, (64, 60, 86)), (1, (112, 94, 104))])); rr(c, 300, 380, 480, 560, 10); fill(c, lin(0, 380, 0, 940, [(0, (120, 160, 210)), (1, (255, 214, 164))])); c.rectangle(532, 380, 16, 560); c.rectangle(300, 640, 480, 14); fill(c, (236, 228, 218))
    rr(c, 300, 380, 480, 560, 10); stroke(c, (236, 228, 218), 22)
    for sg in (-1, 1): c.move_to(540 + sg * 230, 340); c.curve_to(540 + sg * 250, 700, 540 + sg * 270, 900, 540 + sg * 250, 1040); c.line_to(540 + sg * 400, 1040); c.line_to(540 + sg * 400, 340); c.close_path(); fill(c, lin(540 + sg * 230, 0, 540 + sg * 400, 0, [(0, (164, 96, 84)), (1, (92, 50, 58))]))
    floor(c, 1260, (124, 88, 66), (54, 38, 36)); glow(c, 540, 700, 620, (255, 214, 160), .35); rr(c, 120, 1010, 840, 300, 60); vol(c, (70, 92, 118), 120, 1010, 840, 300)
def rh_sala(c):
    c.rectangle(0, 0, W, H); fill(c, lin(0, 0, 0, 1300, [(0, (58, 70, 92)), (1, (128, 136, 148))]))
    for i in range(5):
        X = 150 + i * 164; c.rectangle(X, 330, 124, 640); fill(c, lin(0, 330, 0, 970, [(0, (164, 196, 222)), (1, (232, 226, 206))]))
        for y in range(350, 970, 30): c.rectangle(X, y, 124, 10); fill(c, (90, 104, 126), .55)
    for sg in (-1, 1): rr(c, 540 + sg * 430 - 70, 900, 140, 400, 8); vol(c, (84, 92, 110), 540 + sg * 430 - 70, 900, 140, 400); [(rr(c, 540 + sg * 430 - 22, 960 + i * 110, 44, 10, 5), fill(c, (190, 196, 208))) for i in range(3)]
    floor(c, 1300, (92, 96, 110), (36, 40, 54)); glow(c, 540, 620, 620, (232, 240, 255), .30)
def fabrica(c):
    c.rectangle(0, 0, W, H); fill(c, lin(0, 0, 0, 1300, [(0, (46, 58, 78)), (1, (122, 134, 148))]))
    for i in range(4): X = 110 + i * 226; c.rectangle(X, 270, 180, 250); fill(c, lin(0, 270, 0, 520, [(0, (176, 206, 226)), (1, (240, 230, 200))])); c.rectangle(X + 86, 270, 8, 250); c.rectangle(X, 390, 180, 8); fill(c, (60, 72, 92))
    c.rectangle(0, 180, W, 34); fill(c, (222, 160, 50)); c.rectangle(0, 214, W, 10); fill(c, (120, 84, 26))
    for x, w, h, col in ((40, 270, 560, (70, 104, 132)), (770, 270, 640, (84, 110, 104))):
        rr(c, x, 1280 - h, w, h, 18); vol(c, col, x, 1280 - h, w, h); rr(c, x + 40, 1320 - h, w - 80, 130, 10); fill(c, (24, 32, 46)); [(ell(c, x + 70 + i * 62, 1500 - h, 17, 17), fill(c, cc)) for i, cc in enumerate(((214, 60, 54), (240, 190, 80), (60, 170, 100)))]; c.rectangle(x, 1240, w, 40)
        fill(c, (236, 180, 40)); [(poly(c, [(x + i * 60, 1280), (x + 26 + i * 60, 1280), (x + 48 + i * 60, 1240), (x + 22 + i * 60, 1240)]), fill(c, (30, 32, 40))) for i in range(4)]
    floor(c, 1280, (112, 118, 128), (44, 50, 64)); glow(c, 540, 700, 640, (255, 240, 210), .30)
def casa_noite(c):
    casa(c); c.rectangle(0, 0, W, H); fill(c, (14, 20, 52), .50); c.save(); rr(c, 300, 380, 480, 560, 10); c.clip(); c.rectangle(300, 380, 480, 560); fill(c, lin(0, 380, 0, 940, [(0, (16, 24, 58)), (1, (52, 64, 112))])); ell(c, 660, 520, 46, 46); fill(c, (250, 240, 206)); [(ell(c, 330 + (i * 97) % 420, 420 + (i * 61) % 330, 3, 3), fill(c, WHITE, .8)) for i in range(16)]; c.restore()
    c.rectangle(532, 380, 16, 560); c.rectangle(300, 640, 480, 14); fill(c, (150, 150, 170)); rr(c, 300, 380, 480, 560, 10); stroke(c, (150, 150, 170), 22); glow(c, 160, 760, 520, (255, 190, 100), .55)
def escritorio(c):
    c.rectangle(0, 0, W, H); fill(c, lin(0, 0, 0, 1300, [(0, (30, 26, 34)), (1, (66, 48, 42))])); r = np.random.default_rng(8)
    for sg in (-1, 1):
        x0 = 540 + (sg * 200 if sg > 0 else -200 - 340); rr(c, x0, 300, 340, 960, 6); fill(c, lin(x0, 0, x0 + 340, 0, [(0, (92, 58, 38)), (1, (64, 40, 28))]))
        for k in range(5):
            y = 330 + k * 186; c.rectangle(x0 + 16, y, 308, 160); fill(c, (30, 20, 18)); x = x0 + 22
            while x < x0 + 300:
                w = int(r.integers(16, 30)); h = int(r.integers(104, 146)); col = [(120, 34, 40), (34, 58, 98), (178, 134, 62), (44, 80, 66), (70, 50, 80)][int(r.integers(5))]; c.rectangle(x, y + 160 - h, w, h); fill(c, lin(x, 0, x + w, 0, [(0, lt(col, .12)), (1, lt(col, -.3))])); c.rectangle(x + 3, y + 160 - h + 18, w - 6, 4); fill(c, GOLD, .6); x += w + 2
    ell(c, 540, 390, 88, 88); fill(c, (16, 22, 40)); ell(c, 540, 390, 88, 88); stroke(c, GOLD, 5); ctext(c, 'JB', 540, 388, 80, GOLD, 700, True)
    for sg in (-1, 1): glow(c, 540 + sg * 190, 420, 380, (255, 190, 100), .42)
    floor(c, 1260, (92, 60, 42), (30, 20, 20)); glow(c, 540, 1300, 520, (255, 190, 110), .20)
def palco(c):
    c.rectangle(0, 0, W, H); fill(c, lin(0, 0, 0, H, [(0, (12, 18, 34)), (.62, (30, 42, 72)), (.66, (22, 30, 52)), (1, (7, 10, 20))])); glow(c, 540, 860, 760, (86, 112, 168), .50); glow(c, 540, 820, 420, (255, 206, 130), .20)
    c.save(); c.translate(540, 1270); c.scale(1, .17); c.set_source(rad(0, 0, 520, [(0, (255, 214, 150), .42), (1, (255, 214, 150), 0)])); c.arc(0, 0, 520, 0, 7); c.fill(); c.restore()
# ---------- texto ----------
_t = {}
def font(w, s, serif=False): return ImageFont.truetype((FP if serif else FM) % w, s)
def text(lines, size, y, col=WHITE, hi=(), maxw=W - 300, w=800, shadow=True, serif=False, hicol=GOLD):
    """camada RGBA pré-multiplicada; hi = palavras em dourado; margem mínima de 150 px"""
    k = (tuple(lines), size, y, col, tuple(hi), w, serif, maxw)
    if k in _t: return _t[k]
    while max(font(w, size, serif).getlength(l) for l in lines) > maxw: size -= 2
    f = font(w, size, serif); lh = int(size * 1.16); im = Image.new("RGBA", (W, lh * len(lines) + 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im); sh = im.copy(); q = ImageDraw.Draw(sh)
    for i, l in enumerate(lines):
        x = (W - f.getlength(l)) / 2; yy = 80 + i * lh; q.text((x, yy + 6), l, font=f, fill=(4, 6, 16, 245), stroke_width=5, stroke_fill=(4, 6, 16, 245))
        for word in l.split(" "): d.text((x, yy), word, font=f, fill=(hicol if norm(word) in [norm(h) for h in hi] else col) + (255,)); x += f.getlength(word + " ")
    if shadow: sh = sh.filter(ImageFilter.GaussianBlur(15)); sh.alpha_composite(im); im = sh
    a = np.asarray(im).astype(np.float32); al = a[..., 3:] / 255; _t[k] = ((a[..., 2::-1] * al), al, int(y - lh * len(lines) / 2 - 80)); return _t[k]
def paste(f, lay, a=1., dy=0, sc=1.):
    c, al, y = lay
    if sc != 1.: M = cv2.getRotationMatrix2D((W / 2, c.shape[0] / 2), 0, sc); c = cv2.warpAffine(c, M, (W, c.shape[0])); al = cv2.warpAffine(al, M, (W, c.shape[0]))[..., None]
    y = int(y + dy); y0, y1 = max(0, y), min(H, y + c.shape[0]); s = slice(y0 - y, y1 - y); r = f[y0:y1].astype(np.float32); f[y0:y1] = np.clip(r * (1 - al[s] * a) + c[s] * a, 0, 255).astype(np.uint8)
def norm(s): return "".join(ch for ch in unicodedata.normalize("NFD", s.lower()) if ch.isalnum())
def ctext(c, s, x, y, size, col, w=800, serif=False, a=1):
    """texto dentro da cena (placas, papéis)"""
    k = ("c", s, size, col, w, serif)
    if k not in _t:
        q = 3 if size < 90 else 2; f = font(w, int(size * q), serif); L = int(f.getlength(s)) + 20; im = Image.new("RGBA", (L, int(size * q * 1.5)), col + (0,)); ImageDraw.Draw(im).text((L / 2, im.height / 2), s, font=f, fill=col + (255,), anchor="mm")
        v = np.asarray(im).astype(np.float32); v[..., :3] *= v[..., 3:] / 255; v = v[..., [2, 1, 0, 3]].astype(np.uint8).copy(); _t[k] = (cairo.ImageSurface.create_for_data(bytearray(v.tobytes()), cairo.FORMAT_ARGB32, L, im.height, L * 4), L, im.height, q)
    s_, L, h, q = _t[k]; c.save(); c.translate(x - L / q / 2, y - h / q / 2); c.scale(1 / q, 1 / q); c.set_source_surface(s_, 0, 0); c.paint_with_alpha(a); c.restore()
# ---------- acabamento ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
_v = 1 - .40 * np.clip(((xx - W / 2) / (W * .80)) ** 2 + ((yy - H * .45) / (H * .66)) ** 2, 0, 1); _v *= 1 - .34 * np.clip((yy - 1130) / 520, 0, 1)
VIG = cv2.merge([(_v * 255).astype(np.uint8)] * 3)
_x = np.arange(256) / 255.; _s = 1 / (1 + np.exp(-5.4 * (_x - .5))); _s = (_s - _s[0]) / (_s[-1] - _s[0]); _b = .6 * _x + .4 * _s
LUT = (np.clip(np.stack([_b * .93 + .040 * (1 - _x) ** 2, _b * .97 + .012 * (1 - _x) ** 2, _b * 1.04], 1), 0, 1) * 255).astype(np.uint8)[None]
GR = [cv2.resize(np.random.default_rng(i).integers(0, 9, (H // 2, W // 2), np.uint8), (W, H)) for i in range(5)]; GR = [cv2.merge([g] * 3) for g in GR]
def frame(setfn, draw, t, p, cam, blur=0, shake=0, flash=0, n=0, par=.55):
    """cam = (cx, cy, zoom); par = quanto o fundo acompanha o zoom (profundidade)"""
    cx, cy, z = cam; sx = shake * math.sin(t * 71); sy = shake * math.cos(t * 57); zb = 1 + (z - 1) * par; bx, by = 540 + (cx - 540) * par, 960 + (cy - 960) * par
    bx = cl(bx, W / 2 / zb, W - W / 2 / zb); by = cl(by, H / 2 / zb, H - H / 2 / zb)
    f = cv2.warpAffine(bg(setfn, blur), np.float32([[zb / K, 0, W / 2 - bx * zb + sx], [0, zb / K, H / 2 - by * zb + sy]]), (W, H), flags=cv2.INTER_AREA if zb < K else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a = np.empty((H, W, 4), np.uint8); a[..., :3] = f; a[..., 3] = 255; s = cairo.ImageSurface.create_for_data(memoryview(a.reshape(-1)), cairo.FORMAT_ARGB32, W, H, W * 4); c = cairo.Context(s)
    c.translate(W / 2 + sx * 1.3, H / 2 + sy * 1.3); c.scale(z, z); c.translate(-cx, -cy); draw(c, t, p); s.flush(); f = a[..., :3]
    b = cv2.GaussianBlur(cv2.resize(f, (W // 6, H // 6), interpolation=cv2.INTER_AREA), (0, 0), 9); f = cv2.addWeighted(f, .90, cv2.resize(b, (W, H)), .16, 0)   # brilho difuso de lente
    f = cv2.multiply(cv2.LUT(f, LUT), VIG, scale=1 / 255); f = cv2.subtract(cv2.add(f, GR[n % 5]), (4, 4, 4, 0))
    if flash > 0: f = cv2.addWeighted(f, 1 - flash, np.full_like(f, 255), flash, 0)
    return np.ascontiguousarray(f)
