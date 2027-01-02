"""Karar kategorileri ve kararlar."""
import dsl
from dsl import *
from icerik.sonuc import BAGLA
from icerik.komsu import PANO, KARAR_IZ, bk
from icerik.odaklar import parti
S = "has_global_flag = t45_active"
from icerik.sehir import UST_
kategori("t45_durum", "Memleketin Hâli", UST_[0] + "Batı'nın Güveni: §Y[?TUR.t45_west|0]§! / 100\\nGeçim Sıkıntısı: §Y[?TUR.t45_hard|0]§! / 100\\nÜlküye Yürüyüş: §Y[?TUR.t45_ulku|0]§! / 100" + UST_[1] + "\\n\\nGeçim 70'i geçerse çarşı, 85'i geçerse fabrika karışır.", oncelik=200)
kategori("t45_anlatici", "Anlatıcı", "Olaylar aynı kalır, altındaki not değişir. Seçim oyunun gidişini etkilemez.", oncelik=40)
kategori("t45_ulku_kat", "Ülkü ve Mücadele", "Her görüşün kendi ülküsü, her ülkünün kendi engeli var. Buradaki kararlar yürüyüşü hızlandırır ama bedelsiz değildir.", oncelik=180, gorunur="OR = { " + " ".join(f"has_country_flag = t45_yol_{y}" for y in "aydinlanma demokrat mukaddes turan sosyalist devlet demirag enver hanedan karabekir senato".split()) + " }")
kategori("t45_enver_kat", "Enver Bey mi, Enver Paşa mı?", "Enver Paşa'ya Kayış: §Y[?TUR.t45_pasa|0]§! / 100\\n\\n50'nin altında örgüt sağlam, haber doğru, masa açık. 50'nin üstünde yalnız dağ yolu kalır. Sansür her ay biraz daha iter.", oncelik=170, gorunur="has_country_flag = t45_yol_enver NOT = { has_country_flag = t45_utopya }")
kategori("t45_komsular", "Komşular", "Her komşunun her ay göstergelerine etkisi var.\\n\\n§YSovyetler:§! baskının kaynağı. §YYunanistan:§! iç savaş sürerse ya da komünistler kazanırsa baskı artar. §Yİran:§! Azerbaycan bunalımı sürdükçe baskı artar. §YBulgaristan:§! göç ve sınır. §YSuriye:§! Hatay gerginliği ticareti ve itibarı kemirir. §YIrak:§! antlaşma geçimi rahatlatır. §YKıbrıs ve İngiltere:§! ada gerginleşirse Batı'nın güveni düşer." + PANO, oncelik=150)
kategori("t45_ic", "Ankara", "Hükümetin günlük işleri.", oncelik=120)
kategori("t45_kultur", "Kültür ve Cemiyet", "Kitap, sahne, minder, türkü.", oncelik=100)
kategori("t45_savas", "Vatan Savunması", "Yalnız savaşta.", oncelik=250, gorunur="has_war_with = SOV")

TUM = "kemalist muhafazakar turkcu sol".split()
sil = "".join(f"clr_country_flag = t45_anlati_{t}\n" for t in TUM)
karar("t45_anlatici", "t45_a_tarihci", "Tarihçi anlatsın", "Kahramanlara değil şartlara, niyete değil imkâna bakan ses.", 0, sil, "OR = { " + " ".join(f"has_country_flag = t45_anlati_{t}" for t in TUM) + " }", ai=0)
for t, a, d in [("kemalist", "Atatürkçü anlatsın", "Yarım kalan devrimin sesi."), ("muhafazakar", "Muhafazakâr anlatsın", "Kendi evinde misafir edilenin sesi."), ("turkcu", "Türkçü anlatsın", "Tabutluktan gelen ses."), ("sol", "Sol anlatsın", "Mürettibin, ırgatın, mahpusun sesi.")]:
    karar("t45_anlatici", "t45_a_" + t, a, d, 0, sil + bayrak("t45_anlati_" + t), f"NOT = {{ has_country_flag = t45_anlati_{t} }}", ai=0)

