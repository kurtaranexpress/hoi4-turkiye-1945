"""Şehir: 1945'te olmayan, köyden gelen dert. Kuzeydeki baskı çekilirken bu açılır ve 1950'leri taşır.
Zemin (Sağlam 2016, dergipark 236371; Çoban 2012, 35820; Genç, 166373): 1948'de tahminen 25-30 bin gecekondu, 1950'de elli bin kadar, 1960'ta 240 bin.
5218 (Haziran 1948) Ankara'da arsa ve meşruluk verdi, 6188 (Temmuz 1953) o güne kadar yapılanı tanıdı, sonrasını yasakladı; yapım sürdü. Yenimahalle 1949'da başladı.
İşçi Sigortaları 1950'de konut kredisine başladı. Bakanlık 1958. Kişiler ve sahneler kurgudur. Kimlikler 2340-2369, gizli kapılar 3360-3369."""
import dsl
from dsl import *
from icerik.temel import _b, _nb, _TEK
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC, PROT
from icerik.duzen import sonra
from icerik.dert import vu, va, metin, dokum, ekle, sebep, cozum, GEVSEK, OL, T, CZ, B
from icerik.surec import S_M, surec, DUZ, miras
V = "t45_sehir"; AC_ = "t45_sehir_acik"; BT = B("sehir"); SAY = "t45_say_sehir"
K_ = " (Sahne kurgudur.)"
def sehir(n): return dsl._g("sehir", n)
def ayda(k, e): S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n{gir(e)}\n}}")
SUR = _b(AC_) + _nb(BT)
SEB = [("", 0.5, "Her gün bir kamyon, her kamyonda dört yorgan"), ("date > 1950.6.1\n", 0.5, "Yol köye vardı: gelen kolay geliyor"), ("date > 1954.6.1\n", 0.3, "Kamyonlar artık ikişer ikişer"), ("NOT = {\n" + gir(GEVSEK) + "\n}\n", 0.5, "Köyde tutunamayan yola çıkıyor"), ("OR = {\n\thas_idea = t45_marshall\n\thas_idea = t45_bolluk\n}\n", 0.3, "Traktör geldi, yarıcı gitti"),
       ("num_of_factories > 42\n", 0.3, "Fabrika işçi çağırıyor, yatacak yer söylemiyor"), (_b("t45_kolay_tapu"), 0.5, "Sandıktan önce verilen tapu sözü"), ("date > 1956.9.1\nhas_government = democratic\n" + _nb(CZ("sehir")), 0.4, "Cadde açılıyor, üstündeki evler bir yere gidiyor"),
       (_b("t45_sh_boru"), -0.5, "Mahalleye inen boru"), (_b("t45_sh_dolmus"), -0.3, "İşe vaktinde varan işçi"), (_b("t45_sh_muhur"), -0.4, "Muhtarı olan mahalle"), (_b("t45_rf_mahalle"), -0.4, "Haritaya giren sokaklar"), (_b(CZ("sehir")), -1, "Kurulan çözüm işliyor")]
hal = metin("Halsehir", (_b(BT), "§GBitti§!"), (vu(V, 65), "§RAğır§!"), (vu(V, 35), "§YSürüyor§!"), ("", "§GHafifledi§!"))
yol = metin("Yolsehir", (_b(CZ("sehir")), "§Gkuruldu§!"), ("", "§Ryok§!"))
kategori("t45_dr_sehir", "Dert: Şehrin Kenarı", f"1945'in defterinde yoktu. Köyde doğdu, kamyonla geldi, bir gecede çatısını kapattı. Şehirli ona misafir diyor, misafir ise bahçeye kavak dikti.\\n\\nHâli: {hal} ([?TUR.{V}|0])\\n\\n§YHer ay sebepler:§!" + dokum("Sehir", SEB) +
         f"\\n\\n50'nin üstünde istikrar aşınır, sandıkta hesabı senden sorulur.\\n\\n§YBitmesi için:§! sayı 20 ya da altı; su indi, dolmuş işliyor, mühür verildi; göçün ilk dalgası geçti (1954); bir büyük çözüm ({yol}); bu hâl 18 ay sürsün ([?TUR.{SAY}|0]/18).", oncelik=179, gorunur=(_b(AC_) + _nb(BT)).replace("\n", " ").strip())

