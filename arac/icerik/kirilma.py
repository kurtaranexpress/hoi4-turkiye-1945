"""Kırılma anları: kışla, "şal", sandık sistemi, tasfiyelerin bedeli ve 1950-53 arası.

Sahnelerin çoğu belge değil tanıklıktır; metinler bu yüzden "anlatılır" der."""
from dsl import *
from icerik.odaklar import iktidar, parti
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC, PROT, INONU, durust_secim

fikir("t45_koalisyon", "Nispi Meclis", "Kimse tek başına karar alamıyor. Kanunlar geç çıkıyor, ama çıkınca herkesin imzasını taşıyor.", "generic_democratic_opposition", "stability_factor = 0.08\npolitical_power_factor = -0.15\ndrift_defence_factor = 0.2")
fikir("t45_ezici_cogunluk", "Ezici Çoğunluk", "Oyların yarısından biraz fazlası, sandalyelerin neredeyse hepsi. Meclis artık hayır demiyor. Çoğunluğun Sarhoşluğu odağı bunu dizginler.", "generic_pp_unity_bonus", "political_power_factor = 0.15\nstability_factor = -0.06\ndemocratic_drift = -0.02")
fikir("t45_cunta_ruhu", "Komite Yönetimi", "Radyoda marş, köşe başında nöbetçi, duvarda bir söz: en kısa zamanda seçim.", "generic_oppression", "political_power_factor = 0.15\nstability_factor = -0.15\narmy_org_factor = 0.05\ntrade_opinion_factor = -0.15")
fikir("t45_ic_yara", "Kapanmayan Yara", "Bir başkente jest olsun diye içeri atılanlar bu ülkenin çocuklarıydı. Mektupları hâlâ geliyor.", "generic_purge", "stability_factor = -0.05\nresearch_speed_factor = -0.03")
fikir("t45_ic_yara_2", "İki Yanlı Yara", "Önce birileri, sonra ötekiler. Artık kimse yarın sıranın kime geleceğini bilmiyor.", "generic_purge", "stability_factor = -0.1\nresearch_speed_factor = -0.06\npolitical_power_factor = -0.05")
fikir("t45_moral_1", "Küçük Bir Sevinç", "Birkaç ay yeter.", "generic_morale_bonus", "stability_factor = 0.02")
fikir("t45_moral_2", "İyi Haber", "Kahvede konuşulan şey bu kez güzel.", "generic_morale_bonus", "stability_factor = 0.04")

# ============ KIŞLA ============
O("t45.150", "Kapalı Perdeler", "Ankara'da bir salon, akşam, perdeler çekik. Binbaşılar ve yarbaylar: Seyfi Kurtbek, Necip San, Cemal Yıldırım, Kenan Esengin. Masada harita yok, bordro var. Bir binbaşının maaşıyla bir kat elbisenin fiyatı yan yana yazılmış.\\n\\nBaşlarına geçecek bir general arıyorlar. Adı en çok geçen Fahri Belen.", [
    ("Maaş, lojman, yeni talim. Dertlerini çöz.", subay(-22) + gecim(4) + pp(-40), 12),
    ("Hepsini ayrı garnizonlara dağıt.", subay(-12) + "army_experience = -15\n" + ist(-0.02), 7),
    ("Dinle, not al, bekle.", subay(8) + pp(40), 4)], P + "turkish_soldiers", {
    "n": "Darbe fikri gökten düşmez; bordrodan, terfi sırasından ve yakılmış oy pusulasından süzülür. Aynı masada oturanların her biri başka bir dertten geldi. Ordu tek bir adam değildir.",
    "k": "Ordu siyasetin dışında kalsın diye üniformayı çıkaran bir kurucunun mirası, kapalı bir perdenin arkasında tartışılıyor.",
    "m": "Milletin oyunu koruyacaklarını söylüyorlar. Milletin oyunu tüfek korumaya başlarsa, sonunu kimse bilemez.",
    "t": "Genç subayın derdi maaş değil, başsızlıktı. Ama baş ararken kimin başı olduğuna bakmak gerekir.",
    "s": "Subayın maaşı az, erin hiç yok. Salonda erin adı geçmedi."})
