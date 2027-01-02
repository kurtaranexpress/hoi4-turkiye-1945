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
