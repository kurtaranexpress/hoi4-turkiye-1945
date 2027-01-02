"""Kişi karşılaşmaları: kadrodaki insanlar on beş yıla yayılır, tek tek sahnelerle oyuna girer.

Kaynak: arastirma/20-kadro-yayilim-SPOILER.md. Bu dosya 1947-49 ve 1957-59 yıllarını taşır (öteki yıllar mod thread'inde).
Ölçü: yılda en çok beş sahne, her sahnede en çok üç seçenek. Sahne yalnız tarihle gelmez; bir hükümet, bayrak ya da gösterge koşulu
ister ve ortak t45_ara bayrağına bakar (45 günde en çok bir küçük olay). Pencere kaçarsa sahne o oyunda hiç gelmez.
Kişinin görevi ve tarihler gerçektir, "Tarihçinin notu"nda durur; sahnenin ayrıntısı kurgudur. Kilit koltuklardaki (koltuk.py) unvanlar
metne yazılmaz, çünkü oyuncu o koltuğa başkasını oturtmuş olabilir.
Kimlikler 2130-2199. icerik.milli'den önce içe aktarılır (S_M'yi milli.py yazar).

Seçeneklerin bıraktığı, ileride bağlanabilecek bayraklar: t45_halkevi_vakif, t45_thk_siparis, t45_belgrad_erken, t45_kamp_kabul, t45_kibris_erken,
t45_grev_erken, t45_montaj.
"""
from dsl import *
from icerik.temel import _b, _nb, _TEK, _DEM, _NKOM, _NFAS, _BAR, NU_, ARA
from icerik.olaylar import O, P
from icerik.surec import S_M

PR = "\\n\\n"
YAZI, MECLIS, MEYDAN, ASKER, DIS, SANAYI = "GFX_report_event_generic_read_write", P + "opposition_party", P + "political_rally", P + "turkish_soldiers", P + "inonu_diplomacy", P + "industry"
CUNTASIZ = _nb("t45_cunta")
DPH = _DEM + _b("t45_bayar_secildi") + NU_ + CUNTASIZ   # seçimle gelmiş Demokrat Parti hükümeti


def sahne(no, ad, bas, son, kosul_, metin, secenek, resim, not_):
    """bas/son: 'yıl.ay.gün' penceresi. secenek: [(metin, etki, ai)], en çok üç."""
    assert len(secenek) <= 3, no
    O(f"t45.{no}", ad, metin, secenek, resim, {"n": not_})
    k = f"date > {bas}\ndate < {son}\n" + kosul_ + _nb("t45_ara") + _nb(f"t45_kr_{no}")
    S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n\tset_country_flag = t45_kr_{no}   # tek çekiliş: her oyunda üç sahneden ikisi gelir\n\trandom = {{\n\tchance = 65\n\t{ARA.strip()}\n\tcountry_event = {{ id = t45.{no} days = 3 random_days = 12 }}\n\t}}\n}}")


# ---------------------------------------------------------------- 1947
sahne(2130, "Boş Kürsü", "1947.4.24", "1947.10.1", _NKOM + CUNTASIZ,
      "Diyanet İşleri Reisi Mehmet Şerefettin Yaltkaya 23 Nisan'da görevi başında öldü. Yerine gelecek ad belli: yıllardır reis yardımcılığı yapan Ahmet Hamdi Akseki." + PR +
      "Asıl soru ad değil. Köyde cenaze yıkayacak imam kalmadığı şikâyeti İstanbul Müftüsü Ömer Nasuhi Bilmen'in kapısına da geliyor, parti müfettişinin raporuna da giriyor. Yirmi yıldır imam yetiştiren okul yok. Yeni reise yalnız koltuk mu verilecek, yoksa kadro ve kurs da mı?",
      [("Akseki reis olsun, imam kursları için rapor istensin.", kurum(3) + ist(0.01) + pp(-25), 10),
       ("Akseki reis olsun. Gerisi kurultayın işi.", pp(10), 10),
       ("Kadro da ödenek de yok. Makam yeter.", pp(20) + ist(-0.01), 3)], YAZI,
      "Akseki 29 Nisan 1947'de reis oldu, 1951'de ölünceye dek kaldı. İmam hatip kursları ancak Ocak 1949'da açıldı.")

sahne(2131, "Halkevinin Anahtarı", "1947.11.15", "1948.6.1", _TEK + _b("t45_dp_kuruldu") + CUNTASIZ,
      "Nafi Atuf Kansu partinin genel sekreterliğini devrediyor. Eski öğretmen, masasını toplarken en kalın dosyayı en sona bırakmış: Halkevleri. Dört yüzü aşkın ev, binlerce oda; kütüphanesi, sahnesi, köycülük kolu." + PR +
      "Muhalefetin sorusu kısa: parası bütçeden çıkan bir kurum nasıl bir partinin malı olur? Kurultayda evleri partiden ayırıp bağımsız bir kültür kurumu yapmayı önerenler oldu. Anahtar bugün senin cebinde. Yarın kimin cebinde olacağını bilen yok.",
      [("Evleri partiden ayır, bağımsız bir kültür kurumu olsun.", bayrak("t45_halkevi_vakif") + kurum(4) + itibar(2) + rejim(0.04) + pp(-40), 5),
       ("Yönetimine öğretmeni ve belediyeyi de al, tapu partide kalsın.", kurum(2) + pp(-15), 10),
       ("Halkevi partinin eseridir, partinin kalır.", pp(25) + rejim(-0.03), 10)], MEYDAN,
      "Halkevleri 1932'de partinin kolu olarak kuruldu. 1947 kurultayındaki ayırma önerileri sonuçsuz kaldı; 1951'de bir kanunla binalar Hazine'ye geçti, evler kapandı.")

