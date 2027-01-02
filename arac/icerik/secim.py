"""Siyasi İrade ve Direnç, ikinci dosya: Seçim Kanunu ve ilk genel seçim (SPOILER).

Takvime değil oyuncunun kurduğu düzene bağlıdır: Demokrat Parti kurulduktan sonra açılır, parti geç kurulursa her şey o kadar kayar; parti hiç kurulmazsa açılmaz (t45.532). Tarihî yolda günler tutar:
2 Mart 1946 açılış, 26 Nisan belediye kararı, 26 Mayıs belediye seçimi, 5 Haziran kanun, 10 Haziran tarih, 21 Temmuz genel seçim. Dosya açıkken t45.15 gelmez (temel.py, SART); t45_hileli_sandik ile t45_serbest_secim'i bu dosya verir.

Beş ayrı gelişme ayrı tutulur: muhalefetin kurulması (org), seçime girmesi (girdi), temsil (nisp), sandık güvenliği (oy, say, kur, sakla), Meclis'in denetimi (itiraz). Biri ötekini getirmez.
Tek parti Meclis'inde oylanan kanun geçer; direnç grupta metni kırpar, taşrada emri bekler gibi yapar. baski: valilerin ve ilçelerin kendiliğinden yaptığı. Susmak da emirdir: genelge yazılmazsa baskı büyür.
Ayar: tarihî yolda gerçek pay Yalman'ın tahminine (150 sandalye) yakın çıkar, ilan edilen 61 dolayında kalır. Sonuç hesabı: gerçek pay Sandık Hesabı'ndan (t45_dpguc) ve partinin aday çıkarabildiği yerlerden gelir, ilan edilen pay baskının kanunun bıraktığı delikten geçebildiği kadar eksilir. Pusula yakılırsa gerçek payı oyuncu da hiçbir zaman öğrenemez.

Gerçek olan (İdem 2022, dergipark 2514789; Akandere, atamdergi 216; TBMM Tutanak, 7. dönem c. 22-24, 8. dönem c. 1 ve 3): 4918 sayılı kanun 5 Haziran 1946'da kabul edildi: tek dereceli, liste usulü çoğunluk, her il bir çevre, kurullar belediyeden,
oy açıkta (m. 24), pusulalar yakılır (m. 27). Menderes yargı denetimi ve nispi temsil istedi. Seçimin yenilenmesi 10 Haziran'da 379'a 2 ile geçti. DP belediye seçimine girmedi, 21 Temmuz'da 47 çevrede girdi. CHP 397, DP 61, bağımsız 7. 36 ile itiraz edildi, hiçbiri kabul edilmedi.
Yalman da Toker de, farklı hesaplarla, dürüst bir seçimi CHP'nin yine kazanacağını yazdı. Tutum, baskı ve örgüt sayıları model değeridir. Kimlikler 7800-7869."""
import dsl
from icerik import masa
from dsl import *
from icerik.temel import _TEK, _b, _nb
from icerik.odaklar import iktidar
from icerik.olaylar import O, MEC, YAZ, GOST
from icerik.dert import vu, va
from icerik.tanidik import R, KUR
from icerik.irade import ise, gizli, degil, veya
from icerik.isler import is_ekle, is_sil
from icerik.dosya import Dosya

AK = {
    "tes": ("Parti teşkilatı", "İlçe başkanları. Kaybetmeyi hiç denemediler.", -15),
    "sert": ("Partinin sertleri", "Muhalefete izin verildi, yeter, diyorlar.", -45),
    "ilim": ("Partinin ılımlıları", "Genç mebuslar. Dürüst bir seçim istiyorlar.", 35),
    "vali": ("Valiler", "Emri okurlar, sonra ne istendiğini düşünürler.", -5),
    "dp": ("Demokrat Parti", "Kuruldu. Seçime girip girmeyeceği belli değil.", -10),
    "hakim": ("Hâkimler", "Sandık başına çağrılırlarsa sözleri dinlensin isterler.", 15)}
A_ = list(AK)
SEB = ["", "Tutulan sözü not etti.", "Tutulmayan sözü not etti.", "Söz aldı, bekliyor.", "Gizli oyu duydu.", "Sayımın açık yapılacağını okudu.", "Sayımın kapalı yapılacağını okudu.", "Sandık kuruluna kimin oturacağını öğrendi.",
       "Nispi temsili duydu.", "Pusulaların saklanacağını duydu.", "Pusulaların yakılacağını duydu.", "Grup toplantısından geliyor.", "Kapının açık olduğunu gördü.", "Uyarıldı, unutmadı.", "Takvimi okudu.", "Açık bir emir aldı.",
       "Ne istendiğini kendisi tahmin ediyor.", "Radyoda sesini duydu.", "Radyodan uzak tutuldu.", "Aday listesini okudu.", "Müfettişin geldiğini gördü.", "İsteği geri çevrildi.", "Dinlendiğini gördü.", "Köyde kâğıt soruldu.", "Sonucu okudu.", "Kanunun kırpıldığını gördü."]
SOZ = {
    1: ("dp", "Sandık başında onların da adamı oturacak", "kanun çıkınca", lambda D: D.b("gecti") + D.vu("kur", 1), lambda D: D.b("gecti") + D.va("kur", 1), (5,)),
    2: ("dp", "Seçim günü valiler karışmayacak", "sayım gecesi", lambda D: D.b("sayildi") + D.va("baski", 40), lambda D: D.b("sayildi") + D.vu("baski", 40), ()),
    3: ("tes", "Aday listesini ilçeler yazacak", "aday listesi asılınca", lambda D: D.b("liste_ilce"), lambda D: D.nb("liste_ilce") + veya(D.b("liste_baska"), D.b("sayildi")), (4,)),
    4: ("ilim", "Aday listesi yenilenecek", "aday listesi asılınca", lambda D: D.b("liste_yeni"), lambda D: D.nb("liste_yeni") + veya(D.b("liste_ilce"), D.b("liste_eski"), D.b("sayildi")), (3,)),
    5: ("sert", "Sayım usulü değişmeyecek", "kanun çıkınca", lambda D: D.b("gecti") + D.es("say", 0), lambda D: D.b("gecti") + D.es("say", 1), (1, 6)),
    6: ("hakim", "Kurulların başında hâkim oturacak", "kanun çıkınca", lambda D: D.b("gecti") + D.es("kur", 2), lambda D: D.b("gecti") + D.va("kur", 2), (5,))}
D = Dosya("t45_sc_", "Sc", AK, SEB, SOZ, olay("t45.7809", 1))
D.SOZ = SOZ = {i: (a, m, v, t(D), b(D), c) for i, (a, m, v, t, b, c) in SOZ.items()}
V, es, kur_, ek, tut, ses, ipucu, soz, guven, metin = D.V, D.es, D.kur, D.ek, D.tut, D.ses, D.ipucu, D.soz, D.guven, D.metin
KANUN, KAMPANYA, SONRA = es("asama", 1), es("asama", 3), es("asama", 4)
ACIK = _TEK + _b("t45_dp_kuruldu") + "".join(_nb(f) for f in ("t45_cunta", "t45_sal", "t45_dp_yasak"))

def taraf(n, j=""): return ipucu("baski_" + ("p" if n > 0 else "m") + ("2" if abs(n) >= 15 else "1"), "Taşrada sandığa karışma §" + (("R" if n > 0 else "G") + ("belirgin biçimde " if abs(n) >= 15 else "") + ("artar" if n > 0 else "azalır")) + "§!") + gizli(ek("baski", n) + D.sinir("baski", 0, 100))
def orgut(n): return ipucu("org_" + ("p" if n > 0 else "m"), f"Muhalefetin örgütü §Y{'büyür' if n > 0 else 'yavaşlar'}§!") + gizli(ek("org", n) + D.sinir("org", 0, 96))
HAM = ipucu("hamle", "Kanun için dört müdahaleden biri harcanır.") + gizli(ek("hamle", 1))
SHAM = ipucu("shamle", "Kampanyadaki dört müdahaleden biri harcanır.") + gizli(ek("shamle", 1))
def yap(a): return D.bayrak("y_" + a)
def VAZ(a): return ("Şimdi değil.", gizli(f"clr_country_flag = {V}y_{a}\n"), 1)
E_ = D.E
GUN_AD = loc(V + "is_secim", "Genel seçim"); KAN_AD = loc(V + "is_kanun", "Seçim kanununun oylaması")

# ---------------------------------------------------------------- Kuruluş ve her günün işi
E_["kur"] = ("".join(D.rast("s_" + a, -5, 5) + ek("s_" + a, x[2]) + kur_("n_" + a, 0) for a, x in AK.items()) + "".join(kur_(f"z{i}", 0) for i in SOZ)
    + "".join(kur_(a, n) for a, n in dict(itibar=60, asama=1, gun=95, belk=55, bel=0, sira=8, ay=30, org=24, baski=38, hamle=0, shamle=0, oy=0, say=0, kur=0, sakla=0, nisp=0, itiraz=0, disiplin=0, sandalye=0, girdi=0, sonra=0, son=0).items())
    + ise(_b("t45_ir_basladi"), f"set_variable = {{ {V}itibar = t45_ir_itibar }}\n" + D.sinir("itibar", 30, 90))
    + is_ekle(KAN_AD, 95) + D.bayrak("basladi") + f"{V}gor = yes\n" + olay("t45.7800"))
