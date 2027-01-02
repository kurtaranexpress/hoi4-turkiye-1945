"""Dünya ve komşular 1945-53. Zaim ve Musaddık zincirleri oyuncuya tarihi değiştirme imkânı verir."""
from dsl import *
from icerik.olaylar import O, P, E_, YAZ, GOST, SOVY

def yon(tag, ideo, secim="no"): return varsa(tag, f"{tag} = {{ set_politics = {{ ruling_party = {ideo} elections_allowed = {secim} }} }}")
def iyi(*t, m="t45_dostluk"): return "".join(varsa(x, opinyon(x, m)) for x in t)

O("t45.277", "Nürnberg'de Kulaklık", "20 Kasım 1945. Sanık sandalyesinde bir devletin yöneticileri oturuyor. Dört dilde aynı anda çeviri yapılıyor, herkesin başında kulaklık var. Ankara'da bazı gazeteciler eski yazılarının kupürlerini arıyor, bulunca yakmak için.", [
    ("Duruşmayı her gün radyodan ver.", bati(3) + ist(0.01) + rejim(0.02), 9), ("Bizi ilgilendirmez.", pop("fascism", 0.01), 4)], E_ + "generic_conference", {
    "n": "“Emir aldım” savunması ilk kez bir mahkemede bu kadar açık reddedildi. Savaştan uzak kalmış ülkelerin memurları da dinledi, ama not almadı.",
    "t": "Galip yargılar, mağlup yargılanır. Katyn'i kim soracak?",
    "s": "Krupp'un kasası da sanık olmalıydı."})
O("t45.288", "Konsolosluk Önünde Kuyruk", "Moskova dünyaya dağılmış Ermenileri Sovyet Ermenistanı'na çağırıyor. İstanbul'da da konsolosluğa başvuranlar var. Bir kundura ustası formu iki kez doldurdu, ikisinde de “dönüş sebebi” satırını boş bıraktı. Gazeteler onu Kars talebinin öncüsü sayıyor.", [
    ("Bu adamlar yurttaşımız. Ustaya kimse dokunmasın.", ist(0.02) + bati(3) + rejim(0.03) + sov(-1) + iyi("ARM"), 7),
    ("Basın yazsın, polis isim alsın.", ist(-0.02) + sd(0.03) + bati(-3) + sov(2), 5)], GOST, {
    "n": "Aynı kuyruğu iki başkent iki ayrı delil sayıyor: Moskova sevgiye, Ankara ihanete. Ustanın gerekçesi ise Varlık Vergisi'nden sonra kapanan dükkânı olabilir, kimse sormuyor."})
O("t45.260", "Fulton'da Bir Cümle", "5 Mart 1946. Artık başbakan olmayan Churchill, Missouri'de bir kolejde konuştu: Baltık'taki Stettin'den Adriyatik'teki Trieste'ye bir demir perde inmişti. Türkiye ve İran'ın tedirginliğini de andı. Haritada perde Edirne'nin kuzeyinden geçiyor.", [
    ("Konuşmayı tam metin yayımla.", bati(4) + sov(2), 9), ("Bir muhalefet liderinin sözüdür.", sov(-2), 5)], P + "britain", {
    "n": "İktidarda olmayan biri, iktidardakilerin henüz söyleyemediğini söyler. Büyük değişimler sık sık böyle, bir kolej salonunda prova edilir."})
O("t45.262", "Üç Sınırın Kesiştiği Yer", "Mayıs 1947. Mahabad düştükten sonra Molla Mustafa Barzani, beş yüze yakın adamıyla kuzeye, Sovyet sınırına yürüyor. Irak, İran ve Türkiye askerleri peşinde. Hakkâri'de bir karakol komutanı dürbünle yaralıları sayıyor.", [
    ("Sınırı kapat, Tahran ve Bağdat'la haberleş. (Tarihî)", iyi("PER", "IRQ", m="t45_yardim") + sd(0.01) + ist(-0.01), 10),
    ("Silahını bırakan yaralı hastaneye, gerisi yoluna.", ist(0.04) + iyi("IRQ", "PER", m="t45_gerginlik") + sov(1) + bati(2) + "hidden_effect = { country_event = { id = t45.263 days = 130 } }\n", 5),
    ("Jandarmayla peşine düş.", sd(0.02) + ist(-0.04) + "army_experience = 5\n" + sov(4), 3)], P + "turkish_soldiers", {
    "n": "Haftalarca dağ, kar suyu, üç devlet. Haziran ortasında Aras'ı geçtiler. Devletlerin sınırı birlikte koruduğu ender anlardan biri, sınırı geçmek isteyen halkın anlattığı hikâyede bambaşka görünür."})
