"""Kars'ı Trabzon eyaletinden ayırır. Oyun klasörü (HOI4_KAYNAK) gerekir; yoksa mevcut harita dosyalarına dokunmaz."""
import glob, re, struct
from collections import defaultdict
import kaynak
from dsl import DOSYA, MOD, SURUM, loc
KARS = [10472, 10403, 789, 6991, 7454]  # Kars, Ardahan, Oltu, Sarıkamış, Artvin
KARS_NUFUS = 340000
def _merkez(iller):
    """İllerin piksel merkezleri ve il haritası (numpy)."""
    import numpy as np
    b = open(kaynak.K + "/map/provinces.bmp", "rb").read()
    off, = struct.unpack_from("<I", b, 10); w, h = struct.unpack_from("<ii", b, 18)
    a = np.frombuffer(b, np.uint8, offset=off, count=h * ((w * 3 + 3) // 4 * 4)).reshape(h, -1)[:, :w * 3].reshape(h, w, 3)
    renk = {}
    for s in open(kaynak.K + "/map/definition.csv", encoding="latin1"):
        r = s.split(";")
        if r[0].isdigit() and int(r[0]) in iller: renk[tuple(map(int, r[3:0:-1]))] = int(r[0])
    def il(x, z): return renk.get(tuple(int(v) for v in a[int(z), int(x)]))
    m = {}
    for (bb, g, rr), p in renk.items():
        ys, xs = np.nonzero((a[:, :, 0] == bb) & (a[:, :, 1] == g) & (a[:, :, 2] == rr))
        i = ((xs - xs.mean()) ** 2 + (ys - ys.mean()) ** 2).argmin(); m[p] = (float(xs[i]), float(ys[i]))
    return il, m
def yaz():
    loc(f"STATE_{SURUM['kars']}", "Kars")
    f = glob.glob(kaynak.K + "/history/states/354-*.txt")
    yapi = kaynak.K + "/map/buildings.txt"
    import os
    if not f or not os.path.exists(yapi) or not os.path.exists(kaynak.K + "/map/provinces.bmp"):
        print("UYARI: oyun klasörü yok, harita dosyaları yenilenmedi"); return
    no = SURUM["kars"]
    t = kaynak.oku(f[0])
    iller = [int(x) for x in re.search(r"provinces\s*=\s*\{([^}]*)\}", t).group(1).split()]
    assert set(KARS) <= set(iller), "Trabzon eyaletinin illeri değişmiş"
    kalan = [p for p in iller if p not in KARS]
    nufus = int(re.search(r"manpower\s*=\s*(\d+)", t).group(1))
    vp = [(int(a), b) for a, b in re.findall(r"victory_points\s*=\s*\{\s*(\d+)\s+(\d+)\s*\}", t)]
    def zafer(l): return "\n".join(f"\t\tvictory_points = {{ {p} {v} }}" for p, v in vp if p in l)
    def eyalet(i, l, n, tur, ek):
        return (f'state = {{\n\tid = {i}\n\tname = "STATE_{i}"\n\tmanpower = {n}\n\tstate_category = {tur}\n\thistory = {{\n\t\towner = TUR\n{zafer(l)}\n'
                f"\t\tbuildings = {{\n\t\t\tinfrastructure = {ek}\n\t\t}}\n\t\tadd_core_of = TUR\n\t}}\n\tprovinces = {{ {' '.join(map(str, l))} }}\n\tlocal_supplies = 0.0\n}}\n")
    DOSYA["history/states/" + os.path.basename(f[0])] = eyalet(354, kalan, nufus - KARS_NUFUS, "town", "2\n\t\t\tair_base = 1\n\t\t\t9932 = { naval_base = 2 }")
    DOSYA[f"history/states/{no}-Kars.txt"] = eyalet(no, KARS, KARS_NUFUS, "rural", "1")
    # Bina noktaları: her nokta hangi ilin üstündeyse o ilin eyaletine gider; eksik kalan türler il merkezlerine konur
    il, mrk = _merkez(set(iller))
    hepsi = open(yapi, encoding="latin1", newline="").read().split("\n")
    sayi = {354: defaultdict(int), no: defaultdict(int)}; toplam = defaultdict(int); ornek = {}; cikti = []
    yukseklik = {}
    for s in hepsi:
        r = s.split(";")
        if r[0] != "354": cikti.append(s); continue
        p = il(float(r[2]), float(r[4]))
        if p and r[1] in ("bunker", "supply_node"): yukseklik[p] = r[3]
        e = no if p in KARS else 354
        toplam[r[1]] += 1; ornek.setdefault(r[1], r); sayi[e][r[1]] += 1
        cikti.append(";".join([str(e)] + r[1:]))
    kiyi = {"naval_base_spawn", "coastal_bunker", "dockyard", "floating_harbor"}
    son = cikti.pop() if cikti[-1] == "" else None
    for e, l in ((354, kalan), (no, KARS)):
        for tip, n in toplam.items():
            if tip in kiyi: continue
            hedef = n if tip in ("arms_factory", "industrial_complex") or n == 1 else 0
            for j in range(max(0, hedef - sayi[e][tip])):
                p = l[j % len(l)]; x, z = mrk[p]; r = ornek[tip]
                cikti.append(";".join([str(e), tip, f"{x + (j // len(l)) * 1.5:.2f}", yukseklik.get(p, "15.00"), f"{z:.2f}"] + r[5:]))
    DOSYA["map/buildings.txt"] = "\n".join(cikti + ([son] if son is not None else []))