ayda(_nb(AC_) + "date > 1948.6.1\nNOT = { has_war = yes }\n", bayrak(AC_) + f"set_variable = {{ {V} = 24 }}\ncountry_event = {{ id = t45.2340 days = 6 random_days = 20 }}\n")
for k, n, _ in SEB: ayda(SUR + k, ekle(V, n))
S_M.append(f"clamp_variable = {{ var = {V} min = 0 max = 100 }}")
BIT = va(V, 21) + _b(CZ("sehir")) + _b("t45_sh_boru") + _b("t45_sh_dolmus") + _b("t45_sh_muhur") + "date > 1954.1.1\n"
ayda(SUR + BIT, ekle(SAY, 1)); ayda(SUR + "NOT = {\n\tAND = {\n" + gir(BIT, 2) + "\n\t}\n}\n", f"set_variable = {{ {SAY} = 0 }}\n")
ayda(SUR + vu(SAY, 18), bayrak(BT) + "country_event = { id = t45.2348 days = 4 }\n")
ayda(SUR + vu(V, 50), "add_stability = -0.002\n")
fikir("t45_sehir_agir", "İki Şehir", "Asfaltın bittiği yerde bir şehir daha başlıyor. Haritada yok, sayımda var, sandıkta çok.", "generic_disjointed_gov", "stability_factor = -0.05\nconsumer_goods_factor = 0.03\nproduction_speed_buildings_factor = -0.05")
ayda(SUR + vu(V, 68) + "NOT = { has_idea = t45_sehir_agir }\n", "add_ideas = t45_sehir_agir\n"); ayda("OR = {\n\thas_country_flag = " + BT + "\n" + gir(va(V, 60)) + "\n}\n", fikir_sil("t45_sehir_agir"))

# Memleketin Hâli panosunun başı: talepler sürerken Sovyet Baskısı, kapanınca dönemin derdi
KPN = _b("t45_talep_kapandi")
UST_ = (metin("UstSov", (_nb("t45_talep_kapandi"), "Sovyet Baskısı: §Y[?TUR.t45_soviet|0]§! / 100\\n")) + metin("UstSehir", (SUR, "Şehrin Yükü: §Y[?TUR.t45_sehir|0]§! / 100\\n")),
        metin("UstSovAcik", (_nb("t45_talep_kapandi"), "\\n\\nBaskı 45'te sınır olayı, 65'te yığınak, 85'te ültimatom getirir. Batı'nın güveni 50'yi aşınca Moskova temkinli davranır, 75'i aşınca iyice."), ("", "\\n\\n§GMoskova'nın dosyası masadan kalktı.§!")))

