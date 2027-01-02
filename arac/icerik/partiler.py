"""Partiler: kurulan her parti Kararlar ekranında listelenir, siyaset ekranındaki adını da buradan alır.

Oyunun siyaset ekranı her görüş için tek parti adı gösterir; aynı görüşte ikinci bir parti kurulunca adı hiçbir yerde görünmüyordu.
t45_pt_<ad>: parti kuruldu ve açık. t45_pa_<ad>: o görüşün siyaset ekranındaki adı bu partide. t45_py_<ad>: kuruluş yılı.
Kurulmamış parti listede durmaz. Liste oyuncunun zaten gördüğü bilgiyi verir: gizli gösterge ve yaklaşan olay yazılmaz.
icerik.milli'den önce içe aktarılır."""
import dsl
from dsl import *
from icerik.temel import _b, _nb
from icerik.odaklar import parti, KUTU
from icerik.dert import metin, SL
from icerik.surec import S_M

gor = {x: i for i, L in KUTU.items() for x in L}
def kapat(k): return f"clr_country_flag = t45_pt_{k}\n"
def yada(*k): return "OR = {\n" + gir("".join(k)) + "\n}\n"
def ve(*k): return "AND = {\n" + gir("".join(k)) + "\n}\n"
def degil(*k): return "NOT = {\n" + gir(ve(*k)) + "\n}\n"

yaz("common/scripted_effects/t45_partiler.txt", "# Kuruluş yılı. Tarih koşulundan okunur.\nt45_parti_yili = {\n\tset_variable = { t45_yil = 1945 }\n" + "".join(f"\tif = {{\n\t\tlimit = {{ date > {y - 1}.12.31 }}\n\t\tset_variable = {{ t45_yil = {y} }}\n\t}}\n" for y in range(1946, 1963)) + "}\n")

for k, a, u in (("muh", "Muhalefet", "Dörtlü Takrir'in çevresi"), ("muh2", "Muhalefet", "Millî Kalkınma Partisi ve Dörtlü Takrir'in çevresi"), ("solyasal", "Sosyalistler", "Türkiye Sosyalist Partisi ve Türkiye Sosyalist Emekçi ve Köylü Partisi"),
                ("tsekp", "TSEKP", "Türkiye Sosyalist Emekçi ve Köylü Partisi"), ("ap", "Adalet Partisi", "Adalet Partisi")): loc("T45_" + k, a); loc("T45_" + k + "_uzun", u)