sahne(2132, "Davanın Kitapları", "1947.4.5", "1947.12.1", _NKOM + _NFAS + _b("t45_yucel_gitti") + CUNTASIZ,
      "31 Mart'ta Irkçılık-Turancılık davasının bütün sanıkları beraat etti. Üç yıl önce sorguda olanlar şimdi kitapçı vitrininde. Öğretmen Nejdet Sancar “Hasan-Âli ile Hesaplaşma”yı bastırdı; Hikmet Tanyu 3 Mayıs'ı anlatıyor. Ankara'da Osman Yüksel Serdengeçti kendi adını taşıyan bir dergi çıkarıyor; savcı sayıyı topluyor, her toplatma okuru çoğaltıyor." + PR +
      "Eski bakanın adı kapaklarda. Emniyet soruyor: bunlar da toplatılsın mı?",
      [("Kitap kitapla cevaplanır. Kimse toplatılmasın.", rejim(0.04) + itibar(1) + pp(-15), 8),
       ("Hakaret varsa mahkeme baksın, idare karışmasın.", kurum(3), 10),
       ("Toplatın. Bu defter kapanmıştı.", rejim(-0.04) + kurum(-2) + pp(15), 5)], YAZI,
      "Dava 1944'te açıldı, 31 Mart 1947'de beraatle bitti. Serdengeçti dergisi 1947'den başlayarak aralıklarla 1962'ye dek çıktı; sahibi defalarca yargılandı.")

sahne(2133, "Kapanan Tezgâh", "1947.6.25", "1948.2.1", "has_idea = t45_truman_yardimi\n" + CUNTASIZ,
      "Şükrü Koçak 25 Haziran'da Türk Hava Kurumu başkanlığını bıraktı. Etimesgut'taki fabrikada çizim masaları dolu, sipariş defteri boş. Amerikan yardımıyla gelen uçak bedava; yerlisinin hem parası var hem bekleyeni." + PR +
      "Kapıda bir ziyaretçi daha var: 1925'te kendi uçağını kendi yapan, izinsiz uçtu diye cezalandırılan Vecihi Hürkuş. Bu yıl Kanatlılar Birliği'ni kurdu; elinde bir dergi, bir de eğitim uçağı çizimi.",
      [("Fabrikaya eğitim uçağı siparişi ver. Yerli tezgâh dönsün.", bayrak("t45_thk_siparis") + borc(3) + "air_experience = 10\n" + itibar(1), 5),
       ("Bedava uçak varken para verilmez. Fabrika bakım atölyesi olsun.", bati(2) + gecim(-1), 10),
       ("Tezgâhı Hürkuş'a ve kulüplere bırak, devlet karışmasın.", itibar(1) + pp(-10), 5)], SANAYI,
      "Kurumun fabrikası 1952'de Makina ve Kimya'ya devredildi, uçak yapımı bitti. Hürkuş 1954'te kendi hava yolu şirketini kurdu, borç içinde öldü.")

sahne(2134, "Osmanlı'yı Kim Yazacak?", "1947.9.1", "1948.5.1", _NKOM + CUNTASIZ,
      "İsmail Hami Danişmend Osmanlı tarihini gün gün yazmaya oturdu; “İzahlı Osmanlı Tarihi Kronolojisi”nin ilk cildi vitrinde. İktisat Fakültesi'nde Ömer Lütfi Barkan başka bir yoldan gidiyor: tahrir defterlerinden köyü, tımarı, vergiyi sayıyor. Biri hanedanın takvimini kuruyor, öteki köylünün hesabını." + PR +
      "Okul kitabı hâlâ 1930'ların tezini okutuyor; altı yüz yıl birkaç sayfa. Arşivde tasnif bekleyen milyonlarca belge var, tasnif edecek memur bir avuç. Maarif soruyor: ödenek kitaba mı, arşive mi, yoksa hiçbirine mi?",
      [("Arşive kadro ve ödenek. Belge okunmadan tarih yazılmaz.", itibar(3) + kurum(2) + pp(-20), 10),
       ("Ders kitabındaki Osmanlı bölümü yeniden yazılsın.", itibar(1) + pp(-10), 6),
       ("Cumhuriyet'in işi geçmişle değil, gelecekle.", pp(10) + itibar(-1), 5)], YAZI,
      "Danişmend'in dört ciltlik kronolojisi 1947-1955 arasında çıktı. Barkan'ın tahrir defterlerine dayanan çalışmaları Osmanlı köylüsünü dünya tarihçiliğinin konusu yaptı.")