E_["gor"] = f"{V}grup_ = yes\nclear_array = {V}sozler\n" + "".join(ise(vu(f"{V}z{i}", 1) + f"check_variable = {{ {V}sozler^num < 3 }}\n", f"add_to_array = {{ {V}sozler = {i} }}\n") for i in SOZ)
# Ayda bir: örgüt büyür; emir yoksa baskı da büyür
E_["ayda"] = (ek("org", 7) + ise(vu("t45_dpguc", 60), ek("org", 2)) + ise(D.b("bina"), ek("org", -2)) + D.sinir("org", 0, 96)
    + ise(D.nb("tarafsiz"), ek("baski", 3)) + ise(D.va("s_tes", -35), ek("baski", 3)) + ise(D.va("s_vali", -25), ek("baski", 2)) + ise(D.b("kazan"), ek("baski", 6)) + ise(D.b("tarafsiz") + D.b("teftis"), ek("baski", -4)) + D.sinir("baski", 0, 100))
# Grup: kanun geçer, metin kırpılabilir. Kırpılan sırayla en yeni usuldür.
KIRP = lambda v, n: kur_(v, n) + D.bayrak("kirp_" + v)
E_["grup_"] = f"set_variable = {{ {V}grup = {V}s_tes }}\n" + D.carp("grup", 0.7) + f"set_variable = {{ {V}h2 = {V}s_sert }}\n" + D.carp("h2", 0.2) + ek("grup", f"{V}h2") + ek("grup", f"{V}disiplin")
E_["oyla"] = (f"{V}grup_ = yes\n"
    + ise(D.va("grup", -24), ise(es("kur", 2), KIRP("kur", 1), ise(es("nisp", 1), KIRP("nisp", 0), ise(es("sakla", 1), KIRP("sakla", 0)))))
    + ise(D.va("grup", -46), ise(es("say", 1), KIRP("say", 0), ise(es("oy", 1), KIRP("oy", 0))))
    + D.bayrak("gecti") + kur_("asama", 2) + is_sil(KAN_AD) + olay("t45.7804"))
# Sayım gecesi: gerçek pay, sonra ilan edilen pay
E_["say_"] = (f"set_variable = {{ {V}gercek = t45_dpguc }}\n" + ise(es("nisp", 1), D.carp("gercek", 0.7) + D.sinir("gercek", 5, 90), ek("gercek", -40) + D.carp("gercek", 1.6) + D.sinir("gercek", 0, 100))
    + D.carp("gercek", f"{V}org") + D.carp("gercek", 0.01)
    + f"set_variable = {{ {V}delik = {V}baski }}\n" + ise(es("say", 1), kur_("h", 0.25), kur_("h", 0.9)) + ise(es("oy", 0), ek("h", 0.1)) + ise(es("kur", 1), D.carp("h", 0.6)) + ise(es("kur", 2), D.carp("h", 0.3)) + D.carp("delik", f"{V}h") + D.sinir("delik", 0, 92)
    + f"set_variable = {{ {V}h = 100 }}\nsubtract_from_variable = {{ {V}h = {V}delik }}\n" + D.carp("h", 0.01) + f"set_variable = {{ {V}ilan = {V}gercek }}\n" + D.carp("ilan", f"{V}h")
    + ise(es("girdi", 2), kur_("gercek", 0) + kur_("ilan", 0))
    + f"set_variable = {{ {V}sandalye = {V}ilan }}\n" + D.carp("sandalye", 4.65) + f"round_variable = {V}sandalye\n" + f"set_variable = {{ {V}gsandalye = {V}gercek }}\n" + D.carp("gsandalye", 4.65) + f"round_variable = {V}gsandalye\n"
    + f"set_variable = {{ {V}chp = 458 }}\nsubtract_from_variable = {{ {V}chp = {V}sandalye }}\n" + D.bayrak("sayildi"))
BELGIR = veya(D.vu("s_dp", 8), es("z1", 1), es("z2", 1), D.b("bel_gec") + D.vu("s_dp", -15))
E_["gun_"] = (D.sozler_gun()
    + ise(vu(V + "belk", 1), ek("belk", -1) + ise(D.va("belk", 1), olay("t45.7801"))) + ise(vu(V + "bel", 1), ek("bel", -1) + ise(D.va("bel", 1), ise(BELGIR, D.bayrak("bel_girdi")) + olay("t45.7802")))
    + ise(veya(KANUN, KAMPANYA) + D.vu("gun", 1), ek("gun", -1) + ise(D.va("gun", 1), ise(KANUN, f"{V}oyla = yes\n", kur_("asama", 4) + is_sil(GUN_AD) + olay("t45.7820"))))
    + ise(veya(KANUN, KAMPANYA), ek("sira", -1) + ise(D.va("sira", 1), f"{V}sira_gel = yes\n") + ek("ay", -1) + ise(D.va("ay", 1), kur_("ay", 30) + f"{V}ayda = yes\nt45_dp_hesap = yes\n"))
    + f"{V}gor = yes\n")
KAPAN = kur_("asama", 5) + is_sil(KAN_AD) + is_sil(GUN_AD)
E_["gunluk"] = (ise(D.nb("basladi") + ACIK + "date > 1946.3.1\ndate < 1949.6.1\n" + masa.yer("1946.4.25") + vu("t45_dp_yas", 2) + _nb("t45_serbest_secim") + "NOT = { has_idea = t45_hileli_sandik }\n", f"{V}kur = yes\n")
    + ise(D.b("basladi") + D.va("asama", 5), ise(ACIK, f"{V}gun_ = yes\n", KAPAN)))

# ================================================================ 1. Kanunu kim yazacak
O("t45.7800", "Kanunun İlk Cümlesi", "Seçimlerin tek dereceli olacağı söylendi, nasıl olacağı söylenmedi. Bugüne kadar halk ikinci seçmeni seçiyordu, mebusu o seçiyordu. İkinci seçmen çoğu yerde ilçe başkanının akrabasıydı. Şimdi aradan o çekilecek; geriye bir sandık ve başında oturan birileri kalacak.\\n\\nİçişleri'nin çekmecesinde bir taslak var: kurullar belediyeden, oy açıkta, sayım kurulun kendi arasında, pusulalar sayımdan sonra ateşe. Demokratlar hemen her hafta bir ilçe daha açıyor. Taslağı kim yazsın?", [
    ("İçişleri'nin taslağı Meclis'e gitsin. (Tarihî)", tut(tes=(12, 22), vali=(10, 22), sert=(8, 22), dp=(-10, 21)), 12),
    ("Taslağı partinin hukukçuları yeniden yazsın.", ipucu("hukukcu", "Grup, hukukçuların yazdığı metne §Gdaha az dokunur§!.") + gizli(ek("disiplin", 8)) + tut(ilim=(18, 22), hakim=(12, 22), sert=(-10, 21)) + pp(-15), 5),
    ("Bir nüshası Demokratlara da gönderilsin.", tut(dp=(22, 22), ilim=(8, 22), sert=(-18, 21), tes=(-10, 21)) + rejim(0.03), 4)], R("ulusmeclis"), {
    "n": "Türkiye 1876'dan beri iki dereceli seçiyordu. Tek dereceli seçim Mayıs 1946'da CHP'nin olağanüstü kurultayında kabul edildi; kanun bir ay sonra çıktı."})

# ================================================================ 2. Kanun: beş müdahale, dört hak
O("t45.7810", "Kapının Arkası", "Taslaktaki iki madde yan yana okununca bir oda beliriyor. Seçmen adını herkesin önünde veriyor, oyunu herkesin önünde atıyor. Sonra herkes dışarı çıkıyor, kapı kapanıyor, sayım başlıyor.\\n\\nBir hukukçu kenara kurşun kalemle yazmış: “Tersi olacaktı.” Teşkilat ise köylünün kapalı yerde ne yapacağını bilemeyeceğini söylüyor. Kapı hangisinin üstüne kapansın?", [
    ("Oy gizli, sayım açık olsun.", HAM + gizli(kur_("oy", 1) + kur_("say", 1)) + tut(dp=(28, 5), ilim=(18, 5), hakim=(10, 5), tes=(-20, 5), sert=(-25, 5)) + pp(-15), 5),
    ("Sayım açık olsun, oy eskisi gibi verilsin.", HAM + gizli(kur_("say", 1)) + tut(dp=(16, 5), ilim=(10, 5), tes=(-14, 5), sert=(-16, 5)), 4),
    ("Oy gizli olsun, sayımı kurul kendi yapsın.", HAM + gizli(kur_("oy", 1)) + tut(dp=(8, 4), ilim=(6, 4), vali=(-6, 4), tes=(-5, 4)), 4),
    ("İki madde de kalsın, sertlere söz ver.", HAM + soz(5) + tut(sert=(25, 3), dp=(-15, 6), ilim=(-10, 6)), 3, D.olur(5) + es("say", 0))], R("eskimeclis"), {
    "n": "4918 sayılı kanunda oy açıkta atılıyor, sayım kurulun kendi arasında yapılıyordu. Temmuz 1948'de oy gizlendi, sayım açıldı; hâkim güvencesi için 1950 beklendi."})
O("t45.7811", "Masanın Başındaki İskemle", "Sandığın arkasında bir masa, masanın arkasında beş iskemle var. Taslağa göre beşini de belediye seçiyor. Belediyelerin hepsi aynı partinin.\\n\\nÜç teklif geldi. Hukukçular ilçe kurullarının başına hâkim istiyor. Demokratlar tek iskemleye razı, yeter ki geceyi orada geçirebilsinler. İçişleri ise masaya yabancı oturtmanın kavga çıkaracağını yazdı. Kim otursun?", [
    ("Kurulların başında hâkim otursun.", HAM + gizli(kur_("kur", 2)) + tut(hakim=(-6, 7), dp=(28, 7), ilim=(14, 7), vali=(-22, 7), tes=(-20, 7), sert=(-22, 7)) + kurum(1) + pp(-20), 4),
    ("Her partinin bir adamı otursun.", HAM + gizli(kur_("kur", 1)) + tut(dp=(18, 7), ilim=(8, 7), tes=(-10, 7), vali=(-8, 7), sert=(-10, 7)) + pp(-10), 6),
    ("Demokratlara bunun sözünü ver, metni sonra yaz.", HAM + soz(1) + tut(dp=(22, 3)), 4, D.olur(1) + es("kur", 0)),
    VAZ("kurul")], R("p_uran"), {
    "n": "Haziran 1946'daki görüşmede Menderes, tasarıda yargı denetiminin bulunmamasını büyük eksik saydı. 1950 kanunu il ve ilçe kurullarının başına hâkimi getirdi."})
