"""Memleket işleri: 1949 sonundan 1962'ye, ülkenin o günkü hâlinden doğan ve yeniden gelebilen küçük kararlar.

Küçük olaylar bir kez gelip bitiyordu, çoğu 1945-49'a yazılmıştı; 1950'lerde havuz kuruyordu. Burada her konu bir çizgidir:
1. ilk karşılaşma (oyuncu bir yol seçer), 2. iki yıl kadar sonra o seçimin getirdiği durum (seçime göre iki ayrı olay),
3. ondan sonra konu, ülkenin göstergesine bakarak iyi ya da kötü hâliyle iki yılda bir yeniden açılır ve tükenmez.
Metinler devlete gelen kâğıt gibidir: ne oldu, ne isteniyor, neye karar verilecek. Kişi ve yerler kurgudur. Kimlik 6400-6499.
"""
from dsl import *
from icerik.olaylar import O, P
from icerik.surec import S_M, kr
from icerik.temel import _nb, _b, ARA
from icerik.tanidik import KUR
from icerik.sehir import sehir
from icerik.dert import dogu

YAZI, MECLIS, MEYDAN, SANAYI = "GFX_report_event_generic_read_write", P + "opposition_party", P + "political_rally", P + "industry"
CUNTASIZ = _nb("t45_cunta")
BEKLE2, BEKLE3 = 560, 700   # ikinci karşılaşmaya ve sonraki her dönüşe kadar en az gün
KONU, EK = [], {}   # EK: konunun iyi ve kötü hâlinin ikinci metni; dönüşlerde sırayla gelir, aynı yazı üst üste okunmaz


def konu(k, no, bas, iyi, resim, olgu, ilk, a, b, guzel, kotu):
    """ilk/a/b/guzel/kotu: (başlık, metin, seçenekler). ilk'in birinci seçeneği a yolunu, ötekiler b yolunu açar."""
    KONU.append(k)
    v, ara = f"t45_mm_{k}", f"t45_ma_{k}"
    sec = [(s[0], s[1] + (bayrak(f"t45_my_{k}") if i == 0 else ""), *s[2:]) for i, s in enumerate(ilk[2])]
    O(f"t45.{no}", ilk[0], ilk[1] + KUR, sec, resim, {"n": "Gerçek olan: " + olgu})
    geri = "Bu iş, konu önüne ilk geldiğinde verdiğin karardan doğdu."
    O(f"t45.{no + 1}", a[0], a[1] + KUR, a[2], resim, {"n": geri})
    O(f"t45.{no + 2}", b[0], b[1] + KUR, b[2], resim, {"n": geri})
    O(f"t45.{no + 3}", guzel[0], guzel[1] + KUR, guzel[2], resim, {"n": "Konu bu hâliyle geldi, çünkü ilgili gösterge iyi durumda. Bozulursa başka türlü döner."})
    O(f"t45.{no + 4}", kotu[0], kotu[1] + KUR, kotu[2], resim, {"n": "Konu bu hâliyle geldi, çünkü ilgili gösterge zayıf. Düzelirse başka türlü döner."})
    en = 6500 + 2 * (len(KONU) - 1)
    for i, e in enumerate(EK[k]):
        O(f"t45.{en + i}", e[0], e[1] + KUR, e[2], resim, {"n": "Konu bu hâliyle geldi, çünkü ilgili gösterge " + ("iyi durumda." if i == 0 else "zayıf.")})
    def cagir(n, gun): return f"set_country_flag = {{ flag = {ara} days = {gun} value = 1 }}\ncountry_event = {{ id = t45.{n} days = 2 random_days = 10 }}\n"
    def ikili(ko, x, y): return f"if = {{\n\tlimit = {{\n{gir(ko, 2)}\n\t}}\n{gir(x)}\n\telse = {{\n{gir(y, 2)}\n\t}}\n}}\n"
    def sira(i):
        b = f"{v}_{'ik'[i]}"
        return ikili(_b(b), f"clr_country_flag = {b}\n" + cagir(en + i, BEKLE3), bayrak(b) + cagir(no + 3 + i, BEKLE3))
    govde = ikili(_nb(v + "1"), bayrak(v + "1") + cagir(no, BEKLE2),
                  ikili(_nb(v + "2"), bayrak(v + "2") + ikili(_b(f"t45_my_{k}"), cagir(no + 1, BEKLE3), cagir(no + 2, BEKLE3)),
                        ikili(iyi, sira(0), sira(1))))
    S_M.append(f"if = {{\n\tlimit = {{\n\t\tdate > {bas}\n{gir(CUNTASIZ + _nb('t45_ara') + _nb(ara), 2)}\n\t}}\n\trandom = {{\n\t\tchance = 22\n{gir(ARA + govde, 2)}\n\t}}\n}}")


EK["traktor"] = (
 ("Kiralık Biçerdöver", "Ziraat odasının önerisi bir sayfa: her köy kendi makinesini almasın, ilçede on biçerdöver dursun, sırayla kiralansın. Hesap tutuyor. Tek sorun sıra, çünkü buğday bütün köylerde aynı hafta olgunlaşıyor.\\n\\nMakine parkı kurulacak mı?",
  [("Kurulsun. Sırayı kura belirlesin.", gecim(-4) + borc(2) + kurum(1), 7), ("Kredi verelim, isteyen kendi alsın.", kr("ziraat", -3) + gecim(-2), 5)]),
 ("Haczedilen Traktör", "Banka müdürünün cetvelinde altmış iki borçlu var. Kırkı ödeyemiyor, yirmi ikisi ödemiyor. Haciz başlarsa traktörler ekimden önce bankanın avlusuna çekilecek, orada da kimseye yaramayacak.\\n\\nBankaya hangi yazı gidecek?",
  [("Ödeyemeyene bir hasat süre, ödemeyene haciz.", kurum(2) + gecim(-2) + pp(-15), 7), ("Hepsi ertelensin.", kr("ziraat", -6) + gecim(-3), 5), ("Sözleşme neyse o.", kr("ziraat", 4) + gecim(4), 3)]))
EK["yol"] = (
 ("Otobüs Yazıhanesi", "Yeni yolun üstündeki kasabada altı otobüs şirketi açıldı, hepsi aynı saatte kalkıyor. Yolcu kazanmak için yarışıyorlar, geçen ay biri şarampole indi. Trafik müdürlüğü kalkış saatlerini ve hızı kendi belirlemek istiyor.\\n\\nİzin verilecek mi?",
  [("Saat ve hız tarifeye bağlansın.", kurum(3) + pp(-10), 7), ("Yalnız hız denetlensin.", kurum(1) + gecim(-1), 6)]),
 ("Köprünün Ayağı", "Sel, üç yıllık köprünün ayağını götürdü. Bir kilometre aşağıdaki eski taş köprü yerinde duruyor. Fen heyeti yeni ayağın kazıklarını saymış: projede yirmi dört, yerinde on altı.\\n\\nEksik sekiz kazık için ne yapılacak?",
  [("Müteahhit kendi parasıyla yapsın, dosya savcıya.", kurum(4) + pp(-30), 6), ("Önce köprü. Parası bizden.", borc(3) + gecim(-2), 6), ("Yük taş köprüden geçsin.", gecim(2) + borc(-1), 4)]))
EK["okul"] = (
 ("Kitap Sandığı", "Köy öğretmenleri il merkezinde toplandı ve beş istek yazdı. İlk dördü soba, harita, tebeşir ve lojman. Beşincisi, köyden köye dolaşan bir kitap sandığı. Maarif müdürü beşinciyi en ucuz olduğu için başa almış.\\n\\nSandık dolaşsın mı?",
  [("Dolaşsın, kitabı öğretmenler seçsin.", kurum(2) + itibar(2) + borc(1), 7), ("Önce soba.", ist(0.01) + borc(1), 6)]),
 ("Tarla Zamanı", "Devam cetveli ekimde yüzde kırk. Çocuklar pamukta, tütünde, sürüde. Kanun gelmeyen çocuğun babasına ceza yazıyor. Ceza, çocuğun bir haftalık yevmiyesinden az, yani babalar ödeyip geçiyor.\\n\\nDevam nasıl sağlanacak?",
  [("Ders yılı hasada göre başlasın.", kurum(2) + gecim(-1), 7), ("Ceza artsın.", kurum(1) + gecim(2) + ist(-0.02), 3), ("Gelen çocuğa öğle yemeği.", borc(3) + gecim(-3) + kurum(1), 6)]))
EK["saglik"] = (
 ("Köy Ebesinin Atı", "Ebe okulundan çıkan otuz genç kadın köylere dağıldı, doğumda ölen bebek sayısı düşüyor. Her ebenin altı köyü var, yürüyerek gidiyorlar. Müdürlük birer at istiyor, Maliye atın yemini hangi kalemden ödeyeceğini soruyor.\\n\\nNe cevap verilecek?",
  [("At da yem de sağlıktan.", kr("hifzi", 4) + borc(1), 7), ("Köyler sırayla binek versin.", kr("hifzi", 1) + pp(5), 5)]),
 ("Kuyudaki Hastalık", "Bir kasabada üç haftada doksan tifo. Kaynağı bulundu: çarşıdaki kuyu. Belediye kuyuyu kapatmak istemiyor, çünkü başka su yok. Hekim kuyunun başına kendi eliyle bir yazı asmış, belediye indirmiş.\\n\\nKim haklı sayılacak?",
  [("Hekim. Kuyu kapansın, su tankerle gelsin.", kr("hifzi", 5) + borc(3), 7), ("Kuyu ilaçlansın, açık kalsın.", kr("hifzi", 2) + ist(-0.01), 5)]))
