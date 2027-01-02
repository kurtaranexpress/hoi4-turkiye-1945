#!/usr/bin/env python3
"""Yedi ana derdin mühürleri (hepsi burada çizilir, fotoğraf yok). python3 arac/gorsel/dert_ciz.py

Her derdin işareti üst çubuktaki göstergesiyle aynıdır. Süren dert kızıl halkalı koyu mühür (karar kategorisi, 48x40),
biten dert krem halkalı, defne dallı mühürdür (ulusal ruh, 64x64). uret.py bu klasörlere dokunmaz.
"""
import math, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import isle, cubuk_ciz as c
from cubuk_ciz import K, KREM, KIZIL
GFX = Path(__file__).resolve().parents[2] / "mod/turkiye1945/gfx/interface"


def kisla(d):  # miğfer
    d.pieslice([3 * K, 3.5 * K, 17 * K, 21.5 * K], 180, 360, fill=(112, 118, 74), outline=c.KENAR, width=K)
    c.sekil(d, c.n((1.2, 12.4), (18.8, 12.4), (18.8, 14.8), (1.2, 14.8)), (86, 92, 56)); c.cizgi(d, (150, 156, 104), 0.9, (6, 8.6), (8.4, 6.2))


ISARET = {"moskova": c.sovyet, "ekmek": c.gecim, "doviz": c.borc, "hurriyet": c.kurum, "kisla": kisla, "dogu": c.dogu, "azinlik": c.yurttas, "sehir": c.sehir}


def isaret(f, boy):
    im, d = c.tuval(20, 20); f(d); return im.resize((boy, boy), Image.LANCZOS)


def muhur(f, w, h, bitti):
    Z = 8; T = Image.new("RGBA", (w * Z, h * Z), (0, 0, 0, 0)); d = ImageDraw.Draw(T); cx, cy = w * Z // 2, h * Z // 2; R = (min(w, h) // 2 - (7 if bitti else 2)) * Z
    def daire(r, renk): d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=renk + (255,))
    if bitti:  # iki yanda defne dalı
        for s in (1, -1):
            for i in range(7):
                a = math.pi / 2 + s * (0.42 + i * 0.36); x, y = cx + (R + 3.4 * Z) * math.cos(a), cy + (R + 3.4 * Z) * math.sin(a)
                L = Image.new("RGBA", (12 * Z, 12 * Z), (0, 0, 0, 0)); ImageDraw.Draw(L).ellipse((1.5 * Z, 4.2 * Z, 10.5 * Z, 7.8 * Z), fill=(150, 168, 104, 255) if i % 2 else (116, 138, 82, 255), outline=(20, 24, 12, 255), width=Z // 2)
                T.alpha_composite(L.rotate(-math.degrees(a) + s * 55, Image.BICUBIC), (int(x - 6 * Z), int(y - 6 * Z)))
    daire(R, (8, 6, 6)); daire(R - Z, KREM if bitti else KIZIL); daire(R - 2.6 * Z, (8, 6, 6)); daire(R - 3.2 * Z, (44, 34, 32) if bitti else (28, 21, 20))
    b = int((R - 3.2 * Z) * 1.42); g = isaret(f, b)
    if not bitti: g = Image.blend(Image.new("RGBA", g.size, (0, 0, 0, 0)), g, 1.0)
    T.alpha_composite(g, (cx - b // 2, cy - b // 2))
    return isle.golge(T, 0, Z, Z, 0.6).resize((w, h), Image.LANCZOS)


if __name__ == "__main__":
    for ad, f in ISARET.items():
        isle.dds(muhur(f, 64, 64, True), GFX / f"ideas/t45_dert/bitti_{ad}.dds")
        isle.dds(muhur(f, 48, 40, False), GFX / f"decisions/t45_dert/{ad}.dds")
    print(len(ISARET), "dert mührü")
