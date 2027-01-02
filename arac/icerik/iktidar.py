"""İktidarın derdi: iktidarda kim varsa, onun kendi durumundan doğan ana zorluk. Öteki dertler (ekmek, döviz, şehir) kim gelirse gelsin sürer; bu, yalnız o iktidarın başına gelir.

Her yolda aynı düzen vardır: görünür hâl, sayılan sebepler, üç küçük iş, iki büyük çözümden biri, bir kolay yol, sebebi olunca gelen olaylar, patlak, kalıcı son ve faturası.
Halk Partisi'nin iktidarda kaldığı üç gidişat ile öteki dokuz iktidarın hepsi alternatif tarihtir; kişiler ve sahneler kurgudur, metin bunu söyler. Demokrat Parti'nin dertleri duzen.py ve onyil.py'dedir.
Kimlikler 2900-2998 ve 2440-2448, yol başına dokuz: 0 açılış, 1-5 olaylar, 6 patlak, 7 bitti, 8 fatura. icerik.milli'den önce içe aktarılır."""
import dsl
from dsl import *
from icerik.temel import _b, _nb, ARA
from icerik.olaylar import O, GOST, MEC, PROT, YAZ
from icerik.duzen import sonra
from icerik.dert import vu, va, metin, dokum, ekle, OL, B, CZ
from icerik.surec import S_M
from icerik.iktidar_metin import YOLLAR
from icerik.gorsel_esleme import ADAYLI, FOTO
def O_(no, bas, met, sec, resim, nt):
    """Resim dönem fotoğrafıysa görsel eşlemesine yazılır, değilse olduğu gibi kullanılır."""
    if resim.startswith("GFX_t45_olay_"):
        k = resim[13:]; ADAYLI[str(no)] = [k]; FOTO.setdefault(k, ""); resim = YAZ
    O(f"t45.{no}", bas, met, sec, resim, {"n": nt})
V, SAY, ARALIK = "t45_iktidar", "t45_say_iktidar", "t45_ikt_ara"
K_ = " (Sahne kurgudur.)"
def ayda(k, e): S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n{gir(e)}\n}}")
KIMLER = []   # (anahtar, koşul, açık bayrağı)
fikir("t45_iktidar_agir", "Kendine Yenilen İktidar", "Karşında düşman yok, komşu yok, kuraklık yok. Yine de hiçbir iş yürümüyor. Sebep içeride.", "generic_disjointed_gov", "stability_factor = -0.06\npolitical_power_factor = -0.15")

