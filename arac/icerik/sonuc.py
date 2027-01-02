"""Karar sonuç olayları: bir karar alındıktan bir süre sonra ne olduğunu anlatan kısa olaylar.

Her kararın gizli bir dağıtıcısı var (t45.28x0, 28x5). Dağıtıcı, o kararın henüz görülmemiş ve koşulu tutan sonuçlarından birini
rastgele seçer; hepsi görüldüyse ya da "bos" payı çıkarsa susar. O gün başka olay geldiyse iki gün bekler, ortak t45_ara aralığına bakmaz.
Kararın kendi ipucu metnine dokunulmaz: sürpriz sonuç olayındadır. Sonuçların çoğu anlatıdır; sayısal etki kararınkini geçmez.
Gerçek kişili sonuçlar kaynaklı olgudur (arastirma/27, 28). Adsız kişili sahneler kurgudur, sonunda KUR etiketi ve notta "Gerçek olan" yazar.
Bağlamayı dsl._sonuc_bagla yapar: karar hangi dosyada olursa olsun BAGLA sözlüğünden bulunur. Yazılan gün sayısı 0,6 ile çarpılır.
Kimlikler 2800-2899. 2840-2869 derleme gezisine (t45_c_plak) ayrıldı, türkü listesi gelince dolacak.
"""
import dsl
from dsl import *
from icerik.temel import _TEK, ARA
from icerik.olaylar import O, P
from icerik.tanidik import KUR

YAZI, MEYDAN, SANAYI, SENLIK = "GFX_report_event_generic_read_write", P + "political_rally", P + "industry", P + "upheaval_celebration"
BAGLA = {}  # karar kimliği: (dağıtıcı olay, kaç gün sonra)


def tarih(a, b): return f"date > {a}\ndate < {b}\n"


def sonuc(karar_, dagitici, gun, liste, bos=0):
    """liste: (no, ağırlık, koşul, başlık, metin, seçenekler, resim, not, kurgu mu)"""
    BAGLA[karar_] = (f"t45.{dagitici}", max(10, round(gun * 0.6)))   # oyuncu kararı unutmadan sonucu görsün
    dallar, acik = [], []
    for no, w, ko, ad, metin, sec, resim, not_, kur in liste:
        assert len(sec) <= 3, no
        O(f"t45.{no}", ad, metin + (KUR if kur else ""), sec, resim, {"n": not_})
        f = f"has_country_flag = t45_sn_{no}"
        engel = f"OR = {{\n\t{f}\n" + (f"\tNOT = {{\n\t\tAND = {{\n{gir(ko, 3)}\n\t\t}}\n\t}}\n" if ko else "") + "}"
        dallar.append(f"{w} = {{\n\tmodifier = {{\n\t\tfactor = 0\n{gir(engel, 2)}\n\t}}\n\tset_country_flag = t45_sn_{no}\n\tcountry_event = {{ id = t45.{no} }}\n}}")
        acik.append(f"AND = {{\n\tNOT = {{ {f} }}\n{gir(ko) if ko else ''}\n}}")
    if bos: dallar.append(f"{bos} = {{ }}")
    ic = f"if = {{\n\tlimit = {{\n\t\tOR = {{\n{gir(chr(10).join(acik), 3)}\n\t\t}}\n\t}}\n\trandom_list = {{\n{gir(chr(10).join(dallar), 2)}\n\t}}\n}}"
    govde = f"if = {{\n\tlimit = {{ has_country_flag = t45_bugun }}\n\tcountry_event = {{ id = t45.{dagitici} days = 2 }}\n\telse = {{\n{gir(ic, 2)}\n\t}}\n}}"
    dsl.OLAY.append((f"t45.{dagitici}", f"country_event = {{\n\tid = t45.{dagitici}\n\thidden = yes\n\tis_triggered_only = yes\n\timmediate = {{\n{gir(govde, 2)}\n\t}}\n}}\n"))


# ---------------------------------------------------------------- Yurdu Gezen Ressamlar (t45_c_sergi)
KESKIN = "C. Keskin, Yurdu Gezen Ressamlar, SDÜ SBD 27"
sonuc("t45_c_sergi", 2800, 45, [
 (2801, 30, "", "Köylünün Fikri",
  "Gezi bitti, ressamlar döndü. Birinin anlattığı şu: tarla kenarına sehpayı kurmuş, öküzleri çiziyormuş. Arkasında toplanan köylüler önce sustu. Sonra biri öküzün boynuzunu kısa buldu, öteki dağın yerini. Ressam boynuzu düzeltti, dağa dokunmadı. Muhtar resmi değil bezi merak etmiş: bunun arşını kaça?",
  [("Resim sergide o köyün adıyla asılsın.", ist(0.01), 8), ("Güzel. Seneye yine gitsinler.", "", 6)], YAZI,
  "Gerçek olan: 1938-43 yurt gezilerinde köylülerin resme bakıp ressama akıl verdiği anlatılır. Ressamlar geziye aralarında “Mektepten Memlekete Dönüş” dedi; yolluk 300 liraydı. Ressam ve köy kurgudur. Kaynak: " + KESKIN + ".", True),
 (2802, 30, "", "Bir Ay Yetmedi",
  "Ressamlardan biri geziden telgraf çekti. Parti her ressamdan belli sayıda resim istiyor; bir ay dolmak üzere, sehpada bitmiş iki resim var. Gerisi eskiz. Telgrafta özür yok, bir cümle var: ışık burada çabuk değişiyor, aynı yere her gün aynı saatte oturmak gerekiyor.",
  [("Süre uzatılsın, yolluk da.", pp(-10) + ist(0.01), 7), ("Süre süredir. Eskizler de sergiye girer.", "", 5)], YAZI,
  "Gerçek olan: 1938'deki ilk gezide bir ay az geldi, süre uzatıldı. Parti ilk gezide dört, son gezilerde on resim istedi. Cemal Tollu Antalya'da ışık çabuk değiştiği için aynı yere her gün aynı saatte oturdu. Telgraf kurgudur. Kaynak: " + KESKIN + "; Z. C. Bayer, Bellek Taşıyıcıları.", True),
 (2803, 25, "", "Sandıklar",
  "Sergi kapandı. Resimler çerçevelerinden çıkarıldı, sandıklandı, partinin deposuna indirildi. Depo memuru soruyor: bunlar burada mı kalacak? Sandıkların üstünde il adları yazıyor. İçlerinde bir memleketin on yılda bir kez yapılmış resmi var.",
  [("İstanbul'a, Resim ve Heykel Müzesi'ne gitsin.", pp(-15) + ist(0.01), 6), ("Her resim çizildiği ilin halkevine.", pp(-10), 6), ("Depoda dursun.", "", 3)], YAZI,
  "Gerçek olan: 1938-43 gezilerinin 675 resmi 1944'te Ankara'da Sergievi'nde toplu gösterildi. Sonra korunmadılar; bugün çoğunun yeri bilinmiyor. Depo sahnesi kurgudur. Kaynak: " + KESKIN + ".", True),
])

