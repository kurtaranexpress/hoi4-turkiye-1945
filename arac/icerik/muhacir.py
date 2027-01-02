"""Muhacirler, sınır boyu ve 17. madde: 07/08 araştırmasından. Kafkas ağacını Moskova'nın kendi krizi açar."""
import dsl
from dsl import *
from icerik.olaylar import O, P, E_, YAZ, GOST, SOVY
from icerik.sovyet import catlak
from icerik.dunya import iyi
def sonra(i, g): return f"hidden_effect = {{ country_event = {{ id = {i} days = {g} }} }}\n"
Y = lambda a: f"has_country_flag = t45_yol_{a}"

O("t45.233", "Sedyedeki Diplomat", "Ağustos 1945. Sovyet konsolos yardımcısı Konstantin Volkov İstanbul'da İngiliz konsolosluğuna gitti: Türkiye'deki 314 ajanın adını satacaktı, karşılığında para ve sığınma istiyordu. İngilizler dosyayı Londra'ya, doğru masaya gönderdi. Masada Kim Philby oturuyor. Yeşilköy'de bir Moskova uçağı motorunu çalıştırıyor, içeri iki sedye taşınıyor.", [
    ("Uçağı beklet. Sedyelere bakacağız.", bayrak("t45_philby_dustu") + sov(6) + bati(3) + pp(-50), 4), ("Diplomatik uçaktır, karışmayız. (Tarihî)", sov(-1), 10)], YAZ, {
    "n": "Volkov'un listesinde Londra'daki köstebekler de vardı. Dosya o köstebeklerden birinin önüne düştü. Casusluk tarihinin en kısa bürokratik yolculuğu."})
O("t45.248", "Çocuk Çar Trene Biniyor", "16 Eylül 1946. Bulgaristan'da cumhuriyet ilan edildi, dokuz yaşındaki Çar Simeon annesi Giovanna'yla ülkeden çıkarıldı. Aynı ay Bulgaristan'daki Türk okulları devletleştiriliyor. İskenderiye'de bir Osmanlı şehzadesi haberi gazeteden okuyor, makas isteyip kesiyor.", [
    ("Okullar için nota ver.", iyi("BUL", m="t45_gerginlik") + ist(0.01) + sov(2), 10), ("Kupürün bir eşini de biz saklayalım.", ulku(6), 9, Y("hanedan")), ("Trenin nereye gittiğini sorma.", pp(10), 4)], E_ + "bul_prince_simeon", {
    "n": "Simeon elli beş yıl sonra seçim kazanıp başbakan olarak döndü. Sürgündeki hanedanların çoğu saraya döneceğini sanır; o sandığa döndü.", "m": "Bizimkiler de bir gece trene bindirilmişti. Çocuk o da."})
O("t45.237", "Meriç'i Geçenler", "Ağustos 1946. İki bine yakın Batı Trakyalı Türk nehri geçti. Yunan iç savaşında çeteler onları hükümetçi sayıyor, hükümet askere alıyor. Hariciye yerlerinde kalmalarını istiyor. Nehrin ortasında bir adam, sırtında dikiş makinesi, iki kıyıdan da aynı cümleyi duyuyor: “Geri dön.”", [
    ("Kıyıya indir, makineyi de.", ist(0.02) + gecim(4) + "add_manpower = 6000\n" + bayrak("t45_gocmen_kabul") + iyi("GRE", m="t45_yardim"), 7), ("Yerinizde kalın, okulunuz orada. (Tarihî)", ist(-0.02) + pp(20), 9)], GOST, {
    "n": "Devlet azınlığı orada ister, çünkü orada durdukça hakkı da durur. Azınlık burada olmak ister, çünkü canı burada durur. İkisi de haklıdır, yalnızca biri nehrin içinde."})
O("t45.238", "Kemal Kaptan", "Nisan 1947. Gümülcine'nin kuzeyindeki dağlarda bir çete kaptanı köylülere Atatürk'ten söz ediyor: İsmet Paşa onun yolunu bozdu, diyor. Kaptanın adı Kemal, asıl adı Mihri Belli, İstanbullu. Köylü dinledi, sonra elindeki kâğıdı gösterdi: “Peki on sekizle kırk beş arası listesi ne?”", [
    ("Atina'ya adını bildir.", iyi("GRE", m="t45_yardim") + bati(2) + pop("communism", -0.01), 8), ("Sessizce eve çağır, af sözü ver.", pop("communism", 0.02) + rejim(0.02) + bati(-2) + pp(-15), 3), ("Köylerin listeden çıkarılmasını iste.", ist(0.02) + pp(-25) + iyi("GRE", m="t45_gerginlik"), 6)], E_ + "generic_communist_militia", {
    "s": "Bizden biri gitti, dövüştü, yaralandı. Dönünce ona iki ülke de hoş geldin demedi.", "n": "İki tarafın da Atatürk'ten alıntı yaptığı bir dağ. Köylünün sorusu ikisinden de iyi."})
