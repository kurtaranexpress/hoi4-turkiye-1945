"""Siyasi İrade ve Direnç'in dosya kalıbı. Her dosya (toprak kanunu, seçim kanunu...) aynı şeyleri ister: tutumu olan kuvvetler, sebebi okunan değişim, söz defteri, bozulabilen haber.

İlk dosya (irade.py) bu kalıptan önce yazıldı ve çalışıyor, ona dokunulmadı; ikinci dosyadan (secim.py) sonrakiler burayı kullanır.
V: değişken öneki. AK: {kod: (ad, kim, başlangıç tutumu)}. SEB: sebep metinleri. SOZ: {no: (muhatap, söz, vade yazısı, tutuldu koşulu, bozuldu koşulu, çelişen sözler)}."""
from dsl import *
from icerik.temel import _b, _nb
from icerik.dert import vu, va
from icerik.irade import ise, gizli, degil, veya, _sert


class Dosya:
    def __init__(s, V, kisa, AK, SEB, SOZ, soz_bozuldu):
        s.V, s.kisa, s.AK, s.SEB, s.SOZ, s.soz_bozuldu = V, kisa, AK, SEB, SOZ, soz_bozuldu
        s.SL, s.E = [], {}
        for i, x in SOZ.items(): loc(f"{V}soz_{i}", x[1])

    def es(s, v, n): return f"check_variable = {{ {s.V}{v} = {n} }}\n"
    def vu(s, v, n): return vu(s.V + v, n)
    def va(s, v, n): return va(s.V + v, n)
    def kur(s, v, n): return f"set_variable = {{ {s.V}{v} = {n} }}\n"
    def ek(s, v, n): return f"add_to_variable = {{ var = {s.V}{v} value = {n} }}\n"
    def carp(s, v, n): return f"multiply_variable = {{ {s.V}{v} = {n} }}\n"
    def sinir(s, v, a, b): return f"clamp_variable = {{ var = {s.V}{v} min = {a} max = {b} }}\n"
    def rast(s, v, a, b): return f"set_variable_to_random = {{ var = {s.V}{v} min = {a} max = {b + 1} integer = yes }}\n"
    def ipucu(s, k, m): return f"custom_effect_tooltip = {loc(s.V + k + '_tt', m)}\n"
    def b(s, f): return _b(s.V + f)
    def nb(s, f): return _nb(s.V + f)
    def bayrak(s, f): return bayrak(s.V + f)

    def ses(s, **k):
        """Tutum sessizce değişir, sebebi pencerede yazılır."""
        return "".join(s.ek("s_" + a, n) + s.sinir("s_" + a, -100, 100) + s.kur("n_" + a, j) for a, (n, j) in k.items())
    def tut(s, **k):
        """Tutum değişir; oyuncu yönünü ipucunda, sebebini pencerede görür."""
        r = ""
        for a, (n, j) in k.items():
            der = ("p" if n > 0 else "m") + ("2" if abs(n) >= 25 else "1")
            r += s.ipucu(f"tut_{a}_{der}", f"{s.AK[a][0]}: §{'G' if n > 0 else 'R'}{_sert(n)}§!") + gizli(s.ses(**{a: (n, j)}))
        return r
    def guven(s, n): return s.ipucu("guven_" + ("p" if n > 0 else "m"), f"Sözünün değeri §{'Gartar' if n > 0 else 'Rdüşer'}§!") + gizli(s.ek("itibar", n) + s.sinir("itibar", 0, 100))

    def olur(s, i):
        """Söz verilebilir mi: daha önce verilmedi, çeliştiği söz açık değil, sözün hâlâ dinleniyor."""
        return s.es(f"z{i}", 0) + "".join(f"NOT = {{ {s.es(f'z{j}', 1).strip()} }}\n" for j in s.SOZ[i][5]) + s.vu("itibar", 30)
    def soz(s, i):
        a, m, v, *_ = s.SOZ[i]
        return f"custom_effect_tooltip = {loc(f'{s.V}soz{i}_tt', f'§YSöz verilir:§! {m}. Muhatap: {s.AK[a][0].lower()}. Vade: {v}.')}\n" + gizli(s.kur(f"z{i}", 1) + f"{s.V}gor = yes\n")
    def kapa(s, i, iyi):
        a = s.SOZ[i][0]
        return s.kur(f"z{i}", 2 if iyi else 3) + s.kur("son", i) + s.ek("itibar", 8 if iyi else -22) + s.sinir("itibar", 0, 100) + s.ses(**{a: (18, 1) if iyi else (-35, 2)}) + ("" if iyi else s.soz_bozuldu)
    def sozler_gun(s):
        return "".join(ise(s.es(f"z{i}", 1), ise(x[4], s.kapa(i, False), ise(x[3], s.kapa(i, True)))) for i, x in s.SOZ.items())
    def say_soz(s, d): return s.kur(f"h_{d}", 0) + "".join(ise(s.es(f"z{i}", d), s.ek(f"h_{d}", 1)) for i in s.SOZ)

    def secim(s, ad, satir, bos=True):
        """Duruma göre değişen pencere yazısı: (koşul, metin anahtarı)."""
        t = ["text = {\n" + (f"\ttrigger = {{\n{gir(k, 2)}\n\t}}\n" if k else "") + f"\tlocalization_key = {a}\n}}" for k, a in satir]
        if bos: t.append('text = {\n\tlocalization_key = ""\n}')
        s.SL.append(f"defined_text = {{\n\tname = GetT45{s.kisa}{ad}\n" + gir("\n".join(t)) + "\n}\n"); return f"[GetT45{s.kisa}{ad}]"
    def metin(s, ad, *dal):
        """Olay metninde duruma göre değişen parça."""
        return s.secim("M" + ad, [(k, loc(f"{s.V}m_{ad}_{i}", m)) for i, (k, m) in enumerate(dal)], bos=all(k for k, _ in dal)).replace("[", "[Root.")

    def sira(s, GIR, bos, arasi):
        """Aktörlerin kendi hamleleri: olay: (ağırlık, koşul). Her biri bir kez gelir."""
        return "random_list = {\n" + "".join(f"\t{w} = {{\n\t\tmodifier = {{\n\t\t\tfactor = 0\n{gir(degil(k + s.nb(f'o{n}')), 3)}\n\t\t}}\n\t\tset_country_flag = {s.V}o{n}\n\t\tcountry_event = {{ id = t45.{n} }}\n\t}}\n" for n, (w, k) in GIR.items()) + f"\t{bos} = {{ }}\n}}\n" + s.rast("sira", *arasi)
