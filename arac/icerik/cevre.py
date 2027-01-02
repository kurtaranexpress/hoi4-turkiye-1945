"""Çevre: Tebriz'e uzanan elin Tahran'daki bedeli, Moskova'yla arayı düzeltme masası ve tehdidin işgale varmayan gerçek sonuçları.

Kimlikler 7400-7799: 7400-7409 İran, 7410-7419 Moskova masası, 7420-7432 kuzeyden gelen baskı, 7440-7499 komşular (icerik/cevre2.py), 7600-7699 gizli kapılar.
Masa yalnız Sovyet talepleri açıkken kurulur (1945-47); sonrasını sürüklemez. İki iyi sonu var: imzalı dostluk (Batı'yı uzaklaştırır) ve yazısız sükûnet.
Kaynak: FRUS 1946 cilt VII, belge 635 (2 Şubat 1946, radyo ve basın ateşkesi, Vinogradov'un Kars sözü); arastirma/07."""
import os
import dsl
from dsl import *
from icerik.temel import _b, _nb, _BAR, _GER, _TEK, BARIS
from icerik.olaylar import O, P, E_, YAZ
from icerik.surec import S_M
from icerik.dert import vu, va, dogu, B
from icerik.koltuk import E
from icerik.komsu import bk, eger, art, od, BK, K_
R = lambda a: "GFX_t45_olay_" + a

# Bakanın huyu. Bakanlar Kurulu işi t45_huy_* koşullarını üretince onlar kullanılır, o güne kadar koltuk numarasına bakılır.
_HUY = {"moskova": [("dis", 3)], "bati": [("dis", 2), ("dis", 6), ("dis", 7)], "komsu": [("dis", 1), ("dis", 4), ("dis", 5)], "sinir": [("kurmay", 1), ("kurmay", 3)], "yeni_ordu": [("kurmay", 2), ("kurmay", 5)], "kisla": [("kurmay", 4)],
        "sert": [("ic", 2), ("ic", 5)], "kanun": [("ic", 3), ("ic", 4), ("ic", 6)], "toprak": [("tarim", 1), ("tarim", 7)], "pamuk": [("tarim", 2), ("tarim", 4)], "plan": [("tarim", 3), ("tarim", 6)]}
_VAR = os.path.exists(os.path.join(os.path.dirname(__file__), "bakanlar.py"))
def huy(a):
    if _VAR: return f"t45_huy_{a} = yes\n"
    return "OR = {\n" + gir("".join(E(*x) for x in _HUY[a])) + "\n}\n"
_BRS = os.path.exists(os.path.join(os.path.dirname(__file__), "baris.py"))
def terhis(yedek_):
    """Ordu bir basamak iner. Yükün hesabı baris.py'de (Savaştan barışa geçiş); o dosya gelene kadar göstergeler doğrudan oynar. Sovyet Baskısı payı da etkinin içindedir, yanına ayrıca sov(+) yazılmaz."""
    return "t45_terhis_kademe = yes\n" if _BRS else yedek_
def degil(k): return "NOT = {\n\tAND = {\n" + gir(k, 2) + "\n\t}\n}\n"
ger = lambda m: {"n": "Gerçek olan: " + m}

def kapi(no, kosul_):
    """Bekleyen olay, koşulu o gün hâlâ tutuyorsa gelir."""
    perde(f"t45.{no + 200}", f"t45.{no}", kosul_)
def git(no, gun): return f"hidden_effect = {{ country_event = {{ id = t45.{no + 200} days = {gun} random_days = 8 }} }}\n"
def basla(no, kosul_, gun=5, ras=9, sans=100):
    f = f"t45_cv_{no}"
    ic = bayrak(f) + f"country_event = {{ id = t45.{no} days = {gun} random_days = {ras} }}\n"
    if sans < 100: ic = f"random = {{\n\tchance = {sans}\n{gir(ic)}\n}}\n"
    S_M.append(eger(kosul_ + _nb(f), ic).strip())

# ================================================================ İran: gizli hat gizli kalmaz
BUN = "has_global_flag = t45_iran_bunalimi\ncountry_exists = PER\n"
AZRV = "country_exists = AZR\n"
O("t45.7400", "Kazvin'den Dönen Bavul", "Tahran elçimizden şifre, çok ivedi:\\n\\nKazvin'deki kontrolde bir halı tüccarının bavulu açıldı. Astarın altından Tebriz'e yazılmış iki mektup çıktı. İmza yok, kâğıdın filigranı Ankara'dan. İran Hariciyesi beni bu sabah çağırdı, mektupları masaya koydu, çay söylemedi. Sordukları tek şey şu: bu hat hükûmetin midir, birinin hevesi midir?" + K_, [
    ("Hattı kapat, Tahran'a açıkça söyle.", "clr_country_flag = t45_tebriz_hatti\n" + bayrak("t45_hat_kapandi") + bk("per", 8) + pp(-25) + pop("fascism", 0.01), 8),
    ("Birinin hevesi. Hat sürsün.", bayrak("t45_hat_duyuldu") + bk("per", -10) + bati(-2), 5),
    ("Yeni bir hat kur, eskisini inkâr et.", bayrak("t45_hat_duyuldu") + bk("per", -4) + pp(-35) + bati(-1), 4),
    ("Bakan Tahran'a gitsin, yüz yüze anlatsın.", bayrak("t45_hat_duyuldu") + bk("per", 4) + pp(-20), 7, huy("komsu"))], R("tahranperon"),
    ger("Tebriz'de 12 Aralık 1945'te kurulan hükûmet İran'dan ayrıldığını ilan etmedi, İran içinde özerklik istedi. Ankara resmen Tahran'ın bütünlüğünü savundu. Gizli hat ve bavul kurgudur."))
