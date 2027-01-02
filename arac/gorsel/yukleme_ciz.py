#!/usr/bin/env python3
"""python3 arac/gorsel/yukleme_ciz.py <fotoğraf klasörü> [önizleme klasörü]

Yükleme ekranlarını ve ana menü fonunu üretir: gfx/loadingscreens/load_<n>.dds (1920x1080) ve gfx/interface/t45/anamenu.dds.
Oyun gfx/loadingscreens klasöründeki dosyalardan rastgele birini gösterir; load_<n> adları oyunun kendi ekranlarının yerine geçer.
Fotoğraflar kaynaklar.json'daki kayıtların büyük taramalarıdır, klasörde yoksa indirilir. İçerikleri değişmez: kırpılır, tonlanır, üstüne yazı konur.
Yazı tipleri (Playfair Display, EB Garamond; SIL OFL) <fotoğraf klasörü>/font altında aranır, yoksa indirilir.
"""
import json, sys, urllib.request
import shutil
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps
B = Path(__file__).resolve().parent
sys.path[:0] = [str(B), str(B.parent)]
from dsl import MOD
Image.MAX_IMAGE_PIXELS = None
W, H = 1920, 1080
LOC = "https://tile.loc.gov/storage-services/master/pnp/matpc/{}u.tif"
GF = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONT = {"baslik": "playfairdisplay/PlayfairDisplay%5Bwght%5D.ttf", "egik": "ebgaramond/EBGaramond-Italic%5Bwght%5D.ttf", "duz": "ebgaramond/EBGaramond%5Bwght%5D.ttf"}
KUNYE = "Fotoğraf: Matson Koleksiyonu, Kongre Kütüphanesi"
# (kaynaklar.json anahtarı, büyük tarama, kırpma kutusu x0 y0 x1 (y1 orandan çıkar), yer ve yıl, alt satır)
EKRAN = [
    ("ankuzak", "16700/16718", (0.10, 0.18, 0.90), "Ankara, 1935", "Trenden görünen şehir ve kale"),
    ("incesu", "16700/16715", (0.09, 0.10, 0.91), "Erciyes ve İncesu, 1935", "Dağın eteğinde bayram kalabalığı"),
    ("ankbanka", "16700/16727", (0.10, 0.22, 0.92), "Ulus, Ankara, 1935", "İş Bankası'nın önü"),
    ("eskimeclis", "16700/16726", (0.10, 0.25, 0.92), "Ankara, 1935", "Eski Meclis binası ve şehir otobüsü"),
    ("kayseribayram", "16700/16710", (0.09, 0.28, 0.91), "Kayseri, 1935", "Bayram için süslenmiş cadde"),
    ("kayserimeydan", "16700/16713", (0.08, 0.16, 0.92), "Kayseri, 1935", "Atatürk heykelinin çevresi"),
    ("adanairmak", "16700/16708", (0.13, 0.38, 0.80), "Adana, 1935", "Tarsus yakınında ırmak"),
]
MENU = ("ankuzak", (0.12, 0.09, 0.88))  # 4:3, yazısız


def baslik(yol):
    """Pillow DXT1 başlığına yanlış boy yazıyor; doğrusu sıkıştırılmış veri boyu ve tek katman."""
    import struct
    b = bytearray(Path(yol).read_bytes()); struct.pack_into("<I", b, 8, struct.unpack_from("<I", b, 8)[0] & ~0x8 | 0x80000); struct.pack_into("<I", b, 20, len(b) - 128); struct.pack_into("<I", b, 28, 1); Path(yol).write_bytes(b)


def indir(adres, yol):
    if not yol.exists():
        yol.parent.mkdir(parents=True, exist_ok=True)
        yol.write_bytes(urllib.request.urlopen(urllib.request.Request(adres, headers={"User-Agent": "mod-build"}), timeout=180).read())
    return yol


def yazi(kl, ad, boy, kalin=None):
    f = ImageFont.truetype(str(indir(GF + FONT[ad], kl / "font" / (ad + ".ttf"))), boy)
    if kalin: f.set_variation_by_axes([kalin])
    return f