EK["silo"] = (
 ("Tohumluk Ayrılsın mı?", "Islah istasyonu iki yıldır denediği buğdayı yeterince çoğalttı. Ofis bunu tohum diye dağıtabilir ya da un diye satabilir. Tohum olursa kazancı gelecek yıl köylünün, un olursa bu yıl bütçenin.\\n\\nHangisi?",
  [("Tohum olsun.", gecim(-4) + borc(1) + kr("tmo", 2), 7), ("Yarı yarıya.", gecim(-2), 6), ("Un olsun.", borc(-3) + gecim(1), 3)]),
 ("Kantarın Ayarı", "Dört ayrı alım yerinden aynı şikâyet: kantar köylünün buğdayını eksik tartıyor. Ofis müdürü kantarların eski olduğunu söylüyor. Müfettiş ise bir şey fark etmiş: eski kantarların hepsi aynı yöne şaşıyor.\\n\\nMüfettişe ne denecek?",
  [("Dosyayı derinleştir, farkı köylüye öde.", kr("tmo", 5) + kurum(2) + borc(2) + pp(-20), 7), ("Kantarları değiştir, yeter.", kr("tmo", 2) + borc(1), 6), ("Hasat zamanı karışıklık çıkarma.", kr("tmo", -4) + gecim(3), 3)]))
EK["doviz"] = (
 ("Fındığın Yeni Alıcısı", "Dışarıdan bir çikolata fabrikası beş yıllık fındık anlaşması öneriyor. Fiyat bugünkünden düşük, ama sabit. İhracatçılar piyasanın yükseleceğine inanıyor. Karadeniz'deki üretici ise geçen yılın çöküşünü unutmadı.\\n\\nAnlaşma imzalanacak mı?",
  [("İmzalansın.", borc(-4) + bati(1), 7), ("Ürünün yarısı için imzalansın.", borc(-2) + gecim(-1), 6), ("Piyasa beklensin.", gecim(-2) + borc(1), 4)]),
 ("Bavuldaki Saatler", "Gümrük, bir yolcunun bavulunda iki yüz on kol saati buldu. Yolcu hepsinin hediye olduğunu söylüyor. Aynı saatler Mahmutpaşa'da resmî fiyatın dört katına satılıyor. Gümrük müdürü kaçağın değil, aradaki farkın büyüdüğünü yazmış.\\n\\nFark mı kapatılacak, kapı mı?",
  [("Kuru gerçeğe yaklaştır.", borc(-5) + gecim(4) + kr("merkez", 3), 4), ("Gümrüğe memur ve yetki.", kurum(1) + borc(-1), 7), ("Küçük eşyayı serbest bırak, vergisini al.", borc(2) + gecim(-3), 6)]))
EK["tapu"] = (
 ("Kooperatif Evleri", "Belediye gecekondunun önüne geçmek için yeni bir yol deniyor: arsa belediyeden, kredi bankadan, işçilik oturacak olandan. İlk yüz ev bitti. Sırada iki bin aile var, arsa dört yüze yetiyor.\\n\\nKim önce girecek?",
  [("Kura.", sehir(-4) + kurum(2) + borc(2), 7), ("En kalabalık aile.", sehir(-4) + gecim(-2) + borc(2), 6), ("Yeni arsa açılana kadar dursun.", sehir(2) + borc(-1), 3)]),
 ("Aynı Arsanın Üç Sahibi", "Tapu dairesine aynı gün üç kişi geldi, üçünün de elinde aynı arsanın senedi var. Satan kişi aynı, arsa ise Hazine'nin. Üç aile de evini yapmış, hem de duvar duvara.\\n\\nNe yapılacak?",
  [("Evler kalsın, arsa satıcıdan tahsil edilsin.", sehir(-3) + kurum(2) + pp(-20), 7), ("Hazine arsası boşaltılsın.", kurum(1) + sehir(2) + ist(-0.02), 3), ("Arsa üç aileye taksitle satılsın.", sehir(-3) + borc(-1) + kurum(-1), 6)]))
EK["fabrika"] = (
 ("Çırağın Yaşı", "İş müfettişi yedi atölyede yaşını büyük söyleyen çocuklar buldu. Ustalar meslek öğrettiklerini söylüyor, çoğu doğru da söylüyor. Müfettiş kapatmak yerine çocukları haftada iki gün çırak okuluna yollamayı öneriyor.\\n\\nÖneri uygulanacak mı?",
  [("Uygulansın, yevmiyesi kesilmesin.", kurum(3) + gecim(-1) + borc(1), 7), ("Yaşı tutmayan çalışamaz.", kurum(2) + gecim(2), 5)]),
 ("Kapıya Asılan Liste", "Fabrikanın kapısına seksen kişilik işten çıkarma listesi asıldı. Gerekçe hammadde yokluğu. Listedekilerin otuzu sendikanın geçen ayki toplantısına gelenler. Müdür bunun rastlantı olduğunu yazıyor.\\n\\nListe geçerli sayılacak mı?",
  [("Otuz kişi geri alınsın, gerisine tazminat.", kurum(3) + ist(0.01) + borc(1), 7), ("Kimse çıkarılmasın, hafta kısalsın.", gecim(-2) + borc(2), 6), ("Fabrikanın işine karışma.", kurum(-2) + gecim(3) + ist(-0.02), 3)]))
EK["baraj"] = (
 ("Göldeki Balık", "Baraj gölünde balık çoğaldı. Kıyı köyleri tutmak istiyor, Su İşleri yasaklıyor, bir tüccar da gölün tamamını kiralamaya talip. Kıyıdakilerin yarısı, toprağı suyun altında kalanlar.\\n\\nGöl kime açılacak?",
  [("Kıyı köylerinin kooperatifine.", gecim(-3) + kurum(1), 7), ("Tüccara, kirası bütçeye.", borc(-2) + gecim(2), 4)]),
 ("Karanlıkta Kalan Ova", "Santral çalışıyor, direkler ovanın üstünden geçip şehre gidiyor. Direğin gölgesindeki köylerde gaz lambası yanıyor. On altı muhtar aynı dilekçeyi imzaladı. Etüt dairesi trafo için sıranın dört yıl sonra geleceğini bildirdi.\\n\\nSıra öne alınacak mı?",
  [("Direğin geçtiği köy önce alsın.", gecim(-4) + borc(3), 7), ("Köy direğini diker, trafosu bizden.", gecim(-3) + borc(1) + kurum(1), 6), ("Sıra sıradır.", kurum(1) + gecim(2), 3)]))
EK["basin"] = (
 ("Cevap Hakkı", "Bir gazete bir genel müdürün evini yazdı, rakamın biri yanlış çıktı. Müdür üç sayfalık cevap yolladı ve aynı yerde basılmasını istiyor. Gazete bir sütun veriyor. İki taraf da kanunu kendi lehine okuyor.\\n\\nÖlçü ne olacak?",
  [("Yanlış ne kadarsa düzeltme o kadar.", kurum(3) + rejim(0.02), 7), ("Cevap olduğu gibi basılsın.", rejim(-0.02) + pp(10), 4)]),
 ("Kâğıt Tahsisi", "Gazete kâğıdı azaldı, dağıtım bir komisyonun elinde. Üç gazete bu ay yarım sayfa çıktı. Üçü de hükümeti eleştirenlerden. Komisyon başkanı dağıtımın tiraja göre yapıldığını söylüyor, tiraj defterini ise göstermiyor.\\n\\nDefter istenecek mi?",
  [("İstensin ve yayımlansın.", kurum(3) + rejim(0.03) + pp(-25), 6), ("Herkesin payı eşit kesilsin.", rejim(0.01) + kurum(1), 6), ("Komisyon bilir.", rejim(-0.03) + kurum(-2) + pp(15), 4)]))
EK["dogu"] = (
 ("Yatılı Okulun İlk Sınıfı", "Bölge yatılı okulunun ilk öğrencileri mezun oluyor. Kırk bir çocuktan dokuzu öğretmen okuluna girmiş. Müdür iki şey istiyor: kız öğrenciler için bir pansiyon ve çocukların yazın köylerine gidebilmesi için yol parası.\\n\\nHangisi önce?",
  [("Kız pansiyonu.", dogu(-4) + borc(2) + kurum(2), 6), ("Yol parası.", dogu(-3) + borc(1), 6), ("İkisi de bu yıl.", dogu(-6) + borc(4), 5)]),
 ("Kıtlık Telgrafı", "Kar mayısta kalktı, hayvanın yarısı ölmüş. Kaymakamın telgrafı on iki kelime: yem bitti, un bitiyor, yol kapalı, iki köyden haber yok. Aynı telgraf beş gün önce valiliğe de gitmiş, orada dosyaya konmuş.\\n\\nİlk emir ne olacak?",
  [("Asker yolu açsın, un bugün çıksın.", dogu(-6) + borc(2) + kr("tmo", -2) + subay(-1), 8), ("Damızlık hayvan da dağıtılsın.", dogu(-7) + borc(4), 5), ("Önce heyet görsün.", dogu(5) + kurum(-1), 2)]))
