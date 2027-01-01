"""İki kurgu yol: Envercilik ve Osmanlıcılık. Kişiler ve yaralar gerçek, iktidara yürüyüş kurgudur."""
import dsl
from dsl import *
from icerik.odaklar import iktidar, parti, yol, BARIS
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC, SOVY

G, F_, T = "GFX_goal_generic_", "GFX_focus_generic_", "GFX_focus_TUR_"
KURGU = "\\n\\n(Bu yol kurgudur. 1945'te böyle örgütlü bir hareket bilinmiyor; kişiler ve geçmişleri gerçektir.)"
# Yeni dallar siyasetin yanına girsin diye kültür, iktisat ve ordu sağa kayar
for _f in FOCUS:
    if _f["x"] >= 80: _f["x"] += 14

def pasa(n): return dsl._g("pasa", n)
def son(k, kok, ol): return fikir_sil("t45_yol_" + kok) + fikir_ekle("t45_utopya_" + k) + bayrak("t45_utopya") + olay(ol)
TUM_YOL = ["yol_" + y for y in "aydinlanma demokrat mukaddes turan sosyalist devlet demirag".split()]

# ================= ENVERCİLİK =================
fikir("t45_yol_enver", "Duvardaki Poster", "1908'de doğan çocukların çoğuna aynı ad verildi. Şimdi otuz yedi yaşındalar ve kışlada, tapuda, postanede çalışıyorlar.", "generic_fascism_rising", "war_support_factor = 0.08\nexperience_gain_army_factor = 0.05\ntrade_opinion_factor = -0.1\nstability_factor = -0.04")
fikir("t45_utopya_kafkas", "Kafkas Federasyonu", "Bakü başkent, beş bayrak, tek gümrük. Bedeli: sınırın öbür yanındaki dev bunu hiç unutmadı, Erivan da.", "generic_morale_bonus", "stability_factor = 0.05\nwar_support_factor = 0.15\nlocal_resources_factor = 0.2\nconsumer_goods_factor = 0.04\narmy_core_defence_factor = 0.05")
fikir("t45_utopya_cephane", "Doğunun Silah Atölyesi", "Sefer yok, sandık var. Şam'dan Karaçi'ye kadar herkesin elinde Sütlüce damgası. Bedeli: kurşunun hangi tarafa gittiğini artık kimse sormuyor.", "generic_license_production", "industrial_capacity_factory = 0.15\nproduction_factory_max_efficiency_factor = 0.1\ntrade_opinion_factor = 0.2\nstability_factor = -0.05\nconsumer_goods_factor = -0.03")
fikir("t45_ikinci_sarikamis", "İkinci Sarıkamış", "Radyo ilk gün “düşmana ağır bir darbe indirdik” dedi. Dönenler başka bir şey anlatıyor.", "generic_reserve_divisions", "stability_factor = -0.2\nwar_support_factor = -0.25\narmy_org_factor = -0.15\nconscription_factor = -0.15")

odak("sutlucedeki_fabrika", "Sütlüce'deki Fabrika", "Haliç kıyısında bir fabrika tabanca, havan ve uçak bombası yapıyor. Sahibi Nuri Killigil. 1918'de Bakü'ye giren ordunun komutanı, Enver Paşa'nın kardeşi. Misafirlerine önce tezgâhları, sonra duvardaki haritayı gösteriyor.", F_ + "industry_1", 78, 2,
     bina(797, "arms_factory") + "army_experience = 5\n", ["dortlu_takrir"])
odak("yol_enver", "Ülkü: Yarım Kalan Sefer", "Kafkasya'dan Türkistan'a bağımsız devletler, tek masa. Ölçü kan değil, 1918'de yarım kalan imparatorluk siyaseti. Atsız'ın yoluyla karıştıran çok olacak." + KURGU + "\\n\\n§YMücadele:§! karşında 1918'in dağılmış Rusya'sı değil, Kızıl Ordu var. Bir de kendi efsanen: §YEnver Paşa'ya Kayış§! göstergesi yükseldikçe kötü haberler sana ulaşmaz olur.", G + "major_war", 78, 3,
     yol("enver") + "set_variable = { t45_pasa = 30 }\n", ["sutlucedeki_fabrika"], TUM_YOL, ai=0)
