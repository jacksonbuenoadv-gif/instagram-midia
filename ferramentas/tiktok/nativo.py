#!/usr/bin/env python3
"""Gera um vídeo NATIVO do TikTok (1080x1920) a partir de um spec.json e da narração (WAV do AI Studio).

USO
    python3 ferramentas/tiktok/nativo.py tiktok/nativo/<data>/spec.json tiktok/nativo/<data>/voz.wav tiktok/nativo/<data> [--folha]

spec.json:
{
  "parte": "PARTE 1/3",
  "frases": [                     # uma por frase falada, na ordem da narração
    {"fala": "texto falado (só para medir o tempo)",
     "blocos": [                   # textos de tela que dividem a frase (proporcional ao tamanho)
        {"linhas": ["CAIU DE MOTO", "INDO TRABALHAR?"], "destaque": 0, "clip": "moto_retrovisor_rua", "ini": 2.0,
         "zoom": [1.05, 1.18], "centro": [0.5, 0.5], "tam": 96}
     ]}
  ],
  "trilha": "ferramentas/... .mp3 (opcional)"
}
- "clip": nome em ferramentas/reels/stock/, "FOTO:<arquivo em fotos/>" ou "COR:#0f1624" (fundo liso, para o "ERRADO." de impacto).
- Bloco com "estilo": "capa" (o 1º): linhas gigantes, "kicker" em pílula vermelha, "destaque" em caixa amarela, "y" = centro.
- "inicios": [s, ...] (um por bloco) fixa o começo de cada bloco; meça as pausas com
  ffmpeg -i voz.wav -af silencedetect=n=-32dB:d=0.06 -f null -  . Sem "inicios", o tempo vem das pausas e do nº de letras.
- Blocos com mais de 2,4 s viram dois cortes do mesmo clipe (início e zoom diferentes).
--folha: só gera folha.jpg com o quadro do meio de cada bloco (para conferir) e capa.jpg.
"""
import cv2, numpy as np, subprocess, sys, json, os, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
S = R + 'ferramentas/reels/stock/'
FT = R + 'ferramentas/node_modules/@fontsource/montserrat/files/montserrat-latin-%s-normal.woff2'
W, H, FPS = 1080, 1920, 30
GOLD = (240, 190, 80, 255)


def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))


def silences(wav):
    o = subprocess.run(['ffmpeg', '-i', wav, '-af', 'silencedetect=n=-35dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', o)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o)]
    return list(zip(st, en))


def tempos(spec, wav):
    T = dur(wav)
    if spec.get('inicios'):   # inícios (s) de cada bloco, na ordem, medidos nas pausas da narração
        bl = [x for f in spec['frases'] for x in f['blocos']]; ini = spec['inicios']; assert len(ini) == len(bl), (len(ini), len(bl))
        fim = ini[1:] + [T + spec.get('cauda', 0.5)]
        return [(a, b, x) for a, b, x in zip(ini, fim, bl)], T
    sil = silences(wav)
    lead = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    tail = sil[-1][0] if sil and sil[-1][1] > T - 0.05 else T
    gaps = [((a + b) / 2) for a, b in sil if a > lead + 0.1 and b < tail - 0.1]
    fr = spec['frases']; n = [len(f['fala']) for f in fr]; tot = sum(n)
    bounds = [0.0]; acc = 0; used = set()
    for k in n[:-1]:
        acc += k; exp = lead + (tail - lead) * acc / tot
        cand = [g for g in gaps if g not in used and g > bounds[-1] + 0.4]
        g = min(cand, key=lambda g: abs(g - exp)) if cand and min(abs(g - exp) for g in cand) < 1.6 else exp
        used.add(g); bounds.append(g)
    bounds.append(T + 0.35)
    out = []
    for i, f in enumerate(fr):
        a, b = bounds[i], bounds[i + 1]
        bl = f['blocos']; m = [max(6, len(' '.join(x['linhas']))) for x in bl]; s = sum(m); t = a
        for x, k in zip(bl, m):
            d = (b - a) * k / s; out.append((t, t + d, x)); t += d
    return out, T


def layer(lines, sz, hi):
    while max(ImageFont.truetype(FT % '800', sz).getlength(t) for t in lines) > W - 300: sz -= 2
    f = ImageFont.truetype(FT % '800', sz)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); q = ImageDraw.Draw(sd)
    lh = int(sz * 1.14); y = 1120 - lh * len(lines) // 2
    for i, t in enumerate(lines):
        w = d.textlength(t, font=f); x = (W - w) / 2
        q.text((x, y + i * lh + 5), t, font=f, fill=(0, 0, 0, 235))
        d.text((x, y + i * lh), t, font=f, fill=GOLD if hi == i else (255, 255, 255, 255))
    sd = sd.filter(ImageFilter.GaussianBlur(16)); sd.alpha_composite(im)
    return sd


