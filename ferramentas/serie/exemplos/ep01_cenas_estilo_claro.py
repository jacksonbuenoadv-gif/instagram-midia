import os, sys, json, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import toon
from toon import Char, moto_img, vgrad, part, soft_shadow

W, H, FPS = 1080, 1920, 30
FD = "/home/claude/instagram-midia/ferramentas/node_modules/@fontsource/montserrat/files/montserrat-latin-%d-normal.woff"
_f = {}
def F(w, s):
    if (w, s) not in _f: _f[(w, s)] = ImageFont.truetype(FD % w, s)
    return _f[(w, s)]
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
_e = {}
def emoji(ch, size):
    if (ch, size) not in _e:
        im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((80, 80), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True, anchor="mm")
        im = im.crop(im.getbbox()); r = size / max(im.size)
        _e[(ch, size)] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _e[(ch, size)]

NAVY = (12, 22, 40); GOLD = (218, 168, 67); WHITE = (252, 252, 248); RED = (220, 50, 50); GREEN = (0, 150, 70)

def cl(x): return max(0.0, min(1.0, x))
def eo(t): t = cl(t); return 1 - (1 - t) ** 3
def eb(t):
    t = cl(t); c1 = 2.2; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

# ---------------- dados de voz ----------------
B = json.load(open("beats.json"))      # [{file, dur, words:[[w,s,e]], speaker}]
def env(path):
    with wave.open(path) as f:
        sr = f.getframerate(); a = np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(np.float32)
        if f.getnchannels() > 1: a = a.reshape(-1, f.getnchannels()).mean(1)
    hop = sr // FPS; n = len(a) // hop
    r = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(n)])
    r = r / (np.percentile(r, 95) or 1)
    r = np.convolve(r, [0.25, 0.5, 0.25], "same")
    return np.clip((r - 0.12) * 1.3, 0, 1)
for b in B: b["env"] = env(b["file"])
OFF = 0.25   # atraso da voz no início de cada cena
def mouth(b, t):
    i = int((t - OFF) * FPS)
    return float(b["env"][i]) if 0 <= i < len(b["env"]) else 0.0
def kt(b, key, default=0.3):
    import unicodedata
    def n(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum() and unicodedata.category(c) != "Mn")
    for w, s, e in b["words"]:
        if n(key) in n(w): return s + OFF
    return default

# ---------------- personagens e peças ----------------
JB, CA, RH = Char("jackson"), Char("carlos"), Char("rh")
MOTO = moto_img()
def blink(t, seed=0): return ((t + seed * 1.37) % 3.3) < 0.12

def put(img, sprite, cx, foot_y, scale=1.0, rot=0, alpha=1.0):
    sp = sprite
    if scale != 1.0: sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.BILINEAR)
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1: sp = sp.copy(); sp.putalpha(sp.getchannel("A").point(lambda v: int(v * alpha)))
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(foot_y - sp.height)))