# ---------------------------------------------------------------- Kararlar
sebep("sehir", "boru", "Tankerin Yerine Boru", "Mahalleye su haftada iki gün tankerle geliyor. Boru döşenecek. Belediyenin itirazı: kayıtlı olmayan eve kayıtlı su verilmez.", 60, borc(5), _nb("t45_sh_boru"), "", 240, bayrak("t45_sh_boru") + sehir(-3) + gecim(-3))
sebep("sehir", "dolmus", "Sekizinci Yolcu", "Kaçak çalışan eski Chevrolet'lere plaka, hat ve tarife. Şoför yedi kişilik ruhsatı okudu, sekizinciyi kucağa aldı. Otobüs şirketi dilekçe yazdı, memur dilekçeyi vermeye dolmuşla geldi.", 50, pp(-10), _nb("t45_sh_dolmus"), "", 180, bayrak("t45_sh_dolmus") + sehir(-2) + gecim(-2))
sebep("sehir", "muhur", "Muhtarlık Mührü", "Mahalleye ad, muhtar ve mühür. Mühürcü mahallenin adını sordu, on iki kişi on iki ad söyledi, hepsi geldikleri köyün adıydı.", 65, pp(-10), _nb("t45_sh_muhur"), "", 150, bayrak("t45_sh_muhur") + sehir(-3) + kurum(3) + rejim(0.02))
karar("t45_dr_sehir", "t45_ky_tapux", "Kolay Yol: Sandıktan Önce Tapu Sözü", "Meydanda söz verildi, alkış çatıya çıktı. Ertesi gece komşu tepeye de yetmiş ev kondu: söz onlara da verilmiş sayılır.\\n\\n§RKalıcı bir sebep bırakır.§!", 10, bayrak("t45_kolay_tapu") + sehir(-14) + pp(40) + "add_to_variable = { var = t45_kolay value = 1 }\n", _nb("t45_kolay_tapu") + _nb(CZ("sehir")), "", bir_kez=True, ai=0)
cozum("sehir", "arsa", "Arsa Evden Önce Gelsin", "Hazine'nin boş tepesi parsele bölünür, kura çekilir, ev sahibi taksitle öder. Ölçü mühendisi kazıkları çaktı; akşam biri kazığın yanına fidan dikmişti. (Ankara'da Yenimahalle 1949'da böyle başladı, çoğunu orta hâlliler aldı.)", 140, borc(6), sehir(-9) + ist(0.04) + bina(49, "infrastructure"), kosul("borc", 70, False), 540)
cozum("sehir", "sigorta", "Bordrodan Ev", "İşçinin sigorta primi kooperatifine kredi olur. Fabrika bacasını gören, dumanını görmeyen bir yer aranıyor. (Gerçekte 1950'de başladı, kooperatife girebilene yetti.)", 145, pp(-20), sehir(-8) + kurum(5) + gecim(-5) + pop("communism", -0.01), kosul("kurum", 30), 540)
cozum("sehir", "kasaba", "İş Kasabaya Gitsin", "Fabrika İstanbul'a değil Kayseri'ye, Maraş'a, Denizli'ye. Müdür gitmek istemedi, lojmanı görünce eşine telgraf çekti: “Bahçesi var, sinemasını da soruyorum.”", 165, borc(9), sehir(-9) + bina(346, "industrial_complex") + bina(344, "industrial_complex") + ist(0.03), "num_of_factories > 34\n", 600)

# ---------------------------------------------------------------- Açılış, bitiş, fatura
fikir("t45_bitti_ruh_sehir", "Aynı Şehir", "Son durak eskiden şehrin bittiği yerdi. Şimdi orada bir postane, bir sinema, iki berber var. Berberler küs.", "generic_pp_unity_bonus", "stability_factor = 0.06\nproduction_speed_buildings_factor = 0.06\nmonthly_population = 0.05")
O("t45.2340", "Haritada Olmayan Mahalle", "1948 yazı. Ankara'da belediye mühendisi haritayı açtı, pencereden karşı tepeye baktı, haritayı ters çevirdi. Tepede dört yüz ev var, haritada üzüm bağı. Evlerin duvarı kerpiç, çatısı yağ tenekesi. Bir kadın ip germiş, çamaşır asıyor. Köyden bu bahar gelmişler.\\n\\n§YŞehrin Kenarı§! derdi açıldı. Bunu Moskova değil, kendi köyün gönderdi." + K_, [
    ("Haritaya çiz.", sehir(-3) + kurum(2) + borc(1), 6), ("Hepsini yık.", sehir(-5) + ist(-0.04) + itibar(-2) + pop("democratic", 0.02), 4), ("Kışa kadar bekle, belki dönerler.", sehir(3) + pp(30), 7)], GOST, {
    "n": "Haziran 1948'de Ankara için bir kanun çıktı, kaçak yapılan evlerin bir kısmını tanıdı. Tahminler o yıl yirmi beş otuz bin gecekondu diyor. On iki yıl sonra iki yüz kırk bin.", "k": "Köye okul götürdük. Okuyan çocuk haritaya baktı, şehri buldu.", "m": "Gelen, kendi memleketinde muhacirdi.", "s": "Şehir onun emeğini gündüz istiyor, kendisini gece istemiyor."})
