"""1950-61'in ara basamakları: küçük izinler, kaçan uyarılar, cunta içindeki dört son.
Kaynak: arastirma/12-1950-1961.md. Darbe son ayda değil, 1955-58'de verilen kararlarla önlenir.
6-7 Eylül'de ödül yoktur, yalnız bedelin büyüklüğü değişir. İdamı olumlayan dil kullanılmaz."""
from dsl import *
from icerik.temel import _b, _nb
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC, PROT, INONU
from icerik.duzen import sonra, ksil
T = " (Tarihî)"

# ---------------------------------------------------------------- 6-7 Eylül'e giden üç küçük izin
O("t45.483", "Birinci İmza: Salon", "Ağustos 1955. Kıbrıs Türktür Cemiyeti büyük bir salon istiyor. Başkanı gazeteci Hikmet Bil. Londra'da Kıbrıs konuşulacak, masada “halkımız galeyanda” demek işe yarar. Kâğıt bir salon tahsisi, üç satır. Kimse yağmadan söz etmiyor. (Olay gerçek bir sürece dayanır; izinlerin bu sırayla önüne gelmesi kurgudur.)", [
    ("Salonu ver.", bayrak("t45_izin_salon") + pp(20), 10), ("Kıbrıs'ı diplomatlar konuşsun.", pp(-20) + kurum(2), 4)], MEC, {
    "n": "Büyük kötülüklerin evrakı küçüktür. Her imza sahibinin elinde masum bir kâğıt kalır."})
O("t45.484", "İkinci İmza: Meydan", "Taksim'de miting için başvuru var. Emniyet müdürü kalabalığın büyük olacağını yazmış, kenarına da bir soru koymuş: “Engel olunacak mı?” Dışişleri'nden gelen not aynı sayfada: kalabalık iyi olur, fotoğraf çekilsin.", [
    ("İzin verilsin.", bayrak("t45_izin_meydan") + pp(20), 10), ("Londra bitene kadar miting yok.", pp(-25) + kurum(2), 4)], PROT)
O("t45.485", "Üçüncü İmza: Bekle", "5 Eylül. Polis müdürleri yarın için emir soruyor: kalabalık camlara yönelirse ne yapılacak? Cevap tek kelime olabilir. Kâtip kalemi hokkaya batırdı. Bir komiser, semt karakollarına gelen kamyon ihbarını da eklemiş, ihbar en alttaki kâğıtta.", [
    ("“Bekleyin.”", bayrak("t45_izin_bekle"), 10), ("“İlk camda müdahale.”", pp(-25) + kurum(3), 4)], MEC, {
    "n": "Bu kelime tutanağa geçmez. Sonradan herkes birbirine “ben beklemedim” der."})
O("t45.486", "Kırılmayan Cadde", "6 Eylül 1955. Radyo Selanik'teki bombayı duyurdu. Taksim'e gelenler oldu, bağıranlar oldu. Salon kapalı, meydan izinsiz, karakollar emirli. Ellerinde liste olan birkaç adam çevrildi, listeler toplandı. Beyoğlu'nda iki cam kırıldı.\\n\\nRum terzi sabah dükkânını her günkü saatte açtı. Bunun haber olmadığını kimse yazmadı. (Kurgu: gerçekte o gece binlerce yapı yağmalandı.)", [
    ("İki camın parası ödensin.", pp(-5), 10)], YAZ, {
    "n": "Önlenen felaketin anıtı olmaz. Önleyene de teşekkür edilmez, çünkü ortada bir şey yoktur."})

