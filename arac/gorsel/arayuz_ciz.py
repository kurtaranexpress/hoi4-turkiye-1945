#!/usr/bin/env python3
"""Sade görünümün dokuları: üst çubuk, sekme şeridi, olay penceresi. python3 arac/gorsel/arayuz_ciz.py [oyun klasörü] [önizleme klasörü]

Hepsi özgün çizimdir ve oyunun aynı adlı dokusunun yerine geçer (ölçüler birebir aynı, yerleşim bozulmaz).
Oyun klasörü verilirse sağ üstteki tarih kümesi de oyunun kendi dokusundan ceviz tonuna boyanır; o iki dosya oyundan türediği için depoya konmaz.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
B = Path(__file__).resolve().parent
sys.path[:0] = [str(B), str(B.parent)]
import isle, sekme
from kabine_ciz import kagit, MUREKKEP, KAGIT, KIRMIZI
MOD = B.parents[1] / "mod/turkiye1945"; G = MOD / "gfx/interface"
SOLUK, LACIVERT, HARDAL, FILDISI, KOK = (138, 118, 92), (35, 54, 92), (212, 154, 44), (244, 234, 208), (168, 42, 32)
MUHUR = (52, 84, 150)


def yazi(boy, kalin=500):
    f = ImageFont.truetype(str(B / "font/oswald.ttf"), boy); f.set_variation_by_axes([kalin]); return f


def yaz(d, x, y, s, f, renk, ara=0.0):
    for c in s: d.text((x, y), c, font=f, fill=renk); x += f.getlength(c) + ara
    return x


def en(s, f, ara=0.0): return sum(f.getlength(c) + ara for c in s) - ara


def ahsap(w, h, tohum=3, ton=(66, 43, 29)):
    """Koyu ceviz: yatay damarlı, hafif dalgalı."""
    r = np.random.default_rng(tohum)
    kaba = np.array(Image.fromarray((r.random((h // 2 + 2, w // 90 + 2)) * 255).astype("uint8")).resize((w, h), Image.BICUBIC), float) / 255
    ince = np.array(Image.fromarray((r.random((h, w // 14 + 2)) * 255).astype("uint8")).resize((w, h), Image.BILINEAR), float) / 255
    yy = np.arange(h)[:, None] + 2.5 * np.sin(np.arange(w)[None, :] / 140.0) + kaba * 5
    damar = 0.5 + 0.5 * np.sin(yy * 1.9 + kaba * 9)
    v = 0.78 + 0.22 * damar * 0.6 + (ince - 0.5) * 0.16 + (kaba - 0.5) * 0.18
    a = (np.array(ton, float)[None, None, :] * v[:, :, None]).clip(0, 255)
    return Image.fromarray(np.dstack([a, np.full((h, w, 1), 255.0)]).astype("uint8"), "RGBA")


def kilim(w, h=6):
    """İnce kilim şeridi: kök boya kırmızısı zeminde fildişi baklava, lacivert ve hardal basamak."""
    K = 4; n = 28; k = Image.new("RGBA", (n * K, h * K), KOK + (255,)); d = ImageDraw.Draw(k); c = h * K / 2
    d.polygon([(7 * K, 0), (10 * K, c), (7 * K, h * K), (4 * K, c)], fill=FILDISI + (255,))
    d.polygon([(7 * K, 1.6 * K), (8.4 * K, c), (7 * K, h * K - 1.6 * K), (5.6 * K, c)], fill=LACIVERT + (255,))
    d.rectangle((14 * K, 0, 15 * K, h * K), fill=FILDISI + (255,)); d.rectangle((15 * K, 0, 19 * K, h * K), fill=LACIVERT + (255,)); d.rectangle((19 * K, 0, 20 * K, h * K), fill=FILDISI + (255,))
    d.polygon([(17 * K, 1 * K), (18.6 * K, c), (17 * K, h * K - K), (15.4 * K, c)], fill=HARDAL + (255,))
    d.rectangle((24 * K, 2 * K, 26 * K, 4 * K), fill=HARDAL + (255,))
    k = k.resize((n, h), Image.LANCZOS); b = Image.new("RGBA", (w, h))
    for x in range(0, w, n): b.paste(k, (x, 0))
    return b


def ust_cubuk():
    """Oyunun 2346x87 zemini: üstte ceviz sıra, altında kilim şeridi, onun altında krem sekme şeridi. Bayrak yuvası solda."""
    W, H = 2346, 87; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    golge = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(golge)
    g.rectangle((4, 0, W, 44), fill=(0, 0, 0, 110)); g.polygon([(100, 40), (1164, 40), (1128, 84), (100, 84)], fill=(0, 0, 0, 110)); g.rectangle((4, 0, 102, 86), fill=(0, 0, 0, 120))
    im.alpha_composite(golge.filter(ImageFilter.GaussianBlur(2)))
    im.alpha_composite(ahsap(W - 4, 36), (4, 0))
    im.alpha_composite(ahsap(98, 84, tohum=9), (4, 0))
    d.line((4, 0, W, 0), fill=(112, 80, 56, 255))
    # sekme şeridi: sağ ucu oyunun zemini gibi eğik biter
    serit = kagit(1064, 39, tohum=5); maske = Image.new("L", (1064, 39), 0); ImageDraw.Draw(maske).polygon([(0, 0), (1063, 0), (1031, 38), (0, 38)], fill=255)
    im.paste(serit, (100, 42), maske)
    d.line((100, 80, 1131, 80), fill=MUREKKEP + (255,)); d.line((1163, 42, 1131, 80), fill=MUREKKEP + (255,))
    im.alpha_composite(kilim(W - 4), (4, 36))
    d.line((4, 42, W, 42), fill=(30, 18, 10, 255))
    # bayrak yuvası
    d.rectangle((9, 11, 97, 69), fill=(22, 14, 9, 255), outline=(214, 198, 160, 255))
    d.line((4, 84, 101, 84), fill=(30, 18, 10, 255)); d.line((101, 43, 101, 84), fill=(30, 18, 10, 255)); d.line((4, 0, 4, 84), fill=(30, 18, 10, 255))
    return im


def sekme_resmi(s, w, soluk, f):
    """İki kare yan yana: olağan ve seçili (altı kırmızı çizgili)."""
    K = 4; im = Image.new("RGBA", (2 * w * K, sekme.YUK * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im); t = en(s, f, 1.3 * K)
    for i, renk in enumerate((SOLUK if soluk else MUREKKEP, MUREKKEP)):
        x0 = i * w * K + (12 * K if s == "KARARLAR" else (w * K - t) / 2)  # Kararlar'ın sağı bekleyen karar sayılarına ayrılır
        yaz(d, x0, 7.5 * K, s, f, renk + (255,), 1.3 * K)
        if i: d.rectangle((x0 - 2 * K, 31 * K, x0 + t + 2 * K, 34 * K - 1), fill=KIRMIZI + (255,))
    return im.resize((2 * w, sekme.YUK), Image.LANCZOS)


def sekmeler(hedef):
    f = yazi(14 * 4, 500); r = {}
    for ad, _, s, w, soluk in sekme.SEKME:
        im = sekme_resmi(s, w, soluk, f)
        if _ is None: im = im.crop((0, 0, w, sekme.YUK))  # betik arayüzünden gelen sekme: tek kare
        isle.dds(im, hedef / f"sekme_{ad}.dds"); r[ad] = im
    # harp işlerinin kapağı ve kapatma oku
    y = sekme.yerler(); kw = y["son"] - y["harp"] + 22; K = 4
    k = kagit(kw, sekme.YUK, tohum=5); b = Image.new("RGBA", (kw * K, sekme.YUK * K), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.line((1, 9 * K, 1, 27 * K), fill=SOLUK + (150,), width=K)
    x = yaz(d, 14 * K, 7.5 * K, "HARP İŞLERİ", f, SOLUK + (255,), 1.3 * K)
    d.polygon([(x + 6 * K, 14 * K), (x + 12 * K, 18.5 * K), (x + 6 * K, 23 * K)], fill=SOLUK + (255,))
    k.alpha_composite(b.resize((kw, sekme.YUK), Image.LANCZOS)); isle.dds(k, hedef / "harp_kapak.dds"); r["harp_kapak"] = k
    o = Image.new("RGBA", (22 * K, sekme.YUK * K), (0, 0, 0, 0)); ImageDraw.Draw(o).polygon([(14 * K, 14 * K), (8 * K, 18.5 * K), (14 * K, 23 * K)], fill=SOLUK + (255,))
    o = o.resize((22, sekme.YUK), Image.LANCZOS); isle.dds(o, hedef / "harp_kapat.dds"); r["harp_kapat"] = o
    return r


def kagit_golgeli(w, h, ic, tohum):
    """Saydam zeminde, kenarında ince gölge olan kâğıt parçası. ic: (x0, y0, x1, y1) kâğıdın kutusu."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); g = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(g).rectangle((ic[0] + 1, ic[1] + 2, ic[2] + 1, ic[3] + 3), fill=(0, 0, 0, 150)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(2.5)))
    im.alpha_composite(kagit(ic[2] - ic[0] + 1, ic[3] - ic[1] + 1, tohum=tohum), (ic[0], ic[1]))
    return im


