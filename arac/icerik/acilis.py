"""Karar ekranının açılış düzeni: oyun az sayıda kararla başlar, ötekiler derdi başlayınca, mevsimi gelince ya da göstergesi yükselince görünür.

Kararların etkisine, bedeline ve şartına dokunmaz; yalnız ne zaman göründüklerini belirler. dsl.bitir() içinde, dosyalar yazılmadan hemen önce çalışır.
Ana oyunun döneme uymayan kararları Türkiye'ye kapanır; savaş ve bunalım kararları kalır, adları Türkçeleşir."""
import os, re
import dsl, kaynak
from dsl import gir, loc, yaz, bayrak, karar, KARAR
from icerik.temel import _nb

def t(g): return f"date > {g}\n"
def ay(*ar): return "OR = {\n" + "".join("\tAND = {\n" + f"\t\tcheck_variable = {{ var = t45_ay value = {a} compare = greater_than_or_equals }}\n\t\tcheck_variable = {{ var = t45_ay value = {b} compare = less_than_or_equals }}\n" + "\t}\n" for a, b in ar) + "}\n"
def ust(v, n): return f"check_variable = {{ var = {v} value = {n} compare = greater_than_or_equals }}\n"
def alt(v, n): return f"check_variable = {{ var = {v} value = {n} compare = less_than }}\n"

# ---------------------------------------------------------------- Kategoriler
# Dert, memleketin gündemine girdiği gün açılır. Yedisi birden açılınca hiçbiri dert gibi durmuyordu.
KAT = {
    "t45_duzen": t("1945.12.1"), "t45_kuzey": t("1946.10.20"), "t45_dr_hurriyet": t("1945.11.1"), "t45_dr_azinlik": t("1946.3.1"),
    "t45_dr_doviz": "OR = {\n\thas_country_flag = t45_bg_eylul\n\tdate > 1947.1.1\n}\n", "t45_dr_kisla": t("1946.8.1"), "t45_dr_dogu": t("1947.1.1"), "t45_koltuk": "always = no\n",   # atama Bakanlar Kurulu penceresinde
}
BOSKEN_GIZLI = "t45_koltuk t45_defter t45_dosya t45_kr_toprak t45_kr_kasa t45_kr_soz t45_kultur t45_ic t45_ilk t45_duzen".split()
KAPI = {}   # karar: ek görünürlük
def kapi(k, *ko): KAPI[k] = KAPI.get(k, "") + "".join(ko)

# ---------------------------------------------------------------- Dertler: önce sebepler, sonra büyük çözümler. Kolay Yol, ancak dert bastırınca akla gelir.
COZUM = {"moskova": "1945.8.1", "ekmek": "1945.12.1", "doviz": "1946.9.7", "hurriyet": "1946.1.1", "kisla": "1946.8.1", "dogu": "1947.6.1", "azinlik": "1946.9.1"}
CZ = {"moskova": "atlantik komsu kirpi", "ekmek": "toprak traktor kooperatif", "doviz": "plan pazar ortak", "hurriyet": "kanun sandik yerel", "kisla": "maas sivil kucuk", "dogu": "esit kalkinma dil", "azinlik": "yurttas iade ada"}
def _biri(*f): return "OR = {\n" + "".join(f"\thas_country_flag = {x}\n" for x in f) + "}\n"
SEBEP = {"ekmek": _biri("t45_silo", "t45_toprak_tuttu", "t45_toprak_ciddi"), "doviz": _biri("t45_ihracat", "t45_d_plan", "t45_d_seker"), "dogu": _biri("t45_mufettis_kalkti", "t45_surgun_donus", "t45_dogu_hastane"), "azinlik": _biri("t45_varlik_hesabi", "t45_vakif_iade"), "sehir": _biri("t45_sh_boru", "t45_sh_dolmus", "t45_sh_muhur")}   # bir sebep kalkmadan büyük çözüm konuşulmaz
COZUM["sehir"] = "1949.1.1"; CZ["sehir"] = "arsa sigorta kasaba"
for d, ks in CZ.items():
    for k in ks.split(): kapi("t45_cz_" + k, t(COZUM[d]), SEBEP.get(d, ""))