O("t45.263", "Hakkâri'de Revir", "Yaralıların çoğu iyileşip gitti. Biri kaldı, köyde kaval yapıyor. Hekim Ankara'ya yazdı: “Dün gece üç köyden elli hasta geldi, hiçbiri kurşun yarası değil. Trahom. Yol yapılırsa daha çok gelecekler.”", [
    ("Yolu yap, ikinci hekimi gönder.", gecim(-4) + pp(-40) + ist(0.04) + bina(352, "infrastructure"), 9), ("Revir kapansın, masraf çok.", pp(20) + ist(-0.03), 2)], YAZ)
O("t45.261", "Petkov İpte", "23 Eylül 1947. Sofya'da Çiftçi Partisi'nin lideri Nikola Petkov asıldı. Batı'nın itirazı sonucu değiştirmedi. Ankara'daki Bulgar muhalifler artık kahvehanede sırtlarını duvara verip oturuyor.", [
    ("Kaçanlara sığınma ver.", sov(3) + bati(3) + ist(0.01) + iyi("BUL", m="t45_gerginlik"), 8), ("Edirne'de geçişleri durdur.", bati(-2) + sov(-2), 4)], P + "political_rally", {
    "n": "Petkov geçen yıl meclisteydi, muhalefetteydi, seçimde oy almıştı. Muhalefetin yasal olduğu ülkeyle olmadığı ülke arasındaki mesafe bazen on bir aydır.",
    "s": "Aramızda bunu savunanlar çıktı. O gece bir masa ikiye bölündü."})
O("t45.271", "Kralın Kalemi", "30 Aralık 1947. Bükreş'te saray kuşatıldı, yirmi altı yaşındaki Kral Mihai'ye istifa kâğıdı imzalatıldı. Karadeniz'in batı kıyısında artık kral yok.", [
    ("Karadeniz'in haritasını yeniden boya.", sov(2) + bati(2) + sd(0.02), 9), ("Köstence'deki Türklerin durumunu sor.", ist(0.01) + pp(-15) + iyi("ROM", m="t45_yardim"), 5)], E_ + "generic_communist_congress")
O("t45.270", "Köprüdeki Öğrenciler", "Ocak 1948. Bağdat hükümeti İngiltere'yle Portsmouth'ta yeni bir antlaşma imzaladı; başkent ayağa kalktı. Polis köprüde göstericilere ateş açtı, çok sayıda ölü var. Başbakan Salih Cabr kaçtı, antlaşma çöpe gitti.", [
    ("Naip Abdülilah'a destek telgrafı.", iyi("IRQ", m="t45_yardim") + bati(3) + ist(-0.01), 7), ("Öldürülenler için üniversitede saygı duruşuna izin ver.", ist(0.02) + bati(-2) + rejim(0.02), 5), ("Musul hattındaki nöbetçileri artır.", sd(0.02) + pp(-15), 5)], E_ + "generic_riot", {
    "n": "Londra antlaşmayı hükümetle imzaladı, sokağı hesaba katmadı. On yıl sonra aynı hata daha pahalıya patlayacak."})