def olay():
    """Olay penceresi: antetli resmî kâğıt. Üst parça 581x121, uzayan orta 580x66, alt parça 581x206."""
    L, R = 5, 575; K = 4
    ust = kagit_golgeli(581, 131, (L, 6, R, 140), 11).crop((0, 0, 581, 121)); d = ImageDraw.Draw(ust)
    d.line((L, 6, R, 6), fill=MUREKKEP + (255,)); d.line((L, 6, L, 121), fill=MUREKKEP + (255,)); d.line((R, 6, R, 121), fill=MUREKKEP + (255,))
    b = Image.new("RGBA", (581 * K, 121 * K), (0, 0, 0, 0)); bd = ImageDraw.Draw(b); f1, f2 = yazi(15 * K, 600), yazi(11 * K, 400)
    s1, s2 = "T.C. BAŞBAKANLIK", "HUSUSİ KALEM MÜDÜRLÜĞÜ"
    yaz(bd, (581 * K - en(s1, f1, 2.4 * K)) / 2, 17 * K, s1, f1, MUREKKEP + (255,), 2.4 * K)
    yaz(bd, (581 * K - en(s2, f2, 2.2 * K)) / 2, 37 * K, s2, f2, SOLUK + (255,), 2.2 * K)
    bd.rectangle((40 * K, 57 * K, 541 * K, 57 * K + K - 1), fill=MUREKKEP + (255,)); bd.rectangle((40 * K, 60 * K, 541 * K, 60 * K + 1), fill=KIRMIZI + (255,))
    # sağ üstte soluk resmî mühür
    cx, cy = 520 * K, 33 * K
    for rr, kal in ((21, 1.4), (15, 0.8)): bd.ellipse((cx - rr * K, cy - rr * K, cx + rr * K, cy + rr * K), outline=MUHUR + (120,), width=int(kal * K))
    bd.pieslice((cx - 8 * K, cy - 8 * K, cx + 8 * K, cy + 8 * K), 40, 320, fill=MUHUR + (110,)); bd.ellipse((cx - 3.5 * K, cy - 6.4 * K, cx + 9.5 * K, cy + 6.4 * K), fill=KAGIT + (255,))
    ust.alpha_composite(b.resize((581, 121), Image.LANCZOS))
    orta = kagit_golgeli(580, 66, (L, -10, R, 80), 12); d = ImageDraw.Draw(orta)
    d.line((L, 0, L, 66), fill=MUREKKEP + (255,)); d.line((R, 0, R, 66), fill=MUREKKEP + (255,))
    alt = kagit_golgeli(581, 206, (L, -10, R, 198), 13); d = ImageDraw.Draw(alt)
    d.line((L, 0, L, 198), fill=MUREKKEP + (255,)); d.line((R, 0, R, 198), fill=MUREKKEP + (255,)); d.line((L, 198, R, 198), fill=MUREKKEP + (255,))
    # seçenek düğmesi: mürekkep zemin, ince krem iç çizgi
    dg = Image.new("RGBA", (352, 48), (0, 0, 0, 0)); d = ImageDraw.Draw(dg)
    d.rectangle((4, 4, 347, 43), fill=MUREKKEP + (255,)); d.rectangle((7, 7, 344, 40), outline=(214, 198, 160, 150)); d.line((4, 43, 347, 43), fill=KIRMIZI + (255,), width=2)
    return {"event_report_top_win": ust, "event_report_tileable_midsection": orta, "event_report_bottom_win": alt, "event_option_entry": dg}