# ---------------------------------------------------------------- Küçük hayat, büyük işaret
O("t45.488", "Kahvehanede Çay", "Döviz bitti, kahve de. Kahveci nohut kavurdu, müşteri kokladı, sustu. Ertesi gün ocakta çay vardı. Tabelada hâlâ “Kıraathane ve Kahvehane” yazıyor. Bir emekli sordu: “Adını değiştirecek misin?” Kahveci tabelaya baktı: “Boya da ithal.”", [
    ("Rize'ye yol yap, çay bizim olsun.", bina(354, "infrastructure") + borc(3) + gecim(-3), 9), ("Son dövizi kahveye ver.", borc(6) + ist(0.03), 4), ("Nohudu övsün gazeteler.", kurum(-2) + gecim(2) + pp(15), 3)], YAZ, {
    "n": "Millî alışkanlıkların bazısı Merkez Bankası'nda doğar. Torunlar onu bin yıllık sanır."})
O("t45.491", "Gözü Bağlı Çocuk", "Mart 1954, Roma. Türkiye ile İspanya üç maçta birbirini eleyemedi: Madrid'de 1-4, İstanbul'da 1-0, burada 2-2. Dünya Kupası'na kimin gideceğini kura belirleyecek. Anlatılan o ki gözü bağlanan bir İtalyan çocuğu, Franco Gemma, kâğıdı çekti. Federasyon ise para atışından söz ediyor. Ankara'da radyonun başındakiler nefesini tuttu: Türkiye.", [
    ("Çocuğa bir davetiye gönder.", itibar(3) + ist(0.03), 10), ("Bir de millî plan yap, kuraya kalmayalım.", itibar(2) + kurum(2) + pp(-20), 5)], P + "upheaval_celebration", {
    "n": "On yıllık kalkınma tartışması yapılırken en büyük başarıyı gözü bağlı bir çocuk getirdi.", "m": "Nasip.", "k": "Torbada hakkımız vardı ki çıktı."})
O("t45.492", "Anlamı Kim Çaldı?", "1956. Pazar Postası'nda yeni bir şiir: anlam arka sıraya oturmuş. Muzaffer Erdost adını koydu, İkinci Yeni. İlhan Berk, Turgut Uyar, Edip Cansever, Cemal Süreya, Sezai Karakoç, Ece Ayhan aynı torbada; Cansever torbanın varlığını reddediyor. Attilâ İlhan, baskı döneminin şiiri bu, diyor.\\n\\nBasın savcısı bir dizeyi üç kez okudu. Suç bulamadı, bulamadığı için şüphelendi.", [
    ("Savcı şiiri sevmeye başlasın.", itibar(5) + kurum(2) + pp(-15), 8), ("Anlamını bilirkişiye sor.", itibar(-3) + kurum(-3) + pp(15), 5)], YAZ, {
    "n": "Açık konuşmak pahalıysa dil dolambaç öğrenir. Ama her dolambaç korkudan değildir, bazıları manzara içindir.", "s": "Ekmek dediğimizde hapse attılar. Bunlar ekmeğe başka ad buldu."})
O("t45.490", "Cetvel", "Başbakan haritanın üstüne eğildi, cetveli Aksaray'dan surlara koydu. Cetvelin altında bir mahalle, iki hamam, bir mescit kaldı. Şehri yıllarca planlayan Henri Prost'un sözleşmesi çoktan bitmiş. Mimar mescidi gösterdi. Dindar seçmenin partisi sustu. Cetvel kımıldamadı.", [
    ("Çizgi düz olsun." + T, bina(797, "infrastructure", 2) + borc(9) + pp(50) + ist(0.02) + itibar(-4), 10), ("Yolu mescidin etrafından dolaştır.", bina(797, "infrastructure") + borc(6) + itibar(3) + pp(-10), 6), ("Önce gecekonduya su.", gecim(-7) + borc(4) + ist(0.03) + pp(-40), 5)], GOST, {
    "n": "Geniş cadde geleceği gösterir, fakat yalnız arabası olana. 1950'lerde şehirlerin nüfusu on yılda yarıdan fazla arttı, çoğu caddeden uzakta oturdu.",
    "m": "Yüz yıllık mescidi bizimkiler yıktı. Karşı taraf yıksa ayağa kalkardık.", "k": "Plan istedik, statükocu dediler. Plansız yol da bir yere çıkıyor, mezarlığa."})
