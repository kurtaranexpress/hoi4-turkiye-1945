"""Masa: aynı anda en çok iki büyük konu oyuncudan karar ister, krizde üç. Tek kapı burasıdır.

kaydet(ad, koşul): konunun O ANDA oyuncudan karar istediği hâl. Yürürlükteki, kendi kendine ilerleyen iş sayılmaz.
YER: yeni büyük konunun açılış koşuluna yazılır. yer(tarih) bu tarihten sonra masa dolu olsa da açar; takvime bağlı konu sonsuza kadar beklemez.
Başlamış konu durdurulmaz. Sayaç tutulmaz, her seferinde koşullardan sayılır; böylece kapanmamış bir konu masayı kilitleyemez."""
from dsl import yaz, gir

KAYIT = {}
YER = "t45_masa_yer = yes\n"
def kaydet(ad, kosul): assert ad not in KAYIT, ad; KAYIT[ad] = kosul
def yer(gec): return "OR = {\n\tt45_masa_yer = yes\n\tdate > " + gec + "\n}\n"

KRIZ = "OR = {\n\thas_war = yes\n\thas_stability < 0.35\n\tAND = {\n\t\tcheck_variable = { var = t45_soviet value = 80 compare = greater_than_or_equals }\n\t\tNOT = { has_country_flag = t45_talep_kapandi }\n\t}\n}\n"

def _b(f): return f"has_country_flag = {f}\n"
def _e(v, n): return f"check_variable = {{ {v} = {n} }}\n"
kaydet("toprak", _b("t45_ir_basladi") + _e("t45_ir_asama", 1))   # oylamaya gün sayılıyor; beklemedeki ve sahadaki kanun sayılmaz
kaydet("secim", _b("t45_sc_basladi") + "OR = {\n" + gir(_e("t45_sc_asama", 1) + _e("t45_sc_asama", 4) + "AND = {\n" + gir(_e("t45_sc_asama", 3) + "check_variable = { var = t45_sc_gun value = 60 compare = less_than }") + "\n}") + "\n}\n")
kaydet("moskova", _b("t45_mm_acik"))   # karşılıklı notalar sürerken (cevre.py)

def uygula():
    satir = "".join(f"t45_masada_{a} = yes\n" for a in KAYIT)
    def dolu(n): return f"count_triggers = {{\n\tamount = {n}\n{gir(satir)}\n}}\n"
    yaz("common/scripted_triggers/t45_masa.txt", "".join(f"t45_masada_{a} = {{\n{gir(k)}\n}}\n" for a, k in KAYIT.items())
        + f"t45_kriz = {{\n{gir(KRIZ)}\n}}\n"
        + "t45_masa_yer = {\n" + gir("OR = {\n" + gir("NOT = {\n" + gir(dolu(2)) + "\n}\nAND = {\n" + gir("t45_kriz = yes\nNOT = {\n" + gir(dolu(3)) + "\n}") + "\n}") + "\n}") + "\n}\n")