O("t45.7812", "Yüzde Elli Bir", "Bir ilin yedi mebusu var. Yarıdan bir fazlasını alan liste yedisini de alıyor. Geride kalanın oyu, sayıldığı gece yok oluyor.\\n\\nKüçük bir ayrıntı daha: taslak, sayılan pusulaların yakılmasını istiyor. Yer darlığı, diyorlar. Bir çuval kâğıt bir dolaba sığar. Ama o çuval durdukça birisi gelip yeniden saymak isteyebilir. Hangisine dokunacaksın?", [
    ("Mebuslar oya göre bölüşülsün, pusulalar da saklansın.", HAM + gizli(kur_("nisp", 1) + kur_("sakla", 1)) + tut(dp=(25, 8), tes=(-28, 8), sert=(-18, 8), vali=(-8, 9), hakim=(10, 9)) + pp(-20), 3),
    ("Pusulalar bir yıl saklansın, liste usulü kalsın.", HAM + gizli(kur_("sakla", 1)) + tut(dp=(12, 9), hakim=(12, 9), ilim=(6, 9), vali=(-10, 9), sert=(-12, 9)) + pp(-5), 5),
    ("Mebuslar oya göre bölüşülsün.", HAM + gizli(kur_("nisp", 1)) + tut(dp=(18, 8), tes=(-25, 8), ilim=(-5, 8)) + pp(-10), 3),
    VAZ("temsil")], R("sayistay"), {
    "n": "Liste usulü 1946'da CHP'nin, 1950 ve 1954'te DP'nin işine yaradı: 1954'te oyların yüzde 57'si sandalyelerin yüzde 90'ından fazlasını getirdi. Pusulaların saklanması 1948'de de oylandı, reddedildi."})
GRUPMU = metin("grup", (D.va("s_tes", -30), "Salon bugün kalabalık. Arka sıralarda ilçe başkanlığından gelenler oturuyor ve gülmüyorlar."), ("", "Salon yarı dolu. Gelenlerin çoğu kanunu değil, kendi yerini merak ediyor."))
O("t45.7813", "Perdeleri Çekili Salon", f"{GRUPMU}\\n\\nParti grubunun kapalı toplantısında tutanak özet geçilir, ama kararlar burada verilir. Genel Kurul'a çıkan metin buradan çıkar; burada çizilen madde kürsüde bir daha görünmez. Grup seni dinliyor. Ne söyleyeceksin?" + KUR, [
    ("“Kaybetmeyi göze almayan parti, kazanmış sayılmaz.”", HAM + gizli(kur_("disiplin", 15)) + tut(ilim=(12, 11), tes=(8, 11), sert=(-6, 11)) + pp(-20), 5),
    ("Aday listesini ilçelere bırakacağına söz ver.", HAM + soz(3) + tut(tes=(30, 3), ilim=(-10, 21)), 6, D.olur(3)),
    ("Kanuna dokunan, listede adını aramasın.", HAM + gizli(kur_("disiplin", 30)) + taraf(8) + tut(tes=(-12, 13), sert=(-10, 13)) + pp(10), 3),
    VAZ("grup")], R("angorameclis"), {
    "n": "Gerçek olan: tek parti döneminde tasarılar Genel Kurul'dan önce parti grubunda konuşulur, grup kararı bağlayıcı sayılırdı. Kürsüde hayır oyunun az olmasının bir sebebi buydu."})
DPTAVIR = metin("dptavir", (D.vu("s_dp", 15), "Gelen iki kişi rahat oturdu, biri sigarasını yaktı."), (D.va("s_dp", -35), "Gelen iki kişi paltosunu çıkarmadı."), ("", "Gelen iki kişi kapıya yakın oturdu."))
O("t45.7814", "Paltolu Misafirler", f"{DPTAVIR} Ellerinde uzun bir liste yok. Tek bir soru var ve cevabı kanunda yazmıyor: seçim günü telefonun öbür ucunda kim olacak?\\n\\nOnlara göre kanun iyi de olsa kötü de olsa vali aynı validir. Ankara'dan ne duyduğuna bakar, duymadıysa tahmin eder. Ne cevap vereceksin?" + KUR, [
    ("“Seçim günü hiçbir vali karışmayacak.”", HAM + soz(2) + tut(dp=(25, 3), vali=(-5, 16)), 5, D.olur(2)),
    ("“Sandıkta sizin de adamınız oturacak.”", HAM + soz(1) + tut(dp=(25, 3), tes=(-8, 7)), 4, D.olur(1) + es("kur", 0)),
    ("“Meydanda ölçülü konuşun. Gerisi kolay.”", HAM + tut(dp=(-15, 13), sert=(10, 22)) + orgut(-4) + pp(10), 4),
    VAZ("dp")], R("inonubayar"))

# ================================================================ 3. Takvimin kendi olayları
O("t45.7801", "Eylülden Mayısa", "Parti grubundan bir teklif geldi: eylüldeki belediye seçimi mayısın sonuna alınsın. Gerekçe bölümünde mevsim, hasat ve yaylaya çıkan köylü yazıyor. Muhalefetin adı geçmiyor.\\n\\nDemokratların birçok vilayette daha tabelası yok. Onlar için dört ay, seçime girmekle girmemek arasındaki fark. Teşkilattan gelen kısa not ise daha açık: “Beklersek onlar da hazır olur.” Seçim ne zaman?", [
    ("Mayısta. (Tarihî)", gizli(kur_("bel", 30)) + tut(tes=(15, 14), sert=(12, 14), dp=(-22, 14), ilim=(-8, 14)) + pp(15), 12),
    ("Mayısta, ama önce Demokratlara danışılsın.", gizli(kur_("bel", 30)) + tut(tes=(8, 14), dp=(-4, 12), ilim=(6, 14)) + pp(-15), 5),
    ("Eylülde. Herkes hazırlansın.", gizli(kur_("bel", 135) + D.bayrak("bel_gec")) + orgut(4) + tut(dp=(18, 14), ilim=(10, 14), tes=(-15, 14), sert=(-15, 14)) + bati(1), 4)], R("meclisbahce"), {
    "n": "CHP grubu belediye seçimini 26 Nisan 1946'da öne almayı kararlaştırdı. Demokrat Parti 8 Mayıs'ta seçime girmeyeceğini bildirdi; milletvekili seçiminin 1947'de, vaktinde yapılmasını istiyordu."})
BELM = metin("bel", (BELGIR + vu("t45_dpguc", 50), "Demokratlar seçime girdi ve bazı sahil şehirlerinde belediyeyi aldı. Bir başkan makam anahtarını mendile sarıp getirdi; masaya koydu, mendili geri aldı."),
    (BELGIR, "Demokratlar seçime girdi, birkaç kasaba dışında kazanamadı. Yine de ilk kez bir belediye meclisinde karşı sırada oturanlar olacak."), ("", "Demokratlar seçime girmedi. Birçok yerde tek liste vardı; sandık başındaki memurlar öğleden sonra iskambil oynadı."))
O("t45.7802", "Belediye Sandığı", f"{BELM}\\n\\nİçişleri katılımın iyi olduğunu söylüyor ve vilayet ortalamalarını veriyor. Muhalefet tek bir şehrin sayısını tekrarlayıp duruyor: başkentte seçmenin çoğu evinde kalmış. İki hesap da kendi içinde doğru olabilir.\\n\\nBu, yazın büyük sandığının provasıydı. Provadan ne öğrenildi?", [
    ("Katılım iyidir, rakamları yayımla.", pp(15) + taraf(4) + tut(vali=(8, 22), ilim=(-6, 21)), 8),
    ("Gelmeyenler neden gelmedi, yerinde sorulsun.", taraf(-6) + tut(ilim=(8, 22), vali=(-6, 20)) + pp(-10), 5),
    ("Karışan kaymakamların adı istensin.", taraf(-10) + tut(vali=(-15, 20), dp=(10, 22), hakim=(6, 22)) + pp(-15), 4)], R("ankcadde"), {
    "n": "26 Mayıs 1946 seçiminden sonra Hikmet Bayur Meclis'te Ankara'daki katılımın yüzde 16 olduğunu söyledi. İçişleri Bakanı Uran, 61 ilin 44'ünde katılımın yüzde 50'yi geçtiği cevabını verdi."})