EK["sahne"] = (
 ("Plaktaki Şarkıcı", "Radyo arşivindeki türküler plağa alınacak. Türküleri söyleyen köylülerin adı kayıt defterinde var, kapakta yok. Radyo idaresi yer olmadığını söylüyor. Memurlardan biri adları küçük harfle yazınca sığdığını göstermiş.\\n\\nAdlar basılacak mı?",
  [("Basılsın, küçük bir pay da gönderilsin.", itibar(3) + kurum(1) + borc(1), 7), ("Yalnız yöresi yazılsın.", itibar(1), 5)]),
 ("Alınmayan Davet", "Dışarıdaki bir kitap fuarında Türkiye'nin masası bu yıl da boş kaldı. Davet yazısı gelmiş, üç bakanlık arasında dolaşmış, fuar bittikten sonra cevaplanmış. Cevapta katılmaktan memnun olacağımız yazıyor.\\n\\nBu iş kime verilecek?",
  [("Tek bir büroya, kendi ödeneğiyle.", itibar(4) + borc(1) + kurum(1), 7), ("Yayıncılar birliğine.", itibar(3) + pp(-10), 6), ("Gelecek yıl erken cevap verilsin.", itibar(-1), 3)]))
EK["memur"] = (
 ("Emekli Sandığının Parası", "Emekli Sandığı'nda bu yıl iyi para birikti. Üç talip var: Maliye borç almak, sandık otel ve iş hanı yapmak, memurlar ise ev kredisi almak istiyor. Üçü de paranın geri geleceğine söz veriyor.\\n\\nPara kime?",
  [("Memura ev kredisi.", sehir(-3) + gecim(-2), 7), ("İş hanına, kirası sandığa kalsın.", borc(-1) + kurum(1), 5), ("Maliye'ye.", borc(-4) + kurum(-2), 4)]),
 ("Dosyanın Altındaki Zarf", "İlçe tapusunda bir iş üç ay sürüyor, zarfla üç gün. Şikâyet eden köylü zarfı verdiğini de yazmış, yani kendini de ihbar etmiş. Memurun maaşı kirasına yetmiyor, bu da dosyada.\\n\\nKime ne yapılacak?",
  [("Memur gitsin, köylüye ceza yok. Maaşlar incelensin.", kurum(3) + borc(2) + pp(-15), 7), ("İkisi de mahkemeye.", kurum(1) + gecim(1), 4), ("Memurun yeri değişsin.", kurum(-3), 4)]))
EK["orman"] = (
 ("Keçinin Yerine", "Orman idaresi ile köy ilk kez aynı masada: köy keçiyi bırakacak, karşılığında arı kovanı ve meyve fidanı alacak. Yaşlılar razı değil. Keçi her yıl süt verir, fidan dört yıl bekletir.\\n\\nBu dört yılı kim karşılayacak?",
  [("Devlet. Köye dört yıl yardım.", kurum(3) + borc(3) + gecim(-2), 6), ("Keçinin yarısı kalsın.", kurum(1) + gecim(-1), 7)]),
 ("Kereste Kamyonları", "Gece geçen kereste kamyonlarının plakası hep çamurlu. Muhafız birini durdurdu, şoför ilçenin tanınmış bir adamının kartını gösterdi. Ertesi gün muhafızın tayini istendi. Tayin yazısı şimdi imzada.\\n\\nİmzalanacak mı?",
  [("Hayır. Kartın sahibi ifadeye.", kurum(4) + pp(-35), 6), ("Muhafız kalsın, iş büyümesin.", kurum(1) + pp(-5), 6), ("İmzala.", kurum(-4) + pp(25), 3)]))
EK["otobus"] = (
 ("Troleybüs Teklifi", "Belediyeye iki teklif geldi. Troleybüs elektrikle yürüyor, hattı pahalı, sonrası ucuz. Dizel otobüs hemen yola çıkıyor, mazotu dövizle. Fen heyeti troleybüsü, seçim bekleyen encümen otobüsü tutuyor.\\n\\nHangisi alınacak?",
  [("Troleybüs.", sehir(-5) + borc(4), 6), ("Otobüs.", sehir(-4) + borc(2), 6)]),
 ("Karda Kalan Şehir", "İki gün kar yağdı, şehir durdu. Ekmek arabaları yokuşu çıkamadı, hastalar kızakla taşındı. Belediyenin kar aracı bir tane, sürücüsü izinde. Başkan kusuru kara buluyor.\\n\\nGelecek kışa ne hazırlanacak?",
  [("Araç, tuz ve nöbet cetveli.", sehir(-5) + borc(2) + kurum(1), 7), ("Askerî birlikle anlaşma.", sehir(-3) + subay(1), 6), ("Her kış böyle yağmaz.", sehir(3), 2)]))


konu("traktor", 6400, "1949.9.1", var_alt("t45_borc", 45), SANAYI,
 "1948'de Türkiye'de iki bine yakın traktör vardı, 1950'lerin ortasında kırk bini geçti. Döviz daralınca yedek parça bulunamadı, pek çok makine tarlada kaldı.",
 ("Kırk Traktöre Bir Tamirci", "Ziraat müdürlüğünün yazısı: ilçeye bir yılda kırk traktör girdi, ilçede bir tamirci var. O da eskiden nalbanttı. Makineler değişik markadan, parçaları birbirine uymuyor. Müdür iki yol öneriyor. Ya ilçeye tamir kursu açılacak ve tek marka alınacak, ya da köylü istediği makineyi almaya devam edecek.\\n\\nMakineyi mi çoğaltacaksın, tamircisini mi?",
  [("Kurs açılsın, tek marka alınsın.", borc(2) + kurum(2) + pp(-20), 6), ("Köylü istediğini alsın. Hasat beklemez.", gecim(-2) + borc(3), 8)]),
 ("Kursun İlk Mezunları", "İki yıl önce açtırdığın tamir kursundan yüz yirmi kişi çıktı. Şimdi başka bir dertleri var: çoğu köyüne dönmedi, şehirde garaj açtı. Kaymakam köye dönene alet takımı verilmesini istiyor. Maliye, şehirdeki garajın da vergi verdiğini hatırlatıyor.\\n\\nUstalar nerede kalsın?",
  [("Köye dönene alet takımı ve kredi.", borc(2) + gecim(-3) + kr("ziraat", 3), 7), ("Nerede iş varsa orada kalsınlar.", sehir(2) + borc(-2), 6)]),
 ("Tarlada Duran Makineler", "İki yıl önce her markaya kapı açmıştın. Sayım yapıldı: her üç traktörden biri parça bekliyor. Köylü bir makineyi söküp ötekini yürütüyor. Bankanın alacağı ise sökülen makineye de işliyor.\\n\\nParça mı gelecek, borç mu ertelenecek?",
  [("Parçaya döviz ayır.", borc(4) + gecim(-3), 6), ("Bankaya söyle, çalışmayan makinenin borcu beklesin.", kr("ziraat", -4) + gecim(-2), 6), ("Sözleşme sözleşmedir.", gecim(3) + kr("ziraat", 2), 3)]),
 ("Yerli Parça Teklifi", "Bir döküm atölyesi traktör parçası yaptığını bildirdi, numunesini de yolladı. Ziraat Vekâleti denedi: parça dayanıyor, ama ithal olandan pahalı. Atölye üç yıllık alım sözü istiyor.\\n\\nBu söz verilecek mi?",
  [("Üç yıl alım sözü ver.", borc(-3) + pp(-25) + gecim(1), 7), ("Ucuz olan alınsın.", borc(2) + gecim(-1), 5)]),
 ("Harman Öncesi Parça Listesi", "Harmana altı hafta var. Ziraat müdürlükleri tek liste yolladı: lastik, kayış, piston. Liste geçen yılkinin aynı, çünkü geçen yılki gelmedi. Merkez Bankası bu ay yalnız bir kaleme döviz ayırabiliyor.\\n\\nDöviz harmana mı gidecek, sıradaki işe mi?",
  [("Harmana. Ötekiler beklesin.", borc(3) + gecim(-3), 7), ("Sıra bozulmasın.", gecim(3) + kurum(1), 4), ("Öküzle dövülsün, mazottan da tasarruf olur.", gecim(4) + borc(-2) + ist(-0.01), 2)]))

