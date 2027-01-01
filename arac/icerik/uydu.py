"""Yedi basamak: Moskova'nın yörüngesine girmek ve girmemek. Yöntemler gerçek örneklerden (Finlandiya 1948, Baltık 1940, Terijoki 1939), Türkiye'deki hâli kurgudur.
Kaynak: arastirma/10-sovyete-katilma.md. İlhak isteyen örgütlü bir Türk hareketi bilinmiyor; yol baskının sonucudur."""
from dsl import *
from icerik.temel import _BAR, _NKOM, _b, _nb, _TEK
from icerik.odaklar import iktidar, parti
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC, PROT, SOVY, INONU
from icerik.sovyet import catlak
def sonra(i, g): return f"hidden_effect = {{ country_event = {{ id = t45.{i} days = {g} }} }}\n"
def csil(*f): return "".join(f"clr_country_flag = {x}\n" for x in f)
DON = csil("t45_kuzey_yolu", "t45_sovyet_anlasma", "t45_oyalama") + fikir_sil("t45_sovyet_ustleri")  # geri dönüş
KOM = "has_government = communism\n"

fikir("t45_dost_musavirler", "Dost Müşavirler", "Her bakanlıkta bir müşavir. Masaları küçük, telefonları doğrudan.", "generic_communist_army", "political_power_factor = -0.2\nindustrial_capacity_factory = 0.08\nstability_factor = -0.05\ndrift_defence_factor = 0.1")
fikir("t45_utopya_dostkomsu", "Dost Komşu", "Meclis bizim, ordu bizim, dış politika pazarlıklı. Bedeli: kalkınma parası gelmedi, gazeteler kuzey hakkında hava durumunu yazar gibi yazıyor.", "generic_flexible_foreign_policy", "stability_factor = 0.1\ndrift_defence_factor = 0.4\narmy_core_defence_factor = 0.1\nresearch_speed_factor = 0.04\ntrade_opinion_factor = -0.1\nconsumer_goods_factor = 0.02")
fikir("t45_utopya_tito", "Ankara'nın Tito'su", "Devrim kaldı, müşavirler gitti. Bedeli: iki sınırda iki blok, içeride hâlâ tek parti.", "generic_morale_bonus", "war_support_factor = 0.15\nstability_factor = 0.05\nindustrial_capacity_factory = 0.1\narmy_core_defence_factor = 0.15\npolitical_power_factor = 0.05\nconsumer_goods_factor = 0.04")

kategori("t45_kuzey", "Kuzeyin Çatlağı", "Sovyet Çatlağı: §Y[?TUR.t45_catlak|0]§! / 100\\n\\nDışarıdan tek parça görünen komşunun içindeki kırıklar. Açlık, sürgün trenleri, liderin ölümü ve senin fısıltıların büyütür; zaman kapatır. 100'e ulaşırsa birlik dağılabilir. Moskova fısıltıları duyar: her itişin Sovyet Baskısı'nda karşılığı var.", oncelik=140, gorunur="NOT = { has_global_flag = t45_sscb_dagildi }")
karar("t45_kuzey", "t45_ky_mektup", "Kuzeye Bir Mektup", "Batı'dan ses yok. Kars'ı pazarlıkla tutabileceğini düşünen biri bir mektup yazdı. Komünist değil, kendini kurnaz sanıyor.\\n\\n§RDikkat:§! Yedi basamaklı bir merdivenin ilk basamağı. Üçüncüye kadar geri inilebilir.", 60,
      bayrak("t45_kuzey_yolu") + sov(-8) + bati(-8) + olay("t45.470", 20), _nb("t45_kuzey_yolu") + _nb("t45_natoda") + _TEK + _BAR + "date > 1945.9.1\ndate < 1950.1.1", kosul("bati", 35, False) + kosul("sov", 50), bir_kez=True, ai=0)