OYS = metin("oys", (es("oy", 1) + es("say", 1), "Oy kapalı yerde verilecek, sayım seçmenin önünde yapılacak."), (es("say", 1), "Oy herkesin önünde verilecek, sayım da herkesin önünde yapılacak."), (es("oy", 1), "Oy kapalı yerde verilecek, sayımı kurul kendi arasında yapacak."), ("", "Oy açıkta verilecek, sayımı kurul kendi arasında yapacak."))
KURS = metin("kurs", (es("kur", 2), "Kurulların başında hâkim var."), (es("kur", 1), "Kurulda her partiden biri oturacak."), ("", "Kurulları belediye seçecek."))
SAKS = metin("saks", (es("sakla", 1), "Pusulalar bir yıl saklanacak."), ("", "Sayılan pusulalar yakılacak."))
NISS = metin("niss", (es("nisp", 1), "Mebuslar oya göre bölüşülecek."), ("", "Bir ilde önde gelen liste o ilin bütün mebuslarını alacak."))
KIRPILDI = "OR = {\n" + "".join("\t" + D.b("kirp_" + v) for v in ("kur", "nisp", "sakla", "say", "oy")) + "}\n"
KIRM = metin("kirm", (D.b("kirp_say") + D.b("kirp_kur"), "\\n\\nGruptan çıkan metin, gruba giren metin değildi. Hâkim ile açık sayım bir gecede kayboldu. Kim çizdi, diye sorunca herkes ötekini gösterdi."), (D.b("kirp_say"), "\\n\\nGrup, açık sayımı çizdi. Gerekçe bir satır: “Mahallinde huzuru bozar.”"), (D.b("kirp_kur"), "\\n\\nGrup, hâkimi çizdi, yerine her partiden bir üye yazdı. Gerekçe: hâkim sayısı yetmez."), (KIRPILDI, "\\n\\nGrup, metnin en yeni cümlesini çizdi. Gerekçe aranmadı."))
O("t45.7804", "Kanun Çıktı", f"Seçim kanunu kabul edildi. {OYS} {KURS} {SAKS} {NISS}{KIRM}\\n\\nMatbaa ilk nüshaları illere yolluyor. Valiler kanunu değil, yanındaki yazıyı arayacak. Henüz yanında yazı yok.", [
    ("Kanun yayımlansın.", olay("t45.7805", 5), 10),
    ("Çizilen cümleyi basına sen söyle.", guven(8) + tut(ilim=(10, 22), dp=(12, 22), tes=(-12, 25), sert=(-10, 25)) + pp(-10) + olay("t45.7805", 5), 4, KIRPILDI)], R("meclis2"), {
    "n": "4918 sayılı kanun 5 Haziran 1946'da kabul edildi. Her kırk bin kişiye bir mebus düşüyor, her il bir seçim çevresi sayılıyordu. Seçmen yaşı yirmi ikiydi."})
def gun(n): return ipucu(f"gun{n}", f"Genel seçim §Y{n} gün§! sonra.") + gizli(kur_("gun", n) + kur_("asama", 3) + kur_("sira", 9)) + is_ekle(GUN_AD, n) + olay("t45.7806", 6)
ORGM = metin("orgm", (D.va("org", 50), "Demokratların tabelası illerin yarısına yakınında asılı; geri kalanında aday bulsalar listeyi verecek kimse yok."), (D.va("org", 75), "Demokratlar illerin çoğunda var, doğuda hâlâ yoklar."), ("", "Demokratlar neredeyse her ilde liste verebilecek hâlde."))
O("t45.7805", "Üç Takvim Yaprağı", f"Meclis'in süresi gelecek yıl doluyor. Kimse seçimi öne almak zorunda değil, herkes alınacağını biliyor. {ORGM}\\n\\nMasada üç tarih var. Yakın olanı teşkilat istiyor: rakip yetişemez. Uzak olanı Demokratlar istiyor: yetişirler. Ortadaki tarihi kimse istemedi, o yüzden kimse de savunmuyor. Hangisi?", [
    ("Kırk gün sonra. (Tarihî)", gun(41) + tut(tes=(15, 14), sert=(12, 14), dp=(-15, 14), ilim=(-6, 14)) + pp(15), 12),
    ("Sonbaharda.", gun(125) + tut(dp=(6, 14), ilim=(8, 14), tes=(-6, 14)), 5),
    ("Vaktinde, gelecek yıl.", gun(270) + tut(dp=(20, 14), ilim=(5, 14), tes=(-15, 14), sert=(-15, 14)) + bati(1), 4)], R("ankgar"), {
    "n": "Seçimlerin yenilenmesi 10 Haziran 1946'da 2'ye karşı 379 oyla kabul edildi ve gün olarak 21 Temmuz seçildi. Meclis'in süresi 1947'de doluyordu."})
# Taşra teşkilatı girmek ister: örgüt büyüdükçe boykot zorlaşır
BOYKOT = es("say", 0) + es("kur", 0) + veya(D.va("s_dp", -85), D.va("s_dp", -65) + D.va("org", 36))
E_["karar"] = ise(BOYKOT, kur_("girdi", 2), kur_("girdi", 1))
O("t45.7806", "Üç Günlük Toplantı", "Demokratların il başkanları Ankara'da üç gün kapandı. Genel merkezdekiler çekimserdi: bu kanunla girmek, sonucu baştan kabul etmek olur. Taşradan gelenler ısrar etti: girmezsek bize üye olan köylünün yüzüne bakamayız.\\n\\n" + metin("girer", (es("girdi", 2), "Üçüncü gecenin sonunda bildiri çıktı: §YDemokrat Parti seçime girmiyor.§! Sandıkta tek liste olacak."), ("", "Üçüncü gecenin sonunda bildiri çıktı: §YDemokrat Parti seçime giriyor.§! Teşkilat kurabildiği her yerde liste verecek.")) + "\\n\\nBildirinin altında imzadan çok yorgunluk var. Ne cevap vereceksin?", [
    ("Hayırlı olsun.", "", 8),
    ("Girmeleri için bir haftalık kapı aç.", gizli(kur_("girdi", 1)) + orgut(4) + tut(dp=(22, 12), sert=(-15, 21), tes=(-8, 21)) + pp(-25) + bati(1), 5, es("girdi", 2)),
    ("İsteyen girer, istemeyen seyreder.", tut(dp=(-8, 13), sert=(8, 22)) + pp(10), 4)], R("p_bayar"), {
    "n": "Toplantı 16 Haziran 1946'da başladı. Bayar birkaç gün önce 34 ilde ve 160 ilçede teşkilat kurduklarını söylemişti. Parti 63 seçim çevresinin 47'sinde seçime girebildi."})
dsl.OLAY[:] = [(i, m.replace("immediate = { hidden_effect = { t45_olay_geldi = yes } }", f"immediate = {{ hidden_effect = {{ t45_olay_geldi = yes {V}karar = yes }} }}")) if i == "t45.7806" else (i, m) for i, m in dsl.OLAY]

# ================================================================ 4. Kampanya: dört müdahale
O("t45.7815", "Üç Satırlık Genelge", "Valilere gidecek yazının uzunu kısası var. Uzun olanında kanunun maddeleri sayılıyor, sonunda “hassasiyetle” kelimesi geçiyor. Bu kelimeyi her vali başka okur.\\n\\nKısa olanı üç satır ve imza. Bir de hiç yazılmayan var: telefonda söyleniyor, kimde kaldığı bilinmiyor. Hangisi gidecek?" + KUR, [
    ("“Karışan memur işinden olur.” Üç satır, imzalı.", SHAM + gizli(D.bayrak("tarafsiz")) + ise(D.vu("itibar", 50), taraf(-22), taraf(-10)) + tut(vali=(-12, 15), dp=(15, 15), tes=(-15, 15)) + pp(-20), 6),
    ("“Hassasiyetle.” Uzun olanı gitsin.", SHAM + taraf(4) + tut(vali=(6, 16)) + pp(5), 7),
    ("Telefonla: “Bu seçim kazanılacak.”", SHAM + gizli(D.bayrak("kazan")) + taraf(22) + tut(vali=(15, 15), tes=(15, 15), ilim=(-15, 21)) + pp(25), 3)], R("hilmiuran"), {
    "n": "Gerçek olan: İçişleri Bakanlığı temmuzda illere memurların bir parti yararına gayretkeşlik etmemesini yazdı. Aynı ay köylere gidenlerden hangi parti adına geldiklerini gösteren belge istendi."})
O("t45.7816", "On Dakika", "Ankara Radyosu'nda akşam ajansından sonra on dakikalık boşluk var. Yıllardır orada çiftçiye öğüt okunuyordu. Demokratlar bu boşluğu istiyor.\\n\\nHalkevi salonlarını da istediler; kasabada sahnesi ve iskemlesi olan başka yer yok. Binaları devlet yaptırdı, anahtarı partide duruyor. Radyo idaresi cevabı senden bekliyor.", [
    ("Radyo da salonlar da sırayla kullanılsın.", SHAM + orgut(8) + gizli(D.bayrak("radyo")) + tut(dp=(25, 17), ilim=(10, 17), tes=(-20, 21), sert=(-15, 21)) + rejim(0.04) + pp(-20), 5),
    ("Yalnız radyo: her partiye on dakika.", SHAM + orgut(4) + gizli(D.bayrak("radyo")) + tut(dp=(16, 17), tes=(-8, 21)) + pp(-10), 6),
    ("Radyo devletindir, seçim konuşmaz.", SHAM + tut(dp=(-12, 18), tes=(8, 22)) + pp(15), 6)], R("radyoevi"), {
    "n": "Bayar 7 Temmuz 1946'da Saraçoğlu'na radyonun CHP'nin propagandasını yaptığını yazdı. Her partiye günde on dakika radyo hakkını 1950 seçim kanunu tanıdı."})
O("t45.7817", "Dört Yüz Altmış Beş Ad", "Liste uzun. Yarısı yıllardır aynı yerde; bazıları seçildiği ili en son seçildiği yıl gördü. Yanlarında kurşun kalemle işaretler var: hasta, kırgın, sessiz, damat.\\n\\nİlçeler kendi adamını istiyor, adını yazıp yollamış. Gençler listenin yarısının değişmesini istiyor, kendi adlarını yazmaktan çekinmişler. Listeyi kim yazacak?", [
    ("Listeyi ilçeler yazsın.", SHAM + gizli(D.bayrak("liste_ilce")) + tut(tes=(28, 19), ilim=(-12, 19)) + taraf(-6), 6),
    ("Yarısını değiştir. Gelmeyen mebusun yeri boşalsın.", SHAM + gizli(D.bayrak("liste_yeni") + D.bayrak("liste_baska")) + tut(ilim=(28, 19), tes=(-22, 19), sert=(-15, 19)) + pop("neutrality", 0.02) + pp(-20), 4),
    ("Eski liste, birkaç rötuş.", SHAM + gizli(D.bayrak("liste_eski") + D.bayrak("liste_baska")) + tut(tes=(5, 19), ilim=(-18, 19)) + pp(10), 7)], R("dizgi"), {
    "n": "Seçime üç gün kala CHP bütün illerdeki listesini ilan etti. Demokratların tam listesi yayımlanmadı; aday sayıları için kaynaklarda 186, 273 ve 351 gibi farklı rakamlar var."})
