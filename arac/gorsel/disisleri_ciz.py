#!/usr/bin/env python3
"""Dışişleri penceresinin dokusu: tek parça kâğıt. Başlık, bölüm adları, satır çizgileri ve küçük bayraklar dokuya gömülüdür;
sayılar ve yazılar icerik/disisleri.py'den gelir. Sıra iki dosyada aynı listeden okunur (KOMSU, DEVLET). python3 arac/gorsel/disisleri_ciz.py [önizleme.png]

Bayraklar 1945'in bayraklarının sadeleştirilmiş özgün çizimidir (48x32); arma ayrıntısı çizilmez.
"""
import sys, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
B = Path(__file__).resolve().parent
sys.path[:0] = [str(B), str(B.parent)]
import isle
from kabine_ciz import kagit, cini, MUREKKEP
HEDEF = B.parents[1] / "mod/turkiye1945/gfx/interface/disisleri/t45"
KOMSU = ["gre", "bul", "syr", "irq", "per", "yug"]   # icerik/komsu.py KOM ile aynı anahtarlar
DEVLET = ["sov", "usa", "eng"]
PW, BAS, ETIKET, KS, DS, ALT = 800, 96, 28, 62, 42, 44
Y_KOMSU = BAS + ETIKET; Y_DEVLET = Y_KOMSU + KS * len(KOMSU) + ETIKET; PH = Y_DEVLET + DS * len(DEVLET) + ALT
SOLUK = (138, 118, 92); BW, BH, K = 48, 32, 6


def yildiz(d, cx, cy, r, renk, n=5):
    p = []
    for i in range(n * 2):
        a = -math.pi / 2 + i * math.pi / n; q = r if i % 2 == 0 else r * .42; p.append((cx + q * math.cos(a), cy + q * math.sin(a)))
    d.polygon(p, fill=renk)


def serit(d, renkler, w=BW * K, h=BH * K):
    for i, c in enumerate(renkler): d.rectangle((0, h * i / len(renkler), w, h * (i + 1) / len(renkler)), fill=c)