O("t45.470", "Birinci Basamak: Dost Hükümet", "Moskova'dan cevap nazik. Kızıl bayrak istemiyorlar, “konuşulabilir bir kabine” istiyorlar. 1920'nin ilk içişleri bakanlarından Cami Baykurt vitrine konabilir. Tevfik Rüştü Aras eski dostlukları hatırlatıyor. Saracoğlu eşyalarını topluyor, mürekkep hokkasını bıraktı: “Lazım olur.”", [
    ("Geniş bir kabine kur.", rejim(0.06) + sov(-10) + bati(-6) + pop("communism", 0.03) + subay(6) + sonra(471, 120), 6),
    ("Mektubu inkâr et.", DON + sov(12) + bati(4), 8)], SOVY, {
    "n": "1945'te Moskova Bulgarlara da muhalefeti yasallaştırmalarını öğütlüyordu. İlk basamak geniş ve alçak yapılır.", "t": "Kurt kuzuyla konuşmaya gelince kuzu kendini diplomat sandı."})
O("t45.471", "İkinci Basamak: Antlaşma", "Metin geldi. Boğazlarda ortak savunma, yani üs. Baltık ülkeleri 1939 güzünde üs verdi, 1940 yazında ültimatom aldı. Hariciyenin yaşlı hukukçusu virgüllerin yerini değiştirmeyi öneriyor: “Her virgül iki hafta.”", [
    ("Oyala. Üs yok, dostluk var, virgül çok.", bayrak("t45_oyalama") + bayrak("t45_sovyet_anlasma") + sov(-8) + bati(-3) + pp(-60) + sonra(472, 150), 8),
    ("Üssü ver.", fikir_ekle("t45_sovyet_ustleri") + bayrak("t45_sovyet_anlasma") + sov(-30) + bati(-25) + subay(15) + sd(-0.06) + pop("communism", 0.05) + sonra(472, 120), 3),
    ("Masadan kalk.", DON + sov(20) + bati(10) + sd(0.05), 6)], P + "inonu_diplomacy", {
    "n": "Finlandiya da yenilmişti. Cumhurbaşkanı Paasikivi Moskova'ya kendisi gitmedi, metni yumuşattı, seçimini zamanında yaptı. Kurtulmanın bir yolu da yavaşlıktır.",
    "k": "Lozan'da da virgül saydık. Bu kez masanın öbür yanında ordu var."})
O("t45.472", "Üçüncü Basamak: İçişleri", "Koalisyon ortakları bir bakanlık istiyor. Maliye değil, hariciye değil: İçişleri. Moskova Radyosu'ndan sesini tanıdığımız İsmail Bilen aday. (Kurgu: gerçekte yıllarca yurtdışında kaldı.) Polis müdürü dosya dolabının anahtarını cebinde unuttuğunu söyledi, ceketini de evde.\\n\\n§RBu basamaktan sonra merdiven yukarıdan çekilir.§!", [
    ("Ziraat'ı alsınlar. İçişleri verilmez.", bayrak("t45_icisleri_bizde") + rejim(0.04) + kurum(6) + sov(8) + pp(-50) + sonra(478, 240), 9, _b("t45_oyalama")),
    ("İçişleri'ni ver.", pop("communism", 0.12) + sov(-25) + bati(-15) + kurum(-15) + subay(15) + fikir_ekle("t45_dost_musavirler") + sonra(473, 150), 3),
    ("Kabineyi dağıt, antlaşmayı yırt.", DON + sov(30) + bati(12) + sd(0.08) + ist(-0.05), 5)], MEC, {
    "n": "Çekoslovakya'da bu bakanlık 1945'ten beri aynı partideydi. Darbe üç yıl sonra geldi, kimse kapıyı kırmadı, anahtar içerideydi.",
    "s": "Bizi yıllarca izleyen dolap bize verildi. Açınca kendi adımızı aradık, sonra başkalarınınkini."})
O("t45.473", "Dördüncü Basamak: Toprak", "Bu basamağı herkes sevdi. Büyük çiftlikler bölündü. Satılmış tapusunu aldı, katladı, açtı, yine katladı. Enstitülü öğretmen ona okudu: “Senin.” Kâğıdın altında ince bir satır daha var: “Kooperatife katılma şartıyla.” Öğretmen onu okuyup okumamakta tereddüt etti.", [
    ("Okusun.", gecim(-8) + ist(0.05) + kurum(3) + pop("communism", 0.04) + sonra(474, 200), 6), ("Sevincini bozma.", gecim(-8) + ist(0.08) + pop("communism", 0.07) + sonra(474, 200), 6)], E_ + "peasant_revolt", {
    "n": "Toprak dağıtımı her uyduda sevildi ve her uyduda birkaç yıl sürdü.", "s": "Bu tapuyu biz istemiştik. İnce satırı biz yazmadık."})