def layer_capa(x):
    """Capa (quadro 0) no estilo TikTok: kicker em pílula vermelha, linhas gigantes com contorno preto,
    linha de destaque em caixa amarela com texto escuro."""
    lines, hi, sz = x['linhas'], x.get('destaque'), x.get('tam', 132)
    fw = FT % '900' if os.path.exists(FT % '900') else FT % '800'
    while max(ImageFont.truetype(fw, sz).getlength(t) for t in lines) > W - 220: sz -= 2
    f = ImageFont.truetype(fw, sz); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lh = int(sz * 1.22); y0 = x.get('y', 860) - lh * len(lines) // 2
    k = x.get('kicker')
    if k:
        fk = ImageFont.truetype(FT % '800', 50); wk = d.textlength(k, font=fk)
        d.rounded_rectangle((W / 2 - wk / 2 - 34, y0 - 120, W / 2 + wk / 2 + 34, y0 - 36), 42, fill=(220, 38, 38, 255))
        d.text((W / 2 - wk / 2, y0 - 110), k, font=fk, fill=(255, 255, 255, 255))
    for i, s in enumerate(lines):
        w = d.textlength(s, font=f); xx = (W - w) / 2; yy = y0 + i * lh
        if hi == i:
            d.rounded_rectangle((xx - 30, yy - 6, xx + w + 30, yy + lh - 14), 22, fill=(250, 204, 21, 255))
            d.text((xx, yy), s, font=f, fill=(15, 22, 36, 255))
        else:
            d.text((xx, yy), s, font=f, fill=(255, 255, 255, 255), stroke_width=10, stroke_fill=(0, 0, 0, 255))
    sd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd.alpha_composite(im.filter(ImageFilter.GaussianBlur(18)).point(lambda v: v)); sd.alpha_composite(im)
    return sd


def fixo(parte):
    if not parte: return Image.new("RGBA", (W, H), (0, 0, 0, 0))
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FT % '800', 40); w = d.textlength(parte, font=f)
    d.rounded_rectangle((W / 2 - w / 2 - 28, 190, W / 2 + w / 2 + 28, 256), 33, fill=(15, 22, 36, 200), outline=GOLD, width=3)
    d.text((W / 2 - w / 2, 199), parte, font=f, fill=GOLD)
    f2 = ImageFont.truetype(FT % '600', 34); t = '@jacksonbueno.adv'; w2 = d.textlength(t, font=f2)
    d.text(((W - w2) / 2 + 2, 1702), t, font=f2, fill=(0, 0, 0, 170)); d.text(((W - w2) / 2, 1700), t, font=f2, fill=(255, 255, 255, 215))
    return im


def to_np(im):
    a = np.asarray(im).astype(np.float32); return a[..., 2::-1], a[..., 3:] / 255


x = np.arange(256) / 255.
s_ = 1 / (1 + np.exp(-6.2 * (x - .5))); s_ = (s_ - s_[0]) / (s_[-1] - s_[0]); base = .55 * x + .45 * s_
LUT = (np.stack([np.clip(base * .93 + .045 * (1 - x) ** 2, 0, 1), np.clip(base * .965 + .012 * (1 - x) ** 2, 0, 1), np.clip(base * 1.03, 0, 1)], 1) * 255).astype(np.uint8)[None]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.42 * np.clip((((xx - W / 2) / (W * .78)) ** 2 + ((yy - H * .45) / (H * .68)) ** 2), 0, 1))
VIG = (VIG * (1 - 0.30 * np.clip((yy - 900) / 600, 0, 1)) * (1 - 0.28 * np.exp(-((yy - 1120) / 260) ** 2)))[..., None]


def grade(f):
    h = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); h[..., 1] = cv2.convertScaleAbs(h[..., 1], alpha=.74)
    return cv2.LUT(cv2.cvtColor(h, cv2.COLOR_HSV2BGR), LUT)


