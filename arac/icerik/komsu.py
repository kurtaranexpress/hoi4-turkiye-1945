"""Komşuların bakışı: altı komşu Ankara'nın ne yaptığına bakar, ona göre yaklaşır ya da uzaklaşır; dünya da büyük adımlara cevap verir.
Her komşunun bakışı (0-100) görünür sebeplerin toplamına doğru her ay beşte bir yol alır. Eşikler ve adımlar olay doğurur, takvim doğurmaz.
Kimlikler 2300-2339. Sahneler ve konuşan küçük kişiler kurgudur."""
from dsl import *
from icerik.temel import _b, _nb
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC, PROT
from icerik.surec import S_M, miras
from icerik.dert import vu, va, metin, B, OL, dogu, azinlik
R = lambda a: "GFX_t45_olay_" + a
K_ = "\\n\\n§g(Sahne kurgudur.)§!"
def od(x): return f"has_completed_focus = T45_{x}\n"
def ulke(t, k): return f"{t} = {{ {k} }}\n"
KOM = {  # etiket: (ülke, ad, tamlayan, başlangıç, sebepler)
 "gre": ("GRE", "Yunanistan", "Yunanistan'ın", 50, [
   (_b("t45_kibris_gerginligi"), -18, "Kıbrıs"), (od("on_iki_ada"), -16, "On İki Ada'ya konan göz"), (od("turk_birligi_daveti"), -20, "Gümülcine'ye yayın"), (_b("t45_balkan_pakti"), 18, "Balkan antlaşması"),
   (_b("t45_natoda"), 8, "Aynı ittifak"), (_b(B("azinlik")), 12, "Beyoğlu'nda açık kepenkler"), (od("bogaz_ussu"), -14, "Boğaz'daki yabancı üs")]),
 "bul": ("BUL", "Bulgaristan", "Bulgaristan'ın", 34, [
   ("has_government = communism\n", 28, "Aynı aileden hükûmet"), (_b("t45_natoda"), -10, "Ankara'nın ittifakı"), (od("turk_birligi_daveti"), -16, "Kırcaali'ye yayın"), (_b(B("moskova")), 16, "Moskova'yla düzelen hava"), (od("bahar_ticareti"), 8, "Karadeniz ticareti")]),
 "syr": ("SYR", "Suriye", "Suriye'nin", 42, [
   (_b("t45_hatay_gerginligi"), -14, "Hatay"), (_b("t45_suriye_ticareti"), 20, "Halep kamyonları"), (od("misaki_milli"), -18, "Çekmeceden çıkan harita"), (od("arap_baskentleri"), 14, "Buyurmadan yapılan ziyaret"), (_b("t45_zaim_dost"), 10, "Zaim'le dostluk"), (_b("t45_natoda"), -5, "Ankara'nın ittifakı")]),
 "irq": ("IRQ", "Irak", "Irak'ın", 50, [
   (_b("t45_irak_antlasmasi"), 16, "1946 antlaşması"), (od("musul_dosyasi"), -38, "Musul Dosyası"), (od("misaki_milli"), -12, "Çekmeceden çıkan harita"), (od("turk_birligi_daveti"), -16, "Kerkük'e yayın"), (od("sadabat_ruhu"), 8, "Sadabat"), (od("arap_baskentleri"), 8, "Buyurmadan yapılan ziyaret")]),
 "per": ("PER", "İran", "İran'ın", 50, [
   (_b("t45_iran_destek"), 14, "Azerbaycan bunalımında verilen destek"), (_b("t45_musaddik_dost"), 10, "Musaddık'a uzanan el"), (od("sadabat_ruhu"), 12, "Sadabat"), (od("turk_birligi_daveti"), -24, "Tebriz'e yayın"), (od("tebriz_musul"), -30, "Tebriz hesabı"), (_b("t45_hat_duyuldu") + "has_global_flag = t45_iran_bunalimi\n", -20, "Tebriz'le gizli hat"), (_b("t45_tebriz_yasiyor") + "country_exists = AZR\n", -26, "Tebriz'i ayakta tutan el"), (_b("t45_hat_kapandi"), 6, "Kapatılan Tebriz hattı")]),
 "yug": ("YUG", "Yugoslavya", "Yugoslavya'nın", 36, [
   (od("belgrada_mektup"), 16, "Belgrad'a yazılan mektup"), (_b("t45_balkan_pakti"), 20, "Balkan antlaşması"), (od("istanbul_konferansi"), 12, "Blokların dışındaki masa"), (od("turk_birligi_daveti"), -12, "Komşulara yayın"), (od("bogaz_ussu"), -14, "Boğaz'daki Sovyet üssü")]),
}
GENEL = [(vu("t45_itibar", 60), 6, "İtibarlı bir başkent"), (_b("t45_cunta"), -6, "Ankara'da üniforma")]
BK = lambda k: f"t45_bk_{k}"
def bk(k, n):
    """Oyuncunun seçtiği adımın bıraktığı iz: hem bugünkü bakışı hem kalıcı payı oynatır."""
    ad = KOM[k][2]; r = "G" if n > 0 else "R"
    t = loc(f"t45_bk_{k}_{'p' if n > 0 else 'm'}{abs(n)}_tt", f"{ad} Bakışı: §{r}{n:+d}§!")
    return f"custom_effect_tooltip = {t}\nhidden_effect = {{\n\tadd_to_variable = {{ var = {BK(k)} value = {n} }}\n\tclamp_variable = {{ var = {BK(k)} min = 0 max = 100 }}\n\tadd_to_variable = {{ var = t45_bp_{k} value = {n} }}\n\tclamp_variable = {{ var = t45_bp_{k} min = -30 max = 30 }}\n}}\n"
