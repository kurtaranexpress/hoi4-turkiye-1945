"""Harita renkleri: Türkiye buğday rengi, komşular ayırt edilir sakin tonlar. Oyunun common/countries/colors.txt dosyasından üretilir, depoya konmaz.

Siyasi harita modunda görünür. Oyun ülke rengini haritada biraz karartıp soldurur (00_graphics.lua); İlk denemede (krem, çarpan 0,96) Türkiye oyunda beyaza patladı; çarpanlar oyunun değerine yakın bırakıldı.
"""
import os, re
from dsl import yaz
import kaynak
RENK = {  # (harita, arayüz)
    "TUR": ((214, 182, 118), (224, 196, 140)),  # buğday: oyunda beyaza patlamasın diye koyu tutuldu
    "GRE": ((120, 150, 170), (136, 164, 182)), "BUL": ((138, 150, 96), (152, 164, 112)), "SOV": ((150, 84, 72), (166, 100, 88)),
    "PER": ((112, 150, 128), (128, 164, 142)), "IRQ": ((190, 128, 92), (202, 144, 108)), "SYR": ((150, 128, 164), (164, 142, 176)),
    "LEB": ((96, 140, 140), (112, 154, 154)), "GEO": ((172, 120, 104), (184, 134, 118)), "ARM": ((168, 140, 92), (180, 154, 108)),
    "AZR": ((104, 136, 112), (120, 150, 126)),
}
f = kaynak.K + "/common/countries/colors.txt"
if os.path.exists(f):
    t = kaynak.oku(f)
    for tag, (h, u) in RENK.items():
        t, n = re.subn(r"(?ms)^(%s\s*=\s*\{).*?^\}" % tag, lambda m: f"{m[1]}\n\tcolor = rgb {{ {h[0]} {h[1]} {h[2]} }}\n\tcolor_ui = rgb {{ {u[0]} {u[1]} {u[2]} }}\n}}", t)
        assert n == 1, f"colors.txt içinde {tag} bulunamadı"
    yaz("common/countries/colors.txt", t)
    yaz("common/defines/t45_renk.lua", "NDefines_Graphics.NGraphics.COUNTRY_COLOR_BRIGHTNESS_MODIFIER = 0.82\nNDefines_Graphics.NGraphics.COUNTRY_COLOR_SATURATION_MODIFIER = 0.62")
else: print("UYARI: oyun klasörü yok, harita renkleri yenilenmedi")