O("t45.489", "Kim?", "Kim dergisi kapatıldı. Yazarı Şahap Balcıoğlu, Amerikalı bir gazetecinin Başbakan'ı eleştiren yazısını bastığı için hüküm giydi. Ertesi hafta bayide yeni bir dergi: Mim. Aynı kâğıt, aynı imzalar. Savcı bir tane aldı, para üstünü beklerken bayiye sordu: “Öbürü kaldı mı?” (Savcının alışverişi kurgudur.)", [
    ("Mim'i de kapat.", kurum(-5) + bati(-4) + subay(4) + pp(20) + sonra(493, 40), 10), ("Harfleri rahat bırak.", fikir_sil("t45_sansur") + kurum(7) + bati(4) + rejim(0.05) + pp(-40), 4)], E_ + "journalists_speech", {
    "n": "Yabancı bir dergi, 1954'ten 1960 başına kadar basın davalarında dokuz yüze yakın mahkûmiyet saydı. Saymak serbestti, çünkü dergi yabancıydı."})
O("t45.493", "Alfabe", "Mim kapandı, Cim çıktı. Savcılıkta kâtip alfabeyi duvara astı, kapananların üstünü çiziyor. Yirmi dokuz harf var, üç harf yasadışı. Dergilerin tirajı her kapanışta arttı. Kâtip sordu: “Ğ ile başlayan dergi olur mu?” Savcı düşündü. (Kurgu.)", [
    ("Alfabeyi bitir.", kurum(-6) + bati(-5) + itibar(-5) + subay(5), 4), ("Duvardan indir.", fikir_sil("t45_sansur") + kurum(6) + rejim(0.04), 8)], YAZ, {"n": "Yasak, okuru az olan dergiye en iyi reklamdır."})

# ---------------------------------------------------------------- Kışlanın son uyarıları
O("t45.487", "Dokuz Subay", "Aralık 1957. Binbaşı Samet Kuşçu kapıda: arkadaşları hükümeti devirmeyi konuşuyor, adları var. Dosyadaki subayların çoğunun evi kiralık, ayın yirmisinden sonra bakkala veresiye yazdırıyorlar. Bir tanesinin karısı ordu evinde garsona bahşiş veremediği için ağlamış. Bu da dosyada, “önemsiz” başlığı altında.", [
    ("Kuşçu'ya inan, orduyu ayıkla.", subay(14) + kurum(-5) + pp(30) + "army_experience = -15\n", 4),
    ("Mahkemeye bırak." + T, subay(9) + pp(10), 10),
    ("“Önemsiz” başlığını aç. Maaş, lojman, itibar.", bayrak("t45_fren_kisla") + subay(-16) + borc(4) + gecim(2) + pp(-60), 4)], P + "turkish_soldiers", {
    "n": "Askerî mahkeme dokuz subayı beraat ettirdi, ihbar edeni iki yıl hapse mahkûm etti. Böylece hem örgüt kurtuldu hem bir daha kimse ihbar etmedi.",
    "k": "Subay siyasetten uzak dursun dedik. Maaşından uzak durmasını kimse söylememişti, kendiliğinden oldu."})
O("t45.495", "Kiraz Bahçesindeki Füze", "Ekim 1959. Amerikalılar Jüpiter füzeleri getirmek istiyor, anlaşma gizli. Yer İzmir civarı. Köylüler tel örgünün içinde kalan kirazı soruyor: toplayabilecekler mi? Yüzbaşı cevabı şifreyle sordu, cevap şifreyle geldi: “Kiraz bilgimiz dışındadır.”", [
    ("Füzeler gelsin." + T, bati(9) + sov(11) + bina(339, "anti_air_building", 2) + bayrak("t45_jupiter"), 10), ("Gelsin ama Meclis bilsin.", bati(5) + sov(9) + kurum(7) + bayrak("t45_jupiter") + pp(-40), 5), ("Bahçe kalsın.", bati(-10) + sov(-6) + itibar(4), 3)], P + "turkish_soldiers", {
    "n": "Seni koruyan silah seni listeye de yazar. İki cümle aynı haritada doğrudur."})