O("t45.151", "Radyoda Yabancı Bir Ses", "Saat 05.20. Ankara Radyosu'nun açılışında tanımadığın bir ses var. Genelkurmay'ın telefonu meşgul. Harbiye'den çıkan iki bölük köprüde durmuş, kendi komutanlarının emrini bekliyor.", [
    ("Köprüye kendin git.", subay(-55) + "army_experience = -20\n" + ist(-0.06) + rejim(0.05), 12, "has_stability > 0.45"),
    ("Silah bırakana af, bırakmayana mahkeme.", subay(-40) + "army_experience = -30\n" + ist(-0.12) + pp(-100), 8),
    ("Direnme. Yönetimi komite alsın.", iktidar("neutrality", "belen_l", False) + parti("neutrality", "cunta") + bayrak("t45_cunta") + fikir_sil("t45_milli_sef") + fikir_sil("t45_hileli_sandik") + fikir_ekle("t45_cunta_ruhu") + "set_variable = { t45_subay = 30 }\n" + rejim(-0.3) + bati(-12) + sov(4) + "hidden_effect = { country_event = { id = t45.152 days = 365 } }\n", 2)], P + "turkish_soldiers", {
    "n": "Bir darbenin kaderini çoğu zaman tankların sayısı değil, kararsız bekleyenlerin kime selam vereceği belirler. O yüzden sabahın ilk saati, sonraki on yıldan uzundur."})
O("t45.152", "“En Kısa Zamanda”", "Bir yıl doldu. Duvardaki “en kısa zamanda seçim” yazısının boyası soldu. Albaylardan biri kışlaya dönmek istiyor, öteki “daha işimiz bitmedi” diyor. İkisi de kendini vatansever sayıyor.", [
    ("Kışlaya dön, sandığı kur.", "clr_country_flag = t45_cunta\n" + fikir_sil("t45_cunta_ruhu") + parti("neutrality", "chp") + subay(-25) + rejim(0.4) + bati(12) + bayrak("t45_serbest_secim") + durust_secim(), 10),
    ("Bir yıl daha.", ist(-0.08) + bati(-8) + subay(15) + pop("democratic", 0.06) + "hidden_effect = { country_event = { id = t45.152 days = 365 } }\n", 4)], P + "turkish_soldiers", {
    "n": "Gelirken verilen söz ile giderken ödenen bedel arasındaki farka askerî yönetim denir."})

# ============ ŞAL ============
O("t45.153", "Hürriyetin Üstüne Şal", "30 Mayıs 1946. Nihat Erim Ulus'ta yazdı: gerekirse hürriyetin üstüne geçici olarak bir şal örtülebilir. Demokratlar dört gün önceki belediye seçimine girmemişti. Erim'in günlüğüne göre İnönü de deneme tutmazsa birkaç yıl eski usule dönmekten söz ediyor.", [
    ("Yazı yazıda kalsın. Seçim öne alınsın.", rejim(0.03) + bati(2), 14),
    ("Şalı ört. Çok partili hayat askıya alınsın.", bayrak("t45_sal") + rejim(-0.3) + bati(-12) + sov(2) + subay(10) + pop("democratic", 0.05) + ist(-0.04) + pp(120) + "hidden_effect = { country_event = { id = t45.154 days = 480 } }\n", 1),
    ("Muhalefet partinin içinde olsun. Müstakil bir grup, gerçek bir tartışma.", rejim(0.08) + pop("neutrality", 0.05) + pop("democratic", -0.05) + pp(-60) + bati(-2), 2)], YAZ, {
    "n": "Geriye bakınca her şey sandığa doğru yürüyormuş gibi görünür. O yaz kimse bunu bilmiyordu. Denemeyi başlatanın elinde denemeyi bitirme yetkisi de vardı.",
    "k": "Devrimi korumak için hürriyeti örtmek. Cümlenin iki yarısı da samimi olabilir; tehlikesi de burada.",
    "m": "Örtüyü milletin başından zorla alanlar, şimdi hürriyetin üstüne örtmek istiyor.",
    "t": "Şalın altında kimin nefessiz kaldığını 1944'te tabutlukta öğrendik.",
    "s": "Soldakilerin üstünde o şal yirmi yıldır duruyor. Şimdi sahiplerine dar geldi."})