# ---------------------------------------------------------------- 1948
sahne(2135, "Tito'nun Kapısı", "1948.7.10", "1949.3.1", _NKOM + _BAR + "YUG = { exists = yes }\n" + CUNTASIZ,
      "Belgrad Büyükelçisi Tevfik Kâmil Koperler'in şifresi masanda. Kominform Yugoslavya'yı kovdu, Belgrad geri adım atmadı. Sınırda Sovyet tümeni yok, ama şehirde herkes doğuya bakıyor." + PR +
      "Hariciye'de Necmettin Sadak'ın önündeki soru tek: Moskova'yla bozuşan bir komünist bizim için komşu mudur, yoksa yalnızca başka bir komünist mi? Yunanistan'da dağdakilerin ikmali hâlâ Yugoslav sınırından geçiyor. Koperler talimat bekliyor.",
      [("Kapıyı arala: ticaret ve sınır güvencesi konuşulsun.", bayrak("t45_belgrad_erken") + sov(-2) + bati(1) + pp(-15), 8),
       ("Batı ne adım atarsa o kadar. Bekleyelim.", bati(2), 10),
       ("Komünistin iyisi olmaz. Elçilik küçülsün.", sov(1) + pp(15), 3)], DIS,
      "Ankara, Atina ve Belgrad 28 Şubat 1953'te Balkan Paktı'nı imzaladı. Aradaki beş yıl, bir komünistle müttefik olmaya alışmakla geçti.")

sahne(2136, "Grubun İki Ucu", "1948.6.1", "1949.1.1", _TEK + _nb("t45_kr_2201") + _nb("t45_toprak_tuttu") + "NOT = { has_completed_focus = T45_on_yedinci_madde }\n" + CUNTASIZ,
      "Parti grubunda toprak yine gündemde, iki uçta iki ad var. Biri Şevket Raşit Hatipoğlu: Çiftçiyi Topraklandırma Kanunu'nu 1945'te Meclis'te savunan ziraat hocası. Öteki Ali Cavit Oral: aynı kanuna aynı Meclis'te karşı çıkan Adanalı çiftlik sahibi." + PR +
      "Üç yıldır dağıtılan toprağın çoğu hazine arazisi; büyük çiftliklere dokunan on yedinci madde kâğıtta duruyor. Grup kimi dinlerse köylü kanunun akıbetini onun yüzünden okuyacak. Partinin toprak sahipleri de.",
      [("Hatipoğlu haklı: kanun yazıldığı gibi uygulanacak.", gecim(-2) + ist(-0.01) + pp(-40), 5),
       ("Oral haklı: seçim yaklaşırken çiftliğe dokunulmaz.", pp(30) + gecim(1) + kurum(-1), 10),
       ("İkisini de dinle, kararı kadastro bitince ver.", kurum(1) + pp(-5), 8)], MECLIS,
      "Haziran 1948'de Tarım Bakanlığı'na Cavit Oral geldi. On yedinci madde 1950'de kaldırıldı.")

sahne(2137, "Tüccarın Kongresi", "1948.11.22", "1949.5.1", _NKOM + CUNTASIZ,
      "İstanbul Tüccar Derneği kendi iktisat kongresini topladı; işi çekip çeviren Ahmet Hamdi Başar. 1930'da Gazi'nin yurt gezisine katılmış, devletçiliği ilk savunanlardan. Şimdi salondan başka bir ses çıkıyor: devlet fabrikayı kurdu, ama tüccarın sahasından çıkmayı bilmedi." + PR +
      "Ticaret işlerine bakan Cemil Sait Barlas'ın masasında kongrenin kararları duruyor. Sümerbank basması köylünün sırtında, ithal malı tüccarın vitrininde. Hükümet bu kongreye ne diyecek?",
      [("Kararları ciddiye al: devletin sahasını bir kanunla çiz.", kurum(3) + bati(2) + pp(-20), 8),
       ("Dinle, teşekkür et, dosyaya koy.", pp(5), 10),
       ("Fabrikayı kuran devlettir. Kongre tüccarın keyfidir.", pp(15) + bati(-1) + kurum(-1), 4)], SANAYI,
      "Kongre 22-27 Kasım 1948'de toplandı. Devletçiliği daraltma isteği iki yıl sonra iktidar programına girdi; devlet fabrikaları ise 1950'lerde çoğaldı.")