def cover(f):
    h, w = f.shape[:2]; k = max(W / w, H / h); f = cv2.resize(f, (int(w * k + .5), int(h * k + .5)), interpolation=cv2.INTER_CUBIC)
    h, w = f.shape[:2]; return f[(h - H) // 2:(h - H) // 2 + H, (w - W) // 2:(w - W) // 2 + W]


def zoomed(f, z, cx, cy):
    h, w = f.shape[:2]; cw, ch = w / z, h / z
    x0 = min(max(cx * w - cw / 2, 0), w - cw); y0 = min(max(cy * h - ch / 2, 0), h - ch)
    return cv2.resize(f[int(y0):int(y0 + ch), int(x0):int(x0 + cw)], (W, H), interpolation=cv2.INTER_LINEAR)


class Src:
    def __init__(s, clip, ini):
        s.foto = None
        if clip.startswith('COR:'):
            c = clip[4:].lstrip('#'); s.foto = np.full((H, W, 3), [int(c[4:6], 16), int(c[2:4], 16), int(c[0:2], 16)], np.uint8)
        elif clip.startswith('FOTO:'):
            s.foto = cover(cv2.imread(R + 'fotos/' + clip[5:]))
        else:
            s.cap = cv2.VideoCapture(S + clip + '.mp4'); s.n = s.cap.get(cv2.CAP_PROP_FRAME_COUNT)
            s.cap.set(cv2.CAP_PROP_POS_FRAMES, min(int(ini * FPS), max(0, s.n - 90))); s.last = None

    def frame(s):
        if s.foto is not None: return s.foto
        ok, f = s.cap.read()
        if not ok:
            s.cap.set(cv2.CAP_PROP_POS_FRAMES, 0); ok, f = s.cap.read()
        if ok: s.last = cover(f)
        return s.last


def main():
    spec_p, wav, out = sys.argv[1], sys.argv[2], sys.argv[3]; folha = '--folha' in sys.argv
    spec = json.load(open(spec_p)); os.makedirs(out, exist_ok=True)
    bl, T = tempos(spec, wav)
    shots = []
    for a, b, x in bl:
        z0, z1 = x.get('zoom', [1.04, 1.16]); cx, cy = x.get('centro', [.5, .5]); ini = x.get('ini', 1.0)
        if b - a > 2.4 and x['clip'].split(':')[0] not in ('FOTO', 'COR'):
            m = (a + b) / 2; shots += [(a, m, x, ini, z0, (z0 + z1) / 2, cx, cy), (m, b, x, ini + 3.0, z1 * 1.06, z1 * 1.14, cx, cy)]
        else:
            shots.append((a, b, x, ini, z0, z1, cx, cy))
    L = {id(x): to_np(layer_capa(x) if x.get('estilo') == 'capa' else layer(x['linhas'], x.get('tam', 92), x.get('destaque'))) for _, _, x in bl}
    FX = to_np(fixo(spec.get('parte', '')))
    gr = [cv2.resize(np.random.default_rng(i).normal(0, 2.4, (H // 2, W // 2)).astype(np.float32), (W, H))[..., None] for i in range(6)]

    def render(fr, t, sh, k):
        a, b, x, ini, z0, z1, cx, cy = sh; p = (t - a) / max(b - a, 1e-3)
        f = zoomed(fr, z0 + (z1 - z0) * p, cx, cy); f = grade(f).astype(np.float32) * VIG + gr[k % 6]
        for c, al in (L[id(x)], FX): f = f * (1 - al) + c * al
        return np.clip(f, 0, 255).astype(np.uint8)

    if folha:
        thumbs = []
        for i, sh in enumerate(shots):
            src = Src(sh[2]['clip'], sh[3]); fr = src.frame()
            im = render(fr, (sh[0] + sh[1]) / 2, sh, i); thumbs.append(cv2.resize(im, (270, 480)))
            if i == 0: cv2.imwrite(out + '/capa.jpg', render(fr, 0, sh, 0), [cv2.IMWRITE_JPEG_QUALITY, 92])
        rows = [np.hstack(thumbs[i:i + 6] + [np.zeros((480, 270, 3), np.uint8)] * (6 - len(thumbs[i:i + 6]))) for i in range(0, len(thumbs), 6)]
        cv2.imwrite(out + '/folha.jpg', np.vstack(rows)); print('folha', len(shots), 'cortes', round(T, 2), 's'); return

    tmp = out + '/_v.mp4'
    pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '22', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    end = shots[-1][1]; fi = 0
    for i, sh in enumerate(shots):
        src = Src(sh[2]['clip'], sh[3])
        while fi / FPS < sh[1] and fi / FPS < end:
            im = render(src.frame(), fi / FPS, sh, fi)
            if fi == 0: cv2.imwrite(out + '/capa.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 92])
            pr.stdin.write(im.tobytes()); fi += 1
    pr.stdin.close(); pr.wait()
    trilha = spec.get('trilha')
    voz = '[1:a]loudnorm=I=-14:TP=-1.5:LRA=9,apad[v]'
    if trilha:
        cmd = ['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-i', wav, '-stream_loop', '-1', '-i', R + trilha, '-filter_complex',
               voz + f';[2:a]volume=0.10,afade=t=out:st={end - 1.2}:d=1.2[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]',
               '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-t', str(end), out + '/video.mp4']
    else:
        cmd = ['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-i', wav, '-filter_complex', voz, '-map', '0:v', '-map', '[v]',
               '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-t', str(end), out + '/video.mp4']
    subprocess.run(cmd, check=True); os.remove(tmp)
    print('ok', out + '/video.mp4', round(end, 2), 's', len(shots), 'cortes')


if __name__ == '__main__':
    main()
