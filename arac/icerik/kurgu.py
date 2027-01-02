"""Küçük insanların kurgu sahneleri: o günün belgelenmiş koşulu gerçek, kişi ve yer uydurma.

Hiçbiri takvimle gelmez. Her sahne oyuncunun bir kararının (bayrak, ulusal ruh) ya da bir göstergenin ardından, ayda belli bir olasılıkla
ve ortak t45_ara aralığına uyarak doğar. Seçimin küçük bir sonucu olur; ikisinin sonradan dönen bir yankısı var (2402, 2404).
Gerçek kişi yok, gerçek kişiye söz ya da eylem yok. Gövdenin sonunda "(Sahne kurgudur.)", notta neyin gerçek neyin kurgu olduğu yazar.
Kimlikler 2400-2439. icerik.milli'den önce içe aktarılır.
"""
from dsl import *
from icerik.temel import _b, _nb, _TEK, _NKOM, ARA
from icerik.olaylar import O, P
from icerik.surec import S_M
from icerik.dert import dogu, azinlik
from icerik.duzen import sonra
from icerik.tanidik import KUR

YAZI, MECLIS, MEYDAN, ASKER, SANAYI = "GFX_report_event_generic_read_write", P + "opposition_party", P + "political_rally", P + "turkish_soldiers", P + "industry"
CUNTASIZ = _nb("t45_cunta")


def kurgu(no, ad, kosul_, metin, secenek, resim, not_, sans=30):
    """kosul_ None ise sahne yalnız başka bir seçimin yankısıdır, kendiliğinden başlamaz."""
    assert len(secenek) <= 4, no
    O(f"t45.{no}", ad, metin + KUR, secenek, resim, {"n": not_})
    if kosul_ is None: return
    k = kosul_ + CUNTASIZ + _nb("t45_ara") + _nb(f"t45_kg_{no}")
    S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n\trandom = {{\n\t\tchance = {sans}\n\t\tset_country_flag = t45_kg_{no}\n\t\t{ARA.strip()}\n\t\tcountry_event = {{ id = t45.{no} days = 2 random_days = 10 }}\n\t}}\n}}")


HARMAN = "OR = {\n\tAND = {\n\t\tdate > 1945.7.1\n\t\tdate < 1945.9.15\n\t}\n\tAND = {\n\t\tdate > 1946.6.15\n\t\tdate < 1946.9.15\n\t}\n}\n"
kurgu(2400, "Harman İzni", "has_idea = t45_silah_altinda\n" + HARMAN,
      "Harman vakti. Bir köyden dilekçe geldi; altında muhtarın mührü ve on yedi parmak izi var. Köyün kırk iki erkeği silah altında. Buğday başakta bekliyor, orağı tutan eller kadın ve çocuk eli. Dilekçenin isteği tek satır: harman bitene kadar izin. Alay komutanının kenar notu daha kısa: sınır da bekliyor.",
      [("Evin tek erkeği olana bir ay izin.", gecim(-2) + sov(1) + kurum(1), 8),
       ("Sırayla izin: her köyden beşer kişi.", gecim(-1), 10),
       ("İzin yok. Orak bekler, hudut beklemez.", gecim(1) + sov(-1) + pp(10), 4)], ASKER,
      "Gerçek olan: savaş yıllarında bir milyona yakın asker silah altında tutuldu, çoğu köylüydü; tarladaki işgücü açığı tahıl üretimini düşürdü. Köy ve dilekçe kurgudur.", 60)

kurgu(2401, "Karne Memurunun Defteri", "has_idea = t45_karneli_yillar\n" + var_ust("t45_hard", 45) + "date < 1946.9.1\n",
      "Mahallenin karne memuru defterini getirdi, kapattı, yeniden açtı. Kayıtlı nüfus dört yüz on, dağıtılan karne dört yüz otuz sekiz. Aradaki yirmi sekiz kişinin bir kısmı askerde, bir kısmı mezarlıkta; karneleri ise fırında. Memur kimseyi ele vermiyor. Yalnız şunu söylüyor: “Fazla ekmeği yiyenler aç olanlardı efendim. Ama hepsi değil.”",
      [("Defteri temizle, fazlasını kes.", kurum(2) + gecim(1) + pp(-10), 6),
       ("Görmedik say. Kış bitsin.", gecim(-1) + kurum(-1) + sonra(2402, 240), 8),
       ("Dağıtımı mahalle okulunun öğretmenine ver.", kurum(1) + pp(-5), 6)], YAZI,
      "Gerçek olan: büyük şehirlerde ekmek 1942'den Eylül 1946'ya dek karneyle dağıtıldı; sahte ve fazla karne davaları mahkemeye düştü. Mahalle, memur ve sayılar kurgudur.")

