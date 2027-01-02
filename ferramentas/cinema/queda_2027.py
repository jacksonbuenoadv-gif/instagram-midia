"""VÍDEO REAL no padrão cinema: "Caiu no trabalho e se machucou?" (13/01/2027).
Rodar na pasta do vídeo (voz.wav, beats.json). --folha = conferência; --capa = capa e story."""
import sys, json, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cinema import *
import soundfile as sf
S = ROOT + "/reels/stock/"; FO = os.path.dirname(ROOT) + "/fotos/"
VOZ = sf.info("voz.wav").duration; FIM = 2.4; END = VOZ + FIM
# início, clipe (ou foto), segundo inicial, zoom de, zoom até, centro x, centro y, ganho
P = [(0, "perna_dor_homem_curvado", 0.5, 1.06, 1.20, .5, .5, 1.1), (2.42, "formas_altura_obra", 1, 1.05, 1.18, .5, .5, 1), (4.80, "escada_trabalhador_azul", 6, 1.08, 1.22, .5, .5, 1), (5.62, "tornozelo_dor_grama", 1, 1.08, 1.22, .5, .5, 1.05),
 (7.12, "alpinista_industrial_fachada", 1, 1.08, 1.20, .5, .5, 1), (8.16, "escada_muro_tijolo", 2, 1.08, 1.24, .5, .5, 1), (11.28, "panturrilha_dor_grama", 1, 1.08, 1.22, .5, .5, 1.05), (13.24, "internada_leito", 1, 1.08, 1.20, .5, .45, 1),
 (14.94, "atendente_headset_cansado", 1, 1.08, 1.22, .5, .45, 1), (16.82, "FOTO:jackson-escritorio-olhando-notebook_vertical.jpg", 0, 1.03, 1.12, .5, .35, 1), (19.0, "escada_homem_subindo", 1, 1.08, 1.22, .5, .5, 1), (20.8, "equipe_poste_rede", 1, 1.08, 1.20, .5, .5, 1),
 (22.94, "bicicleta_caida_estrada", 1, 1.08, 1.22, .5, .5, 1), (24.64, "FOTO:jackson-escritorio-mao-no-queixo_vertical.jpg", 0, 1.03, 1.12, .5, .3, 1), (26.84, "cesto_aereo_eletricista", 1, 1.08, 1.22, .5, .5, 1), (29.34, "acougueiro_cortando_carne", 1, 1.08, 1.22, .5, .5, 1),
 (32.02, "FOTO:jackson-gravata-mao-na-gravata_vertical.jpg", 0, 1.03, 1.12, .5, .28, 1), (34.76, "mulher_chorando_perfil", 1, 1.08, 1.22, .5, .45, 1), (37.24, "onibus_passageiros_sombra", 1, 1.08, 1.20, .5, .5, 1), (39.18, "escada_trabalhador_azul", 7, 1.08, 1.22, .5, .5, 1),
 (41.00, "formas_altura_obra", 3, 1.08, 1.20, .5, .5, 1), (42.6, "FOTO:jackson-escritorio-maos-na-cintura_vertical.jpg", 0, 1.02, 1.12, .5, .35, 1), (VOZ, "FIM", 0, 1, 1, .5, .5, 1)]
