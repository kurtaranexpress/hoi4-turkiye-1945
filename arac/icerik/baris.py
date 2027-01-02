"""Savaştan Barışa: 1945-50'nin iktisadî ağırlık merkezi. Hazine, geçim, fabrika ve döviz tek kartta; seferberlik ve terhis ortasında.

Yeni gösterge yok: hesap (baris_hesap.py) her ay durumdan kurulur, sonucu t45_hard, t45_borc ve inşaat hızına yazar.
Öteki işlerin çağıracağı etkiler: t45_terhis_kademe (ordu bir basamak iner), t45_celp_kademe (bir basamak çıkar), t45_baris_hesap (kartı tazeler).
Kimlikler 8000-8199. Kaynaklar: FRUS 1947 V, belge 185, 291, 295; TBMM 18 Aralık 1945, 23 Ocak 1946, 18 Aralık 1946, 2 Haziran 1947, 29 Aralık 1947;
Akman ve Solak Akman 2011 (dergipark 701312); Bakar 2013 (158426); Evsile 2019 (1518252). Adsız kişiler ve sahneler kurgudur."""
import dsl
from dsl import *
from icerik import masa
from icerik.baris_hesap import *
from icerik.temel import _TEK
from icerik.olaylar import O
from icerik.dert import metin, dokum, T, OL
from icerik.duzen import KASA_KARAR
from icerik.surec import S_M
R = lambda a: "GFX_t45_olay_" + a
K_ = " (Sahne kurgudur.)"
ger = lambda m: {"n": "Gerçek olan: " + m}
def ip(k, m): return f"custom_effect_tooltip = {loc('t45_bg_' + k + '_tt', m)}\n"
def gizli(e): return f"hidden_effect = {{\n{gir(e)}\n}}\n"
TAZE = gizli("t45_baris_hesap = yes\n")
def sil(f): return f"clr_country_flag = {f}\n"
def suren(f, gun): return f"set_country_flag = {{ flag = {f} days = {gun} value = 1 }}\n"
BT, GC, AC = "t45_bitti_baris", "t45_baris_gec", "t45_baris_acik"
SUR = b_(AC) + nb_(BT) + nb_(GC)
HER = "NOT = { has_war = yes }\n"
loc("t45_bg_fabrika", "Fabrikaya öncelik"); loc("t45_bg_altin_tt", "Hazine'nin gelirine bir yıllığına §G60 milyon§!")

# ---------------------------------------------------------------- Betik etkileri
SAKIN = "OR = {\n\thas_country_flag = t45_talep_kapandi\n\thas_country_flag = t45_sovyet_anlasma\n\thas_country_flag = t45_mm_sukunet\n\tis_in_faction_with = USA\n}\n"
def sovg(n): return f"add_to_variable = {{ var = t45_soviet value = {n} }}\nclamp_variable = {{ var = t45_soviet min = 0 max = 100 }}\n"
def hardg(n): return f"add_to_variable = {{ var = t45_hard value = {n} }}\nclamp_variable = {{ var = t45_hard min = 0 max = 100 }}\n"
YAZ_AY = "check_variable = { var = t45_ay value = 5 compare = greater_than_or_equals }\ncheck_variable = { var = t45_ay value = 8 compare = less_than_or_equals }\n"
INIS = ("remove_ideas = %s\nadd_ideas = %s\n" + suren("t45_bg_issiz", 240) + suren("t45_bg_kura", 365) + "set_country_flag = t45_bg_terhis_oldu\n" + ise(YAZ_AY, hardg(-2))
        + ise("NOT = {\n" + gir(SAKIN) + "\n}\n", ise(var_ust("t45_soviet", 60), sovg(4), ise(var_ust("t45_soviet", 35), sovg(2))) + ise(b_("t45_gz_zayif"), sovg(1)) + ise(b_("t45_gz_hazir"), sovg(-1))))
