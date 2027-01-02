#!/usr/bin/env python3
"""Bakanlar Kurulu penceresinin iş sayfası: bakanın künyesi, üç öncelik, masadaki dosya. python3 arac/gorsel/bakan_ciz.py [önizleme.png]
Bölüm adları ve çizgiler dokuya gömülüdür; yazılar icerik/bakan_pencere.py'den gelir. Ölçüler iki dosyada buradan okunur."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
B = Path(__file__).resolve().parent
sys.path[:0] = [str(B), str(B.parent)]
import isle
from kabine_ciz import kagit, MUREKKEP, KIRMIZI, KAGIT
from disisleri_ciz import yazi, SOLUK
HEDEF = B.parents[1] / "mod/turkiye1945/gfx/interface/bakan/t45"
PW, UST = 800, 304                       # üstteki pencerenin eni ve boyu (kabine_ciz.PW, PH)
Y_ONC, Y_DOS, PH = 76, 186, 384          # öncelik ve dosya bölümlerinin başı, sayfanın boyu
Y_YON, YON_EN, YON_BOY, YON_ARA = Y_ONC + 24, 236, 32, 16
Y_KARAR, KAR_EN, KAR_BOY = Y_DOS + 134, 362, 32
CIZGI = (196, 184, 160, 255)


def kenar(d, w, h):
    for i in (0, 1): d.line((i, 0, i, h), fill=MUREKKEP + (255,)); d.line((w - 1 - i, 0, w - 1 - i, h), fill=MUREKKEP + (255,)); d.line((0, h - 1 - i, w, h - 1 - i), fill=MUREKKEP + (255,))


def dugme(w, h, t):
    im = kagit(w, h, 0, t); d = ImageDraw.Draw(im)
    for i in (0, 1): d.rectangle((i, i, w - 1 - i, h - 1 - i), outline=MUREKKEP + (255,))
    d.rectangle((4, 4, w - 5, h - 5), outline=CIZGI); return im


if __name__ == "__main__":
    im = kagit(PW, PH, 0, 61); d = ImageDraw.Draw(im); kenar(d, PW, PH)
    for y in (Y_ONC, Y_DOS): d.line((30, y, PW - 31, y), fill=CIZGI)
    yazi(im, "ÖNCELİĞİ", 30, Y_ONC - 1, 12, SOLUK, 7); yazi(im, "MASASINDAKİ DOSYA", 30, Y_DOS - 1, 12, SOLUK, 7)
    isle.dds(im, HEDEF / "sayfa.dds"); sayfa = im
    isle.dds(dugme(YON_EN, YON_BOY, 62), HEDEF / "yon.dds"); isle.dds(dugme(KAR_EN, KAR_BOY, 63), HEDEF / "karar.dds"); isle.dds(dugme(150, 26, 64), HEDEF / "gecis.dds")
    isle.dds(Image.new("RGBA", (YON_EN, 4), KIRMIZI + (255,)), HEDEF / "secili.dds")
    isle.dds(Image.new("RGBA", (14, 8), (35, 117, 63, 255)), HEDEF / "dolu.dds")
    b = Image.new("RGBA", (14, 8), CIZGI); isle.dds(b, HEDEF / "bos.dds")
    t = Image.new("RGBA", (46, 18), KIRMIZI + (255,)); ImageDraw.Draw(t).rectangle((0, 0, 45, 17), outline=MUREKKEP + (255,))
    y = Image.new("RGBA", (PW, 40), (0, 0, 0, 0)); yazi(y, "DOSYA", 6, -2, 11, KAGIT, 5); t.alpha_composite(y.crop((0, 0, 46, 18))); isle.dds(t, HEDEF / "etiket.dds")
    r = Image.new("RGBA", (72, 72), (0, 0, 0, 0)); ImageDraw.Draw(r).ellipse((2, 2, 69, 69), fill=KIRMIZI + (255,), outline=(246, 237, 214, 255), width=4); isle.dds(r.resize((18, 18), Image.LANCZOS), HEDEF / "sayi.dds")
    if len(sys.argv) > 1: sayfa.save(sys.argv[1])
