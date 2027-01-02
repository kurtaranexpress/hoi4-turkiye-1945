"""Millî Kalkınma Partisi ("Kuzu Partisi"): oyuncu partinin kurulmasına izin verip Demirağ'ın yolunu SEÇMEDİYSE gelen olaylar.

Cüneyt 2027-01-02'de oynadı: parti 7 Temmuz 1945'te kuruldu, Şubat 1946'ya kadar tek olay gelmedi. Sebep: koltuk.py'deki süreç (700-708)
yalnız t45_yol_demirag ile açılıyor. Buradakiler hükümetin penceresinden bakar: dosya, telgraf, ihraç, mektup, valilik, miting izni.
Gidişi görünmeyen bir sayı (t45_mkp_g) ve birkaç bayrak belirler: parti ayakta kalabilir (t45_mkp_ayakta), sönebilir (t45_mkp_sondu), kapanabilir (t45_mkp_kapandi).
Olgular: Ercivan 2025 (dergipark 4369098; dönem gazeteleri ve Cumhuriyet Arşivi), Özacun 2002, Öztürk 2014. Kurgu cümleler notta ayrıca söylenir.
Demirağ'a kaynaksız söz yazılmadı; tırnak içindekiler Ercivan'ın gazetelerden aktardığı biçimdedir. Kimlikler 6740-6769 (6754-6769 boş).
"""
from dsl import *
from icerik.temel import _b, _nb, _TEK
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC, PROT
from icerik.surec import S_M

T = " (Tarihî)"
PR = "\\n\\n"
V = "t45_mkp_g"
TEMEL = _b("t45_pt_mkp") + _nb("t45_yol_demirag") + _nb("t45_pa_mkp") + _nb("t45_mkp_kapandi") + _TEK + _nb("t45_cunta")
DPV = _b("t45_dp_kuruldu")
KAYNAK = " Kaynak: Ercivan 2025."


def G(n): return f"hidden_effect = {{ add_to_variable = {{ var = {V} value = {n} }} }}\n" if n else ""


def gizli(kosul_, evet, hayir=""):
    """Oyuncunun görmediği dallanma: koşul tutarsa evet, tutmazsa hayır."""
    return f"hidden_effect = {{\n\tif = {{\n\t\tlimit = {{\n{gir(kosul_, 3)}\n\t\t}}\n{gir(evet, 2)}\n" + (f"\t\telse = {{\n{gir(hayir, 3)}\n\t\t}}\n" if hayir else "") + "\t}\n}\n"


def mkp(no, ad, bas, son, kosul_, metin, secenek, resim, nt):
    assert len(secenek) <= 3, no
    O(f"t45.{no}", ad, metin, secenek, resim, {"n": nt})
    k = f"date > {bas}\ndate < {son}\n" + TEMEL + kosul_ + _nb(f"t45_mkp_{no}")
    S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n\tset_country_flag = t45_mkp_{no}\n\tcountry_event = {{ id = t45.{no} days = 2 random_days = 9 }}\n}}")


DP_BOL = gizli(DPV, pop("democratic", -0.02))       # ayakta kalan küçük parti muhalif oyu böler
DP_TOPLA = gizli(DPV, pop("democratic", 0.01))      # dağılan küçük partinin üyesi büyüğe gider
SONDU = "hidden_effect = { set_country_flag = t45_mkp_sondu }\n" + DP_TOPLA
def kader(esik): return gizli(var_ust(V, esik) + _nb("t45_mkp_bolundu"), "set_country_flag = t45_mkp_ayakta\n", "set_country_flag = t45_mkp_sondu\n") + gizli(_b("t45_mkp_ayakta") + DPV, pop("democratic", -0.02)) + gizli(_b("t45_mkp_sondu") + DPV, pop("democratic", 0.01))


