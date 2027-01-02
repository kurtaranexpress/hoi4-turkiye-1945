"""İlim ekranı: 1945-61 Türkiye'sinin iki yeni araştırma ağacı (Kalkınma ve Savunma).

Oyunun kendi ağaçları silinmez, sekmeleri sağa kayar. Savunma ağacındaki adımlar oyunun eski ağaçlarındaki karşılıklarını da açar
(ACAR sütunu), böylece arka plandaki ağaçlar kendiliğinden ilerler. Ağaçlar yalnız dikey çizgilidir: kutunun sağındaki yazı pencerede
sabit durur, yana giden çizgi yazının üstünden geçerdi.

Üç dosya oyunun 1.16.7 dosyasından üretilir ve depoya konmaz: interface/countrytechtreeview.gui, common/technology_tags/00_technology.txt.
"""
import os
import kaynak
from dsl import yaz, loc, gir, gecim, kurum, borc, itibar, bina, subay

KAL, SAV = "t45_kalkinma_folder", "t45_savunma_folder"
YIL = {KAL: [1945, 1946, 1948, 1950, 1953, 1956, 1959], SAV: [1945, 1947, 1950, 1952, 1955, 1958]}


def g(ad, n):
    from dsl import _g
    return _g(ad, n)


def sehirse(n): return "if = {\n\tlimit = { has_country_flag = t45_sehir_acik }\n" + gir(g("sehir", n)) + "\n}\n"
def ac(*t): return "hidden_effect = {\n\tset_technology = {\n" + "".join(f"\t\t{x} = 1\n" for x in t) + "\t\tpopup = no\n\t}\n}\n"


R, Y, ALT, S, PP, HALK, UR, KAY, TUK, HIZ = ("research_speed_factor", "production_speed_buildings_factor", "production_speed_infrastructure_factor", "stability_factor", "political_power_factor", "monthly_population",
                                     "industrial_capacity_factory", "local_resources_factor", "consumer_goods_factor", "production_factory_max_efficiency_factor")
