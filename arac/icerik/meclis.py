"""Meclis tutanaklarından sahneler: Zabıt Ceridesi'nde geçen tartışmalar, oyuncunun taraf tuttuğu kısa olaylar.

Kaynak: /mnt/project-files/arastirma/tutanak/bulgu/bulgular.json (bulgu numarası her olayın yanında). Cüneyt 2027-01-02'de istedi:
"Meclis tutanaklarındaki tartışmalar içeriye katılsın." Biçim zabıt özeti: kim söz aldı, ne dedi, salon ne yaptı. Hikâye ve nükteli kapanış yok.
Tırnak içindeki söz yalnız tutanak görüntüsünden doğrulanmış alıntıdır; doğrulanmamış olanlar dolaylı anlatımla verildi.
Kürsüde söylenen iddia, iddia diye yazılır. Olay tarihiyle birlikte bir de koşul taşır: oyuncu o tartışmanın zeminini değiştirdiyse gelmez.
Kimlikler 2780-2799 (beyanat.py'nin boş bıraktığı aralık). Gazete satırı olanlar beyanat.py'de, manset() ile.
"""
from dsl import *
from icerik.temel import _b, _nb, _TEK, ARA
from icerik.olaylar import O, P
from icerik.surec import S_M

SALON, YAZI = P + "opposition_party", "GFX_report_event_generic_read_write"
CUNTASIZ = _nb("t45_cunta")
CHP = _TEK + CUNTASIZ
DPM = CHP + _b("t45_dp_kuruldu") + _nb("t45_dp_yasak")
YUCEL = _nb("t45_yucel_gitti")
S, PR = "\\n", "\\n\\n"


def zabit(donem, cilt, birlesim, tarih): return f"T.B.M.M. ZABIT CERİDESİ. Dönem {donem}, cilt {cilt}, {birlesim}. birleşim, {tarih}."


def meclis(no, ad, bas, son, kosul_, metin, secenek, kaynak, sozlu=True, sans=70):
    assert len(secenek) <= 3, no
    O(f"t45.{no}", ad, metin, secenek, SALON, {"n": ("Tırnak içindeki tam cümleler tutanaktan birebirdir. " if sozlu else "Sözler tutanaktan özetlenmiştir. ") + f"Kaynak: TBMM Zabıt Ceridesi, {kaynak}"})
    k = f"date > {bas}\ndate < {son}\n" + kosul_ + _nb("t45_ara") + _nb(f"t45_mc_{no}")
    S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n\trandom = {{\n\t\tchance = {sans}\n\t\tset_country_flag = t45_mc_{no}\n\t\t{ARA.strip()}\n\t\tcountry_event = {{ id = t45.{no} days = 1 random_days = 6 }}\n\t}}\n}}")


# T45-10
meclis(2780, "Bütçede Tek Başına", "1945.12.18", "1946.2.20", CHP,
       zabit(7, 20, 13, "18 Aralık 1945") + " Bütçe görüşmeleri." + PR +
       "Hikmet Bayur (Manisa): Halk Partisi sırasından söz aldı, hükümeti tek başına tenkit etti. Partiden çıkarılabileceğini, yine de vicdani kanaatini söylemekten vazgeçmeyeceğini belirtti. (Gülüşmeler, gürültüler.)" + PR +
       "F. F. Düşünsel: hükümeti Meclis'in denetlediğini, Bayur'un önergelerinin grupta ve komisyonlarda görüşüldüğünü söyledi." + PR +
       "Parti sırasından gelen bu sese ne yapılacak?",
       [("Bırak konuşsun.", kurum(1), 7), ("Sorusuna kürsüden cevap verilsin.", kurum(1) + pp(-5), 6), ("Disiplin kuruluna verilsin.", kurum(-1) + pp(10), 4)],
       "Dönem 7, cilt 20, 13. birleşim, 18 Aralık 1945.", False)

# T45-01
meclis(2781, "Bütçede Alaturka", "1945.12.19", "1946.2.20", CHP,
       zabit(7, 20, 14, "19 Aralık 1945") + " Basın Yayın Umum Müdürlüğü bütçesi." + PR +
       "Hamdullah Suphi Tanrıöver: radyodaki İstanbul musikisini “hasta bir nağme” saydı; Gomidas Vartabed'in derlediği Anadolu şarkılarını örnek gösterdi." + S +
       "Muhittin Baha Pars (Bursa): kürsüye geldi, alaturkayı savundu. Bu musikinin bugünkü yerini şöyle anlattı: “Radyoda bir sığıntı, Maarif Vekâletinde bir mürteci, yobazdır.” Hüseyin Sadettin Arel ile Salih Murat Uzdilek'in çağrılıp dinlenmesini istedi." + S +
       "Başkan: konunun musiki değil bütçe olduğunu hatırlattı. Tartışma sürdü. (Gülüşmeler.)" + PR +
       "Radyoda ve konservatuvarda hangi musikiye yer verilecek?",
       [("Pars'tan yana: klasik musikiye yer, Arel ile Uzdilek dinlensin.", pp(5) + kurum(1), 6),
        ("Tanrıöver'den yana: türkü armonize edilsin, alaturka çekilsin.", itibar(1) + pp(-5), 6),
        ("Mütehassıs heyeti kurulsun, karar beklesin.", "", 5)],
       "Dönem 7, cilt 20, 14. birleşim, 19 Aralık 1945, s. 20-25.")

# T45-03
meclis(2782, "Talimatname", "1945.12.24", "1946.3.1", CHP + YUCEL,
       zabit(7, 20, 17, "24 Aralık 1945") + " Millî Eğitim bütçesi." + PR +
       "Hamdullah Suphi Tanrıöver: üniversite hocalarının siyasi yazı yazmasını sınırlayan talimatnameye karşı çıktı. Yavuz'a direnen Zembilli Ali Efendi'yi, cuma selamlığına gitmeyen fetva eminini, Namık Kemal'i beraat ettiren hâkimi örnek verdi. Siyasi makamın emri altındaki ilmin ilim olmayacağını söyledi." + S +
       "Hasan Âli Yücel (Millî Eğitim Bakanı): fikir hürriyetinin korunduğunu; el konan işin Süleymaniye minaresine bayrak asmak ve gizli cemiyet kurmak türünden olduğunu söyledi. (Bravo sesleri, alkışlar.)" + PR +
       "Talimatname ne olacak?",
       [("Talimatname kalksın.", kurum(2) + pp(-10), 5), ("Kalsın: ilim serbest, siyasi propaganda değil.", pp(5), 7), ("Cevap verilmesin, konu kapansın.", kurum(-1), 3)],
       "Dönem 7, cilt 20, 17. birleşim, 24 Aralık 1945, s. 35-39.", False)

# T45-04
meclis(2783, "Köy Okulunun Faturası", "1945.12.24", "1946.3.10", CHP,
       zabit(7, 20, 17, "24 Aralık 1945") + " Millî Eğitim bütçesi." + PR +
       "Halil Menteşe (İzmir): köy enstitülerini desteklediğini söyledi, sonra hesabı verdi. Okul, öğretmen evi, işlik ve arazi bir köye 15-30 bin liraya mal oluyor. Köylünün eline yılda 150-160 lira geçiyor. Yükün yalnız köylüye bırakılmasını haksızlık saydı; bütçeye yardım ödeneği konmasını önergeyle istedi." + S +
       "Başkan: gider artıran önergenin hükümetten, komisyondan ya da elli imzayla gelmesi gerektiğini bildirdi. Önerge işleme konmadı." + PR +
       "Önergeyi hükümet sahiplenecek mi?",
       [("Yükü devlet paylaşsın: bütçeden ödenek.", borc(1) + gecim(-1), 7), ("Köy kendi okulunu yapsın. Program sürsün.", gecim(1), 5), ("Program yavaşlasın.", kurum(-1), 3)],
       "Dönem 7, cilt 20, 17. birleşim, 24 Aralık 1945, s. 37-38.", False)

# T46-11
meclis(2784, "Çalışma Bakanlığı Ne İşe Yarar?", "1946.1.14", "1946.3.20", CHP,
       zabit(7, 21, 23, "14 Ocak 1946") + " Çalışma Bakanlığı." + PR +
       "Hasene Ilgaz: mevsimlik işçinin yolunu anlattı. Öküz arabasının ardında haftalarca yürüyüş, sıtmalı yerde gece, lağım karışmış su; varınca iş yok." + S +
       "Emin Sazak (Eskişehir): bakanlığa karşı çıktı. İş sahibinin işçisini tanıdığını, öküzü ölene avans verdiğini, devlet araya girerse işin bozulacağını söyledi. (Gülüşmeler.)" + PR +
       "Yeni bakanlık tarladaki işçiye de bakacak mı?",
       [("Yol, yatak ve su için müfettiş gönderilsin.", gecim(-1) + pp(-5), 7), ("Devlet karışmasın.", pp(5), 4), ("Yalnız büyük fabrikalara bakılsın.", "", 6)],
       "Dönem 7, cilt 21, 23. birleşim, 14 Ocak 1946, s. 8-11.", False)

# T46-01
meclis(2785, "Beş Yaşında Bir Piyanist", "1946.1.28", "1946.4.1", CHP + YUCEL,
       zabit(7, 21, 29, "28 Ocak 1946") + " Soru." + PR +
       "Dr. Fuat Umay (Kırklareli), Çocuk Esirgeme Kurumu'nun kurucusu: beş yaşındaki İdil Biret'in geleceğini sordu; Amerika'da okutulmasını istedi." + S +
       "Hasan Âli Yücel (Millî Eğitim Bakanı): bir heyetin çocuğu dinlediğini, Washington elçiliğinden Philadelphia'daki Curtis müzik okulunun sorulduğunu bildirdi. Cevap gelince karar verilecek." + PR +
       "Bu çocuk için ne yapılacak?",
       [("Dışarıda devlet bursu.", itibar(1) + borc(1), 7), ("Yurtta hoca tutulsun.", "", 5), ("Bir çocuğa özel iş olmaz; herkese açık bir kural konsun.", kurum(1), 5)],
       "Dönem 7, cilt 21, 29. birleşim, 28 Ocak 1946, s. 2-3. 1948'de Meclis, İdil Biret ile Suna Kan'ın yurt dışında okutulması için özel bir kanun çıkardı.", False)

# T45-06
meclis(2786, "Üzümün Kârı Kime?", "1946.2.6", "1946.4.10", CHP,
       zabit(7, 22, 33, "6 Şubat 1946") + PR +
       "Hikmet Bayur (Manisa): İngiltere'ye satılan 48 bin ton çekirdeksiz üzümün hesabını verdi." + S +
       "Köylünün masrafı: kiloda 30 kuruş. Eline geçen: 29 kuruş." + S +
       "Anlaşma masasında ihracatçı vardı, üretici yoktu. Kooperatif birliğinin müdürü seçilmiş değil, bakanlık memuruydu." + S +
       "Satışın yalnız 25 bin tonu açıklandı; köylü malının elinde kalacağını sanıp ucuza verdi." + S +
       "İhraç masrafı en hazırlıksız firmaya göre, yüksek hesaplandı." + PR +
       "Gelecek yılın anlaşması nasıl yapılacak?",
       [("Masada üretici de otursun.", gecim(-1) + pp(-5), 6), ("İhracatçıya dokunma, döviz gelsin.", gecim(1) + pp(5), 5), ("Satış miktarı açıklansın, fiyatı köylü de bilsin.", kurum(1), 7)],
       "Dönem 7, cilt 22, 33. birleşim, 6 Şubat 1946, s. 3-5.", False)

# T46-04 (alıntı görüntüden doğrulandı)
meclis(2787, "Sondaj Makineleri", "1946.11.20", "1947.2.1", DPM,
       zabit(8, 2, 6, "20 Kasım 1946") + " Soru." + PR +
       "Reşat Aydınlı (Denizli, Demokrat Parti): Maden Tetkik ve Arama'nın sondaj makinelerini sordu. İddiası: on makine gereksiz alınmış; yenisi 26 bin dolar olan hurda bir makine 75 bin dolara gelmiş. Bir sondajın yerinin de şu sözle seçildiğini ileri sürdü: “Benim ayağım uğurludur, bir sondaj yapın.”" + S +
       "Başkan: sorunun soru olmaktan çıktığını söyledi, konuşmacıyı kesmedi." + S +
       "Tahsin Bekir Balta (Ekonomi Bakanı): tahkikatta çıkar izine rastlanmadığını bildirdi; muhalefeti gensoru vermeye çağırdı." + PR +
       "Bunlar kürsüde söylenmiş iddialardır. Hükümet ne yapacak?",
       [("Makine alımı için tahkikat açılsın, sonucu Meclis'e gelsin.", kurum(2) + pp(-10), 6), ("Bakan müdürünün arkasında dursun.", kurum(-1) + pp(5), 5), ("Sondaj yerleri jeolog raporuna bağlansın.", kurum(1), 7)],
       "Dönem 8, cilt 2, 6. birleşim, 20 Kasım 1946, s. 3-14.")

# T46-02
meclis(2788, "Golcünün Mazbatası", "1946.12.6", "1947.2.10", DPM,
       zabit(8, 3, 13, "6 Aralık 1946") + " Seçim mazbatası." + PR +
       "Zeki Rıza Sporel, Fenerbahçe'nin ve millî takımın golcüsü, Demokrat Parti listesinden İstanbul mebusu seçildi. İhbar: 1922'de baytar subayken Anadolu'ya çağrılmış, gitmemiş, ordudan çıkarılmış." + S +
       "Refik Koraltan: Sporel'in o yıllarda İstanbul'daki gizli bir grup için haber taşıdığını bildiren bir mektup okudu." + S +
       "Suphi Batur: Sporel'in yazılı savunmasını okudu; kız kardeşinin hastalığı gerekçe gösteriliyordu. Halk Partisi sıralarından itiraz edildi." + PR +
       "Gerçekte mazbata reddedildi, mebusluk düştü. Çoğunluk senin partinde. Grup nasıl oy verecek?",
       [("Mazbata onaylansın.", kurum(1) + pp(-5), 5), ("Reddedilsin.", pp(5) + kurum(-1), 6), ("Grup serbest bırakılsın.", kurum(1), 6)],
       "Dönem 8, cilt 3, 13. birleşim, 6 Aralık 1946, s. 3-25.", False)

# T46-05 (alıntı görüntüden doğrulandı)
meclis(2789, "Dişlerini Evde Bırakan Mebus", "1946.12.18", "1947.2.15", DPM,
       zabit(8, 3, 18, "18 Aralık 1946") + " Bütçe görüşmeleri." + PR +
       "Adnan Menderes'in bütçe eleştirisi ve ona verilen cevapta geçen “psikopat” sözü üzerine salon gerildi." + S +
       "Dr. Saim Ali Dilemre (Rize): söz aldı. Konuşmaya niyeti olmadığını şöyle anlattı: “Hatta konuşmayacağım diye dişlerimi de evde bıraktım.” (Gülüşmeler.) Hekim olarak “psikopat” ile “psikoz” arasındaki farkı açıkladı. Cebinden Amerika'dan gelmiş bir mektup çıkarıp oradaki hindi fiyatını, ardından Bern'den bildirilen tereyağı fiyatını okudu. (Gülüşmeler.)" + S +
       "Oturum sakinleşti, bütçeye dönüldü.",
       [("Zabta geçti.", "", 10)],
       "Dönem 8, cilt 3, 18. birleşim, 18 Aralık 1946, s. 35-37.")

# T46-07 (alıntı görüntüden doğrulandı)
meclis(2790, "Ameliyat Kamyonu", "1946.12.19", "1947.2.20", CHP,
       zabit(8, 3, 19, "19 Aralık 1946") + " Millî Savunma bütçesi." + PR +
       "Dr. Saim Ali Dilemre (Rize): Elbasan'da seyyar hastane başhekimiyken esir düştüğünü anlattı." + S +
       "Rasih Kaplan (yerinden): “Kaçamadın mı?”" + S +
       "Dilemre: “Kaçamadık, yakaladılar. Esir olmamak için kaçmalıdır doğrusu, memlekete adam lâzımdır.” (Gülüşmeler.)" + S +
       "Devamla: cephe gerisinde ölenin öndekinden iki üç kat fazla olduğunu, yaranın ilk altı saatte temizlenmesi gerektiğini söyledi. Orduya ameliyat kamyonu alınmasını istedi." + PR +
       "İstek bütçeye girecek mi?",
       [("Ameliyat kamyonları alınsın.", subay(-1) + borc(1), 7), ("Gelecek yılın bütçesine.", "", 5)],
       "Dönem 8, cilt 3, 19. birleşim, 19 Aralık 1946, s. 41.")

# T46-08 (alıntı görüntüden doğrulandı)
meclis(2791, "Gâvur Gölü", "1946.12.27", "1947.3.1", CHP,
       zabit(8, 3, 25, "27 Aralık 1946") + " Bütçe görüşmeleri." + PR +
       "Abdullah Yaycıoğlu (Maraş): Gâvur Gölü bataklığını anlattı. Sıtmanın ağırlığını şöyle tarif etti: “Sivrisinekleri kemiklidir.” (Gülüşmeler.)" + S +
       "Verdiği hesap: bataklık 70-80 bin dönüm. Kurutma bedeli 700 bin lira. Çıkacak toprağın değeri 2 milyon lira. Alıcısı hazır." + PR +
       "Bataklık kurutulacak mı, çıkan toprak kime gidecek?",
       [("Kurut, topraksıza dağıt.", borc(1) + gecim(-2), 6), ("Kurut, sat, bedelini geri al.", gecim(-1) + pp(5), 6), ("Ödenek yok.", "", 3)],
       "Dönem 8, cilt 3, 25. birleşim, 27 Aralık 1946, s. 16.")

# T45-11
meclis(2792, "Bütçeye Bakmak İçin Kaç Gün?", "1945.12.3", "1946.1.25", CHP,
       zabit(7, 20, 8, "3 Aralık 1945") + " Anayasa Komisyonu raporu." + PR +
       "Teklif: bütçe dağıtıldıktan sonra mebusların önerge verme süresi yedi günden üç güne insin." + S +
       "Komisyon: teklifi reddetti. Gerekçe: süre, Meclis'in denetim hakkıdır." + PR +
       "Rapor genel kurula geliyor. Hükümetin görüşü sorulacak. Süre ne olsun?",
       [("Yedi gün kalsın.", kurum(1), 7), ("Üç güne insin. Bütçe çabuk çıksın.", kurum(-1) + pp(10), 4)],
       "Dönem 7, cilt 20, 8. birleşim, 3 Aralık 1945, s. 5-6.", False)


# ---- İkinci parti: 1947-48 (bulgular T47, T48, T49-01; T45-02). Kimlikler 6600-6799.
# Başbakan ve bakan adları yazılmadı: oyunda o koltukta başkası oturuyor olabilir. Soran mebus Demokrat Partiliyse koşul DPM.
# 6609 (üç hoca) t45.21'in, 6611 (Özalp) t45.119'un Meclis perdesidir; o olaylarda kürsüler korunduysa ya da dosya açıldıysa gelmez.
meclis(6600, "Kadırga ve Röntgen", "1945.12.24", "1946.3.1", CHP,
       zabit(7, 20, 17, "24 Aralık 1945") + " Millî Eğitim bütçesi." + PR +
       "Dr. Saim Ali Dilemre (Rize): veremden söz ederken konuyu değiştirdi. Kasımpaşa'da kimsenin görmediği padişah kadırgasını anlattı; İspanyolların benzerini yapıp billur mahfazaya koyduğunu, bizde aslının durduğunu söyledi. İstanbul Valisi'nden Sultanahmet parkında yer istedi. Giriş ücretini de hesapladı: “Her gelenden beş kuruş alsanız şu kadar eder.” (Gülüşmeler, alkışlar.)" + S +
       "Aynı konuşmada: okullarda röntgenle verem taraması yapılmasını önerdi." + PR +
       "İki istekten hangisi karşılanacak?",
       [("Okullarda röntgen taraması.", gecim(-1) + borc(1), 7), ("Kadırga için bir mahfaza.", itibar(1), 5), ("İkisi de gelecek yılın bütçesine.", "", 4)],
       "Dönem 7, cilt 20, 17. birleşim, 24 Aralık 1945, s. 38-39.")

meclis(6601, "Direksiyondan Meclis'e", "1947.2.3", "1947.4.10", DPM,
       zabit(8, 4, 39, "3 Şubat 1947") + " Seçim mazbatası." + PR +
       "Senihi Yürüten (İstanbul, Demokrat Parti), şoförler cemiyetinden: altı aydır bekletilen mazbatasını kendisi savundu. Birinci Dünya Harbi'nde Erzurum'a ilk otomobili götürdüğünü, İstiklâl Harbi'nde İnebolu otomobil kolunu yürüttüğünü anlattı; madalyalarını gösterdi. “Alnı açık, kafası yaralı, kıçı yaralı göksü yaralı temiz ve hiçbir af kanunundan istifadeye tenezzül etmiyen bir arkadaşınızım.”" + S +
       "General Vehbi Kocagüney (Halk Partisi): kendisini bağrına bastığını söyledi." + S +
       "Yürüten: “Artık inşallah şu Parti, bu Parti kalkar da çok samimî oluruz.” (İki taraftan bravo sesleri, sürekli alkışlar.) Mazbata kabul edildi.",
       [("Zabta geçti.", "", 10)],
       "Dönem 8, cilt 4, 39. birleşim, 3 Şubat 1947, s. 12-15. Anlatılan hizmetler mebusun kendi sözüdür.")

meclis(6602, "Kamyon Plakalı Binek", "1947.11.19", "1948.2.1", DPM,
       zabit(8, 7, 8, "19 Kasım 1947") + " Soru." + PR +
       "Senihi Yürüten (İstanbul): kamyonla aylarca yurdu dolaştığını, garajlara bakıp yüzlerce fotoğraf çektiğini anlattı. İddiası: bazı daireler binek otomobile kamyon plakası takıyor." + S +
       "Başbakan: kanun dışı makam otomobili alınmadığını söyledi; harpte kamyon bulunamayınca bazı dairelerin binek aldığını kabul etti. Yanlış plakaların geri alınması için emir verildi." + S +
       "26 Aralık, bütçe: Yürüten taşıt giderini 17 milyon lira diye toplayınca sıralardan “martaval” sesi geldi. Cevabı: “Kanunda «martaval» kelimesi fenadır diye bir şey varsa söylemiyeyim.”" + PR +
       "Dairelerin otomobilleri ne olacak?",
       [("Fazla araçlar satılsın.", kurum(1) + pp(-5), 7), ("Plakalar düzeltilsin, kimse yanmasın.", "", 6), ("Masraf müdürlerden üç kat geri alınsın.", kurum(1) + pp(-10), 3)],
       "Dönem 8, cilt 7, 8. birleşim, 19 Kasım 1947, s. 3-8; cilt 8, 23. birleşim, 26 Aralık 1947.")

meclis(6603, "Dokunulmazlık Kime Kadar?", "1948.2.13", "1948.4.15", DPM,
       zabit(8, 10, 42, "13 Şubat 1948") + " Karma Komisyon raporu." + PR +
       "İstek: bir açık hava nutkunda Meclis'e hakaret ettiği gerekçesiyle General Sadık Aldoğan'ın (Afyon) dokunulmazlığı kaldırılsın. Dayanak: altı imzalı bir zabıt; imzacılardan biri okumadan imzaladığını söylüyor." + S +
       "Ahmet Tahtakılıç (Kütahya): böyle bir zabıtla her muhalifin mahkemeye gönderilebileceğini söyledi." + S +
       "Emin Sazak (Eskişehir): “İçinde velisi de bulunacak, delisi de.” (Gülüşmeler, alkışlar.)" + S +
       "Halk Partisi sıralarından da erteleme isteyenler çıktı." + PR +
       "Gerçekte 149 oyla dönem sonuna bırakıldı; 106 ret, 2 çekimser. Senin grubun nasıl oy verecek?",
       [("Dönem sonuna bırakılsın.", kurum(1), 7), ("Kaldırılsın, mahkeme karar versin.", kurum(-1) + pp(5), 4), ("Kürsü dışındaki siyasi söz de korunsun.", kurum(2) + pp(-10), 4)],
       "Dönem 8, cilt 10, 42. birleşim, 13 Şubat 1948, s. 17-37.")

