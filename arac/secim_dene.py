#!/usr/bin/env python3
"""Seçim dosyasını (icerik/secim.py) ayrı huyda oyuncularla oynar. Amaç: kim ne yaparsa ne yaşar, tarihî yol tarihî sonuca yakın mı.
Benzetim oyunun yerine geçmez. python3 arac/secim_dene.py [tohum sayısı] [tip] [-m: metinleri de yaz]"""
import sys
from collections import Counter
from datetime import date
from multiprocessing import Pool
import oynat
from oynat import ETKI, KOSUL, M
import irade_dene as I
V = "t45_sc_"
def o(i): return f"t45.{i}"
# tip: (seçimler, düğmeler, öteki olaylarda nasıl oynar)
TIP = {
 "tarihî yol": ({7800: [0], 7801: [0], 7805: [0], 7822: [], 7823: [2], 7824: [2], 7826: [0], 7821: [0], 7820: [2], 7830: [1], 7832: [2], 7834: [1], 7835: [1], 7836: [2], 7837: [2]}, [], "tarihi"),
 "dürüst ve erken": ({7800: [1], 7801: [1], 7805: [0], 7810: [0], 7811: [1], 7812: [1], 7813: [0], 7814: [0], 7815: [0], 7816: [0], 7817: [0], 7818: [0], 7820: [1], 7821: [1, 0], 7823: [0], 7824: [0], 7826: [2], 7830: [0], 7832: [0], 7835: [0], 7837: [0]}, ["sayim", "grup", "kurul", "dp", "temsil", "genelge", "mufettis", "liste", "radyo"], "tarihi"),
 "her şeyi değiştiren": ({7800: [2], 7801: [2], 7805: [2], 7810: [0], 7811: [0], 7812: [0], 7813: [2], 7815: [0], 7816: [0], 7817: [1], 7818: [0], 7820: [0], 7821: [1, 0], 7823: [0], 7825: [0, 1], 7826: [2], 7830: [0], 7833: [0], 7834: [0], 7837: [0]}, ["sayim", "kurul", "temsil", "grup", "genelge", "radyo", "liste", "mufettis"], "tarihi"),
 "sertleri dinleyen": ({7800: [0], 7801: [0], 7805: [0], 7810: [3], 7814: [2], 7815: [2], 7816: [2], 7817: [2], 7820: [2], 7821: [0], 7823: [2], 7824: [2], 7826: [0], 7830: [2], 7831: [2], 7832: [2], 7834: [2], 7835: [2], 7836: [2], 7837: [2], 7838: [2]}, ["sayim", "dp", "genelge", "radyo", "liste"], "tarihi"),
 "söz verip unutan": ({7800: [0], 7801: [1], 7805: [1], 7811: [2], 7813: [1], 7814: [0, 1], 7815: [1], 7817: [2], 7820: [2], 7821: [2, 0], 7823: [1], 7824: [1], 7826: [0], 7830: [1], 7832: [1]}, ["dp", "kurul", "grup", "genelge", "liste"], "tarihi"),
 "memleketi düzelten": ({7800: [1], 7801: [1], 7805: [1], 7810: [1], 7811: [1], 7812: [1], 7813: [1], 7815: [0], 7816: [1], 7817: [0], 7818: [1], 7820: [1], 7821: [1, 0], 7823: [0], 7825: [1], 7824: [0], 7826: [1], 7830: [0]}, ["sayim", "grup", "kurul", "temsil", "genelge", "liste", "mufettis"], "iyi"),
}
def tane(a):
    ad, tohum = a; sec_, dug, huy = TIP[ad]; iz = []; gor = []
    def sec(s, i, O):
        n = int(i[4:])
        if 7800 <= n < 7900: gor.append((str(s.t), n))
        if n in sec_:
            tum = [v for k, _, v in oynat.OLAY[i] if k == "option"]
            for j in sec_[n]:
                if j < len(tum) and any(tum[j] is q for q in O): return tum[j]
        if 7800 <= n < 7900: return O[0]
        return oynat.iyi(s, i, O) if huy == "iyi" else oynat.tarihi(s, i, O)
    sonuc = {}
    def gunluk(s):
        if huy == "iyi":
            for k, t in {"ciftciyi_topraklandirma": date(1945, 7, 12), "on_yedinci_madde": date(1945, 8, 20)}.items():
                k = "T45_" + k
                if s.t >= t and k not in s.odak and s.k(oynat.al(I.ODAK[k], "available", [])): s.odak[k] = s.t; s.e(oynat.al(I.ODAK[k], "completion_reward", []))
        if s.t.toordinal() % 8 == 0:
            for d in dug:
                if s.k(KOSUL[V + "dg_" + d]): s.e(ETKI[V + "bas_" + d]); iz.append(d); break
        if V + "sayildi" in s.f and not sonuc:
            v = s.v; sonuc.update(gun=str(s.t), dpguc=round(v["t45_dpguc"]), org=round(v[V + "org"]), baski=round(v[V + "baski"]), kanun="".join(str(round(v[V + q])) for q in ("oy", "say", "kur", "sakla", "nisp")), girdi=round(v[V + "girdi"]), gercek=round(v[V + "gercek"]), delik=round(v[V + "delik"]), sandalye=round(v[V + "sandalye"]),
                                  tutum={k: round(v[V + "s_" + k]) for k in "tes sert ilim vali dp hakim".split()})
    s, _ = oynat.oyna(tohum, sec, [], date(1947, 12, 1), gunluk)
    return dict(iz=iz, gor=gor, son=sonuc, bayrak=[f for f in ("t45_serbest_secim", "t45_bayar_secildi", V + "duzeldi", V + "kasada", V + "kirp_say", V + "kirp_kur", V + "kirp_nisp", V + "kirp_sakla") if f in s.f] + (["HİLELİ"] if "t45_hileli_sandik" in s.i else []) if hasattr(s, "i") else [f for f in s.f if f.startswith(V) or f in ("t45_serbest_secim", "t45_bayar_secildi")],
                soz={i: round(s.v.get(f"{V}z{i}", 0)) for i in range(1, 7) if s.v.get(f"{V}z{i}")}, asama=s.v.get(V + "asama"), pp=round(s.pp), t15=[str(t) for t, i in s.gor if i == o(15)])
if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3; tipler = [t for t in TIP if len(sys.argv) < 3 or sys.argv[2] in t]
    with Pool() as p: R = p.map(tane, [(t, i) for t in tipler for i in range(N)], chunksize=1)
    for j, t in enumerate(tipler):
        r = R[j * N:(j + 1) * N]; print(f"\n== {t}")
        for x in r: print("  ", x["son"], "\n     ", x["bayrak"], "söz", x["soz"], "aşama", x["asama"], "pp", x["pp"], x["t15"])
        print("   düğme:", r[0]["iz"], "\n   olaylar:", dict(sorted(Counter(n for x in r for _, n in x["gor"]).items())))
        print("   ilk oyun:", " ".join(f"{a[2:]}:{n}" for a, n in r[0]["gor"]))