odak("adaslar", "Adaşlar Kahvesi", "Kahveye adı Enver olan kırk iki kişi geldi: on bir subay, dört öğretmen, bir tapu memuru. Garson çay isterken kime sesleneceğini bilemedi.", G + "propaganda", 77, 4, ulku(12) + subay(10) + pasa(5) + "hidden_effect = { t45_tani_alienver = yes }\n", ["yol_enver"])
odak("bakunun_hatirasi", "15 Eylül 1918", "Kafkas İslam Ordusu'nun Bakü'ye girdiği günün sergisi. Salonun bir duvarı boş bırakıldı: o günlerde şehirde öldürülen Ermenilerin duvarı. Boş kalması da bir cümle.", T + "turanist_ambition", 79, 4, ulku(12) + sov(5) + sd(0.05), ["yol_enver"])
odak("kis_talimi", "Kışlık Kaput, Yün Çorap", "Sarıkamış'ta eksik olan cesaret değildi. Bu kez önce depo sayılıyor: çorap, kaput, erzak, katır.", F_ + "military_academy", 77, 5, ulku(12) + pasa(-12) + gecim(3) + "army_experience = 25\nadd_tech_bonus = { name = t45_kaput bonus = 0.5 uses = 1 category = infantry_weapons }\n", ["adaslar"], filtre="FOCUS_FILTER_ARMY_XP")
loc("t45_kaput", "Kışlık Kaput, Yün Çorap")
odak("amcanin_defteri", "Amcanın Defteri", "Kutülamare'nin komutanı Halil Kut ailenin en yaşlısı. Defterinde zaferler de var, 1915 de.", G + "political_pressure", 79, 5, ulku(8) + olay("t45.212"), ["bakunun_hatirasi"])
loc("t45_subay_35_tt", "Kışlada huzursuzluk §Yyüksek§! olmalı")
odak("cankaya_kapisi", "Çankaya'nın Kapısı", "Nuri Paşa kapıyı çalmadı, açık buldu. İçeride kimse yoktu, masada bir çay hâlâ sıcaktı.", F_ + "military_mission", 78, 6, ulku(15) + iktidar("neutrality", "killigil_l", False) + parti("neutrality", "sark") + bayrak("t45_cunta") + fikir_sil("t45_milli_sef") + rejim(-0.3) + bati(-15) + sov(8) + ist(-0.1) + subay(-20), ["kis_talimi", "amcanin_defteri"],
     kosul_="custom_trigger_tooltip = {\n\ttooltip = t45_subay_35_tt\n\t" + var_ust("t45_subay", 35).strip() + "\n}\n", ai=0)
odak("giden_sandiklar", "Şam'a Giden Sandıklar", "Nuri Paşa 1948'de Arap devletlerine gizlice silah verdi. Bu kez gizli değil: fatura kesiliyor, pul yapıştırılıyor.", G + "trade", 76, 7, ulku(16) + pasa(-10) + gecim(-8) + bati(-6) + bina(797, "arms_factory", 2) + "".join(varsa(t, opinyon(t, "t45_ittifak")) for t in ("SYR", "IRQ", "EGY", "JOR")), ["cankaya_kapisi"], kosul_="date > 1947.11.29", filtre="FOCUS_FILTER_INDUSTRY", ai=10)
odak("utopya_cephane", "Cephane Diplomasisi", "Haritayı duvardan indirdin, yerine sipariş defterini astın. Ağabeyin buna ne derdi?", F_ + "industry_2", 76, 8, son("cephane", "enver", "t45.224"), ["giden_sandiklar"], ["utopya_kafkas", "kis_seferi"], kosul_=kosul("ulku", 100) + kosul("pasa", 50, False) + "num_of_military_factories > 12", sure=10, ai=10)
odak("bes_bayrakli_masa", "Beş Bayraklı Masa", "Azerbaycanlı, Dağıstanlı, Gürcü, Kazak, Türkmen. Toplantının ilk günü tek bir konu konuşuldu: Ankara'nın kaç oyu olacak?", G + "alliance", 78, 7, ulku(15) + "SOV = { add_ideas = t45_milliyetler }\nif = {\n\tlimit = { NOT = { has_global_flag = t45_sscb_dagildi } }\n\tcreate_wargoal = { target = SOV type = take_state_focus generator = { 229 } }\n}\n" + bati(5) + sov(15), ["cankaya_kapisi"], ["kis_seferi"],
     kosul_="has_manpower > 150000\nhas_army_experience > 30\n" + kosul("pasa", 50, False), ai=0)