# ================================================================ 1945: dosya, köşk, ihraç, yumurta
mkp(6740, "İki Nüsha Eksik", "1945.7.25", "1945.9.5", "",
    "DAHİLİYE VEKÂLETİ, cemiyetler masası. Nuri Demirağ'ın dilekçesi İstanbul Valiliği'nden geri çevrilmişti: Cemiyetler Kanunu'nun dördüncü maddesi iki nüsha tüzük ister, zarftan çıkmamış. Demirağ eksiği tamamladı, dosya şimdi Ankara'da." + PR +
    "Tüzük doksan madde. Üye olacak kişi işretten, kumardan, eğrilikten, tembellikten sakınacak. Ulus'ta Mümtaz Faik Fenik buna “Kitabı Mukaddes Partisi” dedi. Vakit'te Asım Us, Rusya kapıdayken parti kurmanın sırası olmadığını yazdı. Masadaki memurun sorusu daha küçük: adında “Millî” geçebilir mi?" + PR +
    "Dosya Vekâlet'te nasıl yürüsün?",
    [("Kanun neyse o. Eksik tamam, izin çıksın." + T, rejim(0.02), 8),
     ("Madde madde incelet. Acelemiz yok.", pp(10) + rejim(-0.02) + bayrak("t45_mkp_oyalandi") + G(-1), 4),
     ("Bu hafta bitsin, valiye de yazılsın.", pp(-10) + itibar(1) + G(1), 4)], YAZ,
    "Dilekçe 10 Temmuz 1945'te iki nüsha tüzük eksik diye iade edildi. Dahiliye, istediği değişiklikler yapılınca izin verileceğini 22 Ağustos'ta açıkladı; “Millî” kelimesinde sakınca görmedi." + KAYNAK)

mkp(6741, "Kanarya Köşkü", "1945.9.7", "1945.11.1", "",
    "7 Eylül 1945. Demirağ gazetecilere partinin faaliyete geçtiğini bildirdi. Merkez, Paşalimanı'ndaki kendi köşkü. Bir cümlesi manşete çıktı: “Parti bizim değil milletindir.”" + PR +
    "Kanarya Köşkü dediği binada toplantı günleri kuzu çevriliyor. Bâbıâli partinin adını çoktan değiştirdi: Kuzu Partisi. Demirağ bir de gazete vaat etti, memlekete uçakla dağıtılacakmış. Uçakları var, gazetesi henüz yok." + PR +
    "Başbakanlığa taşra şubelerinden telgraflar geliyor: kurulduk, saygılar. Kalem müdürü dosyayı getirdi, üstüne tek kelime yazılmasını bekliyor." + PR +
    "Telgraflara ne cevap verilsin?",
    [("Tebrik telgrafı. Hepsine ayrı ayrı." + T, rejim(0.02) + bayrak("t45_mkp_muhatap") + G(1), 8),
     ("Dosyaya. Cevap gerekmez.", pp(5), 5),
     ("Ulus bir fıkra yazsın: kuzunun tuzu.", pp(10) + rejim(-0.02) + G(-1), 3)], GOST,
    "Şubelerin telgraflarına Başbakan tebrik telgrafıyla karşılık verdi (Cumhuriyet Arşivi, 31 Ekim 1945). Lakap köşkteki kuzu ziyafetlerinden kaldı. Uçakla dağıtılacak gazete çıkmadı; kalem müdürü kurgudur." + KAYNAK)

mkp(6742, "Bucak Başkanı", "1945.9.25", "1945.11.20", "",
    "C.H.P. İSTANBUL İL İDARE KURULU'NDAN GENEL SEKRETERLİĞE. Konu: Beşiktaş'tan Nuri Demirağ." + PR +
    "Adı geçen partimizin üyesidir; birkaç yıl Beşiktaş bucak başkanlığı yapmıştır. Temmuzda başka bir parti kurmuş, bize haber vermemiş, istifa da etmemiştir. Kayıtlarımıza göre kendisi hâlen hem Halk Partili hem Halk Partisi'nin muhalifidir." + PR +
    "Bucaktaki arkadaşlar şaşkındır. Bir kısmı köşkteki ziyafete davetlidir, gidip gitmeyeceklerini sormaktadırlar." + PR +
    "Demirağ'ın Halk Partisi üyeliği ne olsun?",
    [("İhraç. Karar deftere yazılsın." + T, pp(5) + bayrak("t45_mkp_ihrac"), 8),
     ("İstifasını isteyin, gürültüsüz olsun.", pp(-5) + itibar(1) + G(1), 5),
     ("Kalsın. Ziyafete de gidilsin.", kurum(-1) + G(-1), 2)], E_ + "generic_read_write",
    "Demirağ haber vermeden ve istifa etmeden parti kurduğu için 27 Eylül 1945'te Cumhuriyet Halk Partisi'nden çıkarıldı. Bucak başkanlığı ve ihraç gerçektir; yazının metni ve davet kurgudur." + KAYNAK)