def eger(k, e): return f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n{gir(e)}\n}}\n"
def art(v, n): return f"add_to_variable = {{ var = {v} value = {n} }}\n"
S_M.append("set_variable = { t45_bk_dost = 0 }\nset_variable = { t45_bk_kusku = 0 }")
for k, (t, ad, _, bas, seb) in KOM.items():
    h = f"t45_bh_{k}"
    S_M.append(eger(f"country_exists = {t}\n", f"set_variable = {{ {h} = {bas} }}\n" + art(h, f"t45_bp_{k}") + "".join(eger(c, art(h, n)) for c, n, _ in seb + GENEL)
        + f"subtract_from_variable = {{ var = {h} value = {BK(k)} }}\nmultiply_variable = {{ var = {h} value = 0.2 }}\n" + art(BK(k), h) + f"clamp_variable = {{ var = {BK(k)} min = 0 max = 100 }}\nmultiply_variable = {{ var = t45_bp_{k} value = 0.985 }}\n"
        + eger(vu(BK(k), 65), art("t45_bk_dost", 1)) + eger(va(BK(k), 25), art("t45_bk_kusku", 1))).strip())
# Üç dost rahatlatır, üç küskün sıkıştırır
S_M.append(eger(vu("t45_bk_dost", 3), "add_political_power = 6\n" + art("t45_itibar", 0.2)).strip()); S_M.append(eger(vu("t45_bk_kusku", 3), "add_political_power = -6\n" + art("t45_hard", 0.4)).strip())

def durum(k):
    t, ad, _, _, seb = KOM[k]; v = BK(k)
    hal = metin(f"Bk{k}", (vu(v, 65), "§Gsıcak§!"), (vu(v, 45), "ölçülü"), (vu(v, 26), "§Ysoğuk§!"), ("", "§Rküskün§!"))
    say = metin(f"Bv{k}", (f"country_exists = {t}\n", f"\\n\\n§Y{ad}:§! [?TUR.{v}|0], "))
    return say + metin(f"Bx{k}", (f"country_exists = {t}\n", hal)) + "".join(metin(f"Bs{k}{i}", (f"country_exists = {t}\n" + c, f"\\n  §{'G' if n > 0 else 'R'}{'+' if n > 0 else '-'}{abs(n)}§! {m}")) for i, (c, n, m) in enumerate(seb))
PANO = "\\n\\nAşağıdaki sayılar komşunun sana bakışıdır. 65'in üstü kapı açar, 25'in altı kapı kapar. Üç dost başkent her ay siyasi güç ve itibar getirir, üç küskün başkent geçimi sıkıştırır." + "".join(durum(k) for k in KOM)
# Komşular kararlarının bıraktığı iz (icerik/kararlar.py okur)
KARAR_IZ = {"yunan_silah": ("gre", 5), "yunan_bugday": ("gre", 7), "batitrakya": ("gre", -3), "sam_hatay": ("syr", 6), "bagdat": ("irq", 5), "abadan": ("per", 6), "musaddik_ziyaret": ("per", 8), "balkan_kurmay": ("yug", 5), "tahran": ("per", 5), "tebriz_radyo": ("per", -6), "sofya": ("bul", -4), "kibris_yatistir": ("gre", 6), "ege_kapisi": ("gre", -2)}

def bir(kosul_, no, gun=6, ras=10, ara=True):
    f = f"t45_bo_{no}"
    S_M.append(eger(kosul_ + _nb(f) + (_nb("t45_bk_ara") if ara else ""), bayrak(f) + ("set_country_flag = { flag = t45_bk_ara days = 75 value = 1 }\n" if ara else "") + f"country_event = {{ id = t45.{no} days = {gun} random_days = {ras} }}\n").strip())
# Gerçek takvimin izin vermediği aralıklar (arastirma/22)
KAPI = {2300: "date > 1949.11.1\n", 2302: "OR = {\n\tdate < 1950.8.1\n\tdate > 1953.1.1\n}\n", 2304: "date < 1956.1.1\n", 2305: "date < 1958.2.1\n"}
def sicak(k, no, *a): O(f"t45.{no}", *a); bir(f"country_exists = {KOM[k][0]}\nNOT = {{ has_war_with = {KOM[k][0]} }}\n" + vu(BK(k), 66) + KAPI.get(no, ""), no)
def soguk(k, no, *a): O(f"t45.{no}", *a); bir(f"country_exists = {KOM[k][0]}\nNOT = {{ has_war_with = {KOM[k][0]} }}\n" + va(BK(k), 24) + KAPI.get(no, ""), no)
def adim(kosul_, no, *a): O(f"t45.{no}", *a); bir(kosul_, no, 18, 20, False)

# ================================================================ Yakınlaşan ve uzaklaşan komşular
sicak("gre", 2300, "Meriç'te Ortak Set", "Meriç taştı, iki kıyının da mısırı suyun altında. Karaağaç'tan bir mühendis ile Dimetoka'dan bir mühendis aynı sandala bindi, ikisi de Almanca bildiği için anlaştılar. Set tek taraftan yapılırsa su öteki tarafa gidecek. Kâğıda tek çizgi çizdiler, çizgi hududu iki kez geçti." + K_, [
    ("Ortak set, ortak nöbet.", bk("gre", 6) + borc(3) + gecim(-3) + itibar(2), 5), ("Yapalım, ama imza Ankara'da atılsın.", bk("gre", 2) + borc(2) + gecim(-1) + pp(30), 6), ("Kendi kıyımızı yükseltelim.", bk("gre", -14) + borc(1) + gecim(-2), 3)], R("ballik"), {
    "n": "Nehir hududu iki ülkeyi ayırır, taştığı gün birleştirir. Komşulukların çoğu yüksek siyasetten değil, böyle çamurlu kâğıtlardan doğar."})