for n, y in enumerate(YOLLAR):
    key, no = y["key"], y.get("no", 2900 + 9 * n)
    AC_, BT, CB = f"t45_ix_{key}", B("ix" + key), f"t45_cb_ix{key}"
    KO = y["kosul"]; SUR = KO + _b(AC_) + _nb(BT); F = [f"t45_ix_{key}_{k}" for k, *_ in y["isler"]]; KOLAY = f"t45_ix_{key}_kolay"; COZ = CZ("ix" + key)
    SEB = y["sebepler"] + [(_b(KOLAY), 0.5, y["kolay"][2])] + [(_b(f), -0.4, i[4]) for f, i in zip(F, y["isler"])] + [(_b(COZ), -0.8, "Kurulan çözüm işliyor")]
    hal = metin("Halix" + key, (_b(BT), "§GBitti§!"), (vu(V, 65), "§RAğır§!"), (vu(V, 35), "§YSürüyor§!"), ("", "§GHafifledi§!"))
    yol = metin("Yolix" + key, (_b(COZ), "§Gkuruldu§!"), ("", "§Ryok§!"))
    kat = f"t45_dr_ix{key}"
    kategori(kat, "Dert: " + y["ad"], f"{y['acik']}\\n\\nHâli: {hal} ([?TUR.{V}|0])\\n\\n§YHer ay sebepler:§!" + dokum("Ix" + key, SEB) +
             f"\\n\\n50'nin üstünde istikrar aşınır, 80'de iş çatlar.\\n\\n§YBitmesi için:§! sayı 20 ya da altı; üç küçük iş görülmüş; bir büyük çözüm ({yol}); Haziran 1957 gelmiş; bu hâl 12 ay sürsün ([?TUR.{SAY}|0]/12).", oncelik=184, gorunur=SUR.replace("\n", " ").strip())
    # açılış: iktidar değişip yeni yol başlarsa gösterge o yolun başından sayılır
    ayda(KO + _nb(AC_) + "date > 1950.9.1\nNOT = { has_war = yes }\n", bayrak(AC_) + f"set_variable = {{ {V} = {y['bas']} }}\nset_variable = {{ {SAY} = 0 }}\nset_country_flag = {{ flag = {ARALIK} days = 150 value = 1 }}\ncountry_event = {{ id = t45.{no} days = 5 random_days = 15 }}\n")
    for k, s, _ in SEB: ayda(SUR + k, ekle(V, s))
    BIT = va(V, 21) + _b(COZ) + "".join(map(_b, F)) + "date > 1957.6.1\n"
    ayda(SUR + BIT, ekle(SAY, 1)); ayda(SUR + "NOT = {\n\tAND = {\n" + gir(BIT, 2) + "\n\t}\n}\n", f"set_variable = {{ {SAY} = 0 }}\n")
    ayda(SUR + vu(SAY, 12), bayrak(BT) + f"country_event = {{ id = t45.{no + 7} days = 4 }}\n")
    ayda(SUR + vu(V, 50), "add_stability = -0.002\n")
    ayda(SUR + vu(V, 68) + "NOT = { has_idea = t45_iktidar_agir }\n", "add_ideas = t45_iktidar_agir\n")
    ayda(SUR + vu(V, 80) + _nb(f"t45_ix_{key}_patlak"), bayrak(f"t45_ix_{key}_patlak") + f"set_country_flag = {{ flag = {ARALIK} days = 200 value = 1 }}\ncountry_event = {{ id = t45.{no + 6} days = 4 }}\n")
    KIMLER.append(SUR)
    for (k, ad, acik, bedel, _, etki, sart), f in zip(y["isler"], F):
        karar(kat, f"t45_ix{key}_{k}", ad, acik, bedel, "", _nb(f), sart, bir_kez=True, sure=180, bitince=bayrak(f) + dsl._g("iktidar", -4) + etki, ai=2)
        loc(f, ad + " tamamlandı")
    ad, acik, _, etki = y["kolay"]
    karar(kat, f"t45_ix{key}_kolay", "Kolay Yol: " + ad, acik + "\\n\\n§RKalıcı bir sebep bırakır.§!", 10, bayrak(KOLAY) + dsl._g("iktidar", -14) + pp(40) + etki + "add_to_variable = { var = t45_kolay value = 1 }\n", _nb(KOLAY) + _nb(COZ) + vu(V, 40), "", bir_kez=True, ai=0)
    for k, ad, acik, bedel, hemen, sonuc, sart in y["cozumler"]:
        karar(kat, f"t45_ix{key}_cz_{k}", "Büyük Çözüm: " + ad, acik + "\\n\\n§YBu dert için tek bir büyük çözüm seçilir.§!", bedel, bayrak(CB) + hemen, _nb(CB) + "date > 1953.1.1\n" + f"OR = {{\n" + "".join(f"\thas_country_flag = {f}\n" for f in F) + "}\n", sart, bir_kez=True, sure=540, bitince=bayrak(COZ) + bayrak(f"t45_ix_{key}_{k}") + dsl._g("iktidar", -9) + sonuc, ai=1)
    # Olaylar
    def se(L, ek=""): return [(a, (dsl._g("iktidar", d) if d else "") + e + ek, w) for (a, d, e), w in zip(L, (7, 5, 4))]
    bas, met, sec, resim, nt = y["acilis"]
    O_(no, bas, met + K_ + f"\\n\\n§Y{y['ad']}§! derdi açıldı. Bunu kimse dışarıdan göndermedi.", se(sec), resim, nt)
    for i, (ko, bas, met, sec, resim, nt) in enumerate(y["olaylar"], 1):
        g = f"t45_ix_{key}_o{i}"
        ayda(SUR + _nb(ARALIK) + _nb("t45_ara") + _nb(g) + ko, f"random = {{\n\tchance = 40\n\tset_country_flag = {g}\n\tset_country_flag = {{ flag = {ARALIK} days = 240 value = 1 }}\n{gir(ARA)}\n\tcountry_event = {{ id = t45.{no + i} days = 3 random_days = 20 }}\n}}\n")
        O_(no + i, bas, met + K_, se(sec), resim, nt)
    bas, met, sec, resim, nt = y["patlak"]; O_(no + 6, bas, met + K_, se(sec), resim, nt)
    bas, met, sec, resim, nt = y["bitti"]
    fikir(f"t45_bitti_ruh_ix{key}", *y["ruh"][:2], "generic_pp_unity_bonus", y["ruh"][2])
    O_(no + 7, "Bitti: " + bas, met + K_ + "\\n\\n§GBu dert bir daha gelmeyecek.§!", se(sec, fikir_ekle(f"t45_bitti_ruh_ix{key}") + sonra(no + 8, 420)), resim, nt)
    bas, met, sec, resim, nt = y["fatura"]; O_(no + 8, "Faturası: " + bas, met + K_, se(sec), resim, nt)
S_M.append(f"clamp_variable = {{ var = {V} min = 0 max = 100 }}")
# Ağırlık ruhu: dert hafifleyince, bitince ya da iktidar değişince kalkar
ayda("has_idea = t45_iktidar_agir\nOR = {\n" + gir(va(V, 58)) + "\n\tNOT = {\n\t\tOR = {\n" + "\n".join("\t\t\tAND = {\n" + gir(k, 4) + "\n\t\t\t}" for k in KIMLER) + "\n\t\t}\n\t}\n}\n", fikir_sil("t45_iktidar_agir"))
# Karabekir yolunun hükûmeti düşerse bayrağı da düşer
ayda(_b("t45_karabekir_basta") + "NOT = { has_government = neutrality }\n", "clr_country_flag = t45_karabekir_basta\n")
