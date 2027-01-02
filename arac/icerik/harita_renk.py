"""Harita renkleri: Türkiye krem, komşular kum tonları. Oyunun common/countries/colors.txt dosyasından üretilir, depoya konmaz.

Siyasi harita modunda görünür. Oyun ülke rengini haritada biraz karartıp soldurur (00_graphics.lua); krem krem kalsın diye parlaklık çarpanı 1'e yaklaştırıldı.
"""
import os, re
from dsl import yaz
import kaynak
RENK = {  # (harita, arayüz)
    "TUR": ((250, 240, 214), (246, 237, 214)),
    "GRE": ((214, 190, 140), (224, 202, 156)), "BUL": ((196, 170, 120), (208, 184, 138)), "SOV": ((186, 140, 112), (200, 156, 128)),
    "PER": ((222, 200, 150), (230, 210, 164)), "IRQ": ((205, 178, 128), (216, 190, 144)), "SYR": ((216, 184, 132), (226, 196, 148)),
    "LEB": ((200, 176, 136), (212, 190, 152)), "GEO": ((208, 172, 120), (218, 184, 136)), "ARM": ((196, 160, 124), (208, 174, 140)),
    "AZR": ((214, 186, 124), (224, 198, 140)),
}
f = kaynak.K + "/common/countries/colors.txt"
if os.path.exists(f):
    t = kaynak.oku(f)
    for tag, (h, u) in RENK.items():
        t, n = re.subn(r"(?ms)^(%s\s*=\s*\{).*?^\}" % tag, lambda m: f"{m[1]}\n\tcolor = rgb {{ {h[0]} {h[1]} {h[2]} }}\n\tcolor_ui = rgb {{ {u[0]} {u[1]} {u[2]} }}\n}}", t)
        assert n == 1, f"colors.txt içinde {tag} bulunamadı"
    yaz("common/countries/colors.txt", t)
    yaz("common/defines/t45_renk.lua", "NDefines_Graphics.NGraphics.COUNTRY_COLOR_BRIGHTNESS_MODIFIER = 0.96\nNDefines_Graphics.NGraphics.COUNTRY_COLOR_SATURATION_MODIFIER = 0.7")
else: print("UYARI: oyun klasörü yok, harita renkleri yenilenmedi")
