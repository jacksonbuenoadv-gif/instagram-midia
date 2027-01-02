"""VÍDEO REAL no padrão cinema: "Dor nas costas que não passa? Pode ser do trabalho" (06/01/2027).
Rodar na pasta do vídeo (voz.wav, beats.json). --folha = conferência; --capa = capa e story."""
import sys, json, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cinema import *
import soundfile as sf
S = ROOT + "/reels/stock/"; FO = os.path.dirname(ROOT) + "/fotos/"
VOZ = sf.info("voz.wav").duration; FIM = 2.4; END = VOZ + FIM
# início, clipe (ou foto), segundo inicial, zoom de, zoom até, centro x, centro y, ganho
P = [(0, "costas_nuas_maos_atras", 1, 1.05, 1.18, .5, .5, 1.15), (1.70, "carregando_sofa_sala", 1, 1.08, 1.22, .5, .5, 1), (3.74, "idoso_cama_sentado_dor", 3, 1.06, 1.20, .5, .5, 1.1), (5.34, "homem_costas_janela", 1, 1.08, 1.22, .5, .5, 1.15),
 (6.70, "carregando_sofa_rua", 3, 1.10, 1.24, .5, .5, 1), (8.52, "professora_escrevendo_costas", 1, 1.15, 1.28, .5, .4, 1), (9.84, "secretaria_exausta_telefone", 2, 1.10, 1.22, .5, .45, 1), (11.62, "carrinho_de_mao_obra", 0, 1.05, 1.20, .5, .5, 1),
 (13.64, "carregando_sofa_porta", 2, 1.08, 1.20, .5, .5, 1), (16.40, "ambulancia_portas", 1, 1.08, 1.22, .5, .5, 1), (17.98, "equipe_saude_paramentada", 1, 1.08, 1.20, .5, .4, 1), (20.04, "enfermeira_bracos_cruzados", 1, 1.10, 1.24, .5, .4, 1),
 (22.62, "discussao_escritorio_mulher", 1, 1.08, 1.20, .5, .45, 1), (25.78, "discussao_janela", 1, 1.08, 1.22, .5, .45, 1), (28.42, "braco_soro_leito", 1, 1.10, 1.24, .5, .5, 1), (31.20, "atendente_escritorio_headset", 1, 1.08, 1.20, .5, .45, 1),
 (33.46, "enfermeiro_cansado", 1, 1.08, 1.22, .5, .4, 1), (35.10, "dinheiro_sobre_mesa", 1, 1.10, 1.25, .5, .5, 1), (37.64, "FOTO:jackson-gravata-olhar-camera_vertical.jpg", 0, 1.03, 1.12, .5, .28, 1), (40.20, "carteira_vazia_maos", 1, 1.10, 1.24, .5, .5, 1),
 (42.40, "carteira_vazia_preta", 2, 1.08, 1.20, .5, .5, 1), (43.92, "carregando_sofa_sala", 5, 1.10, 1.25, .5, .5, 1), (46.36, "FOTO:jackson-escritorio-maos-unidas-notebook_vertical.jpg", 0, 1.02, 1.12, .5, .35, 1), (VOZ, "FIM", 0, 1, 1, .5, .5, 1)]