O("t45.7818", "Gidip Bakacak Biri", "Vilayetlerden gelen raporlar birbirine benziyor: sükûnet, intizam, memnuniyet. Aynı kelimelerle yazılmış on dört rapor, on dört ayrı vilayetten.\\n\\nBiri gidip bakmalı. Partinin müfettişi her kapıyı açtırır, gördüğünü önce partiye yazar. Hâkimler kapıda bekletilir, gördüğünü kanuna göre yazar. Gazeteci her şeyi görür, hepsini yazar. Kim gitsin?" + KUR, [
    ("İkişer hâkim.", SHAM + gizli(D.bayrak("teftis")) + taraf(-14) + tut(hakim=(12, 20), vali=(-15, 20), dp=(10, 20)) + pp(-20), 5),
    ("Partinin müfettişi.", SHAM + gizli(D.bayrak("teftis")) + taraf(-5) + tut(tes=(-6, 20), vali=(-4, 20)), 6),
    ("Gazeteciler. Trene bilet de ver.", SHAM + gizli(D.bayrak("teftis")) + taraf(-10) + tut(vali=(-20, 20), dp=(12, 20), sert=(-12, 20)) + bati(1) + pp(-10), 4)], R("gazeteci"))

# ================================================================ 5. Kimsenin sormadığı haberler: aktörlerin kendi hamleleri
O("t45.7830", "Anlaşılmayan Bir Soru", "Bir validen şifreli telgraf: “Tebliğden ne kastedildiğinin iş'arı.” Ortada tebliğ yok. Vali kendisine gönderilmemiş bir emrin açıklamasını istiyor.\\n\\nKalem müdürü bunu on yıldır gördüğünü söyledi. Vali soruyu cevap almak için sormaz, cevap gelmediğini dosyaya koymak için sorar. Sonra ne yaparsa, susuldu diye yapar. Ne yazılsın?" + KUR, [
    ("“Kastedilen şudur: karışmayın.”", taraf(-9) + tut(vali=(-8, 15), dp=(5, 15)) + pp(-10), 5),
    ("“Kanunu okuyunuz.”", taraf(2) + tut(vali=(-4, 16)), 6),
    ("Cevap yazılmasın.", taraf(9) + tut(vali=(8, 16)) + pp(10), 6)], R("yukgari"))
O("t45.7831", "İki Jandarma", "Akşam yemeğinden sonra konu yine oraya geldi. Masanın ucundaki eski mebus, ekmeği ikiye bölerken söyledi: partiyi kapatmak için kanun gerekmez, iki jandarma yeter.\\n\\nKimse gülmedi, kimse itiraz da etmedi. Ötekiler sana baktı. Bu söz yarın sabah Demokratların kulağında olacak; senin ne dediğin de.", [
    ("“Bu evde bir daha söylenmesin.”", tut(sert=(-20, 21), dp=(15, 22), ilim=(8, 22)) + guven(4), 5),
    ("Lafı değiştir.", tut(dp=(-6, 13)), 7),
    ("“Hatırlarında olsun.”", tut(sert=(20, 22), dp=(-22, 13), ilim=(-12, 21)) + orgut(-5) + taraf(6) + pp(15), 3)], R("ankkale50"), {
    "n": "Gerçek olan: Metin Toker, 1946'da Demokratların “iki jandarmayla kapatılma” ihtimalini hesaba kattığını yazar. Yemek kurgudur."})
O("t45.7832", "On Bir İmza", "Zarfın üstünde “şahsa mahsus” yazıyor. İçinden on bir imzalı tek sayfa çıktı. İmzaların hepsi partinin genç mebuslarından.\\n\\nİstedikleri şey kısa: oy sayılırken kapı açık dursun. Sebebini de yazmışlar. Dürüst bir seçimi bugün kazanırız, on yıl sonra kazanamayız; öyleyse bugün yapalım. Cevap bekliyorlar, basına vermediler.", [
    ("Haklılar. Sayım açık olsun.", gizli(kur_("say", 1)) + tut(ilim=(18, 22), dp=(14, 5), sert=(-18, 5), tes=(-14, 5)) + pp(-15), 5, es("say", 0)),
    ("Listede onlara yer aç, metne dokunma.", soz(4) + tut(ilim=(15, 3), tes=(-8, 21)), 4, D.olur(4)),
    ("Mektup dosyaya konsun.", tut(ilim=(-15, 21)) + pp(10), 6)], R("dtcf"), {
    "n": "Mektup kurgudur. Gerçekte Ahmet Emin Yalman anılarında aynı hesabı yazdı: dürüst bir seçimde Demokratlar 150 sandalyeyi geçemez, CHP de 1950'ye yüzünün akıyla gidebilirdi."})
O("t45.7833", "Hâkimin Şartı", "Ege'de bir ilçe hâkimi, yolluk isteyen bir dilekçeyle birlikte ikinci bir kâğıt yollamış. Kurulun başına oturacaksa bir şartı var: o gün kaymakam kendisine telefon etmeyecek.\\n\\nKanunda böyle bir hüküm yok, hâkim de bilmiyor değil. Kendisinden önceki hâkimin tayini bir telefondan sonra çıkmış. Adalet Bakanlığı dilekçenin hangisine cevap verileceğini soruyor." + KUR, [
    ("İkisine de. Seçim bitene kadar hâkim tayini yapılmasın.", tut(hakim=(25, 22), vali=(-10, 21)) + kurum(2) + taraf(-5) + pp(-15), 5),
    ("Yolluğu verilsin, öteki kâğıt iade edilsin.", tut(hakim=(-18, 21), vali=(6, 22)), 5),
    ("Şartı kabul, adı gizli kalsın.", tut(hakim=(10, 22)) + taraf(-2), 6)], R("sayistay"))
O("t45.7834", "Kiralık Dükkân", "Demokratlar bir kasabada çarşı içinde dükkân tuttu, tabelayı ısmarladı. Ertesi gün ev sahibi peşinatı geri getirdi. Dükkânı oğluna verecekmiş. Oğlu dokuz yaşında.\\n\\nAynı hafta üç kasabadan aynı şikâyet geldi. Kimse yasak koymamış, kimse tehdit etmemiş. Ev sahiplerinin hepsi belediyeye borçluymuş, hepsi bunu o hafta hatırlamış. Ne yapılacak?" + KUR, [
    ("Kaymakam gidip tabelayı kendi eliyle assın.", orgut(6) + taraf(-7) + tut(dp=(15, 22), vali=(-10, 21), tes=(-8, 21)) + pp(-10), 5),
    ("Belediye borçları ertelensin, sebep yazılmasın.", borc(1) + orgut(3) + tut(dp=(6, 22)), 5),
    ("Kira, iki kişinin arasındadır.", gizli(D.bayrak("bina")) + orgut(-3) + tut(dp=(-12, 21), tes=(8, 22)), 6)], R("sokak20"))
O("t45.7835", "Ölülerin Defteri", "Seçmen defterleri ekmek karnesi kayıtlarından çıkarılıyor; savaş boyunca en iyi tutulan liste oydu. Bir nüfus memuru iki deftere birden baktı. Karnesi hâlâ yürüyen dört yüz kişi, öbür deftere göre hayatta değil.\\n\\nMemur bunları kırmızı kalemle işaretlemiş, sonra amirine sormuş. Amiri kalemi elinden almış. Ne denecek?" + KUR, [
    ("Defterler kapıya asılsın, herkes baksın.", taraf(-9) + tut(dp=(10, 22), vali=(-8, 20), tes=(-6, 21)) + kurum(1) + pp(-10), 5),
    ("Ölenler sessizce düşülsün.", taraf(-4), 6),
    ("Seçime yetişmez, böyle gitsin.", taraf(8) + tut(tes=(6, 22)), 5)], R("kadi"), {
    "n": "Defter kurgudur. Gerçek olan: 1946'da seçmen kütüklerindeki eksik ve yanlış adlar, itirazların ve tartışmaların konularından biriydi."})
O("t45.7836", "Komutanın Tebliği", "Sıkıyönetim Komutanlığı İstanbul'da açık hava toplantılarını izne bağladı. Kapalı salonda toplanmak serbest. Şehirdeki kapalı salonların çoğu Halkevi'nin.\\n\\nKomutan asayişten söz ediyor, sinemalar o saatte dolu. Demokratlar tebliği gazetede okuduktan sonra bir tek cümle yazdı: konuşacak yerimiz kalmadı. Komutan sana bağlı, tebliği sen de gazetede okudun.", [
    ("Tebliğ geri alınsın.", tut(dp=(20, 22), sert=(-15, 21)) + orgut(4) + taraf(-5) + subay(3) + rejim(0.03) + pp(-15), 4),
    ("Meydanlar sırayla verilsin.", tut(dp=(8, 22), tes=(-6, 21)), 6),
    ("Asayiş komutanın işidir.", tut(dp=(-18, 21), sert=(10, 22)) + orgut(-5) + taraf(4) + subay(-2), 6)], R("eminonucadde"), {
    "n": "Komutanlık kararı 4 Temmuz 1946'da duyuruldu. Halkevi salonları CHP'nin elindeydi; muhalefet, kiralık salon bulmanın polis ve jandarma baskısı yüzünden çok güç olduğunu yazdı."})
