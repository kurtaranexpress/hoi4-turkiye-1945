"""Komşulardan ve dünyadan, doğrudan Türkiye'yi ilgilendiren olaylar; seçenekler komşunun bakışına ve koltuktaki bakanın huyuna göre değişir.

Kimlikler 7440-7449, 7470-7479: gerçek takvime dayanan olaylar. 7450-7467: tarihi olmayan küçük hudut işleri, nabız havuzuna girer (t45_ara).
Kaynaklar: Kerkük 1946 kureansiklopedi.com/tr/detay/gavurbagi-katliami-b24da ve en.wikipedia (Gavurbağı massacre); Kerkük 1959 aynı yerler;
Akçakale vebası dergipark 6465741 ve 1434680; kolera Özer 2020, dergipark 1021357; Bulgaristan okulları dergipark 234751, 3692988; Pan gemileri JTA 29 Aralık 1947, AP 30 Aralık 1947."""
from dsl import *
from icerik.temel import _b, _nb, ARA, BARIS
from icerik.olaylar import O, P, E_
from icerik.surec import S_M
from icerik.dert import vu, va, dogu, azinlik
from icerik.komsu import bk, eger, KOM, BK, K_
from icerik.cevre import huy, ger, basla, R
BEL = "\\n\\n§g(Yazının dili kurgudur, olay gerçektir.)§!"
def arasi(a, b): return f"date > {a}\ndate < {b}\n"
def ulke(t, k=""): return f"country_exists = {t}\nNOT = {{ has_war_with = {t} }}\n" + (f"{t} = {{ {k} }}\n" if k else "")

# ================================================================ Gerçek takvim
O("t45.7440", "Kerkük'te Petrol Grevi", "Kerkük konsolosluğundan, 13 Temmuz:\\n\\nPetrol işçileri on gündür iş başında değil; gündelik ve ev istiyorlar. Dün akşam Gavurbağı denen bahçede toplandılar. Polis ateş açtı. Ölü sayısı için hükûmet beş diyor, şehir daha çoğunu sayıyor. İşçilerin büyük kısmı Türkmen. Bugün dükkânlar kapalı.\\n\\nAnkara bu habere ne diyecek?" + BEL, [
    ("Haber basılsın, tahkikat istensin.", bk("irq", -7) + itibar(2) + ist(0.01) + bati(-1), 5),
    ("Bağdat'a kapalı bir mektup: ailelere tazminat.", bk("irq", -2) + pp(-20) + ist(0.01), 7),
    ("Irak'ın iç işidir.", bk("irq", 4) + ist(-0.01) + pop("fascism", 0.01), 7),
    ("Sefir sofrada konuşsun, gazete sonra yazsın.", bk("irq", 2) + itibar(1) + pp(-5), 8, huy("komsu"))], R("kerkuk3"),
    {"n": "Kaynaklarda ölü sayısı 5 ile 20 arasında değişir, sözlü tanıklıklar daha yüksek söyler. Bağdat gazeteleri toplattı; Türk basınında haberi hemen yalnız Akşam verdi. Türkiye ile Irak dostluk antlaşmasını üç buçuk ay önce imzalamıştı."})
basla(7440, ulke("IRQ") + arasi("1946.6.30", "1946.9.1"), 12, 4)

O("t45.7441", "Filibe'de Değişen Tabela", "Sofya'da meclis 27 Eylül'de bütün özel okulları devlete geçirdi. Cemaatlerin elindeki Türk okulları da listede. Filibe konsolosumuz yazıyor: tabelayı indirdiler, sıralar yerinde, öğretmenin maaşını artık devlet verecek. Hoca memnun olup olmaması gerektiğini soruyor. Dersler şimdilik Türkçe; kitabı kimin yazacağı belli değil.\\n\\nKitap meselesine girelim mi?" + K_, [
    ("Ankara'dan kitap ve harita gönder.", bk("bul", -5) + borc(1) + pop("fascism", -0.01) + itibar(2), 6),
    ("Ortak bir kitap heyeti teklif et.", bk("bul", 4) + pp(-15) + sov(-1) + itibar(1), 7),
    ("Nota ver, okul cemaatindir.", bk("bul", -9) + sov(2) + sd(0.02), 5)], R("bulgarkadin"),
    {"n": "Türk okullarının sayısı 1920'lerin başında 1.700'ü aşıyordu, savaş sırasında dört yüz kadardı. Devletleştirmeden sonra sayı önce arttı, öğrenci çoğaldı; Türkçe ders ise 1950'lerin sonundan başlayarak kaldırıldı."})
basla(7441, ulke("BUL", "has_government = communism") + arasi("1946.8.31", "1946.12.15"), 30, 6)

