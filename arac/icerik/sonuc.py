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