# ---------------------------------------------------------------- Kırkpınar (t45_c_gures): her yılın başpehlivanı
BAS = {1945: "Babaeskili İbrahim Esdi", 1946: "Sındırgılı Şerif", 1948: "Kuleli Mustafa", 1949: "Sındırgılı Şerif", 1950: "Hayrabolulu Süleyman",
       1951: "İzmitli İrfan Atan", 1952: "Balıkesirli Tarzan Mehmet", 1953: "İzmitli İrfan Atan", 1954: "Samsunlu İbrahim Karabacak", 1955: "İzmitli İrfan Atan",
       1956: "Samsunlu İbrahim Karabacak", 1957: "Bandırmalı Hasan Acar", 1958: "İzmitli Adil Atan", 1959: "Samsunlu İbrahim Karabacak", 1960: "Samsunlu İbrahim Karabacak"}
SIRA_ = ["", "", "ikinci", "üçüncü", "dördüncü"]
_g = []
for y in range(1945, 1961):
    if y == 1947:
        m = "Edirne, Sarayiçi. 1947 Kırkpınar'ında çayırdan tek ad çıkmadı: Düzceli Çolak İsmail Atay ile Hayrabolulu Süleyman birlikte başpehlivan sayıldı."
    else:
        n = sum(1 for z, a in BAS.items() if a == BAS[y] and z <= y)
        m = f"Edirne, Sarayiçi. {y} Kırkpınar'ının başpehlivanı {BAS[y]}." + (f" 1945'ten bu yana {SIRA_[n]} başpehlivanlığı." if n > 1 else "")
    _g.append((2810 + y - 1945, 10, tarih(f"{y}.7.1", f"{y + 1}.7.1"), "Başpehlivan", m, [("Tebrik telgrafı çekilsin.", "", 5)], SENLIK,
               "Kaynak: A. Usal, Edirne Kırkpınar Güreşleri ve Şenlikleri, 2006.", False))
sonuc("t45_c_gures", 2805, 25, _g)

# ---------------------------------------------------------------- CHP Sanat Mükâfatı (t45_c_roman_yarismasi)
UZUN_M = "H. Uzun, CHP Sanat Mükâfatı, Türkiyat Mecmuası 28/1"
sonuc("t45_c_roman_yarismasi", 2830, 40, [
 (2831, 10, _TEK + "date < 1946.7.1\n", "Derece Yok",
  "Bu yılın dalı piyesti. Yarışmaya 149 eser geldi; yalnız on biri şartnameye uyuyordu. Jüri hiçbirini dereceye layık görmedi. Hamdi Olcay'ın Kafa Kâğıdı 300 lira aldı, o kadar.",
  [("Şartname sadeleşsin, seneye yine açılsın.", pp(-5), 6), ("Jüri bilir.", "", 6)], YAZI,
  "Kaynak: " + UZUN_M + "; B. Aydemir, GSF Sanat Dergisi.", False),
 (2832, 10, _TEK + tarih("1946.6.1", "1947.2.1"), "Otuz Beş Yaş",
  "Bu yılın dalı şiir. 164 şair, beş yüz kadar şiir geldi. Birincilik Cahit Sıtkı Tarancı'nın Otuz Beş Yaş'ına verildi. İkinci Attilâ İlhan, üçüncü Fazıl Hüsnü Dağlarca. Yahya Kemal hastaydı, görüşünü yazıyla bildirdi.",
  [("Şiir radyoda okunsun.", ist(0.01), 7), ("Şairlere tebrik.", "", 5)], YAZI,
  "Kaynak: " + UZUN_M + ".", False),
 (2833, 10, _TEK + tarih("1947.2.14", "1948.6.1"), "Sabır Taşı",
  "Piyes jürisi birinciliği Necip Fazıl Kısakürek'in Sabır Taşı'na verdi. Parti Genel Sekreterliği itiraz ediyor: oyun 1940'ta basılmış, şartname yeni eser istiyor. Jüri toplandı, kararından dönmedi. Dosya şimdi masada.",
  [("Şartname açık. Derece iptal. (Tarihî)", kurum(-2) + pp(10), 7), ("Jüri ne dediyse o.", kurum(2) + pp(-15), 5)], YAZI,
  "Tarihte Genel Sekreterlik dereceyi iptal etti; ikincilik Ahmet Muhip Dranas'ın Gölgeler'ine kaldı, Kısakürek partiyi dava etti. Mükâfat bir daha verilmedi. Kaynak: " + UZUN_M + ".", False),
])