basla(7400, BUN + _b("t45_tebriz_hatti"), 12, 20)

O("t45.7401", "Tebriz'in Üç Ricası", "Hattan gelen mektup kısa, istekler numaralı.\\n\\nBir: okullar için Türkçe kitap. İki: un. Üç: Tahran'la masaya otururlarsa Ankara'nın araya girmesi. Alt tarafa kurşun kalemle bir satır eklenmiş: kamyonlar kuzeyden geliyor, geri dönerken de boş gitmiyor. Erzurum'daki vali kitap sandıklarının hazır olduğunu bildiriyor; hangi kapıdan geçeceklerini soruyor. Tebriz'e ne cevap verilsin?" + K_, [
    ("Yalnız kitap ve un. Açıktan, Kızılay eliyle.", bk("per", -3) + gecim(1) + itibar(1) + ist(0.01), 7),
    ("Araya gir: özerklik İran'ın içinde konuşulsun.", bk("per", -5) + sov(2) + bati(1) + pp(-30), 5),
    ("Üçünü de ver.", bk("per", -14) + sov(-2) + bati(-6) + gecim(2) + ulku(3), 3),
    ("Cevap yazma.", bk("per", 3) + pop("fascism", 0.01), 5)], R("pisevari"),
    ger("Tebriz hükûmeti okullarda Türkçeyi başlattı, kendi askerini topladı ve Tahran'la özerklik pazarlığı yaptı. Şehrin iktisadı 1946 başında çok bozuktu; Amerikan konsolosu işsizliğin yaygın olduğunu yazıyordu. Mektup kurgudur."))
basla(7401, BUN + AZRV + _b("t45_tebriz_hatti") + _b("t45_cv_7400"), 36, 20)

O("t45.7402", "Tahran'ın Ricası", "İran sefiri bu kez yazılı geldi. Ankara'nın desteğine teşekkür ediyor ve desteğin yeni bir adını arıyor: Güvenlik Konseyi'nde açık bir söz. Sefir Moskova'nın bunu unutmayacağını saklamıyor. Umumî Kâtip kenara iki sütun açtı, sola komşu yazdı, sağa da komşu. Söz verilsin mi?" + K_, [
    ("Konsey'de İran'ın yanında konuş.", bk("per", 10) + bati(4) + sov(5), 7),
    ("Açıkça değil, koridorda destekle.", bk("per", 4) + bati(1) + sov(1), 8),
    ("Bizim derdimiz bize yeter.", bk("per", -7) + sov(-3) + bati(-2), 4),
    ("Moskova'ya önceden haber ver, sonra konuş.", bk("per", 6) + sov(1) + bati(2) + pp(-15), 7, huy("moskova"))], R("sanfran"),
    ger("İran, Sovyet askerinin çekilmemesini 19 Ocak 1946'da Güvenlik Konseyi'ne götürdü; Konsey'in baktığı ilk meselelerden biri oldu. Sefirin ziyareti kurgudur."))
basla(7402, BUN + _b("t45_iran_destek") + "date > 1946.1.15\n", 6, 12)

O("t45.7403", "Tahran'da Açılan Dosya", "Tebriz düştü, hükûmetin evrakı Tahran'a taşındı. İran gazeteleri her gün bir kâğıt basıyor. Bugünkünde Ankara'nın adı var. Sefirimiz pazardaki değişikliği bildiriyor: Türk malının önündeki tezgâhlar başka mal koymuş, kimse yasak dememiş. Doğubayazıt'ta kırk iki kamyon sıra bekliyor. Tahran'a ne denilsin?" + K_, [
    ("Özür değil, izahat. Ve bir ticaret anlaşması.", bk("per", 12) + pp(-35) + borc(1), 7),
    ("Kaçıp gelenlere kapıyı aç, gazeteye bakma.", bk("per", -5) + gecim(2) + ist(0.02) + ulku(2), 5),
    ("Beklesinler, biz de bekleriz.", bk("per", -4) + gecim(3), 4)], R("tahrangar"),
    ger("İran ordusu Aralık 1946'da Tebriz'e girdi, hükûmetin başındaki Pişeveri Bakü'ye geçti. Ankara'nın adının geçtiği evrak kurgudur."))
basla(7403, "country_exists = PER\n" + _nb("t45_tebriz_yasiyor") + _b("t45_hat_duyuldu") + "NOT = { has_global_flag = t45_iran_bunalimi }\n", 15, 25)

O("t45.7404", "Kapanan Gürbulak", "Gümrük müdürlüğünün haftalık cetveli:\\n\\nGiren kamyon: yok. Çıkan kamyon: yok. Bekleyen: yüz on. Sebep hanesi: İran tarafı yolu tamire almış. Tamirde işçi görülmemiştir.\\n\\nTahran Tebriz'i kaybettiğini kabul etmiyor, kimin yüzünden kaybettiğini de her kapıda hatırlatıyor. Trabzonlu nakliyeciler Ankara'ya heyet gönderdi. Kapı nasıl açılır?" + K_, [
    ("Tahran'a güvence ver: sınır değişmeyecek.", bk("per", 12) + sov(3) + pp(-35), 6),
    ("Yolu Irak üzerinden dolandır.", bk("irq", 3) + borc(2) + gecim(1), 6),
    ("Nakliyeciye zararını öde, kapıya bakma.", borc(4) + gecim(-1) + bk("per", -3), 4)], R("kurtkoy"),
    {"n": "Bu sahne gerçekleşmemiş bir yolun sonucudur. Gerçek olan: Trabzon ile Tebriz arasındaki kervan yolu yüzyıllarca iki ülkenin ortak geçimiydi."})
