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
    # --- İkinci grup: dış baskı, yeni partiler, kültür -------------------------
    "t45_e8_d": "2 Kasım. Amerikan Büyükelçisi Edwin Wilson bir nota bıraktı. Potsdam'da verilen söz yerine geliyor: Washington Montrö'nün nasıl değişmesi gerektiğini söylüyor. Boğazlar ticaret gemilerine her zaman açık olacak. Karadeniz'e kıyısı olan devletlerin savaş gemilerine her zaman açık olacak. Ötekilerin savaş gemilerine, sınırlı bir tonaj dışında, kapalı olacak." + P +
                "Ankara metni iki kere okudu; bir kere yazılanlar, bir kere yazılmayanlar için. Üs kelimesi yok. Ortak savunma yok. Ama Karadeniz devletlerine tanınan geçiş serbestliği Moskova'nın istediğinin yarısı, ve bunu teklif eden Washington.",
    "t45_e11_d": "Yazı önce Tiflis'te, Komunisti gazetesinde çıktı; 20 Aralık'ta Moskova gazeteleri aynen aldı. İmzalar iki tarih profesörünün: Simon Canaşia ile Nikoloz Berdzenişvili. Başlık açık: Türkiye'den haklı taleplerimiz. İstenen yerler tek tek sayılıyor: Ardahan, Artvin, Oltu, Tortum, İspir, Bayburt, Gümüşhane ve Giresun'a kadar Doğu Karadeniz. Dayanak, Orta Çağ'ın Gürcü krallıkları." + P +
                "Molotov haziranda Kars ile Ardahan demişti. Altı ay sonra harita Giresun'a uzandı. Bu bir nota değil, bir gazete yazısı; arkasında durmak da, geri almak da kolay. Moskova'da iki profesörün kendi başına harita çizmediğini ise herkes biliyor.",
    "t45_e25_d": "Demokrat Parti'nin içinde bir kanat aylardır aynı şeyi söylüyordu: Bayar, 12 Temmuz'da İnönü'yle anlaştı; bu muhalefet değil, muvazaa. Kenan Öner, Osman Bölükbaşı, Sadık Aldoğan, Hikmet Bayur ve arkadaşları partiden koptu, 20 Temmuz 1948'de Millet Partisi'ni kurdu. Fahrî başkan Mareşal Fevzi Çakmak. Genel başkan, Atatürk'ün eski Maarif Vekili Hikmet Bayur." + P +
                "Programın ilk sayfasında millî ananelere ve dine saygı yazıyor. Kürsüde en sert konuşan Kırşehirli genç bir matematik öğretmeni: Bölükbaşı. Artık Halk Partisi'nin karşısında iki parti var ve ikincisi, birincinin de düzenin parçası olduğunu söylüyor.",
    "t45_e38_d": "Kasım sonu, Kore'nin kuzeyi. Birleşmiş Milletler ordusu Yalu'ya doğru ilerlerken Çin ordusu bir gecede her yerdeydi. Amerikan 8. Ordusu çekiliyor. Kanadında, Kunuri yolunda Tuğgeneral Tahsin Yazıcı'nın tugayı var. Komşu birliklerle bağlantı kopuk, tercüman az, harita yetersiz. Tugay günlerce, yer yer süngüyle dövüştü ve çekilenlerin arkasındaki yolu açık tuttu." + P +
                "Gazetelerde zafer manşetleri; Amerikan generallerinin övgüleri tercüme ediliyor. Askerlik şubelerinin kapısındaki listeler ise uzun: yüzlerce şehit, yaralı ve kayıp. Anadolu kasabaları, adını birkaç ay önce öğrendikleri bir memleket için yas tutuyor.",
    "t45_e40_d": "Meclis'te söz İstanbul Mebusu Kâzım Karabekir'de. 1920'de Doğu Cephesi Komutanı olarak Kars'ı geri alan, Gümrü ve Kars antlaşmalarında Türk heyetinin başında oturan adam. Sözü kısa ve bir asker gibi: Boğazlar milletin boğazıdır, Kars yaylası ise bel kemiği." + P +
                "Yirmi yıl önce partisi kapatılmış, İzmir suikastı davasında yargılanmış, yıllarca polis gözetiminde yaşamış, yazdıkları matbaada yakılmıştı. Bugün bütün Meclis onu ayakta alkışlıyor. Moskova'nın talebi, eski kavgaları bir günlüğüne de olsa sildi.",
    "t45_e41_d": "Ekim 1946. Seçimin lekesi taze. Bir dernek kuruluyor: İnsan Hakları Cemiyeti. Masaya bakan gözüne inanamıyor. Başkan Mareşal Fevzi Çakmak: muhafazakârların ve ordunun büyüğü, Demokrat listesinden seçilmiş bağımsız mebus. Yanında Atatürk'ün on üç yıllık Hariciye Vekili, Moskova'yla dostluğun mimarı Tevfik Rüştü Aras. Aynı masada Tan'ı yıkılan Zekeriya Sertel ve Cami Baykurt." + P +
                "Onları bir araya getiren tek şey ortak hasım: tek parti idaresi. Mareşal'in mareşal, sosyalistin sosyalist olduğu herkesin malumu. Ankara bu fotoğrafa nasıl bakacağını bilemiyor.",
    "t45_e62_d": "Nota bu kez Moskova'daki büyükelçiye değil, doğrudan Çankaya'ya geldi. Sovyet Büyükelçisi gece yarısına doğru kabul edildi, kâğıdı bıraktı, oturmadı. İki yol sayılıyor: Boğazlar'da ortak savunma, ya da Kars ile Ardahan. Üçüncü bir yol yazılmamış. Süre yetmiş iki saat." + P +
                "Köşk'te ışıklar sabaha kadar yandı. Genelkurmay Erzurum'un ne kadar tutulabileceğini gün hesabıyla söylüyor. Hariciye Londra ile Washington'a aynı soruyu iki ayrı şifreyle sordu. Cevap gelene kadar geçen her saat yetmiş ikiden düşüyor.",
    "t45_e64_d": "Saat 04.00. Önce topçu: Arpaçay boyunca ufuk aralıksız yanıp sönüyor. Yarım saat sonra tanklar. Kızıl Ordu sınırı geçti. Kars'la telefon kesildi, telsiz çalışıyor. Ankara Radyosu sabah bültenini okumadan önce İstiklal Marşı'nı çaldı." + P +
                "Bu savaşı tek başına kazanmak beklenmiyor senden. Erzurum'u tutmak, zaman kazanmak ve dünyayı utandırmak bekleniyor.",
    "t45_e101_d": "Sivas'ın Sivrialan köyünden, yedi yaşında çiçek hastalığından gözlerini kaybetmiş bir âşık Köy Enstitülerini dolaşıyor: Arifiye, Hasanoğlan, Çifteler, Akpınar. Saz öğretiyor. Köy çocukları, evde dedelerinden duydukları havayı ilk kez bir sınıfta, bir öğretmenin ağzından duyuyor." + P +
                "Çifteler'de yazdığı söylenen türkü elden ele geçiyor. Sadık yâr diye kara toprağı anlatıyor: kazmayla, belle dövüldüğü hâlde gül veren toprağı.",
    "t45_e102_d": "Maarif Vekâleti'nin Tercüme Bürosu 1940'ta kuruldu. Daimî büronun başında Nurullah Ataç var; çevirenler arasında Sabahattin Eyüboğlu ile Sabahattin Ali. 1946 sonuna kadar dört yüz doksan altı kitap çıktı. İlk üç yılın yüz dokuz kitabından otuz dokuzu Eski Yunancadan: Platon, Sofokles. Kitapların başında Millî Şef'in ve Hasan Âli Yücel'in birer önsözü duruyor." + P +
                "Beyaz kapaklı, ucuz kitaplar Sahaflar'a kadar indi. Bir hamal Don Kişot'u aldı; hesaplaşırken yel değirmenine kaç kuruş verdiğini sordu.",
    "t45_e108_d": "İki haftada bir pazar sabahı Ankara Radyosu'nda aynı anons: “Basbariton Ruhi Su Türküler Söylüyor.” Adana'da öksüzler yurdunda büyümüş, opera sahnesinde yetişmiş bir ses; sazını alıp Pir Sultan'ı, Karacaoğlan'ı, Alevi deyişlerini okuyor. Operadan geçmiş sesle türkü: kimi dinleyici hayran, kimi buna türkü bile demiyor." + P +
                "Deyişlerde komünizm propagandası yapıldığı söyleniyor. Peşinde sivil bir gölge dolaşıyor. Programın kaldırılması tek bir imzaya bakıyor.",
    "t45_e117_d": "Kasım 1942'de çıkan kanun, harp vurguncusundan bir defalık vergi alacaktı. Ne kadar alınacağını komisyonlar takdir etti, itiraz yolu yoktu. İstanbul Defterdarı Faik Ökte'nin anlattığına göre mükellefler ayrı listelere yazıldı: Müslümana M, gayrimüslime G, dönmeye D, ecnebiye E. Aynı işi yapan iki dükkândan biri ötekinin birkaç katını ödedi. Ödeyemeyenin malı haczedilip satıldı; borcu bitmeyen bini aşkın erkek Aşkale'ye taş kırmaya gönderildi. Hepsi gayrimüslimdi." + P +
                "Vergi 1944'te kaldırıldı. Dönenler dükkânlarını başkasının tabelasıyla buldu. Tek satır özür yazılmadı. Ökte şimdi olanı biteni kâğıda döküyor; kitabın adı “Varlık Vergisi Faciası” olacak.",
    "t45_e119_d": "Temmuz 1943, Van'ın Özalp ilçesi, İran sınırı. Hayvan kaçakçılığı şüphesiyle toplanan otuz üç köylü, 3. Ordu Komutanı Orgeneral Mustafa Muğlalı'nın emriyle, yargılanmadan sınır boyuna götürülüp kurşuna dizildi. Tutanağa kaçarken vuruldukları yazıldı. Dosya o günden beri rafta; bugün biri tozunu silip masana koydu." + P +
                "Köylerde bir ağıt dolaşıyor, kimse yüksek sesle söylemiyor." + P + "§YTarihçinin notu:§! Gerçekte dosya muhalefetin ısrarıyla açıldı. Muğlalı 1950'de mahkûm oldu, ertesi yıl öldü. Ahmed Arif'in şiirinin adı da budur: Otuz Üç Kurşun.",
    # --- Üçüncü grup: 1949-53 ve kalan kısa olaylar ----------------------------
    "t45_e33_d": "Rasattepe'de dokuz yıl süren inşaat bitti. Emin Onat ile Orhan Arda'nın çizdiği yapı, Ankara'nın her yerinden görünen çıplak bir tepede duruyor. Atatürk'ün naaşı on beş yıl sonra Etnografya Müzesi'ndeki geçici kabrinden alınıp buraya taşınacak. Mezar odasına konmak üzere her ilden bir avuç toprak geldi." + P +
                "Sekiz yılın hesabı da burada tutuluyor. Mod bundan sonra da oynanabilir, ama anlatılan hikâye burada tamamlanıyor.",
    "t45_e60_d": "Arpaçay'ın iki yakasında iki devriye, aynı geçidi kendi haritasında kendi tarafında görüyor. Sabaha karşı ateş açıldı; kimin önce bastığını iki taraf da ötekine soruyor. Bir er vuruldu: dördüncü yılındaydı, terhis kâğıdını bekliyordu. Köylüler gece boyunca karşı yakada kamyon farları saymış; sayı her anlatanda büyüyor." + P +
                "Kars'tan gelen şifre kısa. Ankara'nın vereceği cevap, bunun bir sınır hadisesi mi yoksa bir başlangıç mı olduğunu tayin edecek. Belki karşı taraf da tam bunu ölçüyor.",
    "t45_e103_d": "Yahya Kemal kitap çıkarmıyor. Şiirleri dergilerde, hafızalarda, başkalarının defterlerinde dolaşıyor. Kendisi Park Otel'de, her akşam aynı masada; bir mısrayı yıllarca bekletiyor, sekizinci kez değiştiriyor. Sessiz Gemi'yi ezbere bilen bir nesil, şairinin tek kitabını eline alamadı." + P +
                "Basılması için ısrar eden çok. Razı olan tek kişi eksik.",
    "t45_e104_d": "Ahmet Hamdi Tanpınar'ın romanı Cumhuriyet'te gün gün çıkıyor. 1939 yazının son günleri, bir İstanbul: Mümtaz ile Nuran, Boğaz'da mehtap, Dede Efendi'nin Ferahfeza ayini, hasta yatağında İhsan ve radyodan gelen harp haberi. Tanpınar Edebiyat Fakültesi'nde hoca; geçen dönem Halk Partisi'nin Maraş mebusuydu. Roman şunu soruyor: eski musikiyi seven adam yeni hayatı da sevebilir mi, yoksa ikisinden birini seçmeye mecbur mu?" + P +
                "Okur mektuplarının yarısı daha kısa bir şey soruyor: kavuşacaklar mı?",
    "t45_e173_d": "Kasım 1947 kurultayında konuşulan şey sınıfa girdi. Şubat 1949'dan başlayarak ilkokulun dördüncü ve beşinci sınıflarında, velisi yazıyla isteyen çocuğa, program dışında din dersi verilecek. Okullardan din dersi çıkalı yıllar oldu; bir kuşak onsuz büyüdü." + P +
                "Köyde bir öğretmen listeyi okuyor: sınıfın tamamı yazılmış. Asıl sorular şimdi başlıyor. Dersi kim verecek, sınıf öğretmeni mi, köyün imamı mı? Hangi kitaptan? Halk Partisi'nde bunu laiklikten dönüş sayan da var, komünizme karşı aşı sayan da.",
    "t45_e175_d": "Ekim 1951. Emniyet'in hazırladığı operasyon başladı: gizli Türkiye Komünist Partisi'ne karşı Cumhuriyet tarihinin en geniş tutuklaması. Dr. Şefik Hüsnü, Zeki Baştımar, Mihri Belli; yanlarında öğrenciler, işçiler, hekimler, öğretmenler. Sorgular İstanbul'da, Sansaryan Han'da. Işık hiç sönmüyor." + P +
                "Dünya iki kampa ayrılmış. Komünistlik artık fikir değil, cephe meselesi sayılıyor. Geriye tek soru kalıyor: sanıklar hâkimin önüne mi çıkacak, subayın önüne mi?",
    "t45_e176_d": "22 Kasım 1952 gecesi, Malatya. Gazeteciler otele dönüyor. Vatan'ın sahibi ve başyazarı Ahmet Emin Yalman sokakta vuruldu. Yaşıyor. Tetiği çeken Hüseyin Üzmez bir lise öğrencisi, ve yalnız değil." + P +
                "Yalman yıllardır bazı dergilerin hedefindeydi; hakkında yazılmayan kalmamıştı. Şimdi gözler o dergilere ve çevresindeki derneklere çevrildi. Önünde iki yol var: tabancayı tutan eli yargılamak, ya da o eli besleyen mürekkebi de.",
    "t45_e178_d": "1932'de açılmışlardı. Kapanırken dört yüz yetmiş sekiz Halkevi, dört bini aşkın Halkodası var. Pek çok kasabanın tek kütüphanesi, tek sahnesi, tek piyanosu orada: kurs, konser, temsil, köy gezisi, dergi. Binaları devletin parası yaptı, tapuları ise Halk Partisi'nin üstünde. Demokratlar yıllardır bunu söylüyor: milletin parasıyla partinin ocağı." + P +
                "Ağustos 1951. Kanun hazır: mallar Hazine'ye geçecek. Bir kasabada görevli şimdiden piyanoyu tutanağa yazıyor: “bir adet, siyah, akordu bozuk.” Kitaplar çuvallara dolduruluyor. Nereye gidecekleri tutanakta yazmıyor.",
    "t45_e179_d": "1951. Kırşehir'de, Ankara'da, başka kasabalarda Atatürk büstleri ve heykelleri gece kırılıyor. Yapanlar Ticanî tarikatından; şeyhleri Kemal Pilavoğlu yargılanıyor. Muhalefet soruyor: ezanı serbest bırakan iktidar bunu da mı serbest bıraktı?" + P +
                "Demokrat Parti'nin cevabı bir kanun oldu. 25 Temmuz 1951'de Atatürk'ün hatırasına hakaret ve heykellerine saldırı için ayrı, ağır bir ceza getirildi. Kanunu çıkaran, Halk Partisi'ni sandıkta yenen parti. Bir insanın hatırası özel kanunla korunur mu diye soranlar da oldu; cevap heykellerin başına dikilen nöbetçilerdi.",
}