mkp(6743, "Kırk Kişinin Yumurtası", "1945.10.27", "1946.1.5", "",
    "27 Ekim 1945, Beşiktaş. Parti, Demirağ'ın tayyare fabrikası olarak kullandığı binada açıldı. Demirağ kürsüde demokrasiden ve memleketin daha önce yarım kalmış parti tecrübelerinden söz etti." + PR +
    "Asıl derdi iktisat. Devletçiliği tek cümleyle anlatıyor: “Hükümet bir yumurtayı kırk kişiye yuvarlatır.” Serbest bırakılırsa memleketin yirmi beş senede küçük bir Amerika olacağını söylüyor. İktidara gelmek istemediğini, yalnız devletçilikten vazgeçilmesini istediğini de ekliyor. Türk Hava Kurumu'yla mahkemelik olduğu uçaklarını unutmadığı belli." + PR +
    "Yumurta cümlesi gazetelerde dolaşıyor. Devletçilik buna cevap verecek mi?",
    [("Ulus rakamla cevap versin: Karabük, Sümerbank.", pp(-5) + G(1), 6),
     ("Cevap yok. Tartışılan büyür.", G(-1), 6),
     ("Sözünü sına: bir ihale özel teşebbüse açılsın.", pp(-15) + itibar(1) + G(1), 3)], P + "industry",
    "Yumurta sözü ve “küçük Amerika” Son Posta'da, 25 Temmuz 1945. Açılış 27 Ekim 1945'te yapıldı. Demirağ amacının iktidar değil, liberal iktisada geçiş olduğunu birçok kez söyledi." + KAYNAK)

# ================================================================ 1946: mektup, ikinci parti, kavga, sandık, mühürler
mkp(6744, "Yüz Yüze", "1946.1.10", "1946.2.25", "",
    "10 Ocak 1946. Başbakan'a Demirağ'dan mektup. Konu parti değil, dünya: Rus tehlikesi büyüktür, üçüncü bir cihan harbi çıkarsa Türkiye Amerika ile birlikte yürümelidir. Amerika öteden beri dosttur, Rusya tarih boyunca düşman. Bir de haber veriyor: Amerikalılar partisinin programını çok beğenmiş." + PR +
    "Son satırda ricası var. Bunları yazıyla değil, yüz yüze anlatmak istiyor." + PR +
    "Özel Kalem'in notu kısa: mektup sahibi demiryolu yapmış, uçak yapmış, parti yapmış; dış siyaset yaptığı ilk defa görülüyor." + PR +
    "Demirağ'a randevu verilsin mi?",
    [("Randevu ver. Yarım saat.", pp(-10) + bayrak("t45_mkp_gorusme") + G(1) + gizli(_b("t45_mkp_muhatap"), f"add_to_variable = {{ var = {V} value = 1 }}\n"), 4),
     ("Teşekkür yazısı yeter." + T, "", 8),
     ("Mektubu Hariciye'ye havale et.", pp(5) + G(-1), 4)], YAZ,
    "Mektup Cumhuriyet Arşivi'ndedir (30-1/48-285-2). Demirağ yüz yüze görüşmek istedi, görüşme olmadı. Özel Kalem notu kurgudur." + KAYNAK)

mkp(6745, "İkinci Parti", "1946.1.7", "1946.12.1", DPV + _nb("t45_mkp_sondu"),
    "Demokrat Parti kuruldu. Kamuoyunun aylardır beklediği parti buydu: kurucuları Meclis'ten geliyor, Anadolu'da tanıdıkları var. Millî Kalkınma yola ondan önce çıkmıştı; şimdi kapısından çıkan girenden çok. Kurucularından Hüseyin Avni Ulaş zaten ayrılmıştı." + PR +
    "Parti müfettişlerinin raporu iki satır: muhalif oy tek kapıya gidiyor. Köşkte kuzu hâlâ çevriliyor, sofrada Demokratların ocak açılışları konuşuluyor." + PR +
    "Genel Sekreterlik'te bir hesap yapılıyor. Muhalefet tek parti olursa toplu, iki parti olursa bölünmüş olur. Küçüğe el uzatmak mümkün." + PR +
    "Millî Kalkınma'ya nasıl davranılsın?",
    [("İkisine de aynı mesafe.", "", 7),
     ("Küçüğü yaşat: salon, izin, muhatap.", pp(-15) + rejim(0.02) + G(2), 4),
     ("Bırak erisin. Karşımızda tek hedef olsun.", pp(10) + G(-2), 5)], P + "opposition_party",
    "Ulaş partiden erken ayrıldı, 1946'da Demokrat Parti listesinden Erzurum milletvekili seçildi. Beklenen parti Bayar ve arkadaşlarınınkiydi. Müfettiş raporu ve sofra kurgudur." + KAYNAK)