O("t45.2348", "Bitti: Son Durak", "Otobüsün son durağı tepeydi. Bu sabah hat iki durak daha uzadı. Biletçi yeni durağın adını bağırdı, sesi alışmamıştı. 1948'de çamaşır ipi geren kadın aynı yerde bekliyor, yanında lise çantalı bir torun. Biletçi sordu: “Nerelisin teyze?” Kadın ilk kez düşünmeden cevap verdi: “Buralı.”" + K_ + "\\n\\n§GBu dert bir daha gelmeyecek.§!", [
    ("Hattı bir durak daha uzat.", fikir_ekle("t45_bitti_ruh_sehir") + ist(0.05) + gecim(-4) + sonra(2349, 400), 7), ("Liseye laboratuvar.", fikir_ekle("t45_bitti_ruh_sehir") + itibar(5) + kurum(4) + sonra(2349, 400), 6)], OL, {"n": "Gerçekte bu soruya aynı cevabı veren kuşak çok sonra doğdu. Bir göçün bittiği gün, kimsenin nereli olduğunu anlatmak zorunda kalmadığı gündür."})
O("t45.2349", "Faturası: Kavak Ağaçları", "Gecekonduya dikilen kavaklar büyüdü, gölgesi şimdi apartmanın üstüne düşüyor. Müteahhit arsaya göz koydu, mahalle toplandı. Bir zamanlar evini yıktırmamak için çatıya çıkan adam, komşusunun evini yıkıp yerine altı kat yapmak istiyor. Komşusu çatıda." + K_, [
    ("Üç kat. Kavaklar kalsın.", kurum(3) + pp(-40) + ist(0.02), 7), ("Altı kat. Kavak da kereste.", borc(-3) + bina(797, "industrial_complex") + ist(-0.03), 5)], GOST, {"n": "Yoksulun savunduğu arsa değerlenince savunmanın dili değişir. Çatı aynı çatıdır, üstündeki adam da."})

# ---------------------------------------------------------------- Sebebi olunca gelen olaylar: yılda en çok iki kez, her biri bir kere
def gelir(no, kosul_, pay=30):
    ayda(SUR + _nb("t45_sh_ara") + _nb(f"t45_sh_o{no}") + kosul_, f"random = {{\n\tchance = {pay}\n\tset_country_flag = t45_sh_o{no}\n\tset_country_flag = {{ flag = t45_sh_ara days = 150 value = 1 }}\n\tcountry_event = {{ id = t45.{no} days = 3 random_days = 20 }}\n}}\n")
gelir(2341, "date > 1948.12.1\ndate < 1953.1.1\n")
O("t45.2341", "Çatı Kapandı mı?", "Gece on birde duvarlar, ikide kapı, dörtte çatı. Kural basit: sabaha çatısı kapanan eve mahkeme gerek, kapanmayana balta yeter. Saat beşte zabıta geldi, çatının bir köşesi açıktı. Komşular köşeye bir yorgan serdi. Zabıta yorgana baktı. Yorgan çatı mıdır?" + K_, [
    ("Yorgan çatıdır.", sehir(4) + ist(0.02) + kurum(-2), 6), ("Değildir.", sehir(-4) + ist(-0.03) + pop("democratic", 0.01), 5), ("Yorganı al, içindekine arsa göster.", sehir(-5) + borc(3) + pp(-30), 5)], GOST, {"n": "Bir gecede ev yapan adam kanunu bilir. Bir yılda arsa bulamayan belediye de bilir, o bekler."})
gelir(2342, "date > 1949.6.1\n" + _nb("t45_sh_boru"))
O("t45.2342", "Çeşme Sırası", "Mahallenin tek çeşmesinde altmış teneke sırada. Tenekeler bekliyor, sahipleri işte. Sıra tenekenin hakkı, buna kimse dokunmuyor. Bu sabah biri iki teneke koymuş. Kavga büyüdü, karakola gidildi. Komiser suyu sordu, geçen hafta karakolun da suyu kesilmiş." + K_, [
    ("İkinci çeşme. Bu hafta.", sehir(-4) + borc(2), 7), ("Komisere bir teneke.", sehir(3) + kurum(-1) + pp(20), 4), ("Hastalık çıkmadan kuyuları ölç.", sehir(-3) + pp(-35) + kurum(1), 5)], GOST, {"n": "Devletin olmadığı yerde düzen vardır: teneke sırası. Devlet geldiğinde ilk işi o sırayı bozmamak olmalı."})