O("t45.463", "Temmuzda Moskova", "12 Nisan 1960. Duyuruldu: Başbakan temmuzda Moskova'ya gidecek, Kruşçev de Ankara'ya gelecek. 1945'te Kars'ı isteyen kapı şimdi kredi teklif ediyor. Washington'da bir masa memuru Ankara dosyasını üst çekmeceye aldı. Terzi yazlık takım için ölçü aldı, prova temmuz başında.", [
    ("Bileti al." + T, sov(-10) + bati(-5) + itibar(5), 10), ("Önce Washington'a haber ver.", sov(-5) + bati(2), 6), ("Vazgeç.", bati(3) + sov(3), 2)], P + "inonu_diplomacy", {
    "n": "Darbeyi bu geziye bağlayanlar var, kanıtı gösterilmiş değil. Subayların toplanması gezi fikrinden yıllar eskiydi."})

# ---------------------------------------------------------------- 27 Mayıs'tan sonra: komitenin içindeki seçim
fikir("t45_dort_yil", "Dört Yıllık Plan", "Sandık ertelendi, plan çıktı. Yollar düzgün, raporlar düzgün, cevap hakkı yok. Komite kendi içindeki muhalefeti “yorgun arkadaşlar” diye anıyor.", "generic_disjointed_gov", "political_power_factor = 0.15\nproduction_speed_buildings_factor = 0.15\nindustrial_capacity_factory = 0.05\nstability_factor = -0.12\ntrade_opinion_factor = -0.15\nresearch_speed_factor = -0.04")
O("t45.465", "Peygamber Buyruğu", "Telefonun ucunda Cemal Gürsel, öbür ucunda İsmet İnönü. Gürsel, buyruklarınız bizim için peygamber buyruğudur, diyor. Hattın hafif bir cızırtısı var. İnönü'nün kulağı ağır işitir, bunu duydu.\\n\\nMadanoğlu'nun da bir fikri var: iki partinin insanları Kızılay'dan Sıhhiye'ye kol kola yürüsün.", [
    ("“Buyruğum şu: seçim tarihi verin.”", kurum(5) + bati(4) + pp(-30), 8), ("“Allah muvaffak etsin.”", kurum(-5) + pp(40) + subay(-4), 8), ("Yürüyüşü yap. İlk adımı sen at.", ist(0.07) + kurum(4) + subay(5) + pp(-60), 3)], GOST, {
    "n": "Darbe yapanların ilk ihtiyacı silah değil, saygı duydukları birinin onayıdır. Onay verilince ortak olunur.",
    "k": "Telefonu uzatan saygıdandı. Telefonu uzun tutmak tehlikeliydi.", "m": "Bir telefonla arayan, bir tabur da getirmişti."})
O("t45.466", "Liste", "Ekim 1960. Ağustosta 235 general ve binlerce subay emekli edildi. Şimdi 147 öğretim üyesi üniversiteden çıkarılıyor. Listede sağcı da var solcu da, tembel de var, listeyi öven makaleyi yazan da. Rektör Sıddık Sami Onar istifa etti. Nisanda polis üniversiteye girdiğinde de o rektördü.\\n\\nSivas'ta bir kampta Kürt ve Alevi ileri gelenleri tutuluyor. Onların listesi gazetede yok.", [
    ("İmzala." + T, kurum(-12) + bati(-3) + subay(8) + itibar(-6) + pp(40), 10), ("147'yi sil, generaller kalsın.", kurum(3) + subay(6) + pp(-30), 5), ("Üç listeyi de yırt. Kampı aç.", kurum(9) + ist(0.04) + subay(12) + pp(-90) + itibar(4), 3)], MEC, {
    "n": "Anayasa profesörlerini darbenin sabahında uçakla getirip anayasa yazdırdılar. Aynı yılın güzünde meslektaşlarını attılar.",
    "s": "Hürriyet diye bağırdığımız bahçeden hocalarımızı çıkardılar.", "m": "Kamptakilere suçlarını soran olmadı. Cevap hazır değildi."})
