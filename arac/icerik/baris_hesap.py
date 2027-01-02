"""Savaştan barışa: Hazine'nin yıllık hesabı ve aylık sonuçları. Yalnız hesap; karar ve olaylar icerik/baris.py'de.

Hesap her ay durumdan yeniden kurulur, birikmez: t45_bg_* yalnız gösterilen ara sonuçtur. Biriken göstergeler eskisi gibi t45_hard ve t45_borc'tur.
Ölçek milyon liradır. Dayanak: 1947 bütçesi 1.136 gider, 1.021 gelir, 115 açık (TBMM 18 Aralık 1946); bir kuranın terhisi yaklaşık 150 milyon (FRUS 1947 V, 295);
Toprak Mahsulleri Vergisi 1943-46'da 241 milyon (Bütçe Komisyonu raporu 15 Mayıs 1947, Akman ve Solak Akman 2011). Ara kalemler oyun için varsayımdır."""
from dsl import *

def b_(f): return f"has_country_flag = {f}\n"
def nb_(f): return f"NOT = {{ has_country_flag = {f} }}\n"
def ru(i): return f"has_idea = {i}\n"
def nru(i): return f"NOT = {{ has_idea = {i} }}\n"
def es(v, n): return f"check_variable = {{ {v} = {n} }}\n"
TAM, YARIM = ru("t45_silah_altinda"), ru("t45_yarim_terhis")
KADRO = nru("t45_silah_altinda") + nru("t45_yarim_terhis")
ACIK = "t45_bg_acik"
MAT, DIS, TAHVIL = es("t45_bg_yol", 3), es("t45_bg_yol", 2), es("t45_bg_yol", 1)
SAVAS = "OR = {\n\thas_idea = war_economy\n\thas_idea = tot_economic_mobilisation\n}\n"
GEVSEK_ = "has_idea = low_economic_mobilisation\n"
SIVIL_ = "OR = {\n\thas_idea = civilian_economy\n\thas_idea = undisturbed_isolation\n\thas_idea = isolation\n}\n"

# Geçim Sıkıntısı'nın bu işe bağlı aylık sebepleri: (koşul, değer, oyuncunun gördüğü satır). Dert kartı da, hesap da buradan okur.
GEC = [(TAM, 1.2, "Tarlanın erkeği kışlada"), (YARIM, 0.5, "Terhis yarım kaldı"), (TAM + "OR = {\n\thas_country_flag = t45_talep_kapandi\n\thas_country_flag = t45_sovyet_anlasma\n}\n", 0.4, "Tehdit kalktı, asker dönmedi"), (ru("t45_karneli_yillar"), 0.3, "Karne sürüyor"),
       (b_("t45_bg_tmv"), 0.3, "Toprak Mahsulleri Vergisi harman yerinde"), (b_("t45_bg_issiz"), 0.3, "Dönen asker iş arıyor"),
       (MAT + var_ust(ACIK, 150), 0.9, "Açık matbaada kapanıyor"), (MAT + var_ust(ACIK, 40) + var_alt(ACIK, 150), 0.45, "Açığın bir kısmı matbaada kapanıyor"),
       ("", -0.7, "Barış"), (ru("partial_economic_mobilisation"), -0.2, "Savaş denetimleri gevşedi"), (GEVSEK_, -0.4, "Çarşı savaş düzeninden çıktı"), (SIVIL_, -0.6, "Fabrika sofraya çalışıyor"),
       (b_("t45_ithalat_acik"), -0.25, "Limandan mal geliyor"), ("date > 1948.7.4\nOR = {\n\thas_idea = t45_marshall\n" + gir(var_ust("t45_west", 45)) + "\n}\n", -0.4, "Dış yardım yılları")]
DOV = [(DIS + var_ust(ACIK, 150), 0.7, "Açık dışarıdan kapanıyor"), (DIS + var_ust(ACIK, 40) + var_alt(ACIK, 150), 0.35, "Açığın bir kısmı dışarıdan kapanıyor"),
       (b_("t45_ithalat_acik"), 0.15, "Gelen malın dövizi"), (var_alt(ACIK, -20), -0.25, "Hazine fazla veriyor, borç ödeniyor")]
# Demokratların gücüne giden iki satır
GUC = [(b_("t45_bg_tmv") + "date > 1946.2.1\n", 5, "Savaş bitti, harman vergisi bitmedi"), (TAM + "date > 1946.9.1\n", 5, "Savaş bitti, asker dönmedi")]

