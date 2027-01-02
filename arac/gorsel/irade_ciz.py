#!/usr/bin/env python3
"""Siyaset penceresinin dokuları: tek parça kâğıt, söz satırı, düğme, dosya etiketi. python3 arac/gorsel/irade_ciz.py [önizleme.png]
Başlık, bölüm adları ve çizgiler dokuya gömülüdür; yazılar icerik/irade_pencere.py'den gelir. Ölçüler iki dosyada buradan okunur."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
B = Path(__file__).resolve().parent
sys.path[:0] = [str(B), str(B.parent)]
import isle
from kabine_ciz import kagit, cini, MUREKKEP
from disisleri_ciz import yazi, SOLUK
HEDEF = B.parents[1] / "mod/turkiye1945/gfx/interface/irade/t45"
PW, BAS, ETIKET, SAT, KISI = 800, 96, 28, 50, 6
Y_AK = BAS + ETIKET; Y_DOSYA = Y_AK + SAT * KISI + 6; Y_DUGME = Y_DOSYA + 106; PH = Y_DUGME + 52
X_SOZ, SOZ_EN = 440, 330
DUG_EN, DUG_BOY, DUG_ARA = 176, 34, 12
ET_EN, ET_BOY = 252, 30
CIZGI = (196, 184, 160, 255)


def cerceve(d, w, h):
    for i in (0, 1): d.rectangle((i, i, w - 1 - i, h - 1 - i), outline=MUREKKEP + (255,))


def pencere():
    im = kagit(PW, PH, 0, 47); d = ImageDraw.Draw(im)
    im.paste(cini(PW - 4, 18), (2, 2)); d.line((2, 20, PW - 3, 20), fill=MUREKKEP + (255,), width=2)
    for y in (BAS - 7, BAS - 4): d.line((30, y, PW - 31, y), fill=MUREKKEP + (255,))
    yazi(im, "SİYASET", 30, 25, 22, MUREKKEP)
    yazi(im, "KUVVETLER", 30, BAS - 1, 12, SOLUK, 7); yazi(im, "SÖZ DEFTERİ", X_SOZ, BAS - 1, 12, SOLUK, 7); yazi(im, "DOSYA", 30, Y_DOSYA, 12, SOLUK, 7)
    for i in range(KISI): d.line((30, Y_AK + (i + 1) * SAT - 3, 412, Y_AK + (i + 1) * SAT - 3), fill=CIZGI)
    d.line((426, BAS + 8, 426, Y_DOSYA - 8), fill=CIZGI); d.line((30, Y_DOSYA - 2, PW - 31, Y_DOSYA - 2), fill=MUREKKEP + (255,))
    cerceve(d, PW, PH); return im


def dugme(w, h, koyu=False):
    im = kagit(w, h, 0, 48); d = ImageDraw.Draw(im); cerceve(d, w, h); d.rectangle((4, 4, w - 5, h - 5), outline=CIZGI)
    if koyu: d.rectangle((2, 2, 7, h - 3), fill=(168, 42, 32, 255))
    return im


if __name__ == "__main__":
    p = pencere(); isle.dds(p, HEDEF / "pencere.dds"); isle.dds(dugme(DUG_EN, DUG_BOY), HEDEF / "dugme.dds"); isle.dds(dugme(ET_EN, ET_BOY, True), HEDEF / "etiket.dds")
    s = Image.new("RGBA", (SOZ_EN, SAT), (0, 0, 0, 0)); ImageDraw.Draw(s).line((0, SAT - 3, SOZ_EN, SAT - 3), fill=CIZGI); isle.dds(s, HEDEF / "soz.dds")
    if len(sys.argv) > 1: p.save(sys.argv[1])
    print(PW, PH)
