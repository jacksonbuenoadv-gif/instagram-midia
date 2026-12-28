"""VÍDEO REAL no padrão cinema, em lista numerada: "5 coisas que o trabalhador não deve levar para 2027" (30/12/2026).
Rodar na pasta do vídeo (voz.wav, beats.json). --folha = conferência; --capa = capa e story."""
import sys, json, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cinema import *
import soundfile as sf
S = ROOT + "/reels/stock/"; FO = os.path.dirname(ROOT) + "/fotos/"
VOZ = sf.info("voz.wav").duration; FIM = 2.4; END = VOZ + FIM
# início, clipe (ou foto), segundo inicial, zoom de, zoom até, centro x, centro y, ganho
P = [(0, "solda_ferragem_noite", .3, 1.05, 1.16, .5, .45, 1.25), (1.02, "torre_trabalhador_altura", 2, 1.25, 1.10, .5, .4, 1), (2.36, "faxineira_balde", 2, 1.12, 1.24, .5, .4, 1),
 (3.92, "costas_bandagem", 7, 1.20, 1.42, .5, .55, .80), (5.60, "escada_pintor_parede", 2, 1.18, 1.32, .5, .4, 1), (7.32, "medico_conversa_corredor", 3, 1.22, 1.32, .65, .3, 1), (8.26, "acougueiro_luvas_peca", 2, 1.05, 1.18, .5, .5, 1.1),
 (10.12, "mao_enfaixada_homem", 2, 1.02, 1.16, .5, .65, 1.15), (12.54, "callcenter_supervisor", 3, 1.12, 1.22, .6, .4, 1), (13.60, "callcenter_digitando", 3, 1.10, 1.22, .5, .5, 1),
 (15.18, "callcenter_headset_equipe", 1, 1.10, 1.28, .45, .45, 1), (17.36, "tornozelo_imobilizado", 2, 1.15, 1.25, .5, .5, 1.35), (18.26, "enfermeira_prancheta", 2, 1.08, 1.18, .5, .4, 1), (19.74, "enfermagem_plantao_noite", 2, 1.08, 1.2, .5, .45, 1),
 (20.95, "assinatura_papel_close", 2, 1.05, 1.20, .5, .45, 1), (23.70, "assinatura_documento_mesa", 5, 1.12, 1.30, .5, .5, 1.15),
 (25.42, "moto_por_do_sol_cidade", 1, 1.10, 1.25, .5, .75, 2.0), (27.48, "patio_carretas_entardecer", 5, 1.08, 1.18, .5, .5, 1), (28.44, "FOTO:jackson-gravata-olhar-camera_vertical.jpg", 0, 1.03, 1.12, .5, .28, 1), (30.80, "caminhao_vermelho_cidade", 1, 1.10, 1.26, .5, .5, 1),
 (32.08, "reforma_trabalhador_macacao", 3, 1.12, 1.24, .5, .35, 1), (34.10, "esfregao_piso_close", 8, 1.08, 1.18, .5, .4, 1), (35.72, "empilhadeira_armazem", 5, 1.12, 1.26, .5, .4, 1), (37.44, "FOTO:jackson-escritorio-maos-unidas-notebook_vertical.jpg", 0, 1.02, 1.12, .5, .35, 1), (VOZ, "FIM", 0, 1, 1, .5, .5, 1)]
