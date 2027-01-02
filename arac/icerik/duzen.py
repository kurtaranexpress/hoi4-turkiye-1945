"""Ortak iskelet: kurumlar, borç, kültürel ağırlık, dünyadaki yer ve bitmeyen sınavlar (1945-62).

İlke: terazi kararla kayar, kurum yılla kurulur. Terazi kurumların önüne geçerse 'Kabuk Demokrasi' doğar.
Ülkenin dünyadaki yerini en zayıf ayağı belirler. Ülküye ulaşmak oyunu bitirmez, yeni sınav açar.
Kurgu olan her sahne ya ülküden sonradır ya da oyuncunun seçimine bağlıdır."""
import dsl
from dsl import *
from icerik.temel import _DEM, _NKOM, _NFAS, _BAR, _b, _nb
from icerik.odaklar import iktidar, parti
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC, PROT, INONU
DP = _DEM + _b("t45_bayar_secildi")
U = "OR = {\n\thas_country_flag = t45_utopya\n\thas_country_flag = t45_bes_bitti\n}\n"  # ülkü ya da beş dert: iki türlü de yeni sınav başlar
def rj(op, v): return f"power_balance_value = {{ id = t45_rejim value {op} {v} }}\n"
def ksil(f): return f"clr_country_flag = {f}\n"
def sonra(i, g): return f"hidden_effect = {{ country_event = {{ id = t45.{i} days = {g} }} }}\n"

# ---------------------------------------------------------------- Ruhlar
fikir("t45_kabuk", "Kabuk Demokrasi", "Seçim var, sandık var, kürsü var. Hâkim telefonla atanıyor, radyo tek sesle konuşuyor. Kazanan kendini milletin tamamı sanıyor.\\n\\nRejim terazisi kurumların önüne geçtiği sürece kalır. Kolay Yol kararları bugün işe yarar, 1954'ten sonra faturası gelir. Çaresi daha çok hürriyet nutku değil, §YDüzen ve Yer§! kategorisindeki kurum adımlarıdır.", "generic_disjointed_gov", "political_power_factor = 0.1\nstability_factor = -0.08\ndemocratic_drift = -0.02\nresearch_speed_factor = -0.03")
fikir("t45_bolluk", "İyi Yağmur, İyi Fiyat", "Üç yıl üst üste yağmur yağdı, Kore'deki savaş buğdayın fiyatını yükseltti. Vitrinler dolu, kasadaki döviz azalıyor.", "generic_agrarian_reform", "consumer_goods_factor = -0.06\nproduction_speed_buildings_factor = 0.1\nstability_factor = 0.04")
fikir("t45_istikrar_programi", "İstikrar Programı", "Alacaklılar kur, kredi ve bütçe için liste verdi. Kahve yine yok, ama limanda gemi var.", "generic_economic_crisis", "consumer_goods_factor = 0.05\nproduction_speed_buildings_factor = -0.15\nstability_factor = -0.05\ntrade_opinion_factor = 0.15")
fikir("t45_yipranma", "Yıpranan Ülkü", "Sözler aynı, söyleyenler yorgun. Ülküye varmak bir gündü, orada kalmak her gün.", "generic_disjointed_gov", "stability_factor = -0.07\npolitical_power_factor = -0.1")
YER = [
 ("Kenardaki Ülke", "Savaşa girmedi, galiplerin masasına da oturmadı. Haritada yeri önemli, toplantıda sandalyesi yok.", "generic_neglected_military", "trade_opinion_factor = -0.05", "Batı'nın güveni 40 ya da Moskova'yla anlaşma"),
 ("Kapı Bekçisi", "Önemi coğrafyasından. Ordusu sayılıyor, fikri sorulmuyor.\\n\\nYükü: bekçiye kapıdan başka iş verilmez.", "generic_fortify_the_borders", "army_core_defence_factor = 0.05\ntrade_opinion_factor = 0.05", "30'dan çok fabrika, Kurumlar 30, Kültürel Ağırlık 25"),
 ("Ambar ve Atölye", "Buğday, krom, dokuma ve ilk montaj hatları. Mal satıyor, henüz fikir satmıyor.\\n\\nYükü: köyden şehre her ay yeni gelenler.", "generic_agrarian_society", "trade_opinion_factor = 0.1\nproduction_speed_buildings_factor = 0.05", "40'tan çok fabrika, Kurumlar 50, Kültürel Ağırlık 45, Dış Borç 65'ten düşük"),
 ("Sözü Dinlenen Komşu", "Bir bunalımda önce Ankara aranıyor. Öğrenci geliyor, gazete dışarıda okunuyor.\\n\\nYükü: komşunun derdi artık senin derdin, büyükler de bundan hoşlanmıyor.", "generic_flexible_foreign_policy", "political_power_factor = 0.1\ntrade_opinion_factor = 0.15\nresearch_speed_factor = 0.04", "52'den çok fabrika, Kurumlar 68, Kültürel Ağırlık 65, Dış Borç 45'ten düşük"),
 ("Orta Boy Devlet", "Büyük değil, kimsenin küçüğü de değil. Hayır dediğinde sebebi soruluyor.\\n\\nYükü: refah gören halk daha fazlasını ister, haklıdır.", "generic_pp_unity_bonus", "political_power_factor = 0.15\ntrade_opinion_factor = 0.25\nresearch_speed_factor = 0.08\nstability_factor = 0.05", "")]
for i, (a, d, r, m, _) in enumerate(YER): fikir(f"t45_yer_{i}", a, d, r, m)
def vu(v, n): return var_ust(v, n)
YK = {1: "OR = {\n\t" + vu("t45_west", 40) + "\thas_country_flag = t45_sovyet_anlasma\n\thas_country_flag = t45_utopya\n}\n",
      2: "num_of_factories > 30\n" + vu("t45_kurum", 30) + vu("t45_itibar", 25),
      3: "num_of_factories > 40\n" + vu("t45_kurum", 50) + vu("t45_itibar", 45) + var_alt("t45_borc", 65),
      4: "num_of_factories > 52\n" + vu("t45_kurum", 68) + vu("t45_itibar", 65) + var_alt("t45_borc", 45)}

# ---------------------------------------------------------------- Aylık işleyiş
M = []
def eger(k, e): M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n{gir(e)}\n}}")
def ekle(v, n): return f"add_to_variable = {{ var = {v} value = {n} }}\n"
# Kurum kendiliğinden büyümez sayılır; kişiye bağlı düzen onu yer
eger("NOT = { has_idea = t45_kabuk }\n" + rj(">", -0.15), ekle("t45_kurum", 0.15))
eger("has_idea = t45_sansur", ekle("t45_kurum", -0.2))
eger(rj("<", -0.7), ekle("t45_kurum", -0.15))
eger("has_country_flag = t45_cunta", ekle("t45_kurum", -0.4))
eger("has_civil_war = yes", ekle("t45_kurum", -1) + ekle("t45_borc", 0.5))
# Borç
eger("has_idea = t45_marshall", ekle("t45_borc", 0.2))
eger("has_idea = t45_bolluk", ekle("t45_borc", 0.7) + ekle("t45_hard", -0.5))
eger("date > 1954.6.1", ekle("t45_hard", 0.5))
eger(vu("t45_borc", 50), ekle("t45_hard", 0.3))
eger(vu("t45_borc", 75), ekle("t45_hard", 0.4) + ekle("t45_west", -0.3))
eger("has_idea = t45_istikrar_programi", ekle("t45_borc", -1) + ekle("t45_hard", 0.3))
# Kabuk
KABUK = ("OR = {\n\tAND = {\n\t\t" + rj(">", 0.15).strip() + "\n\t\t" + var_alt("t45_kurum", 22).strip() + "\n\t}\n\tAND = {\n\t\t" + rj(">", 0.4).strip() + "\n\t\t" + var_alt("t45_kurum", 42).strip() +
         "\n\t}\n\tAND = {\n\t\t" + rj(">", 0.7).strip() + "\n\t\t" + var_alt("t45_kurum", 60).strip() + "\n\t}\n}\n")
