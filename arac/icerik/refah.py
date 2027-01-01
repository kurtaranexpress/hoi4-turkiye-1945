"""Başarının doğurduğu zorluk: dertler çözüldükçe beklenti büyür. İyi oynayanın son yılları boş kalmasın; birikmiş siyasi güç harcanacak yer bulsun.
Gerçek zemini: 1950'lerin şehre göçü, üniversite kuşağı, düşen dünya fiyatları, 1961'de Almanya'ya işçi anlaşması (arastirma/11, 12)."""
from dsl import *
from icerik.temel import _b, _nb
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC, PROT
from icerik.duzen import sonra as _s
from icerik.surec import S_M, miras, kr
from icerik.dert import SIRA as DERTLER, B, vu, va, metin, dokum, OL, ekle
V = "t45_beklenti"; AC_ = _b("t45_refah_acik"); N_ = "t45_bitti_say"
def bek(n): return f"custom_effect_tooltip = {loc(f't45_bek_{chr(112) if n > 0 else chr(109)}{abs(n)}_tt', f'Beklenti: §{chr(82) if n > 0 else chr(71)}{n:+}§!')}\nhidden_effect = {{\n\tadd_to_variable = {{ var = {V} value = {n} }}\n\tclamp_variable = {{ var = {V} min = 0 max = 100 }}\n}}\n"
def ayda(k, e): S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n{gir(e)}\n}}")
PR = "mahalle universite isci isik halef".split()
SEB = [("", 0.7, "İnsan iyiye çabuk alışır"), (f"check_variable = {{ var = {N_} value = 6 compare = greater_than_or_equals }}\n", 0.3, "Çözülen dert unutulur, yerine yenisi istenir"),
       ("has_political_power > 400\n", 0.5, "Kullanmadığın güç göze batıyor"), ("has_political_power > 800\n", 0.7, "Herkes kasada ne olduğunu biliyor"), ("date > 1957.1.1\n", 0.3, "1945'i hatırlamayan bir kuşak"),
       (_b("t45_rf_mahalle"), -0.5, "Şehrin kenarında su ve okul"), (_b("t45_rf_universite"), -0.4, "Açık duran üniversite kapısı"), (_b("t45_rf_isci"), -0.4, "Gurbetten gelen havale"), (_b("t45_rf_isik"), -0.5, "Köyde yanan ampul"), (_b("t45_rf_halef"), -0.6, "Sıranın kendisine geleceğini bilen gençler"),
       (vu("t45_kurum", 75), -0.3, "Şikâyetin gideceği bir daire var"), (vu("t45_hard", 45), 0.5, "Pahalılık"), (vu("t45_borc", 60), 0.3, "Borcun faizi")]
hal = metin("Beklenti", (vu(V, 80), "§RSabırsız§!"), (vu(V, 50), "§YHomurdanıyor§!"), ("", "§GUmutlu§!"))
kategori("t45_refah", "Tok Evin Derdi", f"Büyük dertlerin çoğu geride kaldı. Kimse teşekkür etmedi, herkes sıradakini sordu. Bu, kötü bir haber değil; yalnız yorucu.\\n\\nBeklenti: §Y[?TUR.{V}|0]§! / 100 {hal}\\n\\n§YHer ay sebepler:§!" + dokum("Bek", SEB) +
         "\\n\\n60'ın üstünde siyasi güç ve istikrar aşınır, 90'da memleket sana hesap sorar. 20'nin altında üç büyük işle birlikte tutulursa bu dert de biter.", oncelik=190, gorunur=AC_.strip() + " " + _nb("t45_bitti_refah").strip())