meclis(6604, "İlk Meclis'in Asılanları", "1948.2.20", "1948.4.25", CHP,
       zabit(8, 10, 45, "20 Şubat 1948") + " Birinci Meclis üyelerine aylık bağlanması." + PR +
       "Mesele: sonradan siyasi suçtan asılmış mebusların aileleri de aylık alacak mı? Maliye Komisyonu onları dışarıda bırakmıştı; Bütçe Komisyonu bu kaydı sildi." + S +
       "Vasfi Gerger (Urfa): “vatani hizmet” ile idamın bağdaşmadığını söyledi. (“Ret” sesleri.)" + S +
       "Muammer Eriş (Ankara), komisyon adına: “Suç işlemiş bir adamın suçu çocuklarına intikal etmediği için, biz ana prensip üzerinden yürüdük.” (Bravo sesleri.)" + S +
       "Fahri Karakaya (Elâzığ): yaşlanmış ve muhtaç mebus kızlarının adlarını kürsüde söylemeyi doğru bulmadığını bildirdi." + PR +
       "Hükümet hangi görüşün arkasında duracak?",
       [("Ayrım yapılmasın, ailelere verilsin.", kurum(1), 7), ("Asılanların ailesi dışarıda kalsın.", pp(5), 3), ("Aylıkla kalınmasın, itibarları da geri verilsin.", kurum(2) + pp(-10), 4)],
       "Dönem 8, cilt 10, 45. birleşim, 20 Şubat 1948, s. 40-47.")

meclis(6605, "Cebindeki Verem Koğuşu", "1948.4.16", "1948.6.20", CHP,
       zabit(8, 11, 48, "16 Nisan 1948") + " Soru." + PR +
       "Sağlık Bakanı: Ordu ilinde 230 veremli bulunduğunu bildirmişti." + S +
       "Yusuf Ziya Ortaç (Ordu): valinin ve kaymakamların mektuplarını okudu. Vali, 223 rakamının gerçeğe yakın olmadığını, hastanede röntgen bulunmadığını yazıyor. Bir ilçe yüz on bir kayıtlıya karşı binden çok hasta tahmin ediyor." + S +
       "Ortaç: “Ceplerim bir verem koğuşu gibi iniltilerle dolu.” Bakanlığın cevabı için: “Rakamın şakaya tahammülü yoktur.”" + PR +
       "Bu mektuplara ne cevap verilecek?",
       [("Röntgenli tarama başlasın; gerçek sayı göze alınsın.", gecim(-1) + borc(1) + pp(-5), 7), ("Yeni hastaneye para verilsin.", borc(1), 5), ("Dernekler uğraşsın.", "", 3)],
       "Dönem 8, cilt 11, 48. birleşim, 16 Nisan 1948, s. 14-16.")

meclis(6606, "Yüzde Onluk Aracı", "1948.4.21", "1948.6.25", CHP,
       zabit(8, 11, 50, "21 Nisan 1948") + " Soruşturma önergeleri." + PR +
       "Konu: Amerika'dan savaş artığı gemi almaya giden iki heyet birbirini şikâyet etti." + S +
       "İleri sürülen: Maken adlı bir Amerikalı kendini Türk heyetinin adamı diye tanıtıyor, tersanelerden yüzde on istiyor. Washington'daki elçilik, bu kişinin hiçbir sıfatı bulunmadığını Amerikan Dışişleri'ne bildirdi." + S +
       "Söz alanlar: Ali Rıza İncealemdaroğlu (Zonguldak), Kemal Özçoban (Afyon), Ulaştırma Bakanı. (Gülüşmeler.)" + PR +
       "Gerçekte soruşturma önergesi reddedildi. Hükümet ne isteyecek?",
       [("Soruşturma açılsın.", kurum(2) + pp(-10), 5), ("Alım bitsin, hesap sonra sorulsun.", kurum(-1), 6), ("Heyet geri çağrılsın, baştan başlansın.", kurum(1) + borc(1), 4)],
       "Dönem 8, cilt 11, 50. birleşim, 21 Nisan 1948, s. 7-35.", False)

meclis(6607, "Van'ın Kavurması", "1948.6.23", "1948.8.25", DPM,
       zabit(8, 12, 75, "23 Haziran 1948") + " Meclis soruşturması önergesi." + PR +
       "Reşad Aydınlı (Denizli): 1942'de Van'daki askere bozuk kavurma yedirildiğini, 31 erin öldüğünü, rapor yazan doktorun sürüldüğünü ileri sürdü." + S +
       "Millî Savunma Bakanlığı: kavurma davasının mahkemede olduğunu kabul etti; ölüm için elinde haber ya da iddia bulunmadığını bildirdi." + S +
       "Eski Millî Savunma bakanları sırayla kürsüye çıkıp kendilerini savundu. Başkan: orduyu karıştırmayın. (“Yalan” sesleri, uzun gürültü.)" + PR +
       "Gerçekte önerge reddedildi. Ölüm sayısı ispatlanmamış bir iddiadır. Hükümet ne yapacak?",
       [("Meclis soruşturması açılsın.", kurum(2) + subay(1) + pp(-10), 4), ("Mahkeme baksın, kürsü sussun.", "", 7), ("Ordu ikmali müteahhitten alınsın.", subay(-1) + borc(1), 5)],
       "Dönem 8, cilt 12, 75. birleşim, 23 Haziran 1948, s. 5-33.", False)

meclis(6608, "Pusula Yakılsın mı?", "1948.7.5", "1948.9.5", CHP,
       zabit(8, 12, 82, "5 Temmuz 1948") + " Seçim Kanunu, maddeler." + PR +
       "Dr. Adnan Adıvar (İstanbul): “kapalı yer” yerine “hücre” yazılmasını istedi; cami de kilise de kapalı yerdir, dedi. Sayılan pusulaların hemen yakılmasına karşı çıktı; İngiltere'de bir yıl saklandığını anlattı." + S +
       "Ayrıca tartışıldı: tutanak kurşun kalemle yazılırsa rakam sonradan değiştirilebilir." + S +
       "Söz alanlar arasında: Hasan Dinçer (Afyon), Emin Halim Ergun (Ankara)." + PR +
       "Gerçekte pusulaların saklanması reddedildi; rakamın yazıyla da yazılması kabul edildi. Senin grubun ne diyecek?",
       [("Pusulalar saklansın.", kurum(2) + pp(-10), 6), ("Sayılınca yakılsın.", kurum(-1) + pp(5), 5), ("Partiler sandık kurulunda otursun.", kurum(1) + pp(-5), 5)],
       "Dönem 8, cilt 12, 82. birleşim, 5 Temmuz 1948, s. 4-33.", False)

meclis(6609, "Üç Hocanın Kürsüsü", "1948.7.6", "1948.9.1", CHP + _nb("t45_kursu_korundu") + "NOT = { has_government = communism }\n",
       zabit(8, 12, 83, "6 Temmuz 1948") + " Bütçe, kadro cetvelleri." + PR +
       "Durum: Üniversitelerarası Kurul üç hocanın ihracını bozmuştu. Bütçe Komisyonu bu kez kadrolarını kanunla (L) cetveline alıyor. Dr. Adnan Adıvar bir gün önce, Meclis'in isim vererek kürsü kaldıramayacağını söylemişti." + S +
       "General Sadık Aldoğan (Afyon): karşı çıktı. Komünistliği hıyanet saydığını da ekledi. “Ne korkuyorsunuz fikirden?”" + S +
       "Emin Soysal (Maraş): propagandanın ustalıklı olduğunu söyledi." + S +
       "Behçet Kemal Çağlar (Erzincan), Aldoğan'a: “Biz sizin her nevi köpürmenize, taşmanıza razıyız; aman bir daha böyle soğuk kanlı olmayınız!”" + PR +
       "Gerçekte maddeler kabul edildi. Kadrolar ne olacak?",
       [("Kadrolar kalksın.", kurum(-2) + pp(5), 5), ("Kurulun kararına uyulsun.", kurum(2) + pp(-10), 5), ("Para kesilsin, karar üniversiteye bırakılsın.", kurum(-1), 4)],
       "Dönem 8, cilt 12, 83. birleşim, 6 Temmuz 1948, s. 26-34.")

meclis(6610, "Şeker Zammı ve Kapalı Kapılar", "1948.11.15", "1949.1.15", DPM,
       zabit(8, 13, 6, "15 Kasım 1948") + " Gensoru." + PR +
       "Konu: şekere zam gizlice kararlaştırıldı, şifreyle yazıldı, radyodan duyuruldu. Demokrat Parti gensoru istedi; kabul edildi." + S +
       "Görüşmeden önce: Halk Partisi Grubu kapalı toplandı, hükümete güven kararı aldı ve sonucu gazetelere verdi. 195 kabul, 34 ret, 2 çekimser." + S +
       "Fuad Köprülü ve Demokrat Parti Grubu: sonucu belli bir görüşmeye katılmayacaklarını bildirip oturumdan çekildi." + S +
       "Dr. Aziz Uras (Mardin): grupta karşı çıkan 34 kişiden neden hiçbirinin kürsüye gelmediğini sordu." + PR +
       "Grup kararı usulü ne olacak?",
       [("Grup karar alsın, herkes uysun.", pp(10) + kurum(-1), 6), ("Mebuslar kürsüde serbest konuşsun.", kurum(2) + pp(-10), 5), ("Zam geri alınsın.", gecim(-1) + borc(1), 4)],
       "Dönem 8, cilt 13, 6. birleşim, 15 Kasım 1948, s. 13-54.", False)

meclis(6611, "Beş Buçuk Yıl Bekleyen Dilekçe", "1948.12.3", "1949.2.10", CHP + _nb("t45_ozalp_acildi"),
       zabit(8, 14, 14, "3 Aralık 1948") + " Soru. Oturum yirmi beş dakika sürdü." + PR +
       "Konu: Van cezaevindeki bir mahkûm 1943'te Cumhurbaşkanlığına, Meclis'e ve iki bakanlığa dilekçe yazmıştı. Dilekçe Meclis komisyonunda beş buçuk yıl bekledi. İçişleri o tarihte, 32 kişinin iki ateş arasında öldüğünü bildirmişti." + S +
       "İsmail Hakkı Çevik (Eskişehir): köylülerin birkaç gün tutulduktan sonra bir derede makineli tüfekle öldürüldüğünü anlattı; yaşayan altı yedi tanık bulunduğunu söyledi." + S +
       "Millî Savunma Bakanı: 32 ölümü kabul etti. Askerî soruşturmanın dava açılması kararıyla sonuçlandığını bildirdi." + PR +
       "Dosya için hükümetin tutumu ne olacak?",
       [("Dava sonuna kadar gitsin.", kurum(2) + subay(1) + pp(-10), 6), ("Askerî makamlara bırakılsın.", kurum(-1), 5), ("Bekleyen bütün dilekçeler açılsın.", kurum(2) + pp(-15), 4)],
       "Dönem 8, cilt 14, 14. birleşim, 3 Aralık 1948, s. 3-5.", False)

meclis(6612, "Çavuşun Şişi", "1948.11.24", "1949.1.25", DPM,
       zabit(8, 13, 10, "24 Kasım 1948") + " Soru." + PR +
       "Konu: Çatalca'nın iki köyü tarla yüzünden çekişiyor. Bir jandarma gediklisinin bir köylüyü demir şişle yaraladığı ileri sürülüyor." + S +
       "Senihi Yürüten (İstanbul): köye eski elbiseyle gidip şişi aldığını, kürsüden bakana vermek istediğini anlattı. Vazgeçme sebebi: “Meclise silâhla girmek yasaktır. Giren her kim olursa olsun Başkanlıkça Meclis yapısından dışarıya çıkarılır kaydını görür görmez bundan vazgeçtim.” (Gülüşmeler; arka sıralardan “yalan” sesleri.)" + S +
       "İçişleri Bakanı: müfettiş gönderildiğini, çavuşun başka karakola alındığını, köylünün de mahkeme kararını beklemeden tarlaya girdiğini söyledi." + PR +
       "Bu iş nasıl kapanacak?",
       [("Çavuş mahkemeye verilsin.", kurum(1) + pp(-5), 6), ("Başka karakola gitmesi yeter.", "", 5), ("Köylerin sınırı da çözülsün: kadastro gitsin.", kurum(1) + borc(1), 6)],
       "Dönem 8, cilt 13, 10. birleşim, 24 Kasım 1948, s. 8-12.")

meclis(6613, "Üç Birleşim Dışarı", "1948.12.15", "1949.2.15", DPM,
       zabit(8, 14, 19, "15 Aralık 1948") + " Disiplin." + PR +
       "Konu: Kemal Özçoban (Afyon) kasımda iktidarın hileyle ayakta kaldığını söylemişti. Başkanlık, hükümete hakaretten Meclis'ten geçici çıkarma cezası istiyor." + S +
       "Özçoban, savunmasında: 1946 seçiminin arifesinde üç kardeşiyle hapse atıldığını anlattı; Afyon'da kendi kazandığı seçimi de meşru saymadığını söyledi. (“Azdır” sesleri.)" + S +
       "Bir mebus yerinden, bunu herkesin söylediğini belirtti; Başkan ona da ceza verebileceğini hatırlattı." + PR +
       "Bunlar mebusun kendi anlatımıdır. Gerçekte üç birleşim çıkarıldı. Senin grubun ne diyecek?",
       [("Ceza verilsin.", pp(5) + kurum(-1), 5), ("Kınama yeter.", "", 6), ("Anlattığı seçim şikâyeti soruşturulsun.", kurum(2) + pp(-10), 4)],
       "Dönem 8, cilt 14, 19. birleşim, 15 Aralık 1948, s. 3-5.", False)

meclis(6614, "Kürsüde Mal Beyanı", "1948.12.29", "1949.3.1", CHP,
       zabit(8, 14, 25, "29 Aralık 1948") + PR +
       "Rasih Kaplan (Antalya): iki gazete apartmanları ve portakal bahçeleri olduğunu yazmıştı. Kürsüden malını saydı: Akseki'de babadan kalma yarım ev, otuz dönüm toprak, Antalya'da boş bir arsa, dört Merkez Bankası hissesi." + S +
       "Emin Sazak (Eskişehir), çiftlik sahibi: “30 000 dönümle değişelim.” (Gülüşmeler.)" + S +
       "Hükümetin aynı gün verdiği bilgi: mal beyanı kanunundan 143 kişi çağrıldı, 66'sı mahkemeye gitti, 2'si mahkûm oldu." + PR +
       "Mal beyanı kimden istenecek?",
       [("Bütün mebuslar beyan versin.", kurum(2) + pp(-10), 5), ("Yalnız şikâyet edilen versin.", "", 7), ("Gazete dava edilsin.", kurum(-1), 3)],
       "Dönem 8, cilt 14, 25. birleşim, 29 Aralık 1948, s. 11-13.")

meclis(6615, "Din Dersi Ne Zaman?", "1949.1.3", "1949.3.5", CHP,
       zabit(8, 15, 26, "3 Ocak 1949") + " Soru." + PR +
       "İbrahim Arvas (Van, Halk Partisi): parti kurultayı ve komisyon din dersine karar vereli on ay olduğunu, derslerin başlamadığını söyledi. İmam hatip kurslarını ve ilahiyat fakültesini sordu. Kendi partisinin Millî Eğitim Bakanı'na yüklendi; Başbakan'dan başka bir bakan istedi. (Sağdan bravo sesleri, gülüşmeler.)" + PR +
       "Derslerin takvimi ne olacak?",
       [("Dersler şubatta başlasın.", pp(10) + kurum(-1), 6), ("Önce kitap ve öğretmen hazır olsun.", "", 6), ("Okulda değil, kursta olsun.", kurum(1) + pp(-5), 4)],
       "Dönem 8, cilt 15, 26. birleşim, 3 Ocak 1949, s. 8-12.", False)


# ---- Üçüncü parti: Ocak-Nisan 1949 (T49-02..22) ve T47-11. Söyleyeni bulguda belli olmayan alıntı "Kürsüden" diye verildi.
# T49-16: konuşmanın Yahudilik karşıtı cümleleri alınmadı. T49-18, T49-19: suçlanan özel kişilerin adı yok.
ENVERSIZ = "NOT = { has_country_flag = t45_yol_enver }\n"
meclis(6616, "İskelesi Olmayan Liman", "1947.9.3", "1947.11.5", CHP,
       zabit(8, 6, 80, "3 Eylül 1947") + " Soru." + PR +
       "Ali Rıza Kırsever (Çanakkale): gümrük iskelesinin beş yıldır kullanılmadığını söyledi. Anlattığı: vapur gece gelirse ışık yok, eşya karışıp kayboluyor; fırtınada yolcu inemiyor, İzmir'e kadar gidiyor." + S +
       "Halkın isteği: boş duran askerî iskele açılsın." + PR +
       "Çanakkale'ye ne cevap verilecek?",
       [("Askerî iskele halka açılsın.", bayrak("t45_mc_iskele") + subay(-1), 6), ("Yeni iskele için söz verilsin.", pp(5), 6), ("Bütçede yeri yok, densin.", "", 3)],
       "Dönem 8, cilt 6, 80. birleşim, 3 Eylül 1947, s. 19.", False)

meclis(6617, "Söz Cezalı, Tokat Cezasız", "1949.1.5", "1949.3.1", DPM,
       zabit(8, 15, 27, "5 Ocak 1949") + " Geçen tutanak hakkında." + PR +
       "Olay, 29 Aralık 1948: geçici bütçe görüşülüyordu. Ahmet Tahtakılıç (Kütahya): “Şimdi anlıyorum ki, ekseriyetin alkışlarla dinlediği nutuk, mahza: Ey Türk memurları, size hitap ediyorum: Sizin sırtınızdan kendi politikalarına merhamet dilenmek içindir.” Başkanlık bunu hakaret saydı, ara verdi." + S +
       "Arada: Şeref Uluğ (Diyarbakır), “sahtekârlar” dendiğini duyduğunu ileri sürerek Tahtakılıç'a tokat attı; o da karşılık verdi. (Şahin Lâçin: öyle söz söylemedi.)" + S +
       "Sonuç: Tahtakılıç üç birleşim çıkarıldı. Tokadı atan için ceza istenmedi. Başkan kararın kesinleştiğini bildirdi." + PR +
       "Senin grubun bu işi nasıl kapatacak?",
       [("Karar kesin; yalnız söz cezalandırılır.", pp(5) + kurum(-1), 5), ("Tokadı atan da çıkarılsın.", kurum(2) + pp(-10), 5), ("İkisi barışsın, zabıttan silinsin.", "", 5)],
       "Dönem 8, cilt 15, 27. birleşim, 5 Ocak 1949, s. 3-5; 29. birleşim, s. 3-4.")

meclis(6618, "İmzasız Mektuplar", "1949.1.14", "1949.3.15", CHP,
       zabit(8, 15, 32, "14 Ocak 1949") + " Özel af." + PR +
       "Dosya: eski İktisat Vekili Sırrı Bellioğlu 1940'ta komutanlara ve ileri gelenlere, hükümeti devirmeye çağıran imzasız mektuplar yollamış; dokuz yıl dört ay almıştı. Yaşı yetmiş iki. Yedi ayı kaldı." + S +
       "Komisyon: affını istedi; General Ali İhsan Sabis'in affedildiğini hatırlattı." + S +
       "Muzaffer Akalın (Kastamonu): 1940'ta İstanbul Emniyet Müdürü'ydü. Bellioğlu'nu posta kutusunun başında nasıl yakaladıklarını kürsüden anlattı. Kürsüden: “Bu suretle Bellioğlu'nun sırrı belli oldu.”" + S +
       "Dr. Saim Ali Dilemre: adli tıp raporu olup olmadığını sordu. Cevap verilmedi. (“Ret” sesleri, bravo.)" + PR +
       "Gerçekte af reddedildi. Senin grubun ne diyecek?",
       [("Kalan yedi ay bağışlansın.", kurum(1) + pp(-5), 6), ("Cezasını bitirsin.", "", 6), ("Bütün siyasi mahkûmların dosyası açılsın.", kurum(2) + pp(-15), 3)],
       "Dönem 8, cilt 15, 32. birleşim, 14 Ocak 1949, s. 21-26.")

meclis(6619, "Tokadı Yiyen Benim", "1949.2.18", "1949.4.20", CHP,
       zabit(8, 16, 47, "18 Şubat 1949") + " Genel af teklifleri." + PR +
       "Konu: Cumhuriyet'in yirmi beşinci yılı için üç ayrı af teklifi." + S +
       "Savunanlar: dört lira açık için beş yıl alan bir veznedarı, veremli oğlu için 150 lira alıp sekiz buçuk yıl yattığı söylenen bir tahsildarı anlattı. Komisyon sözcüsü ikinci cezaya inanmadı; evrakta tahrif de bulunması gerektiğini söyledi." + S +
       "Necati Erdem (Muğla): şeriat hükümlerini örnek gösterenlere çıkıştı." + S +
       "Ekrem Oran (İzmir), eski sulh hâkimi: tokat yemiş bir köylü kadının af haberine verdiği cevabı aktardı: “Yahu, tokadı yiyen benim, Büyük Millet Meclisine ne oluyor” (Gülüşmeler.)" + PR +
       "Gerçekte komisyon oy birliğiyle, Meclis de çoğunlukla reddetti. Hükümet ne isteyecek?",
       [("Genel af.", pp(10) + kurum(-2), 4), ("Yalnız Millî Korunma mahkûmları.", pp(5) + kurum(-1), 6), ("Af yok; dosyalar tek tek incelensin.", kurum(1), 6)],
       "Dönem 8, cilt 16, 47. birleşim, 18 Şubat 1949, s. 9-24.")

meclis(6620, "Orgenerallere Garanti İş", "1949.2.24", "1949.4.25", DPM,
       zabit(8, 16, 51, "24 Şubat 1949") + " Millî Savunma bütçesi." + PR +
       "General Sadık Aldoğan (Afyon): elli yaşından yukarı general kalmamasını, terfide önce ehliyete bakılmasını istedi. Hatırlattıkları: orgeneraller Askerî Şûra kararıyla sağlık muayenesinden muaf; erin günlük iaşesi 92 kuruş. “Orgeneraller oturunuz yerinde; 65 yaşına kadar garanti iş.” (Gülüşmeler. “İnönü de öyle” sesleri.)" + S +
       "Salondaki paşalar yerlerinden laf attı." + S +
       "Oturumun sonunda: Aldoğan, eski komutanı Orgeneral İzzettin Çalışlar'ın gönlünü aldı." + PR +
       "Yaş haddi ne olacak?",
       [("Yaş haddi insin.", subay(-2) + kurum(1), 4), ("Yalnız muayene herkese şart olsun.", subay(-1) + kurum(1), 6), ("Şûra'nın kararına dokunulmasın.", subay(1), 6)],
       "Dönem 8, cilt 16, 51. birleşim, 24 Şubat 1949, s. 9-11.")

meclis(6621, "Halkevine Değil, Partiye", "1949.2.25", "1949.4.25", CHP + _nb("t45_halkevi_vakif") + _nb("t45_halkevi_kasabanin"),
       zabit(8, 16, 52, "25 Şubat 1949") + " Bütçe." + PR +
       "Kalem: halkevlerine 1.950.000 lira. Halkevinin tüzel kişiliği yok; para Cumhuriyet Halk Partisi'ne ödeniyor." + S +
       "Hazım Bozca (Afyon): “Buradaki halkevi yerine Cumhuriyet Halk Partisine yardım diyelim ve bu suretle hakikati ifade etmiş olalım.”" + S +
       "Hamdullah Suphi Tanrıöver (İstanbul, Halk Partisi): bu evlerin, bir gün iktidardan düşecek bir partinin talihine bağlanamayacağını söyledi. “Tarihi uzayıp giden bir müessese var, Türk Milleti; halkevleri onun parasiyle yapılmıştır. Onları Türk Milletine iade ediniz.” (Sağdan sürekli alkışlar.)" + S +
       "Sahir Kurutluoğlu: kurultayın parti bağını koruma kararını anlattı." + PR +
       "Gerçekte ödenek olduğu gibi kaldı. Halkevleri kimin olacak?",
       [("Millete bırakılsın; vakıf kurulsun.", kurum(2) + pp(-15), 5), ("Partide kalsın.", pp(5) + kurum(-1), 6), ("Millî Eğitim'e devredilsin.", kurum(1) + pp(-5), 4)],
       "Dönem 8, cilt 16, 52. birleşim, 25 Şubat 1949, s. 5-18.")

meclis(6622, "Meclis'in Dişçisi", "1949.2.27", "1949.4.20", CHP,
       zabit(8, 16, 54, "27 Şubat 1949") + " Bütçe, son gece." + PR +
       "Mesele: Bütçe Komisyonu Meclis binasındaki diş hekimini kadrodan çıkardı. Genel Kurul kalsın dedi. Komisyon kararında direndi." + S +
       "Hıfzı Oğuz Bekata (Ankara): Meclis'in kararını bir komisyonun bozamayacağını söyledi." + S +
       "Başkan: “Bütçe Komisyonunun raporunu kabul buyurursanız dişçi kalmıyacaktır. Rapor ret olunursa dişçi kalacaktır. Anlaşıldı mı?” (Gülüşmeler, “anlaşıldı” sesleri.)" + S +
       "Oylama: el kaldırıldı, sayılamadı. Ayağa kalkıldı, yine sayılamadı. Kutular dolaştırıldı." + PR +
       "Gerçekte 142 kabul, 93 ret: dişçi gitti. Senin grubun nasıl oy verecek?",
       [("Dişçi kalsın.", "", 6), ("Dişçi gitsin.", borc(-1), 5), ("Mesele dişçi değil: tüzük düzeltilsin.", kurum(1) + pp(-5), 5)],
       "Dönem 8, cilt 16, 54. birleşim, 27 Şubat 1949, s. 160-161.")