# --- Ülküler: her yola üç karar
PASA = lambda n: dsl._g("pasa", n)
karar("t45_enver_kat", "t45_env_rapor", "Kötü Haberi Getirene Kahve", "Depo memurunu dinle. Çorap eksik, katır eksik, haritada yol yanlış.", 30, PASA(-12) + ulku(2), tekrar=120, ai=5)
karar("t45_enver_kat", "t45_env_nutuk", "Balkondan Nutuk", "Meydan dolu. Haritadaki her şehrin adında alkış kopuyor, mesafelerde kopmuyor.", 20, PASA(14) + ulku(8) + sd(0.03) + subay(6), tekrar=120, ai=2)
CT = lambda n: dsl._g("catlak", n)
karar("t45_kuzey", "t45_k_radyo", "Kısa Dalga: Bakü, Tiflis, Erivan", "Üç dilde haber, aralarda türkü. Spikerlerden biri Ermeni, kimse sormadan işe alındı.", 40, CT(5) + sov(5), kosul_="NOT = { has_country_flag = t45_sovyet_anlasma }", tekrar=180, ai=1)
karar("t45_kuzey", "t45_k_enstitu", "Mülteci Enstitüsü", "Kırımlı bir dilci, Gürcü bir subay, Ukraynalı bir agronom. Ortak dilleri bozuk bir Rusça.", 50, CT(4) + bati(2) + gecim(1), tekrar=240, ai=1)
karar("t45_kuzey", "t45_k_gecit", "Arpaçay'da Gece Geçidi", "Bir tarafa mektup, öteki tarafa gazete. Yakalanan olursa kimse kimseyi tanımıyor. Nedense hep yakalanıyorlar.", 45, "if = {\n\tlimit = { has_country_flag = t45_philby_dustu }\n" + gir(CT(8) + sov(6)) + "\n\telse = {\n" + gir("random_list = {\n\t30 = {\n" + gir(CT(8) + sov(6), 2) + "\n\t}\n\t70 = {\n" + gir(CT(1) + sov(10), 2) + "\n\t}\n}\n", 2) + "\n\t}\n}\n" + "army_experience = 3\n", kosul_=kosul("bati", 40) + "NOT = { has_country_flag = t45_sovyet_anlasma }", tekrar=240, ai=0)
karar("t45_kuzey", "t45_k_dikis", "Komşunun Evi Yanmasın", "Dağılan bir imparatorluğun tozu en yakın komşuya düşer. Moskova'ya sınırdaki kaçakçı listesini ver.", 35, CT(-10) + sov(-9) + bati(-4), tekrar=240, ai=1)
U = {
 "karabekir": [("cirak", "Çırak Yazdır", "Demirci, marangoz, dokumacı. Ustalar önce burun kıvırdı, sonra iki tane istedi.", 35, ulku(6) + gecim(-1), ""), ("yurt", "Bir Yurt Daha", "Van'da eski bir kışla. Camlar takıldı, demirler söküldü.", 50, ulku(9) + gecim(2) + ist(0.02), ""), ("doksan_bir", "Kars'ta Ders", "Öğretmen haritayı duvara değil yere serdi. Çocuklar sınırın üstünde oturuyor.", 45, ulku(8) + sd(0.02) + sov(2), "")],
 "senato": [("kahve", "Resim Çerçeveletmek", "Çerçeveci iki resmi aynı ölçüde kesmedi. Hangisinin büyük olduğu konuşulmuyor.", 35, ulku(6) + pop("democratic", 0.02), ""), ("hukuk", "Hukukçular Gecesi", "Bayur'un evinde on iki kişi, bir daktilo. Maddeler yüksek sesle okunuyor, çay sessizce.", 50, ulku(9) + rejim(0.03), ""), ("bahce", "Erenköy Ziyareti", "Mareşal domatesleri gösterdi. Dönüşte kimse siyaset konuşmadı, herkes ikna olmuştu.", 45, ulku(8) + subay(4) + sd(0.02), "date < 1950.4.10")],
 "enver": [("adas_mektubu", "Adaşlara Mektup", "Zarfın üstünde yalnız “Enver Bey'e” yazıyor. Posta müdürü kırk iki kopya istiyor.", 35, ulku(6) + subay(4), ""), ("mulakat", "Kafkasyalı Göçmenler Evi", "Semaver, dört dil, bir satranç takımı. Harita yok, özellikle yok.", 50, ulku(9) + gecim(1), ""), ("tezgah", "Sütlüce'de Ek Vardiya", "Gece vardiyası havan borusu yapıyor. Komşular gürültüden şikâyetçi.", 50, ulku(7) + "add_equipment_to_stockpile = { type = infantry_equipment_1 amount = 800 producer = TUR }\n" + sov(1), "")],
 "hanedan": [("mevlit", "Kapalı Bir Mevlit", "Aksaray'da bir ev. Gelen çok, konuşan yok. Kapıda bir polis, o da ayakkabılarını çıkardı.", 35, ulku(7), ""), ("kahire", "Kahire'den Davet", "Sarayda bir akşam yemeği. Ev sahibi kendi tahtını da düşünüyor.", 50, ulku(8) + bati(1) + varsa("EGY", opinyon("EGY", "t45_dostluk")), "country_exists = EGY"), ("hatira", "Yaşayanların Defteri", "Rumca, Ermenice, Arapça, Kürtçe, Türkçe. Herkes eski mahallesini kendi diliyle yazıyor. Aynı sokak her dilde başka.", 60, ulku(11) + ist(0.02) + subay(3), "")],
 "aydinlanma": [("gezici_kitaplik", "Eşekli Kütüphane", "Ürgüp'te Mustafa Güzelgöz kitapları eşeğe yükledi. Bir eşek daha gerek.", 35, ulku(6) + ist(0.01), ""), ("egitmen", "Askerden Dönen Eğitmen", "Çavuşluk yapmış köylüyü altı ayda öğretmen yardımcısı yap.", 50, ulku(8) + gecim(1), ""), ("butce", "Bütçeden Enstitüye", "Her kuruşu askerlikten kesiyorsun.", 25, ulku(10) + gecim(3) + sov(2), "")],
 "demokrat": [("miting", "Meydan Mitingi", "Kürsü bir kamyon kasası, mikrofon Almanya'dan.", 35, ulku(6) + pop("democratic", 0.02), ""), ("sandik_gonullusu", "Sandık Gönüllüsü", "Her sandığın başına okuma yazma bilen iki kişi.", 50, ulku(8) + rejim(0.03), ""), ("muhalefete_soz", "Muhalefete Radyo", "Radyoda karşı tarafa da yarım saat ver. Dinlemek zor olacak.", 60, ulku(11) + rejim(0.06) + bati(2), "has_government = democratic")],
 "mukaddes": [("sohbet", "Mecmua Sohbeti", "Fatih'te bir kitapçının arka odası. Çay, tartışma, yine çay.", 35, ulku(6) + pop("democratic", 0.02), ""), ("vakif", "Vakfı Dirilt", "Harap bir imareti aşevine çevir.", 50, ulku(8) + gecim(-3), ""), ("hocayla_profesor", "Hocayla Profesör Aynı Masada", "Akseki ile bir fizikçi, aynı salonda, aynı soruya.", 60, ulku(10) + ist(0.02) + rejim(0.03), "")],
 "turan": [("nutuk", "Üç Mayıs Töreni", "3 Mayıs 1944 yürüyüşünün yıldönümü. Küçük bir tören, uzun bir sessizlik.", 35, ulku(6) + pop("fascism", 0.02), ""), ("mulakat", "Mülteci Derneği", "Kırımlılara, Kazanlılara, Azerbaycanlılara ev ve iş.", 50, ulku(8) + gecim(1) + "add_manpower = 3000\n", ""), ("dag_talimi", "Dağ Talimi", "Gençler Erciyes'te kar altında yürüyor.", 40, ulku(8) + "army_experience = 8\n" + sov(1), "")],
 "sosyalist": [("bildiri", "Gece Bildirisi", "Tekneyle Haliç, yürüyerek Kasımpaşa. Sabah duvarlar konuşacak.", 35, ulku(6) + pop("communism", 0.02) + ist(-0.01), ""), ("sandik", "Dayanışma Sandığı", "Mahpus ailelerine ve grevciye. Kasada hep bir kişi fazla.", 50, ulku(8) + gecim(-2), ""), ("bagimsiz", "Moskova'ya Açık Mektup", "“Kars'ın işçisi de Türkiye'nin işçisidir.”", 60, ulku(11) + sov(4) + bati(2) + pop("communism", 0.02), "")],
 "demirag": [("ucus_gosterisi", "Yeşilköy'de Uçuş Günü", "Demirağ'ın gök okulunun talebeleri alçaktan geçiyor. Kalabalığın kafası hep yukarıda.", 35, ulku(6) + pop("democratic", 0.02), ""), ("ortaklik", "Anadolu Sermayesi", "Kayseri'den, Adana'dan, Sivas'tan ortak. Devlet değil, hisse.", 50, ulku(8) + gecim(-2), ""), ("dogulu_talebe", "Bağdat'tan, Tahran'dan Talebe", "Yurt, yol parası, bir de Türkçe kursu.", 60, ulku(10) + bati(-1) + varsa("IRQ", opinyon("IRQ", "t45_yardim")), "")],
 "devlet": [("teftis", "Umumî Müfettişlik", "Ankara'dan habersiz bir müfettiş, habersiz bir kasabada.", 35, ulku(6) + rejim(-0.03) + gecim(-1), ""), ("gecit", "Cumhuriyet Bayramı Geçidi", "Yağmur da yağsa kıta bozulmayacak.", 50, ulku(7) + sd(0.02), ""), ("sanayi_hamlesi", "Fabrika Kurdelesi", "Bir kurdele, bir makas, üç yüz iş.", 80, ulku(10) + bina(348, "industrial_complex") + gecim(2), "")],
}
for y, l in U.items():
    for k, a, d, b, e, ko in l:
        karar("t45_ulku_kat", f"t45_u_{y}_{k}", a, d, b, e, f"has_country_flag = t45_yol_{y}\nNOT = {{ has_country_flag = t45_utopya }}", ko, tekrar=150, ai=3)