S_M.append(f"set_variable = {{ {N_} = 0 }}"); [ayda(_b(B(d)), ekle(N_, 1)) for d in DERTLER]
ayda(vu(N_, 4) + "date > 1950.1.1\n" + _nb("t45_refah_acik") + _nb("t45_cunta"), bayrak("t45_refah_acik") + f"set_variable = {{ {V} = 30 }}\ncountry_event = {{ id = t45.990 days = 9 }}\n")
SUR = AC_ + _nb("t45_bitti_refah")
for k, n, _ in SEB: ayda(SUR + k, ekle(V, n))
S_M.append(f"clamp_variable = {{ var = {V} min = 0 max = 100 }}")
ayda(SUR + vu(V, 60), "add_political_power = -12\nadd_stability = -0.003\n")
ayda(SUR + vu(V, 90) + _nb("t45_rf_ara"), "set_country_flag = { flag = t45_rf_ara days = 900 value = 1 }\ncountry_event = { id = t45.998 days = 4 }\n")
say3 = "OR = {\n" + "".join("\tAND = {\n" + "".join(f"\t\thas_country_flag = t45_rf_{PR[i]}\n" for i in c) + "\t}\n" for c in __import__("itertools").combinations(range(5), 3)) + "}\n"
ayda(SUR + va(V, 20) + say3, bayrak("t45_bitti_refah") + "country_event = { id = t45.997 days = 5 }\n")
OLY = [991, 992, 993, 994, 995, 996]
ayda(SUR + _nb("t45_ara"), "random_list = {\n\t55 = { }\n" + "".join(f"\t12 = {{ modifier = {{ factor = 0 has_country_flag = t45_rf_o{i} }} country_event = {{ id = t45.{i} days = 5 random_days = 15 }} set_country_flag = t45_rf_o{i} set_country_flag = {{ flag = t45_ara days = 45 value = 1 }} }}\n" for i in OLY) + "}\n")

def is_(k, ad, acik, bedel, hemen, sonra_, gun=365, sart=""): karar("t45_refah", f"t45_rf_{k}", ad, acik, bedel, hemen, _nb(f"t45_rf_{k}"), sart, bir_kez=True, sure=gun, bitince=bayrak(f"t45_rf_{k}") + sonra_, ai=1)
is_("mahalle", "Yeni Mahalle", "Bir gecede konan evlere bir yılda su, lağım, okul. Belediye haritacısı sokakları çizdi, sokaklar çoktan oradaydı, o da altına imza attı.", 260, borc(6), bek(-16) + gecim(-6) + bina(797, "infrastructure"))
is_("universite", "Anadolu'da Üniversite", "Trabzon, İzmir, Erzurum. Rektör henüz yok, kantin var; talebeler derse kantinden başladı.", 240, borc(5), bek(-14) + kurum(4) + miras("rf_universite", "Kantinden başlayan üniversite", arge=0.04))
is_("isci", "Sözleşmeli Gurbet", "Almanya işçi istiyor. Giden, sözleşmeyle gitsin, sigortası olsun, dönüş bileti cebinde dursun. Kâğıdı okuyan ilk kişi annesiydi, o okuma bilmiyordu. (Gerçekte anlaşma Ekim 1961'de imzalandı.)", 200, "add_manpower = -30000\n", bek(-12) + borc(-9) + _s(999, 200), 300, "date > 1955.6.1\n")
is_("isik", "Köye Elektrik", "Direkler bir hizada dikiliyor, köyler bir hizada değil. Mühendis hattı eğdi. Kahvede ilk gece herkes ampule baktı, kimse okey oynamadı.", 320, borc(8), bek(-18) + gecim(-4) + bina(346, "infrastructure") + bina(350, "infrastructure") + miras("rf_isik", "Ampule bakan köy", yapi=0.03, sanayi=0.02), 450)
is_("halef", "Sırası Gelen", "Kürsüye senden sonra kimin çıkacağı konuşulmuyor; konuşulmadığı her yerde konuşuluyor. Usulü yaz: süre, seçim, devir. Kalemi verenin eli biraz ağır.", 400, pop("neutrality", -0.01) + subay(2), bek(-20) + kurum(8) + rejim(0.08), 270, kosul("kurum", 45))
karar("t45_refah", "t45_rf_kapi", "Açık Kapı Günü", "Haftada bir gün, randevusuz. İlk gelen bir şikâyet getirdi, ikincisi birincinin şikâyetini, üçüncüsü börek.", 120, bek(-7) + ist(0.01), "", "", tekrar=240)
karar("t45_refah", "t45_rf_senlik", "Bol Vaat", "Her mitingde bir fabrika. Temel taşları hazır, hepsi aynı taş, kamyonla geziyor.", 20, bek(-10) + borc(4) + kurum(-3) + "hidden_effect = { country_event = { id = t45.1999 days = 300 } }\n", "", "", tekrar=360)
OLAY.append(("t45.1999", f"country_event = {{\n\tid = t45.1999\n\thidden = yes\n\tis_triggered_only = yes\n\timmediate = {{\n\t\tif = {{\n\t\t\tlimit = {{\n{gir(SUR, 4)}\n\t\t\t}}\n\t\t\tadd_to_variable = {{ var = {V} value = 18 }}\n\t\t}}\n\t}}\n}}\n"))