O("t45.239", "Gümülcine'de Taş Duvar", "12 Kasım 1947. Çeteler gece Gümülcine'ye indi. Sabah şehrin çevresine taş ve beton duvar örülmeye başlandı. Duvarcıların yarısı Türk, yarısı Rum. Duvarın hangi tarafına kimin gireceğini konuşmuyorlar, harcı birlikte karıştırıyorlar.", [
    ("Gelenlere vatandaşlık ver.", gecim(3) + ist(0.03) + "add_manpower = 10000\n", 9), ("Konsolosluğa un ve ilaç yolla.", gecim(2) + ist(0.02) + iyi("GRE", m="t45_yardim"), 7)], E_ + "generic_construction_site")
O("t45.249", "Moskova'da Azar", "Şubat 1948. Tito ile Dimitrov Moskova'ya sormadan bir Balkan federasyonundan söz etmişti. Stalin ikisini de çağırdı: Dimitrov geldi, Tito vekil gönderdi. Ankara'da bir kurmay haritada iki ülkeyi aynı renge boyayıp geri çekildi, sonra Trakya'ya baktı.", [
    ("Azarı işitenler birleşemez. Silgiyi getir.", sov(-3) + catlak(3), 10), ("Silme. Trakya'daki tahkimatı artır.", tahkimat(341, 1) + gecim(2) + sd(0.02), 5), ("Dimitrov'a haber uçur: yalnız değilsin.", catlak(6) + sov(5) + iyi("BUL", "YUG", m="t45_yardim") + pp(-35), 2)], E_ + "bul_dimitrov_with_stalin")
O("t45.235", "Tuz ve Ekmek", "1948. Bakü'de sekiz genç tutuklandı. Örgütlerinin adı İldırım. 1942'de üç öğrenciyle başlamıştı: İsmihan Rahimov, Hacı Zeynalov, Gülhüseyn Hüseynoğlu. Dillerini ve bağımsızlık istiyorlardı, tuz ve ekmek üstüne yemin etmişlerdi. Polis, üniversitedeki herkese dikte yazdırıp imzasız mektubun el yazısını bulmuş. On yıl alanlar, yirmi beş yıl alan arkadaşlarıyla aynı cezayı istedi.", [
    ("Adlarını her gece radyoda oku.", catlak(5) + sov(5) + ulku(2), 6), ("Adlarını bir zarfa koy. Zarfı kaybetme.", catlak(2) + bayrak("t45_ildirim_zarfi"), 9)], YAZ, {
    "n": "Sekiz kişi bir imparatorluğu sarsmaz. Ama imparatorluğun sekiz öğrenci için bütün okula dikte yazdırması, korkunun ölçüsünü verir.",
    "t": "1944'te bizi İstanbul'da yargıladılar, onları Bakü'de. İki savcı birbirini tanısa iyi anlaşırdı."})
O("t45.284", "Ayasofya Meydanı, Lefkoşa", "28 Kasım 1948. Kıbrıs Türkleri enosise karşı toplandı. Köylüler araç istemedi, otobüs parasını kendileri verdi. Dr. Küçük'ten sonra yirmi dört yaşında bir avukat çıktı, ilk kez kalabalığa konuşuyordu: Rauf Denktaş. Ulus gazetesi altı bin kişi dedi, ada basını on beş bin.", [
    ("“Kıbrıs diye bir mesele yoktur.” (Tarihî)", bati(4) + ist(-0.02), 10), ("Öğretmen, kitap, matbaa harfi gönder.", bati(-2) + ist(0.02) + sd(0.02) + gecim(1) + iyi("ENG", m="t45_gerginlik"), 6)], GOST, {
    "n": "Devletin yok dediği mesele genellikle beş yıl sonra manşet olur. Ada, sayının altı bin mi on beş bin mi olduğuna bakmadan büyüyor."})
