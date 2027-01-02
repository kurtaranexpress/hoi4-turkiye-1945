#!/usr/bin/env python3
"""Partiler penceresinin dokuları: amblemler, kurucu portreleri, pencere ve satır zemini. python3 arac/gorsel/parti_ciz.py [özgün fotoğrafların klasörü]

Amblem kuralı: belgelenmiş dönem amblemi olan partiye o amblem çizilir (yalnız CHP'nin altı oku). Dönem amblemi doğrulanamayan
partiye uydurma amblem verilmez; baş harflerinden sade bir mühür basılır. Mühür amblem iddiası taşımaz.
"""
import sys, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
B = Path(__file__).resolve().parent
sys.path[:0] = [str(B), str(B.parent)]
import isle
from kabine_ciz import kagit, cini, portre, cerceve, MUREKKEP, KAGIT, KIRMIZI
HEDEF = B.parents[1] / "mod/turkiye1945/gfx/interface/parti/t45"
LACIVERT, KOK, HARDAL, SOLUK, YESIL = (35, 54, 92), (168, 42, 32), (166, 104, 8), (138, 118, 92), (35, 117, 63)
# ad: (mühürdeki harfler, halka rengi, kurucunun portre anahtarı ya da None). Sıra pencerede görünen sıradır; icerik/parti_pencere.py aynı listeyi okur.
ROZET = {
    "chp": (None, KIRMIZI, None),
    "mkp": ("MKP", LACIVERT, "demirag"), "dp": ("DP", LACIVERT, "bayar"), "dg": ("DGP", LACIVERT, "bayar"),
    "tsp": ("TSP", KOK, None), "tsekp": ("TSEKP", KOK, "husnu"), "tkp": ("TKP", KOK, None),
    "mp": ("MP", HARDAL, "hbayur"), "bd": ("BD", HARDAL, "necipfazil"), "koylu": ("KP", HARDAL, "remzi_oguz_arik"), "cmp": ("CMP", HARDAL, "bolukbasi"),
    "vatan": ("VP", KOK, None), "hp": ("HP", LACIVERT, "fevzi_lutfi_karaosmanoglu"), "ap": ("AP", LACIVERT, None), "ytp": ("YTP", LACIVERT, "alican"),
    "sark": ("ŞC", SOLUK, None), "hanedan": ("TM", SOLUK, None), "nobet": ("MN", SOLUK, None), "ckmp": ("CKMP", HARDAL, None),
}
N, K = 56, 6
PW, BAS, SAT = 800, 96, 64   # pencere genişliği, baş kısmın ve bir satırın yüksekliği


