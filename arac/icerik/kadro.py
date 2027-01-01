"""Ruhlar ve kişiler."""
from dsl import *
from icerik.ek_kisi import EK_KISI, EK_OZ
from icerik.kadro_kisi import KADRO_KISI, KADRO_OZ, KOMUTAN

fikir("t45_silah_altinda", "Silah Altında Bir Kuşak", "Savaş boyunca bir milyona yakın genç kışlada tutuldu. Sınır güvende, ama tarlada erkek kalmadı, bütçenin çoğu askere gidiyor. Her ay Sovyet Baskısı'nı biraz azaltır, Geçim Sıkıntısı'nı artırır.", "generic_reserve_divisions",
      "conscription = 0.01\narmy_org_factor = 0.05\nconsumer_goods_factor = 0.05\nproduction_speed_buildings_factor = -0.15\nmonthly_population = -0.05")
fikir("t45_yarim_terhis", "Kademeli Terhis", "Yaşlı tertipler evine dönüyor, sınır birlikleri yerinde.", "generic_neglected_military", "conscription = 0.005\nconsumer_goods_factor = 0.02\nproduction_speed_buildings_factor = -0.05")
fikir("t45_terhis", "Köyüne Dönen Mehmetçik", "Kışlalar boşaldı, harman kalabalık.", "generic_agrarian_society", "production_speed_buildings_factor = 0.05\nmonthly_population = 0.1\nmobilization_speed = -0.1")
fikir("t45_milli_sef", "Millî Şef", "İsmet İnönü 1938 kurultayından beri partinin değişmez başkanı, devletin tek sesi.", "TUR_ismet_inonu", "political_power_gain = 0.15\nneutrality_drift = 0.02\ndrift_defence_factor = 0.2")
fikir("t45_koy_enstituleri", "Köy Enstitüleri", "Köyden alınan çocuk, kendi yaptığı okulda öğretmen, yapıcı ve tarımcı olup köye dönüyor. Yücel'in imzası, Tonguç'un emeği.", "generic_agrarian_society", "research_speed_factor = 0.04\nproduction_speed_buildings_factor = 0.03\nmonthly_population = 0.05")
fikir("t45_koy_enstituleri_2", "Her Köye Bir Öğretmen", "Enstitüler kapatılmadı, çoğaldı. Mandolin sesi artık Kars'tan Edirne'ye duyuluyor.", "generic_agrarian_society", "research_speed_factor = 0.08\nproduction_speed_buildings_factor = 0.08\nmonthly_population = 0.1")
fikir("t45_karneli_yillar", "Karneli Yıllar", "Ekmek karnesi, Varlık Vergisi, Toprak Mahsulleri Vergisi. Hükümet bunları geçici saydı, halk unutmadı.", "generic_economic_crisis", "stability_factor = -0.05\ndemocratic_drift = 0.03\npolitical_power_factor = -0.05")
fikir("t45_aktif_tarafsizlik", "Savaş Dışı Kalmanın Bedeli", "Şubat 1945'te Almanya'ya kâğıt üstünde savaş ilan edildi, San Francisco'ya yetişildi. Ama müttefikler Ankara'nın geç kaldığını unutmuş değil.", "generic_flexible_foreign_policy", "trade_opinion_factor = -0.1\narmy_core_defence_factor = 0.05")
fikir("t45_yorgun_dunya", "Savaş Yorgunu Dünya", "Kimse yeni bir savaş istemiyor.", "generic_morale_bonus", "stability_factor = 0.02", "rule = {\n\tcan_not_declare_war = yes\n}")
fikir("t45_yaralarini_saran_dev", "Yaralarını Saran Dev", "Yirmi milyondan fazla ölü, yıkılmış bin yedi yüz şehir ve hâlâ dünyanın en büyük kara ordusu.", "generic_communist_army", "consumer_goods_factor = 0.1\nsupply_consumption_factor = 0.1")
fikir("t45_truman_yardimi", "Truman Yardımı", "Limana inen kamyonlar, traktörler, askerî danışmanlar ve ince harfli bir anlaşma metni.", "generic_license_production", "production_speed_buildings_factor = 0.1\narmy_org_factor = 0.05\nsupply_consumption_factor = -0.05\ntrade_opinion_factor = 0.1")
fikir("t45_marshall", "Marshall Planı", "Traktör, kredi, karayolu. Tarla büyüyor, dışa bağımlılık da.", "generic_agrarian_reform", "production_speed_buildings_factor = 0.15\nconsumer_goods_factor = -0.03\nlocal_resources_factor = 0.1")
fikir("t45_devletcilik", "Yeniden Planlı Devletçilik", "Kadro kuşağının hazırladığı 1946 planı raftan iniyor: Zonguldak, Karabük, Ereğli.", "generic_central_management", "industrial_capacity_factory = 0.1\nproduction_speed_buildings_factor = 0.1\nconsumer_goods_factor = 0.02")
fikir("t45_liberal", "Her Mahallede Bir Milyoner", "Devlet çekilsin, girişimci yürüsün. Vehbi Koç'un ampul fabrikası, Bayar'ın bankası, Hilton'un camları.", "generic_economic_increase", "consumer_goods_factor = -0.05\ntrade_opinion_factor = 0.15\nproduction_speed_buildings_factor = 0.05\nstability_factor = -0.02")
fikir("t45_toprak", "Toprak İşleyenin", "Çiftçiyi Topraklandırma Kanunu on yedinci maddesiyle birlikte uygulanıyor. Tapusu olmayan köylünün artık tapusu var.", "generic_agrarian_reform", "monthly_population = 0.1\nstability_factor = 0.05\nconsumer_goods_factor = -0.02")
fikir("t45_abd_egitimi", "Amerikan Talimnamesi", "Prusya ekolüyle yetişmiş subaylar artık Fort Leavenworth'ün diliyle konuşuyor.", "generic_infantry_bonus", "army_attack_factor = 0.05\nplanning_speed = 0.1\narmy_org_factor = 0.05\nexperience_gain_army_factor = 0.1")
fikir("t45_erzurum_hatti", "Erzurum Hattı", "1877'nin tabyaları yeniden beton görüyor. Aziziye, Mecidiye, Palandöken.", "generic_fortify_the_borders", "army_core_defence_factor = 0.15\nmax_dig_in = 10\ndig_in_speed_factor = 0.2")
fikir("t45_nato", "Kuzey Atlantik'in Güneydoğu Ucu", "Korucusu bol, sözü az bir üyelik. Ama Erzurum artık yalnız değil.", "generic_shield_against_communism", "army_core_defence_factor = 0.1\nstability_factor = 0.05\nresearch_speed_factor = 0.05")
fikir("t45_sovyet_ustleri", "Boğaz'daki Sovyet Üsleri", "Anadolu Kavağı'nda kızıl bayraklı bir iskele var. Kimse o yöne bakmıyor.", "generic_deal_with_the_devil", "stability_factor = -0.1\nwar_support_factor = -0.1\ncommunism_drift = 0.03\npolitical_power_factor = -0.1")
fikir("t45_ucuncu_yol", "İki Blok Arasında", "Ne Washington ne Moskova. Belgrad, Tahran, Kahire ve Delhi ile konuşan bir Ankara.", "generic_flexible_foreign_policy", "trade_opinion_factor = 0.2\ndrift_defence_factor = 0.3\npolitical_power_factor = 0.05")
fikir("t45_sansur", "Örfî İdare", "İstanbul'da sıkıyönetim sürüyor. Gazeteler bir telefonla kapanıyor.", "generic_oppression", "drift_defence_factor = 0.3\npolitical_power_factor = 0.05\nresearch_speed_factor = -0.04\nstability_factor = -0.03")
fikir("t45_hileli_sandik", "Açık Oy, Gizli Sayım", "1946'nın sandıkları sayılır sayılmaz yakıldı. Kazanan hükümet oldu, meşruiyet kaybetti.", "generic_democratic_opposition", "stability_factor = -0.1\ndemocratic_drift = 0.08\npolitical_power_factor = -0.1")
fikir("t45_beyin_gocu", "Kürsüsü Boş Fakülte", "Boratav, Boran, Berkes, Başoğlu. Dil ve Tarih-Coğrafya'nın en parlak odaları kilitli.", "generic_purge", "research_speed_factor = -0.06")
fikir("t45_olimpiyat", "Londra 1948'in Aslanları", "Yaşar Doğu, Celal Atik, Gazanfer Bilge, Nasuh Akar, Mehmet Oktav, Ahmet Kireççi. Altı altın, hepsi minderden.", "generic_morale_bonus", "stability_factor = 0.05\nwar_support_factor = 0.05")
fikir("t45_havacilik", "Yerli Kanatlar", "Hürkuş'un çizimleri, Demirağ'ın hangarları, Etimesgut'un tezgâhları aynı plan altında.", "generic_air_bonus", "production_factory_max_efficiency_factor = 0.05\nexperience_gain_air_factor = 0.1\nresearch_speed_factor = 0.02")
fikir("t45_kore", "Kunuri'den Dönenler", "Tugay Kore'de çok kayıp verdi, çok ün kazandı.", "generic_infantry_bonus", "experience_gain_army_factor = 0.15\narmy_attack_factor = 0.03\nwar_support_factor = 0.05")
fikir("t45_gocmenler", "Trenle Gelen Akrabalar", "Edirne garında bohçalar, Bulgaristan'dan gelen yüz bini aşkın insan. Önce yük, sonra güç.", "generic_manpower_bonus", "monthly_population = 0.15\nconsumer_goods_factor = 0.02")