yaz("common/scripted_effects/t45_baris.txt", "# Savaştan barışa: icerik/baris.py ve baris_hesap.py üretir\n"
    + "t45_baris_hesap = {\n" + gir(HESAP) + "\n}\n"
    + "# Ordu bir basamak iner: silah altında, yarım terhis, barış kadrosu\nt45_terhis_kademe = {\n" + gir(
        ip("kademe", "Ordu bir basamak küçülür: gideri düşer, tarlaya ve atölyeye el döner. Dönenlere ilk aylarda iş gerekir. Sovyet Baskısı 35'in altındaysa kuzey ses çıkarmaz; yüksekse bunu zayıflık sayar. Son kuranın üstünden bir yıl geçmediyse (1946 güzünden önce de) yalnız uzun izin verilir: gider bir yıllığına 50 milyon düşer.")
        + gizli(ise(TAM, INIS % ("t45_silah_altinda", "t45_yarim_terhis"), ise(YARIM, ise("OR = {\n\thas_country_flag = t45_bg_kura\n\tdate < 1946.9.1\n}\n", suren("t45_bg_izin", 365) + hardg(-1), INIS % ("t45_yarim_terhis", "t45_terhis")))) + "t45_gecim_yansit = yes\nt45_baris_hesap = yes\n")) + "\n}\n"
    + "# Kademesiz terhis: bütün kışla birden\nt45_terhis_tam = {\n" + gir(ip("tam", "Ordu doğrudan barış kadrosuna iner. Gider ve tarladaki eksik birden kapanır, dönenlerin hepsi aynı ay iş arar.") + gizli(fikir_sil("t45_silah_altinda") + INIS % ("t45_yarim_terhis", "t45_terhis") + "t45_gecim_yansit = yes\nt45_baris_hesap = yes\n")) + "\n}\n"
    + "t45_celp_kademe = {\n" + gir(ip("celp", "Ordu bir basamak büyür: gideri artar, tarladan ve atölyeden el eksilir, kuzey bunu görür.")
        + gizli(ise(YARIM, "remove_ideas = t45_yarim_terhis\nadd_ideas = t45_silah_altinda\nclr_country_flag = t45_bg_izin\n" + sovg(-3), ise(nru("t45_silah_altinda"), "if = { limit = { has_idea = t45_terhis } remove_ideas = t45_terhis }\nadd_ideas = t45_yarim_terhis\n" + sovg(-3))) + "t45_gecim_yansit = yes\nt45_baris_hesap = yes\n")) + "\n}\n"
    + "# İktisat kanunu birer basamak iner ya da çıkar\nt45_bg_kanun_in = {\n" + gir(ise(SAVAS, "add_ideas = partial_economic_mobilisation\n", ise(ru("partial_economic_mobilisation"), "add_ideas = low_economic_mobilisation\n", ise(GEVSEK_, "add_ideas = civilian_economy\n"))) + TAZE) + "\n}\n"
    + "t45_bg_kanun_cik = {\n" + gir(ise(SIVIL_, "add_ideas = low_economic_mobilisation\n", ise(GEVSEK_, "add_ideas = partial_economic_mobilisation\n", ise(ru("partial_economic_mobilisation"), "add_ideas = war_economy\n"))) + TAZE) + "\n}\n")
loc("t45_baris_dm", "Hazine ve Fabrika"); loc("t45_baris_dm_desc", "Hazine açığını tahville kapatınca fabrikaya gidecek tasarrufu kendine çeker. Fazla verdiğinde inşaat hızlanır.")
yaz("common/dynamic_modifiers/t45_dinamik.txt", 't45_baris_dm = {\n\tenable = { always = yes }\n\ticon = "GFX_idea_generic_foreign_capital"\n\tproduction_speed_buildings_factor = t45_bg_yapi\n}\n')
KADEME, KANUN_IN = "t45_terhis_kademe = yes\n", ip("kanun_in", "İktisat kanunu savaş düzeninden bir basamak uzaklaşır: §Gçarşı rahatlar§!, §Rfabrikadan sofraya pay ayrılır§!") + "t45_bg_kanun_in = yes\n"

# ---------------------------------------------------------------- Kart
ordu = metin("BgOrdu", (TAM, "seferber"), (YARIM, "yarısı terhis"), ("", "barış kadrosu"))
kanun = metin("BgKanun", (SAVAS, "§Rsavaş düzeni§!"), (ru("partial_economic_mobilisation"), "§Ygevşeyen savaş düzeni§!"), (GEVSEK_, "§Ybarışa dönen düzen§!"), ("", "§Gbarış düzeni§!"))
acik = metin("BgAcik", (var_ust(ACIK, 1), f"Açık: §R[?TUR.{ACIK}|0]§!"), ("", "Fazla: §G[?TUR.t45_bg_fazla|0]§!"))
yol = metin("BgYol", (var_alt(ACIK, -20), ", borca gidiyor"), (var_alt(ACIK, 1), ""), (MAT, ", kapanışı matbaayla: §Rher ay pahalılık§!"), (DIS, ", kapanışı dış borçla: §Rher ay borç§!"), ("", ", kapanışı tahville: §Rfabrikaya gidecek parayla§!"))
yapi = metin("BgYapi", (var_ust("t45_bg_yapi", 0.005), "inşaat hızı §G+[?TUR.t45_bg_yapi|%0]§!"), ("check_variable = { var = t45_bg_yapi value = -0.005 compare = less_than }\n", "inşaat hızı §R[?TUR.t45_bg_yapi|%0]§!"), ("", "Hazine inşaata dokunmuyor"))
hedef = metin("BgHedef", (b_(BT), "\\n\\n§GGeçiş tamamlandı. Kart artık memleketin gündelik hesabıdır.§!"), (b_(GC), "\\n\\n§YSavaş düzeni kendiliğinden eskidi. Kart artık memleketin gündelik hesabıdır.§!"),
              (SUR, "\\n\\n§YGeçişin bitmesi için:§! ordu seferber olmasın; karne kalksın; iktisat savaş düzeninden çıksın; açık 20 ya da altı; geçim sıkıntısı 35 ya da altı. Altı ay üst üste ([?TUR.t45_bg_sakin|0]/6)."))