gelir(2343, "date > 1950.9.1\n" + _nb("t45_sh_muhur"))
O("t45.2343", "Adressiz Mektup", "Postacının çantasında bir mektup: “Ankara'da kayalığın altında, Sivaslı Dursun'a.” Kayalığın altında yetmiş ev, on bir Dursun var, dördü Sivaslı. Postacı mektubu açtırmadı, zarfı okuttu. Dördü de el yazısını tanımadı, dördü de bir gece sakladı, belki kendisinedir diye." + K_, [
    ("Kapılara numara.", sehir(-4) + kurum(3) + pp(-25), 7), ("Dursunları karakola çağır.", ist(-0.01) + sehir(2), 3), ("Mahalleye bir posta kutusu.", sehir(-2) + borc(1), 5)], YAZ, {"n": "Adres, devletin insana verdiği ilk sözdür: seni bulurum. İnsan bunun iyi mi kötü mü olduğuna kapı çalınınca karar verir."})
gelir(2344, "date > 1951.3.1\n" + _nb("t45_sh_dolmus"))
O("t45.2344", "İlk Vardiya", "Fabrika düdüğü altıda. Mahalleden fabrikaya iki saat yürünüyor, otobüs tepeye çıkmıyor. Ustabaşı geç kalanların yevmiyesini kesti. Ertesi gün kimse geç kalmadı: kırk kişi fabrikanın duvarında uyumuş. Ustabaşı kimseyi uyandırmaya kıyamadı, düdüğü de çaldırmadı." + K_, [
    ("İlk otobüs beşte, tepeye.", sehir(-4) + borc(2) + gecim(-1), 7), ("Fabrika koğuş açsın.", sehir(-2) + gecim(-1) + pop("communism", 0.01), 4), ("Kesinti sürsün.", sehir(3) + gecim(2) + ist(-0.02) + pop("communism", 0.02), 3)], E_ + "generic_strike", {"s": "Yol da mesaidir. Patron onu ölçmez, çünkü ölçerse öder.", "n": "Şehrin büyüklüğü kilometreyle değil, işçinin uykusundan eksilen saatle ölçülür."})
gelir(2345, "date > 1953.8.1\ndate < 1957.1.1\n", 40)
O("t45.2345", "Son Af", "Yeni kanun masada. Bugüne kadar yapılanlar tanınacak, yarından sonra yapılanlar yıkılacak. Kâtip cetvelle bir çizgi çekti. O gece tepelerde çekiç sesi hiç susmadı; herkes çizginin doğru tarafına yetişiyor. Sabah sayım yapıldı, dün iki yüz olan ev üç yüz on." + K_, [
    ("Üç yüz onunu da say." + T, sehir(4) + ist(0.03) + pp(30), 9), ("Çizgiyle birlikte arsa da ver.", sehir(-7) + borc(5) + kurum(2), 5), ("İki yüz. Gerisine balta.", sehir(-4) + ist(-0.04) + kurum(1), 4)], MEC, {"n": "Temmuz 1953'te çıkan kanun o güne kadar yapılanı tanıdı, sonrasını yasakladı. Sonrası, öncesinden çok oldu. Her son af, sıradakinin ilanıdır."})
gelir(2346, "date > 1954.1.1\n" + vu(V, 40))
O("t45.2346", "Oy Deposu", "Mahalleye üç araba geldi, üçü de ayrı partiden. Biri çeşme, biri yol, biri tapu söyledi. Kahveci üçüne de aynı çayı, aynı bardakta verdi. Giderken sordular: kime verirsiniz? Kahveci tabelayı gösterdi: “Veresiye yoktur.”" + K_, [
    ("Çeşmeyi sandıktan önce aç, tabelasız.", sehir(-6) + borc(3) + kurum(2) + pp(-30), 5), ("Tabelası büyük olsun.", sehir(-3) + borc(3) + kurum(-3) + pp(50), 7), ("Veresiye yaz.", sehir(4) + pp(30) + ist(-0.02), 4)], P + "political_rally", {"n": "Gecekondu siyasete iki şey öğretti: söz ucuzdur, çeşme pahalı. Kahveci bunu çay parasından biliyordu."})