soguk("gre", 2301, "Denize Açılmayan Kayıklar", "Ayvalıklı balıkçılar üç gündür denize çıkmıyor. Karşı sahilde yeni bir devriye botu var, geçen hafta bir kayığın ağını aldı. Ağın içinde iki sahilin balığı vardı, zabıtta yalnız ağ yazıyor. Atina'daki elçimiz randevu istedi, sıra numarası verdiler." + K_, [
    ("Balıkçılar için sessiz bir saat anlaşması.", bk("gre", 9) + pp(-60) + sd(-0.02), 5), ("Sahile biz de bot koyalım.", bk("gre", -6) + borc(2) + sd(0.03) + bati(-3), 5), ("Meseleyi Londra'ya ve Washington'a götür.", bati(-2) + bk("gre", 3) + itibar(-1), 4)], R("ballik"), {
    "n": "Ege'de iki ülkenin arası bozulunca ilk öğrenen Hariciye değil, balıkçıdır. Düzelince de son öğrenen odur."})
sicak("bul", 2302, "Hudut Kapısında Kiraz", "Edirne'deki hudut kapısı yılda birkaç kez açılırdı. Bu yaz her salı açık. Bulgar tarafından kiraz ve gül yağı, bizden incir ve basma geçiyor. Gümrükçüler birbirinin diline yabancı değil, ikisinin de büyükannesi Filibeliymiş. Sofya bir liste daha yolladı: okullar hakkında." + K_, [
    ("Listeyi konuş: kitap, öğretmen, ziyaret izni.", bk("bul", 5) + sov(-3) + ist(0.02), 5), ("Ticaret güzel, orada kalsın.", borc(-4) + gecim(-2), 6), ("Kapı her gün açılsın.", bk("bul", 6) + borc(-3) + bati(-4), 4)], GOST, {
    "n": "İki blok arasındaki hudut haritada kalın bir çizgidir. Yakından bakınca üstünde salı pazarı kurulabilir."})
soguk("bul", 2303, "Suyun Ayarı", "Meriç ağustosta bir karış aktı. Yukarıda, hududun ötesinde bentler suyu tutuyormuş. Edirneli çeltikçi tarlada çatlağa ayağını soktu, bileğine kadar girdi. Sofya'dan gelen cevap bir cümle: “Bizde de kurak.” Aynı hafta orada yağmur yağdığını köylü kendi penceresinden gördü." + K_, [
    ("Su için ortak bir kayıt defteri teklif et.", bk("bul", 8) + pp(-50) + sov(-1), 5), ("Çeltikçiye kuyu ve tulumba.", borc(4) + gecim(-1), 5), ("Notayı sert yaz.", bk("bul", -5) + sov(3) + gecim(3) + sd(0.02), 4)], R("bentdere"), {
    "n": "Aşağıda oturan ülke için yukarıdakinin hava raporu bir dış siyaset belgesidir."})
sicak("syr", 2304, "Bayramda Kalkan Tel", "Bayramın ikinci günü Nusaybin'de tel örgünün iki yanında on bin kişi birikti. Kaymakam ile karşı tarafın müdürü aynı anda başını salladı, kapı akşama kadar açıldı. Bir kadın kız kardeşini yirmi yıl sonra sesinden tanıdı, yüzünden değil. Akşam sayım yapıldı: iki taraf da aynı sayıda insanla kapandı, aynı insanlarla değil." + K_, [
    ("Her bayram açılsın, listesiz.", bk("syr", 7) + dogu(-4) + ist(0.02), 6), ("Açılsın, ama deftere yazarak.", bk("syr", 3) + dogu(-2) + kurum(1), 6), ("Bir daha olmasın.", bk("syr", -10) + dogu(4) + subay(-2), 3)], R("sam"), {
    "n": "Bu hudut 1921'de büyük ölçüde demiryolu boyunca çizildi. Ray düzdü, aileler değildi."})
soguk("syr", 2305, "Halep'te Boş Vagon", "Halep'e giden yük treni boş döndü. Gümrük Türk malını geri çevirmiş, gerekçe yazmamış. Gaziantepli tüccar bakır tepsilerini Islahiye istasyonunda sayıyor, hepsi yerinde, zarar da yerinde. Şam gazetesinde bir harita var; bizim haritadan farkı tek vilayet." + K_, [
    ("Haritayı geç, tepsiyi konuş.", bk("syr", 9) + pp(-50) + gecim(-1), 5), ("Malı Bağdat'a çevir.", bk("irq", 3) + borc(1) + gecim(1), 5), ("Biz de onların pamuğunu durduralım.", bk("syr", -5) + gecim(4) + sd(0.02), 4)], R("ankgar"), {
    "n": "Komşu iki ülkenin okul kitaplarında aynı vilayet iki ayrı renkteyse, gümrük memuru hangi kitabı okuduğunu belli eder."})
sicak("irq", 2306, "Zaho'dan Gelen Hat", "Irak ham petrol borusundan bize bir kol uzatmayı teklif ediyor. Mühendisleri haritayı masaya serdi, hat Zaho'dan geçip Cizre'ye giriyor. Bizim mühendis bir şey fark etti: köylerin adları iki haritada farklı, kuyular aynı. Bağdat'ın şartı kısa: Dicle'nin suyu yazın kesilmeyecek." + K_, [
    ("Suya söz ver, hattı al.", bk("irq", 6) + borc(5) + gecim(-4) + bina(350, "infrastructure"), 6), ("Petrol başka kâğıt, su başka.", bk("irq", -3) + borc(2) + gecim(-1), 4), ("Önce ortak ölçüm: su da, petrol de.", bk("irq", 4) + kurum(2) + itibar(2), 5)], R("bagdat"), {
    "n": "Türkiye ile Irak'ın 1946 antlaşmasında Dicle ve Fırat'ın ölçülmesi ayrı bir protokoldü. Kerkük petrolü gerçekte Türkiye'den ilk kez 1977'de geçti. Petrol yukarı, su aşağı akar; iki ülke birbirinin musluğunda oturur."})