O("t45.467", "On Dörtler", "13 Kasım 1960, sabaha karşı. Komite ikiye ayrıldı. Madanoğlu'nun tarafı sandığa dönmek istiyor. Alparslan Türkeş ve arkadaşları memleketin önce düzeltilmesini, bunun da zaman almasını istiyor. Kapılarda jip var. Jiplerin hangi adrese gideceğini gecenin nöbetçi subayı yazacak, kalem sende.", [
    ("On dört kişiye on dört uzak elçilik." + T, subay(4) + bati(5) + kurum(4) + sonra(469, 238), 10),
    ("Jipler öbür adreslere gitsin. Dört yıl lazım.", fikir_ekle("t45_dort_yil") + bati(-10) + kurum(-12) + rejim(-0.15) + pop("fascism", 0.05) + sonra(468, 240), 2),
    ("Hepsi kışlaya, hemen sandık.", kurum(9) + rejim(0.12) + bati(8) + subay(14) + pp(-100) + sonra(419, 120), 3)], PROT, {
    "n": "Cuntalar memleketi kurtarır, sonra birbirinden kurtulur. Sürgündekiler bir süre sonra parti kurar.",
    "t": "1944'te tabutlukta olan, 1960'ta radyodaydı, kışın uçakta. Yol uzundu, unutmadı."})
O("t45.468", "Dört Yılın Birincisi", "Yaz 1961. Dört Yıllık Plan'ın birinci raporu kusursuz: yol, okul, fabrika. Son sayfada küçük bir çizelge var, “memnuniyet yüzde 100”. Aynı yüzdeyi 1946'da gören bir müfettiş raporu kapattı. Yassıada'nın hükmü çekmecede, kimse çekmeceyi açmak istemiyor. (Kurgu.)", [
    ("Sandığı getir, çekmeceyi kilitle. Kimse asılmayacak.", fikir_sil("t45_dort_yil") + kurum(10) + rejim(0.15) + subay(10) + bati(6) + sonra(419, 90), 6),
    ("Planın üç yılı daha var.", bina(49, "industrial_complex") + kurum(-8) + subay(18) + ist(-0.06) + bati(-8) + pp(60) + sonra(427, 200), 5)], MEC, {
    "n": "Aceleyle düzeltilen memleket, düzelten gittiği gün eski hâline döner. Gitmezse o da eskir."})
O("t45.469", "Yüzde Altmış Bir Virgül Yedi", "9 Temmuz 1961. Yeni anayasa oylandı: yüzde 61,7 evet. Anayasa Mahkemesi, sendika, özerk üniversite, iki meclis. Karşı propagandaya izin yokken her beş kişiden ikisi hayır dedi. Radyo sonucu bayram gibi okudu, köydeki muhtar sandık tutanağını iki kez katladı: orada hayır kazandı.", [
    ("Hayır diyenleri de oku radyoda.", kurum(12) + rejim(0.1) + ist(0.04) + subay(3) + bayrak("t45_secim_61") + sonra(418, 69), 6), ("Yalnız sonucu oku." + T, kurum(9) + rejim(0.08) + bayrak("t45_secim_61") + sonra(418, 69), 10)], E_ + "election_vote", {
    "n": "Türkiye'nin en geniş hürriyetlerini yazan anayasa bir darbenin kâğıdına yazıldı. İkisi de doğrudur, biri ötekini silmez.",
    "s": "Grev hakkı ilk kez kâğıtta. Kâğıttan fabrikaya iki yıl daha yürüyecek.", "m": "Hayır dedik, sonbaharda sandıkta adını koyduk."})