# ---------------------------------------------------------------- ilk ayların işleri (ilkhafta.py)
# Bu sahneler kurgudur ve zaten kısa; yalnız gerçek kişinin ağzına yazılmış tırnaklı sözler adsız anlatıma çevrildi.
KUR = "\\n\\n§g(Sahne kurgudur.)§!"
M.update({
    "t45_e2240_d": "Bakanlar Kurulu. Saracoğlu gündemi okudu, kırk iki madde. Sonra kalemini bıraktı. Masadaki herkes aynı şeyi biliyor: hepsi söylenirse hiçbiri yapılmaz. Millete bir söz verilecek, bir tane. Masanın etrafında üç ayrı cevap var. Sözün vadesi dört ay, ekimde sana hesabı sorulacak." + KUR,
    "t45_e2242_d": "Hariciye üç taslak getirdi. Biri tek cümle: hayır. Biri dört sayfa, her maddesinde bir antlaşmanın tarihi. Üçüncüsü çok nazik, hayır kelimesi yedinci satırda geçiyor. Büyükelçi Selim Sarper Moskova'da cevabı bekliyor. Taslakları getiren kâtip kapıdan çıkarken ekledi: “Hangisini gönderirseniz gönderin, bir kopyasını da Londra'ya verin. Moskova'da duvarların kulağı, orada gazetelerin dili var.”" + KUR,
    "t45_e2247_d": "Masada dört kişi. Falih Rıfkı Atay çayı açık içiyor, Ahmet Emin Yalman demli. Zekeriya Sertel fincana dokunmadı. Hüseyin Cahit Yalçın ise ötekilerin çayını da eleştirdi. Dördü bir şeyde anlaştı: sıkıyönetim komutanının telefonu çaldığında hangi kelimenin yasak olduğunu kimse bilmiyor. Masadan tek istek çıktı: ya yasakların listesi verilsin ya telefon kesilsin." + KUR,
})