mkp(6746, "Kendi İçinden", "1946.3.22", "1946.5.10", "",
    "22 Mart 1946, gazeteler. Başlık: “Millî Kalkınma Partisi Kendi İçinden Yıkılıyor.”" + PR +
    "Kurucu Cevat Rıfat Atilhan gazetelere mektup yolladı: Demirağ keyfî idaresi yüzünden 3 Mart tarihli Haysiyet Divanı kararıyla azledilmiş, geçici idare kurulmuş. Aynı gün yedi imzalı ikinci mektup geldi, Demirağ'a bağlılık bildiriyor. İdare kurulu da Atilhan'ı ihraç ettiğini duyurdu. Partide şimdi iki başkan ve birbirini atmış iki idare var." + PR +
    "İki taraf da İstanbul Valiliği'ne başvurdu, ikisi de ötekinden davacı. Vali Ankara'ya soruyor." + PR +
    "Valilik bu kavgada ne yapsın?",
    [("Tüzüğe baksın. Kim haklıysa o." + T, kurum(1), 8),
     ("Karışmasın. Mahkeme yıllarca baksın.", pp(5) + bayrak("t45_mkp_bolundu") + G(-2), 4),
     ("Ulus iki mektubu yan yana bassın.", pp(10) + rejim(-0.02) + G(-1), 4)], E_ + "journalists_speech",
    "İstanbul Valiliği Demirağ'ı haklı buldu, Atilhan üyelikten çıkarıldı (24 Mart 1946). Atilhan 1934'te Millî İnkılâp dergisinde Yahudi düşmanı yayın yapmıştı. Ulaş aynı günlerde Demirağ'ın parti başkanı olacak olgunlukta olmadığını söyledi." + KAYNAK)

mkp(6747, "Saat On Bir", "1946.5.27", "1946.6.25", _nb("t45_sc_bel_gec"),
    "26 Mayıs 1946, belediye seçimi. Demirağ seçim kanununu beğenmediğini Başbakan'a telgrafla bildirmiş, yine de gireceklerini yazmıştı. Başbakanlık memnuniyetle karşılamıştı." + PR +
    "Sandık günü işler karıştı. Millî Kalkınma listesindeki birkaç aday gazetelere yazdı: biz Halk Partiliyiz, bu listede işimiz yok. Saat on birde Demirağ'ın bildirisi geldi: Halk Partililerin müdahalesi yüzünden parti İstanbul'da seçimden çekiliyor. İstanbul'da iki seçmenden biri sandığa gitmedi." + PR +
    "Şimdi cumartesi için miting izni istiyorlar. Dilekçe Sıkıyönetim Komutanlığı'nda." + PR +
    "Mitinge izin çıksın mı?",
    [("İzin yok. Sıkıyönetim var." + T, pp(5) + rejim(-0.02), 8),
     ("İzin ver. Meydanı görelim.", rejim(0.03) + bayrak("t45_mkp_miting") + gizli(var_ust(V, 2), f"add_to_variable = {{ var = {V} value = 1 }}\n", f"add_to_variable = {{ var = {V} value = -1 }}\n"), 4),
     ("Salon toplantısına izin, meydana değil.", rejim(0.01), 5)], PROT,
    "Miting izni çıkmadı. İstanbul'da katılım yüzde 49,6, Ankara'da yüzde 40 oldu. Başbakanlık telgrafa, kanunun eksiklerinin düzeltilmekte olduğu cevabını vermişti." + KAYNAK)