O("t45.474", "Beşinci Basamak: Ortaklar", "Önce Demokratlar “gerici” oldu, sonra Halk Partisi'nin sağ kanadı. Şimdi sıra Esat Adil'in sosyalistlerinde. Parti birleşmesi öneriliyor: iki parti, tek tüzük, tek tüzüğü yazan belli. Esat Adil toplantıya kendi kalemini getirdi. Masada kalem vardı.", [
    ("Birleştir.", pop("communism", 0.1) + rejim(-0.25) + ist(-0.08) + sov(-10) + subay(8) + sonra(475, 180), 5), ("Esat Adil'i kaçır. Sonra birleştir.", pop("communism", 0.07) + rejim(-0.2) + ist(-0.04) + pp(-40) + bayrak("t45_ankara_titosu") + sonra(475, 180), 5)], E_ + "generic_communist_congress", {
    "n": "Ortakların temizlenmesi hep dışarıdan içeriye doğru gider. En içteki, sıranın kendisine gelmeyeceğini düşünür.", "s": "Bağımsız sosyalizmin son toplantısında gündem yoktu. Zabıt tutuldu."})
O("t45.475", "Altıncı Basamak: Erken Sonuç", "Anadolu Ajansı seçim sonucunu geçti: yüzde 97. Sandıklar yarın kurulacak. Genç memur fişi kopardı, ceketinin astarına koydu. Müdür fısıldadı: “Saati yanlış.” Memur sordu: “Sonuç doğru mu?” Müdür takvime baktı.\\n\\nBursa'dan çıkan Nâzım Hikmet'ten bu gün için bir şiir istendi. (Kurgu.) Boş kâğıt gönderdi, imzalı.", [
    ("Sonuç doğru. Halk Cumhuriyeti ilan edilsin.", iktidar("communism", "husnu_l", False) + parti("communism", "tkp") + pop("communism", 0.25) + rejim(-0.3) + sov(-60) + bati(-40) + ist(-0.1) + fikir_sil("t45_milli_sef") + fikir_sil("t45_truman_yardimi") + sonra(482, 330), 7),
    ("Fişi yayımla. Kışlaya haber ver.", DON + "start_civil_war = { ideology = communism size = 0.35 }\n" + bati(30) + sov(35) + sd(0.1), 4)], E_ + "election_vote", {
    "n": "1940'ta Baltık seçimlerinin sonucunu bir Londra gazetesi sandıklar kapanmadan basmıştı. Erken sonuç bir hata değil, sistemin tarifidir."})
O("t45.478", "Kazanmadan Kurtulmak", "1948 yazı geçti. Antlaşmanın hâlâ bir virgülü eksik. İçişleri verilmedi, üs verilmedi, seçim günü değişmedi. Moskova'dan gelen heyet üçüncü kez Ankara'da; otelde çarşafları aynı hizmetçi değiştiriyor, artık isimleriyle selamlaşıyorlar. Heyet başkanı gitmeden hukukçuya sordu: “Virgül nerede olmalıydı?” Hukukçu: “Dönüşte söylerim.”", [
    ("Bu ülkeyi böyle yaşat: soğuk, yoksul, bizim.", csil("t45_kuzey_yolu", "t45_oyalama") + fikir_ekle("t45_utopya_dostkomsu") + bayrak("t45_utopya") + sov(-40) + kurum(8) + ist(0.06) + gecim(5), 9, "date > 1948.7.1\nhas_country_flag = t45_icisleri_bizde\nNOT = { has_government = communism }\n"),
    ("Yaz bitmedi. Bir virgül daha.", sov(-3) + pp(-20) + sonra(478, 150), 10, "NOT = { date > 1948.7.1 }\n"),
    ("Yeter. Batı'ya bir telgraf çek.", DON + csil("t45_icisleri_bizde") + bati(15) + sov(18), 4, "date > 1948.7.1\n")], P + "inonu_diplomacy", {
    "n": "Büyük güçlerin yanında küçük kalmanın kahramanlık destanı yazılmaz. Finlandiya'nınki sıkıcıdır ve Finlandiya duruyor.",
    "k": "İnönü'nün bütün hayatı bu virgüldü.", "s": "Ne onların olduk ne ötekilerin. Ekmek yine pahalı."})