O("t45.279", "Yeni Delhi'de Üç Kurşun", "30 Ocak 1948. Gandhi akşam duasına giderken bir Hindu milliyetçisi tarafından vuruldu. Kurtuluş Savaşı'na Hindistan'dan gelen yardımı hatırlayanlar Ankara'da elçiliğe siyah kurdele bıraktı.", [
    ("Bayrakları yarıya indir.", ist(0.02) + iyi("RAJ", m="t45_yardim"), 10), ("Kısa bir telgraf yeter.", pp(10), 3)], E_ + "generic_funeral", {
    "n": "İmparatorluğu silahsız yenen adamı, kendi bayrağını en çok sevdiğini sanan biri vurdu. Kurucuların katili çoğu kez dışarıdan gelmez.",
    "s": "Silahsız da yenilirmiş. Not ettik. Korumasız dolaşılmazmış. Onu da."})
O("t45.264", "Prag'da Pencere", "Şubat 1948'de Prag'da komünistler hükümeti tek başına aldı. 10 Mart'ta Dışişleri Bakanı Jan Masaryk bakanlığın avlusunda, penceresinin altında ölü bulundu. Düştü mü, itildi mi? Ankara'da bütün bakanlık pencereleri o gün kapalıydı.", [
    ("Batı'ya ortak savunmayı sor.", bati(5) + sov(3), 10), ("Kendi pencerelerimize bakalım: solu izle.", pop("communism", -0.02) + rejim(-0.03) + bati(1), 4)], E_ + "crowd_in_prague", {
    "n": "Atlantik Paktı'nın gerçek kurucusu bu penceredir diyenler var. Abartı, ama az.",
    "s": "Prag'da fabrikalar milislerle doluydu. Bir devrim böyle mi başlar, böyle mi biter?"})
O("t45.273", "Karadeniz Üstünde Sis", "9 Şubat 1948. Yolunu şaşıran iki Türk Spitfire'ı Bulgaristan'ın Süzebolu kıyısında düşürüldü. Bir pilot öldü, öteki zorunlu iniş yapıp yaralı kurtuldu. Annesi Eskişehir'de telgrafı açmıyor, komşu kadına uzatıyor.", [
    ("Nota ver, pilotumuzu geri iste.", bati(3) + sov(2) + iyi("BUL", m="t45_gerginlik") + sd(0.02), 10), ("Kıyı boyunca karşılık uçuşu.", sov(8) + sd(0.05) + "air_experience = 10\n" + iyi("BUL", m="t45_dusmanlik"), 2), ("Seyir aletlerini yenile, sus.", pp(-25) + "air_experience = 5\n" + sov(-2), 6)], E_ + "airplane_crash")
O("t45.265", "Tempelhof'a Un İniyor", "24 Haziran 1948. Sovyetler Berlin'in kara yollarını kesti. Batı şehri havadan beslemeye karar verdi: un, kömür, kurutulmuş patates. Çocuklar pist kenarında, kanadını sallayan uçağın attığı çikolatayı bekliyor. Belediye başkanı seçilen ama Sovyet vetosuyla koltuğuna oturamayan Ernst Reuter, savaş yıllarını Ankara'da hocalıkla geçirmişti.", [
    ("Reuter'e Türkçe bir telgraf çek.", bati(5) + sov(2) + ist(0.01), 9), ("Moskova meşgul. Kars'ta soluk al.", sov(-6), 7), ("Trakya'dan bir gemi buğday yolla.", bati(8) + gecim(3) + sov(3), 3)], E_ + "generic_lend_lease", {
    "n": "Moskova aynı anda iki kapıyı zorlamaz. Berlin'de duran her tümen, Arpaçay'a gelmeyen bir tümendir."})
O("t45.266", "Üç Hakemden Biri", "Aralık 1948. Birleşmiş Milletler Filistin için Uzlaştırma Komisyonu kurdu: ABD, Fransa ve Türkiye. Masanın önündeki dosyada mülteci kamplarının listesi var. Listede köy adları, yanlarında anahtar sayısı yazıyor.", [
    ("Washington'la birlikte yürü, İsrail'i tanımaya hazırlan. (Tarihî)", bati(6) + iyi("ISR") + iyi("SYR", "EGY", m="t45_gerginlik"), 10),
    ("Mültecilerin dönüş hakkında ısrar et.", bati(-3) + ist(0.02) + iyi("SYR", "JOR", "EGY", "IRQ") + iyi("ISR", m="t45_gerginlik"), 6),
    ("Kızılay'ı gönder, politikayı öteki ikisine bırak.", gecim(2) + ist(0.02) + iyi("JOR", "ISR", m="t45_yardim"), 5)], E_ + "generic_conference", {
    "n": "Osmanlı o toprakları dört yüz yıl yönetti. Otuz yıl sonra Ankara masaya eski sahip olarak değil, hakem olarak oturuyor. Haritayı bilen yine en çok o, ama bunu söylemek ayıp.",
    "m": "Kudüs'ün anahtarını üç memura verdiler. Biri bizden.",
    "k": "Yurtta sulh, cihanda sulh. Cihan epey dağınık."})