odak("utopya_kafkas", "Kafkas Federasyonu", "Bakü'desin. Haritada yol Hazar'ın öbür yanına devam ediyor. Ağabeyin durmamıştı. Sen durabilir misin?", G + "national_unity", 78, 8, son("kafkas", "enver", "t45.223") +
     "if = {\n\tlimit = { NOT = { owns_state = 229 } is_in_faction = no }\n\tcreate_faction = t45_kafkas_masasi\n\tif = { limit = { country_exists = AZR } add_to_faction = AZR }\n\tif = { limit = { country_exists = GEO } add_to_faction = GEO }\n\tif = { limit = { country_exists = DAG } add_to_faction = DAG }\n}\nif = {\n\tlimit = { owns_state = 229 country_exists = AZR }\n\tAZR = { transfer_state = 229 }\n\telse = { if = { limit = { owns_state = 229 } release_puppet = AZR } }\n}\n", ["bes_bayrakli_masa"], kosul_=kosul("ulku", 100) + kosul("pasa", 50, False) + "OR = {\n\towns_state = 229\n\tAND = { has_global_flag = t45_sscb_dagildi country_exists = AZR }\n}\nNOT = { has_war_with = SOV }", sure=10, ai=5)
loc("t45_kafkas_masasi", "Beş Bayraklı Masa")
odak("kis_seferi", "Aralıkta Yürüyüş", "“Kar mı? Kar düşman için de kardır.” Haritada bir günlük yol görünen yer, dağda dört gün. Depo memuru rapor yazdı, raporu kimse okumadı.", G + "major_war", 80, 7, ulku(10) + pasa(30) + fikir_ekle("t45_kis_seferi_ruhu") + "declare_war_on = { target = SOV type = take_state_focus generator = { 229 230 } }\n" + bati(-25) + "hidden_effect = { country_event = { id = t45.214 days = 75 } }\n", ["cankaya_kapisi"], kosul_=kosul("pasa", 50) + "NOT = { has_global_flag = t45_sscb_dagildi }", ai=0)
fikir("t45_kis_seferi_ruhu", "Aralıkta Yürüyüş", "Hız her şeydir. Kaput sonradan gelecek.", "generic_infantry_bonus", "army_attack_factor = 0.15\nsupply_consumption_factor = 0.3\nattrition = 0.3")

ENV_N = "Efsaneler başarıdan değil, yarım kalmaktan beslenir. Tamamlanan seferin hesabı sorulur, yarım kalanın ise hep bir “eğer”i vardır."
O("t45.87", "Ülkü: Yarım Kalan Sefer", "Enver Efendi tapu memuru. 1908'de doğmuş, babası adını gazeteden koymuş. Ömründe Erzurum'un doğusuna geçmedi. Bu akşam kahvede, adını ilk kez yüksek sesle söylediler ve herkes sustu.\\n\\n§YÜlküye Yürüyüş§! ve §YEnver Paşa'ya Kayış§! göstergeleri açıldı. İkincisi düşükken örgütçü, sabırlı Enver Bey'sin. Yükseldikçe kötü haberi duymayan Enver Paşa olursun. Elliyi geçerse yalnız bir yol açık kalır, o da dağa çıkar.", [
    ("Adımızın hakkını verelim.", pp(30) + "hidden_effect = {\n\tcountry_event = { id = t45.210 days = 140 random_days = 60 }\n\tcountry_event = { id = t45.211 days = 420 random_days = 90 }\n}\n", 10)], GOST, {"n": ENV_N})
O("t45.210", "Doksan Bin", "Kahveye yaşlı bir adam geldi, ayak parmakları yok. Sarıkamış'tan dönmüş. Liman von Sanders'in verdiği sayıyı söyledi: doksan binden on iki bin. “Başka sayı verenler de var,” dedi, “ben saymadım, yürüyordum.” Gençler ne yapacaklarını bilemedi.", [
    ("Kürsü onun. Sonuna kadar anlatsın.", ulku(10) + pasa(-18) + sd(-0.03), 6),
    ("Çay ikram et, konuyu değiştir.", ulku(6) + pasa(15), 5),
    ("Moral bozuyor. Bir daha gelmesin.", ulku(10) + pasa(28) + ist(-0.02), 2)], GOST, {
    "n": "Kayıp sayısı kaynaktan kaynağa değişir. Değişmeyen şey, sayının o günlerde Ankara'dan ve İstanbul'dan saklanmış olmasıdır. Felaketi büyüten soğuk kadar suskunluktu."})