IMPACTO = {0, 4, 5, 12, 14, 17}
Y0 = 1300
T = [(0, 2.42, ["CAIU NO TRABALHO", "E SE MACHUCOU?"], 84, 1310, ["MACHUCOU"], None), (0, 2.42, ["QUEDA"], 165, 1090, ["QUEDA"], None),
 (2.42, 4.80, ["PODE SER ACIDENTE", "DE TRABALHO"], 86, Y0, ["ACIDENTE"], None), (4.80, 5.62, ["ESCADA"], 110, Y0, ["ESCADA"], None), (5.62, 7.12, ["PISO MOLHADO,", "DEGRAU"], 92, Y0, ["MOLHADO"], None), (7.12, 8.16, ["ANDAIME"], 110, Y0, ["ANDAIME"], None), (8.16, 11.28, ["QUEDA NO SERVIÇO", "PODE SER ACIDENTE"], 84, Y0, ["QUEDA"], None),
 (11.28, 14.94, ["VAI AO MÉDICO E DIZ", "QUE FOI NO SERVIÇO"], 82, Y0, ["MÉDICO"], "1"), (14.94, 16.82, ["AVISA A EMPRESA"], 92, Y0, ["EMPRESA"], "2"), (16.82, 19.0, ["POR MENSAGEM", "E PEDE A CAT"], 88, Y0, ["CAT"], None),
 (19.0, 22.94, ["TIRA FOTO DO LOCAL", "ANOTA QUEM VIU"], 84, Y0, ["FOTO"], "3"), (22.94, 24.64, ["AFASTADO", "PELO ACIDENTE?"], 88, Y0, ["AFASTADO"], None), (24.64, 26.84, ["PODE TER", "ESTABILIDADE DE 12 MESES"], 80, Y0, ["ESTABILIDADE"], None),
 (26.84, 29.34, ["FALTOU PROTEÇÃO", "OU AVISO DE RISCO?"], 84, Y0, ["PROTEÇÃO"], None), (29.34, 32.02, ["A EMPRESA PODE", "TER QUE INDENIZAR"], 84, Y0, ["INDENIZAR"], None),
 (32.02, 34.76, ["EXISTE PRAZO", "NA JUSTIÇA"], 92, Y0 + 60, ["PRAZO"], None), (34.76, 37.24, ["SE PASSAR, PODE", "PERDER O DIREITO"], 84, Y0, ["PERDER"], None), (37.24, 39.18, ["NÃO DEIXA", "PRA DEPOIS"], 94, Y0, [], None),
 (39.18, 42.6, ["MANDE PARA QUEM", "TRABALHA EM ALTURA"], 84, Y0, ["ALTURA"], None), (42.6, 43.84, ["ME CHAMA NO", "WHATSAPP"], 92, Y0 + 60, ["WHATSAPP"], None), (43.84, VOZ, ["LINK NO PERFIL"], 90, Y0 + 60, ["PERFIL"], None)]
_c = {}
def cover(f, big=1.0):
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
    a_ = eo((t - VOZ) / .4); ell(c, 540, 640, 116, 116); stroke(c, GOLD, 6, a_); ctext(c, "JB", 540, 636, 108, GOLD, 700, True, a_); ctext(c, "Jackson Bueno Advogados", 540, 850, 58, WHITE, 800, True, a_); ctext(c, "Acidente de trabalho · BH/MG e todo o Brasil", 540, 930, 34, (206, 212, 226), 600, False, a_); ctext(c, "jacksonbueno.adv.br", 540, 1310, 44, GOLD, 800, False, a_); ctext(c, "PRÓXIMO VÍDEO: SÁBADO, 12H", 540, 1040, 40, WHITE, 800, False, a_); rr(c, 200, 1120, 680, 110, 55); fill(c, GREEN, a_); ctext(c, "WhatsApp (31) 99979-2020", 540, 1175, 42, WHITE, 800, False, a_)
def quadro(n):
    t = n / FPS; k = [i for i, q in enumerate(P) if q[0] <= t + 1e-6][-1]; s, nome, st, z0, z1, cx, cy, g = P[k]
    if nome == "FIM": return frame(palco, p_fim, t, (t - VOZ) / FIM, (540, 960, 1.0), n=n)[..., :3]
    e = t - s; b = P[k + 1][0]; p = cl(e / (b - s)); f = clipe(k, e); z = z0 + (z1 - z0) * (1 - (1 - p) ** 1.6) + (.07 * (1 - eo(e / .28)) if k else 0); hit = k in IMPACTO
    q = 16 * math.exp(-e * 9) if hit else 0
    M = np.float32([[z, 0, W / 2 - z * cx * W + q * math.sin(e * 71)], [0, z, H / 2 - z * cy * H + q * math.cos(e * 57)]]); M[0, 2] = min(0, max(W - z * W, M[0, 2])); M[1, 2] = min(0, max(H - z * H, M[1, 2]))
    f = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if g != 1: f = cv2.convertScaleAbs(f, alpha=g)
    h = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); h[..., 1] = cv2.convertScaleAbs(h[..., 1], alpha=.76); f = cv2.LUT(cv2.cvtColor(h, cv2.COLOR_HSV2BGR), LUT); f = cv2.multiply(f, VIG, scale=1 / 255); f = cv2.subtract(cv2.add(f, GR[n % 5]), (4, 4, 4, 0))
    if hit and e < .12: f = cv2.addWeighted(f, 1 - .6 * (1 - e / .12), np.full_like(f, 255), .6 * (1 - e / .12), 0)
    for a_, b_, ls, sz, y, hi, num in T:
        if a_ <= t < b_:
            g = 1 if a_ == 0 else eb((t - a_) / .16); al = cl(.35 + g); sc = 1 if g >= .999 else .86 + .14 * g
            if num: paste(f, text([num], 380, 960, GOLD, serif=False), a=al, sc=sc)
            paste(f, text(ls, sz, y, hi=hi), a=al, sc=sc)
    if 3.74 < t < VOZ: paste(f, text(["jacksonbueno.adv.br"], 34, 1570, (226, 230, 240), w=600), .85)
    return f
