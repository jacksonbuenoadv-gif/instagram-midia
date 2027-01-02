"""PADRÃO VISUAL V4 (aprovado pelo titular em 02/01/2027, base: linguagem do perfil @bernardoduca).
Vídeo real em tela cheia: foto/clipe escuro com degradê, fonte condensada pesada (Anton) em MAIÚSCULAS, alinhada à ESQUERDA,
bloco de texto embaixo (ou em cima, de vez em quando), UMA palavra em dourado por bloco, cabeçalho fino com a marca e a categoria,
barrinha dourada sob o texto, número grande nos passos. Capa minimalista.
Rodar na pasta do vídeo (voz.wav + fonte/plano.json):   python3 duca_video.py [--folha | --capa]
"""
import sys, json, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cinema import *
import soundfile as sf

ANTON = ROOT + "/node_modules/@fontsource/anton/files/anton-latin-400-normal.woff"
MX = 96                      # margem lateral
OFF = (246, 240, 230); GD = (244, 190, 70); INK = (8, 6, 6)
S = ROOT + "/reels/stock/"; FO = os.path.dirname(ROOT) + "/fotos/"
PL = json.load(open("fonte/plano.json"))
VOZ = sf.info("voz.wav").duration; FIM = 2.4; END = VOZ + FIM
P = [tuple(x) for x in PL["shots"]]; P = [(VOZ if q[1] == "FIM" else q[0],) + q[1:] for q in P]
IMPACTO = set(PL.get("impacto", [])); CAT = PL["categoria"]
_F = {}; _L = {}; _c = {}
def af(sz):
    if sz not in _F: _F[sz] = ImageFont.truetype(ANTON, sz)
    return _F[sz]
def fit(linhas, sz, maxw=W - 2 * MX):
    while max(af(sz).getlength(l) for l in linhas) > maxw: sz -= 4
    return sz