basla(7404, "country_exists = PER\n" + _b("t45_tebriz_yasiyor") + AZRV, 30, 40)

# ================================================================ Moskova masası
MMV = "t45_mm_p"
def mp(n): return f"hidden_effect = {{ add_to_variable = {{ var = {MMV} value = {n} }} }}\n" if n else ""
ACIK = _GER + _nb("t45_talep_kapandi") + _nb("t45_natoda") + _nb("t45_kuzey_yolu") + "country_exists = SOV\n"
SUR = ACIK + _b("t45_mm_acik")
AC = bayrak("t45_mm_acik") + f"hidden_effect = {{ set_variable = {{ {MMV} = 0 }} }}\n"
KES = "clr_country_flag = t45_mm_acik\n" + bayrak("t45_mm_bitti")
BOS = ACIK + _nb("t45_mm_acik") + _nb("t45_mm_bitti") + _nb("t45_mm_sukunet") + "date > 1945.9.10\ndate < 1947.5.1\n"

O("t45.7410", "Kuryenin Getirdiği Gazete", "Moskova kuryesi çantayı boşalttı. En altta elçiliğin notu: dün akşamki resepsiyonda Sovyet Hariciyesi'nden bir müdür yanımıza geldi, 1925'i konuştu. Kars demedi, üs demedi. “O zaman iki taraf da fakirdi,” dedi, “konuşmak kolaydı.” Elçilik bunun bir laf mı, bir kapı mı olduğunu bilmiyor. Umumî Kâtip ikisinin de aynı yerden açıldığını söylüyor. Yoklayalım mı?" + K_, [
    ("Kapıyı yokla, sessizce.", AC + mp(1) + bati(-2) + sov(-2) + git(7411, 18), 8),
    ("Londra'ya haber vererek yokla.", AC + bati(1) + sov(-1) + git(7411, 24), 6),
    ("Talepler dururken konuşulmaz.", sov(2) + bati(2) + sd(0.02), 7)], R("gazetebayi"),
    ger("1925 dostluk ve tarafsızlık antlaşmasını Moskova 19 Mart 1945'te uzatmayacağını bildirerek bitirdi. Haziranda yeni antlaşma için Kars, Ardahan ve Boğazlar'da üs istendi. Resepsiyon kurgudur."))
basla(7410, BOS + vu("t45_soviet", 33), 5, 12)
karar("t45_dr_moskova", "t45_mm_yokla", "Moskova'ya Sessiz Bir Soru", "Talepleri kabul etmeden araları düzeltmek mümkün mü? Bunu öğrenmenin tek yolu sormak. Soran ülke zayıf görünebilir, sormayan da yalnız.\\n\\nMasada toprak ve üs yoktur; geri kalan her şey konuşulur. Batı başkentleri bu masayı uzaktan izler.", 30,
      AC + sov(-2) + bati(-2) + git(7411, 18), BOS + _b("t45_cv_7410"), kosul("sov", 84, False), bir_kez=True, ai=0)

O("t45.7411", "Kim Gitsin?", "Masaya kimin oturacağı, masada ne konuşulacağından önce karara bağlanacak.\\n\\nElçi gidebilir; her sözü kayda geçer. Moskova'yı eskiden tanıyan biri gidebilir; sözü kayda geçmez, geçtiğini duyanlar çıkar. Bir ticaret heyeti de gidebilir; tütünden konuşur, öteki konuları tütünün arasına koyar.\\n\\nMoskova'ya kim gidecek?" + K_, [
    ("Büyükelçi, yazılı talimatla.", mp(1) + pp(-10) + git(7412, 20), 8),
    ("Eski dostlardan biri, unvansız.", mp(2) + bati(-4) + git(7412, 16), 5),
    ("Tütün ve pamuk heyeti.", mp(1) + gecim(-1) + bati(-1) + git(7412, 24), 7),
    ("Bakan kendisi gitsin, kapıyı o bilir.", mp(3) + bati(-3) + pp(-10) + git(7412, 16), 9, huy("moskova"))], R("yukgari"),
    ger("Cumhuriyet'in ilk yirmi yılında iki başkentin arası çoğu zaman iyiydi; 1932'de Moskova'dan kredi geldi, Kayseri ve Nazilli fabrikaları Sovyet makinesiyle kuruldu. Bu görüşme kurgudur."))
kapi(7411, SUR)

O("t45.7412", "Dört Maddelik Liste", "Görüşmenin özeti, daire notudur:\\n\\nBir, Boğazlar'ın usulü: savaşta kimin gemisi geçer. İki, gazeteler ve radyo. Üç, ticaret. Dört, hudut; bu madde okunurken muhatap gözlüğünü çıkardı, okuduktan sonra taktı.\\n\\nHeyetin talimatı belliydi: toprak ve üs konuşulmaz. Muhatap itiraz etmedi, not da almadı. Hangi maddeden başlayalım?" + K_, [
    ("Radyo ile gazeteden. Sözün bedeli yok.", mp(2) + rejim(-0.02) + git(7413, 18), 7),
    ("Ticaretten. Karnı tok olan az bağırır.", mp(1) + gecim(-3) + sov(-2) + bati(-2) + git(7413, 22), 8),
    ("Dördüncü madde silinsin, sonra başlarız.", mp(-1) + bayrak("t45_mm_kirmizi") + sd(0.03) + bati(2) + git(7413, 26), 6)], R("molotov"),
    ger("Sovyet Büyükelçisi Vinogradov, 1 Şubat 1946'da Amerikalı meslektaşına Kars ile Ardahan'ın önemli olduğunu, 1921 antlaşmasının Rusya zayıfken imzalandığını söyledi. Bu liste ve görüşme kurgudur."))