eger(KABUK + "NOT = { has_idea = t45_kabuk }", "add_ideas = t45_kabuk\n")
eger("has_idea = t45_kabuk\nNOT = {\n" + gir(KABUK) + "\n}", "remove_ideas = t45_kabuk\n")
eger("date > 1954.8.1\n" + vu("t45_kolay", 3), ekle("t45_subay", 0.4) + ekle("t45_hard", 0.3) + ekle("t45_kurum", -0.15))
eger("has_idea = t45_kabuk", "add_power_balance_value = { id = t45_rejim value = -0.015 }\n" + ekle("t45_subay", 0.5) + ekle("t45_kurum", -0.1))
# Yer
M.append("set_variable = { t45_yer = 0 }")
for i in YK: eger(vu("t45_yer", i - 1) + YK[i], f"set_variable = {{ t45_yer = {i} }}\n")
for i in range(5):
    eger(f"check_variable = {{ var = t45_yer value = {i} compare = equals }}\nNOT = {{ has_idea = t45_yer_{i} }}", "".join(fikir_sil(f"t45_yer_{j}") for j in range(5) if j != i) + f"add_ideas = t45_yer_{i}\n")
eger(vu("t45_yer", 2), ekle("t45_hard", 0.2))
eger(vu("t45_yer", 3) + "NOT = { has_global_flag = t45_sscb_dagildi }", ekle("t45_soviet", 0.3))
eger(vu("t45_yer", 3), ekle("t45_west", -0.2))
eger(vu("t45_yer", 4), ekle("t45_hard", 0.3))
M.append("\n".join(f"clamp_variable = {{ var = {v} min = 0 max = 100 }}" for v in ("t45_kurum", "t45_borc", "t45_itibar", "t45_hard", "t45_west", "t45_soviet", "t45_subay")))
def esik(k, f, no, gun): eger(k + f"NOT = {{ has_country_flag = {f} }}", f"set_country_flag = {{ flag = {f} days = {gun} value = 1 }}\ncountry_event = {{ id = t45.{no} days = 3 }}\n")
for i in (2, 3, 4): esik(vu("t45_yer", i), f"t45_f_yer{i}", 420 + i, 9000)
esik(DP + "has_idea = t45_kabuk\n" + "NOT = { has_country_flag = t45_utopya }\n", "t45_f_baston", 401, 9000)
esik(DP + "has_idea = t45_kabuk\ndate > 1955.5.1\n", "t45_f_ispat", 402, 900)
esik("has_war_with = SOV\nNOT = { has_government = communism }\nNOT = { has_global_flag = t45_sscb_dagildi }\n", "t45_f_karshukumeti", 480, 1500)
esik(vu("t45_borc", 55) + "date > 1954.6.1\nNOT = { has_government = communism }\n", "t45_f_kahve", 488, 9000)
esik(DP + "has_idea = t45_sansur\ndate > 1959.12.1\n", "t45_f_kim", 489, 9000)
esik(vu("t45_borc", 78) + "NOT = { has_idea = t45_istikrar_programi }\n", "t45_f_borc", 403, 1100)
SIFIRLA = "NOT = { has_country_flag = t45_f_sinav }\nNOT = { has_country_flag = t45_f_ertesi_bekle }\n" + U
# Ülküden sonra: önce o ülkünün kendi sınavı, sonra dönüp duran ortak sınavlar
UT = "aydinlanma demokrat mukaddes turan sosyalist devlet demirag basyucelik kultur halkcum kafkas cephane sessiz tacli dogu yetim gurbuz senato nobet onyedi cozulme dostkomsu tito".split()
eger(U + "NOT = { has_country_flag = t45_ertesi_basladi }", bayrak("t45_ertesi_basladi") + "set_country_flag = { flag = t45_f_ertesi_bekle days = 210 value = 1 }\n")
for n, u in enumerate(UT):
    eger(SIFIRLA + f"has_idea = t45_utopya_{u}\nNOT = {{ has_country_flag = t45_ertesi_tamam }}\nhas_country_flag = t45_ertesi_basladi", bayrak("t45_ertesi_tamam") + f"set_country_flag = {{ flag = t45_f_sinav days = 240 value = 1 }}\ncountry_event = {{ id = t45.{430 + n} days = 5 }}\n")
ORTAK = range(455, 463)
eger(SIFIRLA + "NOT = { has_country_flag = t45_utopya }\nNOT = { has_country_flag = t45_ertesi_tamam }\nhas_country_flag = t45_ertesi_basladi", bayrak("t45_ertesi_tamam"))
eger(SIFIRLA + "has_country_flag = t45_ertesi_tamam", "set_country_flag = { flag = t45_f_sinav days = 240 value = 1 }\nrandom_list = {\n" + "\n".join(
    f"\t10 = {{\n\t\tmodifier = {{ factor = 0 has_country_flag = t45_s{n} }}\n\t\tset_country_flag = {{ flag = t45_s{n} days = 1500 value = 1 }}\n\t\tcountry_event = {{ id = t45.{n} days = 4 }}\n\t}}" for n in ORTAK) + "\n}\n")
yaz("common/scripted_effects/t45_duzen.txt", "# Kurum, borç, dünyadaki yer ve ülkü sonrası sınavlar\nt45_duzen_ay = {\n" + gir("\n".join(M)) + "\n}\n")

# ---------------------------------------------------------------- Kararlar: dört merdiven
kategori("t45_duzen", "Düzen ve Yer", "Kurumlar: §Y[?TUR.t45_kurum|0]§! / 100\\nDış Borç: §Y[?TUR.t45_borc|0]§! / 100\\nKültürel Ağırlık: §Y[?TUR.t45_itibar|0]§! / 100\\n\\nDünyadaki yerini en zayıf ayağın belirler.\\n" +
         "".join(f"§Y{YER[i + 1][0]}:§! {YER[i][4]}\\n" for i in range(4)) +
         "\\nHürriyet bir günde ilan edilir, kurum yılda bir basamak çıkar. Terazi kurumların önüne geçerse §RKabuk Demokrasi§! doğar: serbest seçim için 42, çoğulculuk için 60 kurum gerekir. Borç 50'den sonra pahalılık, 78'de alacaklı getirir.", oncelik=190)
def merdiven(on, basamaklar):
    onceki = ""
    for k, ad, acik, bedel, gun, hemen, sonuc, sart in basamaklar:
        f = f"t45_d_{k}"
        karar("t45_duzen", "t45_dz_" + k, ad, acik, bedel, hemen, f"NOT = {{ has_country_flag = {f} }}\n" + (_b(onceki) if onceki else ""), sart, bir_kez=True, sure=gun, bitince=bayrak(f) + sonuc, ai=3)
        onceki = f
merdiven("kurum", [
 ("hakim", "Hâkimin Koltuğu", "Hâkim, kararından sonra da aynı şehirde otursun. Tayin emri dosyası kilitlendi, anahtar Bakan'dan alındı. Bakan anahtarı üç kez sordu.", 50, 210, ist(-0.01), kurum(9) + rejim(0.04), ""),
 ("memur", "Partisiz Memur", "Valinin yakasından parti rozeti çıktı, yerinde iki iğne deliği kaldı. Kaymakam kongreye gitmedi, ilk kez pazar günü çocuklarını gördü.", 60, 240, pp(-20), kurum(9) + rejim(0.06) + subay(-5), "NOT = { has_idea = t45_hileli_sandik }"),
 ("universite", "Kürsüye Dokunma", "Profesörü senato alır, senato çıkarır. Rektör bir telefonu cevapsız bıraktı, elleri titredi, telefon bir daha çalmadı.", 65, 270, "", kurum(9) + itibar(5), kosul("kurum", 28)),
 ("sendika", "Grev Hakkı, Radyo Saati", "İki kanun aynı gün. İşçi durabilir, muhalefet radyoda konuşabilir. İlk muhalefet konuşması yedi dakika sürdü, beşi teşekkürdü.", 75, 300, gecim(3) + subay(8), kurum(10) + rejim(0.08) + bati(3), kosul("kurum", 38) + "NOT = { has_idea = t45_sansur }"),
 ("yuksek", "Kanunu Yargılayan Mahkeme", "On beş kişi, meclisin yaptığını bozabilecek. Meclis bunu kendi eliyle kurdu, kendine rağmen. (Gerçekte 1961 Anayasası'yla kurulacaktı.)", 100, 330, pp(-40), kurum(13) + rejim(0.1) + bati(4) + subay(-10), kosul("kurum", 50) + rj(">", 0)),
 ("nispi", "Kazanan Her Şeyi Alamaz", "Oyların yarısıyla sandalyelerin yarısı. İktidar kendi sırasını kendi eliyle sökecek. Marangoz sordu: “Emin misiniz?” (Gerçekte 1961 seçiminde uygulandı.)", 120, 240, pp(-60), kurum(10) + rejim(0.06) + subay(-6) + ist(0.04), kosul("kurum", 60) + "has_government = democratic")])
