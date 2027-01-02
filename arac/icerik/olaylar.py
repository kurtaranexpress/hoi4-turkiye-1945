"""Olaylar. Olgular bütün anlatılarda aynıdır; değişen yalnızca yorum paragrafıdır."""
import dsl
from dsl import *
from icerik.odaklar import iktidar, parti, parti_ac, parti_adi, kur, ack
P, E_ = "GFX_report_event_tur_", "GFX_report_event_"
O = olay_tanim
SOVY, GOST, PROT, MEC, YAZ = P + "soviets", P + "political_rally", E_ + "gathering_protest", E_ + "generic_parliament", E_ + "generic_read_write"
INONU = "promote_character = TUR_ismet_inonu"
def durust_secim():
    """Sayımı açık bir erken seçim: kim öndeyse o."""
    return ("if = {\n\tlimit = { democratic > 0.45 }\n" + gir(iktidar("democratic", "bayar_l", True) + bayrak("t45_bayar_secildi") + fikir_sil("t45_milli_sef")) +
            "\n\telse = { set_politics = { ruling_party = neutrality elections_allowed = yes } " + INONU + " }\n}\n")
DEM = "power_balance_value = { id = t45_rejim value > 0 }"

O("t45.1", "Kremlin'de Bir Akşam", "Molotov, Büyükelçi Selim Sarper'i kabul etti. Yeni bir dostluk antlaşması için iki şart koştu: Türk-Sovyet sınırının Kars ve Ardahan'ı içine alacak biçimde düzeltilmesi ve Boğazlar'ın Sovyetler'e verilecek üslerle ortak savunulması. Sarper, toprak konusunu görüşmeyeceğini söyledi.", [
    ("Toprak da yok, üs de yok.", sov(4) + sd(0.08) + bati(3) + pp(25), 15),
    ("Kapıyı kapatma. Zaman kazan.", sov(-4) + bati(-3), 5),
    ("Önce Londra ile Washington ne diyor, ona bak.", bati(5) + pp(-25), 5)], SOVY, {
    "n": "Stalin'in elinde dünyanın en büyük kara ordusu, Ankara'nın elinde ise kimin arkasında duracağı belirsiz bir ittifak metni vardı. 1945 yazında Londra iflasın eşiğinde, Washington meşguldü. Türkiye'nin “hayır”ı cesaret kadar, başka seçeneğin olmamasından da doğdu.",
    "k": "Lozan'da ve Montrö'de masada kazanılan, şimdi masada istendi. Sarper'in cevabı Cumhuriyet'in yirmi yıllık hariciyesinin refleksiydi: sınır pazarlık konusu değildir.",
    "m": "Moskof üç yüz yıldır aynı kapıyı çalıyor. Çar gitti, yoldaş geldi, istediği değişmedi: Boğazlar. Millet bunu 93 Harbi'nden beri biliyordu, devletlûlar yeni öğrendi.",
    "t": "Kars ile Ardahan istenince ayağa kalkanlar, bir yıl önce bu tehlikeyi yazanları tabutluklara koymuştu. Kızıl tehdidi haber veren suçlu, haber verdiği şey gerçek çıktı.",
    "s": "Sovyet talepleri Türkiye solu için bir felaketti. Bir gecede sosyalist demek Kars'ı satan demek oldu. Moskova bir mektupla, polisin yirmi yılda yapamadığını yaptı."})

O("t45.2", "Dört İmza", "Celâl Bayar, Adnan Menderes, Fuad Köprülü ve Refik Koraltan'ın parti grubuna verdiği önerge 12 Haziran'da görüşüldü ve reddedildi. Önerge anayasadaki hakların gerçekten kullanılabilmesini, Meclis denetimini ve parti içinde serbestliği istiyordu.", [
    ("Grup reddetti, mesele kapandı.", rejim(-0.05) + pp(30), 5),
    ("“Bunu parti içinde değil, karşımıza geçerek yapsınlar.”", rejim(0.08) + pop("democratic", 0.04), 15),
    ("Önergeyi kabul ettir.", bayrak("t45_takrir_kabul") + rejim(0.15) + pp(-75) + bati(4), 1)], P + "opposition_party", {
    "n": "Dördü de sistemin içindendi: bir eski başbakan, bir toprak sahibi, bir profesör, bir vali. Tek partinin çözülmesi aşağıdan bir devrimle değil, üst katta bir çatlakla başladı. Çatlağı büyüten ise savaşın yoksullaştırdığı geniş kitleydi.",
    "k": "İmzaların ikisi, toprak reformuna direnenlerin imzasıydı. Hürriyet talebi gerçekti; toprağa dokunulmasın talebi de.",
    "m": "Yirmi yıldır ilk kez birileri milletin lafını milletin meclisinde etti. Bedeli partiden kovulmaktı, mükâfatı Anadolu'nun duasıydı.",
    "t": "Takrir hürriyet diyor ama içeride yatan Türkçülerden bir satır bahsetmiyordu. Yine de kapıyı araladı; o kapıdan herkes geçecekti.",
    "s": "Egemenler kendi aralarında kavgaya tutuştu. Kavga büyükse, aradan işçinin de sesi sızabilirdi. Tan gazetesi bu yüzden sayfalarını dörtlere açtı."})

O("t45.3", "On Yedinci Madde", "Çiftçiyi Topraklandırma Kanunu 11 Haziran'da kabul edildi. Kanunun on yedinci maddesi, topraksız köylünün ya da ortakçının işlediği araziden, sahibine belli bir bölüm bırakılarak toprak dağıtılmasına imkân veriyordu. Yurdun 37 ilinde yapılan ankete göre 61 bin aile tümüyle topraksız.", [
    ("Kanun çıktı, uygulamayı zamana bırakalım.", ist(0.03) + pp(25), 12),
    ("Kadastro ekipleri bu yaz köye insin.", gecim(-5) + ist(-0.05) + bayrak("t45_toprak_ciddi"), 4),
    ("Tek madde: toprak işleyenin. Uran itiraz ederse etsin.", bayrak("t45_toprak_ciddi") + fikir_ekle("t45_toprak") + gecim(-8) + ist(-0.1) + pop("neutrality", -0.08) + pop("democratic", 0.04) + pp(-60), 1),
    ("Yalnızca hazine toprağını dağıt.", gecim(-3) + ist(0.01), 8)], E_ + "peasant_revolt", {
    "n": "Türkiye'de toprak boldu, kıt olan öküz, tohum ve sermayeydi. Kanunu geçirmek ilk iştir, uygulamak bambaşka bir iş. Kadastro memuru köye indiğinde onu kimin arabası karşılıyor, asıl ona bak.",
    "k": "Toprak reformu Atatürk'ün 1937 Meclis konuşmasındaki vasiyetiydi: topraksız çiftçi bırakılmamalı. Onu kendi sıralarımızdaki ağalar boğdu.",
    "m": "Jandarma dipçiğiyle vergi toplayan devlet birden köylünün dostu kesildi. Köylü tapudan önce bir gün rahat bırakılmak istiyordu.",
    "t": "Köy, milletin ruh köküdür. Ona toprak vermek iyi; ruhunu Ankara'dan gönderilen broşürle değiştirmeye kalkmak başka.",
    "s": "Ağanın partisi ağanın toprağını dağıtmaz. On yedinci maddenin altına imza atanların yarısı, maddenin uygulanmamasını da bekliyor."})

O("t45.5", "Potsdam'dan Gelen Notlar", "Truman, Stalin ve Churchill, ardından Attlee. Boğazlar masaya geldi: Stalin üs istedi, Truman uluslararası su yollarında serbest geçiş önerdi. Karar çıkmadı; her devletin görüşünü Ankara'ya ayrıca bildirmesi kararlaştırıldı.", [
    ("En azından hâlâ konuşuyorlar.", sov(3), 10), ("Montrö'nün değişebileceğini, üssün olamayacağını bildir.", bati(4) + pp(-20), 10)], P + "the_montreux_convention")
MKP_KUR = ack("mkp") + "hidden_effect = {\n" + gir(parti_ac("mkp") + "if = {\n\tlimit = {\n\t\tNOT = { has_country_flag = t45_yol_demirag }\n\t\tNOT = { has_country_flag = t45_dp_kuruldu }\n\t}\n" + gir(parti_adi("democratic", "muh2")) + "\n}\n") + "\n}\n"
SOL_KUR = ack("tsp") + ack("tsekp") + "hidden_effect = {\n" + gir(parti_ac("tsp") + parti_ac("tsekp") + "if = {\n\tlimit = { NOT = { has_country_flag = t45_yol_sosyalist } }\n" + gir(parti_adi("communism", "solyasal")) + "\n}\n") + "\n}\n"
O("t45.10", "Demirağ'ın Dilekçesi", "Demiryolu müteahhidi, uçak fabrikatörü Nuri Demirağ 7 Temmuz'da yeni dönemin ilk muhalefet partisini kurmak için başvurdu: Milli Kalkınma Partisi. Programda devletçiliğin bitmesi, cumhurbaşkanını halkın seçmesi ve doğulu öğrencilere bir üniversite var. Gazeteciler verdiği ziyafetlerdeki kuzulara bakıp partiye “Kuzu Partisi” adını taktı.", [
    ("Zararsız. Kurulsun.", MKP_KUR + rejim(0.06) + pop("democratic", 0.02), 15), ("Uçak fabrikasını geri açalım, partisiz olsun.", gecim(1) + "army_experience = 5\nadd_tech_bonus = { name = t45_kanat bonus = 0.5 uses = 1 category = air_equipment }\n", 2)], P + "industry")
O("t45.6", "Partiden İhraç", "Menderes ile Köprülü, Vatan gazetesindeki yazıları yüzünden 21 Eylül'de partiden çıkarıldı. Koraltan onları savununca sıra ona geldi. Bayar önce milletvekilliğinden, sonra partiden ayrıldı.", [
    ("Disiplin disiplindir.", rejim(-0.05) + pop("democratic", 0.04), 10), ("Kalsınlar, içeride tartışsınlar.", rejim(0.05) + pp(-40), 3)], P + "menderes_opposition")
O("t45.7", "1 Kasım Konuşması", "İnönü Meclis'i açarken sistemin bir eksiğini söyledi: hükümet partisinin karşısında bir parti bulunmaması. Tek dereceli seçime ve antidemokratik hükümlerin kaldırılmasına yeşil ışık yaktı.", [
    ("Kapı açıldı.", rejim(0.1) + bati(5) + pop("democratic", 0.03), 15), ("Kapı açıldı ama eşikte bir bekçi dursun.", rejim(0.04) + pp(40), 5)], P + "inonu_diplomacy", {
    "n": "Neden açtı? Savaş ekonomisinin yarattığı öfke, galiplerin demokrasiler olması, Sovyet baskısı karşısında Batı'ya duyulan ihtiyaç ve İnönü'nün kendi tercihi. Bunlardan birini seçip ötekileri atmak kolaydır ve yanlıştır.",
    "k": "Dünyada iktidarını gönüllü olarak sandığa koyan kaç tek parti lideri var? Bu, Cumhuriyet'in kendi tamamlanma hamlesiydi.",
    "m": "Kapıyı açan Paşa'nın gönlü değil, mecburiyetiydi. Millet o kapıya yirmi yıldır omuz veriyordu.",
    "t": "Demokrasi sözü güzel; ama konuşma yapıldığında Türkçülük davası hâlâ mahkemedeydi.",
    "s": "Muhalefet serbest, ama hangisi? Solun adı kürsüde geçmedi."})
O("t45.8", "Washington'un Boğazlar Notası", "2 Kasım'da ABD Büyükelçisi Wilson, Montrö'nün değiştirilmesine dair üç ilkeyi iletti: Boğazlar ticaret gemilerine her zaman açık, Karadeniz devletlerinin savaş gemilerine açık, ötekilere sınırlı. Üsten söz yoktu.", [
    ("Görüşmeye temel sayarız.", bati(6) + sov(2), 12), ("Montrö bize yetiyor.", bati(-3) + sd(0.03), 4)], P + "the_montreux_convention")