mkp(6748, "Defterler ve Mühürler", "1946.7.25", "1946.9.15", _nb("t45_mkp_sondu"),
    "25 Temmuz 1946. Millî Kalkınma'da ikinci kavga. Karşısındakilerin arasında martta ona bağlılık bildirenler var. Demirağ'ı partiyi keyfî yönetmekle suçlayıp ihraç ettiler; Demirağ da onları ihraç ettiğini ilan etti. İdare heyetinden birkaç üye defterleri ve mühürleri alıp gitti. Vilayet bu defa Demirağ'ı haksız buldu." + PR +
    "Demirağ alındı. Hakkındaki iddialar ispat edilirse yurdu terk edeceğini söyledi. Danıştay'a başvurdu, ardından başkanlığı bıraktığını açıkladı; şimdi partiyi yeniden toplamak istiyor. Yeni idare partiye başka bir ad ve başka bir başkan arıyor." + PR +
    "Toplantı izni valinin masasında. Demirağ'ın toplantısına izin verilsin mi?",
    [("İzin yok. Vilayet kararını verdi." + T, pp(5) + SONDU, 8),
     ("İzin ver. Partiyi o kurdu.", pp(-10) + rejim(0.02) + kader(1), 4),
     ("Danıştay'ı bekle.", kurum(1) + kader(3), 5)], MEC,
    "Valilik toplantıya izin vermedi (Ulus, 13 Ağustos 1946). Yeni idare “Millî Köylü Partisi” adını istedi, başkanlığı Yusuf Hikmet Bayur'a önermeyi kararlaştırdı. Demirağ Nisan 1947'de kongrede yeniden başkan seçildi." + KAYNAK)

# ================================================================ 1947: iki ayrı son
mkp(6749, "Ara Seçim Hesabı", "1947.3.10", "1947.5.1", _b("t45_mkp_ayakta"),
    "6 Nisan 1947'de milletvekili ara seçimi var. Millî Kalkınma Partisi girip girmemeyi tartışıyor. Teşkilat kâğıt üstünde on dokuz ilde: Amasya'dan Zonguldak'a, Urfa'dan Kırklareli'ne. Sandıktaki karşılığı bugüne kadar ölçülmedi." + PR +
    "Köşkte hesap yapılıyor: kaç il, kaç aday, kaç lira. Kuzu yine ocakta. Gazeteler yine aynı lakabı yazıyor, parti yine alınıyor." + PR +
    "Ankara'da başka bir hesap var: küçük parti sandığa girerse muhalif oyun bir kısmını o alır." + PR +
    "Millî Kalkınma'nın seçime girmesi kolaylaştırılsın mı?",
    [("Kolaylaştır: salon, ilan, izin.", pp(-15) + rejim(0.02) + G(1) + DP_BOL, 5),
     ("Karışma.", "", 7),
     ("Zorlaştır. Muhalefet azalsın.", pp(10) + rejim(-0.03) + G(-1) + DP_TOPLA, 3)], GOST,
    "Gerçekte parti merkezi ara seçime girmeme kararı aldı; İstanbul'daki ilçe örgütleri merkezi tanımayıp girdi. On dokuz il, 17 Mayıs 1946 tarihli arşiv belgesindedir. Köşkteki hesap kurgudur." + KAYNAK)

mkp(6750, "Merzifon'dan Dilekçe", "1947.6.28", "1947.8.25", _b("t45_mkp_sondu"),
    "28 Haziran 1947. Millî Kalkınma Partisi'nin Merzifon teşkilatı kendini feshetti. Üyeler toplu hâlde Halk Partisi'ne yazılmak istiyor. Partinin iki hafta önceki ilk genel kongresi hayli tartışmalı geçmişti." + PR +
    "İlçe başkanı dilekçeyi Ankara'ya yolladı, altına kendi notunu düştü: gelenler iki yıldır aleyhimize konuşan adamlardır, ama kalabalıktırlar." + PR +
    "Merzifonlular Halk Partisi'ne alınsın mı?",
    [("Alın. Kapı herkese açık." + T, pop("neutrality", 0.01) + G(-2) + "hidden_effect = { country_event = { id = t45.6753 days = 150 random_days = 60 } }\n", 8),
     ("Tek tek başvursunlar, incelenir.", G(-1) + gizli(var_alt(V, -2), "country_event = { id = t45.6753 days = 240 random_days = 60 }\n"), 5),
     ("Almayın. Muhalefet muhalefette kalsın.", kurum(1) + rejim(0.02), 3)], P + "politician_march",
    "Merzifon teşkilatı 28 Haziran 1947'de kendini feshedip Cumhuriyet Halk Partisi'ne katıldı; ilk genel kongre 11-12 Haziran'da toplanmıştı. İlçe başkanının notu kurgudur. Kaynak: Özacun 2002; Ercivan 2025.")