kapi(7412, SUR)

O("t45.7413", "Radyoların Ateşkesi", "Üç hafta boyunca Moskova Radyosu Türkiye'den yalnız hava durumu verdi. Bizim gazeteler de karşılık verdi: susarak. Dün akşam radyo yeniden konuştu, bu sabah iki başyazı cevap yazdı. Hariciye, gazeteleri susturabileceğini söylüyor; Ankara Radyosu'nun müdürü ise susmanın da bir yayın olduğunu. Ateşkes sürsün mü?" + K_, [
    ("Gazeteleri sustur, söz bizden çıkmasın.", mp(2) + rejim(-0.04) + kurum(-2) + sov(-3) + git(7414, 20), 6),
    ("Gazete yazar. Moskova bunu öğrensin.", mp(-1) + kurum(2) + rejim(0.02) + sov(2) + git(7414, 24), 7),
    ("Moskova'ya sor: siz susun, biz de rica edelim.", mp(1) + pp(-20) + sov(-1) + git(7414, 22), 8)], R("radyoevi"),
    ger("1946 kışında iki taraf arasında böyle bir söz ateşkesi denendi. 1 Şubat konuşmasında Hariciye, Türk basınını yatıştırdığını, ateşkesi önce Sovyet radyosunun bozduğunu anlatıyordu."))
kapi(7413, SUR)

O("t45.7414", "Montrö'nün On Dokuzuncu Maddesi", "Masadaki kâğıt artık teknik. Savaşta hangi bayrak geçer, kaç ton, kaç saat önce haber verir. Bahriyeden gelen albay geçen savaşta Boğaz'dan süzülen Alman teknelerinin listesini önüne koydu; Moskova'nın şikâyeti büsbütün uydurma değil. Üs isteği listede yok. Ama kâğıdın altında geniş bir boşluk bırakılmış.\\n\\nTeknik konuda ne kadar ileri gidilsin?" + K_, [
    ("Savaş gemisi kuralını onların lehine düzelt.", mp(3) + bati(-4) + sov(-5) + sd(-0.02) + git(7415, 20), 5),
    ("Düzelt, ama imzacı devletlerin hepsiyle.", mp(1) + bati(3) + sov(-2) + pp(-20) + git(7415, 26), 9),
    ("Montrö'nün virgülüne dokunulmaz.", mp(-2) + bati(3) + sd(0.03) + sov(2) + git(7415, 20), 5),
    ("Boşluğa yaz: üs yoktur, olmayacaktır.", mp(0) + bati(1) + sd(0.02) + pp(-10) + git(7415, 22), 7, _b("t45_mm_kirmizi"))], R("bogazgecis"),
    ger("Moskova 7 Ağustos 1946 notasında savaşta Alman ve İtalyan gemilerinin Boğazlar'dan geçtiğini yazdı ve ortak savunma istedi. Ankara yeniden görüşmeyi reddetmedi, üssü reddetti."))
kapi(7414, SUR)

O("t45.7415", "Genelkurmay'dan Kapalı Zarf", "Zarfta tek sayfa. Karargâh, kuzeydeki birliklerin kış düzenini bozmadığını, masadan ise habersiz bırakıldığını yazıyor. Aynı gün grupta bir vekil sordu: Moskova'yla ne konuşuluyor? Kimse cevap vermedi, bu da cevap sayıldı. Masayı içeriden kim koruyacak?" + K_, [
    ("Metni paşalara da gruba da göster.", mp(0) + subay(-3) + pp(-25) + kurum(2) + git(7430, 25), 8),
    ("Bitmeden açıklanmaz.", mp(1) + subay(5) + kurum(-1) + git(7430, 20), 6),
    ("Masadan kalk. Bu kadar yeter.", KES + sov(4) + bati(3) + subay(-2), 4),
    ("Genelkurmay Başkanı heyete bir kurmay versin.", mp(1) + subay(-4) + sov(-1) + git(7430, 22), 8, huy("kisla"))], R("yamut52"),
    {"n": "Bu sahne olmamış bir müzakerenin içinden geçiyor. Gerçek olan: 1945'te ülke hâlâ büyük bir orduyu silah altında tutuyordu ve hudut kararları Genelkurmay'sız verilmiyordu."})
kapi(7415, SUR)

ORDU = "OR = {\n\thas_idea = t45_silah_altinda\n\thas_idea = t45_yarim_terhis\n}\n"
O("t45.7430", "Karşılıklı Adım", "Muhatap ilk kez bir şey teklif etti. Batum'un güneyindeki iki tümen kışlaya dönebilir; aynı hafta Ankara da hududa yakın bir sınıfı evine yollarsa. Kimse ötekinin sözüne güvenmiyor, bunun için gün verildi: ayın on beşi, öğle vakti, iki tarafın dürbünü açık.\\n\\nİlk adımı kim atacak?" + K_, [
    ("Aynı gün, aynı saatte, iki taraf birden.", mp(2) + sov(-8 if _BRS else -5) + terhis(gecim(-3)) + subay(3) + bayrak("t45_gz_zayif") + git(7416, 22), 7, ORDU),
    ("Önce onlar çekilsin, dürbünle bakarız.", mp(0) + sov(-1) + pp(-10) + git(7416, 30), 7),
    ("Köylere iner, hududu birlikte ölçeriz.", mp(1) + sov(-2) + pp(-20) + dogu(-2) + git(7416, 26), 6),
    ("Hududun askeri pazarlık konusu değildir.", mp(-2) + sd(0.03) + sov(2) + subay(-2) + git(7416, 18), 5)], R("leninakan"),
    ger("Türkiye 1947'de bir sınıfı terhis ederken, Ankara'daki Amerikan maslahatgüzarı Moskova'nın bundan haberdar olunca yeni bir sinir harbi açacağının beklendiğini yazdı. Karşılıklı çekilme teklifi kurgudur."))