KT = "t45_baris"
kategori(KT, "Hazine ve Geçim", "Aynı para üç yere gidiyor: kışlaya, fabrikaya, sofraya.\\n\\n§YYıllık hesap, milyon lira§!\\nGelir: §G[?TUR.t45_bg_gelir|0]§!\\n" + f"Ordu ({ordu}): §R[?TUR.t45_bg_ordu|0]§!\\nMemur, okul, yol, hastane: §R[?TUR.t45_bg_gunluk|0]§!\\nBorcun faizi: §R[?TUR.t45_bg_faiz|0]§!\\n{acik}{yol}"
         + f"\\n\\nİktisat: {kanun}\\nFabrika: {yapi}\\nGeçim Sıkıntısı: §Y[?TUR.t45_hard|0]§! / 100" + dokum("Bg", GEC) + "\\nDış Borç: §Y[?TUR.t45_borc|0]§! / 100" + dokum("Bd", DOV) + hedef, oncelik=184)

# ---------------------------------------------------------------- Aylık işleyiş
def ayda(k, e): S_M.append(ise(k, e).strip())
ayda(nb_("t45_bg_olcu") + "check_variable = { var = deployed_army_manpower_k value = 0 compare = greater_than }\n", "set_country_flag = t45_bg_olcu\n" + st("t45_bg_ayag", "deployed_army_manpower_k") + st("t45_bg_baca", "num_of_civilian_factories"))
S_M.append("t45_baris_hesap = yes")
for v, l in (("t45_hard", GEC), ("t45_borc", DOV)):
    for k, n, _ in l: (ayda(k, ek(v, n)) if k else S_M.append(ek(v, n).strip()))
    S_M.append(f"clamp_variable = {{ var = {v} min = 0 max = 100 }}")
OLDU = nru("t45_silah_altinda") + nru("t45_karneli_yillar") + "NOT = {\n" + gir(SAVAS) + "\n}\n" + var_alt(ACIK, 21) + var_alt("t45_hard", 36) + HER
ayda(SUR + OLDU, ek("t45_bg_sakin", 1)); ayda(SUR + "NOT = {\n\tAND = {\n" + gir(OLDU, 2) + "\n\t}\n}\n", st("t45_bg_sakin", 0))
ayda(SUR + var_ust("t45_bg_sakin", 6), bayrak(BT) + "country_event = { id = t45.8020 days = 4 }\n")
ayda(SUR + "date > 1950.9.1\n" + var_alt("t45_bg_sakin", 1), bayrak(GC) + "country_event = { id = t45.8021 days = 6 }\n")
masa.kaydet("baris", SUR + "OR = {\n" + gir(TAM + "t45_bg_kararda = yes\n") + "\n}\n")
yaz("common/scripted_triggers/t45_baris.txt", "# Açık büyük ve kapanışı hâlâ konuşuluyor\nt45_bg_kararda = {\n" + gir(var_ust(ACIK, 120)) + "\n}\n")