O("t45.278", "Otuz Madde", "10 Aralık 1948. İnsan Hakları Evrensel Beyannamesi kabul edildi, Türkiye evet dedi. Beşinci madde işkenceyi yasaklıyor. Sansaryan Han'da bir komiser metni okudu, dosyaya kaldırdı, dosyanın üstüne “dış yazışma” yazdı.", [
    ("Her okula ve her karakola as.", rejim(0.06) + bati(4) + pp(-50) + ist(0.02), 6), ("Resmî Gazete'de yayımla, yeter.", bati(2), 10)], YAZ, {
    "n": "İmza atılan kâğıtlar ilk gün kimseyi kurtarmaz. Otuz yıl sonra bir avukatın elinde iş görürler.",
    "s": "Altına imza attıkları gün içeride kaç kişi vardı? Biri Bursa'daydı."})
O("t45.285", "Şah'a Beş Kurşun", "4 Şubat 1949. Tahran Üniversitesi'nde bir fotoğrafçı, makinesinden çıkardığı silahla Şah'a ateş etti. Şah yaralı kurtuldu. Tudeh Partisi aynı hafta yasaklandı, kimin sıktığı ise ikinci plana düştü.", [
    ("Geçmiş olsun heyeti.", iyi("PER", m="t45_yardim") + bati(1), 10), ("Kaçan Tudehlilere kapıyı arala.", iyi("PER", m="t45_gerginlik") + ist(0.01) + bati(-2) + pop("communism", 0.01), 2)], E_ + "gathering_protest")

# --- Zaim zinciri
O("t45.267", "Şam'da Asker Sabahı", "30 Mart 1949. Suriye'nin ilk askerî darbesi, kan dökülmeden. Albay Hüsnü Zaim eski Osmanlı subayı. Kadınlara oy, laik hukuk, sınır komşularıyla pazarlık istiyor. Ankara'ya gelen fotoğrafta elinde mareşal asası var, biraz uzun yapılmış.", [
    ("Genelkurmay'dan bir danışman heyeti yolla.", bayrak("t45_zaim_dost") + "clr_country_flag = t45_hatay_gerginligi\n" + iyi("SYR", m="t45_ittifak") + pp(-50) + bati(1), 6),
    ("Tanı, mesafeyi koru.", iyi("SYR", m="t45_yardim"), 9),
    ("Hatay'daki alayı hazır tut.", iyi("SYR", m="t45_gerginlik") + sd(0.03), 3)], P + "turkish_soldiers", {
    "n": "Bir ülkede ilk darbeyi yapan, ikincisinin nasıl yapılacağını da göstermiş olur. Suriye bunu aynı yıl üç kez öğrendi.",
    "k": "Kadınlara oy vermek isteyen bir albay. Tanıdık geliyor, ama Mustafa Kemal'in arkasında bir meclis vardı."})
O("t45.268", "Dört Buçuk Ay", "13 Ağustos 1949, gece. Şam'da zırhlı araçlar bu kez Zaim'in evine gidiyor. Başlarında Hinnavi var. Danışman heyetimizden bir binbaşı Ankara'yı aradı: “Saat ikide geliyorlar. Ona söyleyeyim mi?”", [
    ("“Söyle.”", yon("SYR", "neutrality") + iyi("SYR", m="t45_ittifak") + bati(-4) + pp(-60) + "hidden_effect = { country_event = { id = t45.269 days = 120 } }\n", 4, "has_country_flag = t45_zaim_dost"),
    ("“Telefonu kapat.”", ist(-0.01) + iyi("SYR", m="t45_gerginlik"), 6, "has_country_flag = t45_zaim_dost"),
    ("Sabah öğren: kurşuna dizildi. (Tarihî)", pp(10), 10, "NOT = { has_country_flag = t45_zaim_dost }")], E_ + "generic_army", {
    "n": "Tarihte Zaim ertesi gün kurşuna dizildi. Telefonun ucunda kimse yoktu."})
