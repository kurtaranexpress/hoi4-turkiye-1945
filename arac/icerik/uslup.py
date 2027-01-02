"""Üslup çeşitlemesi: 1945-50 olaylarının bir kısmı hikâye gibi değil, o günün kâğıdı gibi okunur.

Cüneyt'e gelen değerlendirme (2027-01-02): çok sayıda olay küçük bir insan sahnesiyle açılıp vurucu bir cümleyle bitiyor, hepsi aynı tadı veriyor.
Burada aynı olgular resmî yazı, cetvel, teftiş raporu, gelen evrak özeti, emniyet notu, toplantı tutanağı ya da gazete fıkrası biçiminde yeniden yazıldı.
Olgu, ad, sayı, etki ve seçenek değişmedi; kaynağı olmayan söz eklenmedi, nükteli kapanışlar çıkarıldı. Karar sorusu soru.py'den gelir, buraya yazılmaz.
metin.py bu sözlüğü kendi M sözlüğüne katar; anahtar ve kurallar orada anlatılıyor. Kurgu etiketli olayda etiket metnin sonunda durmalıdır.
"""
K = "\\n\\n§g(Sahne kurgudur.)§!"
S = "\\n"      # satır
P = "\\n\\n"   # paragraf

U = {
    # --- resmî yazı, kararname
    "t45_e361_d": "DAHİLİYE VEKÂLETİ. Müşterek kararname taslağı, valiler." + P +
                  "Urfa: Feyyaz Bosut merkeze alınmıştır. Devir dosyasında toprak kanunu ile aşiret haritası birlikte duruyor." + S +
                  "Balıkesir: Sabri Öney ayrılıyor." + S +
                  "Gaziantep: Burhanettin Teker ayrılıyor. Kaçakçılık defterini halefine bırakmıştır." + S +
                  "Bursa: Fazlı Güleç ayrılıyor. Bekleyen evrak arasında Bursa Cezaevi'nden bir dilekçe var: mahkûm Nâzım Hikmet, annesiyle görüş süresinin uzatılmasını istiyor.",
    "t45_e362_d": "MALİYE VEKÂLETİ. İmar ödeneği, talep cetveli." + P +
                  "İstanbul, Vali Lütfi Kırdar: yeni bulvarlar. Maketi hazır." + S +
                  "İzmir, Vali Şefik Refik Soyer: fuarın yabancı ülkelere açılması." + S +
                  "Bursa, Vali Haşim İşcan: talep yazısı yok, ekinde bir kürek resmi var." + S +
                  "Ordu, Vali Saip Okay: fındık fiyatı ile kıyı gözetlemesi aynı yazıda.",
    "t45_e363_d": "HARİCİYE VEKÂLETİ. Gelen evrak özeti." + P +
                  "Washington, Hüseyin Ragıp Baydur: yardımın karşılığında ne isteneceği henüz öğrenilemedi." + S +
                  "Londra, Ruşen Eşref Ünaydın: seçimi kazanan İşçi Partisi hükümetiyle temas yeni kuruluyor." + S +
                  "Roma, Cemal Hüsnü Taray: On İki Ada'nın kime bırakılacağı soruluyor." + S +
                  "Bağdat, Nebil Batı: antlaşma taslağı bekleniyor." + S +
                  "Kâbil, Ahmet Cevat Üstün: hekim isteniyor." + S +
                  "Çongçing, Hulusi Fuat Tugay: ülkede iki hükümet bulunduğu, ikisinin de kendini meşru saydığı bildiriliyor.",
    "t45_e364_d": "HARİCİYE VEKÂLETİ, Zat İşleri. Moskova Büyükelçiliği için adaylar." + P +
                  "Selim Sarper Moskova'dan ayrılmıştır; yer boştur." + S +
                  "Faik Zihni Akdur: hazır, hemen gidebilir." + S +
                  "Ali Muzaffer Göker: üslubu yumuşak; ilişkilerin düzeleceği bir döneme saklanması düşünülüyor." + S +
                  "Hüsrev Gerede: görev bekliyor. Savaş yıllarında Berlin büyükelçisiydi; bu sicil Moskova'da aleyhe okunur.",
    "t45_e365_d": "BAŞVEKÂLET. Haftalık iş cetveli." + P +
                  "Adliye, Ali Rıza Türel: turancılık davasının dosyası." + S +
                  "Millî Müdafaa, Ali Rıza Artunkal: terhis takvimi." + S +
                  "Nafıa, Sırrı Day: demiryolu hatları." + S +
                  "Sıhhat, Sadi Konuk: kinin dağıtımı." + S +
                  "Ticaret, Raif Karadeniz: yeni devraldı. Selefi Celal Sait Siren'den kalan evrak arasında kahve faturaları çıktı." + S +
                  "İktisat, Fuat Sirmen: süre istiyor.",
    "t45_e367_d": "PARTİ GRUBU. Yoklama notu, gizli." + P +
                  "Vedat Dicleli ve İsmail Rüştü Aksal çevresinde otuz beş mebus Başvekil Peker'e güven oyu vermeyecek. Mümtaz Ökmen sayımı iki kez yaptı, sonuç değişmedi." + P +
                  "Başvekil kabinede değişiklik yaptı: Dahiliye'ye Münir Hüsrev Göle geldi. Eski kuşaktan Cevdet Kerim İncedayı'nın grupta ağırlığı kalmadığı görülüyor." + P +
                  "Grup, Çankaya'nın işaretini bekliyor.",
    "t45_e378_d": "EMNİYET UMUM MÜDÜRLÜĞÜ. Mecburi ikamet ve gözetim cetveli, özet." + P +
                  "Adana: Abidin Dino, ressam. Irgatları çiziyor. Kardeşi Arif Dino şiir yazıyor." + S +
                  "Tokat: Kemal Sülker. Kahvede gazete okuyor." + S +
                  "A. Kadir: Harp Okulu'ndan çıkarılmış." + S +
                  "Hasan İzzettin Dinamo: taburdan tabura sevk ediliyor." + S +
                  "Orhan Kemal: yeniden askere alınmış." + P +
                  "Mahallî memurların kanaat hanesinde en sık geçen kayıt: “Şüpheli, bütün gün yazı yazıyor.”",
    "t45_e382_d": "BASIN YAYIN. Gazete kâğıdı tahsisi, talep sırası." + P +
                  "Hürriyet, Sedat Simavi: resimli, tirajı yükseliyor." + S +
                  "Cumhuriyet, Nadir Nadi." + S +
                  "Zafer için Mümtaz Faik Fenik: Demokrat Parti'nin yayın organı." + S +
                  "Halk Partisi kalemleri için Etem İzzet Benice." + S +
                  "Tasvir, Ziyad Ebüzziya ve Cihad Baban: birkaç kez kapatılmış." + S +
                  "Sırada: Selim Ragıp Emeç, Asım Us, Bedii Faik. Ali Naci Karacan yeni bir gazete için ön talepte bulundu: Milliyet." + P +
                  "Depodaki kâğıt taleplerin hepsini karşılamıyor.",
    "t45_e384_d": "DAHİLİYE VEKÂLETİ. Vilayetlerden gelen yazıların özeti: Demokrat Parti teşkilatı." + P +
                  "İzmir: Ekrem Hayri Üstündağ, hekim. Miting için meydan arıyor." + S +
                  "Bursa: Hulusi Köymen. Kütahya: Ahmet Tahtakılıç. Balıkesir: Sıtkı Yırcalı." + S +
                  "Doğu illeri: Celal Yardımcı dolaşıyor. Silvan'da hekim Yusuf Azizoğlu hastane istedi." + S +
                  "Aydın: Dr. Mükerrem Sarol muayenehanesinde üye kaydediyor." + S +
                  "Kurucular arasında şair Faruk Nafiz Çamlıbel de var; “Onuncu Yıl Marşı”nın sözleri onundur." + P +
                  "Valiler nasıl davranacaklarını soruyor.",
    "t45_e389_d": "JANDARMA UMUM KOMUTANLIĞI. İzinsiz din öğretimi hakkında tutanak ve ekleri." + P +
                  "Süleyman Hilmi Tunahan evlerde Kur'an okutuyor; ders yeri haftada bir değişiyor." + S +
                  "Bursa: Mehmet Zahit Kotku, imam." + S +
                  "İstanbul: Abdülaziz Bekkine'nin evine üniversite talebeleri gidip geliyor; içlerinde mühendislik okuyan da var." + S +
                  "Kenan Rifai'nin evinde sohbet yapılıyor; tekkesi kapalıdır." + S +
                  "Hasan Basri Çantay, Birinci Meclis'in mebuslarından: meal yazıyor. Mahir İz: eski yazı okutabilecek son hocalardan." + P +
                  "Delil: bir adet elifba cüzü. Karakoldan soruluyor: bu derslere ne yapılacak?",
    "t45_e391_d": "İSTİHBARAT NOTU. Kaynak: subay kantini. Güvenilirlik: orta." + P +
                  "Cemal Madanoğlu: konuşmalarında rütbeden değil memleket meselelerinden söz ediyor." + S +
                  "Talat Aydemir: sabırsız." + S +
                  "Faruk Güventürk: ad listesi tutmaya meraklı." + S +
                  "Samet Kuşçu: dinliyor, not alıyor. (1957'de arkadaşlarını ihbar edecek; mahkûm olan kendisi olacak.)" + S +
                  "Hepsi Harp Okulu eski komutanı Yılmaz Elban'ın talebesi." + S +
                  "Cemal Gürsel: masaya uğradı, konuşmaya katılmadı." + P +
                  "Değerlendirme: şimdilik sohbet. Teşkilat belirtisi yok.",
    "t45_e392_d": "TİCARET VEKÂLETİ. Döviz tahsisi bekleyen dosyalar." + P +
                  "Nejat Eczacıbaşı: ilaç makinesi." + S +
                  "Bernar Nahum: kamyon parçası." + S +
                  "Hacı Ömer Sabancı: iplik tezgâhı." + S +
                  "Hayri İpar: gemi." + S +
                  "Kâzım Taşkent: döviz istemiyor; kuracağı banka için mevduat izni istiyor. Dosyaya Vedat Nedim Tör'ün hazırladığı bir çocuk dergisi eklenmiş." + P +
                  "Ayrı bir yazıda Ahmet Hamdi Başar ile Fethi Çelikbaş devletin iktisattan çekilmesini savunuyor.",
    # --- kurgu sahneler: rapor, tutanak, fıkra
    "t45_e2243_d": "İAŞE KOMİSYONU RAPORU. Çalışma süresi: üç hafta." + P +
                   "Karneden çıkarılabilecek üç kalem incelendi: şeker, basma, ekmek. Depo mevcudu üçünün birden serbest bırakılmasına yetmez; biri seçilmelidir." + P +
                   "Çarşı yoklaması: şekeri en çok çocuklu aileler, basmayı genç kızlar, ekmeği herkes soruyor." + P +
                   "Komisyon oybirliğine varamamış, kararı Bakanlar Kurulu'na bırakmıştır." + K,
    "t45_e2244_d": "KADASTRO EKİBİ RAPORU. Süre: beş hafta. Ekip: dört kişi." + P +
                   "Köy arazisinin yarısı haritada boş görünüyor. Muhtar bu yerlerin adını verdi, sahibini vermedi." + P +
                   "Tespit: boş toprak olan yerde çift hayvanı yok. Hayvanı olan yerde toprağın sahibi var. Sahibi olan yerlerde ekip ağırlandı, ölçüm gecikti." + P +
                   "Ekip şefi, dağıtıma hangi tür araziden başlanacağı konusunda talimat bekliyor." + K,
    "t45_e2245_d": "TEFTİŞ HEYETİ RAPORU. Yer: Kars, piyade kışlası. Konu: giyim kuşam sayımı." + P +
                   "Kayıtta bin iki yüz çift çizme. Rafta bin iki yüz tek. Levazım iki ayrı sevkiyatta yalnız sol tek göndermiş; sağ tekler Çanakkale'de bir depoda." + P +
                   "Nöbetçi erlerin bir kısmı iki sol çizmeyle nöbet tutuyor. Kış yaklaşıyor." + P +
                   "Sorumlu tespit edilememiştir. Heyet, eksiğin nasıl giderileceğine dair emir bekliyor." + K,
    "t45_e2247_d": "BASIN YAYIN UMUM MÜDÜRLÜĞÜ. Toplantı notu." + P +
                   "Hazır bulunanlar: Falih Rıfkı Atay, Ahmet Emin Yalman, Zekeriya Sertel, Hüseyin Cahit Yalçın." + P +
                   "Dört başyazar birbirinin gazetesinden şikâyetçi. Yalnız bir noktada birleştiler: sıkıyönetim komutanlığı gazeteleri telefonla uyarıyor, ama neyin yasak olduğu hiçbir yerde yazılı değil." + P +
                   "Ortak istek: ya yasakların listesi verilsin ya telefonla uyarı kaldırılsın." + K,
    "t45_e2249_d": "DEVLET DEMİRYOLLARI. Müfettiş raporu: bir yük vagonunun seyri." + P +
                   "Vagon on dört gün aynı makasta bekledi. Sebep: bir istasyon sevk evrakını, öteki evrakın aslını istedi; ikisi de usule uygun davrandı." + P +
                   "On beşinci gün makasçı, emir beklemeden vagonu yola verdi. Vagon iki saatte Ankara'ya vardı." + P +
                   "Müfettiş iki teklif yazmış, birini seçmemiştir: makasçı hakkında işlem yapılması ya da usulün değiştirilmesi." + K,
    "t45_e2254_d": "Bir Ankara gazetesinin şehir fıkrasından, Şubat 1946:" + P +
                   "“Kömür kartla veriliyor, odun tanıdıkla bulunuyor. Yenişehir'de bir apartmanda üç aile kışı tek sobanın başında geçiriyor: bir memur, bir subay, bir terzi. Soba memurun, odun subayın, battaniye terzinin. Kira üçe bölünmüyor, ısı bölünüyor. Belediyeye sorduk: tahsis ne zaman artacak? Cevap bekliyoruz.”" + K,
    # --- ana çizgi: şifre özeti, zabıt, emniyet özeti, nota dökümü, tebliğ, basın bülteni, program
    "t45_e1_d": "HARİCİYE VEKÂLETİ. Moskova Büyükelçiliği'nden gelen şifrenin özeti. Çok gizli." + P +
                "Büyükelçi Selim Sarper, Hariciye Komiseri Molotov'la görüştü. Konu: Moskova'nın 19 Mart'ta yenilemeyeceğini bildirdiği dostluk antlaşmasının yerine ne konacağı." + P +
                "Molotov'un öne sürdükleri:" + S +
                "1. Sınır. 1921'de çizilirken Sovyetler zayıftı; o günün haksızlığı düzeltilmeli. Kars ile Ardahan." + S +
                "2. Boğazlar. Türkiye tek başına koruyamaz; Sovyetler'e üs verilmeli." + S +
                "3. Montrö yeniden yazılmalı." + P +
                "Büyükelçi toprak konusunu görüşmeyeceğini bildirdi. Talimat bekliyor." + P +
                "Not: görüşme duyurulmadı. Ekmek karneyle, ordu silah altında; halk terhisi bekliyor.",
    "t45_e3_d": "TÜRKİYE BÜYÜK MİLLET MECLİSİ. Zabıt özeti, 11 Haziran 1945." + P +
                "Çiftçiyi Topraklandırma Kanunu 345 oyla kabul edildi. Görüşmeler kıştan beri sürüyordu." + P +
                "En çok tartışılan: on yedinci madde. Ortakçının, kiracının, tarım işçisinin işlediği toprak, sahibine belli bir pay bırakılarak kendisine verilebilecek. Aleyhte en çok söz alanlar, kendileri toprak sahibi olan mebuslar." + P +
                "Dayanak: otuz yedi ilde yapılan anket; altmış bir bin aile büsbütün topraksız." + P +
                "Kanunda ayrıca öküz, saban, tohumluk ve hasada kadar kredi verilmesi yazılı. Bunların bütçedeki karşılığı gösterilmemiştir.",
    "t45_e5_d": "HARİCİYE VEKÂLETİ. Potsdam Konferansı hakkında derlenen bilgi." + P +
                "Türkiye davetli değildi; gündemdeydi." + P +
                "Sovyetler Birliği (Stalin): Kars ile Ardahan, Boğazlar'da üs." + S +
                "Birleşik Devletler (Truman): Tuna'dan Boğazlar'a bütün uluslararası su yolları herkese açık olsun." + S +
                "İngiltere: Churchill konferans sürerken seçimi kaybetti, yerine Attlee geçti." + P +
                "Sonuç: karar çıkmadı. Üç devlet Montrö'nün değişmesi gerektiğinde birleşti, nasıl değişeceğinde ayrıldı. Her biri görüşünü Ankara'ya ayrı ayrı bildirecek.",
    "t45_e9_d": "İSTANBUL. Olay özeti, 4 Aralık 1945." + P +
                "Sabah: Beyazıt'ta, üniversitenin önünde toplanma. Kalabalıkta bayraklar, balyozlar ve bir gün önceki Tanin; Hüseyin Cahit Yalçın'ın “Kalkın Ey Ehli Vatan” başlıklı yazısı elden ele dolaşıyor." + S +
                "Yürüyüş: üç bin kadar öğrenci Cağaloğlu'na indi." + S +
                "Tan gazetesi (Zekeriya ve Sabiha Sertel): matbaaya girildi, makineler kırıldı, hurufat sokağa atıldı." + S +
                "Ardından: sola yakın kitapçılar. Kalabalık Büyük Doğu'nun önünde durdu, Necip Fazıl'ı alkışladı." + P +
                "Vali Lütfi Kırdar önceden uyarılmıştı. Polis olay yerindeydi, müdahale etmedi." + S +
                "Gözaltına alınan: yok.",
    "t45_e11_d": "YABANCI BASIN BÜLTENİ. Sovyet gazeteleri." + P +
                 "Tiflis'te Komunisti gazetesinde çıkan bir yazıyı 20 Aralık'ta Moskova gazeteleri aynen aldı. Başlık: Türkiye'den haklı taleplerimiz. İmza: tarih profesörleri Simon Canaşia ve Nikoloz Berdzenişvili." + P +
                 "İstenen yerler: Ardahan, Artvin, Oltu, Tortum, İspir, Bayburt, Gümüşhane; Giresun'a kadar Doğu Karadeniz. Dayanak: Orta Çağ'ın Gürcü krallıkları." + P +
                 "Karşılaştırma: Molotov haziranda yalnız Kars ile Ardahan'ı anmıştı." + P +
                 "Değerlendirme: metin nota değil, gazete yazısıdır; Moskova isterse sahiplenir, isterse yok sayar. Sovyet basınında böyle bir yazının izinsiz çıkması beklenmez.",
    "t45_e13_d": "İSTANBUL VİLAYETİ. Missouri zırhlısının ziyareti: hazırlık cetveli." + P +
                 "Geliş: 5 Nisan, Dolmabahçe açığı. Gemi, 1944'te Washington'da ölen Büyükelçi Münir Ertegün'ün naaşını getiriyor. Japonya'nın teslim belgesi bu geminin güvertesinde imzalanmıştı." + P +
                 "Şehir: sokaklar yıkandı; esnafa İngilizce tabela yazdırıldı; Abanoz Sokağı badanalandı." + S +
                 "Tekel: “Missouri” adında sigara." + S +
                 "Ticaret Odası: gemiye on sekiz Kayseri halısı." + S +
                 "Posta: hatıra pulu." + P +
                 "Not: ziyaret resmen bir cenaze nakli. Sovyet taleplerinin sürdüğü bir baharda Boğaz'a kırk beş bin tonluk bir Amerikan zırhlısının demirlemesi başka türlü de okunacaktır.",
    "t45_e16_d": "HARİCİYE VEKÂLETİ. 7 Ağustos 1946 tarihli Sovyet notasının dökümü." + P +
                 "1. Boğazlar ticaret gemilerine her zaman açık." + S +
                 "2. Karadeniz devletlerinin savaş gemilerine açık." + S +
                 "3. Öteki devletlerin savaş gemilerine kapalı." + S +
                 "4. Boğazlar rejimini yalnız Karadeniz'e kıyısı olan devletler belirler." + S +
                 "5. Boğazlar'ı Türkiye ile Sovyetler Birliği ortak vasıtalarla savunur." + P +
                 "Mütalaa: ilk üç madde Washington'ın geçen kasımda bildirdiği görüşe yakındır. Dördüncü madde Montrö'nün öteki imzacılarını dışarıda bırakır. Beşinci madde üs demektir." + P +
                 "Nota, Peker hükümetinin ilk günlerine rastladı. Washington'ın ne kadar ileri gitmeye hazır olduğu Ankara'da henüz bilinmiyor.",
    "t45_e17_d": "RESMÎ TEBLİĞ, 7 Eylül 1946, Cumartesi." + P +
                 "Bir Amerikan doları 280 kuruştur. (Dünkü kur: 130 dolayında.)" + P +
                 "Gerekçe: savaş yıllarında biriken altın ve döviz kullanılamıyor; ihracat pahalı kur yüzünden tıkanmış; yeni kurulan uluslararası kuruluşlara girmek için paranın gerçek değerinin kabulü gerekiyor. İthalat serbestleştirilecektir." + P +
                 "PİYASA, aynı gün öğle." + S +
                 "Etiketi değişen ithal mallar: çivi, ilaç, lastik, basma." + S +
                 "Depodaki eski mal yeni kurla satılıyor." + S +
                 "Maaş ve ücretlerde değişiklik: yok.",
    "t45_e24_d": "İKTİSADİ İŞ BİRLİĞİ ANTLAŞMASI, Ankara, 4 Temmuz 1948. Ek: Amerikan uzman raporlarının özeti." + P +
                 "Türkiye Marshall Planı'na bu antlaşmayla giriyor. Washington başta Türkiye'yi listeye almak istememişti: savaşa girmemiş, yıkılmamış, kasasında altını var. Ankara ısrar etti." + P +
                 "Raporların ortak tavsiyesi:" + S +
                 "1. Avrupa'nın ihtiyacı gıda ve ham madde. Türkiye buğday ve maden satmalı." + S +
                 "2. Bunun için traktör ve pulluk." + S +
                 "3. Hepsinden önce yol: demiryolu değil, kamyona elverişli şose." + P +
                 "Ağır sanayi ve Karabük'ün genişletilmesi için yapılan talebe cevap: planın kapsamı dışında.",
}