konu("yol", 6405, "1950.8.1", var_ust("t45_kurum", 45), YAZI,
 "Karayolları Genel Müdürlüğü 1950'de kuruldu. On yılda asfalt ve sağlam yol ağı hızla büyüdü, yük ve yolcu demiryolundan karayoluna kaydı.",
 ("Yol Hangi İlçeden Geçsin?", "İki ilçe arasında kırk kilometrelik bir yol yapılacak. Mühendisin çizdiği hat düz ve ucuz, ama yedi köyü dışarıda bırakıyor. Milletvekilinin istediği hat köylere uğruyor, on dört kilometre uzuyor. İki dosya aynı gün geldi, ikisinde de “acele” yazıyor.\\n\\nHangi hat onaylanacak?",
  [("Mühendisin hattı.", kurum(3) + borc(1) + pp(-20), 6), ("Köylere uğrayan hat.", borc(3) + gecim(-3) + pp(15), 7)]),
 ("Dışarıda Kalan Yedi Köy", "Onayladığın düz yol bitti, kamyonlar çalışıyor. Hattın dışında kalan yedi köy ortak dilekçe verdi: pazara inmek için hâlâ yarım gün yürüyorlar. Köylü emeğini vermeye hazır, devletten taş ve silindir istiyor.\\n\\nKöy yolları nasıl yapılacak?",
  [("Taş ve silindir devletten, emek köyden.", gecim(-3) + borc(2) + kurum(1), 7), ("Programa yazılsın, sırası gelsin.", kurum(1) + gecim(1), 5)]),
 ("Uzayan Yolun Çukurları", "Köylere uğrattığın yol ilk kışı zor çıkardı. Bütçe uzunluğa gitmiş, temele az kalmış. Karayolları bölge müdürü onarımın yeni yapım kadar tutacağını yazıyor.\\n\\nYol yeniden mi yapılacak, yamanacak mı?",
  [("Temelinden yapılsın.", borc(4) + kurum(2), 6), ("Yamansın, bahara bakılır.", borc(1) + gecim(2), 6)]),
 ("Tren mi, Kamyon mu?", "Yolun geçtiği illerde nakliyeciler çoğaldı. Demiryolu idaresi yük kaybediyor ve tarifesini düşürmek için ödenek istiyor. Nakliyeciler ise demiryolunun zaten devletten beslendiğini söylüyor.\\n\\nDevletin ağırlığı hangi tarafta olacak?",
  [("Demiryoluna ödenek.", kr("demir", 6) + borc(2), 6), ("Yük serbestçe seçsin.", kr("demir", -4) + gecim(-3), 6), ("Ağır yük raya, gerisi yola.", kr("demir", 2) + kurum(2) + pp(-30), 5)]),
 ("Aynı Yol İçin Üçüncü İhale", "Aynı yirmi kilometre üç yılda üçüncü kez ihaleye çıkıyor. Birinci müteahhit işi bırakmış, ikincisi parayı almış. Üçüncü teklif en ucuzu, sahibi de ikinci müteahhidin damadı.\\n\\nİhale ne olacak?",
  [("İptal. Yolu Karayolları kendi yapsın.", kurum(3) + borc(2) + pp(-20), 6), ("En ucuz teklif kazanır.", kurum(-3) + borc(1), 5), ("Eski dosyalar savcıya.", kurum(4) + pp(-45), 4)]))

konu("okul", 6410, "1949.6.15", var_ust("t45_kurum", 50), YAZI,
 "1950'de nüfusun üçte ikisi okuma yazma bilmiyordu. Köy okulu ve öğretmen açığı on yıl boyunca kapanmadı.",
 ("Bir Bina, Öğretmen Yok", "Maarif müdürünün cetveli: ilde bu yıl otuz bir köy okulu bitti, öğretmeni olan on dokuz. On iki bina boş duruyor, birine şimdiden saman konmuş. Müdür askerliğini yapmış lise mezunlarına kısa kurs verip göndermek istiyor. Öğretmen dernekleri buna karşı.\\n\\nBoş okullar nasıl açılacak?",
  [("Kısa kurs yeter, sınıflar açılsın.", gecim(-1) + kurum(-1) + ist(0.01), 7), ("Öğretmensiz okul açılmaz. Yeni okul binası yapılmasın.", kurum(3) + pp(-15), 5)]),
 ("Kursluların Beşinci Dönemi", "Kısa kursla gönderdiğin öğretmenler iki yıldır köylerde. Müfettiş raporu ikiye ayrılıyor: yarısı iyi, yarısı imza günü görünüyor. Hepsi asıl kadro istiyor.\\n\\nKadro nasıl verilecek?",
  [("Sınavla. Geçen kalır.", kurum(3) + pp(-20), 7), ("Hepsine kadro.", kurum(-2) + borc(2) + ist(0.02), 5), ("Süreleri bitince ayrılsınlar.", borc(-1) + kurum(1) + ist(-0.01), 3)]),
 ("Bekleyen Çocuklar", "Öğretmen yetişsin diye yeni bina yapımını durdurmuştun. Öğretmen okulları dolu, ama ilk sınıfların çıkmasına daha var. Otuz köyün çocukları ikinci yılı da okulsuz geçirecek. Bir köy kendi parasıyla bir emekli çavuş tutmuş, ders veriyor.\\n\\nBakanlık bu düzene izin verecek mi?",
  [("İzin ver, müfettiş ayda bir baksın.", kurum(1) + gecim(-1) + ist(0.01), 7), ("Ruhsatsız okul kapanır.", kurum(1) + ist(-0.02), 4), ("Çevredeki öğretmenler haftada iki gün gitsin.", pp(-25) + kurum(2), 5)]),
 ("Ortaokul İsteyen Kasabalar", "İlkokulu bitiren çocuk sayısı beş yılda ikiye katlandı. Şimdi on bir kasaba ortaokul istiyor, hepsi arsasını da bulmuş. Bakanlığın eli altı okula yetiyor.\\n\\nNeye göre seçilecek?",
  [("Çocuk sayısına göre.", kurum(3) + borc(2), 7), ("Uzaklığa göre: en uzaktan başla.", dogu(-3) + borc(2), 6), ("On birine de, öğretmen sonra bulunur.", kurum(-3) + borc(4) + ist(0.02), 3)]),
 ("Aynı Sınıfta Yetmiş Çocuk", "İl genel meclisinin yazısı: merkezdeki ilkokulda sınıflar yetmiş kişiyi buldu. Öğretmenlerin dörtte biri tayin istedi. Veliler çift öğretim önerdi, yani aynı sıraya sabah bir çocuk, öğleden sonra başka bir çocuk oturacak.\\n\\nNe yapılacak?",
  [("Çift öğretim başlasın.", kurum(1) + gecim(-1), 7), ("Ek bina için ödenek.", borc(4) + kurum(3), 5), ("Tayinler durdurulsun.", kurum(-2) + pp(10), 4)]))

konu("saglik", 6415, "1950.5.1", var_ust("t45_kr_hifzi", 50), YAZI,
 "Verem 1940'ların sonunda şehirlerde başlıca ölüm sebeplerindendi. Yeni ilaçlar, aşı ve dispanserlerle 1950'lerde ölümler hızla düştü.",
 ("Dispansere Sığmayan Sıra", "İl sağlık müdürü iki rakam yazmış: dispanserin günlük sırası yüz kırk, röntgen makinesinin günde çekebildiği film altmış. Bir seçim istiyor. Ya ikinci makine alınacak, ya da aynı parayla köyleri dolaşan bir aşı ekibi kurulacak.\\n\\nPara hastaya mı gidecek, hastalanmamış olana mı?",
  [("Aşı ekibi kurulsun.", kr("hifzi", 5) + borc(1), 6), ("İkinci röntgen alınsın.", borc(2) + ist(0.02) + kr("hifzi", 1), 6)]),
 ("Aşı Ekibinin Haritası", "Kurdurduğun aşı ekibi ilin yarısını bitirdi, hasta sayısı düşmeye başladı. Komşu iki il ekibi ödünç istiyor. Sağlık müdürü ise vermek istemiyor: işin yarısı duruyor, doktoru da tek.\\n\\nEkip nereye gidecek?",
  [("Önce kendi ilini bitirsin.", kr("hifzi", 4), 6), ("Her bölgeye bir ekip kur.", kr("hifzi", 7) + borc(3) + pp(-20), 6)]),
 ("Yatak Sırası", "İkinci röntgen daha çok hasta buldu. Şimdi filmi çekilen her üç kişiden biri yatak bekliyor. Sanatoryumun sırası sekiz ay. Derneklerin eli bir pavyona yetiyor, arsa istiyorlar.\\n\\nYatak nasıl artacak?",
  [("Arsa devletten, pavyon dernekten.", ist(0.02) + kr("hifzi", 3) + pp(-15), 7), ("Evde bakım: ilaç dağıtılsın, yatak ağır hastaya kalsın.", kr("hifzi", 4) + borc(2), 6)]),
 ("Doktorun İkinci İşi", "Kasaba hastaneleri çalışıyor, hasta sayısı düşüyor. Doktorların çoğu öğleden sonra kendi muayenehanesini açıyor. Sağlık Bakanlığı tam gün çalışana ek ödenek öneriyor, hekimler odası bunu baskı sayıyor.\\n\\nDüzen değişecek mi?",
  [("Tam güne ek ödenek, isteyene.", kr("hifzi", 4) + borc(3), 7), ("Herkese tam gün.", kr("hifzi", 2) + ist(-0.02) + kurum(2), 4), ("Düzen işliyor, dokunma.", kr("hifzi", -2), 5)]),
 ("Ecza Dolabında Üç Kalem İlaç", "Hükümet tabibinin ay sonu sayımı: dolapta kinin, pamuk ve tentürdiyot var. Penisilin iki aydır gelmedi, çarşıda ise el altından üç katına satılıyor. Tabip suçluyu aramıyor, ilaç istiyor.\\n\\nİlaç işi nasıl düzelecek?",
  [("İlaca döviz önceliği.", borc(4) + kr("hifzi", 5), 7), ("Karaborsaya baskın.", kurum(1) + ist(-0.01) + gecim(-1), 5), ("İllere kendi alımını serbest bırak.", kr("hifzi", 1) + gecim(2), 4)]))