def boya(im, ton=(1.18, 0.86, 0.62)):
    """Oyunun gri çelik dokusunu ceviz tonuna çeker."""
    a = np.array(im.convert("RGBA"), float); gri = a[:, :, :3].mean(axis=2, keepdims=True)
    a[:, :, :3] = (gri * 0.75 + a[:, :, :3] * 0.25) * np.array(ton)[None, None, :] * 1.25
    return Image.fromarray(a.clip(0, 255).astype("uint8"), "RGBA")


def kararlar():
    """Kararlar ekranı: oyunun aynı ölçüdeki dokuları yerine kâğıt satırlar; pencere zemini ve baş şeridi yeni dokular."""
    r = {}
    # kategori başlığı 516x53: üstte 8 piksel boşluk, mürekkep çizgili koyuca kâğıt şerit
    im = Image.new("RGBA", (516, 53), (0, 0, 0, 0)); k = kagit(508, 42, tohum=31); a = np.array(k, float); a[:, :, :3] *= np.array([0.94, 0.92, 0.88]); im.paste(Image.fromarray(a.astype("uint8"), "RGBA"), (4, 9))
    d = ImageDraw.Draw(im); d.rectangle((4, 9, 511, 10), fill=MUREKKEP + (255,)); d.line((4, 50, 511, 50), fill=SOLUK + (255,)); r["decisionview/category_header_bg"] = im
    # karar satırı 3 kare x 512x40: alınamaz (soluk), seçili (kırmızı kenar), alınabilir (yeşil kenar)
    im = Image.new("RGBA", (1536, 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, (carpan, serit) in enumerate(((0.93, SOLUK), (1.0, KIRMIZI), (1.0, (35, 117, 63)))):
        a = np.array(kagit(510, 39, tohum=32 + i), float); a[:, :, :3] *= carpan; im.paste(Image.fromarray(a.astype("uint8"), "RGBA"), (i * 512 + 1, 0))
        d.rectangle((i * 512 + 1, 0, i * 512 + 4, 38), fill=serit + (255,)); d.line((i * 512 + 1, 38, i * 512 + 510, 38), fill=(196, 184, 160, 255))
    r["decisionview/decision_item_bg"] = im
    im = kagit(48, 48, kenar=2, tohum=35); r["t45/kagit_kose"] = im
    # odak ekranının zemini: mat koyu ceviz, damarsız (döşenince ek yeri görünmesin)
    g = np.random.default_rng(37); b = np.array((50, 37, 29), float)[None, None, :] + g.normal(0, 2.0, (64, 64, 1)) + g.normal(0, 0.8, (64, 64, 3))
    r["t45/koyu"] = Image.fromarray(np.dstack([b.clip(0, 255), np.full((64, 64, 1), 255.0)]).astype("uint8"), "RGBA")
    a = np.array(kagit(24, 24, tohum=36), float); a[:, :, :3] = (a[:, :, :3] * 1.02).clip(0, 255); im = Image.fromarray(a.astype("uint8"), "RGBA"); ImageDraw.Draw(im).rectangle((0, 0, 23, 23), outline=(196, 184, 160, 255)); r["t45/kagit_ic"] = im
    # baş şerit: ceviz, altında kilim; başlık dokuya gömülü (oyunun başlık yazısı Türkçe harfleri taşımıyor ve şeride biniyordu, metni boşaltıldı)
    for ad, s in (("karar_baslik", "OLAYLAR VE KARARLAR"), ("ilim_baslik", "FEN VE TEKNİK")):
        im = ahsap(540, 34, tohum=7); im.alpha_composite(kilim(540, 4).crop((0, 0, 540, 4)), (0, 30)); K = 4
        b = Image.new("RGBA", (540 * K, 30 * K), (0, 0, 0, 0)); yaz(ImageDraw.Draw(b), 40 * K, 3 * K, s, yazi(15 * K, 500), FILDISI + (255,), 2.2 * K)
        im.alpha_composite(b.resize((540, 30), Image.LANCZOS)); r["t45/" + ad] = im
    # olay ayarları kutusu 515x83: oyunun yırtık parşömeni yerine düz kâğıt
    im = Image.new("RGBA", (515, 83), (0, 0, 0, 0)); im.paste(kagit(507, 75, tohum=37), (4, 4)); d = ImageDraw.Draw(im); d.rectangle((4, 4, 510, 78), outline=(196, 184, 160, 255)); d.rectangle((4, 4, 510, 5), fill=MUREKKEP + (255,))
    r["decisionview/event_header_bg"] = im
    # kapatma düğmesi 32x32 (ceviz şeritte krem çarpı) ve bölüm aç/kapa oku, 2 kare 26x22
    K = 4; im = Image.new("RGBA", (32 * K, 32 * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for a, b2 in (((10, 10), (22, 22)), ((22, 10), (10, 22))): d.line((a[0] * K, a[1] * K, b2[0] * K, b2[1] * K), fill=FILDISI + (255,), width=int(2.2 * K))
    r["t45/kapat"] = im.resize((32, 32), Image.LANCZOS)
    im = Image.new("RGBA", (52 * K, 22 * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, (u, o) in enumerate(((8, 14), (14, 8))):   # birinci kare açık bölüm (yukarı ok), ikinci kapalı (aşağı ok)
        x = i * 26 * K; d.line(((x + 7 * K, o * K), (x + 13 * K, u * K), (x + 19 * K, o * K)), fill=MUREKKEP + (255,), width=int(2 * K), joint="curve")
    r["t45/ac_kapa"] = im.resize((52, 22), Image.LANCZOS)
    r["t45/bos"] = Image.new("RGBA", (4, 4), (0, 0, 0, 0))
    return r


def senaryo():
    """Senaryo seçme penceresi (oyunun dokularıyla aynı ölçü): ceviz gövde, kilim şeridi, altta krem tarihçe kâğıdı; seçim kartı ve bizim resmimiz."""
    W, H = 579, 512; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    im.paste(ahsap(W - 8, H - 44, 11), (4, 40)); im.paste(ahsap(404, 40, 12, (54, 35, 24)), (88, 4))
    d.rectangle((4, 40, W - 5, H - 5), outline=MUREKKEP + (255,), width=2); d.rectangle((88, 4, 491, 43), outline=MUREKKEP + (255,), width=2)
    d.rectangle((90, 6, 489, 41), outline=(196, 164, 110, 255)); im.paste(kilim(W - 12), (6, 44)); im.paste(kilim(W - 12), (6, 262))
    im.paste(ahsap(W - 12, 28, 13, (54, 35, 24)), (6, 270)); k = kagit_duz(W - 24, 152, 14); im.paste(k, (12, 298)); d.rectangle((11, 297, W - 12, 450), outline=MUREKKEP + (255,))
    kart = Image.new("RGBA", (464, 211), (0, 0, 0, 0))
    for i, cizgi in enumerate(((120, 96, 64), (226, 178, 84))):
        x = i * 232; kart.paste(ahsap(204, 170, 15 + i, (58, 38, 26)), (x + 15, 16)); kd = ImageDraw.Draw(kart)
        kd.rectangle((x + 15, 16, x + 218, 185), outline=MUREKKEP + (255,), width=2); kd.rectangle((x + 18, 19, x + 215, 182), outline=cizgi + (255,), width=1 + i)
        kd.rectangle((x + 25, 26, x + 208, 133), outline=MUREKKEP + (255,), width=2); kd.rectangle((x + 27, 28, x + 206, 131), fill=(20, 14, 10, 255))
    f = Image.open(MOD / "gfx/loadingscreens/load_4.dds").convert("RGB"); w, h = f.size; kh = int(h * 0.62); kw = int(kh * 180 / 104)
    r = f.crop((w - kw - int(w * 0.02), int(h * 0.2), w - int(w * 0.02), int(h * 0.2) + kh)).resize((180, 104), Image.LANCZOS).convert("RGBA")
    return {"select_date_bg": im, "bookmark_entry_bg": kart, "t45/senaryo": r}


def kagit_duz(w, h, tohum):
    r = np.random.default_rng(tohum); a = np.array(KAGIT, float)[None, None, :] + r.normal(0, 2.0, (h, w, 1))
    return Image.fromarray(np.dstack([a.clip(0, 255), np.full((h, w, 1), 255.0)]).astype("uint8"), "RGBA")


def ilim():
    """Araştırma paneli: oyunun aynı ölçüdeki satır ve baş dokuları yerine kâğıt satır, ceviz baş."""
    r = {}
    for ad, cizgi in (("research_line_bg", SOLUK), ("military_industrial_organization/research_line_mio_bg", HARDAL)):
        im = Image.new("RGBA", (508, 99), (0, 0, 0, 0)); im.paste(kagit(500, 91, tohum=51), (4, 4)); d = ImageDraw.Draw(im)
        d.rectangle((4, 4, 503, 94), outline=MUREKKEP + (255,)); d.rectangle((4, 4, 8, 94), fill=cizgi + (255,)); d.ellipse((14, 16, 50, 52), outline=(196, 184, 160, 255), width=2); r[ad] = im
    im = Image.new("RGBA", (548, 138), (0, 0, 0, 0)); im.paste(ahsap(540, 130, 52), (4, 4)); im.paste(kilim(540), (4, 98)); d = ImageDraw.Draw(im)
    d.rectangle((4, 4, 543, 133), outline=MUREKKEP + (255,), width=2); r["research_top_win"] = im
    return r


def sepya(im):
    """Oyunun gri araştırma ağacı resimlerini bizim fotoğrafların sıcak tonuna çeker."""
    a = np.array(im.convert("RGBA"), float); gri = a[:, :, :3].mean(axis=2, keepdims=True)
    a[:, :, :3] = gri * np.array((1.12, 0.96, 0.76))[None, None, :] * 0.95 + 6
    return Image.fromarray(a.clip(0, 255).astype("uint8"), "RGBA")


AGAC = ["techtree/%s_techtree_bg" % n for n in ("air", "artillery", "engineering", "industry", "infantry", "naval", "support")] + ["armortech_bg"]

if __name__ == "__main__":
    oyun = Path(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] != "-" else None
    oniz = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    cikti = {}
    z = ust_cubuk(); cikti["topbar/background"] = z; cikti["topbar/background_extended"] = z
    cikti.update(olay()); cikti.update(kararlar())
    for ad, im in cikti.items(): isle.dds(im, G / f"{ad}.dds")
    s = sekmeler(G / "t45")
    if oyun:
        for ad in ("topbar/armyoverview_buttons_bg", "topbar/topbar_date_overlay", "topbar/armyoverview_button", "topbar/navyoverview_button", "topbar/airoverview_button"):
            p = oyun / "gfx/interface" / f"{ad}.dds"
            if p.exists(): cikti[ad] = boya(Image.open(p)); isle.dds(cikti[ad], G / f"{ad}.dds")
    cikti.update(senaryo())
    il = ilim(); cikti.update(il)
    for ad, im in il.items(): isle.dds(im, G / f"{ad}.dds")
    if oyun:  # araştırma ağacı fonları oyunun resminden türer, depoya konmaz
        for ad in AGAC:
            p = oyun / "gfx/interface" / f"{ad}.dds"
            if p.exists(): isle.dds(sepya(Image.open(p)), G / f"{ad}.dds")
    for ad in ("select_date_bg", "bookmark_entry_bg", "t45/senaryo"): isle.dds(cikti[ad], G / f"{ad}.dds")
    if oniz:
        oniz.mkdir(parents=True, exist_ok=True)
        for ad, im in {**cikti, **s}.items(): im.save(oniz / (ad.replace("/", "_") + ".png"))
    print(len(cikti) + len(s), "doku")