for k, d, v in (("fiyat", "ekmek", "t45_hard"), ("para", "doviz", "t45_borc"), ("pasa", "kisla", "t45_subay"), ("dogu", "dogu", "t45_dogu"), ("miting", "azinlik", "t45_azinlik"), ("tapu", "sehir", "t45_sehir")): kapi(f"t45_ky_{k}x", t(COZUM[d]), ust(v, 40))
kapi("t45_sb_kibris", t("1948.1.1")); kapi("t45_sb_atolye", t("1947.1.1")); kapi("t45_sb_dil", t("1948.1.1")); kapi("t45_sb_vakif", t("1946.9.1"))
kapi("t45_sh_ezan", t("1946.4.1"))   # dörtlerin partide kalıp kalmayacağını jandarma ile yol vergisi belirler; ikisi bu yüzden ilk günden açık

# ---------------------------------------------------------------- Düzen ve Yer
kapi("t45_dz_seker", t("1946.3.1")); kapi("t45_dz_arsiv", t("1946.6.1"))
kapi("t45_dz_borc_al", t("1946.9.7"), alt("t45_borc", 78), ust("t45_west", 30)); kapi("t45_dz_borc_ode", ust("t45_borc", 15)); kapi("t45_dz_kemer", ust("t45_borc", 40))

# ---------------------------------------------------------------- Kuzey: çatlak büyümeden mevsimlik iş, büyüyünce hepsi açık
for k, a in (("radyo", (1, 3)), ("enstitu", (4, 6)), ("gecit", (7, 9)), ("dikis", (10, 12))): kapi("t45_k_" + k, "OR = {\n" + gir(ust("t45_catlak", 30) + ay(a)) + "\n}\n")

# ---------------------------------------------------------------- Ankara: her işin mevsimi var
kapi("t45_i_bugday", ust("t45_hard", 45)); kapi("t45_i_komur", ay((11, 12), (1, 2))); kapi("t45_i_af", t("1945.12.5"), ay((1, 4)))
kapi("t45_i_sikiyonetim", ay((11, 12))); kapi("t45_i_altin", t("1946.1.1"), ay((3, 5)), ust("t45_hard", 40)); kapi("t45_i_dis_gucler", t("1946.3.1"), ay((6, 8)), ust("t45_hard", 45))
kapi("t45_i_takas", t("1946.1.1"), ay((9, 11))); kapi("t45_i_jest_moskova", t("1945.9.1"), ust("t45_soviet", 40)); kapi("t45_i_jest_vasington", t("1946.9.1"), alt("t45_west", 60)); kapi("t45_i_subay_lojman", t("1946.5.1"), ay((6, 9)), ust("t45_subay", 20))

# ---------------------------------------------------------------- Kültür ve komşular: takvimin getirdiği
for k, a in (("roman_yarismasi", (1, 3)), ("sergi", (9, 11)), ("plak", (6, 7)), ("gures", (4, 6)), ("besiktas_hurkus", (3, 5)), ("dogan_kardes", (10, 12))): kapi("t45_c_" + k, t("1945.7.1"), ay(a))
for k, a in (("moskova_elci", (1, 3)), ("londra_elci", (4, 6)), ("vasington", (9, 11)), ("batitrakya", (7, 9)), ("sofya", (10, 12)), ("bagdat", (4, 8)), ("balkan_kurmay", (5, 9))): kapi("t45_n_" + k, t("1945.8.1"), ay(a))

# ---------------------------------------------------------------- Millî kurumlar: dokuz müdürlük aynı gün boşalmaz. Her kurumun sırası on sekiz ayda bir gelir, masada dört ay kalır.
SIRA = "tmo ziraat demir hifzi sumer merkez eti halkev dil".split()
for i, k in enumerate(SIRA):
    b = 3 + 2 * i; y, a = 1945 + (5 + b) // 12, (5 + b) % 12 + 1; b %= 18; s = b + 3
    ko = ust("t45_donem", b) + f"check_variable = {{ var = t45_donem value = {s} compare = less_than_or_equals }}\n"
    if s > 17: ko = "OR = {\n" + gir(ust("t45_donem", b) + f"check_variable = {{ var = t45_donem value = {s - 18} compare = less_than_or_equals }}\n") + "\n}\n"
    for e in ("ehil", "arpa", "hamle"): kapi(f"t45_kr_{k}_{e}", t(f"{y}.{a}.1"), ko)
    kapi(f"t45_kr_{k}_hamle", ust(f"t45_kr_{k}", 50)); kapi(f"t45_kr_{k}_arpa", ust(f"t45_kr_{k}", 20))