merdiven("iktisat", [
 ("seker", "Şeker, Çimento, Dokuma", "Önce en çok yenen, en çok örülen, en çok giyilen. Pancar tarlasının yanına baca dikildi. Köylü bacaya şapkasını çıkardı, sonra güldü.", 55, 240, borc(5), bina(346, "industrial_complex") + gecim(-5), ""),
 ("yol", "Kamyonun Girdiği Köy", "Demiryolu devletindi, kamyon kimin parası varsa onun. Domates ilk kez çürümeden şehre vardı, köyün delikanlısı da.", 60, 210, borc(6), bina(49, "infrastructure") + bina(344, "infrastructure") + gecim(-5), ""),
 ("plan", "Plan Dairesi", "Beş iktisatçı, bir cetvel, bir hesap makinesi. İlk raporlarının ilk cümlesi: “Her istenen yapılırsa hiçbiri bitmez.” (Gerçekte 1960'ta kurulacaktı.)", 70, 180, "", borc(-8) + kurum(5) + gecim(-2), kosul("kurum", 30)),
 ("montaj", "Sandıktan Çıkan Kamyon", "Parçalar Detroit'ten, somunlar Bursa'dan. Usta somunu sıkarken parçayı da ezberliyor. Seneye birini kendi dökecek.", 80, 300, borc(9), bina(340, "industrial_complex") + bina(347, "industrial_complex") + gecim(-4), "has_country_flag = t45_d_plan"),
 ("makine", "Makine Yapan Makine", "Kasırga gibi bir açılış bekleniyordu. Torna çalıştı, çıkardığı ilk parça başka bir torna için bir dişliydi. Gazeteciler haberin nerede olduğunu sordu.", 110, 365, borc(10), bina(347, "industrial_complex", 2) + bina(797, "arms_factory") + itibar(8) + gecim(-4), "num_of_factories > 36\n" + kosul("borc", 70, False))])
merdiven("kultur", [
 ("arsiv", "Kitap Postası", "Tercüme Bürosu'nun klasikleri, köy türkülerinin plakları, üç yüz kiloluk bir kamyon. Şoför Sofokles'i Yozgatlı sanıyor; okuyunca da fikrini değiştirmedi.", 45, 210, "", itibar(10) + ist(0.02), ""),
 ("sahne", "Turneye Çıkan Orkestra", "Atina, Kahire, Viyana. Programda Erkin'in Köçekçe'si, bir de zeybek. Viyana'da bir adam ikincisini tekrar istedi, notası yoktu.", 60, 240, "", itibar(11) + bati(3), ""),
 ("burs", "Şam'dan Gelen Öğrenci", "Yüz burs: Bağdat'tan, Kâbil'den, Karaçi'den, Trablus'tan. Yurtta dört dil konuşuluyor, kavga tek dilde: çay mı kahve mi.", 65, 300, borc(2), itibar(12) + varsa("IRQ", opinyon("IRQ", "t45_yardim")) + varsa("SYR", opinyon("SYR", "t45_yardim")) + varsa("AFG", opinyon("AFG", "t45_yardim")), "has_country_flag = t45_d_universite"),
 ("film", "Altyazılı", "Bir Türk filmi yabancı bir salonda, altında onların harfleri. Susulan yerde altyazı da sustu. Salon anladı.", 80, 330, "", itibar(14) + bati(3) + ist(0.03), kosul("kurum", 40) + "NOT = { has_idea = t45_sansur }")])
KASA_KARAR = []
for k, ad, acik, bedel, etki, sart, tek in [
 ("borc_al", "Bir Kredi Daha", "Faiz satırı küçük puntoyla yazılmış. Bakan gözlüğünü evde unutmuş.", 15, borc(13) + gecim(-10) + bina(343, "infrastructure"), kosul("borc", 78, False) + kosul("bati", 30), 240),
 ("borc_ode", "Krom ve Tütün Gemisi", "Gemi dolu gitti. Dönüşte ambarda bir makbuz, kahvede kahve yok.", 40, borc(-9) + gecim(4), kosul("borc", 15), 200),
 ("kemer", "Resmî Arabaları Sat", "On dört müdür otobüse bindi. Şoförler otobüste de önde oturdu.", 45, borc(-5) + kurum(1) + gecim(-1), kosul("borc", 25), 365)]:
    KASA_KARAR.append(("t45_dz_" + k, ad, acik, bedel, etki, sart, tek))   # icerik/baris.py Hazine kartına koyar

# ---------------------------------------------------------------- Kabuk, borç, yer
O("t45.401", "Bastonun Ucu", "Yeni Cumhurbaşkanı trenden indi. Partiler üstü olması beklenen makamda, elinde üstünde parti arması olan bastonu, kalabalığa sırayla gösteriyor: şuraya fabrika, buraya köprü, sana kredi. Her işaretten sonra alkış. Yaşlı bir köylü bastonun ucunu takip etti; en son kendisine döndü, telaşlandı.\\n\\nAkşam kompartımanda Başbakan gazeteleri okuyor. İnsanlar onu sahiden seviyor. Kendini liberal biliyor, altında da sahiden imzalar var: af, ithalat serbestisi, ezan. Bir muharrir fabrikanın yerini sormuş. Kenarına not düştü: “Kim bu?”", [
    ("“Kim bu” sorusunu sil. Sorusuna cevap yaz.", kurum(6) + rejim(0.04) + pp(-40) + ist(0.02), 4), ("Muharriri bulun. (Tarihî gidiş)", kurum(-5) + rejim(-0.08) + pp(40) + pop("democratic", 0.02) + subay(5), 10), ("Cumhurbaşkanı partiden istifa etsin.", kurum(8) + rejim(0.06) + pp(-90) + pop("democratic", -0.02), 2)], GOST, {
    "n": "Tek partinin okulunda yetişenler tek partiyi sandıkta yendi. Bayar kurucu kadrodan eski bir başbakandı, Menderes'i meclise tek parti sokmuştu. Rakibi yenmek bir gecede oldu. Alışkanlığın seçimi yapılmadı.",
    "k": "Bize diktatör dediler. Koltuğumuza oturunca yastığını bile değiştirmediler.",
    "m": "Milletin yüzüne bakan ilk başvekil buydu. Yüzüne bakmak yetti sandı, kusuru orada aranmalı.",
    "s": "Bastonun ucu fabrikayı gösteriyor, sapı kimde? Sendika sordu, cevabı polis getirdi.",
    "t": "Kürsüde millet, kapıda polis. Kapıdakini tanıyoruz, 1944'te de oydu."})
O("t45.402", "İspat Hakkı", "Kanun açık: bakanı yolsuzlukla suçlayan gazeteci ceza alır. Yazdığını belgeyle ispat edebilir mi? Hayır, belge göstermesine izin yok. 1955'te on dokuz milletvekili bu hakkı istediği için partisinden koptu. Gazeteci dosyasını koltuğunun altında adliyeye götürdü, mübaşir dosyaya emanet fişi kesti.", [
    ("İspat hakkını tanı.", kurum(9) + rejim(0.06) + bati(3) + pp(-70) + bayrak("t45_fren_ispat"), 4), ("On dokuzları ihraç et. (Tarihî gidiş)", kurum(-7) + rejim(-0.08) + pp(50) + pop("democratic", -0.03) + subay(6), 10)], MEC, {
    "n": "On dokuzlar muhalif değildi, aynı partinin adamlarıydı. Bir iktidarın sertleştiği, önce kendi sırasından duyulur."})
O("t45.403", "Alacaklılar Koridorda", "Merkez Bankası'nda döviz tükendi. Limanda bir tanker bekliyor: kaptan peşin istiyor. Hastanede röntgen filmi yok, köyde traktörün lastiği. Koridorda altı ülkenin alacaklısı oturuyor, kahve istediler. Kahve de ithal.", [
    ("Listeyi imzala: kur, kredi, bütçe. (Ağustos 1958'de böyle oldu)", sureli("t45_istikrar_programi", 720) + borc(-18) + bati(6) + gecim(10) + ist(-0.05), 10), ("Ödemeyi durdur.", borc(-35) + bati(-22) + gecim(14) + sd(0.04) + itibar(-10), 3),
    ("Plan Dairesi'nin raporunu masaya koy, takvimi biz yazalım.", borc(-25) + gecim(6) + kurum(4) + pp(-60), 9, "has_country_flag = t45_d_plan"), ("Moskova'dan kredi sor.", borc(-15) + sov(-8) + bati(-15) + gecim(-3), 2, _BAR + "date > 1953.6.1")], MEC, {
    "n": "1950'lerin refahı üç iyi yağmur, bir uzak savaş ve bir miktar krediydi. Üçü de başkasının elindeydi.",
    "s": "Kalkınma dediler, taksidi bize kaldı."})