# ---------------------------------------------------------------- Doğan Kardeş (t45_c_dogan_kardes)
DK = "Kaynak: Doğan Kardeş üzerine derleme (arastirma/28)."
sonuc("t45_c_dogan_kardes", 2835, 30, [
 (2836, 10, "date < 1950.1.1\n", "Derginin Adı",
  "Doğan Kardeş'in yeni sayısı masada. Derginin adı Kâzım Taşkent'in oğlundan geliyor: Doğan, İsviçre'de yatılı okurken 1939'da dağdan gelen bir felakette öldü. On yaşındaydı. Babası adını çocukların eline alacağı bir dergiye verdi.",
  [("Okul kitaplıklarına abone yazdırılsın.", ist(0.01) + pp(-5), 7), ("Bir sayı da bize ayrılsın.", "", 5)], YAZI, DK, False),
 (2837, 10, tarih("1947.10.2", "1949.1.1"), "Her Hafta",
  "Doğan Kardeş artık ayda bir değil, her hafta çıkıyor. Vedat Nedim Tör sayıları yine tek tek elden geçiriyor.",
  [("Hayırlı olsun.", "", 5)], YAZI, "Dergi 2 Ekim 1947'den sonra haftalık oldu. " + DK, False),
 (2838, 10, tarih("1950.4.25", "1951.3.1") + "country_exists = RAJ\n", "Mohini",
  "Doğan Kardeş, Hindistan Başbakanı Nehru'ya açık mektup yazmıştı: Türkiye'nin çocukları bir fil istiyor. Çocuklar mektubun yanına karikatür çizdi. Nehru iki yaşında bir fil yolladı. Adı Mohini. Derginin 4 Mayıs 1950 kapağında filin karşılanışı var; kapağı Selma Emiroğlu çizdi.",
  [("Karşılamaya bir bakan da gitsin.", ist(0.01) + pp(-5), 6), ("Çocukların işi, çocuklara kalsın.", "", 6)], SENLIK, DK, False),
])

# ---------------------------------------------------------------- Ankara'nın günlük işleri (kurgu sahneler)
sonuc("t45_i_bugday", 2870, 20, [
 (2871, 30, "", "Ambarın Dibi",
  "Ofis ambarı açıldı, çuvallar kamyonlara yüklendi. Dipteki sıra başka çıktı: geçen kış çatı akmış, alttaki çuvallar küflenmiş. Ambar memuru eksiği defterden düşmemiş, çünkü düşerse hesabı ondan sorulacak. Fırıncılar kapıda bekliyor.",
  [("Küflüyü ayır, yem diye sat. Memura soru yok.", kurum(1), 7), ("Tutanak tutulsun, hesap sorulsun.", kurum(2) + pp(-10), 5), ("Karıştır gitsin. Ekmek ekmektir.", gecim(-1) + kurum(-2), 2)], SANAYI,
  "Gerçek olan: Toprak Mahsulleri Ofisi'nin depo ve silo kapasitesi 1940'larda alımların gerisindeydi; tahılın bir bölümü eğreti depolarda ve açıkta bekledi. Ambar ve memur kurgudur.", True),
 (2872, 30, "", "Kuyruğun Sonu",
  "Fırının önündeki kuyruk bu sabah köşeyi dönmedi. Fırıncı tezgâha bir tabla fazla sürdü. Kuyruğun sonundaki kadın sırası gelince iki ekmek istedi, birini önlüğüne sardı. Komşusu askerde, çocukları evde.",
  [("Böyle sabahlar çoğalsın.", "", 5)], MEYDAN,
  "Gerçek olan: ekmek 1942'den itibaren büyük şehirlerde karneyle dağıtıldı; karne savaştan sonra kalktı. Sahne kurgudur.", True),
], bos=25)

sonuc("t45_i_komur", 2875, 15, [
 (2876, 30, "", "Eksik Vagon",
  "Zonguldak'tan yirmi vagon yola çıktı, Ankara'ya on dokuzu vardı. Eksik vagon bir ara istasyonda, makasın ucunda bulundu; yarısı boştu. Kasabanın fırını, hamamı ve okulu o gece yanmış. İstasyon şefi tutanağa “tartı farkı” yazdı.",
  [("Her trenden o kasabaya bir vagon ayrılsın.", gecim(-1) + pp(-10), 6), ("Şef hakkında soruşturma.", kurum(1), 5), ("Tartı farkıdır.", "", 4)], SANAYI,
  "Gerçek olan: kömürün satışı ve dağıtımı devlet eliyle, tahsisle yapılıyordu; taşra kasabalarının çoğu kışı odun ve tezekle geçirdi. İstasyon ve şef kurgudur.", True),
 (2877, 30, "date < 1947.9.1\n", "Havzadan Dilekçe",
  "Fazla tren, fazla kömür demek. Havzadan bir dilekçe geldi, altında parmak izleri var. Köylerden nöbetle ocağa indirilenler nöbetin uzatılmasından şikâyetçi. Tarla zamanı, diyorlar; ocak bizi bekler de ekin beklemez.",
  [("Nöbet uzamasın. Tren eksik kalksın.", gecim(1) + kurum(1), 6), ("Uzasın, yevmiye de artsın.", borc(1), 6), ("Kömür beklemez.", kurum(-1), 3)], SANAYI,
  "Gerçek olan: Ereğli Kömür Havzası'nda 1940'ta başlayan iş mükellefiyeti 1 Eylül 1947'de kalktı; havza köylüleri nöbetleşe ocakta çalışmak zorundaydı. Dilekçe kurgudur.", True),
], bos=25)