O("t45.420", "Son Gündem Maddesi", "24 Ekim 1961, saat 09.14. Seçim oldu, devrilen partinin mirasını isteyenler çok oy aldı. Üç gün önce İstanbul'da bir grup subay imza attı: bu sonuç tanınmayacak, son an 09.15. Çankaya'da parti başkanlarının önünde bir kâğıt var: cumhurbaşkanlığına aday çıkarılmayacak, af şimdilik konuşulmayacak. Kalem ellerinde. Duvar saati bir dakika ileri mi geri mi, kimse sormaya cesaret edemedi. (Dakika kurgudur, son an gerçektir.)", [
    ("İmzala. Meclis açılsın." + T, kurum(-3) + rejim(-0.04) + ist(0.04) + subay(6) + sonra(421, 121), 10),
    ("İmza yok. Meclis 09.15'te açılır.", kurum(12) + rejim(0.1) + ist(0.04) + bati(5) + subay(10) + sonra(421, 121), 5, kosul("kurum", 50)),
    ("Kalemi bırak. Sandık iptal.", "set_politics = { ruling_party = neutrality elections_allowed = no }\n" + bayrak("t45_cunta") + fikir_ekle("t45_sansur", "t45_dort_yil") + rejim(-0.35) + kurum(-20) + bati(-12) + ist(-0.15) + sonra(427, 150), 1)], MEC, {
    "n": "Seçimi kazananlar, kazandıkları seçimin geçerli sayılması için imza verdi. Demokrasi o sabah içeri girdi ama kapıda kimlik gösterdi.",
    "k": "Meclis açıldı, buna şükrettik. Şükretmemiz gerekmesi asıl meseleydi."})
O("t45.421", "22 Şubat", "1962. Albay Talat Aydemir'in Harp Okulu tankları Ankara'da. Başbakanlıkta ışık yanıyor. İhtilal bir kez olunca yüzbaşılar bunu bir usul sandı. Birlikler birbirine telefon ediyor, kimse ilk ateş eden olmak istemiyor. Bir er tankın üstünde simit yiyor, sokaktan geçen çocuk tankın kaç kilometre yaptığını sordu.", [
    ("Dönsünler, ceza yok." + T, subay(-8) + kurum(-2) + ist(0.04) + pp(-30), 10), ("Dönsünler, mahkeme var.", subay(8) + kurum(8) + rejim(0.04) + pp(-60), 5), ("Erleri kışlaya kendi subayı götürsün, sonra üçümüz konuşalım: maaş, terfi, anayasa.", subay(-18) + kurum(6) + pp(-120) + borc(4), 4)], P + "turkish_soldiers", {
    "n": "Aydemir affedildi, ertesi yıl yeniden denedi, sonra idam edildi. 27 Mayıs'ın açtığı kapıdan ilk geçmek isteyen, kapıyı yapanların arkadaşıydı."})
O("t45.427", "Anayasasız Sabah", "Sandıksız yönetimin ilk baharı. Komite toplantısında bir albay söz aldı: memleketi asıl şimdi kurtarmak lazım, bu komiteden. Kimse gülmedi. Pencereden Harp Okulu'nun öğrencileri görünüyor, her sınıf bir öncekinden daha çok kurtarıcı yetiştiriyor. (Kurgu.)", [
    ("Yeter. Sandık, hemen.", fikir_sil("t45_dort_yil") + kurum(6) + rejim(0.1) + subay(8) + pp(-80) + sonra(419, 75), 8),
    ("Albayı emekli et.", subay(20) + kurum(-6) + ist(-0.08) + gecim(4) + sonra(427, 240), 4)], PROT, {
    "n": "Silahla gelen, silahla gelinebileceğinin ispatıdır. Her sabah kendi ispatına uyanır."})