O("t45.422", "Ambarın Anahtarı", "Ticaret ataşeleri Ankara'da ev arıyor. Türkiye artık mal satan bir ülke. Aynı hafta Haydarpaşa'da sekiz bin kişi indi, hepsinin yorganı sırtında. Şehir onları saymadı, fırıncı saydı.", [("Fabrika yanına ev de yap.", gecim(-4) + borc(4) + ist(0.03), 8), ("Kârı makineye yatır.", bina(797, "industrial_complex") + gecim(5), 7)], P + "upheaval_celebration", {"n": "Yükselen ülkeler fakirliği bitirmez, yerini değiştirir. Köyde görünmüyordu, şehirde görünüyor."})
O("t45.423", "Gece Yarısı Telefonu", "Telefon iki kez çaldı. Şam ile Bağdat anlaşamıyor, ikisi de Ankara'ya soruyor. Dışişleri nöbetçisi aynı kâğıda iki ayrı başlık attı. Sabah Washington da aradı: niye önce bize sorulmadı?", [("Arabuluculuk et.", itibar(6) + bati(-5) + pp(-40), 8), ("Washington'a havale et.", bati(6) + itibar(-6), 6)], P + "inonu_diplomacy", {"n": "Küçükken sözünü kimse dinlemez, büyüyünce söz söylediğine kızarlar. Dışişlerinin iki mevsimi vardır."})
O("t45.424", "Sebebi Soruldu", "Ankara bir toplantıda hayır dedi. Kimse bağırmadı. İngiliz delege kâğıdını çevirdi, sebebini sordu, not aldı. Türk delege eve mektup yazdı, bu cümleyi iki kez yazdı: not aldı.\\n\\nMektup eve geldiğinde karısı elektrik faturasını gösterdi.", [("İkisini de öde.", ist(0.08) + pp(120) + itibar(4), 10)], MEC, {"n": "Büyük devlet olmak bir ülkü değildir, bir faturadır. Orta boy olmak daha zor: fatura aynı, mazeret yok."})

# ---------------------------------------------------------------- Takvim 1950-61
O("t45.404", "Yağmur", "1950 güzü. Yağmur tam gününde yağdı. Kore'deki savaş yüzünden buğday pahalı, satan kazanıyor. İthalat serbest: vitrinde naylon çorap, buzdolabı, dolmakalem. Merkez Bankası'nda bir memur döviz sütununu kurşun kalemle yazıyor, silmesi kolay olsun diye.", [
    ("Vitrinleri doldur. (Tarihî)", sureli("t45_bolluk", 1260) + gecim(-6), 10), ("Yarısını kasaya koy.", sureli("t45_bolluk", 720) + borc(-10) + ist(-0.02) + pp(-20), 4), ("Dövizi makineye ver.", bina(346, "industrial_complex") + bina(340, "industrial_complex") + gecim(3) + ist(-0.03), 4)], P + "upheaval_celebration", {
    "n": "İyi yıllarda gelen para, kötü yılların nasıl geçeceğini belirler. İyi yıllarda bunu söyleyen memur sevilmez."})
O("t45.405", "Yağmur Gelmedi", "1954 yazı. Harman yerinde duran yok. Birkaç yıl önce buğday satan ülke bu kış buğday soruyor. Yağmur duasına parti il başkanı da geldi, şapkasını çıkarmadı, sonra çıkardı.", [
    ("Silo yaptıysak şimdi aç.", gecim(3) + ist(0.03), 9, "OR = { has_country_flag = t45_d_plan has_country_flag = t45_d_seker has_country_flag = t45_silo }"), ("Amerikan buğdayı iste. (Tarihî)", gecim(4) + borc(9) + bati(3), 10), ("Köylünün borcunu sil.", gecim(6) + borc(5) + ist(0.05), 5), ("Fiyat artıranı hapse at.", gecim(9) + kurum(-4) + rejim(-0.04), 4)], PROT, {
    "n": "Mucizenin bir kısmı traktördü, bir kısmı hava durumu. Hangisinin ne kadar olduğu kuraklıkta anlaşıldı."})
O("t45.406", "Ceza Alan Şehir", "Kırşehir 1954 seçiminde Osman Bölükbaşı'na oy verdi. Birkaç hafta sonra kanun çıktı: Kırşehir artık il değil, ilçe. Vali konağında perdeler söküldü. Terzi, levhayı yazan adama sordu: “Küçük mü yazayım?” Yazıcı cevap verdi: “Aynı yaz. Geri gelir.”", [
    ("Kanunu imzala. (Tarihî)", bayrak("t45_kirsehir_ilce") + kurum(-10) + rejim(-0.1) + pp(60) + ist(-0.03) + subay(4), 10), ("Hiçbir şehir oyundan ötürü cezalandırılmaz.", kurum(8) + rejim(0.06) + pp(-50) + ist(0.03), 4)], MEC, {
    "n": "Kırşehir 1957'de yeniden il oldu. Levhanın sahibi haklı çıktı. Arada geçen üç yıl kimsenin nüfus cüzdanından silinmedi.",
    "k": "Tek parti seçim çaldı, doğrudur. Şehir çalmak yeni bir buluştur.", "m": "Millet iradesi dediler. Milletin o kısmı da oradaydı."})
AGIR = "if = {\n\tlimit = { has_country_flag = t45_izin_salon has_country_flag = t45_izin_meydan has_country_flag = t45_izin_bekle }\n" + gir(ist(-0.04) + itibar(-6) + gecim(3) + dsl._g("azinlik", 12)) + "\n}\n"
O("t45.407", "6 Eylül, Akşam", "1955. Radyo, Selanik'te Atatürk'ün doğduğu evin bombalandığını duyurdu. Bir akşam gazetesi ikinci baskı yaptı. Taksim'de kalabalık toplandı; ellerinde levye var, adres listesi var. Beyoğlu'nda kumaş topları caddeye serilmiş, üstünde yürüyorlar. Bir Rum terzinin dükkânında kapıyı komşusu tutuyor: bakkal Hasan, “burası benim” diye bağırıyor.\\n\\nRumların, Ermenilerin ve Yahudilerin binlerce dükkânı, evi, onlarca kilisesi kırılıyor. Polis bakıyor.", [
    ("Listeyi elinde tutanları tutukla, kışlayı şimdi çıkar.", dsl._g("azinlik", 8) + bati(-6) + itibar(-6) + pp(-80) + ist(-0.04), 3, kosul("kurum", 45)),
    ("Emri komşusunu koruyan subaylara ver. Albay Reşat Mater gibi.", dsl._g("azinlik", 12) + bati(-10) + itibar(-10) + ist(-0.06) + pp(-40) + gecim(4) + sonra(408, 6), 4),
    ("Gece yarısı sıkıyönetim. (Tarihî)", dsl._g("azinlik", 18) + kurum(-8) + bati(-14) + ist(-0.08) + fikir_ekle("t45_sansur") + itibar(-15) + gecim(6) + varsa("GRE", opinyon("GRE", "t45_dusmanlik")) + AGIR + sonra(408, 6), 10)], PROT, {
    "n": "Bu bir öfke patlaması olarak anlatıldı. Patlamaların adres listesi olmaz. Yassıada mahkemesi 1961'de hükümetin sorumluluğuna karar verdi; olayın nasıl örgütlendiği hâlâ tartışılıyor, örgütlü olduğu değil.",
    "k": "Atatürk'ün evini bahane edip Atatürk'ün yurttaşını soydular.",
    "m": "Komşunun malı haramdır. O gece bunu bilen de çoktu, bağıran az.",
    "s": "Ertesi gün bizi tutukladılar. Alışkınız, suç kimde bulunmazsa bizde bulunur.",
    "t": "Kıbrıs'ı seven Beyoğlu'nda kumaş çiğnemez. Türklüğü böyle öğrenenler bizden değildir."})