O("t45.7442", "Akçakale'den Üç Hasta", "Sıhhat müfettişinin raporu, 14 Mart 1947:\\n\\nHududa yakın bir köyde 9 Mart'ta üç hasta görüldü. Dün kesinleşti: veba. Köy kordon altında. Fareler hudut tanımıyor; karşı köyde de hasta olduğu söyleniyor, Suriye tarafından cevap yok. DDT, serum ve çadır lazım, bugün lazım.\\n\\nHudut bütünüyle kapansın mı?" + BEL, [
    ("Hududu kapat, her şeyi Akçakale'ye yığ.", bk("syr", -5) + gecim(1) + borc(1) + dogu(-2) + bayrak("t45_hudut_sihhat"), 7),
    ("Suriyeli hekimleri çağır, tek kordon kurulsun.", bk("syr", 7) + borc(1) + dogu(-2) + itibar(2) + pp(-15) + bayrak("t45_hudut_sihhat"), 7),
    ("Haberi büyütme, köyü çevir.", dogu(4) + ist(-0.02) + kurum(-1) + "add_manpower = -300\n", 3)], R("hifzissihha"),
    {"n": "Hastalık 14 Mart ile 9 Nisan arasında Bakanlığın açıklamasına göre 18 kişide görüldü, 13'ü öldü; başka bir çalışma 20 ölü sayar. Köy çadırlara taşındı, evler ilaçlandı, Suriye hududu bahar boyunca kısmen kapatıldı. Salgın başka vilayete geçmedi."})
basla(7442, ulke("SYR") + arasi("1947.2.27", "1947.6.1"), 13, 3)

O("t45.7443", "Altı Açık Kapı", "Mısır'da kolera eylülde başladı, her gün yüzlerce ölü. Hastalık Şam'ın güneyine de vardı. Güney hududunda altı kapı dışında geçiş durduruldu: Nusaybin, Derbesiye, Akçakale, Çobanbey, İslahiye, Cilvegözü. Hıfzıssıhha gece de aşı yapıyor.\\n\\nŞam, Amman ve Kahire aşı istiyor. Hicaz'daki hacılar ise eve dönmek istiyor. Aşı önce kime?", [
    ("Komşulara da gönder. Hastalık orada durdurulur.", bk("syr", 10) + bk("irq", 3) + borc(2) + itibar(5) + gecim(1), 8),
    ("Önce bizim hudut illeri, artan komşuya.", bk("syr", 3) + dogu(-2) + borc(1) + itibar(1), 7),
    ("Aşı satılır, parasıyla ambar kurulur.", bk("syr", -5) + borc(-2) + itibar(-2), 3),
    ("Aşı uçakla gitsin, sandıkların üstünde bayrak olsun.", bk("syr", 11) + borc(3) + itibar(6) + bati(2), 8, _b("t45_hudut_sihhat"))], R("hifzissihha"),
    {"n": "Türkiye gerçekten aşı gönderdi: Suriye'ye 600 bin, Mısır'a 500 bin, Ürdün'e 100 bin santimetreküp. Hac yasaklanmadı, dönenler denetimle alındı. Mısır'da on binden çok insan öldü. Tedbirler Şubat 1948'de kalktı."})
basla(7443, ulke("SYR") + arasi("1947.10.31", "1948.2.1"), 6, 20)

O("t45.7444", "Boğaz'dan Geçen İki Gemi", "Pan York ile Pan Crescent, Karadeniz'den indi. Panama bandıralı, dört bin beşer tonluk; güvertede ayakta insan var, ambarlarda daha çoğu. On iki binle on beş bin arası bir sayı söyleniyor. Kâğıtları Romanya'dan, gidecekleri yer kâğıtta yazmıyor: Filistin. Açıkta İngiliz gemileri bekliyor.\\n\\nLiman reisi telefonda. Geçsinler mi?", [
    ("Evrak tamamsa geçerler.", bati(-1) + itibar(2) + bk("syr", -3), 8),
    ("Geçsinler, su ve ekmek de verilsin.", itibar(4) + bati(1) + bk("syr", -4) + bk("irq", -2) + azinlik(-3), 6),
    ("Londra'ya sorulana kadar beklesinler.", bati(3) + itibar(-4) + bk("syr", 3) + azinlik(3), 4)], R("bogazgecis"),
    {"n": "İki gemi Aralık 1947'nin son günlerinde izin alıp geçti, İngilizlerle anlaşarak Kıbrıs'a gitti. 1942'de Struma'nın yolcuları Sarayburnu açığında haftalarca bekletilmiş, motorsuz gemi Karadeniz'e çekildikten sonra batırılmış, yaklaşık 770 yolcudan biri kurtulmuştu."})
basla(7444, arasi("1947.11.30", "1948.1.20") + "country_exists = SOV\n", 26, 4)