O("t45.269", "Asası Kısaltılmış Mareşal", "Zaim Halep'te açılışa geldi. Asayı marangoza kestirmiş. “Hatay haritasını okul kitabından çıkaracağım,” dedi, “ama siz de Halep'e tren koyacaksınız.” Kalabalıkta ilk kez oy kullanan kadınlar var. Arkada üç subay hiç alkışlamıyor.", [
    ("Toros Ekspresi'ne iki vagon daha.", "clr_country_flag = t45_hatay_gerginligi\n" + bayrak("t45_suriye_ticareti") + gecim(-7) + ist(0.03) + bina(799, "infrastructure"), 9),
    ("Saldırmazlık antlaşması da iste.", varsa("SYR", "diplomatic_relation = { country = SYR relation = non_aggression_pact active = yes }") + sd(0.01) + gecim(-3), 6)], E_ + "generic_train")

O("t45.272", "Avrupa Kimin Evi?", "Ağustos 1949. Strazburg'da Avrupa Konseyi toplanıyor. Türkiye kurucu imzacılar arasında yok, ilk aylarda çağrıldı. Yugoslav bir gazeteci sordu: “Siz Avrupalı mısınız?” Delegemiz saatine baktı: “Üçten beri.”", [
    ("Davete koş.", bati(6) + rejim(0.03), 10), ("Katıl, ama Bağdat'ı da unutma.", bati(3) + iyi("IRQ", "PER", m="t45_yardim"), 5), ("Kapıda bekletilen eve girilmez.", bati(-6) + sd(0.02) + ulku(2), 2)], E_ + "generic_parliament", {
    "n": "Soru iki yüz yıllık, cevap her seferinde geçici. Avrupa Türkiye'yi haritadan çok ihtiyacına göre tanımlar; Türkiye de Avrupa'yı."})

# --- Musaddık zinciri
O("t45.274", "Battaniyeli Başbakan", "28 Nisan 1951. Muhammed Musaddık İran başbakanı. Petrolü millîleştiriyor; yatağından, battaniyenin altından devlet yönetiyor. Londra ambargoya hazırlanıyor. Abadan'da İngiliz mühendisler bavul topluyor, biri kedisini bırakacak ev arıyor.", [
    ("Londra'nın ambargosuna uy. (Tarihî)", bati(4) + iyi("PER", m="t45_gerginlik") + gecim(1), 9),
    ("Petrolü kamyonla, geceyle, parasıyla al.", bati(-9) + gecim(-9) + iyi("PER", m="t45_ittifak") + iyi("ENG", m="t45_gerginlik") + bayrak("t45_musaddik_dost"), 4),
    ("Arabulucu ol: şirkete tazminat, İran'a kuyu.", bati(1) + pp(-70) + iyi("PER") + bayrak("t45_musaddik_dost"), 5)], GOST, {
    "n": "Elli yıldır herkes petrolü konuşuyor, kuyunun sahibini değil. Musaddık sahibini konuştu. Bedeli de aynı cümlenin içinde.",
    "k": "Kapitülasyon kaldırmanın nasıl bir şey olduğunu bilen bir meclis bu. Kaçı hatırlıyor?",
    "s": "Batman'da da petrol var. Soruyu bize de sorarlar diye korkuyorlar."})