# ---------------------------------------------------------------- Kararlar
def kr(k, ad, acik_, bedel, etki, gor="", sart="", **q): karar(KT, "t45_bg_" + k, ad, acik_, bedel, etki, gor, sart, **q)
kr("terhis", "Bir Kura Daha Evine", "Listede doğum yılları var. Kâtip en yaşlı kuranın altını çizdi. Yazın dönen harmana yetişir, kışın dönen kahveye.", 35, KADEME, "OR = {\n\thas_idea = t45_silah_altinda\n\tAND = {\n\t\thas_idea = t45_yarim_terhis\n\t\tdate > 1946.9.1\n\t\tNOT = { has_country_flag = t45_bg_kura }\n\t}\n}\ndate > 1945.10.1\n", HER + "NOT = { " + kosul("sov", 70).strip() + " }\n" + f"custom_trigger_tooltip = {{\n\ttooltip = {loc('t45_bg_iki_tt', 'İkinci basamak için: kuzeyin talepleri kapanmış ya da Sovyet Baskısı §Y40§!\'ın altında')}\n\tOR = {{\n\t\thas_idea = t45_silah_altinda\n{gir(SAKIN + 'check_variable = { t45_soviet < 40 }', 2)}\n\t}}\n}}\n", tekrar=365, ai=2)
kr("celp", "Terhis Edileni Geri Çağır", "Aynı istasyon, aynı bando. Bu sefer trenin yönü başka.", 25, "t45_celp_kademe = yes\n" + ist(-0.03), nru("t45_silah_altinda") + "OR = {\n" + gir(var_ust("t45_soviet", 50)) + "\n\thas_war = yes\n}\n", tekrar=200, ai=0)
kr("gevset", "Savaş Düzenini Bir Basamak Gevşet", "1940'ta çıkan kanun hükümete fiyatı, kârı, iş saatini, malın yerini emretme yetkisi verdi. Yetkiler teker teker kutuya konacak. Kutuyu kimin saklayacağı da sorulsun.", 35, KANUN_IN, "NOT = {\n" + gir(SIVIL_) + "\n}\n" + b_(AC), HER, tekrar=240, ai=2)
kr("siki", "Fabrikaya Öncelik Ver", "Çimento, demir ve kömür önce şantiyeye. Vitrin bir yıl daha bekler.", 35, ip("kanun_cik", "İktisat kanunu bir basamak sıkılaşır: §Gfabrikaya pay artar§!, §Rçarşı sıkışır§!") + "t45_bg_kanun_cik = yes\n", "NOT = {\n" + gir(SAVAS) + "\n}\n", tekrar=240, ai=0)
BUYUK = var_ust(ACIK, 40) + nb_("t45_bg_usul")
def usul(n): return st("t45_bg_yol", n) + suren("t45_bg_usul", 180) + suren("t45_bg_usul_yeni", 45) + "t45_baris_hesap = yes\n"
U = {1: ip("yol1", "Açık tahville kapanır: pahalılık ve dış borç artmaz, §Rfabrikaya gidecek tasarruf Hazine'ye gider§!"), 2: ip("yol2", "Açık dışarıdan kapanır: fabrika ve çarşı rahat kalır, §Rdış borç her ay artar§!"), 3: ip("yol3", "Açık matbaada kapanır: kimseden para istenmez, §Rgeçim sıkıntısı her ay artar§!")}
def usulu(n): return U[n] + gizli(usul(n))
kr("tahvil", "Açığı Tahville Kapat", "Banka müdürü tahvili aldı, aynı hafta bir iplikhanenin kredi dosyasını beklemeye koydu. Para aynı paraydı.", 20, usulu(1), BUYUK + "NOT = { " + TAHVIL.strip() + " }\n", ai=1)
kr("dis", "Açığı Dışarıdan Kapat", "Londra, Vaşington, Zürih. Mektubun ilk satırı dostluktan, son satırı yüzdeden söz ediyor.", 20, usulu(2), BUYUK + "NOT = { " + DIS.strip() + " }\n", kosul("borc", 75, False), ai=0)
kr("matbaa", "Açığı Matbaaya Bırak", "Kimseden istenmez, kimseye sorulmaz. Yalnız etiketler değişir.", 5, usulu(3) + pp(15), BUYUK + "NOT = { " + MAT.strip() + " }\n", ai=0)
kr("tmv", "Toprak Mahsulleri Vergisini Kaldır", "Harman yerinde memur sayıyor, köylü de sayıyor. İki sayı üç yıldır tutmadı.", 30, sil("t45_bg_tmv") + TAZE + gecim(-2), b_("t45_bg_tmv") + "date > 1946.3.1\n", bir_kez=True, ai=3)
kr("kisinti", "Bütçede Bir Yıllık Kısıntı", "Yeni araba yok, yeni koltuk yok, yeni müdürlük yok. Müdürlük isteyen üç milletvekili koridorda bekliyor.", 30, ip("kemer", "Devletin gündelik gideri bir yıllığına §G40 milyon§! düşer") + gizli(suren("t45_bg_kemer", 365) + "t45_baris_hesap = yes\n") + ist(-0.01), var_ust(ACIK, 60), tekrar=540, ai=1)
for id_, ad, ac_, bedel, etki, sart, tek in KASA_KARAR: karar(KT, id_, ad, ac_, bedel, etki, "", sart, tekrar=tek, ai=1)

DUSER = "OR = {\n\thas_idea = t45_silah_altinda\n\thas_idea = t45_yarim_terhis\n}\n"
# ---------------------------------------------------------------- Olaylar. Her biri kartta duran bir sebepten doğar ve bir kere gelir.
def gel(no, kosul_, gun=3, ras=12, pay=100, acilis=False):
    ic = bayrak(f"t45_bg_o{no}") + f"country_event = {{ id = t45.{no} days = {gun} random_days = {ras} }}\n" + ("" if acilis else suren("t45_bg_ara", 75))
    if pay < 100: ic = f"random = {{\n\tchance = {pay}\n{gir(ic)}\n}}\n"
    ayda(nb_(f"t45_bg_o{no}") + ("" if acilis else nb_("t45_bg_ara")) + HER + kosul_, ic)

gel(8000, "date > 1945.8.20\ndate < 1947.1.1\n" + masa.yer("1945.11.1"), acilis=True)
O("t45.8000", "Üç Masa, Bir Para", "Maliye'den Başbakanlığa, hizmete özel:\\n\\nGelir [?TUR.t45_bg_gelir|0] milyon. Ordu [?TUR.t45_bg_ordu|0], öteki işler [?TUR.t45_bg_gunluk|0]. Aradaki fark bu yıl da bulunur, seneye nereden bulunacağı belli değildir.\\n\\nMillî Savunma kışın asker eksiltmek istemiyor. İktisat Bakanlığı bekleyen fabrikalar için çimento soruyor. Ticaret Bakanlığı şeker ile kumaşın ne zaman serbest kalacağını soruyor. Üçü de aynı paradan söz etmektedir. Barışın ilk yılında kimin sırası önce gelsin?", [
    ("Kışlanın. Kuzey susmadan kimse dönmez." + T, bayrak(AC) + sov(-3) + sd(0.02), 9),
    ("Sofranın. Savaş denetimleri gevşesin.", bayrak(AC) + KANUN_IN + gecim(-2), 5),
    ("Fabrikanın. Vitrin bir yıl daha beklesin.", bayrak(AC) + "add_tech_bonus = { name = t45_bg_fabrika bonus = 0.5 uses = 1 category = industry }\n" + gecim(2) + kurum(1), 4),
    ("Hazine'nin. Herkes biraz kıssın.", bayrak(AC) + ip("kemer", LOC["t45_bg_kemer_tt"]) + gizli(suren("t45_bg_kemer", 365) + "t45_baris_hesap = yes\n") + pp(-15), 5)], R("merkezbank"),
    ger("1939-49 arasında bütçe giderinin yüzde 46'sı millî savunmaya gitti; savaştan önceki pay yüzde 32 idi. Yazışma kurgudur."))

