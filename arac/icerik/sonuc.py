"""Karar sonuç olayları: bir karar alındıktan bir süre sonra ne olduğunu anlatan kısa olaylar.

Her kararın gizli bir dağıtıcısı var (t45.28x0, 28x5). Dağıtıcı, o kararın henüz görülmemiş ve koşulu tutan sonuçlarından birini
rastgele seçer; hepsi görüldüyse ya da "bos" payı çıkarsa susar. O gün başka olay geldiyse iki gün bekler, ortak t45_ara aralığına bakmaz.
Kararın kendi ipucu metnine dokunulmaz: sürpriz sonuç olayındadır. Sonuçların çoğu anlatıdır; sayısal etki kararınkini geçmez.
Gerçek kişili sonuçlar kaynaklı olgudur (arastirma/27, 28). Adsız kişili sahneler kurgudur, sonunda KUR etiketi ve notta "Gerçek olan" yazar.
Bağlamayı dsl._sonuc_bagla yapar: karar hangi dosyada olursa olsun BAGLA sözlüğünden bulunur. Yazılan gün sayısı 0,6 ile çarpılır.
Kimlikler 2800-2899 ve 5500-5799. 2840-2869 derleme gezisine (t45_c_plak) ayrıldı, türkü listesi gelince dolacak.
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


# ---- Dertlerin küçük işleri (5600-5775): her karara bir sahne. Hepsi kurgu, notlar olgu.
def _tek(karar_, no, baslik, metin, secenek, resim, not_, gun=18):
    sonuc(karar_, no, gun, [(no + 1, 30, "", baslik, metin, secenek, resim, "Gerçek olan: " + not_, True)])


_tek("t45_dz_hakim", 5600, "Aynı Şehirde",
     "Hâkim bir kaymakamın yakınını mahkûm etti. Ertesi sabah pazara çıktı; eskiden böyle kararların ertesinde bavul toplanırdı. Manav domatesi tarttı, bir tane fazla koydu, sonra geri aldı: “Rüşvet sayılmasın.” Kaymakam aynı akşam kulüpte hâkimin masasına oturmadı. Öbür masalar bunu gördü.",
     [("Kulübe bir masa daha koyun.", "", 6), ("Kaymakama usulca bir tayin.", kurum(-1), 3)], YAZI,
     "hâkimlerin tayini 1961'e kadar Adalet Bakanlığı'nın elindeydi; Yüksek Hâkimler Kurulu 1961 Anayasası'yla kuruldu.")
_tek("t45_dz_memur", 5605, "İki İğne Deliği",
     "Vali köy gezisine rozetsiz çıktı. Muhtar onu tanımadı, partinin adamına söylemeyeceği her şeyi söyledi: yolu, kantarı, geçen seçimi. Vali not aldı. Dönüşte muhtara kim olduğunu söylediler; muhtar iki gün evden çıkmadı. Üçüncü gün valiliğe bir sepet ceviz geldi, içinde not yok.",
     [("Notlar dosyaya, ceviz odacıya.", kurum(1), 6), ("Muhtarı çağırın, bir de resmen anlatsın.", "", 4)], MEYDAN,
     "1936'da valiler partinin il başkanı sayıldı; bu uygulama 1939'da kaldırıldı.")
_tek("t45_dz_universite", 5610, "Senato Kararı",
     "Senato ilk kararını verdi: hükümetin hiç sevmediği bir doçenti profesör yaptı. İkinci kararı da verdi: hükümetin çok sevdiği birini yapmadı. Rektör iki kararı aynı zarfa koydu, bakanlığa “bilgi için” yolladı. Zarfın üstüne “bilgi için” yazmak da yeni.",
     [("Zarf dosyalansın. Bilgi alındı.", "", 6), ("Sevdiğimiz için bir enstitü kurulsun.", kurum(-1) + pp(10), 3)], YAZI,
     "1946 tarihli Üniversiteler Kanunu özerklik tanıdı; 1954'te çıkan bir kanun hükümete öğretim üyesini görevden uzaklaştırma yetkisi verdi.")
_tek("t45_dz_sendika", 5615, "İlk Duruş",
     "İlk grev bir düğme fabrikasında oldu. İşçi durdu, patron şaşırdı, polis kanunu açıp okudu, sonra o da durdu. Üçüncü gün patronun karısı kapıya çay gönderdi. Dördüncü gün anlaştılar. Radyo haberi muhalefet saatinde verdi; hükümet saatinde aynı haber “sükûnet” diye geçti.",
     [("İki saatte de aynı kelime okunsun.", kurum(1), 6), ("Sükûnet de doğru bir kelime.", "", 4)], SANAYI,
     "1947 tarihli Sendikalar Kanunu grevi yasak tuttu. Grev hakkı 1961 Anayasası'yla tanındı, kanunu 1963'te çıktı.")
_tek("t45_dz_yuksek", 5620, "İlk İptal",
     "Mahkeme ilk kanunu bozdu. Küçük bir kanundu: belediye cezalarına itiraz yolunu kapatıyordu. Meclis'te kimse o kanunu hatırlamıyordu, bozulunca hatırladılar. Bir mebus kürsüde sordu: “Sıra kimin kanununda?” Mahkemenin kapıcısı o gün ilk kez gazeteciye çay ikram etti.",
     [("Karar Resmî Gazete'de, ilk sayfada.", kurum(1), 6), ("Yayımlansın. Sayfasını matbaa seçsin.", "", 4)], YAZI,
     "Anayasa Mahkemesi 1961 Anayasası'yla kuruldu, 1962'de çalışmaya başladı. Ondan önce Meclis'in çıkardığı kanunu bozabilecek bir mahkeme yoktu.")
_tek("t45_dz_nispi", 5625, "Sökülen Sıralar",
     "Marangoz sıraları söktü, yeniden dizdi. Eski düzende iktidar salonun dörtte üçüydü. Yenisinde iki taraf birbirinin yüzünü görüyor. İlk oturumda bir bakan alışkanlıkla “kabul edenler” dedi, saymaya gerek duymadı. Kâtip saydı. Bu kez saymak gerekiyordu.",
     [("Saysınlar. Alışırız.", "", 6), ("Sıraları biraz da biz ittirelim.", kurum(-1) + pp(15), 3)], MEYDAN,
     "1950 seçiminde çoğunluk usulüyle oyların yüzde elli üçü, sandalyelerin yüzde seksenden fazlasını getirdi. Nispi temsil 1961 seçiminde uygulandı.")
_tek("t45_dz_seker", 5630, "Küp Şeker",
     "Fabrikanın ilk kampanyası bitti. Köyün bakkalı şekeri ilk kez küp olarak sattı; kelle şekeri kıran çekiç tezgâhın altına kalktı. Pancarcı parasını aldı, küspeyi de istedi: hayvana yem. Müdür küspeyi hesaba katmamıştı. Şimdi kapıda bir şeker kuyruğu var, bir de küspe kuyruğu; ikincisi daha uzun.",
     [("Küspe pancarı getirene, bedava.", gecim(1), 6), ("Küspe de satılır. Fabrika masraflı.", "", 4)], SANAYI,
     "1926'da Alpullu ve Uşak'la başlayan şeker fabrikalarının sayısı 1950'lerin ortasında dörtten on beşe çıktı.")
_tek("t45_dz_yol", 5635, "Dönüş Yükü",
     "Kamyon köye boş gelmiyor. Gidişte domates götürüyor, dönüşte gazyağı, basma, bir de gazete getiriyor. Gazete iki günlük ama köyde ilk. Kahveci onu yüksek sesle okutuyor; okuyan çocuk ilan sayfasını da okudu. İstanbul'da bir fabrika işçi arıyormuş. Kahvede bir süre kimse konuşmadı.",
     [("Yol iki yöne de gider. Gitsin.", "", 6), ("İlan sayfasına köy işleri de girsin.", gecim(1), 4)], SANAYI,
     "Karayolları Genel Müdürlüğü 1950'de kuruldu. Yolla birlikte köyden şehre göç de hızlandı.")
_tek("t45_dz_plan", 5640, "Kırmızı Kalem",
     "Plan Dairesi ilk listeyi yolladı. Bakanların istediği kırk iki işten on dördü kalmış, ötekilerin üstü kırmızı kalemle çizilmiş. Çizilenlerin arasında başbakanın memleketine söz verilen köprü de var. İktisatçı kapıda bekliyor; kalemi cebinde, kapağı kapalı.",
     [("Köprü de beklesin. Liste listedir.", kurum(1) + pp(-10), 6), ("Köprü on beşinci olsun.", "", 4)], YAZI,
     "Devlet Planlama Teşkilatı Eylül 1960'ta kuruldu, ilk beş yıllık plan 1963'te yürürlüğe girdi. Plancılarla hükümet ilk yıllarda sık sık çatıştı.")
_tek("t45_dz_montaj", 5645, "Ezberlenen Parça",
     "Montaj hattında bir usta, sandıktan çıkan kapı menteşesini evde kendi tezgâhında yaptı. Getirdi, taktı, kapı kapandı. Amerikalı mühendis menteşeyi söktü, ölçtü, geri taktı. Merkeze yazdı: lisans anlaşmasında bunun maddesi yok. Usta ikinciyi de yapmış, cebinde.",
     [("Menteşe bizden olsun, anlaşmaya yazılsın.", gecim(1), 6), ("Anlaşma neyse o. Usta beklesin.", bati(1), 4)], SANAYI,
     "1954'te Tuzla'da cip montajına başlandı; Otosan 1959'da kuruldu. Yerli parça oranı yıllarca pazarlık konusu oldu.")
_tek("t45_dz_makine", 5650, "İkinci Dişli",
     "Tornanın yaptığı dişli öteki tornaya takıldı. O da çalıştı. Müdür bakanlığa rapor yazdı: fabrikanın bu yılki ürünü, fabrikanın kendisi. Bakanlıktan soru geldi: satılacak bir şey yok mu? Ustabaşı bir çekmece açtı: boş vakitte yapılmış on iki pulluk demiri.",
     [("Pulluk demiri satılsın, torna çoğalsın.", gecim(1), 6), ("Yalnız pulluk yapın. Köylü bunu bekliyor.", "", 4)], SANAYI,
     "1961'de Eskişehir demiryolu atölyesinde dört ay içinde dört “Devrim” otomobili yapıldı; seri üretime geçilmedi.")
_tek("t45_dz_arsiv", 5655, "Ödünç Defteri",
     "Kamyon kasabadan ayrılırken ödünç defterinde bir eksik çıktı: “Antigone” dönmemiş. Alan belli, kahvecinin kızı. Kız kitabı bitirmemiş; babası okumayı yasaklamış, o da geceleri okuyor. Şoför defteri kapattı. Öbür kasabada aynı kitabı soran biri bekliyor.",
     [("Kitap kızda kalsın. Yenisi basılır.", "", 6), ("Defter defterdir. Kitap geri alınsın.", "", 3)], YAZI,
     "Tercüme Bürosu 1940'ta kuruldu; 1946'ya kadar dünya klasiklerinden 496 eser yayımladı.")
_tek("t45_dz_sahne", 5660, "Viyana'dan Bir Zarf",
     "Orkestra döndü. Arkasından bir zarf geldi: Viyanalı bir nota basımevi, zeybeğin notasını istiyor. Nota yok; kemancı onu babasından kulaktan öğrenmiş. Konservatuvar kemancıyı çağırdı, çaldırdı, yazdı. Kemancı kâğıda baktı: “Bu değil,” dedi. “Ama buna da benziyor.”",
     [("Benzeyeni yollayın, kemancının adıyla.", itibar(1), 6), ("Kemancı bir kez daha çalsın, plağa.", "", 5)], SENLIK,
     "Ulvi Cemal Erkin'in “Köçekçe”si ilk kez 1943'te Ankara'da çalındı; halk ezgilerinin notaya geçirilmesi o yılların büyük işiydi.")
_tek("t45_dz_burs", 5665, "Mektup Eve Gidiyor",
     "Bağdatlı talebe evine mektup yazdı. Yurt müdürü, her mektup gibi onu da postaya verdi. Bir ay sonra Bağdat'tan cevap geldi, talebeye değil bakanlığa: talebenin babası oğlunun yazdığı şehri görmek istiyor, yanında altı kişiyle. Adam tüccar. Altı kişi de tüccar.",
     [("Buyursunlar. Ticaret Odası karşılasın.", gecim(1), 6), ("Veli ziyareti yurt müdürünün işi.", "", 4)], MEYDAN,
     "Afganistan 1920'lerden başlayarak Türkiye'ye öğrenci gönderdi; Türk hocalar da Kâbil'de ders verdi.")
_tek("t45_dz_film", 5670, "Dönüş Bileti",
     "Film yabancı salonda iki hafta oynadı. Yönetmen döndü, cebinde bir teklif var: orada bir film daha, onların parasıyla, onların oyuncusuyla. Buradaki yapımcı da bir teklif yaptı: aynı filmin devamı, köy aynı köy, bütçe yarısı. Yönetmen iki kâğıdı da masana koydu; izin değil, fikir istiyor.",
     [("Gitsin. Adı jenerikte bizim diye geçer.", itibar(1), 5), ("Kalsın. Devlet bütçenin yarısını koysun.", "", 5)], SENLIK,
     "Metin Erksan'ın “Susuz Yaz”ı 1964'te Berlin'de Altın Ayı aldı; bir Türk filminin büyük bir festivaldeki ilk ödülüydü.")
_tek("t45_dz_borc_al", 5675, "Küçük Punto",
     "Kredi geldi. Ardından bir heyet de geldi: üç kişi, üç çanta, bir hesap makinesi. Maliye'de bir oda istediler, bir de bütün defterleri. Odacı onlara çay götürdü, şekeri kendileri getirmiş. Heyet başkanı nazik bir adam; her sabah aynı soruyu soruyor: “Bugün ne basıldı?”",
     [("Oda verilsin. Defterler de.", bati(1), 6), ("Oda verilsin. Defterler haftada bir.", "", 4)], YAZI,
     "1958'de Türkiye 359 milyon dolarlık kredi karşılığında istikrar programını kabul etti; doların resmî kuru 2,80 liradan 9 liraya çıktı.")
_tek("t45_dz_borc_ode", 5680, "Makbuz",
     "Makbuz Maliye'de elden ele dolaştı. Eski bir memur onu Düyun-ı Umumiye'den kalma bir klasörün yanına koydu, ikisine birden baktı. Genç memur farkı sordu. “Ötekinde imza onlarındı,” dedi ihtiyar. Kahve hâlâ yok; odacı nohuttan bir şey kavurdu, kimse adını sormadı.",
     [("Makbuz çerçevelensin.", itibar(1), 6), ("Klasöre girsin. Daha ödenecek var.", "", 5)], YAZI,
     "Osmanlı'dan devralınan dış borcun son taksiti 1954'te ödendi.")
_tek("t45_dz_kemer", 5685, "Otobüsteki Müdür",
     "Otobüse binen müdürlerden biri yolda bir şey fark etti: durakta yağmur altında bekleyenlerin yarısı kendi dairesinin memuru. Kimse ona yer vermedi; tanımadılar. Daireye vardığında saat dokuzu on geçiyordu. İmza föyüne kendi eliyle “geç” yazdı. Sonra servis için bir yazı yazdı.",
     [("Servis memura, otobüs müdüre.", gecim(1), 6), ("Yazı beklesin. Tasarruf yılındayız.", "", 4)], MEYDAN,
     "resmî arabaların sayısı ve kimlere verileceği 1961 tarihli Taşıt Kanunu'yla sınırlandı.")
_tek("t45_sb_silo", 5690, "Yankı",
     "Silo doldu. Müdür artık içeride bağıramıyor, yankı yok. Ekim sonunda tüccar geldi: buğday ucuzken almadığına pişman, şimdi silodakini istiyor, iyi para veriyor. Müdür hesabı yaptı; satarsa bu yıl kâr yazacak. Kapının üstünde bir levha var: “Kıtlık için.” Boyası yeni.",
     [("Levha kalsın, buğday da.", "", 7), ("Yarısı satılsın. Kâr da bir ambardır.", gecim(1), 3)], SANAYI,
     "Toprak Mahsulleri Ofisi 1938'de kuruldu. 1954 kuraklığında, birkaç yıl önce buğday satan Türkiye buğday ithal etti.")
_tek("t45_sb_ihracat", 5695, "Ters Etiket",
     "Hamburglu tüccar ters etiketli kutuyu vitrine koymuş. Soran oluyormuş. İkinci siparişi yazarken bir not ekledi: etiket yine ters olsun. Fabrikada toplantı yapıldı. Etiketçi kız hatasını iki aydır saklıyordu; şimdi ondan aynı hatayı bin kez istiyorlar.",
     [("Ters olsun. Müşteri öyle istiyor.", gecim(1), 5), ("Düz olsun. Adımız düz okunsun.", itibar(1), 5)], SANAYI,
     "1950'lerde Türkiye'nin ihracatı birkaç kalemdi: tütün, pamuk, fındık, kuru üzüm, krom. Hemen hepsi işlenmeden gidiyordu.")
_tek("t45_sb_atolye", 5700, "Teminat",
     "Tornacı krediyi aldı, bir tezgâh daha koydu, yanına bir çırak. İlk taksiti gününde ödedi. İkincisini de. Üçüncüde bankaya kendisi gelmedi, çırağı geldi; usta hastaymış. Bankacı defteri açtı: teminat hanesinde “elleri” yazıyor. Kendi yazısı. Müfettiş gelecek hafta geliyor.",
     [("Hane öyle kalsın. Usta iyileşir.", "", 6), ("Teminata tezgâh yazılsın.", "", 5)], SANAYI,
     "Halk Bankası esnafa ve küçük sanatkâra kredi vermek için kuruldu, 1938'de çalışmaya başladı.")
_tek("t45_sb_mufettis", 5705, "Kayıp Anahtar",
     "Çekmecenin anahtarı bulundu: eski müfettişin emekli şoföründeymiş, evinde, bir kavanozun içinde. Getirdi, teslim etti, makbuz istedi. Yeni vali çekmeceyi açtı. Mührün yanında bir de defter var: yıllar boyunca kimlerin nereye gönderildiği. Defterin son sayfaları boş.",
     [("Defter arşive. Mühür müzeye.", kurum(1), 6), ("İkisi de çekmecede kalsın.", "", 4)], YAZI,
     "Birinci Umumi Müfettişlik 1927'de Diyarbakır'da kuruldu; olağanüstü yetkilerle yirmi yıl çalıştı, 1952'de kanunen kalktı.")
_tek("t45_sb_surgun", 5710, "Kim O?",
     "Kapıyı açan da bir göçmendi; ev ona devlet eliyle verilmişti, tapusu cebinde. İki aile avluda oturdu. Kadınlar önce çay demledi, erkekler sonra konuştu. Kaymakam geldiğinde iki ailenin çocukları aynı dut ağacındaydı. Kanunda evin kimde kalacağı yazıyor. Avlunun kimde kalacağı yazmıyor.",
     [("Dönene yeni ev, yanına. Avlu ortak.", gecim(1), 6), ("Tapu kimdeyse ev onun.", "", 3)], MEYDAN,
     "1934 İskân Kanunu'yla Batı'ya gönderilenlerin dönüşüne 1947'de izin verildi; dönenlerin çoğu evini ve tarlasını başkasında buldu.")
_tek("t45_sb_dil", 5715, "Zabıt",
     "Düğünde türkü söylendi. Karakoldan bir onbaşı da davetliydi; alışkanlıkla defterini çıkardı, sonra cebine koydu. Gece yarısı bir ihtiyar kalktı, kırk yıldır söylemediği bir ağıdı söyledi. Kimse eşlik edemedi, sözleri bilen kalmamış. Onbaşı defterini yine çıkardı. Bu kez sözleri yazıyordu.",
     [("Yazsın. Defter halkevine verilsin.", kurum(1), 6), ("Onbaşının işi türkü derlemek değil.", "", 3)], SENLIK,
     "Türkiye'de Kürtçe yayın ve basın onlarca yıl yasak kaldı; yasağı getiren son kanun 1991'de kaldırıldı.")
_tek("t45_sb_hastane", 5720, "İkinci Soru",
     "Doktor dili öğrendi, hastalar çoğaldı. Eskiden üç günlük yoldan ölmek üzere olan gelirdi. Şimdi başı ağrıyan da geliyor. Koridor dolu, ilaç dolabı boş. Doktor Ankara'ya yazdı: bir hekim daha, bir ebe, bir de tercüman. Sonra son kelimeyi çizdi, yerine “hemşire” yazdı; hemşire oralı olsun.",
     [("Üçü de gitsin. Hemşire oradan yetişsin.", gecim(1), 6), ("Şimdilik ilaç. Kadro gelecek yıl.", "", 4)], MEYDAN,
     "sağlık hizmetini köye götüren kanun 1961'de çıktı; uygulama 1963'te Muş'tan başladı.")
_tek("t45_sb_varlik", 5725, "Dört Sütun",
     "Defterler açıldı. İlk gelen bir kumaşçının oğluydu; babasının adını G sütununda buldu, yanındaki rakamı okudu, komşu dükkânın M sütunundaki rakamına baktı. Hiçbir şey demedi. Bir suret istedi. Memur suret için pul parası istedi; sonra utandı, kendi cebinden yapıştırdı.",
     [("Suretler pulsuz. Dileyene özür yazısı.", itibar(1) + pp(-10), 6), ("Suret verilsin. Yazı yok.", "", 5)], YAZI,
     "Varlık Vergisi Kasım 1942'de kondu, Mart 1944'te kaldırıldı. Defterlerde mükellefler M, G, D ve E harfleriyle ayrılmıştı; borcunu ödeyemeyen gayrimüslimler Aşkale'ye çalışmaya gönderildi.")
_tek("t45_sb_vakif", 5730, "Yeni Çatı",
     "Çatı yapıldı. Papaz açılışa mahalle muhtarını, imamı, bir de on dört yıl önce dilekçeyi kayda alan memuru çağırdı. Memur emekli olmuş, geldi. Kiremitlere uzun uzun baktı. “Dilekçe bende üç gün kaldı,” dedi, “gerisini bilmem.” Kimse gerisini sormadı. İmam kiremit ustasının adını aldı.",
     [("Öteki dilekçeler de üç günde çıksın.", kurum(1), 6), ("Güzel bir açılış olmuş.", "", 4)], MEYDAN,
     "azınlık vakıfları 1936'da mallarını bir beyannameyle bildirdi; tamir ve mal edinme izinleri onlarca yıl dava konusu oldu.")
_tek("t45_sb_kibris", 5735, "Tabela",
     "Lefkoşa'da bir kahveci yeni tabela yazdırdı: iki dilde. Tabelacı önce hangi dilin üstte olacağını sordu. Kahveci düşündü, yan yana yazdırdı. Şimdi soldan gelen müşteri bir dili önce okuyor, sağdan gelen ötekini. Londra'daki elçimiz bunu rapora koydu, altına ekledi: “Sokağın başka tarafında iki ayrı kahve açılmış.”",
     [("Tabelacıyı anayasa heyetine çağırın.", itibar(1), 5), ("Öteki iki kahveyi de izleyin.", "", 5)], MEYDAN,
     "Kıbrıs Cumhuriyeti 1959 Zürih ve Londra anlaşmalarıyla iki toplumlu bir devlet olarak kuruldu; ortaklık 1963'te bozuldu.")
_tek("t45_rf_mahalle", 5740, "Sokağın Adı",
     "Haritacı sokaklara numara verdi. Mahalleli numarayı beğenmedi; sokakların adı vardı zaten. Birinin adı “Kuyu”, çünkü kuyu orada. Birinin adı “Dul Ayşe”, çünkü ilk evi o kondurdu. Belediye meclisi kadın adı, hele böylesini, levhaya yazmak istemiyor. Ayşe Hanım levhanın parasını vermeyi teklif etti.",
     [("Levhayı belediye yapsın: Dul Ayşe Sokağı.", "", 7), ("Numara kalsın. Ad dilde yaşar.", "", 3)], MEYDAN,
     "gecekondu mahallelerine altyapı götürülmesini ve tapu verilmesini düzenleyen Gecekondu Kanunu 1966'da çıktı.")
_tek("t45_rf_universite", 5745, "İlk Ders",
     "İlk ders bir tütün deposunda yapıldı. Hoca İstanbul'dan gelmişti, bir dönem kalıp dönecekti. Sınıfta kırk talebe, bir de arka sırada dinleyen depo bekçisi var. Dönem sonunda hoca bakanlığa yazdı: kalmak istiyor. Şartı bir kütüphane. Bekçi de yazdı: kızını yazdırmak istiyor. Onun şartı yok.",
     [("Kütüphane de kurulsun, kız da yazılsın.", gecim(1), 6), ("Önce bina. Kitap arkadan gelir.", "", 4)], YAZI,
     "Ege Üniversitesi ile Karadeniz Teknik Üniversitesi 1955'te, Erzurum'da Atatürk Üniversitesi 1957'de kuruldu.")
_tek("t45_rf_isik", 5750, "Fatura",
     "Ampulden sonra ilk fatura geldi. Köyde kimse fatura görmemişti; muhtar onu cami duvarına astı, herkes okusun. En çok yakan kahveci çıktı, en az yakan imam. Değirmenci bir şey sordu: bu tel motor da çevirir mi? Mühendis çevirir dedi. Değirmenin taşını kırk yıldır su çeviriyor.",
     [("Değirmene de tel. Su tarlaya kalsın.", gecim(1), 6), ("Önce öteki köyler ampul görsün.", "", 5)], SANAYI,
     "köylerin elektriğe kavuşması uzun sürdü: Türkiye Elektrik Kurumu 1970'te kuruldu, iş ancak 1980'lerde tamamlandı.")
_tek("t45_rf_halef", 5755, "Usul",
     "Usul yazıldı, basıldı, dağıtıldı. Partide ilk kez biri adaylığını koydu; genç değil, senden beş yaş küçük. Konuşmasında adını üç kez saygıyla andı, dördüncüde geçmiş zaman kullandı. Salon fark etti. Kâtip tutanağa ne yazacağını sormadı, ne duyduysa onu yazdı.",
     [("Tutanak doğru. Sırası gelince o da gelir.", kurum(1), 6), ("Usul iyi, aday erken.", pp(10), 3)], MEYDAN,
     "1924 Anayasası'nda cumhurbaşkanının kaç kez seçilebileceğine sınır yoktu. 1961 Anayasası yedi yıllık tek dönem getirdi.")
_tek("t45_rf_kapi", 5760, "Börek",
     "Böreği getiren kadın üçüncü hafta yine geldi, yine börekle. Dördüncü hafta derdini söyledi: oğlu dört yıldır bir dairede geçici kadroda. Hademe tepsiyi geri vermek istedi. Kadın almadı: “Börek rüşvet değil, sıra parası.” Sırada arkasında altmış kişi var, yarısının elinde bir şey.",
     [("Tepsi geri verilsin, dosya açılsın.", kurum(1), 6), ("Kapıya yazın: eli boş gelinir.", "", 5)], MEYDAN,
     "dilekçe hakkı 1924 Anayasası'nda yazılıydı: herkes kendisi ya da kamu için yetkili makama ve Meclis'e başvurabilirdi.")
_tek("t45_sb_boru", 5765, "Sayaç",
     "Boru döşendi. Sayaç takmak için kapı numarası gerekti, numara için kayıt, kayıt için tapu. Su müdürü bir yol buldu: sayacı eve değil, kişiye yazdı. Şimdi mahallede kimsenin evi yok ama herkesin suyu var. Tapu müdürü bunu duyunca su müdürüne telefon etti; uzun konuştular.",
     [("Su müdürünün yolu kanun olsun.", gecim(1), 6), ("Tapu müdürü de bir yol bulsun.", "", 5)], MEYDAN,
     "1966 tarihli Gecekondu Kanunu, yerleşmiş mahallelere su, yol ve kanalizasyon götürülmesini öngördü.")
_tek("t45_sb_dolmus", 5770, "Tarife",
     "Tarife cama asıldı. İlk hafta kimse uymadı; yağmurda fiyat iki katı, bayramda üç. Belediye denetçi çıkardı. Denetçi yolcu gibi bindi, parayı uzattı, şoför üstünü eksiksiz verdi: denetçiyi ayakkabısından tanımış. Devlet ayakkabısı. Denetçi raporuna “tarifeye uyuluyor” yazdı, sonra yürüyerek döndü.",
     [("Denetçiye sivil ayakkabı.", "", 6), ("Yağmur tarifesi de yazılsın, dürüst olsun.", gecim(1), 5)], MEYDAN,
     "dolmuş İstanbul'da 1930'larda ortaya çıktı, 1950'lerde Amerikan arabalarıyla şehrin asıl taşıtı oldu.")
_tek("t45_sb_muhur", 5775, "On Üçüncü Ad",
     "Mühür kazındı. Ad, on iki köyün hiçbiri değil: mahalleli kavgayı bitirmek için oradaki tek çınarın adını koydu. İlk muhtar seçimine dört aday girdi, dördü de ayrı köyden. Kazanan ilk iş mührü boynuna astı. İkinci iş, çınarın dibine bir sıra koydurdu; kaybeden üç aday şimdi orada oturuyor.",
     [("Sıraya bir de çeşme.", gecim(1), 6), ("Mahalle kendi işini görüyor. Karışma.", "", 6)], MEYDAN,
     "şehir ve kasabalarda mahalle muhtarlığı 1933'te kaldırıldı, 1944'te yeniden kuruldu.")


# ---- Kolay yollar, yol kararları ve kalan dış işler (5800-5999; dağıtıcı çift, sonuç tek)
_tek("t45_kolay_gazete", 5800, "Boş Sütun",
     "Kapatılan gazetenin mürettibi başka bir gazetede iş buldu. İlk gece alışkanlıkla eski başlığı dizdi, fark etti, söktü. Sabah yeni gazete bir sütunu boş çıkardı; sebebini yazmadı. Bayide o sayı öğlene kalmadı. Boş sütunu kesip saklayan varmış.",
     [("Boş sütun yasak değil. Bırak.", "", 6), ("Boş sütun da yazıdır. Uyarın.", kurum(-1), 3)], YAZI,
     "1954 ve 1956'da basın kanunları ağırlaştırıldı; 1950'lerin sonunda çok sayıda gazete kapatıldı, yüzlerce gazeteci yargılandı.")
_tek("t45_kolay_yargic", 5802, "Veda Çayı",
     "Emekli edilen hâkime adliyede veda çayı verildi. Gelen azdı; gelenler de kapıya yakın oturdu. Hâkim cübbesini kalem müdürüne bıraktı: “Yerime gelen uzun boyluysa kısaltmasın, sıradaki için dursun.” Yerine gelen genç, ilk dosyasında eski hâkimin kenar notunu buldu. Notu silmedi.",
     [("Not dosyada kalsın.", "", 6), ("Dosyalar temizlensin.", kurum(-1), 3)], YAZI,
     "1954'te çıkan kanun, yirmi beş yılını dolduran hâkimin hükümetçe emekli edilmesine yol açtı; 1956'da birçok hâkim böyle emekli edildi.")
_tek("t45_kolay_bagis", 5804, "Temel Taşı",
     "Temeli atılan ilçelerden birinde kaymakam taşın etrafına tel çektirdi, keçiler girmesin diye. Bir yıl geçti. Taşın yanına biri bir tabela dikmiş: “Fabrika”. Bir ok da çizmiş, aşağıyı gösteriyor. Ankara'dan geçen bir mebus tabelayı gördü, durdu, fotoğraf çektirmedi.",
     [("O ilçeninki gerçekten yapılsın.", gecim(1) + borc(1), 5), ("Tabela kaldırılsın.", "", 5)], SANAYI,
     "1950'lerde fabrikaların yeri çoğu kez seçim hesabıyla seçildi; temeli atılıp yıllarca bitmeyenler muhalefetin başlıca konusu oldu.")
_tek("t45_ky_us", 5806, "Bir Mil Öte",
     "Üssün çevresine şamandıra dizildi. Balıkçılar bir mil öteye çekildi, balık çekilmedi; en iyi avlak şamandıraların içinde kaldı. Bir gece bir kayık içeri girdi, ağını attı, sabaha karşı çıktı. Nöbetçi gördü, rapor yazmadı; sabah karavanasında taze lüfer vardı. Şimdi komutanlık bir izin usulü soruyor.",
     [("İzin kâğıdı olsun, balık serbest.", "", 5), ("Usul yok. Şamandıra şamandıradır.", sov(1), 4)], MEYDAN,
     "Sovyetler Birliği Ağustos 1946 notasında Boğazlar'ın Türkiye ile ortak savunulmasını istedi; Ankara reddetti.")
_tek("t45_ky_fiyatx", 5808, "Tezgâhın Altı",
     "Terazinin başındaki memur bir ay sonra bakkalın müşterisi oldu. Etiketteki fiyatı ödüyor, poşeti tezgâhın altından alıyor. Karısı bunu bilmiyor, yalnız şekerin bu ay yettiğini görüyor. Müfettiş memurun raporlarını okudu: hepsi kusursuz. Bu kadar kusursuzluk onu düşündürdü.",
     [("Memurların maaşına bakın.", gecim(1), 5), ("Memurun başına bir memur daha.", "", 4)], MEYDAN,
     "1940 tarihli Millî Korunma Kanunu 1956'da ağırlaştırıldı; fiyatlar kâğıt üstünde düştü, mal tezgâh altına indi.")
_tek("t45_ky_parax", 5810, "Yeni Banknot",
     "Maaş günü veznedar desteyi saydı; banknotlar o kadar yeniydi ki birbirine yapışıyordu. Memur parayı aldı, doğruca bakkala gitti: borcunu kapatacak. Bakkal defteri açtı, kalemle bir şeyler ekledi. “Dün yazdığım fiyat,” dedi, “dündü.” Memur bu cümleyi dairede anlattı. Şimdi herkes maaşı öğleden önce harcıyor.",
     [("Matbaa bir süre dinlensin.", gecim(1), 5), ("Maaşlar ay başında, erken verilsin.", "", 4)], YAZI,
     "1950'lerde para hızla çoğaldı, fiyatlar katlandı; 1958'de lira resmen devalüe edildi.")
_tek("t45_ky_pasax", 5812, "Kantinde",
     "Yüzbaşı gazeteyi katladı, ama atmadı. Ertesi ay aynı sayfada bir ilan daha çıktı; onu da katladı. Dolabında şimdi küçük bir deste var, en üstte kendi bordrosu. Bölük komutanı desteyi gördü. Bir şey demedi. Akşam kendi dolabını açtı, o da katlamaya başladı.",
     [("Bordrolara bakılsın.", subay(-1), 6), ("Dolaplar aransın.", subay(1), 3)], MEYDAN,
     "27 Mayıs'tan sonra, Ağustos 1960'ta iki yüzü aşkın general ve binlerce subay topluca emekli edildi.")
_tek("t45_ky_dogux", 5814, "Havlamayan Köpekler",
     "Müfettişin raporunu Ankara'da bir ihtiyar memur okudu. Gençliğinde o köylerde nüfus yazmıştı. Kenara bir not düştü: “Köpek havlamıyorsa ya sürü gitmiştir ya çoban.” Dosya bir üst kata çıktı. Üst katta notu okudular, kimin yazdığını sordular. Memur emekliliğine üç ay kaldığını söyledi.",
     [("Memur oraya gitsin, saysın.", kurum(1), 6), ("Not dosyadan çıksın.", "", 4)], YAZI,
     "Doğu illerinin bir kısmı uzun yıllar yabancılara kapalı bölge sayıldı; oradan gelen haber çoğu kez yalnız resmî rapordu.")
_tek("t45_ky_mitingx", 5816, "Terzi",
     "Terzi ertesi gün hatibe provaya gelmesini söyledi. Prova sırasında konuştu: oğlu mitingden eve bir taşla dönmüş, nereden aldığını söylemiyor. Yan dükkân bir Rum kunduracının; otuz yıllık komşu. Kunduracı o gün kepengi erken indirdi. Terzi iğneyi ağzından çıkardı: “Paçayı kısaltayım mı?”",
     [("Bir dahaki miting salonda olsun.", ist(0.01), 6), ("Kısaltsın. Miting de sürsün.", sd(0.01), 4)], MEYDAN,
     "1954-55'te “Kıbrıs Türktür” mitingleri büyüdü; 6-7 Eylül 1955 gecesi İstanbul'da Rumların ev ve dükkânları yağmalandı.")
_tek("t45_ky_tapux", 5818, "Öbür Tepe",
     "Öbür tepedekiler de heyet yolladı. Sözün kendilerine de verildiğini söylüyorlar; tanık olarak meydandaki alkışı gösterdiler. Belediye reisi haritaya baktı: üçüncü tepe de boş. Tapu müdürü sessiz. Masasında şehrin haritası var; kenarına kurşun kalemle yeni bir pafta numarası yazmış, sonra silmiş.",
     [("Söz o meydan içindi. Burada biter.", pp(-10), 5), ("Üçüncü tepeye önce yol ve su.", borc(1), 5)], MEYDAN,
     "1948, 1953 ve 1966'da gecekondu afları çıktı. Her af, bir sonrakini bekleyen yeni mahalleler doğurdu.")

_tek("t45_k_gecit", 5820, "Cevap",
     "Yakalananlardan biri geri geldi; karşı taraf onu bırakmış. Cebinde bir mektup var, bize değil: Kars'ta bir kadına, elli yıl önce ayrıldığı kardeşinden. Adam mektubu açmamış. İstihbarat açmak istiyor. Kadın seksenine yakın, okuma bilmiyor; mektubu birinin ona okuması gerekecek.",
     [("Açmadan verin. Torunu okusun.", "", 6), ("Önce biz okuyalım.", "", 5)], YAZI,
     "Türk-Sovyet sınırı soğuk savaş boyunca neredeyse bütünüyle kapalıydı; Arpaçay'ın iki yakasındaki akrabalar onlarca yıl görüşemedi.")
_tek("t45_k_dikis", 5822, "Liste",
     "Liste gitti. Bir hafta sonra sınırda iki kaçakçı yakalandı, üçüncüsü yakalanmadı. Yakalanmayan, listeyi daktilo eden kâtibin bacanağıymış. Kâtip bunu kendisi söyledi, sorulmadan. “Adını yazdım,” dedi, “bir harfini yanlış yazmışım.” Daktilonun o harfi gerçekten biraz bozuk.",
     [("Daktilo tamire, kâtip yerinde.", "", 6), ("Kâtip başka daireye.", kurum(1), 4)], YAZI,
     "Sovyetler Birliği 1991'de dağıldı. Türkiye yeni cumhuriyetleri ilk tanıyan ülkelerden oldu.")
_tek("t45_u_karabekir_cirak", 5824, "İki Çırak",
     "Demirci iki çırak istemişti, ikisini de aldı. Biri körüğü çekiyor, öteki defter tutuyor: okulda hesap öğrenmiş. Bir ay sonra demirci kimin ne kadar borcu olduğunu ilk kez biliyordu. Sevinmedi; borçluların yarısı akrabaydı. Çırağı okula geri yollamak istiyor.",
     [("Defter kalsın. Usta da kursa gelsin.", gecim(1), 6), ("Çırak örsün başına, defter rafa.", "", 4)], SANAYI,
     "Kâzım Karabekir Doğu'da savaş yetimlerini topladı, onlar için sanat okulları ve atölyeler açtı.")
_tek("t45_u_karabekir_yurt", 5826, "Sökülen Demirler",
     "Pencere demirleri söküldü, hurdacıya satılacaktı. Yurdun marangoz ustası istedi: çocuklara karyola yapacak. Yaptı. Müfettiş geldi, karyolalara baktı, demiri tanıdı; aynı kışlada askerlik yapmış. “Bunlar dışarı bakmayı engellerdi,” dedi. Bir çocuk karyolanın başına ismini kazımış.",
     [("İsimler kalsın.", "", 7), ("Demirbaşa isim yazılmaz.", "", 3)], MEYDAN,
     "Karabekir'in Doğu'da topladığı binlerce yetim, Sarıkamış, Erzurum ve çevresindeki okullarda büyüdü.")
_tek("t45_u_karabekir_doksan_bir", 5828, "Yerdeki Harita",
     "Ders bitti, harita yerde kaldı. Çocuklardan biri ayakkabısını çıkarıp üstünde yürüdü, sınırın öbür yanına geçti, geri döndü. Öğretmen kızmadı. Sordu: “Orada ne gördün?” Çocuk düşündü: “Dedemin köyü oradaymış. Haritada yazmıyor.” Öğretmen kalemi çocuğa verdi.",
     [("Yazsın. Harita sınıfta kalsın.", sd(0.01), 6), ("Harita duvara. Kalem öğretmene.", "", 4)], MEYDAN,
     "Kars 1878'den 1918'e Rus idaresinde kaldı; bugünkü sınır 1921'de Moskova ve Kars antlaşmalarıyla çizildi.")
_tek("t45_u_senato_kahve", 5830, "İki Çerçeve",
     "Çerçeveci hatasını düzeltmeyi teklif etti: büyüğü kesecek. Kahveci istemedi, küçüğe paspartu yaptırdı. Şimdi iki resim aynı boyda, biri biraz daha uzakta duruyor gibi. Müşteriler hangisinin uzakta olduğu konusunda anlaşamıyor. Kahveci memnun: tartışan müşteri çay içiyor.",
     [("Kahveciye dokunmayın.", "", 7), ("Resimler arasına bir de saat asılsın.", "", 4)], MEYDAN,
     "İnönü 1938'de “Millî Şef” unvanını aldı, resmi paralara ve pullara kondu; 1950'den sonra kaldırıldı.")
_tek("t45_u_senato_hukuk", 5832, "On Üçüncü Nüsha",
     "Daktilo on iki nüsha çıkardı. Sabah on üçüncü bir nüsha bir gazetenin masasındaydı. On iki kişi birbirine bakmadı; herkes kendi nüshasını cebinden çıkarıp gösterdi. Karbon kâğıdı sayıldı: bir yaprak fazla kullanılmış. Daktilocu kız on altı yaşında, ev sahibinin yeğeni; gazeteyi hiç okumazmış.",
     [("Madem çıktı, hepsi yayımlansın.", kurum(1), 6), ("Bir dahaki gece daktilo yok.", "", 4)], YAZI,
     "Cumhuriyet Senatosu 1961 Anayasası'yla kuruldu, 1980'e kadar çalıştı. Ondan önce Meclis tek kamaralıydı.")
_tek("t45_u_senato_bahce", 5834, "Domates",
     "Ziyaretten bir hafta sonra Ankara'ya bir sandık geldi: domates. İçinde not yok. Sandık Meclis lokantasına verildi, aşçı salata yaptı. Yiyenler kimin gönderdiğini öğrenince iki gruba ayrıldı: bir daha alanlar ve tabağı itenler. Garson sayıyı tuttu. Kimse sormadı, o da söylemedi.",
     [("Garsona sor.", "", 5), ("Sandığa teşekkür yaz, sayıyı sorma.", "", 6)], MEYDAN,
     "Mareşal Fevzi Çakmak 1944'te emekli edildi, Erenköy'deki evinde yaşadı; 1946'da muhalefet listesinden mebus seçildi, 1950'de öldü.")
_tek("t45_u_enver_adas_mektubu", 5836, "Kırk İki Cevap",
     "Kırk iki mektuptan otuz birine cevap geldi. Çoğu kısa: adını babası koymuş, 1915'te. Biri uzun: adını 1923'te değiştirmek istemiş, nüfus memuru “ne gerek var” demiş. Biri yalnız bir fotoğraf yollamış; arkasında Sarıkamış yazıyor, önünde kimse yok, yalnız kar.",
     [("Fotoğrafı sakla. Cevap yazma.", "", 6), ("Otuz birine de davetiye.", pp(10), 4)], YAZI,
     "Enver Paşa 1922'de bugünkü Tacikistan'da çarpışırken öldü; naaşı 1996'da İstanbul'a getirildi.")
_tek("t45_u_enver_mulakat", 5838, "Satranç",
     "Evde satranç turnuvası yapıldı. Finale bir Kazanlı terzi ile bir Dağıstanlı eski subay kaldı. Oyun dört saat sürdü; seyirciler dört dilde akıl verdi, ikisi de dinlemedi. Terzi kazandı. Subay tahtayı topladı, sonra duvara baktı: “Buraya bir harita lazım,” dedi. Oda sustu.",
     [("Duvara bir ayna asın.", "", 6), ("Harita asılsın. Küçük olsun.", sov(1) + sd(0.01), 3)], MEYDAN,
     "Kafkasya'dan, Kırım'dan ve Türkistan'dan gelen sürgünler İstanbul ve Ankara'da dernekler kurdu, dergiler çıkardı.")
_tek("t45_u_enver_tezgah", 5840, "Şikâyet Dilekçesi",
     "Komşuların dilekçesi belediyeye vardı. İmzalayanların arasında fabrikanın gece bekçisi de var; gündüz uyuyamıyormuş. Ustabaşı bekçiyi çağırdı. Bekçi haklıydı, bunu ikisi de biliyordu. Sonra bir şey daha söyledi: geceleri barut deposunun kapısı açık kalıyormuş, vardiya acele ettiği için.",
     [("Gece vardiyası dursun, depo sayılsın.", "", 6), ("Kapıya ikinci bekçi. İş sürsün.", sd(0.01), 4)], SANAYI,
     "Nuri Killigil'in Sütlüce'deki silah fabrikası 2 Mart 1949'da havaya uçtu; kendisi de içindeydi.")
_tek("t45_u_hanedan_mevlit", 5842, "Ayakkabılar",
     "Mevlit bitti, ayakkabılar karıştı. Polis kendi ayakkabısını bulamadı; yerinde bir çift eski, iyi dikilmiş iskarpin kalmıştı. Giydi, karakola döndü. Komiser iskarpinlere baktı, içindeki damgayı okudu: saray kunduracısı, 1910. Raporda mevlide kaç kişinin geldiği yazıyor. Ayakkabı yazmıyor.",
     [("İskarpin sahibine geri gitsin.", "", 6), ("Sahibi kimmiş, o da rapora girsin.", "", 4)], MEYDAN,
     "Osmanlı hanedanı Mart 1924'te sürgün edildi. Kadın üyelere 1952'de, erkeklere 1974'te dönüş izni verildi.")
_tek("t45_u_hanedan_kahire", 5844, "Sofradaki Yer",
     "Yemekte protokol sorunu çıktı: misafir ev sahibinin sağına mı oturacak, karşısına mı? Sağı, eşit demek. Karşısı, misafir demek. Saray nazırı kartı iki kez değiştirdi. Sonunda masayı yuvarlak kurdular. Ev sahibi yemek boyunca güldü; kahvede bir soru sordu: “Sizin orada ordu kime bakar?”",
     [("“Millete.” Kısa cevap.", "", 6), ("Cevap verme, kahveyi öv.", "", 5)], SENLIK,
     "Mısır Kralı Faruk Temmuz 1952'de subayların darbesiyle tahttan indirildi; ertesi yıl krallık kaldırıldı.")
_tek("t45_u_hanedan_hatira", 5846, "Aynı Sokak",
     "Defterler toplandı. Beş dilde yazılmış beş sayfa aynı sokağı anlatıyor; fırının yeri beşinde de aynı, adı beşinde de başka. Yalnız bir ayrıntı tutmuyor: sokaktaki yangın. Üçü 1912 diyor, ikisi 1918. Derleyen memur tarihi sordu. Beş ihtiyar bir odada toplandı, akşama kadar konuştu. İki yangın varmış.",
     [("İkisi de yazılsın.", kurum(1), 7), ("Defter tek dilde basılsın.", "", 3)], YAZI,
     "İstanbul'un Rum nüfusu 6-7 Eylül 1955'ten sonra hızla azaldı; eski mahallelerin hafızası büyük ölçüde gidenlerle gitti.")
_tek("t45_u_aydinlanma_gezici_kitaplik", 5848, "İkinci Eşek",
     "İkinci eşek geldi. Köylerden biri kitap istemedi; ağa istememiş. Kütüphaneci eşeği köyün çeşmesine bağladı, bir saat bekledi, döndü. Ertesi hafta yine bağladı. Üçüncü hafta heybeden bir kitap eksilmişti. Dördüncü hafta kitap yerindeydi, arasında bir kuru yaprak, yirmi üçüncü sayfada.",
     [("Eşek her hafta o çeşmeye uğrasın.", "", 7), ("Ağayla konuşun, usulünce.", "", 4)], YAZI,
     "Ürgüp'te kütüphaneci Mustafa Güzelgöz 1940'larda kitapları eşek sırtında köylere taşıdı.")
_tek("t45_u_aydinlanma_egitmen", 5850, "Çavuşun Sınıfı",
     "Eğitmen sınıfı bölük gibi dizdi. Çocuklar sayı saymayı sıra olmaktan, harfi yoklamadan öğrendi. Müfettiş beğenmedi: çocuk asker değil. Köylü beğendi: çocuklar ilk kez sessiz. Eğitmen ikisini de dinledi. Ertesi gün sıraları halka yaptı, kendisi ortaya oturdu. Nerede duracağını bilemedi, ayağa kalktı.",
     [("Eğitmenlere bir yaz kursu daha.", kurum(1), 6), ("Köylü memnunsa dokunmayın.", "", 5)], MEYDAN,
     "eğitmen kursları 1936'da açıldı: askerliğini çavuş olarak yapmış köylüler kısa bir kurstan sonra köylerinde ilk üç sınıfı okuttu.")
_tek("t45_u_aydinlanma_butce", 5852, "Kesilen Kalem",
     "Bütçeden kesilen kalemin adı belli oldu: bir alayın yeni kışlık kaputları. Alay komutanı itiraz etmedi. Bir yazı yazdı, enstitüye: talebeler dikiş biliyor mu? Biliyorlarmış. Kumaşı ordu verdi, enstitü dikti. Kaputlar biraz bol oldu; talebeler ölçüyü kendi öğretmenlerinden almış.",
     [("Bu iş her yıl yapılsın.", subay(-1), 6), ("Bir kerelik. Terzi terzidir.", "", 4)], SANAYI,
     "Köy Enstitüleri 1940'ta kuruldu; talebeler okullarının binasını, tarlasını, atölyesini kendileri yaptı. Enstitüler 1954'te öğretmen okuluna çevrildi.")
_tek("t45_u_demokrat_miting", 5854, "Kamyonun Sahibi",
     "Kürsü olan kamyonun sahibi bir nakliyeciydi. Mitingden sonra iki resmî daire onunla sözleşmesini yenilemedi. Nakliyeci şikâyet etmedi; kamyonun kasasına, konuşmacının durduğu yere, küçük bir pirinç levha çaktırdı. Üstünde yalnız tarih var. Şimdi yük alan herkes levhayı soruyor.",
     [("Sözleşmeler yenilensin.", kurum(1), 6), ("Levhaya karışmayın, sözleşmeye de.", "", 4)], MEYDAN,
     "Demokrat Parti 7 Ocak 1946'da kuruldu. İlk yıllarında toplantı yeri bulmakta, salon kiralamakta güçlük çekti.")
_tek("t45_u_demokrat_sandik_gonullusu", 5856, "İki Kişi",
     "Bir köyde okuma yazma bilen iki kişi bulunamadı; bir kişi vardı, o da imamdı. İkincisini komşu köyden getirdiler: on dört yaşında bir kız, ilkokulu bitirmiş. Sayım gecesi tutanağı o yazdı, imam okudu. Sonuç kimseyi memnun etmedi. Tutanağa kimse itiraz edemedi.",
     [("Kıza bir teşekkür yazısı.", kurum(1), 7), ("Yaş sınırı konsun.", "", 3)], MEYDAN,
     "1946 seçiminde oy açık verildi, gizli sayıldı. 1950'de gizli oy, açık sayım ve yargı denetimi geldi.")
_tek("t45_u_demokrat_muhalefete_soz", 5858, "Yarım Saat",
     "İlk yarım saati dinlemek gerçekten zordu. İkincisinde muhalefet sözcüsü bir rakam yanlış okudu; ertesi gün özür diledi, doğrusunu söyledi. Radyo idaresine mektup yağdı. Çoğu rakamla ilgili değil: dinleyiciler bir radyoda ilk kez birinin “yanılmışım” dediğini duymuş.",
     [("Bakanlar da denesin.", kurum(1), 6), ("Güzel. Yarım saat yeter.", "", 5)], YAZI,
     "1950'lerde muhalefet radyodan yararlanamamaktan yakındı; 1958'den sonra “Vatan Cephesi”ne katılanların adları radyodan okundu.")
_tek("t45_u_mukaddes_sohbet", 5860, "Arka Oda",
     "Arka odaya bir gün yanlış adam girdi: kitapçıya borcunu ödemeye gelen bir lise fizik öğretmeni. Çay verdiler, oturdu. Konu kaderdi. Öğretmen bir süre dinledi, sonra tahta istedi; tahta yoktu, paket kâğıdına çizdi. Tartışma sabaha kadar sürdü. Kitapçı kâğıdı sakladı, borcu sildi.",
     [("Öğretmen yine gelsin.", kurum(1), 6), ("Arka oda arka odadır. Kapı kapansın.", "", 4)], YAZI,
     "1925'te kapatılan “Sebilürreşad” 1948'de yeniden çıktı; çok partili yıllarda dinî yayınlar hızla çoğaldı.")
_tek("t45_u_mukaddes_vakif", 5862, "Kazan",
     "Aşevi açıldı. İlk gün yüz kişi bekleniyordu, üç yüz kişi geldi. Aşçı çorbaya su kattı, yetti. İkinci gün gelenlerin arasında bir adam vardı; ceketi iyi, ayakkabısı eski. Sıraya girdi, çorbasını içti, çıkarken kapıdaki kutuya bir zarf bıraktı. İçinde bir ayın eti kadar para, bir de not: “Emekli memur.”",
     [("Kutunun hesabı açık tutulsun.", kurum(1), 6), ("Kim olduğu araştırılmasın.", "", 6)], MEYDAN,
     "Osmanlı'dan kalan vakıfların çoğu 1924'te kurulan Vakıflar Umum Müdürlüğü'ne bağlandı; imaretlerin pek azı açık kaldı.")
_tek("t45_u_mukaddes_hocayla_profesor", 5864, "Aynı Soru",
     "Soru şuydu: yağmur duasına çıkılır mı? Hoca, çıkılır dedi, ama kuyu da kazılır. Fizikçi, kuyu kazılır dedi, ama duaya çıkan köylü kuyuyu daha iyi kazıyormuş; bunu bir barajda görmüş. Salon alkışlamak için birinin yanılmasını bekliyordu. İkisi de yanılmadı. Çıkarken paltolarını karıştırdılar.",
     [("Bu konuşma basılsın.", kurum(1), 6), ("Güzel bir geceymiş. Yeter.", "", 5)], YAZI,
     "Ahmet Hamdi Akseki 1947'de Diyanet İşleri Başkanı oldu; din görevlisi yetiştirecek okulların programı için yıllarca uğraştı.")
_tek("t45_u_turan_nutuk", 5866, "Sessizlik",
     "Törende konuşma yapılmadı. Bir dakikalık sessizlik istenmişti, üç dakika sürdü; kimse bitirmeye cesaret edemedi. Sonunda bir simitçi bağırdı, herkes rahatladı. Polis raporu kısa: “Kimse bir şey demedi.” Amir raporu geri yolladı: ne demediklerini soruyor.",
     [("Rapor böyle kalsın.", "", 6), ("Seneye törene izin yok.", "", 4)], MEYDAN,
     "3 Mayıs 1944'te Ankara'da Nihal Atsız davası sırasında gençler yürüdü; ardından Irkçılık-Turancılık davası açıldı, sanıklar 1947'de beraat etti.")
_tek("t45_u_turan_mulakat", 5868, "Meslek Hanesi",
     "Dernek gelenlere iş arıyor. Kayıt defterinde meslek hanesi var. Bir Kırımlı “öğretmen” yazdırdı; diploması yok, okulu da yok artık. Bir Kazanlı “matbaacı”; makinesi orada kaldı. Kâtip ikisine de aynı işi buldu: bir un deposunda hamallık. Öğretmen akşamları deponun bekçisine okuma öğretiyor.",
     [("Diplomasına bakmadan imtihan edin.", gecim(1), 6), ("İş iştir. Şimdilik depo.", "", 4)], MEYDAN,
     "Kırım Tatarları Mayıs 1944'te topluca sürüldü. Türkiye'ye ulaşabilenlerin çoğu savaş sonunda Avrupa'daki kamplardan geldi.")
_tek("t45_u_turan_dag_talimi", 5870, "Kar Körlüğü",
     "Dönüşte gençlerden ikisinin gözü kar yanığıydı. Köyde bir kadın onlara çay demledi, gözlerine patates bastı. Nereden geldiklerini sordu; “dağdan” dediler. Ne aradıklarını sordu. Bunu kendi aralarında da konuşmamışlardı. Kadın güldü: “Benim oğlan da bir şey arıyordu. Almanya'da bulmuş, fabrikada.”",
     [("Seneye gözlükle çıksınlar.", "", 6), ("Talim bitti. Gençlere iş bulun.", gecim(1), 4)], MEYDAN,
     "1944 davasının sanıkları arasında genç subaylar da vardı; biri üsteğmen Alparslan Türkeş'ti.")
_tek("t45_u_sosyalist_bildiri", 5872, "Duvar",
     "Bildirilerin çoğu sabaha kadar söküldü. Biri kaldı: bir tütün deposunun duvarında, yüksekte. Belediye işçisi merdiven getirdi, çıktı, okudu, indi. Amirine yetişemediğini söyledi. Merdiven üç metre, bildiri iki buçukta. Amir kendisi çıktı. O da indi. Bildiri hâlâ orada; yağmur bekleniyor.",
     [("Yağmur halletsin.", "", 6), ("Duvarı boyayın.", "", 4)], MEYDAN,
     "1946'da kurulan iki sosyalist parti ve bağlı sendikalar aynı yılın aralık ayında sıkıyönetimce kapatıldı.")
_tek("t45_u_sosyalist_sandik", 5874, "Fazla Kişi",
     "Kasadaki fazla kişinin kim olduğu anlaşıldı: bir polis. Aidatını düzenli ödüyor, toplantıda az konuşuyor. Anlaşılınca çıkarılmasını isteyenler oldu. Veznedar defteri açtı: adamın verdiği para üç mahpus ailesinin bir aylık kirasını tutuyor. “Devlet ilk kez bize aidat ödüyor,” dedi.",
     [("Kalsın. Makbuzunu da alsın.", "", 6), ("Çıkarın. Para iade.", "", 4)], MEYDAN,
     "1951 tevkifatında 167 kişi komünist parti üyeliğinden yargılandı; ailelerine yardım toplamak da soruşturma konusu oldu.")
_tek("t45_u_sosyalist_bagimsiz", 5876, "İki Cevap",
     "Mektuba Moskova cevap vermedi. Cevap iki başka yerden geldi. Belgrad'dan kısa bir tebrik. Ankara Emniyeti'nden bir çağrı: mektubu kimin yazdığını değil, niye açık yazdığını soruyorlar. Yazan düşündü. “Kapalı yazsaydım,” dedi, “yine siz okuyacaktınız. Zahmet olmasın istedim.”",
     [("Tutanağa aynen geçsin.", kurum(1), 6), ("Belgrad'a teşekkür yazılsın.", sov(1), 4)], YAZI,
     "Yugoslavya 1948'de Moskova'yla yollarını ayırdı; “kendi yolundan sosyalizm” o günden sonra Doğu Avrupa'da cezalandırılan bir suç oldu.")
_tek("t45_u_demirag_ucus_gosterisi", 5878, "Alçak Uçuş",
     "Talebelerden biri fazla alçaktan geçti; bir kadının şapkası uçtu, kalabalık güldü. Sivil havacılık memuru gülmedi, rapor yazdı. Şapkanın sahibi bir gazete patronunun karısıymış. Ertesi gün gazete gösteriyi birinci sayfadan verdi, fotoğrafta şapka havada. Altyazı: “Türk göklerinde ilk kaza.”",
     [("Talebeye ceza, okula teşekkür.", "", 6), ("Gösteriler izne bağlansın.", "", 4)], SENLIK,
     "Nuri Demirağ 1940'larda Yeşilköy'de kendi parasıyla bir uçuş okulu ve pist yaptırdı; bugünkü havalimanı o arazidedir.")
_tek("t45_u_demirag_ortaklik", 5880, "Hisse Senedi",
     "Hisseler satıldı. Sivaslı bir kasap üç tane aldı, senetleri dükkâna astı, terazinin yanına. İlk genel kurula geldi, söz istedi: fabrikanın bu yıl ne kazandığını soruyor. Yönetim anlatmaya başladı. Kasap sözünü kesti: “Kilosunu söyleyin.” Salon güldü. Muhasebeci gülmedi; hesabı yapmaya başladı.",
     [("Bilanço herkesin anlayacağı dille.", gecim(1), 6), ("Kasap da yönetime girsin.", "", 5)], SANAYI,
     "Nuri Demirağ 1945'te çok partili dönemin ilk muhalefet partisini, Millî Kalkınma Partisi'ni kurdu; devletçiliğe karşı özel girişimi savundu.")
_tek("t45_u_demirag_dogulu_talebe", 5882, "Türkçe Kursu",
     "Kursun ilk ayı bitti. Tahranlı talebe Türkçeyi İstanbul ağzıyla konuşuyor, Bağdatlı Anadolu ağzıyla: biri Beyoğlu'nda kalıyor, öteki hocanın köylüsünün yanında. İkisi birbirini düzeltiyor. Hoca hangisinin doğru olduğunu söylemedi. Sınavda ikisi de aynı kelimeyi yanlış yazdı; hocadan öğrenmişler.",
     [("Seneye iki katı talebe.", itibar(1) + borc(1), 5), ("Bu kadarı yeter, iyi okusunlar.", "", 5)], YAZI,
     "Millî Kalkınma Partisi'nin programında Doğu ülkeleriyle bir birlik düşüncesi de vardı; parti sandıkta hiç varlık gösteremedi.")
_tek("t45_u_devlet_teftis", 5884, "Habersiz",
     "Müfettiş kasabaya habersiz geldi. Otelde yer yoktu: bütün odalar, bir gün önce gelen başka bir müfettişin maiyetine ayrılmış. O da habersiz gelmiş. İkisi kahvede karşılaştı, birbirini teftiş etti. Kaymakam iki rapor birden alacak. Kasabada bunu herkes biliyor, bir kaymakam bilmiyor.",
     [("İki rapor da gelsin, karşılaştırılsın.", kurum(1), 6), ("Teftişlerin bir takvimi olsun.", "", 4)], YAZI,
     "umumî müfettişlikler 1927'den başlayarak kuruldu; müfettiş birkaç ilin valisinin üstünde, geniş yetkili bir memurdu.")
_tek("t45_u_devlet_gecit", 5886, "Yağmur",
     "Yağmur yağdı. Kıta bozulmadı. Tribün bozuldu: protokol şemsiye açtı, arkadakiler göremedi. Bir ilkokul öğretmeni talebelerini şemsiyesiz tuttu, çocuklar titredi, geçit bitene kadar kımıldamadı. Akşam üçü ateşlendi. Vali öğretmene takdirname yazdı. Hekim de bir yazı yazdı; o başka bir dosyada.",
     [("İki yazı aynı dosyaya girsin.", "", 6), ("Takdirname gitsin.", sd(0.01), 4)], MEYDAN,
     "Cumhuriyet'in onuncu yılı 29 Ekim 1933'te bütün yurtta büyük geçit törenleriyle kutlandı; sonraki bayramlar o ölçüyle anıldı.")
_tek("t45_u_devlet_sanayi_hamlesi", 5888, "Makas",
     "Kurdele kesildi, makas kayboldu. Gümüş bir makastı, demirbaşa kayıtlı. Üç gün arandı. Dördüncü gün fabrikanın terzihanesinde bulundu: bir kadın işçi onunla kumaş kesiyordu. “İyi kesiyor,” dedi. Müdür makası geri aldı. Ertesi gün terzihanenin üretimi düştü.",
     [("Terzihaneye iyi makas alınsın.", gecim(1), 6), ("Gümüş makas terzihanede kalsın.", "", 5)], SANAYI,
     "Birinci Beş Yıllık Sanayi Planı 1934'te başladı: Kayseri ve Nazilli bez fabrikaları, ardından 1939'da Karabük demir çelik açıldı.")
_tek("t45_n_yunan_silah", 5890, "Mavzerin Kundağı",
     "Mavzerler gitti. Birkaç ay sonra biri geri geldi: Epir'de bir dağ köyünde bulunmuş, kundağına eski yazıyla bir ad kazınmış. Yunan subayı merak edip yollamış. Harbiye'de bir emekli albay yazıyı okudu. Ad, Yanya'da 1913'te esir düşen bir erin adı. Tüfek o gün de oradaymış.",
     [("Tüfek müzeye, hikâyesiyle.", itibar(1), 6), ("Öteki tüfeklerin kundağı kazınsın.", "", 3)], MEYDAN,
     "Yunan iç savaşı 1946'dan 1949'a sürdü. Mart 1947'de Truman, Yunanistan ve Türkiye için Kongre'den 400 milyon dolar istedi.")
_tek("t45_n_abadan", 5892, "Battaniye",
     "Ağrı'daki jandarma komutanı bir rapor yazdı: geceleri geçen kamyonların yükü “üzüm” diye beyan ediliyor, üzüm kokmuyor. Gümrük memuru battaniyeli bir motoru yokladı, elini sildi. İngiliz konsolosu aynı hafta Erzurum'a geldi; şehri geziyor, en çok garajları.",
     [("Konsolosa rehber verin, uzun gezsin.", "", 6), ("Kamyonlar bir süre dursun.", bati(1), 4)], SANAYI,
     "İran 1951'de petrolünü millîleştirdi; İngiltere ambargo koydu, İran petrolünü alan gemilere el koydurdu.")
_tek("t45_n_musaddik_ziyaret", 5894, "İki Saat",
     "Konuşma bitti. Zabıt kâtipleri iki saatin yarısını yazabildi; gerisinde ihtiyar adam ağlıyordu, ağlamanın zaptı tutulmaz. Tercüman bir cümleyi çevirmedi. Sorulunca söyledi: “Sizin petrolünüz yok, buna şükredin.” Salonda bunu duyan iki kişi birbirine baktı. İkisi de jeolog.",
     [("Cümle zapta geçsin.", "", 6), ("Jeologlar bir rapor yazsın.", gecim(1), 5)], MEYDAN,
     "Musaddık Ağustos 1953'te darbeyle devrildi. Türkiye o yıllarda Londra ve Washington'ın yanında durdu.")
_tek("t45_n_balkan_kurmay", 5896, "Üç Kalem",
     "Üç subay haritaya üç ayrı renk kalemle çizdi. Akşam haritayı katlayıp kasaya koydular; anahtarı kim tutacak? Kurayı Yugoslav kazandı. Sabah harita yerindeydi, yalnız Makedonya'nın üstünde silgi izi vardı. Üçü de kendi çizgisinin silindiğini söyledi. Üçü de haklıydı.",
     [("O bölge haritada boş kalsın.", "", 6), ("Üç anahtar, üç kilit.", "", 5)], MEYDAN,
     "Türkiye, Yunanistan ve Yugoslavya Şubat 1953'te Ankara'da dostluk antlaşması, 1954'te Bled'de ittifak imzaladı; Kıbrıs yüzünden işlemedi.")
_tek("t45_n_tebriz_radyo", 5898, "İstek Mektubu",
     "Tebriz'den radyoya bir mektup geldi; bir ayda, üç ülke dolaşarak. Yazan bir kadın. Bir türkü istiyor; adını bilmiyor, iki dizesini yazmış. Arşivde yok. Spiker dizeleri yayında okudu, bileni sordu. Kars'tan bir çoban yazdı: türkü onların köyünün. Kadının da o köyden olduğu anlaşıldı.",
     [("Çoban radyoya gelsin, söylesin.", "", 7), ("Mektuplar yayında okunmasın.", "", 3)], SENLIK,
     "Tebriz'de Aralık 1945'te Sovyet desteğiyle kurulan Azerbaycan Millî Hükümeti bir yıl yaşadı; Aralık 1946'da İran ordusu şehre girdi.")
_tek("t45_n_gocmen_evi", 5900, "Badana",
     "Evler beyaz badanalıydı. İlk bahar geçti; her ev başka renge boyandı. Mavi, Rodop köylerinin rengi. Sarı, Deliorman'ın. İskân memuru şikâyetçi: plan bozuldu. Muhtar başka şeyden şikâyetçi: renkler ayrı sokaklarda toplanıyor, çocuklar kendi renginin sokağında oynuyor.",
     [("Okul tek renk, ortada olsun.", gecim(1), 6), ("Yeniden beyaza boyansın.", "", 3)], MEYDAN,
     "1950-51'de Bulgaristan'dan yüz elli bini aşkın Türk göç etti; çoğu Trakya, Bursa ve Eskişehir çevresine yerleştirildi.")
_tek("t45_n_kibris_yatistir", 5902, "Kitap Sandığı",
     "Lefkoşa'ya giden sandıktan ders kitapları çıktı. Bir de kimsenin koymadığını söylediği bir şey: geçen yılın Ankara gazeteleri, kitapların arasına dolgu diye sıkıştırılmış. Öğretmenler kitapları dağıttı. Gazeteleri de dağıttılar. Şimdi adadan mektup geliyor: o gazetelerde yazan miting ne zaman?",
     [("Cevap: miting yok, öğretmen var.", "", 6), ("Sandıklar bundan sonra talaşla dolsun.", "", 5)], YAZI,
     "Ocak 1950'de Kıbrıs'ta kilisenin düzenlediği oylamada Rumların yüzde doksan altısı Yunanistan'a bağlanmayı istedi.")
_tek("t45_n_ege_kapisi", 5904, "Hemşire",
     "Yaralılardan ikisi iyileşti, biri öldü. Hemşire kaldı. Kasabanın tek ebesi olmuş; dili yok, eli var. İlk doğurttuğu çocuğa annesi onun adını koydu. Kaymakam nüfus kâğıdını imzalarken durdu: ad Yunanca. Jandarma kadının dosyasını soruyor. Dosya yok; kayıkla gelenin dosyası olmaz.",
     [("Ad yazılsın. Ebe de kalsın.", "", 6), ("Dosya açılsın, sınıra bildirilsin.", bati(1), 4)], MEYDAN,
     "Yunan iç savaşı 1949'da bitti; yenilen taraftan on binlerce kişi, çocuklar da içinde, sınırları aşıp başka ülkelere dağıldı.")
_tek("t45_i_tektip", 5906, "Koalisyon",
     "Yüzbaşının dilekçesi reddedildi. “Koalisyon” hurdaya ayrıldı, Kırıkkale'ye yola çıktı. Kendi gücüyle gitti; yolda bozulan iki yeni kamyonu da çekti. Fabrikada ustalar onu sökmeye kıyamadı, avluya park etti. Şimdi avluda vinç yerine kullanılıyor. Demirbaş defterinde adı yok, yakıt fişinde var.",
     [("Deftere yazılsın: çekici.", "", 7), ("Karar karardır. Sökülsün.", "", 3)], SANAYI,
     "1948'den sonra Amerikan yardımıyla ordunun araçları yenilendi; ondan önce elde savaş yıllarında toplanmış çok sayıda marka vardı.")
_tek("t45_c_markopasa_iade", 5908, "Burun",
     "Gazete çıktı. Kapakta yine sen varsın; burun bu kez daha büyük, altında teşekkür yazıyor. Bayiler öğlene kadar sattı. Bir bakan kapağı masana koydu, bir şey demeden bekledi. Özel kalemde genç bir memur aynı sayıyı çekmecesine saklamış. Çekmece tam kapanmıyor.",
     [("Bir abonelik yazdırın. Resmî.", kurum(1), 6), ("Çekmeceyi görmedin.", "", 5)], YAZI,
     "“Markopaşa” Kasım 1946'da çıktı; Sabahattin Ali, Aziz Nesin ve Rıfat Ilgaz yazıyordu. Kapatıldıkça ad değiştirdi, yazarları hapse girdi.")
_tek("t45_c_fetih", 5910, "Sur Ustası",
     "Surların onarımı için usta arandı. Taşı eski usulle yontmayı bilen tek kişi Samatyalı bir Rum ustaydı; babası da dedesi de sur tamircisiymiş. İşi aldı. Komisyonda biri itiraz etti: fethin yıldönümünde suru Rum usta mı onaracak? Usta duymuş. “Sur benim de,” demiş, “içinde oturuyorum.”",
     [("Usta işine baksın.", itibar(1), 7), ("Yanına bir de çırak verin, öğrensin.", "", 5)], MEYDAN,
     "fethin beş yüzüncü yılı 29 Mayıs 1953'te İstanbul'da kutlandı; Yunanistan'la dostluk yıllarıydı, hükümet töreni büyütmedi.")