O("t45.154", "Şal Ağırlaştı", "Geçici dedikleri on altı ay oldu. Halkevlerinde salonlar boş, kahvede radyo açılınca konuşma kesiliyor. Washington'dan gelen nota nazik: “Seçim takviminizi öğrenmekten memnun oluruz.”", [
    ("Kaldır. Sandık gelsin.", "clr_country_flag = t45_sal\n" + rejim(0.25) + bati(10) + ist(0.04) + subay(-10) + olay("t45.155", 60), 12),
    ("Kalsın. Alışan alıştı.", rejim(-0.2) + bati(-12) + subay(15) + pop("democratic", 0.06) + pop("communism", 0.02) + pp(80) + "hidden_effect = { country_event = { id = t45.154 days = 480 } }\n", 2)], MEC, {
    "n": "Geçici tedbirlerin en kalıcı yanı, kaldırmak için hep daha iyi bir gün beklenmesidir."})
O("t45.155", "Geciken Sandık", "Bir yıl önce “hazır değiliz” denmişti. Şimdi muhalefet hazır, memur hazır, jandarma da hazır. Bu üç hazırlık aynı şey için değil.", [
    ("Gizli oy, açık sayım.", bayrak("t45_serbest_secim") + rejim(0.25) + bati(12) + subay(-15) + durust_secim(), 8),
    ("Açık oy, gizli sayım.", fikir_ekle("t45_hileli_sandik") + rejim(-0.12) + bati(-8) + subay(18) + pp(75), 8),
    ("Biraz daha bekleyelim.", rejim(-0.15) + ist(-0.06) + bati(-8) + subay(12) + pop("democratic", 0.05) + "hidden_effect = { country_event = { id = t45.155 days = 365 } }\n", 1)], E_ + "election_vote", {
    "n": "Ertelenen seçim ertelenen seçimdir; aynı seçim değildir. Aradaki yılda herkes bir şey öğrenmiştir."})

# ============ PARTİNİN ADI, 1946 YARASI ============
O("t45.156", "Doğan Güneş mi, Demokrat mı?", "Yeni partinin adı için “Doğan Güneş” de konuşuluyor. Anlatılana göre sofradaki genç bir kadın ötekini savundu: demokrat kelimesi her dilde var.", [
    ("Demokrat Parti.", parti("democratic", "dp") + bati(1), 14),
    ("Doğan Güneş Partisi.", bayrak("t45_ad_dogangunes") + parti("democratic", "dg") + ist(0.01) + pop("democratic", 0.01), 2)], P + "opposition_party")
O("t45.157", "Demirkırat", "Köy kahvesinde “demokrat” kelimesi dile yatmadı, “Demirkırat” oldu. Artık partinin bir atı var. At şahlanıyor, programı okuyan az, ata bakan çok.", [
    ("Afişe atı koyun.", pop("democratic", 0.03), 10), ("Kelimeyi doğru öğretelim.", rejim(0.02) + pp(-10), 3)], GOST)
O("t45.158", "Köprüdeki Bayrak", "Bayar'ın konvoyu Edirne'ye giriyor. Köprünün üstüne boydan boya bir Türk bayrağı serilmiş: geçen çiğneyecek, çiğneyen ertesi gün manşet olacak. Anlatılana göre Bayar arabadan indi, baktı, kavga çıkarmadan geri döndü.", [
    ("Serenleri bul, vali hesap versin.", rejim(0.06) + pp(-35) + subay(-3), 5), ("Kimse bir şey görmedi.", pop("democratic", 0.03) + rejim(-0.03) + subay(3), 10)], GOST, {
    "n": "Bir köprü, bir bayrak, bir araba. Seçimin nasıl geçeceğini bu üçüne bakarak anlayabilirdin."})
O("t45.159", "Dolabın Arkası", "Oy tutanakları adliyede kilitli bir dolaba kondu. Anahtar hâkimde. Soma'da görev yapan bir yargı mensubunun yıllar sonra anlattığına göre dolabın arkası kontrplaktı.", [
    ("Dolabı açtır, tutanakları yeniden say.", rejim(0.08) + pp(-80) + subay(-8) + bati(3), 3), ("Dolap kilitliydi. Nokta.", ist(-0.02) + subay(6), 12)], YAZ)
