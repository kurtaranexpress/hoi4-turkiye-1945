"""Kuzeyin çatlağı: Sovyetler'in dağılması seçeneği. 1945-53 olayları gerçek, dağılma kurgudur."""
import dsl
from dsl import *
from icerik.olaylar import O, P, E_, YAZ, GOST, SOVY

def catlak(n): return dsl._g("catlak", n)
loc("t45_sscb_dagildi", "Sovyetler Birliği dağıldı")
CUM = {"EST": "democratic", "LAT": "democratic", "LIT": "democratic", "UKR": "democratic", "BLR": "communism", "MOL": "neutrality", "GEO": "democratic", "ARM": "democratic", "AZR": "democratic",
       "KAZ": "neutrality", "UZB": "neutrality", "TMS": "neutrality", "KYR": "neutrality", "TAJ": "neutrality", "DAG": "neutrality"}
s = ["# Birlik dağılır: cumhuriyetler ayrılır, uydular serbest kalır, Moskova içine döner\nt45_birlik_dagilsin = {\n\tset_global_flag = t45_sscb_dagildi"]
for t in ("POL", "ROM", "BUL", "HUN", "DDR"):
    s.append(f"\tif = {{\n\t\tlimit = {{ country_exists = {t} {t} = {{ is_subject_of = SOV }} }}\n\t\tSOV = {{ set_autonomy = {{ target = {t} autonomy_state = autonomy_free }} }}\n\t}}")
for t, i in CUM.items():
    s.append(f"""	if = {{
		limit = {{ NOT = {{ country_exists = {t} }} }}
		SOV = {{ release = {t} }}
		if = {{
			limit = {{ country_exists = {t} {t} = {{ is_subject_of = SOV }} }}
			SOV = {{ end_puppet = {t} }}
		}}
		if = {{
			limit = {{ country_exists = {t} }}
			{t} = {{
				set_politics = {{ ruling_party = {i} elections_allowed = {'yes' if i == 'democratic' else 'no'} }}
				add_ideas = t45_yorgun_dunya
			}}
		}}
	}}""")
s.append("""	if = {
		limit = { TUR = { is_subject_of = SOV } }
		SOV = { end_puppet = TUR }
		TUR = {
			clr_country_flag = t45_birlikte
			if = { limit = { has_idea = t45_birlik_cumhuriyeti } remove_ideas = t45_birlik_cumhuriyeti }
		}
	}""")
# Tebriz hükümeti yaşıyorsa Azerbaycan zaten vardır: Bakü ona katılır
s.append("""	if = {
		limit = { country_exists = AZR SOV = { owns_state = 229 } }
		AZR = { transfer_state = 229 }
		if = {
			limit = { AZR = { is_subject_of = SOV } }
			SOV = { set_autonomy = { target = AZR autonomy_state = autonomy_free } }
		}
	}
	SOV = { add_ideas = t45_kucuk_moskova }
}""")
yaz("common/scripted_effects/t45_sovyet.txt", "\n".join(s))
fikir("t45_kucuk_moskova", "Küçülen Moskova", "Kremlin'in duvarında eski harita duruyor. Kimse indirmeye cesaret edemiyor, kimse bakmıyor.", "generic_disjointed_gov", "stability_factor = -0.2\narmy_org_factor = -0.15\npolitical_power_factor = -0.2\nconscription_factor = -0.15")

# --- Gerçek çatlaklar
O("t45.240", "Karabağ Mektubu", "Kasım 1945. Ermenistan parti birinci sekreteri Arutinov, Stalin'e yazıp Dağlık Karabağ'ın Azerbaycan'dan alınarak Ermenistan'a bağlanmasını istedi. Bakü'den Bağırov'un cevabı: Şuşa hariç olur, ama karşılığında üç ilçe isteriz. Kars üzerinde anlaşan Moskova, kendi içindeki sınırda anlaşamıyor.", [
    ("Dosyala. Bir gün lazım olur.", catlak(3) + pp(10), 10), ("İki mektubu da Batı basınına sızdır.", catlak(5) + sov(3) + bati(2) + pp(-25), 4)], SOVY, {
    "n": "Dışarıdan tek parça görünen devletlerin içi yazışmayla doludur. O yazışmalar dağılmayı haber vermez, ama dağılırsa kavganın nereden çıkacağını söyler."})