def linha(txt, sz, hi):
    k = (txt, sz, tuple(hi))
    if k in _L: return _L[k]
    f = af(sz); pad = 60; h = int(sz * 1.3) + 2 * pad; im = Image.new("RGBA", (W, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); sh = im.copy(); q = ImageDraw.Draw(sh); x = MX; H_ = [norm(a) for a in hi]
    for wd in txt.split(" "):
        col = (GD if norm(wd) in H_ else OFF) + (255,); q.text((x, pad - int(sz * .2) + 5), wd, font=f, fill=(0, 0, 0, 235), stroke_width=4, stroke_fill=(0, 0, 0, 235)); d.text((x, pad - int(sz * .2)), wd, font=f, fill=col); x += f.getlength(wd + " ")
    sh = sh.filter(ImageFilter.GaussianBlur(14)); sh.alpha_composite(im); a = np.asarray(sh).astype(np.float32); al = a[..., 3:] / 255; _L[k] = (a[..., 2::-1] * al, al, h, pad); return _L[k]
def bloco(f, linhas, hi, pos, t, t0, sz=None, Yb=1545, Yt=360, bar=True):
    n = len(linhas); sz = fit(linhas, sz or {1: 200, 2: 168, 3: 132}.get(n, 110)); lh = int(sz * .98)
    for i, l in enumerate(linhas):
        c, al, h, pad = linha(l, sz, hi); top = (Yb - (n - i) * lh) if pos == "base" else (Yt + i * lh); k = eo((t - t0 - i * .08) / .2)
        if k > 0: paste(f, (c, al, top - pad), a=k, dy=(1 - k) * 44)
    if bar and pos == "base":
        k = eo((t - t0 - n * .08) / .25); y = Yb + 34; w = int(170 * k)
        if w > 0: cv2.rectangle(f, (MX, y), (MX + w, y + 10), GD[::-1], -1)
def numero(f, num, t, t0):
    k = eo((t - t0) / .22)
    if k > 0: c, al, h, pad = linha(num, 330, ["x"]); paste(f, (c, al, 330 - pad), a=.95 * k, dy=(1 - k) * 40)
def _hdr():
    im = Image.new("RGBA", (W, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = font(800, 21)
    def esp(x, s, fill, right=False):
        w = sum(f.getlength(ch) + 2.4 for ch in s) - 2.4; x = x - w if right else x
        for ch in s: d.text((x, 30), ch, font=f, fill=fill); x += f.getlength(ch) + 2.4
    esp(MX, "JACKSON BUENO ADVOGADOS", OFF + (235,)); esp(W - MX, CAT, OFF + (235,), True); lw = sum(f.getlength(ch) + 2.4 for ch in CAT) - 2.4
    d.rectangle((W - MX - lw - 34, 35, W - MX - lw - 18, 51), fill=GD + (255,)); d.rectangle((MX, 84, W - MX, 85), fill=OFF + (110,))
    a = np.asarray(im).astype(np.float32); al = a[..., 3:] / 255; return (a[..., 2::-1] * al, al, 240)
HDR = _hdr()
def _hdr2():
    im = Image.new("RGBA", (W, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = font(800, 19); x = MX
    d.rectangle((x, 38, x + 12, 50), fill=GD + (255,)); x += 30
    for ch in "JACKSON BUENO ADVOGADOS": d.text((x, 32), ch, font=f, fill=OFF + (200,)); x += f.getlength(ch) + 2.2
    a = np.asarray(im).astype(np.float32); al = a[..., 3:] / 255; return (a[..., 2::-1] * al, al, 240)
HDR2 = _hdr2()
def card():
    bg = np.zeros((H, W, 3), np.float32); bg[:] = np.array([30, 16, 8], np.float32) * 1.1; bg += (np.clip(1 - yy / 1500, 0, 1) ** 2 * 26)[..., None] * np.array([1.0, .6, .3], np.float32)
    im = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)[..., ::-1]).convert("RGBA"); d = ImageDraw.Draw(im)
    d.rectangle((MX, 300, MX + 86, 386), outline=GD + (255,), width=5); d.text((MX + 43, 345), "JB", font=font(800, 40), fill=GD + (255,), anchor="mm")
    y = 520
    for tx, col, sz in (("JACKSON", OFF, 230), ("BUENO", OFF, 230), ("ADVOGADOS", GD, 150)):
        d.text((MX, y), tx, font=af(sz), fill=col + (255,)); y += int(sz * 1.02)
    d.rectangle((MX, y + 70, MX + 170, y + 80), fill=GD + (255,))
    d.text((MX, y + 124), "ACIDENTE DE TRABALHO  ·  BH/MG E TODO O BRASIL", font=font(700, 30), fill=OFF + (230,))
    d.text((MX, 1345), PL.get("proximo", "PRÓXIMO VÍDEO: SÁBADO, 12H"), font=af(54), fill=OFF + (255,))
    d.rounded_rectangle((MX, 1430, W - MX, 1550), 60, fill=(37, 190, 90, 255)); d.text((W // 2, 1490), "CHAMA NO WHATSAPP  (31) 99979-2020", font=font(800, 38), fill=(255, 255, 255, 255), anchor="mm")
    d.text((MX, 1640), "jacksonbueno.adv.br", font=font(700, 36), fill=GD + (255,))
    return np.asarray(im.convert("RGB"))[..., ::-1].copy()
CARD = card()
_a = np.clip(1 - yy / 720, 0, 1) ** 1.5 * .82; _b = np.clip((yy - 780) / 1000, 0, 1) ** 1.15 * .93; GRAD = cv2.merge([(255 * (1 - np.maximum(_a, _b))).astype(np.uint8)] * 3)
NAVY = np.array([30, 16, 8], np.uint8)  # BGR do azul-marinho da marca
NV = (255 - GRAD).astype(np.float32) / 255 * NAVY.astype(np.float32) * .9
def grade(f): return np.clip(f.astype(np.float32) * GRAD / 255 + NV, 0, 255).astype(np.uint8)
def cover(f):
    h, w = f.shape[:2]; k = max(W / w, H / h); f = cv2.resize(f, (int(w * k + .5), int(h * k + .5)), interpolation=cv2.INTER_CUBIC); h, w = f.shape[:2]; return f[(h - H) // 2:(h - H) // 2 + H, (w - W) // 2:(w - W) // 2 + W]
def clipe(k, e):
    nome, st = P[k][1], P[k][2]
    if nome.startswith("FOTO:"):
        if k not in _c: _c[k] = cover(cv2.imread(FO + nome[5:]))
        return _c[k]
    if _c.get("k") != k: v = cv2.VideoCapture(S + nome + ".mp4"); _c.update(k=k, v=v, i=int(st * 30) - 1); v.set(cv2.CAP_PROP_POS_FRAMES, int(st * 30))
    alvo = int((st + e) * 30)
    while _c["i"] < alvo:
        r, f = _c["v"].read()
        if not r: break
        _c["f"] = f; _c["i"] += 1
    return cover(_c["f"])
def p_fim(c, t, p):
    a_ = eo((t - VOZ) / .4); ell(c, 540, 640, 116, 116); stroke(c, GD, 6, a_); ctext(c, "JB", 540, 636, 108, GD, 700, True, a_); ctext(c, "Jackson Bueno Advogados", 540, 850, 58, WHITE, 800, True, a_); ctext(c, "Acidente de trabalho · BH/MG e todo o Brasil", 540, 930, 34, (206, 212, 226), 600, False, a_); ctext(c, "jacksonbueno.adv.br", 540, 1310, 44, GD, 800, False, a_); ctext(c, PL.get("proximo", "PRÓXIMO VÍDEO: SÁBADO, 12H"), 540, 1040, 40, WHITE, 800, False, a_); rr(c, 200, 1120, 680, 110, 55); fill(c, GREEN, a_); ctext(c, "WhatsApp (31) 99979-2020", 540, 1175, 42, WHITE, 800, False, a_)
def quadro(n):
    t = n / FPS; k = [i for i, q in enumerate(P) if q[0] <= t + 1e-6][-1]; s, nome, st, z0, z1, cx, cy, g = P[k]
    if nome == "FIM": k = eo((t - VOZ) / .45); return cv2.addWeighted(CARD, k, np.zeros_like(CARD), 1 - k, 0)
    e = t - s; b = P[k + 1][0]; p = cl(e / (b - s)); f = clipe(k, e); z = z0 + (z1 - z0) * (1 - (1 - p) ** 1.6) + (.07 * (1 - eo(e / .28)) if k else 0); hit = k in IMPACTO
    q = 16 * math.exp(-e * 9) if hit else 0
    M = np.float32([[z, 0, W / 2 - z * cx * W + q * math.sin(e * 71)], [0, z, H / 2 - z * cy * H + q * math.cos(e * 57)]]); M[0, 2] = min(0, max(W - z * W, M[0, 2])); M[1, 2] = min(0, max(H - z * H, M[1, 2]))
    f = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if g != 1: f = cv2.convertScaleAbs(f, alpha=g)
    h = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); h[..., 1] = cv2.convertScaleAbs(h[..., 1], alpha=.64); f = cv2.LUT(cv2.cvtColor(h, cv2.COLOR_HSV2BGR), LUT); f = cv2.multiply(f, VIG, scale=1 / 255); f = grade(f); f = cv2.subtract(cv2.add(f, GR[n % 5]), (4, 4, 4, 0))
    if hit and e < .12: f = cv2.addWeighted(f, 1 - .5 * (1 - e / .12), np.full_like(f, 255), .5 * (1 - e / .12), 0)
    if t < 3.4: paste(f, HDR, a=1. if t < 2.9 else cl((3.4 - t) / .5))
    elif t > VOZ - 3.2: paste(f, HDR2, a=min(eo((t - (VOZ - 3.2)) / .4), cl((VOZ - t) / .4 + .0) if t > VOZ - .4 else 1))
    H_ = PL.get("hook")
    if H_ and t < H_["e"]: bloco(f, H_["topo"], H_.get("topo_hi", []), "topo", t, 0, sz=H_.get("sz", 205), bar=False); bloco(f, H_["base"], H_.get("base_hi", []), "base", t, .12)
    for x in PL["textos"]:
        if x["s"] <= t < x["e"]:
            if x.get("num"): numero(f, x["num"], t, x["s"])
            bloco(f, x["linhas"], x.get("hi", []), x.get("pos", "base"), t, x["s"], sz=x.get("sz"))
    return f
def capa(arq, story=False):
    """CAPA na identidade do escritório (centrada, foto do Dr. Jackson, etiqueta dourada, título grande, caixa dourada). Só o acabamento é melhorado."""
    C = PL["capa"]; g = cover(cv2.imread(FO + C["foto"])); g = cv2.multiply(cv2.LUT(g, LUT), VIG, scale=1 / 255)
    yb = np.clip((yy - 760) / 620, 0, 1) ** 1.2; g = np.clip(g.astype(np.float32) * (1 - .93 * yb)[..., None] + NAVY.astype(np.float32) * .9 * yb[..., None], 0, 255).astype(np.uint8)
    im = Image.fromarray(g[..., ::-1]).convert("RGBA"); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    tag = C.get("tag", "DR. JACKSON BUENO · ADVOGADO"); f = font(800, 30); w = f.getlength(tag); d.rounded_rectangle((540 - w / 2 - 34, 960, 540 + w / 2 + 34, 1018), 29, outline=GD + (255,), width=3, fill=(8, 12, 28, 150)); d.text((540, 989), tag, font=f, fill=GD + (255,), anchor="mm")
    def t(txt, y, sz, col=OFF, wt=800): d.text((540, y), txt, font=font(wt, sz), fill=col + (255,), anchor="mm", stroke_width=5, stroke_fill=(4, 6, 14, 255))
    t(C["l1"], 1085, 64); big = C["big"]; sz = 190
    while font(800, sz).getlength(big) > 940: sz -= 6
    t(big, 1205, sz); t(C["l3"], 1325, 64)
    f = font(800, C.get("bsz", 74)); bw = f.getlength(C["box"]); sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((540 - bw / 2 - 44, 1392, 540 + bw / 2 + 44, 1528), 30, fill=(0, 0, 0, 170)); sh = sh.filter(ImageFilter.GaussianBlur(16)); ov = Image.alpha_composite(sh, ov); d = ImageDraw.Draw(ov)
    d.rounded_rectangle((540 - bw / 2 - 44, 1380, 540 + bw / 2 + 44, 1516), 30, fill=(255, 196, 30, 255)); d.text((540, 1448), C["box"], font=f, fill=(10, 16, 30, 255), anchor="mm")
    t(C.get("foot", "trabalhador, essa é para você") if not story else "NOVO VÍDEO NO PERFIL", 1600, 40, wt=700); im = Image.alpha_composite(im, ov).convert("RGB"); im.save(arq, quality=94)
if __name__ == "__main__":
    if "--capa" in sys.argv: capa("capa.jpg"); capa("story.jpg", True); sys.exit()
    if "--folha" in sys.argv:
        ts = []; [ts.extend([q[0] + .3 * (e - q[0]), q[0] + .85 * (e - q[0])]) for q, e in zip(P, [x[0] for x in P[1:]] + [END])]; ts[0] = .5; im = Image.new("RGB", (13 * 150, ((len(ts) + 12) // 13) * 267))
        for i, t in enumerate(ts): im.paste(Image.fromarray(quadro(int(t * FPS))[..., ::-1]).resize((148, 263)), ((i % 13) * 150, (i // 13) * 267))
        im.save("folha.jpg", quality=88); sys.exit()
    os.makedirs("out", exist_ok=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "out/video.mp4"], stdin=subprocess.PIPE)
    for n in range(int(END * FPS)): pr.stdin.write(cv2.cvtColor(np.ascontiguousarray(quadro(n)), cv2.COLOR_BGR2RGB).tobytes())
    pr.stdin.close(); pr.wait()
    ev = [("whoosh", q[0] + .1) for q in P[1:]] + [("thump", P[i][0]) for i in IMPACTO if i] + [tuple(x) for x in PL.get("eventos", [])]
    json.dump({"beats": [{"file": "voz.wav", "start": 0, "T": VOZ}], "events": ev, "total": END, "off": 0}, open("out/timeline.json", "w"))