def muhur(harf, renk):
    im = Image.new("RGBA", (N * K, N * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = N * K / 2
    d.ellipse((2 * K, 2 * K, N * K - 2 * K, N * K - 2 * K), fill=(251, 247, 234, 255), outline=MUREKKEP + (255,), width=int(1.6 * K))
    d.ellipse((6 * K, 6 * K, N * K - 6 * K, N * K - 6 * K), outline=renk + (255,), width=int(1.2 * K))
    boy = {1: 24, 2: 22, 3: 17, 4: 13, 5: 11}[len(harf)]; f = ImageFont.truetype(str(B / "font/oswald.ttf"), boy * K); f.set_variation_by_axes([600])
    w = sum(f.getlength(ch) + 0.8 * K for ch in harf) - 0.8 * K; x = c - w / 2; kutu = f.getbbox("H"); y = c - (kutu[1] + kutu[3]) / 2
    for ch in harf: d.text((x, y), ch, font=f, fill=MUREKKEP + (255,)); x += f.getlength(ch) + 0.8 * K
    return im.resize((N, N), Image.LANCZOS)


def alti_ok():
    """CHP'nin altı oku: kırmızı zeminde, sol alttan yelpaze gibi açılan altı beyaz ok (1931'den beri partinin amblemi). Özgün çizim."""
    im = Image.new("RGBA", (N * K, N * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((2 * K, 2 * K, N * K - 2 * K, N * K - 2 * K), 5 * K, fill=(200, 30, 36, 255), outline=MUREKKEP + (255,), width=K)
    x0, y0 = 12 * K, 46 * K
    for i in range(6):
        a = math.radians(8 + i * 14.5); u = 33 * K; dx, dy = math.cos(a), -math.sin(a); nx, ny = -dy, dx
        ux, uy = x0 + dx * u, y0 + dy * u; g = 1.25 * K
        d.polygon([(x0 + nx * g * .3, y0 + ny * g * .3), (ux - dx * 6 * K + nx * g, uy - dy * 6 * K + ny * g), (ux - dx * 6 * K - nx * g, uy - dy * 6 * K - ny * g), (x0 - nx * g * .3, y0 - ny * g * .3)], fill=(255, 255, 255, 255))
        d.polygon([(ux, uy), (ux - dx * 7.5 * K + nx * 3 * K, uy - dy * 7.5 * K + ny * 3 * K), (ux - dx * 7.5 * K - nx * 3 * K, uy - dy * 7.5 * K - ny * 3 * K)], fill=(255, 255, 255, 255))
    return im.resize((N, N), Image.LANCZOS)


if __name__ == "__main__":
    kl = Path(sys.argv[1]) if len(sys.argv) > 1 else None; var = []
    for ad, (harf, renk, kisi) in ROZET.items():
        isle.dds(alti_ok() if harf is None else muhur(harf, renk), HEDEF / f"logo_{ad}.dds")
        if kisi:
            im, n = portre("", kisi, kl)
            if im is not None: isle.dds(cerceve(im), HEDEF / f"kisi_{ad}.dds"); var.append(ad)
    # baş kısım: çini bandı, dokuya gömülü başlık, altında çift çizgi. Alt kenarı yok; son satır kapatır (Bakanlar Kurulu ile aynı düzen).
    im = kagit(PW, BAS, 0, 41); d = ImageDraw.Draw(im)
    for i in (0, 1): d.line((i, 0, i, BAS), fill=MUREKKEP + (255,)); d.line((PW - 1 - i, 0, PW - 1 - i, BAS), fill=MUREKKEP + (255,)); d.line((0, i, PW, i), fill=MUREKKEP + (255,))
    im.paste(cini(PW - 4, 18), (2, 2)); d.line((2, 20, PW - 3, 20), fill=MUREKKEP + (255,), width=2)
    for y in (BAS - 7, BAS - 4): d.line((30, y, PW - 31, y), fill=MUREKKEP + (255,))
    f = ImageFont.truetype(str(B / "font/oswald.ttf"), 88); f.set_variation_by_axes([500]); b = Image.new("RGBA", (PW * 4, 160), (0, 0, 0, 0)); bd = ImageDraw.Draw(b); x = 0
    for c in "PARTİLER": bd.text((x, 20), c, font=f, fill=MUREKKEP + (255,)); x += f.getlength(c) + 9
    im.alpha_composite(b.resize((PW, 40), Image.LANCZOS), (30, 30)); isle.dds(im, HEDEF / "pencere.dds")
    im = kagit(PW, SAT + 14, 0, 42); d = ImageDraw.Draw(im); d.line((30, SAT - 1, PW - 31, SAT - 1), fill=(196, 184, 160, 255))
    for i in (0, 1): d.line((i, 0, i, SAT + 14), fill=MUREKKEP + (255,)); d.line((PW - 1 - i, 0, PW - 1 - i, SAT + 14), fill=MUREKKEP + (255,)); d.line((0, SAT + 12 + i, PW, SAT + 12 + i), fill=MUREKKEP + (255,))
    isle.dds(im, HEDEF / "satir.dds")
    isle.dds(Image.new("RGBA", (5, SAT - 14), YESIL + (255,)), HEDEF / "iktidar.dds")
    print(len(ROZET), "amblem,", len(var), "portre:", " ".join(var))