O("t45.241", "Galiplerin Açlığı", "Kış 1946-47. Kuraklık, el konulan tahıl ve süren ihracat. Ukrayna'da, Moldova'da ve Rusya'nın bazı bölgelerinde insanlar açlıktan ölüyor. Resmî gazete yazmıyor. Sonraki tahminler ölenleri bir milyonun üstünde sayacak.", [
    ("Sınırdan geçenlerin anlattığını yayımla.", catlak(7) + sov(4) + bati(2), 7), ("Odesa'ya buğday teklif et.", sov(-8) + gecim(3) + catlak(3) + bati(-2), 4), ("Bilmiyormuş gibi yap.", catlak(4), 8)], E_ + "gathering_protest", {
    "n": "Kars'ı isteyen ordu ile Ukrayna'da tahılı toplayan ordu aynı ordudur. Ankara birincisini görüyor; ikincisini görseydi hesabı değişir miydi, bilinmez."})
O("t45.242", "Ormandakiler", "Mart 1949. Priboi Harekâtı: birkaç günde Estonya, Letonya ve Litvanya'dan doksan bin kadar insan trenlere bindirildi, çoğu kadın ve çocuk. Ormanda ise hâlâ silahlı adamlar var. Batı Ukrayna'da da.", [
    ("Birleşmiş Milletler'de gündeme getir.", catlak(5) + sov(5) + bati(4), 7), ("Susup not al.", catlak(3), 10)], P + "machine_gunners", {
    "n": "Trenle nüfus taşımak bu yüzyılın en yaygın devlet tekniğiydi. Kullanan her devlet bunun son çözüm olduğunu düşündü; her tren bir sonraki kuşağa bir hikâye bıraktı.",
    "t": "Kırım'ın trenini 1944'te kimse sormamıştı. Şimdi Baltık'ınki geçiyor.",
    "s": "Bunu işçi devleti adına yaptılar. Trendekilerin çoğu köylüydü."})
O("t45.243", "Semipalatinsk'te Sabah", "29 Ağustos 1949. Kazak bozkırında Sovyetler ilk atom bombasını patlattı. Haberi dünyaya eylülde Truman verdi. Amerikan tekeli dört yıl sürdü.", [
    ("Demek iki tane oldu.", catlak(-6) + sov(5) + sd(0.03), 12), ("Bozkırdaki köyleri kim uyardı?", catlak(-4) + sov(3) + bati(1) + pp(-10), 4)], SOVY)
O("t45.244", "Megrel Davası", "Kasım 1951. Stalin kendi memleketini temizliyor: Gürcistan'ın Megrel kökenli yöneticileri tutuklandı. Suçlama rüşvet, milliyetçilik ve Türkiye ile Batı'ya çalışmak. Ankara'nın bundan haberi yok, adı ise dosyada.", [
    ("Yalanla. Zaten yalan.", catlak(4) + sov(2), 11), ("Yalanlama. Merak etsinler.", catlak(8) + sov(8) + pp(20), 3)], SOVY, {
    "n": "Komplo, çoğu zaman merkezin taşrayı terbiye etme dilidir. Düşman olarak Türkiye seçilmişti, çünkü en yakındaki oydu."})
STALIN = "has_game_rule = { rule = t45_sscb option = KAOS }"
O("t45.245", "5 Mart 1953", "Moskova Radyosu müziği kesti. Stalin öldü. Cenaze günü kalabalıkta insanlar ezilerek öldü; kaç kişi olduğu söylenmedi. Kars'ta bir er nöbet yerinde radyoyu dinliyor, arkadaşını uyandırıp uyandırmamayı düşünüyor.", [
    ("Taziye gönder, sınırı gözle.", catlak(25) + sov(-15), 12, "NOT = { " + STALIN + " }"),
    ("Taziye gönderme.", catlak(28) + sov(-8) + sd(0.03), 4, "NOT = { " + STALIN + " }"),
    ("Kremlin'de ışıklar sabaha kadar yandı. Hiçbir pencerede aynı kişi yoktu.", catlak(70) + sov(-25), 10, STALIN)], SOVY, {
    "n": "Bir adamın ölümüyle sistem değişmez; ama sistemdekilerin birbirine bakışı o gün değişir. Herkes ilk kez yanındakinin ne düşündüğünü bilmek zorunda kalır.",
    "k": "Sekiz yıldır cevabını verdiğimiz adam öldü. Cevap yerinde duruyor.",
    "m": "Firavun da öldü. Bıraktığı mezarlık ise çok büyük.",
    "t": "Kırım'ın, Ahıska'nın, Çeçen'in trenlerini çağıran kalem düştü.",
    "s": "Nâzım Moskova'daydı. Ağlayanlar da vardı, perdesini çekip ilk kez derin uyuyanlar da."})
