import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
__file__ = _os.path.join(_HERE, "motor.py")
exec(open(__file__).read())

PFD = REPO + "/ferramentas/node_modules/@fontsource/playfair-display/files/playfair-display-latin-%d-%s.woff"
_pf = {}
def PF(w, s, it=False):
    k = (w, s, it)
    if k not in _pf: _pf[k] = ImageFont.truetype(PFD % (w, "italic" if it else "normal"), s)
    return _pf[k]
TOGA = (15, 22, 36); BG0 = (8, 13, 25); PERG = (251, 248, 242); MUTED = (150, 156, 170); WGREEN = (0, 99, 54)

# ---------- fundo da marca ----------
def brand_bg():
    im = vgrad(W, H, (16, 24, 40), (9, 14, 26))
    glow = Image.new("RGBA", (900, 900), (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse((150, 150, 750, 750), fill=(60, 74, 104, 90))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(120)), (500, -380))
    d = ImageDraw.Draw(im)
    # selo JB
    d.ellipse((70, 80, 146, 156), outline=GOLD, width=3)
    d.text((108, 118), "JB", font=PF(700, 34), fill=GOLD, anchor="mm")
    d.text((168, 104), "Jackson Bueno Advogados", font=PF(700, 36), fill=WHITE, anchor="lm")
    d.text((170, 142), "D I R E I T O   D O   A C I D E N T A D O", font=F(700, 17), fill=GOLD, anchor="lm")
    d.text((90, 1840), "@jacksonbueno.adv", font=F(500, 26), fill=MUTED, anchor="lm")
    d.text((W - 90, 1840), "jacksonbueno.adv.br", font=F(700, 26), fill=GOLD, anchor="rm")
    return im
BRAND = brand_bg()
SX0, SY0, SX1, SY1 = 60, 590, 1020, 1430       # palco
CROP = (0, 500, 1080, 1445)                      # região da cena desenhada em 1080x1920 que entra no palco
SMASK = Image.new("L", (SX1 - SX0, SY1 - SY0), 0); ImageDraw.Draw(SMASK).rounded_rectangle((0, 0, SX1 - SX0 - 1, SY1 - SY0 - 1), 40, fill=255)

def parse(text):
    out, it, buf = [], False, ""
    for ch in text:
        if ch == "*":
            if buf: out.append((buf, it)); buf = ""
            it = not it
        else: buf += ch
    if buf: out.append((buf, it))
    words = []
    for seg, it_ in out:
        for k, w in enumerate(seg.split(" ")):
            if w: words.append((w, it_))
    return words

def title(img, text, t0, t, kicker=None, size=80, y=220):
    p = eo((t - t0) / 0.5)
    if p <= 0: return
    lay = Image.new("RGBA", (W, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    yy = 0
    if kicker:
        f = F(700, 22); tw = d.textlength(" ".join(kicker), font=f)
        d.rounded_rectangle((90, 0, 90 + tw + 56, 48), 24, outline=GOLD, width=2)
        d.text((118, 24), " ".join(kicker), font=f, fill=GOLD, anchor="lm"); yy = 80
    words = parse(text); lines = [[]]; x = 0; maxw = W - 180
    for w, it in words:
        f = PF(800, size, it); ww_ = d.textlength(w + " ", font=f)
        if x + ww_ > maxw and lines[-1]: lines.append([]); x = 0
        lines[-1].append((w, it)); x += ww_
    for ln in lines:
        x = 90
        for w, it in ln:
            f = PF(800, size, it); d.text((x, yy + size * 0.5), w, font=f, fill=GOLD if it else WHITE, anchor="lm"); x += d.textlength(w + " ", font=f)
        yy += int(size * 1.15)
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * p)))
    img.alpha_composite(lay, (0, int(y + (1 - p) * 30)))