O("t45.160", "Bizi Sayın", "Parti kapısında köylüler. Bir daha sandığa gitmeyeceklerini söylüyorlar. “Oyumuzu saymadınız, bizi sayın,” diyor en yaşlıları. Arkasında duran kadınlar başlarıyla onaylıyor.\\n\\nDemokratlar Meclis'e girip girmemeyi tartışıyor.", [
    ("Girsinler. Sözün yeri kürsü.", rejim(0.04) + pop("democratic", 0.02), 12),
    ("Meclis'i tanımayalım, halka dönelim.", ulku(12) + ist(-0.07) + pop("democratic", 0.06) + rejim(-0.05) + subay(10) + "hidden_effect = { country_event = { id = t45.165 days = 120 } }\n", 4, "has_country_flag = t45_yol_demokrat"),
    ("Köylüleri dağıtın.", ist(-0.04) + rejim(-0.05) + subay(6) + pop("democratic", 0.04), 2)], GOST, {
    "n": "Sayılmak istemek, seçmekten eski bir arzudur. Devlet yüzyıllarca köylüyü vergi ve asker için saymıştı. Köylü ilk kez başka bir şey için sayılmak istiyordu.",
    "k": "Cumhuriyet köylüyü yurttaş yapacağına söz vermişti. Köylü kapıya dayandı ve sözü hatırlattı.",
    "m": "Bu cümleyi hiçbir avukat yazamazdı.",
    "t": "Sayıdan önce şahsiyet gelir. O gün şahsiyet köylüdeydi.",
    "s": "Jandarmanın dövdüğü adam jandarmaya değil, partiye geldi. Kendi partisi olsaydı ona giderdi."})
O("t45.165", "Meydanda Kış", "Dört aydır Meclis yerine meydan. İlk ay elli bin kişi, bu hafta dokuz bin. Kürsüdeki yağmurdan söz edip espri yapıyor, gülen az. Valilik her gece iki evi basıyor.", [
    ("Meclis'e dönelim, yara izimizle.", ulku(4) + rejim(0.08) + ist(0.04) + subay(-5), 8),
    ("Meydan boşalmayacak.", ulku(12) + ist(-0.08) + gecim(4) + subay(8) + bati(-3), 4)], GOST)
O("t45.161", "Topuklu Ayakkabı", "Bütçe görüşmesi. Başbakan Peker, Menderes'e “psikopat” anlamına gelen bir söz söyledi. Demokratlar salonu terk etti. Anlatılana göre dinleyici locasında öğretmen Nuriye Hanım ayakkabısını çıkarmıştı, zor tuttular.", [
    ("Peker sözünü geri alsın.", rejim(0.08) + pp(-40) + bati(2), 5), ("Kürsü hürdür, loca değildir.", rejim(-0.06) + pop("democratic", 0.03) + pp(20), 10)], MEC)
O("t45.163", "İki İş Adamı", "Gazetelerin yazmadığı bir arabuluculuk: Halk Partili Vehbi Koç ile Demokratlara yakın Avunduk, iki partinin arasını yumuşatmaya çalışıyor. Ticaret için kavga pahalı, barış ucuz.", [
    ("Masayı onlar kursun.", rejim(0.05) + gecim(-3), 11), ("Siyaset tüccar işi değil.", pp(25), 4)], P + "industry")
O("t45.162", "Beyaz Tren'de Bayılan Konuk", "İnönü yurt gezisinde muhalefeti de sofrasına çağırdı. Anlatılana göre Demokrat Nuri Özsan heyecandan bayıldı. Kolonya getirildi, çorba soğudu, kimse gülmedi.", [
    ("Çorbayı ısıtın.", rejim(0.05) + ist(0.02), 10)], P + "inonu_diplomacy", {
    "n": "İki partinin aynı sofraya oturması bugün fotoğraf konusudur. O gün bir bedenin kaldıramayacağı kadar yeniydi."})