kurgu(2402, "Defterin İkinci Sayfası", None,
      "Aylar önce görmezden gelinen karne defteri bir gazetenin eline geçti. Haber küçük, başlık büyük: ölüler ekmek alıyor. Muhabir mezarlıkta karne sahibi aramış, bulmuş da. Mahallede kimse şaşırmadı. Şaşıran, mahalleyi o güne dek gazeteden izleyenler oldu.",
      [("Memuru değil usulü suçla: dağıtım yeniden düzenlensin.", kurum(2) + pp(-15), 6),
       ("Memur açığa alınsın.", kurum(-1) + pp(5), 8),
       ("Gazeteye tekzip gönder.", rejim(-0.01) + kurum(-1) + pp(10), 4)], YAZI,
      "Bu sahne, karne defterini görmezden gelme kararının yankısıdır. Gerçek olan karne düzeninin kendisidir; gazete haberi kurgudur.")

kurgu(2403, "Dördüncü İmza", "has_idea = t45_hileli_sandik\n",
      "Seçimin ardından bir ilçeden yazı geldi. Sandık tutanağında dört imza yeri var, üçü dolu. Dördüncü üye okulun öğretmeni; sayım sırasında odadan çıkarıldığını, rakamları görmediğini söylüyor. İtiraz yazmıyor, yalnızca imzalamıyor. Kaymakam soruyor: eksik olan imza mıdır, öğretmen mi?",
      [("Tutanak üç imzayla da geçer. Kapat.", kurum(-2) + pp(10), 8),
       ("O sandık yeniden sayılsın, öğretmen başında dursun.", kurum(3) + rejim(0.02) + pp(-20), 4),
       ("Öğretmenin tayini başka ilçeye çıksın.", kurum(-2) + pp(15) + sonra(2404, 420), 6)], MECLIS,
      "Gerçek olan: 1946 seçiminde oy açık verildi, sayım gizli yapıldı; sandıkları yargı değil idare denetledi ve muhalefet sonuçlara itiraz etti. İlçe ve öğretmen kurgudur.", 40)

kurgu(2404, "Tayini Çıkan Öğretmen", None,
      "Tutanağı imzalamadığı için tayini çıkan öğretmen yeni ilçesinde boş durmamış. Okuldan sonra kahvede dilekçe yazıyor: tapu, nafaka, askerlik, ne gelirse. Üç ayda ilçenin yarısı onu tanıdı. Şimdi muhalefetin ocağı için bir ev aranıyor; anahtarı ona vermeyi düşünüyorlar. Jandarma komutanı soruyor: bir tayin daha mı?",
      [("Bırakın. Dilekçe yazmak suç değil.", kurum(2) + rejim(0.02) + pop("democratic", 0.01), 6),
       ("Bir tayin daha.", kurum(-2) + pp(10) + pop("democratic", 0.02), 6),
       ("Eski okuluna dönsün, yazıyla.", kurum(1) + pp(-15), 4)], MEYDAN,
      "Bu sahne, öğretmeni başka ilçeye gönderme kararının yankısıdır. Gerçek olan: muhalefet köy ve kasabada çoğu zaman böyle tek tek insanların çevresinde örgütlendi. Öğretmen kurgudur.")

kurgu(2405, "Üç Saatlik Fazla", var_ust("t45_hard", 50) + _NKOM + "date > 1945.9.1\ndate < 1947.6.1\n",
      "Dokuma fabrikasında düdük hâlâ savaş saatinde çalıyor: günde on bir saat, pazar tatili yok. Kanun savaş için çıkmıştı; savaş bitti, kanun duruyor. Ustabaşı Rıza kırk işçi adına konuşmaya geldi, kasketi elinde. İstediği zam değil: “Pazarımızı geri verin. Çocuklar babalarını gündüz gözüyle görsün.” Müdür hesap yaptı: pazar giderse basma azalır.",
      [("Pazar tatili geri gelsin.", gecim(-2) + ist(0.01) + borc(1), 8),
       ("Tatil yok, ama fazla saate fazla ücret.", gecim(-1) + borc(1), 8),
       ("Basma bekleyen köylü var. Düdük aynı çalsın.", gecim(1) + pp(10), 4)], SANAYI,
      "Gerçek olan: Millî Korunma Kanunu iş gününü üç saate kadar uzatma yetkisi verdi; 1940'ta sanayi Hafta Tatili Kanunu'nun dışına çıkarıldı. Haftada bir gün dinlenme hakkı kâğıtta duruyordu. Fabrika ve işçiler kurgudur.")