O("t45.477", "Gerek Görülmedi", "Dilekçeye cevap üç satır: Türkiye'nin kardeş cumhuriyetler arasına katılması için “şartlar olgunlaşmamıştır”. Moskova'ya üs yetiyor, sorumluluk fazla geliyor. Birleşmiş Milletler'de bir oy daha lazım; ayrı bir bayrak, içerideki on yedinci yıldızdan kullanışlı. Dilekçeyi yazan genç üye ağladı. Yaşlı üye uzun süre yüzünü çevirmedi, gülümsediği belli olmasın diye.", [
    ("Peki. Ayrı bayrak kalsın.", ist(0.05) + sov(-5), 9), ("Israr et. Ne isterlerse ver.", pp(-100) + ist(-0.05) + olay("t45.330", 90), 2)], SOVY, {
    "n": "Tuva alındı, çünkü küçüktü. Bulgaristan yıllar sonra kendisi önerdi, sonuç çıkmadı. İmparatorluklar her isteyeni almaz, masrafına bakar."})
karar("t45_kuzey", "t45_ky_us", "Boğazlar'da Ortak Savunma", "Halk Cumhuriyeti'nin dostlarına ilk armağanı: bir deniz üssü. Balıkçılar ağlarını bir mil öteye serdi.", 40, fikir_ekle("t45_sovyet_ustleri") + sov(-20) + bati(-20) + subay(12) + sd(-0.05), KOM + "NOT = { has_idea = t45_sovyet_ustleri }\n" + "NOT = { has_global_flag = t45_sscb_dagildi }", "is_subject = no", bir_kez=True, ai=0)
O("t45.482", "Yerliler ve Moskovalılar", "Yeni devletin ilk davası eskilere değil. Hapisten çıkanlarla Moskova'dan gelenler aynı masada, farklı sandalyelerde. Reşat Fuat Baraner'in dosyası açıldı: “kozmopolit, şüpheli temas”. Dosyayı hazırlayan, 1951'de değil şimdi, yine aynı dolabı kullanıyor. Suat Derviş'in eski kitabının adı hatırlatıldı: dostluk ile bağlılık arasındaki farkı sormuş. (Dava kurgudur, benzerleri 1949'da Budapeşte ve Sofya'da görüldü.)", [
    ("Baraner yargılansın.", "if = {\n\tlimit = { NOT = { has_country_flag = t45_utopya } }\n\tadd_ideas = t45_utopya_halkcum\n\tset_country_flag = t45_utopya\n}\n" + fikir_sil("t45_dost_musavirler") + pp(80) + ist(-0.08) + kurum(-5) + subay(6), 4), ("Dosya kapansın, müşavir gücensin.", sov(6) + ist(0.04) + bayrak("t45_ankara_titosu") + pp(-50), 6)], SOVY, {
    "n": "Uydularda iktidarı alanlar sonra birbirini yargıladı. Suç hep aynıydı: Moskova'dan önce burada olmak.", "s": "Ömrünü hapiste geçiren yoldaş için delil arıyorlar. Hapiste geçirdiği ömür delil sayıldı."})