konu("silo", 6420, "1950.10.1", var_ust("t45_kr_tmo", 48), SANAYI,
 "Ofis 1950'lerin başındaki bol hasatlarda buğdayı açıkta yığmak zorunda kaldı. Türkiye 1953'te buğday satan büyük ülkelerdendi, 1954'teki kötü hasattan sonra yeniden buğday aldı.",
 ("Açıkta Duran Buğday", "Hasat beklenenden iyi. Ofis'in ambarı on beş bin ton alıyor, istasyona yirmi üç bin ton geldi. Fazlası muşamba altında. Meteoroloji on gün sonra yağmur bildirdi. Dışarıdan bir alıcı düşük fiyat veriyor, ama malı hemen kaldıracak.\\n\\nBuğday satılacak mı, saklanacak mı?",
  [("Sakla. Yeni ambar yapılsın.", borc(3) + kr("tmo", 4), 6), ("Hemen sat.", borc(-4) + kr("tmo", -2), 7), ("Köylüde kalsın, bedeli ödensin.", borc(2) + gecim(-3), 4)]),
 ("Dolu Ambarın Hesabı", "Yaptırdığın ambarlar dolu, içindeki buğday iki yıllık. Ofis müdürü ikiye bölünmüş: kötü bir yıl gelirse bu buğday ülkeyi kurtarır, gelmezse böcek yer. Değirmenciler ucuza almaya hazır.\\n\\nYedek ne kadar tutulacak?",
  [("Yarısı dursun, yarısı ekmek olsun.", gecim(-4) + kr("tmo", 2), 7), ("Hepsi dursun.", kr("tmo", 4) + borc(1) + gecim(1), 4)]),
 ("Sattığın Buğdayın Yokluğu", "İki yıl önce sattığın buğdayın yeri boş. Bu yıl yağmur geç geldi, tahmin düşük. Ofis ya şimdi dışarıdan alım yapacak ya da hasadı bekleyecek. Beklerse ve tahmin tutarsa fiyat ikiye katlanır.\\n\\nŞimdi mi alınacak?",
  [("Şimdi al.", borc(5) + gecim(-3), 7), ("Hasadı bekle.", gecim(4), 4), ("Yarısını al, yarısını bekle.", borc(2) + gecim(1), 6)]),
 ("Taban Fiyat Toplantısı", "Ofis'in hesabı düzgün, köylü kantara güveniyor. Hasattan önce taban fiyat belirlenecek. Ziraat odaları yüksek istiyor, şehir belediyeleri ekmeği düşünüyor. Aradaki fark kiloda iki kuruş.\\n\\nFiyat kimden yana olacak?",
  [("Köylüden yana.", borc(3) + gecim(-3) + kr("tmo", 2), 7), ("Ekmekten yana.", sehir(-2) + gecim(1), 5), ("Ortası, erkenden ilan et.", kurum(2) + kr("tmo", 1), 6)]),
 ("Ekmek Yine Küçüldü", "Belediyelerden aynı haber: fırıncı fiyatı artırmadı, ekmeği küçülttü. Ofis'in verdiği un geç ve eksik geliyor. Zabıta ekmekleri tartıyor, fırıncılar da çuvalları.\\n\\nÖnce neye el atılacak?",
  [("Ofis'e. Un tam ve vaktinde çıksın.", kr("tmo", 5) + borc(2) + pp(-20), 7), ("Fırıncıya ceza.", ist(-0.01) + gecim(1) + kurum(1), 4), ("Ekmeğe zam, gramajı eski hâline.", gecim(3) + borc(-2), 4)]))

konu("doviz", 6425, "1951.6.1", var_alt("t45_borc", 50), MECLIS,
 "1953'ten sonra döviz sıkıntısı ithalatı kıstı. Kahve, ilaç, ampul ve araba lastiği yokluğu on yılın sonuna kadar gündelik hayatın parçası oldu.",
 ("Listedeki On Yedi Kalem", "Ticaret Bakanlığı gelecek altı ayın ithal listesini getirdi. On yedi kalem var, döviz on ikisine yetiyor. Kahve, radyo lambası, otomobil, matbaa kâğıdı ve kumaş boyası sınırda duruyor. Her kalemin peşinde bir tüccar heyeti var.\\n\\nListe neye göre kısalacak?",
  [("Fabrikanın istediği kalsın, çarşınınki beklesin.", borc(-3) + gecim(3), 6), ("Çarşı boş kalmasın, borç büyüsün.", borc(5) + gecim(-3), 6)]),
 ("Boş Raf, Çalışan Fabrika", "İki yıl önce listeyi fabrikaya göre kısmıştın. Boya ve makine geldi, dokuma üretimi arttı. Çarşıda ise kahve yok, kahvehaneler çaya döndü. Kavrulmuş nohudu kahve diye satan üç dükkân kapatıldı.\\n\\nListe gevşetilecek mi?",
  [("Yeni üretimin dövizi kadar gevşet.", borc(1) + gecim(-3) + kurum(1), 7), ("Çay da içilir. Liste aynı kalsın.", borc(-3) + gecim(2), 5)]),
 ("Ödeme Günü", "Çarşıyı dolu tutan mallar borçla gelmişti, üç ülkenin bankası aynı ay alacağını istiyor. Merkez Bankası iki ödemeyi karşılayabiliyor. Üçüncüsü yeni kredi verirse eskisini erteleyeceğini yazmış.\\n\\nÜçüncü alacaklıya ne denecek?",
  [("Yeni krediyi al.", borc(4) + gecim(-2), 5), ("Takas öner: tütün ve krom.", borc(-3) + bati(-2) + pp(-20), 6), ("İthalatı kıs, üçünü de öde.", borc(-6) + gecim(5) + bati(2), 5)]),
 ("Fazla Veren Ay", "Merkez Bankası az rastlanan bir yazı yolladı: bu ay giren döviz çıkandan fazla. Sanayiciler makine, belediyeler otobüs, eczacılar ilaç istiyor. Banka hiçbirini istemiyor, parayı yedekte tutmayı öneriyor.\\n\\nFazla nereye gidecek?",
  [("Yedekte dursun.", borc(-5) + kr("merkez", 3), 6), ("Makineye.", borc(-1) + gecim(-2) + bina(348, "industrial_complex"), 6), ("Otobüse ve ilaca.", sehir(-4) + gecim(-2), 5)]),
 ("Limanda Bekleyen Gemi", "Yükü lastik ve ampul olan gemi on gündür limanda. Parası yatmadığı için ambarını açmıyor, beklediği her gün için de ücret yazıyor. Kamyoncular derneği telgraf çekti: lastiksiz kamyon yatıyor, kamyon yatınca sebze de yatıyor.\\n\\nGemi nasıl boşalacak?",
  [("Başka ödemeyi geciktir, gemiyi aç.", borc(3) + gecim(-3) + bati(-1), 7), ("Gemi geri dönsün.", borc(-1) + gecim(4) + bati(-2), 3), ("Mal bedeline fındık teklif et.", pp(-25) + gecim(-1), 5)]))

