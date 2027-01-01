"""Dönem fotoğraflarını oyunun görsel biçimlerine çevirir: olay fotoğrafı, odak madalyonu, danışman kartı, lider portresi.

Fotoğrafın içeriği değişmez; yalnızca kırpılır, tonu ve çerçevesi oyununkine uydurulur.
"""
import hashlib, math, random
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageOps

Z = 4  # kenarlar pürüzsüz çıksın diye büyük çizip küçültme katı


def tohum(ad): return random.Random(int(hashlib.md5(ad.encode()).hexdigest()[:8], 16))


def kirp(im, w, h, orta=(0.5, 0.4), yakin=1.0):
    """w:h oranında kırpar. orta: korunacak nokta (0-1), yakin: 1 tam kare, 2 iki kat yakın."""
    im = ImageOps.exif_transpose(im).convert("RGB")
    W, H = im.size; o = min(W / w, H / h) / yakin
    cw, ch = w * o, h * o
    x = min(max(orta[0] * W - cw / 2, 0), max(W - cw, 0)); y = min(max(orta[1] * H - ch / 2, 0), max(H - ch, 0))
    return im.resize((w, h), Image.LANCZOS, box=(x, y, min(x + cw, W), min(y + ch, H)))


def ton(im, koyu=(18, 15, 13), acik=(232, 220, 196), karsitlik=1.12):
    g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1)
    return ImageOps.colorize(ImageEnhance.Contrast(g).enhance(karsitlik), koyu, acik)


def gren(im, ad, s=7):
    r = np.random.default_rng(tohum(ad).randrange(2**31))
    a = np.asarray(im).astype(float) + r.normal(0, s, (im.height, im.width, 1))
    return Image.fromarray(a.clip(0, 255).astype("uint8"))


def golge(im, x, y, b, k):
    a = im.getchannel("A").filter(ImageFilter.GaussianBlur(b)).point(lambda v: int(v * k))
    s = Image.new("RGBA", im.size, (0, 0, 0, 0)); s.putalpha(ImageChops.offset(a, x, y))
    s.alpha_composite(im); return s