O("t45.246", "Yaz 1953", "17 Haziran'da Doğu Berlin'de işçiler yürüdü, Sovyet tankları çıktı. Norilsk ve Vorkuta kamplarında mahkûmlar iş bıraktı. 26 Haziran'da Beria bir toplantıya girdi ve çıkmadı. Tutuklayanlar, dün onun listesinde olanlardı.", [
    ("Her haberi Türkçe, Gürcüce, Rusça yayımla.", catlak(14) + sov(5) + pp(-40), 6), ("Kargaşadan uzak dur.", catlak(9) + sov(-5), 10)], E_ + "generic_riot", {
    "n": "Beria'nın son yüz günde cumhuriyetlere daha çok yerli yönetici önermesi, merkezin de çatlağı gördüğünü gösterir. Gördüğü için mi düştü, başkaları da onu gördüğü için mi, ayrı konu."})

# --- Dağılma
O("t45.250", "Haritadaki Renkler", "Önce Tiflis'te bir bayrak. Sonra Vilnius, Kiev, Bakü. Moskova'dan gelen emirlerin altında üç ayrı imza var ve üçü de başka şey söylüyor. Kars'taki nöbetçi sabah karşı kuleye baktı: kule boş, çay bardağı hâlâ masada.\\n\\nBir devlet, bir mevsim içinde on beşten fazla parçaya ayrılıyor. Yeni komşularının adını öğrenmen gerekiyor.", [
    ("Hepsini aynı gün tanı. Erivan'ı da.", "t45_birlik_dagilsin = yes\n" + "".join(varsa(t, opinyon(t, "t45_ittifak" if t != "ARM" else "t45_dostluk")) for t in ("GEO", "AZR", "ARM", "UKR")) + bayrak("t45_ermenistan_tanindi") + sov(-80) + bati(8) + rejim(0.05) + "hidden_effect = { country_event = { id = t45.251 days = 75 } country_event = { id = t45.252 days = 150 } country_event = { id = t45.253 days = 40 } country_event = { id = t45.254 days = 240 } country_event = { id = t45.255 days = 100 } country_event = { id = t45.258 days = 20 } }\n", 10),
    ("Önce Bakü ve Tiflis. Ötekilere sonra bakarız.", "t45_birlik_dagilsin = yes\n" + "".join(varsa(t, opinyon(t, "t45_ittifak")) for t in ("GEO", "AZR")) + varsa("ARM", opinyon("ARM", "t45_gerginlik")) + sov(-80) + bati(2) + "hidden_effect = { country_event = { id = t45.251 days = 75 } country_event = { id = t45.252 days = 150 } country_event = { id = t45.253 days = 40 } country_event = { id = t45.254 days = 240 } country_event = { id = t45.255 days = 100 } country_event = { id = t45.258 days = 20 } }\n", 7),
    ("Bekle. Ayı ölü taklidi yapıyor olabilir.", "t45_birlik_dagilsin = yes\n" + sov(-60) + sd(0.05) + gecim(2) + "hidden_effect = { country_event = { id = t45.251 days = 75 } country_event = { id = t45.252 days = 150 } country_event = { id = t45.253 days = 40 } country_event = { id = t45.254 days = 240 } country_event = { id = t45.255 days = 100 } country_event = { id = t45.258 days = 20 } }\n", 4)], SOVY, {
    "n": "Bu sayfa tarihte yok. Ama imparatorlukların nasıl dağıldığını biliyoruz: önce kimse inanmaz, sonra herkes hep bildiğini söyler. Asıl iş ertesi sabah başlar, çünkü sınırı çizen gitmiş, sınır kalmıştır.",
    "k": "Lozan'ı imzalayanlar bilirdi: boşalan yere bayrak dikmek kolaydır, komşu kalmak zordur.",
    "m": "Camiler açılıyor diyorlar. Kilitleri açacak anahtarı kimse bulamamış, kapıyı çıkarmışlar.",
    "t": "Yolun yarısı kendiliğinden yüründü. Öteki yarısı en zoru: ağabey olmadan kardeş olmak.",
    "s": "Kötü bir ev yıkıldı. Altında kalanlar da işçiydi."})