# --- Komşular
V = lambda t: f"country_exists = {t}"
N = [
 ("moskova_elci", "Moskova'ya Elçi", "Sarper'in çantasında bu kez şeker ve tütün listesi var.", 40, sov(-7) + bati(-3), "NOT = { has_war_with = SOV }", "", 240),
 ("londra_elci", "Londra'yla Kurmay Görüşmesi", "1939 ittifakının maddelerini birlikte yeniden okumak.", 35, bati(5) + sov(1), V("ENG"), "NOT = { has_country_flag = t45_kibris_gerginligi }", 240),
 ("vasington", "Washington'da Bir Yemek", "Büyükelçi Feridun Cemal Erkin'in masasında üç senatör.", 45, bati(6) + sov(1), V("USA"), "", 240),
 ("yunan_silah", "Atina'ya Silah", "Depodaki eski mavzerler Epir'de işe yarar.", 30, "GRE = { add_equipment_to_stockpile = { type = infantry_equipment_1 amount = 1500 producer = TUR } }\nadd_equipment_to_stockpile = { type = infantry_equipment_1 amount = -1500 }\n" + bati(4), V("GRE") + "\nGRE = { has_civil_war = yes has_government = democratic }", "", 150),
 ("yunan_bugday", "Kurtuluş Vapuru Yeniden", "1941'deki gibi, buğday yüklü. Her iki tarafın çocuğuna.", 40, gecim(2) + bati(3) + ist(0.03) + varsa("GRE", opinyon("GRE", "t45_yardim")), V("GRE") + "\nGRE = { has_civil_war = yes }", "", 300),
 ("batitrakya", "Batı Trakya Dosyası", "Gümülcine'deki okulların öğretmeni, kitabı, çatısı.", 30, ist(0.02) + sd(0.02), V("GRE"), "", 300),
 ("sam_hatay", "Şam'la Sessiz Anlaşma", "Hatay'ı konuşmadan Hatay'ı çözmek: haritalar okulda kalsın, kamyonlar geçsin.", 60, "clr_country_flag = t45_hatay_gerginligi\n" + bayrak("t45_suriye_ticareti") + bati(2) + "SYR = { add_opinion_modifier = { target = TUR modifier = t45_dostluk } }\n", V("SYR") + "\nhas_country_flag = t45_hatay_gerginligi", "", 0),
 ("bagdat", "Dicle ve Petrol", "Musul'dan boru hattı payı, Dicle'den su ölçümü.", 50, gecim(-5) + varsa("IRQ", opinyon("IRQ", "t45_dostluk")), V("IRQ") + "\nhas_country_flag = t45_irak_antlasmasi", "", 365),
 ("abadan", "Abadan'dan Geceleyin", "Musaddık'ın adamları fiyatı üzüm üstünden yazıyor. Kamyonlar Ağrı'da soğuktan duruyor, şoförler motoru battaniyeyle örtüyor.", 40, gecim(-5) + bati(-4) + varsa("PER", opinyon("PER", "t45_yardim")), V("PER") + "\nhas_country_flag = t45_musaddik_dost", "", 200),
 ("musaddik_ziyaret", "Musaddık Ankara'da", "Meclis kürsüsüne sandalye kondu, ayakta uzun konuşamıyor. Otuz dakika söylemişti, iki saat oldu.", 60, ulku(5) + sd(0.02) + bati(-5) + rejim(0.03), V("PER") + "\nhas_country_flag = t45_musaddik_yasadi", "", 0),
 ("balkan_kurmay", "Üç Kurmay, Bir Harita", "Türk, Yunan ve Yugoslav subayı aynı haritaya eğildi. Makedonya'ya gelince üçü birden doğruldu.", 45, sov(-4) + "army_experience = 5\n" + varsa("YUG", opinyon("YUG", "t45_yardim")) + varsa("GRE", opinyon("GRE", "t45_yardim")), "has_country_flag = t45_balkan_pakti", "", 300),
 ("tahran", "Tahran'a Destek", "Birleşmiş Milletler'de İran'ın şikâyetine arka çıkmak.", 45, sov(2) + bati(5) + varsa("PER", opinyon("PER", "t45_yardim")), V("PER") + "\nhas_global_flag = t45_iran_bunalimi", "", 200),
 ("tebriz_radyo", "Tebriz'e Türkü", "Ankara Radyosu kısa dalgadan Tebriz'e Azerbaycan türküleri çalıyor. Siyaset yok. Sözde yok.", 30, pop("fascism", 0.01) + sov(2) + ulku(2), "has_global_flag = t45_iran_bunalimi", "", 200),
 ("sofya", "Kırcaali Konsolosluğu", "Bulgaristan'daki Türklerin okulları devletleştirildi. Dosya kalınlaşıyor.", 35, ist(0.02) + sov(1) + varsa("BUL", opinyon("BUL", "t45_gerginlik")), V("BUL"), "", 300),
 ("gocmen_evi", "Göçmen Evleri", "Trakya'da sıra sıra, tek katlı, beyaz badanalı.", 60, gecim(-5) + "clr_country_flag = t45_gocmen_kabul\n" + ist(0.03), "has_country_flag = t45_gocmen_kabul", "", 0),
 ("kibris_yatistir", "Kıbrıs'ta Sükûnet", "Lefkoşa'ya öğretmen ve kitap. Ankara'da mitinge izin yok.", 50, "clr_country_flag = t45_kibris_gerginligi\n" + bati(4) + sd(-0.03), "has_country_flag = t45_kibris_gerginligi", "", 0),
 ("ege_kapisi", "Dağdakilerin Yaralıları", "Ege kıyısına gece bir kayık. İçinde üç yaralı, bir hemşire. Karar senin.", 20, ist(0.02) + bati(-3) + pop("communism", 0.01), "has_country_flag = t45_ege_kapisi\n" + V("GRE"), "", 200),
]
for k, a, d, b, e, g, ko, t in N: karar("t45_komsular", "t45_n_" + k, a, d, b, e + (bk(*KARAR_IZ[k]) if k in KARAR_IZ else ""), g, ko, tekrar=t, bir_kez=(t == 0), ai=2)