O("t45.9", "4 Aralık: Tan Matbaası", "Hüseyin Cahit Yalçın'ın “Kalkın Ey Ehli Vatan” yazısının ertesi günü, üniversiteli yaklaşık üç bin kişilik bir kalabalık Tan gazetesinin matbaasını ve sola yakın kitapçıları yıktı. Vali Lütfi Kırdar önceden uyarılmıştı. Polis seyretti.", [
    ("Kimse yakalanmasın.", bayrak("t45_tan_basildi") + rejim(-0.12) + sov(5) + bati(-4) + pop("communism", -0.02), 12),
    ("Saldıranları da seyredenleri de yargıla.", bayrak("t45_tan_basildi") + rejim(0.12) + pp(-60) + bati(6) + ist(-0.03), 3),
    ("Matbaanın önüne asker dik. Baskın olmasın.", rejim(0.1) + pp(-90) + pop("communism", 0.03) + sov(-3), 1)], PROT, {
    "n": "“Halkın öfkesi mi, devletin tertibi mi?” diye sormak yanlış soru. Öfke gerçekti, uyarılan vali de gerçekti. Sokak, açması kolay, kapatması zor bir musluktur.",
    "k": "Cumhuriyet'in matbaası Cumhuriyet'in gençlerine yıktırıldı. Aydınlanma adına utanılacak bir gündür.",
    "m": "Sovyet taleplerine karşı gençlik galeyana geldi; ama galeyanı kimin başlattığını sormak gerekir. Sokakla susturmanın sırası ertesi gün dindarın dergisine gelir.",
    "t": "Moskova Kars'ı isterken Tan'ın tutumu gençliği ateşledi. Atsız'ın çizgisindekiler ise hapiste olanların kendileri olduğunu hatırlattı.",
    "s": "Mürettipler hurufatı sokaktan topladı. Türkiye'de serbest seçimden önce serbest gazete yıkıldı."})
O("t45.11", "İki Profesörün Mektubu", "20 Aralık'ta Gürcü akademisyenler Canaşia ile Berdzenişvili'nin Sovyet gazetelerinde çıkan yazısı Ardahan, Artvin, Oltu, Tortum, İspir, Bayburt, Gümüşhane ve Giresun'a kadar Doğu Karadeniz'i “eski Gürcü toprağı” diye istedi.", [
    ("Basına belge ver, sesini yükselt.", sd(0.06) + sov(3) + bati(3), 12), ("Profesörlere profesörler cevap versin.", sov(1) + pp(20), 5)], SOVY)
O("t45.12", "7 Ocak 1946: Demokrat Parti", "Bayar partinin kuruluş dilekçesini verdi. Genel başkan Bayar, kurucular Menderes, Köprülü, Koraltan. İlk gün “danışıklı dövüş” diyenler çoğunluktaydı, birkaç ayda teşkilatın yetişemediği kadar üye yazıldı.", [
    ("Hayırlı olsun.", bayrak("t45_dp_kuruldu") + parti("democratic", "dp") + rejim(0.1) + pop("democratic", 0.08) + bati(4) + "hidden_effect = { country_event = { id = t45.156 days = 1 } }\n", 15),
    ("Dilekçeyi işleme koyma.", rejim(-0.25) + bati(-12) + ist(-0.08) + pop("democratic", 0.06) + subay(8) + bayrak("t45_dp_yasak"), 0)], P + "menderes_opposition", {
    "n": "Yeni parti yabancı bir şey önermedi: laiklik, milliyetçilik, devletin biraz geri çekilmesi. Asıl yenilik programda değil, köylünün ilk kez bir memurdan şikâyet edebileceği adres bulmasındaydı.",
    "k": "Programında altı ok duruyordu. Hangisinin süs, hangisinin temel olduğunu zaman gösterecek.",
    "m": "Demirkırat dediler, çünkü şahlanışı gördüler. Köylü yirmi yıl sonra kasabaya başı dik indi.",
    "t": "Milli Şef düzeni çatlıyor, iyi. Ama bu dört isim, Türkçüler tabutluktayken ses çıkarmadı.",
    "s": "Bir ağa, bir banker, bir profesör, bir vali. İşçi yine yok. Programda sendika yazıyor; yazıya bakıp bekleyelim mi?"})
O("t45.13", "Missouri Dolmabahçe'de", "Washington'da 1944'te ölen Büyükelçi Münir Ertegün'ün naaşı 5 Nisan'da dünyanın en ünlü zırhlısıyla geldi. Japonya'nın teslim belgesi bu geminin güvertesinde imzalanmıştı. İstanbul'da hatıra pulu basıldı, sokaklar yıkandı, esnafa İngilizce tabela yazdırıldı.", [
    ("Hoş geldin Missouri.", bati(7) + sov(-4) + ist(0.03), 15), ("Törenle karşıla, mesafeni koru.", bati(3) + sov(-2) + sd(0.02), 4)], E_ + "generic_read_write", {
    "n": "Bir geminin verdiği mesaj gemiden büyüktü. Ama gemi bir hafta kaldı, söz vermedi. Küçük devletler büyük devletlerin jestlerini okumayı geçim kaynağı gibi öğrenir.",
    "k": "Bağımsızlığı tek başına kazanmış bir ülkenin bir zırhlıya bu kadar sevinmesi düşündürücüydü.",
    "m": "Moskof'a karşı bir dost göründü. Denize düşen yılana da gemiye de sarılır.",
    "t": "Topları Karadeniz'e bakmalıydı; biz ona güldük, çiçek attık.",
    "s": "Karşılama için genelev sokağı bile boyatıldı. Bağımlılık çiçekle başladı."})
O("t45.14", "Altı Aylık Bahar", "Cemiyetler Kanunu'nun değişmesiyle Esat Adil'in Türkiye Sosyalist Partisi ve Dr. Şefik Hüsnü'nün Türkiye Sosyalist Emekçi ve Köylü Partisi kuruldu. İstanbul, İzmir, Zonguldak ve Adana'da sendikalar birbiri ardına açılıyor.", [
    ("İzin ver. Demokrasi seçici olmaz.", SOL_KUR + bayrak("t45_sol_yasal") + rejim(0.12) + pop("communism", 0.06) + bati(-1), 8),
    ("İzin ver, kayıtlarını tut.", SOL_KUR + bayrak("t45_sol_yasal") + bayrak("t45_sol_fisli") + rejim(0.05) + pop("communism", 0.04) + pp(40), 12)], E_ + "worker_protests")
O("t45.15", "21 Temmuz 1946: İlk Tek Dereceli Seçim", "Seçim öne alındı; muhalefet hazırlıksız. Kanuna göre oy açıkta kullanılacak, sayım gizli yapılacak, sandık kurullarında yargıç bulunmayacak. Sayımdan sonra oy pusulaları yakılacak. Bazı illerden tutanakların değiştirildiği haberi geliyor.", [
    ("Sonuç neyse o. (Tarihî: CHP 397, DP 61)", fikir_ekle("t45_hileli_sandik") + rejim(-0.1) + bati(-5) + subay(15) + pp(75), 14, "NOT = { has_country_flag = t45_dp_yasak }"),
    ("Açık sayım, gizli oy. Kaybedersek kaybedelim.", bayrak("t45_serbest_secim") + rejim(0.25) + bati(12) + subay(-15) + durust_secim(), 3, "NOT = { has_country_flag = t45_dp_yasak }"),
    ("Tek liste, tek parti. Muhalefet zaten yasak.", fikir_ekle("t45_hileli_sandik") + rejim(-0.15) + bati(-12) + subay(12) + pp(50), 5, "has_country_flag = t45_dp_yasak"),
    ("Yasağı kaldır, Demokratlar da girsin.", "clr_country_flag = t45_dp_yasak\n" + bayrak("t45_dp_kuruldu") + parti("democratic", "dp") + rejim(0.25) + bati(8) + pp(-80) + subay(-8) + durust_secim(), 5, "has_country_flag = t45_dp_yasak"),
    ("Seçimi bir yıl ertele.", rejim(-0.15) + ist(-0.05) + bati(-8) + pop("democratic", 0.05) + subay(8) + "hidden_effect = { country_event = { id = t45.155 days = 365 } }\n", 1)], E_ + "election_vote", {
    "n": "Kimin gerçekten kazandığını bilemeyiz, çünkü bilmemizi sağlayacak kâğıtlar yakıldı. Bildiğimiz şu: usul hileye elverişliydi, kullanıldı ve DP ülke çapında yeterli aday bile çıkaramamıştı. Seçim çalındı demek de, yine kazanırdı demek de bu boşluğu doldurmaz.",
    "k": "Geçiş kusurluydu, ama durdurulmadı. Lekeyi silmenin tek yolu, bir sonraki sandığı hâkime teslim etmek.",
    "m": "Milletin oyunu sobada yaktılar. Anadolu buna tek kelimeyle ad koydu: “sopalı seçim”.",
    "t": "Ne birinciye ne ikinciye inandık. Sandıkta milletin adı vardı, davası yoktu.",
    "s": "Sosyalistler seçime yetişmedi, sendikacıların peşinde sivil polis vardı. Açık oy, işçinin patronunun önünde oy vermesi demekti."})
O("t45.16", "7 Ağustos: Sovyet Notası", "Moskova Boğazlar için beş maddelik bir nota verdi. Dördüncü madde rejimi yalnız Karadeniz devletlerinin belirlemesini, beşinci madde Boğazlar'ın Türkiye ile Sovyetler tarafından ortak savunulmasını istiyordu. Aynı günlerde Truman danışmanlarına bunun için savaşı göze aldığını söyledi.", [
    ("Dört ve beşinci maddeyi reddet.", sov(7) + bati(7) + sd(0.07), 15),
    ("Cevabı Londra ve Washington ile birlikte yaz.", sov(4) + bati(10) + pp(-30), 10),
    ("İlk üç maddeyi görüşmeyi öner.", sov(-5) + bati(-7), 4)], SOVY, {
    "n": "Ankara'da herkes Moskova'nın ne istediğini biliyor. Moskova'nın ne kadar istediğini bilen yok. Devletler böyle günlerde niyete değil, sınırın öbür yanındaki tank sayısına bakar.",
    "k": "Montrö'yü 1936'da masada almıştık, 1946'da masada koruduk.",
    "m": "Ayasofya'nın gölgesine göz diken, sonunda notayla geldi.",
    "t": "Nota karşısında uyanan devletin önünde iki yıllık bir Türkçü uyarısı duruyordu.",
    "s": "Moskova'nın her notası Türkiye'de bir sendikanın kapısına kilit oldu."})
O("t45.17", "7 Eylül Kararları", "Hükümet ilk büyük devalüasyonu ilan etti. Dolar 131 kuruştan 280 kuruşa çıktı, ithalat serbestleşti. Resmî gerekçe ihracattı, uluslararası kuruluşlara katılma hazırlığı da sayıldı.", [
    ("Acı ilaç.", gecim(8) + bati(6), 12), ("İthalatı açma, yalnızca kuru düzelt.", gecim(4) + bati(2) + pp(-25), 5), ("Devalüasyon yok.", bati(-6) + gecim(2) + pp(40), 2)], P + "industry")
O("t45.18", "Markopaşa", "Sabahattin Ali, Aziz Nesin, Rıfat Ilgaz ve çizer Mustafa Uykusuz'un haftalık mizah gazetesi altı bin basılıp altıncı sayısında yetmiş bini buldu. Kapatıldıkça adı değişiyor: Malumpaşa, Merhumpaşa, Alibaba. Künyesinde şu yazıyor: “Yazarları hapishanede olmadığı zamanlarda çıkar.”", [
    ("Gülmek serbest.", bayrak("t45_markopasa") + rejim(0.06) + ist(0.02) + pp(-25), 5), ("Topla.", bayrak("t45_markopasa") + rejim(-0.06) + pop("communism", 0.02), 10)], E_ + "journalists_speech")
