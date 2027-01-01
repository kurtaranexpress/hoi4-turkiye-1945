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
from cubuk_ciz import zemin
from icerik.gorsel_esleme import KARARG
MOD = B.parents[1] / "mod/turkiye1945"; G = MOD / "gfx"; HEDEF = G / "interface/kabine/t45"
W, H = 48, 64
KIRP = json.loads((B / "kirpma.json").read_text("utf-8"))


def ac(p): return Image.open(p).convert("RGBA")


def cerceve(im):
    im = im.convert("RGBA").resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W - 1, H - 1), outline=(12, 11, 9, 255)); d.rectangle((1, 1, W - 2, H - 2), outline=(150, 128, 82, 255))
    return im


def portre(karar, kisi, klasor):
    f = klasor / f"p_{kisi}" if klasor else None
    if f and f.exists():
        x, y, z = KIRP.get(f"p_{kisi}", [0.5, 0.3, 1.1]); return isle.ton(isle.kirp(Image.open(f), W * 4, H * 4, (x, y), z)), "özgün"
    p = G / f"leaders/T45/{kisi}.dds"
    if p.exists(): return ac(p).crop((12, 14, 144, 190)), "lider"
    p = G / f"interface/ideas/t45/{kisi}.dds"
    if p.exists(): return ac(p).rotate(-3, Image.BICUBIC).crop((11, 8, 41, 48)), "kart"
    p = G / f"interface/decisions/t45/{karar}.dds"
    if p.exists(): return ac(p).crop((9, 6, 29, 32)), "simge"
    return None, "yok"


def siluet():
    im = Image.new("RGBA", (W * 4, H * 4), (52, 48, 42, 255)); d = ImageDraw.Draw(im)
    d.ellipse((62, 44, 130, 132), fill=(24, 22, 20, 255)); d.ellipse((20, 140, 172, 330), fill=(24, 22, 20, 255)); return im


if __name__ == "__main__":
    kl = Path(sys.argv[1]) if len(sys.argv) > 1 else None; say = {}
    for karar, (k, _) in KARARG.items():
        im, n = portre(karar, k[2:], kl); say.setdefault(n, []).append(karar[7:])
        y = HEDEF / f"{karar[7:]}.dds"
        if im is None: continue
        if n != "özgün" and kl is None and y.exists(): continue  # elde daha iyisi varken bozma
        isle.dds(cerceve(im), y)
    isle.dds(cerceve(siluet()), HEDEF / "bos.dds")
    isle.dds(zemin(780, 634, (40, 37, 32), (22, 20, 18)), HEDEF / "pencere.dds")
    isle.dds(zemin(122, 126), HEDEF / "koltuk.dds"); isle.dds(zemin(756, 68), HEDEF / "satir.dds")
    isle.dds(zemin(132, 30, (84, 74, 48), (48, 42, 28), (196, 164, 96)), HEDEF / "ata.dds")
    im = Image.new("RGBA", (122, 126), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(1, 4): d.rectangle((i, i, 121 - i, 125 - i), outline=(240, 204, 112, 255))
    isle.dds(im, HEDEF / "secili.dds")
    im = zemin(34, 36, (84, 74, 48), (48, 42, 28), (196, 164, 96)); b = Image.new("RGBA", (340, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    for x, y, r in ((95, 130, 34), (245, 130, 34), (170, 110, 42)):  # masa başında üç kişi
        d.ellipse((x - r, y - r, x + r, y + r), fill=(236, 218, 168, 255), outline=(30, 24, 14, 255), width=8); d.pieslice((x - r * 1.5, y + r * .8, x + r * 1.5, y + r * 4), 180, 360, fill=(236, 218, 168, 255), outline=(30, 24, 14, 255), width=8)
    d.rounded_rectangle((45, 232, 295, 275), 12, fill=(150, 96, 46, 255), outline=(30, 24, 14, 255), width=8)
    im.alpha_composite(b.resize((34, 36), Image.LANCZOS)); isle.dds(im, HEDEF / "dugme.dds")
    print({a: (len(b), b if a in ("simge", "yok") else "") for a, b in say.items()})