# Her sütun: (başlık, [(kimlik, yıl sırası, ad, açıklama, değiştirici, etki, maliyet)]). Sırası 0 olan Haziran 1945'te bilinir.
# Açıklamada önce iş, sonra "Gerçekte" diye belgelenmiş karşılığı yazar.
AGAC = {KAL: [
    ("Toprak", [
        ("saban", 0, "Karasaban", "Ucunda demir, arkasında öküz, önünde iklim. Toprağı karıştırır, devirmez. Köyün çoğu hâlâ bununla sürüyor.", "", "", 1),
        ("pulluk", 1, "Pulluk ve Mibzer", "Toprağı deviren pulluk, tohumu sıraya dizen mibzer. Öküz aynı öküz, ekmek biraz daha fazla.", f"{HALK} = 0.02", gecim(-2), 1.5),
        ("traktor", 2, "Traktör", "Bir günde bir köyün bir haftası. Yedek parçası, mazotu ve açıkta kalan yarıcısı hesaba ayrıca yazılır.\\n\\nGerçekte 1948'de 1.756 traktör vardı, 1955'te 40.282.", f"{TUK} = -0.01", gecim(-2) + borc(2) + sehirse(2), 2),
        ("tohum", 3, "Islah Edilmiş Tohum", "Makine toprağı büyütür, tohum başağı. İstasyonun çuvalı köye varana kadar üç imza ister.", f"{HALK} = 0.03", gecim(-2), 1.5),
        ("gubre", 4, "Suni Gübre", "Yeni tarla açmadan daha çok ürün. Ekilecek boş toprak bittiğinde geriye bu kalıyor.", f"{TUK} = -0.01", gecim(-2) + borc(1), 2),
        ("sulama", 5, "Kanal ve Tava", "Yağmuru beklemeyen tarla. Kanalı devlet açar, içini temiz tutmak köye düşer, kavga da orada çıkar.", f"{HALK} = 0.03", gecim(-2) + g("dogu", -1), 2),
        ("erozyon", 6, "Toprağı Tutmak", "Her tepe sürülünce yamaç dereye indi. Teraslama, nadas, meraya dokunmama. En zor öğretilen iş, durmak.", f"{HALK} = 0.03\n{S} = 0.01", gecim(-2), 2)]),
    ("Su ve Elektrik", [
        ("santral", 0, "Şehir Santrali", "Her şehrin kendi makinesi, kendi voltajı, kendi kesintisi var. Köyde akşam, gaz lambası kadar sürer.", "", "", 1),
        ("rasat", 1, "Suyun Defteri", "Baraj betonla değil ölçüyle başlar. Nehrin yanında bir direk, bir cetvel, her sabah bir rakam yazan bir adam.\\n\\nElektrik İşleri Etüt İdaresi 1935'ten beri ölçüyordu.", f"{R} = 0.02", "", 1),
        ("termik", 2, "Havzanın Santrali", "Kömürü taşımak yerine, kömürün başında yakıp elektriği taşımak.\\n\\nGerçekte Çatalağzı Santrali 1948'de çalışmaya başladı.", f"{UR} = 0.02", borc(1), 2),
        ("sebeke", 3, "Birleşen Teller", "İki şehrin santrali aynı tele bağlanınca birinin arızası ötekinin karanlığı olmaktan çıkar. Zonguldak'ın kömürü İstanbul'da ampul olur.\\n\\nGerçekte Çatalağzı-İstanbul hattı 1952'de bağlandı.", f"{UR} = 0.02\n{Y} = 0.03", "", 2),
        ("baraj", 4, "Büyük Baraj", "Nehir ilk kez bekletiliyor. Altında kalan köyün hesabı, enerji hesabının dipnotunda durur.\\n\\nGerçekte Sarıyar ve Seyhan barajları 1956'da hizmete girdi.", f"{UR} = 0.03", borc(2) + bina(343, "industrial_complex"), 2.5),
        ("havza", 5, "Havza Planı", "Barajı tek tek değil nehrin tamamıyla düşünmek: taşkın, sulama, elektrik, hepsi aynı kâğıtta.\\n\\nDevlet Su İşleri Umum Müdürlüğü 1954'te bu iş için ayrıldı.", f"{Y} = 0.05", gecim(-1) + itibar(1), 2),
        ("koyelektrik", 6, "Köye Giden Direk", "Direk köye varınca akşam uzadı. İlk takılan ampul camiye, ikincisi kahveye, üçüncüsü hep tartışmalı.", f"{S} = 0.02\n{UR} = 0.02", g("dogu", -2), 2.5)]),
    ("Yol ve Liman", [
        ("ray", 0, "Demir Ağlar", "Cumhuriyetin en dakik başarısı. İstasyondan köye hâlâ kağnı gidiyor.", "", "", 1),
        ("sose", 1, "Yaz Kış Geçilen Yol", "Şosenin ölçüsü haritadaki uzunluğu değil, mart ayında kamyonun batıp batmadığı.", f"{ALT} = 0.05", gecim(-1), 1.5),
        ("greyder", 2, "Greyder ve Operatör", "Kazma kürekten makineye. Makine bir ayda gelir, onu kullanan, yağlayan, tamir eden üç yılda yetişir.", f"{ALT} = 0.08", "", 2),
        ("karayolu", 3, "Karayolları Teşkilatı", "Yolu yapmak bayramdır, her yıl bakmak idaredir. Bakım işçisine barınak, şefe cetvel, köprüye tonaj levhası.\\n\\nGerçekte Karayolları Umum Müdürlüğü 1950'de kuruldu.", f"{ALT} = 0.08\n{Y} = 0.03", kurum(1) + g("dogu", -1), 2),
        ("liman", 4, "Rıhtım, Vinç, Silo", "Buğday bir günde limana iniyor, limanda otuz gün bekliyordu. Vinç, siloya; silo, gemiye bağlanınca yolun parası geri geliyor.", f"{TUK} = -0.01", borc(-2) + borc(1), 2),
        ("havayolu", 5, "Tarifeli Uçak", "Ankara'dan Erzurum'a iki saat. Bileti alan az, pisti gören çok. Pist önce umut, sonra seçim vaadi.\\n\\nGerçekte Türk Hava Yolları 1956'da bu adla ortaklık oldu.", f"{PP} = 0.02\n{S} = 0.01", itibar(2), 2),
        ("kopru", 6, "Köprünün Hesabı", "Boğaz'a köprü önce bir hesap cetveline sığmalı: rüzgâr, zemin, borç. Köprüyü bekleyenler cetveli beklemez.", f"{ALT} = 0.1\n{R} = 0.02", itibar(2), 2)]),
    ("Sağlık", [
        ("kinin", 0, "Kinin ve Karantina", "Bir kutu hap, bir hükümet tabibi, yedi yüz köy. Tabip atla geliyor, hastalık daha hızlı.", "", "", 1),
        ("sitma", 1, "Sıtmaya Karşı Beyaz Toz", "DDT savaşın artığı, bataklık yüzyılların. Püskürtme ekibi önce ahıra, sonra eve, en son itiraz eden muhtara.\\n\\nSıtma Savaşı Kanunu şubat 1946'da çıktı.", f"{HALK} = 0.05", gecim(-2), 1.5),
        ("verem", 2, "Streptomisin", "Veremin ilk kez ilacı var. Pahalı, az, karaborsada. Dispanserin önündeki sıra, reçeteden uzun.", f"{HALK} = 0.04\n{S} = 0.01", gecim(-1), 2),
        ("ebe", 3, "Köye Ebe", "Doğumda ölen anne, hiçbir istatistikte kahraman değildir. Çantası, sabunu, maaşı olan bir ebe köyün nüfusunu değiştirir.", f"{HALK} = 0.05", g("dogu", -2), 1.5),
        ("bcg", 4, "BCG: Koldaki İz", "Bir neslin omzunda aynı küçük iz. Aşı ekibi okul bahçesinde, sıranın başı ağlıyor, sonu kaçıyor.\\n\\nGerçekte 1953'te başlayan kampanyada milyonlarca çocuk aşılandı.", f"{HALK} = 0.05\n{S} = 0.01", "", 2),
        ("ilac", 5, "Yerli İlaç", "Şişeyi doldurmak kolay, içindekini yapmak zor. Önce ambalaj, sonra tablet, en sonra kimya.", f"{UR} = 0.01\n{TUK} = -0.01", borc(-1), 2),
        ("ocak", 6, "Sağlık Ocağı", "Hastayı beklemeyen hekim: nüfusu sayılmış köyler, defteri tutulan gebeler, kapısı çalınan evler.\\n\\nGerçekte bunun kanunu 1961'in ocağında, doğudan başlamak üzere çıktı.", f"{HALK} = 0.07\n{S} = 0.02", g("dogu", -3) + kurum(1), 2.5)]),
    ("Mektep ve Üniversite", [
        ("koymektebi", 0, "Köyde Mektep", "Duvarını talebesinin ördüğü okullar. Yirmi enstitü, binlerce köy, bir o kadar da kuşkulu kaymakam.", "", "", 1),
        ("ozerklik", 1, "Özerk Kürsü", "Rektörünü kendi seçen üniversite. Özgürlük kanunla başlar, ilk sınavını ise kanunu çıkaranlar yapar.\\n\\nÜniversiteler Kanunu haziran 1946'da çıktı.", f"{R} = 0.03", kurum(2), 2),
        ("teknikokul", 2, "Tornanın Başındaki Talebe", "Mühendis çizer, usta yapar; arada çizimi okuyan kimse yoktu. Sanat okulu o arayı doldurur.", f"{R} = 0.02\n{HIZ} = 0.05", "", 1.5),
        ("kutuphane", 3, "Millî Kütüphane", "Basılan her kitaptan bir tane, yasaklananlar dahil. Bir devletin kendine güveni, rafta ne tuttuğundan okunur.\\n\\nKuruluş kanunu 1950'de çıktı.", f"{R} = 0.02", itibar(3) + kurum(1), 1.5),
        ("tasra", 4, "Anadolu'da Üniversite", "İki şehirden taşan kürsü. Kasabanın esnafı önce kiraya bakar, sonra oğluna.\\n\\nGerçekte Ege ve Karadeniz Teknik üniversitelerinin kanunları 1955'te çıktı.", f"{R} = 0.04", g("dogu", -1) + kurum(1), 2),
        ("teknikuni", 5, "Bozkırda Bir Kampüs", "Ağaçsız bir tepe, yabancı hocalar, İngilizce dersler. On yıl sonra tepe orman, tartışma aynı.\\n\\nGerçekte Orta Doğu Teknik Üniversitesi 1956'da açıldı, kampüsüne 1963'te taşındı.", f"{R} = 0.04\n{Y} = 0.03", itibar(2), 2),
        ("kurumarge", 6, "İlmî Araştırma Kurumu", "Hocanın merakı ile memleketin derdini aynı masaya oturtan bütçe. Sonucu beş yılda alınır, bütçesi her yıl sorulur.", f"{R} = 0.06", kurum(1) + itibar(1), 2.5)]),
    ("Yerli Sanayi", [
        ("karabuk", 0, "Karabük'ün Çeliği", "Ray çıkar, profil çıkar, gurur çıkar. Sac çıkmaz.", "", "", 1),
        ("parca", 1, "Yedek Parça Atölyesi", "Savaşta gelmeyen parçayı kendin dökersin. Bakımsız makine hurda, bakımlı makine fabrika.", f"{HIZ} = 0.05", gecim(-1), 1.5),
        ("kredi", 2, "Sınai Kredi", "Tüccarın kârı ile sanayicinin projesi arasında bir masa. Masanın başında kimin oturduğu on yılı belirler.\\n\\nGerçekte Türkiye Sınai Kalkınma Bankası 1950'de kuruldu.", f"{Y} = 0.05", borc(1) + bina(341, "industrial_complex"), 2),
        ("cimento", 3, "Şeker ve Çimento", "Biri pancarcıyı, öteki duvarcıyı besler. Yeri hesapla seçilirse fabrika, mitingle seçilirse anıt olur.", f"{Y} = 0.07", gecim(-1) + borc(1), 2),
        ("rafineri", 4, "Rafineri", "Ham petrolü satıp benzini geri almak, buğday satıp ekmek almaya benzer.\\n\\nGerçekte Batman Rafinerisi 1955'te açıldı.", f"{KAY} = 0.05", borc(-2), 2),
        ("montaj", 5, "Montajdan Yerliye", "Kutudan çıkanı takmak bir günde öğrenilir. Kutunun içindekini yapmak için önce sac, sonra sabır gerekir.", f"{UR} = 0.03\n{HIZ} = 0.05", sehirse(-1), 2),
        ("yassi", 6, "Yassı Çelik", "Buzdolabı, otobüs, gemi: hepsi aynı ince levhadan başlar. Onu döken ülke kataloğun arkasından önüne geçer.\\n\\nGerçekte Ereğli'nin şirketi 1960'ta kuruldu, fabrikası sonra açıldı.", f"{UR} = 0.05\n{TUK} = -0.01", borc(2) + bina(344, "industrial_complex"), 2.5)]),
    ("Radyo ve Atom", [
        ("radyo", 0, "Ankara Radyosu", "Akşam ajansı, sonra alaturka kavgası. Radyosu olan evin penceresinde, sokak kadar dinleyici.", "", "", 1),
        ("alici", 1, "Ucuz Lambalı Radyo", "Alıcı ucuzlayınca haber çoğalır. Çoğalan haberi herkes sevmez, ama kapatma düğmesi artık dinleyicide.", f"{PP} = 0.02\n{S} = 0.01", kurum(1), 1.5),
        ("verici", 2, "İkinci Verici", "Ankara'nın sesi her yere varmıyor. İstanbul da konuşmak istiyor, Anadolu da dinlemek.\\n\\nGerçekte İstanbul Radyosu 1949'da yayına başladı.", f"{PP} = 0.03", itibar(1), 1.5),
        ("televizyon", 3, "Laboratuvarda Görüntü", "Tek kamera, birkaç alıcı, bir öğrenci şarkısı. Ülkenin televizyonu bir sınıf dolusu insan.\\n\\nGerçekte İstanbul Teknik Üniversitesi 1952'de deneme yayınına başladı.", f"{R} = 0.03", itibar(1), 1.5),
        ("atom", 4, "Atom Komisyonu", "Hiroşima'nın maddesini hastaneye ve tarlaya koymak. Komisyonda fizikçiden çok müsteşar var.\\n\\nGerçekte 1955'te ABD ile anlaşma imzalandı, 1956'da Atom Enerjisi Komisyonu kuruldu.", f"{R} = 0.04", itibar(2), 2),
        ("reaktor", 5, "Göl Kıyısındaki Havuz", "Bir megavat, bir havuz dolusu su, mavi bir ışık. Elektrik üretmez, fizikçi üretir.\\n\\nGerçekte Çekmece'de ilk zincirleme tepkime 6 Ocak 1962'de gerçekleşti.", f"{R} = 0.05", itibar(3) + borc(1), 2.5),
        ("beyin", 6, "Elektronik Beyin", "Bir oda dolusu dolap, yol hesabını bir gecede yapıyor. Memurlar maaşlarını da ona hesaplattı, kimse itiraz edemedi.\\n\\nGerçekte ilk bilgisayarı 1960'ta Karayolları aldı.", f"{R} = 0.06\n{Y} = 0.03", "", 2)]),
], SAV: [
    ("Kara", [
        ("karisik", 0, "Yedi Ordunun Tüfeği", "Alman tüfeği, İngiliz topu, Fransız mermisi. Levazımın kâbusu, savaş dışı kalmanın faturası.", "", "", 1),
        ("talim", 1, "Yeni Talimname", "Silahla birlikte kitabı da geliyor. Kitabın dilini bilen teğmen, bilmeyen albaya anlatıyor.", "army_org_factor = 0.03\nexperience_gain_army_factor = 0.05", ac("artillery2", "antitank2", "antiair2", "tech_maintenance_company", "tech_engineers2") + subay(-1), 2),
        ("ates", 2, "Ateş İdaresi", "Yirmi topun aynı anda aynı yere düşmesi bir telsiz, bir cetvel ve çok sayıda sıkıcı talimle olur.", "army_attack_factor = 0.03", ac("artillery3", "antitank3", "support_weapons2", "tech_signal_company2"), 2),
        ("tekcap", 3, "Tek Çap, Tek Cıvata", "Aynı mermi her tüfeğe, aynı cıvata her kamyona. İttifaka girmenin de girmemenin de ilk şartı bu.\\n\\nGerçekte Türkiye 18 Şubat 1952'de NATO'ya girdi ve ordusunu onun ölçülerine göre yeniledi.", "supply_consumption_factor = -0.05\narmy_org_factor = 0.03", ac("improved_infantry_weapons", "motorised_infantry", "tech_logistics_company"), 2.5),
        ("zirhli", 4, "Zırhlı Tugay", "Tank tek başına hedef, yanında piyade, telsiz ve tamir kamyonu varsa birliktir.", "army_attack_factor = 0.03\nexperience_gain_army_factor = 0.05", ac("mechanised_infantry", "artillery4", "basic_medium_tank", "improved_medium_tank"), 2.5),
        ("dagilma", 5, "Bulutun Altında Tertip", "Atom çağında kalabalık durmak intihardır. Küçük birlik, geniş cephe, çok telsiz. Umut, hiç denenmemesi.", "army_core_defence_factor = 0.05\narmy_org_factor = 0.02", "", 2)]),
    ("Hava", [
        ("pervane", 0, "Karma Filo", "Aynı hangarda Spitfire ile Focke-Wulf. Yedek parçaları birbirine küs.", "", "", 1),
        ("bakim", 1, "Tek Tip Filo", "Az çeşit uçak, çok parça. Pilotun cesareti, makinistin çekmecesinde yedek conta olmasına bağlı.", "air_accidents_factor = -0.1", ac("fighter2", "CAS2", "improved_transport_plane"), 2),
        ("jetegitim", 2, "Jet Mektebi", "Pervane yok, ses arkadan geliyor. En iyi avcılar ilk hafta acemi, en gençler ikinci hafta usta.", "experience_gain_air_factor = 0.1", ac("fighter3"), 2),
        ("jet", 3, "Jet Filosu", "Pist uzuyor, betonu kalınlaşıyor, köy taşınıyor. Uçak hediye gelebilir, pist gelmez.\\n\\nGerçekte ilk jet filoları 1951-52'de Balıkesir'de kuruldu.", "air_superiority_bonus_in_combat = 0.05", ac("jet_fighter1"), 2.5),
        ("radar", 4, "Radar Zinciri", "Karadeniz'e bakan tepelerde bekleyen gözler. Gördüğünü kime haber verdiği, tepenin kimin sayıldığını gösterir.", "air_intercept_efficiency = 0.1", ac("radio_detection", "cavity_magnatron", "centimetric_radar"), 2),
        ("sesduvari", 5, "Ses Duvarı", "Köylü gök gürledi sandı, hava açıktı. Uçak geçmişti, camlar sonradan kırıldı.", "air_superiority_bonus_in_combat = 0.05", ac("jet_fighter2"), 2.5)]),
    ("Deniz", [
        ("yavuz", 0, "Yavuz'un Kazanı", "1911 yapımı bir efsane. Kömürü çok yiyor, hatırası daha çok.", "", "", 1),
        ("denizalti", 1, "Savaş Görmüş Denizaltı", "Pasifik'ten gelen tekneler, duvarında eski mürettebatın çizikleri. Yeni mürettebat silmedi, altına kendi tarihini attı.", "navy_submarine_attack_factor = 0.05", ac("basic_submarine", "improved_submarine"), 2),
        ("mayin", 2, "Boğaz Perdesi", "En ucuz donanma: mayın, ağ, sahilde bir projektör. Boğaz dar, hesap basit.", "naval_coordination = 0.05", ac("basic_destroyer"), 1.5),
        ("golcuk", 3, "Gölcük'ün Kızağı", "Onarmayı bilen tersane bir gün yapmayı da dener. Önce römorkör, sonra hücumbot, sonra cesaret.", "industrial_capacity_dockyard = 0.1", ac("improved_destroyer"), 2),
        ("sonar", 4, "Suyun Kulağı", "Karadeniz'de sıcak su soğuk suyun üstünde durur, ses kaybolur. Burada sonar dinlemek bir müzik kulağı ister.", "navy_anti_air_attack_factor = 0.02\nnaval_detection = 0.05", "", 2),
        ("karakol", 5, "İki Denizin Nöbeti", "Karadeniz'de uzun bekleyiş, Ege'de kısa selamlaşma. Donanmanın işi savaşmaktan çok görünmek.", "navy_org_factor = 0.05", "", 2)]),
    ("Savunma Sanayii", [
        ("kirikkale", 0, "Kırıkkale", "Fişek, tüfek, bir de topun kendisi değil tamiri. Ankara'nın doğusunda, bombardıman menzilinin dışında diye seçilmişti.", "", "", 1),
        ("ucak", 1, "Etimesgut'un Motoru", "Kanadı yapan çoktu, motoru yapan yoktu. Şimdi motor da sırada. Bundan sonrası mühendisin değil siparişin meselesi.\\n\\nGerçekte Türk Hava Kurumu'nun motor fabrikası 1948'de çalışmaya başladı, sonra traktör fabrikası oldu.", f"{R} = 0.02\n{HIZ} = 0.05", itibar(1), 2),
        ("mke", 2, "Makina ve Kimya", "Askerî fabrikaların başına muhasebe geldi. Mermi yapan tezgâh barışta dikiş makinesi de yapsın deniyor.\\n\\nGerçekte Makina ve Kimya Endüstrisi Kurumu 1950'de kuruldu.", f"{UR} = 0.03\n{HIZ} = 0.05", "", 2),
        ("barut", 3, "Barutun Kimyası", "Aynı tesis bir vanayla gübre, öbür vanayla patlayıcı verir. Vanayı kimin çevirdiği siyasettir.", f"{UR} = 0.02", "", 2),
        ("lisans", 4, "Lisansla Üretim", "Çizimi başkasının, teri bizim. Üçüncü yılda usta çizime bir ok ekledi; ok doğruydu.", "production_lack_of_resource_penalty_factor = -0.05", borc(1), 2),
        ("roket", 5, "Roket Hesabı", "Üniversitenin çayırında bir metrelik boru yetmiş metre uçtu. Komutan güldü, sonra hesabı istedi.", f"{R} = 0.03", itibar(1), 2.5)]),
]}