# --- Yolların ruhları: başlangıç (mücadele) ve varış (ütopya) ---------------------------
YOL = {
    "aydinlanma": ("Aydınlanma Cumhuriyeti", "Kemalist ülkü: okuyan köy, çeviren memleket, Halkevi ışığı.", "Toprak ağaları, muhafazakâr taşra, boş hazine"),
    "demokrat": ("Söz Milletin", "Demokrat ülkü: sandıktan korkmayan devlet, cebi dolu köylü.", "Jandarma, vali, sonra da kendi çoğunluğunun sarhoşluğu"),
    "mukaddes": ("Büyük Doğu", "Muhafazakâr ülkü: maneviyatla kalkınan, geçmişiyle barışık bir nizam.", "163. madde, kapatılan dergiler, laik ordu ve üniversite"),
    "turan": ("Kızılelma", "Türkçü ülkü: Adriyatik'ten Çin Seddi'ne soydaşların birliği.", "Tabutluklar, tedirgin komşular ve Kızıl Ordu"),
    "sosyalist": ("Halk Devleti", "Sol ülkü: toprağın ve fabrikanın emekçide, sözün herkeste olduğu Türkiye.", "Polis, hapishane ve Moskova'nın gölgesi"),
    "demirag": ("Göklerin Cumhuriyeti", "Liberal ve doğucu ülkü: kendi uçağını yapan, doğunun öğrencisini okutan ülke.", "Örgütsüzlük, devletçi bürokrasi, İngiltere"),
    "devlet": ("Disiplinli Cumhuriyet", "Millî Şef ülküsü: dağılmayan, şaşmayan, kimseye muhtaç olmayan devlet.", "Yorgun halk, susan aydın, Batı'nın soğuyan yüzü"),
}
fikir("t45_yol_aydinlanma", "Köyden Yükselen Ses", "Tonguç'un öğretmenleri köyde ağayla, kasabada eşrafla, Ankara'da bütçeyle boğuşuyor.", "generic_research_bonus", "research_speed_factor = 0.03\nstability_factor = -0.03\nproduction_speed_buildings_factor = 0.05")
fikir("t45_yol_demokrat", "Demirkırat", "Köylü partinin adını böyle söylüyor. Kahvede, harmanda, minibüste hep o konuşuluyor.", "generic_democratic_drift_bonus", "democratic_drift = 0.08\npolitical_power_factor = -0.05\nstability_factor = 0.03")
fikir("t45_yol_mukaddes", "Minareden Matbaaya", "Kapanıp açılan dergiler, kısık sesle konuşulan kırgınlıklar, duvarda Mareşal'in resmi.", "generic_pp_unity_bonus", "democratic_drift = 0.05\nstability_factor = 0.03\nresearch_speed_factor = -0.03")
fikir("t45_yol_turan", "Bozkurt Uyanıyor", "Dergiler, and içmeler, harita başında geçen geceler.", "generic_fascism_rising", "fascism_drift = 0.08\nwar_support_factor = 0.1\ntrade_opinion_factor = -0.2\nstability_factor = -0.05")
fikir("t45_yol_sosyalist", "Örgütlenen Emek", "Tütün işçisi, liman hamalı, matbaa mürettibi. Hepsinin cebinde aynı bildiri.", "generic_communism_drift_bonus", "communism_drift = 0.08\nindustrial_capacity_factory = 0.03\nstability_factor = -0.05")
fikir("t45_yol_devlet", "Değişmez Nizam", "Muhalefet kapandı, devlet kaldı.", "TUR_ismet_inonu", "neutrality_drift = 0.08\npolitical_power_factor = 0.1\nresearch_speed_factor = -0.03")
fikir("t45_utopya_aydinlanma", "Canlanan Anadolu", "Altmış enstitü, dağıtılmış toprak, köyden gelen mühendis. Bedeli: okulu köylüye zorla yaptırma dönemi bitti, inşaat yavaşladı.", "generic_research_bonus", "research_speed_factor = 0.15\nstability_factor = 0.12\nproduction_speed_buildings_factor = -0.05\nmonthly_population = 0.1")
fikir("t45_utopya_demokrat", "Söz Milletin", "İktidar sandıkta el değiştirdi, ertesi sabah dükkânlar her zamanki saatte açıldı. Bedeli: özgür basın ve grev hakkı artık sana karşı.", "generic_constitutional_guarantees", "stability_factor = 0.2\nconsumer_goods_factor = -0.08\ntrade_opinion_factor = 0.25\npolitical_power_factor = -0.1")
fikir("t45_utopya_mukaddes", "Vicdan Hürriyeti", "Ezan, din eğitimi ve jandarma derdi anayasanın içinde çözüldü. Bedeli: Büyük Doğu'yu sonuna kadar isteyenler bunu ihanet sayıyor.", "generic_pp_unity_bonus", "stability_factor = 0.18\nmonthly_population = 0.1\nconsumer_goods_factor = -0.03\npolitical_power_factor = -0.1")
fikir("t45_utopya_turan", "Kızılelma", "Bakü'de Türkiye bayrağı, Ankara'da yorgun bir zafer. Soya göre kurulan devlet, soyu sorulan herkesi kaybediyor: Kürt, Ermeni, Rum, Yahudi, Arnavut, Çerkes. Yönetilmesi çok zor bir imparatorluk.", "generic_fascism_rising", "army_attack_factor = 0.1\nconscription_factor = 0.15\nwar_support_factor = 0.15\nstability_factor = -0.25\nresearch_speed_factor = -0.15\ntrade_opinion_factor = -0.5")
fikir("t45_utopya_sosyalist", "Halk Devleti", "Büyük toprak köylünün, büyük sanayi milletin, küçük dükkân sahibinin. İki blok da bu ülkeye şüpheyle bakıyor. Bedeli: yabancı sermaye kapıyı çalmıyor.", "generic_local_self_management", "industrial_capacity_factory = 0.15\nproduction_factory_max_efficiency_factor = 0.1\nresearch_speed_factor = 0.05\nstability_factor = 0.1\ntrade_opinion_factor = -0.2")
fikir("t45_utopya_devlet", "Disiplinli Cumhuriyet", "Trenler dakik, sınırlar sessiz, meclis oybirliğiyle. Bir ses eksik, ama kimse hangisi olduğunu söylemiyor.", "TUR_ismet_inonu", "political_power_gain = 0.5\nstability_factor = -0.1\narmy_core_defence_factor = 0.15\nindustrial_capacity_factory = 0.15\nresearch_speed_factor = -0.1")