meclis(6623, "Bir Dernek Açıldı", "1949.3.18", "1949.5.10", CHP,
       zabit(8, 17, 57, "18 Mart 1949") + " Soru." + PR +
       "Konu: 1935'ten beri kapalı duran Mason Derneği, Cemiyetler Kanunu'na göre tüzüğünü verip yeniden açıldı." + S +
       "İçişleri Bakanı: derneklerin kurulmak için izin almadığını, yalnız uluslararası bağ için Bakanlar Kurulu kararı gerekebileceğini söyledi." + S +
       "Sinan Tekelioğlu (Seyhan): derneği kökü dışarıda bir tarikat saydı, kapatılmasını istedi; ona izin verilirse Mevlevi'nin de izin isteyeceğini söyledi. “Ben saçımı değirmende ağartmadım. Bu memleketin siyasetinde ağarttım.” (“Mason musun?” sesleri.)" + PR +
       "Kanun kime açık olacak?",
       [("Kanun herkese açık.", kurum(2) + pp(-5), 6), ("Açık kalsın, dış bağını kessin.", kurum(1), 5), ("Kapatılsın.", kurum(-2) + pp(5), 4)],
       "Dönem 8, cilt 17, 57. birleşim, 18 Mart 1949, s. 11-12. Konuşmanın Yahudilere yönelik cümleleri buraya alınmadı.")

meclis(6624, "Üç Seyis, Bir At", "1949.3.18", "1949.5.15", CHP + _nb("t45_barut_tasindi") + ENVERSIZ,
       zabit(8, 17, 57, "18 Mart 1949") + " Sütlüce soruları." + PR +
       "Hükümetin sayısı: 27 ölü. Kemal Zeytinoğlu (Eskişehir): 28 ölü, 21 kayıp. Bakan toplarken salondan düzeltildi: “29 eder.”" + S +
       "Ortaya çıkanlar: ruhsat madeni eşya içindi. Fabrika sahibi 1947'de harp imalatını bıraktığını bildirip sigorta primini yüzde 5'ten 1,5'a indirtmişti. 1940 tarihli denetim kanunu beş bakanlığa görev veriyor; hiçbiri yapmamış. 1945'te bir istihkâm subayı burada mühimmat yapılamaz diye rapor yazmış; rapor valilikte kalmış." + S +
       "Kürsüden: “ata bakmak için üç tane seyis tâyin etmişler, fakat neticede at bakımsızlıktan ölmüştür.”" + S +
       "Açık kalan: işçilerin son yevmiyesini kim ödeyecek?" + PR +
       "Hükümet ne yapacak?",
       [("Beş bakanlığın memurları yargılansın.", kurum(2) + pp(-15), 4), ("Tek teftiş kurulu kurulsun.", kurum(2) + borc(1), 6), ("İşçilerin alacağını Hazine ödesin.", gecim(-1) + borc(1), 6)],
       "Dönem 8, cilt 17, 57. birleşim, 18 Mart 1949, s. 12-21. Başbakan 23 Mart'ta ihmali kabul etti (59. birleşim, s. 14-18).")

meclis(6625, "Selanik'te Olmayan Otel", "1949.3.23", "1949.5.25", CHP,
       zabit(8, 17, 59, "23 Mart 1949") + " Soru." + PR +
       "Geçmiş: mübadeleyle gelenlere, geride bıraktıklarını bildirdikleri mal karşılığında Rumlardan kalan mallar verilmişti." + S +
       "Sinan Tekelioğlu (Seyhan): Selanik'te var olmayan bir otel ve han gösterilerek servet edinildiğini ileri sürdü; konsolosluğun böyle bir otel bulunmadığını yazdığını söyledi. Hazine dava açmış, mahkemeler beş yıllık süre geçti diye reddetmiş. Otuz yıllık süreyi savunan yorum teklifi Meclis'te iki kez düşmüş." + S +
       "Süresi dolunca Başkan sözü kesmek istedi; salon “devam” diye bağırdı." + PR +
       "Bunlar bir mebusun iddiasıdır; adı geçen kişi hakkında mahkeme hükmü yoktur. Hükümet ne yapacak?",
       [("Kanun yorumlansın, davalar açılsın.", kurum(2) + pp(-15), 4), ("Tapuya dokunulmasın.", pp(5) + kurum(-1), 6), ("Yalnız büyük mülkler incelensin.", kurum(1) + pp(-5), 5)],
       "Dönem 8, cilt 17, 59. birleşim, 23 Mart 1949, s. 4-9. Konuşmada, mallarından çıkarılan Rumlardan mal sahibi olarak söz edilmez.", False)

meclis(6626, "Vergiyi Kim Ödeyecek?", "1949.4.4", "1949.6.5", CHP,
       zabit(8, 18, 64, "4 Nisan 1949") + " Gelir Vergisi tasarısı." + PR +
       "Tasarı: kazancı beyana göre ölçüyor. Çiftçi dışarıda; gerekçe, çiftçinin hesap tutamaması." + S +
       "Emin Sazak (Eskişehir), kendisi büyük toprak sahibi: kanunun memur maaşını kurtarmak için yapıldığını söyledi. Varlık Vergisi'ni en kötü vergi diye andı; kasaya hiç değilse bir şey girdiğini ekledi. “Ama bundan, yemin edeyim, inşallah ben yalancı çıkayım, genç Maliye Vekilimiz haklı çıksın, Devletin kasasına bir metelik girmiyeceği, gibi bilâkis borçlu çıkacak ödeme kabiliyeti azalacaktır.” (“Kanaat meselesi” sesleri.)" + PR +
       "Tasarı hangi hâliyle geçecek?",
       [("Büyük çiftçi de ödesin.", borc(-1) + kurum(1) + pp(-15), 4), ("Olduğu gibi geçsin.", kurum(1), 7), ("Eski kazanç vergisi düzeltilsin, yenisi beklesin.", pp(5), 4)],
       "Dönem 8, cilt 18, 64. birleşim, 4 Nisan 1949, s. 27-28.")

meclis(6627, "Yüz Kızartıcı, Yüz Ağartıcı", "1949.4.7", "1949.6.10", DPM,
       zabit(8, 18, 66, "7 Nisan 1949") + " Gelir Vergisi, devam." + PR +
       "Ahmet Kemal Silivrili (İstanbul): yeni kanunun, daha önce çıkmış bazı kanunlar gibi “yüz kızartıcı” olmamasını istedi. Saydıklarının başında Varlık Vergisi vardı." + S +
       "Başkan: sözünü geri almasını istedi. Silivrili üç kez reddetti; heyecanlı olduğunu söyleyip savunmasını Ahmet Oğuz'a (Eskişehir) bıraktı." + S +
       "Oğuz: “Yüz ağartıcı olunca güzel de, yüz kızartıcı olunca fena mı?”" + S +
       "İbrahim Arvas (Van), yerinden: geri al, sen vekilisin. (Gürültüler.)" + PR +
       "Gerçekte Silivrili bir birleşim çıkarıldı. Senin grubun ne diyecek?",
       [("Geri almazsa çıkarılsın.", pp(5) + kurum(-1), 5), ("Söz onundur, zabıtta kalsın.", kurum(1), 6), ("Varlık Vergisi dosyası açılsın.", kurum(2) + pp(-15), 3)],
       "Dönem 8, cilt 18, 66. birleşim, 7 Nisan 1949, s. 20-22.")

meclis(6628, "Çıldır'da Kaç Aile?", "1949.2.2", "1949.4.5", CHP,
       zabit(8, 16, 40, "2 Şubat 1949") + " Soru." + PR +
       "Hüsamettin Tugaç (Kars): kurak yılın ardından Çıldır'da ekmeğe muhtaç aileleri sordu." + S +
       "Rakamlar: Ankara'nın elindeki sayı 400 aile. Valinin yazısındaki sayı 1.625. Kızılay eliyle 17.500 lira gönderildi. Vali beş bin ton tahıl istedi; Bakanlık gereken miktarı 150 ton buldu." + S +
       "Ekonomi ve Ticaret Bakanı: doğudaki makamların rakamda mübalağa ettiğini söyledi. Bakanlığın vilayete dört beş kez yazdığını, cevap alamadığını da bildirdi." + PR +
       "Hangi rakama göre tahıl gidecek?",
       [("Valinin rakamına göre.", gecim(-1) + borc(1), 6), ("Önce müfettiş saysın.", "", 5), ("Ankara'nın hesabı yeter.", gecim(1), 3)],
       "Dönem 8, cilt 16, 40. birleşim, 2 Şubat 1949, s. 5-6.", False)

meclis(6629, "Amerika'daki Dolarlar", "1949.2.22", "1949.4.25", DPM,
       zabit(8, 16, 49, "22 Şubat 1949") + " Maliye bütçesi." + PR +
       "Söylenti: gazetelere göre Türk zenginlerinin Amerikan bankalarında 150-170 milyon doları var." + S +
       "Reşad Aydınlı (Denizli): gizli bir rapordan bölümler okudu." + S +
       "Maliye Bakanı: uluslararası istatistikte Türkiye'nin payının 18 milyon göründüğünü, şahıslara ait 140 milyonu gösteren belge bulunmadığını söyledi. Elçilik, bankaların ad vermediğini bildirmiş." + S +
       "Bir cevap tehdit sayılınca Ahmet Oğuz (Eskişehir): demokraside soru sormanın bozgunculuk olmadığını savundu. Dr. Saim Ali Dilemre, belgenin tamamının okunmadığını hatırlattı. (Gülüşmeler.)" + PR +
       "Hükümet bu söylentiyle ne yapacak?",
       [("Adlar Amerika'dan istensin.", kurum(1) + bati(-1), 4), ("Parasını getirene ceza yok.", borc(-1) + kurum(-1), 6), ("Söylenti yalanlansın.", "", 5)],
       "Dönem 8, cilt 16, 49. birleşim, 22 Şubat 1949, s. 23-53.", False)

meclis(6630, "Van'a Üniversite", "1949.2.25", "1949.4.28", CHP + _nb("t45_rf_universite"),
       zabit(8, 16, 52, "25 Şubat 1949") + " Millî Eğitim bütçesi." + PR +
       "İbrahim Arvas (Van): Atatürk'ün Van'da bir üniversite istediğini hatırlattı. Van olmazsa Diyarbakır ya da Elazığ'da küçük bir çekirdek atılmasını istedi." + S +
       "Millî Eğitim Bakanı: bunun Atatürk'ün vasiyeti olduğunu kabul etti; bugün için mümkün görmediğini söyledi." + S +
       "Bakan Van üniversitesini anınca: (Gülüşmeler.)" + PR +
       "Doğuya ne verilecek?",
       [("Van'da tek fakülteyle başlansın.", borc(1) + kurum(1), 5), ("Önce liseler.", "", 6), ("Burs verilsin, çocuklar Ankara'da okusun.", "", 5)],
       "Dönem 8, cilt 16, 52. birleşim, 25 Şubat 1949, s. 58 ve 75.", False)

meclis(6631, "Yanan Dosyalar", "1949.4.1", "1949.6.1", CHP,
       zabit(8, 18, 63, "1 Nisan 1949") + " Soru." + PR +
       "Dr. Fahri Kurtuluş (Rize): 1925'te Ankara İstiklâl Mahkemesi'nde görülen komünistlik davasının dosyasını istedi." + S +
       "Adalet Bakanı'nın verdiği bilgi: dosya 1927'de Meclis'ten alınmış, geri verilmemiş. 1933'te İstanbul Adliyesi yangınında yanmış. Hükümetin Meclis'ten aldığı seksen küsur dosyadan kırk dokuzu dönmüş; otuz küsuru hâlâ dışarıda." + PR +
       "Kalan dosyalar ne olacak?",
       [("Otuz dosya geri toplansın.", kurum(1), 7), ("Hepsi araştırmacıya açılsın.", kurum(2) + pp(-10), 4), ("Kapalı kalsın.", "", 4)],
       "Dönem 8, cilt 18, 63. birleşim, 1 Nisan 1949, s. 3-5.", False)

meclis(6632, "Bekleyen Rapor", "1949.3.25", "1949.5.28", DPM,
       zabit(8, 17, 60, "25 Mart 1949") + " Soru." + PR +
       "Reşad Aydınlı (Denizli): Maden Tetkik Arama'nın jeoloğu 1947'de Muş'un bir köyünde barit bulmuş. Rapor enstitüde bir buçuk yıl beklemiş. Bu sırada başka biri aynı maden için ruhsat istemiş. Gazeteler suçu bir kadın memura yükledi." + S +
       "Ekonomi ve Ticaret Bakanı: ihmal bulunduğunu, rüşvet bulunmadığını söyledi. Kadın memurların yalnız kadın oldukları için teşhir edildiğini ekledi. Raporun arkasında bir petrol çekişmesi olabileceğinden kuşkulandığını da söyledi. (Gülüşmeler.)" + PR +
       "Dosya nasıl kapanacak?",
       [("Ruhsat dursun, rapor işlensin.", kurum(1), 7), ("Memur başka yere gönderilsin.", kurum(-1), 3), ("Gazeteye belgeyle cevap verilsin.", "", 5)],
       "Dönem 8, cilt 17, 60. birleşim, 25 Mart 1949, s. 5-10.", False)

meclis(6633, "Muhtar ve Bucak Müdürü", "1949.1.26", "1949.3.28", DPM,
       zabit(8, 15, 37, "26 Ocak 1949") + " Soru." + PR +
       "İddia: Yenice'nin bir bucak müdürü, köy bütçesine istediği parayı koymadıkları için muhtarla kâtibi karakol komutanının önünde dövdü." + S +
       "İçişleri Bakanı: idare kurulunun dayağı sabit görmediğini, yalnız bütçeye izinsiz konan 300 liradan yargılama kararı verdiğini bildirdi. Müdür başka yere alındı." + S +
       "Nurettin Ünen (Çanakkale): müdürün tek tanığının, yanındaki başçavuş olduğunu söyledi." + S +
       "Arka sıralardan: bunun mahkeme işi olduğu söylendi." + PR +
       "Bu iş nerede bitecek?",
       [("Müdür mahkemeye verilsin.", kurum(1) + pp(-5), 6), ("Başka yere gitmesi yeter.", "", 5), ("Köy bütçesine bucak karışmasın.", kurum(2) + pp(-10), 4)],
       "Dönem 8, cilt 15, 37. birleşim, 26 Ocak 1949, s. 10-12.", False)


# ---- Dördüncü parti: Osman Bölükbaşı, Temmuz 1950 - Mayıs 1952 (T50, T51, T52). Hepsi seçimle gelmiş Demokrat Parti hükümetini varsayar (DPH).
# Bölükbaşı'na tırnak içinde yalnız bulgunun "alinti" alanındaki sözler yazıldı; bağlamı bulguda belli olmayan söz "Aynı konuşmadan" diye verildi.
# Halk Partisi'nin iktidarda kaldığı oyun için çevrilmiş sürüm yazılmadı: gerçek kişiye söylemediği soruyu sordurmak olurdu.
from icerik.temel import NU_, _NKOM
DPH = "has_government = democratic\n" + _b("t45_bayar_secildi") + NU_ + CUNTASIZ
def KL(s, n): return f"check_variable = {{ var = t45_kl_{s} value = {n} compare = equals }}\n"
MEND = DPH + KL("bas", 5)

meclis(6634, "Af Kimleri Kapsasın?", "1950.7.13", "1950.9.15", DPH,
       zabit(9, 1, 22, "13 Temmuz 1950") + " Af Kanunu tasarısı." + PR +
       "Tasarı: 1946 seçim suçlarını da siliyor." + S +
       "Osman Bölükbaşı (Kırşehir) ve Kemal Türkoğlu (Mardin): oy çalanların, işkence yapanların ve Doğu'da sivil öldürenlerin af dışında kalmasını istedi. Bölükbaşı Özalp'ı ve Dersim'i andı. “Bir kızın, bir vatandaşın ırzına tecavüz edeni affetmezken bir milletin ırzı olan reyine tecavüz eden günahkârları nasıl af yoluna gidebiliriz?” (Bravo sesleri; sonra “sadede gel”, sıra kapaklarına vurmalar.)" + S +
       "Komisyon: zamanaşımının geri döndürülemeyeceğini, kasten öldürmenin zaten af dışında olduğunu söyledi." + S +
       "Devlet Bakanı: affın kendisinin ders olacağını savundu." + PR +
       "Gerçekte önerge reddedildi. Af neyi kapsayacak?",
       [("Sünger çekilsin, huzur gelsin.", pp(5) + kurum(-1), 6), ("Oy hırsızı af dışında kalsın.", kurum(2) + pp(-10), 5), ("Doğu'daki ölümler için de dosya açılsın.", kurum(2) + subay(-1) + pp(-15), 3)],
       "Dönem 9, cilt 1, 22. birleşim, 13 Temmuz 1950, s. 14-17, 53-61.")

meclis(6635, "Asker Giderken Meclis", "1950.12.11", "1951.2.10", DPH + _b("t45_korede") + _nb("t45_kore_meclis"),
       zabit(9, 3, 17, "11 Aralık 1950") + " Gensoru." + PR +
       "Konu: Kore'ye tugay gönderme kararı Meclis'e sorulmadan alındı. Osman Bölükbaşı ve Kemal Türkoğlu gensoru verdi. İstedikleri birliğin geri çağrılması değil; kararın Anayasa'nın 26. maddesine aykırı alındığını söylüyorlar." + S +
       "Bölükbaşı: “Haymana'da top sesleri gürlerken Mecliste herşey açık konuşuluyordu. İşte milleti zafere ulaştıran bu haleti ruhiyedir.”" + S +
       "Başbakan: bunun harp değil, Birleşmiş Milletler adına bir tedip harekâtı olduğunu savundu." + S +
       "Oturumda: şehitler için üç dakika saygı duruşu. Görüşme gece 23.50'de bitti." + PR +
       "Gerçekte hükümetin açıklaması 311 oyla onaylandı; 39 ret, 1 çekimser. Bundan sonrası için usul ne olacak?",
       [("Yetki hükümettedir.", pp(5) + kurum(-1), 6), ("Bundan sonra önce Meclis'e sorulsun.", kurum(2) + pp(-10), 5), ("Kapalı oturumda anlatılsın.", kurum(1), 5)],
       "Dönem 9, cilt 3, 17. birleşim, 11 Aralık 1950, s. 9-71.")

meclis(6636, "Rozet ve Kuzu Postu", "1951.2.21", "1951.4.1", DPH,
       zabit(9, 5, 47, "21 Şubat 1951") + " Bütçe." + PR +
       "Osman Bölükbaşı (Kırşehir): üç partiye birden çattı. Hırsızın her partide çıkabileceğini, iktidarın hep geriye bakarak kendini aklayamayacağını söyledi. “Rozette bir keramet görmek, dünkü kurdu kuzu postuna büründü diye kuzu kabul etmekte memleket menfaatine bir isabet görmiyen arkadaşınızım.” (Gülüşmeler; iki yandan bravo.)" + S +
       "İsteği: mebuslar, başbakanlar ve cumhurbaşkanları mal beyanı versin." + S +
       "Aynı konuşmada: hükümet Türkiye'nin güvenliğini bir anlaşmayla sağlarsa ilk tebrik edenin kendisi olacağını söyledi." + PR +
       "Mal beyanı kimden istenecek?",
       [("Herkes versin.", kurum(2) + pp(-10), 5), ("Yalnız eski iktidar hesap versin.", pp(5) + kurum(-1), 5), ("Konu kapansın.", "", 5)],
       "Dönem 9, cilt 5, 47. birleşim, 21 Şubat 1951, s. 41-44.")

meclis(6637, "Kaplumbağanın Sırtındaki Kanunlar", "1951.4.2", "1951.6.1", MEND,
       zabit(9, 6, 59, "2 Nisan 1951") + " Hükümet programı, güven oyu." + PR +
       "Osman Bölükbaşı (Kırşehir): “On aydan beri antidemokratik kanunlar, bir kaplumbağanın sırtında, bir türlü Meclise ulaşamamış bulunuyorlar.”" + S +
       "Başbakan Menderes, yerinden: Şunları sen teklif etsene, Bölükbaşı." + S +
       "Bölükbaşı: “Emir buyuruyorlar diyemiyeceğim, çünkü demokrasi vardır.” (Gülüşmeler.)" + S +
       "Sıraladıkları: radyo parti organı gibi kullanılıyor. Valiyi her memurun amiri yapan İller Kanunu'na dokunulmadı. Partisi devlet törenlerinden yalnız at yarışlarına çağrılıyor." + PR +
       "Söz verilen kanunlar ne zaman gelecek?",
       [("Bu yıl getirilsin.", kurum(2) + pp(-15), 5), ("Bölükbaşı teklif etsin, görüşülür.", "", 5), ("Önce iktisat, sonra hürriyet.", pp(5) + kurum(-1), 6)],
       "Dönem 9, cilt 6, 59. birleşim, 2 Nisan 1951, s. 30-37.")

meclis(6638, "Diyanet Kimin Emrinde?", "1951.4.5", "1951.6.10", DPH,
       zabit(9, 6, 59, "2 Nisan 1951") + " Hükümet programı." + PR +
       "Millet Partisi adına Osman Bölükbaşı: din işlerinin devletten ayrılıp bir cemaat teşkilatına, vakıfların da bu teşkilata verilmesini istedi. Gerekçesi: Diyanet hükümete bağlı kaldıkça her iktidar onu kullanır." + S +
       "İktidar sıraları: Müslümanların azınlık değil, asıl unsur olduğunu; böyle bir düzenin onlara uymayacağını söyledi. (“Propaganda yapıyorsun”, “Dini siyasete âlet etme” sesleri.)" + PR +
       "Diyanet nerede duracak?",
       [("Devlette kalsın.", "", 7), ("Cemaat teşkilatına devredilsin.", kurum(-1) + pp(5), 3), ("Özerk olsun.", kurum(2) + pp(-10), 4)],
       "Dönem 9, cilt 6, 59. birleşim, 2 Nisan 1951, s. 31-33.", False)

meclis(6639, "Lastikli Sözler", "1951.11.21", "1952.1.20", DPH + _NKOM,
       zabit(9, 10, 9, "21 Kasım 1951") + " Ceza Kanunu, 141 ve 142. maddeler." + PR +
       "Tasarı: iki maddenin cezaları ağırlaşıyor." + S +
       "Osman Bölükbaşı (Kırşehir): “millî hisleri zayıflatmak” gibi lastikli sözlerin yarın herkese uygulanacağını söyledi. Yargılamanın askerî mahkemeye verilmemesini istedi. Komünizmle dinî propagandanın yan yana konmasına karşı çıktı." + S +
       "Murad Âli Ülgen (Konya), yerinden: Türk milletini tatmin eder." + S +
       "Bölükbaşı: “Sende mi Brütüs?...” Ülgen sözü hakaret sandı, iade etti. (Gülüşmeler, sağdan alkışlar.)" + PR +
       "Maddeler nasıl geçecek?",
       [("Olduğu gibi geçsin.", kurum(-2) + pp(5), 6), ("Tarif daralsın, sivil mahkeme baksın.", kurum(2) + pp(-10), 5), ("Tasarı geri çekilsin.", kurum(1) + pp(-15), 3)],
       "Dönem 9, cilt 10, 9. birleşim, 21 Kasım 1951, s. 39-47. Aynı metin 26 Kasım tutanağında da basılıdır.")

meclis(6640, "Londra Radyosunda Şikâyet", "1952.1.11", "1952.3.10", DPH,
       zabit(9, 12, 25, "11 Ocak 1952") + " Soru." + PR +
       "Konu: Halk Partisi Genel Sekreteri Kasım Gülek'in Londra radyosundaki sözleri. Dışarıya jurnal mi, serbest söz mü? Savcılık inceleme açtı." + S +
       "Bahadır Dülger (Erzurum), kendini tanıtırken: “ihtiyar arkadaşlarımın çocuğunun çocuğu sayılacak yaşta bulunan bir arkadaşınızım.” (Gülüşmeler.)" + S +
       "Halk Partililer: Dışişleri Bakanı Köprülü'nün de muhalefetteyken Amerikan basınına benzer şeyler söylediğini hatırlattı." + S +
       "Köprülü: onun mülakat olmadığını, 1946'da yalanladığını söyledi; tek parti günlerindeki suskunluğu hatırlattı. “Muhalefet partisi” derken başlıca Halk Partisi'ni kastettiğini ekleyince Bölükbaşı, yerinden: Hayrını gör!" + PR +
       "Gülek'in sözleri için ne yapılacak?",
       [("Savcı baksın.", kurum(-1) + pp(5), 5), ("Söz hürriyetidir, geçilsin.", kurum(1), 6), ("Muhalefete içeride radyo saati verilsin.", kurum(2) + pp(-10), 4)],
       "Dönem 9, cilt 12, 25. birleşim, 11 Ocak 1952, s. 5-17.")