IMPACTO = {0, 4, 10, 12, 17, 19}
Y0 = 1300
T = [(0, 3.74, ["COSTAS"], 165, 1090, ["COSTAS"], None), (0, 3.74, ["DOR QUE NÃO PASSA?", "PODE SER DO TRABALHO"], 78, 1310, ["TRABALHO"], None),
 (3.74, 5.34, ["HÉRNIA DE DISCO"], 92, Y0, ["HÉRNIA"], None), (5.34, 6.70, ["COLUNA TRAVADA"], 92, Y0, ["TRAVADA"], None), (6.70, 8.52, ["O SERVIÇO", "PEDE PESO"], 96, Y0, ["PESO"], None), (8.52, 9.84, ["POSTURA RUIM"], 92, Y0, ["RUIM"], None), (9.84, 11.62, ["O DIA INTEIRO", "NA MESMA POSIÇÃO"], 84, Y0, ["INTEIRO"], None),
 (11.62, 13.64, ["PODE SER DOENÇA", "DO TRABALHO"], 88, Y0, ["DOENÇA"], None), (13.64, 17.98, ["A LEI TRATA COMO", "ACIDENTE DE TRABALHO"], 80, Y0, ["ACIDENTE"], None),
 (17.98, 19.16, ["FAZ ASSIM:"], 100, Y0, ["ASSIM"], None), (19.16, 22.62, ["VAI NO MÉDICO", "E CONTA O SERVIÇO"], 88, Y0, ["MÉDICO"], "1"),
 (22.62, 25.78, ["A EMPRESA", "FAZ A CAT"], 100, Y0, ["CAT"], "2"), (25.78, 28.42, ["SE NÃO FIZER,", "VOCÊ PODE FAZER"], 88, Y0, ["VOCÊ"], None),
 (28.42, 31.20, ["GUARDE EXAME,", "LAUDO, ATESTADO"], 88, Y0, ["EXAME"], "3"), (31.20, 33.46, ["E MENSAGEM", "DO CHEFE"], 92, Y0, ["CHEFE"], None),
 (33.46, 35.10, ["ESTABILIDADE"], 92, Y0, ["ESTABILIDADE"], None), (35.10, 37.64, ["E ATÉ", "INDENIZAÇÃO"], 96, Y0, ["INDENIZAÇÃO"], None),
 (37.64, 40.20, ["EXISTE PRAZO", "NA JUSTIÇA"], 92, Y0 + 60, ["PRAZO"], None), (40.20, 42.40, ["SE PASSAR, PODE", "PERDER O DIREITO"], 84, Y0, ["PERDER"], None), (42.40, 43.92, ["NÃO DEIXA", "PRA DEPOIS"], 94, Y0, [], None),
 (43.92, 46.36, ["MANDE PARA QUEM", "CARREGA PESO"], 88, Y0, ["PESO"], None), (46.36, 47.68, ["ME CHAMA NO", "WHATSAPP"], 92, Y0 + 60, ["WHATSAPP"], None), (47.68, VOZ, ["LINK NO PERFIL"], 90, Y0 + 60, ["PERFIL"], None)]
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
            d.text((540, 1098), "DOR NAS", font=font(800, 64), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(4, 6, 14)); d.text((540, 1196), "COSTAS", font=font(800, 150), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(4, 6, 14)); d.text((540, 1292), "QUE NÃO PASSA?", font=font(800, 64), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(4, 6, 14))
            f = font(800, 74); w = f.getlength("É DO TRABALHO?"); d.rounded_rectangle((540 - w / 2 - 44, 1340, 540 + w / 2 + 44, 1476), 30, fill=(255, 196, 30)); d.text((540, 1408), "É DO TRABALHO?", font=f, fill=(10, 16, 30), anchor="mm"); d.text((540, 1570), "trabalhador, essa é para você", font=font(700, 40), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=(4, 6, 14)); im.save(arq, quality=94)
        sys.exit()
    if "--folha" in sys.argv:
        ts = []; [ts.extend([q[0] + .3 * (e - q[0]), q[0] + .85 * (e - q[0])]) for q, e in zip(P, [x[0] for x in P[1:]] + [END])]; ts[0] = 0; im = Image.new("RGB", (13 * 150, 4 * 267))
        for i, t in enumerate(ts): im.paste(Image.fromarray(quadro(int(t * FPS))[..., ::-1]).resize((148, 263)), ((i % 13) * 150, (i // 13) * 267))
        im.save("folha.jpg", quality=88); sys.exit()
    os.makedirs("out", exist_ok=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "out/video.mp4"], stdin=subprocess.PIPE)
    for n in range(int(END * FPS)): pr.stdin.write(cv2.cvtColor(np.ascontiguousarray(quadro(n)), cv2.COLOR_BGR2RGB).tobytes())
    pr.stdin.close(); pr.wait()
    ev = [("whoosh", q[0] + .1) for q in P[1:]] + [("thump", P[i][0]) for i in IMPACTO if i] + [("thump", 37.7), ("pop", 19.2), ("pop", 22.7), ("pop", 28.5), ("ding", 25.05), ("pop", 46.4)]
    json.dump({"beats": [{"file": "voz.wav", "start": 0, "T": VOZ}], "events": ev, "total": END, "off": 0}, open("out/timeline.json", "w"))