# --- Kişiler ------------------------------------------------------------------------------
OZ = {  # kişi özelliği: (ad, etkiler)
    "yucel": ("Hümanist Maarifçi", "research_speed_factor = 0.06"), "tonguc": ("Köyün Öğretmeni", "production_speed_buildings_factor = 0.06\nmonthly_population = 0.05"),
    "saracoglu": ("Tecrübeli Hariciyeci", "political_power_factor = 0.1\ntrade_opinion_factor = 0.05"), "peker": ("Otoriter Kemalist", "political_power_factor = 0.15\nneutrality_drift = 0.03\nstability_factor = -0.03"),
    "saka": ("Uzlaştırıcı Maliyeci", "stability_factor = 0.05\nconsumer_goods_factor = -0.01"), "gunaltay": ("Tarihçi Başvekil", "stability_factor = 0.05\ndemocratic_drift = 0.02"),
    "bayar": ("İzmir'in Galip Hocası", "democratic_drift = 0.05\nproduction_speed_buildings_factor = 0.05"), "menderes": ("Aydınlı Hatip", "democratic_drift = 0.06\npolitical_power_factor = 0.05"),
    "koprulu": ("Ordinaryüs Profesör", "research_speed_factor = 0.04\ndemocratic_drift = 0.03"), "koraltan": ("Meclis Kurdu", "political_power_factor = 0.08"),
    "cakmak": ("Mareşal", "army_core_defence_factor = 0.05\nwar_support_factor = 0.05"), "bolukbasi": ("Kırşehir'in Sesi", "democratic_drift = 0.04\nstability_factor = 0.02"),
    "nazim": ("Romantik Devrimci", "communism_drift = 0.06\nwar_support_factor = 0.03"), "esatadil": ("Sendikacı Avukat", "communism_drift = 0.04\nindustrial_capacity_factory = 0.03"),
    "husnu": ("Doktor", "communism_drift = 0.06\npolitical_power_factor = 0.05"), "sertel": ("Görüşler Dergisi", "communism_drift = 0.03\ndemocratic_drift = 0.03"),
    "sabahattin": ("Sırça Köşk", "drift_defence_factor = 0.1\ncommunism_drift = 0.03"), "boran": ("Toplumbilimci", "research_speed_factor = 0.03\ncommunism_drift = 0.02"),
    "atsiz": ("Bozkurtların Yazarı", "fascism_drift = 0.06\nwar_support_factor = 0.08"), "togan": ("Başkurt Âlim", "fascism_drift = 0.03\nresearch_speed_factor = 0.03"),
    "turkes": ("Genç Üsteğmen", "army_attack_factor = 0.03\nfascism_drift = 0.04"), "sancar": ("Edebiyat Hocası", "fascism_drift = 0.04\ndrift_defence_factor = 0.05"),
    "necipfazil": ("Büyük Doğu", "democratic_drift = 0.03\nwar_support_factor = 0.05"), "topcu": ("Hareket Felsefesi", "stability_factor = 0.05"), "akseki": ("Âlim ve İdareci", "stability_factor = 0.06"),
    "demirag": ("Demiryolu Kralı", "production_speed_buildings_factor = 0.08"), "aydemir": ("Kadro'nun Kalemi", "industrial_capacity_factory = 0.05"), "aran": ("Cesur Planlamacı", "production_speed_buildings_factor = 0.04\nindustrial_capacity_factory = 0.03"),
    "nihaterim": ("Genç Hukukçu", "political_power_factor = 0.05\nstability_factor = 0.03"), "sarper": ("Molotov'un Karşısındaki Adam", "trade_opinion_factor = 0.08\ndrift_defence_factor = 0.1"),
    "acikalin": ("Hariciyenin Hafızası", "trade_opinion_factor = 0.12"), "halide": ("Ateşten Gömlek", "democratic_drift = 0.03\nwar_support_factor = 0.04"), "hurkus": ("İnatçı Tayyareci", "experience_gain_air_factor = 0.1"),
    "aybar": ("Hür", "communism_drift = 0.03\ndrift_defence_factor = 0.1"), "nesin": ("Markopaşa", "stability_factor = 0.03\ncommunism_drift = 0.02"), "koc": ("Ankaralı Bakkal", "consumer_goods_factor = -0.03"),
}
OZ.update(EK_OZ); OZ.update(KADRO_OZ)
for k, (a, _) in OZ.items(): loc("t45_oz_" + k, a)
LT = {"inonu": ("Lozan'dan Kalan Adam", "political_power_factor = 0.1\ntrade_opinion_factor = 0.1"), "l_peker": ("Kürsüden Gelen Gök Gürültüsü", "political_power_factor = 0.2\nstability_factor = -0.05"),
      "l_bayar": ("Komitacıdan Cumhurbaşkanına", "production_speed_buildings_factor = 0.1\nstability_factor = 0.05"), "l_cakmak": ("Son Mareşal", "army_core_defence_factor = 0.1\nstability_factor = 0.05"),
      "l_esatadil": ("Hürriyetçi Sosyalist", "industrial_capacity_factory = 0.05\nstability_factor = 0.05"), "l_husnu": ("Eski Tüfek", "political_power_factor = 0.1\ncommunism_drift = 0.05"),
      "l_atsiz": ("Ruh Adam", "war_support_factor = 0.1\narmy_attack_factor = 0.05"), "l_turkes": ("İhtilalci Subay", "army_org_factor = 0.05\npolitical_power_factor = 0.1"), "l_yucel": ("Hümanist Cumhurbaşkanı", "research_speed_factor = 0.1\nstability_factor = 0.05"),
      "l_karabekir": ("Yetimlerin Paşası", "army_core_defence_factor = 0.08\nresearch_speed_factor = 0.03"), "l_hbayur": ("Dipnotlu Başkan", "drift_defence_factor = 0.15\nstability_factor = 0.04"),
      "l_killigil": ("Bakü'nün Fatihi", "army_attack_factor = 0.05\nindustrial_capacity_factory = 0.05\nstability_factor = -0.05"), "l_nihad": ("Rıhtımda Bekleyen", "stability_factor = 0.06\npolitical_power_factor = -0.05"),
      "l_omerfaruk": ("Kahire'nin Akrabası", "trade_opinion_factor = 0.15\nstability_factor = -0.02"), "l_belen": ("Kışladan Gelen General", "army_org_factor = 0.05\nstability_factor = -0.03"),
      "l_necipfazil": ("Başyüce", "political_power_factor = 0.1\nwar_support_factor = 0.1")}