# ---------------------------------------------------------------- Dosyalar ve defter: uzun süre açık kalabilenler sırayla masaya gelir, üç ay durur
def _sirala():
    i = 0
    for kat in ("t45_defter", "t45_dosya"):
        for m in KARAR[kat]:
            k = m.split(" =", 1)[0].strip(); g = [list(map(int, x.split("."))) for x in re.findall(r"date [<>] ([\d.]+)", m.split("complete_effect")[0])]
            if len(g) > 1 and abs((g[1][0] - g[0][0]) * 12 + g[1][1] - g[0][1]) < 14: continue   # kısa ömürlü olan hep görünür
            kapi(k, f"check_variable = {{ var = t45_cep value = {i % 5} compare = equals }}\n"); i += 1

# ---------------------------------------------------------------- Anlatıcı: dört düğme yerine bir düğme
karar("t45_anlatici", "t45_a_degistir", "Anlatıcıyı değiştir", "Olayların altındaki notu başka bir ses yazsın. Seçenekler beş gün masada durur. Oyunun gidişini etkilemez.", 0, "set_country_flag = { flag = t45_anlatici_masada days = 5 value = 1 }\n", _nb("t45_anlatici_masada"), ai=0)
for k in "tarihci kemalist muhafazakar turkcu sol".split(): kapi("t45_a_" + k, "has_country_flag = t45_anlatici_masada\n")

# ---------------------------------------------------------------- Takvim değişkenleri: ay (1-12), kurum dönemi (0-17), dosya sırası (0-4)
yaz("common/scripted_effects/t45_acilis.txt", """# Karar ekranının takvimi. Oyun haziranda başlar.
t45_acilis_kur = {
	set_variable = { t45_ay = 6 }
	set_variable = { t45_donem = 0 }
	set_variable = { t45_cep = 0 }
	set_variable = { t45_cep_ay = 0 }
}
t45_acilis_ay = {
	add_to_variable = { t45_ay = 1 }
	if = {
		limit = { check_variable = { t45_ay > 12 } }
		set_variable = { t45_ay = 1 }
	}
	add_to_variable = { t45_donem = 1 }
	if = {
		limit = { check_variable = { t45_donem > 17 } }
		set_variable = { t45_donem = 0 }
	}
	add_to_variable = { t45_cep_ay = 1 }
	if = {
		limit = { check_variable = { t45_cep_ay > 2 } }
		set_variable = { t45_cep_ay = 0 }
		add_to_variable = { t45_cep = 1 }
	}
	if = {
		limit = { check_variable = { t45_cep > 4 } }
		set_variable = { t45_cep = 0 }
	}
}
""")