kapi(7430, SUR)

# Masanın sonu: bırakılan izler ve ülkenin o günkü hâli birlikte karar verir. Oyuncu sayıyı görmez.
_HAL = [(vu("t45_west", 60), -2), (_b("t45_iran_destek") + BUN, -1), (_b("t45_hat_duyuldu"), -1), ("has_idea = t45_yarim_terhis\n", 1), (_b("t45_tan_basildi"), -1), (od("bahar_ticareti"), 2), (od("yeni_bir_1925"), 2),
        ("has_game_rule = { rule = t45_stalin option = SERT }\n", -3), ("has_game_rule = { rule = t45_stalin option = SAKIN }\n", 2), ("date > 1946.10.26\n", 1), ("is_in_faction_with = USA\n", -5)]
OLAY.append(("t45.7616", "country_event = {\n\tid = t45.7616\n\thidden = yes\n\tis_triggered_only = yes\n\timmediate = {\n" + gir(eger(SUR, "".join(eger(k, art(MMV, n)) for k, n in _HAL) +
    f"if = {{\n\tlimit = {{\n\t\t{vu(MMV, 7).strip()}\n\t}}\n\tcountry_event = {{ id = t45.7417 }}\n\telse_if = {{\n\t\tlimit = {{\n\t\t\t{vu(MMV, 0).strip()}\n\t\t}}\n\t\tcountry_event = {{ id = t45.7418 }}\n\t}}\n\telse = {{ country_event = {{ id = t45.7419 }} }}\n}}\n"), 2) + "\n\t}\n}\n"))

SUKUN = KES + bayrak("t45_mm_sukunet") + bayrak("t45_cb_moskova") + bayrak("t45_cozum_moskova")
O("t45.7417", "İki Nüsha", "Metin hazır, iki nüsha. Bir ülke ötekine saldıran tarafa yardım etmeyecek, ticaret her bahar yenilenecek, Boğazlar'ın teknik kuralları imzacılarla birlikte konuşulacak. Kars'ın adı yok. Üssün adı yok. Yokluklarını hukukçular üç kez saydı.\\n\\nWashington elçiliği aynı gün telefon etti, önce havadan sonra krediden söz etti. İmza atılsın mı?" + K_, [
    ("İmzala. Kuzeyde bir dost, batıda bir soru.", KES + bayrak("t45_sovyet_anlasma") + bayrak("t45_cb_moskova") + bayrak("t45_cozum_moskova") + sov(-22) + bati(-12) + itibar(4) + varsa("SOV", opinyon("SOV", "t45_dostluk")), 6),
    ("İmzasız kalsın, söz olarak dursun.", SUKUN + sov(-15) + bati(-2) + itibar(2), 8),
    ("Nüshaları Washington'a göster, sonra karar ver.", KES + sov(8) + bati(9) + pp(20), 4)], R("disisleri"),
    ger("böyle bir antlaşma imzalanmadı. Moskova toprak isteğinden ve Boğazlar'daki taleplerinden ancak Stalin'in ölümünden sonra, 30 Mayıs 1953 tarihli açıklamayla vazgeçti."))
O("t45.7418", "Yazılmayan Anlaşma", "Son görüşme kırk dakika sürdü, tutanak tutulmadı. Muhatap elçiye bir kutu çay uzattı ve iki cümle söyledi. Radyo susacak. Hudutta devriye saatleri karşılıklı bildirilecek. Talepler geri alındı denmedi, yeniden söylenmeyecekleri söylendi. Hariciye bu iki cümleyi bir kâğıda yazdı, kimse imzalamadı.\\n\\nBununla yetinelim mi?" + K_, [
    ("Yeter. Sakin bir hudut, imzadan iyidir.", SUKUN + sov(-16) + bati(-1) + ist(0.02), 9),
    ("Yazılı istemeye devam et.", bayrak("t45_mm_israr") + mp(1) + sov(-3) + bati(-4) + pp(-30) + git(7418, 75), 3, _nb("t45_mm_israr")),
    ("Söze güvenilmez. Teşekkür et, kalk.", KES + sov(3) + bati(6) + sd(0.03), 5)], R("bogaz"),
    ger("iki ülke arasında bu yıllarda yazısız bir sükûnet de kurulmadı. Kasım 1946'da Moskova'ya gönderilen yeni elçi Faik Akdur'a ise ilişkileri geliştirmesi, Boğazlar'ı konuşmaması söylenmişti."))
kapi(7418, SUR)
O("t45.7419", "Açılmayan Telefon", "Heyet iki gündür otelde bekliyor. Randevu önce salıya, sonra belirsiz bir güne alındı. Lobideki görevli Türkçe öğrenmiş, yeni kelimesi “yarın.” Üçüncü gün radyo eski tonuyla konuştu, Kars'ın adı geçti. Heyetin bavulları zaten toplanmıştı.\\n\\nMasa dağıldı. Bundan ne çıkaralım?" + K_, [
    ("Denedik, dünya da gördü. Bunu anlatalım.", KES + sov(4) + bati(6) + sd(0.03) + itibar(1), 8),
    ("Ordunun kış düzeni sürsün.", KES + sov(1) + gecim(2) + sd(0.04), 6),
    ("Konuşulanları sakla, bir gün lazım olur.", KES + sov(2) + kurum(1), 6)], R("talep"),
    {"n": "Reddedilen teklif kaybolmaz, arşive girer. Gerçek olan: Moskova 1946'da iki nota verdi, Ankara ikisini de reddetti, sonra kimse ötekini masaya çağırmadı."})