for k, (a, _) in LT.items(): loc("t45_oz_" + k, a)
yaz("common/country_leader/t45_ozellikler.txt", "leader_traits = {\n" + "\n".join(f"\tt45_oz_{k} = {{\n\t\trandom = no\n{gir(m, 2)}\n\t}}" for k, (_, m) in {**OZ, **LT}.items()) + "\n}")

# ad, portre(küçük), özellik, bedel, görünürlük koşulu, tanıtım
BAY = lambda f: f"has_country_flag = {f}"
KISI = [
    ("yucel", "Hasan Âli Yücel", "GFX_idea_europe_generic_1", 100, "NOT = { has_country_flag = t45_yucel_gitti }", "Maarif Vekili. Dünya klasiklerini Türkçeye çevirten Tercüme Bürosu, Köy Enstitüleri ve Devlet Konservatuvarı onun döneminin eseri."),
    ("tonguc", "İsmail Hakkı Tonguç", "GFX_idea_europe_generic_2", 100, "NOT = { has_country_flag = t45_yucel_gitti }", "İlköğretim Genel Müdürü, enstitülerin mimarı. Öğrencileri ona “Tonguç Baba” diyor."),
    ("saracoglu", "Şükrü Saracoğlu", "GFX_idea_tur_sukru_saracoglu", 100, "", "1942'den beri başbakan. Savaş boyunca Berlin, Londra ve Moskova arasında ip cambazlığı yaptı."),
    ("peker", "Recep Peker", "GFX_idea_europe_generic_3", 150, "", "Partinin eski genel sekreteri. Demokrasiyi bir zaaf, muhalefeti bir hastalık sayıyor."),
    ("saka", "Hasan Saka", "GFX_idea_tur_hasan_saka", 120, "", "Trabzonlu iktisatçı, San Francisco'daki Türk heyetinin başkanı."),
    ("gunaltay", "Şemsettin Günaltay", "GFX_idea_europe_generic_4", 120, "date > 1947.1.1", "Medreseli tarihçi. Hem laikliği hem ilahiyatı savunabilen ender CHP'li."),
    ("nihaterim", "Nihat Erim", "GFX_idea_europe_generic_5", 100, "", "Otuz üç yaşında profesör. İnönü'nün demokrasi dosyasını tutan genç hukukçu."),
    ("sarper", "Selim Sarper", "GFX_idea_europe_generic_6", 100, "", "Moskova büyükelçisi. 7 Haziran'da Molotov'un taleplerini ilk duyan kişi."),
    ("acikalin", "Cevat Açıkalın", "GFX_idea_europe_generic_1", 100, "", "Hariciyenin az tanınan beyni. Dönemin bütün büyük pazarlıklarında adı var."),
    ("aran", "Selim Sırrı... ", "", 0, "", ""),
    ("aydemir", "Şevket Süreyya Aydemir", "GFX_idea_tur_sevket_sureyya_aydemir", 120, "", "Turancı, komünist, sonra Kadrocu. Suyu hep arıyor."),
    ("bayar", "Celâl Bayar", "GFX_idea_tur_celal_bayar", 150, BAY("t45_dp_kuruldu"), "Atatürk'ün son başbakanı, İş Bankası'nın kurucusu, Dörtlü Takrir'in ilk imzası."),
    ("menderes", "Adnan Menderes", "GFX_idea_tur_adnan_menderes", 150, BAY("t45_dp_kuruldu"), "Aydınlı toprak sahibi. Toprak kanununa itirazıyla parladı."),
    ("koprulu", "Fuad Köprülü", "GFX_idea_europe_generic_2", 120, BAY("t45_dp_kuruldu"), "Türk edebiyatı tarihinin kurucusu. Kürsüden muhalefete geçti."),
    ("koraltan", "Refik Koraltan", "GFX_idea_europe_generic_3", 100, BAY("t45_dp_kuruldu"), "Takrir'in dördüncü imzası. İlk Meclis'ten beri milletvekili."),
    ("cakmak", "Mareşal Fevzi Çakmak", "GFX_idea_tur_fevzi_cakmak", 150, "date < 1950.4.10", "1944 başına kadar uzun yıllar Genelkurmay Başkanı. 1944'te emekli edildi, gönlü kırık."),
    ("bolukbasi", "Osman Bölükbaşı", "GFX_idea_europe_generic_4", 100, BAY("t45_dp_kuruldu"), "Kırşehirli genç müfettiş. Mikrofonsuz meydan doldurur."),
    ("halide", "Halide Edib Adıvar", "GFX_idea_tur_halide_edib_adivar", 120, "", "Sultanahmet'in onbaşısı, İngiliz edebiyatı profesörü. 1950'de DP listesinden bağımsız milletvekili seçildi."),
    ("nazim", "Nâzım Hikmet", "GFX_idea_tur_nazim_hikmet", 150, BAY("t45_nazim_ozgur"), "Yirmi sekiz yıla mahkûm edildi, Bursa Cezaevi'nde Memleketimden İnsan Manzaraları'nı yazdı."),
    ("esatadil", "Esat Adil Müstecaplıoğlu", "GFX_idea_europe_generic_5", 120, BAY("t45_sol_yasal"), "Eski savcı. 14 Mayıs 1946'da Türkiye Sosyalist Partisi'ni kurdu. Balıkesir Halkevi'nin de kurucusu."),
    ("husnu", "Dr. Şefik Hüsnü Değmer", "GFX_idea_TUR_sefik_husnu", 120, BAY("t45_sol_yasal"), "TKP'nin tarihî önderi, 1946'da yasal partiyi kuran hekim."),
    ("sertel", "Zekeriya ve Sabiha Sertel", "GFX_idea_europe_generic_6", 100, "NOT = { has_country_flag = t45_tan_basildi }", "Tan gazetesinin sahipleri. Sabiha Sertel'in köşesi hükümetin sabah kâbusu."),
    ("sabahattin", "Sabahattin Ali", "GFX_idea_europe_generic_1", 100, "NOT = { has_country_flag = t45_sabahattin_oldu }", "Kuyucaklı Yusuf'un, Kürk Mantolu Madonna'nın yazarı. Almanca öğretmeni, dramaturg, mahpus."),
    ("nesin", "Aziz Nesin ve Rıfat Ilgaz", "GFX_idea_europe_generic_2", 80, "has_country_flag = t45_markopasa", "Markopaşa kadrosu. “Toplatılmadığı zamanlarda çıkar.”"),
    ("boran", "Behice Boran", "GFX_idea_europe_generic_3", 100, "NOT = { has_idea = t45_beyin_gocu }", "Michigan'dan doktoralı toplumbilimci. Manisa köylerini ev ev gezdi."),
    ("aybar", "Mehmet Ali Aybar", "GFX_idea_europe_generic_4", 100, "", "Devletler hukuku doçenti, eski millî atlet. Hür ve Zincirli Hürriyet gazetelerini çıkardı."),
    ("atsiz", "Hüseyin Nihal Atsız", "GFX_idea_tur_nihal_atsiz", 150, BAY("t45_turkcu_serbest"), "Başbakana açık mektup yazan öğretmen. Ordudan bir, öğretmenlikten iki kez atıldı."),
    ("togan", "Zeki Velidi Togan", "GFX_idea_tur_zeki_velidi_togan", 120, BAY("t45_turkcu_serbest"), "Başkurdistan'ın eski başkanı, Lenin'le pazarlık etmiş bir tarihçi."),
    ("turkes", "Üsteğmen Alparslan Türkeş", "GFX_idea_europe_generic_land_1", 120, BAY("t45_turkcu_serbest"), "1944 davasının subay sanıklarından. Lefkoşa doğumlu."),
    ("sancar", "Nejdet Sancar", "GFX_idea_tur_nejdet_sancar", 80, BAY("t45_turkcu_serbest"), "Atsız'ın kardeşi, edebiyat öğretmeni, davanın öteki sanığı."),
    ("necipfazil", "Necip Fazıl Kısakürek", "GFX_idea_europe_generic_5", 120, "", "Kaldırımlar şairi, Büyük Doğu'nun sahibi. Dergisi en çok kapatılan adam."),
    ("topcu", "Nurettin Topçu", "GFX_idea_europe_generic_6", 100, "", "Sorbonne'da ahlak felsefesi doktorası yapan ilk Türk. Hareket dergisinde Anadoluculuğu yazıyor."),
    ("akseki", "Ahmet Hamdi Akseki", "GFX_idea_europe_generic_1", 100, "", "Diyanet'in ikinci adamı, 1947'den sonra reisi. Cumhuriyetin en çok okunan ilmihalini yazdı."),
    ("demirag", "Nuri Demirağ", "GFX_idea_tur_nuri_demirag", 150, "", "Bin kilometreyi aşkın demiryolu yaptı, uçak fabrikası kurdu, devlet almayınca parti kurdu."),
    ("hurkus", "Vecihi Hürkuş", "GFX_idea_tur_vecihi_hurkus", 80, "", "İlk Türk uçağını yapan, izinsiz uçtuğu için cezalandırılan tayyareci."),
    ("koc", "Vehbi Koç", "GFX_idea_europe_generic_2", 120, "", "Ankaralı tüccar. General Electric'le ampul fabrikası kurmanın peşinde."),
]
KISI = [k for k in KISI if k[0] != "aran"]; OZ.pop("aran"); KISI += EK_KISI + KADRO_KISI
c = ["characters = {"]
for k, ad, res, bedel, gor, acik in KISI:
    loc("T45_" + k, ad); loc("T45_" + k + "_desc", acik)
    loc("T45_d_" + k, ad); loc("T45_d_" + k + "_desc", acik)
    c.append(f"""	T45_{k} = {{
		name = T45_{k}
		portraits = {{ army = {{ small = "{res}" }} }}
		advisor = {{
			slot = political_advisor
			idea_token = T45_d_{k}
			allowed = {{ original_tag = TUR }}
			visible = {{
				has_global_flag = t45_active
				has_country_flag = t45_ac_{k}
{gir(gor, 4) if gor else ''}
			}}
			desc = T45_{k}_desc
			cost = {bedel}
			traits = {{ t45_oz_{k} }}
			ai_will_do = {{ factor = 1 }}
		}}
	}}""")