# --- Teknolojiler
TAM = {"atom": 1955, "reaktor": 1958}   # basamağının yılından geç olanlar
KATG = {KAL: "t45_kalkinma_tech", SAV: "t45_savunma_tech"}
BASTA = [f"t45_i_{k}" for f in AGAC for _, l in AGAC[f] for k, s, *_ in l if s == 0]
SUTUN = {KAL: (74, 200), SAV: (110, 345)}   # ilk sütunun yeri, sütun aralığı
UST, SATIR = 100, 140
TR = "original_tag = TUR\n"
s = []
for f, dallar in AGAC.items():
    for _, l in dallar:
        for i, (k, sira, ad, acik, mod, etki, mal) in enumerate(l):
            kim = f"t45_i_{k}"; loc(kim, ad); loc(kim + "_desc", acik)
            b = [mod] if mod else []
            if etki: b += ["on_research_complete = {\n" + gir(etki) + "\n}"]
            if i == 0: b.append("allow_branch = {\n" + gir(TR) + "\n}")
            b.append("allow = {\n" + gir(TR) + "\n}")
            if i + 1 < len(l): b.append(f"path = {{\n\tleads_to_tech = t45_i_{l[i + 1][0]}\n\tresearch_cost_coeff = 1\n}}")
            b += [f"research_cost = {mal}", f"start_year = {TAM.get(k, YIL[f][sira])}", f"folder = {{\n\tname = {f}\n\tposition = {{ x = 0 y = {2 * sira} }}\n}}",
                  "ai_will_do = { factor = 5 }", f"categories = {{ {KATG[f]} }}"]
            s.append(f"{kim} = {{\n" + gir("\n".join(b)) + "\n}")