O("t45.174", "Kurultay: Sağa mı?", "Kasım 1947. Halk Partisi Kurultayı'nda din dersi, devletçilik ve enstitüler tartışılıyor. Kürsüdekilerin çoğu aynı şeyi söylüyor: oy sağa kaydı, biz de kayalım. Arka sırada bir enstitü müdürü not alıyor, kalemi kâğıdı deliyor.", [
    ("Kayalım. (Tarihî)", pop("neutrality", -0.04) + pop("democratic", 0.02) + ist(0.02) + pp(40), 12),
    ("Kendi yerimizde kalalım, daha iyi anlatalım.", pop("neutrality", 0.02) + pp(-50) + "if = {\n\tlimit = { has_country_flag = t45_yol_aydinlanma }\n" + gir(ulku(8)) + "\n}\n", 4),
    ("Sola açılalım: işçi, köylü, sendika.", pop("neutrality", 0.01) + pop("communism", -0.02) + gecim(-3) + bati(-4) + ist(-0.02), 1)], MEC, {
    "n": "Rakibinin sözünü söyleyen parti, seçmene rakibini hatırlatır. Kendi tabanını kaybeder, ötekininkini kazanamaz."})
O("t45.173", "Seçmeli Din Dersi", "Şubat 1949. İlkokulun son iki sınıfına, velinin isteğiyle, program dışı din dersi geliyor. Köyde bir öğretmen listeyi okuyor: sınıfın tamamı yazılmış.", [
    ("Ders başlasın.", ist(0.03) + pop("democratic", -0.01), 12), ("Hocayı da, kitabı da üniversite yetiştirsin.", ist(0.02) + gecim(1) + pp(-25) + rejim(0.02), 6), ("Vazgeçelim.", ist(-0.03) + pop("democratic", 0.03), 1)], E_ + "generic_read_write", {
    "n": "Yirmi yıl önce kaldırılan ders, yirmi yıl önce kaldıran partinin eliyle döndü. Seçimin gücü budur: daha yapılmadan kanun değiştirir."})

# ============ SANDIK SİSTEMİ VE 1950 ============
O("t45.164", "Kazanan Her Şeyi Alır mı?", "Seçim kanunu Meclis'te. Gizli oy ve hâkim teminatı tamam, bir soru açık kaldı. Çoğunluk sisteminde bir ilde en çok oyu alan, o ilin bütün sandalyelerini alıyor. Nispi temsilde herkes oyu kadar.\\n\\nNihat Erim çoğunlukta ısrarlı. Gelecek mayısta hangi tarafta olacağını kimse bilmiyor.", [
    ("Çoğunluk. Hükümet hükümet olsun. (Tarihî)", pp(50), 12),
    ("Nispi temsil. Kimse ezmesin, kimse ezilmesin.", bayrak("t45_nispi") + rejim(0.12) + bati(3) + pp(-60), 3)], MEC, {
    "n": "Kural koyanlar kuralı kendileri için koyar, sonra kural başkasına çalışır. Sandık sistemi, sonucunu bilmeden imzaladığın bir senettir.",
    "k": "İlkeyi değil hesabı konuşan partimizdi. Hesap da ilke kadar yanılır.",
    "m": "Milletin yarısı ne diyorsa o olsun dediler. Peki öteki yarısı?",
    "t": "Sayı oyunu. İki sistemde de davanın adı yok.",
    "s": "Nispi temsil bize bir sandalye verirdi. Konuşulmadı bile."})