# ---------------------------------------------------------------- İpuçlarında ham ad kalmasın: bayrakların okunur adı
AD = {
    "t45_d_hakim": "Hâkimin Koltuğu tamamlandı", "t45_d_plan": "Plan Dairesi kuruldu", "t45_d_universite": "Kürsüye Dokunma tamamlandı", "t45_dil_serbest": "Türküye İzin verildi", "t45_dogu_hastane": "Üç Gün Uzaktaki Hastane açıldı",
    "t45_ihracat": "“Türkiye’de Yapılmıştır” etiketi basıldı", "t45_jandarma_cekildi": "Jandarma köyden çekildi", "t45_kibris_formul": "Adada İki Dil kabul edildi", "t45_mufettis_kalkti": "Müfettişlik kaldırıldı", "t45_surgun_donus": "Sürgünler döndü",
    "t45_toprak_tuttu": "Dağıtılan toprak tuttu (öküz, tohum, kredi)", "t45_vakif_iade": "Çatı İzni verildi", "t45_varlik_hesabi": "1942'nin hesabı verildi", "t45_bitti_moskova": "Moskova derdi bitti", "t45_cunta": "Ülkeyi kışla yönetiyor",
    "t45_agabey": "Komşularla ağabey gibi konuşuldu", "t45_hatay_gerginligi": "Hatay gerginliği sürüyor", "t45_taht_yok": "Taht kapısı kapandı", "t45_truman_ret": "Truman yardımı reddedildi", "t45_f_savas": "Savaş yeni başladı",
}
for s, a in (("bas", "Başbakanlığa"), ("dis", "Dışişleri'ne"), ("ic", "İçişleri'ne"), ("egitim", "Millî Eğitim'e"), ("tarim", "Tarım ve Plan'a"), ("kurmay", "Genelkurmay'a")): AD[f"t45_kl_bekle_{s}"] = f"{a} son 180 günde atama yapıldı"
DEG = {"t45_acik": ("Masada açık dosya sayısı", 0), "t45_west": ("Batı'nın Güveni", 0)} | {f"t45_kr_{k}": (a, 0) for k, a in zip(SIRA, ("Toprak Mahsulleri Ofisi", "Ziraat Bankası", "Devlet Demiryolları", "Hıfzıssıhha", "Sümerbank", "Merkez Bankası", "Etibank", "Halkevleri", "Dil ve Tarih Kurumları"))}
def _bolum(m, ad):
    i = m.find(f"\n\t{ad} = {{")
    if i < 0: return None
    j = i + len(f"\n\t{ad} = {{"); d = 1; k = j
    while d: d += {"{": 1, "}": -1}.get(m[k], 0); k += 1
    return j, k - 1
def okunur(m):
    """available içindeki çıplak değişken koşullarına açıklama koyar."""
    b = _bolum(m, "available")
    if not b: return m
    def c(x):
        if "tooltip" in m[m.rfind("\n", 0, b[0] + x.start()):b[0] + x.start()]: return x[0]
        v, n, k = x[1], x[2], x[3]; a = DEG[v][0]
        return f"custom_trigger_tooltip = {{ tooltip = {loc(f'{v}_{k[:4]}{n}_ipucu', f'{a}: ' + ('en az' if k.startswith('greater') else 'şundan az:') + f' §Y{n}§!')} {x[0]} }}"
    return m[:b[0]] + re.sub(r"check_variable = \{ var = (\w+) value = (\d+) compare = (\w+) \}", c, m[b[0]:b[1]]) + m[b[1]:]

# ---------------------------------------------------------------- Ana oyunun kararları
# Açık kalanlar: savaş tedbirleri, bunalım, terhis, uydu siyaseti. Gerisi ya 1936'nın işi ya da bizim dertlerimizin yabancı bir kopyası.
KAPALI = set("""propaganda_efforts MTG_naval_treaties operations foreign_support prestigious_projects CHI_occupation_actions foreign_politics political_actions fascism_on_the_rise democratic_on_the_rise communism_on_the_rise
economy_decisions prospect_for_resources special_projects nato_decisions""".split())
def ana_oyun():
    """Kategori dosyaları oyundan üretilir, depoya konmaz (.gitignore)."""
    D = kaynak.K + "/common/decisions/categories/"
    for f in ("00_decision_categories.txt", "00_formable_categories.txt", "TUR_decision_categories.txt"):
        if not os.path.exists(D + f): print(f"UYARI: oyun klasörü yok, {f} yenilenmedi; ana oyunun kararları açık kalır"); continue
        m = kaynak.oku(D + f).lstrip("\ufeff"); cik, d, i = [], 0, 0
        for s in m.split("\n"):
            q = re.match(r"\s*(\w+)\s*=\s*\{", s) if d == 0 else None
            if q: cik.append([q[1], []])
            elif not cik: cik.append([None, []])
            cik[-1][1].append(s); d += re.sub(r"#.*", "", s).count("{") - re.sub(r"#.*", "", s).count("}")
        assert d == 0, f
        for ad, L in cik:
            if ad is None or (f.startswith("00_dec") and ad not in KAPALI): continue
            g = "\n".join(L); y = re.sub(r"(\n\s*allowed\s*=\s*\{)", r"\1 NOT = { original_tag = TUR }", g, count=1)
            if y == g: y = re.sub(r"(=\s*\{)", r"\1\n\tallowed = { NOT = { original_tag = TUR } }", g, count=1)
            L[:] = y.split("\n"); i += 1
        assert i >= (len(KAPALI) if f.startswith("00_dec") else 8), f
        yaz("common/decisions/categories/" + f, "\n".join(s for _, L in cik for s in L))