def stage(img, scene):
    sc = scene.crop(CROP).resize((SX1 - SX0, SY1 - SY0), Image.BILINEAR)
    img.paste(sc.convert("RGB"), (SX0, SY0), SMASK)
    ImageDraw.Draw(img).rounded_rectangle((SX0, SY0, SX1, SY1), 40, outline=GOLD, width=3)

def btile(img, emo, label, x, y, t0, t, w=560, h=130, mark=None):
    p = eb((t - t0) / 0.3)
    if p <= 0: return
    lay = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((10, 10, w + 10, h + 10), 24, fill=(15, 22, 36, 240), outline=GOLD, width=3)
    if emo: e = emoji(emo, 66); lay.alpha_composite(e, (38, int(10 + h / 2 - e.height / 2)))
    f = F(800, 42); lim = w - (140 if emo else 60) - (80 if mark else 0)
    while d.textlength(label, font=f) > lim and f.size > 24: f = F(800, f.size - 2)
    d.text((125 if emo else 40, 10 + h / 2), label, font=f, fill=WHITE, anchor="lm")
    if mark:
        cx = w - 40; cy = 10 + h / 2; col = (46, 160, 90) if mark == "ok" else (220, 70, 60)
        d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=col)
        if mark == "ok": d.line((cx - 12, cy, cx - 3, cy + 10, cx + 14, cy - 10), fill=WHITE, width=7, joint="curve")
        else: d.line((cx - 10, cy - 10, cx + 10, cy + 10), fill=WHITE, width=7); d.line((cx - 10, cy + 10, cx + 10, cy - 10), fill=WHITE, width=7)
    sc = 0.5 + 0.5 * p; lay = lay.resize((int(lay.width * sc), int(lay.height * sc)), Image.BILINEAR)
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * cl(p * 1.6))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2 + (1 - p) * 40)))

def captions2(img, b, t):
    cur = None
    for c in b["_ch"]:
        if c[0][1] + OFF <= t: cur = c
    if cur is None or t > cur[-1][2] + OFF + 0.5: return
    d = ImageDraw.Draw(img); words = [w for w, s, e in cur]
    f = F(800, 62)
    while d.textlength(" ".join(words), font=f) > W - 180: f = F(800, f.size - 4)
    sp = d.textlength(" ", font=f); ws = [d.textlength(w, font=f) for w in words]; tw = sum(ws) + sp * (len(ws) - 1)
    pop = eb((t - cur[0][1] - OFF) / 0.18); y = 1540 + (1 - pop) * 14; x = W / 2 - tw / 2
    for (w, s, e), wd, txt in zip(cur, ws, words):
        act = s + OFF <= t < e + OFF + 0.05
        d.text((x, y), txt, font=f, fill=GOLD if act else WHITE, anchor="lm")
        x += wd + sp

def src(img, text, t0, t):
    p = eo((t - t0) / 0.4)
    if p > 0:
        lay = Image.new("RGBA", (W, 50), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((W / 2, 25), text, font=F(600, 26), fill=GOLD, anchor="mm")
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * p))); img.alpha_composite(lay, (0, 1640))