# ---------------- cenários (pré-renderizados) ----------------
def office_rh():
    im = vgrad(W, H, (241, 233, 218), (226, 214, 194))
    d = ImageDraw.Draw(im)
    fl = vgrad(W, H - 1180, (204, 160, 112), (168, 122, 82)); im.alpha_composite(fl, (0, 1180))
    for k in range(9):
        y = 1180 + int((k / 9) ** 1.6 * (H - 1180)); d.line((0, y, W, y), fill=(150, 108, 72), width=2)
    d.rectangle((0, 1150, W, 1182), fill=(250, 246, 238)); d.line((0, 1182, W, 1182), fill=(190, 170, 140), width=3)
    # janela
    sky = vgrad(300, 340, (150, 200, 240), (210, 232, 250)); im.alpha_composite(sky, (110, 420))
    d.ellipse((150, 470, 260, 520), fill=(255, 255, 255)); d.ellipse((200, 450, 300, 510), fill=(255, 255, 255))
    d.rectangle((100, 410, 420, 770), outline=(250, 250, 250), width=16); d.line((260, 410, 260, 770), fill=(250, 250, 250), width=10)
    d.rectangle((90, 770, 430, 790), fill=(236, 230, 220))
    # estante
    sh = part((250, 520), (150, 104, 66), lambda dd, s: dd.rounded_rectangle((0, 0, 250 * s, 520 * s), radius=10 * s, fill=255), strength=0.3)
    im.alpha_composite(sh, (80, 640)); d = ImageDraw.Draw(im)
    cols = [(196, 64, 52), (52, 108, 170), (226, 170, 60), (70, 140, 90), (120, 80, 140)]
    for r in range(3):
        y = 660 + r * 165; d.rectangle((96, y + 140, 314, y + 152), fill=(120, 82, 50))
        x = 102
        for k in range(8):
            w_ = 20 + (k * 7) % 12; hh = 110 + (k * 13) % 30
            d.rectangle((x, y + 140 - hh, x + w_, y + 140), fill=cols[(k + r) % 5]); x += w_ + 4
    # planta
    vaso = part((110, 120), (230, 230, 226), lambda dd, s: dd.polygon([(0, 0), (110 * s, 0), (90 * s, 120 * s), (20 * s, 120 * s)], fill=255))
    for a in range(-60, 61, 24):
        lf = part((60, 170), (70, 150, 80), lambda dd, s: dd.ellipse((0, 0, 60 * s, 170 * s), fill=255))
        put(im, lf, 990 + a * 0.8, 1110, rot=-a * 0.7)
    im.alpha_composite(vaso, (935, 1060))
    return im
RH_BG = office_rh()
DESK = part((560, 290), (122, 84, 56), lambda d, s: d.rounded_rectangle((0, 0, 560 * s, 290 * s), radius=18 * s, fill=255), strength=0.35)
DESK_TOP = part((600, 50), (150, 108, 74), lambda d, s: d.rounded_rectangle((0, 0, 600 * s, 50 * s), radius=14 * s, fill=255), spec=0.2)
MON = part((200, 140), (40, 44, 52), lambda d, s: d.rounded_rectangle((0, 0, 200 * s, 140 * s), radius=12 * s, fill=255), spec=0.2)

def calendar(img, x, y, txt):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x, y, x + 190, y + 190), 14, fill=(255, 255, 255), outline=(210, 210, 210), width=3)
    d.rounded_rectangle((x, y, x + 190, y + 56), 14, fill=(214, 52, 52)); d.rectangle((x, y + 36, x + 190, y + 56), fill=(214, 52, 52))
    for k in (40, 150): d.rounded_rectangle((x + k - 6, y - 16, x + k + 6, y + 18), 5, fill=(90, 90, 90))
    d.text((x + 95, y + 125), txt, font=F(900, 54), fill=(40, 40, 50), anchor="mm")

def street_bg():
    im = vgrad(W, H, (255, 190, 140), (150, 196, 236))
    im = Image.fromarray(np.asarray(im)[::-1].copy(), "RGBA")   # céu: azul em cima, laranja no horizonte
    d = ImageDraw.Draw(im)
    sun = Image.new("RGBA", (500, 500), (0, 0, 0, 0)); ImageDraw.Draw(sun).ellipse((150, 150, 350, 350), fill=(255, 226, 150, 255))
    im.alpha_composite(sun.filter(ImageFilter.GaussianBlur(10)), (560, 520))
    return im
SKY = street_bg()
def city_layer(width):
    im = Image.new("RGBA", (width, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(im); rng = np.random.default_rng(5); x = 0
    while x < width:
        w_ = int(rng.integers(120, 220)); h_ = int(rng.integers(260, 620)); c = tuple(int(v) for v in rng.integers(120, 170, 3))
        c = (c[0] - 20, c[1] - 10, c[2] + 20)
        d.rectangle((x, 700 - h_, x + w_, 700), fill=c)
        for yy in range(700 - h_ + 30, 680, 60):
            for xx in range(x + 20, x + w_ - 30, 50): d.rectangle((xx, yy, xx + 26, yy + 34), fill=(255, 226, 160) if rng.random() < 0.35 else (c[0] + 25, c[1] + 25, c[2] + 25))
        x += w_ + int(rng.integers(6, 30))
    return im
CITY = city_layer(4000)
def street(t_scroll):
    img = SKY.copy()
    off = int(t_scroll * 120) % 2000
    img.alpha_composite(CITY, (-off, 520))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 1220, W, 1300), fill=(200, 196, 190)); d.rectangle((0, 1296, W, 1310), fill=(150, 146, 140))
    rd = vgrad(W, H - 1310, (78, 80, 88), (52, 54, 60)); img.alpha_composite(rd, (0, 1310))
    so = int(t_scroll * 700) % 260
    for x in range(-260, W + 260, 260): d.rounded_rectangle((x - so, 1560, x - so + 150, 1580), 8, fill=(250, 220, 90))
    return img