yaz("common/technologies/t45_ilim.txt", "technologies = {\n" + gir("\n".join(s)) + "\n}")
yaz("common/scripted_effects/t45_ilim.txt", "# Haziran 1945'te bilinenler\nt45_ilim_kur = {\n\tset_technology = {\n" + "".join(f"\t\t{t} = 1\n" for t in BASTA) + "\t\tpopup = no\n\t}\n}")
for f, ad, acik in ((KAL, "Kalkınma", "Toprak, su, yol, sağlık, mektep, fabrika ve atom. 1945'in Türkiye'si neyi biliyordu, 1961'e ne kaldı."), (SAV, "Savunma", "Az ama belirleyici adımlar. Her biri oyunun eski ağaçlarındaki karşılığını da açar.")):
    loc(f, ad); loc(f + "_desc", acik)
    loc(KATG[f], ad); loc(KATG[f] + "_research", f"{ad} araştırma hızı")

# --- Pencere
def blok(ad, ic): return f"{ad} = {{\n{gir(ic)}\n}}\n"
def yazi(ad, t, x, y, w, h, font, hiza="left"):
    return blok("instantTextBoxType", f'name = "{ad}"\nposition = {{ x = {x} y = {y} }}\nfont = "{font}"\ntext = "{t}"\nmaxWidth = {w}\nmaxHeight = {h}\nformat = {hiza}\nvertical_alignment = center\nalwaystransparent = yes\nOrientation = "UPPER_LEFT"')