O("t45.7445", "Kerkük, Üç Gün", "Bağdat büyükelçiliğinden:\\n\\nİhtilalin yıl dönümünde Kerkük'te yürüyüş vardı. Üç gün sürdü, yürüyüş olarak değil. Milisler Türkmen esnafı evinden aldı. Ordu ancak ikinci günün sonunda şehre girdi. Kasım yapanları kınadı, sayı vermedi. Mezarlıktan gelen sayı her telefonda değişiyor.\\n\\nGazeteler akşam baskısını bekletiyor. Ankara ne yapacak?" + BEL, [
    ("Büyükelçiyi çağır, haberi serbest bırak.", bk("irq", -12) + ist(0.02) + sd(0.04) + itibar(2), 7),
    ("Gazetelere itidal tavsiye et, Bağdat'la konuş.", bk("irq", 3) + ist(-0.03) + rejim(-0.03) + pop("fascism", 0.02), 6),
    ("Yaralılar için sıhhiye uçağı teklif et.", bk("irq", -2) + borc(1) + ist(0.02) + itibar(3) + pp(-15), 7),
    ("Hududa iki tümen kaydır.", bk("irq", -18) + bati(-5) + sov(4) + sd(0.06) + gecim(2), 3)], R("kerkuk3"),
    {"n": "14-16 Temmuz 1959. Kaynaklar 31 ile 79 arasında ölü sayar, yüzden çok yaralı vardır. Ankara büyükelçisini 19 Temmuz'da çağırdı, sorumluluğu komünistlere yükledi. Basın hükûmeti geç ve çekingen davranmakla eleştirdi; haberin Türkiye'de kısıldığını yazan kaynaklar da var."})
basla(7445, ulke("IRQ") + arasi("1959.6.30", "1959.9.15"), 16, 3)

O("t45.7470", "Krom Kaç Para?", "Kore'de savaş başlayınca bütün fabrikalar aynı şeyi aramaya başladı. Borsadan gelen şerit her sabah bir öncekinden uzun. Krom, pamuk, tiftik, bakır: depoda ne varsa fiyatı yürüyor. Tüccar satmak istiyor, yarın daha pahalı olacağı için satmıyor. Maliye ilk kez gelen parayı ne yapacağını soruyor.\\n\\nBu yel ne kadar eser, kimse bilmiyor. Parayı nereye koyalım?" + K_, [
    ("Borcu kapat.", borc(-10) + gecim(1), 7),
    ("Makine al. Yel diner, tezgâh kalır.", borc(-3) + bina(343, "industrial_complex") + gecim(1), 7),
    ("Köylüye yansısın: alım fiyatını yükselt.", gecim(-7) + borc(-2) + pop("democratic", 0.01), 6),
    ("Pamuk ekimini genişlet, dünya bekliyor.", borc(-7) + gecim(-3) + dogu(1), 8, huy("pamuk"))], R("izmirliman"),
    {"n": "Kore Savaşı 1950-51'de hammadde fiyatlarını hızla yükseltti, Türkiye'nin pamuk ve maden geliri arttı. Fiyatlar savaş bitmeden geriledi; birkaç yıl sonra ithalat için döviz bulunamaz oldu."})
basla(7470, arasi("1950.9.1", "1951.6.1"), 5, 20)

O("t45.7471", "Üsküp'ten Kalkan Tren", "Belgrad'la yeni bir anlayış var: gitmek isteyen Türk gidebilir. Üsküp istasyonunda dolaplar, sandıklar, bir keman kutusu. Memur her aileye aynı soruyu soruyor: kendi isteğinizle mi? Herkes evet diyor, sesler birbirine benzemiyor. İlk tren Edirne yolunda, arkasında dört yıllık sıra var.\\n\\nGelenleri nasıl karşılayalım?" + K_, [
    ("Serbest gelsinler, akrabası bakar.", bk("yug", 4) + gecim(2) + "add_manpower = 8000\n" + ist(0.01), 7),
    ("Ev, tezgâh ve kredi hazır olsun.", bk("yug", 5) + borc(4) + "add_manpower = 10000\n" + ist(0.02) + gecim(-1), 7),
    ("Belgrad'a söyle: kalmak isteyen de kalabilsin.", bk("yug", -3) + itibar(3) + "add_manpower = 4000\n" + pp(-15), 5)], R("belgradpazar"),
    {"n": "Yugoslavya Türklerinin göçü 1953'te hızlandı, sonraki on beş yılda yüz binden çok insan geldi. Okul, mülk ve kimlik sayımları üzerindeki baskı ile akrabaya kavuşma isteği aynı trendeydi; hepsi dilekçesine “kendi isteğimle” yazdı."})