# Liderler: rol, bu senaryo başladıktan sonra eklenir; eski senaryolara dokunmaz
GENEL = "GFX_Portrait_Europe_Generic_"
LDR = {  # ad: (karakter, ideoloji türü, portre, açıklama)
    "inonu": ("İsmet İnönü", "despotism", "GFX_portrait_TUR_ismet_inonu", "inonu", "Garp Cephesi'nin komutanı, Lozan'ın başdelegesi, Millî Şef. Ülkeyi savaşa sokmadı. Şimdi kendi kurduğu düzeni kendi eliyle açıp açmayacağına karar verecek."),
    "peker_l": ("Recep Peker", "oligarchism", GENEL + "3", "l_peker", "Parti ile devletin birleşmesini isteyen adam, sonunda ikisinin de başında."),
    "yucel_l": ("Hasan Âli Yücel", "centrism", GENEL + "1", "l_yucel", "Dünyanın büyük kitaplarını köylünün de okuyabileceğine inanan bakan. Şimdi bu inancın bütçesini de kendisi bulmak zorunda."),
    "bayar_l": ("Celâl Bayar", "conservatism", GENEL + "2", "l_bayar", "Umurbeyli banka memuru, Galip Hoca, başvekil, muhalefet lideri, cumhurbaşkanı."),
    "cakmak_l": ("Mareşal Fevzi Çakmak", "conservatism", GENEL + "1", "l_cakmak", "Sakarya'nın mareşali. Millet Partisi'nin fahrî başkanı, muhafazakâr Anadolu'nun suskun umudu."),
    "necipfazil_l": ("Necip Fazıl Kısakürek", "conservatism", GENEL + "2", "l_necipfazil", "Büyük Doğu'nun İdeolocya Örgüsü'nü yazan şair, kâğıttaki devleti kurmaya kalkışıyor."),
    "esatadil_l": ("Esat Adil Müstecaplıoğlu", "marxism", GENEL + "3", "l_esatadil", "Moskova'dan emir almayan bir sosyalizmin mümkün olduğuna inanan eski savcı."),
    "husnu_l": ("Dr. Şefik Hüsnü Değmer", "stalinism", "GFX_portrait_TUR_sefik_husnu", "l_husnu", "Aydınlık'tan beri hareketin başında. Ömrünün on yılı hapiste geçti."),
    "atsiz_l": ("Hüseyin Nihal Atsız", "fascism_ideology", GENEL + "1", "l_atsiz", "Bozkurtların Ölümü'nü yazan adam, Bozkurtların dirilişini yönetiyor."),
    "turkes_l": ("Alparslan Türkeş", "fascism_ideology", GENEL + "2", "l_turkes", "Tabutluktan karargâha."),
}
LDR["basyuce_l"] = ("Necip Fazıl Kısakürek", "rexism", GENEL + "2", "l_necipfazil", "Kâğıttaki devletin Başyüce'si. Şairin susturulduğu yıllar bitti, susturduğu yıllar başladı.")
LDR["demirag_l"] = ("Nuri Demirağ", "liberalism", GENEL + "3", "demirag", "Demiryollarının müteahhidi, gökyüzünün meraklısı. Devletin fabrikadan çekilmesini, cumhurbaşkanını halkın seçmesini istiyor.")
LDR["killigil_l"] = ("Nuri Killigil", "despotism", GENEL + "2", "l_killigil", "1918'de Bakü'ye giren komutan, Enver Paşa'nın kardeşi, İstanbul'da silah fabrikatörü. Bu senaryoda yarım kalan seferin başında.")
LDR["karabekir_l"] = ("Kâzım Karabekir", "moderatism", GENEL + "3", "l_karabekir", "Doğu Cephesi'nin komutanı, yetimlerin paşası, 1925'in muhalifi. Kitabını yakan devletin bu senaryoda başında.")
LDR["cebesoy_l"] = ("Ali Fuat Cebesoy", "moderatism", GENEL + "1", "l_karabekir", "Karabekir'in sınıf arkadaşlarından, Millî Mücadele'nin ilk komutanlarından. Yetimlerin yolunu sürdürüyor.")
LDR["hbayur_l"] = ("Yusuf Hikmet Bayur", "conservatism", GENEL + "2", "l_hbayur", "İnkılap tarihçisi. Tarihini yazdığı devletin anayasasını da yazıyor.")
LDR["cakmakn_l"] = ("Mareşal Fevzi Çakmak", "despotism", GENEL + "1", "l_cakmak", "Emekli edildiği kapıdan kamyonlarla döndü.")
LDR["nihad_l"] = ("Ahmed Nihad Efendi", "moderatism", GENEL + "1", "l_nihad", "Beyrut'taki hanedan reisi. Hasta, yoksul. Bu senaryoda halk oyuyla döndü.")
LDR["omerfaruk_l"] = ("Ömer Faruk Efendi", "moderatism", GENEL + "3", "l_omerfaruk", "Son halifenin oğlu. Bu senaryoda Kahire'nin desteği ve halk oyuyla döndü.")
LDR["belen_l"] = ("Fahri Belen", "oligarchism", GENEL + "1", "l_belen", "Genç subayların aradığı general. Bu senaryoda teklifi kabul etti.")
le = []
for k, (ad, alt, res, oz, acik) in LDR.items():
    loc("T45_" + k, ad); loc("T45_" + k + "_hayat", acik)
    c.append(f'\tT45_{k} = {{\n\t\tname = T45_{k}\n\t\tportraits = {{ civilian = {{ large = "{res}" }} }}\n\t}}')
    le.append(f"""t45_lider_{k} = {{
	if = {{
		limit = {{ NOT = {{ has_country_flag = t45_rol_{k} }} }}
		set_country_flag = t45_rol_{k}
		add_country_leader_role = {{
			character = T45_{k}
			promote_leader = yes
			country_leader = {{
				ideology = {alt}
				expire = "1975.1.1.1"
				desc = T45_{k}_hayat
				traits = {{ t45_oz_{oz} }}
			}}
		}}
		else = {{ promote_character = {{ character = T45_{k} ideology = {alt} }} }}
	}}
}}""")
for n, (k, ad, be, sa, sv, pl, ik, oz, acik) in enumerate(KOMUTAN):
    loc("T45_" + k, ad); loc("T45_" + k + "_desc", acik)
    g = f"GFX_Portrait_Europe_Generic_land_{n % 5 + 1}"
    c.append(f'\tT45_{k} = {{\n\t\tname = T45_{k}\n\t\tportraits = {{ army = {{ large = "{g}" small = "{g}_small" }} }}\n\t\tcorps_commander = {{\n\t\t\ttraits = {{ {oz} }}\n\t\t\tskill = {be}\n\t\t\tattack_skill = {sa}\n\t\t\tdefense_skill = {sv}\n\t\t\tplanning_skill = {pl}\n\t\t\tlogistics_skill = {ik}\n\t\t\tvisible = {{ has_global_flag = t45_active }}\n\t\t}}\n\t}}')