gelir(2347, "date > 1956.9.1\n" + vu(V, 30), 40)
O("t45.2347", "Açılan Cadde", "Geniş bir cadde için ip çekildi. İp bir fırının, bir mescidin, kırk evin içinden geçiyor. Fırıncı ipin altından eğilip ekmek çıkardı, mühendise de verdi. Mühendis ekmeği yerken ipi bir karış sağa aldı. Fırının yarısı kurtuldu, yarım fırın ekmek pişirmez." + K_, [
    ("Cadde düz gitsin." + T, sehir(6) + borc(4) + itibar(2) + bina(797, "infrastructure"), 9), ("Önce evler yapılsın, sonra cadde.", sehir(-6) + borc(6) + pp(-40), 5), ("İpi kaldır. Otobüs dar sokaktan da geçer.", sehir(-2) + pp(-20) + kurum(1), 4)], GOST, {"n": "1956'dan sonra İstanbul'da binlerce yapı istimlak edildi. Cadde haritada bir çizgidir, çizginin içinde oturanlar haritada yoktur.", "m": "Ecdadın mescidini yıkan çizginin rengi sorulmadı."})
ayda(SUR + vu(V, 78) + _nb("t45_sh_kriz"), "set_country_flag = { flag = t45_sh_kriz days = 1100 value = 1 }\ncountry_event = { id = t45.2350 days = 4 }\n")
O("t45.2350", "Damdakiler", "Yıkım ekibi üç kamyonla geldi. Kadınlar ve çocuklar damlarda oturuyor, erkekler aşağıda. Kimse taş atmadı. En yüksek damdaki kadın ekip başına seslendi: “Merdiveni getir, ineyim. İnince nereye gideceğim, onu da getir.” Ekip başı Ankara'yı aradı. Telefon sende." + K_, [
    ("Kamyonlar geri dönsün. Arsayla gelirler.", sehir(-14) + borc(8) + pp(-90) + ist(0.02), 6), ("Yık.", sehir(-9) + ist(-0.08) + itibar(-5) + kurum(-3) + pop("communism", 0.02) + pop("democratic", 0.02), 4), ("Meşgul çalsın.", sehir(5) + kurum(-4), 5)], PROT, {"n": "Dama çıkan kadınlar dönemin anlatılarında tekrar tekrar geçer. Ekiplerin yanında merdiven olurdu, adres olmazdı."})