basla(7471, ulke("YUG") + vu(BK("yug"), 40) + arasi("1953.3.1", "1955.6.1"), 10, 40)

O("t45.7472", "Adana'dan Kalkan Nakliye Uçakları", "Bağdat'ta krallık bir sabahta yıkıldı, aynı gün Lübnan yardım istedi. Amerikan uçakları Adana'daki üsse iniyor, oradan Beyrut'a geçiyor. Üs savunma için kurulmuştu, Beyrut haritada hayli güneyde. Muhalefet soruyor: buna kim, ne zaman izin verdi?\\n\\nCevabımız ne olsun?", [
    ("Müttefik geçer. Soru yersiz.", bati(7) + bk("syr", -8) + bk("irq", -6) + sov(3) + itibar(-2), 7),
    ("Geçsinler, bundan sonra önce izin istensin.", bati(1) + itibar(4) + bk("syr", -4) + kurum(1) + pp(-15), 7),
    ("Üssü yalnız NATO işi için aç.", bati(-8) + itibar(5) + bk("syr", 6) + bk("irq", 5) + sov(-2), 4),
    ("Bedelini konuş: kredi ve buğday.", bati(3) + borc(-6) + bk("syr", -6) + itibar(-1), 8, huy("bati"))], R("disisleri"),
    {"n": "15 Temmuz 1958'de Amerikan birlikleri Lübnan'a çıktı, hazırlıkta Adana üssü kullanıldı. Üslerin hangi iş için, kimin izniyle kullanılacağı sorusu Türkiye'de o yazdan sonra hiç kapanmadı."})
basla(7472, _b("t45_natoda") + arasi("1958.6.30", "1958.9.15"), 17, 4)

# ================================================================ Tarihi olmayan hudut işleri: nabız havuzu çağırır, bir oyunda bir kez gelir
# En erken gelebildiği ay: hepsi ilk yıla yığılmasın, komşunun bakışı o güne kadar biçimlensin
ILK = {7454: "1945.9.1", 7450: "1946.3.1", 7452: "1946.9.1", 7464: "1947.3.1", 7455: "1947.8.1", 7460: "1948.2.1", 7458: "1948.6.1", 7462: "1949.3.1", 7459: "1949.10.1", 7453: "1950.3.1", 7456: "1951.3.1", 7457: "1951.10.1",
       7461: "1952.6.1", 7451: "1953.5.1", 7465: "1955.4.1", 7463: "1956.5.1", 7466: "1954.1.15"}
def is_(k, no, ad, metin, sec, resim, not_, kosul_="", sans=22):
    t = KOM[k][0]
    O(f"t45.{no}", ad, metin + K_, sec, resim, ger(not_) if not_[0] != "!" else {"n": not_[1:]})
    f = f"t45_cv_{no}"
    S_M.append(eger(ulke(t) + _nb("t45_ara") + _nb(f) + f"date > {ILK[no]}\n" + kosul_, f"random = {{\n\tchance = {sans}\n\tset_country_flag = {f}\n{gir(ARA)}\n\tcountry_event = {{ id = t45.{no} days = 2 random_days = 12 }}\n}}\n").strip())
DOST = lambda k: vu(BK(k), 55)
SOGUK = lambda k: va(BK(k), 40)

is_("syr", 7450, "Kaçak Mektup, Resmî Koyun", "Kilis'te jandarma gece bir sürü çevirdi: iki yüz koyun, üç çoban, bir torba mektup. Koyunun kaçak olduğu belli, mektupların ne olduğu değil; çoğu düğün daveti. Hududun iki yanındaki köylerin aynı düğüne gittiği anlaşıldı. Yüzbaşı soruyor: koyuna mı işlem yapalım, düğüne mi?", [
    ("Pasavan ver: hudut köylüsü günübirlik geçsin.", bk("syr", 6) + dogu(-4) + gecim(-1) + kurum(1), 7),
    ("Kanun neyse o. Sürü satılsın.", bk("syr", -3) + dogu(4) + borc(-1), 5),
    ("Koyunu geri çevir, mektupları dağıt.", bk("syr", 2) + dogu(-1), 7),
    ("Kaçağın başını bul: çoban değil, tüccar.", bk("syr", 1) + borc(-2) + kurum(2) + pp(-10), 8, huy("kanun"))], R("halepsokak"),
    "1921'de demiryolu boyunca çizilen hudut birçok köyü ve aşireti ikiye ayırdı. Hudut halkına günübirlik geçiş belgesi sonraki antlaşmalarda düzenlendi. Sürü ve torba kurgudur.")