O("t45.7431", "Sözün Hesabı", "Moskova elçimize çay yine ikram edildi, ama bu kez fincanın yanında bir liste vardı. Amerikalı uzmanlar Ankara'da ne yapıyor? Gazetelerde hangi başyazı kimin? Liste yazılmadı, okundu. Bizim de listemiz var: geçen ay radyoda iki kez Kars denmiş.\\n\\nYazısız söz yazısız bozulur. Nasıl ayakta tutulsun?" + K_, [
    ("Uzmanlar kalır, sayıları açıkça bildirilir.", sov(1) + bati(-2) + pp(-15), 8),
    ("Her üç ayda bir karşılıklı liste okunsun.", sov(-3) + kurum(1) + pp(-25) + bati(-1), 7),
    ("Söz bitmiştir. Batı'ya dön.", "clr_country_flag = t45_mm_sukunet\n" + eger(_nb(B("moskova")), "clr_country_flag = t45_cozum_moskova\nclr_country_flag = t45_cb_moskova\n") + sov(14) + bati(10) + sd(0.03), 4)], R("yukgari"),
    {"n": "Bir anlayışı kurmak bir akşam sürer, onu her mevsim yeniden kurmak gerekir. Gerçek olan: savaştan sonra Ankara güvenliğini Washington'da aradı, Moskova da bunu her notada sebep gösterdi."})
basla(7431, ACIK + _b("t45_mm_sukunet") + vu("t45_west", 50) + "date > 1946.9.1\n", 20, 40)
# Sükûnet her ay biraz daha kök salar; antlaşma kadar değil
S_M.append(eger(_b("t45_mm_sukunet") + _nb("t45_talep_kapandi") + _nb("t45_natoda"), art("t45_soviet", -1.6)).strip())

# ================================================================ Kuzeyden gelen baskı: işgal değil, her gün bir şey eksilir
GZ = BARIS + _nb("t45_talep_kapandi") + _nb("t45_sovyet_anlasma") + _nb("t45_mm_sukunet") + "country_exists = SOV\n"
def baski(no, esik, ek=""):
    f = f"t45_cv_{no}"
    S_M.append(eger(GZ + vu("t45_soviet", esik) + _nb("t45_gz_ara") + _nb(f) + ek, f"random = {{\n\tchance = 45\n{gir(bayrak(f))}\n\tset_country_flag = {{ flag = t45_gz_ara days = 65 value = 1 }}\n\tcountry_event = {{ id = t45.{no} days = 3 random_days = 18 }}\n}}\n").strip())
ACTIK = "iki ülke 1945-47 arasında savaşmadı, hudut ise gergindi. Sahnedeki olay kurgudur."

O("t45.7420", "Hopa'ya Dönmeyen Motor", "Liman reisliğinden telgraf: hamsiye çıkan dokuz kişilik motor dönmedi. Karşı sahilden gelen haber, motorun “suların öte yanında” tutulduğunu söylüyor; reis ağların yerinden kımıldamadığına yemin ediyor. Bu sabah Hopa'da otuz motor denize açılmadı. Dokuz aile hükûmet konağının önünde. Ne yapalım?" + K_, [
    ("Konsolosluk eliyle, gürültüsüz al.", sov(-2) + pp(-25) + gecim(1) + mp(1), 8),
    ("Nota ver, gazeteler yazsın.", sov(4) + bati(2) + sd(0.03) + gecim(2), 7),
    ("Sahile devriye botu koy.", sov(2) + borc(2) + gecim(1) + sd(0.02), 6)], R("batumsahil"), ger(ACTIK))
baski(7420, 42)
O("t45.7421", "Arpaçay'ın Öte Yakası", "Ot bu yıl öte yakada boy attı. Eskiden iki tarafın çobanı aynı suya inerdi, zabitler görmezdi. Salı günü suyun kenarına tel çekildi. Dört köyün sürüsü aç; Kars Valisi kışa üç bin baş eksik gireceklerini hesaplamış. Köylü hükûmetten ot istiyor, hükûmetin otu yok. Sürüler ne olsun?" + K_, [
    ("Hazine'den yem parası gönder.", borc(3) + gecim(1) + dogu(-3), 8),
    ("Hayvanı ucuza al, etini orduya ver.", gecim(2) + dogu(2) + "army_experience = 5\n", 5),
    ("Hudut komiserleri suyu saatle paylaşsın.", sov(-3) + gecim(1) + pp(-20) + bati(-1), 7)], R("kurtkoy"),
    ger("1921 antlaşmasıyla çizilen hudut büyük ölçüde Arpaçay'ı izler; iki yakanın köyleri önceden aynı pazara giderdi. " + "İ" + ACTIK[1:]))
baski(7421, 44)
O("t45.7422", "Boş Kalan Mavna", "Trabzon'da fındık çuvalları rıhtımda. Sovyet alım heyeti her yıl bu hafta gelirdi, bu yıl yerine bir kart geldi: “Plan değişmiştir.” Tüccar fiyatı iki kez kırdı. Karadenizli vekiller Ticaret Bakanı'nın kapısında, bakan da öteki bakanın kapısında. Mal kimin elinde kalsın?" + K_, [
    ("Devlet alsın, Batı'ya satsın.", borc(4) + gecim(1) + bati(2), 7),
    ("Tüccar kendi alıcısını bulsun.", gecim(4) + pop("democratic", 0.01), 5),
    ("Moskova'ya fiyat kırıp sat.", sov(-4) + gecim(2) + bati(-3), 5),
    ("Bakan alım heyetini telefonla geri çağırsın.", sov(-5) + gecim(-1) + bati(-1), 9, huy("moskova"))], R("artvin"), ger("savaştan önce Sovyetler Türkiye'nin önemli alıcılarındandı, 1945'ten sonra ticaret çok azaldı. Rıhtım sahnesi kurgudur."))