DPYOK = "NOT = { has_country_flag = t45_dp_kuruldu }\n"   # Demokrat Parti'nin hiç kurulmadığı ülke
dsl.DESC_BASKA["t45.19"] = (DPYOK, "İstanbul'da sıkıyönetim 1940'tan beri kalkmadı; komutanlığın bir tebliği mahkeme kararının yerini tutuyor. Tebliğ bugün çıktı. Esat Adil'in Türkiye Sosyalist Partisi de, Dr. Şefik Hüsnü'nün Türkiye Sosyalist Emekçi ve Köylü Partisi de kapatıldı. Onlarla birlikte altı ayda kurulan sendikalar ve Sendika, Ses, Gün, Yığın. Kırktan fazla kişi tutuklu.\\n\\nHaziranda Cemiyetler Kanunu değişince açılan kapı, aralıkta bir kâğıtla kapandı. Meclis'te itiraz edecek bir parti yok; itiraz eden de çıkmadı.\\n\\n§YTarihçinin notu:§! Gerçekte mecliste Demokrat Parti vardı, o da sesini çıkarmadı.")
dsl.DESC_BASKA["t45.29"] = (DPYOK, "Pazar sabahı. Gerçekte bugün duvarlarda havaya kalkmış bir el ve “Yeter! Söz milletindir” yazısı olacaktı. Senin Türkiye'nde o partiyi kuracak dört kişi dilekçesini vermedi; sebebini kendin yazdın.\\n\\nBir muhtar yine de okulun sırasını düzeltti, belki sandık gelir diye. Öğleye kadar bekledi.\\n\\nBugün sandık kurulacak mı, kurulursa içinden ne çıkacak, bunu da kurduğun ülke belirliyor.\\n\\n§YTarihçinin notu:§! Rakipsiz kalan iktidar kavgadan kurtulur, haberden de kurtulur. Memlekette ne olup bittiğini ona söyleyecek biri kalmamıştır. (Muhtar kurgudur.)")
O("t45.19", "16 Aralık: Bahar Bitti", "İstanbul Sıkıyönetim Komutanlığı iki sosyalist partiyi, sendikaları, Sendika, Ses, Gün, Yığın gibi yayınları kapattı. Kırktan fazla kişi tutuklandı.", [
    ("Kapatma kararını uygula.", "if = {\n\tlimit = { NOT = { has_country_flag = t45_yol_sosyalist } }\n\tclr_country_flag = t45_pt_tsp\n\tclr_country_flag = t45_pt_tsekp\n" + gir(parti_adi("communism", "sol")) + "\n}\n" + "clr_country_flag = t45_sol_yasal\n" + rejim(-0.12) + bati(2) + pop("communism", -0.04) + sov(3) + "if = {\n\tlimit = { has_country_flag = t45_sol_fisli }\n" + gir(pop("communism", -0.03) + pp(40)) + "\n}\n", 12),
    ("Mahkemeye bırak, sıkıyönetime değil.", rejim(0.08) + pp(-60) + ist(-0.02) + pop("communism", 0.02), 3),
    ("Açık kalsınlar.", rejim(0.15) + bati(-4) + pop("communism", 0.06) + pp(-90), 1)], E_ + "worker_protests", {
    "n": "Altı ay, bir hareketin olgunlaşması için kısa, listelenmesi için yeterli bir süreydi. Denetimli geçişin sınırı çizilmişti: merkezin sağında rekabet var, solunda yok.",
    "k": "Anayasanın verdiğini sıkıyönetim aldı. Hukuk devleti isteyenlerin itiraz etmesi gereken gün buydu.",
    "m": "Komünist sayılan kapatıldı, kimse sesini çıkarmadı. Bugün onlara susan, yarın kendine susulmasına şaşmasın.",
    "t": "Moskova'nın kolu kesildi. Ama aynı sıkıyönetim bizi de bilirdi.",
    "s": "Sendikanın tabelasını indirirken bir işçi sordu: “Biz ne yaptık?” Üye olmuştunuz."})
O("t45.20", "12 Mart 1947", "Truman Kongre'de konuştu: “Silahlı azınlıkların ya da dış baskıların boyunduruk girişimlerine direnen özgür halkları desteklemek.” Yunanistan ve Türkiye için 400 milyon dolar istedi, 100 milyonu Türkiye'nin.", [
    ("Yardımı kabul et.", bati(8) + sov(-6) + fikir_ekle("t45_truman_yardimi"), 15),
    ("Kabul et ama denetim maddesini tartış.", bati(4) + sov(-4) + fikir_ekle("t45_truman_yardimi") + pp(-30) + sd(0.03), 5),
    ("Teşekkür et, alma.", bayrak("t45_truman_ret") + bati(-15) + sov(-8) + ist(-0.02) + sd(0.05), 1)], P + "britain", {
    "n": "Londra 21 Şubat'ta Yunanistan ile Türkiye'nin yükünü taşıyamayacağını bildirmişti. İki ay içinde bir imparatorluk çekildi, yerine başkası geldi. Türkiye tercih yapmadan önce tercihlerin listesi değişti.",
    "k": "Para geldi, traktör geldi, denetim maddesi de geldi. Silahı veren, nerede kullanılacağını da söylüyor.",
    "m": "Komünizme karşı hür dünyanın yanında olmak doğruydu. Yanında olmakla içinde erimek arasındaki farkı sonra öğrendik.",
    "t": "Moskof'a karşı silah kimden gelirse gelsin; ama asıl silah Türk'ün iradesidir.",
    "s": "Yüz milyonun çoğu silahtı. Ekmek isteyen köye top geldi."}, )
O("t45.21", "Fakültede Tasfiye", "Dil ve Tarih-Coğrafya Fakültesi'nde Pertev Naili Boratav, Behice Boran, Niyazi Berkes ve Muzaffer Şerif'in çevresi hedefte. Kürsülerin ödeneğinin kaldırılması konuşuluyor.", [
    ("Kürsüleri kapat.", fikir_ekle("t45_beyin_gocu") + rejim(-0.08) + pp(40), 10), ("Üniversite özerktir, dokunma.", rejim(0.1) + pp(-70) + bati(2) + "add_tech_bonus = { name = t45_ordprof bonus = 0.5 uses = 1 category = electronics }\n", 4),
    ("Kürsü halkın. Kapatan, derlenen türküleri de kapatmış olur.", rejim(0.06) + pp(-25) + ist(0.02), 6, "has_country_flag = t45_boratav_kurtuldu")], YAZ, {
    "n": "Üniversiteler bir ülkenin en yavaş büyüyen, en hızlı yıkılan kurumlarıdır. Yıkanların çoğu o gün memleketi kurtardığına gerçekten inanır.",
    "k": "Atatürk'ün “en hakiki mürşit” dediği kapı, onun partisinin eliyle kilitlendi.",
    "m": "Üniversiteyi fikir kavgasına meydan eden zihniyet, yıllarca dindarı zaten kapıdan almamıştı.",
    "t": "Kızıl kürsüler meselesi bizim 1944'te söylediğimizdi. Bize kulak verseler mahkemeye değil kürsüye gidilirdi.",
    "s": "Köyleri gezen kadın hocaya “köyde ne arıyordun” diye soruldu."})
O("t45.22", "12 Temmuz 1947: Hakem", "Aynı gün iki metin: Ankara'da ABD yardım antlaşması imzalandı, akşam radyoda İnönü'nün beyannamesi okundu. İki partiye eşit mesafede olduğunu, muhalefetin hayat hakkını güvenceye aldığını bildirdi.", [
    ("Cumhurbaşkanı partiler üstüdür.", bayrak("t45_hakem") + "clr_country_flag = t45_dp_yasak\n" + subay(-10) + rejim(0.15) + ist(0.06) + bati(5) + fikir_sil("t45_sansur") + pop("democratic", 0.03), 15), ("Muhalefet haddini bilsin, geri adım yok.", rejim(-0.15) + ist(-0.05) + bati(-7) + subay(12) + pp(80), 1)], P + "inonu_diplomacy")
O("t45.23", "Istranca'da Bir Ceset", "Sabahattin Ali, yeni bir mahkûmiyetten kaçmak için Bulgaristan'a geçmek isterken 2 Nisan 1948'de Kırklareli yakınında başına vurularak öldürüldü. Yanındaki kılavuz Ali Ertekin'in emniyetle bağı olduğu söyleniyor.", [
    ("Dosyayı kapat.", bayrak("t45_sabahattin_oldu") + rejim(-0.08) + bati(-3) + ist(-0.02), 10),
    ("Ertekin'in arkasında kim var, araştır.", bayrak("t45_sabahattin_oldu") + rejim(0.08) + pp(-70), 3),
    ("O gece sınıra haber ver: vurulmayacak.", "hidden_effect = { country_event = { id = t45.186 days = 420 } }\n" + rejim(0.05) + pp(-100) + pop("communism", 0.02), 1)], YAZ, {
    "n": "Cinayetin arkasındaki karar zinciri belgeyle kapanmış değil; katilin emniyetle ilişkisi ise kendi ifadesinde geçiyor.",
    "k": "Cumhuriyet'in Almanya'ya okumaya gönderdiği öğretmen, kendi ülkesinden kaçarken öldürüldü.",
    "m": "Fikrine katılmadığımız bir adamın ormanda öldürülmesine susan, yarın kendi mahkûmuna da susulacağını bilmelidir.",
    "t": "Atsız ile Sabahattin Ali'nin kavgası 1944'ün kıvılcımıydı. O kavganın sonunun orman değil mahkeme olması gerekirdi.",
    "s": "“Başın öne eğilmesin” demişti Sinop'ta. Başına vurdular."})
O("t45.24", "Marshall Listesi", "4 Temmuz 1948'de Türkiye ile ABD arasındaki iktisadi iş birliği antlaşması imzalandı. Washington'ın uzmanları ağır sanayi değil tarım ve yol öneriyor.", [
    ("Traktör ve yol.", gecim(-7) + bati(6) + bina(346, "industrial_complex"), 14), ("Çelik isteriz.", bati(-2) + pp(-40) + bina(356, "industrial_complex"), 4)], P + "industry")
MP_KUR = kur("mp")
O("t45.25", "Millet Partisi Kuruluyor", "DP'den kopanlar, Mareşal Çakmak'ın fahrî başkanlığında 20 Temmuz'da yeni bir parti kurdu. Demokratları CHP ile danışıklı olmakla suçluyorlar; geleneklere ve dine saygı programın ilk sayfasında.", [
    ("Üçüncü bir ses. İyi olur.", MP_KUR + rejim(0.06) + pop("democratic", -0.02), 12), ("Takibe al.", MP_KUR + rejim(-0.05) + pp(25) + subay(2), 5)], GOST)
O("t45.26", "Londra 1948: Altı Altın", "Güreşçiler minderden altı altın madalyayla indi: Nasuh Akar, Gazanfer Bilge, Celal Atik, Yaşar Doğu, Mehmet Oktav, Ahmet Kireççi. Atletizmde Ruhi Sarıalp üç adımda bronz aldı. Yeşilköy'de yüz binler bekliyor.", [
    ("Omuzlarda taşıyın!", fikir_ekle("t45_olimpiyat") + ist(0.05) + "if = { limit = { has_country_flag = t45_olimpiyat_hazirligi } add_political_power = 75 }\n", 10)], P + "upheaval_celebration")
O("t45.27", "Atlantik Paktı Bizsiz", "4 Nisan 1949'da on iki devlet Washington'da imza attı. Türkiye yok. İtalya'nın alınıp Türkiye'nin dışarıda kalması Ankara'da “terk edildik” duygusu yarattı.", [
    ("Kapıyı çalmaya devam et.", bati(5) + sov(3), 14), ("Demek ki kendi ayağımıza kalkacağız.", bati(-5) + sd(0.05) + pp(50), 4)], P + "inonu_diplomacy")
O("t45.28", "Mareşal'in Cenazesi", "Fevzi Çakmak 10 Nisan'da öldü. Radyo olağan yayınına devam edince öfkelenen kalabalık tabutu omuzladı, tekbirler ve Arapça dualarla Eyüp'e yürüdü. Laiklik tartışması seçime bir ay kala sokağa çıktı.", [
    ("Radyo yayını kessin, devlet töreni yapılsın.", ist(0.03) + rejim(0.04), 8), ("Kalabalığı dağıt.", ist(-0.06) + pop("democratic", 0.06), 4)], GOST, {
    "n": "Bir cenaze, yirmi yıl görülmeyen bir toplumsal kalabalığı görünür kıldı. Radyo müdürünün küçük kararı, büyük bir kırgınlığın adresi oldu.",
    "k": "Cumhuriyet'in mareşali, Cumhuriyet'e karşı bir gösteriye bahane edildi.",
    "m": "Devlet Mareşal'ine radyoda Kur'an okutmadı, millet omuzunda taşıdı.",
    "t": "1944'te bizi savunmaya çağrılan, sessizce emekli edilen adamdı. Onu da unuttular.",
    "s": "Mareşal Nâzım'ın mahkemesinde de vardı. Yine de radyonun susması halkın gözünde ayıptı."})