O("t45.408", "Tasnif", "Cadde hâlâ toplanıyor. Kaldırımda çırak kumaşları renklerine göre ayırıyor, kimin olduğunu kimse bilmiyor. Hükümet suçluyu açıkladı: komünistler. Aziz Nesin, Kemal Tahir ve arkadaşları birkaç gün içinde tutuklandı; o gece evlerindeydiler.\\n\\nTerzi, bakkal Hasan'a anahtarı verdi. “Atina'ya mı?” “Şimdilik.” Hasan anahtarı çekmeceye koydu, üstüne isim yazdı.", [
    ("Dosya kapansın. (Tarihî)", kurum(-5) + bati(-3) + ist(-0.03) + gecim(3), 10), ("Gerçek sorumluları yargıla, zararı tam öde.", dsl._g("azinlik", -6) + kurum(8) + rejim(0.05) + bati(8) + itibar(6) + borc(5) + pp(-100) + pop("fascism", -0.02), 3), ("Meclis soruştursun, bakan istifa etsin.", kurum(4) + bati(4) + pp(-50), 5)], YAZ, {
    "n": "1955'i izleyen yıllarda İstanbul'un Rumları azaldı, 1964 sürgünüyle çok azaldı. Şehir bir gecede bir şey kaybetmez; bir gecede gitmeye karar verir."})
O("t45.409", "İki Kriz, Bir Hafta", "Kasım 1956. Budapeşte'de Sovyet tankları, Port Said'de İngiliz ve Fransız paraşütçüleri. Aynı hafta. Dışişlerinde iki telgraf yan yana: birine lanet yazmak kolay, öteki müttefikten. Genç kâtip ikisine de aynı kelimeyi yazdı, müsteşar birini sildi.", [
    ("İkisine de aynı kelime.", itibar(9) + bati(-6) + sov(3) + varsa("EGY", opinyon("EGY", "t45_yardim")), 5), ("Yalnız Budapeşte'ye.", bati(5) + itibar(-5) + sov(3), 10), ("Yalnız Süveyş'e.", bati(-9) + sov(-4) + itibar(3), 2)], P + "inonu_diplomacy", {
    "n": "İlke, dostuna uyguladığın gün ilke olur. Öncesine dış politika denir.", "s": "Budapeşte'de işçi konseyleri kurulmuştu. Tank işçi devletinden geldi. Bunu yazmamız uzun sürdü."})
O("t45.410", "Güneydeki Tümenler", "1957 güzü. Suriye Moskova'dan silah alıyor, Ankara sınıra tümen yığdı, Kruşçev gazetecilere Türkiye'yi adıyla andı: savaş çıkarsa bir gün dayanamazmış. Sınırdaki er, tel örgünün öbür yanındaki dayısının oğluyla sigara değişiyor.", [
    ("Tümenleri geri çek.", sov(-6) + bati(-4) + itibar(4) + varsa("SYR", opinyon("SYR", "t45_yardim")), 6), ("Kalsınlar. (Tarihî)", sov(10) + bati(6) + gecim(4) + sd(0.03) + varsa("SYR", opinyon("SYR", "t45_gerginlik")), 10)], P + "turkish_soldiers")
O("t45.411", "1957 Sandığı", "27 Ekim 1957. Muhalefet partilerinin seçimde birleşmesi kanunla yasaklandı. Radyo sandıklar kapanmadan sonuç vermeye başladı. İktidar oyların yarısından azını aldı, sandalyelerin üçte ikisinden fazlasını. Gaziantep'te insanlar kutuların peşinden koştu.", [
    ("Kazandık. Gerisi teferruat. (Tarihî)", kurum(-6) + rejim(-0.06) + ist(-0.05) + subay(8) + pop("democratic", -0.03), 10), ("Nispi temsil getir, sonraki seçimi erkene al.", kurum(10) + rejim(0.08) + pp(-90) + subay(-8) + ist(0.04) + bayrak("t45_erken_secim"), 4)], E_ + "election_vote", {
    "n": "Aynı seçim kanunu 1950'de CHP'yi vurmuştu. Herkes kanunun kötülüğünü kaybettiği akşam keşfetti.",
    "k": "Kanunu biz yazdık, onlar kullandı. Adalet böyle dönüp dolaşır."})
O("t45.412", "Radyoda İsim Listesi", "Vatan Cephesi kuruldu. Radyo her akşam katılanların adını okuyor. Ölmüş dedesinin adını duyan var, üç kez katılan var. Muhabir bir köyün tamamının katıldığını duydu, gitti: köy yok, çeşme var.", [
    ("Çeşmeyi de yazın. (Tarihî)", kurum(-6) + rejim(-0.06) + pp(40) + subay(6) + ist(-0.03), 10), ("Yayını kes. Radyo herkesin.", kurum(7) + rejim(0.05) + pp(-40), 4)], E_ + "journalists_speech", {
    "n": "Yüzde elliyi alan taraf herkesi istedi. Kalanı düşman sayınca cephe gerekti."})
O("t45.413", "Bağdat'tan Gelmeyen Uçak", "14 Temmuz 1958. Ankara ve İstanbul'da Bağdat Paktı toplantısı için hazırlık var. Karşılama heyeti havaalanında, çelenk hazır. Kral Faysal'ın uçağı gelmedi. Öğlen Bağdat radyosunu açtılar: cumhuriyet. Başbakan uzun süre çelenge baktı. Protokol müdürü sessizce kurdeleyi çözdü.", [
    ("Yeni hükümeti tanı.", itibar(3) + bati(-2) + varsa("IRQ", opinyon("IRQ", "t45_yardim")), 9), ("Müdahale edelim diye Washington'ı ara.", bati(3) + sov(8) + itibar(-6) + varsa("IRQ", opinyon("IRQ", "t45_gerginlik")), 5), ("Kendi subaylarının maaşına bak.", subay(-14) + gecim(2) + borc(3) + bayrak("t45_fren_kisla"), 5)], P + "turkish_soldiers", {
    "n": "Bağdat'taki darbe Ankara'da iki türlü okundu. Hükümet komşuyu düşündü, yüzbaşılar takvimi."})
O("t45.414", "Sis", "17 Şubat 1959. Kıbrıs antlaşmalarına giden uçak Gatwick yakınında sise düştü. Yolcuların çoğu öldü, Başbakan yürüyerek çıktı. Ankara'da garda muhalefet lideri de karşılamaya geldi; eli sıkıldı. Kurbanlar kesildi. O gece iki parti de birbirine bir gün izin verdi.", [
    ("İzni uzat. Yarın da konuş.", kurum(9) + rejim(0.06) + ist(0.06) + subay(-10) + pp(-40), 4), ("Bu bir işarettir, seçilmişlik işareti. (Tarihî gidiş)", kurum(-4) + ist(0.04) + pp(60) + pop("democratic", 0.03), 10)], P + "upheaval_celebration", {
    "n": "Ölümden dönen siyasetçi iki ders çıkarabilir: vaktim az ya da vaktim kutsal. İkincisi daha yaygındır.",
    "m": "O gün herkes ağladı. Ağlayanların iki yıl sonra nereye baktığını kimse sormadı."})
loc("t45_gec_tt", "Subaylar bu adımı, son yıllarda atılan başka adımlar varsa ciddiye alır: §Yispat hakkı, kışlanın derdi, adil sandık§!. En az ikisi gerekir. Yoksa karar geç kalmıştır.")
def gec(s, secim, darbe):
    """Son ayda geri adım yalnız eski frenlerden en az ikisi varsa tutar."""
    f = ["t45_fren_ispat", "t45_fren_kisla", "t45_erken_secim"]
    k = "".join(f"\tAND = {{ has_country_flag = {a} has_country_flag = {b} }}\n" for a, b in ((f[0], f[1]), (f[0], f[2]), (f[1], f[2])))
    return "custom_effect_tooltip = t45_gec_tt\nif = {\n\tlimit = {\n\t\tOR = {\n" + gir(k, 2) + "\n\t\t}\n\t}\n" + gir(subay(-s) + ist(0.05) + sonra(419, secim)) + "\n\telse = {\n" + gir(sonra(417, darbe), 2) + "\n\t}\n}\n"
O("t45.415", "On Beş Milletvekili", "18 Nisan 1960. Meclis, muhalefeti ve basını soruşturmak için on beş üyeli komisyon kurdu. Üyelerin hepsi iktidardan. Komisyon gazete kapatabilir, evrak toplayabilir, tutuklayabilir: savcı da o, hâkim de. İnönü kürsüde: “Sizi ben de kurtaramam.” Zabıt kâtibi cümleyi yazdı, kalemin ucu kırıldı.", [
    ("Komisyon çalışsın. (Tarihî)", kurum(-14) + rejim(-0.15) + subay(22) + bati(-5) + ist(-0.08) + sonra(2060, 12), 10), ("Kanunu geri çek, seçime git.", kurum(12) + rejim(0.12) + pp(-100) + gec(20, 75, 39), 4)], MEC, {
    "n": "Bir iktidar soruşturmayı da yargıyı da eline alınca güvende olmaz, tek adreste toplanmış olur.",
    "k": "Peker 1947'de sizi kapatmak istemişti, İnönü durdurmuştu. Bu kez durduracak bir İnönü aranıyor, o da muhalefette."})