def office_jb():
    im = vgrad(W, H, (236, 230, 220), (222, 214, 200)); d = ImageDraw.Draw(im)
    fl = vgrad(W, H - 1220, (120, 128, 140), (90, 96, 108)); im.alpha_composite(fl, (0, 1220))
    d.rectangle((0, 1190, W, 1222), fill=(250, 248, 242))
    # quadro "JB"
    fr = part((260, 200), (30, 40, 62), lambda dd, s: dd.rounded_rectangle((0, 0, 260 * s, 200 * s), radius=10 * s, fill=255), spec=0.1)
    im.alpha_composite(fr, (100, 400)); d = ImageDraw.Draw(im)
    d.rectangle((118, 418, 342, 582), outline=GOLD, width=4)
    d.text((230, 480), "JB", font=F(900, 70), fill=GOLD, anchor="mm"); d.text((230, 542), "ADVOGADOS", font=F(700, 20), fill=GOLD, anchor="mm")
    return im
JB_BG = office_jb()

# ---------------- elementos gráficos ----------------
def panel_title(img, lines, t0, t, y=200, color=WHITE, hl=None, size=76):
    p = eb((t - t0) / 0.35)
    if p <= 0: return
    f = F(900, size); lh = int(size * 1.12)
    wmax = max(ImageDraw.Draw(img).textlength(l, font=f) for l in lines)
    pw, ph = wmax + 90, lh * len(lines) + 60
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0 = (W - pw) / 2
    d.rounded_rectangle((x0, y, x0 + pw, y + ph), 30, fill=(12, 22, 40, 235), outline=GOLD, width=5)
    for i, l in enumerate(lines):
        d.text((W / 2, y + 30 + lh * i + lh / 2), l, font=f, fill=(hl if (hl and i == len(lines) - 1) else color), anchor="mm")
    sc = 0.6 + 0.4 * p
    lay = lay.resize((int(W * sc), int(H * sc)), Image.BILINEAR)
    cy = y + ph / 2
    img.alpha_composite(lay, (int(W / 2 - W * sc / 2), int(cy - cy * sc)))

def bubble(img, text, x, y, t0, t, tail=(0, 1), size=64, sub=None):
    p = eb((t - t0) / 0.3)
    if p <= 0: return
    f = F(900, size); d0 = ImageDraw.Draw(img)
    tw = d0.textlength(text, font=f); bw = tw + 80; bh = size + 60 + (44 if sub else 0)
    if sub: bw = max(bw, d0.textlength(sub, font=F(700, 34)) + 70)
    lay = Image.new("RGBA", (int(bw + 60), int(bh + 80)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((10, 10, bw + 10, bh + 10), 36, fill=(255, 255, 255), outline=(30, 30, 40), width=5)
    tx = bw / 2 + 10 + tail[0] * bw * 0.25
    d.polygon([(tx - 22, bh + 6), (tx + 22, bh + 6), (tx - tail[0] * 30, bh + 60)], fill=(255, 255, 255), outline=(30, 30, 40))
    d.line((tx - 20, bh + 8, tx + 20, bh + 8), fill=(255, 255, 255), width=8)
    d.text((bw / 2 + 10, 10 + 30 + size / 2), text, font=f, fill=(30, 30, 40), anchor="mm")
    if sub: d.text((bw / 2 + 10, 10 + 30 + size + 30), sub, font=F(700, 34), fill=(110, 110, 120), anchor="mm")
    sc = 0.3 + 0.7 * p
    lay = lay.resize((max(1, int(lay.width * sc)), max(1, int(lay.height * sc))), Image.BILINEAR)
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height)))