O("t45.292", "Galata Rıhtımında Bavullar", "1948 sonbaharı. Türkiye Yahudilerinden binlercesi yeni kurulan İsrail'e gitmek için başvuruyor. Meclis'te bir önerge bunu sorguluyor. Galata'da bir aile sandalyelerini satıyor. Alıcı tabureyi ters çevirdi, altında 1943'ten kalma bir haciz etiketi var: Varlık Vergisi.", [
    ("Gitmek isteyen gitsin, kalmak isteyene borcumuz var.", ist(0.03) + bati(4) + rejim(0.04) + gecim(1) + pp(-40), 7), ("Pasaport ver, etiketi sorma. (Tarihî)", bati(1) + ist(-0.02), 10)], P + "political_rally", {
    "n": "İnsanlar bir yere gitmek için de gider, bir yerden gitmek için de. Etiket ikincisini hatırlatıyor.",
    "s": "Aşkale'ye gönderilenlerin yol parasını kim ödedi, onu da yazsınlar."})
O("t45.234", "Posof'ta İki Genç", "1949. Paris'te doğmuş iki Gürcü genç, görmedikleri vatanlarına İngiliz parası ve tabancasıyla Posof'tan geçiyor. Planı yapan, İngiliz istihbaratının İstanbul'daki adamı Kim Philby. Erzurum'dan gelen Tefik Bey gençlerin ayakkabısına baktı: “Bunlarla karda yürünmez.”", [
    ("Geçsinler. (Tarihî)", "if = {\n\tlimit = { has_country_flag = t45_philby_dustu }\n" + gir(catlak(9) + sov(4)) + "\n\telse = {\n" + gir(sov(7) + ist(-0.01), 2) + "\n\t}\n}\n", 9),
    ("Çizme ver, geri yolla.", bati(-2) + sov(-1) + ist(0.01), 5)], P + "turkish_soldiers", {
    "n": "Birinin hemen vurulduğunu, ötekinden haber alınmadığını biliyoruz. Kimin haber verdiğini ise kanıtlayan yok; kimin verdiğini düşünmeyen de yok."})
O("t45.236", "Dede Korkut Sakıncalı", "1951. Bakü'de Dede Korkut, Taşkent'te Alpamış, Frunze'de Manas “gerici” ilan ediliyor. Kırgız aydınları aylarca direniyor. Bayburt'ta bir ilkokul öğretmeni Boğaç Han'ı okuyor, bir çocuk sordu: “Öğretmenim, oradaki çocuklar bunun sonunu biliyor mu?”", [
    ("Radyoda baştan sona oku.", catlak(5) + sov(3) + ist(0.01) + ulku(2), 9), ("Kitabı Bakü'ye kaçak sok.", catlak(8) + sov(7) + pp(-20), 3)], YAZ, {
    "t": "Yedi yüz yıldır anlatılıyor. Bir genelgeyle duracak sandılar.", "n": "Türkiye'de Turancılar yargılanırken sınırın ötesinde destan yasaklanıyordu. İki devlet de kendi Türkçüsünden korktu, birbirininkinden değil."})
O("t45.290", "Sandıktaki Çocuk", "Mart 1952. Doğu Türkistan'dan kaçan Kazaklar Himalaya'yı aştı. On sekiz bin kişi yola çıktı, üç bini Hindistan'a vardı. Hükümet 1.800 kişiyi kabul etti. Zeytinburnu misafirhanesinde bir ana, çocuğunu develerin üstünde taşıdığı sandıktan çıkarıyor. Çocuk denize baktı, “bu kadar suyu kim içiyor?” diye sordu.", [
    ("Salihli'de toprak, Zeytinburnu'nda deri tezgâhı.", "add_manpower = 1800\n" + gecim(2) + ist(0.03) + bati(1), 10), ("“Turan kapına geldi. Ev istiyor.”", ulku(8) + gecim(3) + ist(0.02), 9, Y("turan")), ("Kotayı aşmayalım.", pp(20) + ist(-0.03), 2)], E_ + "generic_train", {
    "t": "Haritada çizdiğimiz yol buymuş. Yürüyeni hiç sormamıştık.", "n": "Turan, haritada bir renkti. Gelince ilk istediği battaniye oldu."})

