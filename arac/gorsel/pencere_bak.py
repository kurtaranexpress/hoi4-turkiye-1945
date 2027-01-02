#!/usr/bin/env python3
"""Bakanlar Kurulu penceresini oyunsuz çizer: .gui, betik metinleri ve koşullar üretilen dosyalardan okunur, hâl oynat.py'den gelir.
Yazı tipi oyununki değildir, genişlikler yaklaşıktır. python3 arac/gorsel/pencere_bak.py çıktı.png [koltuk 1-6] [aday] [gün] [boş]"""
import re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
B = Path(__file__).resolve().parent; sys.path[:0] = [str(B.parent)]
import oynat
from oynat import coz, al, M, ETKI, D
LOC = dict(re.findall(r'(?m)^ ([\w.]+): "(.*)"', (M / "localisation/english/t45_l_english.yml").read_text("utf-8-sig")))
SL = {al(v, "name"): [x for k, _, x in v if k == "text"] for f in (M / "common/scripted_localisation").glob("*.txt") for _, _, v in coz(f.read_text("utf-8")) if isinstance(v, list)}
SP = dict(re.findall(r'name = "(GFX_\w+)"\s*texturefile = "([^"]+)"', "".join(f.read_text("utf-8") for f in (M / "interface").glob("t45_*.gfx"))))
GUI = {al(v, "name").strip('"'): v for f in ("t45_kabine.gui", "t45_bakan.gui") for _, _, g in coz((M / "interface" / f).read_text("utf-8")) for k, _, v in g if k == "containerWindowType"}
SG = {al(v, "window_name").strip('"'): v for f in ("t45_kabine.txt", "t45_bakan.txt") for _, _, g in coz((M / "common/scripted_guis" / f).read_text("utf-8")) for k, _, v in g}
RENK = {"G": (35, 117, 63), "R": (168, 42, 32), "Y": (43, 26, 15), "g": (138, 118, 92)}
def metin(s, t, n=0):
    t = LOC.get(t, t)
    def c(m):
        k = m[1].split(".")[-1]
        if m[1][0] == "?": return str(round(s.say(m[1][1:].split("|")[0])))
        return next((metin(s, al(x, "localization_key")) for x in SL[k] if s.k(al(x, "trigger", []))), "?" + k)
    return re.sub(r"\[([^\]]+)\]", c, t) if n < 6 else t
def pen(im, ad, s, x0, y0, tet, kirp=None):
    d = ImageDraw.Draw(im)
    for k, _, v in GUI[ad]:
        if not isinstance(v, list) or k not in ("iconType", "buttonType", "instantTextBoxType", "gridboxtype"): continue
        n = al(v, "name").strip('"'); p = al(v, "position"); x, y = x0 + int(al(p, "x")), y0 + int(al(p, "y"))
        ko = al(al(tet, "triggers", []), n + "_visible")
        if ko is not None and not s.k(ko): continue
        if k == "gridboxtype":
            for i, a in enumerate(s.dizi): s.v["t45_ka"] = a; pen(im, "t45_kb_satir", s, x, y + 60 * i, tet)
        elif k == "instantTextBoxType":
            f = al(v, "font").strip('"'); w = int(al(v, "maxWidth")); t = metin(s, al(v, "text").strip('"')).replace("\\n", "\n")
            ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15 if f in ("t45_m18", "t45_m24") else 12); ren = (138, 118, 92) if "s16" in f else (255, 255, 255) if f.startswith("hoi") else (43, 26, 15)
            sat, cur = [[]], ren; gen = 0
            for par in re.findall(r"§.|\n|[^\s§]+ ?|\s", t):
                if par[0] == "§": cur = ren if par[1] == "!" else RENK.get(par[1], ren); continue
                g = ft.getlength(par) if par != "\n" else 0
                if par == "\n" or gen + g > w + 4: sat.append([]); gen = 0
                if par != "\n": sat[-1].append((par, cur)); gen += g
            mh = int(al(v, "maxHeight"))
            if len(sat) * 18 > mh + 6: print("SIĞMIYOR", n, len(sat), t[:60])
            for i, l in enumerate(sat):
                g = sum(ft.getlength(a) for a, _ in l); q = x + {"left": 0, "center": (w - g) / 2, "right": w - g}[al(v, "format")]
                for a, r in l: d.text((q, y + 2 + 18 * i), a, font=ft, fill=r); q += ft.getlength(a)
        else:
            sp = (al(v, "spriteType") or "").strip('"'); im_ = al(al(al(tet, "properties", []), n, []), "image")
            if im_: sp = metin(s, im_.strip('"'))
            if sp not in SP: print("sprite yok", sp); continue
            r = Image.open(M / SP[sp]).convert("RGBA"); z = float(al(v, "scale", 1)); r = r.resize((round(r.width * z), round(r.height * z))); im.alpha_composite(r, (x, y))
def main(out, sec=2, aday=False, gun=30, bos=False, masa=True):
    s = D(3); e0 = None
    from datetime import timedelta
    while (s.t - oynat.BAS).days < gun or masa and not s.v.get("t45_mk_dos_" + "bas dis ic egitim tarim kurmay".split()[sec - 1]):
        s.t += timedelta(1); s.f = {k: v for k, v in s.f.items() if v is None or v > s.t}; s.e(ETKI["t45_mk_gunluk"]); s.kuy = []
        if (s.t - oynat.BAS).days > 900: break
    if bos: s.v["t45_kl_" + "bas dis ic egitim tarim kurmay".split()[sec - 1]] = 0
    s.f["t45_kb_acik"] = None; s.v["t45_kb_sec"] = sec; s.dizi = []
    if aday: s.f["t45_mk_aday"] = None
    e = s.e
    def dizi(a):   # dizi etkileri oynat.py'de yok
        for k, o, v in a:
            if k == "clear_array": s.dizi = []
            elif k == "add_to_array": s.dizi.append(int(v[0][2]))
            elif k == "if":
                if s.k(al(v, "limit", [])): dizi([x for x in v if x[0] != "limit"])
            else: e([(k, o, v)])
    dizi(ETKI["t45_kb_doldur"]); s.v["t45_kb_aday^num"] = len(s.dizi)
    im = Image.new("RGBA", (840, 760), (60, 90, 95, 255)); pen(im, "t45_kb_pencere", s, 20, 20, SG["t45_kb_pencere"])
    if s.k(al(SG["t45_mk_pencere"], "visible")): pen(im, "t45_mk_pencere", s, 20, 324, SG["t45_mk_pencere"])
    pen(im, "t45_kb_dugme_pencere", s, 690, 0, SG["t45_kb_dugme_pencere"]); im.convert("RGB").save(out)
if __name__ == "__main__": main(sys.argv[1], *(int(x) for x in sys.argv[2:]))
