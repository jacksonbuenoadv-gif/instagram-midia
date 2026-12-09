"""Objetos e cenários extras: escada, caixa, piso molhado, caminhão, poste, hospital, INSS, farmácia, CAT."""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import os
_FD = os.environ.get("REPO", "/home/claude/instagram-midia") + "/ferramentas/node_modules/@fontsource/montserrat/files/montserrat-latin-%d-normal.woff"
def F(w, s): return ImageFont.truetype(_FD % w, s)
from toon import part, vgrad, Char, soft_shadow

def ladder():
    im = Image.new("RGBA", (260, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rail = part((30, 760), (200, 160, 60), lambda dd, s: dd.rounded_rectangle((0, 0, 30 * s, 760 * s), radius=10 * s, fill=255), spec=0.3)
    im.alpha_composite(rail, (20, 0)); im.alpha_composite(rail, (210, 0)); d = ImageDraw.Draw(im)
    for y in range(60, 740, 95): d.rounded_rectangle((40, y, 220, y + 18), 6, fill=(170, 130, 50))
    return im
LADDER = ladder()

def box():
    return part((200, 160), (196, 150, 96), lambda d, s: d.rounded_rectangle((0, 0, 200 * s, 160 * s), radius=10 * s, fill=255), strength=0.3)
BOX = box()
def box_tape(img, x, y):
    d = ImageDraw.Draw(img); d.rectangle((x + 90, y, x + 110, y + 160), fill=(222, 190, 130))

def wet_sign():
    im = Image.new("RGBA", (200, 260), (0, 0, 0, 0))
    s = part((180, 240), (250, 204, 30), lambda d, s_: d.polygon([(90 * s_, 0), (180 * s_, 240 * s_), (0, 240 * s_)], fill=255), spec=0.3)
    im.alpha_composite(s, (10, 10)); d = ImageDraw.Draw(im)
    d.polygon([(100, 90), (130, 160), (70, 160)], outline=(30, 30, 30), width=6)
    d.text((100, 196), "PISO", font=F(900, 26), fill=(30, 30, 30), anchor="mm"); d.text((100, 226), "MOLHADO", font=F(900, 22), fill=(30, 30, 30), anchor="mm")
    return im
WET = wet_sign()

def truck():
    im = Image.new("RGBA", (760, 380), (0, 0, 0, 0))
    bau = part((470, 260), (236, 236, 240), lambda d, s: d.rounded_rectangle((0, 0, 470 * s, 260 * s), radius=12 * s, fill=255), strength=0.3)
    cab = part((210, 230), (30, 110, 190), lambda d, s: d.polygon([(0, 30 * s), (120 * s, 0), (190 * s, 70 * s), (210 * s, 230 * s), (0, 230 * s)], fill=255), spec=0.3)
    wheel = part((120, 120), (30, 30, 34), lambda d, s: d.ellipse((0, 0, 120 * s, 120 * s), fill=255), spec=0.1)
    hub = part((50, 50), (190, 190, 196), lambda d, s: d.ellipse((0, 0, 50 * s, 50 * s), fill=255), spec=0.4)
    im.alpha_composite(bau, (20, 20)); im.alpha_composite(cab, (500, 50)); d = ImageDraw.Draw(im)
    d.polygon([(560, 70), (640, 60), (680, 150), (560, 150)], fill=(170, 214, 240))
    d.rectangle((20, 270, 720, 300), fill=(60, 60, 66))
    for x in (60, 330, 560):
        im.alpha_composite(wheel, (x, 250)); im.alpha_composite(hub, (x + 35, 285))
    d.ellipse((690, 230, 720, 260), fill=(255, 230, 150))
    return im
TRUCK = truck()

def pole():
    im = Image.new("RGBA", (420, 1100), (0, 0, 0, 0))
    p = part((60, 1100), (150, 140, 128), lambda d, s: d.rectangle((0, 0, 60 * s, 1100 * s), fill=255), strength=0.3)
    im.alpha_composite(p, (180, 0)); d = ImageDraw.Draw(im)
    d.rectangle((40, 120, 380, 145), fill=(110, 100, 90))
    for x in (60, 210, 360): d.ellipse((x - 14, 92, x + 14, 124), fill=(90, 160, 90))
    return im
POLE = pole()

def building(label, color=(232, 228, 218), sign=(20, 80, 160), cross=False):
    im = Image.new("RGBA", (620, 640), (0, 0, 0, 0))
    b = part((600, 560), color, lambda d, s: d.rectangle((0, 0, 600 * s, 560 * s), fill=255), strength=0.25)
    im.alpha_composite(b, (10, 80)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((130, 20, 490, 120), 16, fill=sign)
    d.text((310, 70), label, font=F(900, 56), fill=(255, 255, 255), anchor="mm")
    for r in range(2):
        for c in range(4): d.rectangle((60 + c * 140, 170 + r * 150, 140 + c * 140, 270 + r * 150), fill=(170, 200, 228))
    d.rectangle((250, 470, 370, 640), fill=(90, 70, 56))
    if cross:
        d.rectangle((280, 140, 340, 300), fill=(220, 50, 50)); d.rectangle((230, 190, 390, 250), fill=(220, 50, 50))
    return im

def medica():
    m = Char("rh")
    m.top = (244, 246, 250)
    m.torso = part((220, 230), m.top, lambda d, s: d.rounded_rectangle((10 * s, 10 * s, 210 * s, 225 * s), radius=70 * s, fill=255), strength=0.3)
    from toon import capsule
    m.arm = part((52, 165), m.top, lambda d, s: capsule(d, s, 4, 4, 48, 160), strength=0.35)
    return m

def bolt(img, x, y, t):
    d = ImageDraw.Draw(img); a = int(160 + 95 * abs(math.sin(t * 8)))
    pts = [(x, y), (x + 40, y + 50), (x + 10, y + 60), (x + 55, y + 120), (x - 5, y + 70), (x + 20, y + 60)]
    d.polygon(pts, fill=(230, 40, 40, a))

def sparks(img, x, y, t, n=14):
    d = ImageDraw.Draw(img)
    for k in range(n):
        a = k * 2 * math.pi / n + t * 3; r = 30 + 60 * ((t * 3 + k * 0.37) % 1)
        d.line((x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5, x + math.cos(a) * r, y + math.sin(a) * r), fill=(255, 220, 80), width=5)