# --- Moskova'nın krizi: kimsenin okumadığı madde
O("t45.247", "Kimsenin Okumadığı Madde", "Stalin Anayasası, madde 17: “Her birlik cumhuriyeti birlikten serbestçe ayrılma hakkını saklı tutar.” Açlık, sürgün ve fısıltı bir araya geldi; Kiev'de bir profesör derste maddeyi yüksek sesle okudu. Ertesi gün sınıf boştu, bir hafta sonra meydan dolu. Moskova'da bir memur anayasanın bütün nüshalarının sayısını soruyor.\\n\\n§YSovyet Çatlağı 100'e ulaşırsa birlik artık Stalin hayattayken de dağılabilir.§!", [
    ("Maddeyi on beş dilde bas.", "set_global_flag = t45_moskova_krizi\n" + catlak(10) + sov(12) + pp(-40), 5), ("İzle. Ateşin yönü değişebilir.", "set_global_flag = t45_moskova_krizi\n" + sov(4) + sd(0.03), 9)], E_ + "generic_riot", {
    "n": "Bu madde gerçek, meydan ise kurgu. Süs olsun diye yazılan haklar en tehlikelisidir: bir gün birisi süs olduğunu unutur."})

# --- Dağılmadan sonra: her yol kendi cevabını verir
def petrol(): return varsa("AZR", opinyon("AZR", "t45_ittifak")) + gecim(-8) + "add_offsite_building = { type = industrial_complex level = 1 }\n"
O("t45.255", "Ankara Ne İstiyor?", "Birlik dağılalı yüz gün oldu. Çankaya'da büyük masada tek harita var, etrafında altı kişi ve altı ayrı kalem. Washington'dan gelen kâğıt kısa: “Kafkasya için asker ve garanti veremeyiz.” Kapıda iki ziyaretçi bekliyor: Ankaralı bir sürgün, Mehmet Emin Resulzade; İstanbullu bir sürgün, Şeyh Şamil'in torunu Said Şamil. Aynı çaydanlıktan içiyorlar.", [
    ("Tanı, sınırı garanti et, toprak isteme.", "".join(varsa(t, f"give_guarantee = {t}") for t in ("GEO", "AZR", "ARM")) + iyi("GEO", "AZR", "ARM") + ist(0.03) + sd(-0.02) + sonra("t45.256", 60), 10),
    ("Bakü'ye mühendis, Ankara'ya petrol.", petrol() + bati(-2) + sonra("t45.256", 60), 7, "OR = {\n\t" + Y("devlet") + "\n\t" + Y("demirag") + "\n\t" + Y("aydinlanma") + "\n}"),
    ("Kırat'ı Kars'tan yük trenine: serbest ticaret.", iyi("GEO", "AZR", "ARM", m="t45_ittifak") + gecim(-6) + bati(4) + sonra("t45.256", 60), 8, Y("demokrat")),
    ("Orduyu Hazar'a indir.", "add_state_claim = 229\nadd_state_claim = 231\n" + sd(0.1) + bati(-20) + iyi("GEO", "ARM", m="t45_dusmanlik") + varsa("AZR", opinyon("AZR", "t45_gerginlik")), 4, "OR = {\n\t" + Y("turan") + "\n\t" + Y("enver") + "\n}"),
    ("Şamil'in torununu Dağıstan'a uğurla.", iyi("DAG", "AZR", m="t45_ittifak") + ulku(8) + sonra("t45.256", 60), 7, "OR = {\n\t" + Y("hanedan") + "\n\t" + Y("mukaddes") + "\n}"),
    ("Dağılan birlik yerine gönüllü birlik öner.", iyi("GEO", "ARM", "AZR", "UKR") + bati(-8) + pop("communism", 0.03) + ulku(8) + sonra("t45.256", 60), 7, Y("sosyalist"))], E_ + "generic_conference", {
    "n": "Komşunun evi dağılınca herkes kendi rüyasını enkazda arar. Enver 1918'de Bakü'yü aldı, üç ay sonra geri verdi; 1922'de aynı rüyanın peşinde öldü. İki uyarı da masada.",
    "k": "Kimsenin toprağında gözümüz yok cümlesi, ancak alabileceğin gün bir anlam taşır."})