O("t45.990", "Sıradaki?", "Bakanlar Kurulu'nda ilk kez acil dosya yok. Kâtip masaya boş bir dosya koydu, boş kalmasın diye içine bir kâğıt, kâğıda da “sıradaki” yazdı. Dışarıda bir kalabalık var, kızgın değil, aç değil. Bekliyor.\\n\\n§YTok Evin Derdi§! kararları açıldı. Çözülen dertlerin yerine beklenti geldi; onu siyasi güçle, büyük işlerle ve yerini bilerek karşılayacaksın.", [
    ("İçeri buyursunlar.", bek(-4) + pp(-40), 6), ("Önce bize bir teşekkür etsinler.", bek(6) + pp(60), 4)], MEC, {"n": "İnsanlar en kötü zamanda değil, iyileşmenin yavaşladığı zamanda sabırsızlanır. Tocqueville bunu 1789'a bakarak yazmıştı; Ankara'dan da görünüyor."})
O("t45.991", "Bir Gecelik Ev", "Zeytinburnu'nda bir gecede kırk ev çıktı. Yıkım ekibi sabah geldi, ekip başı evlerden birinde kendi halasını buldu. Hala çay koydu, yıkım kararını da okuttu, bir kelimesini beğenmedi. (Sahne kurgudur, semt değil.)", [
    ("Tapu ver, yerine plan iste.", bek(-7) + borc(3) + kurum(2), 5), ("Yık.", bek(9) + ist(-0.03) + kurum(1), 4), ("Seçime kadar görme.", bek(-2) + kurum(-4) + pp(40), 6)], GOST, {"n": "Gecekondu konut politikasının yokluğunda halkın yazdığı konut politikasıdır. İmlâsı bozuk, maddeleri açıktır."})
O("t45.992", "Kırk Altı Doğumlular", "Lise kompozisyonu, konu: “En büyük sıkıntımız.” Bir talebe futbol sahası yazdı, biri motosiklet. Hiçbiri ekmek yazmamış. Öğretmen kâğıtları okurken ağladı; talebeler notların düşük geleceğini sandı." + " (Sahne kurgudur.)", [
    ("Sahayı yap.", bek(-6) + borc(1) + ist(0.02), 6), ("Karneyi müfredata koy.", bek(3) + kurum(1), 4), ("Motosikleti yerli yapalım.", borc(4) + bek(-3) + bina(355, "industrial_complex"), 3)], YAZ, {"n": "Bir siyasetin başarısı, çocukların onun çözdüğü derdi bilmemesidir. Bu yüzden başarı oy getirmez."})
O("t45.993", "Kantinde Anayasa", "Üniversite kantininde bir masa anayasayı tartışıyor, yan masa da o masayı. Çaylar veresiye. Kantinci dışarıda bekleyen sivil memura sordu: “Siz hangi masadansınız?” Memur cebine baktı, bozuk parası yoktu, o da veresiye içti." + " (Sahne kurgudur.)", [
    ("Masaları Meclis'e çağır, dinle.", bek(-9) + kurum(3) + pp(-60), 5), ("Kantini kapat.", bek(12) + kurum(-4) + itibar(-3), 3), ("Veresiyeyi devlet ödesin.", bek(-3) + borc(1), 5)], MEC, {"n": "1960 baharında kantinler gerçekten kapatıldı, sokak açıldı. Kantinde oturan talebe, yürüyen talebeden daha ucuzdur.", "s": "Çay veresiyeydi, fikir peşin."})
O("t45.994", "Fazla Buğday", "Hasat rekor, fiyat yerde. Köylü yirmi yıl yağmur için dua etti, yağdı; şimdi komşusunun tarlasına da yağdığını görüyor. Ofisin ambarı dolu, kapıda kamyonlar, kamyonların içinde uyuyan adamlar.", [
    ("Farkı öde, un fabrikası kur.", borc(6) + bek(-6) + bina(346, "industrial_complex"), 4), ("Sat, kaça olursa.", borc(-4) + gecim(5) + bek(6), 5), ("Bir kısmını aç komşuya gönder.", itibar(8) + borc(3) + bek(1), 3)], PROT, {"n": "Kıtlıkla mücadelenin bin yıllık usulü vardır. Bollukla mücadele yeni iştir, ustası azdır."})