kurgu(2406, "Muhtarın Mührü", _TEK + _b("t45_dp_kuruldu") + "date < 1950.5.1\n",
      "Bir köyün muhtarı yeni partiye yazıldı. Ertesi hafta jandarma onbaşısı mührü “sayım için” istedi; mühür karakolda kaldı. Mühürsüz muhtar nüfus kâğıdı veremiyor, ölüm kaydı düşemiyor. Köylü doğan çocuğu yazdırmak için ilçeye yürüyor. Kaymakamın yazısı önünde: mühür kime teslim edilsin?",
      [("Mühür muhtarındır. Bugün geri verilsin.", kurum(2) + rejim(0.02) + pp(-15), 6),
       ("Azalardan birine verin, muhtar beklesin.", kurum(-1) + pp(10), 8),
       ("Onbaşıyı da mührü de değiştir.", kurum(1) + pp(-5), 6)], MEYDAN,
      "Gerçek olan: 1946'dan sonra muhalefet köylerde idarenin ve jandarmanın baskısından sık sık şikâyet etti; Şubat 1947'deki muhtar seçimlerinde seksene yakın köyde olay çıktı. Köy ve muhtar kurgudur.", 15)

kurgu(2407, "İki Müezzin", _b("t45_ezan_serbest"),
      "Yasak kalktı. Kasabanın camisinde iki müezzin var. Yaşlısı on sekiz yıl Türkçe okudu; iki kez de okumadığı için karakola gitti. Genci Arapçasını hiç yüksek sesle okumadı, makamını bilmiyor. İlk sabah ikisi birden şerefeye çıktı. Cemaat aşağıda bekliyor, kaymakam pencereden bakıyor. Kanun artık ikisine de izin veriyor.",
      [("Karışma. Cemaat kimi dinlerse o okur.", ist(0.01) + rejim(0.01), 10),
       ("Diyanet bir tamim yazsın, her yerde aynı olsun.", kurum(1) + pp(-5), 6),
       ("Sabah biri okusun, akşam öteki.", ist(0.01) + pp(5), 5)], YAZI,
      "Gerçek olan: ezan 1932'den 1950'ye dek Türkçe okundu, Arapça okuyanlar cezalandırıldı. Haziran 1950'de çıkan kanun dili serbest bıraktı; minareler hemen Arapçaya döndü. Kasaba ve müezzinler kurgudur.", 40)

kurgu(2408, "Köye Gelen Telgraf", _b("t45_korede"),
      "Posta müvezzii köye bir telgraf getirdi. Köyde okuma bilen iki kişi var: öğretmen ve imam. Telgrafın sahibi, oğlu Kore'de olan bir kadın. Zarfı öğretmene uzattı, geri aldı; imama verdi, ondan da aldı. Üç gündür koynunda taşıyor, açtırmıyor. Kaymakamlık soruyor: haber tebliğ edilmiş sayılır mı?",
      [("Bir subay gitsin, haberi kendi ağzıyla versin.", ist(0.01) + sd(0.01) + pp(-5), 8),
       ("Aileye aylık bağlansın, gerisi köyün işi.", borc(1) + gecim(-1), 8),
       ("Tebliğ edilmiştir. Dosya kapansın.", ist(-0.01) + pp(5), 4)], ASKER,
      "Gerçek olan: Kore'ye giden ilk tugay beş bin kişi kadardı, Kasım 1950'de Kunuri'de ağır kayıp verdi. Köylünün çoğu okuma yazma bilmezdi; mektubu da telgrafı da çoğu zaman öğretmen okurdu. Köy ve aile kurgudur.", 35)

kurgu(2409, "İki Kâğıt", _b("t45_surgun_donus"),
      "Sürgünden dönen bir aile köyüne vardı. Tarlada başkası var: on iki yıldır süren, vergisini ödeyen, elinde hazineden alınmış bir kâğıt tutan biri. Dönenin elinde de kâğıt var, daha eski. İkisi de okuma bilmiyor; kâğıtları birbirine gösterdiler. Tapu memuru ikisini de haklı buldu, bunu yazıya dökemedi.",
      [("Tarla dönenin. Ötekine hazineden yer.", dogu(-2) + borc(1), 8),
       ("Tarla sürenin. Dönene hazineden yer.", dogu(-1) + borc(1) + pp(5), 8),
       ("Mahkeme karar versin.", kurum(1) + dogu(1), 5)], YAZI,
      "Gerçek olan: 1930'larda Batı'ya sürülen ailelerin dönmesine 1947'de çıkan kanunla izin verildi; dönenlerin çoğu evini yıkık, toprağını başkasının elinde buldu. İki aile de kurgudur.", 40)