O("t45.256", "Dördüncü İmza", "1934'te Kafkas sürgünleri bir konfederasyon kâğıdı imzalamıştı: Azerbaycan, Gürcistan, Kuzey Kafkasya. Ermenilerin yeri boş kaldı. Şimdi aynı kâğıt Kars'ta, taş bir okulun sınıfında. Resulzade, Said Şamil ve Paris'teki Gürcü sürgün hükümetinin seksenlik temsilcisi sıralara sığmaya çalışıyor. Erivan'ın temsilcisi kapıda durdu: “Ben o sıraya oturmadan önce 1915'i konuşacağız.”", [
    ("“Otur. Oradan başlayalım.”", pp(-120) + ist(-0.04) + rejim(0.05) + bati(5) + varsa("ARM", opinyon("ARM", "t45_ittifak")) + sonra("t45.257", 120), 5, "country_exists = ARM\ncountry_exists = AZR\ncountry_exists = GEO"),
    ("“Üç imza yeter.”", iyi("GEO", "AZR", "DAG", m="t45_ittifak") + varsa("ARM", opinyon("ARM", "t45_dusmanlik")), 8), ("“Bu sınıf yarın lazım, toplanın.”", pp(30), 3)], E_ + "generic_sign_treaty1", {
    "n": "Bütün Kafkas birlikleri aynı yerden kırıldı: sınır değil, hafıza. Masaya ilk konması gereken en son konuldu, çoğu zaman da hiç konulmadı.",
    "k": "Ağır bir cümle. Ama ağır cümleler kurmadan hafif bir sınır kurulmuyor.", "s": "Halklar birbirini affetmeyi bilir. Devletler özür dilemeyi bilse."})
O("t45.257", "Kafkasya Konfederasyonu", "Dört imza. Gümrük tek, posta tek, ordu dört. Kars garında tabelayı değiştiren usta dört alfabeyi sığdıramadı, tabelayı büyüttü. Erivan'dan gelen ilk trenden yaşlı bir kadın indi, 1920'den beri elinde tuttuğu anahtarı istasyon şefine uzattı. Şef anahtarı aldı, baktı, geri verdi: “Sizde kalsın teyze. Kapıyı birlikte ararız.”", [
    ("Tabela olduğu gibi kalsın.", fikir_ekle("t45_dort_imza") + "if = {\n\tlimit = { is_in_faction = no }\n\tcreate_faction = t45_dort_imza_birligi\n" + gir("".join(f"if = {{ limit = {{ country_exists = {t} {t} = {{ is_in_faction = no }} }} add_to_faction = {t} }}\n" for t in ("GEO", "AZR", "ARM", "DAG"))) + "\n}\n" + iyi("GEO", "AZR", "ARM", "DAG", m="t45_ittifak"), 10)], E_ + "generic_handshake", {
    "n": "Bu sayfa hiçbir kitapta yok. Yazılabilmesi için dört başkentin aynı gün kaybetmeyi göze alması gerekiyordu. Bu yüzden nadirdir, bu yüzden güzeldir."})
loc("t45_dort_imza_birligi", "Kafkasya Konfederasyonu")
fikir("t45_dort_imza", "Dört Alfabeli Tabela", "Kars garında. Turistler fotoğrafını çekiyor, makinistler okumadan geçiyor.", "generic_morale_bonus", "stability_factor = 0.1\ntrade_opinion_factor = 0.2\nconsumer_goods_factor = -0.04\narmy_core_defence_factor = 0.1\npolitical_power_factor = 0.1")
YON_AZ = "if = { limit = { country_exists = AZR } AZR = { set_politics = { ruling_party = democratic elections_allowed = yes } } }\n"
O("t45.258", "Bağırov Gemi Değiştiriyor", "Bakü'de on dokuz yıldır kurşuna dizilecekler listesini imzalayan Bağırov, dün gece millî bayrağı astırdı. Hapisten çıkanlar meydanda. Birinin cebinde eski bir dikte kâğıdı var. Bağırov Ankara'ya telgraf çekti: “Kardeşiniz emrinizdedir.”", [
    ("Resulzade'yi uçağa bindir.", YON_AZ + varsa("AZR", opinyon("AZR", "t45_ittifak")) + pp(-50) + ist(0.02), 10),
    ("Zarfı aç. Sekiz kişiyi hükümete çağır.", YON_AZ + bati(4) + ist(0.04) + ulku(4), 12, "has_country_flag = t45_ildirim_zarfi"),
    ("Tecrübeli adamdır, kalsın.", "if = { limit = { country_exists = AZR } AZR = { set_politics = { ruling_party = neutrality elections_allowed = no } } }\n" + varsa("AZR", opinyon("AZR", "t45_dostluk")) + gecim(-5) + ist(-0.04) + bati(-3), 3)], E_ + "communists_cheer", {
    "n": "Her devrimin ilk sabahında eski rejimin en hızlı adamları yeni bayrağın en yakınında durur.", "t": "Resulzade otuz yıl bekledi. “Bir kere yükselen bayrak bir daha inmez” demişti. İndi, ama unutulmadı."})