sahne(2138, "Babıâli'de İki Dergi", "1948.5.5", "1948.12.1", _NKOM + CUNTASIZ,
      "Eşref Edip Fergan yirmi üç yıl sonra Sebilürreşad'ı yeniden çıkardı. Dergi 1925'te Takrir-i Sükûn'la kapanmış, sahibi İstiklal Mahkemesi'ne gitmişti. Birkaç sokak ötede Mehmed Âkif'in damadı Ömer Rıza Doğrul bir yıldır Selamet'i basıyor." + PR +
      "İkisinin de okuru aynı: çocuğuna Kur'an öğretecek hoca bulamayan baba. Dilleri ayrı. Biri kapanan defterlerin hesabını soruyor, öteki yeni bir sayfa istiyor. Matbuat Umum Müdürlüğü ilk sayıları masana koydu.",
      [("İkisi de çıksın. Basın kanunu herkese aynı.", rejim(0.03) + pp(-10), 10),
       ("Çıksınlar, ama her sayı savcıya gitsin.", kurum(-1) + pp(10), 8),
       ("Sebilürreşad bir kez kapandı. Yine kapansın.", rejim(-0.04) + ist(-0.01) + pp(15), 3)], YAZI,
      "Sebilürreşad 1948'den 1966'ya dek çıktı. Doğrul 1950'de milletvekili oldu.")

sahne(2139, "Kampta Bekleyenler", "1948.3.1", "1948.12.1", _NKOM + _BAR + CUNTASIZ,
      "Emekli general Hüseyin Hüsnü Emir Erkilet yine yazıyor: Almanya ve İtalya'daki kamplarda bekleyen Sovyet tebaası Türkler. Kimi Alman esir kampından, kimi Alman üniformasından çıkmış. Moskova hepsini geri istiyor; geri dönenin akıbetini kamptaki herkes biliyor." + PR +
      "İstanbul'da dilekçeyi dolaştıranlar tanıdık: Azerbaycanlı yazar Mirza Bala, Türkolog Ahmet Caferoğlu. İstenen birkaç bin vize. Sovyet elçiliği liste yapıldığını duymuş.",
      [("Vizeleri ver. Gelen Anadolu'ya yerleşsin.", bayrak("t45_kamp_kabul") + sov(3) + itibar(2) + "add_manpower = 3000\n", 5),
       ("Sessizce, küçük kafilelerle al.", sov(1) + itibar(1), 10),
       ("Moskova'yla bir dert daha istemiyoruz.", sov(-2) + itibar(-2), 5)], DIS,
      "Kamplardakilerin çoğu Sovyetler'e geri verildi; bir bölümü 1940'ların sonunda mülteci olarak Türkiye'ye alındı. Dilekçe sahnesi kurgudur.")

# ---------------------------------------------------------------- 1949
sahne(2140, "Kıbrıs Notları", "1949.3.1", "1950.1.10", _NKOM + "ENG = { exists = yes }\n" + _nb("t45_kibris_gerginligi") + CUNTASIZ,
      "Milletvekili Hasene Ilgaz adadan döndü, gördüklerini “Kıbrıs Notları” adıyla bastırdı. Lefkoşa'da Türk okulları, evkaf, müftülük; hepsi İngiliz valinin imzasına bağlı. Rum kilisesi Yunanistan'la birleşmek için imza toplamaya hazırlanıyor." + PR +
      "Hariciye'de Necmettin Sadak'ın çizgisi belli: İngiltere adada durdukça ortada mesele yok. Gençler Ankara'da miting izni istiyor. Kitap masanda, izin dilekçesi de.",
      [("Mitinge izin ver, Londra'ya da adanın statüsünü sor.", bayrak("t45_kibris_erken") + itibar(2) + bati(-2) + pp(-10), 5),
       ("Kitap okunsun, miting salonda kalsın.", itibar(1), 10),
       ("Mesele yok. İngiltere orada, bize de bu yeter.", bati(2) + pp(10) + itibar(-1), 8)], MEYDAN,
      "Ilgaz adaya 1948'de gitti, kitabı 1949'da çıktı. Sadak Ocak 1950'de Meclis'te “Kıbrıs meselesi diye bir mesele yoktur” dedi. Beş yıl sonra mesele Londra'da masadaydı.")

sahne(2141, "Perdeyi Açan Kanun", "1949.5.20", "1950.1.1", _NKOM + CUNTASIZ,
      "Carl Ebert iki yıl önce Ankara'dan ayrıldı. 1936'da geldiğinde konservatuvarın sahne bölümü yoktu; giderken arkasında Tatbikat Sahnesi'nde yetişmiş bir kuşak bıraktı. Sergievi operaya çevrildi, perde açıldı. Eksik olan tek şey kanun." + PR +
      "Tasarıyı Meclis'e Tahsin Banguoğlu getirdi. Oyuncuyu devlet sanatçısı yapıyor: maaşı, emekliliği, turnesi olan bir meslek. Başına düşünülen ad Muhsin Ertuğrul. Maliye soruyor: bütçe bu kadar darken opera kime?",
      [("Kanun çıksın. Sahne devletin, oyun sanatçının.", itibar(4) + borc(1) + pp(-20), 10),
       ("Ankara'yla yetin; turne, bütçe bulununca.", itibar(2), 8),
       ("Tiyatro belediyenin işidir. Tasarı beklesin.", pp(10) + itibar(-2), 3)], YAZI,
      "Devlet Tiyatrosu ve Operası kanunu 10 Haziran 1949'da çıktı, ilk genel müdür Muhsin Ertuğrul oldu. Ebert 1947'de ayrılmıştı; kadroyu öğrencileri kurdu.")