IMPACTO = {3, 7, 10, 14, 16, 18}
Y0 = 1300
T = [(0, 3.92, ["5 COISAS"], 165, 1090, ["5", "COISAS"], None), (0, 3.92, ["QUE O TRABALHADOR", "NÃO DEVE LEVAR", "PARA 2027"], 84, 1310, ["2027"], None),
 (3.92, 5.60, ["A DOR CALADA"], 100, Y0, ["DOR"], "1"), (5.60, 7.32, ["TÁ DOENDO POR CAUSA", "DO TRABALHO?"], 84, Y0, ["DOENDO"], None), (7.32, 8.26, ["VAI NO MÉDICO"], 92, Y0, ["MEDICO"], None), (8.26, 10.02, ["E CONTA O QUE", "VOCÊ FAZ LÁ"], 90, Y0, [], None),
 (10.12, 12.54, ["ACIDENTE", "SEM CAT"], 104, Y0, ["CAT"], "2"), (12.54, 13.60, ["A EMPRESA", "NÃO FEZ?"], 94, Y0, [], None), (13.60, 15.10, ["VOCÊ MESMO", "PODE FAZER"], 94, Y0, ["VOCE", "MESMO"], None),
 (15.18, 17.36, ["A PROVA SÓ", "NA CABEÇA"], 104, Y0, ["PROVA"], "3"), (17.36, 18.26, ["GUARDE FOTO"], 92, Y0, ["FOTO"], None), (18.26, 18.86, ["EXAME"], 104, Y0, ["EXAME"], None), (18.86, 19.74, ["MENSAGEM"], 104, Y0, ["MENSAGEM"], None), (19.74, 20.92, ["E O NOME", "DE QUEM VIU"], 94, Y0, ["NOME"], None),
 (20.95, 23.70, ["PAPEL ASSINADO", "SEM LER"], 100, Y0, ["SEM", "LER"], "4"), (23.70, 25.32, ["PRINCIPALMENTE", "NA DEMISSÃO"], 90, Y0, ["DEMISSAO"], None),
 (25.42, 27.48, ["O “DEIXA", "PRA DEPOIS”"], 104, Y0, [], "5"), (27.48, 28.44, ["SAIU DA EMPRESA?"], 88, Y0, [], None), (28.44, 29.80, ["PRAZO PARA ENTRAR", "NA JUSTIÇA:"], 84, Y0 + 60, [], None), (29.80, 30.80, ["2 ANOS"], 170, Y0 + 60, ["2", "ANOS"], None), (30.80, 32.0, ["E ELE NÃO ESPERA"], 88, Y0, [], None),
 (32.16, 34.10, ["MANDE PARA", "AQUELE COLEGA"], 92, Y0, ["COLEGA"], None), (34.10, 35.66, ["“DEPOIS EU", "VEJO ISSO”"], 94, Y0, [], None), (35.76, 37.44, ["TÁ CARREGANDO", "UMA DESSAS?"], 90, Y0, [], None), (37.44, 38.50, ["ME CONTA", "NO WHATSAPP"], 94, Y0 + 60, ["WHATSAPP"], None), (38.50, VOZ, ["LINK NO PERFIL"], 90, Y0 + 60, ["PERFIL"], None)]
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
    if 3.9 < t < VOZ: paste(f, text(["jacksonbueno.adv.br"], 34, 1570, (226, 230, 240), w=600), .85)
    return f
if __name__ == "__main__":
    if "--capa" in sys.argv:
        for tag, arq in (("DR. JACKSON BUENO · ADVOGADO", "capa.jpg"), ("NOVO VÍDEO NO PERFIL", "story.jpg")):
            g = cover(cv2.imread(FO + "jackson-gravata-bracos-cruzados_vertical.jpg")); g = cv2.multiply(cv2.LUT(g, LUT), VIG, scale=1 / 255)
            g = cv2.multiply(g, cv2.merge([np.clip(255 - (yy - 820) / 420 * 205, 50, 255).astype(np.uint8)] * 3), scale=1 / 255); im = Image.fromarray(g[..., ::-1]); d = ImageDraw.Draw(im)
            f = font(800, 30); w = f.getlength(tag); d.rounded_rectangle((540 - w / 2 - 34, 1000, 540 + w / 2 + 34, 1056), 28, outline=GOLD, width=3); d.text((540, 1028), tag, font=f, fill=GOLD, anchor="mm")
            d.text((540, 1150), "5 COISAS", font=font(800, 150), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(4, 6, 14)); d.text((540, 1270), "PARA NÃO LEVAR", font=font(800, 78), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(4, 6, 14))
            f = font(800, 104); w = f.getlength("PARA 2027"); d.rounded_rectangle((540 - w / 2 - 44, 1340, 540 + w / 2 + 44, 1476), 30, fill=(255, 196, 30)); d.text((540, 1408), "PARA 2027", font=f, fill=(10, 16, 30), anchor="mm"); d.text((540, 1570), "trabalhador, essa é para você", font=font(700, 40), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=(4, 6, 14)); im.save(arq, quality=94)
        sys.exit()
    if "--folha" in sys.argv:
        ts = []; [ts.extend([q[0] + .3 * (e - q[0]), q[0] + .85 * (e - q[0])]) for q, e in zip(P, [x[0] for x in P[1:]] + [END])]; ts[0] = 0; im = Image.new("RGB", (13 * 150, 4 * 267))
        for i, t in enumerate(ts): im.paste(Image.fromarray(quadro(int(t * FPS))[..., ::-1]).resize((148, 263)), ((i % 13) * 150, (i // 13) * 267))
        im.save("folha.jpg", quality=88); sys.exit()
    os.makedirs("out", exist_ok=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "out/video.mp4"], stdin=subprocess.PIPE)
    for n in range(int(END * FPS)): pr.stdin.write(cv2.cvtColor(np.ascontiguousarray(quadro(n)), cv2.COLOR_BGR2RGB).tobytes())
    pr.stdin.close(); pr.wait()
    ev = [("whoosh", q[0] + .1) for q in P[1:]] + [("thump", P[i][0]) for i in IMPACTO] + [("thump", 29.85), ("pop", 17.6), ("pop", 18.32), ("pop", 18.9), ("ding", 13.7), ("pop", 38.5)]
    json.dump({"beats": [{"file": "voz.wav", "start": 0, "T": VOZ}], "events": ev, "total": END, "off": 0}, open("out/timeline.json", "w"))
