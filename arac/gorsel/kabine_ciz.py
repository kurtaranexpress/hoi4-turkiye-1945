#!/usr/bin/env python3
"""Bakanlar Kurulu penceresinin portreleri ve zeminleri. python3 arac/gorsel/kabine_ciz.py [özgün fotoğrafların klasörü]

Portre sırayla şuralardan alınır: özgün fotoğraf (p_<kişi>), depodaki lider portresi, danışman kartı, karar simgesi. Hiçbiri yoksa siluet.
Künye ve lisanslar kaynaklar.json'dadır, burada yeni görsel kaynağı yoktur.
"""
import sys, json
from pathlib import Path
from PIL import Image, ImageDraw
B = Path(__file__).resolve().parent
sys.path[:0] = [str(B), str(B.parent)]
import isle
from cubuk_ciz import dugme_zemin, KREM
from PIL import ImageFont
import numpy as np
MUREKKEP, KAGIT, KIRMIZI, KOBALT, TURKUAZ = (43, 26, 15), (246, 237, 214), (181, 48, 31), (28, 63, 122), (31, 163, 160)
from icerik.gorsel_esleme import KARARG
MOD = B.parents[1] / "mod/turkiye1945"; G = MOD / "gfx"; HEDEF = G / "interface/kabine/t45"
W, H = 100, 125  # koltuktaki boy; aday satırında aynı resim küçültülerek gösterilir
KARARG = {**KARARG, "t45_kl_bas_7": ("p_urguplu", "lacivert")}  # karar simgesi olmayan aday
KIRP = json.loads((B / "kirpma.json").read_text("utf-8"))


def ac(p): return Image.open(p).convert("RGBA")


def cerceve(im):
    im = im.convert("RGBA").resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W - 1, H - 1), outline=MUREKKEP + (255,))
    return im


def portre(karar, kisi, klasor):
    f = klasor / f"p_{kisi}" if klasor else None
    if f and f.exists():
        x, y, z = KIRP.get(f"p_{kisi}", [0.5, 0.3, 1.1]); return isle.ton(isle.kirp(Image.open(f), W * 3, H * 3, (x, y), z), koyu=(24, 20, 17), acik=(238, 228, 206)), "özgün"
    p = G / f"leaders/T45/{kisi}.dds"
    if p.exists(): return ac(p).crop((12, 14, 144, 190)), "lider"
    p = G / f"interface/ideas/t45/{kisi}.dds"
    if p.exists(): return ac(p).rotate(-3, Image.BICUBIC).crop((11, 8, 41, 48)), "kart"
    p = G / f"interface/decisions/t45/{karar}.dds"
    if p.exists(): return ac(p).crop((9, 6, 29, 32)), "simge"
    return None, "yok"


def siluet():
    im = Image.new("RGBA", (192, 256), (200, 190, 168, 255)); d = ImageDraw.Draw(im)
    d.ellipse((62, 44, 130, 132), fill=(120, 108, 90, 255)); d.ellipse((20, 140, 172, 330), fill=(120, 108, 90, 255)); return im


def kagit(w, h, kenar=0, tohum=1):
    """Krem kâğıt: hafif benekli düz yüzey. kenar: mürekkep çerçevenin kalınlığı."""
    r = np.random.default_rng(tohum); a = np.array(KAGIT, float)[None, None, :] + r.normal(0, 2.2, (h, w, 1)) + r.normal(0, 1.2, (h, w, 3))
    im = Image.fromarray(np.dstack([a.clip(0, 255), np.full((h, w, 1), 255.0)]).astype("uint8"), "RGBA")
    for i in range(kenar): ImageDraw.Draw(im).rectangle((i, i, w - 1 - i, h - 1 - i), outline=MUREKKEP + (255,))
    return im


def cini(w, h):
    """Pencerenin tepesindeki dar çini bandı: sekiz köşeli kobalt yıldız, turkuaz göbek (özgün çizim)."""
    Z = 6; n = h * Z; k = Image.new("RGBA", (n, n), (251, 247, 234, 255)); c = n / 2; r = n * .31
    y = Image.new("RGBA", (n, n), (0, 0, 0, 0)); ImageDraw.Draw(y).rectangle((c - r, c - r, c + r, c + r), fill=KOBALT + (255,))
    k.alpha_composite(y); k.alpha_composite(y.rotate(45, Image.BICUBIC)); d = ImageDraw.Draw(k)
    for q, renk in ((.62, (251, 247, 234)), (.42, TURKUAZ), (.16, KIRMIZI)): d.ellipse((c - r * q, c - r * q, c + r * q, c + r * q), fill=renk + (255,))
    for x in (0, n):
        for yy in (0, n): d.ellipse((x - n * .16, yy - n * .16, x + n * .16, yy + n * .16), fill=TURKUAZ + (255,)); d.ellipse((x - n * .08, yy - n * .08, x + n * .08, yy + n * .08), fill=(251, 247, 234, 255))
    k = k.resize((h, h), Image.LANCZOS); b = Image.new("RGBA", (w, h))
    for x in range(0, w, h): b.paste(k, (x, 0))
    return b