O("t45.7837", "Köyün Girişinde", "Köylere gidenlerden hangi parti adına geldiklerini gösteren kâğıt isteniyor. Emir, zehirli propagandayı önlemek için çıkmış. Uygulama daha basit: kâğıdı olmayan geri dönüyor, kâğıdı verecek yer iki gün sonrasına gün veriyor.\\n\\nDün bir çerçi de geri çevrilmiş. Sırtındaki sandıkta iğne, iplik ve ayna varmış; hangi partiden olduğunu soramamışlar, geri dönmesi daha kolay gelmiş.", [
    ("Emir kalksın. Köye giden köye gider.", taraf(-10) + orgut(5) + tut(dp=(18, 23), vali=(-10, 21)) + pp(-10), 5),
    ("Kâğıdı aynı gün verilsin.", taraf(-3) + tut(dp=(4, 23)), 6),
    ("Emir yerindedir.", taraf(9) + orgut(-5) + tut(dp=(-18, 23), vali=(8, 22), sert=(8, 22)) + pp(10), 5)], R("atarabasi"), {
    "n": "Çerçi kurgudur. Gerçek olan: İçişleri Bakanı Hilmi Uran'ın genelgesi ve Demokratların 11 Temmuz 1946 tarihli beyannamesi; beyannamede izin için 48 saat önceden başvuru istendiği yazıyordu."})
O("t45.7838", "Mareşalin Adı", "Afişin boyası kurumadan haber Ankara'ya ulaştı: Fevzi Çakmak Demokratların listesinde, bağımsız olarak. Yirmi yıl ordunun başında duran adam beş ilde birden aday.\\n\\nKahvede kimse programını sormuyor; adı yetiyor. Partinin sertleri bunu ihanet sayıyor, ılımlılar fırsat. Karşısına kim çıkarılacak?", [
    ("Kimse. Mareşale saygıyla selam gönder.", gizli(D.bayrak("maresal")) + tut(dp=(8, 22), sert=(-12, 21)) + orgut(4) + subay(-3) + pp(-5), 5),
    ("O illerin listesini en kuvvetli adlarla yenile.", tut(tes=(-8, 19), ilim=(8, 19)) + pp(-20) + pop("neutrality", 0.01), 5),
    ("Gazeteler 1944'ü hatırlatsın.", gizli(D.bayrak("maresal")) + tut(dp=(-12, 13), sert=(12, 22)) + subay(4) + taraf(3) + pp(10), 5)], R("p_cakmak"), {
    "n": "Çakmak Ankara, Erzurum, İstanbul, İzmir ve Kastamonu'dan aday gösterildi, İstanbul ile Kastamonu'dan seçildi. 1944'te yaş haddiyle emekliye sevk edilmişti."})
O("t45.7839", "Muhtarın Provası", "Bir köyde seçimin provası yapılmış. Muhtar sandık yerine turşu küpü koymuş, köylüyü sıraya dizmiş, her birine ne yapacağını göstermiş. Sonunda küpü açıp saymış: kırk sekiz kâğıt, kırk sekizi de boş.\\n\\nMuhtar memnun, sıra düzgünmüş. Nahiye müdürü raporuna “tatbikat muvaffakiyetle neticelenmiştir” yazmış. Yalnız, diye eklemiş, köylü asıl gün kâğıtta ne yazacağını sordu, cevap veremedim." + KUR, [
    ("Bu prova her köyde yapılsın, kâğıtlar boş kalsın.", taraf(-5) + kurum(1) + tut(hakim=(5, 22)) + pp(-10), 6),
    ("Cevabı nahiye müdürüne yaz: “Bilmiyoruz.”", taraf(-7) + tut(vali=(-5, 15), ilim=(6, 22)), 5),
    ("Küp yerine gerçek sandık yollansın.", taraf(1), 5)], R("kenarcocuk"))

GIR = {
    7830: (30, D.nb("tarafsiz")), 7831: (26, D.va("s_sert", 5)), 7832: (34, KANUN + es("say", 0) + D.vu("gun", 6)), 7833: (40, es("kur", 2)), 7834: (30, D.va("org", 70)),
    7835: (24, ""), 7836: (34, KAMPANYA), 7837: (34, KAMPANYA + D.nb("tarafsiz")), 7838: (30, KAMPANYA + es("girdi", 1)), 7839: (22, KAMPANYA)}
E_["sira_gel"] = D.sira(GIR, 6, (11, 17)) + ise(KAMPANYA + D.va("gun", 45), D.rast("sira", 6, 10))

# ================================================================ 6. Sandık günü ve sonrası
SANM = metin("sanm", (es("oy", 1), "Sınıfın köşesine bir battaniye gerildi. Yaşlı bir adam arkasına girdi, uzun süre çıkmadı. Merak edip seslendiler. “Düşünüyorum,” dedi."), ("", "Masanın önünde sıra var. Herkes adını söylüyor, kâğıdını uzatıyor, masadakiler kâğıda bakmamaya çalışıyor."))
O("t45.7820", "Okulun İkinci Sınıfı", f"Sandık ikinci sınıfta, tahtada hâlâ çarpım cetveli var. {SANM}\\n\\nAnkara'da telefonlar sabah yedide çalmaya başladı. Arayanların hepsi rakam söylüyor, hiçbiri rakam sormuyor. Santral memuru öğleye doğru yoruldu: “Hepsi aynı şeyi bekliyor efendim. Aferin.” Telefonlara kim bakacak?" + KUR, [
    ("Kimse. Santral bu gece seçim konuşmasın.", taraf(-8) + tut(vali=(-6, 16)) + olay("t45.7821", 1), 5),
    ("Her vali saat başı sayıyı okusun, kâtip yazsın.", taraf(-4) + pp(-10) + olay("t45.7821", 1), 5),
    ("Sen bak. “Nasıl gidiyor?” de.", taraf(8) + pp(10) + olay("t45.7821", 1), 7)], R("kadi"))
DEGISEN = D.vu("delik", 18) + es("girdi", 1)
GECEM = metin("gecem", (es("girdi", 2), "Sayım erken bitti. Tek listenin sayımı uzun sürmez."), (D.vu("delik", 50), "Gece yarısından sonra rakamlar değişmeye başladı. Akşam Demokratların önde olduğu üç vilayet sabaha karşı düzeldi. Telgrafta “düzeldi” yazıyor."), (D.vu("delik", 18), "Bir vilayetten iki ayrı tutanak geldi. İmzalar aynı, rakamlar başka. İkincisinin mürekkebi daha yeni."), ("", "Rakamlar geceye doğru ağır ağır geldi. Hiçbir vilayet erken bitirmedi, hiçbiri geç kalmadı. Tutanakların altında farklı el yazıları var."))
E_["duzelt"] = D.carp("delik", 0.35) + f"set_variable = {{ {V}h = 100 }}\nsubtract_from_variable = {{ {V}h = {V}delik }}\n" + D.carp("h", 0.01) + f"set_variable = {{ {V}ilan = {V}gercek }}\n" + D.carp("ilan", f"{V}h") + f"set_variable = {{ {V}sandalye = {V}ilan }}\n" + D.carp("sandalye", 4.65) + f"round_variable = {V}sandalye\nset_variable = {{ {V}chp = 458 }}\nsubtract_from_variable = {{ {V}chp = {V}sandalye }}\n"
O("t45.7821", "Sabaha Karşı", f"{GECEM}\\n\\nRadyo sonuçları sekizde okuyacak. O saate kadar elindeki kâğıtlar taslaktır, sekizden sonra tarih olur. Spiker su bardağını doldurdu, bekliyor. Okunacak kâğıdı kim hazırlasın?", [
    ("Gelen ne ise o okunsun.", olay("t45.7822", 1), 8),
    ("Rakamı değişen vilayetlerde ilk tutanak geçerli sayılsın.", ipucu("duzelt", "Gece değişen rakamların çoğu §Ggeri döner§!.") + gizli(D.bayrak("duzeltti") + f"{V}duzelt = yes\n") + tut(vali=(-25, 20), tes=(-20, 21), dp=(15, 22), hakim=(10, 22)) + kurum(2) + pp(-25) + olay("t45.7822", 1), 4, DEGISEN),
    ("İtirazlı yerler bekletilsin, üç gün sonra okunsun.", tut(dp=(-8, 24), hakim=(-5, 24)) + ist(-0.01) + olay("t45.7822", 3), 4, DEGISEN)], R("radyoevi"), {
    "n": "Gerçek olan: 1946'da İstanbul'un sonucu üç gün sonra açıklandı. Demokratlar şehrin 27 milletvekilliğinden 18'ini aldı. Akşam birinin, sabah ötekinin kazandığı iller yıllarca anlatıldı."})