# ================================================================ 1948-49: seyrelen iki haber
mkp(6751, "Kuzu ile Kokteyl", "1948.3.9", "1948.5.10", "",
    "9 Mart 1948, Yeni Sabah. Millî Kalkınma Partisi idarecileri gazetelere mektup yazdı. Şikâyetleri şu: parti ciddiye alınmıyor, kuzu ziyafetleriyle alay ediliyor." + PR +
    "Savunmaları üç maddedir. Kuzu ziyafeti ananeye ve geleneğe uygundur. İktidar partisinin verdiği kokteyller ve bahçe partileri ise Amerika'da bile yoktur. Üstelik ziyafetin parası milletten değil, parti üyelerinden çıkmaktadır." + PR +
    "Ankara'da mektup elden ele dolaşıyor. Son maddesi en çok Maliye'de okundu." + PR +
    "Bu mektuba karşılık verilecek mi?",
    [("Gülüp geç.", pp(5), 7),
     ("Haklılar. Kokteyller azalsın.", pp(-10) + itibar(1) + kurum(1), 4),
     ("Ulus cevap yazsın: kuzu kimin?", pp(5) + rejim(-0.01) + G(-1), 4)], GOST,
    "Mektup Yeni Sabah'ta 9 Mart 1948'de çıktı; üç savunma oradandır. Ankara'da elden ele dolaşması kurgudur." + KAYNAK)

mkp(6752, "Tasarıdan Bir Nüsha", "1949.8.3", "1949.10.10", "",
    "3 Ağustos 1949. Yeni seçim kanunu tasarısı hazırlanıyor. Demirağ Başbakanlığa yazdı: tasarının bir örneği Millî Kalkınma Partisi'ne de gönderilsin, onların da fikri sorulsun." + PR +
    "Dört yıl önce aynı adam dilekçesine tüzüğün iki nüshasını koymayı unutmuştu. Şimdi kendisi bir nüsha istiyor." + PR +
    "Partinin hâli belli: Meclis'te sandalyesi yok, art arda çıkardığı gazeteler uzun yaşamadı, içinden kavga eksik olmadı. Ama yeni dönemin ilk muhalefet partisi odur ve seçim kanunu en çok muhalefeti ilgilendirir." + PR +
    "Tasarı Millî Kalkınma'ya gönderilsin mi?",
    [("Gönder. Fikirlerini de iste.", pp(-10) + rejim(0.03) + kurum(1), 4),
     ("Cevap verme." + T, "", 8),
     ("Gönder ama fikir sorma.", rejim(0.01), 5)], YAZ,
    "Yazı Cumhuriyet Arşivi'ndedir (30-1/48-285-5, 3 Ağustos 1949). Olumlu ya da olumsuz hiçbir cevap verilmedi. Parti 1948'de Yurdda Kalkınma, Tez Kalkınma ve Öz Kalkınma adlarıyla gazete çıkardı." + KAYNAK)

# ================================================================ Kapanış: yalnız parti sönüp teşkilatı da dağıldıysa (kurgu)
O("t45.6753", "Son Yazı", "Millî Kalkınma Partisi İstanbul Valiliği'ne son yazısını yolladı: genel kurul toplanamıyor, parti kendini feshediyor. Defterler ve mühürler bu defa kimsenin çantasında değil, zarfın içinde." + PR +
  "Demirağ Beşiktaş'taki atölyesine döndü. Gazeteler haberi iç sayfada, iki satırla verdi; biri başlığa yine kuzuyu koydu. Yeni dönemin ilk muhalefet partisi, kendinden sonra kurulanlar büyürken kapanmış oldu." + PR +
  "Dahiliye'de dosya kaldırılıyor. Kapağına ne yazılsın?",
  [("Kapandı. Arşive.", "hidden_effect = {\n\tset_country_flag = t45_mkp_kapandi\n\tclr_country_flag = t45_pt_mkp\n}\n" + DP_TOPLA, 8),
   ("Kapandı. Demirağ'a bir satır: fabrikayı konuşalım.", pp(-10) + itibar(1) + "hidden_effect = {\n\tset_country_flag = t45_mkp_kapandi\n\tset_country_flag = t45_mkp_fabrika\n\tclr_country_flag = t45_pt_mkp\n}\n" + DP_TOPLA, 4)], YAZ,
  {"n": "Bu kapanış kurgudur; bu oyunda parti erken dağıldı. Gerçekte Demirağ 1957'de ölünce genel kurul toplanamadı, parti 22 Mayıs 1958'de münfesih sayıldı. Kaynak: Özacun 2002; Ercivan 2025."})