# ---------- cenários (1080x1920, entram recortados no palco) ----------
def factory_bg():
    im = vgrad(W, H, (92, 106, 128), (64, 76, 96)); d = ImageDraw.Draw(im)
    fl = vgrad(W, H - 1250, (156, 158, 160), (112, 114, 118)); im.alpha_composite(fl, (0, 1250))
    for x in range(-100, W + 100, 80): d.polygon([(x, 1210), (x + 40, 1210), (x + 80, 1250), (x + 40, 1250)], fill=(30, 30, 30))
    d.rectangle((0, 1210, W, 1250), outline=None);
    for x in range(0, W, 80): d.polygon([(x, 1210), (x + 40, 1210), (x + 80, 1250), (x + 40, 1250)], fill=(240, 196, 30))
    for x in range(40, W, 80): d.polygon([(x, 1210), (x + 40, 1210), (x + 80, 1250), (x + 40, 1250)], fill=(30, 30, 30))
    # janelas altas
    for x in (140, 420, 700):
        d.rectangle((x, 560, x + 200, 760), fill=(170, 196, 220)); d.line((x + 100, 560, x + 100, 760), fill=(70, 82, 100), width=8); d.rectangle((x, 560, x + 200, 760), outline=(70, 82, 100), width=8)
    # máquina
    mb = part((420, 520), (110, 124, 140), lambda dd, s: dd.rounded_rectangle((0, 0, 420 * s, 520 * s), radius=24 * s, fill=255), strength=0.35, spec=0.15)
    im.alpha_composite(mb, (600, 760)); d = ImageDraw.Draw(im)
    gear = part((200, 200), (190, 196, 204), lambda dd, s: [dd.ellipse((20 * s, 20 * s, 180 * s, 180 * s), fill=255)] + [dd.rectangle(((100 + 90 * math.cos(a) - 18) * s, (100 + 90 * math.sin(a) - 18) * s, (100 + 90 * math.cos(a) + 18) * s, (100 + 90 * math.sin(a) + 18) * s), fill=255) for a in [k * math.pi / 4 for k in range(8)]], spec=0.4)
    im.alpha_composite(gear, (700, 840)); d = ImageDraw.Draw(im); d.ellipse((780, 920, 820, 960), fill=(70, 76, 86))
    d.rounded_rectangle((640, 1080, 980, 1130), 10, fill=(40, 44, 52))
    for k in range(5): d.polygon([(650 + k * 66, 1180), (690 + k * 66, 1180), (670 + k * 66, 1220)], fill=(240, 196, 30))
    d.ellipse((930, 790, 980, 840), fill=(220, 50, 40))
    return im
FAC = factory_bg()

def office_jb2(frame=True):
    im = vgrad(W, H, (246, 240, 228), (230, 222, 206)); d = ImageDraw.Draw(im)
    fl = vgrad(W, H - 1220, (120, 84, 58), (86, 58, 40)); im.alpha_composite(fl, (0, 1220))
    for k in range(8):
        y = 1220 + int((k / 8) ** 1.6 * (H - 1220)); d.line((0, y, W, y), fill=(70, 46, 30), width=2)
    d.rectangle((0, 1190, W, 1222), fill=(15, 22, 36))
    fr = part((260, 200), (15, 22, 36), lambda dd, s: dd.rounded_rectangle((0, 0, 260 * s, 200 * s), radius=10 * s, fill=255), spec=0.1)
    if frame:
        im.alpha_composite(fr, (90, 600)); d = ImageDraw.Draw(im)
        d.rectangle((108, 618, 332, 782), outline=GOLD, width=4)
        d.text((220, 682), "JB", font=PF(800, 70), fill=GOLD, anchor="mm"); d.text((220, 744), "ADVOGADOS", font=F(700, 20), fill=GOLD, anchor="mm")
    return im
JBO = office_jb2(); JBO0 = office_jb2(False)

JN = CA   # João
def joao(t, x, foot, scale=1.2, sling=True, mood="triste", **kw):
    return JN.render(blink=blink(t), mood=mood, sling=sling, bob=math.sin(t * 2.2) * 3, look=14, **kw)

def money_tiles(img, t, b):
    for i, (e, l, k) in enumerate([("💵", "SALÁRIO?", "salário"), ("💊", "REMÉDIOS?", "remédios"), ("🏥", "TRATAMENTO?", "tratamento")]):
        btile(img, e, l, 760, 720 + i * 170, kt(b, k, 0.5 + i * 0.7), t, w=480, h=130)

def jbs(t, b, x=270, armR=55, foot=1470, scale=1.1):
    sc = JBO0.copy()
    put(sc, JB.render(mouth=mouth(b, t), blink=blink(t, 2), armR=armR + math.sin(t * 3) * 6, armL=12, bob=math.sin(t * 2.4) * 3), x, foot, scale)
    return sc