O("t45.251", "Karabağ'da Kaçakçı Yolu", "1945'teki iki mektup şimdi iki ordu oldu. Erivan ile Bakü, Karabağ için birbirine asker yığıyor. İki taraf da Ankara'ya haritasını gönderdi. Haritaların ikisi de aynı matbaada basılmış, renkleri farklı.", [
    ("İki tarafı Kars'ta aynı masaya oturt.", pp(-80) + bati(6) + ist(0.03) + varsa("ARM", opinyon("ARM", "t45_dostluk")) + varsa("AZR", opinyon("AZR", "t45_dostluk")), 8, "has_country_flag = t45_ermenistan_tanindi"),
    ("Bakü'nün yanındayız.", varsa("AZR", opinyon("AZR", "t45_ittifak") + "AZR = { add_equipment_to_stockpile = { type = infantry_equipment_1 amount = 2000 producer = TUR } }") + varsa("ARM", opinyon("ARM", "t45_dusmanlik")) + bati(-6) + sd(0.03), 7),
    ("Bizim kavgamız değil.", ist(0.01) + varsa("AZR", opinyon("AZR", "t45_gerginlik")), 5)], P + "the_saadabad_pact", {
    "n": "Sınırı Moskova çizmişti, çünkü hakem olmak istiyordu. Hakem gidince oyuncular sahada kaldı, kurallar hakemin cebinde."})
O("t45.252", "Ahıska'ya Dönen Tren", "Kasım 1944'te bir gecede Orta Asya'ya sürülen Ahıska Türkleri geri dönüyor. Evlerinde başkaları oturuyor. Oturanlar da bir yerden sürülmüş. Tiflis ne yapacağını Ankara'ya soruyor.", [
    ("Gelmek isteyene Iğdır'da, kalmak isteyene Ahıska'da ev.", "add_manpower = 30000\n" + gecim(6) + ist(0.04) + varsa("GEO", opinyon("GEO", "t45_dostluk")), 8),
    ("Hepsi kendi köyüne. Tiflis kapıları açsın.", ist(0.02) + varsa("GEO", opinyon("GEO", "t45_gerginlik")) + pp(-30), 5),
    ("Kaynağımız yok.", ist(-0.05) + pp(30), 2)], P + "turkish_soldiers")
O("t45.253", "Anahtar Kimde?", "Semipalatinsk'teki depoda üç subay: biri Rus, biri Ukraynalı, biri Kazak. Kapının iki anahtarı var, biri Moskova'da. İçeride ne olduğunu üçü de biliyor. Washington'dan gelen telgrafta tek kelime var: “KİM?”", [
    ("Washington'la birlikte depoyu boşaltma teklifi götür.", bati(12) + pp(-60) + varsa("KAZ", opinyon("KAZ", "t45_dostluk")), 10),
    ("Almatı'ya sessizce bir heyet gönder.", bati(-15) + sd(0.05) + "add_tech_bonus = { name = t45_semey bonus = 1 uses = 1 category = nuclear }\n" + sov(10), 1),
    ("Dua et.", ist(-0.02), 6)], YAZ)
loc("t45_semey", "Semipalatinsk Heyeti")
O("t45.254", "Batum'da Çay", "Yeni Gürcistan'ın ilk yılı. Batum'da bir çayhanede Türk kamyoncu, Acar garson, Rum terzi, Ermeni saatçi. Ankara'da bir milletvekili 1920 haritasını kürsüye çıkardı: Batum da vardı. Kamyoncuya soruyorlar: “Abi, geliyor musunuz?”", [
    ("“Çay içmeye geldim.”", ist(0.03) + bati(4) + gecim(-6) + varsa("GEO", opinyon("GEO", "t45_ittifak")), 10),
    ("Haritayı kürsüde bırak.", "add_state_claim = 231\n" + bati(-15) + sd(0.05) + varsa("GEO", opinyon("GEO", "t45_dusmanlik")) + varsa("ARM", opinyon("ARM", "t45_gerginlik")), 2)], GOST, {
    "n": "Dağılan komşu iki şey sunar: toprak ve güven. İkisi birden alınmaz."})