O("t45.211", "Berlin'den Çıkan Dosya", "Bir İngiliz gazetesi yayımladı: Nuri Paşa 1942'de Berlin'de Nazi yöneticileriyle görüşmüş, Sovyet esirlerinden Müslüman lejyonlar kurulmasını önermiş. Görüşmeden sonuç çıkmamış, ama belge duruyor.", [
    ("Doğru. Ve yanlıştı. İkisini de yaz.", ulku(8) + pasa(-12) + bati(3) + pp(-50), 5),
    ("İftira de, gazeteyi yasakla.", ulku(4) + pasa(18) + bati(-10), 4)], YAZ, {
    "n": "Büyük hayali olan küçük kuvvet, hami arar. Hamisinin kim olduğu sonradan değil, o gün de belliydi."})
O("t45.212", "1915 Sayfası", "Halil Paşa defterini uzatıyor. Kutülamare sayfaları yıpranmış, çok okunmuş. Birkaç yaprak sonra 1915 geliyor. Ermenilerin öldürülmesindeki kendi payını saklamıyor, övünerek yazmış. Odadaki genç subay defteri kapatıyor.", [
    ("Bu defterle yola çıkılmaz.", ulku(10) + pasa(-12) + bati(3) + subay(3), 6),
    ("Yaşlı bir komutandır. Danışmanımız olsun.", "army_experience = 25\n" + pasa(20) + bati(-12) + sov(8) + ist(-0.04), 2)], YAZ, {
    "n": "Halil Paşa'nın 1915'teki katliamlardaki sorumluluğu, başkalarının iddiasına değil kendi hatıralarına da dayanıyor. Bir hareketin neyi miras aldığı, kimi danışman yaptığından anlaşılır."})
SUTLUCE = "Öğleden sonra Haliç'in iki yakasında camlar kırıldı. Sütlüce'deki silah fabrikası havaya uçtu. Ölenlerin sayısı kaynaktan kaynağa değişiyor, sebebi bulunamadı. Sabotaj diyenler var, belgesi yok."
O("t45.213", "2 Mart 1949: Sütlüce", SUTLUCE + "\\n\\nFabrikanın sahibi Nuri Killigil de içerideydi.", [
    ("Enkazdan çıkanların adını tek tek yaz.", ist(-0.01) + rejim(0.02), 10, "NOT = { has_country_flag = t45_yol_enver }"),
    ("Paşa o sabah geç kalmıştı.", pp(-50) + pasa(10) + ist(-0.02), 6, "has_country_flag = t45_yol_enver"),
    ("Araştır. Cevap çıkmasa da araştır.", pp(-60) + pasa(-8) + ulku(5) + gecim(1), 5, "has_country_flag = t45_yol_enver")], P + "industry", {
    "n": "Cevapsız bir patlamanın etrafında her zaman fazlasıyla cevap bulunur. Elimizde olan: bir tarih, bir enkaz, birkaç farklı sayı."})
O("t45.214", "Dağdan Gelen Mektup Yok", "Yetmiş beş gündür cepheden mektup gelmiyor. Postane müdürü çuvalları boş gönderiyor. Radyo her akşam ilerlediğimizi söylüyor, adı geçen köyler hep aynı.", [
    ("Radyoyu sustur, listeyi oku.", fikir_sil("t45_kis_seferi_ruhu") + fikir_sil("t45_yol_enver") + fikir_ekle("t45_ikinci_sarikamis") + bayrak("t45_utopya") + "add_manpower = -60000\n" + pasa(-40) + olay("t45.215", 20), 10, "NOT = { controls_state = 229 }"),
    ("Düşmana ağır bir darbe indirdik!", fikir_sil("t45_yol_enver") + fikir_ekle("t45_ikinci_sarikamis") + bayrak("t45_utopya") + "add_manpower = -90000\n" + pasa(30) + sd(0.1) + ist(-0.15) + olay("t45.215", 20), 3, "NOT = { controls_state = 229 }"),
    ("Mektup Bakü'den geldi. İnanmak zor.", fikir_sil("t45_kis_seferi_ruhu") + "add_manpower = -30000\n" + ulku(20) + sd(0.15), 10, "controls_state = 229")], P + "turkish_soldiers", {
    "n": "Enver Paşa'nın İstanbul'a dönünce söylediği cümle buydu. Cümle başarılıydı; inanmak isteyen çok kişi buldu."})