gel(8001, b_(AC) + b_("t45_bg_tmv") + "date > 1945.12.5\ndate < 1946.7.1\n")
O("t45.8001", "İntikal Bütçesi", "Meclis, bütçe görüşmesi. Bir milletvekili eski kelimeyi kullandı: bu bir intikal bütçesidir, savaştan barışa geçişin bütçesi.\\n\\nGeçişin ilk sınavı bir vergi. Toprak Mahsulleri Vergisi 1943'te, savaş için ve geçici diye kondu. Hazine'ye yılda seksen milyona yakın para getiriyor. Köyde ise memurun ölçeğini, mühürlü ambarı, harman yerinde bekletilen buğdayı hatırlatıyor. Encümen cevap bekliyor: geçici olanın günü geldi mi?", [
    ("Geldi. Yılbaşından geçerli, kalksın." + T, sil("t45_bg_tmv") + TAZE + gecim(-2) + ist(0.01), 10),
    ("Bir hasat daha alınsın.", gecim(1) + pp(15), 4),
    ("Kalksın; yerine kazançtan vergi hazırlansın.", sil("t45_bg_tmv") + gecim(-2) + pp(-35) + ip("kazanc", "Kazanç vergisi kanunu hazırlanır. Tahsilat bir buçuk yıl sonra başlar: yılda §G60 milyon§!") + gizli("country_event = { id = t45.8100 days = 540 }\n"), 3, kosul("kurum", 25)),
    ("Kalksın; masraf da onunla birlikte insin.", sil("t45_bg_tmv") + gecim(-1) + ip("kemer", LOC["t45_bg_kemer_tt"]) + gizli(suren("t45_bg_kemer", 365) + "t45_baris_hesap = yes\n") + ist(-0.01), 4)], R("meclis2"),
    ger("“İntikal bütçesi” sözü 18 Aralık 1945 görüşmesinde geçer. Vergi 23 Ocak 1946'da, oylamaya katılan 344 milletvekilinin oyuyla kalktı; toplam tahsilat 241 milyon liraydı. Gelir Vergisi 1949'da kabul edildi."))
OLAY.append(("t45.8100", "country_event = {\n\tid = t45.8100\n\thidden = yes\n\tis_triggered_only = yes\n\timmediate = {\n\t\tset_country_flag = t45_bg_kazanc\n\t\tt45_baris_hesap = yes\n\t}\n}\n"))

gel(8002, b_(AC) + "date > 1946.12.1\n" + var_ust(ACIK, 40))
O("t45.8002", "Aradaki Fark", "Bütçe Komisyonu, gece oturumu. Tahtaya iki sayı yazıldı: gider [?TUR.t45_bg_gider|0], gelir [?TUR.t45_bg_gelir|0]. Altına bir çizgi çekildi.\\n\\nFark [?TUR.t45_bg_acik|0] milyon. Banka müdürü tahvil alabileceğini söyledi, ama o zaman iki iplikhaneye kredi açamaz. Hariciye dışarıdan para bulunabileceğini, faizin de dışarıdan geleceğini hatırlattı. Darphaneden gelen memur hiçbir şey söylemedi, çünkü ona sorulmadı. Fark nereden kapanacak?", [
    ("İç istikraz. Parayı memleketten iste." + T, usulu(1), 10), ("Dışarıdan. Fabrikanın parasına dokunma.", usulu(2) + bati(1), 5),
    ("Matbaadan. Şimdilik.", usulu(3) + pp(15), 3), ("Kışladan. Bir kura daha evine dönsün.", KADEME, 4, DUSER)], R("ankbanka"),
    ger("1947 bütçesi 1.136 milyon gider ve 1.021 milyon gelirle Meclis'e geldi; 115 milyonluk farkın tamamı olağanüstü savunma gideriydi ve iç borçla kapatıldı (TBMM, 18 Aralık 1946). Oturum kurgudur."))

