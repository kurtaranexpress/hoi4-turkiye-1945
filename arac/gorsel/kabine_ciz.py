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
from cubuk_ciz import zemin, dugme_zemin, KREM, KIZIL
from icerik.gorsel_esleme import KARARG
MOD = B.parents[1] / "mod/turkiye1945"; G = MOD / "gfx"; HEDEF = G / "interface/kabine/t45"
W, H = 48, 64
KARARG = {**KARARG, "t45_kl_bas_7": ("p_urguplu", "lacivert")}  # karar simgesi olmayan aday
KIRP = json.loads((B / "kirpma.json").read_text("utf-8"))


def ac(p): return Image.open(p).convert("RGBA")


def cerceve(im):
    im = im.convert("RGBA").resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W - 1, H - 1), outline=(12, 11, 9, 255)); d.rectangle((1, 1, W - 2, H - 2), outline=(168, 154, 130, 255))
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
        if n != "özgün" and kl is None and y.exists(): isle.dds(cerceve(ac(y)), y); continue  # elde daha iyisi varken bozma, yalnız çerçeveyi yenile
        isle.dds(cerceve(im), y)
    isle.dds(cerceve(siluet()), HEDEF / "bos.dds")
    isle.dds(zemin(780, 634, (28, 21, 20), (15, 11, 11), baslik=36, kose=True), HEDEF / "pencere.dds")
    im = zemin(122, 126, (46, 36, 33), (26, 20, 19)); ImageDraw.Draw(im).line((8, 21, 113, 21), fill=(116, 100, 82, 255)); isle.dds(im, HEDEF / "koltuk.dds")
    isle.dds(zemin(756, 68, (36, 28, 26), (24, 18, 17), (84, 72, 60)), HEDEF / "satir.dds")
    isle.dds(dugme_zemin(132, 30), HEDEF / "ata.dds")
    im = Image.new("RGBA", (122, 126), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(0, 3): d.rectangle((i, i, 121 - i, 125 - i), outline=KIZIL + (255,))
    d.rectangle((3, 3, 118, 122), outline=KREM + (255,)); d.rectangle((0, 0, 121, 4), fill=(206, 44, 44, 255))
    isle.dds(im, HEDEF / "secili.dds")
    im = dugme_zemin(34, 36); b = Image.new("RGBA", (340, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    for x, y, r in ((95, 130, 34), (245, 130, 34), (170, 110, 42)):  # masa başında üç kişi
        d.ellipse((x - r, y - r, x + r, y + r), fill=KREM + (255,), outline=(40, 10, 12, 255), width=8); d.pieslice((x - r * 1.5, y + r * .8, x + r * 1.5, y + r * 4), 180, 360, fill=KREM + (255,), outline=(40, 10, 12, 255), width=8)
    d.rounded_rectangle((45, 232, 295, 275), 12, fill=(30, 22, 21, 255), outline=(40, 10, 12, 255), width=8)
    im.alpha_composite(b.resize((34, 36), Image.LANCZOS)); isle.dds(im, HEDEF / "dugme.dds")
    print({a: (len(b), b if a in ("simge", "yok") else "") for a, b in say.items()})