O("t45.215", "Tapu Dairesinde Bir Masa", "Enver Efendi'nin masası boş. Seferberlikte çağrılmıştı. Müdür çekmeceyi açtı: bir kahve kartı, üstünde kırk iki isim, hepsi aynı. Yanlarına kurşun kalemle küçük işaretler konmuş. Otuzunun yanında işaret var.\\n\\nMüdür kartı kapattı, çekmeceyi kilitledi, anahtarı ne yapacağını bilemedi.", [("Çekmeceyi açık bırakın.", ist(-0.02), 10)], YAZ)
O("t45.223", "Durmayı Bilen", "Enver Efendi'yi Bakü'ye tapu sayımına gönderdiler. Otelin penceresinden petrol kuleleri görünüyor. Sokakta Azerice, Rusça, Gürcüce. Ermenice konuşan kimse yok, soruyor, susuyorlar.\\n\\nAkşam babasına mektup yazdı: “Adımı koyduğun adam buradan da ileri gitmek istemişti. Biz kaldık. Galiba mesele buymuş.”", [("Mektubu gönder.", ist(0.05) + pp(150), 10)], P + "upheaval_celebration")
O("t45.224", "Damga", "Enver Efendi artık gümrükte. Sandıkların üstündeki damgayı kontrol ediyor. Aynı gün iki sandık geçti, biri bir hükümete, öteki o hükümetin asilerine.\\n\\nİki faturayı üst üste koydu. Toplam güzel bir rakamdı.", [("Mühürle, geçsin.", pp(150) + gecim(-5), 10)], P + "industry")

# ================= OSMANLICILIK =================
fikir("t45_yol_hanedan", "Gömülemeyen Halife", "Paris'te bir camide bir tabut bekliyor. Kızı söz aldığını söylüyor, Ankara hatırlamıyor.", "tur_ottoman_spirit", "stability_factor = 0.02\npolitical_power_factor = -0.05\ntrade_opinion_factor = 0.05")
fikir("t45_utopya_sessiz", "Sessiz Dönüş", "Tabut geldi, aile evine döndü, cumhuriyet yerinde. Bedeli: daha fazlasını umanlar hayal kırıklığını saklamıyor.", "generic_pp_unity_bonus", "stability_factor = 0.15\ntrade_opinion_factor = 0.1\nwar_support_factor = -0.05")
fikir("t45_utopya_tacli", "Taçlı Meclis", "Hükümdar her yıl bir konuşma okuyor, konuşmayı başbakan yazıyor. Bedeli: 1923'ü kuranların çocukları 29 Ekim'de evden çıkmıyor.", "tur_ottoman_spirit", "stability_factor = 0.1\npolitical_power_gain = 0.2\ntrade_opinion_factor = 0.15\nresearch_speed_factor = -0.05\narmy_org_factor = -0.05")
fikir("t45_utopya_dogu", "Doğu Milletler Topluluğu", "Ankara, Şam, Bağdat, Beyrut, Kahire. Beş eşit sandalye, yuvarlak masa. Bedeli: Türkiye artık her kararda dört kişiye daha soruyor.", "generic_flexible_foreign_policy", "trade_opinion_factor = 0.3\nlocal_resources_factor = 0.15\nconsumer_goods_factor = -0.03\npolitical_power_factor = -0.15\nstability_factor = 0.05")