O("t45.167", "Çankaya'da Gece Yarısı", "14 Mayıs'ı 15'ine bağlayan gece. Sonuçlar belli. Orhan Birgit'in tanıklığına göre komutanlar İnönü'ye haber gönderdi: isterse müdahale edebilirler. Evde bavullar açık. Araba da verilecek. Mevhibe Hanım otobüse binerim diyor.", [
    ("“Millet kararını verdi.”", rejim(0.1) + ist(0.04) + subay(-12) + bati(3) + "hidden_effect = { country_event = { id = t45.168 days = 1 } }\n", 15),
    ("Sonuç iptal. Asker yerini alsın.", "set_politics = { ruling_party = neutrality elections_allowed = no }\n" + INONU + "\n" + "clr_country_flag = t45_serbest_secim\nclr_country_flag = t45_bayar_secildi\n" + bayrak("t45_secim_iptal") + fikir_sil("t45_ezici_cogunluk") + fikir_sil("t45_koalisyon") + fikir_ekle("t45_hileli_sandik") + rejim(-0.7) + bati(-30) + ist(-0.25) + pop("democratic", 0.1) + subay(15) +
     "if = {\n\tlimit = { has_stability < 0.35 }\n\tstart_civil_war = { ideology = democratic size = 0.35 }\n}\n", 0)], P + "inonu_diplomacy", {
    "n": "Bu teklifin belgesi yok, tanığı var. Ama cevabın sonucu belgeli: ertesi sabah anahtar el değiştirdi. Kurumlar bazen bir kişinin bir gece yapmadığı şeyle kurulur.",
    "k": "Kaybetmeyi bilen kurucu, kazanmayı bilen kadar büyüktür.",
    "m": "Millet silah sesi duymadan uyandı. O sabahın kıymetini sonra öğrendik.",
    "t": "Şef ilk kez emir vermedi, o gece en doğru emri vermiş oldu.",
    "s": "Yukarıdakiler anahtarı birbirine verdi. Kapının önündeki yine kapının önünde."})
O("t45.168", "Ulus'un Başlığı", "Ulus gazetesinde gece yarısı. Partililer telefona çıkmıyor, yenilginin manşeti nasıl atılır kimse bilmiyor. Anlatılana göre başlığı Nurettin Artam buldu: Halk Partisi iktidarı devrediyordu.", [
    ("Devretmek. Güzel fiil.", ist(0.02) + pp(20), 10)], E_ + "journalists_speech")
O("t45.169", "Ayağa Kalkmayan Meclis", "1946'da Demokratlar İnönü salona girerken oturmuştu. Bugün cumhurbaşkanı Bayar giriyor. Demokratlar kendi ilkelerine uyup yine kalkmadı. Bu kez Halk Partililer kalktı, ama alkışlamadı.", [
    ("Ayna iyi bir icattır.", rejim(0.04), 10), ("Bir dahakine herkes kalksın.", rejim(-0.05) + pp(40), 4)], MEC)
O("t45.166", "Albay'ın İhbarı", "5 Haziran 1950. Bir albay Menderes'e geldi: komuta kademesi darbe hazırlıyor. Kanıtı bir isim listesi. Liste daktiloda yazılmış, imza yok.", [
    ("Bütün üst komutayı değiştir. (Tarihî)", subay(-15) + "army_experience = -25\n" + rejim(-0.06) + pp(40), 12),
    ("Komutanlarla tek tek konuş.", subay(-22) + pp(-70) + rejim(0.06), 6),
    ("İhbarı ciddiye alma.", subay(12) + ist(0.02), 2)], P + "turkish_soldiers", {
    "n": "İhbar doğru muydu? Bilinmiyor. Yeni iktidarın buna inanması ise kesin. Korku, çoğu zaman tehlikeden önce kurum değiştirir."})

# ============ JESTLER VE YARALAR ============
O("t45.170", "Ortak Koğuş", "Aynı koğuşta iki adam. Biri bir başkente, öteki başka bir başkente jest olsun diye içeride. İlk ay konuşmadılar. İkinci ay satranç. Taşları ekmek içinden yaptılar, kimse siyah oynamak istemedi.", [
    ("İkisini de çıkar.", "if = { limit = { has_idea = t45_ic_yara_2 } remove_ideas = t45_ic_yara_2 }\nif = { limit = { has_idea = t45_ic_yara } remove_ideas = t45_ic_yara }\n" + pp(-120) + rejim(0.08) + ist(0.03), 6),
    ("Oyun bitsin, sonra bakarız.", rejim(-0.03) + subay(2), 8)], YAZ, {
    "n": "Büyük devletlere verilen mesajın postası içeride kesilir. Mesaj unutulur, pul parası kalır."})
O("t45.171", "Rotatifler Döndü", "Hüseyin Cahit Yalçın'ın başyazısı bu sabah Washington'a övgüyle açılıyor. Bir yıl önceki ciltleri karıştıran arşiv memuru, aynı sayfada başka bir dünyaya övgü buluyor ve cildi yerine koyuyor.", [
    ("Basın rüzgârı iyi koklar.", bati(3) + pop("communism", -0.02), 11), ("Arşivi açık tutun.", rejim(0.04) + pp(-15), 4)], E_ + "journalists_speech")