sonuc("t45_i_af", 2880, 25, [
 (2881, 30, "", "İlk Sayı",
  "Mühür söküldü, makine yağlandı. Affedilen gazetenin ilk sayısı bu sabah çıktı. Başyazı teşekkür etmiyor. Mührü kimin, hangi kâğıtla vurduğunu soruyor; cevabı da yarınki sayıya bırakıyor. Bayide öğleye kalmadan tükendi.",
  [("Okuduk. Cevap yok, dava yok.", rejim(0.01), 7), ("Basın Yayın arasın: teşekkür de haberdir.", rejim(-0.01) + pp(5), 4)], YAZI,
  "Gerçek olan: 1931 tarihli Matbuat Kanunu'nun 50. maddesi hükümete gazete kapatma yetkisi veriyordu; yetki 1946'da kaldırıldı. Gazete ve başyazı kurgudur.", True),
], bos=30)

sonuc("t45_i_altin", 2885, 21, [
 (2886, 30, "", "Veznedeki Yüzler",
  "Merkez Bankası altını piyasaya verdi. İlk hafta fiyat düştü, çarşı rahatladı. İkinci hafta veznedar aynı yüzleri görmeye başladı: üç beş sarraf, her sabah, çantayla. Çarşıda fiyat yeniden kıpırdıyor.",
  [("Kişi başına sınır konsun.", kurum(1), 6), ("Alan alsın. Fiyat düştü, yeter.", "", 5), ("Satış bu kadarla kalsın.", gecim(1), 3)], YAZI,
  "Gerçek olan: Merkez Bankası'nın altın stoku savaş sonunda iki yüz tonu aşmıştı; 1946 devalüasyonundan sonra piyasaya altın satıldı. Vezne sahnesi kurgudur.", True),
], bos=30)

# ---------------------------------------------------------------- Derleme Gezisi (t45_c_plak). Türkü sözü yazılmaz; künyeler arastirma/26.
FIS = "Kaynak: Ankara Devlet Konservatuvarı Folklor Arşivi derleme fişleri (Sahne ve Müzik dergisi); C. V. Kaya, İTÜ tezi, 2014."
ELCI = "Kaynak: A. Coşkun Elçi'nin Sarısözen kitabından aktarma; C. V. Kaya, İTÜ tezi, 2014."
HEYET = "Heyet üç kişi: Muzaffer Sarısözen, Halil Bedii Yönetken ve teknisyen Rıza Yetişen. "
def _yil(y): return tarih(f"{y}.7.1", f"{y + 1}.7.1")
_T = [("Plaklar arşive, türkü radyoya.", "", 5)]
sonuc("t45_c_plak", 2840, 40, [
 (2841, 40, "date < 1946.7.1\n", "Akü",
  HEYET + "Yanlarında Almanya'dan getirtilmiş kayıt makinesi var; elektrikle, elektrik olmayan yerde aküyle çalışıyor. Bu yaz Ankara'nın ilçeleri, Çankırı, Kırşehir, Hacıbektaş, Yozgat ve Akdağmadeni dolaşıldı. Kayıt plağa yapılıyor; bir yüze üç dört parça sığıyor.",
  [("Plaklar arşive, türkü radyoya.", "", 5), ("Heyete bir akü daha alınsın.", pp(-5), 5)], YAZI, "1945 gezisi 3 Temmuz-25 Ağustos arasında yapıldı. " + FIS, False),
 (2842, 40, _yil(1946), "Yayla Yolu",
  "Heyet bu yaz güneyde: Hatay, Mersin'in yaylaları Fındıkpınarı ile Gökbelen, sonra Antalya ve Manavgat. Yönetken'in anlattığına göre radyo Sarısözen'i tanıttığı için, geldiği duyulunca herkes onu görmek istiyor; iş de böyle kolaylaşıyor.",
  _T, YAZI, "1946 gezisi 26 Temmuz-25 Ağustos arasında yapıldı. " + ELCI, False),
 (2843, 40, _yil(1947), "Ufak Memet",
  "Çanakkale, Yenice. Bağlı köyünde yirmi sekiz yaşındaki marangoz Mustafa Başol'dan “Eminem” alındı. Akçakoyun'da altmış dört yaşındaki İbrahim Nenici “Dömeke”yi söyledi. Davulun başında bir çocuk vardı; fişe “çalan ufak Memet” diye yazıldı. Yedi yaşında başlamış.",
  [("Plaklar arşive, türkü radyoya.", "", 5), ("Ufak Memet'e bir davul gönderilsin.", pp(-5) + ist(0.01), 6)], SENLIK, "Kayıt günü 28 Temmuz 1947. " + FIS, False),
 (2844, 40, _yil(1948), "Karadeniz Yakası",
  "Heyet bu yaz Kastamonu, Sinop, Safranbolu, Bartın ve Bolu'yu dolaştı; Gölköy Köy Enstitüsü'nde de kayıt yaptı. Dönüşte sandıklarda plaklar, defterlerde nota ve künye var: kim söyledi, kaç yaşında, ne iş yapar, kimden öğrendi.",
  _T, YAZI, "1948 gezisi 4 Temmuz-3 Ağustos arasında yapıldı. " + FIS, False),
 (2845, 40, _yil(1949), "Dağların Beli",
  "Eskişehir. Heyet 4 Temmuz günü Mehmet Halka'dan bir türkü aldı: “Aşamadım Şu Dağların Belinden”. Sonra Çifteler Köy Enstitüsü, Bilecik ve Söğüt. Üç hafta sürdü.",
  _T, YAZI, "1949 gezisi 3-23 Temmuz arasında yapıldı. Kaynak: TRT repertuar künyesi; C. V. Kaya, İTÜ tezi, 2014.", False),
 (2846, 25, "", "Horom",
  "Artvin. Murad Coşkun ile müzik öğretmeni Hasan Çıtak tulum eşliğinde oyun havalarını verdi: Atabarı, Delihoron, Düz Horon, Sarıçiçek. Şavşat'ta sazcı Cevri Altıntaş meyiyle “Derbeder”i çaldı; Ahıskalı Derviş'ten öğrenmiş. Fişin kenarına bir not düşüldü: horom, bükülmüş ot demetidir, on kiloya yakın gelir.",
  _T, SENLIK, "Heyet Artvin'e gerçekte 27-28 Temmuz 1950'de gitti; o yıl ilin adı Çoruh'tu. Aynı gezide Van, Ağrı, Iğdır, Kars, Ardahan, Hopa ve Fındıklı da dolaşıldı. " + FIS, False),
 (2847, 40, _yil(1951), "Klarnetçi",
  "Bu yaz heyet uzağa gitmedi: Adapazarı, Kandıra, Üsküdar, Şile, Yalova, Sulukule. Şile'de kunduracı Adil Gündöndü düğünlerden öğrendiği bir gelin türküsünü söyledi. Fişteki not: “Önce klarnetçi heyecanlandı sonraları normalleşti”. Sulukule'de elli yaşındaki Ümmügül Özbingül'den “Bozacı” alındı. Bu yıl ilk kez tele de kayıt yapıldı.",
  _T, SENLIK, "Kayıt günleri 16 ve 24 Temmuz 1951. " + FIS, False),
 (2848, 40, _yil(1952), "Gölgede Elli Derece",
  "Heyet güneydoğuda: Siirt, Bitlis, Hakkâri, Van, Mardin, Cizre. Yönetken'in anlattığına göre Sarısözen Cizre'de gölgede elli derecede yakınmadan çalıştı; Zigana'da da herkes titrerken tek ceketle durmuştu.",
  _T, YAZI, "1952 gezisi 6-31 Temmuz arasında yapıldı. " + ELCI, False),
 (2849, 15, "", "Alçak Pencere",
  "Sarısözen'in anlattığı bir Elazığ hatırası dosyaya girdi. İş mevsimiydi. Türkü bilen bir köylü, köyünden jandarmayla getirilmiş. Kahve molasında Halkevi'nin alçak penceresinden atlamış, kaçmış. Sarısözen adama hak veriyor.",
  [("Kaynak kişi jandarmayla getirilmez. Heyet köye gider.", kurum(1) + pp(-5), 7), ("Derleme harmandan sonraya kalsın.", "", 5)], YAZI,
  "Olayın yılı kaynakta yazmıyor. " + ELCI, False),
 (2850, 15, "", "Yarım Saat",
  "Sarısözen'in Pertek'ten anlattığı: iki sesli söylemeleriyle bilinen ustalar makinenin başında hep tek sesli çaldı. Heyet karışmadı, yarım saat bekledi. Ustalar coşunca ikinci ses kendiliğinden geldi. Plağa o girdi.",
  _T, YAZI, "Pertek gezisi 1944 yazındadır; Sarısözen bunu Ülkü dergisinde yazdı. " + ELCI, False),
])