dsl.OLAY[:] = [(i, m.replace("immediate = { hidden_effect = { t45_olay_geldi = yes } }", f"immediate = {{ hidden_effect = {{ t45_olay_geldi = yes {V}say_ = yes }} }}")) if i == "t45.7821" else (i, m) for i, m in dsl.OLAY]
DPK = es("girdi", 1) + D.vu("ilan", 50); BOY = es("girdi", 2); KIR = D.vu("delik", 35); TEMIZ = D.va("delik", 13); AZ = es("girdi", 1) + degil(D.vu("ilan", 50))
SONM = metin("sonm", (BOY, "Radyo sonucu okudu: Halk Partisi bütün sandalyeleri aldı. Spiker rakamdan sonra bir an durdu, sonra hava raporuna geçti."), (DPK, f"Radyo sonucu okudu: Demokrat Parti §Y[?{V}sandalye|0]§!, Halk Partisi §Y[?{V}chp|0]§!, bağımsızlar yedi. Spiker sayfayı çevirdi, arkasının boş olduğunu görünce bir daha okudu."),
    (KIR, f"Radyo sonucu okudu: Halk Partisi §Y[?{V}chp|0]§!, Demokrat Parti §Y[?{V}sandalye|0]§!, bağımsızlar yedi. Kahvede radyoyu kapattılar. Kimse rakamı tartışmadı, herkes geceyi anlatıyor."), ("", f"Radyo sonucu okudu: Halk Partisi §Y[?{V}chp|0]§!, Demokrat Parti §Y[?{V}sandalye|0]§!, bağımsızlar yedi. Kazanan sevindi, kaybeden köylerin sayısını istedi, verdiler."))
SONP = metin("sonp", (BOY, "Kazanan parti kimi yendiğini bilmiyor."), (DPK, "Yirmi üç yıldır kurulan her cümlede “hükümet” ile “parti” aynı kişiydi. Bu sabah iki ayrı kişi oldular."), (KIR, "Meclis'te karşı sıra artık dolu. Dışarıda ise başka bir sayı dolaşıyor, ve o sayıyı kimse ispat edemiyor."), ("", "Meclis'te karşı sıra artık dolu. Kaybedenler oraya kızgın geldi, ama geldiler."))
HIL = fikir_ekle("t45_hileli_sandik"); SER = bayrak("t45_serbest_secim")
O("t45.7822", "Sekiz Ajansı", f"{SONM}\\n\\n{SONP}", [
    ("Anahtarları teslim et.", SER + iktidar("democratic", "bayar_l", True) + bayrak("t45_bayar_secildi") + fikir_sil("t45_milli_sef") + rejim(0.25) + bati(12) + subay(-10) + kurum(5) + tut(dp=(30, 24)), 10, DPK),
    ("Hakkıyla kazanıldı. Karşı sıraya hoş geldiniz.", SER + rejim(0.2) + bati(9) + subay(-10) + kurum(3) + ist(0.03) + olay("t45.7824", 6), 10, AZ + TEMIZ),
    ("Sonuç budur. Şikâyeti olan başvursun.", rejim(0.06) + bati(2) + pp(15) + olay("t45.7823", 2), 10, AZ + degil(TEMIZ) + degil(KIR)),
    ("Sonuç budur. Meclis açılsın.", HIL + rejim(-0.1) + bati(-5) + subay(12) + pp(30) + ise(BOY, bati(-4) + olay("t45.7824", 6), olay("t45.7823", 2)), 10, degil(veya(DPK, AZ + degil(KIR))))], R("radyoevi"), {
    "n": "Gerçek olan: 21 Temmuz 1946'da CHP 397, DP 61, bağımsızlar 7 milletvekilliği aldı. Oyların kaç olduğuna dair resmî bir döküm yayımlanmadı."})
O("t45.7823", "Bir Çuval Kâğıt", metin("cuval", (es("sakla", 1), "Kanuna göre pusulalar bir yıl saklanacak. Sayımın ertesi günü üç vilayet aynı soruyu sordu: çuvallar nerede saklanacak, anahtarı kimde duracak? Bir dördüncüsü, çuvalların rutubet aldığını bildirdi. Mevsim temmuz kadar kuru."), ("", "Kanunun yirmi yedinci maddesi açık: sayılan pusula yakılır. Bir vilayetin avlusunda üç çuval duruyor. Kurul başkanı kibriti çakmadan önce Ankara'ya sormuş. Sorması gerekmiyordu, sordu.")) + "\\n\\nO çuvallarda bu seçimin cevabı var. Açılırsa sonuç değişebilir, hiçbir şey de değişmeyebilir. Açılmazsa iki taraf da istediğini söyler, ömrünün sonuna kadar. Çuvallar ne olacak?" + KUR, [
    ("Açılsın, iki parti birlikte saysın.", guven(8) + tut(dp=(20, 22), hakim=(12, 22), tes=(-15, 21), sert=(-20, 21), vali=(-15, 20)) + pp(-25) + olay("t45.7825", 20), 4),
    ("Mahkemenin mahzenine konsun, dursun.", gizli(D.bayrak("mahzen")) + tut(dp=(6, 9), hakim=(4, 9)) + olay("t45.7824", 5), 5),
    ("Yakılsın.", tut(dp=(-15, 10), sert=(10, 10), vali=(10, 10)) + olay("t45.7824", 5), 9)], R("yukgari"), {
    "n": "Gerçek olan: 1946'da sayılan pusulalar yakıldı. Kimin ne kadar oy aldığını bu yüzden kimse bilmiyor; “seçim çalındı” diyen de “yine kazanırlardı” diyen de elinde kâğıt olmadan konuşuyor."})
SAYM = metin("saym", (D.vu("gercek", 50), f"Çuvallar açıldı, sayım on sekiz gün sürdü. Son rakam bir okul defterine yazıldı: Demokratlar §Y[?{V}gsandalye|0]§!. Çoğunluk onlarındı. Masadakiler defteri kapattı, kimse yerinden kalkmadı."),
    (D.vu("delik", 35), f"Çuvallar açıldı, sayım on sekiz gün sürdü. Son rakam bir okul defterine yazıldı: Demokratlar §Y[?{V}gsandalye|0]§!. İlan edilen bunun çok altındaydı. Halk Partisi ise bu sayıyla da kazanıyordu. Sabaha karşı rakam düzeltenler, kazanılmış bir seçimi kirletmiş."),
    ("", f"Çuvallar açıldı, sayım on sekiz gün sürdü. Son rakam bir okul defterine yazıldı: Demokratlar §Y[?{V}gsandalye|0]§!. Birkaç il el değiştirdi, çoğunluk yerinde kaldı."))
O("t45.7825", "Okul Defterindeki Rakam", f"{SAYM}\\n\\nDefter tek nüsha. İçindeki rakamı bu odadaki sekiz kişi biliyor. Yarın sabah on dokuz milyon kişi de bilebilir. Ne yapacaksın?", [
    ("Defteri Meclis'e götür, hükümeti bırak.", SER + fikir_sil("t45_hileli_sandik") + iktidar("democratic", "bayar_l", True) + bayrak("t45_bayar_secildi") + fikir_sil("t45_milli_sef") + rejim(0.3) + bati(14) + kurum(8) + subay(6), 5, D.vu("gercek", 50)),
    ("Sandalyeleri deftere göre yeniden dağıt.", SER + fikir_sil("t45_hileli_sandik") + gizli(f"set_variable = {{ {V}sandalye = {V}gsandalye }}\nset_variable = {{ {V}chp = 458 }}\nsubtract_from_variable = {{ {V}chp = {V}sandalye }}\n" + D.bayrak("duzeldi")) + rejim(0.2) + bati(8) + kurum(6) + subay(-5) + tut(dp=(25, 24), tes=(-20, 24), sert=(-20, 24)) + pp(-25) + olay("t45.7824", 8), 6, D.va("gercek", 50)),
    ("Defter kasaya konsun.", gizli(D.bayrak("kasada")) + guven(-20) + kurum(-3) + subay(5) + tut(dp=(-30, 2), hakim=(-20, 21)) + olay("t45.7824", 8), 3)], R("sayistay"), {
    "n": "Böyle bir sayım hiç yapılmadı. Metin Toker'in hesabı şuydu: Demokratlar 351 adayla giriyordu, CHP'nin iktidarda kalması için 119 sandalye daha yetiyordu; idare ile teşkilat bu seçimi boş yere kirletti. Bu da bir hesaptır, sayım değil."})
MEYM = metin("meym", (BOY, "Demokratlar sandığa girmedi, meydana girdi."), (es("girdi", 1) + KIR + D.nb("duzeldi"), "Demokratlar Meclis'e girmeden önce meydana çıktı. İzmir'de otuz bin kişi, dediler; iki gün sonra Bursa'dan başka bir sayı geldi."), ("", "Demokratlar seçmenine teşekkür için meydana çıktı. Konuşmalar kızgın, ama konu değişti: artık geceyi değil, pahalılığı anlatıyorlar."))
O("t45.7824", "Meydan", f"{MEYM}\\n\\nSıkıyönetim komutanı, seçim hakkında yazı yazılmasını yasaklamak için onayını istiyor. İki gazetenin adını da eklemiş. Aynı haberi basan üçüncü bir gazete daha var; hükümete yakın olduğu için listeye girmemiş. Kâğıdı imzalayacak mısın?", [
    ("İmzalama. Yazan yazsın.", rejim(0.05) + bati(3) + subay(3) + tut(dp=(12, 22), sert=(-10, 21)) + olay("t45.7826", 14), 5),
    ("Listeye üçüncü gazeteyi de yaz, öyle getirsinler.", tut(sert=(-8, 21), ilim=(8, 22)) + pp(-10) + olay("t45.7826", 14), 5),
    ("İmzala.", rejim(-0.06) + bati(-3) + subay(-3) + tut(dp=(-15, 21), sert=(12, 22)) + pp(20) + gizli(D.bayrak("sustu")) + olay("t45.7826", 14), 7)], R("kayserimeydan"), {
    "n": "Gerçek olan: seçimden sonra İzmir, Bursa, Adana ve Ankara'da mitingler yapıldı. 25 Temmuz 1946'da seçim hakkında yazmak yasaklandı; Bayar'ın sözlerini basan Yeni Sabah ile Gerçek kapatıldı, aynı sözleri basan Tanin'e dokunulmadı."})
