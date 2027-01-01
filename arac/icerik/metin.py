"""Metin cilası: olay, seçenek ve odak metinlerinin son hâli.

Öteki içerik dosyaları olayı kurar (kimlik, etki, koşul, resim); burası yalnız metni değiştirir.
Anahtar, oyunun metin anahtarıdır: t45_e9_d (olay gövdesi), t45_e9_t (başlık), t45_e9_s_a (seçenek),
T45_terhis_desc (odak açıklaması). Olay gövdesi değişince “Tarihçinin notu” ve dört anlatının
paragrafı yerinde kalır. Olmayan bir anahtar hata verir: olay silindiyse metni de buradan silinmeli.

Kurallar: olgu (tarih, sayı, kişi) değişmez; gerçek kişiye kaynağı olmayan söz yazılmaz;
seçenek metni etkinin yaptığı işi söyler. Kaynak: /arastirma/01, 03, 06, 09.
"""
import dsl

NOT = "\\n\\n§YTarihçinin notu:§! "
P = "\\n\\n"  # paragraf arası

M = {
    # --- Haziran 1945: açılış haftası ---------------------------------------
    "t45_e1_d": "Büyükelçi Selim Sarper, Hariciye Komiseri Molotov'un karşısında. Konu, Moskova'nın 19 Mart'ta yenilemeyeceğini bildirdiği dostluk antlaşmasının yerine ne konacağı. Molotov sözü dolaştırmıyor. Önce sınır: 1921'de çizilirken Sovyetler zayıftı, o günün haksızlığı düzeltilmeli. Kars ile Ardahan. Sonra Boğazlar: Türkiye orayı tek başına koruyamaz, Sovyetler'e üs verilmeli, Montrö de yeniden yazılmalı." + P +
                "Sarper toprak konusunu görüşmeyeceğini söyledi. Şifre Ankara'ya gitti. Sokakta kimsenin haberi yok: ekmek hâlâ karneyle, asker hâlâ silah altında, Avrupa'da savaş biteli bir ay olmuş. Herkes terhisi bekliyordu.",
    "t45_e2_d": "Halk Partisi Meclis Grubu kapalı oturumda. Okunan kâğıdın altında dört imza var: eski başbakan Celâl Bayar, Aydınlı çiftçi Adnan Menderes, edebiyat tarihinin hocası Fuad Köprülü, eski vali Refik Koraltan. İstedikleri yeni bir şey değil, anayasada zaten yazan şey: Meclis hükümeti gerçekten denetlesin, yurttaş hakkını gerçekten kullanabilsin, parti kendi içinde serbestçe konuşsun." + P +
                "Takrir 7 Haziran'da verilmişti, 12 Haziran'da oylandı. Dört imza sahibinden başka kabul diyen çıkmadı. Aynı Meclis bir gün önce toprak kanununu geçirmişti. İki olay arasında bağ kuran da var, kurmayan da; ikisi de aynı koridorda yürüyor.",
    "t45_e3_d": "Meclis bu kanunu kıştan beri konuşuyor. 11 Haziran'da 345 oyla kabul edildi. Kavganın adı on yedinci madde: ortakçının, kiracının, tarım işçisinin yıllardır sürdüğü toprak, sahibine belli bir pay bırakılarak ona verilebilecek. Kâğıt üstünde bu, devletin elinin ağanın tarlasına uzanması demek. Kürsüde en çok ses de kendisi toprak sahibi olan mebuslardan çıktı." + P +
                "Otuz yedi ilde yapılan ankete göre altmış bir bin aile büsbütün topraksız. Ama tapu tek başına ekin bitirmiyor: öküz, saban, tohumluk, bir de hasada kadar dayanacak kredi lazım. Kanunda bunların da adı geçiyor. Kasada karşılığı var mı, o ayrı soru.",
    "t45_e5_d": "Yıkık Berlin'in dışında, ayakta kalmış bir sarayda üç galip dünyayı konuşuyor. Türkiye masada yok, gündemde var. Stalin Kars ile Ardahan'ı da Boğazlar'da üssü de açtı. Truman'ın aklı başka yerde: Tuna'dan Boğazlar'a bütün uluslararası su yolları herkese açık olsun istiyor. Churchill konferansın ortasında seçimi kaybetti, sandalyesine Attlee oturdu." + P +
                "Karar çıkmadı. Üç devlet Montrö'nün değişmesi gerektiğinde birleşti, nasıl değişeceğinde ayrıldı; her biri görüşünü Ankara'ya kendisi bildirecek. Hariciye'de okunan özet tek cümle: bizi konuştular, bize sormadılar.",
    "t45_e6_d": "Takrir reddedildi ama imza sahipleri susmadı. Menderes ile Köprülü, Ahmet Emin Yalman'ın Vatan'ında yazmaya başladı; grupta söyletilmeyeni gazete sütununda söylediler. 21 Eylül'de ikisi de partiden çıkarıldı. Koraltan arkadaşlarını savununca sıra ona geldi. Bayar kimsenin kendisini kovmasını beklemedi: önce İzmir mebusluğunu, sonra partiyi bıraktı." + P +
                "Yirmi yıldır partiden atılmak siyasetten silinmek demekti. Bu sefer atılanların gidecek bir yeri olabilir. Ankara'da herkes bunu bekliyor, kimse yüksek sesle söylemiyor.",
    "t45_e7_d": "İnönü Meclis'in yeni yasama yılını açıyor. Mebuslar her 1 Kasım'da olduğu gibi uzun bir icraat dökümü bekliyor. Nutkun ortasında bir cümle salonu değiştiriyor: tek eksiğimiz, hükümet partisinin karşısında bir parti bulunmamasıdır. Arkasından somut sözler geliyor: seçim tek dereceli olacak, kanunlardaki antidemokratik hükümler ayıklanacak." + P +
                "Aynı nutukta Moskova'ya da cevap var: toprak ve hak pazarlığı yok. İki cümle yan yana duruyor. Biri dışarıya kapıyı kapatıyor, öteki içeride bir kapıyı aralıyor. Hangisinin ötekini mümkün kıldığını dinleyenler kendi aralarında tartışacak.",
    "t45_e9_d": "Sabah Beyazıt'ta, üniversitenin önünde toplandılar. Ellerinde bayraklar, balyozlar ve bir gün önceki Tanin: Hüseyin Cahit Yalçın'ın “Kalkın Ey Ehli Vatan” başlıklı yazısı. Üç bin kadar öğrenci Cağaloğlu'na yürüdü, Zekeriya ve Sabiha Sertel'in Tan gazetesine girdi. Makineler kırıldı, hurufat sokağa saçıldı. Sonra sıra sola yakın kitapçılara geldi. Kalabalık Büyük Doğu'nun önünde durup Necip Fazıl'ı alkışladı." + P +
                "Vali Lütfi Kırdar önceden uyarılmıştı. Polis oradaydı ve seyretti. Akşam olduğunda gözaltında kimse yoktu.",
    "t45_e12_d": "Celâl Bayar kuruluş dilekçesini verdi. Yanında Menderes, Köprülü ve Koraltan var. Partinin adı Demokrat. Programı Halk Partisi'ninkine şaşırtacak kadar benziyor; fark devletin iktisattaki yerinde ve hürriyet kelimesinin kaç kere geçtiğinde. Kahvelerde ilk hüküm hazır: danışıklı dövüş. Bayar'ı Atatürk'ün son başbakanı diye bilenler, Paşa'nın izni olmadan yaprak kıpırdamayacağını söylüyor." + P +
                "Sonra Anadolu'dan haber gelmeye başladı. Kasabalarda ocak açmak için sıraya girenler, genel merkezin yetiştiremediği üye defterleri, kahvede ilk kez yüksek sesle edilen laflar. Danışıklı dövüşe bu kadar seyirci gelmez.",
    "t45_e13_d": "Önce direkleri göründü. Japonya'nın teslim belgesinin güvertesinde imzalandığı zırhlı, 5 Nisan'da Dolmabahçe açığına demirledi. Taşıdığı yük bir tabut: 1944'te Washington'da ölen Büyükelçi Münir Ertegün. Herkes bunun bir cenaze olduğunu biliyor, kimse cenazeye gider gibi davranmıyor." + P +
                "İstanbul günlerdir hazırlanıyor. Sokaklar yıkandı, esnafa İngilizce tabela yazdırıldı, Abanoz Sokağı bile badanalandı. Tekel “Missouri” adında sigara çıkardı, Ticaret Odası gemiye on sekiz Kayseri halısı yolladı, hatıra pulu basıldı. Kars'ın istendiği yılın baharında Boğaz'da duran kırk beş bin ton çelik, herkese aynı şeyi düşündürüyor.",
    "t45_e15_d": "Seçim bir yıl öne alındı. Demokratların birçok ilde ocağı yeni açılmış, bazı illerde adayı bile yok. Kanun açık: oy herkesin gözü önünde atılacak, sayım kapalı kapı ardında yapılacak. Sandık kurulunda hâkim yok. Sayım bitince pusulalar yakılacak; itiraz edenin elinde gösterecek kâğıt kalmayacak." + P +
                "Sandıklar kapandı. Vilayetlerden gelen telgraflarda sayıdan çok şikâyet var: değiştirilen tutanaklar, sandık başından uzaklaştırılan müşahitler, jandarmanın gölgesinde oy veren köyler. Ankara Radyosu sonucu okumaya hazırlanıyor. Ne okuyacağı senin elinde.",
    "t45_e16_d": "Nota 7 Ağustos'ta geldi, beş madde. İlk üçü Washington'ın geçen kasımda söylediklerinden uzak değil: ticaret gemilerine her zaman açık, Karadeniz devletlerinin savaş gemilerine açık, ötekilere kapalı Boğazlar. Asıl mesele son ikisinde. Dördüncü madde Boğazlar rejimini yalnız Karadeniz'e kıyısı olan devletlerin yazmasını istiyor; Montrö'nün öteki imzacıları kapı dışarı. Beşincisi Türkiye ile Sovyetler'in Boğazlar'ı ortak vasıtalarla savunmasını istiyor. Bunun Türkçesi üs." + P +
                "Peker hükümeti daha ilk gününde bu kâğıdı masasında buldu. Aynı günlerde Truman danışmanlarına bu iş için savaşı göze aldığını söyledi. Ankara bunu henüz bilmiyor.",
    "t45_e17_d": "Cumartesi sabahı karar ilan edildi: bundan böyle bir dolar 280 kuruş. Dün 130 dolayındaydı. Cumhuriyet'in ilk büyük devalüasyonu bir gecede yapıldı. Hükümetin hesabı şöyle: savaş yıllarında biriken altın ve döviz kasada duruyor, ihracat pahalı kurla tıkanmış, yeni kurulan uluslararası kuruluşlara girmek için de paranın gerçek değerini kabul etmek gerek. İthalatın kapıları açılıyor." + P +
                "Pazarın hesabı daha kısa. İthal malın etiketi öğleden önce değişti: çivi, ilaç, lastik, basma. Tüccar dünkü malı bugünkü kurla satıyor. Maaş aynı.",
    "t45_e18_d": "İlk sayı 25 Kasım'da altı bin basıldı. Altıncı sayıda yetmiş bin; haftalık bir mizah gazetesi için duyulmamış bir sayı. Yazanlar Sabahattin Ali, Aziz Nesin ve Rıfat Ilgaz, çizen Mim Uykusuz. Adı, derde deva bulamayan hekimbaşıdan geliyor: derdini Marko Paşa'ya anlat. Hedef tahtasında karaborsacı, dalkavuk, Amerikan hayranı ve bizzat hükümet var." + P +
                "Toplatılınca başka adla geri geliyor: Malumpaşa, Merhumpaşa, Alibaba. Başlığın altındaki satır da her seferinde değişiyor. Birinde şu yazıyor: “Yazarları hapishanede olmadığı zamanlarda çıkar.” Kahvede gazeteyi yüksek sesle okuyan biri mutlaka bulunuyor; okuma bilmeyen de gülüyor.",
    "t45_e19_d": "İstanbul'da sıkıyönetim 1940'tan beri kalkmadı; komutanlığın bir tebliği mahkeme kararının yerini tutuyor. Tebliğ bugün çıktı. Esat Adil'in Türkiye Sosyalist Partisi de, Dr. Şefik Hüsnü'nün Türkiye Sosyalist Emekçi ve Köylü Partisi de kapatıldı. Onlarla birlikte altı ayda kurulan sendikalar ve Sendika, Ses, Gün, Yığın. Kırktan fazla kişi tutuklu." + P +
                "Haziranda Cemiyetler Kanunu değişince açılan kapı, aralıkta bir kâğıtla kapandı. Demokrat Parti'den itiraz gelmedi. Halk Partisi'nden de.",
    "t45_e20_d": "Washington'da öğle, Ankara'da akşam. Truman Kongre'nin iki meclisine birden sesleniyor: Amerika'nın siyaseti “silahlı azınlıkların ya da dış baskıların boyunduruk girişimlerine direnen özgür halkları desteklemek” olmalıdır. İstediği para dört yüz milyon dolar. Yüzü Türkiye'nin, tamamı orduya." + P +
                "Şartlar da kâğıtta olacak: Amerikan uzmanları gelecek, verilen silahın nerede kullanılacağına ve kime devredileceğine Washington karar verecek. Yıllardır yarım milyonu aşkın askeri silah altında tutan bir hazine için yüz milyon dolar nefes demek. Nefesin kimin ciğerinden alındığı sorusu şimdilik Meclis kulisinde kaldı.",
    "t45_e21_d": "Dil ve Tarih-Coğrafya Fakültesi, Atatürk'ün Anadolu'nun tarihi ve dilleri öğretilsin diye kurdurduğu okul. Şimdi koridorlarında birkaç ad fısıltıyla anılıyor: halk edebiyatında Pertev Naili Boratav, sosyolojide Behice Boran ile Niyazi Berkes, psikolojide Muzaffer Şerif'in çevresi. Suçlama, kürsüde solculuk. Delil diye gösterilen ders notları, köy araştırmaları ve çıkardıkları dergiler." + P +
                "Hukuk yolu hocaları kürsüden indiremedi. Şimdi konuşulan yol daha kısa: bütçede bu kürsülerin ödeneği tek satırla silinirse ne dava gerekir ne karar. Kürsü yoksa hoca da yok.",
    "t45_e22_d": "Bir günde iki metin. Gündüz Ankara'da Amerikan yardım antlaşması imzalandı. Akşam radyo Cumhurbaşkanı'nın beyannamesini okudu. İnönü haftalardır bir Başbakan Peker'i, bir Celâl Bayar'ı dinliyordu; biri muhalefetin ihtilalci yollara saptığını, öteki iktidarın baskısını anlatıyordu. Beyanname ikisine de aynı mesafeden konuşuyor: muhalefet kanun içinde çalışan bir partidir ve güven içinde yaşayacaktır; iktidar da asayişi korumakla yükümlüdür. Cumhurbaşkanı iki partiye karşı eşit derecede vazifelidir." + P +
                "Bir cumhurbaşkanı, genel başkanı olduğu partinin başbakanını bütün memleketin önünde muhalefetle aynı hizaya koydu. Peker'in bunu nasıl okuduğunu tahmin etmek zor değil.",
    "t45_e23_d": "Kuyucaklı Yusuf'un, Kürk Mantolu Madonna'nın yazarı son yıllarını mahkeme koridorlarında geçirdi. Markopaşa davaları, hapis, çıkınca yine dava. Pasaport istedi, vermediler. Geçinmek için kamyonla nakliyecilik yapmayı denedi. Mart sonunda bir taşıma işi diye Trakya'ya gitti; niyeti sınırı geçip Bulgaristan'a çıkmaktı." + P +
                "Yanında kılavuz olarak Ali Ertekin adında biri vardı. 2 Nisan 1948'de, Kırklareli yakınında, Istranca'nın ormanında başına vurularak öldürüldü. Ertekin'in emniyetle bağı olduğu söyleniyor. Sabahattin Ali kırk bir yaşındaydı.",
    "t45_e24_d": "4 Temmuz 1948, Amerikan bayramı. Ankara'da İktisadi İş Birliği Antlaşması imzalandı; Türkiye Marshall Planı'na bu kapıdan giriyor. Washington başta Türkiye'yi listeye almak istememişti: savaşa girmemiş, yıkılmamış, kasasında altını var. Ankara ısrar etti." + P +
                "Şimdi Amerikan uzmanları raporlarını yazıyor ve raporlar aynı yere çıkıyor. Avrupa'nın karnı aç; Türkiye ona buğday ve maden satmalı. Bunun için traktör, pulluk ve hepsinden önce yol lazım: demiryolu değil, kamyonun gidebileceği şose. Karabük'ün devamını, ağır sanayiyi isteyenlere verilen cevap kibar ve kısa: bu, planın işi değil.",
    "t45_e26_d": "Altı kez göndere çekilen bayrak, altı kez çalınan marş: Nasuh Akar, Gazanfer Bilge, Celal Atik, Yaşar Doğu, Mehmet Oktav, Ahmet Kireççi. İstiklal Marşı o kadar sık çalındı ki tribünde biri “Biraz da başka hava dinlesek” dedi. Pistte Ruhi Sarıalp üç adım atlamada bronz aldı. Madalya sıralamasında yedinciyiz: altı altın, dört gümüş, iki bronz." + P +
                "Londra hâlâ karneyle yaşıyor; ev sahibi kara ekmek yerken konuklara beyaz ekmek çıkardı. Minderdekilerin çoğu Anadolu köylerinden, karakucaktan geliyor. Yeşilköy'de yüz binler bekliyor. Gazeteler kahramanlara ev, para ve iş vaat edenlerin listesini basıyor.",
    "t45_e27_d": "4 Nisan 1949. Washington'da on iki devlet imza attı: Amerika, Kanada, İngiltere, Fransa, Belçika, Hollanda, Lüksemburg, Norveç, Danimarka, İzlanda, Portekiz ve İtalya. Liste Ankara'da satır satır okundu. İtalya'nın Atlantik'e kıyısı yok, savaşa da karşı safta girmişti. Türkiye dört yıldır Kızıl Ordu'yla sınırda göz göze ve listede değil." + P +
                "Verilen izahat coğrafya: Atlantik başka, Akdeniz başka. Hariciye koridorlarında başka bir cümle dolaşıyor: Truman'ın sözü nutuktu, bu ise antlaşma, ve biz antlaşmada yokuz. Yardım sürüyor, güvence yok.",
    "t45_e28_d": "Fevzi Çakmak 10 Nisan'da İstanbul'da öldü. İstiklal Harbi'nin Genelkurmay Başkanı, yirmi yılı aşkın ordunun başında kalan adam, Cumhuriyet'in Atatürk'ten sonraki tek mareşali, son yıllarında muhalefetin en ağır ismi. O akşam radyo programını değiştirmedi; müzik yayını sürdü. İlk öfke buna duyuldu." + P +
                "Cenaze günü tören planı tutmadı. Kalabalık tabutu arabadan aldı, omuzladı. Tekbirler ve Arapça dualarla Eyüp'e kadar yüründü. On sekiz yıldır ezanın Türkçe okunduğu şehirde on binlerce kişi yüksek sesle tekbir getiriyor, polis ne yapacağını bilmiyor. Seçime bir ay var.",
    "t45_e29_d": "Pazar sabahı. Sandık başında bu sefer hâkim var; oy kapalı bölmede zarfa giriyor, sayım herkesin gözü önünde yapılacak. Köylerden kasabaya kamyon kasasında, at sırtında, yaya inenler var. Katılım yüzde 89. Duvarlarda bir afiş: havaya kalkmış bir el ve üç kelime, “Yeter! Söz milletindir.”" + P +
                "Tarihte o gece radyo rakamları okudukça tablo belirdi: Demokratlar yüzde elliyi aşan oyla dört yüzü aşkın, Halk Partisi yüzde kırk dolayında oyla yetmiş kadar sandalye. Farkı bu kadar açan çoğunluk sistemini Halk Partisi kendi eliyle korumuştu." + P +
                "Senin Türkiye'nde sandıktan ne çıkacağını kurduğun ülke belirliyor.",
    "t45_e30_d": "16 Haziran 1950, Ramazan'ın arifesi. Yeni Meclis'in ilk işlerinden biri, Arapça ezan okuyana üç aya kadar hapis veren ceza fıkrası oldu: kaldırıldı. Oylamada Halk Partili mebuslar da kabul dedi; seçimden bir ay sonra kimse bu konuda karşı oy vermiş olmak istemedi. Kanun Türkçe ezanı yasaklamıyor, yalnız Arapçasını serbest bırakıyor." + P +
                "Minarelerden on sekiz yıldır duyulmayan kelimeler indi. Sokakta durup dinleyenler, ağlayanlar, başını çevirip yoluna devam edenler oldu. Ertesi gün “Tanrı uludur” diye başlayan ezanı okuyan tek müezzin çıkmadı.",
    "t45_e31_d": "25 Haziran'da Kuzey Kore ordusu 38. paraleli geçti; Birleşmiş Milletler üyelerinden asker istedi. Bir ay sonra Ankara cevabını açıkladı: 4.500 kişilik bir tugay. Karar Bakanlar Kurulu'nda alındı. Harbe asker göndermek anayasaya göre Meclis'in işi, Meclis ise tatilde. Muhalefet bunu soruyor, hükümet Birleşmiş Milletler andlaşmasını gösteriyor." + P +
                "Behice Boran'ın başında bulunduğu Barışseverler Cemiyeti kararı protesto etti; yöneticileri tutuklandı. Kahvede konuşulan başka: Kore nerede? Haritada gösterebilen az. Askerlik şubelerinde ise gönüllü yazılmak isteyenler var.",
    "t45_e32_d": "Üç yıl önce Atlantik Paktı imzalanırken Türkiye listede yoktu. Tarihte bugün Meclis antlaşmaya katılmayı onayladı ve Türkiye, Yunanistan'la aynı gün üye oldu. Beşinci madde artık Kars için de geçerli sayılacaktı: birine yapılan saldırı hepsine yapılmış olur. Bedeli de aynı kâğıttaydı: üsler, radarlar, başkasının savaş planında bir kanat olmak." + P +
                "Senin Türkiye'nde o kapının açılıp açılmadığını, Batı'nın sana ne kadar güvendiği belirliyor.",
    "t45_e34_d": "Nâzım Hikmet on iki yıldır içeride. 1938'de iki ayrı davada, orduyu ve donanmayı isyana teşvikten toplam yirmi sekiz yıl aldı. Bursa Cezaevi'nde dokuma tezgâhı kurdu, İbrahim Balaban'a resim öğretti, Memleketimden İnsan Manzaraları'nı yazdı. 8 Nisan 1950'de açlık grevine başladı. Kalbi hasta." + P +
                "Avukat Mehmet Ali Sebük dosyadaki hukuksuzluğu yazı dizisiyle anlattı. Orhan Veli, Oktay Rifat ve Melih Cevdet üç gün onunla birlikte aç kaldı. Annesi Celile Hanım Galata Köprüsü'nde oğlu için imza topluyor. Seçime beş hafta var; dosya hem gidenin hem gelenin masasında duracak.",
    "t45_e44_d": "30 Mayıs 1953. Stalin öleli seksen altı gün olmuş. Molotov, sekiz yıl önce Sarper'e şartlarını saydığı makama geri döndü ve Türk büyükelçisine bir nota verdi: Ermenistan ile Gürcistan hükümetleri Türkiye'den toprak taleplerinden vazgeçmeyi mümkün görmüştür, Sovyetler Birliği'nin Türkiye'den hiçbir toprak isteği yoktur, Boğazlar'ın güvenliği de iki tarafın kabul edeceği şartlarla sağlanabilir." + P +
                "Sekiz yıl boyunca bu memleketin bütçesini, dostlarını ve uykusunu belirleyen cümle tek paragrafla geri alındı. Nota özür dilemiyor. Yalnızca artık istemediğini söylüyor.",
    # --- Sınır, kışla, çarşı --------------------------------------------------
    "t45_e37_d": "Savaş boyunca toplanan ordu hâlâ kışlada. Bazı tertipler dördüncü yılını doldurdu. Asker köyden geliyor: her nefer sürülmeyen bir tarla, her katır çekilmeyen bir saban. Hazine gelirinin büyük bölümünü savunmaya veriyor, açığı para basarak kapatıyor; çarşıdaki pahalılığın bir ucu kışlaya bağlı. Hesap terhis diyor." + P +
                "Harita başka bir şey diyor. Kafkasya'da ve Bulgaristan'da Kızıl Ordu duruyor, Moskova da dostluk antlaşmasını yenilemedi. Bırakılan her tertip köye bir çift el, sınıra bir boş mevzi demek.",
    "t45_e45_d": "Ekim sonu. Askerî istihbaratın raporu masanda: Romanya ve Bulgaristan'da kırka yakın piyade tümeni, sekiz zırhlı tugay. 1925 antlaşması 7 Kasım'da sona eriyor; o güne kadar Moskova kâğıt üstünde dost. Saldırı kasımın ilk haftasında bekleniyor." + P +
                "İngilizler bu sayıyı kendi kaynaklarından doğrulayamıyor. Amerikan Büyükelçisi Wilson böyle bir harekâtı mantıksız buluyor. İki dost, iki ayrı cevap; ikisi de Trakya'da nöbet tutmuyor." + P +
                "Hangisi haklı, bilmiyorsun.",
    "t45_e46_d": "Mart 1946. Tebriz'e geceleri tren dolusu Sovyet tankı iniyor. Aynı haftalarda Bulgaristan'a zırhlı birlik sevk edildiği haberi geldi. Sovyet basını Türkiye'yi her gün anıyor. Kimse ateş etmiyor." + P +
                "Başbakan Saraçoğlu Amerikan elçisine bunun adını koydu: sinir savaşı. Sınırı geçmeye gerek yok; orduyu silah altında, hazineyi açıkta, halkı tetikte tutmak yeter, bir gün biri yorulup “peki” diyene kadar. Sinirler ise Ankara'da değil. Erzurum'da, Sarıkamış'ta, bir kışı daha kışlada geçirenlerde.",
    "t45_e70_d": "Savaş bitti, savaş fiyatları bitmedi. 1938'de yüz kuruşa alınan mal savaşın ortasında yedi yüzü geçmişti, geri de gelmedi. Şeker, kömür, gazyağı, basma: vitrinde var, cepte yok. Memur maaşı ayın ortasını görmüyor, bakkalın veresiye defteri kabarıyor. Herkes bir harp zengini tanıyor ve adını biliyor." + P +
                "Bu sabah Karaköy'de kadınlar bir bakkalın camını indirdi.",
    "t45_e71_d": "İzmir'de tütün işçisi, Adana'da ırgat, Zonguldak'ta madenci aynı hafta iş bıraktı. Grev yasak. Bunu onlar da biliyor, yine de bıraktılar; çünkü gündelik, akşam eve götürülen ekmeğin parasını karşılamıyor. İstedikleri büyük bir şey değil: ekmek, kömür, bir de ücretin gününde ödenmesi." + P +
                "Valiler telgraf çekiyor ve hepsi aynı şeyi soruyor: bu bir asayiş meselesi mi, geçim meselesi mi? Cevaba göre ya müfettiş gidecek ya jandarma.",
}


def uygula():
    L = dsl.LOC
    for k, v in M.items():
        v = v.replace('"', "”")
        if k not in L:
            raise KeyError(f"metin.py: {k} anahtarı yok; olay ya da odak silinmiş ya da adı değişmiş")
        if k.startswith("t45_e") and k.endswith("_d"):
            govde = L[k].split(NOT)[0]
            for ek in ("", "_k", "_m", "_t", "_s"):
                if k + ek in L:
                    if not L[k + ek].startswith(govde):
                        raise ValueError(f"metin.py: {k + ek} gövdesi beklenenle başlamıyor")
                    L[k + ek] = v + L[k + ek][len(govde):]
        else:
            L[k] = v


uygula()
