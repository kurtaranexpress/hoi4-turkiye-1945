#!/usr/bin/env python3
"""Toprak kanunu dosyasını altı oyuncu tipiyle oynar (icerik/irade.py). Amaç: altısının gerçekten ayrı oyun yaşadığını görmek.
Benzetim oyunun yerine geçmez; asıl ölçü Cüneyt'in oyunudur. python3 arac/irade_dene.py [tohum sayısı] [tip]"""
import sys
from collections import Counter
from datetime import date
from multiprocessing import Pool
import oynat
from oynat import ETKI, KOSUL, al, coz, M
from icerik.toprak_oy import TOPRAK_DP
V = "t45_ir_"
ODAK = {al(f, "id"): f for k, _, a in coz((M / "common/national_focus/t45_turkiye.txt").read_text("utf-8")) for q, _, f in a if q == "focus"}
def o(i): return f"t45.{i}"
# tip: (olay seçimleri {olay: sıra}, düğme sırası, odak tarihleri, kabine {tarih: bakan}, kadastro)
# Sözde seçilecek seçenek yoksa (koşul tutmuyorsa) listedeki sonraki denenir.
TIP = {
 "herkese söz veren": ({7060: [1], 7061: [1], 7062: [1, 2], 7063: [1], 7065: [1, 0], 7000: [1], 7010: [2, 1], 7011: [1, 2], 7012: [2, 0], 7013: [2], 7005: [2], 7021: [0, 1], 7022: [0, 1], 7026: [0, 1], 7028: [0, 2], 7023: [1], 7025: [2], 7027: [0], 7029: [0], 7032: [0], 7040: [1]}, ["disiplin", "taviz", "para", "komisyon", "gundem"], {"ciftciyi_topraklandirma": date(1945, 7, 12)}, {}, None),
 "hep toprak sahibiyle": ({7060: [1], 7061: [2], 7062: [1], 7063: [1], 7000: [1], 7010: [1], 7011: [0], 7013: [1], 7005: [3], 228: [1], 7021: [0], 7022: [2], 7026: [2], 7028: [1], 7023: [2], 7025: [0], 7027: [1], 7029: [2], 7030: [1], 7032: [0], 7050: [1]}, ["taviz", "komisyon", "para", "gundem", "heyet", "tahvil"], {"ciftciyi_topraklandirma": date(1945, 9, 1)}, {date(1945, 10, 1): 2}, 1),
 "disiplinci": ({7060: [2], 7061: [0], 7062: [2], 7063: [0], 7000: [1], 7012: [1], 7005: [0], 7021: [1], 7022: [2], 7026: [1], 7028: [1], 7023: [0], 7024: [1], 7025: [1], 7027: [2], 7029: [1], 7032: [1], 7006: [1], 228: [1], 7090: [2], 7040: [2]}, ["disiplin", "gundem"], {"ciftciyi_topraklandirma": date(1945, 7, 12), "on_yedinci_madde": date(1945, 8, 16)}, {}, 1),
 "uzlaşmacı": ({7060: [1], 7061: [1], 7062: [1, 2], 7063: [0], 7065: [0, 1], 7000: [1], 7010: [0], 7013: [2], 7011: [1], 7012: [0], 7005: [1], 7021: [2, 1], 7022: [1], 7026: [2], 7028: [2], 7023: [1], 7024: [0], 7025: [0], 7027: [0], 7029: [0], 7032: [2], 7050: [0], 7051: [1], 7090: [1]}, ["komisyon", "taviz", "para", "gundem", "masa", "kredi", "heyet", "teftis", "tahvil"], {"ciftciyi_topraklandirma": date(1945, 7, 12)}, {}, 2),
 "öncelik vermeyen": ({7060: [3], 7061: [2], 7062: [2], 7063: [2], 7000: [2], 228: [0], 7027: [2], 7029: [2], 7031: [1], 7090: [2]}, [], {"ciftciyi_topraklandirma": date(1946, 3, 1)}, {}, None),
 "geçirip ihmal eden": ({7060: [3], 7061: [2], 7062: [2], 7063: [2], 7000: [0], 228: [1], 7005: [3], 7021: [1], 7022: [1], 7023: [2], 7024: [2], 7025: [2], 7026: [1], 7027: [2], 7028: [2], 7029: [1], 7090: [2]}, [], {"ciftciyi_topraklandirma": date(1946, 1, 1)}, {}, None),
 "inatçı": ({7060: [2], 7061: [2], 7062: [2], 7063: [2], 7000: [1], 7010: [3], 7013: [0], 228: [1], 7021: [1], 7027: [2], 7032: [1], 7006: [1], 7022: [2], 7024: [1]}, ["komisyon", "gundem"], {}, {}, None),   # kimseyle konuşmaz: grup maddeyi gündemden çıkarmalı
 "sonuna kadar götüren": ({7060: [0], 7061: [0], 7062: [0, 2], 7063: [0], 7000: [0], 228: [1], 7011: [1], 7005: [0], 7021: [1], 7022: [0, 1], 7023: [0], 7024: [0], 7025: [0], 7026: [1], 7027: [0], 7028: [0, 2], 7029: [0], 7050: [0], 7051: [0], 7090: [0], 600: [2], 601: [0], 602: [0], 603: [0]}, ["para", "kredi", "teftis", "heyet", "tahvil"], {"ciftciyi_topraklandirma": date(1945, 7, 12), "on_yedinci_madde": date(1945, 8, 20)}, {}, 0),
 "sahiplere aldırmayan": ({7060: [3], 7061: [2], 7062: [2], 7063: [2], 7000: [0], 228: [1], 7011: [1], 7005: [0], 7021: [1], 7022: [0, 1], 7023: [0], 7024: [0], 7025: [0], 7026: [1], 7027: [0], 7028: [0, 2], 7029: [0], 7050: [0], 7051: [0], 7090: [0], 600: [2], 601: [0], 602: [0], 603: [0]}, ["para", "kredi", "teftis", "heyet"], {"ciftciyi_topraklandirma": date(1945, 7, 12), "on_yedinci_madde": date(1945, 8, 20)}, {}, 0),   # ilk oyunun benzeri: sahada çalışır, sahiplerin karşılığına kulak asmaz
}
def tane(a):
    ad, tohum = a; sec_, dug, odak, kab, kad = TIP[ad]; yol = {}
    def sec(s, i, O):
        n = int(i[4:])
        H = s.__dict__.setdefault("secilen", {})
        if n in sec_:
            tum = [v for k, _, v in oynat.OLAY[i] if k == "option"]
            for j in sec_[n]:
                if j < len(tum) and any(tum[j] is q for q in O): H[n] = j; return tum[j]
        if n == 2 and ad in ("uzlaşmacı", "herkese söz veren"): return O[-1]
        c = oynat.iyi(s, i, O) if ad in ("sonuna kadar götüren", "sahiplere aldırmayan") and n not in range(7000, 7100) else oynat.tarihi(s, i, O)
        H[n] = O.index(c); return c
    oy, gec = {}, []
    def gunluk(s):
        if s.t.day == 9 and s.t.month % 4 == 1 and s.t.year in (1946, 1947): gec.append(round(s.v.get("t45_hard", 0)))
        if s.t.day == 9 and (s.t.year, s.t.month) in ((1945, 12), (1946, 2), (1946, 7), (1947, 5)): oy[str(s.t)[2:7]] = (round(sum(n for k, n, _ in TOPRAK_DP if s.k(coz(k)))), round(s.v.get("t45_dpguc", 0)))
        for k, t in odak.items():
            k = "T45_" + k
            if s.t >= t and k not in s.odak and s.k(al(ODAK[k], "available", [])): s.odak[k] = s.t; s.e(al(ODAK[k], "completion_reward", []))
        if s.t in kab: s.v["t45_kl_tarim"] = float(kab[s.t]); s.f["t45_kl_sec_tarim"] = None; s.pp -= 55
        if kad is not None and "t45_ilk_kadastro" not in s.yapilan and V + "gecti" in s.f and s.pp > 25: s.yapilan["t45_ilk_kadastro"] = s.t; s.pp -= 25; s.kuy.append((date.fromordinal(s.t.toordinal() + 35), o(2244))); sec_[2244] = [kad]
        if s.t.toordinal() % 9 == 0 or (s.v.get(V + "gun", 0) and s.t.toordinal() % 2 == 0 and ad in ("disiplinci", "sonuna kadar götüren", "sahiplere aldırmayan", "inatçı")):
            for d in dug:
                if s.k(KOSUL[V + "dg_" + d]): s.e(ETKI[V + "bas_" + d]); break
        for d in (date(1945, 12, 31), date(1946, 12, 31), date(1947, 5, 31)):
            if s.t == d: yol[d.year] = [round(s.v[V + q]) for q in ("yer", "defter", "bilgi", "itibar")]
        if V + "gecti" in s.f and "oy" not in yol: yol["oy"] = (str(s.t), round(s.v[V + "kabul"]), round(s.v[V + "yok"]))
    s, _ = oynat.oyna(tohum, sec, [], date(1948, 12, 1), gunluk)
    ir = [int(i[4:]) for _, i in s.gor if 7000 <= int(i[4:]) < 7100 or i == o(228)]
    v = s.v
    return dict(ir=ir, yol=yol, son={a: round(v[V + "s_" + a]) for a in "aga kadro tic tes muh koy".split()}, kapsam=round(v[V + "kapsam"]) if V + "gecti" in s.f else 0, soz={i: round(v[f"{V}z{i}"]) for i in range(1, 9) if v[f"{V}z{i}"]}, devir=round(v[V + "devir"]), tuttu="t45_toprak_tuttu" in s.f, surec=[i for _, i in s.gor if 600 <= int(i[4:]) < 609], ilk=[(str(t), i) for t, i in s.gor if 7000 <= int(i[4:]) < 7100 or i == o(228)], dp=round(v.get("t45_dpguc", 0)), oy=oy, ofke=round(v.get(V + "ofke", 0)), kars={str(t)[:7]: i[4:] for t, i in s.gor if i in map(o, range(7060, 7070))}, gecim=gec)
