"""Kişi karşılaşmaları: kadrodaki insanlar on beş yıla yayılır, tek tek sahnelerle oyuna girer.

Kaynak: arastirma/20-kadro-yayilim-SPOILER.md. Bu dosya 1947-49 ve 1957-59 yıllarını taşır (öteki yıllar mod thread'inde).
Ölçü: yılda en çok beş sahne, her sahnede en çok üç seçenek. Sahne yalnız tarihle gelmez; bir hükûmet, bayrak ya da gösterge koşulu
ister ve ortak t45_ara bayrağına bakar (45 günde en çok bir küçük olay). Pencere kaçarsa sahne o oyunda hiç gelmez.
Kişinin görevi ve tarihler gerçektir, "Tarihçinin notu"nda durur; sahnenin ayrıntısı kurgudur. Kilit koltuklardaki (koltuk.py) unvanlar
metne yazılmaz, çünkü oyuncu o koltuğa başkasını oturtmuş olabilir.
Kimlikler 2130-2199. icerik.milli'den önce içe aktarılır (S_M'yi milli.py yazar).

Seçeneklerin bıraktığı, ileride bağlanabilecek bayraklar: t45_halkevi_vakif, t45_thk_siparis, t45_belgrad_erken, t45_kamp_kabul, t45_kibris_erken.
"""
from dsl import *
from icerik.temel import _b, _nb, _TEK, _NKOM, _NFAS, _BAR, ARA
from icerik.olaylar import O, P
from icerik.surec import S_M

PR = "\\n\\n"
YAZI, MECLIS, MEYDAN, ASKER, DIS, SANAYI = "GFX_report_event_generic_read_write", P + "opposition_party", P + "political_rally", P + "turkish_soldiers", P + "inonu_diplomacy", P + "industry"
CUNTASIZ = _nb("t45_cunta")


def sahne(no, ad, bas, son, kosul_, metin, secenek, resim, not_):
    """bas/son: 'yıl.ay.gün' penceresi. secenek: [(metin, etki, ai)], en çok üç."""
    assert len(secenek) <= 3, no
    O(f"t45.{no}", ad, metin, secenek, resim, {"n": not_})
    k = f"date > {bas}\ndate < {son}\n" + kosul_ + _nb("t45_ara") + _nb(f"t45_kr_{no}")
    S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n\tset_country_flag = t45_kr_{no}\n\t{ARA.strip()}\n\tcountry_event = {{ id = t45.{no} days = 3 random_days = 12 }}\n}}")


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
      "Ticaret işlerine bakan Cemil Sait Barlas'ın masasında kongrenin kararları duruyor. Sümerbank basması köylünün sırtında, ithal malı tüccarın vitrininde. Hükûmet bu kongreye ne diyecek?",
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
      "Tahsin Banguoğlu'nun Meclis'e getirdiği tasarı oyuncuyu devlet sanatçısı yapıyor: maaşı, emekliliği, turnesi olan bir meslek. Başına düşünülen ad Muhsin Ertuğrul. Maliye soruyor: bütçe bu kadar darken opera kime?",
      [("Kanun çıksın. Sahne devletin, oyun sanatçının.", itibar(4) + borc(1) + pp(-20), 10),
       ("Ankara'yla yetin; turne, bütçe bulununca.", itibar(2), 8),
       ("Tiyatro belediyenin işidir. Tasarı beklesin.", pp(10) + itibar(-2), 3)], YAZI,
      "Devlet Tiyatrosu ve Operası kanunu 10 Haziran 1949'da çıktı, ilk genel müdür Muhsin Ertuğrul oldu. Ebert bir daha dönmedi; kadroyu öğrencileri kurdu.")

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