konu("tapu", 6430, "1950.12.1", var_alt("t45_sehir", 45), YAZI,
 "1950'lerde büyük şehirlere göç hızlandı. Gecekondular için birkaç kez af ve tahsis kanunu çıktı, her kanundan sonra yenileri yapıldı.",
 ("Elektrik Dilekçesi", "Belediye fen işlerinin yazısı: tepedeki üç yüz hane elektrik istiyor. Evler ruhsatsız, hat çekilirse belediye onları tanımış sayılır. Hat çekilmezse kablo zaten çekiliyor, geçen ay iki kişi çarpıldı.\\n\\nBelediyeye ne cevap verilecek?",
  [("Hattı çek.", sehir(-4) + borc(2) + kurum(-1), 7), ("Önce ruhsat, sonra hat.", kurum(2) + sehir(3) + ist(-0.01), 5)]),
 ("Işıktan Sonra Su", "Elektrik verdiğin tepede şimdi dokuz yüz hane var. Yeni dilekçe su için. Belediye başkanı açık yazmış: her hizmet yeni bir mahalle getiriyor. Ama suyu kesik mahalle salgın da getirir.\\n\\nSu hangi şartla gidecek?",
  [("Su gitsin, çevresine sınır çizilsin.", sehir(-5) + borc(3) + kurum(1), 7), ("Su gitsin.", sehir(-3) + borc(2), 5), ("Yeni gelene planlı arsa aç, eskiye su ver.", sehir(-7) + borc(4) + pp(-30), 5)]),
 ("Ruhsat Kuyruğu", "Ruhsat şartın işledi: belediyenin önünde kuyruk var. Memur günde on dosya bitiriyor, kuyrukta dört yüz kişi bekliyor. Kuyruğun başında dosyayı hızlandıran biri türedi, adı bilinmiyor, tarifesi biliniyor.\\n\\nKuyruk nasıl eriyecek?",
  [("On memur ve tek tip plan.", sehir(-5) + borc(2) + kurum(2), 7), ("Aracıyı yakala, sıra aynı kalsın.", kurum(2) + sehir(2), 4), ("Toptan af.", sehir(-4) + kurum(-3) + ist(0.02), 4)]),
 ("Mahalle Muhtarlık İstiyor", "Eskiden haritada olmayan mahalle muhtarlık istiyor. Okulu, suyu, iki durağı var. Kabul edilirse sandığı da olacak. Komşu mahallenin muhtarı nüfusunun yarısını kaybedeceği için itiraz etti.\\n\\nYeni muhtarlık kurulacak mı?",
  [("Kurulsun.", sehir(-3) + kurum(2) + ist(0.01), 8), ("Eski muhtarlığa bağlı kalsın.", sehir(1) + pp(15), 4)]),
 ("Kışın İlk Yıkımı", "Kar yağmadan yıkım emri çıktı, yirmi iki ev. Kaymakam emri uygulamadı, yazıyla sordu: evlerde yetmiş çocuk var, yıkım bahara kalabilir mi? Arsanın sahibi mahkeme kararını dosyaya eklemiş.\\n\\nEmir bekleyecek mi?",
  [("Bahara kalsın, yer bulunsun.", sehir(-2) + borc(2) + kurum(-1), 7), ("Karar uygulanır.", kurum(1) + sehir(-2) + ist(-0.03), 3), ("Arsayı devlet satın alsın.", sehir(-4) + borc(4), 5)]))

konu("fabrika", 6435, "1951.2.1", var_alt("t45_hard", 45), SANAYI,
 "İşçi sendikaları 1947 kanunuyla kuruldu, grev hakkı ise 1963'e kadar tanınmadı. Ücret anlaşmazlıklarına il hakem kurulları bakıyordu.",
 ("Gece Vardiyasının Servisi", "Dokuma fabrikasının gece vardiyası saat on birde çıkıyor, son otobüs on buçukta. Kadın işçiler altı kilometreyi topluca yürüyor. Sendika servis istedi. Müdürün cevabı kısa: bir servise izin verirsem bütün fabrikalar ister.\\n\\nÇalışma Bakanlığı ne diyecek?",
  [("Servis bütün fabrikalarda zorunlu olsun.", ist(0.02) + borc(1) + gecim(-2), 6), ("Her fabrika kendi işçisiyle anlaşsın.", kurum(1) + gecim(1), 6)]),
 ("Zorunlu Servisin Faturası", "Zorunlu kıldığın servis yerleşti, geceleyin işe gelmeyen azaldı. Küçük atölyeler ise dert yanıyor: on işçiye otobüs tutulmuyor. Birkaçı kadınları gündüze almış, birkaçı işten çıkarmış.\\n\\nKüçük işyeri için ne yapılacak?",
  [("Atölyeler ortak servis tutsun, ilk yılı devletten.", borc(2) + gecim(-3), 7), ("Yirmi işçinin altı muaf.", gecim(1) + borc(-1), 5)]),
 ("Hakem Kurulunda Otuz Dosya", "Anlaşmayı fabrikalara bırakmıştın. İl hakem kurulunda otuz dosya birikti, hepsi aynı konuda: gece zammı, servis, yemek. Kurul başkanı her fabrika için ayrı karar yazmaktan yorulduğunu saklamıyor.\\n\\nTek bir kural konacak mı?",
  [("Gece işine asgari şartlar yaz.", kurum(3) + gecim(-3) + borc(1), 7), ("Kurula üç hakem daha.", kurum(1) + pp(-10), 5)]),
 ("Sendikanın Okuma Odası", "Ücret kavgası hafifledi, sendika başka bir şey istiyor: fabrikada bir oda, içinde kitap ve akşam kursu. Müdür odayı vermeye razı. Emniyet hangi kitapların konacağını soruyor.\\n\\nOdanın şartı ne olacak?",
  [("Oda sendikanın, kitabı da o seçsin.", kurum(2) + rejim(0.02) + itibar(1), 6), ("Kitap listesi valilikten geçsin.", rejim(-0.02) + kurum(-1), 5), ("Oda da kurs da devletten.", itibar(2) + borc(1), 5)]),
 ("Ücret Günü Uzayan Liste", "Fiyatlar yıl başından beri arttı, ücretler aynı. Üç fabrikada işçi yemeği almayıp parasını istedi. Hakem kuruluna giden zam talebi reddedilirse iş yavaşlatılacağı konuşuluyor.\\n\\nHakem kuruluna hangi haber gidecek?",
  [("Zam fiyat artışı kadar olsun.", gecim(-4) + borc(3), 7), ("Yarısı zam, yarısı ucuz kumaş ve kömür.", gecim(-3) + kr("sumer", -3), 6), ("Talep reddedilsin.", gecim(3) + ist(-0.02) + borc(-1), 3)]))

konu("baraj", 6440, "1952.3.1", var_ust("t45_kurum", 48), YAZI,
 "1950'lerde Sarıyar, Seyhan, Hirfanlı ve Demirköprü barajları yapıldı. Göl alanında kalan köylerin halkı parayla ya da toprakla başka yere yerleşti.",
 ("Suyun Altında Kalacak Köy", "Baraj gölünün haritasında üç köy var. Halkın önüne iki yol konacak: toprağının bedelini almak ya da devletin göstereceği yere taşınmak. Gösterilecek yer iki gün uzakta. Köylüler üçüncü bir şey soruyor: mezarlık ne olacak?\\n\\nYerleşim nasıl yapılacak?",
  [("Yeni köy kurulsun, mezarlar da taşınsın.", borc(4) + ist(0.02) + kurum(2), 6), ("Bedeli peşin ödensin.", borc(2) + gecim(-1), 7)]),
 ("Yeni Köyün İlk Yazı", "Kurdurduğun yeni köyde evler sağlam, tarla zayıf çıktı. Hanelerin üçte biri eski yerine yakın bir kıyıya dönmüş, kulübe yapmış. Su İşleri kıyının sulama alanı olduğunu söylüyor.\\n\\nDönenlere ne denecek?",
  [("Sulanan topraktan pay verilsin.", gecim(-4) + kurum(1) + pp(-20), 7), ("Yeni köye gübre ve kuyu, kıyı boşalsın.", borc(3) + gecim(-1), 5)]),
 ("Peşin Paranın Sonu", "Bedeli peşin ödenen köylüler şehre indi. Parası yetenler ev aldı, çoğununki iki kışta bitti. Şimdi barajın şantiyesinde iş istiyorlar, kendi köylerinin üstüne yapılan bentte.\\n\\nÖncelik onlara verilecek mi?",
  [("Evet, usta olana kadar kurs da verilsin.", gecim(-3) + borc(1) + kurum(1), 7), ("Şantiye herkese açık.", sehir(2) + kurum(1), 4)]),
 ("Elektrik Kime Gidecek?", "Santral bu yıl tam güçte. Üç istek var: şehir sokak lambası, fabrika ikinci vardiya, ova sulama pompası istiyor. Hat bir yılda yalnız birine çekilebilir.\\n\\nİlk hat nereye?",
  [("Fabrikaya.", borc(-3) + gecim(-1), 6), ("Ovaya.", gecim(-4) + kr("ziraat", 2), 6), ("Şehre.", sehir(-5), 5)]),
 ("Maliyeti Üçe Katlanan Bent", "Su İşleri'nin yazısı: bent ilk hesabın üç katına geldi, yarısı bitti. Zemin raporu baştan eksikmiş. Durursa harcanan para suya gider, sürerse iki küçük sulama işi iptal olur.\\n\\nBent sürecek mi?",
  [("Sürsün, zemin yeniden incelensin.", borc(5) + kurum(2), 7), ("Dursun. Küçük sulamalar bitsin.", gecim(-3) + kurum(1) + ist(-0.01), 5), ("Sürsün, hesap sorulmasın.", borc(4) + kurum(-3) + pp(20), 3)]))