def klasor(f):
    x0, ara = SUTUN[f]; n = len(YIL[f]); boy = UST + n * SATIR + 20
    ic = (f'name = "{f}"\nposition = {{ x=0 y=47 }}\nsize = {{ width = 100%% height = 100%% }}\nmargin = {{ top = 13 left = 13 bottom = 24 right = 25}}\ndrag_scroll = {{ left middle }}\n'
          'verticalScrollbar = "right_vertical_slider"\nhorizontalScrollbar = "bottom_horizontal_slider"\nscroll_wheel_factor = 40\n'
          + blok("background", 'name = "Background"\nquadTextureSprite ="GFX_tiled_window_2b_border"'))
    yy = "".join(yazi(f"{f}_yil_{i}", str(y), 8, UST + i * SATIR + 20, 62, 32, "t45_d22") for i, y in enumerate(YIL[f]))
    yy += "".join(yazi(f"{f}_bas_{i}", loc(f"{f}_bas_{i}", ad), x0 + i * ara, 44, ara - 10, 40, "t45_d22") for i, (ad, _) in enumerate(AGAC[f]))
    for i, (_, l) in enumerate(AGAC[f]):
        for k, sira, *_ in l: yy += yazi(f"{f}_ad_{k}", f"t45_i_{k}", x0 + i * ara + 76, UST + sira * SATIR + 5, ara - 82, 70, "t45_m16")
    ic += blok("containerWindowType", f'name = "size_filler"\nposition = {{ x=0 y=0 }}\nsize = {{\n\twidth = 1480 height = {boy}\n\tmin = {{ width = 100%% height = 100%% }}\n}}\n'
               + blok("iconType", f'name ="{f}_zemin"\nspriteType = "GFX_{f}_zemin"\nposition = {{ x=0 y=0 }}\nalwaystransparent = yes') + yy)
    for i, (_, l) in enumerate(AGAC[f]):
        ic += blok("gridboxtype", f'name = "t45_i_{l[0][0]}_tree"\nposition = {{ x = {x0 + i * ara} y = {UST} }}\nsize = {{ width = 72 height = {n * SATIR} }}\nslotsize = {{ width = 70 height = 70 }}\nformat = "UP"')
    return blok("containerWindowType", ic)