kurgu(2410, "Makbuz", _b("t45_varlik_hesabi"),
      "Defterler açıldı. Bir tuhafiyeci dilekçesine bir makbuz iliştirmiş: 1943 tarihli, dükkânının açık artırmada satıldığını gösteriyor. Satış bedeli vergi borcuna yetmemiş, kendisi de Aşkale'de taş kırmış. Dükkânda şimdi başka bir ad yazıyor; alan da parasını ödeyerek almış. Tuhafiyeci dükkânı istemiyor. İstediği, makbuzun altına tek cümle: “Bu satış haksızdı.”",
      [("Cümle yazılsın, imzalı ve mühürlü.", azinlik(-2) + itibar(1) + pp(-10), 6),
       ("Cümle olmaz. Küçük bir tazminat olur.", azinlik(-1) + borc(1), 8),
       ("Defter açıldı, bu kadarı yeter.", azinlik(1) + pp(5), 5)], YAZI,
      "Gerçek olan: Varlık Vergisi 1942'de çıktı; ödeyemeyenlerin malları satıldı, 1.400 kadar mükellef Aşkale'ye ve başka çalışma yerlerine gönderildi, en az 21 kişi öldü. Vergi Mart 1944'te kaldırıldı. Tuhafiyeci ve dilekçe kurgudur.", 40)

kurgu(2411, "Defter Yaprağından Pusula", _b("t45_vakif_iade"),
      "Bir cemaat okulunun vakfı yıllardır tek kişiyle yönetiliyordu; onu da devlet seçmişti. Şimdi cemaat kendi kurulunu seçebilecek. Seçim günü okulun salonu doldu. Sandık başındaki yaşlı öğretmen oy pusulası yerine defter yaprağı dağıttı, çünkü pusulanın nasıl olacağını hatırlayan çıkmadı. Vakıflar müdürü gözlemci göndermek için izin istiyor.",
      [("Gözlemci gitmesin. Seçim onların.", azinlik(-2) + kurum(1), 8),
       ("Gitsin, ama yalnız izlesin.", azinlik(-1), 8),
       ("Sonucu müdürlük onaylasın.", azinlik(1) + pp(5), 5)], YAZI,
      "Gerçek olan: azınlık vakıfları 1936'da mallarını beyan etti; 1949'da çıkan kanunla vakıfları cemaatin seçtiği kişi ya da kurulların yönetmesi kabul edildi. Okul ve seçim günü kurgudur.", 40)

kurgu(2412, "Talimnamenin Tercümanı", "has_idea = t45_abd_egitimi\n",
      "Yeni talimname geldi, İngilizce. Alayda dili bilen tek kişi yedek subay bir teğmen; sivilde lise öğretmeni. Albay otuz yıllık meslek hayatında ilk kez bir teğmenin anlattığını not alıyor. Teğmen bir kelimede durdu: inisiyatif. Karşılığını bulamadı. Albay sordu: “Emir beklemek mi?” Tam tersiymiş.",
      [("Teğmen de karar alsın. Talimname öyle diyor.", subay(-1) + kurum(1) + "army_experience = 5\n", 8),
       ("Çeviriyi Genelkurmay yapsın, kelimeyi o bulsun.", pp(5), 8),
       ("Kitap Amerikalının, ordu bizim.", subay(1) + bati(-1), 4)], ASKER,
      "Gerçek olan: 1947'den sonra Amerikan askerî heyeti orduda eğitimi ve talimnameleri değiştirdi, çok sayıda subay kursa gitti. Genç subayla eski kuşak arasındaki mesafe bu yıllarda açıldı. Alay ve teğmen kurgudur.", 25)

kurgu(2413, "Telin Öbür Yanı", _b("t45_natoda") + "date > 1952.6.1\n",
      "Ovada bir hava meydanı yapılıyor. Tel örgü bir köyün pamuk tarlasını ikiye böldü. İstimlak parası ödendi, ama tarlanın öbür yarısına varmak için artık dokuz kilometre dolaşmak gerekiyor. Köylüler bir kapı istiyor. Yabancı mühendis kapıya razı; anahtarı kimin tutacağını soruyor. Muhtar da aynı şeyi soruyor.",
      [("Kapı açılsın, anahtar jandarmada dursun.", gecim(-1) + kurum(1), 8),
       ("Tel kalsın, köye kestirme bir yol yapılsın.", gecim(-1) + borc(1), 8),
       ("Askerî bölge. Dolaşsınlar.", bati(1) + gecim(1) + pp(5), 4)], ASKER,
      "Gerçek olan: bugün İncirlik denen Adana üssünün yapımına 1951'de başlandı, üs 1955'te açıldı; ortak kullanım anlaşması Aralık 1954'te imzalandı. Köy, tarla ve kapı kurgudur.", 15)

kurgu(2414, "Boş Sütun", "has_idea = t45_sansur\n",
      "Bir akşam gazetesi ön sayfasında boş bir sütunla çıktı. Yazı işleri müdürü dizilmiş yazıyı söktürmüş, yerine bir şey koydurmamış. Sıkıyönetimden soruyorlar: boşluk da yasak mı? Mürettip soruyu duyunca güldü; otuz yıllık mürettip, boşluğun kaç satır tuttuğunu biliyor. Okur o akşam gazeteyi ışığa tutup baktı.",
      [("Çıkarılan yazıyı getirin, okuyalım.", rejim(0.02) + kurum(1) + pp(-10), 6),
       ("Karışma. Yarın ilanla doldururlar.", kurum(1), 8),
       ("Boş sütun basan gazete üç gün kapansın.", rejim(-0.02) + kurum(-1) + pp(10), 5)], YAZI,
      "Gerçek olan: sıkıyönetim 1940'tan 1947 sonuna dek İstanbul dahil altı ilde sürdü; bu yıllarda gazeteler mahkeme kararı olmadan kapatılabildi. Gazete, boş sütun ve mürettip kurgudur.", 20)

