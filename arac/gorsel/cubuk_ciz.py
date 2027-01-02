#!/usr/bin/env python3
"""Üst gösterge çubuğunun simgelerini çizer (hepsi bu depoda çizildi, dışarıdan görsel yok). python3 arac/gorsel/cubuk_ciz.py"""
import math, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import isle
HEDEF = Path(__file__).resolve().parents[2] / "mod/turkiye1945/gfx/interface/cubuk/t45"
K = 12  # büyük çizip küçültme katı
KENAR = (24, 18, 12, 255)


def tuval(w, h): im = Image.new("RGBA", (w * K, h * K), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def n(*p): return [(x * K, y * K) for x, y in p]
def yildiz(cx, cy, R, r, u, a0=-90): return n(*[(cx + (R if i % 2 == 0 else r) * math.cos(math.radians(a0 + i * 180 / u)), cy + (R if i % 2 == 0 else r) * math.sin(math.radians(a0 + i * 180 / u))) for i in range(u * 2)])


def sekil(d, p, renk, kalin=1.0):
    d.polygon(p, fill=renk); d.line(p + p[:2], fill=KENAR, width=int(kalin * K), joint="curve")


def daire(d, cx, cy, r, renk, kalin=1.0): d.ellipse([(cx - r) * K, (cy - r) * K, (cx + r) * K, (cy + r) * K], fill=renk, outline=KENAR, width=int(kalin * K))
def kutu(d, x0, y0, x1, y1, renk, kalin=0.8): d.rectangle([x0 * K, y0 * K, x1 * K, y1 * K], fill=renk, outline=KENAR, width=int(kalin * K))
def cizgi(d, renk, kalin, *p): d.line(n(*p), fill=renk, width=int(kalin * K), joint="curve")


def sovyet(d): sekil(d, yildiz(10, 10.8, 9.3, 3.8, 5), (206, 40, 30))
def bati(d):
    daire(d, 10, 10, 8.6, (40, 84, 146)); sekil(d, yildiz(10, 10, 8.2, 2.3, 4), (236, 232, 218), 0.6)
def gecim(d):  # somun ekmek
    sekil(d, n((1.5, 12), (3, 7.5), (7, 5), (13, 5), (17, 7.5), (18.5, 12), (17, 15.5), (3, 15.5)), (204, 142, 66))
    for x in (6, 10, 14): cizgi(d, (116, 70, 26), 1.2, (x - 1.2, 11.5), (x + 1, 7.3))
def kurum(d):  # sütunlu bina
    sekil(d, n((1.5, 7.2), (10, 1.8), (18.5, 7.2)), (226, 214, 184))
    for x in (3.6, 8.6, 13.6): kutu(d, x, 7.6, x + 2.8, 15, (226, 214, 184), 0.6)
    kutu(d, 1.5, 15, 18.5, 18, (226, 214, 184))
def borc(d):  # üst üste paralar
    for i in range(4):
        y = 15 - i * 3.3; d.ellipse([3 * K, (y - 2.6) * K, 17 * K, (y + 3.2) * K], fill=(222, 178, 64) if i == 3 else (182, 138, 42), outline=KENAR, width=int(0.9 * K))
def kultur(d):  # açık kitap
    sekil(d, n((10, 5.5), (6, 3.6), (1.4, 4.4), (1.4, 15.4), (6, 14.6), (10, 16.6)), (236, 228, 206)); sekil(d, n((10, 5.5), (14, 3.6), (18.6, 4.4), (18.6, 15.4), (14, 14.6), (10, 16.6)), (214, 202, 172))
    for y in (7.6, 10, 12.2): cizgi(d, (120, 104, 78), 0.7, (3.4, y - 0.4), (8, y + 0.5)); cizgi(d, (120, 104, 78), 0.7, (12, y + 0.5), (16.6, y - 0.4))
def dogu(d):  # karlı dağ
    sekil(d, n((8.5, 17), (14, 6.5), (19, 17)), (92, 104, 112)); sekil(d, n((1, 17), (8, 3), (15, 17)), (124, 136, 140)); sekil(d, n((5.6, 7.8), (8, 3), (10.4, 7.8), (8.8, 7), (7.6, 8.6)), (244, 244, 240), 0.5)
def yurttas(d):  # eşit kefeli terazi
    c = (232, 200, 112)
    for r, w in ((KENAR, 2.6), (c, 1.3)): cizgi(d, r, w, (10, 2.5), (10, 16.5)); cizgi(d, r, w, (3.5, 5), (16.5, 5)); cizgi(d, r, w, (5.5, 17), (14.5, 17))
    for x in (4.2, 15.8):
        cizgi(d, c, 0.6, (x, 5), (x - 2.8, 11)); cizgi(d, c, 0.6, (x, 5), (x + 2.8, 11)); d.pieslice([(x - 3.4) * K, 7.6 * K, (x + 3.4) * K, 14.4 * K], 0, 180, fill=c, outline=KENAR, width=int(0.7 * K))
def ulku(d):  # doğan güneş
    for a in range(-170, 0, 32): cizgi(d, (250, 206, 84), 1.5, (10 + 7 * math.cos(math.radians(a)), 14 + 7 * math.sin(math.radians(a))), (10 + 10.5 * math.cos(math.radians(a)), 14 + 10.5 * math.sin(math.radians(a))))
    d.pieslice([4.4 * K, 8.4 * K, 15.6 * K, 19.6 * K], 180, 360, fill=(250, 190, 56), outline=KENAR, width=int(0.8 * K)); kutu(d, 1.5, 14, 18.5, 16.6, (74, 110, 72))
def catlak(d):  # çatlayan yıldız
    sovyet(d); cizgi(d, (18, 12, 10), 1.9, (11.5, 1), (8.6, 7), (11.8, 10.6), (8.4, 14), (10.4, 19.5))

def sehir(d):  # yan yana iki ev, biri eğri çatılı
    kutu(d, 2, 10, 9.6, 17.4, (196, 168, 128)); sekil(d, n((0.8, 10.6), (4.6, 4.6), (10.8, 9.2)), (150, 66, 44)); kutu(d, 4.4, 12.8, 7, 17.4, (70, 46, 30), 0.6)
    kutu(d, 10.4, 7.6, 18, 17.4, (222, 204, 170)); sekil(d, n((9.4, 8), (14.2, 2.4), (19, 8)), (176, 62, 44))
    for x in (11.8, 15): kutu(d, x, 10, x + 1.9, 12.4, (246, 208, 104), 0.5)
def sandik(d):  # oy sandığı
    sekil(d, n((6, 1.6), (14, 1.6), (14, 9), (6, 9)), (240, 234, 216), 0.7); cizgi(d, (176, 40, 36), 1.3, (8, 4.6), (9.6, 6.4), (12.4, 3.2))
    kutu(d, 2, 8, 18, 17.8, (134, 92, 54)); kutu(d, 5, 9.2, 15, 10.8, (40, 26, 16), 0.3)


# Tema: yükleme ekranlarıyla aynı üç renk. Sıcak siyah zemin, krem çizgi, kızıl vurgu.
KREM = (226, 214, 190); KIZIL = (176, 34, 36); CIZGI = (116, 100, 82)


def zemin(w, h, acik=(40, 31, 29), koyu=(22, 17, 16), kenar=CIZGI, baslik=0, kose=False):
    """Pencere, satır ve kutu zemini: hafif kâğıt dokulu koyu yüzey, ince krem çizgi. baslik: üstte kızıl çizgiyle ayrılan şeridin yüksekliği."""
    import numpy as np
    t = np.linspace(0, 1, h)[:, None, None]; a = np.array(acik, float) * (1 - t) + np.array(koyu, float) * t
    a = a + np.random.default_rng(w * 1000 + h).normal(0, 1.6 if w * h > 4000 else 0, (h, w, 1))
    im = Image.fromarray(np.dstack([a.clip(0, 255), np.full((h, w, 1), 244.0)]).astype("uint8"), "RGBA"); d = ImageDraw.Draw(im)
    if baslik:
        d.rectangle((2, 2, w - 3, baslik), fill=(30, 22, 21, 250)); d.line((2, baslik + 1, w - 3, baslik + 1), fill=KIZIL + (255,), width=2)
    d.rectangle((0, 0, w - 1, h - 1), outline=(8, 6, 6, 255)); d.rectangle((1, 1, w - 2, h - 2), outline=kenar + (255,))
    if kose:  # alt köşelerde krem iç çentik
        for x, y, sx, sy in ((5, h - 6, 1, -1), (w - 6, h - 6, -1, -1)):
            d.line((x, y, x + 12 * sx, y), fill=KREM + (200,)); d.line((x, y, x, y + 12 * sy), fill=KREM + (200,))
    return im


def dugme_zemin(w, h):
    """Basılacak yer: kızıl yüzey, krem çizgi."""
    return zemin(w, h, (156, 34, 36), (104, 20, 24), (222, 200, 170))


def kaydet(im, ad): isle.dds(im, HEDEF / f"{ad}.dds")


if __name__ == "__main__":
    for i, f in enumerate((sovyet, bati, gecim, kurum, borc, kultur, dogu, yurttas, ulku, catlak, sehir, sandik), 1):
        im, d = tuval(20, 20); f(d); kaydet(im.resize((20, 20), Image.LANCZOS), f"gosterge_{i}"); kaydet(im.resize((16, 16), Image.LANCZOS), f"kucuk_{i}")
    # Sade görünüm: krem kâğıt kutular, mürekkep çizgi. Yazılar t45_g16 ve t45_m18 ile koyu yazılır (icerik/kabine.py).
    from kabine_ciz import kagit, MUREKKEP, KIRMIZI
    SOLUK = (138, 118, 92)
    im = kagit(57, 18, tohum=21); d = ImageDraw.Draw(im); d.rectangle((0, 0, 56, 17), outline=(30, 18, 10, 255)); kaydet(im, "kutu")
    im = Image.new("RGBA", (230, 26), (0, 0, 0, 0)); ImageDraw.Draw(im).line((0, 25, 229, 25), fill=SOLUK + (130,)); kaydet(im, "satir")
    im = kagit(250, 382, kenar=2, tohum=22); d = ImageDraw.Draw(im); d.line((12, 33, 237, 33), fill=MUREKKEP + (255,)); d.line((12, 35, 237, 35), fill=KIRMIZI + (255,)); kaydet(im, "pano")
    im, d = tuval(20, 20); cizgi(d, (35, 117, 63), 2.6, (4, 10.5), (8.5, 15), (16.5, 5)); kaydet(im.resize((20, 20), Image.LANCZOS), "tik")
    im = kagit(26, 26, kenar=1, tohum=23); d = ImageDraw.Draw(im); d.rectangle((12, 6, 13, 19), fill=MUREKKEP); d.rectangle((6, 12, 19, 13), fill=MUREKKEP); kaydet(im, "arti")
    im = Image.new("RGBA", (26, 26), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for u in (0, 1): d.line((7 + u, 7, 18 + u, 18), fill=MUREKKEP + (255,)); d.line((18 + u, 7, 7 + u, 18), fill=MUREKKEP + (255,))
    kaydet(im, "kapat")