sahne(2142, "Dört Kuvvet, Dört Masa", "1949.5.1", "1950.1.1", _NKOM + CUNTASIZ + _nb("t45_utopya"),
      "Ordu yeniden çiziliyor. Kuvvetlere ayrı komutanlık kuruluyor; Deniz Kuvvetleri'nin ilk komutanı Mehmet Ali Ülgen olacak. Tasarının asıl maddesi başka: Genelkurmay Başkanlığı Millî Savunma Bakanlığı'na bağlanıyor." + PR +
      "Mareşal'in yıllarında Genelkurmay hiçbir bakana hesap vermezdi. 1944'te Başbakanlığa bağlandı, şimdi bir bakanın altına iniyor. Batı ordularında düzen bu. Kışlada bunu olağan bulmayan çok.",
      [("Genelkurmay bakana bağlansın. Asker sivilin emrinde.", kurum(4) + bati(1) + subay(3), 10),
       ("Komutanlıklar kurulsun, Genelkurmay Başbakanlıkta kalsın.", kurum(1), 8),
       ("Genelkurmay'a dokunma. Sıra ona gelmedi.", subay(-2) + kurum(-2), 4)], ASKER,
      "Mayıs 1949'da çıkan kanunla Genelkurmay Millî Savunma Bakanlığı'na bağlandı. 1961 Anayasası onu yeniden Başbakan'a karşı sorumlu kıldı.")

sahne(2143, "Zincirli Hürriyet", "1949.1.10", "1949.10.1", _TEK + CUNTASIZ,
      "Mehmet Ali Aybar üç yıl önce İstanbul Hukuk'ta doçentti; yazıları yüzünden kürsüden alındı. Önce Hür'ü çıkardı, kapanınca İzmir'de Zincirli Hürriyet'i. Matbaa bulmak her sayıda ayrı dert oldu. Şimdi dosyası mahkemede: devlet büyüklerine hakaret." + PR +
      "Aybar'ın arkasında parti yok, gazetesinin okuru az. Onu tanımayan, davayı duyunca tanıyacak. Adliye senin ne düşündüğünü merak ediyor; sormuyor, ama merak ediyor.",
      [("Mahkeme bildiği gibi karar versin.", kurum(1) + rejim(-0.02), 10),
       ("Hakaret maddesini daralt: yazı yüzünden hapis olmasın.", rejim(0.05) + kurum(2) + bati(1) + pp(-30), 5),
       ("Ceza kesinleşsin, ibret olsun.", rejim(-0.05) + itibar(-1) + pp(15), 4)], YAZI,
      "Aybar 1949'da Cumhurbaşkanı'na hakaretten mahkûm oldu, 1950 affıyla çıktı. 1962'de Türkiye İşçi Partisi'nin genel başkanıydı.")

# ---------------------------------------------------------------- 1957
sahne(2150, "Kadro'nun İki Yazarı", "1957.11.5", "1958.7.1", DPH,
      "Yirmi beş yıl önce aynı derginin, Kadro'nun masasında oturuyorlardı. Dergi 1934'te kapandı; Yakup Kadri Karaosmanoğlu elçiliklere yollandı, Burhan Belge Matbuat'ta kaldı. Şimdi biri emekli elçi olarak Ulus'un başyazarı, öteki iktidar partisinin milletvekili ve radyo yorumcusu. Falih Rıfkı Atay da kendi gazetesinden, Dünya'dan yazıyor." + PR +
      "Üç kalem, üç ayrı yerden aynı soruyu kaşıyor: inkılabın sahibi kim? Basın kanunu sert, savcılar hazır. Başyazıları her sabah sana getiriyorlar.",
      [("İspat hakkını tanı, basın davalarını düşür.", rejim(0.06) + kurum(3) + pp(-35), 4),
       ("Yazsınlar. Cevabı bizim gazete verir.", rejim(0.01) + pp(-5), 10),
       ("Kâğıt ve resmî ilan musluğu bizde. Kıs.", rejim(-0.05) + kurum(-2) + pp(20), 8)], YAZI,
      "Yakup Kadri 1957'de Ulus'un başyazarı oldu, Burhan Belge aynı yıl Demokrat Parti'den Meclis'e girdi. Kadro'yu 1932'de birlikte çıkarmışlardı.")