EKRAN = {
    "KUR_neutrality": "Mahabad Cumhuriyeti", "KUR_neutrality_DEF": "Mahabad Cumhuriyeti", "KUR_neutrality_ADJ": "Mahabad",
    "AZR_communism": "Azerbaycan Millî Hükûmeti (Tebriz)", "AZR_communism_DEF": "Tebriz'deki Azerbaycan Millî Hükûmeti", "AZR_communism_ADJ": "Tebriz",
    "CATEGORY_COLLAPSE_DESC": "Kapatmak için §Gtıkla§!", "CATEGORY_EXPAND_DESC": "Açmak için §Gtıkla§!",
    "DECISION_KEEP_NOTIFIED": "§HHaber ver§!\\n\\nBu karar alınabilir olunca haber §Rgelmesin§! diye §Gtıkla§!.\\n", "DECISION_NOT_KEEP_NOTIFIED": "§HHaber ver§!\\n\\nBu karar alınabilir olunca haber §Ggelsin§! diye §Gtıkla§!.\\n",
    "TAKE_DECISION_HEADER": "§HKararı al§!\\n\\n", "DECISION_COST_DESC": "Bedeli: £pol_power $VAL|H0$ siyasi güç", "DECISION_COST_NOT_ENOUGH": "Bedeli: £pol_power $VAL|HR0$ siyasi güç", "ON_MAP_DECISION_NAME_DEFAULT": "Haritadaki kararları göster.",
    "CLICK_TO_TOGGLE_ALL_CATEGORY_DECISION_TRACKING": "Bu başlıktaki bütün kararların haberini açıp kapatmak için §Gtıkla§!.", "POPUP_NEWS": "Haber penceresi", "POPUP_EVENTS": "Olay penceresi", "POPUP_MINOR_EVENTS": "Küçük olaylar",
    "NEWS_POPUP_CHECKBOX_TOOLTIP": "Haber pencerelerini açıp kapatmak için §Gtıkla§!.", "EVENT_POPUP_CHECKBOX_TOOLTIP": "Olay pencerelerini açıp kapatmak için §Gtıkla§!.", "MINOR_EVENT_POPUP_CHECKBOX_TOOLTIP": "Küçük olayların pencerelerini açıp kapatmak için §Gtıkla§!.",
    "TOPBAR_DECISIONVIEW": "Kararlar", "TOPBAR_DECISIONVIEW_DESC": "Memleketin işleri burada. Karar al, olayları takip et.\\n", "TOPBAR_DECISIONS_TIMEOUT_DESC": "§YSüresi dolan işler§! ($AMOUNT|R$)\\n$LIST$\\n", "TOPBAR_DECISIONS_CAN_TAKE_DESC": "§YAlabileceğin kararlar§! ($AMOUNT|G$)\\n$LIST$\\n",
    "TOPBAR_TIMEOUT_ITEM_LOC": "$NAME$ ($DAYS|R0$ gün kaldı)", "TOPBAR_DECISIONS_DESC": "Şu an alınabilen kararların haberini kapatmak için §Gsağ tıkla§!.",
    "war_measures": "Savaş Tedbirleri", "women_in_the_workforce": "Fabrikada Kadınlar", "women_in_the_workforce_desc": "Erkekler cepheye gidince tezgâhın başına binlerce kadın geçer.", "war_bonds": "Savaş Tahvili", "war_bonds_desc": "Savaş ekonomisine kaynak lazım. Halktan borç istenir.",
    "emergency_factory_conversion_defensive": "Fabrikayı Silaha Çevir", "emergency_factory_conversion_defensive_desc": "Cephede mal yok. Sivil fabrikaların bir kısmı silaha dönsün.", "emergency_factory_conversion_offensive": "Fabrikayı Silaha Çevir", "emergency_factory_conversion_offensive_desc": "Ordu ilerliyor, ikmal yetişmiyor. Daha çok fabrika silah yapsın.",
    "desperate_defense": "Son Siper", "desperate_defense_desc": "Geri çekilecek yer kalmadı. Asker siperini kazıp duracak.",
    "crisis": "Bunalım", "crisis_in_progress": "Bunalım sürüyor", "crisis_solution_in_progress": "Bunalımı çözmeye zaten uğraşılıyor", "draft_dodging": "Asker Kaçakları", "draft_dodging_2": "Çoğalan Asker Kaçakları", "draft_dodging_3": "Her Köyde Asker Kaçağı", "strikes_1": "Grevler", "strikes_2": "Yayılan Grevler", "strikes_3": "Genel Grev",
    "strikes_mission": "Grevleri Çöz", "mutiny_mission": "Kışlada Düzeni Sağla", "mutiny_1": "İsyan Eden Birlikler", "mutiny_2": "Yayılan İsyan", "mutiny_3": "Ordu Dinlemiyor", "draft_dodging_mission": "Asker Kaçağı Meselesini Çöz", "draft_dodging_mission_desc": "Çabuk çözülmezse kaçak çoğalır, devletin sözü azalır.",
    "demobilization": "Terhis", "demobilization_desc": "Savaş uzakta. Halk savaş kanunlarına katlanmak istemiyor, kanunları gözden geçir.", "demobilization_economic": "Ekonomiyi Barışa Çevir", "demobilization_economic_desc": "Savaş uzakta. Halk savaş ekonomisinin yokluğuna katlanmak istemiyor, ekonomi kanununu değiştir.",
    "demobilization_manpower": "Askerliği Hafiflet", "demob_economic_mission": "Ekonomiyi Barışa Çevir", "demob_manpower_mission": "Askerliği Hafiflet",
}