# ================================================================ 1945-46'da ekrana gelen kararlar (kimlik 5500-5799)
# Hepsi adsız kişili kurgu sahne; notta neyin gerçek olduğu yazar. Kısa aralık: 15-25 gün.
ASKER, DIS = P + "turkish_soldiers", P + "inonu_diplomacy"

sonuc("t45_i_karneye_son", 5500, 15, [
 (5501, 30, "", "Alışkanlık",
  "Karnenin kalktığı haftanın pazartesisi. Fırında yaşlı bir kadın sırası gelince yine karnesini uzattı. Fırıncı almadı, ekmeği verdi. Kadın karneyi katladı, mendiline sardı, koynuna koydu. Arkasındaki sordu: niye atmıyorsun? Kadın cevap vermedi.",
  [("Saklasın. Bir daha lazım olmasın.", "", 6), ("Eski karneler toplansın, biri müzeye.", ist(0.01) + pp(-5), 5)], MEYDAN,
  "Gerçek olan: ekmek 1942 başından itibaren büyük şehirlerde karneyle dağıtıldı; karne savaştan sonra kaldırıldı. Sahne kurgudur.", True),
 (5502, 30, "", "Öğleye Kalmadan",
  "Karne kalktı, sınır da kalktı. İlk hafta fırınlar öğleye kalmadan boşaldı: alan iki günlük aldı, yarın yine bulamam diye. Belediye zabıtası bir fırının önünde sıra tutuyor. Fırıncı un istiyor, Ofis sabır.",
  [("Fırınlara bir ay ek un.", gecim(-1) + borc(1), 7), ("Bir hafta sonra herkes alışır.", "", 5)], MEYDAN,
  "Gerçek olan: savaş yıllarında ekmek istihkakı kişi başına gramla belirleniyordu; ağır işçiye fazla, çocuğa az verilirdi. Sahne kurgudur.", True),
])