CUNTA60 = _b("t45_darbe60") + "date > 1960.9.29\n"
# ad: (görünen ad, kurucusu, açık kalma şartı, ana parti değilken gücü)
PARTI = {
    "mkp": ("Millî Kalkınma Partisi", "Nuri Demirağ", yada("date < 1958.6.1\n", _b("t45_yol_demirag")), "küçük"),
    "dp": ("Demokrat Parti", "Celâl Bayar, Adnan Menderes, Fuat Köprülü, Refik Koraltan", _nb("t45_dp_yasak") + degil(CUNTA60), "büyük"),
    "dg": ("Doğan Güneş Partisi", "Celâl Bayar, Adnan Menderes, Fuat Köprülü, Refik Koraltan", _nb("t45_dp_yasak") + degil(CUNTA60), "büyük"),
    "tsp": ("Türkiye Sosyalist Partisi", "Esat Adil Müstecaplıoğlu", "", "küçük"),
    "tsekp": ("Türkiye Sosyalist Emekçi ve Köylü Partisi", "Dr. Şefik Hüsnü Değmer", "", "küçük"),
    "tkp": ("Türkiye Komünist Partisi", "", "", "küçük"),
    "mp": ("Millet Partisi", "Hikmet Bayur, Kenan Öner, Osman Bölükbaşı. Fahrî başkan: Fevzi Çakmak", "", "küçük"),
    "bd": ("Büyük Doğu Cemiyeti", "Necip Fazıl Kısakürek", "", "küçük"),
    "koylu": ("Türkiye Köylü Partisi", "Remzi Oğuz Arık", degil(_b("t45_pt_cmp") + "date > 1958.10.16\n"), "küçük"),
    "cmp": ("Cumhuriyetçi Millet Partisi", "Osman Bölükbaşı ve arkadaşları", degil(_b("t45_pt_koylu") + "date > 1958.10.16\n"), "küçük"),
    "vatan": ("Vatan Partisi", "Dr. Hikmet Kıvılcımlı", "", "küçük"),
    "hp": ("Hürriyet Partisi", "Fevzi Lütfi Karaosmanoğlu ve arkadaşları", "date < 1958.11.24\n", "küçük"),
    "ap": ("Adalet Partisi", "Ragıp Gümüşpala", "", "büyük"),
    "ytp": ("Yeni Türkiye Partisi", "Ekrem Alican", "", "orta"),
    "sark": ("Şark Cephesi Cemiyeti", "", "", "küçük"), "hanedan": ("Taçlı Meclis Cemiyeti", "", "", "küçük"), "nobet": ("Mareşal'in Nöbeti", "", "", "küçük"),
}
GUC = {"küçük": "küçük", "orta": "orta boy", "büyük": "büyük"}
ACIK_REJIM = "NOT = { has_government = communism }\nNOT = { has_government = fascism }\n"
def destek(i): return f"Destek: §Y[?TUR.party_popularity@{i}|%0]§!"
for k, v in PARTI.items(): loc(f"t45_kur_{k}_tt", f"§Y{v[0]}§! kuruldu. Kararlar ekranındaki §YPartiler§! bölümünde görünür.")
def satir(k, ad, kurucu, ac, guc):
    """Siyaset ekranındaki adı taşıyan partinin desteği oradaki sayıdır; ötekilere yalnız kabaca güç yazılır."""
    i = gor.get(k); bas = f"\\n\\n§Y{ad}§! ([?TUR.t45_py_{k}|0])" + (f"\\n{'Kurucuları' if ',' in kurucu else 'Kurucusu'}: {kurucu}" if kurucu else "") + "\\n"
    ac = _b(f"t45_pt_{k}") + ac + ("" if i == "communism" else ACIK_REJIM); d = []
    if i: d = [(ac + _b(f"t45_pa_{k}") + f"has_government = {i}\n" + _nb("t45_cunta"), bas + f"§Gİktidarda.§! {destek(i)}"), (ac + _b(f"t45_pa_{k}"), bas + f"{'Yönetim askerde.' if i == 'neutrality' else 'Muhalefette.'} {destek(i)}")]
    return metin("Pt" + k, *d, (ac, bas + f"Muhalefette. Gücü: §Y{GUC[guc]}§!"))

_C = _nb("t45_pa_sark") + _nb("t45_pa_hanedan") + _nb("t45_pa_nobet") + ACIK_REJIM; _B = "\\n\\n§YCumhuriyet Halk Partisi§! (1923)\\nKurucusu: Mustafa Kemal Atatürk\\n"
CHP = metin("Ptchp", (_C + _b("t45_cunta"), _B + "Yönetim askerde. " + destek("neutrality")), (_C + "has_government = neutrality\n", _B + "§Gİktidarda.§! " + destek("neutrality")), (_C, _B + "Muhalefette. " + destek("neutrality")))
CKMP = metin("Ptckmp", (_b("t45_pt_koylu") + _b("t45_pt_cmp") + ACIK_REJIM + "date > 1958.10.16\n", "\\n\\n§YCumhuriyetçi Köylü Millet Partisi§! (1958)\\nCumhuriyetçi Millet Partisi ile Türkiye Köylü Partisi birleşti.\\nMuhalefette. Gücü: §Yküçük§!"))
kategori("t45_partiler", "Partiler", "Memlekette bugün açık olan partiler." + CHP + "".join(satir(k, *v) for k, v in PARTI.items()) + CKMP, ikon="t45_sandik", oncelik=187, gorunur=_nb("t45_birlikte").strip())

from icerik.mkp import yola_karari
yola_karari()

# 1961 şubatında kurulanlar. Demokrat Parti'nin yerini, seçmeni de alarak, Adalet Partisi tutar.
S_M.append("if = {\n\tlimit = {\n" + gir(_b("t45_darbe60") + _nb("t45_pt_ap") + "date > 1961.2.13\n", 2) + "\n\t}\n" + gir(parti("democratic", "ap") + "set_country_flag = t45_pt_ytp\nset_variable = { t45_py_ytp = 1961 }\n") + "\n}")