kurgu(2415, "Sayım Günü", _b("t45_halkevi_vakif"),
      "Halkevi artık partinin değil. İlk iş sayım: kütüphaneci kadın yıllardır tuttuğu defteri yeni kurula teslim ediyor. Üç bin iki yüz kitap, kırk bir eksik. Eksiklerin karşısında adlar yazılı: kaymakam, parti başkanı, bir de eski müfettiş. Hiçbiri geri getirmemiş. Kütüphaneci mektup yazmak için izin istiyor; yıllardır yazamamış.",
      [("Yazsın. İmzayı kurul atsın.", kurum(2) + itibar(1) + pp(-5), 8),
       ("Eksikleri kayıttan düş, yeni sayfa aç.", kurum(-1) + pp(5), 6),
       ("Getirene teşekkür, getirmeyenin adı panoya.", kurum(1) + itibar(1) + pp(-10), 4)], YAZI,
      "Gerçek olan: Halkevleri 1932'den 1951'e dek partiye bağlı çalıştı; birçok kasabada kitapçı bile yokken kütüphane Halkevindeydi. Evlerin partiden ayrılması bu oyunda senin kararın. Kütüphaneci ve defter kurgudur.", 35)

kurgu(2416, "Rehin Tapu", _b("t45_toprak_ciddi") + _nb("t45_toprak_tuttu") + "date > 1947.6.1\n",
      "Kadastro ekibinin tapu dağıttığı köyden haber var. Tapu alan otuz haneden on biri kâğıdı rehin bırakmış: tohum için, öküz için, bir cenaze için. Rehni tutan, toprağın eski sahibi. Kimse kimseyi zorlamamış. Köylü tarlayı yine sürüyor, ürünü yine yarı yarıya bölüşüyor. Kanun bunu yasaklıyor; köyde kanunu okuyan yok. Eskiden de böyleydi; şimdi bir de borcu var.",
      [("Ziraat Bankası rehni devralsın, faizi düşük olsun.", borc(2) + gecim(-2), 8),
       ("Kanundaki ortakçılık yasağı gerçekten uygulansın.", kurum(2) + pp(-10), 6),
       ("Serbest anlaşma. Devlet karışmaz.", gecim(1) + pp(5), 5)], YAZI,
      "Gerçek olan: 1945 kanunuyla toprak alanlara makine ve donatım desteği verilemedi, kredi yetersiz kaldı. Kanun bu toprakta ortakçılığı yasakladı, ortakçılık yine sürdü. Köy ve sayılar kurgudur.", 25)


# ---- 1951-61'in sessiz ayları: iktidardan bağımsız, takvime bağlı küçük sahneler (2417-2430).
# Mod işinin ölçümünde iki üç ay olaysız geçen pencerelere yazıldı; nabız havuzu (icerik/nabiz.py) sessizlikte bunları öne çeker.
def ara(a, b): return f"date > {a}\ndate < {b}\n"


kurgu(2417, "Arzuhalci", ara("1952.12.1", "1953.2.20"),
      "Postanenin önündeki arzuhalcinin daktilosu bozuldu. Kasabada mektubunu kendisi yazamayan çok: askerdeki oğula, mahkemeye, tapuya. Üç gündür kuyruk var, arzuhalci elle yazıyor, yetişmiyor. Posta müdürü bir teklif getirdi: ortaokulun son sınıfı, haftada iki öğleden sonra, bedava yazsın. Arzuhalci karşı: ekmeği bu.",
      [("Talebeler yazsın, arzuhalci başlarında dursun, yevmiyeli.", kurum(1) + borc(1), 8),
       ("Daktiloyu tamir ettirin, gerisi onun işi.", "", 8),
       ("Akşam kursu açılsın: herkes kendi mektubunu yazsın.", kurum(1) + gecim(-1), 6)], YAZI,
      "Gerçek olan: 1950 sayımında altı yaşından büyük nüfusun ancak üçte biri okuma yazma biliyordu; kadınlarda oran beşte biri bulmuyordu. Kasaba ve arzuhalci kurgudur.", 60)