# ---------------------------------------------------------------- 1939'un gölgesi, ordunun kamyonu, çekmecedeki plan (İkinci Adam, 2. cilt)
fikir("t45_yedek_parca", "Yedek Parça Yok", "Orduda yirmi sekiz ayrı marka kamyon var. Birinin contası ötekine uymuyor. Tümen sayısı haritada güzel duruyor, yolda duruyor.\\n\\n§YAnkara§! kararlarındaki Tek Tip Kamyon ile kalkar.", "generic_manpower_bonus", "army_org_factor = -0.05\nsupply_consumption_factor = 0.08\nproduction_factory_efficiency_gain_factor = -0.05")
O("t45.464", "Yirmi Sekiz Çeşit Kamyon", "Teftiş raporu: orduda yirmi sekiz marka kamyon var. Kimi İngiliz, kimi Alman, kiminin markasını şoförü bile bilmiyor. Memleketin bütün akaryakıt deposu yaklaşık yüz bin ton, çimento fabrikalarının hepsi İstanbul'da. Ustabaşı, üç kamyondan bir kamyon yapmış, adını “Koalisyon” koymuş.", [
    ("Koalisyon'u örnek al: sök, tak, yürüt.", fikir_ekle("t45_yedek_parca") + "army_experience = 5\n", 10), ("Savaş yok artık. Tarlaya ver bir kısmını.", fikir_ekle("t45_yedek_parca") + gecim(-3) + sov(1), 6)], P + "turkish_soldiers", {
    "n": "Tarafsızlığın lojistiği budur: herkesten biraz almış, kimseden yedek parça istememişsin."})
O("t45.496", "Yirmi Üç Gün", "Temmuz 1945. Başbakan Saracoğlu Sarper'in raporunu okuyor, boğazlar maddesinde gözlüğünü çıkardı. Eylül 1939'da Moskova'da yirmi üç gün bekletilmişti. Şartlardan ilki aynıydı: Çanakkale'nin ortak savunulması. O zaman Kremlin'in karşısında Hitler'le dost bir Moskova vardı, şimdi Hitler'i yenmiş bir Moskova var. Raporun kenarına tarihi yazdı, 1939'un dokuzunu düzeltip beş yaptı, sonra yine dokuz yaptı. (Sahne kurgudur, 1939 görüşmeleri gerçektir.)", [
    ("Eski dosyayı Londra ve Washington'a göster.", bati(4) + pp(-15), 10), ("Dosya kalsın, hafıza yeter.", sd(0.02) + pp(15), 6)], MEC, {
    "n": "Talepler Stalin'in zafer sarhoşluğuna yorulur. Oysa madde 1939'da da masadaydı, 1940'ta Berlin'e de yazıldı. Değişen istek değil, isteyenin boyuydu."})
O("t45.494", "Çekmecedeki Plan", "Ağustos 1947. Beş yıllık ivedili sanayi planı Başbakanlıktan geri döndü: 696.920.000 lira, yarısından azı Sümerbank'a, kalanı Etibank'a. Kapağında reddin sebebi yazmıyor. İnönü sonradan, plan bana ulaştırılmadı, diyecek. Şevket Süreyya Aydemir'in kendi anlatımı bu, o da planın sahibiydi.\\n\\nÇekmece kilitli değil. Kim koydu, kimse söylemiyor.", [
    ("Anahtarı aramaya gerek yok. Uygula.", bina(343, "industrial_complex") + bina(353, "infrastructure") + borc(6) + bati(-5) + pp(-60), 6, "has_completed_focus = T45_oz_rapor\n"),
    ("Çekmeceyi kapat. Aydemir başka göreve." + T, bati(3) + borc(-2) + kurum(-2), 10), ("Kim sakladıysa çıksın, Meclis'e anlatsın.", kurum(5) + pp(-35) + rejim(0.03), 4)], GOST, {
    "n": "Bir plan reddedilirse tartışılır. Kaybolursa efsane olur. Türkiye'nin sanayi tarihinde ikinci türden çok evrak var.",
    "k": "Parasını sayacak adam yetiştirmiştik. Plan ondan büyük geldi diye adamı değiştirdik."})