def yana_ac(im, ust=0.0, pay=0.84):
    """Dik portreyi yatay çerçeveye sığdırır: baş kesilmez, yanlar stüdyo fonunun bulanık devamıyla dolar."""
    w, h = im.size; im = im.crop((0, int(h * ust), w, int(h * min(1, ust + pay)))); h = im.height; W = int(h * 1.27); k = 420 / h
    im = im.resize((int(w * k), 420), Image.LANCZOS); W = int(W * k); w = im.width; x = (W - w) // 2
    z = Image.new("RGB", (W, 420)); b = max(6, w // 25)
    z.paste(im.crop((0, 0, b, 420)).resize((x + b, 420)), (0, 0)); z.paste(im.crop((w - b, 0, w, 420)).resize((W - x - w + b, 420)), (x + w - b, 0)); z.paste(im, (x, 0))
    f = z.filter(ImageFilter.GaussianBlur(22)); m = Image.new("L", (w, 1), 255); n = w // 7
    for i in range(n): m.putpixel((i, 0), 255 * i // n); m.putpixel((w - 1 - i, 0), 255 * i // n)
    f.paste(im, (x, 0), m.resize((w, 420))); return f


def olay(im, ad, orta=(0.5, 0.45), yakin=1.0):
    """210x176, oyundaki gibi hafif eğik, kenarı yıpranmış eski fotoğraf."""
    w, h = 188, 150
    f = gren(ton(kirp(im, w * 2, h * 2, orta, yakin)), ad)
    m = Image.new("L", f.size, 0); d = ImageDraw.Draw(m); d.rectangle((0, 0, f.width, f.height), fill=70)
    d.rectangle((26, 26, f.width - 26, f.height - 26), fill=0)
    f = Image.composite(Image.new("RGB", f.size, (20, 14, 9)), f, m.filter(ImageFilter.GaussianBlur(22)))
    r = tohum(ad); cz = Image.new("RGBA", f.size, (0, 0, 0, 0)); d = ImageDraw.Draw(cz)
    for _ in range(5):  # köşe yıpranması ve ince çizikler
        x = r.choice([r.randint(0, 40), r.randint(f.width - 40, f.width)]); y = r.randint(0, f.height)
        d.line((x, y, x + r.randint(-14, 14), y + r.randint(10, 46)), fill=(214, 200, 170, 60), width=1)
    d.rectangle((0, 0, f.width - 1, f.height - 1), outline=(205, 190, 160, 150), width=2)
    f = f.convert("RGBA"); f.alpha_composite(cz)
    t = Image.new("RGBA", (420, 352), (0, 0, 0, 0)); t.alpha_composite(f, (22, 26))
    t = t.rotate(r.choice([2.6, 2.1, -2.2]), Image.BICUBIC)
    return golge(t, 4, 7, 6, 0.75).resize((210, 176), Image.LANCZOS)


YOL_RENK = {"kirmizi": (122, 24, 22), "lacivert": (28, 48, 92), "yesil": (28, 78, 48), "gok": (40, 98, 132),
            "kizil": (150, 20, 16), "gri": (70, 74, 80), "mor": (78, 40, 84), "toprak": (110, 76, 36), "siyah": (34, 32, 32), "haki": (84, 88, 46), "kanat": (44, 74, 120), "bakir": (138, 68, 34), "zumrut": (14, 92, 82), "altin": (140, 104, 30)}


def odak(im, ad, renk="gri", orta=(0.5, 0.4), yakin=1.0):
    """96x88, yaldızlı çerçeveli yuvarlak madalyon; çerçevenin içi yolun renginde, altında defne."""
    W, H = 96 * Z, 88 * Z; cx, cy, R = W // 2, 41 * Z, 37 * Z
    T = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(T)
    def daire(r, **k): d.ellipse((cx - r, cy - r, cx + r, cy + r), **k)
    def yaprak(a, r, b, renkler):
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        L = Image.new("RGBA", (b * 3, b * 3), (0, 0, 0, 0)); e = ImageDraw.Draw(L)
        e.ellipse((b * 0.4, b * 1.05, b * 2.6, b * 1.95), fill=renkler[0], outline=(52, 36, 12, 255), width=Z // 2)
        e.line((b * 0.6, b * 1.5, b * 2.4, b * 1.5), fill=renkler[1], width=Z // 2)
        L = L.rotate(-math.degrees(a) - (58 if math.cos(a) > 0 else -58) - 90 * (1 if math.cos(a) > 0 else -1), Image.BICUBIC)
        T.alpha_composite(L, (max(0, min(W - L.width, int(x - L.width / 2))), max(0, min(H - L.height, int(y - L.height / 2)))))
    for i in range(8):
        for s in (1, -1):
            a = math.pi / 2 - s * (0.16 + i * 0.2)
            yaprak(a, R + 2.0 * Z, int(5.4 * Z), ((196, 158, 74, 255) if i % 2 else (164, 126, 52, 255), (238, 208, 128, 255)))
    for r, c in ((R, (40, 28, 12)), (R - Z, (222, 186, 102)), (R - 2.4 * Z, (150, 112, 46)), (R - 3.4 * Z, YOL_RENK[renk]), (R - 6.4 * Z, (210, 174, 92)), (R - 7.4 * Z, (30, 22, 12))):
        daire(r, fill=c + (255,))
    r = int(R - 8 * Z); f = ton(kirp(im, 2 * r, 2 * r, orta, yakin), karsitlik=1.25)
    f = f.filter(ImageFilter.UnsharpMask(6, 90)).convert("RGBA")
    m = Image.new("L", f.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), fill=255)
    ic = Image.new("L", f.size, 150); ImageDraw.Draw(ic).ellipse((r * .12, r * .12, r * 1.88, r * 1.88), fill=0)
    f = Image.composite(Image.new("RGBA", f.size, (12, 8, 5, 255)), f, ic.filter(ImageFilter.GaussianBlur(6 * Z)))
    T.paste(f, (cx - r, cy - r), m)
    return golge(T, 0, 2 * Z, 2 * Z, 0.7).resize((96, 88), Image.LANCZOS)


def ruh(im, ad, renk="gri", orta=(0.5, 0.4), yakin=1.0):
    """64x64, köşeleri yuvarlak yaldızlı levha; iç şerit yolun renginde."""
    N = 64 * Z; T = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(T)
    for k, c in ((3, (40, 28, 12)), (3.8, (222, 186, 102)), (5.2, (150, 112, 46)), (6, YOL_RENK[renk]), (8.6, (210, 174, 92)), (9.4, (26, 20, 12))):
        d.rounded_rectangle((k * Z, k * Z, N - k * Z, N - k * Z), radius=(13 - k * .8) * Z, fill=c + (255,))
    w = int(N - 20 * Z); f = ton(kirp(im, w, w, orta, yakin), karsitlik=1.25).filter(ImageFilter.UnsharpMask(6, 90))
    ic = Image.new("L", f.size, 130); ImageDraw.Draw(ic).rectangle((w * .1, w * .1, w * .9, w * .9), fill=0)
    f = Image.composite(Image.new("RGB", f.size, (12, 8, 5)), f, ic.filter(ImageFilter.GaussianBlur(5 * Z)))
    m = Image.new("L", f.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w, w), radius=5 * Z, fill=255)
    T.paste(f, (10 * Z, 10 * Z), m)
    return golge(T, 0, Z, Z, 0.7).resize((64, 64), Image.LANCZOS)


KARAR_OLCU, KATEGORI_OLCU = (38, 38), (48, 40)


def levha(im, olcu, renk, orta, yakin):
    """Küçük yaldızlı levha: ince çerçeve, yol renginde şerit, içinde fotoğraf."""
    b = 4 * Z; W, H = olcu[0] * b, olcu[1] * b; T = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(T)
    for k, c in ((1, (30, 22, 12)), (1.6, (214, 178, 96)), (2.5, YOL_RENK[renk]), (4, (26, 20, 12))):
        d.rounded_rectangle((k * b, k * b, W - k * b, H - k * b), radius=(6 - k) * b, fill=c + (255,))
    w, h = W - 9 * b, H - 9 * b
    f = ton(kirp(im, w, h, orta, yakin), karsitlik=1.25).filter(ImageFilter.UnsharpMask(8, 90))
    m = Image.new("L", f.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w, h), radius=2 * b, fill=255)
    T.paste(f, (int(4.5 * b), int(4.5 * b)), m)
    return T.resize(olcu, Image.LANCZOS)


def karar(im, ad, renk="gri", orta=(0.5, 0.3), yakin=1.0): return levha(im, KARAR_OLCU, renk, orta, yakin)
def kategori(im, ad, renk="gri", orta=(0.5, 0.45), yakin=1.0): return levha(im, KATEGORI_OLCU, renk, orta, yakin * 1.1)


def danisman(im, ad, orta=(0.5, 0.35), yakin=1.0):
    """65x67, hafif eğik küçük kart; sağ altta not kâğıdı."""
    w, h = 36 * Z, 48 * Z
    f = ton(kirp(im, w, h, orta, yakin), koyu=(20, 20, 22), acik=(238, 226, 206), karsitlik=1.15).filter(ImageFilter.UnsharpMask(4, 70)).convert("RGBA")
    k = Image.new("RGBA", (w + 4 * Z, h + 4 * Z), (26, 28, 30, 255)); ImageDraw.Draw(k).rectangle((Z, Z, k.width - Z - 1, k.height - Z - 1), outline=(120, 122, 118, 255), width=Z // 2)
    k.alpha_composite(f, (2 * Z, 2 * Z))
    T = Image.new("RGBA", (65 * Z, 67 * Z), (0, 0, 0, 0)); T.alpha_composite(k, (7 * Z, 6 * Z)); T = T.rotate(3, Image.BICUBIC)
    n = Image.new("RGBA", (24 * Z, 30 * Z), (0, 0, 0, 0)); d = ImageDraw.Draw(n)
    d.rectangle((0, 0, 24 * Z - 1, 30 * Z - 1), fill=(216, 198, 156, 255), outline=(150, 130, 92, 255))
    r = tohum(ad)
    for i in range(5): d.line((3 * Z, (6 + i * 4) * Z, (r.randint(13, 21)) * Z, (6 + i * 4) * Z), fill=(122, 104, 76, 200), width=Z // 2)
    nt = Image.new("RGBA", T.size, (0, 0, 0, 0)); nt.alpha_composite(n, (36 * Z, 31 * Z)); T.alpha_composite(golge(nt.rotate(-5, Image.BICUBIC, center=(48 * Z, 46 * Z)), 0, Z, Z, 0.6))
    return golge(T, Z, Z, Z, 0.7).resize((65, 67), Image.LANCZOS)


def lider(im, ad, orta=(0.5, 0.35), yakin=1.0):
    """156x210, koyu kenarlı stüdyo portresi."""
    f = gren(ton(kirp(im, 312, 420, orta, yakin), koyu=(20, 20, 20), acik=(236, 224, 202), karsitlik=1.1), ad, 4)
    m = Image.new("L", f.size, 0); d = ImageDraw.Draw(m); d.rectangle((0, 0, 312, 420), fill=150); d.ellipse((-20, -30, 332, 450), fill=0)
    f = Image.composite(Image.new("RGB", f.size, (16, 20, 16)), f, m.filter(ImageFilter.GaussianBlur(50)))
    return f.resize((156, 210), Image.LANCZOS).convert("RGBA")


def dds(im, yol):
    """Oyunun kendi dosyalarıyla aynı biçim: sıkıştırmasız 32 bit BGRA, tek katman."""
    import struct
    w, h = im.size
    b = struct.pack("<4s7I44x", b"DDS ", 124, 0x100F, h, w, w * 4, 0, 1) + struct.pack("<2I4s5I", 32, 0x41, b"\0\0\0\0", 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack("<5I", 0x1000, 0, 0, 0, 0)
    assert len(b) == 128
    yol.parent.mkdir(parents=True, exist_ok=True); yol.write_bytes(b + im.convert("RGBA").tobytes("raw", "BGRA"))