SEC = "if = {\n\tlimit = { NOT = { has_government = %s } }\n%s\n}\n"
GECE = "hidden_effect = {\n\tif = {\n\t\tlimit = { has_government = neutrality NOT = { has_country_flag = t45_cunta } }\n\t\tcountry_event = { id = t45.167 hours = 8 }\n\t}\n}\n"  # devirden önce sorulur
TEMIZ = fikir_sil("t45_milli_sef") + fikir_sil("t45_hileli_sandik") + fikir_sil("t45_cunta_ruhu") + "clr_country_flag = t45_cunta\n" + parti("neutrality", "chp") + bayrak("t45_serbest_secim")
NISPI = "has_country_flag = t45_nispi\ndemocratic < 0.55\n"
_S50 = [
    ("Demokratlar kazandı.", GECE + iktidar("democratic", "bayar_l", True) + bayrak("t45_bayar_secildi") + fikir_ekle("t45_ezici_cogunluk") + rejim(0.2) + bati(8) + gecim(-4) + TEMIZ, 15, "democratic > 0.38\nhas_country_flag = t45_dp_kuruldu\nNOT = { AND = { " + NISPI.replace("\n", " ") + "} }\nNOT = { has_country_flag = t45_yol_mukaddes }\nNOT = { has_country_flag = t45_yol_demirag }\nNOT = { has_country_flag = t45_utopya }"),
    ("Kimse tek başına kazanamadı: koalisyon.", GECE + iktidar("democratic", "bayar_l", True) + bayrak("t45_bayar_secildi") + fikir_ekle("t45_koalisyon") + rejim(0.3) + bati(8) + TEMIZ, 14, NISPI + "democratic > 0.25\nhas_country_flag = t45_dp_kuruldu\nNOT = { has_country_flag = t45_yol_mukaddes }\nNOT = { has_country_flag = t45_yol_demirag }\nNOT = { has_country_flag = t45_utopya }"),
    ("Milli Kalkınma Partisi kazandı. Kimse inanamıyor.", GECE + iktidar("democratic", "demirag_l", True) + parti("democratic", "mkp") + rejim(0.15) + bati(4) + TEMIZ, 10, "democratic > 0.38\nhas_country_flag = t45_yol_demirag"),
    ("Millet Partisi kazandı, Mareşal'i göremeden.", GECE + iktidar("democratic", "hbayur_l", True) + parti("democratic", "mp") + rejim(0.2) + bati(4) + TEMIZ, 10, "democratic > 0.42\nhas_country_flag = t45_yol_senato"),
    ("Millet Partisi ve Büyük Doğu kazandı.", GECE + iktidar("democratic", "necipfazil_l", True) + parti("democratic", "bd") + rejim(0.15) + bati(2) + TEMIZ, 10, "democratic > 0.45\nhas_country_flag = t45_yol_mukaddes"),
    ("Halk Partisi bu kez hakkıyla kazandı.", "set_politics = { ruling_party = neutrality elections_allowed = yes }\n" + rejim(0.2) + bati(8) + subay(-10) + bayrak("t45_serbest_secim") + fikir_sil("t45_hileli_sandik"), 5, "neutrality > 0.42\nNOT = { has_country_flag = t45_cunta }"),
    ("Halk cephesi kazandı.", iktidar("communism", "esatadil_l", True) + rejim(0.1) + bati(-15) + bayrak("t45_serbest_secim"), 5, "communism > 0.35")]
O("t45.29", "14 Mayıs 1950", "Gizli oy, açık sayım, hâkim denetimi. Katılım yüzde 89. Tarihte DP yüzde elliyi aşan oyla dört yüzü aşkın sandalye aldı, CHP yüzde 40 dolayında oyla yetmiş kadar sandalyede kaldı. Çoğunluk sistemini CHP korumuştu.\\n\\nSenin Türkiye'nde sandıktan ne çıkacağını kurduğun ülke belirliyor.", _S50 + [
    ("Sandık düzeni değiştirmedi, hükümet yenilendi.", rejim(0.12) + bati(5) + ist(0.03) + bayrak("t45_serbest_secim") + fikir_sil("t45_hileli_sandik"), 8, yedek(_S50, "NOT = { has_government = fascism }\nNOT = { has_government = communism }")),
    ("Seçim yapılmayacak.", rejim(-0.3) + bati(-15) + ist(-0.12) + subay(20) + pp(100) + pop("democratic", 0.08), 0, "NOT = { has_government = democratic }"),
    ("Mevcut düzen sandığa gerek duymuyor.", pp(25), 3, "OR = {\n\thas_government = fascism\n\thas_government = communism\n}")], E_ + "election_vote", {
    "n": "Bir parti yirmi yedi yıl sonra seçimle gitti ve gitti. Bunun için hem gitmeyi kabul eden birine, hem de onu gönderecek kadar değişmiş bir topluma ihtiyaç vardı. Seçim sistemi ise on beş puanlık farkı ezici bir çoğunluğa çevirdi. Kazananın sınavı burada başlar.",
    "k": "Kaybedeceği seçimi yaptırmak büyük iştir. Ama açılan kapıdan devrimlerle hesabı olanlar da girdi.",
    "m": "Beyaz ihtilal! Millet ilk kez kendi evinin anahtarını eline aldı.",
    "t": "Şef gitti, zihniyeti kaldı. Yine de ertesi sabah nefes almak kolaydı.",
    "s": "Emekçi jandarmadan kurtulmak için oy verdi. Ağa da aynı sandığa oy attı. Bakalım sandık kimi dinleyecek."})
O("t45.30", "Haziran 1950: Ezan", "Yeni Meclis 16 Haziran'da Arapça ezanı suç olmaktan çıkardı. CHP milletvekilleri de lehte oy kullandı. Türkçe ezan yasaklanmadı, ama ertesi gün hiçbir minarede duyulmadı.", [
    ("Serbest olsun.", bayrak("t45_ezan_serbest") + ist(0.05) + pop("democratic", 0.04), 14, "NOT = { has_country_flag = t45_ezan_serbest }"), ("Kanun olduğu gibi kalsın.", ist(-0.05) + pp(30) + pop("democratic", 0.02), 4, "NOT = { has_country_flag = t45_ezan_serbest }"), ("Biz bunu çoktan çözdük.", pp(20), 10, "has_country_flag = t45_ezan_serbest")], GOST, {
    "n": "On sekiz yıllık bir uygulamanın bir günde, tek bir direniş olmadan bitmesi, toplumda ne kadar tutunduğunu gösterir.",
    "k": "Türkçe ibadet, dinin anlaşılması içindi. Karşılığında ne verildiği hiç sorulmadı.",
    "m": "Bursa'da ikindi ezanını duyanlar secdeye kapandı. Bunu yaşamayan anlayamaz.",
    "t": "Ezanın Türkçesi de bizim, aslı da. Kavga çıkaranın derdi ezan değildi.",
    "s": "Ezan geri geldi, grev hakkı gelmedi. Sembol ucuz, ekmek pahalı."})
HAZIR = "if = {\n\tlimit = { has_country_flag = t45_kore_hazir }\n\tarmy_experience = 15\n" + gir(bati(3)) + "\n}\n"  # Kunuri odağı yapıldıysa
O("t45.31", "Kore'ye Asker", "25 Temmuz 1950'de hükümet, Meclis'e sormadan Kore'ye 4.500 kişilik bir tugay göndereceğini açıkladı. Behice Boran'ın Barışseverler Cemiyeti karşı çıktı, tutuklandılar.", [
    ("Tugay gitsin.", HAZIR + bati(18) + sov(3) + "add_manpower = -4500\n" + bayrak("t45_korede"), 14),
    ("Önce Meclis'e sor, sonra gönder.", HAZIR + bati(14) + rejim(0.08) + pp(-50) + "add_manpower = -4500\n" + bayrak("t45_korede") + bayrak("t45_kore_meclis"), 5),
    ("Hastane gemisi gönder, asker değil.", bati(3) + ist(0.03), 3)], P + "turkish_soldiers", {
    "n": "Tugay, Atlantik kapısının bedeli; karar alanlar bunu saklamıyor. Hükümetin Meclis'e sormaması ise ayrı bir hesap.",
    "k": "“Zorunlu olmadıkça savaş cinayettir” diyenin ülkesi, Meclis kararı olmadan savaşa gitti.",
    "m": "Mehmetçik dünyanın öbür ucunda komünizme süngü taktı. Dualar Kore'ye kadar gitti.",
    "t": "Türk süngüsünün namı Asya'ya geri döndü; soydaşın sınırına değil ama.",
    "s": "Askerin maliyeti sentle hesaplanıyor. Barış isteyen kadın doçenti hapse attılar."})
O("t45.32", "18 Şubat 1952", "Meclis, Kuzey Atlantik Antlaşması'nı onayladı. Yunanistan'la aynı gün üye olundu.", [
    ("Üyeyiz.", "if = { limit = { USA = { is_faction_leader = yes } is_in_faction = no } USA = { add_to_faction = TUR } }\n" + fikir_ekle("t45_nato") + sov(-15), 10, kosul("bati", 70) + "NOT = { has_country_flag = t45_natoda }\nis_in_faction = no"),
    ("Bu kapı bize kapalı kaldı.", sov(4), 3, "NOT = { has_country_flag = t45_natoda }"), ("Zaten içerideyiz.", bati(3), 10, "has_country_flag = t45_natoda")], P + "britain")
O("t45.33", "Ekim 1953: Anıttepe", "Atatürk'ün naaşı on beş yıl sonra Etnografya Müzesi'nden Anıtkabir'e taşınacak. Her ilden bir avuç toprak geldi.\\n\\nSekiz yılın hesabı da burada tutuluyor. Mod bundan sonra da oynanabilir, ama anlatılan hikâye burada tamamlanıyor.", [("Saygı duruşu.", ist(0.05) + pp(50), 10)], P + "upheaval_celebration")
O("t45.34", "Nâzım'ın Açlık Grevi", "8 Nisan 1950'de Bursa Cezaevi'nde Nâzım Hikmet açlık grevine başladı. On iki yıldır, orduyu isyana teşvik suçlamasıyla yatıyor; avukatı Mehmet Ali Sebük dosyadaki hukuksuzluğu yazı dizisiyle anlattı. Orhan Veli, Oktay Rifat ve Melih Cevdet üç günlük greve katıldı.", [
    ("Af çıkar, şair çıksın.", bayrak("t45_nazim_ozgur") + rejim(0.1) + bati(4) + pop("communism", 0.03), 10), ("Çıksın ama askere alın.", bayrak("t45_nazim_ozgur") + bayrak("t45_nazim_kacacak") + rejim(-0.03) + pp(30), 6), ("İçeride kalsın.", "clr_country_flag = t45_nazim_ozgur\n" + rejim(-0.1) + bati(-5), 1)], YAZ, {
    "n": "1938'in mahkûmiyeti, askerî öğrencilerin dolabından çıkan, kitapçıda satılan kitaplara dayanıyordu.",
    "k": "Kuvâyi Milliye Destanı'nı, onu hapseden devletin kurtuluşunu anlatmak için hapiste yazdı.",
    "m": "Yolumuz ayrıydı. Ama şaire yirmi sekiz yıl veren mahkeme, yarın kimin şiirinden ne çıkarır, bilinmez.",
    "t": "Siyaseti bizim siyasetimiz değil. Şiiri ise Türkçenin malıdır, kimseye bırakmayız.",
    "s": "İçeride on iki yıl, tek tek, çentik çentik sayıldı."})
O("t45.35", "İhtilal Gecesi", "Saat 03.10. Telgrafhane elimizde. Haydarpaşa'da makinistler kazanları söndürdü. Selimiye'den ses yok.", [
    ("Sokağa, herkes sokağa!", iktidar("communism", "husnu_l", False) + "start_civil_war = { ideology = neutrality size = 0.45 }\n" + bati(-25) + sov(-15), 5),
    ("Ordudaki dostlar hazır. Kan dökmeden.", iktidar("communism", "esatadil_l", False) + ist(-0.15) + bati(-20) + "army_experience = -20\n", 3, "has_army_experience > 30\ncommunism > 0.35"),
    ("Dağılın. Halk henüz hazır değil.", ulku(-20) + pop("communism", -0.05), 2)], E_ + "generic_riot")