def stamp(img, text, x, y, t0, t, color=RED, rot=-10, size=110):
    p = (t - t0) / 0.22
    if p <= 0: return
    sc = 1 + 1.4 * (1 - eo(p))
    f = F(900, size); tw = ImageDraw.Draw(img).textlength(text, font=f)
    lay = Image.new("RGBA", (int(tw + 100), size + 90), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((10, 10, tw + 90, size + 80), 22, outline=color, width=12, fill=(255, 255, 255, 215))
    d.text((tw / 2 + 50, size / 2 + 45), text, font=f, fill=color, anchor="mm")
    lay = lay.rotate(rot, expand=True, resample=Image.BICUBIC)
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc)), Image.BILINEAR)
    if p < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * cl(p * 1.5))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

def tile(img, emo, label, x, y, t0, t, w=380, h=120, check=False):
    p = eb((t - t0) / 0.3)
    if p <= 0: return
    lay = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((10, 10, w + 10, h + 10), 26, fill=(255, 255, 255, 245), outline=GOLD, width=4)
    if emo: e = emoji(emo, 70); lay.alpha_composite(e, (40, int(10 + h / 2 - e.height / 2)))
    f = F(800, 44)
    while d.textlength(label, font=f) > w - (150 if emo else 60) - (80 if check else 0) and f.size > 26: f = F(800, f.size - 2)
    d.text((130 if emo else 40, 10 + h / 2), label, font=f, fill=NAVY, anchor="lm")
    if check:
        cx = w - 40; cy = 10 + h / 2
        d.ellipse((cx - 28, cy - 28, cx + 28, cy + 28), fill=GREEN); d.line((cx - 13, cy, cx - 3, cy + 11, cx + 15, cy - 11), fill=WHITE, width=7, joint="curve")
    sc = 0.5 + 0.5 * p
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc)), Image.BILINEAR)
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * cl(p * 1.6))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2 + (1 - p) * 40)))

def chip(img, emo, text, x, y, t0, t, fill=(12, 22, 40, 230), fg=WHITE, size=40):
    p = eb((t - t0) / 0.3)
    if p <= 0: return
    f = F(800, size); d0 = ImageDraw.Draw(img); tw = d0.textlength(text, font=f)
    ew = (size + 16) if emo else 0
    w = tw + ew + 70; h = size + 40
    lay = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h / 2, fill=fill, outline=GOLD, width=3)
    if emo: e = emoji(emo, size + 6); lay.alpha_composite(e, (32, int(h / 2 - e.height / 2)))
    d.text((35 + ew, h / 2), text, font=f, fill=fg, anchor="lm")
    sc = 0.6 + 0.4 * p; lay = lay.resize((int(w * sc), int(h * sc)), Image.BILINEAR)
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