soguk("irq", 2307, "Bağdat'ta Kapanan Pencere", "Bağdat elçiliğimizin karşısındaki kahvehane pencerelerini sokağa kapattı. Elçi bunu önemsiz sandı, telgrafçı açıkladı: kahve eskiden mektupları bedava taşıyan şoförlerin uğrağıydı. Kerkük'te bir okulda Türkçe dersi kaldırılmış. Irak Dışişleri, notamızı “tetkik ediyor.”" + K_, [
    ("Musul'da gözümüz yok. Bunu açıkça yaz.", bk("irq", 12) + pp(-70) + sd(-0.03) + pop("fascism", 0.01), 5), ("Kerkük'teki okul için ısrar et.", bk("irq", -3) + ist(0.01) + pop("fascism", -0.01), 5), ("Londra aracı olsun.", bk("irq", 5) + bati(1) + itibar(-3), 4)], R("bagdatkale"), {
    "n": "Büyükelçiler değişen havayı notadan öğrenir. Telgrafçılar karşı kahveden."})
sicak("per", 2308, "Tahran Treninin İlk Metresi", "Van'dan Tebriz'e ray döşeme fikri yeniden masada. Tahran kendi tarafındaki etüdü bitirmiş, bize bir kutu yolladı: içinde bir metre ray, üstünde iki alfabeyle tek kelime. Okuyan iki memur aynı şeyi söyledi: “Tren.” Tercümana iş kalmadı." + K_, [
    ("Rayı bizim uçtan da döşeyin.", bk("per", 6) + borc(6) + dogu(-4) + bina(353, "infrastructure"), 5), ("Önce kamyon yolu, tren sonra.", bk("per", 3) + borc(3) + gecim(-1), 6), ("Kutu güzel, vitrine koyun.", bk("per", -5) + itibar(1), 4)], R("ulusgar"), {
    "n": "Türkiye ile İran arasındaki demiryolu ancak 1971'de, Van Gölü'nü feribotla geçerek tamamlandı. Hududun kendisi ise 1639'dan beri aşağı yukarı aynı yerdedir."})
soguk("per", 2309, "Tercümanı Değişen Sefir", "İran sefiri yıllardır Türkçe konuşurdu, Tebrizli bir anneden öğrenmişti. Bu hafta makama tercümanla geldi. Her cümleyi Farsça söyledi, tercüman çevirirken sefir dudaklarını oynatıyor, yanlış yerde kaşını kaldırıyordu. Çıkarken kapıda durdu, Türkçe tek kelime etti: “Yazık.”" + K_, [
    ("Tebriz'e yayını kes, sefire çay söyle.", bk("per", 12) + pp(-60) + pop("fascism", 0.01), 5), ("Tercümana teşekkür et, hiçbir şeyi değiştirme.", bk("per", -4) + sd(0.01), 5), ("Tüccarlar konuşsun, devletler sussun.", bk("per", 5) + borc(-2) + gecim(-1), 5)], R("disisleri"), {
    "n": "İki ülkenin halkları aynı dili konuşuyorsa bu bazen köprü, bazen tehdit sayılır. Hangisi olduğunu halk değil, başkentteki o haftanın hesabı belirler."})
sicak("yug", 2310, "Üsküp'ten Gelen Marangozlar", "Belgrad, İzmir Fuarı'na bir pavyon yolladı, kurması için de Üsküp'ten sekiz marangoz. Marangozlardan dördü Türkçe biliyor, ikisi kendi dayısının Manisa'daki evini arıyor. Pavyon iki günde bitti, ev üçüncü gün bulundu; içinde Kavala'dan gelen bir aile oturuyor. Kahve ikram ettiler." + K_, [
    ("Gidip gelmek kolaylaşsın, vizeyi kaldır.", bk("yug", 7) + sov(-2) + itibar(3), 5), ("Fabrika anlaşması: onlardan makine, bizden pamuk.", bk("yug", 4) + borc(-3) + bina(343, "industrial_complex"), 4), ("Fuar güzeldi, yetsin.", bk("yug", -4) + pp(20), 4)], R("izmirliman"), {
    "n": "Balkanlarda evini arayan herkes sonunda başka bir ev arayanın kapısını çalar. Yüzyılın ilk çeyreği milyonlarca anahtarı yanlış kapıya dağıttı."})
soguk("yug", 2311, "Belgrad'dan Boş Zarf", "Belgrad'a yazılan üç mektuba tek cevap geldi, zarf boş çıktı. Kâtip kâğıdı düşürdüklerini sandı, masaların altını aradı. Elçimiz durumu anladı: Yugoslavlar mektubun başka bir başkentte de okunduğunu düşünüyor, cevap yerine bunu söylemiş oluyorlar." + K_, [
    ("Elçiye yetki ver, yüz yüze konuşsun.", bk("yug", 9) + pp(-50), 5), ("Biz de boş bir zarf yollayalım.", bk("yug", 2) + itibar(1), 4), ("Belgrad'sız da olur.", bk("yug", -5) + sov(1), 5)], R("disisleri"), {
    "n": "Diplomaside cevap vermemek de bir cevaptır. Boş zarf bunun pulu yapıştırılmış hâlidir."})