O("t45.36", "Şafak 04.30", "Ankara'da iki bölük yola çıktı. Harbiye'nin ışıkları yanık. Radyoevinin önündeki nöbetçi üsteğmeni tanıyor ve kenara çekiliyor.", [
    ("Radyoyu alın. Türkeş okuyacak.", iktidar("fascism", "turkes_l", False) + fikir_sil("t45_milli_sef") + ist(-0.15) + bati(-15) + rejim(-0.3) + "start_civil_war = { ideology = neutrality size = 0.35 }\n", 5),
    ("Atsız'ı Çankaya'ya çıkarın, kışla kışlada kalsın.", iktidar("fascism", "atsiz_l", False) + fikir_sil("t45_milli_sef") + ist(-0.2) + bati(-15) + rejim(-0.2), 3, "fascism > 0.35\nhas_country_flag = t45_kislada_ant"),
    ("Geri dönün. Böyle kazanılan vatan kalmaz.", ulku(-20) + rejim(0.05), 2)], P + "turkish_soldiers")
O("t45.37", "Ne Kadar Terhis?", "Kışlalarda yarım milyonun çok üstünde asker var. Hazine her ay kanıyor, köy çift sürecek el bekliyor, sınırın öbür yanında Kızıl Ordu.", [
    ("Kademeli. Önce yaşlı tertipler.", fikir_sil("t45_silah_altinda") + fikir_ekle("t45_yarim_terhis") + gecim(-6) + sov(3), 14),
    ("Hepsi evine.", fikir_sil("t45_silah_altinda") + fikir_ekle("t45_terhis") + gecim(-14) + sov(10) + ist(0.06), 4, "NOT = { " + kosul("sov", 60).strip() + " }"),
    ("Kimse. Sınır bekleyecek.", gecim(4) + sov(-4) + sd(0.04), 4)], P + "turkish_soldiers")

# ============ KOMŞULAR ============
AZ = lambda on: varsa("PER", on)
O("t45.50", "Tebriz'de Yeni Hükümet", "12 Aralık 1945. Cafer Pişeveri'nin Azerbaycan Demokrat Fırkası, Kızıl Ordu'nun gölgesinde özerk hükümet ilan etti. Okullarda Türkçe ders başladı. Tahran'ın askerleri Kazvin'de Sovyet birliklerince durduruldu.", [
    ("Tahran'ın bütünlüğünü destekle.", bayrak("t45_iran_destek") + varsa("PER", opinyon("PER", "t45_yardim")) + bati(5) + sov(3) + "set_global_flag = t45_iran_bunalimi\nhidden_effect = { AZR = { transfer_state = 1000 set_politics = { ruling_party = communism elections_allowed = no } } SOV = { puppet = AZR } }\n", 14),
    ("Türkçe okullara kulak ver, sesini çıkarma.", sov(1) + pop("fascism", 0.02) + "set_global_flag = t45_iran_bunalimi\nhidden_effect = { AZR = { transfer_state = 1000 set_politics = { ruling_party = communism elections_allowed = no } } SOV = { puppet = AZR } }\n", 5),
    ("Tebriz'le gizli bir hat kur.", bayrak("t45_tebriz_hatti") + sov(-3) + bati(-6) + "set_global_flag = t45_iran_bunalimi\nhidden_effect = { AZR = { transfer_state = 1000 set_politics = { ruling_party = communism elections_allowed = no } } SOV = { puppet = AZR } }\n", 1)], SOVY, {
    "n": "Tebriz'deki hareketin hem yerli bir kökü hem de Moskova'da yazılmış bir talimatı vardı. Birini görüp ötekini görmemek her iki başkentin de işine geldi.",
    "k": "Doğu sınırımızda Sovyet uydusu bir hükümet: Kars talebinin provasıydı.",
    "m": "Settar Han'ın şehri, dindar Tebriz, bir gecede komiserle tanıştı.",
    "t": "Tebriz'de çocuklar Türkçe okuyor, biz sevinemiyoruz. Çünkü kitabı getiren kamyon Bakü'den değil Kremlin'den geliyor.",
    "s": "Toprak dağıttılar, kadına oy verdiler, üniversite açtılar. Bir yıl sonra büyük pazarlıkta satıldılar."})
O("t45.51", "Mahabad", "Aralıkta ilan edilen Mahabad Kürt Cumhuriyeti'nde Kadı Muhammed 22 Ocak'ta cumhurbaşkanı oldu. Molla Mustafa Barzani Irak'tan gelen savaşçılarıyla cumhuriyetin ordusunu kuruyor.", [
    ("Sınırı kapat, Tahran ve Bağdat'la temasa geç.", sov(1) + bati(2) + sd(0.02) + "hidden_effect = { KUR = { transfer_state = 419 set_politics = { ruling_party = neutrality elections_allowed = no } } }\n", 12),
    ("Sınırı açık tut, yaralıya ve mülteciye kapı kapatma.", ist(0.03) + pp(-30) + bayrak("t45_mahabad_insani") + "hidden_effect = { KUR = { transfer_state = 419 set_politics = { ruling_party = neutrality elections_allowed = no } } }\n", 4),
    ("Doğu illerine yol, okul, doktor. Korkunun ilacı bu.", gecim(2) + ist(0.04) + "800 = { add_building_construction = { type = infrastructure level = 1 instant_build = yes } }\n350 = { add_building_construction = { type = infrastructure level = 1 instant_build = yes } }\nhidden_effect = { KUR = { transfer_state = 419 set_politics = { ruling_party = neutrality elections_allowed = no } } }\n", 4)], P + "kurdish_guerillas")
O("t45.52", "Tahran Geri Dönüyor", "Kavam'ın Stalin'e petrol imtiyazı sözü vermesinden ve ABD baskısından sonra Kızıl Ordu mayısta çekilmişti. Aralıkta İran ordusu Tebriz'e, ardından Mahabad'a girdi. Pişeveri Bakü'ye kaçtı. Kadı Muhammed tutuklu, Barzani savaşçılarıyla dağlarda. Petrol sözleşmesi ise hâlâ Meclis'in onayını bekliyor.", [
    ("Stalin geri adım atabiliyormuş.", "clr_global_flag = t45_iran_bunalimi\n" + sov(-8) + bati(3) + varsa("PER", "if = { limit = { country_exists = AZR } PER = { annex_country = { target = AZR transfer_troops = no } } }\nif = { limit = { country_exists = KUR } PER = { annex_country = { target = KUR transfer_troops = no } } }"), 14),
    ("Tebriz'den kaçanlara sınırı aç.", "if = {\n\tlimit = { has_country_flag = t45_mahabad_insani }\n\tadd_manpower = 5000\n\tadd_stability = 0.02\n}\n" + "clr_global_flag = t45_iran_bunalimi\n" + sov(-6) + "add_manpower = 5000\n" + gecim(1) + varsa("PER", "if = { limit = { country_exists = AZR } PER = { annex_country = { target = AZR transfer_troops = no } } }\nif = { limit = { country_exists = KUR } PER = { annex_country = { target = KUR transfer_troops = no } } }"), 5),
    ("Pişeveri'yi destekle. Tebriz düşmesin.", pp(-100) + bati(-15) + sov(5) + bayrak("t45_tebriz_yasiyor") + varsa("PER", opinyon("PER", "t45_dusmanlik") + "if = { limit = { country_exists = KUR } PER = { annex_country = { target = KUR transfer_troops = no } } }"), 1, "has_country_flag = t45_tebriz_hatti")], P + "the_saadabad_pact")
O("t45.53", "Bağdat'la İmza", "29 Mart 1946. Türkiye ile Irak dostluk ve iyi komşuluk antlaşması imzaladı. Nuri Said'in ısrarıyla suların düzenlenmesi, sınır güvenliği ve kaçaklar da metinde.", [
    ("İmzala. Petrol ve hurma iyi gider.", bayrak("t45_irak_antlasmasi") + gecim(-4) + varsa("IRQ", opinyon("IRQ", "t45_dostluk")), 14), ("Dicle için ayrı bir protokol iste.", gecim(-1) + pp(30) + varsa("IRQ", opinyon("IRQ", "t45_gerginlik")), 3)], P + "the_saadabad_pact")
def YUNAN(guc): return "hidden_effect = {\n\tGRE = {\n\t\tif = {\n\t\t\tlimit = { has_government = democratic has_civil_war = no }\n\t\t\tremove_ideas = t45_yorgun_dunya\n\t\t\tstart_civil_war = { ideology = communism size = %s }\n\t\t}\n\t}\n}\n" % guc
O("t45.54", "Yunanistan'da İç Savaş", "Seçimi boykot eden komünistler Litohoro karakolunu bastı. Dağda Markos Vafiadis, Atina'da Çaldaris ve kral. Savaştan açlıkla çıkan, 1941'de Kurtuluş vapuruyla buğday gönderdiğimiz ülke şimdi kendisiyle savaşıyor.", [
    ("Atina'ya elinden geleni ver.", YUNAN(0.2) + bayrak("t45_atina_destek") + bati(6) + sov(2) + gecim(2) + varsa("GRE", opinyon("GRE", "t45_yardim") + "GRE = { add_equipment_to_stockpile = { type = infantry_equipment_1 amount = 2000 producer = TUR } }"), 12),
    ("Sınırı tut, karışma.", YUNAN(0.3) + sov(1), 10),
    ("Dağdakilere göz yum.", YUNAN(0.42) + bayrak("t45_dse_destek") + bati(-12) + sov(-6) + bayrak("t45_ege_kapisi"), 1)], E_ + "generic_riot", {
    "n": "Stalin Yunanistan'ı 1944'te Churchill'e bırakmıştı; dağdakileri besleyen Tito'ydu. Bunu o gün ne Atina ne Ankara biliyordu.",
    "k": "Atatürk ile Venizelos'un kurduğu dostluğun en ağır sınavı.",
    "m": "Batı Trakya'daki Müslüman köyler iki ateş arasında kaldı; onlardan kimse söz etmedi.",
    "t": "Gümülcine'deki Türk'ü kim koruyacak? Ne kral ne komünist sordu.",
    "s": "Nazilere karşı dövüşenler, Nazilerle çalışanların yargıladığı insanlar oldu."})
O("t45.55", "Şam'da Son Fransız", "17 Nisan 1946. Son Fransız birlikleri Suriye'den çekildi. Ankara yeni cumhuriyeti martta tanımıştı. Ama okul haritalarında Hatay, Suriye sınırlarının içinde.", [
    ("Kamyonlar geçsin, Hatay'ı konuşma.", bayrak("t45_suriye_ticareti") + gecim(-2) + bati(2) + "hidden_effect = { FRA = { if = { limit = { owns_state = 554 } release = SYR } if = { limit = { owns_state = 553 } release = LEB } } }\n" + "SYR = { add_opinion_modifier = { target = TUR modifier = t45_dostluk } }\n", 10),
    ("Ticareti Hatay'ın kabulüne bağla.", bayrak("t45_hatay_gerginligi") + sd(0.03) + bati(-2) + "hidden_effect = { FRA = { if = { limit = { owns_state = 554 } release = SYR } if = { limit = { owns_state = 553 } release = LEB } } }\nSYR = { add_opinion_modifier = { target = TUR modifier = t45_gerginlik } }\n", 8)], P + "the_saadabad_pact")
O("t45.56", "Sofya'nın Notası", "10 Ağustos 1950. Bulgaristan üç ay içinde 250 bin Türkün alınmasını istedi. Trenler Edirne'ye gelmeye başladı.", [
    ("Kapıyı aç. Hepsi bizim.", bayrak("t45_gocmen_kabul") + fikir_ekle("t45_gocmenler") + "add_manpower = 60000\n" + gecim(8) + ist(0.04), 14),
    ("Kapıyı arada kapat, vizesizi alma.", bayrak("t45_gocmen_kabul") + fikir_ekle("t45_gocmenler") + "add_manpower = 30000\n" + gecim(4) + varsa("BUL", opinyon("BUL", "t45_gerginlik")), 8),
    ("Sınırı kapat.", bayrak("t45_bulgar_siniri_kapali") + ist(-0.08) + bati(3) + sov(2), 1)], E_ + "generic_read_write", {
    "n": "Göç hem Sofya'nın kolektifleştirmesinin hem Kore'ye asker gönderen Ankara'ya Moskova'nın verdiği cevabın parçasıydı. Gelenler bir politikanın sonucu, kendileri için ise bir evin kaybıydı.",
    "k": "Muhacirin okulu, tohumu, evi devletin boynunun borcuydu.",
    "m": "Ecdat yadigârı köyler bir bohçayla boşaldı. Ensar olmak bize düştü.",
    "t": "Deliorman'ın Türkü vatanından koparıldı. Kapıyı açmak azdır, o vatanı unutmamak gerekir.",
    "s": "Toprağını elinden alan rejim sosyalist olduğunu söylüyordu. Bunu da yazmak gerekir."})