# ---------------------------------------------------------------- tanıdık yüzler (tanidik.py): cümle düzeltmeleri
# Sahneler kurgu diye işaretli; yine de gerçek kişiye bir görüş söyleten tırnaklı sözler adsız anlatıma çevrildi. Anahtar: (eski parça, yeni parça).
D = {
    "t45_e2206_d": ("ve sabırsız: “Yirmi yıl bekledik.” Akseki", "ve sabırsız; yirmi yıl beklemiş herkesin sabırsızlığı bu. Akseki"),
    "t45_e2207_d": ("Sonra Sadak sordu: “Paşam, hariciyeyi kime teslim ettik?”", "Masadaki soru sorulmadan da belliydi: hariciye kime teslim edildi?"),
    "t45_e2208_d": ("okudu, kenarına not düştü: “Millet mi, ümmet mi? Önce tarif.”", "okudu. Dinleyenlerin aklındaki soru aynıydı: millet mi, ümmet mi? Önce tarif gerek."),
    "t45_e2212_d": ("Perkel dosyayı uzattı ve alışılmadık bir şey söyledi: “Yarısı suç. Yarısı arkadaşlık. Ayırmak benim işim değil.”", "Perkel dosyayı uzattı. Okuyan herkes aynı şeyi görüyor: yarısı suç, yarısı arkadaşlık. Ayırmak istihbaratın işi değil."),
    "t45_e2225_d": ("Karaosmanoğlu: “Makas nerede, onu soruyoruz.”", "Ayrılanların derdi tren değil, makastı."),
    "t45_e2227_d": ("Sabaha karşı Kubalı başını kaldırdı: “Bir sorum var: biz bu kâğıdı kimin adına yazıyoruz?”", "Sabaha karşı masada bir soru dolaştı: bu kâğıt kimin adına yazılıyor?"),
    # 2027-01-02: kurgu etiketli sahnelerde gerçek kişinin ağzından yazılmış sözler anlatıcı diline çevrildi
    "t45_e2217_d": ("Radyo için türkü seçen Muzaffer Sarısözen'e soruldu: “Fetih havası var mı?” Sarısözen derleme fişlerine baktı: “Köyde yok. Köyde ekmek türküsü var.”", "Radyo bugün için bir fetih havası aradı. Muzaffer Sarısözen'in yönettiği Yurttan Sesler'in derleme fişlerinde öyle bir türkü çıkmadı. Köyden gelenler ekmek türküleriydi."),
    "t45_e340_d": ("kitabı masaya koydu: “Hangi satır yalan?” (Sahne ve söz kurgudur;", "kitabı masaya koydu. Sorulacak soru belliydi: hangi satır yalan? (Sahne kurgudur;"),
    "t45_e823_d": ("Aras cevap verdi: “Yarısı benim.” Kimse", "Aras sesin yarısının kendisine ait olduğunu bildirdi. Kimse"),
    "t45_e825_d": ("Menemencioğlu pencereyi açtı: “Güneş çıkıyor.”", "Menemencioğlu pencereyi açtı, yine havadan söz etti."),
    "t45_e826_d": ("bir satırı düzeltti: “Bu sevkiyat daha büyüktü.”", "bir satırı düzeltti: sevkiyatın rakamını yukarı çekti."),
    "t45_e855_d": ("Sirer enstitünün bahçesini gezdi: “Ağaçlar kalsın. Dersleri konuşalım.”", "Sirer enstitünün bahçesini gezdi. Ağaçlara itirazı yoktu, derslere vardı."),
    "t45_e866_d": ("Tonguç ilk kez gülümsedi: “Komşunuz.”", "Tonguç ilk kez gülümsedi. Cevabı tek kelimeydi: komşu olacaklardı."),
    "t45_e2204_d": ("kapısını çalıyor: “İşçi hangi kapıya gelsin?”", "kapısını çalıyor. Sorduğu tek şey, işçinin hangi kapıya geleceği."),
    "t45_e2215_d": ("Hoca sordu: “Grev hakkı tüzükte niçin yok?” Demirsoy cevap verdi: “Kanunda yok da ondan hocam.”", "Hoca grev hakkının tüzükte niçin olmadığını sordu. Cevap kısaydı: kanunda da yoktu."),
    "t45_e2216_d": ("notu cezaevinden geldi: “Hocam, kapandı orası.” Topçu arkasına cevap yazdı: “Sandalye açık.”", "cezaevinden gelen notu derneğin kapandığını hatırlatıyordu. Topçu arkasına iki kelime yazdı: sandalye açıktı."),
    "t45_e2219_d": ("Soyak sordu: “Hangi müzeye? Hepsini okuyacak mısınız?”", "Soyak hangi müzeye verileceğini sordu, bir de hepsinin okunup okunmayacağını."),
    "t45_e2221_d": ("arkadaşı sordu: “Aşil haklı mı?” Erhat: “Haklı. Ama surun önünde herkes haklı.”", "arkadaşıyla aynı yerde takıldılar: Aşil haklı mı? Surun önünde herkes haklı görünüyor."),
    "t45_e2224_d": ("Ilgaz telefonu kendisi açtı: “Yaprakları bıçakla açın. Kırk ikinci sayfada okulların listesi var.”", "Ilgaz telefonu kendisi açtı; yaprakların bıçakla açılmasını, okul listesinin kırk ikinci sayfada olduğunu bildirdi."),
    "t45_e2226_d": ("Bilmen afişe baktı, makineye baktı: “Mürekkep aynı mürekkep,” dedi, “kâğıdı iyi olsun.”", "Bilmen afişe baktı, makineye baktı. Mürekkep aynı mürekkepti; kâğıdın iyi olmasını istedi."),
}


def duzelt():
    for k, (eski, yeni) in D.items():
        bulundu = False
        for a in [x for x in dsl.LOC if x == k or x.startswith(k + "_")]:
            if eski in dsl.LOC[a]: dsl.LOC[a] = dsl.LOC[a].replace(eski, yeni); bulundu = True
        if not bulundu: raise KeyError(f"metin.py: {k} içinde beklenen cümle yok; kaynak metin değişmiş")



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


from icerik.uslup import U  # üslup çeşitlemesi: aynı olgu, başka biçim
M.update(U)
uygula()
duzelt()

from icerik import soru  # seçimli olayların sonuna karar sorusu
soru.uygula()