meclis(6641, "Er Meydanı", "1952.5.9", "1952.7.1", DPH, 
       zabit(9, 15, 70, "9 Mayıs 1952") + PR +
       "Sebep: Başbakan Yardımcısı Samet Ağaoğlu, muhalefetin bazı çevrelerini komünist tahrikine karışmakla suçlamıştı. Osman Bölükbaşı isim istedi; açıklamazsa müfteri olacağını söyledi." + S +
       "Saatler sürdü; sıra kapakları vuruldu. Bölükbaşı iki ihtar aldı. “Kesemezsiniz Reis Bey, keserseniz demokrasiyi kesmiş olursunuz.”" + S +
       "Üçüncü ihtarda Başkan, o gün için konuşma yasağını oya koydu. Bölükbaşı, oylar sayılmadan: Etmez, onlar da etmez." + S +
       "Gerçekte çoğunluğu iktidar partisinden olan salon yasağı reddetti. Bölükbaşı: Bravo, sağ olun. Sonra: “Gördünüz mü, er meydanı idi Meclis, er meydanı idi, ah!..”" + PR +
       "Suçlamanın adı hiç konmadı. Senin grubun oyunu nasıl verecek?",
       [("Konuşsun.", kurum(2), 7), ("Kürsüden men edilsin.", kurum(-2) + pp(5), 3), ("Önce suçlamanın delili ortaya konsun.", kurum(1) + pp(-10), 5)],
       "Dönem 9, cilt 15, 70. birleşim, 9 Mayıs 1952, s. 23-49.", True, 90)

meclis(6642, "Kanun mu, Vali mi?", "1952.5.12", "1952.7.15", DPH,
       zabit(9, 15, 70, "9 Mayıs 1952") + PR +
       "Tartışmanın kökü: İstanbul Tekstil Sendikası işçilerinin miting isteği reddedildi." + S +
       "Kanun: vali izin vermez, yalnız bildirimi alır. Bildirim alınmazsa tutulan zabıtla toplanılabilir." + S +
       "Osman Bölükbaşı: 1947'de Gaziantep valisinin, yürürlükten kalkmış bir kanuna dayanarak Demokrat Parti'ye izin vermediğini anlattı; o gün bugünkü iktidarın aynı maddeye sarıldığını hatırlattı." + S +
       "Başbakan Yardımcısı: sınıf kavgası çıkacaksa, kanun yetmese bile hükümetin önce engelleyip sonra Meclis'e geleceğini söyledi. (Soldan alkışlar.)" + PR +
       "Vali hikâyesi Bölükbaşı'nın aktarımıdır. Miting için kural ne olacak?",
       [("Bildirim yeter, vali karışmaz.", kurum(2) + pp(-10), 5), ("Vali izin versin.", kurum(-2) + pp(5), 5), ("İşçi mitingi ayrı kurala bağlansın.", kurum(-1), 5)],
       "Dönem 9, cilt 15, 70. birleşim, 9 Mayıs 1952, s. 24-34, 39-46.", False)

meclis(6643, "Meydanın Zabıtları", "1952.5.20", "1952.8.1", DPH,
       zabit(9, 15, 70, "9 Mayıs 1952") + PR +
       "Başbakan Yardımcısı: muhalefet mitinglerinde söylenenlerin zabıtlarının elinde olduğunu söyledi." + S +
       "Osman Bölükbaşı: bunun jurnal tutmak olduğunu söyledi." + S +
       "Başbakan: söylenenleri tespit etmenin hükümetin görevi olduğunu savundu." + S +
       "Hatırlatılan: bugünkü iktidar bir yıl önce aynı usulü eski devir için ayıplamıştı. Radyo bakanın suçlamasını yayıyor, cevabını vermiyor. Meclis'te ise konuşmaları kaydeden bir diktafon var; Bölükbaşı onu şahit gösterdi. (Gürültüler.)" + PR +
       "Zabıtlar ne olacak?",
       [("Yakılsın.", kurum(2) + pp(-10), 4), ("Tutulmaya devam edilsin.", kurum(-2) + pp(5), 6), ("Radyoda cevap hakkı verilsin.", kurum(1) + pp(-5), 5)],
       "Dönem 9, cilt 15, 70. birleşim, 9 Mayıs 1952, s. 33-43.", False)

meclis(6644, "İlan Listesi", "1952.5.30", "1952.7.30", MEND,
       zabit(9, 15, 78, "30 Mayıs 1952") + " Soruşturma önergesi." + PR +
       "Ferid Melen (Van) ve iki arkadaşı: resmî ilan dağıtımı yüzünden Başbakan Yardımcısı hakkında soruşturma istedi." + S +
       "Osman Bölükbaşı: iki ay uğraşıp aldığı hükümet listesini okudu. (“Oku oku” sesleri.) Ağustos 1951-Ocak 1952, lira: Zafer 276.901. Milliyet 128.709. Son Posta 119.743. Ulus 69.347. Cumhuriyet 43.233. Hürriyet 41.340. Vatan 37.429. Millet Partisi'ni tutan Kudret'in payı ekimde sıfır." + S +
       "Aynı konuşmadan: “Menderes'in gönlündeki muhabbet baremi derhal düşüyor.”" + S +
       "Samet Ağaoğlu: kanunun takdir yetkisi verdiğini, eskiden Ulus'un kayırıldığını söyledi." + PR +
       "Gerçekte soruşturma isteği reddedildi. Resmî ilan nasıl dağıtılacak?",
       [("Tiraja göre.", kurum(2) + pp(-10), 5), ("Takdir hükümettedir.", pp(5) + kurum(-1), 6), ("Küçük gazeteye açık destek kurulsun.", kurum(1) + borc(1), 4)],
       "Dönem 9, cilt 15, 78. birleşim, 30 Mayıs 1952, s. 20-28.")


# ---- Beşinci parti: 1949'un kalanı (T49-23..39). Alıntıların sahibi ve bağlamı bulgunun "baglam" alanından.
# T49-24: kadının adı yok. T49-26: bakan aklandı, adı ve firma adı yok. T49-29: parti yüzünden cezalandırma iddia olarak verildi. T49-35: yarım cümle tırnaksız.
HANSIZ = "NOT = { has_country_flag = t45_yol_hanedan }\n"
MUKSIZ = "NOT = { has_country_flag = t45_yol_mukaddes }\n"
meclis(6645, "On Bin Parça Mal", "1949.4.18", "1949.6.15", CHP + HANSIZ,
       zabit(8, 18, 72, "18 Nisan 1949") + " Kanun tasarısı." + PR +
       "Dosya: sürgündeki hanedan mirasçılarının Hazine'ye açtığı sekiz dava. Konu: 10.228 parça taşınmaz. Tasarı, mirasçıların elindeki mahkeme ilamlarını hükümsüz bırakıyor." + S +
       "Osman Nuri Koni (İstanbul): ilamları çiğnemeye hakkımız yoktur, dedi." + S +
       "Hulki Karagülle (Konya), ona cevaben: “Türkiye Büyük Millet Meclisi hiçbir zaman hak çiğnemez, hak yapar.”" + S +
       "Necati Erdem (Muğla): Abdülhamid'in kendi parasıyla aldığı malın, saray hazinesinin malından tapu kaydıyla ayrılmasını istedi." + S +
       "Sahir Kurutluoğlu istenen malları sayarken salondan: memleketin hepsi! (Gülüşmeler.)" + PR +
       "Gerçekte kanun 229 oyla geçti; 7 ret. Senin grubun ne diyecek?",
       [("Kanun çıksın, dosya kapansın.", pp(5) + kurum(-1), 7), ("Mahkemenin ilamına uyulsun.", kurum(2) + borc(1) + pp(-10), 3), ("Hazine malı ile şahsi mal ayrılsın.", kurum(1) + pp(-5), 5)],
       "Dönem 8, cilt 18, 72. birleşim, 18 Nisan 1949, s. 3-46. Kanun no. 5370.")

meclis(6646, "Radyoda On Beş Dakika", "1949.5.24", "1949.7.20", DPM,
       zabit(8, 19, 90, "24 Mayıs 1949") + " Basın Yayın kanunu." + PR +
       "Madde: en az on ilde teşkilatı olan partilere, seçimden önce radyoda on beş dakika." + S +
       "Osman Nuri Koni (İstanbul): iktidar partisinin dört yılda on bir bin saat konuştuğunu hesaplamıştı." + S +
       "Yusuf Ziya Ortaç (Ordu): bu rakamın radyonun bütün yayınına denk geldiğini gösterdi. “Utlar, neyler, tamburlar, kanunlar hey Halk Partisinin türküsünü çağırmış.” (Gülüşmeler.)" + S +
       "Emin Soysal (Maraş), on beş dakika için: “Âdeta, canım sizin de gönlünüz olsun der gibi bir kayıt taşıyor.” Metnin önceden savcıya gösterilmesine de karşı çıktı." + S +
       "Hükümet adına Nihat Erim: İngiliz usulünü örnek verdi." + PR +
       "Gerçekte madde olduğu gibi geçti. Muhalefetin radyosu ne kadar olacak?",
       [("On beş dakika yeter.", pp(5) + kurum(-1), 6), ("Süre uzasın, metin sorulmasın.", kurum(2) + pp(-10), 5), ("Yalnız seçimde değil, her ay.", kurum(2) + pp(-15), 3)],
       "Dönem 8, cilt 19, 90. birleşim, 24 Mayıs 1949, s. 29-44; 91. birleşim, s. 15-24.")

meclis(6647, "Yüce Divan Yazılı Kâğıt", "1949.5.28", "1949.7.25", CHP,
       zabit(8, 19, 95, "28 Mayıs 1949") + " Meclis soruşturması raporu." + PR +
       "Konu: dışarıya satılan buğday, arpa, çavdar ve yulaf yüzünden eski bir Ticaret Bakanı soruşturuluyordu. Karma Komisyon beş satışta da, oy birliğiyle, cezai ya da mali sorumluluk gösteren delil bulmadı." + S +
       "Şahin Lâçin (Afyon): ihmalin de sorumluluk olduğunu söyledi. Sinan Tekelioğlu (Seyhan), o günlerin ekmeği için: “Ben ekmekleri yiyemiyordum da sobada kurutup yemeye çalışıyordum.”" + S +
       "Zehra Budunç (Bursa), bakan olacaklara: “Bakanlık iskemlesine oturmadan evvel bir kâğıdın üzerine «Soruşturma kovuşturma, Yüce Divan» yazın. Onu öpüp başınızın üstüne koyun ve işe öyle başlayın.”" + PR +
       "Gerçekte rapor büyük çoğunlukla kabul edildi; bakan aklandı. Senin grubun ne diyecek?",
       [("Komisyona güvenilsin, dosya kapansın.", "", 7), ("İhmal de sorulsun.", kurum(1) + pp(-5), 5), ("Genel müdür için de karar istensin.", kurum(1) + pp(-5), 3)],
       "Dönem 8, cilt 19, 95. birleşim, 28 Mayıs 1949, s. 8-29, 78-85.")

meclis(6648, "Aynı Gün Üç Şehirde Kabak", "1949.5.30", "1949.8.1", DPM + var_ust("t45_hard", 25),
       zabit(8, 19, 96, "30 Mayıs 1949") + " Soru." + PR +
       "Senihi Yürüten (İstanbul): fiyatları aynı gün üç şehirde tutturdu. Kuruş olarak, Adana, Ankara, İstanbul: kabak 45, 120, 170. Enginar 12, 30, 90. Satılmayan ıspanağın denize döküldüğünü gördüğünü, malın yedi elden geçtiğini anlattı. İstediği: günlük sebze treni, soğuk vagon, soğuk depo." + S +
       "Ekonomi ve Ticaret Bakanı: sebebin üretim azlığı olduğunu söyledi; rakamlar gösterdi. Kabzımalın bir anda kaldırılamayacağını ekledi." + S +
       "Yürüten: “İstatistik kimsenin gırtlağına girmez.” Bakanın “etüdünü yapıyoruz, kuracağız” cevabına: “Ben bu mışlardan bıktım. Allah aşkına yapsınlar da mesele hallolsun. İllâllah, illâllah.”" + PR +
       "Pahalılığa hangi çare?",
       [("Günlük sebze treni.", gecim(-1) + borc(1), 6), ("Soğuk depo ve kooperatif.", gecim(-1) + borc(1) + pp(-5), 6), ("Açık büyüsün, fiyat tutulsun.", gecim(-1) + borc(2), 4)],
       "Dönem 8, cilt 19, 96. birleşim, 30 Mayıs 1949, s. 18-23.")

meclis(6649, "Köyün Suyu Kasabaya", "1949.6.9", "1949.8.10", DPM,
       zabit(8, 20, 105, "9 Haziran 1949") + " Soru." + PR +
       "Yer: Soma'nın Tarhala köyü. 180 hane; dericilik ve çizmecilikle geçiniyor. Belediye kasabanın içme suyu için köyün kaynağını kamulaştırdı: saniyede 7,38 litrenin 5,80'i alınacak. Köy Danıştay'a ve mahkemeye gitti." + S +
       "Yunus Muammer Alakant (Manisa): belediyenin köyü partisi yüzünden cezalandırdığını ileri sürdü." + S +
       "İçişleri Bakanı: köyün hangi partiden olduğunu o an öğrendiğini, tahkik ettirdiğini, yolsuzluk bulunmadığını söyledi." + S +
       "Alakant: “Biz nahiye müdüründen şikâyet ettiğimiz zaman dönüp dolaşıp nahiye müdüründen soruluyor diyorlar. Geldiler dediler ki, harcırahını da biz verelim, gönderin bir heyet.” (Gülüşmeler.)" + PR +
       "Su kimin olacak?",
       [("Kasaba kalabalık; su gitsin.", pp(5), 5), ("Ankara'dan müfettiş gitsin.", kurum(1), 6), ("Başka kaynak bulunsun, parasını Hazine versin.", gecim(-1) + borc(1), 5)],
       "Dönem 8, cilt 20, 105. birleşim, 9 Haziran 1949, s. 17-20.")

meclis(6650, "Bir Kelime: Telkin", "1949.6.10", "1949.8.5", DPM + _NKOM + MUKSIZ,
       zabit(8, 20, 106, "10 Haziran 1949") + " Ceza Kanunu, 141, 142 ve 163. maddeler." + PR +
       "Tasarı: üç maddenin cezaları ağırlaşıyor." + S +
       "Hasan Dinçer (Afyon): “Komünizmle mücadele; Ceza Kanununun maddelerini ağırlaştırmadan ziyade komünizmi doğuran sebepleri ortadan kaldırmakla mümkündür.”" + S +
       "Sinan Tekelioğlu (Seyhan), iki kişinin konuşmasını dinleyen polis ve ev içinden ihbar örneğinden sonra: “Zaten karıya söyledim; bu kanun çıkarsa artık sen benden ümidi kes dedim.” (Gülüşmeler.)" + S +
       "İki kişinin anlaşmasını cemiyet sayan fıkra tepki üzerine çıkarıldı. “Telkin” kelimesi ise salondan gelen, girmezse oylarımızı geri alırız, sesleriyle maddeye kondu." + PR +
       "Kelime ne olacak?",
       [("Kelime kalsın.", kurum(-2) + pp(5), 6), ("“Telkin” çıkarılsın.", kurum(2) + pp(-10), 5), ("Cezaya değil, sefalete bakılsın.", gecim(-1) + borc(1) + pp(-10), 3)],
       "Dönem 8, cilt 20, 104-106. birleşimler, 8-10 Haziran 1949.")

meclis(6651, "Mebusun Evi Aranır mı?", "1949.12.5", "1950.2.1", DPM,
       zabit(8, 22, 13, "5 Aralık 1949") + " Soru." + PR +
       "Olay: bir suikast ihbarı üzerine, mahkeme kararıyla General Sadık Aldoğan'ın (Afyon) evi arandı. Anayasa, mebusun Meclis kararı olmadan sorguya çekilemeyeceğini yazıyor; aramadan söz etmiyor." + S +
       "Adalet Bakanı: aynı maddede tutmanın ve yargılamanın ayrıca yazıldığını, aramanın yazılmadığını söyledi. Arama sırasında kahve ikram edildiğini ekledi." + S +
       "Aldoğan, sorguya çekilmediği cevabına: “Cevabını da vesikalardan alıyor, vesikaları söyletiyor. Buna, isticvabın daniskası derler daniskası.” Yalnız ihbara bakarak karar veren hâkim için: “Şu halde ona hâkim değil, müftü derler, müftü!” (Gülüşmeler.)" + PR +
       "Anayasa'nın sustuğu yerde hükümet ne diyecek?",
       [("Arama yerindeydi.", pp(5) + kurum(-1), 6), ("Meclis izni olmadan aranamaz.", kurum(2) + pp(-10), 5), ("Anayasa'ya açıkça yazılsın.", kurum(2) + pp(-15), 3)],
       "Dönem 8, cilt 22, 13. birleşim, 5 Aralık 1949, s. 5-11.")

meclis(6652, "Keçi Fiyatına İnek", "1949.12.2", "1950.2.5", CHP,
       zabit(8, 22, 12, "2 Aralık 1949") + " Soru." + PR +
       "Durum: kuraklıkta yem bulamayan çiftçi hayvanını satıyor." + S +
       "Bakanların saydığı tedbirler: kepek ihracı durduruldu. Demiryolunda yeme kolaylık gösterildi. Sığır ihracı 35 binden 55 bine çıkarıldı." + S +
       "Ziya Ersin Cezaroğlu (Tekirdağ): Sivas'ta iki ay önce keçinin 30 lira olduğunu, şimdi yavrulu ineğin 30 lira olduğunu söyledi. “Rica ederim keçi ile ineğin fiyatı bir olur mu?” Ankara mezbahasında bir ayda 900'den çok dana kesildiğini bildirdi: “Demekki halk gelecek sene öküz olacak danalarını bugünden kestiriyor.”" + S +
       "İsteği: ucuz kepek kasaplığa değil, damızlığa verilsin." + PR +
       "Hayvan için ne yapılacak?",
       [("İhracat açık kalsın.", borc(-1) + gecim(1), 5), ("Kepek damızlığa verilsin.", gecim(-1) + pp(-5), 7), ("Devlet hayvanı satın alsın.", gecim(-1) + borc(2), 4)],
       "Dönem 8, cilt 22, 12. birleşim, 2 Aralık 1949, s. 4-7.")

meclis(6653, "Gizli Ayaklılar", "1949.12.7", "1950.2.10", CHP + HANSIZ,
       zabit(8, 22, 14, "7 Aralık 1949") + " Soru." + PR +
       "Muhittin Baha Pars (Bursa): yeni yapılan kelimelerin okul kitaplarına zorla konup konmayacağını sordu. “Verim, gelenek, sağduyu” gibi buluşları övdü; “imge”yi istemedi." + S +
       "Millî Eğitim Bakanı: kimi terimlerin sevimsiz olduğunu kabul etti. Eski biyoloji teriminden örnek verdi: “Zatülercülülhafiyye diyorduk, biz şimdi buna gizli ayaklılar diyoruz. Çocuk daha kelimeyi görür görmez mânasını anlıyor.” (“Çok güzel” sesleri.)" + S +
       "Pars, bir şairden aktararak: “Bu dil, aslında annemin sütüdür. Bu anne sütüne hürmet etmek lâzımdır.” Aldığı imzasız bir karttan da söz etti." + S +
       "Bakan herkesi 19 Aralık'taki Dil Kurultayı'na çağırdı." + PR +
       "Ders kitabına hangi kelime girecek?",
       [("Yeni terimler kalsın.", "", 6), ("Sevimsizleri ayıklansın.", "", 6), ("Öğretmen hangisini isterse.", kurum(1), 4)],
       "Dönem 8, cilt 22, 14. birleşim, 7 Aralık 1949, s. 5-7.")

meclis(6654, "Yirmi Dört Lira Yirmi Yedi Kuruş", "1949.12.28", "1950.2.25", CHP,
       zabit(8, 22, 24, "28 Aralık 1949") + " Dilekçe Komisyonu." + PR +
       "Dosya: bir binbaşı Sarıkamış'ta yaralanıp esir düştü, yıllar sonra Sibirya'da veremden öldü. Eşinin aylığı zamlarla 24 lira 27 kuruş. Kadın şehit ailesi hakkını istiyor. Sıhhiye Dairesi 1928'de hak vermiş; emeklilik şubesi yazıyı dikkate almamış. Dosya dört kez Meclis'e geldi." + S +
       "Hamdi Şarlan (Ordu): bunun mahkeme işi olduğunu, Meclis'in yargıç yerine geçemeyeceğini söyledi." + S +
       "Sinan Tekelioğlu (Seyhan), “atıfet kararı verilebilir” diyen bakana: “Bu bir atifet değil; bu kadının hakkıdır.”" + S +
       "Hulki Karagülle (Konya): otuz beş yıl sonra tanık bulunamayacağını anlattı." + PR +
       "Gerçekte Meclis aylığı kabul etti. Senin grubun ne diyecek?",
       [("Aylığı Meclis bağlasın.", kurum(1), 7), ("Mahkemeye gitsin.", "", 3), ("Aynı durumdaki bütün dosyalar açılsın.", kurum(2) + borc(1), 5)],
       "Dönem 8, cilt 22, 14. birleşim, s. 10-16 ve 24. birleşim, 28 Aralık 1949; cilt 18, 77. birleşim; cilt 19, 79. birleşim.")

meclis(6655, "Tohumluk Kime Yetti?", "1949.11.23", "1950.1.20", DPM,
       zabit(8, 21, 8, "23 Kasım 1949") + " Soru." + PR +
       "Tarım Bakanı'nın verdiği sayı: kuraklıktan sonra 143 bin ton tohumluk, 658.378 aileye dağıtıldı." + S +
       "Hasan Polatkan (Eskişehir): bunun aile başına iki yüz kilo kadar düştüğünü, ihtiyacın çok altında kaldığını söyledi. Dışarıdan buğday almanın başarı gibi anlatılmasına çıkıştı; asıl davanın ekilmemiş boş toprak bırakmamak olduğunu söyledi." + PR +
       "Az tohum nasıl bölünecek?",
       [("Herkese az.", "", 6), ("Kurak illere çok.", gecim(-1) + pp(-5), 6), ("Parası verilsin, tohumu çiftçi bulsun.", borc(1), 4)],
       "Dönem 8, cilt 21, 8. birleşim, 23 Kasım 1949, s. 16-19.")

meclis(6656, "Başkanı Kim Seçsin?", "1949.11.30", "1950.1.25", DPM,
       zabit(8, 21, 11, "30 Kasım 1949") + " Soru." + PR +
       "Durum: İstanbul'da valilik ile belediye başkanlığı aynı kişide. İçişleri Bakanı ikisinin ayrılacağını bildirdi." + S +
       "Dr. Adnan Adıvar (İstanbul), teşekkür ederken: “Hiç olmazsa belediye reisini doğrudan doğruya şehir halkı seçsin, belediye meclisi seçmesin. Bunun faydaları çoktur.” (“Kanunda söylersin” sesleri.)" + PR +
       "Belediye başkanını kim seçecek?",
       [("Yalnız İstanbul'da denensin.", kurum(1) + pp(-5), 6), ("Bütün şehirlerde halk seçsin.", kurum(2) + pp(-15), 4), ("Vali kalsın.", pp(5), 5)],
       "Dönem 8, cilt 21, 11. birleşim, 30 Kasım 1949, s. 3-4.")

meclis(6657, "Yemin", "1949.11.23", "1950.1.15", DPM,
       zabit(8, 21, 8, "23 Kasım 1949") + " Soru." + PR +
       "Sebep: Cumhurbaşkanı ağustosta gazetelere, kanunları korumak için her mebustan ayrı yemin ettiğini söylemişti." + S +
       "Ahmet Tahtakılıç (Kütahya): bu yetkiyi hangi yoldan kullanacağını sordu. Yemin metnini okumaya başladı." + S +
       "Sedad Pek (Kocaeli), yerinden: “Tahtakılıç; sen bu yemini yüzünden okuyorsun. Biz onu ezbere biliriz.” Tahtakılıç: içimizde bu yemini Sedad Pek ezbere bilebilir. Dr. Saim Ali Dilemre (Rize), yerinden: “Tahtakılıç; sen kendini ne zannediyorsun yahu”" + S +
       "Hükümet adına Nihat Erim: yeminin Devlet Başkanına görev yüklediğini; kararın sorumluluğunun ise imzalayan Başbakan ve bakanda olduğunu söyledi. (Gürültüler, sonunda alkışlar.)" + PR +
       "Cumhurbaşkanlığı makamı için hükümetin görüşü ne?",
       [("Yemin görev yükler; gereğini yapar.", pp(5), 6), ("Söz Meclis'indir; makam sussun.", kurum(1) + pp(-5), 5)],
       "Dönem 8, cilt 21, 8. birleşim, 23 Kasım 1949, s. 5-11.")