def foto(kl, anahtar, tarama, kutu, w, h):
    im = Image.open(indir(LOC.format(tarama), kl / anahtar)).convert("L")
    x0, y0, x1 = kutu; gw = (x1 - x0) * im.width; gh = gw * h / w
    im = im.resize((w, h), Image.LANCZOS, box=(x0 * im.width, y0 * im.height, x1 * im.width, y0 * im.height + gh))
    im = ImageOps.autocontrast(im, cutoff=(0.6, 0.3)).filter(ImageFilter.UnsharpMask(3, 60))
    im = ImageOps.colorize(ImageEnhance.Contrast(im).enhance(1.06), (15, 15, 19), (240, 229, 205), mid=(124, 108, 92))
    r = np.random.default_rng(len(anahtar) * 977 + w)
    a = np.asarray(im).astype(float) + r.normal(0, 5.5, (h, w, 1))
    return Image.fromarray(a.clip(0, 255).astype("uint8"))


def perde(w, h, sol=True):
    """Kenar kararması; sol=True ise yazının oturacağı sol yan ve oyunun yazısının geleceği alt şerit de koyulaşır."""
    y, x = np.mgrid[0:h, 0:w]; u, v = x / w, y / h
    k = 0.55 * np.clip(((u - 0.5) ** 2 + (v - 0.5) ** 2) / 0.5, 0, 1) ** 1.3
    if sol:
        k = np.maximum(k, 0.95 * np.clip(1 - u / 0.52, 0, 1) ** 0.95)
        k = np.maximum(k, 0.80 * np.clip((v - 0.74) / 0.26, 0, 1) ** 1.1)
    return Image.fromarray((k.clip(0, 1) * 255).astype("uint8"))


def ekran(kl, anahtar, tarama, kutu, yer, alt):
    im = Image.composite(Image.new("RGB", (W, H), (14, 8, 9)), foto(kl, anahtar, tarama, kutu, W, H), perde(W, H))
    d = ImageDraw.Draw(im); x = 118; kizil = (176, 34, 36); krem = (238, 228, 206); soluk = (176, 166, 148)
    d.rectangle((x, 150, x + 5, 446), fill=kizil); x += 34; g = dict(stroke_width=2, stroke_fill=(14, 8, 9))
    f = yazi(kl, "baslik", 44, 500); cx = x
    for c in "TÜRKİYE": d.text((cx, 146), c, font=f, fill=krem); cx += f.getlength(c) + 15
    d.text((x - 6, 176), "1945", font=yazi(kl, "baslik", 178, 800), fill=krem)
    d.text((x, 400), "Gerisi senin elinde.", font=yazi(kl, "egik", 38), fill=soluk, **g)
    d.line((x, 520, x + 64, 520), fill=kizil, width=2)
    d.text((x, 536), yer, font=yazi(kl, "duz", 40, 500), fill=krem, **g)
    d.text((x, 586), alt, font=yazi(kl, "egik", 33), fill=soluk, **g)
    d.text((x, 636), KUNYE, font=yazi(kl, "duz", 22), fill=(150, 142, 126), **g)
    return im


def menu(kl):
    a, kutu = MENU; t = next(e[1] for e in EKRAN if e[0] == a)
    f = foto(kl, a, t, kutu, 1920, 1440)
    return Image.composite(Image.new("RGB", f.size, (14, 8, 9)), ImageEnhance.Brightness(f).enhance(0.82), perde(1920, 1440, False))


def main(kl, onizleme=None):
    kl = Path(kl); K = json.loads((B / "kaynaklar.json").read_text("utf-8"))
    y = MOD / "gfx/loadingscreens"; y.mkdir(parents=True, exist_ok=True)
    for p in y.glob("*.dds"): p.unlink()
    for n, e in enumerate(EKRAN, 1):
        assert e[0] in K, e[0]
        im = ekran(kl, *e); im.save(y / f"load_{n}.dds", pixel_format="DXT1"); baslik(y / f"load_{n}.dds")
        if onizleme: im.save(Path(onizleme) / f"yukleme_{n}.jpg", quality=88)
    # Oyunda dokuz ekran var, üç süs paketi birer tane daha getiriyor; adı boş kalan eski resmi gösterir.
    for i, ad in enumerate("8 9 tfv dod tiger".split(), 1): shutil.copy(y / f"load_{i}.dds", y / f"load_{ad}.dds")
    m = menu(kl); (MOD / "gfx/interface/t45").mkdir(parents=True, exist_ok=True); m.save(MOD / "gfx/interface/t45/anamenu.dds", pixel_format="DXT1"); baslik(MOD / "gfx/interface/t45/anamenu.dds")
    if onizleme: m.save(Path(onizleme) / "anamenu.jpg", quality=88)
    print(len(EKRAN), "yükleme ekranı ve ana menü fonu")


main(*sys.argv[1:3])