odak("bekleyen_tabut", "Paris Camii'nde Bir Tabut", "Son halife Abdülmecid Efendi Ağustos 1944'te Paris'te öldü. Kızı Dürrüşehvar İnönü'yle görüştü ve söz aldı. Söz tutulmadı. Tabut caminin bir odasında bekliyor.", F_ + "diplomatic_treaty", 86, 2, pp(30) + ist(-0.01) + pop("democratic", 0.02), ["dortlu_takrir"])
odak("yol_hanedan", "Ülkü: Sürgündeki Ev", "Osmanlıcılık bir zamanlar imparatorluğun bütün halklarını ortak yurttaşlıkta toplama fikriydi. Bu yol bir tabutla başlıyor; nerede biteceğine sen karar vereceksin: bir mezarda, bir tahtta ya da yuvarlak bir masada." + KURGU + "\\n\\n§YMücadele:§! kanun, bölünmüş bir aile, Arap başkentleri ve cumhuriyetin subayları.", T + "pivot_to_the_past", 86, 3, yol("hanedan"), ["bekleyen_tabut"], TUM_YOL + ["yol_enver"], ai=0)
odak("haydarabad_mektubu", "Haydarabad'dan Mektup", "Dürrüşehvar, dünyanın en zengin adamı sayılan Nizam'ın gelini. Mektubunda para var, zarfın köşesinde eski bir tuğra.", G + "dangerous_deal", 85, 4, ulku(12) + gecim(-6) + pp(40), ["yol_hanedan"], kosul_="date < 1948.9.13")
odak("beyrut_rihtimi", "Beyrut Rıhtımı", "Hanedanın reisi Ahmed Nihad hasta ve yoksul. Limanda Türk bayraklı gemi gözlediği anlatılır. Mısır'daki Ömer Faruk ise onun reisliğini tanımıyor.", G + "improve_relations", 87, 4, ulku(8) + olay("t45.217") + "hidden_effect = { t45_tani_osmanfuad = yes }\n", ["yol_hanedan"])
odak("kanun_431", "431 Sayılı Kanun", "3 Mart 1924. Hanedan üyeleri ülkeden çıkarılır, dönemez. Kürsüdeki milletvekili maddeyi okuyor ve soruyor: bu kanun çıkarken üç yaşında olan çocuğun suçu neydi?", F_ + "treaty", 86, 5, ulku(15) + subay(10) + rejim(0.05) + pop("neutrality", -0.03) + ist(-0.03), [("haydarabad_mektubu", "beyrut_rihtimi")])
odak("cenaze_namazi", "Cenaze Namazı", "Tabut Haydarpaşa'da. Kalabalık sessiz. Ön safta yaşlı bir subay var: 1924'te halifeyi trene bindiren müfrezedendi.", G + "national_unity", 85, 6, ulku(16) + ist(0.06) + bati(2), ["kanun_431"])
odak("utopya_sessiz", "Sessiz Dönüş", "Aile pasaport kuyruğunda, herkes gibi. Kimse “efendimiz” demiyor. Özlediğin bir devlet miydi, yoksa vedalaşamadığın bir ev mi?", G + "national_unity", 84, 7, son("sessiz", "hanedan", "t45.225"), ["cenaze_namazi"], ["utopya_tacli", "utopya_dogu"], kosul_=kosul("ulku", 85) + "has_stability > 0.6\npower_balance_value = { id = t45_rejim value > 0 }", sure=10, ai=10)
odak("referandum", "İki Renk Pusula", "Beyaz: cumhuriyet böyle kalsın. Yeşil: yetkisiz bir hükümdar, tam yetkili bir meclis. Yeşil pusulanın üstünde taç yok; matbaacı çizmeye cesaret edemedi.", F_ + "universal_suffrage", 86, 7, ulku(16) + "set_politics = { ruling_party = neutrality elections_allowed = yes }\nhidden_effect = {\n\tif = {\n\t\tlimit = { has_country_flag = t45_omer_faruk }\n\t\tt45_lider_omerfaruk_l = yes\n\t\telse = { t45_lider_nihad_l = yes }\n\t}\n}\n" +
     parti("neutrality", "hanedan") + bayrak("t45_serbest_secim") + fikir_sil("t45_milli_sef") + subay(25) + ist(-0.12) + pop("neutrality", 0.05), ["cenaze_namazi"], ["esitler_masasi"], kosul_="date > 1948.1.1\nNOT = { has_country_flag = t45_taht_yok }\npower_balance_value = { id = t45_rejim value > 0.15 }\nhas_stability > 0.5", ai=0)