def burst(img, x, y, t0, t, text="PÁ!"):
    p = (t - t0) / 0.5
    if p <= 0 or p > 2.4: return
    s = eb(min(1, p)); lay = Image.new("RGBA", (520, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pts = []
    for k in range(24):
        a = k * math.pi / 12; r = (240 if k % 2 == 0 else 140)
        pts.append((260 + math.cos(a) * r, 260 + math.sin(a) * r))
    d.polygon(pts, fill=(255, 214, 60), outline=(220, 60, 40)); d.text((260, 260), text, font=F(900, 110), fill=(220, 50, 40), anchor="mm", stroke_width=6, stroke_fill=WHITE)
    lay = lay.resize((max(1, int(520 * s)), max(1, int(520 * s))), Image.BILINEAR)
    if p > 1.8: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * cl((2.4 - p) / 0.6))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

# ---------------- legendas (palavra a palavra) ----------------
def chunks(words):
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or w[0][-1] in ".,:?!": out.append(cur); cur = []
    if cur: out.append(cur)
    return out
def captions(img, b, t):
    cur = None
    for c in b["_ch"]:
        if c[0][1] + OFF <= t: cur = c
    if cur is None or t > cur[-1][2] + OFF + 0.5: return
    d = ImageDraw.Draw(img); words = [w.upper() for w, s, e in cur]
    f = F(900, 78)
    while d.textlength(" ".join(words), font=f) > W - 180: f = F(900, f.size - 4)
    sp = d.textlength(" ", font=f); ws = [d.textlength(w, font=f) for w in words]; tw = sum(ws) + sp * (len(ws) - 1)
    pop = eb((t - cur[0][1] - OFF) / 0.18); y = 1580 + (1 - pop) * 16; x = W / 2 - tw / 2
    for (w, s, e), wd, txt in zip(cur, ws, words):
        act = s + OFF <= t < e + OFF + 0.05
        d.text((x, y), txt, font=f, fill=(255, 205, 60) if act else WHITE, anchor="lm", stroke_width=9, stroke_fill=(10, 14, 24))
        x += wd + sp

def chrome(img):
    d = ImageDraw.Draw(img)
    d.text((W - 40, H - 40), "@jacksonbueno.adv", font=F(700, 26), fill=(255, 255, 255, 150), anchor="rb", stroke_width=2, stroke_fill=(0, 0, 0, 90))

# ---------------- cenas ----------------
def rh_scene(t, b, carlos_x=270, carlos_mood="triste", rh_talk=False, rh_mood="firme", cal="DIA 2", walk=None):
    img = RH_BG.copy(); calendar(img, 520, 420, cal)
    # RH atrás da mesa
    rhs = RH.render(mouth=mouth(b, t) if rh_talk else 0, blink=blink(t, 1), mood=rh_mood, bob=math.sin(t * 2) * 3, armL=8, armR=8)
    put(img, rhs, 780, 1260, 1.05)
    put(img, MON, 640, 1080); d = ImageDraw.Draw(img); d.rectangle((630, 1080, 650, 1110), fill=(60, 60, 66))
    img.alpha_composite(DESK_TOP, (480, 1090)); img.alpha_composite(DESK, (500, 1130))
    # Carlos
    cx = carlos_x; legs = (0, 0); bob = math.sin(t * 2.2) * 3
    if walk:
        t0, t1, xa = walk; p = cl((t - t0) / (t1 - t0)); cx = xa + (carlos_x - xa) * eo(p)
        if p < 1: s = math.sin(t * 12) * 22; legs = (s, -s); bob = abs(math.sin(t * 12)) * -10
    cs = CA.render(blink=blink(t), mood=carlos_mood, sling=True, legL=legs[0], legR=legs[1], bob=bob, armL=6, look=14)
    put(img, cs, cx, 1520, 1.25)
    return img

def S0(t, b):   # gancho
    img = rh_scene(t, b, rh_mood="firme")
    bubble(img, "FOI NA RUA.", 800, 760, 0.35, t, tail=(0.4, 1))
    panel_title(img, ["ACIDENTE NO CAMINHO", "DO TRABALHO?"], 0.05, t, y=150, hl=(255, 205, 60), size=70)
    return img

MOTO_R = None
def S1(t, b):   # a história: queda de moto
    tc = kt(b, "caiu", 4.0)
    img = street(min(t, tc))
    d = ImageDraw.Draw(img)
    chip(img, "⏰", "6h DA MANHÃ", W / 2, 250, 0.2, t)
    if t < tc:
        x = -300 + (W / 2 + 40 + 300) * eo(cl((t - 0.2) / 2.2))
        bounce = math.sin(t * 18) * 3
        rider = CA.render(armL=-55, armR=-55, blink=blink(t), mood="neutro", upper_only=True, bob=0)
        rider = rider.crop((0, 0, rider.width, 520))
        put(img, rider, x - 10, 1430 + bounce, 0.95)
        put(img, MOTO, x, 1580 + bounce, 1.15)
    else:
        p = eo(cl((t - tc) / 0.45))
        x = W / 2 + 40 + 220 * p
        put(img, MOTO, x + 80, 1600, 1.15, rot=-(70 * p))
        burst(img, W / 2 + 80, 1250, tc, t)
        if t > tc + 0.5:
            cs = CA.render(blink=blink(t), mood="dor", sling=t > kt(b, "braço", tc + 1.2), armL=10)
            put(img, cs, 300, 1600, 1.15)
            if t > kt(b, "braço", tc + 1.2):
                ring = (t - kt(b, "braço", 0)) * 2 % 1
                d = ImageDraw.Draw(img); r = 60 + 50 * ring
                d.ellipse((380 - r, 1210 - r, 380 + r, 1210 + r), outline=(230, 40, 40, int(255 * (1 - ring))), width=8)
    return img

def S2(t, b):
    img = rh_scene(t, b, walk=(0.0, 1.6, -200), rh_mood="neutro")
    tile(img, "📄", "ATESTADO MÉDICO", 300, 640, kt(b, "atestado", 1.4), t, w=440)
    return img

def S3(t, b):
    img = rh_scene(t, b, rh_talk=True, rh_mood="firme")
    bubble(img, "FOI NA RUA.", 800, 760, 0.15, t, tail=(0.4, 1), sub="Não é acidente de trabalho")
    return img

def S4(t, b):
    img = rh_scene(t, b, rh_mood="neutro", carlos_mood="neutro")
    te = kt(b, "errado", 0.3)
    p = eo(cl((t - 0.0) / 0.5)); jx = W + 250 - (W + 250 - 820) * p
    js = JB.render(mouth=mouth(b, t), blink=blink(t, 2), mood="firme" if t < te + 1.2 else "neutro", armR=60 if t > te else 15,
                   armL=12, bob=math.sin(t * 2.4) * 3)
    put(img, js, jx, 1700, 1.18)
    stamp(img, "ERRADO!", 560, 700, te, t, rot=-8)
    tl = kt(b, "lei", 1.6)
    if t > tl:
        panel_title(img, ["PELA LEI, TAMBÉM É", "ACIDENTE DE TRABALHO"], tl, t, y=150, hl=(255, 205, 60), size=64)
        chip(img, None, "Lei 8.213/91, art. 21, IV, d", W / 2, 440, tl + 0.4, t, size=30)
    return img

def jb_scene(t, b, x=300, armR=15):
    img = JB_BG.copy()
    js = JB.render(mouth=mouth(b, t), blink=blink(t, 2), armR=armR + math.sin(t * 3) * 6, armL=12, bob=math.sin(t * 2.4) * 3)
    put(img, js, x, 1560, 1.25)
    return img

def S5(t, b):
    img = jb_scene(t, b, armR=55)
    chip(img, None, "VALE QUALQUER TRANSPORTE", W / 2, 230, 0.1, t, size=40)
    items = [("🏍️", "MOTO", "moto"), ("🚗", "CARRO", "carro"), ("🚌", "ÔNIBUS", "ônibus"), ("🚶", "A PÉ", "pé")]
    for i, (e, l, k) in enumerate(items):
        tile(img, e, l, 790, 470 + i * 160, kt(b, k, 0.5 + i * 0.6), t, w=400, h=130)
    tile(img, "✅", "ATÉ COM MOTO SUA", 720, 1130, kt(b, "sua", 3.5), t, w=560, h=130)
    return img

def S6(t, b):
    img = jb_scene(t, b, armR=60)
    chip(img, None, "SEUS DIREITOS", W / 2, 230, 0.1, t, size=40)
    tile(img, "📝", "A EMPRESA EMITE A CAT", 700, 560, kt(b, "CAT", 0.6), t, w=600, h=150)
    tile(img, "🛡️", "12 MESES DE ESTABILIDADE", 700, 760, kt(b, "doze", 3.0), t, w=600, h=150)
    chip(img, "⏳", "se ficou afastado + de 15 dias", 700, 900, kt(b, "afastado", 2.4), t, size=30, fill=(255, 255, 255, 240), fg=NAVY)
    return img

def S7(t, b):
    img = jb_scene(t, b, armR=60)
    chip(img, "📂", "GUARDE AS PROVAS", W / 2, 230, 0.1, t, size=40)
    for i, (e, l, k) in enumerate([("🚓", "BOLETIM DE OCORRÊNCIA", "boletim"), ("🏥", "ATESTADOS", "atestados"), ("⏰", "HORÁRIO DO TRAJETO", "horário")]):
        tile(img, e, l, 700, 540 + i * 180, kt(b, k, 0.5 + i), t, w=620, h=150, check=True)
    return img

def S8(t, b):
    img = JB_BG.copy()
    js = JB.render(mouth=mouth(b, t), blink=blink(t, 2), armR=150 + math.sin(t * 9) * 18, armL=12, bob=math.sin(t * 2.4) * 3)
    put(img, js, W / 2, 1250, 1.1)
    panel_title(img, ["ACONTECEU COM VOCÊ?"], 0.1, t, y=170, size=64, color=(255, 205, 60))
    tw = kt(b, "whatsapp", 1.2)
    p = eb((t - tw) / 0.35)
    if p > 0:
        pul = 1 + 0.04 * math.sin(t * 7)
        lay = Image.new("RGBA", (760, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rounded_rectangle((0, 0, 759, 149), 75, fill=(37, 180, 90))
        e = emoji("💬", 70); lay.alpha_composite(e, (60, 40))
        d.text((420, 75), "FALE COM O ESCRITÓRIO", font=F(900, 42), fill=WHITE, anchor="mm")
        sc = (0.5 + 0.5 * p) * pul; lay = lay.resize((int(760 * sc), int(150 * sc)), Image.BILINEAR)
        img.alpha_composite(lay, (int(W / 2 - lay.width / 2), int(1330 - lay.height / 2)))
    chip(img, "🔗", "link no perfil", W / 2, 1460, kt(b, "link", 2.5), t, size=34)
    d = ImageDraw.Draw(img); d.text((W / 2, 1750), "jacksonbueno.adv.br", font=F(800, 40), fill=NAVY, anchor="mm")
    return img

SCENES = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
TAIL = [0.35, 0.5, 0.25, 0.45, 0.4, 0.35, 0.35, 0.35, 2.0]

def build(preview=False):
    t_acc = 0; files = []
    for i, b in enumerate(B):
        b["_ch"] = chunks(b["words"]); b["T"] = OFF + b["dur"] + TAIL[i]; b["start"] = t_acc; t_acc += b["T"]
    total = t_acc
    def frame(i, t):
        b = B[i]; img = SCENES[i](t, b)
        z = 1.0 + 0.03 * (t / b["T"])   # zoom lento
        if i > 0 and t < 0.16: z += 0.07 * (1 - eo(t / 0.16))
        if z != 1.0:
            sw, sh = int(W * z), int(H * z)
            img = img.resize((sw, sh), Image.BILINEAR).crop(((sw - W) // 2, (sh - H) // 2, (sw - W) // 2 + W, (sh - H) // 2 + H))
        if i != 8: captions(img, b, t)
        chrome(img); return img.convert("RGB")
    if preview:
        os.makedirs("prev", exist_ok=True)
        for i, b in enumerate(B):
            for fr in (0.3, 0.85): frame(i, b["T"] * fr).resize((540, 960)).save(f"prev/s{i}_{int(fr*100)}.jpg", quality=80)
        print("total", total); return
    os.makedirs("out", exist_ok=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "out/video.mp4"], stdin=subprocess.PIPE)
    for i, b in enumerate(B):
        n = int(round(b["T"] * FPS))
        for k in range(n): pr.stdin.write(frame(i, k / FPS).tobytes())
        print("cena", i, flush=True)
    pr.stdin.close(); pr.wait()
    ev = []
    def at(i, key, kind, d=0.3): ev.append((kind, B[i]["start"] + kt(B[i], key, d)))
    for i in range(1, len(B)): ev.append(("whoosh", B[i]["start"]))
    ev.append(("pop", B[0]["start"] + 0.35)); at(1, "caiu", "crash", 4.0); at(2, "atestado", "pop", 1.4); ev.append(("pop", B[3]["start"] + 0.15))
    at(4, "errado", "thump"); at(4, "lei", "pop", 1.6)
    for k in ("moto", "carro", "ônibus", "pé", "sua"): at(5, k, "pop")
    for k in ("CAT", "doze"): at(6, k, "pop")
    for k in ("boletim", "atestados", "horário"): at(7, k, "ding")
    at(8, "whatsapp", "pop", 1.2)
    json.dump({"beats": [{"file": b["file"], "start": b["start"], "T": b["T"]} for b in B], "events": ev, "total": t_acc, "off": OFF}, open("out/timeline.json", "w"))
    frame(0, 1.6).save("out/capa.jpg", quality=92)
    print("total", total)

if __name__ == "__main__":
    build(preview="--preview" in sys.argv)