def st(v, n): return f"set_variable = {{ {v} = {n} }}\n"
def ek(v, n): return f"add_to_variable = {{ var = {v} value = {n} }}\n"
def cik(v, n): return f"subtract_from_variable = {{ var = {v} value = {n} }}\n"
def carp(v, n): return f"multiply_variable = {{ var = {v} value = {n} }}\n"
def sik(v, a, b): return f"clamp_variable = {{ var = {v} min = {a} max = {b} }}\n"
def ise(k, e, d=""): return f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n{gir(e)}\n" + (f"\telse = {{\n{gir(d, 2)}\n\t}}\n" if d else "") + "}\n"

GELIR = [(b_("t45_bg_tmv"), 80), (YARIM, 20), (KADRO, 50), (b_("t45_ihracat"), 35), (b_("t45_ithalat_acik"), 20), (b_("t45_ithalat_makine"), 10), (b_("t45_bg_kazanc"), 60), (b_("t45_bg_altin"), 60),
         (b_("t45_yolvergisi_kalkti"), -15), (SAVAS, -40), (ru("partial_economic_mobilisation"), -20), (var_ust("t45_hard", 60), -30), (var_ust("t45_kurum", 45), 25)]
YIL = lambda *l: [(f"date > {y}.1.1\n", n) for y, n in l]   # barışın da masrafı büyür: okul, yol, hastane, maaş; NATO yıllarında çavuş ve malzeme
GUNLUK = [*YIL((1948, 30), (1950, 30), (1952, 35), (1954, 35), (1956, 35), (1958, 35)), (b_("t45_bg_kemer"), -40), (b_("t45_bg_soz"), 25)]
ORDU = [(b_("t45_bg_izin") + YARIM, -50), *YIL((1951, 30), (1954, 30)), (ru("t45_truman_yardimi"), -40), ("is_in_faction_with = USA\n", -20)]
_t = lambda v, l: "".join(ise(k, ek(v, n)) for k, n in l)
HESAP = (ise("check_variable = { var = t45_bg_yol value = 1 compare = less_than }\n", st("t45_bg_yol", 1))
  + "# Ordu: üç hâl, artı oyuncunun başlangıca göre büyüttüğü ya da küçülttüğü gerçek ordu\n" + st("t45_bg_ordu", 300) + ise(TAM, st("t45_bg_ordu", 530)) + ise(YARIM, st("t45_bg_ordu", 400)) + _t("t45_bg_ordu", ORDU)
  + ise(b_("t45_bg_olcu"), st("t45_bg_ara", "deployed_army_manpower_k") + cik("t45_bg_ara", "t45_bg_ayag") + carp("t45_bg_ara", 0.6) + sik("t45_bg_ara", -60, 200) + ek("t45_bg_ordu", "t45_bg_ara")) + "round_variable = t45_bg_ordu\n"
  + st("t45_bg_gunluk", 640) + _t("t45_bg_gunluk", GUNLUK) + st("t45_bg_faiz", "t45_borc") + carp("t45_bg_faiz", 1.5) + "round_variable = t45_bg_faiz\n"
  + st("t45_bg_gider", "t45_bg_ordu") + ek("t45_bg_gider", "t45_bg_gunluk") + ek("t45_bg_gider", "t45_bg_faiz")
  + st("t45_bg_gelir", 940) + _t("t45_bg_gelir", GELIR)
  + ise(b_("t45_bg_olcu"), st("t45_bg_ara", "num_of_civilian_factories") + cik("t45_bg_ara", "t45_bg_baca") + carp("t45_bg_ara", 8) + sik("t45_bg_ara", -80, 200) + ek("t45_bg_gelir", "t45_bg_ara")) + "round_variable = t45_bg_gelir\n"
  + st(ACIK, "t45_bg_gider") + cik(ACIK, "t45_bg_gelir") + st("t45_bg_fazla", 0) + cik("t45_bg_fazla", ACIK)
  + "# Tahvil tasarrufu fabrikadan çeker; fazla veren Hazine inşaatı hızlandırır\n" + st("t45_bg_yapi", 0)
  + ise(TAHVIL + var_ust(ACIK, 1), st("t45_bg_yapi", ACIK) + carp("t45_bg_yapi", -0.0006) + sik("t45_bg_yapi", -0.2, 0))
  + ise(var_alt(ACIK, 0), st("t45_bg_yapi", ACIK) + carp("t45_bg_yapi", -0.0006) + sik("t45_bg_yapi", 0, 0.08))
  + ise("NOT = { has_dynamic_modifier = { modifier = t45_baris_dm } }\n", "add_dynamic_modifier = { modifier = t45_baris_dm }\n") + "force_update_dynamic_modifier = yes\n")