def bayrak(ad):
    w, h = BW * K, BH * K; im = Image.new("RGBA", (w, h), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
    if ad == "gre":   # mavi zeminde beyaz haç (kara bayrağı)
        d.rectangle((0, 0, w, h), fill=(28, 88, 168)); d.rectangle((w / 2 - h * .1, 0, w / 2 + h * .1, h), fill="white"); d.rectangle((0, h * .4, w, h * .6), fill="white")
    elif ad == "bul": serit(d, [(250, 250, 250), (0, 150, 110), (214, 38, 18)])
    elif ad == "syr":
        serit(d, [(0, 122, 61), (250, 250, 250), (20, 20, 20)])
        for i in (-1, 0, 1): yildiz(d, w / 2 + i * w * .2, h / 2, h * .12, (206, 17, 38))
    elif ad == "irq":
        serit(d, [(20, 20, 20), (250, 250, 250), (0, 122, 61)]); d.polygon([(0, 0), (w * .22, 0), (w * .36, h / 2), (w * .22, h), (0, h)], fill=(206, 17, 38))
        for y in (.36, .64): yildiz(d, w * .14, h * y, h * .09, (250, 250, 250), 7)
    elif ad == "per": serit(d, [(35, 159, 64), (250, 250, 250), (218, 0, 0)]); d.ellipse((w / 2 - h * .1, h / 2 - h * .1, w / 2 + h * .1, h / 2 + h * .1), fill=(212, 160, 40))
    elif ad == "yug": serit(d, [(0, 56, 147), (250, 250, 250), (222, 0, 0)]); yildiz(d, w / 2, h / 2, h * .33, (252, 209, 22)); yildiz(d, w / 2, h / 2, h * .26, (222, 0, 0))
    elif ad == "sov": d.rectangle((0, 0, w, h), fill=(204, 0, 0)); yildiz(d, w * .2, h * .26, h * .15, (255, 215, 0))
    elif ad == "usa":
        serit(d, [(178, 34, 52) if i % 2 == 0 else (250, 250, 250) for i in range(13)]); d.rectangle((0, 0, w * .42, h * 7 / 13), fill=(60, 59, 110))
        for r in range(4):
            for c in range(5): d.ellipse((w * (.045 + c * .083) - K, h * (.07 + r * .125) - K, w * (.045 + c * .083) + K, h * (.07 + r * .125) + K), fill="white")
    elif ad == "eng":
        d.rectangle((0, 0, w, h), fill=(1, 33, 105))
        for a, b in (((0, 0), (w, h)), ((0, h), (w, 0))): d.line((a, b), fill="white", width=int(h * .2))
        for a, b in (((0, 0), (w, h)), ((0, h), (w, 0))): d.line((a, b), fill=(200, 16, 46), width=int(h * .07))
        d.rectangle((w / 2 - h * .17, 0, w / 2 + h * .17, h), fill="white"); d.rectangle((0, h * .33, w, h * .67), fill="white")
        d.rectangle((w / 2 - h * .1, 0, w / 2 + h * .1, h), fill=(200, 16, 46)); d.rectangle((0, h * .4, w, h * .6), fill=(200, 16, 46))
    im = im.resize((BW, BH), Image.LANCZOS); ImageDraw.Draw(im).rectangle((0, 0, BW - 1, BH - 1), outline=MUREKKEP + (255,))
    return im


def yazi(im, s, x, y, boy, renk, ara=9, agirlik=500):
    f = ImageFont.truetype(str(B / "font/oswald.ttf"), boy * 4); f.set_variation_by_axes([agirlik]); b = Image.new("RGBA", (PW * 4, boy * 8), (0, 0, 0, 0)); bd = ImageDraw.Draw(b); q = 0
    for c in s: bd.text((q, boy), c, font=f, fill=renk + (255,)); q += f.getlength(c) + ara
    im.alpha_composite(b.resize((PW, boy * 2), Image.LANCZOS), (x, y))


def pencere():
    im = kagit(PW, PH, 0, 43); d = ImageDraw.Draw(im)
    im.paste(cini(PW - 4, 18), (2, 2)); d.line((2, 20, PW - 3, 20), fill=MUREKKEP + (255,), width=2)
    for y in (BAS - 7, BAS - 4): d.line((30, y, PW - 31, y), fill=MUREKKEP + (255,))
    yazi(im, "DIŞİŞLERİ", 30, 25, 22, MUREKKEP)
    yazi(im, "KOMŞULAR", 30, BAS - 1, 12, SOLUK, 7); yazi(im, "BÜYÜK DEVLETLER", 30, Y_DEVLET - ETIKET + 1, 12, SOLUK, 7)
    for i, ad in enumerate(KOMSU):
        y = Y_KOMSU + i * KS; im.paste(bayrak(ad), (30, y + 8)); d.line((30, y + KS - 1, PW - 31, y + KS - 1), fill=(196, 184, 160, 255))
    for i, ad in enumerate(DEVLET):
        y = Y_DEVLET + i * DS; im.paste(bayrak(ad), (30, y + 5)); d.line((30, y + DS - 1, PW - 31, y + DS - 1), fill=(196, 184, 160, 255))
    for i in (0, 1):
        d.line((i, 0, i, PH), fill=MUREKKEP + (255,)); d.line((PW - 1 - i, 0, PW - 1 - i, PH), fill=MUREKKEP + (255,)); d.line((0, i, PW, i), fill=MUREKKEP + (255,)); d.line((0, PH - 1 - i, PW, PH - 1 - i), fill=MUREKKEP + (255,))
    return im


if __name__ == "__main__":
    im = pencere(); isle.dds(im, HEDEF / "pencere.dds")
    if len(sys.argv) > 1: im.save(sys.argv[1])
    print(im.size)