is_("syr", 7451, "Asi Nehri Denize Nereden Döküldü?", "Hatay Valisi'nin yazısı: Asi bu yaz Antakya köprüsünün altında taştan taşa atlanacak kadar az. Yukarıda Suriye yeni bir kanal açmış. Şam'a sorduk, cevap haritayla geldi; haritada nehir denize de Suriye'de dökülüyor. Su hakkında tek kelime yok.\\n\\nHaritaya mı cevap verelim, suya mı?", [
    ("Haritayı iade et, tek satırla.", bk("syr", -6) + sd(0.03) + gecim(1), 6),
    ("Suyu ölçecek ortak bir heyet.", bk("syr", 7) + pp(-20) + gecim(-1), 6, DOST("syr")),
    ("Amik Ovası'na kendi bendimizi yapalım.", bk("syr", -2) + borc(4) + gecim(-3), 7),
    ("Bekle. Yağmur yağınca konu kapanır.", gecim(2) + dogu(1), 4)], R("bentdere"),
    "Hatay 1939'da Türkiye'ye katıldı, Suriye bunu uzun yıllar tanımadı ve vilayeti haritalarında kendi içinde gösterdi. Asi gerçekten Suriye'den geçip Hatay'dan denize dökülür. Kanal kurgudur.")
is_("irq", 7452, "Habur'da Bir Gece", "Irak karakolundan bir onbaşı, elinde fener, suyu geçip bize geldi. Silahını teslim etti, sonra sebebini söyledi: karakolda doğum var, ebe bizim köyde. Nöbetçi subay kitaba baktı, böyle bir madde bulamadı. Ebe fener sönmeden yola çıktı.\\n\\nSabah rapor yazılacak. Ne yazılsın?", [
    ("Olanı yaz. Telsizle iki karakol arası konuşsun.", bk("irq", 6) + dogu(-2) + kurum(1), 8),
    ("Hudut ihlali yazılsın, ceza verilmesin.", bk("irq", 1) + kurum(1), 7),
    ("Bir daha izinsiz kimse geçmesin.", bk("irq", -5) + dogu(2) + sd(0.01), 3)], R("musuldicle"),
    "1926 Ankara Antlaşması ile 1946 antlaşması iki ülkenin hudut memurlarının doğrudan haberleşmesini öngörüyordu. Gece ve kişiler kurgudur.")
is_("irq", 7453, "Dicle'nin Sal Kervanı", "Diyarbakır'dan Musul'a kelek iniyor: şişirilmiş tulum üstünde karpuz, tahta, iki yolcu. Bu yıl Musul gümrüğü tulumdan da vergi istedi. Kelekçi tulumu söndürdü, koltuğunun altına aldı, “şimdi yok” dedi. Haber iki başkente de ulaştı, ikisinde de aynı kişiyi güldürmedi.\\n\\nTicaret masası açılsın mı?", [
    ("Açılsın: kelek, kamyon, petrol hepsi bir arada.", bk("irq", 7) + gecim(-3) + pp(-15), 7, DOST("irq")),
    ("Biz de onların hurmasından alalım.", bk("irq", -5) + borc(-1) + gecim(1), 5),
    ("Kelekçiye kamyon kredisi ver.", borc(2) + dogu(-4) + gecim(-1), 7)], R("musuldicle"),
    "Dicle'de tulumlu sallarla yük taşıma yüzyıllarca sürdü, kara yolu açıldıkça azaldı. Tulum vergisi kurgudur.", "date < 1955.1.1\n")
is_("per", 7454, "Dilucu'nda Üç Devlet", "Aras'ın kıyısında üç hudut bir noktada birleşiyor; Türk, İran ve Sovyet nöbetçileri birbirinin sigarasını görür. Dün nehir yatağını değiştirdi, elli dönüm toprak bir gecede öte yana geçti. Üstünde bir kavak, kavağın altında bizim nöbetçinin taburesi var.\\n\\nKavak kimin?", [
    ("Hudut nehirdir; nehir nerede ise orası.", bk("per", 4) + sov(-2) + sd(-0.01), 6),
    ("Hudut kâğıttadır; kavak bizimdir.", bk("per", -3) + sov(3) + sd(0.02), 6),
    ("Üç taraflı ölçüm, üç dilde zabıt.", bk("per", 5) + sov(-2) + pp(-20) + itibar(2), 7),
    ("İran'la ölç, kuzeye sonra haber ver.", bk("per", 8) + sov(2) + bati(1), 7, DOST("per"))], R("leninakan"),
    "Türkiye'nin Aras boyundaki kısa Iğdır uzantısı, 1932'de İran'la yapılan hudut düzeltmesinin komşusudur; üç ülke orada yan yana gelir. Nehrin yatak değiştirmesi ve kavak kurgudur.", BARIS)