# ---- Altıncı parti: Kasım 1952 - Temmuz 1953 (T52-09..18, T53-01..04). Konular partiden bağımsız: hangi hükümet olursa olsun gelir (HERH).
# Bakan adı yazılmadı, yalnız unvan. Özel kişilerin adı yok. 6664 ve 6670 gerçek iktidarı ister (DPH).
from icerik.temel import _NFAS
HERH = _NKOM + _NFAS + NU_ + CUNTASIZ
meclis(6658, "Emir Eri", "1952.12.12", "1953.2.20", HERH,
       zabit(9, 18, 16, "12 Aralık 1952") + " Kanun tasarısı." + PR +
       "Konu: subaya verilen hizmet eri." + S +
       "Ali Fahri İşeri (Balıkesir): kaldırılmasını, yerine subaya para verilmesini istedi. “55 sene evvel 1313 tarihinde kabul edilmiş olan bu kanun ve bu usul, ki tam benimle yaşıttır arkadaşlar”" + S +
       "Hüseyin Ortakcıoğlu (Çorum): talimatnamenin ev işini yasaklayan maddesini okudu. “günün her saatinde her yerde, yüzlerce bu talimatnameye aykırı olarak tahta silen, kucağında odun taşıyan, önünde prostelası mutfaklarda çalışan emir erlerini gösterebilirim.”" + S +
       "Karşı çıkanlar: suiistimali kabul etti, geleneği savundu." + PR +
       "Emir eri ne olacak?",
       [("Kalksın, subaya para verilsin.", subay(-1) + borc(1) + kurum(1), 5), ("Kalsın, ev işi yasak olsun.", kurum(1), 6), ("Olduğu gibi kalsın.", subay(1), 5)],
       "Dönem 9, cilt 18, 16. birleşim, 12 Aralık 1952, s. 20-30. 4 Şubat 1953'te maddeler tek tek reddedildi; eski kanun kaldı.")

meclis(6659, "Beş Yüz Kilometre", "1952.11.21", "1953.1.25", HERH,
       zabit(9, 17, 7, "21 Kasım 1952") + " Kanun teklifi." + PR +
       "Yürürlükteki kanun (3236): kan davasında öldürenin yakınları beş yüz kilometre uzağa gönderilir." + S +
       "Mahmut Goloğlu (Trabzon): kanunun düzeltilmesini, göçen ailenin toprağının değerini almasını istedi." + S +
       "Cevdet Soydan (Ankara), eski savcı: kendi sürdüğü suçsuz bir adamın sözünü aktardı: “ben memleketten mi kovuluyorum, yurdumda oturmuyor muyum, niçin beni suçum olmadığı halde sürüyorsunuz”" + S +
       "Sinan Tekelioğlu (Seyhan): asıl eksiğin, devletin katili yakalamaması olduğunu söyledi. “Bu müzakereyi dinlerken insan, âdeta memlekette Hükümet yokmuş gibi bir zehaba kapılıyor.”" + PR +
       "Kan davasına karşı hangi yol?",
       [("Sürgün sürsün, toprağın bedeli ödensin.", borc(1), 6), ("Kanun kalksın.", kurum(1) + pp(-5), 4), ("Jandarma ve mahkeme hızlansın.", kurum(2) + borc(1) + pp(-5), 6)],
       "Dönem 9, cilt 17, 7. birleşim, 21 Kasım 1952, s. 12-18. Haziran 1953'te kan gütme saikiyle öldürme idam maddesine eklendi.")

meclis(6660, "Deprem İçin Piyango", "1952.12.5", "1953.2.5", HERH,
       zabit(9, 18, 13, "5 Aralık 1952") + " Kanun teklifi." + PR +
       "Sebep: 3 Ocak 1952 Pasinler depremi. Dört köy yeniden yapıldı. Erzurum mebusları kırk bir köyün çatlak duvarla kışa girdiğini ileri sürdü; Bayındırlık Bakanı açıkta kimse kalmadığını söyledi. İstenen: bir kerelik Millî Piyango çekilişi." + S +
       "Ziya Termen (Kastamonu): “Erzurum” yerine “Türkiye” yazılmasını istedi. Kastamonu'nun dört depreminde gelen yardımı saydı: “Hükümetin yardımı iki bin deste kibritle yirmi bin kuru ekmek, altmış sandık çividir.”" + S +
       "Ömer Bilen (Ankara): “acaba bu piyangodan bize bir şey isabet eder mi diye düşünerek yardım etmiyelim, doğrudan doğruya kesemizin ağzını açalım.” (Bravo sesleri, alkışlar.)" + PR +
       "Gerçekte teklif reddedildi. Yardım nereden gelecek?",
       [("Bir kerelik piyango.", gecim(-1), 5), ("Bütçeden verilsin; şansa bırakılmasın.", gecim(-1) + borc(1), 6), ("Kalıcı bir afet fonu kurulsun.", kurum(2) + borc(1) + pp(-10), 5)],
       "Dönem 9, cilt 18, 13. birleşim, 5 Aralık 1952, s. 6-16.")

meclis(6661, "Cephane Taşıyan Çocuk", "1952.12.8", "1953.2.10", HERH,
       zabit(9, 18, 13, "5 Aralık 1952") + " Kanun teklifi." + PR +
       "Dosya: Birinci Dünya Savaşı, Erzurum. On altı yaşında bir çocuk, valinin emriyle Deveboynu'na cephane ve erzak taşırken arabanın altında kaldı; sakat kaldı. Asker sayılmadığı için aylık alamadı. Mustafa Zeren (Erzurum) onun için kanun teklif etti." + S +
       "Sinan Tekelioğlu (Seyhan): belge olmadığını, o yıllarda herkesin cephane taşıdığını, otuz yedi yıl aranmamış bir hakkın şimdi aranamayacağını söyledi." + S +
       "Dr. Burhanettin Onat (Antalya): “Omuzunda cephane taşırken bir uzvunu kaybediyor. Buna da beş, on kuruş bir şey bağlarsak çok mudır arkadaşlar?” (Alkışlar, bravo sesleri.)" + PR +
       "Gerçekte Meclis ret raporunu kabul etmedi; teklif komisyona döndü. Senin grubun ne diyecek?",
       [("Aylık bağlansın.", kurum(1), 7), ("Belge yoksa olmaz.", "", 3), ("Sivil gaziler topluca tanınsın.", kurum(2) + borc(1), 5)],
       "Dönem 9, cilt 18, 13. birleşim, 5 Aralık 1952, s. 16-22.")

meclis(6662, "İki Köy, Bir Mera", "1952.11.28", "1953.2.1", HERH,
       zabit(9, 17, 10, "28 Kasım 1952") + " Soru." + PR +
       "Yer: Çorum'un bir köyü ile Amasya'nın bir köyü aynı merayı sürüyor. İki il arasındaki sınır için heyetler ayrı ayrı çizgi çizdi; dosya haritaya uymadı, geri döndü. Bu arada köylüler yaralandı. Sınır kararı şikâyetten on altı ay sonra tebliğ edildi." + S +
       "İçişleri Bakanı: makineli tarımla toprağın değerlendiğini, köylünün ortak merayı sürmeye başladığını söyledi." + S +
       "Hüseyin Ortakcıoğlu (Çorum): karardan sonra da beş kamyonla öteki köye gidildiğini anlattı." + PR +
       "Mera için ne yapılacak?",
       [("Ankara'dan heyet gitsin.", kurum(1), 6), ("Mera ikiye bölünsün.", "", 5), ("Merayı sürmek yasaklansın.", gecim(1) + kurum(1), 4)],
       "Dönem 9, cilt 17, 10. birleşim, 28 Kasım 1952, s. 22-24.", False)

meclis(6663, "Evet mi, Hayır mı?", "1952.12.3", "1953.2.8", HERH,
       zabit(9, 18, 12, "3 Aralık 1952") + " Sorular." + PR +
       "Sebep: Bayındırlık Bakanı bütçe komisyonunda demiryolunun modasının geçtiğini söylemişti. Başka bakanlar yazın Muş-Tatvan hattını müjdeledi." + S +
       "Bakan: Genç-Muş hattının 1953 sonunda biteceğini, Tatvan kısmının ondan sonra topluca ele alınacağını, üç yıl süreceğini söyledi." + S +
       "Ferid Melen (Van): “Hükümet bu hattın yapılmasını istiyorlar mı, yani yapacaklar mı, yapmıyacaklar mı? Bir kelime ile evet veya hayır desinler.”" + S +
       "Aynı gün Hüsamettin Tugaç (Kars), Göle yolu için: “Burada vesaiti sürat 20 kilometreyi geçmez.” Batıda 70-80 kilometreyle gidildiğini hatırlattı." + PR +
       "Doğuya ray mı, yol mu?",
       [("Hat Tatvan'a gitsin.", borc(2) + pp(5), 5), ("Ray Muş'ta bitsin, yol yapılsın.", borc(1), 6), ("Önce kar makinesi.", "", 5)],
       "Dönem 9, cilt 18, 12. birleşim, 3 Aralık 1952, s. 10-12.")

meclis(6664, "Volga Volga", "1952.11.28", "1953.1.30", DPH + _NKOM,
       zabit(9, 17, 10, "28 Kasım 1952") + " Soru." + PR +
       "Mehmet Kâmil Boran (Mardin): Millî Eğitim Bakanı'nın bulunduğu bir sofrada “Volga Volga” söylendiğini, bakanın tepki göstermediğini duymuş. Doğru mu?" + S +
       "Bakan Tevfik İleri, önce: “Bir gün kendisi buraya gelir, ben Millî Eğitim Bakanı Tevfik İleri'yi gece rüyamda gördüm beni korkuttu, niçin beni korkuttu diye bir sual sorarsa buna da cevap verecek miyim?” Sonra anlattı: Süreyya plajında devlet sanatçılarıyla yemek yenmiş, aryalardan sonra bu da söylenmiş. Şarkı eski bir Kazak aşk türküsüymüş." + S +
       "Boran: çocuklar da söylerse ne olacağını sordu. Saffet Gürol (Konya), sıradan: “Burası Meclis olmasaydı ben de aynı şarkıyı söylerdim.” (Gülüşmeler.)" + PR +
       "Boran ikna olmadı. Hükümet ne diyecek?",
       [("Bir türküden ne çıkar.", kurum(1), 7), ("Soruşturulsun.", kurum(-1), 3), ("Radyonun repertuvarı gözden geçsin.", kurum(-1) + pp(5), 4)],
       "Dönem 9, cilt 17, 10. birleşim, 28 Kasım 1952, s. 25-29.")

meclis(6665, "Çekirge Sınırda", "1952.11.17", "1953.1.20", HERH,
       zabit(9, 17, 5, "17 Kasım 1952") + " Soru." + PR +
       "Salâhattin Hüdayioğlu (Maraş): bahardaki çekirge tehlikesini sordu." + S +
       "Tarım Bakanı'nın saydıkları: Amman'daki konferansa katılındı. Ürdün'e 200 ton kepek ve 7 ton ilaç, İran'a 20 ton ilaç gönderildi." + S +
       "Sürüleri asıl durduran: 10-11 Nisan gecesi Diyarbakır'da sıcaklık 25'ten 5 dereceye düştü. Bakan bunu anlatmaya şöyle başladı: “Bir hüsnütesadüf diyelim, Allahın yardımı diyelim;”" + S +
       "Bakan konuşurken salonda elektrik kesildi. (“İşitmiyoruz” sesleri.)" + PR +
       "Gelecek bahar için hazırlık ne olacak?",
       [("İlaç yine komşuya gitsin.", borc(1) + itibar(1), 7), ("Sınırda beklensin.", "", 4), ("Köylü hendek kazmaya çağrılsın.", gecim(1), 4)],
       "Dönem 9, cilt 17, 5. birleşim, 17 Kasım 1952, s. 12-13.")

meclis(6666, "Seksen Beş Metre", "1952.12.3", "1953.2.12", HERH,
       zabit(9, 18, 12, "3 Aralık 1952") + " Soru." + PR +
       "Olay: 19 Kasım 1951 gecesi Devlet Havayolları'nın bir uçağı Kahire'ye inerken tepeye çarptı." + S +
       "Rapor: yükseklik göstergesi yanlış basınca ayarlıydı; uçak sanıldığından 85 metre alçaktaydı. Motorlarda arıza yoktu." + S +
       "Ulaştırma Bakanı: uçağı işletenle denetleyenin aynı idare olduğunu, ayrı bir sivil havacılık dairesinin henüz kurulmadığını söyledi." + S +
       "Hüsamettin Tugaç (Kars): böyle bir düzende sorumlunun hiç bulunamayacağını savundu." + PR +
       "Havacılığı kim denetleyecek?",
       [("Ayrı bir denetim dairesi kurulsun.", kurum(2) + borc(1), 7), ("İdare kendi içinde düzeltsin.", "", 5), ("Gece seferleri dursun.", itibar(-1), 3)],
       "Dönem 9, cilt 18, 12. birleşim, 3 Aralık 1952, s. 7-10.", False)

meclis(6667, "Taşınacak Kasaba", "1953.4.10", "1953.6.15", HERH,
       zabit(9, 21, 66, "10 Nisan 1953") + " Yazılı soru." + PR +
       "Yer: Tavas'ın Kale bucağı; heyelan bölgesinde." + S +
       "Dosyanın geçmişi: taşıma işi 1938'de başladı, 1940'a bırakıldı, para bulunamadı. Valiliğin gönderdiği dosya hükümet konağı yangınında kayboldu. Bölgeye başka iş için gelen bir maden jeoloğu, yerin hemen boşaltılması gerektiğini yazdı." + S +
       "Bu arada: belediye yeni yerde 40 bin metrekare arsa aldı; dükkân ve ev yeri satmaya başladı. Devlet yardımı hâlâ yazışmada." + S +
       "Soran: Ali Çobanoğlu (Denizli)." + PR +
       "Kasaba için ne yapılacak?",
       [("Bu yıl taşınsın.", borc(2) + gecim(-1), 5), ("Yeni yere su gitsin; gerisini kasaba yapsın.", borc(1), 7), ("Yeni rapor istensin.", "", 3)],
       "Dönem 9, cilt 21, 66. birleşim, 10 Nisan 1953, s. 29-30.", False)

meclis(6668, "Depo", "1953.2.9", "1953.4.12", HERH,
       zabit(9, 20, 40, "9 Şubat 1953") + " Soru." + PR +
       "Yer: Trabzon'daki Ayasofya. 1945'te askerî makamlarca alındı; 1949'da akaryakıt deposu yapıldı." + S +
       "Cemal Reşit Eyüboğlu (Trabzon): eski eser içinde, mahalle ortasında yakıt saklanmasının doğru olup olmadığını sordu." + S +
       "Devlet Bakanı: freskleri ve mozaikleri olan bir yapının depo yapılmasının caiz olmadığını kabul etti. Orduya başka bina bulunacağını, yapının birkaç ayda ibadete açılacağını bildirdi." + PR +
       "Yapı ne olacak?",
       [("Ordu çıksın, cami açılsın.", pp(5) + subay(-1), 6), ("Önce yeni depo yapılsın.", borc(1), 5), ("Freskler için müze olsun.", itibar(1) + pp(-5), 4)],
       "Dönem 9, cilt 20, 40. birleşim, 9 Şubat 1953, s. 17-18.", False)

meclis(6669, "Üç Bin İki Yüz Otuz Dört", "1953.5.7", "1953.7.10", HERH + var_ust("t45_sehir", 20),
       zabit(9, 22, 78, "7 Mayıs 1953") + " Soru." + PR +
       "Yusuf Karslıoğlu (Yozgat): 1930 tarihli Belediye Kanunu'nun dilenciliği önleme görevini hatırlattı; yirmi iki yıldır yapılmadığını söyledi." + S +
       "İçişleri Bakanı'nın sayımı: 1950'den beri İstanbul'da 3.234 dilenci toplandı. 146'sı mahkemeye verildi. 178'i Darülaceze'ye ve hastanelere yatırıldı. 1.690'ı memleketine, 1.220'si ailesine gönderildi." + S +
       "Sonuç: dilencilik bitmedi. Belediyelerin parası yetmiyor." + PR +
       "Dilenciliğe karşı ne yapılacak?",
       [("Toplansın, memleketine gönderilsin.", "", 5), ("Her büyük şehre bir darülaceze.", gecim(-1) + borc(1), 6), ("Önce iş bulunsun, sonra yasaklansın.", gecim(-1) + borc(1) + pp(-5), 5)],
       "Dönem 9, cilt 22, 78. birleşim, 7 Mayıs 1953, s. 16-18.", False)

meclis(6670, "İmeceye Gelmeyenler", "1952.12.15", "1953.2.18", DPH,
       zabit(9, 18, 17, "15 Aralık 1952") + " Yazılı soru." + PR +
       "Olay: Buldan'ın bir köyünde yol onarımı için imece çağrıldı. Yirmi beş kişi gelmedi. Köy ihtiyar meclisi on üçünden onar lira ceza aldı, on ikisini affetti." + S +
       "Hamdi Orhon (Trabzon): ceza yiyenlerin Halk Partili, affedilenlerin Demokrat Partili olduğunu ileri sürdü." + S +
       "İçişleri Bakanlığı'nın cevabı: partiden söz etmedi. Yirmi beşi de özür bildirmediği hâlde yalnız on üçüne ceza verildiğini, tutanak tutulmadığını kabul etti. Muhtar ve üyeler için yargılama kararı verildi." + PR +
       "Köy için ne yapılacak?",
       [("Cezalar geri verilsin.", kurum(1), 6), ("Muhtar yargılansın.", kurum(1) + pp(-5), 6), ("İmece kalksın, yolu devlet yapsın.", borc(1) + gecim(-1), 4)],
       "Dönem 9, cilt 18, 17. birleşim, 15 Aralık 1952, s. 42-43.", False)

meclis(6671, "Boş Sağlık Evi", "1953.5.22", "1953.7.25", HERH,
       zabit(9, 22, 86, "22 Mayıs 1953") + " Yazılı soru." + PR +
       "Naci Altuğ (Trabzon): Yomra'nın bir mevkiine dört yıl önce sağlık evi yapıldı. Memuru alınınca yerine kimse gelmedi. Bucak merkezine bir yıl önce verilen ebe de dört ay önce alındı." + S +
       "Anlattığı: yol olmadığı için hastalar sırtta taşınıyor; doğumlarda ölenler oluyor." + S +
       "Durum: bina duruyor. Hizmet bir kişiye bağlı." + PR +
       "Önce hangisi?",
       [("Hemen bir ebe ve bir memur gitsin.", gecim(-1), 7), ("Ebe okulları çoğalsın; bina sonra.", borc(1) + kurum(1), 6), ("Önce yol.", borc(1), 4)],
       "Dönem 9, cilt 22, 86. birleşim, 22 Mayıs 1953, s. 36-37.", False)


# ---- Yedinci parti: Kasım 1954 - Ocak 1958 (T54, T55, T56, T57, T58). Çoğu partiden bağımsız (HERH); bakan adı yok, özel kişi ve yayınevi adı yok.
# T55-03 ve T55-09'un kesin sonucu okunmadı: "kabul edildi" ya da "düştü" yazılmadı. T56-01 (toplantı kısıtı bayrağı yok) ve T56-04 yazılmadı.
meclis(6672, "Dönenler", "1954.12.20", "1955.2.20", HERH,
       zabit(10, 3, 19, "20 Aralık 1954") + " Soru." + PR +
       "Devlet Bakanı'nın sayıları: İskân Kanunu'yla Tunceli'den batıya 3.380 aile gönderildi. 1947 kanunundan sonra 1.374'ü döndü. Verilenler: 11.259 dönüm toprak, 319 çift hayvanı, 64 pulluk, 907 kilo çivi; 299 aileye biner lira." + S +
       "Fethi Ülkü (Tunceli): dosyaların çoğunun beklediğini, sekiz kazanın yalnız birinde iskân memuru bulunduğunu söyledi. Dönenlerin yol kavşağındaki mağaralarda yaşadığını anlattı: “Hattâ bu insanlar arasında mağarayı bölüşememekten mütevellit kavgalar bile olmaktadır.”" + S +
       "Okuduğu köylü mektubundan: “Ben şark'tan garba garptan şarka taşınmakla coluğumla çocuğumla sürünmekteyim.”" + S +
       "Gereken para, Ülkü'ye göre: iki buçuk milyon lira." + PR +
       "Dönenler için ne yapılacak?",
       [("Para bir defada verilsin.", gecim(-1) + borc(1) + kurum(1), 6), ("Önce memur ve komisyon gitsin.", kurum(1), 6), ("Yıllara yayılsın.", "", 4)],
       "Dönem 10, cilt 3, 19. birleşim, 20 Aralık 1954, s. 5-7.")

meclis(6673, "Yirmi İki Kaza", "1955.1.5", "1955.3.5", HERH,
       zabit(10, 4, 23, "5 Ocak 1955") + " Soru." + PR +
       "Sayı: 1954'te 22 tren kazası. 33 ölü, 76 yaralı." + S +
       "Ulaştırma Bakanı: yükün 1938'deki 5 milyardan 14 milyar ham ton-kilometreye çıktığını, tek hatta günde kırk tren geçtiğini, emniyet tesislerinin ihalesine yeni başlandığını söyledi. Sorumlu tutulan 35 demiryolcuyu saydı." + S +
       "Bahadır Dülger (Erzurum): “Bizim karşımıza yol çavuşunu, makasçıyı, yağcıyı çıkarmasın.” Alınan motorlu trenlerin, hatların taşıyamayacağı ağırlıkta olduğunun iki yıl sonra anlaşıldığını anlattı. Kazaları olağan mı sayacağız, diye sordu. (“Öyle şey yok” sesleri.)" + PR +
       "Demiryolunda önce ne yapılacak?",
       [("İşaret sistemi kurulsun.", borc(2) + kurum(1), 7), ("Sefer sayısı azalsın.", gecim(1), 4), ("Sorumlular mahkemeye verilsin.", "", 4)],
       "Dönem 10, cilt 4, 23. birleşim, 5 Ocak 1955, s. 6-10.")

meclis(6674, "Kaftan", "1955.1.14", "1955.3.15", HERH,
       zabit(10, 4, 27, "14 Ocak 1955") + " Soru." + PR +
       "Olay: 1953'te Paris'teki Türk sanatı sergisine 410 parça gönderildi. Dönüşte eksik çıkmadı. İki kaftan hafif, bir entari ile bir kaftan ağırca yıpranmış; bir topuzun taşlı parçası ve bir balta sapının sedefleri düşmüş. Bilirkişi kötü paketlemeyi ve sarsıntıyı gösterdi." + S +
       "Turhan Akarca (Muğla), konuyu müzelere getirdi: uzman yok, fiş yok; binalar medrese ve saray; ışık ve ısı denetimsiz. “Bizde müzecilik, daha ziyade bekçilik mânasına gelir, eserlerin muhafızlığından ibarettir.” (“Bravo” sesleri.)" + PR +
       "Müzeler için ne yapılacak?",
       [("Müzeci yetiştirilsin.", kurum(1) + borc(1), 7), ("Eserler bir daha yurt dışına çıkmasın.", itibar(-1), 4), ("Vitrinler ve depolar yenilensin.", borc(1), 5)],
       "Dönem 10, cilt 4, 27. birleşim, 14 Ocak 1955, s. 3-8.")

meclis(6675, "Gazetedeki Ad", "1955.2.16", "1955.4.15", HERH,
       zabit(10, 5, 41, "16 Şubat 1955") + " Soru." + PR +
       "Konu: gazeteler saldırıya uğrayan kadınların ve çocukların adını, adresini yazıyor." + S +
       "Edibe Sayar (Zonguldak): yasaklanmasını istedi; Basın Kanunu'na ek bir teklif verdi. Küçük yaştaki mağdurun adının yazılması için: “o çocuğu küçük yaşta, henüz hayata atılmadan mânen öldürmek demektir” (“Bravo” sesleri, alkışlar.)" + S +
       "Adalet Bakanı: görüşünü komisyonda açıklayacağını söyledi." + PR +
       "Hüküm ne kadar geniş olacak?",
       [("Yalnız mağdurun adı yasaklansın.", kurum(1), 7), ("Gazeteciler kendi kuralını koysun.", "", 5), ("Fırsat bu: geniş bir yasak çıksın.", kurum(-2) + pp(5), 3)],
       "Dönem 10, cilt 5, 41. birleşim, 16 Şubat 1955, s. 6-7.")