gel(8003, b_(AC) + "date > 1947.9.10\n" + var_ust("t45_bg_ordu", 330))
O("t45.8003", "Barışta Ordu Kaç Para?", "Genelkurmay ile Maliye'nin ortak notu, tek sayfa:\\n\\n1. Ordunun bugünkü gideri yılda [?TUR.t45_bg_ordu|0] milyon liradır.\\n2. Bu gider artık savaşın değil, komşuluğun gideridir ve her yıl ödenecektir.\\n3. Bir kuranın terhisi gideri belirgin biçimde indirir, mevcudu üçte bir azaltır.\\n4. Mevcut azalırsa eksilen erin yerine malzeme ve meslekten çavuş gerekir.\\n\\nNot dördüncü maddede bitiyor, imza yeri boş. Hangi madde imzalansın?", [
    ("Üç. Bir kura evine dönsün." + T, KADEME, 9, DUSER),
    ("Üç ve dört. Er azalsın, çavuşun maaşı artsın.", KADEME + borc(3) + subay(-4) + "army_experience = 10\n", 6, DUSER),
    ("İki. Bu sınırın fiyatı budur, öderiz.", sov(-4) + pp(-20) + sd(0.02), 5), ("Hiçbiri. Seneye konuşulsun.", kurum(-1) + pp(10), 3)], R("ulusmeclis"),
    ger("Ekim 1947'de bir kuranın terhisi için yapılan hesap: mevcut üçte bir azalıyor, yılda 150 milyon lira kalıyordu. Temmuz 1947 tarihli Amerikan raporu 600 bin kişilik ordunun kamu hizmetini ve üretimi kıstığını yazdı. Not kurgudur."))

gel(8004, "date > 1948.11.20\n" + var_ust(ACIK, 110), pay=40)
O("t45.8004", "Aynı Satır", "Bütçe encümeninin kâtibi geçen yılın zaptını açtı. “Bu açığın son olması temenni olunur.” Bir önceki yılınkini açtı, aynı satır oradaydı. Bu yılın farkı [?TUR.t45_bg_acik|0] milyon.\\n\\nKâtip satırı üçüncü kez yazmadan önce dosyayı yukarı gönderdi, üstüne de bir pusula iliştirdi: temenni mi yazayım, tedbir mi?" + K_, [
    ("Tedbir. Her bakanlık bir kalem silsin.", ip("kemer", LOC["t45_bg_kemer_tt"]) + gizli(suren("t45_bg_kemer", 540) + "t45_baris_hesap = yes\n") + pp(-25), 7),
    ("Bir hesap uzmanı ve bir muhasebe divanı.", kurum(4) + pp(-30) + ip("altin", LOC["t45_bg_altin_tt"]) + gizli(suren("t45_bg_altin", 365) + "t45_baris_hesap = yes\n"), 5), ("Temenni.", kurum(-2) + pp(15) + borc(3), 5)], R("sayistay"))

gel(8010, b_(AC) + "OR = {\n\thas_idea = t45_silah_altinda\n\thas_idea = t45_yarim_terhis\n}\ndate > 1946.2.1\ndate < 1948.6.1\n", pay=35)
O("t45.8010", "Ofis'in Alacağı", "Toprak Mahsulleri Ofisi'nden Millî Savunma Bakanlığı'na, dördüncü yazı:\\n\\nOrduya verilen buğdayın bedeli ödenmemiştir. Alacağımız elli bir milyon liradır. Yeni mahsulü köylüden peşin almak zorundayız; kasamızdaki para buna yetmemektedir.\\n\\nSavunmanın cevabı üç satır: buğday yenmiştir, yiyenler sınırdadır, para Maliye'dedir. Maliye yazıyı size havale etti. Ofis'in parası nasıl bulunsun?", [
    ("Ödensin. Köylü parasını harmanda görsün.", ip("soz", "Devletin gündelik gideri bir yıllığına §R25 milyon§! artar") + gizli(suren("t45_bg_soz", 365) + "t45_baris_hesap = yes\n") + gecim(-5), 7),
    ("Yarısı şimdi, yarısı hasattan sonra.", borc(1) + gecim(-2) + pp(-15), 6), ("Devletin devlete borcu olmaz.", gecim(3) + kurum(-1) + pp(10), 5)], R("ziraatb"),
    ger("Millî Savunma'nın Ofis'e 51 milyon lira borcu olduğu 18 Aralık 1946'da Meclis kürsüsünden söylendi. Yazışma kurgudur."))

gel(8011, b_("t45_bg_terhis_oldu") + b_("t45_bg_issiz") + "date > 1946.3.1\ndate < 1951.1.1\n", pay=50)
O("t45.8011", "Ütülü Ceket", "Üç yıl bölük yönetmiş bir yedek subay, iş bulma masasında. Ceketi ütülü, düğmesi asker düğmesi. Memur sordu: “Ne iş yaparsın?” Adam düşündü. “Yüz yirmi kişiyi kışın donmadan Sarıkamış'tan indirdim.” Memur listeye baktı, öyle bir satır yoktu.\\n\\nSıra kapıya kadar uzanıyor, çoğu lise mezunu. Dairelerin cevabı hep aynı: kadro yok, tasfiye var. Bu adamlara nerede iş bulunacak?" + K_, [
    ("Köy okulu ve yol şantiyesi onları bekliyor.", ip("soz", LOC["t45_bg_soz_tt"]) + gizli(suren("t45_bg_soz", 365) + sil("t45_bg_issiz") + "t45_baris_hesap = yes\n") + gecim(-2) + kurum(2), 6),
    ("Fabrikaya ustabaşı. Ücretin yarısı bizden.", borc(2) + gizli(sil("t45_bg_issiz")) + gecim(-2) + subay(-2), 5), ("Kadro yok. Herkes gibi beklesinler." + T, ist(-0.02) + subay(3) + pop("democratic", 0.01) + pp(10), 8)], R("yukgari"),
    ger("1947'de 8.453 yedek subay terhis edildi; 29 Aralık 1947'de Meclis'te işsiz kaldıkları, dairelerin “tasfiye yapıyoruz” cevabı verdiği anlatıldı."))