def _ekle(m, ko):
    """Kararın visible bölümüne koşul ekler, bölüm yoksa açar."""
    b = _bolum(m, "visible")
    if b: return m[:b[0]] + "\n" + gir(ko, 2) + m[b[0]:]
    i = m.index("\n\tcomplete_effect = {"); return m[:i] + "\n\tvisible = {\n" + gir(ko, 2) + "\n\t}" + m[i:]
def uygula():
    _sirala(); kalan = set(KAPI)
    for kat, L in KARAR.items():
        for i, m in enumerate(L):
            k = m.split(" =", 1)[0].strip()
            if k in KAPI: m = _ekle(m, KAPI[k]); kalan.discard(k)
            L[i] = okunur(m)
    assert not kalan, f"böyle karar yok: {sorted(kalan)}"
    y = "common/decisions/categories/t45_kategoriler.txt"; m = dsl.DOSYA[y]
    for k, ko in KAT.items():
        yeni = re.sub(rf"(^{k} = \{{\n(?:.*\n)*?\tvisible = \{{ )", lambda x: x[1] + ko.strip() + " ", m, count=1, flags=re.M); assert yeni != m, k; m = yeni
    for k in BOSKEN_GIZLI: yeni = re.sub(rf"(^{k} = \{{\n(?:.*\n)*?\tvisible_when_empty = )yes", r"\1no", m, count=1, flags=re.M); assert yeni != m, k; m = yeni
    dsl.DOSYA[y] = m
    y = "common/scripted_effects/t45_surec.txt"; m = dsl.DOSYA[y]
    for a, b in (("t45_surec_ay = {\n", "\tt45_acilis_ay = yes\n"), ("t45_surec_kur = {\n", "\tt45_acilis_kur = yes\n")): assert m.count(a) == 1, a; m = m.replace(a, a + b)
    dsl.DOSYA[y] = m
    for k, a in AD.items(): loc(k, a)
    ana_oyun()
    yaz("localisation/english/replace/t45_ekran_l_english.yml", "\ufeffl_english:\n" + "\n".join(f' {k}: "{v}"' for k, v in EKRAN.items()))