O("t45.57", "Paris'ten Cevap", "On İki Ada, 10 Şubat 1947'de imzalanacak barışla Yunanistan'a bırakılıyor. Türkiye savaşa girmediği için masada yok. Şimdi itiraz edersen son dakikada edeceksin.", [
    ("En azından Meis silahsız kalsın.", bati(-3) + pp(30), 10), ("Resmen iste.", bati(-14) + varsa("GRE", opinyon("GRE", "t45_dusmanlik")) + "if = {\n\tlimit = { " + kosul("bati", 60).strip() + " }\n\ttransfer_state = 164\n\tadd_state_core = 164\n}\n", 2)], P + "britain")
O("t45.58", "Kıbrıs Mitingi", "Ocak 1950 plebisitinde kiliselerdeki defterler enosis için imzalandı. Ankara'da üniversiteliler yürüyor. Londra çekilmeye niyetli görünmüyor.", [
    ("“Kıbrıs diye bir meselemiz yoktur.”", bati(4) + ist(-0.02), 10), ("Dr. Fazıl Küçük'ün örgütüne destek ver.", bati(-2) + sd(0.04) + varsa("GRE", opinyon("GRE", "t45_gerginlik")), 7), ("Ada bizden alındı, bize dönsün.", bati(-12) + "add_state_claim = 183\n" + varsa("ENG", opinyon("ENG", "t45_gerginlik")) + varsa("GRE", opinyon("GRE", "t45_dusmanlik")), 1)], GOST)

# ============ SOVYET MERDİVENİ ============
O("t45.60", "Arpaçay'da Silah Sesi", "İki devriye aynı geçidi kendi haritasında kendi tarafında görüyor. Bir er vuruldu. Köylüler Sovyet tarafında gece boyunca kamyon farları saymış.", [
    ("Sertçe protesto et.", sov(3) + sd(0.04), 10), ("Olayı büyütme, cenazeyi al.", sov(-5) + ist(-0.03) + sd(-0.02), 8), ("Sınıra bir kolordu daha.", sov(-3) + gecim(4) + sd(0.03) + "KARS_ID = { add_building_construction = { type = bunker level = 1 instant_build = yes province = { all_provinces = yes limit_to_border = yes } } }\n", 6)], SOVY)
O("t45.61", "Kafkas Ordusu Kıpırdıyor", "İngiliz ataşesi Bulgaristan'da, Türk istihbaratı Kafkasya'da tank yığınağı bildiriyor. Radyo Erivan Ermenistan'a dönecek topraklardan söz ediyor.", [
    ("Washington'dan açık bir söz iste.", sov(-10) + bati(5) + pp(-50), 12, kosul("bati", 45)), ("Ordu alarmda.", sov(-6) + gecim(6) + sd(0.05), 10), ("Moskova'ya özel temsilci gönder.", sov(-12) + bati(-8) + pp(-30), 5)], SOVY)
O("t45.62", "Yetmiş İki Saat", "Nota bu kez Sarper'e değil, doğrudan Çankaya'ya geldi. Boğaz'da ortak savunma ya da Kars ile Ardahan. Süre yetmiş iki saat.", [
    ("Hayır. Yalnız kalsak da hayır.", bayrak("t45_ultimatom_ret") + sov(5) + sd(0.15) + ist(0.05) + ulku(3), 8),
    ("Hayır, ve yalnız değiliz.", bayrak("t45_ultimatom_ret") + sov(-25) + bati(6) + sd(0.1) + pp(-50), 15, kosul("bati", 55)),
    ("Boğaz'da ortak savunmayı kabul et.", fikir_ekle("t45_sovyet_ustleri") + bayrak("t45_sovyet_anlasma") + sov(-60) + bati(-35) + ist(-0.15), 1),
    ("Kars'ı ver, Boğaz'ı kurtar.", "SOV = { transfer_state = KARS_ID }\n" + bayrak("t45_sovyet_anlasma") + bayrak("t45_kars_verildi") + sov(-60) + ist(-0.3) + sd(-0.2) + bati(-15) + pp(-150), 0)], SOVY)
O("t45.64", "Şafakta Arpaçay", "Saat 04.00. Topçu. Ardından tanklar. Kızıl Ordu sınırı geçti.\\n\\nBu savaşı tek başına kazanmak beklenmiyor senden. Erzurum'u tutmak, zaman kazanmak ve dünyayı utandırmak bekleniyor.", [
    ("Ya istiklal ya ölüm.", "SOV = {\n\tremove_ideas = t45_yorgun_dunya\n\tdeclare_war_on = { target = TUR type = take_state_focus generator = { KARS_ID } }\n}\n" + sd(0.3) + "if = {\n\tlimit = { " + kosul("bati", 50).strip() + " NOT = { has_global_flag = t45_wallace } }\n\tUSA = { remove_ideas = t45_yorgun_dunya declare_war_on = { target = SOV type = topple_government } }\n\tENG = { remove_ideas = t45_yorgun_dunya declare_war_on = { target = SOV type = topple_government } }\n}\n", 10)], P + "machine_gunners")
O("t45.70", "Şeker Kaç Lira?", "Şeker, kömür, gazyağı. Vitrinde var, cepte yok. Kadınlar Karaköy'de bir bakkalın camını indirdi.", [
    ("Karaborsacıya örfî idare.", gecim(-5) + rejim(-0.05), 8), ("Stokları aç.", gecim(-9) + pp(-60), 10), ("Sabret, geçer.", gecim(3) + ist(-0.05) + pop("communism", 0.02) + pop("democratic", 0.02), 3)], PROT)
O("t45.71", "Boş Tencere", "İzmir'de tütün işçisi, Adana'da ırgat, Zonguldak'ta madenci aynı hafta iş bıraktı. Grev yasak. Bunu onlar da biliyor.", [
    ("Masaya otur.", gecim(-12) + pp(-80) + rejim(0.06) + ist(0.03), 10), ("Jandarmayı gönder.", gecim(-3) + ist(-0.1) + rejim(-0.1) + pop("communism", 0.06) + bati(-3), 6), ("Ekmeği karneyle değil, bedavaya dağıt.", gecim(-16) + pp(-120) + ist(0.02), 3)], E_ + "generic_strike")
O("t45.72", "Dördüncü Yılında Bir Er", "Erzurum'dan bir mektup, sansür damgalı: “Anam, tarla ne oldu, öküz öldü mü? Bize bu sene de gideceksin dediler, gitmedik.”", [
    ("Terhisi hızlandır.", fikir_sil("t45_silah_altinda") + fikir_ekle("t45_yarim_terhis") + gecim(-5) + sov(4), 10), ("Maaşa zam, sofraya et.", gecim(3) + ist(0.04) + pp(-30), 6), ("Mektubu gönderme.", ist(-0.05) + rejim(-0.03), 2)], P + "turkish_soldiers")

# ============ ÜLKÜLER: AÇILIŞ, ENGELLER, VARIŞ ============
AC = [("Ülkü: Aydınlanma Cumhuriyeti", "Bir öğretmen Hasanoğlan'da taş taşıyor, akşam aynı taşın üstüne çıkıp Gogol oynuyor. Bu ülke bir gün böyle olabilir mi? Ağa buna gülüyor. Vekil buna bakmıyor. Öğretmen ertesi sabah yine taş taşıyor.", "Taşı birlikte taşıyacağız."),
      ("Ülkü: Söz Milletin", "Kahvede biri ayağa kalkıp kaymakamdan şikâyet etti. Herkes sustu, kapıya baktı. Kimse gelmedi. İkinci bir adam ayağa kalktı.", "Üçüncüsü biz olalım."),
      ("Ülkü: Büyük Doğu", "Bir nine torununa kısık sesle sure öğretiyor. Torun neden fısıldadıklarını soruyor. Nine cevap veremiyor. Bu yol o soruya verilecek cevaptır.", "Artık fısıldamak yok."),
      ("Ülkü: Kızılelma", "Maltepe'deki evde soba yanmıyor. Masada bir harita, kenarı yanık. Genç subay parmağını Hazar'ın üstünde gezdiriyor. Hoca, “Önce burayı düzeltelim” diyor ve Ankara'yı gösteriyor.", "Yol uzun, at hazır."),
      ("Ülkü: Kardeş Orman", "Mürettip, vardiya sonunda elindeki kurşun harflerle bir kelime dizip cebine koyuyor. Polis üstünü aradığında kelimeyi soruyor: “İnsan.”", "Kelimeyi büyüteceğiz."),
      ("Ülkü: Ebedî Devlet", "Genç kaymakam kasabaya vardığında yolun, okulun ve karakolun aynı yıl yapıldığını gördü. “Bunu kim yaptı?” diye sordu. “Devlet,” dediler. Başka isim veren olmadı.", "Başka isme gerek yok.")]
ENGEL_RESIM = None
EN = [  # iki engel, yol sırasıyla
 [("Ağanın Telgrafı", "Kars'tan telgraf: enstitülü öğretmen komünistmiş, kızlarla erkekler aynı horonu oynuyormuş. Telgrafın altında on altı imza var. On altısı da aynı kalemden.", [("Öğretmenin arkasında dur.", ulku(10) + ist(-0.04) + pp(-40), 5), ("Müfettiş gönder, ortalığı yatıştır.", ulku(-8) + ist(0.03), 5)]),
  ("Yücel'in İstifası İsteniyor", "Parti grubunun sağı Yücel'in gitmesini istiyor. Peker'e yakın bir vekil “Maarif'te temizlik” istiyor. (Söz kurgudur.)", [("Yücel kalıyor.", ulku(12) + pp(-100) + pop("neutrality", -0.03), 4), ("Yücel gitsin, enstitüler kalsın.", ulku(-10) + bayrak("t45_yucel_gitti") + "if = { limit = { has_idea = T45_d_yucel } remove_ideas = T45_d_yucel }\n" + pp(60), 6)])],
 [("Arslanköy", "Mersin'in Arslanköy'ünde muhtar seçiminin sandığı köylüden kaçırılmak istendi. Kadınlar sandığın üstüne oturdu, jandarma geldi. Kırktan fazla köylü tutuklu.", [("Davayı ülkenin davası yap.", ulku(12) + rejim(0.06) + ist(-0.03) + pp(-30), 7), ("Yerel hadise, büyütmeyelim.", ulku(-8) + pp(30), 3)]),
  ("Çoğunluğun Hakkı mı?", "Kendi teşkilatın yazıyor: “Vali hâlâ onların adamı. Madem kazanacağız, biz de onlara aynısını yapalım.”", [("Aynısını yapacaksak ne diye geldik?", ulku(14) + rejim(0.1) + pp(-60), 5), ("Az biraz yapalım.", ulku(-10) + rejim(-0.12) + pp(80), 5)])],
 [("163. Madde", "Ceza Kanunu'nun 163. maddesi kapıya dayandı: din devlet işine karıştırılamaz. Derginin bir sayısı toplatıldı, iki yazar içeride.\\n\\n§YTarihçinin notu:§! Madde Haziran 1949'da ağırlaştırıldı, 1991'de kaldırıldı.", [("Dergi çıkmaya devam edecek.", ulku(12) + pp(-50) + ist(-0.03), 6), ("Bir süre sus.", ulku(-8) + ist(0.02), 4)]),
  ("Vatan Gazetesi'nden Bir Soru", "Başyazıda bir soru: “İktidara gelirseniz, başı açık kadına, Alevi köyüne, inanmayana ne olacak?” Kendi içinden bazıları soruyu hakaret sayıyor.", [("Aynı hak, aynı kapı. Yazılı olarak.", ulku(14) + rejim(0.1) + bati(4) + pp(-40), 5), ("Cevap vermeye tenezzül etmeyiz.", ulku(-10) + bati(-5) + ist(-0.04), 5)])],
 [("Derneğe Baskın", "Polis derginin idarehanesinde bir harita, bir hançer ve yedi yüz abone adresi buldu. Aboneler tek tek çağrılıyor.", [("Abonelere biz haber verelim, kimse yalnız kalmasın.", ulku(12) + pp(-40), 6), ("Listeyi ver, kurtul.", ulku(-12) + pp(40), 2)]),
  ("Irk mı, Kültür mü?", "Togan ile Atsız'ın arası açık. Biri tarihten ve ortak dilden, öteki kandan söz ediyor. Gençler hangi cümleyi ezberleyeceklerini soruyor.", [("Dil, tarih, gönül. Kan değil.", ulku(12) + rejim(0.08) + bati(3) + pop("fascism", 0.03), 6), ("Kafatası ölçen de bizdendir.", ulku(4) + bati(-10) + ist(-0.08) + varsa("IRQ", opinyon("IRQ", "t45_gerginlik")), 2)])],
 [("Sansaryan Han", "Sirkeci'deki hanın hücreleri tabut kadar. Bir arkadaş üçüncü gece konuştu. Yirmi isim. Birini dün gece evinde kahve içerken görmüştün.", [("Konuşanı suçlama, aileleri koru.", ulku(12) + pp(-40) + pop("communism", 0.02), 6), ("Örgütü kilitle, herkesten şüphelen.", ulku(-6) + rejim(-0.05), 4)]),
  ("Moskova'dan Gelen Hat", "Radyo Türkiye'nin Kars üzerindeki Sovyet talebini “haklı” bulmanı istiyor. Karşılığında para, kâğıt, propaganda.", [("Kars'ı isteyenle yoldaş olunmaz.", ulku(15) + sov(6) + pop("communism", 0.05) + bati(3), 6), ("Yorum yapma, kâğıdı al.", ulku(-12) + sov(-5) + pop("communism", -0.05), 4)])],
 [("Oybirliği", "Meclis'te bir milletvekili elini kaldırmakta gecikti. Herkes dönüp ona baktı. Elini kaldırdı. Başkan “oybirliğiyle” dedi.", [("Geciken eli not et.", ulku(10) + rejim(-0.05) + ist(-0.03), 6), ("Bırak geciksin.", ulku(-6) + rejim(0.05) + ist(0.02), 4)]),
  ("Raporda Yazmayan", "Vali raporunda her şey yolunda. Aynı ilin jandarması üç köyde açlık bildiriyor. İki rapor da önünde, ikisi de imzalı.", [("Valiyi görevden al, buğdayı gönder.", ulku(14) + gecim(-7) + pp(-60), 6), ("Jandarmanın raporunu yırt.", ulku(-8) + gecim(6) + pp(30), 3)])]]