def kase(yazi, renk=(35, 117, 63)):
    """Eğik lastik kaşe."""
    f = ImageFont.truetype(str(B / "font/oswald.ttf"), 56); f.set_variation_by_axes([600])
    im = Image.new("RGBA", (440, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 34
    d.rounded_rectangle((8, 26, 431, 124), 10, outline=renk + (225,), width=9)
    for c in yazi: d.text((x, 38), c, font=f, fill=renk + (225,)); x += f.getlength(c) + 13
    return im.rotate(5, Image.BICUBIC, expand=True).resize((118, 48), Image.LANCZOS)


PW, PH = 800, 304   # pencere; ölçüler icerik/kabine.py ile aynı olmalı

if __name__ == "__main__":
    kl = Path(sys.argv[1]) if len(sys.argv) > 1 else None; say = {}
    for karar, (k, _) in KARARG.items():
        im, n = portre(karar, k[2:], kl); say.setdefault(n, []).append(karar[7:])
        if im is not None: isle.dds(cerceve(im), HEDEF / f"{karar[7:]}.dds")
    isle.dds(cerceve(siluet()), HEDEF / "bos.dds")
    # Pencere yalnız baş kısımdır (alt kenarı yok); her aday satırı kendi kâğıdını ve yan çizgilerini taşır, son satırın alt çizgisi pencereyi kapatır.
    im = kagit(PW, PH, 0); d = ImageDraw.Draw(im)
    for i in (0, 1): d.line((i, 0, i, PH), fill=MUREKKEP + (255,)); d.line((PW - 1 - i, 0, PW - 1 - i, PH), fill=MUREKKEP + (255,)); d.line((0, i, PW, i), fill=MUREKKEP + (255,))
    im.paste(cini(PW - 4, 18), (2, 2)); d.line((2, 20, PW - 3, 20), fill=MUREKKEP + (255,), width=2)
    for y in (297, 300): d.line((30, y, PW - 31, y), fill=MUREKKEP + (255,))   # adaylar başlığının altındaki çift çizgi
    f = ImageFont.truetype(str(B / "font/oswald.ttf"), 88); f.set_variation_by_axes([500]); b = Image.new("RGBA", (PW * 4, 160), (0, 0, 0, 0)); bd = ImageDraw.Draw(b); x = 0
    for c in "BAKANLAR KURULU": bd.text((x, 20), c, font=f, fill=MUREKKEP + (255,)); x += f.getlength(c) + 9
    im.alpha_composite(b.resize((PW, 40), Image.LANCZOS), (30, 30))
    isle.dds(im, HEDEF / "pencere.dds")
    isle.dds(kagit(100, 190, 0, 2), HEDEF / "koltuk.dds")
    im = kagit(PW, 74, 0, 3); d = ImageDraw.Draw(im); d.line((30, 59, PW - 31, 59), fill=(196, 184, 160, 255))
    for i in (0, 1): d.line((i, 0, i, 74), fill=MUREKKEP + (255,)); d.line((PW - 1 - i, 0, PW - 1 - i, 74), fill=MUREKKEP + (255,)); d.line((0, 72 + i, PW, 72 + i), fill=MUREKKEP + (255,))
    isle.dds(im, HEDEF / "satir.dds")
    isle.dds(kagit(170, 34, 2, 4), HEDEF / "ata.dds")
    isle.dds(Image.new("RGBA", (100, 4), KIRMIZI + (255,)), HEDEF / "secili.dds")
    isle.dds(kase("GÖREVDE"), HEDEF / "gorevde.dds")
    im = kagit(26, 26, 0, 5); d = ImageDraw.Draw(im)
    for u in (0, 1): d.line((7 + u, 7, 18 + u, 18), fill=MUREKKEP + (255,)); d.line((18 + u, 7, 7 + u, 18), fill=MUREKKEP + (255,))
    isle.dds(im, HEDEF / "kapat.dds")
    im = dugme_zemin(34, 36); b = Image.new("RGBA", (340, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    for x, y, r in ((95, 130, 34), (245, 130, 34), (170, 110, 42)):  # masa başında üç kişi
        d.ellipse((x - r, y - r, x + r, y + r), fill=KREM + (255,), outline=(40, 10, 12, 255), width=8); d.pieslice((x - r * 1.5, y + r * .8, x + r * 1.5, y + r * 4), 180, 360, fill=KREM + (255,), outline=(40, 10, 12, 255), width=8)
    d.rounded_rectangle((45, 232, 295, 275), 12, fill=(30, 22, 21, 255), outline=(40, 10, 12, 255), width=8)
    im.alpha_composite(b.resize((34, 36), Image.LANCZOS)); isle.dds(im, HEDEF / "dugme.dds")
    print({a: (len(b), b if a in ("simge", "yok") else "") for a, b in say.items()})