kurgu(2418, "Kahvenin Radyosu", ara("1953.1.1", "1953.3.1"),
      "Bir köy kahvesine pilli radyo geldi. Kahveci ajans saatinde sesi açıyor, köy toplanıyor. Geçen hafta radyo buğdayın Ankara'daki fiyatını söyledi. Ertesi gün tüccar geldi, eski fiyatı verdi. Köylü satmadı. Tüccar kahveciye gitti: pili o alacak, yeter ki ajans saatinde müzik çalsın. Kahveci ne yapacağını muhtara sordu, muhtar kaymakama.",
      [("Radyo ajansı okusun. Pili köy sandığı alsın.", gecim(-1) + kurum(1), 8),
       ("Kahve kahvecinin. Ne çalacağına o karar verir.", "", 6),
       ("Her köy odasına bir radyo, fiyat bülteniyle.", gecim(-1) + borc(1), 6)], MEYDAN,
      "Gerçek olan: Türkiye'de radyo sayısı 1950'de üç yüz bin dolayındaydı, on yılda bir milyonu geçti; köyde radyo çoğu kez tek ve kahvedeydi. Köy ve tüccar kurgudur.", 60)

kurgu(2419, "Tescil", ara("1953.11.1", "1954.1.20"),
      "Nüfus memuru bir dağ köyünden döndü, defteri kabarık. Köyde otuz iki çocuk kayıtsız: ana babaları imam nikâhlı, resmî nikâh yok, doğum kâğıdı yok. En büyüğü on dokuzunda, askere çağrılamıyor, okula da yazılamamış. Memur hepsini yazmaya hazır. Kanun önce ana babanın nikâhını istiyor; dedelerin bir kısmı da kayıtsız çıktı.",
      [("Çocuklar bugün yazılsın, nikâhlar arkadan gelsin.", kurum(1) + gecim(-1), 9),
       ("Önce nikâh. Memur köyde kalsın, topluca kıysın.", kurum(1), 7),
       ("Kanun neyse o. Kâğıdı olan gelsin.", pp(5), 3)], YAZI,
      "Gerçek olan: resmî nikâhsız birleşmelerden doğan çocukların nüfusa yazılması için 1933'ten başlayarak birkaç kez özel kanun çıkarıldı; her seferinde yüz binlerce çocuk tescil edildi. Köy ve sayılar kurgudur.", 60)

kurgu(2420, "Yarım Bilet", ara("1953.12.8", "1954.1.25"),
      "Yılbaşı çekilişinde büyük ikramiyenin yarısı bir kasabaya çıktı. Bileti dokuz kişi ortak almış: bir dairenin odacısı, kâtipleri, bir de müdür. Müdür parayı koymuş, ama bileti almaya odacıyı yollamış; biletin arkasında yalnız odacının adı var. Şimdi dokuz kişi kaymakamın kapısında. Sekizi aynı şeyi anlatıyor. Odacı susuyor.",
      [("Dokuz pay. Tutanağı kaymakam yazsın.", kurum(1), 9),
       ("Bilet kimin adınaysa onun. Gerisi mahkemelik.", "", 5),
       ("Odacı konuşsun. Ne derse o.", "", 6)], MEYDAN,
      "Gerçek olan: Millî Piyango İdaresi 1939'da kuruldu; yılbaşı çekilişi 1950'lerde radyodan izlenen büyük olaylardandı, biletler çoğu kez ortak alınırdı. Kasaba ve dokuz ortak kurgudur.", 70)

kurgu(2421, "Buzun Üstünde", ara("1954.2.18", "1954.3.25"),
      "Boğaz'a buz geldi. Tuna'dan kopan kütleler Karadeniz'i geçip kıyıya yığıldı, vapur seferleri durdu. Çocuklar buzun üstünde yürüyor, fotoğrafçılar da. Liman reisi yasak levhası diktirdi; levhanın önünde poz veriyorlar. Karşıya geçemeyen bir ebe var. Bir balıkçı onu sandalla, buzların arasından geçirmeyi teklif etti. Liman reisi izin vermiyor.",
      [("Balıkçı geçirsin, yanında liman motoru gitsin.", kurum(1), 9),
       ("Yasak yasaktır. Ebe karşıdan bulunsun.", "", 5),
       ("Levhayı kaldırın, buza nöbetçi dikin.", "", 5)], MEYDAN,
      "Gerçek olan: Şubat 1954'te Tuna ağzından gelen buzlar İstanbul Boğazı'nı doldurdu; insanlar buzun üstünde yürüdü, seferler günlerce aksadı. Ebe ve balıkçı kurgudur.", 90)