konu("basin", 6445, "1951.10.1", "power_balance_value = { id = t45_rejim value > 0 }\n", MECLIS,
 "Resmî ilan, küçük gazetelerin başlıca geliriydi. İlanın hangi gazeteye verileceği uzun süre hükümetlerin elinde bir ödül ve ceza aracı oldu; Basın İlan Kurumu 1961'de kuruldu.",
 ("İlanı Kesilen Gazete", "Bir ilin iki gazetesi var. Valilik resmî ilanı altı aydır yalnız birine veriyor, öteki kapanmak üzere. Vali gerekçesini yazmış: o gazete her gün belediyenin çöpünü yazıyor. Çöpü kimse yalanlamıyor.\\n\\nİlan nasıl dağıtılacak?",
  [("Satışına göre, ikisine de.", kurum(3) + rejim(0.03) + pp(-20), 6), ("Takdir valinindir.", rejim(-0.03) + kurum(-2) + pp(20), 6)]),
 ("Tiraj Beyanı", "İlanı satışa göre dağıttırmıştın. Beyanlar geldi: ilin iki gazetesi toplam dokuz bin satıyor, ilde okur yazar sayısı on bir bin. Biri fazla söylüyor, belki ikisi de.\\n\\nBeyanı kim denetleyecek?",
  [("Basından ve devletten ortak bir kurul.", kurum(4) + rejim(0.02) + pp(-20), 7), ("Maliye: kâğıt faturasına baksın.", kurum(2) + borc(-1), 6)]),
 ("Tek Gazeteli İl", "Takdiri valiye bıraktığın ilde ikinci gazete kapandı. Kalan gazete valinin gezilerini yazıyor. Geçen ay un deposunda yangın çıktı, Ankara bunu başka ilin gazetesinden öğrendi.\\n\\nBir şey değişecek mi?",
  [("İlanı valiliklerden al, tek elden dağıt.", kurum(3) + rejim(0.03) + pp(-30), 6), ("Vali değişsin.", kurum(1) + pp(-15), 5), ("Yangını zamanında bildirmeyene yazılı ihtar.", kurum(-1) + rejim(-0.01), 4)]),
 ("Gazetecinin Kaynağı", "Bir gazete ihale dosyasını yazdı, belge gerçek. Bakanlık belgeyi kimin sızdırdığını öğrenmek istiyor, savcı gazeteciyi çağırdı. Gazeteci söylemiyor. İhale de bu arada durmuş değil.\\n\\nÖnce hangisine bakılacak?",
  [("İhaleye. Kaynağı kimse sormasın.", kurum(4) + rejim(0.03) + pp(-35), 6), ("İkisine de savcı baksın.", kurum(1), 6), ("Sızdıran memur bulunsun.", kurum(-3) + rejim(-0.03) + pp(20), 3)]),
 ("Beyaz Sütun", "İstanbul'da bir gazete sabah ilk sayfasında boş bir sütunla çıktı. Çıkarılan haber un fiyatıydı, akşama herkes öğrendi. Basın savcısı boş sütun için de dava açılıp açılmayacağını soruyor.\\n\\nSavcıya ne denecek?",
  [("Dava yok, yasak da kalksın.", rejim(0.04) + kurum(2) + pp(-30), 6), ("Dava açma, yasak sürsün.", rejim(-0.01), 6), ("Boşluk da yayındır. Dava aç.", rejim(-0.04) + kurum(-3) + pp(25) + itibar(-2), 3)]))

konu("dogu", 6450, "1951.4.1", var_alt("t45_dogu", 40), YAZI,
 "1950'lerde doğu illerinde yol, okul ve hekim sayısı ülke ortalamasının çok altındaydı; memur için tayin çoğu zaman ceza sayılıyordu.",
 ("Gitmeyen Memurlar", "Doğudaki bir ilin valisi kadro cetvelini yolladı: yüz on memur görünüyor, görevde altmış dört. Hekim üç yıldır yok. Atananların çoğu rapor alıp dönmüş. Vali ek ödenek istiyor. Personel dairesi ise zorunlu hizmet süresi öneriyor.\\n\\nMemur nasıl kalacak?",
  [("Ek ödenek ve lojman.", borc(3) + dogu(-4), 7), ("Herkese iki yıl zorunlu hizmet.", dogu(-2) + kurum(1) + ist(-0.01), 6)]),
 ("Lojmanın Dışındaki Kasaba", "Ödenek işe yaradı, kadrolar doldu. Ama memur kendi mahallesinde, kasaba kendi hâlinde yaşıyor. Hekim hastayla tercümanla konuşuyor, tercüman hastanenin odacısı. Vali, yöreden memur alınmasını öneriyor.\\n\\nÖneri kabul edilecek mi?",
  [("Yöreden memur alınsın, yetiştirilsin.", dogu(-6) + kurum(2) + pp(-25), 7), ("Memur her yerde memurdur, usul değişmesin.", dogu(3), 4)]),
 ("İki Yılını Sayanlar", "Zorunlu hizmetle gelen memurlar günlerini duvara çiziyor. Her iki yılda bir herkes değişiyor, dosyayı bilen kalmıyor. Köylü bir tapu işi için dördüncü memura aynı hikâyeyi anlatmış.\\n\\nDüzen nasıl düzelecek?",
  [("Kalana kıdem ve ödenek.", dogu(-4) + borc(3), 7), ("Süre dört yıla çıksın.", dogu(-1) + ist(-0.02) + kurum(1), 4), ("Yöreden eleman yetiştir.", dogu(-5) + pp(-25) + kurum(1), 5)]),
 ("Yazın Kapanmayan Yol", "Yol açık, okul açık, kasabaya ilk kez seyyar sinema geldi. İlçe halkı şimdi başka bir şey istiyor: hayvanını canlı satmak yerine burada bir et ve deri tesisi. Hesap ilk beş yıl zarar gösteriyor.\\n\\nTesis kurulacak mı?",
  [("Kurulsun, zarar göze alınsın.", borc(4) + dogu(-6), 7), ("Kooperatif kursunlar, kredisi bizden.", borc(2) + dogu(-4) + kr("ziraat", -1), 6), ("Hesap tutmuyor.", dogu(3) + borc(-1), 3)]),
 ("Jandarmanın Aldığı Dilekçe", "Kaymakam kısa yazmış: köyler dertlerini artık kaymakamlığa değil, karakola da değil, hiç kimseye yazmıyor. Son dilekçeyi veren kişi sorguya alınmış. Dilekçede bir köprü isteniyordu.\\n\\nNe yapılacak?",
  [("Köprü yapılsın, sorguyu yapan görevden alınsın.", dogu(-6) + borc(2) + pp(-30), 6), ("Köprü yapılsın, öteki iş kapansın.", dogu(-2) + borc(2), 6), ("Asayiş işine karışılmaz.", dogu(5) + pp(15), 3)]))

konu("sahne", 6455, "1949.8.1", var_ust("t45_itibar", 40), MEYDAN,
 "Devlet Tiyatroları 1949 kanunuyla kuruldu, 1950'lerde turneler ve yeni sahnelerle Ankara dışına çıktı. Aynı yıllarda yılda elliyi aşan yerli film çevrildi, açık hava sineması mahalleye yayıldı.",
 ("Turne Kamyonu", "Devlet tiyatrosu yaz turnesi için bir kamyon ve on iki şehirlik ödenek istiyor. Sinemacılar aynı ay vergi indirimi istedi: bilet vergisi düşerse her mahalleye perde kurulur. Kasada birine yetecek para var.\\n\\nPara tiyatroya mı, perdeye mi?",
  [("Turneye.", itibar(3) + borc(1), 6), ("Sinema vergisine.", gecim(-2) + itibar(1) + borc(1), 6)]),
 ("On Üçüncü Şehir", "Turne iki yazdır on iki şehre gidiyor. Gidilmeyen şehirlerden dördü kendi salonunu yaptı ve oyuncu istiyor. Tiyatronun kadrosu yetmez, yerli heveslileri yetiştirmek gerekir.\\n\\nYerleşik sahne kurulacak mı?",
  [("Dört şehre yerleşik sahne.", itibar(5) + borc(3), 6), ("Turne yeter, salonlar amatörlere kalsın.", itibar(1) + ist(0.01), 6)]),
 ("Her Mahalleye Bir Perde", "Vergi indirimi perdeyi çoğalttı, film de çoğaldı. Sansür kurulu yetişemediği için bazı filmler bir yaz geç çıkıyor. Yapımcılar kuraldan değil sıradan şikâyetçi.\\n\\nKurulun işi nasıl hafifleyecek?",
  [("Yalnız şikâyet edilen filme bakılsın.", rejim(0.02) + itibar(3) + pp(-20), 6), ("Kurula üye eklensin.", itibar(1) + borc(1), 6)]),
 ("Dışarıdan Gelen Davet", "Yabancı bir şenlik Türkiye'den bir oyun ve bir film çağırdı. Seçici kurul ikiye bölündü: bir yanda Ankara'da alkışlanan klasik oyun, öte yanda köyü olduğu gibi gösteren yeni film. Hariciye filmin yoksul görüneceğimizi düşündürmesinden çekiniyor.\\n\\nHangisi gidecek?",
  [("Yeni film.", itibar(5) + bati(-1) + rejim(0.01), 6), ("Klasik oyun.", itibar(2) + bati(2), 6), ("İkisi de. Masrafı büyük.", itibar(5) + borc(2), 5)]),
 ("Kilidi Paslanan Salon", "Belediye salonunun son oyunu iki yıl önce oynanmış. Şimdi zahire deposu olarak kiralanmak isteniyor, kira iyi. Kasabanın ortaokul müdürü tek satırla itiraz etti: depo başka yerde de olur.\\n\\nSalon kiralanacak mı?",
  [("Hayır. Küçük bir ödenekle açılsın.", itibar(3) + borc(1), 7), ("Kiralansın, geliri okula.", itibar(-2) + borc(-1) + kurum(1), 5)]))