is_("per", 7455, "Makulu Kadının Halısı", "Ağrı'nın eteğinde kurulan hafta pazarına İran'dan gelen kadınlar halı getirdi. Gümrük memuru sayarken bir halının köşesinde Arap harfleriyle dokunmuş bir satır gördü: dokuyanın adı ve “yarım kaldı.” Kadın yarım halı sattığını saklamıyor, ötekini dokumak için yün lazım.\\n\\nPazar sürsün mü?", [
    ("Haftada iki gün, gümrüksüz.", bk("per", 6) + dogu(-4) + borc(1), 7),
    ("Sürsün, vergisi alınsın.", bk("per", 1) + borc(-1) + dogu(-1), 7),
    ("Kapat. Kalabalıkta kaçakçı saklanıyor.", bk("per", -5) + dogu(4) + subay(-1), 3)], R("kurtkoy"),
    "Türkiye ile İran hudut halkının küçük alışverişi antlaşmalarla düzenlenir, köylüler günlük ihtiyacını karşı pazardan alırdı. Pazar ve halı kurgudur.")
is_("gre", 7456, "Sakız'dan Atılan Şişe", "Çeşme'de bir çocuk kumda şişe buldu. İçinde Rumca bir kâğıt: Alaçatı'da doğmuş bir kadın, evinin önündeki incir ağacını soruyor. Tarifi eksiksiz. Ağaç duruyor, evde Giritli bir aile oturuyor. Kaymakam yazıyı ne yapacağını bilemedi, Ankara'ya gönderdi.\\n\\nŞişeye cevap verelim mi?", [
    ("İncirle birlikte bir vapur daveti gönder.", bk("gre", 7) + itibar(3) + borc(1), 7),
    ("Kaymakam kendi adına yazsın.", bk("gre", 3) + ist(0.01), 8),
    ("Arşive kaldır.", bk("gre", -2) + pp(5), 4)], R("iskelehalk"),
    "1923 mübadelesi bir buçuk milyona yakın insanı iki yakadan kaldırdı. Sakız ile Çeşme arası açık havada karşıdan görünür. Şişe ve incir kurgudur.")
is_("gre", 7457, "Meis'e Giden Ekmek", "Kaş'ın karşısındaki Meis'te fırın yok, un da yok. Adadakiler bayrak değişeli beri ekmeği Kaş'tan alıyor; kayıkçı parasını bazen balıkla alıyor. Yeni gelen Yunan jandarması kayıkçıdan pasaport istedi. Kayıkçı pasaportun ne olduğunu Kaş'ta sormuş, Kaş'ta da bilen çıkmamış.\\n\\nEkmek nasıl geçecek?", [
    ("Kayık serbest. Atina'ya bir satır yazılır.", bk("gre", 7) + itibar(1), 8),
    ("Ekmek başımızın üstünde, kâğıdı da olsun.", bk("gre", 2) + kurum(1) + pp(-5), 7),
    ("Jandarma ekmek istiyorsa kendi fırınını yapsın.", bk("gre", -7) + sd(0.02), 3),
    ("Ada için ortak bir iskele ve sağlık odası.", bk("gre", 10) + borc(2) + itibar(2), 8, DOST("gre"))], R("ballik"),
    "Meis savaşta ağır zarar gördü, halkının çoğu göçtü; On İki Ada ile birlikte 1947'de Yunanistan'a geçti. Kaş kıyısına iki kilometre kadar uzaktır ve erzakını oradan alırdı. Pasaport sahnesi kurgudur.", "NOT = { has_completed_focus = T45_on_iki_ada }\n")
is_("gre", 7458, "Enez'de Yanlış Atılan Ağ", "Meriç'in ağzında iki balıkçı aynı ağı çekti, ağın iki ucu iki devlette. İçinden bir mersin balığı çıktı, yüz kiloya yakın, karnı havyar dolu. Balık hudut ihlali yapmış sayılırsa müsadere edilir. İki karakol balığın başında, üç saattir buz eriyor.\\n\\nBalık ne olacak?", [
    ("Ortadan kesilsin, zabıt tutulsun.", bk("gre", 5) + ist(0.01), 8),
    ("Havyar Ankara'ya, balık onlara.", bk("gre", -2) + pp(15), 5),
    ("Hepsi onların olsun. Seneye ağ ortak.", bk("gre", 8) + gecim(1), 6)], R("ballik"),
    "Meriç ağzında mersin balığı o yıllarda hâlâ tutulurdu, sonra neredeyse yok oldu. Nehrin ana kolu hududu çizer. Ağ ve karakol sahnesi kurgudur.")