sahne(2151, "Ortak Liste", "1957.7.1", "1957.10.20", DPH + _b("t45_pt_hp") + _b("t45_pt_cmp"),
      "Muhalefet ilk kez aynı masada. Halk Partisi, Cumhuriyetçi Millet Partisi ve iki yıl önce ispat hakkı yüzünden senin partinden kopanların kurduğu Hürriyet Partisi ortak listeyi konuşuyor. Hürriyet'in başında Fevzi Lütfi Karaosmanoğlu var, yanında Fethi Çelikbaş; ikisi de dün senin sıralarında oturuyordu." + PR +
      "Çoğunluk usulünde bir ilde bir oy fazla alan bütün sandalyeleri alır. Üçü birleşirse hesap değişir. Grup senden bir kanun istiyor: ortak liste yasak, parti değiştiren aday olamaz.",
      [("Kanun çıksın. Ortak liste yasak.", rejim(-0.06) + kurum(-3) + pp(30), 10),
       ("Kanuna dokunma. Sandık ne derse o.", rejim(0.05) + kurum(3) + pp(-30), 4),
       ("Yasak yok. Radyo muhalefete kapalı kalsın, o yeter.", rejim(-0.02) + pp(10), 6)], MECLIS,
      "Eylül 1957'de seçim kanunu değişti, ortak liste yasaklandı. Ekim seçiminde Hürriyet Partisi yalnız Burdur'u kazandı, bir yıl sonra Halk Partisi'ne katıldı.")

sahne(2152, "Grev Sözü", "1957.4.1", "1958.1.1", _NKOM + _NFAS + NU_ + CUNTASIZ + _nb("t45_f_grev"),
      "Seyfi Demirsoy Tekel'in bira fabrikasından geliyor; Türk-İş'in yönetimine yeni seçildi. Elinde on yıllık bir kanun var: sendika serbest, grev yasak. Toplu sözleşme yok; iş uyuşmazlığına hakem kurulu bakıyor, kurulda işçinin sesi bir." + PR +
      "Pahalılık ücreti geçti. Demirsoy bağırmıyor, sayıyor: kaç sendika, kaç üye, kaç yıldır verilmiş söz. Konfederasyonun partilerden uzak durma ilkesi var. O ilke bugüne dek hükümetlerin işine yaradı.",
      [("Grev hakkı kanunu çıksın, toplu sözleşmeyle birlikte.", bayrak("t45_grev_erken") + gecim(-3) + rejim(0.04) + ist(-0.01) + pp(-40), 4),
       ("Toplu sözleşme evet, grev sonra.", gecim(-1) + pp(-15), 10),
       ("Söz sözdür, ama zamanı değil.", pp(15) + gecim(1), 8)], SANAYI,
      "Grev hakkı seçim programlarına 1950'de girdi, anayasaya 1961'de, kanuna 1963'te. Demirsoy 1960'tan ölümüne dek Türk-İş'in genel başkanıydı.")

sahne(2153, "Eyüp Nutku", "1957.11.1", "1958.5.1", _NKOM + _NFAS + NU_ + CUNTASIZ + _nb("t45_sol_yasal") + _b("t45_pt_vatan"),
      "Dr. Hikmet Kıvılcımlı yirmi yılı aşan mahpusluktan sonra 1954'te yasal bir parti kurdu: Vatan Partisi. Tüzüğü savcılıktan geçti; üyeleri tütün deposundan, tersaneden. Aralarında Kavala doğumlu tütün işçisi Zehra Kosova da var. Seçim günlerinde Eyüp'te konuştu; dinleyen azdı, not tutan çoktu." + PR +
      "Emniyetin önerisi hazır: partiyi kapatmaya gerek yok, yöneticileri toplamak yeter. Dosyada nutkun metni var, suçun adı henüz yok.",
      [("Yasal partinin nutku suç olmaz. Dosya kapansın.", rejim(0.04) + kurum(2) + pp(-15), 5),
       ("İzlensin, dokunulmasın.", kurum(1), 8),
       ("Toplayın.", "clr_country_flag = t45_pt_vatan\n" + rejim(-0.04) + kurum(-2) + pp(15), 10)], MEYDAN,
      "Kıvılcımlı ve arkadaşları Eyüp konuşmasından sonra tutuklandı, iki yıla yakın yargılandı. Parti bir daha toparlanamadı.")

# ---------------------------------------------------------------- 1958
sahne(2155, "Dersten Alınan Hoca", "1958.2.1", "1958.9.1", DPH,
      "Hüseyin Nail Kubalı İstanbul Hukuk'ta anayasa okutuyor. Bir gazeteye verdiği demeç yüzünden bakanlık emrine alındı; kürsüsü boş, amfi dolu. Öğrenciler dersin saatinde sıralara oturup boş tahtaya bakıyor." + PR +
      "Yetki kanunda yazılı: bakanlık, siyasete karıştığını düşündüğü hocayı görevinden uzaklaştırabilir. İki yıl önce Ankara'da bir dekana uygulandı, arkasından istifalar geldi. Şimdi rektör randevu istiyor, gazeteler de manşet.",
      [("Hoca kürsüsüne dönsün, o yetki kanundan çıksın.", rejim(0.05) + kurum(3) + itibar(1) + pp(-30), 4),
       ("Kubalı dönsün. Kanun yerinde dursun.", kurum(1) + pp(-10), 8),
       ("Kürsü siyaset yeri değil. Karar kalır.", rejim(-0.04) + itibar(-2) + pp(15), 10)], YAZI,
      "Kubalı Şubat 1958'de bakanlık emrine alındı. 1960'ta yeni anayasa taslağını hazırlayan profesörler arasındaydı.")

