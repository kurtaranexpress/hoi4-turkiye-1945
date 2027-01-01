#!/usr/bin/env python3
"""Göstergelerin kaba benzetimi: takvim olayları + aylık etkiler. Odaklar ve kararlar yoktur, yani 'hiçbir şey yapmayan' oyuncu."""
import re, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dsl, icerik.temel as T, icerik.kadro, icerik.odaklar, icerik.olaylar, icerik.ek, icerik.kirilma, icerik.imparatorluk, icerik.plan, icerik.sovyet, icerik.dunya, icerik.muhacir, icerik.sahneler, icerik.iki_pasa, icerik.birlik, icerik.hayat, icerik.duzen, icerik.defter, icerik.uydu, icerik.onyil, icerik.dert, icerik.surec, icerik.yasam, icerik.koltuk, icerik.omur, icerik.itiraz, icerik.refah, icerik.milli
OL = dict(dsl.OLAY)
def secenek(i):
    r = []
    for b in OL[i].split("\toption = {")[1:]:
        f = float(re.search(r"ai_chance = \{ factor = ([\d.]+)", b)[1])
        d = {v: sum(float(x) for x in re.findall(rf"add_to_variable = \{{ var = {v} value = ([-\d.]+)", b)) for v in ("t45_soviet", "t45_west", "t45_hard")}
        r.append((f, d, b))
    return r
def oyna(tarz, zorluk, tohum):
    random.seed(tohum); g = dict(t45_soviet=30., t45_west=15., t45_hard=55.); ordu = "tam"; iz = []; son = {}
    tk = sorted((d, o) for u, o, d in [(u, f"t45.{int(o[4:]) % 1000}", d) for u, o, d in T.TAKVIM] if u == "TUR" and o not in ("t45.29", "t45.32", "t45.205"))
    for ay in range(0, 97):
        gun = ay * 30.4
        while tk and tk[0][0] <= gun:
            ss = secenek(tk.pop(0)[1])
            s = max(ss, key=lambda x: x[0]) if tarz == "tarihi" else random.choice(ss)
            for k, v in s[1].items(): g[k] += v
        if ay == 8: ordu = "yarim" if tarz == "tarihi" else random.choice(["tam", "yarim", "yok"]); g["t45_hard"] += {"tam": 0, "yarim": -6, "yok": -14}[ordu]; g["t45_soviet"] += {"tam": 0, "yarim": 3, "yok": 10}[ordu]
        s = {"TARIHI": 1.5, "SAKIN": .7, "SERT": 2.5}[zorluk]
        if gun > 724: s -= 1
        if gun > 1547: s -= .5
        if g["t45_west"] >= 50: s -= .7
        if g["t45_west"] >= 75: s -= .8
        h = -.7 + .3
        if gun > 573: h -= .3
        if gun > 1123: h -= .4
        if ordu == "tam": s -= .6; h += 1.2
        if ordu == "yarim": s -= .3; h += .5
        if 188 < gun < 553: s += .8
        if 297 < gun < 1590: s += .4; h += .2
        g["t45_soviet"] += s; g["t45_hard"] += h
        for k in g: g[k] = min(100, max(0, g[k]))
        for e, o in ((45, "t45.60"), (65, "t45.61"), (85, "t45.62"), (70, "t45.70"), (85, "t45.71")):
            if g["t45_hard" if o[4] == "7" else "t45_soviet"] >= e and gun - son.get(o, -9999) > 365:
                son[o] = gun; q = [x for x in secenek(o) if "t45_west" not in x[2].split("ai_chance")[0] or g["t45_west"] > 50]
                for k, v in random.choice(q[:3])[1].items(): g[k] += v
        iz.append(tuple(round(v) for v in g.values()))
    return iz, son
for z in ("SAKIN", "TARIHI", "SERT"):
    for t in ("tarihi", "rastgele"):
        R = [oyna(t, z, i) for i in range(200)]
        or_ = lambda a: tuple(round(sum(r[0][a][k] for r in R) / 200) for k in range(3))
        print(z, t, "| baskı,batı,geçim -> 1 yıl", or_(12), "2 yıl", or_(24), "4 yıl", or_(48), "7 yıl", or_(84), "| ültimatom %", sum("t45.62" in r[1] for r in R) / 2, "| tepe baskı", max(max(x[0] for x in r[0]) for r in R))