O("t45.275", "Tahran'da Kiralık Kalabalık", "19 Ağustos 1953. Londra ve Washington'un hazırladığı darbe ikinci denemede tutuyor. Zurhane pehlivanlarına para dağıtıldı. Kalabalık Musaddık'ın evine yürüyor. Erzurum üzerinden gelen bir kamyoncu, parayı dağıtanı üç gün önce otelde görmüş.", [
    ("Haberi Musaddık'a yetiştir.", yon("PER", "democratic", "yes") + bayrak("t45_musaddik_yasadi") + iyi("PER", m="t45_ittifak") + bati(-18) + gecim(-6) + sov(-3), 3, "has_country_flag = t45_musaddik_dost"),
    ("Bilmediğimizi bilsinler.", bati(3) + ist(-0.01), 7, "has_country_flag = t45_musaddik_dost"),
    ("Şah döndü. Tebrik et. (Tarihî)", bati(4) + iyi("PER", m="t45_yardim"), 10, "NOT = { has_country_flag = t45_musaddik_dost }"),
    ("Şah döndü. Tebrik etme.", bati(-3) + ist(0.01), 3, "NOT = { has_country_flag = t45_musaddik_dost }")], E_ + "generic_rally", {
    "n": "Darbenin en ucuz kalemi kalabalıktır. En pahalısı, yirmi altı yıl sonra gelen faturadır."})

O("t45.286", "Aksa'nın Kapısında", "20 Temmuz 1951. Ürdün Kralı Abdullah, Mescid-i Aksa'nın girişinde vuruldu. Yanında torunu Hüseyin vardı. Kral, Osmanlı Meclis-i Mebusanı'nda Mekke mebusluğu yapmıştı. Ankara'da onu Türkçe konuşurken hatırlayan iki emekli kâtip kaldı.", [
    ("Cenazeye heyet gönder.", iyi("JOR") + bati(1), 10), ("Kudüs'teki Osmanlı evrakını da sorsunlar.", iyi("JOR", m="t45_yardim") + ulku(2) + pp(-10), 4)], E_ + "generic_funeral")
O("t45.276", "Kahire'de Radyo Anonsu", "23 Temmuz 1952. Hür Subaylar Mısır'da yönetime el koydu. Kral Faruk üç gün sonra İskenderiye'den yatıyla ayrıldı. Ankara'da genç bir yüzbaşı haberi iki kez okudu, sonra kimse görmesin diye gazeteyi katladı.", [
    ("Yeni rejimi hemen tanı.", iyi("EGY") + bati(-1) + subay(3), 7), ("Süveyş'te İngiliz'in yanında dur. (Tarihî)", bati(5) + iyi("EGY", m="t45_gerginlik") + iyi("ENG", m="t45_yardim"), 9), ("Kendi yüzbaşılarımızın maaşına bak.", subay(-8) + gecim(3) + pp(-30), 5)], E_ + "generic_army", {
    "n": "Yüzbaşılar başka ülkelerin gazetelerini de okur. Ankara bunu sekiz yıl sonra öğrendi.",
    "m": "Kral gitti. Yerine gelen camiye gider mi, tanka mı biner, göreceğiz.",
    "s": "Toprağı dağıtacaklarmış. Bizde kanunu çıktı, toprağı çıkmadı."})
O("t45.281", "Atina'da İki Bayrak", "Kasım sonu 1952. Cumhurbaşkanı Bayar Yunanistan'da. Sokaklarda iki bayrak yan yana. Pire'de Ayvalıklı bir kadın korteji durdurdu, Türkçe sordu: “Bizim zeytinlik duruyor mu?” Protokol cevap bulamadı.", [
    ("“Duruyor. Gelip bakın.”", ist(0.03) + bati(4) + gecim(-3) + iyi("GRE", m="t45_ittifak"), 10), ("Kıbrıs'ı da masaya koy.", bati(-3) + sd(0.02) + iyi("GRE", m="t45_gerginlik"), 3)], P + "political_rally")
O("t45.282", "Atolde Bir Ada Eksik", "1 Kasım 1952. Amerika ilk hidrojen bombasını denedi; Elugelab adası haritadan silindi. Haritacılar yeni baskıda ne yapacaklarını soruyor: boş mu bıraksınlar, üstünü mü çizsinler?", [
    ("Boş bırakın.", sd(-0.02) + ist(-0.01), 8), ("Bizim müttefikimizde var, şükür.", bati(3) + sov(-2), 7)], YAZ)