sahne(2156, "İlyada Türkçe Konuşuyor", "1958.3.1", "1959.1.1", _NKOM + _NFAS + CUNTASIZ,
      "İlyada'nın ilk cildi çıktı, aslından, Yunancadan. Çevirenlerden Azra Erhat on yıl önce Dil-Tarih'teki kürsüsünden uzaklaştırılmıştı. Öteki A. Kadir: Harp Okulu davasının sanığı, bir şiir kitabı yüzünden yıllarca sürgün gezmiş şair. Geçimini çeviriyle sağlıyor." + PR +
      "Hasan Âli'nin Tercüme Bürosu'ndan kalan raflarda Homeros'un yeri boştu. Kitap bir ödüle aday, okul kitaplıkları için de teklif var. Teklifin altına iki imza gerekiyor; birini atacak olan, çevirenlerin dosyasını istemiş.",
      [("Okul kitaplıklarına girsin. Dosya değil, çeviri okunur.", itibar(3) + rejim(0.02) + pp(-10), 6),
       ("Ödülünü alsın, okula girmesi beklesin.", itibar(1), 10),
       ("Dosyası olanın kitabı okula girmez.", itibar(-2) + pp(10), 6)], YAZI,
      "İlyada'nın ilk cildi 1958'de çıktı, çeviri ertesi yıl Habib Törehan ödülünü aldı. Öteki ciltler yıllar içinde tamamlandı.")

sahne(2157, "İstikrar Paketi", "1958.6.1", "1959.6.1", _NKOM + NU_ + CUNTASIZ + var_ust("t45_borc", 45) + "NOT = { has_idea = t45_istikrar_programi }\n" + _nb("t45_f_borc"),
      "Hazine'nin döviz kasası boş, ithalat durdu; kahve yok, lastik yok, ilaç kuyrukta. Alacaklılar tek masada toplandı: Amerika, Avrupa'nın ödeme birliği, Para Fonu. Paket belli. Liranın değeri düşecek, devlet fabrikaları zam yapacak, kredi kısılacak. Karşılığında üç yüz milyon doları aşan taze para ve borç ertelemesi." + PR +
      "Savaş yıllarının Maliye Bakanı Nurullah Esat Sümer böyle bir sabahı hatırlayanlardan: 1946'da lira bir gecede düşürülmüştü. O günün pahalılığını unutmayan çok.",
      [("Paketi olduğu gibi kabul et.", borc(-10) + gecim(6) + bati(4) + pp(-30), 10),
       ("Parayı al, zamları seçimden sonraya bırak.", borc(-4) + gecim(2) + bati(-2) + kurum(-2), 6),
       ("Reddet. Kendi yağımızla kavruluruz.", borc(3) + gecim(3) + bati(-5) + pp(10), 2)], SANAYI,
      "4 Ağustos 1958 kararlarıyla dolar 2,80 liradan 9 liraya çıktı, 359 milyon dolar kredi sağlandı. Borçların ertelenmesi ertesi yıl Paris'te bağlandı.")

# ---------------------------------------------------------------- 1959
sahne(2160, "Montaj Hattı", "1959.2.1", "1959.12.1", _NKOM + NU_ + CUNTASIZ,
      "Vehbi Koç ile ortağı Bernar Nahum yıllardır aynı kapıyı çalıyor: Ford, Türkiye'de otomobil ve kamyon monte etsin. Parça dışarıdan gelecek, cıvatayı İstanbul'da bir işçi sıkacak. Amerikalılar sonunda evet dedi; şimdi senin evetin lazım: ithal izni ve döviz tahsisi." + PR +
      "Plancılar itiraz ediyor: bu sanayi değil, sandık açmak; her araba döviz yer. Şirketin cevabı bir takvim: bugün cıvata, on yılda yerli parça, sonra motor. İkisinin de haklı çıkma ihtimali var.",
      [("İzin ve döviz verilsin, beş yılda yerli parça şartıyla.", bayrak("t45_montaj") + borc(2) + kurum(1) + gecim(-1), 10),
       ("Şartsız izin. Fabrika kurulsun, gerisi gelir.", bayrak("t45_montaj") + borc(4) + gecim(-2) + bati(1), 8),
       ("Döviz yok. Kamyonu ithal etmek daha ucuz.", borc(-1) + itibar(-1), 4)], SANAYI,
      "Otosan 1959'da kuruldu, ilk araçlar ertesi yıl montaj hattından çıktı. İlk yerli otomobil Anadol 1966'da aynı fabrikada üretildi.")