# --- Ankara
YARA = """if = {
	limit = { has_idea = t45_ic_yara }
	remove_ideas = t45_ic_yara
	add_ideas = t45_ic_yara_2
	else = { add_ideas = t45_ic_yara }
}
hidden_effect = { country_event = { id = t45.170 days = 300 } }
"""
I = [
 ("bugday", "Ofis Buğdayı Piyasaya", "Toprak Mahsulleri Ofisi'nin ambarları açılıyor.", 50, gecim(-7), "", "", 180),
 ("komur", "Zonguldak'tan Kömür Treni", "Ankara'nın sobalarına, hastanelere, fırınlara.", 35, gecim(-4), "", "", 180),
 ("af", "Basın Affı", "Kapatılan gazetelerin mühürleri sökülüyor.", 60, rejim(0.08) + bati(4) + fikir_sil("t45_sansur"), "", "", 365),
 ("sikiyonetim", "Sıkıyönetimi Uzat", "Altı ay daha. Hep altı ay daha.", 25, rejim(-0.1) + bati(-4) + fikir_ekle("t45_sansur") + ist(0.03), "NOT = { has_idea = t45_sansur }", "", 365),
 ("altin", "Merkez Bankası Altını", "Savaştan biriken iki yüz küsur ton. Birazını boz.", 30, gecim(-8) + bati(-2) + ist(-0.02), "", "", 540),
 ("karneye_son", "Karneye Son", "Son karne defteri bir müzeye.", 70, fikir_sil("t45_karneli_yillar") + ist(0.04) + gecim(-3), "has_idea = t45_karneli_yillar", kosul("gecim", 45, False), 0),
 ("dis_gucler", "Suçu Dışarıda Ara", "Radyo her akşam aynı cümleyi kuruyor: arkasında dış güçler var. Bir süre işe yarıyor.", 15, ist(0.06) + pp(20) + "country_event = { id = t45.47 days = 200 }\n", "", "", 365),
 ("takas", "Romanya'yla Takas", "Pamuk ver, petrol al. Moskova bilecek.", 30, gecim(-4) + sov(-2) + bati(-2), "", "", 300),
 ("jest_moskova", "Moskova'ya Jest: Türkçüleri Topla", "1944'te denenmişti. Kremlin bir akşam daha sakin olur. Hücredeki ise bunu ömür boyu unutmaz.", 40, sov(-12) + pop("fascism", -0.04) + rejim(-0.06) + YARA, "NOT = { has_government = fascism }\nNOT = { has_country_flag = t45_yol_turan }", "", 0),
 ("jest_vasington", "Washington'a Jest: Solu Topla", "Büyükelçilik listeyi istemedi. İstemesine de gerek kalmadı.", 40, bati(9) + pop("communism", -0.04) + rejim(-0.06) + YARA, "NOT = { has_government = communism }\nNOT = { has_country_flag = t45_yol_sosyalist }", "", 0),
 ("subay_lojman", "Subay Lojmanları", "Ankara'da ve Erzurum'da sıra sıra taş ev. Anahtarı bir yüzbaşının eşi teslim alıyor.", 60, subay(-14) + gecim(3), "", "", 365),
]
# Kararın sonucunu haftalar sonra anlatan olay (icerik/sonuc.py, BAGLA)
def sonlu(id, e):
    if id not in BAGLA: return e
    o, gun = BAGLA[id]
    return f"{e.rstrip()}\nhidden_effect = {{ country_event = {{ id = {o} days = {gun} }} }}"


