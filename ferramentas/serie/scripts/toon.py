"""Personagens e cenários em estilo 'bonequinho 3D' desenhados em código (PIL + numpy)."""
import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter

SS = 2  # supersampling

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))

def shade_mask(mask, color, light=(0.32, 0.25), strength=0.55, edge=0.28, spec=0.18):
    """mask: L image (já no tamanho final*SS). Devolve RGBA sombreado como esfera/volume."""
    m = np.asarray(mask, dtype=np.float32) / 255.0
    h, w = m.shape
    ys, xs = np.nonzero(m > 0.5)
    if len(xs) == 0: return Image.new("RGBA", mask.size, (0, 0, 0, 0))
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    bw, bh = max(1, x1 - x0), max(1, y1 - y0)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx - x0) / bw; ny = (yy - y0) / bh
    d = np.hypot(nx - light[0], (ny - light[1]) * 1.0)
    f = 1.16 - strength * np.clip(d, 0, 1.4)
    rad = max(2, int(min(bw, bh) * 0.12))
    bl = np.asarray(mask.filter(ImageFilter.GaussianBlur(rad)), dtype=np.float32) / 255.0
    f *= (1 - edge) + edge * np.clip((bl - 0.5) * 2, 0, 1)
    sp = np.exp(-((nx - light[0] + 0.05) ** 2 + (ny - light[1] + 0.03) ** 2) / 0.012) * spec
    c = np.array(color, dtype=np.float32)
    rgb = np.clip(c[None, None, :] * f[..., None] + 255 * sp[..., None], 0, 255)
    out = np.dstack([rgb, m * 255]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")

def part(size, color, draw, **kw):
    """size=(w,h) final; draw(d, s) desenha a máscara em escala s=SS."""
    w, h = size
    mk = Image.new("L", (w * SS, h * SS), 0)
    draw(ImageDraw.Draw(mk), SS)
    img = shade_mask(mk, color, **kw)
    return img.resize((w, h), Image.LANCZOS)

def capsule(d, s, x0, y0, x1, y1):
    r = min(x1 - x0, y1 - y0) / 2
    d.rounded_rectangle((x0 * s, y0 * s, x1 * s, y1 * s), radius=r * s, fill=255)

def soft_shadow(w, h, alpha=90):
    im = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse((w * 0.5, h * 0.5, w * 1.5, h * 1.5), fill=(0, 0, 0, alpha))
    return im.filter(ImageFilter.GaussianBlur(h * 0.35))

# ---------------- personagens ----------------
CW, CH = 440, 660   # canvas do personagem; pés em (220, 645)
SKIN_J = (150, 98, 66); HAIR_J = (28, 22, 20)
SKIN_C = (224, 172, 130); HAIR_C = (92, 58, 34)
SKIN_A = (236, 190, 152); HAIR_A = (60, 34, 26)

class Char:
    def __init__(self, who):
        self.who = who
        if who == "jackson":
            self.skin, self.hair = SKIN_J, HAIR_J; top = (32, 46, 78); pants = (28, 40, 68); shoe = (25, 20, 20)
        elif who == "carlos":
            self.skin, self.hair = SKIN_C, HAIR_C; top = (38, 104, 178); pants = (58, 62, 72); shoe = (40, 34, 30)
        elif who == "joao":
            self.skin, self.hair = (176, 120, 84), (30, 24, 22); top = (236, 118, 36); pants = (52, 78, 130); shoe = (60, 44, 30)
        else:
            self.skin, self.hair = SKIN_A, HAIR_A; top = (158, 38, 62); pants = (40, 40, 52); shoe = (30, 25, 25)
        self.top, self.pants = top, pants
        self.head = part((240, 240), self.skin, lambda d, s: d.ellipse((10 * s, 10 * s, 230 * s, 230 * s), fill=255), strength=0.42)
        self.ear = part((50, 60), self.skin, lambda d, s: d.ellipse((5 * s, 5 * s, 45 * s, 55 * s), fill=255))
        self.torso = part((220, 230), top, lambda d, s: d.rounded_rectangle((10 * s, 10 * s, 210 * s, 225 * s), radius=70 * s, fill=255), strength=0.45)
        self.arm = part((52, 165), top, lambda d, s: capsule(d, s, 4, 4, 48, 160), strength=0.5)
        self.hand = part((56, 56), self.skin, lambda d, s: d.ellipse((4 * s, 4 * s, 52 * s, 52 * s), fill=255))
        self.leg = part((58, 150), pants, lambda d, s: capsule(d, s, 4, 0, 54, 146), strength=0.45)
        self.shoe = part((80, 44), shoe, lambda d, s: d.ellipse((4 * s, 4 * s, 76 * s, 40 * s), fill=255), spec=0.35)
        self.hairimg = self._hair()
        if who == "joao":
            def hd(d, s):
                d.chord((20 * s, 10 * s, 260 * s, 230 * s), 180, 360, fill=255)
                d.rounded_rectangle((0, 112 * s, 280 * s, 138 * s), radius=12 * s, fill=255)
            self.helmet = part((280, 140), (250, 196, 30), hd, strength=0.4, spec=0.35)
        if who == "rh":
            self.fringe = part((300, 250), self.hair, lambda d, s: (d.chord((36 * s, 34 * s, 264 * s, 190 * s), 180, 360, fill=255), d.ellipse((110*s,0,190*s,70*s), fill=255)), strength=0.35, spec=0.15)
        self.shadow = soft_shadow(200, 40, 110)

    def _hair(self):
        if self.who == "jackson":
            def dr(d, s):
                rng = np.random.default_rng(3)
                for _ in range(60):
                    a = rng.uniform(math.pi * 1.02, math.pi * 1.98); rr = rng.uniform(70, 118)
                    cx = 150 + math.cos(a) * rr * 1.08; cy = 150 + math.sin(a) * rr * 0.92
                    r = rng.uniform(24, 40); d.ellipse(((cx - r) * s, (cy - r) * s, (cx + r) * s, (cy + r) * s), fill=255)
                d.ellipse((40 * s, 52 * s, 260 * s, 160 * s), fill=255)
                for cx, cy, r in ((44, 150, 26), (256, 150, 26), (40, 128, 30), (260, 128, 30)):
                    d.ellipse(((cx - r) * s, (cy - r) * s, (cx + r) * s, (cy + r) * s), fill=255)
            return part((300, 220), self.hair, dr, strength=0.35, spec=0.05, edge=0.15)
        if self.who in ("carlos", "joao"):
            def dr(d, s):
                d.chord((28 * s, 22 * s, 272 * s, 230 * s), 180, 360, fill=255)
                d.rectangle((28 * s, 120 * s, 50 * s, 150 * s), fill=255); d.rectangle((250 * s, 120 * s, 272 * s, 150 * s), fill=255)
            return part((300, 220), self.hair, dr, strength=0.4, spec=0.12)
        def dr(d, s):
            d.ellipse((110 * s, 0, 190 * s, 70 * s), fill=255)                     # coque
            d.chord((26 * s, 34 * s, 274 * s, 250 * s), 170, 370, fill=255)
            d.rounded_rectangle((24 * s, 120 * s, 62 * s, 215 * s), radius=18 * s, fill=255)
            d.rounded_rectangle((238 * s, 120 * s, 276 * s, 215 * s), radius=18 * s, fill=255)
        return part((300, 250), self.hair, dr, strength=0.35, spec=0.15)

    def render(self, mouth=0.0, blink=False, armL=12, armR=-12, legL=0, legR=0, mood="neutro", sling=False,
               bob=0, look=0, hold=None, upper_only=False):
        im = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
        cx = CW // 2; by = int(round(bob))
        if not upper_only:
            im.alpha_composite(self.shadow, (cx - 200, 600))
            for sgn, ang in ((-1, legL), (1, legR)):
                lg = self.leg.rotate(ang, resample=Image.BICUBIC, expand=True, center=(29, 4))
                hx = cx + sgn * 40
                im.alpha_composite(lg, (int(hx - lg.width / 2 + math.sin(math.radians(ang)) * 70), int(470 + by * 0.3)))
                fx = hx + math.sin(math.radians(-ang)) * 135
                im.alpha_composite(self.shoe, (int(fx - 40 + sgn * 8), int(598 + by * 0.3 - abs(ang) * 0.3)))
        # braço de trás (esquerdo da tela)
        def arm(sgn, ang):
            sh = (cx + sgn * 95, 340 + by)
            L = 140; a = math.radians(ang)
            # o braço pende para baixo; ang>0 abre para fora
            ex, ey = sh[0] + sgn * math.sin(a) * L, sh[1] + math.cos(a) * L
            rot = self.arm.rotate(sgn * ang, resample=Image.BICUBIC, expand=True)
            im.alpha_composite(rot, (int((sh[0] + ex) / 2 - rot.width / 2), int((sh[1] + ey) / 2 - rot.height / 2)))
            im.alpha_composite(self.hand, (int(ex - 28), int(ey - 28)))
            return ex, ey
        tx, ty = cx - 110, 300 + by
        im.alpha_composite(self.torso, (tx, ty))
        d = ImageDraw.Draw(im)
        if self.who == "jackson":   # lapelas, camisa escura e gravata vermelha
            d.polygon([(cx - 52, ty + 14), (cx + 52, ty + 14), (cx, ty + 120)], fill=(22, 26, 36))
            d.polygon([(cx - 13, ty + 22), (cx + 13, ty + 22), (cx + 17, ty + 120), (cx, ty + 142), (cx - 17, ty + 120)], fill=(170, 34, 40))
            for k in range(6):
                yy = ty + 34 + k * 17; d.line((cx - 10, yy, cx + 10, yy + 6), fill=(215, 80, 70), width=3)
            d.line((cx - 60, ty + 12, cx - 8, ty + 150), fill=(20, 30, 54), width=6)
            d.line((cx + 60, ty + 12, cx + 8, ty + 150), fill=(20, 30, 54), width=6)
            d.ellipse((cx - 6, ty + 175, cx + 6, ty + 187), fill=(18, 26, 46))
        elif self.who in ("carlos", "joao"):  # faixa refletiva do uniforme
            d.rounded_rectangle((tx + 14, ty + 120, tx + 206, ty + 140), radius=4, fill=(255, 150, 40))
            d.rounded_rectangle((tx + 14, ty + 126, tx + 206, ty + 132), radius=2, fill=(240, 240, 230))
            d.polygon([(cx - 38, ty + 12), (cx + 38, ty + 12), (cx, ty + 56)], fill=(28, 80, 140))
        else:
            d.polygon([(cx - 34, ty + 12), (cx + 34, ty + 12), (cx, ty + 60)], fill=self.skin)
            d.ellipse((cx - 8, ty + 62, cx + 8, ty + 78), fill=(240, 210, 120))
        arm(-1, armL)
        if sling:   # braço direito engessado na tipoia
            d = ImageDraw.Draw(im)
            d.rounded_rectangle((cx - 20, ty + 92, cx + 118, ty + 142), radius=24, fill=(245, 245, 245), outline=(200, 205, 215), width=3)
            d.line((cx + 96, ty + 10, cx - 10, ty + 110), fill=(235, 235, 240), width=14)
            d.ellipse((cx - 40, ty + 98, cx - 2, ty + 136), fill=self.skin)
        else:
            hx, hy = arm(1, armR)
            if hold == "papel":
                d = ImageDraw.Draw(im)
                d.rectangle((hx - 10, hy - 70, hx + 64, hy + 20), fill=(250, 250, 246), outline=(180, 180, 180), width=2)
                for k in range(4): d.line((hx, hy - 54 + k * 16, hx + 54, hy - 54 + k * 16), fill=(150, 160, 180), width=3)
                d.line((hx + 8, hy - 60, hx + 46, hy - 60), fill=(200, 60, 60), width=4)
                im.alpha_composite(self.hand, (int(hx - 28), int(hy - 28)))
        # cabeça
        hy0 = 70 + by
        hx0 = int(cx - 120 + look)
        im.alpha_composite(self.ear, (hx0 - 18, hy0 + 104)); im.alpha_composite(self.ear, (hx0 + 208, hy0 + 104))
        if self.who == "rh": im.alpha_composite(self.hairimg, (hx0 - 30, hy0 - 40))
        im.alpha_composite(self.head, (hx0, hy0))
        d = ImageDraw.Draw(im)
        fx, fy = hx0 + 120 + look * 0.4, hy0 + 128
        ex = 38
        for sg in (-1, 1):
            x = fx + sg * ex
            if blink or mood == "dor":
                if mood == "dor":
                    d.line((x - 13, fy - 6, x + 13, fy + 2 if sg < 0 else fy - 14), fill=(30, 22, 20), width=5)
                d.arc((x - 13, fy - 4, x + 13, fy + 12), 200, 340, fill=(30, 22, 20), width=5)
            else:
                d.ellipse((x - 12, fy - 17, x + 12, fy + 17), fill=(28, 22, 22))
                d.ellipse((x - 6 + 2, fy - 11, x + 2, fy - 4), fill=(255, 255, 255))
            # sobrancelhas
            if mood in ("bravo", "firme"):
                d.line((x - 18, fy - 34 + (sg * -5), x + 18, fy - 34 + (sg * 5)), fill=(30, 22, 20), width=7)
            elif mood in ("triste", "dor"):
                d.line((x - 18, fy - 32 - (sg * 6), x + 18, fy - 32 + (sg * 6)), fill=(30, 22, 20), width=7)
            else:
                d.arc((x - 20, fy - 44, x + 20, fy - 22), 200, 340, fill=(30, 22, 20), width=7)
        if self.who == "jackson":   # óculos redondos
            for sg in (-1, 1):
                x = fx + sg * ex
                d.ellipse((x - 30, fy - 30, x + 30, fy + 30), outline=(120, 72, 44), width=6)
                d.arc((x - 22, fy - 24, x + 10, fy + 8), 200, 260, fill=(255, 255, 255), width=3)
            d.arc((fx - 12, fy - 10, fx + 12, fy + 8), 200, 340, fill=(120, 72, 44), width=5)
            d.line((fx - ex - 30, fy - 4, fx - 110, fy - 14), fill=(120, 72, 44), width=5)
            d.line((fx + ex + 30, fy - 4, fx + 110, fy - 14), fill=(120, 72, 44), width=5)
        # bochechas
        for sg in (-1, 1):
            cxx = fx + sg * 62
            ch = Image.new("RGBA", (90, 70), (230, 110, 100, 0)); ImageDraw.Draw(ch).ellipse((15, 15, 75, 55), fill=(230, 110, 100, 70))
            im.alpha_composite(ch.filter(ImageFilter.GaussianBlur(7)), (int(cxx - 45), int(fy + 7)))
        d = ImageDraw.Draw(im)
        my = fy + 52
        if mouth > 0.08:
            hgt = 6 + mouth * 30; wd = 22 + mouth * 6
            d.ellipse((fx - wd, my - hgt / 2, fx + wd, my + hgt / 2), fill=(90, 30, 34))
            d.ellipse((fx - wd * 0.55, my + hgt * 0.05, fx + wd * 0.55, my + hgt / 2), fill=(210, 90, 100))
        elif mood in ("triste", "dor"):
            d.arc((fx - 22, my - 2, fx + 22, my + 22), 200, 340, fill=(80, 30, 34), width=6)
        elif mood in ("bravo", "firme"):
            d.line((fx - 18, my + 4, fx + 18, my + 4), fill=(80, 30, 34), width=6)
        else:
            d.arc((fx - 26, my - 22, fx + 26, my + 12), 30, 150, fill=(80, 30, 34), width=6)
        if self.who == "rh":
            im.alpha_composite(self.fringe, (hx0 - 30, hy0 - 40))
        if self.who != "rh":
            off = {"jackson": (-30, -68), "carlos": (-30, -38), "joao": (-30, -38)}[self.who]
            im.alpha_composite(self.hairimg, (hx0 + off[0], hy0 + off[1]))
            if self.who == "joao":
                im.alpha_composite(self.helmet, (hx0 - 20, hy0 - 52))
        return im

# ---------------- moto ----------------
def moto_img():
    W_, H_ = 520, 300
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    wheel = part((140, 140), (34, 34, 38), lambda d, s: d.ellipse((4 * s, 4 * s, 136 * s, 136 * s), fill=255), spec=0.1)
    hub = part((56, 56), (180, 184, 192), lambda d, s: d.ellipse((2 * s, 2 * s, 54 * s, 54 * s), fill=255), spec=0.4)
    body = part((330, 130), (214, 40, 46), lambda d, s: d.polygon([(10 * s, 70 * s), (90 * s, 20 * s), (250 * s, 30 * s), (320 * s, 60 * s), (300 * s, 120 * s), (40 * s, 120 * s)], fill=255), spec=0.35)
    seat = part((150, 40), (30, 28, 30), lambda d, s: d.rounded_rectangle((4 * s, 4 * s, 146 * s, 36 * s), radius=16 * s, fill=255))
    d = ImageDraw.Draw(im)
    d.line((400, 140, 440, 230), fill=(120, 124, 134), width=12)
    d.line((400, 140, 420, 80), fill=(60, 60, 66), width=10); d.line((404, 82, 450, 72), fill=(40, 40, 44), width=12)
    for x in (40, 360):
        im.alpha_composite(wheel, (x, 150)); im.alpha_composite(hub, (x + 42, 192))
    im.alpha_composite(body, (100, 110)); im.alpha_composite(seat, (150, 92))
    d = ImageDraw.Draw(im); d.ellipse((418, 112, 448, 142), fill=(255, 236, 160))
    return im

# ---------------- utilidades de cena ----------------
def vgrad(w, h, c0, c1):
    a = np.linspace(0, 1, h)[:, None, None]
    arr = np.array(c0)[None, None, :] * (1 - a) + np.array(c1)[None, None, :] * a
    return Image.fromarray(np.repeat(arr, w, axis=1).astype(np.uint8), "RGB").convert("RGBA")