odak("utopya_tacli", "Taçlı Meclis", "Taç giyme töreninde taç yoktu, hazinedeki çok ağır bulundu. Hükümdar konuşmasını okudu, başbakan kâğıda baktı: kelimesi kelimesine.", G + "national_unity", 86, 8, son("tacli", "hanedan", "t45.226"), ["referandum"], ["utopya_dogu"], kosul_=kosul("ulku", 100) + kosul("kurum", 45) + kosul("gecim", 45, False) + "power_balance_value = { id = t45_rejim value > 0.3 }", sure=10)
odak("esitler_masasi", "Yuvarlak Masa", "Şam, Bağdat, Beyrut, Kahire. Marangoz sordu: başköşe nerede olacak? Masa bu yüzden yuvarlak.", G + "alliance", 88, 7, ulku(16) + bati(3) + "".join(varsa(t, opinyon(t, "t45_dostluk")) for t in ("SYR", "IRQ", "LEB", "EGY")), ["cenaze_namazi"], kosul_="date > 1946.5.1\nNOT = { has_country_flag = t45_hatay_gerginligi }\nNOT = { has_country_flag = t45_agabey }")
loc("t45_dogu", "Doğu Milletler Topluluğu")
odak("utopya_dogu", "Doğu Milletler Topluluğu", "Eski vilayetler eşit ortak. İlk oylamada Ankara azınlıkta kaldı. Masadan kalkmak da elinde, oturmak da.", G + "national_unity", 88, 8, son("dogu", "hanedan", "t45.227") + "if = {\n\tlimit = { is_in_faction = no }\n\tcreate_faction = t45_dogu\n}\n" +
     "".join(f"if = {{\n\tlimit = {{ is_faction_leader = yes country_exists = {t} {t} = {{ is_in_faction = no is_subject = no has_opinion = {{ target = TUR value > 20 }} }} }}\n\tadd_to_faction = {t}\n}}\n" for t in ("SYR", "IRQ", "LEB", "EGY")), ["esitler_masasi"],
     kosul_=kosul("ulku", 100) + kosul("gecim", 45, False) + "NOT = { has_country_flag = t45_agabey }", sure=10)

O("t45.88", "Ülkü: Sürgündeki Ev", "Kalfa Mürüvvet Hanım yetmiş bir yaşında. 1924'te sarayın kapısında kalmıştı. Yirmi bir yıldır Beşiktaş'ta bir odada bir anahtar saklıyor. Kapının kilidi çoktan değişti, biliyor.\\n\\n§YÜlküye Yürüyüş§! göstergesi açıldı. Bu yolun üç ayrı sonu var. En kısa olanı belki en büyüğü.", [
    ("Anahtarı parlat.", pp(30) + "hidden_effect = {\n\tcountry_event = { id = t45.218 days = 140 random_days = 60 }\n\tcountry_event = { id = t45.219 days = 420 random_days = 90 }\n}\n", 10)], YAZ, {
    "n": "İmparatorluklar biter, alışkanlıkları kalır. Özlenen çoğu zaman devletin kendisi değil, o devlette genç olmaktır.",
    "k": "Halifelik bir aile meselesi değildi, egemenliğin kime ait olduğu meselesiydi. O mesele 1924'te bitti.",
    "m": "Altı yüz yıllık bir ailenin son ferdine bir mezar yeri çok görüldü.",
    "t": "Hanedan bizi Türk olduğumuz için değil, tebaa olduğumuz için severdi.",
    "s": "Sarayın anahtarı saklanmış. Saray için vergi verenin anahtarı hiç olmadı."})
O("t45.217", "Hangi Aile?", "İki mektup geldi. Ahmed Nihad'ınki titrek bir yazıyla: “Gömüleceğim yeri görmek isterim.” Ömer Faruk'unki daktiloyla: “Reislik meselesi halledilmeden hiçbir adım atılmamalıdır.” Kızları Mısır sarayına gelin gitti, arkasında Kahire var. (Mektuplar kurgudur.)", [
    ("Ahmed Nihad. Meşru olan o.", ulku(8) + ist(0.01), 6),
    ("Ömer Faruk. Arkasında bir devlet var.", bayrak("t45_omer_faruk") + ulku(6) + varsa("EGY", opinyon("EGY", "t45_ittifak")) + bati(3) + varsa("SYR", opinyon("SYR", "t45_gerginlik")), 4),
    ("İkisine de pasaport. Taht yok.", bayrak("t45_taht_yok") + ulku(12) + subay(-10) + rejim(0.05), 6)], YAZ, {
    "n": "Devleti olmayan bir hanedanın bölünecek tek şeyi unvanıdır. Onu da bölerler."})