meclis(6676, "Elli Dört", "1955.3.25", "1955.5.25", HERH,
       zabit(10, 6, 55, "25 Mart 1955") + " Soru." + PR +
       "Olay: Zonguldak'ta grizu patladı. 54 işçi öldü, 19'u yaralandı." + S +
       "Ödenen: kanun aylığın yüzde otuzunu gelir bağlıyor, cenaze için 75 lira veriyor. İşletmenin, Amele Birliği'nin, Kızılay'ın ve sendikaların katkısıyla aile başına 1.700 lira." + S +
       "İşletmeler Bakanı: mahkeme bakmadan kusur hakkında konuşmadı. Üretimdeki bir aylık aksamanın son on günde kapatıldığını bildirdi." + S +
       "Fethi Ülkü (Tunceli): birkaç işçiye bir grizu lambası düştüğünü, duran vantilatörü anlattı. Yetkililerin, Almanya ocaklarında kaza oranı daha yüksek, dediğini aktardı: “Bu, bir bakımdan küçük bir tesellidir.”" + PR +
       "Ocaklar için ne yapılacak?",
       [("Ocaklar havalandırılsın.", borc(2) + gecim(-1), 7), ("Ailelere gelir bağlansın, üretim sürsün.", borc(1), 5), ("Sendika denetime katılsın.", kurum(2) + pp(-10), 4)],
       "Dönem 10, cilt 6, 55. birleşim, 25 Mart 1955, s. 5-8.")

meclis(6677, "Altın Çay Takımı", "1955.3.28", "1955.5.28", HERH,
       zabit(10, 6, 56, "28 Mart 1955") + " Soru." + PR +
       "Geçmiş: savaşta İstanbul'dan Ankara'ya taşınan iki sandık saray eşyası Meclis sığınağında mühürlü duruyordu. İstanbul'a gönderilince mühür, ilgili komisyona haber verilmeden açıldı." + S +
       "Ali Yeniaras (Kars): “muayene neticesinde bir çay takımı, altın olduğu halde, gümüş olarak tesbit ettirilmiş” Biçilen değer: 4.000 lira. Darphane'den gelen uzmanlar takımın altın olduğunu saptadı. Kimseyi suçlamadığını, ihmalin kötüye gidebileceğini söyledi." + S +
       "Başkanlık: konunun önceden cevaplandığını bildirdi. (“Bunlar eski lâflar, o bitti” sesleri.)" + PR +
       "Sandıklar ne olacak?",
       [("Baştan sayım yapılsın.", kurum(1), 7), ("Müzeye devredilsin.", kurum(1) + itibar(1), 5), ("Uzatılmasın; yeniden mühürlensin.", "", 3)],
       "Dönem 10, cilt 6, 56. birleşim, 28 Mart 1955, s. 4-6.")

meclis(6678, "Hayat mı, Kitap mı?", "1955.4.13", "1955.6.15", HERH + MUKSIZ,
       zabit(10, 6, 63, "13 Nisan 1955") + " Kanun teklifi." + PR +
       "Sayı: Medeni Kanun'dan beri dört af kanunuyla 5.744.259 doğum sonradan kaydedildi. Beşinci teklif, evli erkeğin başka kadından olan çocuğunu da babaya kaydediyor." + S +
       "Hamid Şevket İnce (Erzurum): “Hayatla kitap karşı karşıyadır. Biri realitedir, biri kitaptır.”" + S +
       "Turan Güneş (Kocaeli): “İnce üstadımız, kitap mı, vâkıa mı, diyorlar. Tabiî, kitap. Kitap olmasa idi Yüksek Meclis kanun yapar mı idi?” Sonra: “şimdi bu memleketin kadınlarını ne yapıyorsunuz arkadaşlar? O çocuğun anası bu memlekette neden haklarından istifade etmiyor?” (Alkışlar.)" + PR +
       "Senin grubun ne diyecek?",
       [("Çocuklar kaydedilsin.", gecim(-1), 6), ("Kaydedilsin; anneye de hak tanınsın.", kurum(2) + pp(-10), 5), ("Önce köye nüfus memuru.", kurum(1) + borc(1), 5)],
       "Dönem 10, cilt 6, 62-65. birleşimler, Nisan 1955. Birinci madde komisyona döndü; Aralık 1955'te henüz gelmemişti.")

meclis(6679, "On Bir Hayvanlık Yer", "1955.4.16", "1955.6.20", HERH,
       zabit(10, 6, 63, "13 Nisan 1955") + " Soru." + PR +
       "Sağlık Bakanı'nın sayıları: belediyeler 1953'te 183.883, 1954'te 239.171 başıboş köpek öldürdü. Aşı istasyonu 96'dan 153'e çıktı." + S +
       "Agâh Erozan (Bursa), gözlem yerlerini gezmiş: “İstanbul'da 11 hayvanlık bir müşahedehane vardır. 12 hayvan gelecek olsa bunu müşahede altına almak mümkün değildir.” Ankara'da 15 hayvanlık yer var; aradaki kafes kırık." + S +
       "Anlattığı: kuduz aşısı yapan uzman muayenehane açamıyor, maaşından başka geliri yok. Elazığ'daki kuduz kurumuna doktor bulunamadı. (Alkışlar.)" + PR +
       "Laboratuvarda kim çalışacak?",
       [("Laboratuvar tazminatı verilsin.", borc(1) + kurum(1), 7), ("Mecburi hizmetle doldurulsun.", kurum(-1), 4), ("İş belediyelere yüklensin.", "", 3)],
       "Dönem 10, cilt 6, 63. birleşim, 13 Nisan 1955, s. 3-6.")

meclis(6680, "Yirmi Üç Kuruş", "1955.11.23", "1956.1.15", HERH + var_ust("t45_hard", 20),
       zabit(10, 8, 5, "23 Kasım 1955") + " Soru." + PR +
       "Olay: beş altı cezaevinde birbiri ardınca isyan çıktı; ölen oldu." + S +
       "Adalet Bakanı: sebep olarak kumarın, uyuşturucunun ve mahkûmların işlettiği kantinlerin yasaklanmasını gösterdi." + S +
       "İbrahim Us (Kars): sebebin açlık olduğunu söyledi. “Peynirin kilosu yedi liradır. Böyle bir memlekette 23 kuruş karın doyurur mu?” (“Bununla alâkası yok” sesleri.) Gardiyanın küçük bahşişlere muhtaç kaldığını; bakanlığın genelgeyi ve hâkim raporlarını gizli diye vermediğini anlattı." + PR +
       "Yirmi üç kuruş mahkûmun günlük yiyecek parasıdır. Cezaevleri için ne yapılacak?",
       [("Yiyecek parası artsın.", borc(1) + kurum(1), 7), ("Sıkı disiplin.", kurum(-1), 4), ("Müfettiş raporu Meclis'e açılsın.", kurum(2) + pp(-10), 4)],
       "Dönem 10, cilt 8, 5. birleşim, 23 Kasım 1955, s. 10-13.")

meclis(6681, "Ot Yok", "1955.11.26", "1956.2.1", HERH,
       zabit(10, 8, 5, "23 Kasım 1955") + " Soru." + PR +
       "Yer: Kars. Kuraklık otlağı yaktı. Köylü hayvanını satmak istedi, alıcı bulamadı." + S +
       "Mehmet Hazer (Kars): valiliğin halkı zengin bulduğunu, yardıma gerek görmediğini söyledi. İstedikleri: et kombinası hemen alım yapsın; ordu kavurma alsın; devlet hayvanlarının yemi başka yerden gelsin." + S +
       "Hükümetin bildirdikleri: arpa ve tohum dağıtıldı. Sınır kapısından 110 bin koyun ve on bin sığır ihracına izin verildi. Iğdır'dan 500 ton ot gönderildi." + PR +
       "Kars'a hangi çare?",
       [("Kombina pahalıya alsın.", gecim(-1) + borc(1), 6), ("Yem ve ot gönderilsin.", gecim(-1) + borc(1), 6), ("Vali haklı; beklensin.", gecim(1), 3)],
       "Dönem 10, cilt 8, 5. birleşim, 23 Kasım 1955, s. 13-15.", False)

meclis(6682, "Muhtarın Hutbesi", "1955.2.21", "1955.4.20", HERH,
       zabit(10, 5, 45, "21 Şubat 1955") + " Diyanet bütçesi." + PR +
       "Kemal Özçoban (Afyon), avukatlığından bir dava anlattı. 1945, bir köy: halk muhtardan yana olanlar ve olmayanlar diye ikiye ayrılmış. Cuma günü bir taraf caminin sağında, öteki solunda oturuyor." + S +
       "İmamın basılı hutbeye eklediği: “İyi geçinenler gül bahçesindeki güllere benzer.” Sola dönüp: “geçinmiyenler de pıtrak tarlasındaki dikenlere benzerler, ki sizin gibi diyor.” Sonunda: “Kötü geçinenler de meşe odununa benzerler. Meşe odunundan ise pelit çıkar, sizin gibi...” (Üç kez gülüşmeler.)" + S +
       "Cemaat imamı dışarı çıkardı; mahkûm oldu. Salondan: muhtar tarafında, muhtar tarafında!" + PR +
       "Böyle bir köyde hükümet ne yapar?",
       [("Muhtara dokunulmaz.", pp(5), 5), ("İmam değiştirilir.", kurum(1), 7), ("Cemaat affedilir.", "", 4)],
       "Dönem 10, cilt 5, 45. birleşim, 21 Şubat 1955, s. 46.")

meclis(6683, "İnsülin", "1954.11.10", "1955.1.10", HERH + var_ust("t45_borc", 30),
       zabit(10, 2, 2, "10 Kasım 1954") + " Yazılı soru." + PR +
       "Sedat Barı (Seyhan): piyasada insülin ve çocuk maması bulunmadığını, bulunanın çok pahalı olduğunu yazdı. Soru 28 Haziran'da verildi; cevap kasımda geldi." + S +
       "Ekonomi ve Ticaret Bakanlığı'nın cevabı: yıl içinde ilaç için iki kez onar milyon lira döviz ayrıldı. Dağıtım ilaç ithalatçılarının cemiyetine bırakıldı. Yıllık insülin ihtiyacı en çok 300 bin lira. Eylülde ayrıca 57.500 liralık insülin getirildi. Mama için 350 bin lira ayrıldı." + PR +
       "Döviz kimin eliyle dağıtılacak?",
       [("İlaca öncelikli döviz.", gecim(-1) + borc(1), 7), ("Dağıtım hastanelere verilsin.", kurum(1), 6), ("Sırası gelen alır.", "", 2)],
       "Dönem 10, cilt 2, 2. birleşim, 10 Kasım 1954, s. 19-21.", False)

meclis(6684, "Harita", "1954.11.22", "1955.1.25", HERH,
       zabit(10, 2, 7, "22 Kasım 1954") + " Soru." + PR +
       "Şekip İnal (Hatay): ilkokul dördüncü sınıf coğrafya kitabının ikinci baskısına, Hatay'ı sınırın dışında gösteren bir harita eklendiğini sordu." + S +
       "Millî Eğitim Bakanı: Talim ve Terbiye'nin onayladığı ilk nüshada bu haritanın bulunmadığını söyledi. Kitabı derslerden kaldırdığını, yazarlar ve yayıncı hakkında soruşturma açtığını bildirdi." + PR +
       "Onaydan sonra değişen kitap için ne yapılacak?",
       [("Kitap toplansın, yenisi basılsın.", borc(1), 6), ("Her baskı yeniden incelensin.", kurum(1), 7), ("Harita elle düzeltilsin.", "", 3)],
       "Dönem 10, cilt 2, 7. birleşim, 22 Kasım 1954, s. 6-8.", False)

meclis(6685, "Nal Var, Mıh Yok", "1955.5.2", "1955.7.5", HERH,
       zabit(10, 7, 70, "2 Mayıs 1955") + " Soru." + PR +
       "Durum: nal yerli. Nal çivisi dışarıdan geliyor; 1952'de 1.106 ton ithal edildi." + S +
       "Bakanların anlattığı: Yugoslavya'ya ısmarlanan, parası ödenen mal limana kadar geldi; oradaki makamların kararıyla bekletildi. Tüccarın getirdiği 700 ton, karaborsaya kaymasın diye valiliklerdeki veterinerlere dağıttırıldı." + S +
       "Şefik Bakay (Kırklareli): işin Zirai Donatım Kurumu'na verilmesini istemişti; öyle yapıldı." + PR +
       "Mıh nereden gelecek?",
       [("Yerli yapılsın.", borc(1) + kurum(1), 7), ("Kurum dağıtsın.", "", 5), ("Başka ülkeden alınsın.", borc(1), 4)],
       "Dönem 10, cilt 7, 70. birleşim, 2 Mayıs 1955, s. 4-6.", False)

meclis(6686, "İkinci Kış", "1956.11.21", "1957.1.25", HERH,
       zabit(10, 14, 6, "21 Kasım 1956") + " Soru." + PR +
       "Olay: 13-14 Şubat 1956 gecesi Gerze'nin dörtte üçünden çoğu yandı. Meclis özel kanun çıkardı. 4 milyon 800 bin lira bağış toplandı. 919 ev 12 milyon liraya ihale edildi." + S +
       "Kasımda: yalnız 180 evin temeli kazılmış. Plan, kadastro ve ilan yazı götürdü. 67 aile tütün deposunda ve okulda. Evlerin bitişi sözleşmeye göre Şubat 1958." + S +
       "Soran: Haşim Tan (Sinop). Cevaplayan: Bayındırlık Bakanı." + PR +
       "Gerze ikinci kışa nasıl girecek?",
       [("Kışa kadar baraka.", gecim(-1) + borc(1), 7), ("Plan beklensin.", "", 4), ("Halk kendi yapsın, malzeme verilsin.", gecim(-1), 6)],
       "Dönem 10, cilt 14, 6. birleşim, 21 Kasım 1956, s. 8-10.", False)

meclis(6687, "İlaç Var, Markası Yok", "1956.12.24", "1957.2.25", HERH + var_ust("t45_borc", 30),
       zabit(10, 15, 20, "24 Aralık 1956") + " Soru." + PR +
       "Hasan Erdoğan (Kars): antibiyotiğin, kalp ilacının, hormonun, streptomisinin aylarca bulunamadığını sordu." + S +
       "Sayı: yıllık ihtiyaç 20-25 milyon lira. O yıl ayrılan döviz 22 milyonun üstünde." + S +
       "Sağlık Bakanı: darlığın bir bölümünü markaya bağladı. Reçetede yabancı marka yazılıysa eczacı aynı maddenin yerlisini vermiyor. Bir reçetenin izini sürmüş: “Eczanenin camekânında kilolarca kinin ve yüzlerce gram papaverin vardı, ama o şekilde yazıldığı için yok demek mecburiyeti hâsıl oldu.” (“Bravo” sesleri.)" + PR +
       "İlaç darlığına hangi çare?",
       [("Reçeteye madde adı yazılsın.", gecim(-1) + pp(-5), 7), ("Döviz artsın.", gecim(-1) + borc(1), 5), ("Yerli fabrikaya hammadde verilsin.", borc(1) + kurum(1), 5)],
       "Dönem 10, cilt 15, 20. birleşim, 24 Aralık 1956, s. 5-8.")

meclis(6688, "Camın Arkasından", "1957.1.28", "1957.3.30", HERH,
       zabit(10, 16, 31, "28 Ocak 1957") + " Soru." + PR +
       "Geçmiş: Meclis 1951'de Elazığ Cüzzam Hastanesi'nin şehirden taşınmasına karar vermişti." + S +
       "Sağlık Bakanı: yeni ilaçlarla hastaların ayaktan iyileşebildiğini, tecrit anlayışının değiştiğini, hastalığın eskisi gibi korkunç sayılmadığını söyledi." + S +
       "Ömer Faruk Sanaç (Elazığ): “Bu doktor arkadaş hastaları birkaç camın arkasından muayene etmektedir.” Sözünü ettiği, hastanenin başındaki doktor. Halkın korkusunun sözle geçmeyeceğini savundu." + PR +
       "Hastane ne olacak?",
       [("Uzağa taşınsın.", borc(1) + pp(5), 5), ("Dispanser açılsın, hasta evine gitsin.", gecim(-1) + pp(-5), 6), ("Önce doktorlar eğitilsin.", kurum(1), 6)],
       "Dönem 10, cilt 16, 31. birleşim, 28 Ocak 1957, s. 5-8.")

meclis(6689, "Dördüncü Grup", "1958.1.10", "1958.3.15", HERH + var_ust("t45_sehir", 20),
       zabit(11, 1, 23, "10 Ocak 1958") + " Soru." + PR +
       "Sayı: 965 şehir okulundan 24'ü üçlü, İstanbul'daki 4'ü dörtlü öğretim yapıyor." + S +
       "Selim Soley (Ankara), günün son grubuna giren altı yaşındaki çocuk için: “40 dakikalık 4 ders 160 devamlı dakika okuyup bu kış kıyamette yatsıdan tam bir saat sonra evine döner.” Altındağ'daki bir ilkokul için: “Bodrumun dibinde, pençeresiz bir yerde, elektrikle okuyorlar. Ankara'nın bu kadar haşmetine, bu kadar basit bir mektep yakışır mı?”" + S +
       "Millî Eğitim Bakanı: dörtlü öğretimin gün aşırı olduğunu, yalnız İstanbul'da her yıl 12-15 bin öğrenci arttığını, çocuğu sokakta bırakmaktansa bunu seçtiklerini söyledi. (Alkışlar, gürültüler.)" + PR +
       "Şehir okulları için ne yapılacak?",
       [("Okul yapılsın.", borc(2) + gecim(-1), 7), ("Üçlü öğretim sürsün.", "", 4), ("Boş devlet binaları okula verilsin.", kurum(1), 6)],
       "Dönem 11, cilt 1, 23. birleşim, 10 Ocak 1958, s. 6-9.")

meclis(6690, "Yüz Altmış Altı", "1955.2.18", "1955.4.20", HERH + _b("t45_korede"),
       zabit(10, 5, 41, "16 Şubat 1955") + " Soru." + PR +
       "Sabri Dilek (Trabzon): gazetelerin, yüz Türk askerinin Çin'in elinde olduğunu yazdığını sordu." + S +
       "Dışişleri Bakanı: listedeki esirlerin geri verildiğini, 166 askerden haber alınamadığını, bir kısmının esir olabileceğini söyledi. Birleşmiş Milletler Genel Sekreteri Pekin'e gitmeden önce künyeleri kendisine verilmiş; sonuç çıkmamış." + PR +
       "Haber alınamayan askerler için ne yapılacak?",
       [("Birleşmiş Milletler'den yeniden istensin.", itibar(1), 6), ("Ailelere aylık bağlansın.", borc(1) + gecim(-1), 7), ("Resmen şehit ilan edilsinler.", subay(1), 3)],
       "Dönem 10, cilt 5, 41. birleşim, 16 Şubat 1955, s. 7-8.", False)

meclis(6691, "Demokrasimizin Resmi", "1956.12.7", "1957.2.5", DPH,
       zabit(10, 15, 13, "7 Aralık 1956") + " Soru." + PR +
       "Ahmet Bilgin (Kırşehir), Karadeniz gezisini anlattı: Çorum'a 25 kilometre kala polis karşılamış; kahve içtikleri masanın dibine kadar sokulmuş. Gazeteci fotoğraf çekince bir memur kaçmış, öteki yüzünü şapkasıyla örtmüş." + S +
       "Osman Bölükbaşı'nın o memura söylediği, Bilgin'in aktarmasıyla: “Ayıpsa niçin bizi takibediyorsun? Eğer ayıp değilse yüzünü niçin şapka ile kapatıyorsun?” Fotoğraf gazetede şu sözle çıktı: “Bölükbaşı, bu resmin altına «Demokrasimizin resmi» yazılsın, dedi.”" + S +
       "Bilgin hocalıktan gelen bakana yüklenirken Bölükbaşı, yerinden: “Hocadır, fazla incitme Ahmet Bey.” (Gülüşmeler.)" + PR +
       "Muhalefet gezilerinde polis ne yapacak?",
       [("Takip bırakılsın.", kurum(2) + pp(-10), 5), ("Siviller daha iyi gizlensin.", kurum(-1), 5), ("Fotoğraf çekmek yasaklansın.", kurum(-2) + pp(5), 3)],
       "Dönem 10, cilt 15, 13. birleşim, 7 Aralık 1956, s. 17-20.")

meclis(6692, "Depo Yarım", "1957.1.14", "1957.3.15", HERH + "country_exists = EGY\n",
       zabit(10, 16, 25, "14 Ocak 1957") + " Soru." + PR +
       "Sebep: Süveyş Kanalı kapandı, boru hatlarının bir bölümü yıkıldı. Petrol Ümit Burnu'ndan geliyor; yol üç katına çıktı." + S +
       "Stok, Kasım 1956 başı, ton: benzin 9 bin, gaz 7 bin, motorin 8 bin. Bir önceki kasımda satılan: 30 bin, 26 bin, 36 bin." + S +
       "Devlet Bakanı: dağıtım komitesi kurulduğunu, tarlaya ve şehirlerarası taşımaya öncelik verildiğini bildirdi. Fransa'nın otomobile ayda 20-30 litre verdiğini örnek gösterdi." + S +
       "Fethi Çelikbaş (Burdur): stokun baştan düşük tutulduğunu, tedbirin geç geldiğini söyledi." + PR +
       "Eldeki yakıt önce kime?",
       [("Önce traktör.", gecim(-1), 6), ("Önce fabrika ve kamyon.", borc(-1) + gecim(1), 5), ("Önce evlerin gazı.", gecim(-1) + borc(1), 5)],
       "Dönem 10, cilt 16, 25. birleşim, 14 Ocak 1957, s. 13-15.", False)


# ---- Sekizinci parti: Haziran 1958 - Mayıs 1960 (T58-02..09, T59-40..50, T60-01..09). Çoğu HERH. Öğretmenin, müteahhidin, firmanın adı yok.
# T58-02: ölü sayısı tutanakta yok, yazılmadı; alıntılar üç ayrı oturumdan. T59-49: iki miktar iki tarafın iddiası. T59-43: ölüm sebebi mebusun anlattığı.
meclis(6693, "Emzik", "1958.6.6", "1958.8.5", HERH + var_ust("t45_borc", 30),
       zabit(11, 4, 77, "6 Haziran 1958") + " Soru." + PR +
       "Sağlık Bakanı: beş ayda 10 milyon şişe antibiyotik dağıtıldığını, darlığın suni olduğunu söyledi. Kişi başına düşen şişeyi hesapladı. (Sağdan “nerede, hani” sesleri, gülüşmeler.)" + S +
       "Vahap Dizdaroğlu (Mardin): sınır illerinde streptomisinin Suriye'den kaçak geldiğini, kat kat pahalıya satıldığını anlattı. “Memlekette yalnız antibiyotikler değil, ben kendi çocuğuma dahi emzik bulamıyorum.” Dövizin aspirin ve öksürük şurubu hammaddesine gittiğini söyledi: “Bugün ağzına kadar dolu olarak gördüğünüz eczaneler birer parfümeri mağazasından başka bir şey değildir.”" + PR +
       "İlaç için ne yapılacak?",
       [("Döviz antibiyotiğe ayrılsın.", gecim(-1) + borc(1), 7), ("Yerli üretici desteklensin.", borc(1) + kurum(1), 6), ("Darlık yok, densin.", gecim(1), 2)],
       "Dönem 11, cilt 4, 77. birleşim, 6 Haziran 1958, s. 14-16.")

meclis(6694, "Gemiyi Kim Durdurabilirdi?", "1958.6.13", "1958.8.15", HERH,
       zabit(11, 4, 80, "13 Haziran 1958") + " Sorular." + PR +
       "Olay: 1 Mart 1958'de İzmit Körfezi'nde Üsküdar vapuru battı. Nusret Safa Coşkun (Erzincan) on iki soru hazırladı." + S +
       "Ulaştırma Bakanı: uyarı kaptanlara bildirilmişti. “Ancak havanın muhtemel muhalefetine dayanarak liman reislerinin gemilerin hareketlerine müdahale edebileceklerine dair mevzuatta bir hüküm mevcut değildir.”" + S +
       "Bakanın anlattığı: kızı da o vapura binecek olan bir deniz binbaşısı askerî telefonla jandarmayı aradı, öğrencilerin bindirilmemesini istedi. Hat kapandı; haber ulaşmadı." + S +
       "Coşkun, “boşalsın” diye seslenen bir mebusa: “Bu ihmalleri, tedbirsizlikleri takibetmezsek İzmit'te vapur batar, burada da Sergi Sarayı çöker!” (Sağdan alkışlar.)" + PR +
       "Bundan sonrası için ne yapılacak?",
       [("Liman reisine durdurma yetkisi verilsin.", kurum(2), 7), ("Eski gemiler hizmetten çekilsin.", borc(1) + gecim(1), 5), ("Meclis soruşturması açılsın.", kurum(2) + pp(-10), 4)],
       "Dönem 11, cilt 4, 77, 80 ve 83. birleşimler, 6-20 Haziran 1958.")