O("t45.2312", "Dört Yanı Kapalı Harita", "Hariciye'deki genç kâtip, sefirlerin hafta içinde gelmediğini fark etti. Listeye baktı: üç komşu, üç özür. Duvardaki haritada hudut kapılarına kırmızı iğne batırmaya başladı, iğne kutusu bitti. Eski bir elçi omzunun üstünden baktı: “1913'te de böyle bir harita vardı. O zaman iğnemiz çoktu, dostumuz yoktu.”" + K_, [
    ("Önce bir tek komşuyla barış. En zoruyla.", bk("gre", 10) + bk("syr", 8) + pp(-120) + sd(-0.03), 5), ("Uzaktaki dost bize yeter.", bati(6) + itibar(-4) + borc(2), 5), ("Yalnızlık da bir şereftir.", sd(0.06) + gecim(4) + pop("fascism", 0.02) + itibar(-3), 4)], R("disisleri"), {
    "n": "Bir ülkenin bütün komşuları aynı anda haksız olabilir. Tarih bunu kaydetmiştir, ama seyrek."})
bir(vu("t45_bk_kusku", 3), 2312)
O("t45.2313", "Ankara'da Komşu Günü", "Fikir bir aşçıdan çıktı: her komşunun sefiri aynı akşam, aynı sofrada, kendi memleketinin yemeğiyle. Altı tencere yan yana kondu. Yaprak sarması dört tencereden çıktı, dördünün de adı aşağı yukarı aynıydı. Sefirler bir süre kimin icadı olduğunu tartıştı, sonra tencereler boşaldı, tartışma da bitti." + K_, [
    ("Her yıl, sırayla bir başkentte.", bk("gre", 4) + bk("bul", 4) + bk("syr", 4) + bk("irq", 4) + bk("per", 4) + bk("yug", 4) + borc(2) + miras("komsu", "Dört tencereden çıkan sarma", ticaret=0.04), 6), ("Sofradan bir gümrük anlaşması çıkar.", borc(-6) + gecim(-4) + bati(-2), 5), ("Sarma bizimdir, bu zapta geçsin.", ist(0.03) + bk("gre", -3) + bk("bul", -3), 3)], MEC, {
    "n": "Aynı imparatorluğun eski vilayetleri en çok birbirine benzeyen yerlerinden kavga eder. Mutfak bunların en az kanlı olanıdır."})
bir(vu("t45_bk_dost", 3) + "date > 1948.1.1\n", 2313)

# ================================================================ Dünyanın cevabı: her büyük adımın bir ay sonra gelen karşılığı
adim(od("misaki_milli"), 2320, "Haritanın Bağdat Baskısı", "Çekmeceden çıkan harita bir ayda dört başkentte basıldı. Halep baskısında hudut biraz daha güneyde, Bağdat baskısında biraz daha kalın. Harita Umum Müdürlüğü'nden bir memur hepsini masaya serdi: “Hiçbiri bizimki değil,” dedi, “ama hepsinin altında biz yazıyoruz.”" + K_, [
    ("Komşulara teminat ver: harita tarihtir, talep değil.", bk("syr", 10) + bk("irq", 10) + itibar(3) + sd(-0.04) + pop("fascism", 0.01), 5), ("Ne doğrula ne yalanla.", bk("syr", -4) + bk("irq", -4) + sd(0.02), 6), ("Aslını biz bastıralım, renkli.", bk("syr", -10) + bk("irq", -10) + bk("gre", -6) + sd(0.05) + bati(-4), 3)], R("disisleri"), {
    "n": "Haritalar çizildikleri yılı değil, çekmeceden çıkarıldıkları yılı anlatır."})
adim(od("turk_birligi_daveti"), 2321, "Dört Sefir, Bir Bekleme Odası", "Yayından bir ay sonra dört komşunun sefiri aynı sabah, aynı odada bekledi. Normalde birbirleriyle konuşmazlar. Özel kalem çay götürdüğünde dördü de aynı haritaya eğilmişti. Kapı açılınca sustular. Komşularımızı birleştiren ilk siyaset bizimki oldu." + K_, [
    ("Yayını kültür programına çevir, sözü çıkar.", bk("per", 12) + bk("irq", 8) + bk("bul", 6) + bk("gre", 8) + ulku(-5), 4), ("Tek tek kabul et, tek tek yatıştır.", bk("per", 5) + bk("gre", 4) + pp(-90), 5), ("Beklesinler. Ses kısılmayacak.", ulku(6) + sd(0.05) + sov(5) + bati(-5), 5)], R("radyoevi"), {
    "n": "Hudut ötesindeki soydaşa seslenen her yayın iki kişiye ulaşır: soydaşa ve onun polisine.", "t": "Sesimiz kısıldığında da orada kapılar çalınıyordu. Fark, şimdi bizim de duymamızdır."})
adim(od("bogaz_ussu"), 2322, "Çanakkale'den Geçen Sessiz Gemi", "Üs imzalandıktan bir ay sonra bir İngiliz kruvazörü Boğaz'dan geçti. Selam topu atmadı. Atina sahile projektör kurdu, Belgrad elçisini istişareye çağırdı. Liman reisi defterine geçişi yazdı, “selam” hanesini boş bıraktı; yıllardır ilk kez boş kalıyordu." + K_, [
    ("Üssün süresi beş yıl olsun, bunu ilan et.", sov(3) + bati(6) + bk("gre", 6) + bk("yug", 5), 5), ("Komşulara bir kapı aç: müşterek denetim.", bk("gre", 8) + itibar(4) + sov(4) + pp(-80), 4), ("Selam vermeyenin yakıtını da vermeyelim.", bati(-8) + sov(-4) + gecim(3), 4)], R("bogazgecis"), {
    "n": "Montrö, Boğazlar'ı 1936'da Türkiye'ye geri vermişti. Bir kapının anahtarını ikiye bölmek, kapıdan geçen herkesi ilgilendirir."})