karar("t45_kuzey", "t45_ky_tito", "Belgrad'ın Telefonu", "Haziran 1948'de Tito atıldı ve düşmedi. Gece hattı çaldı, tercüman yok, ikisi de Rusça konuştu.", 80, olay("t45.479", 5), KOM + _nb("t45_utopya") + _nb("t45_birlikte") + "date > 1948.7.1\nNOT = { has_global_flag = t45_sscb_dagildi }", "country_exists = YUG\nis_subject = no\nhas_war_support > 0.4", bir_kez=True, ai=0)
O("t45.479", "Ankara'nın Tito'su", "Parti merkezinde liste okunuyor: Moskova'ya bağlı olanlar ayağa kalksın. Kimse kalkmadı. Bir sandalye gıcırdadı, sahibi öksürdü. Müşavirlerin treni yarın sabah. Birinin Türkçesi ilerlemişti, çaycıyla helalleşti.\\n\\nKars'tan haber: karşı yakada çadırlar kuruluyor.", [
    ("Tren zamanında kalksın.", fikir_sil("t45_dost_musavirler") + fikir_sil("t45_sovyet_ustleri") + fikir_ekle("t45_utopya_tito") + bayrak("t45_utopya") + csil("t45_sovyet_anlasma", "t45_kuzey_yolu") + sov(60) + bati(18) + sd(0.15) + catlak(12) + varsa("YUG", opinyon("YUG", "t45_ittifak")), 9, "has_country_flag = t45_ankara_titosu\n"),
    ("Kendi adamlarımızın yarısı o trende. Yine de kalksın.", fikir_sil("t45_dost_musavirler") + fikir_sil("t45_sovyet_ustleri") + fikir_ekle("t45_utopya_tito") + bayrak("t45_utopya") + csil("t45_sovyet_anlasma", "t45_kuzey_yolu") + sov(70) + bati(15) + sd(0.1) + ist(-0.15) + subay(15) + catlak(10), 5, "NOT = { has_country_flag = t45_ankara_titosu }\n"),
    ("Trende yer yok de. Kalsınlar.", sov(-5) + ist(-0.04), 2)], SOVY, {
    "n": "Tito'nun direnebilmesinin sebebi kendi ordusu ve ortak sınırının olmamasıydı. Ankara'nın ordusu var, sınırı da var."})
O("t45.480", "Kars Hükümeti", "Savaşın ikinci haftası. Kars'ta bir okul: üç masa, bir mühür. Moskova Radyosu “Türkiye Halk Hükümeti”ni tanıdığını duyurdu. Bakanlar listesinde kendi adını radyodan öğrenen var. 1939'da Finlandiya sınırındaki Terijoki'de de aynısı yapılmıştı; masaların sayısı bile aynı. (Kurgu.)", [
    ("Erzurum tutulsun. Masalar geçicidir.", sd(0.1) + ist(0.03) + sonra(481, 120), 10), ("Kars'takilere af sözü yolla.", sd(-0.02) + catlak(5) + bayrak("t45_kars_affi") + sonra(481, 120), 5)], SOVY, {
    "n": "Terijoki hükümeti üç buçuk ay yaşadı. Savaş uzayınca Moskova gerçek Helsinki ile anlaştı, ötekini dağıttı."})
ERZ = "TUR = { controls_state = 353 }\n"
O("t45.481", "Masalar Toplanıyor", "Erzurum'un önündeki kar dört ay erimedi. Dün gece Moskova'dan bir teklif: savaştan önceki sınır, iki taraf da zafer ilan etsin. Kars'taki okulun masaları sabah kamyona yüklendi. Halk Hükümeti'nin maarif bakanı sınıfta kaldı; tahtadaki “Yaşasın” yazısını sildi, altından geçen yılın çarpım tablosu çıktı.", [
    ("Barış. Öğretmene de bir sınıf bul.", "white_peace = SOV\n" + sov(-50) + bati(10) + ist(0.1) + sd(0.05) + kurum(4), 10, ERZ + "has_war_with = SOV\nhas_country_flag = t45_kars_affi\n"),
    ("Barış. Masada bulunanlar yargılansın.", "white_peace = SOV\n" + sov(-45) + bati(8) + ist(0.06) + sd(0.08), 8, ERZ + "has_war_with = SOV\n"),
    ("Hayır. Kars'a yürü.", sd(0.08) + bati(-5), 3, "has_war_with = SOV\n"),
    ("Kar eridi, cephe değişti. Teklif gelmedi.", sd(-0.03), 10, "NOT = {\n\tAND = {\n\t\tTUR = { controls_state = 353 }\n\t\thas_war_with = SOV\n\t}\n}\n")], P + "turkish_soldiers", {
    "n": "Büyük devletin kurduğu küçük hükümetler pazarlık payıdır. Üyeleri bunu en son öğrenir."})