if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 6; tipler = [t for t in TIP if len(sys.argv) < 3 or sys.argv[2] in t]
    with Pool() as p: R = p.map(tane, [(t, i) for t in tipler for i in range(N)], chunksize=1)
    for j, t in enumerate(tipler):
        r = R[j * N:(j + 1) * N]; print(f"\n== {t}")
        print("  kanun:", dict(Counter(x["kapsam"] for x in r)), "oylama:", [x["yol"].get("oy") for x in r][:5])
        print("  yer/defter/haber/itibar 45,46,47:", r[0]["yol"].get(1945), r[0]["yol"].get(1946), [x["yol"].get(1947) for x in r][:5])
        print("  tutum:", r[0]["son"], "devir:", [x["devir"] for x in r], "sözler:", [x["soz"] for x in r][:4])
        print("  tarlada tuttu:", sum(x["tuttu"] for x in r), "/", N, "süreç:", r[0]["surec"], "DP gücü:", [x["dp"] for x in r])
        print("  Karşılık:", [x["kars"] for x in r], "geçim:", [x["gecim"] for x in r], "öfke:", [x["ofke"] for x in r])
        print("  Sandık Hesabı (toprak, toplam):", r[0]["oy"], r[-1]["oy"])
        print("  olaylar:", dict(sorted(Counter(i for x in r for i in x["ir"]).items())))
        print("  ilk oyun:", " ".join(f"{a[2:]}:{i[4:]}" for a, i in r[0]["ilk"]))