c.append("}")
yaz("common/characters/t45_kadro.txt", "\n".join(c))
yaz("history/general/t45_kadro.txt", "every_possible_country = {\n\tlimit = { tag = TUR }\n" + "\n".join(f"\trecruit_character = T45_{k}" for k in [x[0] for x in KISI] + list(LDR) + [x[0] for x in KOMUTAN]) + "\n}")
ESKI = ["TUR_celal_bayar", "TUR_sefik_husnu", "TUR_fevzi_cakmak", "TUR_ismet_inonu", "TUR_adnan_menderes", "TUR_nihal_atsiz", "TUR_zeki_velidi_togan", "TUR_nejdet_sancar", "TUR_nazim_hikmet", "TUR_nuri_demirag", "TUR_nuri_demirag_prime_minister",
        "TUR_sukru_saracoglu", "TUR_sukru_saracoglu_prime_minister", "TUR_hasan_saka", "TUR_hilmi_uran", "TUR_fethi_okyar", "TUR_halide_edib_adivar", "TUR_sevket_sureyya_aydemir", "TUR_mehmet_recep_peker", "TUR_said_i_nursi",
        "TUR_mehmet_emin_yurdakul", "TUR_halife_abdulmecid_efendi", "TUR_mustafa_kemal_ataturk", "TUR_refik_saydam", "TUR_riza_nur", "TUR_vecihi_hurkus"]