adim(od("halk_demokrasileri"), 2323, "Geri Çevrilen Vagonlar", "Sirkeci'den kalkan incir ve tütün vagonları Trieste'den geri döndü. Üzerlerinde yeni bir damga var: “stratejik menşe.” İncirin neyi stratejik, bunu gümrükçü de bilmiyor. Aynı gün Varşova'dan bir heyet geldi, incirin tamamını almak istiyor; parası yok, traktör veriyor, traktörün de kataloğu var, kendisi gelecek yıl." + K_, [
    ("Kataloğu kabul et.", sov(-5) + gecim(3) + bk("bul", 4), 6), ("İsveç ve İsviçre üzerinden sat.", borc(-3) + bati(2) + pp(-50), 5), ("İnciri okullara dağıt.", ist(0.03) + borc(3) + gecim(-2), 5)], R("ankgar"), {
    "n": "Doğu ile ticaret kısıtlaması 1949'da Paris'te kurulan bir komiteyle düzenli hâle geldi. Listeler gizliydi, geri dönen vagonlar değil.", "s": "Pazar değişince köylünün tarlası değişmez. Ona incirin hangi bloğa ait olduğu söylenmedi."})
adim(od("parti_devlet"), 2324, "Londra'da On İki Satır", "Bir İngiliz gazetesi on ikinci sayfada on iki satır ayırdı: “Türkiye'de vali yeniden parti başkanı.” Yurt dışındaki talebelerimize burs veren bir vakıf, başvuruları “yeniden gözden geçiriyor.” Cambridge'deki bir talebe eve mektup yazdı, neyi sormaması gerektiğini de kendi bildi; mektup yarım sayfa." + K_, [
    ("Talebelerin bursunu devlet ödesin, kimse geri çağrılmasın.", borc(3) + itibar(3) + kurum(1), 5), ("Gazeteye uzun bir cevap yaz.", bati(-3) + pp(20), 5), ("Yabancı burs yasaklansın.", itibar(-5) + bati(-4) + kurum(-2) + pp(50), 3)], R("gazetebayi"), {
    "n": "Dışarıdaki itibar manşetle değil, on ikinci sayfadaki on iki satırla eksilir. Kimse okumamıştır, herkes bilir."})
adim(od("nazima_ozgurluk"), 2325, "Otuz Dilde Bir Ad", "Postacı bu ay çuval getirdi. Mektuplar Santiago'dan, Prag'dan, Kalküta'dan; hepsinde aynı şairin adı, her birinde başka yazılmış. Mütercim otuzuncu dilde pes etti. Adalet Bakanlığı'nın evrak memuru bir ayrım yaptı: teşekkür edenler sağa, henüz haberi duymayıp kızanlar sola." + K_, [
    ("Mektupları sergile, kızanları da.", itibar(6) + bati(2) + kurum(2), 5), ("Cevap yaz: bu bir af değil, geç kalmış adalettir.", itibar(4) + kurum(4) + pp(-50) + subay(2), 5), ("Çuvalı depoya.", itibar(-2) + pp(20), 4)], R("ankkale50"), {
    "n": "Nâzım Hikmet için uluslararası bir kampanya gerçekten yürüdü, yurt dışında komiteler kuruldu. Bir ülkenin mahkemesi bazen kendi şairinin okurlarınca temyiz edilir."})
adim(od("sadabat_ruhu"), 2326, "Küçüklerin Masası", "Sadabat'ın imzacıları yeniden buluşmak istiyor. Afgan temsilci üç hafta yol geldi. Gündem tek madde: büyükler bize sormadan karar verirse ne yapacağız? Uzun bir sessizlik oldu. Sonunda Iraklı kâtip yazdı: “Birbirimize haber veririz.” 1937'deki metinde de üçüncü madde buydu. Kimse hatırlamıyordu." + K_, [
    ("Haber hattını kur: dört başkent, tek şifre.", bk("per", 7) + bk("irq", 7) + sov(2) + itibar(3) + borc(1), 5), ("Masaya Suriye'yi de çağır.", bk("syr", 9) + bk("per", 3) + bk("irq", 2) + pp(-50), 5), ("Londra'ya da bir sandalye koy.", bati(5) + bk("per", -6) + bk("irq", 2), 4)], R("bagdat"), {
    "n": "Sadabat Paktı Türkiye, İran, Irak ve Afganistan arasında 8 Temmuz 1937'de imzalandı. Savaşta hiçbirini korumadı; birbirlerine de saldırmadılar, bu da bir şeydir."})
adim(od("arap_baskentleri"), 2327, "Amman'da Eski Bir Rütbe", "Gezinin son durağında bir ihtiyar heyeti durdurdu. Ceketinde bir Osmanlı madalyası, sesinde bir talim. “Gazze'de sizinle beraberdim,” dedi, “sonra size karşı.” Hangisini önce söyleyeceğini düşünmüş, tarih sırasını seçmiş. Heyet reisi elini uzattı; ihtiyar önce selam verdi, sonra elini sıktı." + K_, [
    ("Eski askerlere, iki taraftan da, maaş bağla.", borc(3) + bk("syr", 6) + bk("irq", 6) + itibar(4), 5), ("Arapça bilen yirmi diplomat yetiştir.", borc(1) + bk("syr", 4) + bk("irq", 4) + kurum(2), 5), ("Fotoğraf çekilsin, dönelim.", itibar(1) + pp(20), 6)], R("sam"), {
    "n": "Arap vilayetleri anlatısının iki kestirme hâli vardır: “bizi arkadan vurdular” ve “dört yüz yıl ezildik.” İkisi de 1917'de Gazze siperlerinde yan yana duran adamı açıklamaz."})