VA = [("Sorulan Köy", "Hasanoğlan'da taş taşıyan öğretmen şimdi Van'ın bir köyünde. Muhtar geldi: “Bu yıl okulun damı için adam yazmadın?” “Yazmadım, sordum,” dedi öğretmen. Kırk haneden otuz biri geldi. Dokuzu gelmedi, kimse de kapılarına gitmedi.\\n\\nDam üç hafta gecikti. Bu, köyün kendi isteğiyle yaptığı ilk damdı.", "Otuz bir hane yeter."),
      ("Sakin Bir Seçim Sabahı", "Yıllar önce kahvede ilk ayağa kalkan adam bugün sandık başkanı. Oyları saydı, tutanağa baktı: kendi partisi kaybetmiş. Bir süre kalemi tuttu. Sonra imzaladı, tutanağı kapıya astı ve çay söyledi, karşı masaya da.\\n\\nSokakta kimse silah sesi aramadı.", "Söz milletin."),
      ("İkindi Vakti", "Çarşı ikindiye duruyor. Duranla durmayan birbirine çay söylüyor. Vakıf hastanesinde doktor bir kadın, başı açık; hemşiresi örtülü. Nine torununa yüksek sesle okuyor.", "Artık yüksek sesle."),
      ("Hazar Kıyısında", "Genç subay artık genç değil. Hazar'a bakıyor. Arkasında üç dil, beş mezhep, sayısız mezar ve Ankara'dan emir bekleyen bir ülke var.\\n\\nYanındaki er soruyor: “Komutanım, Kızılelma bu mu?”", "“Bilmiyorum oğlum. Ama geldik.”"),
      ("Cebindeki Kelime", "Vardiya bitti. Köprüde balık tutan emekli mürettip, yanındaki çocuğa cebinden bir avuç kurşun harf çıkarıyor. Çocuk dizmeye çalışıyor. Harfler yetmiyor.\\n\\n“Kalanını sen dökersin,” diyor adam.", "Dökeriz."),
      ("Oybirliğiyle", "Genç kaymakam artık vali. Yıllık raporu okudu: çelik arttı, suç azaldı, sınırlar sakin. Alkış tam kırk saniye sürdü.\\n\\nGece yarısı daktilosunun başında rapora bir cümle daha ekledi, sonra kâğıdı çıkarıp yaktı.", "Devlet ebet müddet.")]
for i in range(6):
    O(f"t45.{80+i}", AC[i][0], AC[i][1] + "\\n\\n§YÜlküye Yürüyüş§! göstergesi açıldı. Her ay kendiliğinden biraz erir; odaklar, kararlar ve karşına çıkacak engeller onu büyütür ya da küçültür. 100'e ulaşıp öteki şartları tamamladığında ütopya odağı açılır.",
      [(AC[i][2], pp(30) + f"hidden_effect = {{\n\tcountry_event = {{ id = t45.{130+i} days = 140 random_days = 60 }}\n\tcountry_event = {{ id = t45.{136+i} days = 420 random_days = 90 }}\n}}\n", 10)], [YAZ, P + "opposition_party", GOST, P + "turkish_soldiers", E_ + "worker_protests", P + "inonu_diplomacy"][i])
    O(f"t45.{90+i}", VA[i][0], VA[i][1], [(VA[i][2], ist(0.1) + pp(150), 10)], P + "upheaval_celebration")
    for j in (0, 1):
        t, m, s = EN[i][j]
        O(f"t45.{130+i+6*j}", t, m, s, [YAZ, GOST, E_ + "journalists_speech", P + "politician_march", E_ + "worker_protests", MEC][i])

# ============ DÜNYA ============
O("t45.200", "Attlee Kazandı", "Savaşın galibi Churchill seçimi kaybetti. İşçi Partisi'nin Clement Attlee'si Downing Sokağı'nda.", [("Demek ki oluyormuş.", 'create_country_leader = {\n\tname = "Clement Attlee"\n\tpicture = "GFX_Portrait_Europe_Generic_3"\n\texpire = "1967.1.1"\n\tideology = socialism\n\ttraits = { }\n}\nTUR = { country_event = { id = t45.209 } }\n', 10)], E_ + "election_vote")
O("t45.209", "Londra'da Nöbet Değişimi", "Potsdam'a Churchill gitti, Attlee döndü. Savaş kazandıran adamın seçim kaybedebildiği bir ülke, Ankara'daki milletvekillerinin akşam sohbetinde uzun yer tuttu.", [("İlginç.", rejim(0.03), 10)], P + "britain")
O("t45.201", "Hiroşima, Nagazaki, Teslim", "6 ve 9 Ağustos'ta iki şehir iki bombayla yok oldu. 15 Ağustos'ta Japonya teslim olacağını duyurdu. İkinci Dünya Savaşı bitti, insanlığın kendini bitirebileceği çağ başladı.", [("Bir daha asla, dediler yine.", """hidden_effect = {
	JAP = {
		every_enemy_country = { white_peace = JAP }
	}
	if = { limit = { country_exists = MAN } CHI = { annex_country = { target = MAN transfer_troops = no } } }
	if = { limit = { country_exists = MEN } CHI = { annex_country = { target = MEN transfer_troops = no } } }
	CHI = { transfer_state = 524 transfer_state = 609 transfer_state = 745 }
	SOV = { transfer_state = 537 transfer_state = 527 }
	KOR = { transfer_state = 525 add_state_core = 527 set_politics = { ruling_party = democratic elections_allowed = yes } }
	USA = { puppet = JAP puppet = KOR }
}
""" + ist(0.03) + sov(2), 10)], YAZ)
O("t45.202", "Hindistan Bağımsız", "15 Ağustos 1947. Nehru “kaderle randevu”dan söz etti. Bölünmenin yollarında yüz binlerce insan öldürüldü.", [("Delhi'ye ve Karaçi'ye tebrik.", "hidden_effect = {\n\tif = { limit = { RAJ = { is_subject = yes } } ENG = { end_puppet = RAJ } }\n\tPAK = { transfer_state = 440 transfer_state = 442 transfer_state = 443 transfer_state = 444 transfer_state = 988 transfer_state = 989 transfer_state = 987 transfer_state = 1012 transfer_state = 430 set_politics = { ruling_party = democratic elections_allowed = yes } }\n}\n" + pp(20), 10)], YAZ)
O("t45.203", "İsrail Kuruldu", "14 Mayıs 1948. Ben Gurion bağımsızlığı okudu, ertesi gün Arap orduları girdi. Yedi yüz bin Filistinli yurdundan oldu. Türkiye BM'de taksime karşı oy vermişti.", [
    ("1949'da tanıyacağız, acele etmeyelim. (Tarihî)", bati(4) + "hidden_effect = { ISR = { transfer_state = 454 } JOR = { transfer_state = 455 } }\n" + varsa("SYR", opinyon("SYR", "t45_gerginlik")), 12),
    ("Tanıma. Arap başkentlerinin yanında dur.", bati(-5) + gecim(-3) + "hidden_effect = { ISR = { transfer_state = 454 } JOR = { transfer_state = 455 } }\n" + "".join(varsa(t, opinyon(t, "t45_dostluk")) for t in ("SYR", "IRQ", "EGY", "JOR")), 4)], YAZ)
O("t45.204", "Tito'nun Kovulması", "28 Haziran 1948. Kominform Yugoslavya'yı ihraç etti. Stalin'in “serçe parmağımı oynatsam Tito kalmaz” dediği anlatılır. Parmak oynadı, Tito kaldı.", [
    ("Demek Moskova'ya hayır denebiliyor.", sov(-4) + sd(0.03) + varsa("YUG", opinyon("YUG", "t45_dostluk")), 12), ("Belgrad'a gizli bir mektup.", sov(-2) + pp(-25) + varsa("YUG", opinyon("YUG", "t45_ittifak")) + bati(2), 5)], P + "the_saadabad_pact")
O("t45.205", "Amerika Oy Verdi", "2 Kasım 1948. Chicago Tribune manşeti gece yarısından önce basıldı.", [
    ("Truman elinde yanlış manşetle gülüyor.", bati(4), 10, "has_game_rule = { rule = t45_abd option = TRUMAN }"),
    ("Manşet doğru çıktı: Başkan Dewey.", bati(2) + "USA = { create_country_leader = { name = \"Thomas E. Dewey\" picture = \"GFX_Portrait_Europe_Generic_2\" expire = \"1971.1.1\" ideology = conservatism traits = { } } }\n", 10, "has_game_rule = { rule = t45_abd option = DEWEY }"),
    ("Kimsenin beklemediği oldu: Başkan Wallace.", bati(-20) + sov(-5) + "set_global_flag = t45_wallace\nUSA = { create_country_leader = { name = \"Henry A. Wallace\" picture = \"GFX_Portrait_Europe_Generic_3\" expire = \"1965.1.1\" ideology = liberalism traits = { } } }\n", 10, "has_game_rule = { rule = t45_abd option = WALLACE }")], E_ + "election_vote")
O("t45.206", "Washington Antlaşması", "Kuzey Atlantik Paktı yürürlükte. Bir üyeye saldırı hepsine saldırı sayılacak.", [
    ("Haritada bizim olduğumuz yer boyanmamış.", "hidden_effect = { USA = { create_faction_from_template = { template = faction_template_generic name = t45_atlantik } " + " ".join(f"if = {{ limit = {{ country_exists = {t} }} add_to_faction = {t} }}" for t in ("ENG", "FRA", "ITA", "HOL", "BEL", "LUX", "NOR", "DEN", "POR", "CAN", "ICE")) + " } }\n" + sov(2), 10, "NOT = { has_global_flag = t45_wallace }"),
    ("Wallace imzalamadı. Avrupa tek başına.", sov(6) + bati(-5), 10, "has_global_flag = t45_wallace")], P + "britain")