O("t45.287", "Üç Başkent, Bir Kâğıt", "28 Şubat 1953. Ankara'da Türkiye, Yunanistan ve Yugoslavya dostluk ve iş birliği antlaşması imzalıyor. Biri komünist, biri krallık, biri yedi yıllık çok partili. Ortak yanları: üçü de Sofya'nın güneyinde ya da batısında uyuyamıyor.", [
    ("İmzala. (Tarihî)", iyi("GRE", "YUG", m="t45_ittifak") + sov(-3) + bati(4) + bayrak("t45_balkan_pakti") + "if = {\n\tlimit = { has_country_flag = t45_belgrad_erken }\n" + gir(itibar(3) + sov(-2)) + "\n}\n" + "hidden_effect = { country_event = { id = t45.289 days = 175 } }\n", 10),
    ("Askerî ittifaka çevir, hemen.", iyi("GRE", "YUG", m="t45_ittifak") + "".join(varsa(t, f"give_guarantee = {t}") for t in ("GRE", "YUG")) + sov(5) + sd(0.05) + pp(-60) + bayrak("t45_balkan_pakti") + "hidden_effect = { country_event = { id = t45.289 days = 175 } }\n", 3),
    ("NATO varken gerek yok.", bati(1) + iyi("YUG", m="t45_gerginlik"), 3)], E_ + "generic_sign_treaty2", {
    "n": "Balkan ittifaklarının ortalama ömrü bir sandık şaraptan kısadır. Bu kez Kıbrıs adında bir mantar bekliyor."})
O("t45.289", "Sarsılan İki Kıyı", "1953, iki deprem. Martta Yenice ve Gönen yıkıldı; ağustosta Kefalonya ve Zanta. Çanakkaleli bir usta, baharda kendi köyüne Atina'dan gelen çadırı katlamış, üstüne adres yazıyor: Argostoli. Gümrük memuru damgayı vurmadan önce kokladı, hâlâ çam kokuyor.", [
    ("Çadırı geçir, yanına yüz tane daha koy.", ist(0.04) + gecim(2) + iyi("GRE", m="t45_ittifak"), 10), ("Resmî yazı bekle.", pp(15) + ist(-0.01), 2)], E_ + "generic_ruins")
O("t45.283", "Zirve ve Sarmal", "1953 baharı. Cambridge'de iki genç adam kalıtımın şeklini çizdi: birbirine dolanan iki merdiven. Mayıs sonunda bir Yeni Zelandalı ile bir Şerpa, dünyanın en yüksek merdivenini çıktı. İstanbul'da bir lise öğretmeni ikisini aynı tahtaya çizdi, zil çaldı, kimse çıkmadı.", [
    ("Öğretmenin tahtasının fotoğrafını çek.", ist(0.01) + "add_tech_bonus = { name = t45_tahta bonus = 0.5 uses = 1 category = industry }\n", 10), ("Erciyes'e de biri çıksın.", sd(0.01) + pp(10), 5)], YAZ)
loc("t45_tahta", "Silinmeyen Tahta")
O("t45.280", "Panmunjom'da Masa", "27 Temmuz 1953. Kore'de ateşkes. İmzacılar birbirine bakmadan kalktı. Sınır aşağı yukarı savaştan önceki yerde. Trende bir er, Ankara garına yaklaşırken üniformasının cebindeki Koreli çocuğun fotoğrafına bakıyor; adını Ayla koymuşlardı.", [
    ("Dönenleri garda karşıla, sağlık ve iş ver.", ist(0.04) + gecim(3) + sd(0.02), 10, "has_country_flag = t45_korede"),
    ("Dönenleri garda karşıla, töreni kısa tut.", ist(-0.02) + pp(20), 3, "has_country_flag = t45_korede"),
    ("Biz gitmedik. Ölenlerin arasında adımız yok.", ist(0.02) + bati(-1), 8, "NOT = { has_country_flag = t45_korede }")], E_ + "generic_train", {
    "n": "Üç yıl, milyonlarca ölü, aynı enlem. Türkiye için ise çizgi kaydı: bir tugay gitti, bir ittifak geldi."})