adim(od("istanbul_konferansi"), 2328, "Blokların Dışında Kalmanın Faturası", "Konferanstan bir ay sonra iki zarf geldi, aynı gün. Washington kredinin bir bölümünü “erteliyor.” Moskova basını toplantıyı “emperyalizmin yeni vitrini” diye yazdı. Maliyeci ikisini yan yana koydu: “İki taraf da bizi ötekinin adamı sanıyor. Tarafsızlığımız tescil edildi.”" + K_, [
    ("Konferansın daimî kâtipliği İstanbul'da kurulsun.", itibar(8) + borc(3) + bati(-3) + bk("yug", 6), 5), ("Washington'a bir heyet, izah etsin.", bati(6) + itibar(-3) + bk("yug", -4), 5), ("İki zarfı da cevapsız bırak.", bati(-3) + sov(2) + pp(60), 4)], R("disisleri"), {
    "n": "1955'te Bandung'da toplanan ülkeler de aynı iki zarfı aldı. Bağımsızlık ilan edilir, sonra taksitle ödenir."})
adim(od("referandum"), 2329, "Tahran'dan Bir Tebrik, Şam'dan Bir Soru", "Beyaz ile yeşil pusulanın haberi bir ayda her saraya ulaştı. Tahtta oturanlar tebrik yolladı, telgraflar uzun. Tahtı yıkılmış ülkelerden soru geldi, kısa: “Sıra bizde mi?” Şam'da iki gazete aynı sabah iki ayrı manşet attı; biri hilafeti sordu, öteki bunun sorulmasını." + K_, [
    ("Hilafet bahsi kapalıdır, hudut bahsi de.", bk("syr", 8) + bk("irq", 5) + bk("gre", 5) + itibar(3) + pop("neutrality", -0.01), 5), ("Saraylarla hususi dostluk kur.", eger("date < 1958.7.14\n", bk("irq", 8)) + bk("per", 7) + bk("gre", 4) + bk("syr", -8), 5), ("Soruyu cevaplama, merak etsinler.", bk("syr", -6) + sd(0.02) + pp(40), 4)], R("halife_cami"), {
    "n": "Hanedanların dönüşü daima iç meseledir, daima da komşuların sabah kahvesini ilgilendirir. Halifelik Mart 1924'te kaldırıldığında Hindistan'da Hilafet Komitesi, bu kararı Türkiye'nin tek başına alamayacağını ilan etmişti."})
adim(od("yeni_bir_1925"), 2330, "Atina'nın Tek Sorusu", "Moskova'yla yeni bir kâğıt imzalanınca Yunan elçisi önceden haber vermeden geldi. Tek sorusu vardı, kâğıda yazmış, heyecandan kâğıda da bakmadı: “Gizli bir maddesi var mı?” Yoktu. Ama soru bir hafta içinde beş başkentten daha geldi, hepsinde aynı kelimeyle: “gizli.”" + K_, [
    ("Metni bütünüyle yayımla.", bati(6) + bk("gre", 7) + bk("per", 5) + sov(2), 6), ("Yalnız elçilere okut.", bati(3) + bk("gre", 4), 5), ("Merak pazarlık gücüdür.", bati(-6) + bk("gre", -7) + bk("per", -4) + pp(70), 4)], R("disisleri"), {
    "n": "1939'da Moskova ile Berlin'in kâğıdında gerçekten gizli bir madde vardı. O günden beri her imzanın altında bir ikincisi aranıyor."})
adim(_b("t45_dil_serbest"), 2331, "Hududun Öte Yanı Dinliyor", "Diyarbakır'da bir düğünde Kürtçe söylenen türkü, hoparlörle dışarı verildi. Hududun öte yanında, Irak ve İran tarafında, birkaç köy damlara çıkıp dinledi. Ertesi hafta Bağdat ve Tahran aynı dilekçeyi yolladı: ses kısılsın. Vali düğün sahibini çağırdı, sordu. Adam şaşırdı: “Gelin oralıydı. Annesi duysun istedik.”" + K_, [
    ("Ses kısılmaz. Ama radyoda da bir saat verelim, herkes duysun.", dogu(-6) + bk("irq", -5) + bk("per", -6) + itibar(4) + subay(3), 4), ("Komşulara yaz: türküdür, talep değil.", dogu(-2) + bk("irq", 3) + bk("per", 3) + pp(-40), 6), ("Hoparlörü kaldır, türkü kalsın.", dogu(3) + bk("irq", 2) + bk("per", 2), 5)], R("kurtkoy"), {
    "n": "Bir dile içeride tanınan hak, aynı dili konuşanların yaşadığı her ülkede dış haber olur. Erivan radyosu 1955'te düzenli Kürtçe yayına başlayınca Anadolu'nun doğusunda da dinleyicisi oldu."})
adim(_b("t45_utopya"), 2332, "Kopya Çekenler", "Komşu ülkelerin muhalefeti senin programını tercüme ettirmiş. Tercümelerden biri bize de ulaştı: bazı maddeler doğru, bazıları güzel, ikisi bizde hiç olmamış. Hükûmetleri rahatsız, nota yazıyorlar: “İçişlerimize örnek olarak karışıyorsunuz.” Hukuk müşaviri bu suçun karşılığını bulamadı." + K_, [
    ("Tercümenin düzeltilmişini yolla, hatalarımızla birlikte.", itibar(8) + kurum(3) + pp(-60), 5), ("Örnek oluruz, akıl vermeyiz.", itibar(3) + bk("syr", 3) + bk("irq", 3) + bk("per", 3) + bk("gre", 3), 6), ("Muhalefetlerine de davetiye gönder.", itibar(4) + bk("syr", -8) + bk("irq", -8) + bk("per", -8) + bk("bul", -6) + sd(0.03), 4)], R("gazetebayi"), {
    "n": "Başarılı bir memleketin en tehlikeli ihraç malı kendisidir. Gümrüğü yoktur, menşe şehadetnamesi istenmez."})