yaz("common/scripted_effects/t45_kadro.txt", "\n".join(le) + "\nt45_kadroyu_kur = {\n\tt45_lider_cakmak_l = yes\n\tt45_lider_bayar_l = yes\n\tt45_lider_esatadil_l = yes\n\tt45_lider_atsiz_l = yes\n\tt45_lider_inonu = yes\n" +
    "\n".join(f"\tif = {{ limit = {{ has_character = {e} }} retire_character = {e} }}" for e in ESKI) + """
	activate_advisor = T45_d_saracoglu
	activate_advisor = T45_d_yucel
	set_party_name = { ideology = neutrality long_name = T45_chp_uzun name = T45_chp }
	set_party_name = { ideology = democratic long_name = T45_dp_uzun name = T45_dp }
	set_party_name = { ideology = communism long_name = T45_sol_uzun name = T45_sol }
	set_party_name = { ideology = fascism long_name = T45_turkcu_uzun name = T45_turkcu }
}
""")
for k, a, u in [("chp", "CHP", "Cumhuriyet Halk Partisi"), ("mkp", "MKP", "Milli Kalkınma Partisi"), ("dp", "Demokratlar", "Dörtlü Takrir Grubu ve Demokrat Parti"), ("sol", "Sol", "Yasadışı TKP ve sosyalist çevreler"), ("turkcu", "Türkçüler", "Türkçü dergiler ve gençlik çevreleri"),
                ("mp", "Millet Partisi", "Millet Partisi"), ("tsp", "TSP", "Türkiye Sosyalist Partisi"), ("tkp", "TKP", "Türkiye Komünist Partisi"), ("dg", "Doğan Güneş", "Doğan Güneş Partisi"), ("sark", "Şark Cephesi", "Şark Cephesi Cemiyeti"), ("hanedan", "Hanedan Dostları", "Taçlı Meclis Cemiyeti"), ("cunta", "Komite", "Genç Subaylar Komitesi"), ("bd", "Büyük Doğu", "Büyük Doğu Cemiyeti"), ("nobet", "Nöbet", "Mareşal'in Nöbeti")]:
    loc("T45_" + k, a); loc("T45_" + k + "_uzun", u)