baski(7422, 45)
O("t45.7423", "Kars'ta Satılık Evler", "Kars belediyesinin ilan tahtasında bu ay kırk bir ev var. Geçen yıl aynı ay yediydi. Alan yok. Bir öğretmen tayin istedi, gerekçe hanesine “hava” yazdı. Lisede sınıf yarıya indi. Kimse gelmedi, kimse ateş etmedi; şehir kendi kendine boşalıyor. Onları ne tutar?" + K_, [
    ("Bakanlar Kurulu bir kez Kars'ta toplansın.", pp(-35) + ist(0.03) + sd(0.04) + sov(2) + dogu(-4), 7),
    ("Doğu'ya iş: yol, süt fabrikası, maaş zammı.", borc(4) + gecim(-1) + dogu(-5) + ist(0.01), 7),
    ("Satana engel olma.", ist(-0.04) + dogu(4) + sd(-0.03), 3)], R("leninakan"), ger("Sovyet talebi Kars ile Ardahan'ı içine alıyordu; 1945 Aralık'ında iki Gürcü bilim adamının mektubu isteği Giresun'a kadar uzattı. İlan tahtası kurgudur."))
baski(7423, 50)
O("t45.7424", "Terhis Listesi", "Genelkurmay'ın çizelgesi:\\n\\nSüresi dolan sınıf bırakılırsa kuzeyde her kilometreye düşen er üçte bir azalır. Bırakılmazsa bu kuşak bir hasadı daha kaçırır. Çizelgenin altında hangisini tavsiye ettiği yazmıyor. Terhis bekleyen erler saç uzatmaya başlamış, bölük komutanları görmezden geliyor.\\n\\nSınıf bırakılsın mı?" + K_, [
    ("Bir kış daha kalsınlar.", ("" if _BRS else gecim(5)) + sov(-5) + ist(-0.03) + subay(2) + bayrak("t45_gz_hazir"), 7),
    ("Bırak. Tarla da hudut kadar bizim.", terhis(gecim(-5) + sov(3)) + ist(0.03) + bayrak("t45_gz_zayif"), 7),
    ("Yarısı gitsin, yerine kamyon ve telsiz gelsin.", borc(4) + terhis(gecim(-2)) + "army_experience = 10\n" + bayrak("t45_gz_hazir"), 9, huy("yeni_ordu")),
    ("Gitsinler; hudut köyleri nöbete yazılsın.", terhis(gecim(-3)) + dogu(3) + sd(0.03) + bayrak("t45_gz_hazir"), 8, huy("sinir"))], P + "turkish_soldiers", ger("1947 yazında Türkiye hâlâ yaklaşık 600 bin kişiyi silah altında tutuyordu. Amerikan elçiliği bunun kamu hizmetlerini kıstığını, üretimi düşürdüğünü yazdı. Hariciye Vekili 29 Eylül 1947'de bir sınıfın bütçe yüzünden bırakılacağını bildirdi."))
baski(7424, 52, "OR = {\n\thas_idea = t45_silah_altinda\n\thas_idea = t45_yarim_terhis\n}\n")
O("t45.7425", "Çanakkale Önünde Bekleyen Şilep", "Sovyet bayraklı şilep dört gündür Boğaz'ın ağzında demirli. Kaptan evrakını eksik veriyor, sorulunca yavaş veriyor. Hamulesinde boru yazıyor; boruların boyu ambardan uzun. Montrö ticaret gemisine serbest geçiş tanır. Arama için sebep lazım, sebep için arama. Şilebe ne yapılsın?" + K_, [
    ("Geçsin, kıyıdan fotoğrafı çekilsin.", sov(-1) + bati(1) + kurum(1), 8),
    ("Sağlık muayenesi deyip bekletin.", sov(3) + bati(2) + pp(10), 6),
    ("Montrö'ye harfiyen uy, zabıt tut.", kurum(2) + itibar(1) + sov(1), 8)], R("bogaz"), ger("Montrö Sözleşmesi barışta ticaret gemilerine bayrağına bakmadan geçiş serbestliği verir, sağlık denetimini ise saklı tutar. Şilep kurgudur."))
baski(7425, 48)

# Üç rapor ve tozun arkası: oyuncu niyeti bilmez, hazırlığı seçer
NIY = "t45_gz_niyet"
O("t45.7426", "Üç Rapor", "Aynı sabah, aynı masa.\\n\\nBirinci rapor, hudut taburu: karşıda geceleri toz var, gündüzleri yok. Hazırlıktır.\\nİkinci rapor, Moskova elçiliği: baharlık manevradır, her yıl yapılır.\\nÜçüncü rapor, bir dost elçilik: haber alamıyoruz; bu da bir haberdir.\\n\\nÜçü aynı yere bakıyor. Hangisine göre davranalım?" + K_, [
    ("Hudut taburuna. Birlikler kışlasından çıksın.", bayrak("t45_gz_hazir") + gecim(5) + sov(2) + sd(0.05), 7),
    ("Elçiliğe. Telaş, davetiyedir.", sov(-3) + gecim(-1), 6),
    ("Londra ile Washington'a aynı gün sor.", bayrak("t45_gz_batiya") + bati(3) + pp(-25) + sov(1), 7, kosul("bati", 40)),
    ("Köyleri boşaltmadan sessizce tahkimat.", bayrak("t45_gz_hazir") + borc(3) + gecim(2), 8, huy("sinir"))], R("sov_piyade"),
    ger("1946 yazında Karadeniz'de Sovyet donanma tatbikatları yapıldı, Balkanlar'a asker kaydırıldı; Ankara her hafta birbirini tutmayan haberler aldı. Bu üç rapor kurgudur."))