# ---------------------------------------------------------------- Süreç: bir aile üç durakta
surec("kamyon", 2360, DUZ + _b(AC_) + _nb(BT) + "date > 1949.9.1\ndate < 1957.6.1\n", [
 ("Dört Yorgan", "Yozgat yolunda bir kamyon. Kasada dört yorgan, bir kazan, bir tavuk, beş kişi. Satılmış köyde yarıcıydı; bu yıl ağanın işini iki haftada bir makine bitirdi. Karısı Döne kazanın içine toprak koymuş, bir avuç. “Nane dikerim,” dedi. Şoför iki lira istedi, tavuğu aldı." + K_, [
   ("Köyüne iş bul: yol, baraj, şantiye.", borc(4) + gecim(-1) + pp(-20), 2, 5), ("Garda bir iş ve işçi bulma masası.", borc(1) + pp(-35), 2, 5), ("Herkes yolunu bulur." + T, pp(20) + sehir(2), -2, 10)], GOST, {
   "n": "Göç eden adam sayımda bir eksilir, bir artar. Aradaki kamyon hiçbir sütuna yazılmaz.", "s": "Makine ağanındı, boş kalan eller Satılmış'ın."}, 210),
 ("Nane", "Döne'nin nanesi tuttu. Ev iki göz, duvarı briket, kapısı eski bir apartmandan; kapıda hâlâ “Daire 6” yazıyor. Satılmış inşaatta amele, yaptığı dairelerin kaç odalı olduğunu akşam anlatıyor, çocuklar masal gibi dinliyor. En büyüğü Elif okula yazılacak. Müdür ikametgâh istedi." + K_, [
   ("İkametgâhsız da yaz.", kurum(2) + sehir(-2) + pp(-25), 3, 6), ("Mahalleye bir okul.", borc(4) + itibar(2) + sehir(-3), 3, 4), ("Evrak tamam olunca gelsin." + T, sehir(2) + pp(15), -2, 9)], YAZ, {
   "n": "Şehrin kapısında bekçi yoktur, evrak vardır. Evrakı isteyen de üç sene önce köyden gelmiştir."}, 260),
 ("Daire 6", "Satılmış iskeleden düştü, bacağı kırık. Sigortası var mı? Müteahhit cebinden elli lira çıkardı, ustabaşı on. Döne hesap yaptı: kiraya verecek oda yok, satacak tavuk yok, nane var. Elif okuldan gelip gazeteyi babasına okudu. Üçüncü sayfada bir ilan: gündelikçi aranıyor, apartman, Daire 6." + K_, [
   ("İnşaat işçisi de sigortalı sayılsın.", borc(3) + gecim(-2) + pp(-50) + kurum(2), 3, 4), ("Müteahhide ceza.", kurum(1) + pp(-20), 1, 5), ("Allah şifa versin." + T, pp(10) + ist(-0.01), -2, 9)], YAZ, {
   "n": "Bir şehri kimin yaptığı temel atma törenindeki resimden anlaşılmaz. Resmi çeken, iskeleye arkasını dönmüştür.", "s": "Yaptığı eve ancak temizliğe girebildi."}, 240)],
 [("Elif'in İmzası", "Elif öğretmen okuluna kabul edildi. Kâğıdı velisi imzalayacak; Satılmış parmağını uzattı, kız kalemi verdi, üç akşamdır çalışıyorlardı. İmza biraz sağa yattı, okunuyor. Döne naneyi kuruttu, yarısını kıza verdi, yarısını köye yolladı." + K_, [("Çerçevelet.", sehir(-8) + kurum(3) + ist(0.03) + miras("kamyon", "Sağa yatık imza", ist=0.01, arge=0.02)), ("Öğretmen olunca kendi mahallesine dönsün.", sehir(-10) + itibar(4) + pp(40))], OL, "Göçün hesabı ilk kuşakta çıkarılırsa zarardır. Hesabı ikinci kuşak yapar, o da okul bulabildiyse."),
  ("İkinci Göz", "Ev üç göz oldu. Satılmış'ın bacağı yağmurda ağrıyor, haber bülteninden önce biliyor. Elif bir dikiş atölyesinde; patronun defterini de o tutuyor, çünkü patron okuma bilmiyor." + K_, [("Akşam okulu açılsın.", borc(2) + sehir(-4) + kurum(1)), ("Atölyeye de sigorta.", gecim(-1) + sehir(-3) + pp(-20))], GOST, "Tarih çoğu zaman ne zafer ne felakettir. Bir göz oda eklenir, yağmur önceden bilinir."),
  ("Kazan", "Satılmış köye döndü, kamyon bu sefer boş gidiyordu, ucuz götürdü. Ağa işi olmadığını söyledi. İki ay sonra aynı kamyonla geri geldiler, kazan bu kez boş. Döne toprağı köyden almamış: “Oranınki tutmuyor artık.”" + K_, [("Garda bir masa aç. Geç de olsa.", borc(1) + sehir(-2) + pp(-20)), ("Kamyona vergi koy.", sehir(4) + pp(20) + ist(-0.02))], GOST, "İki yerde de yeri olmayan insana istatistik “nüfus hareketi” der. Hareket eden nüfus değil, Döne'dir.")],
 hal=[(_b("t45_sh_muhur"), 1), (_b(CZ("sehir")), 2), (vu(V, 65), -1)], esikler=(6, 1), dur=DUZ)