sonuc("t45_n_vasington", 5505, 18, [
 (5506, 30, "", "Kaç Mil?",
  "Yemek iyi geçti. Tatlıdan sonra senatörlerden biri sordu: Kars, Moskova'ya kaç mil? Kimse hemen bilemedi. Kâtip ertesi sabah bir harita aldı, mesafeyi cetvelle ölçtü, kartın arkasına yazıp senatörün bürosuna bıraktı. Cevap gelmedi ama kart geri de dönmedi.",
  [("Her senatöre bir harita ve iki sayfa.", bati(1) + pp(-5), 7), ("Bir yemek yeter. Üstüne gitme.", "", 5)], DIS,
  "Gerçek olan: Mart 1947'deki Truman Doktrini'ne kadar Washington'da Türkiye'ye yardım kesinleşmiş değildi; Kongre'yi ikna etmek ayrıca bir iş oldu. Yemek ve senatör kurgudur.", True),
 (5507, 30, "", "On İki Kuver",
  "Yemeğin faturası Hariciye'ye geldi: üç senatör, on iki kuver, dolarla. Muhasebeci kâğıdı iki kez çevirdi. Temsil ödeneğinde bu kadar döviz yok; fark elçiliğin kira parasından düşülecek.",
  [("Ödenek artırılsın. Dost sofrada kazanılır.", borc(1) + bati(1), 6), ("Bir dahaki yemek çay olsun.", "", 6)], YAZI,
  "Gerçek olan: savaş sonrasında döviz harcamaları sıkı izne bağlıydı; dış temsilciliklerin ödenekleri dardı. Fatura kurgudur.", True),
])

sonuc("t45_n_batitrakya", 5510, 20, [
 (5511, 30, "", "Gümülcine'den Mektup",
  "Kitaplar vardı. Öğretmen teşekkür ediyor, sonra asıl derdini yazıyor: kasabanın yarısı çocuğunu yeni harfli kitapla okutmak istiyor, yarısı eski harfle. İki okul, iki heyet, iki ayrı bayram namazı. Kitap sandığı şimdilik muhtarın evinde, açılmadan duruyor.",
  [("Yeni harfli kitap gitmeye devam etsin.", ist(0.01) + pp(-5), 7), ("Hangisini isterlerse onu yolla.", "", 5)], YAZI,
  "Gerçek olan: Batı Trakya Türkleri arasında yeni harfleri savunanlarla eski yazıyı sürdürmek isteyenler uzun yıllar iki ayrı kanat oldu; azınlık okullarında ikisi de kullanıldı. Mektup kurgudur.", True),
])

sonuc("t45_n_londra_elci", 5515, 20, [
 (5516, 30, "", "Listenin Öbür Yarısı",
  "Kurmaylar 1939 ittifakının ekini açtı: verilecek malzemenin listesi. Türk subayı gelenleri işaretledi, sayfanın yarısı boş kaldı. İngiliz albay özür diledi; kendi ordusunun da aynı listeyi beklediğini söyledi. Çayı bile karneyle içiyorlar.",
  [("Kalanı yine de yazıyla iste.", bati(1), 6), ("Londra'nın cebi boş. Yüzünü Washington'a dön.", bati(1) + sov(1), 6)], DIS,
  "Gerçek olan: Türkiye, İngiltere ve Fransa ile 19 Ekim 1939'da ittifak imzaladı. İngiltere Şubat 1947'de Türkiye ve Yunanistan'a yardımı sürdüremeyeceğini Washington'a bildirdi. Görüşme kurgudur.", True),
])

sonuc("t45_n_moskova_elci", 5520, 22, [
 (5521, 30, "NOT = { has_war_with = SOV }\ncountry_exists = SOV\n", "Bekleme Odası",
  "Elçi üç gün bekletildi. Dördüncü gün kabul edildi; karşısındaki memur şeker ve tütün listesini okudu, başını salladı, ticaret için bir kâğıt uzattı. Toprak sözü edilmedi. Geri alındığı da söylenmedi. Kapıdan çıkarken duvardaki haritaya baktı: sınır çizgisi kurşun kalemle çizilmişti.",
  [("Ticaret ticarettir. İmzala.", gecim(-1), 6), ("Talep geri alınmadan imza yok.", bati(1), 6)], DIS,
  "Gerçek olan: Moskova 1925 dostluk antlaşmasını Mart 1945'te feshetti; toprak ve üs taleplerinden ancak 30 Mayıs 1953'te resmen vazgeçti. Sahne kurgudur.", True),
])

sonuc("t45_i_takas", 5525, 20, [
 (5526, 30, "", "Tartı Farkı",
  "Pamuk Köstence'ye vardı, petrol geldi. Limanda tartıldı: on iki varilde bir eksik. Romen memur omuz silkti, gözüyle yanındaki adamı gösterdi. Adam Romen değildi, bir şey de söylemedi; yalnız sayıları kendi defterine geçirdi.",
  [("Eksik kadar pamuk bir sonraki gemiden düşülsün.", "", 6), ("Ses çıkarma. Petrol petroldür.", gecim(-1) + sov(-1), 5), ("Takas burada bitsin.", gecim(1) + bati(1), 3)], SANAYI,
  "Gerçek olan: Romanya 1944'ten sonra Sovyet denetimine girdi; petrolü 1945'te kurulan Sovyet-Romen ortak şirketine bağlandı. Liman sahnesi kurgudur.", True),
])

sonuc("t45_i_sikiyonetim", 5530, 18, [
 (5531, 30, "", "İki Perde",
  "İstanbul'da bir tiyatro yeni oyununu açtı. Afişte üç perde yazıyor, sahnede iki perde oynandı: ortadaki, komutanlığın yazısıyla çıkarılmış. Seyirci tam bilet ödedi. Arada fuayede herkes eksik perdede ne olduğunu birbirine anlattı; her anlatan başka bir şey anlattı.",
  [("Komutanlık sahneye karışmasın.", rejim(0.01) + pp(-5), 6), ("Komutan bilir.", "", 5)], YAZI,
  "Gerçek olan: İstanbul ve çevre illerde sıkıyönetim Kasım 1940'ta ilan edildi, altışar ay uzatılarak Aralık 1947'ye kadar sürdü; komutanlık gazete ve yayın kapatabiliyordu. Oyun kurgudur.", True),
])