is_("bul", 7459, "Kapıkule'de Türkü", "Hudut bekçileri geceleri radyo dinliyor. Bulgar karakolunda Deliormanlı bir er var, bizim yayını açıyor; bizimkiler de onların yayınını. Komiser bunu “ideolojik sızma” diye yazdı, hangi yönden sızdığını belirtmedi. Dün akşam iki karakolda aynı türkü çalıyordu, dört dakika farkla.\\n\\nRadyo sussun mu?", [
    ("Sesi biraz aç. Duyanın hoşuna gidiyor.", bk("bul", -3) + sov(1) + itibar(2), 7),
    ("Sofya'ya ortak bir konser teklif et.", bk("bul", 7) + sov(-2) + bati(-2), 6),
    ("Nöbette radyo olmaz.", bk("bul", 2) + subay(-1) + ist(-0.01), 6)], R("radyoevi"),
    "Bulgaristan'da savaştan sonra altı yüz bini aşkın Türk yaşıyordu; Ankara Radyosu onların evlerinde de dinlenirdi. Karakol sahnesi kurgudur.", "BUL = { has_government = communism }\n")
is_("bul", 7460, "Bahçıvan Casus", "Edirne Emniyeti bir adam yakaladı: cebinde köprünün ölçüleri, tohum torbasında bir fotoğraf makinesi. Adam Bulgar tarafında bahçıvan olduğunu söylüyor, domatesi gerçekten iyi biliyor. Aynı hafta Burgaz'da bizim bir tütün tüccarı tutuldu; o da yalnız tütün bildiğini söylüyor.\\n\\nİkisi birbirine denk mi?", [
    ("Gece köprüde değiş tokuş.", bk("bul", 5) + sov(-1) + pp(-10), 7),
    ("Mahkemeye çıkar, gazeteye yaz.", bk("bul", -6) + sov(3) + bati(3) + sd(0.02), 6),
    ("Bahçıvanı konuştur, sonra bırak.", bk("bul", -2) + pp(25) + kurum(-2), 7, huy("sert")),
    ("Avukatı olsun, delil neyse o.", bk("bul", 1) + kurum(3) + bati(1), 7, huy("kanun"))], R("gazeteci"),
    "iki blok arasındaki Trakya hududunda iki taraf da haber topladı, casusluk davaları gazetelere çıktı. Bu iki adam kurgudur.", "BUL = { has_government = communism }\n")
is_("yug", 7461, "Manastır'dan Bir Fotoğraf", "Belgrad elçiliğine bir zarf geldi. İçinde Manastır Askerî İdadisi'nin 1899 tarihli sınıf fotoğrafı; arkasında Makedonca bir not: “Binada artık müze var, boş bir odamız kaldı, ne koyalım?” Hariciye'de üç kişi fotoğrafa büyüteçle baktı, ikisi aynı çocuğu gösterdi.\\n\\nOdaya ne koyalım?", [
    ("Okulun hikâyesi; iki dilde, iki hükûmetin parasıyla.", bk("yug", 8) + borc(1) + itibar(4), 7),
    ("Bir büst gönder.", bk("yug", 3) + itibar(2) + borc(1), 7),
    ("Blok değiştiren ülkeye emanet verilmez.", bk("yug", -5) + pp(10), 3)], R("belgradpazar"),
    "Mustafa Kemal 1896-1899 arasında Manastır Askerî İdadisi'nde okudu; bina bugün müzedir ve içinde ona ayrılmış bir oda vardır. Zarf ve not kurgudur.")
is_("yug", 7462, "Çimento, Erik, Torna", "Belgrad'ın teklifi bir sayfalık cetvel:\\n\\nVerecekleri: torna tezgâhı, çimento, kuru erik.\\nİstedikleri: pamuk, krom, susam.\\nPara: yok. İki tarafta da yok; bu yüzden takas.\\n\\nSanayi dairesi tornaları beğendi. Tarım dairesi eriği sormuş, bizde de var. Bir de not düşmüşler: cevap postayla değil, elden.\\n\\nTakas edelim mi?", [
    ("Torna karşılığı pamuk.", bk("yug", 5) + bina(343, "industrial_complex") + gecim(2) + sov(1), 7),
    ("Kromu Batı'dan dövizle satarız, takas az olsun.", bk("yug", -2) + borc(-2) + bati(1), 6),
    ("Çimentoyu al, göçmene ev yap.", bk("yug", 4) + gecim(-2) + borc(1), 6),
    ("Beş yıllık anlaşma, erik dahil.", bk("yug", 9) + borc(-3) + bina(343, "industrial_complex") + bati(1), 8, huy("plan"))], R("izmirliman"),
    "1950'lerin başında dövizi az ülkeler ticareti takas ve kliring hesabıyla yürüttü; Türkiye ile Yugoslavya arasında da böyle anlaşmalar yapıldı. Cetvel kurgudur.")