O("t45.995", "Vitrindeki Kutu", "Beyoğlu'nda bir vitrinde cam yüzlü bir kutu: televizyon. Yayın haftada bir akşam, üniversiteden. Vitrinin önünde altmış kişi kar yağışını seyrediyor; kar değilmiş, yayın yokmuş." + " (Sahne kurgudur; Teknik Üniversite'nin deneme yayınları 1952'de başladı.)", [
    ("Haftada iki akşam olsun.", borc(3) + itibar(4) + bek(-4), 5), ("Lüks. Ampul bitmedi.", bek(4) + pp(20), 5)], GOST, {"n": "İhtiyaç ile istek arasındaki sınır, vitrinin camıdır. Cam her sene incelir."})
O("t45.996", "Emekli Kahramanlar", "Senin mücadele arkadaşların kahvede oturuyor. Hepsi haklı, hepsi yorgun, hepsi bir genel müdürlük istiyor. Ocaktaki çocuk hepsine aynı çayı verdi, biri bunu hakaret saydı." + " (Sahne kurgudur.)", [
    ("Çay devletten, müdürlük imtihandan.", kurum(5) + pp(-70) + bek(-3), 4), ("Üç müdürlük bul.", kurum(-6) + pp(60) + bek(5), 6), ("Hatıralarını yazdır, bastır.", itibar(4) + borc(1), 4)], GOST, {"n": "Her zaferin bir de emekli sandığı olur. Bütçesi yapılmazsa kendi kendine yapılır."})
O("t45.999", "Anahtarı Komşuda Ev", "Köyde on bir ev boş, anahtarları aynı komşuda. Postacı artık mektup değil havale getiriyor. Bir çocuk babasını resimden tanıyor; resim şapkalı, çocuk şapkalı her adama bakıyor." + " (Sahne kurgudur.)", [
    ("Havaleyle köye atölye: ortağı gidenler olsun.", borc(-2) + bek(-5) + bina(346, "industrial_complex"), 4), ("İzinli dönüşe indirimli tren.", borc(2) + ist(0.03), 5), ("Havale gelsin yeter.", borc(-5) + gecim(3) + bek(4), 5)], GOST, {"n": "Giden işçi döviz bilançosunda bir artıdır. Köyün bilançosunda iki sütun vardır, biri boştur."})
O("t45.998", "Tok Evin Kavgası", "Kalabalık bu kez dağılmadı. Pankartta ekmek yok, toprak yok; tek kelime var: “Yetmez.” Vali neyin yetmediğini sordu. Cevap uzun sürdü, akşam oldu, vali sandalye istedi, kalabalık da.", [
    ("Otur, sonuna kadar dinle. Yarısını yap.", bek(-35) + borc(8) + pp(-150), 6), ("Erken seçim. Sandık konuşsun.", bek(-45) + rejim(0.05) + kurum(4) + pp(-250) + ist(-0.02), 4, vu("t45_kurum", 50)), ("Jandarma.", bek(-20) + kurum(-9) + ist(-0.07) + itibar(-8) + subay(6), 3)], PROT, {"n": "Ayaklanmaların çoğu sofranın boş olduğu yılda değil, sofraya oturup tabağın küçültüldüğü yılda çıkar."})
O("t45.997", "Sıradan Bir Salı", "Bugün önemli bir şey olmadı. Gazeteler birinci sayfaya bir kediyi koydu. Belediye otobüsü iki dakika geç geldi, şikâyet edildi, şikâyet cevaplandı. Bir talebe defterine senin adını yazdı, yanına soru işareti koydu: “Başbakan mıydı?”\\n\\n§GTok Evin Derdi bitti.§! Memleket bundan sonra da bir şey isteyecek. Ama artık kimden, hangi kapıdan, hangi sırayla isteyeceğini biliyor.", [
    ("Evet, başbakandı.", ist(0.05) + kurum(5) + miras("refah_iyi", "Sıradan bir salı", ist=0.04, pp=0.05), 5), ("Kedinin adı neymiş?", ist(0.06) + itibar(5) + miras("refah_iyi", "Sıradan bir salı", ist=0.05, arge=0.03), 5)], OL, {"n": "Tarih kitapları olaylı günleri yazar. Siyasetin gayesi, tarihçiyi işsiz bırakan günlerdir."})
