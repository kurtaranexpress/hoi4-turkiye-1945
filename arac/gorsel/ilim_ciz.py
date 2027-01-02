#!/usr/bin/env python3
"""Araştırma ağacının geçici dokuları. Var olan dosyanın üstüne yazmaz; asıl çizimler gelince dosya adları aynı kalır. python3 arac/gorsel/ilim_ciz.py"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
B = Path(__file__).resolve().parent
sys.path[:0] = [str(B), str(B.parent)]
import isle
from icerik.ilim import AGAC, KAL, SAV, YIL, UST, SATIR
H = B.parents[1] / "mod/turkiye1945/gfx/interface/ilim/t45"; H.mkdir(parents=True, exist_ok=True)
M, K = (35, 27, 22), (246, 239, 220)
def font(n, w=500): f = ImageFont.truetype(str(B / "font/oswald.ttf"), n); f.set_variation_by_axes([w]); return f
def kaydet(im, ad):
    if not (H / f"{ad}.dds").exists(): isle.dds(im, H / f"{ad}.dds")
RENK = [(92, 120, 58), (40, 96, 140), (128, 96, 60), (170, 50, 44), (60, 70, 120), (120, 72, 40), (90, 60, 120)]
for f in AGAC:
    for i, (_, l) in enumerate(AGAC[f]):
        for k, _, ad, *_ in l:
            im = Image.new("RGBA", (256, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            d.ellipse((28, 28, 228, 228), fill=RENK[i] + (255,), outline=M + (255,), width=8); d.text((128, 124), ad[0], font=font(130, 600), fill=K + (255,), anchor="mm")
            kaydet(im.resize((64, 64), Image.LANCZOS), k)
def kutu(zemin, kenar, kal=2):
    im = Image.new("RGBA", (288, 288), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle((8, 8, 280, 280), 20, fill=zemin, outline=kenar, width=kal * 4); return im.resize((72, 72), Image.LANCZOS)
kaydet(kutu(K + (255,), M + (255,)), "kutu_acik"); kaydet(kutu((206, 196, 174, 210), (150, 138, 118, 255), 1), "kutu_kapali"); kaydet(kutu((214, 226, 196, 255), (52, 110, 62, 255), 3), "kutu_bitti")
s = Image.new("RGBA", (648, 72))
for i in range(9): a = abs(4 - i) / 4; s.paste(kutu((250, 232 - int(18 * a), 190 - int(50 * a), 255), (176, 100 + int(30 * a), 20, 255), 3), (72 * i, 0))
kaydet(s, "kutu_surer")
for f, ad in ((KAL, "KALKINMA"), (SAV, "SAVUNMA")):
    h = UST + len(YIL[f]) * SATIR + 20; im = Image.new("RGBA", (1480, h), K + (255,)); d = ImageDraw.Draw(im)
    for i in range(len(YIL[f])): y = UST + i * SATIR + 72 + 34; d.line((8, y, 1472, y), fill=(222, 210, 182, 255))
    d.line((8, 88, 1472, 88), fill=M + (255,), width=2); kaydet(im, "zemin_" + f.split("_")[1])
    im = Image.new("RGBA", (300, 61), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for n, (z, y) in enumerate((((206, 194, 166), (110, 96, 78)), (K, M))): d.rectangle((150 * n + 2, 4, 150 * n + 147, 60), fill=z + (255,), outline=M + (255,)); d.text((150 * n + 75, 32), ad, font=font(20), fill=y + (255,), anchor="mm")
    kaydet(im, "sekme_" + f.split("_")[1])