# ============ 1951-1952 ============
O("t45.177", "Karadeniz'de Bir Motor", "17 Haziran 1951. Nâzım Hikmet, ellisine merdiven dayamışken ve kalbi hastayken askere çağrılmıştı. Sabaha karşı Boğaz'dan açılan bir sürat motoruna bindi. Karadeniz'de bir Rumen şilebi onu aldı. Münevver Hanım ve üç aylık Memed İstanbul'da.", [
    ("Vatandaşlıktan çıkar. (Tarihî)", rejim(-0.08) + bati(-3) + sov(1) + "clr_country_flag = t45_nazim_ozgur\n", 12),
    ("Kapı açık kalsın. Dönmek isterse döner.", rejim(0.08) + bati(4) + pp(-60), 3)], YAZ, {
    "n": "Bir devlet şairini affedip sonra askere çağırdı. İki karar arasında tutarlılık arama: farklı masalardan çıktılar, aynı adamın başında birleştiler.",
    "k": "Kurtuluş'un destanını yazan şair, kurtulan ülkeden denize açıldı.",
    "m": "Gittiği yer bizim için düşman toprağıydı. Yine de bir insanı yurdundan eden kararı alkışlamak kolay değil.",
    "t": "Gidişi bize haklılık vermez. Türkçenin bir şairi artık Türkçe duymuyor.",
    "s": "Memed üç aylıktı."})
O("t45.179", "Heykellere Nöbetçi", "Ticanî tarikatından kişiler Atatürk heykellerine saldırdı. Demokrat hükümet Temmuz 1951'de Atatürk aleyhine işlenen suçlar için ayrı bir kanun çıkardı.", [
    ("Kanunu uygula.", ist(0.03) + rejim(-0.02) + pop("neutrality", -0.01), 12), ("Genel hükümler yeter.", rejim(0.03) + ist(-0.02), 3)], MEC, {
    "n": "Mirasa sahip çıkmak, muhalefetteyken bir iddia, iktidardayken bir görevdir. Demokratlar bu kanunla iki işi birden gördü.",
    "k": "Atatürk'ü kanunla korumak zorunda kalmak, onu anlatmayı ihmal etmiş olmaktır.",
    "m": "Birkaç kişinin taşkınlığı, milyonların inancına mal edilmesin.",
    "t": "Heykel kırmak cesaret değildir. Heykele nöbetçi dikmek de fikir değildir.",
    "s": "Taş korunuyor. 141. maddeden yatanları koruyan kanun ise yok."})
O("t45.178", "Halkevlerinin Kapısı", "Ağustos 1951. Halkevleri kapatılıyor, malları Hazine'ye geçiyor. Kasabada bir görevli piyanoyu tutanağa yazıyor: “bir adet, siyah, akordu bozuk.” Kitaplar çuvallara dolduruluyor.", [
    ("Kapat. Partinin malıydı. (Tarihî)", rejim(-0.05) + ist(-0.03) + pp(60) + "if = {\n\tlimit = { has_country_flag = t45_yol_aydinlanma }\n" + gir(ulku(-15)) + "\n}\n", 12),
    ("Partiden al, belediyeye ver. Işık yanık kalsın.", rejim(0.06) + ist(0.03) + pp(-60), 4)], YAZ, {
    "n": "Soru haklıydı: bir partinin malı nasıl devletin parasıyla kurulur? Cevap ise kolay olandı. Kurumu sahibinden ayırmak yerine kurumu kaldırdılar.",
    "k": "Dört yüzden fazla kapı aynı yaz kapandı. O yaz kasabada tiyatro da bitti.",
    "m": "Halkın evi denirdi, kapısında parti rozeti vardı.",
    "t": "Türkülerin derlendiği odaydı orası. Türküye yazık oldu.",
    "s": "Piyanoyu tutanağa geçirdiler. Kitapların adını yazan olmadı."})