for k, a, d, b, e, g, ko, t in I: karar("t45_ic", "t45_i_" + k, a, d, b, sonlu("t45_i_" + k, e), g, ko, tekrar=t, bir_kez=(t == 0), ai=3)

# --- Kültür
C = [
 ("roman_yarismasi", "CHP Roman ve Sanat Mükâfatı", "1942'de birinciliği Sinekli Bakkal almıştı. Bu yıl jüri birbirine girdi.", 30, ist(0.02) + pp(5), "", "", 365),
 ("sergi", "Yurdu Gezen Ressamlar", "On ressam, on il, bir aylık yolluk. Bedri Rahmi bavula önce yazmaları koydu.", 30, ist(0.03), "", "", 365),
 ("plak", "Derleme Gezisi", "Sarısözen'in ekibi bu kez Artvin'e. Plak makinesi katır sırtında.", 30, ist(0.02) + ulku(1), "", "", 300),
 ("gures", "Kırkpınar Yağlısı", "Edirne'de ağa seçildi, başpehlivan kim?", 25, sd(0.02) + ist(0.01), "", "", 365),
 ("besiktas_hurkus", "Hürkuş'un Uçağı", "Borcunu kapat, uçağı uçsun.", 50, "air_experience = 15\n" + ist(0.01), "", "", 540),
 ("markopasa_iade", "Markopaşa'yı Serbest Bırak", "Kapağında sen varsın. Burnun biraz büyük çizilmiş.", 30, rejim(0.05) + ist(0.03), "has_country_flag = t45_markopasa", "", 365),
 ("dogan_kardes", "Doğan Kardeş", "Kazım Taşkent'in oğlunun adını taşıyan çocuk dergisi. Vedat Nedim Tör her sayıyı elden geçiriyor.", 25, ist(0.02) + "add_tech_bonus = { name = t45_tercume bonus = 0.15 uses = 1 category = industry }\n", "", "", 365),
 ("fetih", "Fethin 500. Yılı", "1953 yaklaşıyor. Surlar onarılsın mı, top da dökülsün mü?", 60, ist(0.05) + sd(0.04) + bati(-1), "date > 1952.6.1", "", 0),
]
for k, a, d, b, e, g, ko, t in C: karar("t45_kultur", "t45_c_" + k, a, d, b, sonlu("t45_c_" + k, e), g, ko, tekrar=t, bir_kez=(t == 0), ai=2)