def pencere():
    """Oyunun ağaç penceresine iki klasör, iki sekme ve kutu kalıpları ekler. Dosya oyundan üretilir."""
    g_, t_ = kaynak.K + "/interface/countrytechtreeview.gui", kaynak.K + "/common/technology_tags/00_technology.txt"
    if not (os.path.exists(g_) and os.path.exists(t_)): print("UYARI: oyun klasörü yok, araştırma ağacı penceresi yenilenmedi"); return
    t = kaynak.oku(g_)
    # kutu kalıbı: sanayi klasörününki, adı değişmiş
    i = t.index('name = "techtree_industry_folder_item"'); a = t.rindex("containerWindowType", 0, i); d, j = 0, t.index("{", a)
    while True:
        d += {"{": 1, "}": -1}.get(t[j], 0); j += 1
        if d == 0: break
    kalip = t[a:j]; yeni = "".join("\t" + kalip.replace("techtree_industry_folder_item", f"techtree_{f}_{e}") + "\n\n" for f in AGAC for e in ("item", "small_item"))
    t = t[:a].rstrip("\t") + yeni + "\t" + t[a:]
    # sekmeler: oyununkiler sağa, bizimkiler başa
    b = t.index('name = "folder_tabs"'); son = t.index('name = "close_button"', b); parca = t[b:son]
    bas, kalan = parca.split("buttonType", 1)
    kalan = __import__("re").sub(r"(position = \{ x ?= ?)(\d+)", lambda m: f"{m[1]}{int(m[2]) + KAYMA}", kalan)
    sek = "".join(blok("buttonType", f'name = "{f}_tab"\nposition = {{ x = {22 + i * 158} y = 0 }}\nquadTextureSprite = "GFX_{f}_tab"\nframe = 1\nclicksound = ui_research_tab_industry') for i, f in enumerate(AGAC))
    t = t[:b] + bas + sek + "buttonType" + kalan + t[son:]
    b = t.rindex("containerWindowType", 0, t.index('name = "folder_tabs"'))
    t = t[:b] + "".join(klasor(f) for f in AGAC) + "\n" + t[b:]
    yaz("interface/countrytechtreeview.gui", t)
    t = kaynak.oku(t_)
    t, n = __import__("re").subn(r"technology_categories = \{", lambda m: m[0] + "\n\t" + "\n\t".join(KATG.values()), t); assert n == 1
    t, n = __import__("re").subn(r"technology_folders = \{", lambda m: m[0] + "".join(f"\n\t{f} = {{\n\t\tledger = {'civilian' if f == KAL else 'army'}\n\t}}" for f in AGAC), t); assert n == 1
    yaz("common/technology_tags/00_technology.txt", t)