meclis(6695, "Petrol Vagonları", "1958.6.20", "1958.8.25", HERH,
       zabit(11, 4, 83, "20 Haziran 1958") + " Soru." + PR +
       "Olay: Batman istasyonunda beş çocuk bir kazada öldü. Petrol yüklü vagonlar kasabanın yanı başında bekliyor." + S +
       "Ulaştırma Bakanı'nın bildirdikleri: istasyonla mahalle arasına duvar çekilecek. Üst geçitten kibrit ve sigara atılır diye alt geçit yapılacak. Masraf 250 bin lira; payını ödeyemeyen belediyenin yükünü de Demiryolları üstlenecek. Dolu vagonun başında bir bekçi duracak." + S +
       "Mehmet Ali Arıkan (Mardin): vagonların komşu istasyonda bekletilmesini önerdi. İki taraf birbirine teşekkür etti." + PR +
       "İstasyon için hangisi?",
       [("Alt geçit ve duvar.", borc(1), 7), ("Vagonlar komşu istasyonda beklesin.", "", 6), ("Bekçiyle idare edilsin.", "", 2)],
       "Dönem 11, cilt 4, 83. birleşim, 20 Haziran 1958, s. 11-12.", False)

meclis(6696, "Radyoyu Dinlemeyenler Derneği", "1959.2.4", "1959.4.5", DPH,
       zabit(11, 7, 33, "4 Şubat 1959") + " Yazılı soru." + PR +
       "Olay: İstanbul'da, ajans haberlerini ve partizan yayını dinlemeyeceğine söz verenler bir dernek kurdu. Tüzüğünü 1 Aralık 1958'de valiliğe verdi. Tüzüğe göre üyelere tıbbi ve psikolojik yardım da yapılacak. Sulh ceza hâkimi 3 Aralık'ta faaliyeti durdurdu." + S +
       "Soran: İbrahim Saffet Omay (Ankara)." + S +
       "İçişleri Bakanı'nın yazılı cevabı, derneğin amacı için: “şahsiyete bağlı tabiî hak ve hürriyetlerden olan radyo dinleme serbestisini takyit ve men'e müteveccih”" + PR +
       "Dernek ne olacak?",
       [("Kapalı kalsın.", kurum(-1), 5), ("Bırakılsın; dinlemesinler.", kurum(1), 6), ("Muhalefete radyoda saat verilsin.", kurum(2) + pp(-10), 4)],
       "Dönem 11, cilt 7, 33. birleşim, 4 Şubat 1959, s. 16.")

meclis(6697, "Gasp mı, Soygun mu?", "1958.12.12", "1959.2.15", HERH,
       zabit(11, 6, 14, "12 Aralık 1958") + " Soru." + PR +
       "Mehmet Ali Arıkan (Mardin): 1954'ten beri Mardin yollarındaki silahlı soygunları sordu." + S +
       "İçişleri Bakanı: “gasp” sayılarını verdi; önce yedi, sonra üç vaka." + S +
       "Arıkan: soygunla gaspın ayrı şeyler olduğunu söyledi, soyulan yerleri saydı. Omzunda makineli tabancayla köy köy dolaşan eski bir valinin sebepsiz alındığını, yerine vekâleten bakıldığını, birçok kaymakamlığı jandarma çavuşlarının yürüttüğünü anlattı. (Soldan konuşmalar.)" + PR +
       "Mardin yolları için ne yapılacak?",
       [("Sert bir vali gitsin.", kurum(-1) + pp(5), 4), ("Boş kaymakamlıklar doldurulsun.", kurum(2) + borc(1), 7), ("Yollara karakol kurulsun.", borc(1), 5)],
       "Dönem 11, cilt 6, 14. birleşim, 12 Aralık 1958, s. 4-5.", False)

meclis(6698, "Çay Vesikayla", "1958.12.19", "1959.2.20", HERH + var_ust("t45_hard", 20),
       zabit(11, 6, 17, "19 Aralık 1958") + " Soru." + PR +
       "Halim Ateşalp (Sivas): Sivas'ta ve doğu illerinde çay yokluğunun ve vesikanın ne zaman biteceğini sordu." + S +
       "Gümrük ve Tekel Bakanı'nın sayıları: tüketim 1950'de 1.741.000 kilo; şimdi yedi milyona yakın. Yerli üretim 207 tondan 3.500 tona çıktı. Ankara'da günlük satış iki üç tondan bir ara on tona fırladı. Dağıtımı valilere bırakan yazı 1955'te gitti; sınırlama 1 Aralık 1958'de kaldırıldı." + PR +
       "Çay için ne yapılacak?",
       [("Vesika kalksın.", gecim(-1), 6), ("Doğuya fazladan gönderilsin.", gecim(-1) + borc(1), 6), ("Rize'ye yeni çaylık açılsın.", borc(1) + kurum(1), 6)],
       "Dönem 11, cilt 6, 17. birleşim, 19 Aralık 1958, s. 6-7.", False)

meclis(6699, "Kasaplar Bankası", "1959.1.9", "1959.3.10", HERH + var_ust("t45_hard", 20),
       zabit(11, 6, 22, "9 Ocak 1959") + " Soru." + PR +
       "Ticaret Bakanı: et darlığını tüketimin artmasına, güneye hayvan kaçağına ve şap hastalığına bağladı. Kuzu kesimini sınırladıklarını, soğuk depoda stok kurduklarını, meselenin kesin çözüldüğünü söyledi." + S +
       "Dursun Akçaoğlu (Çankırı): sabah yedide kuyruğa girip öğleden sonra eli boş dönenleri anlattı. Sonra bir gazete karikatürünü tarif etti: kalabalığın önünde bir Kasaplar Bankası; hesap açtırana et veriyor. (Soldan gülüşmeler.)" + S +
       "23 Ocak: Bakan aynı cevabı yineledi." + PR +
       "Et kuyruğuna hangi çare?",
       [("Kuzu kesimi sınırlı kalsın.", "", 5), ("Et stoku büyüsün.", gecim(-1) + borc(1), 6), ("Kasap serbest bırakılsın.", gecim(1) + kurum(1), 4)],
       "Dönem 11, cilt 6, 22. birleşim, 9 Ocak 1959, s. 9-11.", False)

meclis(6700, "Sök İndir", "1959.2.13", "1959.4.10", HERH,
       zabit(11, 7, 37, "13 Şubat 1959") + " Soru." + PR +
       "Emin Soysal (Maraş): Ankara'da Atatürk Bulvarı'nın kaç kez sökülüp yapıldığını sordu." + S +
       "İmar ve İskân Bakanı: bir kez yapıldığını, 1,5 milyon lira tuttuğunu söyledi. Araç sayısı 6.387'den 20.463'e çıktığı için yol genişletilmiş. Yirmi milyonluk söylentiyi yalanladı." + S +
       "Soysal, kendi gördüğünü saydı: önce elektrik unutulmuş, sonra telefon, sonra su borusu. Her seferinde asfalt yeniden sökülmüş. “Ama iş hesapsız kitapsız başlamış sök indir, sök indir..” (Soldan “Plânsız iş olur mu?” sesleri.)" + S +
       "Bayındırlık belediyeyi, belediye Bayındırlığı gösteriyor." + PR +
       "Bulvar için ne yapılacak?",
       [("Daireler tek plana bağlansın.", kurum(2), 7), ("Önce asfalt bitsin.", borc(1), 4), ("Müfettiş gitsin.", kurum(1), 5)],
       "Dönem 11, cilt 7, 37. birleşim, 13 Şubat 1959, s. 10-13.")

meclis(6701, "Kuyruk", "1959.2.16", "1959.4.15", HERH + var_ust("t45_hard", 20),
       zabit(11, 7, 37, "13 Şubat 1959") + " Soru." + PR +
       "Emin Soysal (Maraş), anlattı: bir öğretmen o gün dükkân dükkân dolaşmış; et kuyruğunda iki buçuk saate yakın beklerken güneş çarpmış; evinde beyin kanamasından ölmüş. Dünya savaşlarında bile kuyrukta böyle ölen olmadığını söyledi. “Bu, sizin kuyruklu iktisat devrinizde olmuştur.”" + S +
       "Ölüm anlatılırken: soldan gülüşmeler. Bir mebus, yerinden: Devlet Tiyatrosuna git." + S +
       "Ticaret Bakanı: “Şimdiye kadar kuyruğun öldürücü olduğunu iddia eden olmamıştır.” Dünyanın her yerinde kuyruk bulunduğunu ekledi." + PR +
       "Ölümün sebebi mebusun anlattığıdır. Hükümet ne diyecek?",
       [("Başsağlığı dilensin, kuyruk konuşulsun.", kurum(1), 7), ("Karneye geçilsin.", gecim(-1) + pp(-10), 4), ("İddia reddedilsin.", kurum(-1), 3)],
       "Dönem 11, cilt 7, 37. birleşim, 13 Şubat 1959, s. 12-14.")

meclis(6702, "Basılmamış Roman", "1959.2.20", "1959.4.20", HERH,
       zabit(11, 7, 40, "20 Şubat 1959") + " Yazılı soru." + PR +
       "Olay: Bedii Faik'in “Tekelonya Cumhuriyeti” adlı romanı Dünya gazetesinde 11 Mayıs 1958'de başlayacaktı. Bir gece önce savcı, yazarı ve sorumlu müdürü makamına çağırdı." + S +
       "Soran: Bülent Ecevit (Ankara)." + S +
       "Savcının yazdığı: yayını yasaklamadı, yalnız bilgi istedi." + S +
       "Adalet Bakanı'nın cevabı: yayımlanmamış bir eser için böyle çağırmanın kanuna uymadığını kabul etti." + PR +
       "Savcı için ne yapılacak?",
       [("Savcı uyarılsın.", kurum(2) + pp(-5), 6), ("Görmezden gelinsin.", kurum(-1), 5), ("Roman basılsın; yargı sonra baksın.", kurum(1), 5)],
       "Dönem 11, cilt 7, 40. birleşim, 20 Şubat 1959, s. 71-72.", False)

meclis(6703, "Yedi Ton", "1959.12.18", "1960.2.10", HERH,
       zabit(11, 10, 16, "18 Aralık 1959") + " Soru." + PR +
       "Konu: Toprak Mahsulleri Ofisi'nin İzmir'deki kiralık depolarında hububat çürüdü." + S +
       "Melih Kemal Küçüktepepınar (Adana): 150 tonun heder olduğunu, kokudan şikâyet edilince geceleyin kamyonlarla denize döküldüğünü ileri sürdü. Deponun altındaki kanalizasyon da patlamış." + S +
       "Ticaret Bakanı: çürüyenin yedi ton çavdar olduğunu, değerinin 2.590 lira tuttuğunu söyledi. Yeni silo daha açılmadı." + S +
       "Küçüktepepınar: “Değil yedi ton, bir ton dahi olsa” Sorumlunun aranmasını istedi." + PR +
       "İki miktar iki tarafın iddiasıdır. Hükümet ne yapacak?",
       [("Sorumlu mahkemeye verilsin.", kurum(1), 6), ("Silo yapımı öne alınsın.", borc(1) + gecim(-1), 7), ("Yedi tonda ısrar edilsin.", "", 3)],
       "Dönem 11, cilt 10, 16. birleşim, 18 Aralık 1959, s. 10-12.")

meclis(6704, "Bir Cümlelik Cevap", "1959.12.23", "1960.2.20", HERH,
       zabit(11, 10, 18, "23 Aralık 1959") + " Yazılı soru." + PR +
       "Mehmet Ali Arıkan (Mardin): Hasankeyf halkının mağaralarda, her an yıkılabilecek kayalıkların arasında yaşadığını yazdı. Nahiyenin düzlükte kurulmasını istedi." + S +
       "Bakanlığın yazılı cevabının tamamı: “Bugüne kadar vekâletimize bu hususta her hangi bir müracaatte bulunulmadığı anlaşılmıştır.”" + S +
       "Aynı gün sorulan: Mardin kalesinden düşen kayalar. Jeolog 1954'te bakmış; tahliye pahalı bulunmuş. Yeni afet kanunu çıkınca bir heyet programa alınmış." + PR +
       "Hasankeyf için ne yapılacak?",
       [("Düzlükte yeni nahiye kurulsun.", borc(2) + gecim(-1), 6), ("Yalnız tehlikeli yer boşaltılsın.", borc(1), 6), ("Başvuru beklensin.", "", 2)],
       "Dönem 11, cilt 10, 18. birleşim, 23 Aralık 1959, s. 30-31.")

meclis(6705, "Karın Kapattığı Köy", "1960.5.6", "1960.7.1", HERH,
       zabit(11, 13, 65, "6 Mayıs 1960") + " Yazılı soru." + PR +
       "Yer: Bingöl'ün Kiğı ilçesine bağlı bir köy. İnsanlar adı konmamış bir hastalıktan ölüyor." + S +
       "Mustafa Nuri Okcuoğlu (Bingöl): 35 ölü duyduğunu yazdı. İlçeden gelen telgraf 16 diyor." + S +
       "Sağlık Bakanlığı'nın cevabı: ekip kar ve tipi yüzünden yaya bile gidemedi; köye ancak 7 Nisan'da vardı. Kızamıktan ve yaşlılıktan 19 ölü saydı: 13 çocuk, 6 yaşlı. Yaz başında bir tabip gönderilecek." + PR +
       "Gelecek kış için ne yapılacak?",
       [("Askerî ekip ve kızak.", subay(1) + borc(1), 5), ("Köye tabip atansın.", gecim(-1) + borc(1), 6), ("Aşı seferi açılsın.", gecim(-1) + kurum(1), 7)],
       "Dönem 11, cilt 13, 65. birleşim, 6 Mayıs 1960, s. 20-21.", False)

meclis(6706, "Göl Geri Geldi", "1960.4.20", "1960.6.20", HERH,
       zabit(11, 13, 59, "20 Nisan 1960") + " Yazılı soru." + PR +
       "Olay: Burdur'un Bucak ilçesinde kurutulmuş olan Kestel gölü 1960 baharında yeniden doldu. 20.000 dönüm ekili arazi su altında kaldı. Arazinin bir kısmı geçen yıl toprak komisyonunca muhtaç çiftçiye dağıtılmıştı." + S +
       "Soran: Osman Eroğlu (Burdur)." + S +
       "Tarım Bakanlığı'nın bildirdiği: valilik boşaltma kanalının temizlenmesini istedi. Otuz ton arpa gönderildi." + PR +
       "Göl için ne yapılacak?",
       [("Kanal temizlensin.", borc(1), 7), ("Çiftçiye başka yerde toprak verilsin.", gecim(-1) + borc(1), 5), ("Göl göl kalsın.", "", 3)],
       "Dönem 11, cilt 13, 59. birleşim, 20 Nisan 1960, s. 17.", False)

meclis(6707, "On Bir Maddelik Söz", "1960.2.24", "1960.4.25", HERH,
       zabit(11, 12, 46, "24 Şubat 1960") + " Yazılı soru." + PR +
       "Konu: İstanbul'da bir metal fabrikası işçilere on bir maddelik bir taahhütname imzalatıyor. İşçi, işverenin yazılı izni olmadan sendikaya girmeyecek; üyeyse çekilecek; toplu iş anlaşmazlığı çıkarmayacak." + S +
       "Soran: Kemal Sarıibrahimoğlu (Adana)." + S +
       "Çalışma Bakanlığı: fabrikayı önce Adana'da aradı, bulamadı. Cevap on ay sonra geldi: taahhütnamenin dokuz maddesi düzelttirildi." + PR +
       "Bu fabrika için ne yapılacak?",
       [("İş müfettişi gitsin.", kurum(2) + pp(-5), 7), ("Maddeler düzeldi; geçilsin.", "", 5), ("İşverenle işçi anlaşsın.", kurum(-1) + pp(5), 3)],
       "Dönem 11, cilt 12, 46. birleşim, 24 Şubat 1960, s. 121-122.", False)

meclis(6708, "Tek Söz Alan Olmadı", "1960.2.24", "1960.4.20", HERH,
       zabit(11, 12, 46, "24 Şubat 1960") + " Kanun tasarısı." + PR +
       "Teklif: iki mebus, Rauf Orbay'a ayda iki bin lira bağlanmasını önerdi. Gerekçede yazılanlar: sonradan düzeltilen adli hatanın acısı; yurt dışındaki yokluk yıllarında memleketine sitem etmemesi." + S +
       "Hükümet: tasarıyı, Birinci Meclis'te hükümet başkanlığı yapmış ve hayatta olan herkese genişletti." + S +
       "Genel Kurul: aylığı üç bin lira olarak kabul etti. Söz alan olmadı." + PR +
       "Senin grubun ne diyecek?",
       [("Aylık bağlansın.", kurum(1), 8), ("Önce itibarı törenle geri verilsin.", kurum(2) + pp(-5), 5)],
       "Dönem 11, cilt 12, 46. birleşim, 24 Şubat 1960, s. 10-11.", False)

meclis(6709, "Kırk Yıllık Kanun", "1960.2.26", "1960.4.28", HERH,
       zabit(11, 12, 48, "26 Şubat 1960") + " Yazılı soru." + PR +
       "Konu: 1920'de çıkan, düğünde israfı yasaklayan kanun hâlâ yürürlükte." + S +
       "Halim Ateşalp (Sivas): uygulanıp uygulanmadığını sordu." + S +
       "İçişleri Bakanı'nın cevabı: uygulanıyor. Sürmesi de uygun bulunuyor." + PR +
       "Kanun ne olacak?",
       [("Uygulansın.", "", 4), ("Kalksın.", kurum(1), 6), ("Dursun; kimse bakmasın.", "", 6)],
       "Dönem 11, cilt 12, 48. birleşim, 26 Şubat 1960, s. 142.", False)

meclis(6710, "Kapatılan Pazarlar", "1959.6.5", "1959.8.5", HERH,
       zabit(11, 9, 77, "5 Haziran 1959") + " Yazılı soru." + PR +
       "Olay: Hatay'ın Altınözü ilçesinde dört köyün eski pazarı, kaçakçılığı önlemek için 19 Mart 1959'da kapatıldı." + S +
       "İhsan Ada (Hatay): köylünün alışverişini bozmadan da önlem alınabileceğini yazdı." + S +
       "İçişleri Bakanlığı'nın bildirdiği: pazarlar 5 Nisan'da yeniden açıldı." + PR +
       "Sınır köylerinin pazarı için kural ne olacak?",
       [("Kaçak varsa pazar kapanır.", gecim(1), 3), ("Pazara memur konsun.", kurum(1), 7), ("Pazara dokunulmasın.", "", 6)],
       "Dönem 11, cilt 9, 77. birleşim, 5 Haziran 1959, s. 42-43.", False)

meclis(6711, "Buğday Dağıtılırken", "1960.2.27", "1960.5.1", HERH,
       zabit(11, 12, 46, "24 Şubat 1960") + " Yazılı soru." + PR +
       "Olay: 27 Ekim 1959 sabahı Mardin'in Derik ilçesinde, aralarında eski husumet bulunan iki taraf buğday dağıtımı yüzünden birbirine girdi. Bir kişi öldü. Sekiz kişi tabanca, bıçak, taş ve sopayla yaralandı." + S +
       "İçişleri Bakanlığı'nın cevabındaki sayı: o yıl ilçede 84 kişiye tabanca ruhsatı verilmiş." + S +
       "Soran: Mehmet Ali Arıkan (Mardin)." + PR +
       "Derik için ne yapılacak?",
       [("Dağıtım memura verilsin.", kurum(1), 7), ("Ruhsatlar geri alınsın.", kurum(1) + pp(-5), 5), ("Taraflar barıştırılsın.", "", 5)],
       "Dönem 11, cilt 12, 46. birleşim, 24 Şubat 1960, s. 122-123.", False)

meclis(6712, "Kızılay'ın Kahvesi", "1958.11.17", "1959.1.5", HERH,
       zabit(11, 5, 3, "17 Kasım 1958") + " Yazılı soru." + PR +
       "Hesap: Tekel 300.000 kilo Rio kahvesi getirtti. Kilosunu 20 liradan Kızılay'a devretti. Kızılay aynı kahveyi kilosu 80 liradan illere dağıttı. Beklenen safi kâr: 18 milyon lira. Bu parayla Ankara'da ve İstanbul'da öğrenci yurdu kurulacak." + S +
       "Soran: Recep Dengin (Ankara). Cevaplayan: Gümrük ve Tekel Bakanı." + PR +
       "Kahvenin kârı ne olacak?",
       [("Kâr yurda ayrılsın.", kurum(1), 7), ("Kahve ucuz satılsın.", gecim(-1), 5), ("Kâr Hazine'ye alınsın.", borc(-1), 4)],
       "Dönem 11, cilt 5, 3. birleşim, 17 Kasım 1958, s. 7.", False)

meclis(6713, "Üç Oy", "1959.1.23", "1959.3.20", DPH,
       zabit(11, 6, 28, "23 Ocak 1959") + PR +
       "Hasan Tez (Ankara): kasap esnafını savunurken iki ihtar aldı." + S +
       "Başkan: o gün için konuşmaktan men edilmesini oya sundu. (“Reyler sayılsın” sesleri.)" + S +
       "Sayım: 82 kabul, 85 ret. Çoğunluğu iktidar partisinden olan Meclis muhalif mebusu susturmadı. Başkan sözü geri verdi." + S +
       "Tez, sözüne dönerken: “Yüksek Meclisin bu kararı demokrasinin işaretidir.”" + PR +
       "Senin grubun böyle oylamalarda ne yapacak?",
       [("Herkes vicdanıyla oy versin.", kurum(2) + pp(-5), 7), ("Grup kararı alınsın.", pp(5) + kurum(-1), 5)],
       "Dönem 11, cilt 6, 28. birleşim, 23 Ocak 1959, s. 6.")

meclis(6714, "Seksen Üç Kavga", "1960.2.20", "1960.4.15", HERH,
       zabit(11, 12, 42, "20 Şubat 1960") + " Yazılı soru." + PR +
       "Sayı: 1950'den beri Sivas'ta 83 mera, yaylak, kışlak, otlak ve su anlaşmazlığı çıktı." + S +
       "İçişleri Bakanlığı'nın cevabı: idare bir kısmına karar verdi. Karar işi bitirmedi; sınır çizildikten sonra kullanma hakkı yeniden mahkemeye gidiyor. 28 dava mahkemeye taşındı, 18'i sürüyor." + S +
       "Soran: Halim Ateşalp (Sivas)." + PR +
       "Mera kavgasını kim çözecek?",
       [("Sınırı idare çizsin.", kurum(1), 6), ("Mahkemeye bırakılsın.", "", 5), ("Köyler uzlaştırılsın.", gecim(-1), 5)],
       "Dönem 11, cilt 12, 42. birleşim, 20 Şubat 1960, s. 34-35.", False)

meclis(6715, "Bir Kuruş İçin", "1959.5.8", "1959.7.5", HERH,
       zabit(11, 9, 65, "8 Mayıs 1959") + " Yazılı soru." + PR +
       "Durum: Ankara'nın Bahçelievler semtinde tapu dairesi açıldı. Harcı alacak kimse konmadı. Vatandaş bazen üç, bazen bir kuruş yatırmak için Çankaya Malmüdürlüğü'ne gidip geliyor." + S +
       "Hamdi Öner (Adana): makbuz kesecek bir memur istedi." + S +
       "Maliye Bakanlığı'nın cevabı: kanun buna izin veriyor. Tapu idaresi ise memurunun paraya el sürmesini uygun bulmuyor." + PR +
       "Bir kuruş nerede yatırılacak?",
       [("Tapu dairesine bir veznedar.", kurum(1), 7), ("Tapu memuru makbuz kessin.", kurum(1), 6), ("Usul usuldür.", "", 2)],
       "Dönem 11, cilt 9, 65. birleşim, 8 Mayıs 1959, s. 21.", False)

meclis(6716, "İtfaiyesi Olmayan Kasabalar", "1959.11.11", "1960.1.10", HERH,
       zabit(11, 10, 3, "11 Kasım 1959") + " Yazılı soru." + PR +
       "Fethi Ülkü (Tunceli): hangi belediyelerde itfaiye bulunmadığını mayısta sordu. Cevap ekimde yazıldı." + S +
       "İçişleri Bakanlığı'nın sayısı: itfaiye 59 il, 168 ilçe ve 9 bucak merkezinde var. Ötekilerin listesi cevaba eklendi. Bakanlık, oralarda da araç gereç bulunduğunu bildirdi." + PR +
       "İtfaiyeyi kim kuracak?",
       [("İller Bankası kredi versin.", borc(1) + kurum(1), 7), ("Büyük şehirden başlansın.", "", 5), ("Belediyeye bırakılsın.", "", 3)],
       "Dönem 11, cilt 10, 3. birleşim, 11 Kasım 1959, s. 14-15.", False)