O("t45.2060", "Hocanın Cevabı", "30 Nisan 1960. Talebeler sokakta. Köşke bir anayasa hocası çağrıldı: Ali Fuat Başgil. Sen cevabı biliyordun, doğrulatmak istiyordun. Hoca duymak istediğin cümlenin yarısını söyledi: komisyon kurulabilir. Sonra öteki yarısını: bu yetkilerle olmaz, anayasaya aykırı. Salonda herkes birinci yarıyı not aldı. (Cevap onun hatıratındandır, salondakiler değil.)", [
    ("İkinci yarıyı da yaz. Yetki geri alınsın, seçim ilan edilsin.", kurum(11) + rejim(0.1) + pp(-120) + subay(-4) + gec(16, 70, 34), 4), ("Komisyon kalsın, yetkisi daralsın.", kurum(3) + rejim(0.02) + subay(-5) + pp(-50) + sonra(416, 5), 4), ("Teşekkür et. Kapıya kadar da geçir. (Tarihî)", pp(20) + subay(4) + sonra(416, 5), 10)], MEC, {
    "n": "Bir hocayı çağırıp dinlememek, hiç çağırmamaktan kötüdür: artık bilmediğini söyleyemezsin.",
    "m": "Hoca bizdendi. Sözünü dinleselerdi, memleketin başına gelen gelmeyecekti belki.", "k": "Anayasayı okuyan biri vardı. Okutacak biri yoktu."})
O("t45.416", "555K", "5 Mayıs 1960, saat 17.00, Kızılay. Parola elden ele dolaştı: beşinci ayın beşinde saat beşte Kızılay'da. Birkaç gün önce İstanbul'da polis kurşunu öğrenci Turan Emeksiz'i öldürdü. Başbakan arabasından indi, kalabalığın içine yürüdü. Anlatılana göre yakasını tutan gence ne istediğini sordu, “Hürriyet” cevabını aldı. Bir düğmesi kopmuştu. Kimse yere bakmadı.", [
    ("Düğmeyi bul, seçim tarihini açıkla.", rejim(0.08) + kurum(5) + pp(-80) + gec(12, 60, 22), 4), ("Sıkıyönetim komutanına daha çok yetki. (Tarihî)", rejim(-0.06) + subay(15) + sonra(417, 22), 10)], PROT, {
    "n": "Sokakta beliren parola hızlı yayılır, çünkü gazeteler yasaktır. Sansür kulağı büyütür."})
O("t45.417", "27 Mayıs, Sabah Dört", "Radyodaki albay metni okuyor: Alparslan Türkeş. Silahlı kuvvetler idareyi ele aldı, kardeş kavgası önlenecek. Harbiyeliler Çankaya kapısında, çoğu yirmi yaşında. Bayar tabancasına uzandı, elinden aldılar. Menderes Kütahya yolunda durduruldu. Sokakta bazıları bayrak asıyor, bazıları perdeyi çekiyor. Aynı apartmanda.", [
    ("Silahlı Kuvvetler yönetime el koymuştur. (Tarihî)", "set_politics = { ruling_party = neutrality elections_allowed = no }\n" + bayrak("t45_cunta") + bayrak("t45_darbe60") + ksil("t45_bayar_secildi") + rejim(-0.3) + kurum(-10) + ist(-0.05) + fikir_ekle("t45_sansur") + subay(-40) + sonra(465, 6) + sonra(466, 153) + sonra(467, 170), 10, var_ust("t45_subay", 45)),
    ("Kışla kapısında duran albay yok. Kimse çıkmadı.", ist(0.05) + sonra(419, 90), 10, "NOT = {\n\t" + var_ust("t45_subay", 45) + "}\n"),
    ("Radyoevine yürü. Seçilmiş hükümet teslim olmaz.", "start_civil_war = { ideology = neutrality size = 0.45 }\n" + ist(-0.2) + sd(0.05), 1, var_ust("t45_subay", 45))], E_ + "journalists_speech", {
    "n": "27 Mayıs hem bir baskıya son verdi hem bir kapı açtı. O kapıdan sonra da geçtiler. İkisi aynı sabahın işidir.",
    "k": "Genç subaylar anayasayı kurtardığına inandı. Kurtarılan anayasa bir gün kurtarıcısından korunmak isteyecek.",
    "m": "Milletin getirdiğini millet götürmedi. Bu cümle çok uzun yaşayacak.",
    "s": "Kutladık. Kutlarken kapının hangi yana açıldığına bakmadık.", "t": "Radyodaki sesi tabutluktan tanıyoruz."})
O("t45.418", "Yassıada", "Eylül 1961. On bir ayı aşan duruşmalar bitti. On beş idam kararı, üçü onaylandı: Fatin Rüştü Zorlu, Hasan Polatkan, Adnan Menderes. İsmet İnönü, infazı durdurun diye mektup yazdı. Mektup Ankara'da. İnfaz İmralı'da. Aradaki deniz bir saatlik.", [
    ("Mektubu oku. Kimse asılmayacak.", kurum(14) + rejim(0.2) + bati(8) + ist(0.08) + subay(10) + sonra(419, 30), 5), ("Hüküm yerine gelsin. (Tarihî)", kurum(-6) + bati(-8) + ist(-0.1) + pop("democratic", 0.1) + sonra(419, 30), 10)], MEC, {
    "n": "Üç kişi asıldı ve rakipleri bu yüzden onlarla hesaplaşamadı. İdam, siyasetçinin dosyasını kapatmaz, dondurur.",
    "m": "İpi çekenler unutuldu. Çekilenler mahalle adı oldu.", "k": "Baskıyı eleştirdik, doğruydu. İpi de eleştirmeliydik, erken.",
    "s": "Bir gün o iskele bizim çocuklar için de kurulur. Kurulan iskele boş durmaz."})
O("t45.419", "Aynı Sandık", "Sandık yine masada. Mahalledeki ilkokul, aynı sınıf, aynı gıcırdayan kapı. Sandık başkanı bu kez partisiz bir hâkim. 1946'da dayak yiyen müşahit bugün görevli; sandığı açtı, içini herkese gösterdi, boş. “İyice bakın,” dedi.", [
    ("Sayım açık. Kim kazanırsa.", "if = {\n\tlimit = { has_country_flag = t45_secim_61 }\n" + gir(sonra(420, 9)) + "\n}\nset_politics = { ruling_party = democratic elections_allowed = yes }\n" + ksil("t45_cunta") + fikir_sil("t45_sansur") + rejim(0.25) + kurum(6) + bati(5) + ist(0.06), 10)], E_ + "election_vote", {
    "n": "Demokrasi sandığın dolması değil, açılmadan önce boş olduğunun gösterilmesidir."})