KAYMA = 400
pencere()
G = "gfx/interface/ilim/t45/"
def sp(ad, dosya, ek="", tur="spriteType"): return blok(tur, f'name = "{ad}"\ntexturefile = "{G}{dosya}.dds"' + ek)
gfx = "".join(sp(f"GFX_t45_i_{k}_medium", k) for f in AGAC for _, l in AGAC[f] for k, *_ in l)
CANLI = '\nnoOfFrames = 9\nloadType = "INGAME"\ntransparencecheck = yes\nanimation_rate_fps = 15\nlooping = yes\nplay_on_show = yes\npause_on_loop = 0.0'
for f in AGAC:
    gfx += sp(f"GFX_{f}_zemin", "zemin_" + f.split("_")[1]) + sp(f"GFX_{f}_tab", "sekme_" + f.split("_")[1], "\nnoOfFrames = 2")
    for e in ("", "small_"):
        for d, r in (("available", "acik"), ("branch", "acik"), ("unavailable", "kapali"), ("researched", "bitti")): gfx += sp(f"GFX_technology_{f}_{e}{d}_item_bg", "kutu_" + r)
        gfx += sp(f"GFX_technology_{f}_{e}currently_researching_item_bg", "kutu_surer", CANLI, "frameAnimatedSpriteType")
yaz("interface/t45_ilim.gfx", blok("spriteTypes", gfx))
