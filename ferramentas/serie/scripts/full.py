# ===== modo TELA CHEIA: câmera, partículas, transições, legendas com contorno =====
import random
CUR = {"t": 0.0, "T": 8.0, "shk": [], "fx": (540, 1000)}
def _hdr():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    top = Image.new("RGBA", (W, 620)); tp = top.load() if False else None
    g = Image.new("L", (1, 620)); g.putdata([int(238 * (1 - (y / 640) ** 2.4)) if y < 640 else 0 for y in range(620)]); g = g.resize((W, 620))
    t_ = Image.new("RGBA", (W, 620), (8, 13, 25, 255)); t_.putalpha(g); lay.alpha_composite(t_, (0, 0))
    g2 = Image.new("L", (1, 560)); g2.putdata([int(240 * (y / 560) ** 1.3) for y in range(560)]); g2 = g2.resize((W, 560))
    b_ = Image.new("RGBA", (W, 560), (8, 13, 25, 255)); b_.putalpha(g2); lay.alpha_composite(b_, (0, H - 560))
    d = ImageDraw.Draw(lay)
    d.text((90, 1850), "@jacksonbueno.adv", font=F(500, 24), fill=(140, 146, 160), anchor="lm")
    d.text((W - 90, 1850), "jacksonbueno.adv.br", font=F(700, 26), fill=GOLD, anchor="rm")
    return lay
HDR = _hdr()
BRAND = Image.new("RGBA", (W, H), (8, 13, 25, 255))
random.seed(7); PART = [(random.random() * W, random.random() * H, random.uniform(0.3, 1), random.uniform(2, 6)) for _ in range(26)]
def particles(img, t):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x, y, sp, r in PART:
        yy = (y - t * 60 * sp) % H; xx = x + math.sin(t * sp * 1.5 + x) * 24
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(218, 168, 67, int(40 + 60 * sp)))
    img.alpha_composite(lay)
def stage(img, scene):
    t, T = CUR["t"], CUR["T"]
    z = 1.0 + 0.085 * cl(t / T); fx, fy = CUR["fx"]
    sh = 0.0
    for ts in CUR["shk"]:
        if t >= ts: sh += 26 * math.exp(-(t - ts) * 7) * math.sin((t - ts) * 55)
    cw, ch = W / z, H / z
    x0 = min(max(fx - cw / 2, 0), W - cw); y0 = min(max(fy - ch / 2, 0), H - ch)
    sc = scene.crop((int(x0 + sh * 0.6), int(y0 + sh), int(x0 + sh * 0.6 + cw), int(y0 + sh + ch))).resize((W, H), Image.BILINEAR) if sh == 0 or True else scene
    img.paste(sc.convert("RGB"), (0, 0)); particles(img, t); img.alpha_composite(HDR)
def captions2(img, b, t):
    cur = None
    for c in b["_ch"]:
        if c[0][1] + OFF <= t: cur = c
    if cur is None or t > cur[-1][2] + OFF + 0.6: return
    d = ImageDraw.Draw(img); words = [w for w, s, e in cur]
    f = F(800, 70)
    while d.textlength(" ".join(words), font=f) > W - 140: f = F(800, f.size - 4)
    sp = d.textlength(" ", font=f); ws = [d.textlength(w, font=f) for w in words]; tw = sum(ws) + sp * (len(ws) - 1)
    pop = eb((t - cur[0][1] - OFF) / 0.18); y = 1575 + (1 - pop) * 16; x = W / 2 - tw / 2
    for (w, s, e), wd, txt in zip(cur, ws, words):
        act = s + OFF <= t < e + OFF + 0.05
        d.text((x, y), txt, font=f, fill=GOLD if act else WHITE, anchor="lm", stroke_width=7, stroke_fill=(6, 10, 20)); x += wd + sp