# ---------------------------------------------------------------- Her ülkünün ertesi sabahı (kurgu)
IYI, KOTU = lambda *e: "".join(e), lambda: sureli("t45_yipranma", 420)
R_ = P + "political_rally"
for n, (bas, met, sec, not_) in enumerate([
 ("Enstitülü Müfettiş", "Enstitünün ilk mezunu artık bakanlıkta müfettiş. Köye geldi, okulun damı akıyor. Köy imece için toplanmadı: “Zorunlu değil dedin.” Müfettiş kravatını gevşetti, merdiveni kendisi tuttu. Aşağıdan biri seslendi: “Çekiç de lazım mı?”", [("Lazım.", kurum(4) + ist(0.04) + pp(-40)), ("Kanunu geri getir, bir yıllığına.", kurum(-5) + bina(349, "infrastructure") + KOTU())], "Gönüllülük, zorlamadan yavaştır. Bir okul geç biter, bir nesil erken."),
 ("Kaybeden Parti", "Seçimi bu kez sen kaybettin. Kutular sayıldı, itiraz eden il başkanı sesini yükseltti, sonra alçalttı. Makam odasında çekmeceler boşaltılıyor. Yeni başbakan kapıda, içeri girmek için izin istedi. Kimden isteyeceğini bilemedi.", [("“Buyurun. Kalorifer biraz geç ısınır.”", kurum(10) + rejim(0.05) + itibar(5) + pop("democratic", -0.05)), ("Bir sayım daha iste.", kurum(-12) + rejim(-0.1) + KOTU())], "Ülküyü kurmak bir seçim kazanmaktı, korumak bir seçim kaybetmek."),
 ("Kimin Vicdanı?", "Vicdan hürriyeti kanunu herkes için yazıldı. Şimdi bir Alevi dedesi dilekçe verdi: cemevi. Arkasından Gedikpaşa'daki kilisenin papazı, çatı izni için. Memur iki dilekçeyi de aldı, hangi rafa koyacağını sordu. Kanunda raf yazmıyordu.", [("Aynı rafa.", kurum(7) + itibar(5) + ist(0.03) + pp(-60)), ("“Bu kanun onlar için değildi.”", kurum(-6) + ist(-0.05) + KOTU())], "Hürriyeti isterken azınlık gibi, dağıtırken çoğunluk gibi konuşmak yaygın bir aksandır."),
 ("Soy Kâğıdı", "Başvekâlet'ten bir albayın soy kâğıdı döndü: anneannesi Çerkes. Kafkas'ta iki madalyası var. Aynı gün kâtibin kâğıdı da döndü, kâtip bunu kimseye söylemedi, kalemini toplamaya başladı. Kâğıtları imzalayan müdür kendininkini en alta koymuş.", [("Kanunu yırt.", kurum(6) + itibar(6) + ist(0.05) + pop("fascism", -0.05)), ("Müdürün kâğıdını da aç.", ist(-0.1) + "add_manpower = -15000\n" + kurum(-6) + KOTU())], "Soy ölçen devlet önce düşmanı, sonra komşuyu, en son aynayı ölçer."),
 ("Kooperatifin Başkanı", "Halk Devleti'nin örnek kooperatifinde başkan yedi yıldır aynı. Kamyon ona ait değil, anahtar hep onda. Genç bir üye el kaldırdı: “Seçim ne zamandı?” Başkan deftere baktı. Defter de onda.", [("Anahtarı masaya koy.", kurum(8) + ist(0.04) + pp(-50)), ("Başkan tecrübelidir.", kurum(-6) + gecim(3) + KOTU())], "Mülkiyeti kaldırmak kolaydır. Anahtarı kimin taşıdığı sorusu kalır."),
 ("Herkes İyi", "Raporların hepsi iyi. Trakya'dan iyi, Erzurum'dan iyi. Başkan haritada bir köye iğne batırdı, telefon açtırdı. “Burası nasıl?” “İyi.” “Kiminle konuşuyorum?” “Burada kimse yok efendim, ben iyiyim.”", [("Bir gazeteye izin ver. Yalnız birine.", kurum(6) + rejim(0.1) + gecim(4)), ("Haritadaki iğneyi çıkar.", kurum(-5) + gecim(8) + KOTU())], "Sansür muhalifi susturur, sonra müfettişi. Sonunda yöneten, kendi yankısıyla yönetir."),
 ("Motorun Sahibi", "Nuri Demirağ'ın uçakları Bağdat'a uçuyor. Hissedarlar toplandı: Sivas hattı zarar ediyor, kapatılsın. Sivas onun doğduğu yer. Muhasebeci hattın altını kırmızıyla çizdi, kalemi ona uzattı.", [("Devlet hattın yarısını ödesin.", borc(6) + ist(0.04) + kurum(2)), ("Hattı kapat. Hesap hesaptır.", gecim(4) + borc(-4) + KOTU())], "Devletten kurtulan fabrika, hesaptan kurtulamaz. Sivas ikisine de pahalıdır."),
 ("Kurultay Susuyor", "Yüceler Kurultayı toplandı. Gündem: Başyüce'nin bir şiiri. Oybirliğiyle güzel bulundu. Kapatılan derginin eski mürettibi salonun çaycısı; bardakları toplarken şiirin bir kelimesini değiştirdi, kimse fark etmedi. Ya da etti.", [("Çaycıya sor: niye?", kurum(5) + rejim(0.08) + ist(0.02)), ("Oybirliği yeterli.", kurum(-8) + ist(-0.06) + KOTU())], "Susturulmanın ne olduğunu en iyi bilenler, susturmayı da en iyi bilir. Bilgi tarafsızdır."),
 ("İmla Kavgası", "Kültür Birliği'nin ortak dergisi basılamıyor: Bakü ile Ankara aynı kelimeyi iki türlü yazıyor. Dizgici iki harfi de döktü, sayfa taştı. Kazanlı şair araya girdi: “Okurken aynı ses.”", [("İki imlayı yan yana bas.", itibar(8) + kurum(3) + borc(2)), ("Ankara'nınkini bas.", itibar(-6) + ist(0.01) + KOTU())], "Birlik isteyenler önce alfabede kavga eder. Kavga ettiklerine göre aynı masadalar demektir."),
 ("Müsteşarın Kahvesi", "Moskova'dan gelen müsteşar artık Türkçe biliyor, kahvesini az şekerli içiyor. Kendi bakanı odasına girmeden ondan izin istiyor. Müsteşar buna hâlâ şaşırıyor, yine de “gir” diyor.", [("Bakan kapıyı çalmasın.", sov(10) + ist(0.05) + kurum(4)), ("Kahveyi bakan yapsın.", sov(-5) + ist(-0.06) + KOTU())], "Vesayet önce emirle başlar. Yerleştiğinde emre gerek kalmaz."),
 ("Beşinci Bayrak", "Kafkas Federasyonu'nun bayrak direği beşti. Bu sabah dört. Dağıstan delegesi bayrağını ütületmeye götürdüğünü söyledi. Bavulu da yanındaydı.", [("Ütüsünü bekle, koltuğunu boş tut.", kurum(6) + itibar(4) + pp(-50)), ("Jandarma yollayın, ütüye yardım etsin.", ist(-0.08) + sov(6) + KOTU())], "Birlikten ayrılma hakkını kullanmak isteyen ilk üye, birliğin adını da belirler: ortaklık mı, imparatorluk mu."),
 ("İade Edilen Sandık", "Karaçi'den bir sandık geri geldi. İçinde Sütlüce damgalı yüz tüfek, bir de not: “İki taraf da aynı tüfekle geldi. Ateş edemedik, arızalı sanıldı.” Nuri Paşa'nın eski ustası tüfekleri tek tek kontrol etti. Hepsi çalışıyordu.", [("Kime satıldığını yazan bir defter aç.", kurum(6) + itibar(4) + gecim(3)), ("Yeniden boya, başka yere yolla.", borc(-5) + itibar(-7) + KOTU())], "Silah satan, savaşa girmediğini söyler. Savaş ona uğrar, fatura getirir."),
 ("Şehzade Sırada", "Bir şehzade milletvekili olmak istiyor. Kanun engel değil, kimse hatırlamamış. Adaylık formunda “mesleği” satırı var. Uzun süre düşündü, “emekli” yazdı.", [("Formu kabul et, herkes gibi.", kurum(6) + ist(0.02) + rejim(0.03)), ("Kanun çıkar.", kurum(-3) + ist(-0.03) + KOTU())], "Affedilen bir aile, affın ne kadar sürdüğünü ilk istekte öğrenir."),
 ("Hükümdarın Kalemi", "Hükümdar önündeki kanunu ikinci kez okudu. İlk kez, anlamadığı değil beğenmediği için. Başbakan bekliyor. Kâtip masaya iki kalem koydu: biri imza için, öteki boş.", [("İmzalar. İmzalamak işidir.", kurum(8) + ist(0.03)), ("Bir not düşer. Yalnız bir not.", kurum(-8) + rejim(-0.1) + KOTU())], "Meşruti hükümdarlık, kullanılmayan bir kalemin adıdır. Bir kez yazınca başka bir şey olur."),
 ("Dörde Bir", "Topluluk oylaması: suyu Dicle'nin aşağısı istiyor, barajı Ankara. Dörde bir. Kahireli delege özür diler gibi baktı. Türk heyetinin en genci haritadaki eski vilayet adlarını sildi, yenilerini yazdı, silgi tozunu avucuna topladı.", [("Oya uy.", itibar(10) + kurum(6) + gecim(4)), ("Masadan kalk.", itibar(-12) + sd(0.05) + KOTU())], "Eski merkez için en zor eşitlik, azınlıkta kaldığı eşitliktir."),
 ("Büyüyen Yetim", "Kil masasındaki çocuk yirmi yaşında. Karabekir'in nişan defterinde adı var. Ustalık belgesini aldı, ilk işi bir kapıydı. Yurda gelip çilingirin odasını sordu: eski kapı içeriden açılmıyormuş, onu değiştirecek.", [("Anahtarı da değiştir.", kurum(7) + ist(0.05) + gecim(2)), ("Kapı kalsın, hatıradır.", ist(-0.02) + KOTU())], "Himaye, himaye edilen büyüdüğünde sınanır. Kapı o gün kimin için kilitliydi, anlaşılır."),
 ("Otuz Dört Numara", "Küçük çizmeler küçük geldi. Yeni sipariş otuz dört numaradan başlıyor. Kunduracı ölçü alırken bir çocuk ağladı, sıra dondu. Çavuş saatine baktı. Sonra yanlışlıkla mendilini düşürdü.", [("Mendili yerden kaldırma.", ist(0.05) + kurum(4) + sd(-0.03)), ("Kim ağladı?", sd(0.04) + ist(-0.06) + KOTU())], "Çocuktan asker yapan düzen, askerin çocuk olduğunu bir gün hatırlar. Genellikle geç."),
 ("Senato Dinleniyor", "İki meclis bir kanun için on bir aydır yazışıyor. Kanun yangın merdivenleri hakkında. Dün bir depo yandı, ölen olmadı. İki komisyon aynı anda ayağa kalktı, kapıda sıkıştı.", [("Yangın gibi işler için kısa yol aç.", kurum(7) + pp(40) + ist(0.02)), ("Usul usuldür.", gecim(4) + ist(-0.03) + KOTU())], "Yavaşlık zorbalığa karşı ilaçtır. İlacın dozunu hastalar yazmaz."),
 ("Nöbet Devri", "Kapıdaki er terhis oldu, yerine yenisi geldi. Devir sözünü bilmiyor: “Kimden alıyorum?” “Nöbetten.” “Kime vereceğim?” Çavuş talimatnameye baktı. O sayfa hiç basılmamış.", [("Sayfayı bas: sivile.", kurum(10) + rejim(0.25) + subay(8)), ("Talimat gelene kadar bekle.", kurum(-6) + subay(10) + KOTU())], "Geçici yönetimlerin en kalıcı cümlesi “düzen sağlanana kadar”dır. Düzenin ölçüsü de onlardadır."),
 ("Konsolosluk Kuyruğu", "Birlikten ayrılan ülke Moskova'ya konsolos gönderdi. Kapıda kuyruk: kamplardan dönmeyenlerin aileleri. Görevli listeyi aldı, kaç sayfa olduğunu sormadı. Öğlen paydosunda kapıyı kapatmadı.", [("Her isim için ayrı dosya aç.", itibar(6) + kurum(5) + sov(4)), ("İlişkiler yeni düzeldi. Sonra.", sov(-5) + ist(-0.05) + KOTU())], "Bağımsızlık geri alınır. İsimler tek tek aranır."),
 ("Kapı Yarım", "Çözülen Buz'un üçüncü kışı. Bir dergi kamp hatırası bastı, ikinci sayıda susturuldu, üçüncüde izin verildi. Yazı işleri müdürü her sabah önce pencereden bakıyor: dışarıda araba var mı, yok mu, bugün hangi gün.", [("Dördüncü sayıyı bas.", kurum(5) + itibar(5) + sov(6)), ("Hava raporunu bekle.", kurum(-3) + KOTU())], "Çözülme bir mevsimdir, iklim değil. Aradakiler farkı gazeteden anlar."),
 ("Hava Durumu", "Bir gazeteci kuzeyi eleştiren bir yazı getirdi. Yazı işleri müdürü çekmecesinden liste çıkardı: yazılamayacaklar. Listeyi kimse göndermemiş, müdür kendisi hazırlamış. Son maddeyi bu sabah eklemiş.", [("Yazıyı bas.", kurum(6) + itibar(5) + sov(9)), ("Listeye bir madde daha.", kurum(-5) + sov(-4) + KOTU())], "Komşusunu kızdırmamak için susan ülke bir süre sonra neye sustuğunu unutur. Finliler buna bir kelime buldu."),
 ("Ada", "Devrim kendi başına. Sofya'dan gelen mal kesildi, Batı'dan gelen kredi şartlı, içeride “Moskovacı” avı uzadı. Kampın adı “dinlenme tesisi”. Listede, müşavirlerin trenini uğurlayan çaycı da var: helalleşmiş.", [("Çaycıyı bırak, kampı kapat.", kurum(7) + rejim(0.08) + itibar(4) + bati(4)), ("Helallik de bir temastır.", kurum(-6) + ist(-0.05) + KOTU())], "Yugoslavya'nın Goli Otok adasında Moskovacı sayılan binlerce kişi tutuldu. Bağımsızlık her zaman hürriyet demek değildir."),
]):
    O(f"t45.{430 + n}", bas, met, [(sec[0][0], sec[0][1], 8), (sec[1][0], sec[1][1], 4)], [YAZ, R_, MEC][n % 3], {"n": not_})

