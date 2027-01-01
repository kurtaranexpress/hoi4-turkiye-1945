#!/usr/bin/env python3
"""python3 arac/gorsel/uret.py <indirilen fotoğrafların klasörü>

kaynaklar.json'daki fotoğraflardan eşlemede kullanılanları oyun biçimine çevirip mod/turkiye1945/gfx altına yazar.
Fotoğraf klasöründe dosya adı kaynak anahtarıdır (uzantısız). Özgün dosyalar depoya konmaz, adresleri kaynaklar.json'dadır.
"""
import json, sys
from pathlib import Path
B = Path(__file__).resolve().parent
sys.path[:0] = [str(B), str(B.parent), str(B.parent / "icerik")]
from PIL import Image
import isle
from dsl import MOD
from icerik.gorsel import TUR
from icerik.gorsel_esleme import FOTO, ODAK, DANISMAN, LIDER, RUH, YEDEK, KARARG, KATEGORI
KIRP = json.loads((B / "kirpma.json").read_text("utf-8"))  # anahtar ya da anahtar/tür -> [x, y, yakınlık]


def main(klasor):
    K = json.loads((B / "kaynaklar.json").read_text("utf-8")); n = 0; yok = set(); yeni = set()
    isler = [("olay", k, k, ()) for k in FOTO] + [("odak", o, k, (r,)) for o, (k, r) in ODAK.items()] + [("danisman", d, k, ()) for d, k in DANISMAN.items()] + [("lider", l, k, ()) for l, k in LIDER.items()] + [("ruh", o, k, (r,)) for o, (k, r) in RUH.items()]
    isler += [("karar", o, k, (r,)) for o, (k, r) in KARARG.items()] + [("kategori", o, k, (r,)) for o, (k, r) in KATEGORI.items()]
    kadro = (MOD / "common/characters/t45_kadro.txt").read_text("utf-8")
    isler = [i for i in isler if i[0] not in ("danisman", "lider") or f"\tT45_{i[1]} = {{" in kadro]  # oyunda olmayan kişiye dosya üretme
    for tur, ad, k, ek in isler:
        if tur in ("odak", "ruh") and (k not in K or not (Path(klasor) / k).exists()): k = YEDEK.get(k, k)
        f = Path(klasor) / k
        if k not in K or not f.exists(): yok.add(k); continue
        kr = KIRP.get(f"{k}/{tur}", KIRP.get(f"{k}/odak", KIRP.get(k)) if tur in ("ruh", "kategori") else KIRP.get(k))
        try: im = Image.open(f).convert("RGB")
        except OSError: yok.add(k); continue
        if tur == "olay" and k.startswith("p_") and kr is None and im.width < im.height * 0.9: im = isle.yana_ac(im); kr = [0.5, 0.5, 1]
        if kr is None: kr = [0.5, 0.33 if k.startswith("p_") else 0.45, 1]
        y = MOD / "gfx" / TUR[tur][0] / f"{ad}.dds"
        isle.dds(getattr(isle, tur)(im, ad, *ek, orta=kr[:2], yakin=kr[2]), y); yeni.add(y); n += 1
    for kl, _ in TUR.values():
        for p in (MOD / "gfx" / kl).glob("*.dds"):
            if p not in yeni: p.unlink()
    print(n, "görsel; fotoğrafı olmayan:", *sorted(yok))


main(sys.argv[1])