gel(8012, b_("t45_bg_terhis_oldu") + nru("t45_silah_altinda") + "date > 1946.6.1\ndate < 1949.1.1\n", pay=35)
O("t45.8012", "Sahibi Dönen Para", "Savaşta her belediye, askere gidenin ailesi için para topladı. Asker döndü, para kasada kaldı. Dokuz milyon lira.\\n\\nBir belediye başkanı bununla elektrik getirmek istiyor. Öbürü okulun damını aktarmak. Üçüncüsü paranın çoktan sarf edildiğini, makbuzun ise arandığını bildiriyor. Parayı verenler hayatta, hesabı onlar da soruyor. Dokuz milyon kimindir?", [
    ("Dul ile yetimin. Başka kasaya girmesin.", gecim(-4) + ist(0.01), 7), ("Belediyenin. Yazılı hesabını verirse.", kurum(2) + gecim(-1) + pp(-10), 6),
    ("Hazine'nin. Açık ortada.", ip("altin", LOC["t45_bg_altin_tt"]) + gizli(suren("t45_bg_altin", 365) + "t45_baris_hesap = yes\n") + pop("democratic", 0.01) + gecim(1), 4)], R("anafartalar"),
    ger("Asker Ailelerine Yardım Kanunu'yla toplanan paranın terhisten sonra birikmesi Haziran 1947'de Meclis'te görüşüldü; dokuz milyon rakamı kürsüden söylendi. Belediyelerin cevapları kurgudur."))

gel(8014, MAT + var_ust(ACIK, 60) + "t45_bg_matbaa_surer = yes\n")
O("t45.8014", "Yeni Kokan Banknot", "Ay başı. Memur maaşını aldı, paralar birbirine yapışıyor, mürekkebi yeni kokuyor. Kasap parayı ışığa tuttu, sahte sanmış. Değilmiş.\\n\\nO gün et yüz seksen kuruştu, hafta sonunda iki yirmi. Kasap etiketi silmeyi bıraktı, fiyatı tebeşirle yazıyor. Memurlar lokalinde soru tek: maaş mı artacak, tebeşir mi yasaklanacak?" + K_, [
    ("İkisi de değil. Matbaa dursun, tahvil çıksın.", usulu(1) + gecim(-2) + pp(-20), 7), ("Maaşa zam.", ip("soz", LOC["t45_bg_soz_tt"]) + gizli(suren("t45_bg_soz", 365) + "t45_baris_hesap = yes\n") + gecim(-3) + ist(0.01), 5), ("Tebeşir yasaklansın.", gecim(3) + kurum(-2) + ist(-0.01), 3)], R("eminonucadde"))

gel(8015, TAHVIL + var_ust(ACIK, 130) + "date > 1946.4.1\n", pay=35)
O("t45.8015", "Bekleyen Dosya", "Bir iplikhane için kredi dosyası, bankada yedinci ay. Üstüne üç ayrı kalemle yazılmış: uygun, uygun, uygun. Para yok. Banka bu yıl elindekini Hazine tahviline yatırdı; tahvil sağlam, faizi belli, sahibi de devlet.\\n\\nFabrikatör müdüre sordu: “Benim ipliğim devlete lâzım değil mi?” Müdür lâzım olduğunu söyledi. Tezgâhlar limanda sandık içinde duruyor. Banka kimi beklesin?" + K_, [
    ("Hazine beklesin. Bu dosya çıksın.", borc(4) + bina(343, "industrial_complex") + pp(-20), 6), ("Dosya beklesin, açık beklemez.", pp(15) + pop("democratic", 0.01), 7), ("Yarısını Sümerbank koysun, ortak olsun.", bina(340, "industrial_complex") + borc(2) + kurum(1) + gecim(2), 4)], R("ankbanka"))

gel(8016, b_("t45_bg_tmv") + "date > 1946.7.1\n" + YAZ_AY)
O("t45.8016", "Harmanda Dördüncü Yaz", "Jandarma raporu, özet:\\n\\nYazıköy harman yerinde memur ölçek istemiş, köylü ölçeğin savaş ölçeği olduğunu söylemiş. Memur aradaki farkı sormuş. “Savaşta daha büyüktü, korkudan,” denmiş. Gülünmüş. Mukavemet yoktur. Buğday sayılmadan kaldırılmıştır. Köyde yeni partinin ocağı açılmıştır, tabelası ölçeğin arkasına yazılmıştır.\\n\\nKaymakam talimat istiyor. Vergi bu köyden nasıl alınacak?" + K_, [
    ("Alınmayacak. Bu yaz son.", sil("t45_bg_tmv") + TAZE + gecim(-3) + pp(-10), 8), ("Köylünün beyanı esas alınsın.", kurum(2) + gecim(-1), 5), ("Jandarmayla.", gecim(3) + ist(-0.03) + pop("democratic", 0.02) + pp(15), 3)], R("atarabasi"))