konu("memur", 6460, "1952.9.1", var_alt("t45_hard", 42), YAZI,
 "1950'lerin ikinci yarısında fiyatlar hızla arttı, maaşlı kesim geriledi. Memur ve subay maaşlarının erimesi dönemin başlıca huzursuzluklarındandı.",
 ("Ayın Yirmisi", "Maliye'nin yaptırdığı anket: memur ailelerinin yarısı ayın yirmisinden sonra bakkala yazdırıyor. Rapor iki çare öneriyor. Biri maaşa zam, öteki memur kooperatifine ucuz mal. Zam çabuk, kooperatif ucuz.\\n\\nHangisi yapılacak?",
  [("Kooperatif.", borc(1) + gecim(-2) + kurum(1), 6), ("Zam.", borc(4) + gecim(-3) + subay(-2), 7)]),
 ("Kooperatifin Veresiye Defteri", "Kurdurduğun memur kooperatifi kalabalık. Şimdi çarşı esnafı şikâyetçi: memur artık dükkâna uğramıyor. Kooperatifin yönetimi ise satışı herkese açmak istiyor.\\n\\nKapı herkese açılacak mı?",
  [("Herkese açılsın.", gecim(-4) + borc(1), 6), ("Yalnız üyeye.", gecim(-1) + kurum(1), 6)]),
 ("Zammın Ömrü", "Verdiğin zammı fiyatlar on dört ayda geri aldı. Bakanlıklar yeni zam istiyor. Maliye maaşın her yıl fiyatlara göre kendiliğinden ayarlanmasını öneriyor. Merkez Bankası bunun fiyatları daha da iteceğinden korkuyor.\\n\\nNe yapılacak?",
  [("Yıllık ayar kurala bağlansın.", borc(3) + gecim(-3) + kurum(2), 6), ("Bir zam daha.", borc(4) + gecim(-2), 5), ("Önce fiyatları tut.", borc(-2) + gecim(2) + kr("merkez", 3), 5)]),
 ("Sınavla Gelen Memur", "Fiyatlar durulunca memurluk yeniden istenir oldu. Dört yüz kişilik kadroya altı bin başvuru var. Bakanlıklar sınavı kendi yapmak istiyor, Personel dairesi tek sınav öneriyor.\\n\\nSınavı kim yapacak?",
  [("Tek sınav, adı kapalı kâğıt.", kurum(4) + pp(-30), 6), ("Her bakanlık kendi sınavını yapsın.", kurum(-2) + pp(20), 5)]),
 ("İkinci İş Yasağı", "Müfettiş üç dairede aynı şeyi bulmuş: memurlar akşamları şoförlük, hesap tutma, pazarcılık yapıyor. Kanun bunu yasaklıyor. Müfettişin notu: yasak uygulanırsa dairelerin yarısı boşalır.\\n\\nYasak uygulanacak mı?",
  [("Yasak kalsın, maaş düzelsin.", borc(4) + gecim(-3) + kurum(2), 6), ("Mesai dışında serbest.", gecim(-2) + kurum(-2), 6), ("Uygulansın.", gecim(3) + kurum(1) + subay(2), 3)]))

konu("orman", 6465, "1951.8.1", var_ust("t45_kurum", 46), YAZI,
 "1950 affı orman suçlarını bağışladı, 1956'da yeni Orman Kanunu çıktı. Tarla açma, kaçak kesim ve yangın orman idaresinin başlıca derdiydi.",
 ("Orman Kenarındaki Köy", "Orman idaresi bir köyün tamamını mahkemeye vermiş: kırk dokuz hane, kırk dokuz kaçak kesim davası. Köyün tarlası yok, kışı eksi yirmi. İdare davayı geri çekerse komşu köyler de baltaya sarılır.\\n\\nDavalar ne olacak?",
  [("Dava düşsün, köy ormanda ücretle çalışsın.", gecim(-3) + borc(2) + kurum(1), 7), ("Dava sürsün.", kurum(2) + gecim(2) + ist(-0.01), 4)]),
 ("Ormanda Çalışan Köy", "Davasını düşürdüğün köy iki yıldır ormanda ücretli çalışıyor, kaçak kesim bitti. Şimdi kestikleri odunu kendileri satmak istiyorlar. İdare tek satıcı olmaktan vazgeçmek niyetinde değil.\\n\\nKooperatife izin verilecek mi?",
  [("Kooperatif kursunlar.", gecim(-4) + kurum(1) + borc(-1), 7), ("Satış idarede kalsın, paylarını artır.", borc(1) + gecim(-2), 5)]),
 ("Cezaevinden Dönenler", "Davalar bitti, köyden on yedi kişi ceza aldı, döndüler. O kış ormanın bir yamacı yandı. Ne kasıt bulundu ne kaza. Orman muhafızı tayin istiyor, yerine gelmek isteyen yok.\\n\\nKöyle nasıl barışılacak?",
  [("Yanan yere fidanı köy diksin, ücretiyle.", gecim(-3) + borc(2), 7), ("Karakol kurulsun.", kurum(1) + gecim(2) + borc(1), 4)]),
 ("Fidanlığın Fazlası", "Devlet fidanlığında bu yıl iki milyon fazla fidan var. Okullar, belediyeler ve askerî birlikler istiyor. İdare müdürü uyarıyor: dikmek kolay, üç yıl sulamak zor.\\n\\nFidan kime verilecek?",
  [("Sulama sözü verene.", kurum(3) + itibar(1), 7), ("Her okula bin fidan.", ist(0.02) + itibar(1), 6)]),
 ("Yangın Mevsimi", "Bir haftada dört yangın. Ormancının elinde kazma, kürek ve bir kamyon var. Telefon hattı köye kadar gelmiyor, haber atla gidiyor. Bölge müdürü iki gözetleme kulesi ve telsiz istiyor.\\n\\nÖdenek çıkacak mı?",
  [("Kule ve telsiz.", borc(3) + kurum(2), 7), ("Askerden yardım iste.", subay(2) + gecim(-1), 5), ("Kazma kürek yeter.", gecim(2) + kurum(-2), 2)]))

konu("otobus", 6470, "1952.6.1", var_alt("t45_sehir", 48), SANAYI,
 "İstanbul ve Ankara'da 1950'lerde nüfus ulaşımdan hızlı büyüdü. Paylaşılan taksi, yani dolmuş, bu boşluktan doğup yerleşti.",
 ("Basamağa Asılan Yolcular", "Şehrin otobüs idaresi bir hesap göndermiş: kırk iki otobüsle günde doksan bin yolcu taşınıyor, basamakta gidenler sayılmamış. Yeni otobüs döviz istiyor. Eski minibüs ve taksiler ise izinsiz yolcu toplamaya başladı, kimse şikâyetçi değil.\\n\\nYolcuyu kim taşıyacak?",
  [("Otobüs alınsın.", borc(4) + sehir(-5), 6), ("Dolmuşa ruhsat verilsin.", sehir(-3) + kurum(-1) + borc(-1), 7)]),
 ("Yeni Otobüsün Eski Yolu", "Aldırdığın otobüsler yolda, yol ise dar. Köprü başında her sabah kırk dakika bekleniyor. Belediye ya caddeyi genişletecek ve iki sıra dükkânı yıkacak ya da otobüse ayrı saat ve şerit verecek.\\n\\nHangisi?",
  [("Otobüse ayrı şerit.", sehir(-4) + kurum(1) + pp(-15), 6), ("Cadde genişlesin.", sehir(-5) + borc(4) + ist(-0.01), 6)]),
 ("Durağın Kâhyası", "Ruhsat verdiğin dolmuşlar çoğaldı, durakların da sahibi çıktı. Sırayı bir kâhya dağıtıyor, her arabadan pay alıyor. Şoförler derneği kâhyadan, yolcu hepsinden şikâyetçi.\\n\\nDurakları kim yönetecek?",
  [("Belediye, tarifeyle.", sehir(-3) + kurum(3) + pp(-15), 7), ("Şoförler derneği.", sehir(-2) + pp(5), 6)]),
 ("Son Seferin Saati", "Şehir içi yolculuk düzeldi. Şimdi gece işi olanlar son seferin gece yarısından sonraya alınmasını istiyor: fırıncı, hemşire, matbaacı. İdare bu seferin boş gideceğini hesaplamış.\\n\\nGece seferi konacak mı?",
  [("Konsun, zararı şehir ödesin.", sehir(-4) + borc(2), 7), ("Yalnız hastane ve fabrika hattına.", sehir(-2) + borc(1), 6)]),
 ("Biletin Fiyatı", "Otobüs idaresi üç yıldır zarar ediyor, araçların üçte biri garajda. Bilet beş kuruş artarsa onarım parası çıkar. Aynı gün ekmek de arttı.\\n\\nZam yapılacak mı?",
  [("Zam yok, onarımı devlet ödesin.", borc(4) + sehir(-4), 6), ("Zam yapılsın, öğrenci ve işçi eski fiyattan binsin.", sehir(-3) + gecim(1) + kurum(1), 7), ("Zam herkese.", sehir(-2) + gecim(3) + ist(-0.01), 3)]))