sonuc("t45_sh_jandarma", 5535, 20, [
 (5536, 30, "", "Sayı Arttı",
  "Vali telaşlı bir rapor yolladı: jandarma köyden çekileli şikâyet üç katına çıkmış, asayiş bozuluyormuş. Savcının notu kenarda duruyor: şikâyet artmadı, yazılmaya başlandı. Eskiden dayak yiyen karakola gidemezdi, çünkü karakol dayağı atandı.",
  [("Savcı haklı. Kayıt sürsün.", kurum(1), 7), ("Sayı gazeteye verilmesin.", pp(5), 4)], ASKER,
  "Gerçek olan: köylünün jandarma ve tahsildar baskısından şikâyeti 1946 seçiminde muhalefetin en çok işlediği konulardandı. Rapor kurgudur.", True),
])

sonuc("t45_sh_yolvergisi", 5540, 20, [
 (5541, 30, "", "Yarım Köprü",
  "Vergi kalktı, il özel idaresinin yol parası da onunla birlikte. Derenin üstündeki köprü yarıda kaldı: bir ayağı dikili, öbürü çizili. Karşı köyün muhtarı geldi; imeceyle bitiririz diyor, yalnız çimento ve bir usta istiyor. Mühendis imeceyle köprü olmaz diyor.",
  [("Çimento ve usta gitsin, köy bitirsin.", gecim(-1) + pp(-5), 7), ("Köprü bütçeye girsin, sırasını beklesin.", borc(1), 5)], SANAYI,
  "Gerçek olan: 1929 tarihli Şose ve Köprüler Kanunu her erkeğe yol vergisi yüklüyordu; ödeyemeyen yolda bedenen çalışırdı. Vergi 1952'de kaldırıldı. Köprü kurgudur.", True),
])

sonuc("t45_sh_ezan", 5545, 15, [
 (5546, 30, "", "İki Minare",
  "Kasabada iki cami var. Yasağın kalktığı gün birinin müezzini Arapça okudu, öbürününki Türkçe; on sekiz yıldır öyle okuyordu, başka türlüsünü unutmuştu. Cemaat iki avluya bölündü. Kaymakam telefon etti: hangisi doğru?",
  [("İkisi de serbest. Kaymakam karışmasın.", rejim(0.01), 7), ("Müftülük tek bir usul bildirsin.", kurum(-1), 4)], MEYDAN,
  "Gerçek olan: tarihte 16 Haziran 1950 tarihli kanun Arapça ezan yasağını kaldırdı, Türkçe ezanı yasaklamadı; yine de Türkçe okuyan kalmadı. Kasaba kurgudur.", True),
])

sonuc("t45_k_radyo", 5550, 22, [
 (5551, 30, "country_exists = SOV\n", "Hışırtı",
  "Yayın üçüncü haftasında. Kars'taki dinleme istasyonu bildiriyor: akşam haberlerinin dalgasında bir hışırtı başladı, her gece aynı saatte, türkülerde kesiliyor. Mühendis kulaklığı çıkardı: bizi dinlemeselerdi bastırmaya uğraşmazlardı.",
  [("Dalga boyunu her hafta değiştir.", borc(1), 6), ("Türküleri uzat, haberi kısalt.", "", 6)], YAZI,
  "Gerçek olan: Sovyetler Birliği 1948'den itibaren yabancı radyoların kendi dillerindeki yayınlarını parazitle bastırdı. Ankara Radyosu'nun kısa dalga vericisi 1938'de açılmıştı. Yayın ve istasyon kurgudur.", True),
])

sonuc("t45_k_enstitu", 5555, 22, [
 (5556, 30, "country_exists = SOV\n", "Listedeki Ad",
  "Sovyet elçiliğinden bir yazı geldi. Enstitüde çalışan agronomun adı var; “savaş suçlusu” deniyor, iadesi isteniyor. Agronom o sabah her zamanki gibi geldi, tohum kataloğunu çevirmeye devam etti. Yazıdan haberi yok. Müdür kâğıdı çekmeceye koydu, çekmeceyi kilitlemedi.",
  [("Verilmez. Yazıya cevap da verilmez.", sov(1) + bati(1), 7), ("Verilmez, ama enstitüden uzak bir işe alınsın.", "", 5)], YAZI,
  "Gerçek olan: Moskova savaştan sonra yurt dışındaki Sovyet vatandaşlarının geri verilmesini istedi; Ağustos 1945'te Türkiye'ye sığınmış 195 Sovyet askeri sınırda teslim edildi. Enstitü ve agronom kurgudur.", True),
])

sonuc("t45_n_yunan_bugday", 5560, 20, [
 (5561, 30, "country_exists = GRE\n", "Pire Rıhtımı",
  "Vapur boşaltıldı. Kaptanın raporu kısa: çuvalların hepsi hükümetin deposuna gitti. Rıhtımda bir papaz ile bir öğretmen bekliyordu; dağ köylerinden gelmişler, ellerinde köylerin listesi var. Depo memuru listeyi aldı, bir yere koydu.",
  [("Bir dahaki sefer Kızılhaç dağıtsın.", ist(0.01) + bati(-1), 7), ("Dağıtım Atina'nın işi.", bati(1), 5)], SANAYI,
  "Gerçek olan: Kurtuluş vapuru 1941-42'de işgal altındaki Yunanistan'a Kızılay'ın yardımını taşıdı, dağıtımı Kızılhaç yaptı; gemi Şubat 1942'de Marmara'da battı. Rıhtım sahnesi kurgudur.", True),
])