# Koltuktakinin huyu dışarıdan da görülür: aynı hafta iki sefir, tek cümle
is_("irq", 7463, "Sefirlerin Kâğıt Oyunu", "Ankara Palas'ta çarşambaları üç komşu sefiri kâğıt oynar. Bu hafta oyundan çok Hariciye'yi konuştular. Biri bakanın sözünün nereye kadar geçtiğini sordu, öteki kimin telefonuna çıktığını. Garson her şeyi duydu, Hariciye'ye yalnız kimin kazandığını bildirdi.\\n\\nSefirler bizden ne beklesin?", [
    ("Her ay üçü birden kahveye çağrılsın.", bk("irq", 4) + bk("per", 4) + bk("syr", 4) + pp(-20), 7),
    ("Önce Batı sefirleri, sıra sonra onlara gelir.", bati(4) + bk("irq", -4) + bk("per", -4) + bk("syr", -4), 6),
    ("Bakan masaya otursun, dördüncü eksikti.", bk("irq", 8) + bk("per", 8) + bk("syr", 7) + itibar(2), 9, huy("komsu")),
    ("Bakan uğrasın, Atlantik'i anlatsın.", bati(3) + bk("irq", 3) + bk("per", 3) + bk("syr", -6), 7, huy("bati"))], R("ankaraev"),
    "Ankara Palas, başkentin ilk yıllarından beri sefirlerin ve vekillerin buluştuğu yerdi. Çarşamba oyunu kurgudur.", "country_exists = PER\ncountry_exists = SYR\n")
is_("per", 7464, "Hoy'dan Gelen Talebe", "Ankara'daki fakülteye Hoy'dan on iki talebe kaydoldu. Türkçeleri bizimkinden eski, kelimeleri bizim lügatte. İran elçiliği liste istedi; kimin okuduğunu değil, kimin kiminle okuduğunu soruyor. Fakülte sekreteri listeyi hazırladı, göndermeden sordu.\\n\\nListeyi verelim mi?", [
    ("Talebe talebedir. Liste yok, burs var.", bk("per", -5) + itibar(3) + borc(1) + kurum(1), 6),
    ("Yalnız adlar ve bölümler.", bk("per", 3) + kurum(-1), 6),
    ("Karşılık iste: bizden de on iki talebe Tahran'a.", bk("per", 6) + itibar(2) + borc(1), 8)], R("dtcf"),
    "İran'ın kuzeybatısında milyonlarca insan Azerbaycan Türkçesi konuşur; Tebriz'in okulları 1946 sonunda yeniden Farsçaya döndü. Talebeler ve liste kurgudur.")
is_("syr", 7465, "Halep'teki Terzi", "Halep'te bir terzi, 1915'te Antep'ten çıkarılmış bir ailenin oğlu, konsolosluğa geldi. Vize istemiyor; annesinin evinin kapı numarasını istiyor, yazıp duvara asacakmış. Tapu kaydı bulundu. Ev bugün bir kaymakamın. Konsolos kaydı göndermeden önce ne göndermiş olacağını soruyor.\\n\\nKaydı verelim mi?", [
    ("Ver. Numara onun, hatıra da.", azinlik(-4) + itibar(3) + sd(-0.01) + pop("fascism", 0.01), 5),
    ("Ver, yanına ziyaret izni ekle.", azinlik(-6) + itibar(4) + bati(2) + pp(-20), 5),
    ("Kayıt bulunamadı de.", azinlik(4) + itibar(-2) + pp(10), 6)], R("halepsokak"),
    "1915 tehcirinde yüz binlerce Ermeni öldü; sağ kalanların büyük bir bölümü Halep'e sığındı ve geride kalan evler başkalarına verildi. Terzi ve kapı numarası kurgudur.")
is_("bul", 7466, "Tuna'dan Gelen Buz", "Karadeniz'de bu kış buz var; Tuna'dan kopan parçalar Boğaz'a kadar indi. Varna'dan kalkan bir şilep dümensiz, Kilyos açığında sürükleniyor. Yirmi iki tayfa. Kaptan telsizde Bulgarca yardım istedi, sonra Türkçe; ikincisi daha kısa sürdü.\\n\\nTahlisiye çıksın mı?", [
    ("Çıksın. Bayrağı sonra sorarız.", bk("bul", 8) + sov(-2) + itibar(3) + "add_manpower = -10\n", 9),
    ("Çıksın, gemi limana alınınca aransın.", bk("bul", -1) + bati(1) + kurum(1), 6),
    ("Varna'dan kendi gemileri gelsin.", bk("bul", -9) + itibar(-4) + ist(-0.02), 2)], R("bogaz"),
    "Şubat 1954'te Tuna'dan gelen buz parçaları İstanbul Boğazı'nı kapladı, yürüyerek karşıya geçen oldu. Kilyos'ta eskiden beri bir tahlisiye istasyonu vardır. Şilep kurgudur.", "date < 1954.3.20\n", 90)