O("t45.7826", "Kendi Davasının Hâkimi", "Meclis açıldı. İlk iş mazbatalar: kim gerçekten seçildi, kim seçilmedi? İtirazlara bakacak komisyon kurayla kurulacak. Torbadaki adların onda dokuzu aynı partiden; kura bunu değiştirmiyor.\\n\\n" + metin("itm", (BOY, "İtiraz eden yok. Sandığa girmeyenin mazbatası da olmaz."), (es("girdi", 1) + KIR + D.nb("duzeldi"), "Demokratlar otuz altı ilin sonucuna itiraz etti. Dosyalar iki masayı doldurdu."), ("", "Demokratlar dört ilin sonucuna itiraz etti. Dosyalar tek çantayla geldi.")) + " Seçimi kazanan çoğunluk, seçimin dürüst olup olmadığına kendisi karar verecek. Nasıl karar versin?", [
    ("Komisyon baksın, Meclis oylasın. (Tarihî)", pp(15) + tut(dp=(-10, 21), tes=(8, 22)) + olay("t45.7869", 30), 10),
    ("Komisyonun yarısı muhalefetten olsun.", gizli(kur_("itiraz", 1)) + rejim(0.05) + tut(dp=(14, 22), ilim=(8, 22), tes=(-10, 21)) + pp(-15) + olay("t45.7869", 30), 5),
    ("İtirazlara bundan böyle mahkeme baksın.", gizli(kur_("itiraz", 2)) + rejim(0.08) + kurum(4) + bati(3) + tut(hakim=(15, 22), dp=(18, 22), sert=(-15, 21), tes=(-12, 21)) + pp(-25) + olay("t45.7869", 30), 4)], R("eskimeclis"), {
    "n": "Ağustos 1946'da 36 ilin tamamına, başka illerde de tek tek mazbatalara itiraz edildi; otuz kişilik komisyon on iki gün çalıştı, hiçbirini geçerli görmedi. Aralıkta futbolcu Zeki Rıza Sporel'in mazbatası reddedildi. Seçim itirazlarını kesin karara bağlayan Yüksek Seçim Kurulu 1950 kanunuyla kuruldu."})

# ================================================================ 7. Söz bozulursa; son yazı
SOZ_AD = D.secim("SonSoz", [(es("son", i), f"{V}soz_{i}") for i in SOZ]).replace("[", "[Root."); KIME = D.secim("SonKim", [(es("son", i), loc(V + "ki_" + x[0], AK[x[0]][0])) for i, x in SOZ.items()]).replace("[", "[Root.")
O("t45.7809", "Boş Kalan Sütun", f"Söz defterinin son sütununa kimse bir şey yazmadı.\\n\\nSöz: {SOZ_AD}. Muhatap: {KIME}.\\n\\nKarşı taraf bunu senden önce öğrendi. Sesini yükseltmedi, yalnız bir daha “söz verdiniz” demeyecek. Ne söyleyeceksin?", [
    ("Olmadı, de.", guven(6) + pp(-15), 5), ("Şartları anlat.", "", 6), ("Sus.", guven(-5) + pp(10), 3)], GOST)
S1 = metin("s1", (D.va("org", 65), "Muhalefet kuruldu, ama yurdun yarısında tabelası yok."), ("", "Muhalefet kuruldu ve yurdun çoğuna yayıldı."))
S2 = metin("s2", (BOY, "Sandığa girmedi."), ("", f"Sandığa girdi, Meclis'te §Y[?{V}sandalye|0]§! sandalyesi var."))
S3 = metin("s3", (es("nisp", 1), "Mebuslar oya göre bölüşüldü; azınlıkta kalanın oyu da bir yere gitti."), ("", "Önde gelen liste ilin hepsini aldı; geride kalanların oyu geride kaldı."))
S4 = metin("s4", (D.b("kasada"), "Doğru rakam bir okul defterinde, defter kasada. Anahtarı taşıyan bunu unutamıyor."), (D.b("duzeldi"), "Rakamlar yeniden sayıldı ve düzeltildi. Bunu yapan hükümet azdır."), (D.b("duzeltti"), "Gece değişen rakamlar sabaha karşı geri döndü. Değiştirenlerin adı bir listede duruyor."), (TEMIZ, "Sandığa gölge düşmedi; bunu kaybedenler de söylüyor."), (es("sakla", 0) + D.nb("mahzen"), "Sandıktan gerçekte ne çıktığı bilinmiyor, bilinmeyecek de. Kâğıtlar yandı."), ("", "Kâğıtlar bir mahzende duruyor. Kimse açmadı, kimse atmadı."))
S6 = metin("s6", (D.b("sustu"), "Gazeteler hiçbirini yazmadı. Kahvede hepsi biliniyor."))
S5 = metin("s5", (es("itiraz", 2), "İtirazlara artık mahkeme bakıyor."), (es("itiraz", 1), "İtirazlara iki partinin adamları birlikte baktı; kimse memnun kalmadı, herkes imzaladı."), ("", "İtirazlara itiraz edilenler baktı."))
NEDEN = metin("neden", (KIR + D.nb("tarafsiz") + D.nb("kazan"), "\\n\\nGeriye bakınca: valilere hiçbir zaman “karışın” denmedi. “Karışmayın” da denmedi. Yazılmayan genelgeyi herkes okudu."), (KIR + D.b("kazan"), "\\n\\nGeriye bakınca: “Bu seçim kazanılacak” cümlesi telefonda söylenmişti. Kimde kaldığı bilinmiyordu. Herkeste kalmış."), (KIR + D.b("kirp_say"), "\\n\\nGeriye bakınca: açık sayım gruptan geçseydi o gece kapı da açık olacaktı."),
    (KIR, "\\n\\nGeriye bakınca: emir yazıldı, sandığın başındaki masa değişmedi. Kâğıttaki emir masadaki adamdan zayıf çıktı."), (es("girdi", 1) + D.va("delik", 35) + D.b("teftis"), "\\n\\nGeriye bakınca: işi kanun kadar, gidip bakan birkaç kişi gördü."))
E_["bitir"] = D.say_soz(2) + D.say_soz(3)
O("t45.7869", "Beş Ayrı İş", f"Seçim bitti denince beş ayrı işten söz ediliyor.\\n\\n{S1} {S2} {S3} {S4} {S5} {S6}{NEDEN}", [
    ("Bir sonraki sandığa kadar.", gizli(f"{V}bitir = yes\n" + kur_("asama", 5)), 10),
    ("Kanun yeniden yazılsın, bu kez kimse acele etmeden.", gizli(kur_("asama", 5)) + kurum(2) + rejim(0.03) + pp(-20), 5, "OR = {\n\t" + es("say", 0).strip() + "\n\t" + va(V + "kur", 2).strip() + "\n}\n")], R("ulusmeclis"), {
    "n": "Temmuz 1948'de oy gizlendi ve sayım açıldı, Şubat 1950'de sandığa hâkim geldi. 14 Mayıs 1950'de iktidar sandıkta değişti."})
dsl.OLAY[:] = [(i, m.replace("immediate = { hidden_effect = { t45_olay_geldi = yes } }", f"immediate = {{ hidden_effect = {{ t45_olay_geldi = yes {V}bitir = yes }} }}")) if i == "t45.7869" else (i, m) for i, m in dsl.OLAY]

# ---------------------------------------------------------------- Pencerenin düğmeleri (secim_pencere.py) ve benzetim aynı koşulları okur
HAK, SHAK = D.va("hamle", 4), D.va("shamle", 4)
DUGME = {a: (ad, KANUN if f == 1 else KAMPANYA, (HAK if f == 1 else SHAK) + D.nb("y_" + a), yap(a) + olay(f"t45.{no}"), ip) for a, (ad, f, no, ip) in {
    "sayim": ("Oy ve sayım", 1, 7810, "Oy nerede verilecek, nerede sayılacak?"), "kurul": ("Sandık kurulu", 1, 7811, "Sandığın başında kim oturacak?"),
    "temsil": ("Temsil ve pusula", 1, 7812, "Sandalyeler nasıl bölüşülecek, kâğıtlar ne olacak?"), "dp": ("Demokratlarla konuş", 1, 7814, "Seçime girip girmeyecekleri biraz da buna bağlı."),
    "grup": ("Parti grubunu topla", 1, 7813, "Grubun beğenmediği madde kürsüye çıkmadan çizilir."),
    "genelge": ("Valilere yaz", 3, 7815, "Yazmazsan ne istediğini tahmin ederler."), "radyo": ("Radyo ve salonlar", 3, 7816, "Muhalefetin sesi nereden duyulacak?"),
    "liste": ("Aday listesi", 3, 7817, "Dört yüz altmış beş adı kim yazacak?"), "mufettis": ("Taşraya bak", 3, 7818, "Raporların doğru olup olmadığını öğren.")}.items()}
yaz("common/scripted_triggers/t45_secim.txt", "".join(f"{V}dg_{a} = {{\n{gir(g + k)}\n}}\n" for a, (_, g, k, _, _) in DUGME.items()))
for a, (_, _, _, e, _) in DUGME.items(): E_["bas_" + a] = e
yaz("common/scripted_effects/t45_secim.txt", "".join(f"{V}{a} = {{\n{gir(e)}\n}}\n" for a, e in E_.items()))
yaz("common/on_actions/t45_secim.txt", f"on_actions = {{\n\ton_daily_TUR = {{\n\t\teffect = {{\n\t\t\tif = {{\n\t\t\t\tlimit = {{\n\t\t\t\t\thas_start_date > 1945.6.1\n\t\t\t\t\thas_global_flag = t45_active\n\t\t\t\t\thas_global_flag = t45_ilk_gun_tamam\n\t\t\t\t}}\n\t\t\t\t{V}gunluk = yes\n\t\t\t}}\n\t\t}}\n\t}}\n}}\n")