sahne(2158, "Sözcünün Cenazesi", "1959.3.14", "1959.8.1", DPH,
      "Faik Ahmet Barutçu 14 Mart'ta öldü. Trabzonlu gazeteci, Millî Mücadele'de İstikbal'i çıkarmıştı; son yıllarında Halk Partisi'nin Meclis'teki sözcüsüydü. Karşı sıralarda onu sevmeyen çoktu, dinlemeyen yoktu." + PR +
      "Geride bir dolap defter kaldı: 1939'dan bu yana katıldığı toplantıların notları. Cenaze yarın. Meclis'te kavganın eksik olmadığı bir yılda, iktidarın o cenazede nerede duracağına bakan çok.",
      [("Hükümet cenazede ön safta dursun.", rejim(0.03) + ist(0.01) + pp(-10), 6),
       ("Bir çelenk yeter.", pp(5), 10),
       ("Sözcüleri öldü diye tören yapacak değiliz.", rejim(-0.03) + ist(-0.01) + pp(10), 4)], MECLIS,
      "Barutçu 1947-49'da başbakan yardımcısıydı. Tuttuğu notlar 1977'de “Siyasi Anılar” adıyla basıldı; tek parti yıllarının içeriden yazılmış en ayrıntılı tanıklıklarından biridir.")

sahne(2159, "Ocağın Yeni Başkanı", "1959.4.1", "1960.1.1", DPH,
      "Türk Ocakları yeni başkanını seçti: Selçuklu tarihçisi, iktidar partisinin Trabzon milletvekili Osman Turan. Ocak 1912'de kuruldu, 1931'de kapatılıp binaları partiye devredildi, 1949'da yeniden açıldı. Eski Ocak binalarının çoğu bugün Hazine'de ya da başka kurumların elinde." + PR +
      "Ocak binalarını ve bir ödenek istiyor. Yeni başkan hem Ocak kürsüsünde hem Meclis sırasında oturuyor. Verirsen Ocak büyür; kimin Ocağı olarak büyüyeceği ayrı soru.",
      [("Binaları ve ödeneği ver.", pp(15) + itibar(1) + kurum(-2) + rejim(-0.02), 10),
       ("Bina evet, ödenek hayır. Tüzüğe partisizlik yazılsın.", itibar(2) + kurum(1) + pp(-10), 6),
       ("Dernek kendi yağıyla kavrulsun.", kurum(1) + pp(-5), 5)], MEYDAN,
      "Osman Turan 1959'da Türk Ocakları genel başkanı seçildi. Ertesi yıl Yassıada'da yargılananlar arasındaydı.")

# ---------------------------------------------------------------- 1954-56: gündelik hayat
sahne(2161, "Yamaçtaki Otel", "1955.6.10", "1956.3.1", _NKOM + NU_ + CUNTASIZ + var_ust("t45_west", 40),
      "İstanbul'da, Boğaz'a bakan yamaçta yeni bir otel açıldı: Hilton. Parasını Emekli Sandığı verdi, planını Amerikalı mimarlarla Sedad Hakkı Eldem çizdi, işletmesi Amerikan şirketinde. Açılışa Hollywood'dan uçakla yıldızlar geldi; girişteki saçak uçan halıya benziyor." + PR +
      "Memurun emeklilik parası turistin yatağına yatırıldı. Savunan, döviz getirecek ve ülkeyi tanıtacak diyor. Eleştiren soruyor: aynı parayla kaç memur evi yapılırdı? Sandık yeni oteller için izin bekliyor.",
      [("Sandık otel yapmayı sürdürsün: İzmir, Ankara, Bursa.", bati(2) + itibar(1) + borc(2), 10),
       ("Bir otel yeter. Sandığın parası memur evine.", gecim(-2) + pp(-10), 6),
       ("Ne otel ne ev: Sandık Hazine'ye borç versin.", borc(-3) + gecim(1) + kurum(-1), 4)], SANAYI,
      "İstanbul Hilton 10 Haziran 1955'te açıldı. Emekli Sandığı sonraki yıllarda İzmir'de Büyük Efes'i, Ankara'da Büyük Ankara'yı yaptırdı.")

sahne(2162, "Tezgâh Altı", "1956.5.1", "1957.3.1", _NKOM + NU_ + CUNTASIZ + var_ust("t45_hard", 50),
      "Çarşıda kahve yok, gaz yok, çivi tezgâh altında. Bakkal etiketi değiştirmiyor, malı saklıyor; kasap yarın gel diyor. Gazeteler her gün bir vurguncu resmi basıyor, kuyruk yine de kısalmıyor. Savaş yıllarının Millî Korunma Kanunu raftan indirilmek üzere." + PR +
      "Masada üç kâğıt var. Biri kâr haddi ve narh: müfettiş dükkân dükkân gezecek. Biri ithalat listesi: mal gelirse fiyat düşer, döviz de gider. Üçüncüsünü yazan iktisat hocası kısa kesmiş: para çok basıldı, önce o dursun.",
      [("Narh ve kâr haddi. Vurguncu mahkemeye.", gecim(-3) + kurum(-2) + pp(10), 10),
       ("İthalatı aç, raflar dolsun.", gecim(-4) + borc(5), 6),
       ("Matbaayı durdur. Fiyat kendi yerini bulsun.", gecim(2) + borc(-2) + kurum(2) + pp(-20), 3)], MEYDAN,
      "Millî Korunma Kanunu Haziran 1956'da ağırlaştırılarak yeniden uygulandı. Binlerce esnaf yargılandı, mal tezgâh altına indi; kanun 1960'ta kaldırıldı.")