# ---- Dokuzuncu parti: Şubat 1956 - Mayıs 1957 (T56-06..13, T57-03..09'dan seçme). T57-03 gazete iddiası; T57-09'da adamın adı ve sabıkası yok; T56-07'de kuzu sayısı mebusun hesabı.
meclis(6717, "Eski Dostlar", "1956.2.1", "1956.4.1", HERH,
       zabit(10, 10, 31, "1 Şubat 1956") + " Soru." + PR +
       "Olay: Aralık 1955 ortalarında Dicle iki metre yükseldi. Bismil'in kıyı mahallelerinde oturanlar evlerini bıraktı." + S +
       "Bayındırlık Bakanı: nehri tutmanın hem pahalı hem etkisiz olacağını söyledi. Tek çare dört mahalleyi yukarıya taşımak. Önceki taşkından sonra 158 ev yapıldı; 250 hane daha taşınmalı. Gereken: yeni bir kanun ve üç milyon liraya yakın para." + S +
       "Halil Turgut (Diyarbakır), nehir kıyısına ve dağ yamacına kurulmuş kasabalar için: “tabiatla anlaşamamak yüzünden bu eski dostlar zaman zaman birer felâket unsuru haline geliyorlar.” Felakette hangi dairenin sorumlu olduğunun bilinmediğinden yakındı." + PR +
       "Bismil için ne yapılacak?",
       [("Mahalleler yukarı taşınsın.", borc(2) + gecim(-1), 7), ("Nehre set yapılsın.", borc(2), 3), ("Şimdilik çadır ve yiyecek.", "", 4)],
       "Dönem 10, cilt 10, 31. birleşim, 1 Şubat 1956, s. 7-9.")

meclis(6718, "Ayakkabı", "1956.3.28", "1956.5.28", HERH,
       zabit(10, 10, 50, "28 Mart 1956") + " Soru." + PR +
       "Hidayet Aydıner (Konya): fidan yetiştiren cezaevleri kurulmasını istedi." + S +
       "Adalet Bakanı: Dalaman, İmralı ve Edirne'de çiftlik esaslı üç cezaevi bulunduğunu, amacın fidan değil, mahkûmun ıslahı olduğunu söyledi." + S +
       "Aydıner: Dalaman'daki mahkûmun sıcak yemek yediğini, civardaki köylünün yiyemediğini anlattı. Köylüler için: “onların ayakkabısı yoktur, bu mahbusların ayakkabısı vardır.”" + PR +
       "Cezaevleri için ne yapılacak?",
       [("Çiftlik cezaevleri çoğalsın.", kurum(1) + borc(1), 6), ("Cezaevi sıkılaşsın.", kurum(-1), 3), ("Mahkûm köye yol yapsın.", gecim(-1), 6)],
       "Dönem 10, cilt 10, 50. birleşim, 28 Mart 1956, s. 25-26.")

meclis(6719, "Aşı", "1956.4.25", "1956.6.25", HERH,
       zabit(10, 11, 57, "25 Nisan 1956") + " Soru." + PR +
       "Sayı: 1954-55 kışında Konya'da çiçeğe karşı 717.499 koyun aşılandı. Aşı yüzünden 1.040 koyun öldü; sahiplerine 64.494 lira ödendi. Yavru atan koyunlar için ödeme yapılmadı." + S +
       "Tarım Bakanı: yavru atmanın sebebinin kesin bilinemeyeceğini söyledi." + S +
       "M. Rüştü Özal (Konya): kendi hesabıyla 35-40 bin kuzunun gittiğini, paranın çok geç verildiğini anlattı. Asıl kaybın, köylünün devlete güveni olduğunu söyledi." + PR +
       "Aşı için ne yapılacak?",
       [("Kuzular da ödensin.", borc(1) + gecim(-1), 6), ("Aşı dursun, araştırılsın.", kurum(1), 4), ("Aşı sürsün, köy ikna edilsin.", "", 6)],
       "Dönem 10, cilt 11, 57. birleşim, 25 Nisan 1956, s. 6-8.", False)

meclis(6720, "Tapulu Tarla", "1956.5.4", "1956.7.5", HERH + "OR = {\n\thas_country_flag = t45_ir_tapu\n\thas_country_flag = t45_toprak_tuttu\n}\n",
       zabit(10, 11, 61, "4 Mayıs 1956") + " Soru." + PR +
       "Tahir Taşer (Kırşehir): Avanos'un bir köyünde dört yüz kişinin toprağının elinden alındığının yazıldığını sordu." + S +
       "Devlet Bakanı: dağıtılan 16.234 dönümün devletin olduğunu, köylünün işgal ettiğini söyledi. İtiraz üzerine altı bin dönüm dağıtım dışı bırakıldı." + S +
       "Dört kişinin durumu: tapularını süresinde göstermediler. Tapulu tarlaları başkasına verildi. Düzeltmek için mahkemede tapu iptali gerekiyor." + PR +
       "Dört tarla için ne yapılacak?",
       [("Tapu iptali için dava açılsın.", kurum(1), 5), ("Eski sahibe başka tarla verilsin.", borc(1), 6), ("Askı süresi uzatılsın.", kurum(1), 6)],
       "Dönem 10, cilt 11, 61. birleşim, 4 Mayıs 1956, s. 12-13.", False)

meclis(6721, "Harbiye", "1956.5.7", "1956.7.10", HERH,
       zabit(10, 11, 61, "4 Mayıs 1956") + " Soru." + PR +
       "Söylenti: İstanbul'daki eski Harbiye Mektebi satılacak ya da belediyeye verilecek." + S +
       "Millî Savunma Bakanlığı adına verilen cevap: böyle bir karar yok. Binada ordu karargâhı, Orduevi ve Askerî Müze bulunuyor." + S +
       "Sami Orberk (Trabzon): Atatürk'ün okuduğu, duvarlarında şehit adları yazılı binanın yıkılmamasını istedi. “Bu bina tarihin ta kendisidir ve biz tarihi yıkamayız.”" + PR +
       "Bina için karar ne?",
       [("Korunsun, müze olsun.", itibar(1) + subay(1), 7), ("Arsa satılsın, yeni orduevi yapılsın.", borc(-1) + subay(-1), 3), ("Karar sonraya kalsın.", "", 4)],
       "Dönem 10, cilt 11, 61. birleşim, 4 Mayıs 1956, s. 5-6.")

meclis(6722, "Mebus muyuz, Milletvekili mi?", "1956.5.10", "1956.7.15", DPH,
       zabit(10, 11, 61, "4 Mayıs 1956") + " Soru." + PR +
       "Selâhattin Karayavuz (Trabzon): önceki bakanın söz verdiği Dil Akademisi'ni sordu." + S +
       "Millî Eğitim Bakanı: bunu, ileride kurulacak bir ilim akademisinin kolu olarak düşündüğünü söyledi." + S +
       "Karayavuz: Anayasa'nın diline dönüldükten sonra bile yeni kanunlarda “Genelkurmay Başkanlığı” yazıldığını gösterdi. “Saylavlığı başımızdan çoktan attık ama, milletvekili miyiz, mebusmuyuz bunu henüz öğrenmiş değiliz.”" + PR +
       "Kanun hangi dille yazılacak?",
       [("Dil Akademisi kurulsun.", kurum(1) + borc(1), 6), ("Öz Türkçeye dönülsün.", pp(-5), 4), ("İkisi de yazılsın.", "", 5)],
       "Dönem 10, cilt 11, 61. birleşim, 4 Mayıs 1956, s. 11-12.")

meclis(6723, "Melbourne", "1957.2.11", "1957.4.10", HERH,
       zabit(10, 17, 37, "11 Şubat 1957") + " Yazılı soru." + PR +
       "Mehmet Özbey (Burdur): Melbourne'deki güreş derecelerinin neden beğenilmediğini sordu. Mayıs 1956'da İstanbul'daki Dünya Kupası'nda serbestte altı birincilik alınmıştı." + S +
       "Millî Eğitim Bakanı'nın cevabı: gazetelerdeki aşırı iyimser tahminleri suçladı. İstanbul'a 12, olimpiyata 27 ülke katıldı; rakipler hırslanıp geldi. Gezinin masrafı: 239.233 lira." + PR +
       "Güreş için ne yapılacak?",
       [("Federasyon değişsin.", "", 4), ("Güreşçilere iş ve aylık verilsin.", borc(1) + itibar(1), 7), ("Kusur gazetelerde.", "", 3)],
       "Dönem 10, cilt 17, 37. birleşim, 11 Şubat 1957, s. 35-38.", False)

meclis(6724, "Resmî Plakalı Araba", "1957.2.1", "1957.4.1", HERH,
       zabit(10, 17, 33, "1 Şubat 1957") + " Soru." + PR +
       "Bir gazetenin yazdığı: 23 Aralık 1956 akşamı Gebze yolunda iki otobüs çarpıştı; yirmi beş kadar kişi yaralandı. Resmî plakalı bir araba işaret üzerine durdu. Birkaç yaralıyı hastaneye yetiştirmesi rica edildi; kabul etmeyip gitti." + S +
       "Devlet Bakanı: böyle bir arabanın bulunamadığını söyledi. (Soldan “numarası ne idi” sesleri, şiddetli gürültü.)" + S +
       "Nuri Sertoğlu (Sinop): hükümetin bu arabayı bir ayda bulamamasını, arabanın görevde olmadığına yordu. Devlet arabalarına yılda 12,4 milyon lira gittiğini hatırlattı." + PR +
       "Olay gazetenin iddiasıdır; doğrulanmadı. Resmî arabalar için ne yapılacak?",
       [("Araba defteri tutulsun.", kurum(1), 7), ("Araçların çoğu satılsın.", borc(-1) + pp(-5), 4), ("Haber yalanlansın.", kurum(-1), 3)],
       "Dönem 10, cilt 17, 33. birleşim, 1 Şubat 1957, s. 11-13.", False)

meclis(6725, "Yasaklanan Konferans", "1957.3.25", "1957.5.25", DPH,
       zabit(10, 18, 50, "25 Mart 1957") + " Soru." + PR +
       "Olay: Türk Hukuk Kurumu Ankara'da bir konferans hazırladı. Eski doçent Münci Kapani, hâkimlerin hükümet karşısındaki bağımsızlığını anlatacaktı. Valilik izin vermedi." + S +
       "İçişleri Bakanı, yasağı doğruladıktan sonra: “Münhasıran ilim ve sanat mevzularında verilecek olan konferansların mahzurlu değil, bilâkis faydalı olacağı bir hakikattir.” Bu konferansın ise gerçekte siyasi göründüğünü söyledi." + S +
       "Cemal Köprülü (Edirne): konunun Kapani'nin doçentlik tezi olduğunu, kendisinin iktidar partisinden bir mebusun kardeşi olduğunu ve hiçbir partiyle ilgisi bulunmadığını anlattı." + PR +
       "Konferans için karar ne?",
       [("İzin verilsin.", kurum(2) + pp(-5), 6), ("Yasak savunulsun.", kurum(-2) + pp(5), 5), ("Hâkim teminatı kanunla güçlensin.", kurum(2) + pp(-15), 3)],
       "Dönem 10, cilt 18, 50. birleşim, 25 Mart 1957, s. 6-10.")

meclis(6726, "Evin Yerinde Yeller", "1957.4.1", "1957.6.1", HERH + var_ust("t45_sehir", 20),
       zabit(10, 18, 53, "1 Nisan 1957") + " Soru." + PR +
       "Emrullah Nutku (Trabzon): şehirlerdeki yıkımların parasını ve planını sordu." + S +
       "Devlet Bakanı: her adımın planlı olduğunu, sırrın Kristof Kolomb'un yumurtası gibi basit olduğunu söyledi." + S +
       "Nutku: Ankara'da 850 dükkânın “yıkılmak üzere” denip yirmi dört saat mühletle yıktırıldığını; bu çürük binaları buldozerlerin günlerce uğraşarak yıkabildiğini anlattı. Bir komşusundan duyduğu: “geçen ay kiracımın ev kirasını getirmesini bekledim, fakat kirayı bir türlü getirmedi. Hiç de geciktirmiyordu. Merak ettim, yerine gittim, bir de baktım ki, evin yerinde yeller esiyor, dedi.” (Gülüşmeler.) Nutku: bunlar gülünecek şeyler değildir." + PR +
       "Yıkımlar nasıl sürecek?",
       [("Para önce ödensin.", borc(1) + kurum(1), 7), ("Yıkıma devam.", kurum(-1) + pp(5), 4), ("Evsiz kalana konut verilsin.", borc(2) + gecim(-1), 5)],
       "Dönem 10, cilt 18, 53. birleşim, 1 Nisan 1957, s. 2-5.")

meclis(6727, "Ne İşçi Ne Memur", "1957.5.8", "1957.7.5", HERH,
       zabit(10, 19, 65, "8 Mayıs 1957") + " Soru." + PR +
       "Fethi Ülkü (Tunceli): köy eğitmenlerini sordu. Sayıları 2.907'ye indi. Yirmi yıldır en uzak köylerde ders veriyorlar; emeklilik, ikramiye ve çocuk parası alamıyorlar." + S +
       "Millî Eğitim Bakanı: yerlerine öğretmen geldikçe bu geçici görevin sona ereceğini, o güne kadar ücretlerinin gözetileceğini söyledi. İlk ücret on liraydı; 1956'da yüz liraya çıktı." + PR +
       "Eğitmenler için ne yapılacak?",
       [("Emeklilik hakkı verilsin.", borc(1) + kurum(1), 7), ("Toplu para verilip ayrılsınlar.", borc(1), 3), ("Kursla öğretmen yapılsınlar.", kurum(1), 6)],
       "Dönem 10, cilt 19, 65. birleşim, 8 Mayıs 1957, s. 4-6.", False)

meclis(6728, "Lastik", "1957.5.15", "1957.7.10", DPH,
       zabit(10, 19, 68, "15 Mayıs 1957") + " Soru." + PR +
       "Olay: 28 Nisan 1957'de, depremden zarar gören Köyceğiz'i gezen Başbakan'a bir otobüs sahibi seslendi: elli bin liralık arabası lastiksizlikten yatıyor. Jandarma adamı karakola götürdü." + S +
       "İçişleri Bakanı: adamın sözünden değil, içkili ve taşkın olmasından ötürü götürüldüğünü söyledi. Kendisine beş lastik verildiğini ekledi." + S +
       "Emrullah Nutku (Trabzon): adamın mektubunu okudu; sözü durmadan kesildi. Kesenlere: “Bu mektubu hürmetle dinlemek mecburiyetindesiniz, çünkü, sizler onun vekilisiniz.” (Gürültüler.)" + PR +
       "Lastik isteyen adam için hükümet ne diyecek?",
       [("Serbest bırakılsın, dinlensin.", kurum(2) + pp(-5), 6), ("Lastik kurayla dağıtılsın.", gecim(-1), 6), ("Jandarma korunur.", kurum(-1) + pp(5), 3)],
       "Dönem 10, cilt 19, 68. birleşim, 15 Mayıs 1957, s. 5-8.")


# ---- Son parti: 1961 (T61-01, 02, 04, 05, 08, 09, 10, 13). Darbesiz oyun için adsız ve HERH koşullu: gerçekte bu tartışmalar
# 1961'de Temsilciler Meclisi'nde geçti; oyunda o meclis olmayabilir, bu yüzden konuşanın ve meclisin adı verilmez, not gerçek yeri söyler.
# Cunta sürümü yazılmadı: oyundaki cuntanın bir Temsilciler Meclisi topladığı varsayılamaz.
def meclis61(no, ad, bas, son, kosul_, metin, secenek, kaynak, sozlu=False, sans=75):
    assert len(secenek) <= 3, no
    O(f"t45.{no}", ad, metin, secenek, SALON, {"n": "Bu tartışma gerçekte 1961'de Temsilciler Meclisi'nde geçti; " + ("tırnak içindeki söz tutanaktan birebirdir. " if sozlu else "sözler tutanaktan özetlenmiştir. ") + f"Kaynak: Temsilciler Meclisi Tutanak Dergisi, {kaynak}"})
    k = f"date > {bas}\ndate < {son}\n" + kosul_ + _nb("t45_ara") + _nb(f"t45_mc_{no}")
    S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n\trandom = {{\n\t\tchance = {sans}\n\t\tset_country_flag = t45_mc_{no}\n\t\t{ARA.strip()}\n\t\tcountry_event = {{ id = t45.{no} days = 1 random_days = 6 }}\n\t}}\n}}")

M61 = "MECLİS, 1961."
meclis61(6729, "Kahve Bitti", "1961.1.5", "1961.3.1", HERH,
         M61 + " Soru." + PR +
         "Olay: geçen kasımda Tekel'in kahvesi tükendi. Yeni ihale dört ay sürecek. İki memur kahve almaya Beyrut'a ve Brezilya'ya gönderildi." + S +
         "Bir mebus: alınan kahvenin bir kısmının şartnameye uymadığı iddiasını sordu." + S +
         "Gümrük ve Tekel Bakanı: aylık tüketimin 140 tondan 200 tona çıkmasını tüccarın kahve saklamasına bağladı. Pazarlıkla fiyatın düşürüldüğünü söyledi." + PR +
         "Kahve için ne yapılacak?",
         [("Memurlar alımı sürdürsün.", borc(1) + gecim(-1), 6), ("İhale beklensin; nohut içilsin.", gecim(1), 3), ("Saklanan kahve aransın.", kurum(1), 6)],
         "cilt 7, 101. birleşim, 16 Ağustos 1961, s. 22-24.")

meclis61(6730, "Toprağın Parası", "1961.2.15", "1961.4.10", HERH + "OR = {\n\thas_country_flag = t45_ir_tapu\n\thas_country_flag = t45_toprak_tuttu\n}\n",
         M61 + " Kamulaştırma bedeli." + PR +
         "Görünen: kimse toprak reformuna karşı olduğunu söylemiyor. Kavga paranın nasıl ödeneceğinde. Peşin ödenirse devletin parası yetmez. Taksitle ödenirse toprak sahibi zarar ettiğini söyler." + S +
         "Bir işçi temsilcisi, reformu savunurken: “atom asrında kağnı devri yaşıyan bir milletiz.”" + S +
         "Bir başka üye, taksite karşı çıkarken: “Toprak ağası da bu memleketin evlâdıdır.”" + S +
         "Bir üçüncüsü: belediyelerin kamulaştırıp parasını ödeyemediği arsaları örnek gösterdi." + PR +
         "Gerçekte, küçük çiftçinin parasının peşin ödenmesini de içeren önerge 83'e 54 oyla kabul edildi. Senin grubun ne diyecek?",
         [("Hepsi peşin ödensin.", borc(2) + pp(5), 3), ("Küçüğe peşin, büyüğe taksit.", borc(1) + kurum(1), 7), ("Hepsine taksit.", pp(-10) + kurum(1), 4)],
         "cilt 4, 56. birleşim, 28 Nisan 1961, s. 38-55.", True)

meclis61(6731, "Kırk Bir Lira", "1961.3.20", "1961.5.15", HERH,
         M61 + " Soru." + PR +
         "Olay: Artvin'in iki nahiyesinde posta şubesi kapatıldı. Yerine atlı dağıtıcı gelecek." + S +
         "Ulaştırma Bakanı'nın hesabı: şubelerden biri ayda 391 lira harcıyor, 26 lira kazanıyor. Memleketteki bazı şubelerin aylık geliri bir lira." + S +
         "Artvin'den bir üye: memurun maaşı zaten ödeneceği için asıl tasarrufun kırk bir lira olduğunu söyledi. Sınırdaki nahiye telefonsuz ve telgrafsız kalıyor. “41 lira için bir şube lâğvedilemez, edilmemelidir de.”" + PR +
         "Şube ne olacak?",
         [("Geri açılsın.", borc(1) + kurum(1), 7), ("Atlı dağıtıcı yetsin.", "", 4), ("Yalnız sınırdakiler açılsın.", kurum(1), 6)],
         "cilt 1, 23. birleşim, 6 Mart 1961, s. 4-5.", True)

meclis61(6732, "Çürük Zemin", "1961.5.1", "1961.6.15", HERH,
         M61 + " Yazılı soru." + PR +
         "Geçmiş: Malazgirt'in yeri sağlam görülmeyince 1958'de 550 evlik yeni bir mahalle kararlaştırıldı. İnşaat başladıktan sonra, yeni yerin zemininin de çürük olduğu bir raporla anlaşıldı." + S +
         "İmar ve İskân Bakanlığı'nın bildirdiği: üç buçuk milyon liraya yakın para harcandı. Yalnız başlanmış kırk evin bitirilmesine karar verildi." + PR +
         "Malazgirt için ne yapılacak?",
         [("Kırk ev bitsin, durulsun.", borc(1), 6), ("Başka yer bulunsun, baştan başlansın.", borc(2) + kurum(1), 5), ("Başlandı; tamamlansın.", borc(1) + kurum(-1), 3)],
         "cilt 3, 47. birleşim, 18 Nisan 1961, s. 88-89.")

meclis61(6733, "Başkenti Sel Bastı", "1961.6.25", "1961.8.20", HERH,
         M61 + " Soru." + PR +
         "Olay: 18 Haziran 1961'de ve sonraki günlerde Ankara'yı sel bastı. Dokuz kişi öldü. Yirmi yedi ev yıkıldı; iki yüzden çok ev boşaltıldı." + S +
         "İmar ve İskân Bakanı: evleri yıkılanlara yirmi yıl vadeli, faizsiz ev yapılacağını bildirdi." + S +
         "Bir üye: iki yıl önceki afet kanununun istediği yönetmeliğin hâlâ çıkmadığını, selde kimin ne yapacağının bu yüzden bilinmediğini söyledi. Seli önlemek için kurulan komisyonu anlatırken: “bizde bir memleket dâvasının çıkmaza girmesini istiyorsanız, onu bir komisyona havale ediniz..”" + PR +
         "Ankara için ne yapılacak?",
         [("Dere yatağı boşaltılsın.", borc(1) + gecim(-1) + pp(-5), 7), ("Bir komisyon kurulsun.", "", 4), ("Yalnız yardım dağıtılsın.", borc(1), 4)],
         "cilt 6, 90. birleşim, 24 Temmuz 1961, s. 28-30.", True)

meclis61(6734, "Kanal ve Mezarlık", "1961.8.25", "1961.10.10", HERH,
         M61 + " Yazılı soru." + PR +
         "Yer: Aksaray. 2.630 hektarı sulayacak kanal, tarihî bir mezarlığın içinden 1.200 metre geçecek." + S +
         "Yapılan: mezarları sahiplerinin kaldırması belediye hoparlöründen ilan edildi. Bir kısmı taşındı, bir kısmı yerinde kaldı." + S +
         "Bayındırlık Bakanlığı'nın cevabı: başka yol yok. Taşıma parası ödenecek. Mezarlar kalkmadan kazıya başlanmayacak." + PR +
         "Su isteyen de, mezarı olan da aynı köylü. Kanal nereden geçecek?",
         [("Mezarlar taşınsın, kanal açılsın.", gecim(-1) + pp(-5), 6), ("Kanal dolaştırılsın.", borc(1), 5), ("Köylüye danışılsın.", kurum(1), 6)],
         "cilt 6, 73. birleşim, 24 Mayıs 1961, s. 7.")

meclis61(6735, "Yarım Ton", "1961.10.1", "1961.11.20", HERH + var_ust("t45_sehir", 20),
         M61 + " Soru." + PR +
         "Olay: Ankara'nın Altındağ semtinde gecekonduda oturanlara kok kömürü bir ton yerine yarım ton verileceği bildirildi. Kural 1940'lardan kalma: kömür için tapu ya da kira kâğıdı isteniyor. Gecekondunun ikisi de yok." + S +
         "Sanayi Bakanı: iki karnesi olanlardan tasarruf edip ikinci bir yarım ton dağıtacağını söyledi." + S +
         "Bir üye: kömürün yağmur başlamadan, Yenişehir'den önce Altındağ'a verilmesini istedi. “Esasen evleri gayrimuntazam, rüzgâr bir taraftan girip, diğer taraftan çıkmaktadır.”" + PR +
         "Kömür kime, hangi sırayla?",
         [("Önce Altındağ'a.", gecim(-1), 7), ("Kâğıdı olana.", gecim(1), 3), ("Kömür parayla serbest satılsın.", gecim(1) + borc(-1), 4)],
         "cilt 6, 90. birleşim, 24 Temmuz 1961, s. 7-9.", True)

meclis61(6736, "Beş Liralık Borç", "1961.11.10", "1961.12.31", HERH,
         M61 + " Kanun tasarısı." + PR +
         "Konu: kurak yıllarda dağıtılan tohumluğun borcu on yıla bölünüyor." + S +
         "Sayılar: bir milyona yakın borçlu. Yarısının borcu yüz liranın altında; çoğunda yıllık taksit dört beş lirayı geçmiyor, tahsildarın masrafını karşılamıyor. Öte yanda yüz yetmiş ton tohumluk alıp “muhtaç çiftçi” sayılanlar var." + S +
         "Bir üye: küçük borcun silinmesini istedi. Komisyon karşı çıktı: öbür köylü dişinden artırıp ödedi." + S +
         "Tarım Bakanı “tehlike yoktur” deyince salondan: biz de gördük, durum fenadır." + PR +
         "Gerçekte taksitin on liradan az olmaması kabul edildi. Tohumluk borcu ne olacak?",
         [("Küçük borçlar silinsin.", gecim(-1) + borc(1), 6), ("On yıla bölünsün.", "", 5), ("Zengin ayrılsın, hemen toplansın.", borc(-1) + kurum(1) + pp(-5), 5)],
         "cilt 6, 81. birleşim, 20 Haziran 1961, s. 5-10.")