O("t45.207", "Pekin'de Kızıl Bayrak", "1 Ekim 1949. Dünyanın en kalabalık ülkesinin kaderi belli oldu.", [
    ("Mao Tienanmen'de konuşuyor.", "hidden_effect = { PRC = { if = { limit = { country_exists = CHI } every_enemy_country = { white_peace = PRC } } } if = { limit = { country_exists = CHI } every_state = { limit = { is_owned_by = CHI NOT = { state = 524 } } PRC = { transfer_state = PREV } } CHI = { set_capital = { state = 524 } } } }\n" + sov(2), 10, "has_game_rule = { rule = t45_cin option = MAO }"),
    ("Çan Kay-şek Nankin'de kaldı.", "hidden_effect = { if = { limit = { country_exists = PRC } CHI = { annex_country = { target = PRC transfer_troops = no } } } }\n" + bati(2), 10, "has_game_rule = { rule = t45_cin option = CAN }")], YAZ)
YS = "any_country = { original_tag = GRE has_civil_war = yes }"
KOM_YUN = "any_country = { original_tag = GRE has_government = communism has_civil_war = no }"
def BITIR(ideo): return """hidden_effect = {
	every_country = {
		limit = { original_tag = GRE has_government = %s has_civil_war = yes }
		every_enemy_country = {
			limit = { original_tag = GRE }
			PREV = { annex_country = { target = PREV transfer_troops = yes } }
		}
	}
}
""" % ideo
_SUR = YS + "\nhas_game_rule = { rule = t45_yunan option = SERBEST }"
O("t45.208", "Grammos'un Sonu", "Ekim 1949. Yunan iç savaşı son perdesinde. Tito sınırı kapattı, dağdakilerin ikmali kesildi.", [
    ("Hükümet kazandı.", bati(4) + sov(-4) + BITIR("democratic"), 10, "NOT = { has_game_rule = { rule = t45_yunan option = DSE } }\nNOT = { " + KOM_YUN + " }\nNOT = { AND = { " + _SUR.replace("\n", " ") + " } }"),
    ("Dağlar hâlâ yanıyor.", sov(2) + bati(2), 10, _SUR + "\nNOT = { " + KOM_YUN + " }"),
    ("Vafiadis Atina'ya girdi.", sov(12) + bati(6) + sd(0.06) + BITIR("communism") + "hidden_effect = { GRE = { if = { limit = { NOT = { has_government = communism } } set_politics = { ruling_party = communism elections_allowed = no } } } }\n", 10, "has_game_rule = { rule = t45_yunan option = DSE }\nNOT = { " + KOM_YUN + " }"),
    ("Dağdakiler zaten başkentte.", sov(4), 10, KOM_YUN)], E_ + "generic_riot")

# ============ KÜLTÜR VE TOPLUM ============
KUL = [
 ("Hasanoğlan'da Temel Atmak", "Ankara'nın yanı başında öğrenciler açık hava tiyatrosunun taşlarını kendi elleriyle diziyor. İlk oyun Kral Oidipus. Seyircilerin çoğu köylü, aralarından biri bağırıyor: “Kör etme kendini, suç senin değil!”", [("Bir kamyon çimento gönder.", ist(0.02) + gecim(1) + ulku(2), 8), ("Alkışla geç.", pp(15), 5)]),
 ("Âşık Veysel Sınıfta", "Arifiye'de, Çifteler'de, Akpınar'da saz dersi. Veysel sazı akort ediyor, çocuklara toprağı anlatıyor: kazmayla dövdüğün hâlde gül veren toprağı.", [("Radyoya da çıksın.", ist(0.03), 10), ("Bir ses kaydı yapalım, kalsın.", pp(-10) + ist(0.04), 6)]),
 ("Dünya Klasiği Elli Kuruş", "Beyaz kapaklı kitaplar Sahaflar'da. Bir hamal Don Kişot'u aldı, hesaplaşırken yel değirmenine kaç kuruş verdiğini sordu.", [("Köy kitaplıklarına da gönder.", gecim(1) + ulku(2) + rejim(0.02), 8), ("Yeni dizi başlat.", pp(-15) + bati(1), 5)]),
 ("Yahya Kemal Park Otel'de", "Üstat kitap çıkarmıyor. Her akşam aynı masada, aynı mısrayı sekizinci kez değiştiriyor. Genç bir şair dayanamayıp “Yayımlasanız” dedi. “Daha olmadı” cevabını aldı.", [("Acele etme üstat.", ist(0.02), 10)]),
 ("Huzur Tefrika Ediliyor", "Ahmet Hamdi Tanpınar'ın romanı 1948'de Cumhuriyet'te gün gün çıkıyor. Mümtaz ile Nuran, Boğaz, Dede Efendi ve yaklaşan bir savaş. Okur mektuplarının yarısı aynı şeyi soruyor: kavuşacaklar mı?", [("İki dünya arasında, biz de.", ist(0.03), 10)]),
 ("Abdülbaki Gölpınarlı'nın Dolabı", "Divan şiirini yerden yere vuran adam, Mevlevî yazmalarını koynunda taşıyor. 1945'te on ay hapis yattı, şimdi Mesnevî'yi yayına hazırlıyor.", [("Çelişki değil, memleket.", pp(20), 10)]),
 ("Semiha Berksoy Çağrılıyor", "Berlin'de Ariadne'yi söyleyen ilk Türk primadonna Ankara sahnesine dönüyor. Eski cezaevi ziyaretleri dosyasında duruyor: ziyaret ettiği kişi Nâzım Hikmet.", [("Perde açılsın.", bati(2) + ist(0.02), 8), ("Dosyaya bak.", rejim(-0.03) + pp(20), 4)]),
 ("Leyla Gencer Konservatuvardan Ayrılıyor", "Arangi-Lombardi'yle çalışan genç soprano Ankara korosunda. Birkaç yıl sonra Napoli'de Santuzza'yı söyleyecek.", [("Burs ver.", pp(-20) + bati(3), 7), ("Bizde de sahne var.", ist(0.01), 5)]),
 ("Ruhi Su Türkü Söylüyor", "Opera sahnesinde Bas-bariton, gece radyosunda türkü. Halk sesini operadan geçiren adam her an kovulabilir, peşinde sivil bir gölge var.", [("Söylesin.", ist(0.02) + rejim(0.02), 8), ("Programı kaldır.", rejim(-0.03) + pp(15), 4)]),
 ("Karagöz'ün Son Ustaları", "Hayalî Küçük Ali radyoda perde olmadan Karagöz oynatıyor. Çocuklar gözlerini kapatıp seyrediyor.", [("Bir perde kurun.", ist(0.02) + pp(-10), 10)]),
 ("Son Gazelhan", "Hafız Burhan iki yıl önce gömüldü, Münir Nurettin frakla konser veriyor. Alaturka radyoda serbest, ama hangi saatte? Müzik dairesinde kavga çıktı.", [("Saati uzat.", ist(0.03), 8), ("Yarım saat Bach, yarım saat Itrî.", bati(1) + ist(0.02), 6)]),
 ("Fikret Mualla'nın Mektubu", "Paris'ten guaş resimlerle dolu bir zarf. Karşılığında para değil rakı istiyor. Abidin Dino sürgünden döndü, Liman Ressamları sergisi hâlâ konuşuluyor.", [("Bir devlet resim sergisi daha.", pp(-15) + bati(2), 8), ("Zarfı sakla, kıymetlenir.", pp(10), 4)]),
 ("Aliye Berger'in Güneşi", "Füreya çamuru, Fahrelnissa boyayı, Aliye gravürü konuşturuyor. Şakir Paşa ailesinin sofrasında üç kuşak kavgalı ve hepsi haklı.", [("Kadınlar sergisi açılsın.", ist(0.02) + bati(2), 10)]),
 ("Fenerbahçe - Galatasaray", "Şeref Stadı'nda kar. Lefter Küçükandonyadis genç, ayakları kar bilmiyor. Büyükada'nın Rum balıkçısının oğlu, millî formayı da giyecek.", [("Bilet kuyruğuna gir.", ist(0.04), 10)]),
 ("Tifo ve DDT", "Sıtma Savaş ekipleri beyaz tozla köye giriyor. Çukurova'da bir yaz ilk kez mezarlık büyümedi. Dr. Refik Saydam'dan kalan enstitü kendi aşısını yapıyor.", [("Ekipleri ikiye katla.", gecim(1) + "add_manpower = 10000\n" + ist(0.03), 10)]),
 ("Karaköy'de Bir Vapur Sohbeti", "“Karadeniz'de balina mı görmüşler?” “Yok, Missouri.” “O ne balığı?” “Amerikan.”", [("Çaylar benden.", ist(0.02), 10)]),
 ("Ekmek Yine Beyaz", "Savaşın arpalı, süpürge tohumlu ekmeği bitti. Fırının önünde bir ihtiyar ilk beyaz somunu kokluyor, yemiyor, eve götürüyor.", [("Un fiyatını tut.", gecim(-3) + pp(-25), 10), ("Buğdayı ihraç et, döviz lazım.", gecim(2) + bati(1) + pp(20), 4)]),
 ("Varlık Vergisi'nin Ardından", "Aşkale'den dönenler dükkânlarını başkasının tabelasıyla buldu. Vergi 1944'te kaldırıldı, tek satır özür yazılmadı. Defterdar Faik Ökte anılarını yazıyor; adı “Varlık Vergisi Faciası” olacak.", [("Kitap yayımlansın, hesap verilsin.", rejim(0.06) + bati(4) + pp(-40), 5), ("Yarayı kaşıma.", ist(-0.02), 8)]),
 ("Boraltan", "Türkiye'ye sığınmış, çoğu Azerbaycanlı 195 Sovyet askeri 6 Ağustos 1945'te geri verildi. Köprünün öbür ucunda ne olduğu hakkında anlatılanlar birbirini tutmuyor. Geri verildikleri kesin.", [("Meclis araştırsın.", rejim(0.05) + pp(-30) + pop("fascism", 0.02), 5), ("Sus. Sınırda yetmiş tümen var.", ist(-0.04) + sov(-2), 7)]),
 ("Otuz Üç Kurşun", "Temmuz 1943'te Özalp'ta Orgeneral Mustafa Muğlalı'nın emriyle otuz üç köylü yargılanmadan kurşuna dizildi. Dosya muhalefetin ısrarıyla açıldı. Muğlalı 1950'de mahkûm oldu, ertesi yıl öldü. Ahmed Arif ağıtını yazdı.", [("Generali yargıla.", rejim(0.08) + ist(0.02) + bati(3) + pp(-40), 8), ("Ordu yıpranmasın.", rejim(-0.06) + ist(-0.04) + pp(25), 5)]),
 ("Nuri Killigil'in Fabrikası", "Enver Paşa'nın kardeşi, 1918'de Bakü'ye giren komutan, Sütlüce'de silah fabrikası işletiyor. Sandıkların Filistin'e gittiği konuşuluyor. Fabrikanın bir duvarı atölye, öbür duvarı mahalle; aradaki depoda barut var.", [("Yerli silah sanayisini devlet sürdürsün.", "army_experience = 10\n" + bina(797, "arms_factory") + gecim(2), 7), ("Barutu mahalleden çıkar, sonra konuşalım.", bayrak("t45_barut_tasindi") + pp(-40) + borc(1), 6)]),
 ("Hacca İlk Kafile", "1947'de döviz izni çıktı, yıllar sonra ilk resmî hac kafilesi yola koyuldu. Galata rıhtımında helalleşenler, mendiller, bir de zabıt tutan memur.", [("Yolları açık olsun.", ist(0.04) + pop("democratic", 0.02), 10), ("Döviz kotası koy.", gecim(-1) + ist(-0.01), 5)]),
 ("İlk Kadın Muhtarlar, İlk Kadın Avukatlar", "Süreyya Ağaoğlu Londra'da hukukçular kongresinde konuşuyor, Gül Esin adını Çine'nin Karpuzlu'sunda hâlâ anıyorlar. Sabiha Zekeriya ise yazdığı için mahkemede.", [("Kadın milletvekili sayısını artır.", rejim(0.04) + bati(2) + pp(-20), 9), ("Kongreye telgraf çek.", pp(10), 5)]),
 ("Cahide Sonku Film Çeviriyor", "İlk kadın yönetmen kendi şirketini kuruyor. Afişin altında hayranlar, üstünde şapkası. Beyoğlu'nda biletler karaborsada.", [("Vergiyi indir.", ist(0.03) + gecim(-1), 10)]),
]
assert len(KUL) == 24
for i, (t, m, s) in enumerate(KUL):
    O(f"t45.{100+i}", t, m, s, [YAZ, E_ + "journalists_speech", P + "upheaval_celebration"][i % 3])