adim(od("kuzey_atlantik"), 2333, "Karadeniz'de Değişen Selam", "İttifakın ilk ayında Karadeniz'de balıkçılar bir şeyi fark etti: karşıdan gelen Sovyet tankeri eskiden düdük çalardı, artık çalmıyor. Sinoplu reis yine de çaldı. Tanker biraz geçti, sonra kısa bir düdük geldi, çok kısa. Kaptan belki yanlışlıkla bastı; reis öyle olmadığına karar verdi." + K_, [
    ("Hudut komutanları ayda bir görüşsün.", sov(-5) + bk("bul", 5) + subay(-1), 5), ("Tatbikat ilan et, gözlemci de çağır.", bati(4) + sov(2) + "army_experience = 10\n", 5), ("Düdüğü rapor et.", sov(3) + bati(2) + subay(-2), 4)], R("bogaz"), {
    "n": "İttifaklar haritayı boyar, denizi boyamaz. Aynı fırtınada iki taraf da aynı limana bakar."})

# ================================================================ Başlattığın savaşın dünyadaki ve evdeki karşılığı
SALDIRI = ("IRQ", "PER", "SYR", "GRE", "BUL")
SVS = "OR = {\n" + "".join(f"\thas_offensive_war_with = {t}\n" for t in SALDIRI) + "}\nNOT = { has_war_with = SOV }\n"
SULH = "".join(f"if = {{\n\tlimit = {{ has_war_with = {t} }}\n\twhite_peace = {t}\n}}\n" for t in SALDIRI)
HEPSI = lambda n: "".join(bk(k, n) for k in ("gre", "syr", "irq", "per"))
O("t45.2334", "Birleşmiş Milletler'de Boş Sandalye", "Savaşın ilk haftası. Birleşmiş Milletler'de Türk temsilcisinin iki yanındaki sandalyeler boşaldı, oturanlar yer değiştirmiş. Karar tasarısı kısa: ateş kesilsin, askerler eski hududa dönsün. Temsilcimiz söz aldı, 1945'te bu salonun kuruluşunda imzamız olduğunu hatırlattı. Karşıdan bir ses: “Biz de onu hatırlatıyoruz.”" + K_, [
    ("Ateşi kes, eski hududa dön.", SULH + bati(8) + ist(-0.04) + sd(-0.08) + itibar(-2) + ulku(-4), 4), ("Savaş sürsün, faturası da gelsin.", bati(-18) + borc(8) + gecim(6) + itibar(-8) + sd(0.05) + HEPSI(-10), 5), ("Hakem istiyoruz, silah elde.", bati(-6) + borc(3) + gecim(3) + itibar(-3) + pp(-80), 5)], R("disisleri"), {
    "n": "Birleşmiş Milletler Şartı, tehdit gördüğü için küçük ülkelerin de canla başla istediği bir kâğıttı. Maddesi herkese aynı yazılmıştır.", "t": "Büyükler hudut çizerken buna tarih denir. Küçükler çizince tasarı gelir."})
bir(SVS + "date > 1946.1.20\n", 2334, 5, 5, False)
O("t45.2335", "Dönen Trenin Son Vagonu", "Savaş uzadı. Adana garına gelen trenin son vagonunun perdesi kapalı. Gar müdürü vagonu yolcusuz hatta aldırdı; yine de peronda herkes ayağa kalktı, kimse haber vermemişti. Bir kadın müdüre isim sormadı. Yalnız şunu sordu: “Oraya niye gitmiştik?” Müdür tarifeye baktı." + K_, [
    ("Sulh iste. Bugün.", SULH + ist(0.02) + sd(-0.1) + subay(4) + bati(6), 5), ("İsimleri gazetede yayımla, hepsini.", kurum(3) + ist(-0.03) + sd(-0.03) + gecim(2), 5), ("Trenler gece gelsin.", kurum(-4) + ist(-0.02) + subay(-2) + gecim(3) + pop("communism", 0.01), 4)], R("ankgar"), {
    "n": "Türkiye 1922'den sonra kendi kararıyla bir komşusuna savaş açmamıştı. Bunun sebebi kuvvetsizlik kadar, peronda bekleyenlerin hafızasıydı."})
S_M.append(eger(SVS, art("t45_bk_savas", 1)).strip()); bir(SVS + vu("t45_bk_savas", 5), 2335, 4, 8, False)
O("t45.2336", "Musul'da İlk Sabah", "Yeni vali konağa yerleşti, ilk iş nüfus memurunu çağırdı. Memur eski deftere baktı: Arap, Kürt, Türkmen, Asurî, Ezidî, Yahudi. Yeni cetvelde tek sütun var. Kapıda iki kalabalık toplandı; biri bayrakla gelmiş, öteki kepenkleri kapatıp. Vali ikisinin de sayısını sordu, kimse doğru söylemedi." + K_, [
    ("Seçilmiş bir vilayet meclisi, her dilde tutanak.", dogu(-3) + azinlik(-3) + bk("irq", 6) + itibar(4) + kurum(3) + pp(-100), 4), ("Askerî idare, bir yıllığına.", dogu(8) + subay(5) + gecim(4) + borc(5) + itibar(-5), 5), ("Plebisit: kendileri karar versin.", bk("irq", 12) + bati(8) + itibar(8) + pp(-120) + sd(-0.04) + ulku(-4), 3)], R("bagdatkale"), {
    "n": "Milletler Cemiyeti 1925'te Musul'a bir komisyon yolladı. Komisyon kime sorduysa başka cevap aldı, sonunda cevabı kendisi yazdı. Bir şehri almak bir hafta, orada memleket olmak bir ömür sürer."})
bir("owns_state = 676\n", 2336, 10, 10, False)