# ================================================================ Yola giriş (Cüneyt, 2 Ocak: "kuzu partisi yolunu seçme imkanı yok ki")
# Yol, odak ağacının en sağında ve iki odağın arkasındaydı; kaydında o iki odağın ilki bile alınmamıştı. Partiler bölümündeki karar doğrudan açar.
import dsl
YOLSUZ = "".join(_nb("t45_yol_" + y) for y in "aydinlanma demokrat mukaddes turan sosyalist devlet demirag enver hanedan karabekir senato".split())
_ODUL = next(f["odul"] for f in dsl.FOCUS if f["id"] == "T45_yol_demirag")
def yola_karari():   # partiler.py çağırır, bölüm orada kuruluyor
    karar("t45_partiler", "t45_mkp_yola", "Demirağ'la Yürü", "Ülken yönünü Millî Kalkınma Partisi'nin programından alacak. Odak ağacındaki “Ülkü: Göklerin Cumhuriyeti” yolu beklemeden başlar, öteki ülküler kapanır. Köşkten davetiye geldi; zarfın üstünde uçak resmi var.",
      35, "complete_national_focus = T45_yol_demirag\nif = {\n\tlimit = { NOT = { has_country_flag = t45_yol_demirag } }\n" + gir(_ODUL + "hidden_effect = { mark_focus_tree_layout_dirty = yes }\n") + "\n}\n",
      _b("t45_pt_mkp") + YOLSUZ + _TEK + _nb("t45_cunta") + "NOT = { has_completed_focus = T45_degismez_baskan }\n", "date > 1946.1.1\n", bir_kez=True, ai=0)


def hatirlat(no, ad, bas, son, kosul_, metin, secenek):
    O(f"t45.{no}", ad, metin, [(secenek, "", 1)], YAZ)
    S_M.append(f"if = {{\n\tlimit = {{\n{gir(f'date > {bas}' + chr(10) + f'date < {son}' + chr(10) + YOLSUZ + _TEK + _nb('t45_cunta') + _nb('t45_utopya') + kosul_ + _nb(f't45_mkp_{no}'), 2)}\n\t}}\n\tset_country_flag = t45_mkp_{no}\n\tcountry_event = {{ id = t45.{no} days = 1 }}\n}}")


hatirlat(6754, "Açılmamış Dosya", "1945.10.31", "1946.5.25", "NOT = { has_completed_focus = T45_dortlu_takrir }\n",
         "ÖZEL KALEM'DEN HATIRLATMA. Masanda aylardır açılmamış bir dosya duruyor: Meclis." + PR +
         "Memleketin hangi ülküye yürüyeceği bu dosyadan başlar. Odak ağacının üstündeki “Meclis” başlığına bas, “Dörtlü Takrir”i seç. Aydınlanmadan Turan'a, Demokratlardan hanedana kadar bütün yollar onun altındadır; ülkünün kendisi 1946 yazından sonra seçilir." + PR +
         "Dosyaya bakmazsan hükümet yine yürür, yalnız nereye gittiğini başkaları söyler.", "Dosyayı açacağım.")
hatirlat(6755, "Yol Ayrımı", "1946.5.31", "1947.6.1", "",
         "ÖZEL KALEM'DEN HATIRLATMA. Savaştan çıkalı bir yıl oldu. Artık memleketin yönünü seçebilirsin." + PR +
         "Odak ağacının üstündeki “Ülküler” başlığına bas. Adı “Ülkü:” ile başlayan her odak ayrı bir Türkiye'dir ve biri seçilince ötekiler kapanır. Bir ülkü sönük duruyorsa üstündeki odak eksiktir; hepsi “Dörtlü Takrir”den başlar." + PR +
         "Acelesi yok. Seçmeden de hükümet edebilirsin.", "Bakacağım.")