# --- Savaş
karar("t45_savas", "t45_s_bm", "Birleşmiş Milletler'e Başvur", "Güvenlik Konseyi'nde Sovyet sandalyesi dolu. Yine de konuş.", 30, bati(8) + sd(0.05), tekrar=90, ai=10)
karar("t45_savas", "t45_s_gerilla", "Dağlara Çekilenler", "Toros planı yürürlükte.", 40, "add_manpower = 25000\nadd_equipment_to_stockpile = { type = infantry_equipment_1 amount = 2000 producer = TUR }\n", tekrar=120, ai=10)
karar("t45_savas", "t45_s_hava_koprusu", "Ankara Hava Köprüsü", "Kıbrıs'tan, Girit'ten, durmadan.", 50, "add_equipment_to_stockpile = { type = infantry_equipment_2 amount = 4000 producer = USA }\nadd_equipment_to_stockpile = { type = support_equipment_1 amount = 300 producer = USA }\n", kosul_=kosul("bati", 50), tekrar=90, ai=10)
karar("t45_savas", "t45_s_ateskes", "Ateşkes İste", "Kars ve çevresi gidecek. Ankara kalacak. Bunu imzalayanı tarih nasıl anar, biliyorsun.", 100, "SOV = { transfer_state = KARS_ID }\nwhite_peace = SOV\n" + bayrak("t45_kars_verildi") + bayrak("t45_sovyet_anlasma") + sov(-60) + ist(-0.25) + sd(-0.2), kosul_="surrender_progress > 0.25", bir_kez=True, ai=5)
karar("t45_savas", "t45_s_zafer", "Erzurum Tutuldu", "Altı aydır bir adım ilerleyemediler. Moskova'da da sayı sayan biri var.", 50, "white_peace = SOV\n" + sov(-70) + bati(15) + ist(0.15) + sd(0.1) + pp(200) + ulku(10), kosul_="owns_state = KARS_ID\nhas_full_control_of_state = KARS_ID\nhas_war_with = SOV\nsurrender_progress < 0.05\nNOT = { has_country_flag = { flag = t45_f_savas days < 180 } }", bir_kez=True, ai=10)
karar("t45_ic", "t45_i_tektip", "Tek Tip Kamyon", "Yirmi sekiz marka üçe insin. Ustalar kursa, hurdalar Kırıkkale'ye. Bir yüzbaşı “Koalisyon”u vermemek için dilekçe yazdı.", 60, "army_experience = -5\n" + borc(4), "has_idea = t45_yedek_parca\n", bir_kez=True, ai=5, sure=300, bitince=fikir_sil("t45_yedek_parca") + "army_experience = 15\n" + subay(-4))
