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