kurgu(2422, "Vurgun", ara("1956.6.10", "1956.9.1"),
      "Bir sünger teknesi limana erken döndü. Dalgıçlardan biri vurgun yemiş; belden aşağısı tutmuyor. Yirmi iki yaşında. Kaptan onu yeniden suya indirip ağır ağır çıkarmış, bildiği tek ilaç bu. Kasabada hekim yok, en yakın hastane iki gün. Reisler bu yıl daha derine iniyor, çünkü sığdaki sünger bitti. Liman başkanı bir yazı yazdı: ne yapılsın?",
      [("Kasabaya hekim ve bir basınç odası.", borc(1) + gecim(-1), 8),
       ("Derinlik sınırı konsun, tekneler denetlensin.", kurum(1), 7),
       ("Deniz işidir. Yaralıya bir maaş bağlansın.", "", 5)], MEYDAN,
      "Gerçek olan: Ege ve Akdeniz kıyılarında süngercilik 1950'lerde birçok kasabanın geçimiydi; vurgun her yıl can aldı, kurtulanların çoğu sakat kaldı. Tekne ve dalgıç kurgudur.", 60)

kurgu(2423, "Yazlık Sinema", ara("1956.7.1", "1956.9.20"),
      "Kasabaya yazlık sinema açıldı: bir arsa, bir perde, tahta sandalyeler. İlk hafta bir köy filmi oynadı. Filmdeki ağa kötü adamdı. Kasabanın ağası ön sıradaydı; ikinci makarada kalktı, gitti. Ertesi gün arsanın sahibi sinemacıya kirayı iki katına çıkardı. Arsa ağanın. Sinemacı belediyeye geldi: ya başka arsa, ya başka film.",
      [("Belediye arsası verilsin. Filmi seyirci seçer.", kurum(1) + pp(-5), 8),
       ("Sinemacı ağayla kendi anlaşsın.", "", 7),
       ("Filmler önce kaymakamlıkta seyredilsin.", kurum(-1), 3)], MEYDAN,
      "Gerçek olan: 1950'lerde yerli film sayısı hızla arttı, sinema Anadolu kasabalarına yazlık bahçelerle girdi; köy ve ağa hikâyeleri en çok seyredilenlerdendi. Kasaba ve sinemacı kurgudur.", 60)

kurgu(2424, "Kapak", _NKOM + ara("1956.9.15", "1956.12.1"),
      "Berber dükkânına renkli bir haftalık dergi geliyor. Kapağında her hafta başka bir kadın: bir artist, bir tayyareci, bir tenis şampiyonu. Berber kapakları aynanın kenarına sıralıyor. Geçen hafta bir müşteri itiraz etti, oğlu tıraş olurken bakıyormuş. Bu hafta müşterinin kızı geldi, on altısında: tayyareci kapağını istiyor, parasını vermeye hazır.",
      [("Berberin aynası berberin. Kapak da kızın.", "", 9),
       ("Dergiden bir tane de kız lisesinin kitaplığına.", kurum(1), 7),
       ("Kapaklar içeride dursun, ayna boş kalsın.", "", 4)], YAZI,
      "Gerçek olan: renkli baskılı haftalık “Hayat” dergisi Nisan 1956'da çıkmaya başladı, kısa sürede yüz binleri buldu; berberde, muayenehanede elden ele dolaştı. Berber ve müşterileri kurgudur.", 60)

kurgu(2425, "Çadır", ara("1957.6.5", "1957.8.15"),
      "Deprem üstünden iki hafta geçti. Köy çadırda. Kızılay'ın çadırları sayıyla geldi: hane başına bir tane. Köyde bir hane var ki kırk yıldır iki kardeş aynı avluda, küs oturuyor. Şimdi aynı çadırı paylaşmaları isteniyor. Büyük kardeş dışarıda yatıyor. Muhtar bir çadır daha istedi. Gerekçe hanesine “küslük” yazdı; dağıtım memuru bunu kabul edemiyor.",
      [("Bir çadır daha. Gerekçeyi memur bulsun.", "", 9),
       ("Sayı sayıdır. Öbür köyler de bekliyor.", "", 5),
       ("Evleri önce o avludan başlayarak yapın: iki ev.", borc(1) + gecim(-1), 6)], MEYDAN,
      "Gerçek olan: 26 Mayıs 1957'de Bolu'nun Abant çevresinde büyük bir deprem oldu; binlerce ev yıkıldı, köyler yazı çadırda geçirdi. Köy ve iki kardeş kurgudur.", 80)

kurgu(2426, "Öksürük", ara("1957.8.15", "1957.10.25"),
      "Dünyayı dolaşan grip limandan şehre girdi. Ölen az, yatan çok: tramvay seferleri seyrekleşti, fırınlarda usta kalmadı. Okulların açılmasına bir hafta var. Sağlık müdürü ertelemek istiyor. Maarif müdürü istemiyor; geçen yıl da yarım kaldı. Bir ilkokul öğretmeni kendi çözümünü yazmış: dersler bahçede, hava iyi, sıralar dışarı.",
      [("Okullar iki hafta gecikerek açılsın.", "", 8),
       ("Zamanında açılsın, dersler bahçede.", kurum(1), 7),
       ("Zamanında, sınıfta. Grip dediğin nezledir.", gecim(1) + kurum(-1), 3)], MEYDAN,
      "Gerçek olan: 1957'de Uzak Doğu'da başlayan grip salgını birkaç ayda bütün dünyayı dolaştı, yazın sonunda Türkiye'ye de ulaştı. Şehir ve öğretmen kurgudur.", 70)