sonuc("t45_i_subay_lojman", 5565, 20, [
 (5566, 30, "", "Anahtar Sırası",
  "Evler bitti, anahtar listesi çıktı. Kırk daire, yüz altmış dilekçe. Kıdeme göre gidilirse üsteğmenlere hiç sıra gelmiyor; onlar da kirada oturan, ay sonunu getiremeyenler. Komutan listeyi astı, bir saat sonra indirdi.",
  [("Çocuğu olana ve kirada oturana önce.", subay(-1), 7), ("Kıdem kıdemdir.", subay(1), 4), ("Kura çekilsin.", "", 5)], ASKER,
  "Gerçek olan: 1950'lerde subay maaşlarının pahalılık karşısında erimesi ve konut sıkıntısı, genç subaylardaki hoşnutsuzluğun kaynakları arasında sayılır. Liste kurgudur.", True),
])

sonuc("t45_n_tahran", 5570, 18, [
 (5571, 30, "country_exists = PER\n", "Koridor",
  "Oylamadan sonra koridorda İran delegesi Türk delegesinin elini iki eliyle sıktı. Sovyet delegesi yanlarından geçti, ikisine de bakmadı. Akşamki resepsiyonda Türk delegesinin masasına konan kartta ülkenin adı yanlış yazılmıştı; düzelttirmedi.",
  [("Ertesi gün Sovyet delegesine selamı biz verelim.", sov(-1), 5), ("Bakmasın. Biz yerimizi seçtik.", "", 7)], DIS,
  "Gerçek olan: İran, Sovyet askerlerinin çekilmemesini Ocak 1946'da Güvenlik Konseyi'ne götürdü; bu, konseyin önüne gelen ilk meselelerdendi. Koridor sahnesi kurgudur.", True),
])

sonuc("t45_n_sofya", 5575, 20, [
 (5576, 30, "country_exists = BUL\n", "Kapıdaki Kuyruk",
  "Konsolosluğun kapısında her sabah kuyruk var: ellerinde dilekçe, Türkiye'ye göç için. Karşı kaldırımda bir adam duruyor, kuyruğun fotoğrafını çekiyor. Ertesi gün kuyruk yarıya indi. Dilekçeler artık geceleyin, kapının altından atılıyor.",
  [("Dilekçeler kapının altından da kabul.", ist(0.01), 7), ("Fotoğraf çeken için Sofya'ya nota.", sov(1) + pp(5), 5)], DIS,
  "Gerçek olan: Bulgaristan'da Türk azınlık okulları 1946'da devletleştirildi; 1950-51'de yaklaşık yüz elli bin Türk Türkiye'ye göç etti. Kuyruk sahnesi kurgudur.", True),
])

sonuc("t45_c_besiktas_hurkus", 5580, 20, [
 (5581, 30, "", "Pistin Ucu",
  "Borç kapandı, haciz kâğıdı kapıdan söküldü. Uçak bir pazar sabahı pistten kalktı. Vecihi Hürkuş'un hikâyesini meydandaki herkes biliyor: 1925'te kendi yaptığı uçakla izinsiz uçtu diye ceza almış, 1930'daki uçağına uçuş belgesini ancak Prag'da alabilmişti. Bu sefer kimse belge sormadı.",
  [("Genç pilotlar onun yanında yetişsin.", "air_experience = 3\n", 7), ("Uçsun, yeter.", "", 5)], SENLIK,
  "Gerçek olan: Hürkuş'un 1925 ve 1930'da başına gelenler yukarıdaki gibidir; 1954'te kendi hava yolu şirketini kurdu, şirket borç içinde kapandı. Pist sahnesi kurgudur.", True),
])

sonuc("t45_n_bagdat", 5585, 22, [
 (5586, 30, "country_exists = IRQ\n", "İki Defter",
  "Dicle'nin kıyısına ölçüm direği dikildi. İlk sabah Türk mühendis ile Iraklı mühendis aynı çizgiye baktı, defterlerine ayrı sayılar yazdı: biri metreyle, öteki kademle. Öğlene kadar hangisinin doğru olduğunu tartıştılar. Nehir o arada bir karış daha yükseldi.",
  [("Tek defter, iki imza.", kurum(1), 7), ("Herkes kendi defterini tutsun.", "", 4)], SANAYI,
  "Gerçek olan: 29 Mart 1946 Türkiye-Irak antlaşmasının ekindeki protokol, Dicle ve Fırat üzerinde ölçüm istasyonları kurulmasını ve verilerin Irak'a bildirilmesini öngörüyordu. Mühendisler kurgudur.", True),
])

sonuc("t45_n_sam_hatay", 5590, 20, [
 (5591, 30, "country_exists = SYR\n", "Hediye",
  "Kamyonlar geçiyor. Halepli bir şoför Antakya'da çay içtiği kahvecinin oğluna bir okul haritası bıraktı; Şam baskısı, renkli. Çocuk haritayı okula götürdü. Öğretmen baktı: Antakya, haritada sınırın öbür yanında. Gümrük müdürü soruyor: bundan sonra kamyonlarda harita da aranacak mı?",
  [("Aranmasın. Anlaşma bunun için sessizdi.", "", 7), ("Aransın, el konsun.", sd(0.01) + bati(-1), 4)], YAZI,
  "Gerçek olan: Suriye, Hatay'ın 1939'da Türkiye'ye katılmasını tanımadı; resmî haritaları ili uzun yıllar kendi sınırları içinde gösterdi. Şoför ve harita kurgudur.", True),
])