O("t45.218", "Padişahçılık Önergesi", "Bir Halk Partisi milletvekili kürsüde: “Padişahçılığa karşı yeni bir kanun lazım.” Yasak 1923'ten beri zaten var. Dinleyici locasında Mürüvvet Hanım kimseyi tanımıyor, herkes ona bakıyor.", [
    ("Yaşlı kadına sandalye getirin. Önerge düşsün.", ulku(12) + pp(-50) + rejim(0.04), 6), ("Önerge geçsin, biz bekleriz.", ulku(-10) + pp(40) + subay(-5), 4)], MEC)
O("t45.219", "Şam'dan Bir Cevap", "Suriyeli gazetecinin yazısı kısa: “Dedem İstanbul'a vergi verirdi, babam İstanbul'a karşı savaştı. Ben İstanbul'la konuşmaya hazırım. Hangi sıfatla çağrılıyorum?”", [
    ("Komşu ve eşit.", ulku(14) + varsa("SYR", opinyon("SYR", "t45_dostluk")) + pp(-30), 6),
    ("Küçük kardeş.", bayrak("t45_agabey") + ulku(-4) + sd(0.04) + varsa("SYR", opinyon("SYR", "t45_dusmanlik")) + varsa("IRQ", opinyon("IRQ", "t45_gerginlik")), 2)], P + "the_saadabad_pact", {
    "n": "Eski merkezin nostaljisi, eski çevrenin hatırasıyla nadiren aynı şeyi anlatır."})
O("t45.221", "Haydarabad'ın Son Günü", "Eylül 1948. Hint ordusu Haydarabad'a girdi, beş gün sürdü. Nizam'ın hazinesi artık Delhi'nin kayıtlarında. Dürrüşehvar'dan son bir zarf geldi, içinden para değil bir fotoğraf çıktı.", [("Fotoğrafı çerçeveleyin.", gecim(3) + ulku(3), 10)], YAZ)
O("t45.222", "Kadınlar Dönebilir", "16 Haziran 1952. Çıkan kanunla hanedanın kadınları Türkiye'ye dönebilecek. Erkekler için kapı hâlâ kapalı. Havaalanında bir kadın memura pasaportunu uzatıyor; doğum yeri hanesinde “Dolmabahçe” yazıyor.", [
    ("Hoş geldiniz hanımefendi.", ist(0.02) + bati(1), 12), ("Erkekler de gelsin.", ist(0.02) + rejim(0.03) + subay(4) + pp(-30), 3)], YAZ)
O("t45.225", "Anahtar", "Mürüvvet Hanım mezarlıkta. Kalabalık dağıldı. Çantasından anahtarı çıkardı, toprağın üstüne koydu, sonra vazgeçti, geri aldı. Yanındaki genç kız, sürgünde doğmuş bir torun, “Ne açıyor bu?” diye sordu.\\n\\n“Hiçbir şeyi,” dedi kadın. “Artık al, oyna.”", [("Kapı zaten açık.", ist(0.06) + pp(150), 10)], P + "upheaval_celebration")
O("t45.226", "Yeşil Pusula", "Mürüvvet Hanım'ı saraya davet ettiler. Anahtar hiçbir kapıya uymadı. Görevli, müze saatlerinin değiştiğini söyledi. Dışarıda öğrenciler “Cumhuriyet” diye bağırıyor. Kadın önce korktu, sonra seslerinin ne kadar genç olduğunu fark etti.\\n\\nHükümdar akşam o öğrencilerin serbest bırakılmasını rica etti. Karar onda değildi. Başbakan bıraktı.", [("Rica olundu.", pp(150) + ist(-0.02), 10)], P + "upheaval_celebration")
O("t45.227", "Beşinci Sandalye", "Konferans salonunda çayları Mürüvvet Hanım'ın yeğeni dağıtıyor. Iraklı delege şekersiz, Mısırlı üç şekerli, Suriyeli hiç istemiyor. Türkiye'nin teklifi bire karşı dörtle reddedildi.\\n\\nTürk delegesi bir süre masaya baktı. Sonra Suriyeliye döndü: “Siz olsanız nasıl yazardınız?” Suriyeli ilk kez çay istedi.", [("Bir bardak daha.", ist(0.05) + pp(150), 10)], P + "upheaval_celebration")