kurgu(2427, "Deplasman", ara("1958.9.10", "1958.11.25"),
      "Kasabanın futbol takımı ilk kez başka bir şehre maça gidecek. Otobüs parası yok. Belediye reisi kamyonunu verdi, kaymakam benzini. Maçtan bir gün önce karşı takımın şehrinden bir telgraf geldi: sahaları çamur, maçı bizim kasabada oynamak istiyorlar. Bizim sahanın yarısında pazar kuruluyor, pazar günü de maç günü.",
      [("Pazar o hafta meydana taşınsın.", "", 9),
       ("Maç pazarla birlikte oynansın, yarı sahada.", "", 4),
       ("Kasabaya gerçek bir saha. Pazar da yerinde kalsın.", borc(1) + gecim(-1), 6)], MEYDAN,
      "Gerçek olan: bütün yurdu kapsayan Millî Lig Şubat 1959'da başladı; ondan önce lig şehir şehir oynanır, kasaba takımları kendi imkânıyla yola çıkardı. Kasaba ve maç kurgudur.", 60)

kurgu(2428, "Çamaşır Günü", _NKOM + ara("1958.10.1", "1958.12.15"),
      "Kasabanın eczacısı karısına Avrupa'dan çamaşır makinesi getirtti. Gümrükten çıkması üç ay sürdü. İlk çamaşır günü mahallenin kadınları seyre geldi. Makine yıkadı, sıkamadı; onu yine elle sıktılar. Eczacının karısı bir fikir söyledi: makine evde durmasın, mahalle sırayla kullansın, elektriği herkes ödesin. Eczacı gümrükte ödediği parayı hatırlattı.",
      [("Bu makineden burada yapacak bir fabrika aransın.", gecim(-1) + borc(1), 7),
       ("Güzel fikir, ama ev onların. Karışma.", "", 8),
       ("Gümrük böyle mallardan indirilsin.", gecim(-1) + bati(1), 5)], SANAYI,
      "Gerçek olan: Türkiye'de ilk yerli çamaşır makinesi 1959'da, ilk yerli buzdolabı 1960'ta üretildi; ondan önce ikisi de yalnız ithal maldı. Eczacı ve mahalle kurgudur.", 60)

kurgu(2429, "Pansiyon", _NKOM + ara("1959.6.10", "1959.8.25"),
      "Bir kıyı kasabasına sırt çantalı iki yabancı geldi, bir karı koca. Otel yok. Balıkçının dul gelini odasını verdi, parasını aldı, yemeklerini de pişirdi. Bir hafta kaldılar. Giderken adresini yazdırdılar: arkadaşları da gelecekmiş. Kasabada konu bu. Kaymakama iki dilekçe geldi: biri kadının pansiyon ruhsatı için, öteki kadının kendisi için.",
      [("Ruhsat verilsin. İkinci dilekçe dosyaya.", gecim(-1) + kurum(1), 9),
       ("Ruhsat için bir usul yazılsın, sonra bakılır.", "", 6),
       ("Yabancıyı otel ağırlar. Otel yoksa gelmesin.", "", 3)], MEYDAN,
      "Gerçek olan: 1950'lerin sonunda Türkiye'ye yılda yüz bin dolayında yabancı geliyordu; kıyı kasabalarının çoğunda otel yoktu, ilk konuklar evlerde kaldı. Kasaba ve pansiyon kurgudur.", 60)

kurgu(2430, "İki Nöbet", ara("1959.8.20", "1959.10.20"),
      "Okul açıldı, sıra yetmedi. Birinci sınıfa yüz kırk çocuk yazıldı; derslik bir tane, öğretmen bir tane. Müdür sınıfı ikiye böldü: sabahçılar, öğlenciler. Öğretmen iki nöbeti de tutuyor, sesi kısıldı. Veliler bir odalı bir ev gösterdi, kirasını kendileri ödeyecek. Müfettiş evi gezdi: penceresi küçük, yönetmeliğe uymuyor.",
      [("Ev şimdilik sınıf olsun. Pencere büyütülür.", kurum(1), 9),
       ("İkinci bir öğretmen, bu ay içinde.", borc(1) + gecim(-1), 7),
       ("Yönetmelik yönetmeliktir. İki nöbet sürsün.", "", 3)], MEYDAN,
      "Gerçek olan: Türkiye'nin nüfusu 1950'de yirmi bir milyondu, 1960'ta yirmi sekiz milyona yaklaştı; okullar yetişmedi, ikili öğretim olağan hâle geldi. Okul ve sayılar kurgudur.", 60)