O("t45.184", "Ottawa'dan Davet", "Eylül 1951. Kuzey Atlantik Konseyi Ottawa'da toplandı ve Türkiye ile Yunanistan'ın çağrılmasına karar verdi. Danimarka ile Norveç'in itirazı, Kore'den gelen listelerin yanında kısa kaldı.", [
    ("Meclis'i hazırlayın.", bati(8) + sov(3) + "if = {\n\tlimit = { has_country_flag = t45_korede }\n" + gir(bati(5)) + "\n}\n", 14), ("Üs isteyecekler. Şimdiden pazarlık.", bati(3) + pp(50) + sd(0.02), 4)], P + "britain")
O("t45.175", "1951 Tevkifatı", "Ekim 1951. Yasadışı Komünist Parti'ye karşı en geniş tutuklama başladı. Dr. Şefik Hüsnü, Zeki Baştımar, Mihri Belli; öğrenciler, işçiler, doktorlar. Sansaryan Han'da ışık hiç sönmüyor.", [
    ("Dava askerî mahkemede görülsün. (Tarihî)", rejim(-0.08) + bati(3) + pop("communism", -0.05) + pp(30), 12),
    ("Avukat, ışık, uyku. Kanun neyse o.", rejim(0.08) + pp(-50) + bati(1), 4)], E_ + "worker_protests", {
    "n": "İktidar değişti, listeler değişmedi. Devletin hafızası, hükümetlerinkinden uzundur.",
    "k": "Hürriyet vaadiyle gelenin ilk büyük davası bir fikir davası oldu.",
    "m": "Komünizmle mücadele haktı. Hücrede yapılan ise hak değildi.",
    "t": "Moskova'nın teşkilatı çözüldü. Aynı hanın hücrelerini biz de tanırdık.",
    "s": "Demokrasi geldi, tabutluk kaldı."})
O("t45.183", "Türk-İş", "31 Temmuz 1952. Sendikalar tek çatı altında: Türkiye İşçi Sendikaları Konfederasyonu. Tüzük uzun, bir kelime eksik: grev. Hâlâ yasak.", [
    ("Kurulsun, grevi sonra konuşuruz.", ist(0.03) + gecim(-2) + bati(2), 12), ("Grev hakkını da yaz.", rejim(0.1) + gecim(-6) + pp(-80) + pop("communism", -0.02), 2)], E_ + "generic_strike")
O("t45.176", "Malatya'da Altı Kurşun", "22 Kasım 1952 gecesi, Vatan gazetesinin sahibi Ahmet Emin Yalman Malatya'da vuruldu. Tetiği çeken Hüseyin Üzmez lise öğrencisi. Yalman yaşıyor. Gözler onu hedef gösteren dergilere çevrildi.", [
    ("Dergileri kapat, yazarlarını yargıla. (Tarihî)", rejim(-0.06) + ist(0.02) + "if = {\n\tlimit = { has_country_flag = t45_yol_mukaddes }\n" + gir(ulku(-12)) + "\n}\n", 11),
    ("Kurşunu sıkanı yargıla, yazıyı yazıyla cevapla.", rejim(0.06) + ist(-0.02) + pp(-40), 5)], YAZ, {
    "n": "Bir gencin tabancası ile bir derginin cümlesi arasındaki mesafeyi mahkeme ölçemez, ama toplum ölçmek zorundadır.",
    "k": "Kalemle başlayan kin, lise çağında bir çocuğun eline silah verdi.",
    "m": "Bizim davamız kurşunla kirlendi. Bunu en yüksek sesle bizim söylememiz gerekirdi.",
    "t": "Arkadan atılan kurşunda yiğitlik olmaz.",
    "s": "Gazeteciyi vuran çocuktu, çocuğu dolduran büyüktü."})
O("t45.186", "Sınırı Geçemeyen Romancı", "Sabahattin Ali o gece yakalandı, ama yaşıyor. Cezasını bitirince Ulus'ta bir hana geldi, koltuğunun altında bir dosya: yeni bir roman. Yayıncı ilk cümleyi okudu, sonra kapıyı kilitledi, sonuna kadar okudu.", [
    ("Basılsın.", ist(0.03) + rejim(0.06) + bati(2), 8), ("Bir süre çekmecede dursun.", rejim(-0.04) + pp(15), 4)], YAZ)