if __name__ == "__main__":
    if "--capa" in sys.argv:
        for tag, arq in (("DR. JACKSON BUENO · ADVOGADO", "capa.jpg"), ("NOVO VÍDEO NO PERFIL", "story.jpg")):
            g = cover(cv2.imread(FO + "jackson-gravata-bracos-cruzados_vertical.jpg")); g = cv2.multiply(cv2.LUT(g, LUT), VIG, scale=1 / 255)
            g = cv2.multiply(g, cv2.merge([np.clip(255 - (yy - 820) / 420 * 205, 50, 255).astype(np.uint8)] * 3), scale=1 / 255); im = Image.fromarray(g[..., ::-1]); d = ImageDraw.Draw(im)
            f = font(800, 30); w = f.getlength(tag); d.rounded_rectangle((540 - w / 2 - 34, 1000, 540 + w / 2 + 34, 1056), 28, outline=GOLD, width=3); d.text((540, 1028), tag, font=f, fill=GOLD, anchor="mm")
            d.text((540, 1098), "CAIU NO", font=font(800, 64), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(4, 6, 14)); d.text((540, 1196), "TRABALHO", font=font(800, 124), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(4, 6, 14)); d.text((540, 1292), "E SE MACHUCOU?", font=font(800, 64), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(4, 6, 14))
            f = font(800, 74); w = f.getlength("É ACIDENTE?"); d.rounded_rectangle((540 - w / 2 - 44, 1340, 540 + w / 2 + 44, 1476), 30, fill=(255, 196, 30)); d.text((540, 1408), "É ACIDENTE?", font=f, fill=(10, 16, 30), anchor="mm"); d.text((540, 1570), "trabalhador, essa é para você", font=font(700, 40), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=(4, 6, 14)); im.save(arq, quality=94)
        sys.exit()
    if "--folha" in sys.argv:
        ts = []; [ts.extend([q[0] + .3 * (e - q[0]), q[0] + .85 * (e - q[0])]) for q, e in zip(P, [x[0] for x in P[1:]] + [END])]; ts[0] = 0; im = Image.new("RGB", (13 * 150, 4 * 267))
        for i, t in enumerate(ts): im.paste(Image.fromarray(quadro(int(t * FPS))[..., ::-1]).resize((148, 263)), ((i % 13) * 150, (i // 13) * 267))
        im.save("folha.jpg", quality=88); sys.exit()
    os.makedirs("out", exist_ok=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "out/video.mp4"], stdin=subprocess.PIPE)
    for n in range(int(END * FPS)): pr.stdin.write(cv2.cvtColor(np.ascontiguousarray(quadro(n)), cv2.COLOR_BGR2RGB).tobytes())
    pr.stdin.close(); pr.wait()
    ev = [("whoosh", q[0] + .1) for q in P[1:]] + [("thump", P[i][0]) for i in IMPACTO if i] + [("thump", 32.1), ("pop", 11.4), ("pop", 15.0), ("pop", 19.1), ("ding", 18.2), ("pop", 42.7)]
    json.dump({"beats": [{"file": "voz.wav", "start": 0, "T": VOZ}], "events": ev, "total": END, "off": 0}, open("out/timeline.json", "w"))