RA = f"hidden_effect = {{\n\tset_variable = {{ {NIY} = 0 }}\n\trandom_list = {{\n\t\t45 = {{\n\t\t\tmodifier = {{ factor = 0.3 {vu('t45_west', 55).strip()} }}\n\t\t\tmodifier = {{ factor = 0.4 has_idea = t45_erzurum_hatti }}\n\t\t\tmodifier = {{ factor = 1.6 has_country_flag = t45_gz_zayif }}\n\t\t\tmodifier = {{ factor = 1.5 has_game_rule = {{ rule = t45_stalin option = SERT }} }}\n\t\t\tmodifier = {{ factor = 0.2 has_game_rule = {{ rule = t45_stalin option = SAKIN }} }}\n\t\t\tset_variable = {{ {NIY} = 1 }}\n\t\t}}\n\t\t55 = {{ }}\n\t}}\n\tcountry_event = {{ id = t45.7627 days = 26 random_days = 14 }}\n}}\n"
S_M.append(eger(GZ + vu("t45_soviet", 56) + _nb("t45_cv_7426") + _nb("t45_gz_ara"), bayrak("t45_cv_7426") + "set_country_flag = { flag = t45_gz_ara days = 90 value = 1 }\ncountry_event = { id = t45.7426 days = 4 random_days = 8 }\n" + RA).strip())
OLAY.append(("t45.7627", "country_event = {\n\tid = t45.7627\n\thidden = yes\n\tis_triggered_only = yes\n\timmediate = {\n" + gir(eger(BARIS + _nb("t45_sovyet_anlasma") + _nb("t45_mm_sukunet"),
    f"if = {{\n\tlimit = {{ check_variable = {{ var = {NIY} value = 1 compare = equals }} }}\n\tcountry_event = {{ id = t45.7428 }}\n\telse = {{ country_event = {{ id = t45.7429 }} }}\n}}\n"), 2) + "\n\t}\n}\n"))
HAZ = "OR = {\n\thas_country_flag = t45_gz_hazir\n\thas_idea = t45_erzurum_hatti\n}\n"
O("t45.7428", "İki Köy, Otuz Saat", "Saat 05.40. Bir tabur Arpaçay'ın sığ yerinden geçti, iki köye girdi. Muhtarlara Rusça bir kâğıt okundu, tercüme edilmedi. Okulun bayrağı indirildi, katlandı, öğretmene geri verildi. Öğlene kadar başka birlik gelmedi.\\n\\nBu bir savaş değil, bir soru. Otuz saat içinde cevap bekliyorlar: bu hudutta kim duruyor?" + K_, [
    ("Birlikler hazır. Dereye kadar sür.", sov(-14) + sd(0.1) + ist(0.04) + bati(4) + "add_manpower = -400\narmy_experience = 15\n" + gecim(2), 9, HAZ),
    ("Hazır değiliz, yine de sür.", sov(4) + sd(0.05) + ist(-0.04) + "add_manpower = -2500\narmy_experience = 10\n" + gecim(4) + subay(5), 6, degil(HAZ)),
    ("Güvenlik Konseyi'ne git, haberi dünyaya ver.", sov(-7) + bati(6) + pp(-35) + ist(-0.02) + itibar(2), 8, "OR = {\n" + gir("has_country_flag = t45_gz_batiya\n" + kosul("bati", 45)) + "\n}\n"),
    ("Karakolları dereden geri çek.", bayrak("t45_gz_geri") + sov(6) + ist(-0.08) + sd(-0.08) + subay(10) + dogu(6), 2)], R("sov_piyade"),
    ger("böyle bir baskın olmadı. 1946'da Ankara'yı geren de buydu: gelmeyen saldırının ne zaman geleceğini kimse bilmiyordu."))
O("t45.7429", "Tozun Arkası", "Toz üç hafta sürdü, sonra yağmur yağdı. Hudut taburu dürbünle baktı: çadırların yeri sararmış ot. Elçilik haklı çıktığını yazmadı, tarih attı. Karargâhın hesabı ise duruyor: yakılan benzin, bekletilen hasat, uykusuz geçen on dokuz gece. Hiçbir şey olmadı, bedeli ödendi. Şimdi ne yapalım?" + K_, [
    ("Herkes evine. Olmayan savaşa teşekkür.", sov(-5) + ist(0.03) + gecim(-1), 8),
    ("Hesabı açıkça Meclis'e getir.", kurum(3) + rejim(0.02) + gecim(1) + bati(1), 6),
    ("Bir dahaki toz için kalıcı karakol.", borc(4) + sov(-3) + sd(0.03) + dogu(-1), 7)], R("leninakan"),
    {"n": "Bir tehdidin bedeli gerçekleşmesini beklemez. Gerçek olan: Sovyet orduları Türkiye'ye hiç girmedi, ama savaş sonrası bütçelerin en büyük kalemi yıllarca savunma kaldı."})
# Geri çekilen ülkeye bir adım daha atılır: savaş artık yalnız 99'da değil, daha erken de çıkabilir
S_M.append(eger(BARIS + _b("t45_gz_geri") + _b("t45_ultimatom_ret") + vu("t45_soviet", 88) + va("t45_west", 50) + "NOT = { has_idea = t45_erzurum_hatti }\nNOT = { has_country_flag = t45_f_savas }\n",
    "random = {\n\tchance = 30\n\tset_country_flag = t45_f_savas\n\tcountry_event = { id = t45.64 days = 3 }\n}\n").strip())