gel(8017, "OR = {\n\thas_idea = partial_economic_mobilisation\n" + gir(GEVSEK_) + "\n}\ndate > 1946.1.1\n", pay=40)
O("t45.8017", "Haki Yerine Basma", "Kayseri'de tezgâhlar altı yıl haki dokudu. Bu hafta ilk kez çiçekli basma verildi. Desinatör kız üç örnek getirdi: gelincik, üzüm, küçük mavi nokta. Ustabaşı haki kalan topları ne yapacaklarını sordu, depoda iki yıllık var.\\n\\nMüdürlük bir de sayı istiyor: dokumanın ne kadarı ucuz basma olacak, ne kadarı para getiren kumaş? İlk sevkıyat kime gitsin?" + K_, [
    ("Köye, maliyetine.", gecim(-4) + borc(1), 7), ("Dışarıya. Mavi noktalı olan.", borc(-4) + bati(1), 5), ("Mağazaya, kârıyla. Kâr yeni tezgâha.", bina(343, "industrial_complex") + gecim(1), 5)], R("kayserimeydan"))

gel(8018, b_("t45_ithalat_acik") + var_ust("t45_borc", 30) + "date > 1947.2.1\n", pay=50)
O("t45.8018", "Limandaki İki Sandık", "Galata gümrüğünde yan yana iki sandık. Birinde torna tezgâhı, birinde naylon çorap ve dolmakalem. İkisinin döviz bedeli aynı. Torna üç aydır akreditif bekliyor, çorap bir haftada çıktı.\\n\\nMuayene memuru sebebini yazmış: çorabın alıcısı peşin ödüyor, tornanın alıcısı bir atölye. Merkez Bankası eldeki dövizin azaldığını bildiriyor. Sırada hangi sandık öne alınsın?" + K_, [
    ("Torna. Çorap bekler.", sil("t45_ithalat_acik") + bayrak("t45_ithalat_makine") + borc(-5) + gecim(2) + bina(797, "industrial_complex") + TAZE, 7), ("Pazar karar versin." + T, borc(5) + gecim(-4), 8), ("İkisi de. Farkı çorabın gümrüğü ödesin.", borc(1) + kurum(2) + gecim(1) + pp(-20), 5)], R("galatakopru"),
    ger("7 Eylül 1946 kararlarından sonra ithalat serbestleşti, fiyatlar yükseldi, savaşta biriken döviz ve altın azaldı. Sandıklar kurgudur."))

fikir("t45_baris_ruh", "Barışa Alışan Memleket", "Kışlanın yarısı okul, haki kumaş bitti, bütçede bir satır var ki altı boş. Maliyeci oraya ne yazacağını bilemedi, çizgi çekti.", "generic_pp_unity_bonus", "stability_factor = 0.04\nproduction_speed_buildings_factor = 0.05\npolitical_power_factor = 0.05")
O("t45.8020", "Bitti: Denk Hesap", "Maliye'nin yıllık cetveli bu sene tek sayfa. Gelir ile gider alt alta, fark neredeyse yok. Müsteşar cetveli ters çevirdi, arkasında bir şey aradı, bulamadı.\\n\\nSokakta kimse cetveli görmedi. Fırında kuyruk olmadığını gördüler, istasyonda bandonun sustuğunu, kumaşın renklendiğini. Bir bakkal karne makasını çekmeceden çıkardı, torununa uçurtma kesti. Artan ilk para nereye gitsin?" + K_ + "\\n\\n§GSavaş bu hesapta bitti.§!", [
    ("Okula ve hastaneye.", fikir_ekle("t45_baris_ruh") + kurum(4) + gecim(-4) + ist(0.03), 7), ("Yeni fabrikaya.", fikir_ekle("t45_baris_ruh") + bina(346, "industrial_complex") + bina(344, "industrial_complex"), 6), ("Borca.", fikir_ekle("t45_baris_ruh") + borc(-10) + bati(2), 5)], R("cibali"),
    {"n": "Savaşın bittiği gün takvimde yazar, savaş ekonomisinin bittiği gün yazmaz. Onu ancak bir şeyin artık eksik olmadığını fark eden bilir."})
O("t45.8021", "Eskiyen Düzen", "Savaş düzenini kaldıran bir kanun çıkmadı. Memur emekli oldu, damga kırıldı, dosya arşive indi. Kimse “bitti” demediği için kimse de kutlamadı.\\n\\nGeriye alışkanlıklar kaldı: bakkal malını hâlâ tezgâhın altında tutuyor, bakanlık hâlâ önce kışlayı soruyor. Yeni yılın bütçesine bir başlık gerek. Ne yazılsın?" + K_, [
    ("Barış bütçesi.", pp(-15) + ist(0.01), 6), ("Geçen yılki başlık.", pp(10), 6)], R("sayistay"))
T_ = "# Matbaa en az bir ay çalıştıysa\nt45_bg_matbaa_surer = {\n" + gir(var_ust("t45_hard", 30) + "NOT = { has_country_flag = t45_bg_usul_yeni }") + "\n}\n"
yaz("common/scripted_triggers/t45_baris.txt", T_)