# ---------------------------------------------------------------- Dönüp duran ortak sınavlar (ülküden sonra)
for no, bas, met, sec in [
 (455, "Kuraklık", "Kuyunun ipi bir kulaç uzatıldı. Ülkü, yağmur yağdırmıyor.", [("Ambarı aç.", borc(6) + gecim(2)), ("Herkes kendi kuyusuna.", gecim(12) + ist(-0.04))]),
 (456, "Afişi Bilmeyenler", "Lise öğrencileri senin mücadele yıllarını dersten okuyor, esneyerek. Biri afişteki adamı sordu: “Bu kim?” Afişteki sendin.", [("Kürsüyü onlara ver.", kurum(5) + pp(-50) + ist(0.03)), ("Dersi iki saate çıkar.", ist(-0.04) + KOTU())]),
 (457, "Bavul", "İyi yetişmiş bir mühendis Almanya'ya gidiyor. Diplomasını ülkü verdi, maaşını veremedi. Annesi kavanoza biber koydu, kavanoz bavula sığmadı, diplomayı çıkardı.", [("Maaşını iki katına çıkar.", borc(5) + itibar(3)), ("Yolun açık olsun, mektup yaz.", itibar(-5) + gecim(-2))]),
 (458, "Beyaz Gömlek", "Arkadaşlarından biri bakan oldu, biri müteahhit. İkisi aynı ihalede yan yana. Muhasebeci eski dostundur, dosyayı sana kendisi getirdi ve ayakta bekledi.", [("Dosyayı savcıya ver.", kurum(8) + pp(-90) + ist(-0.02)), ("Arkadaşlarla konuşursun.", kurum(-9) + pp(40) + KOTU())]),
 (459, "Şehrin Kenarı", "Şehir üç yılda ikiye katlandı. Haritadaki son sokaktan sonra on bir sokak daha var. Postacı adları kendisi koymuş, biri sensin: çıkmaz.", [("Su, yol, okul. Adları kalsın.", borc(8) + gecim(-4) + ist(0.04)), ("Haritayı değiştirme.", gecim(8) + ist(-0.04))]),
 (460, "Komşunun Ateşi", "Sınırın öbür yanında darbe. Gece üç yüz kişi geçti, biri eski bakan, terlikleriyle. İade isteyen telgraf onlardan önce vardı.", [("Terliklere çorap bul. Kimse iade edilmez.", itibar(7) + gecim(3) + sov(2)), ("İade et.", itibar(-9) + ist(-0.02) + sov(-2))]),
 (461, "Haberiniz Var mı?", "Kışlada bir yüzbaşı fazla kitap okuyor. Kitaplar senin kitapların. Bu yüzden kızgın: “Böyle yazmıyordu.”", [("Yüzbaşıyı çağır, dinle.", subay(-12) + pp(-40) + kurum(2)), ("Kitapları topla.", subay(14) + kurum(-4))]),
 (462, "Dünya Fiyatı", "Tütünün, kromun, pamuğun fiyatı aynı hafta düştü. Karar Londra'da bir salonda, öğle yemeğinden önce verildi. Ege'de bir kadın denkleri evin içine taşıyor.", [("Farkı devlet öder.", borc(9) + ist(0.03)), ("Başka şey satmayı öğren.", gecim(8) + bina(339, "industrial_complex"))])]:
    O(f"t45.{no}", bas, met, [(s[0], s[1], 8 - 3 * i) for i, s in enumerate(sec)], R_ if no % 2 else YAZ)
