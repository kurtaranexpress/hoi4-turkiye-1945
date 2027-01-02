"""Ana dertler: modun oyun olan kısmı.

Her derdin görünür bir hâli, sayılan sebepleri, birden çok çözüm yolu ve kalıcı bir sonu var.
Bitti sayılması için: gösterge eşiğin altında, bir büyük çözüm kurulmuş ve bu hâl 12 ay sürmüş olmalı.
İç olaylar sebebe bağlıdır; sebep kalkarsa olay gelmez, yerine 'olmayan olay' gelir.
Kaynak: arastirma/11-yer-ve-zorluk.md, 12-1950-1961.md. Çözümlerin çoğu kurgudur; gerçekte ne olduğu metinde yazar."""
import dsl
from dsl import *
from icerik.toprak_oy import TOPRAK_DP, DEGIL_COK
from icerik.secim_oy import SECIM_DP
from icerik.temel import BARIS, _DEM, _TEK, _NKOM, _NFAS, _BAR, _b, _nb
from icerik.odaklar import iktidar, parti
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC, PROT, SOVY
from icerik.duzen import rj, sonra, ksil, DP
T = " (Tarihî)"
vu, va = var_ust, var_alt
def dogu(n): return dsl._g("dogu", n)
def azinlik(n): return dsl._g("azinlik", n)
OL = P + "upheaval_celebration"

SL = []
def metin(ad, *dal, son='""'):
    """Duruma göre değişen metin parçası: (koşul, metin) sırayla denenir."""
    s = []
    for i, (k, m) in enumerate(dal):
        a = loc(f"t45_sl_{ad}_{i}", m)
        s.append("text = {\n" + (f"\ttrigger = {{\n{gir(k, 2)}\n\t}}\n" if k else "") + f"\tlocalization_key = {a}\n}}")
    if all(k for k, _ in dal): s.append(f"text = {{\n\tlocalization_key = {son}\n}}")
    SL.append(f"defined_text = {{\n\tname = GetT45{ad}\n" + gir("\n".join(s)) + "\n}")
    return f"[Root.GetT45{ad}]"
def dokum(ad, sebepler):
    """Sebep dökümü: yalnız bugün geçerli olanlar görünür. Artı kötüleştirir."""
    return "".join(metin(f"{ad}S{i}", (k, f"\\n§{'R' if n > 0 else 'G'}{'+' if n > 0 else '-'}{str(abs(n)).replace('.', ',')}§! {m}")) for i, (k, n, m) in enumerate(sebepler))

M = []
def eger(k, e): M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n{gir(e)}\n}}")
def ekle(v, n): return f"add_to_variable = {{ var = {v} value = {n} }}\n"
def esik(k, f, no, gun): eger(k + f"NOT = {{ has_country_flag = {f} }}", f"set_country_flag = {{ flag = {f} days = {gun} value = 1 }}\ncountry_event = {{ id = t45.{no} days = 3 }}\n")

# ---------------------------------------------------------------- Yedi dert
SIRA = "moskova ekmek doviz hurriyet kisla dogu azinlik".split()
B = lambda d: f"t45_bitti_{d}"
CZ = lambda d: f"t45_cozum_{d}"
JAN, YOLV = _nb("t45_jandarma_cekildi"), _nb("t45_yolvergisi_kalkti")
GEVSEK = "OR = {\n\thas_country_flag = t45_cozum_ekmek\n\thas_country_flag = t45_toprak_tuttu\n}\n"  # tapu yetmez; tohum, öküz, kredi ve yol da gerekir (surec.py)
DERT = {  # ad, değişken, yüksek mi kötü, eşik, ek koşul (metin, koşul), açıklama, sebepler, kendi aylığı var mı
 "moskova": ("Moskova'nın Gölgesi", "t45_soviet", True, 30, "1946'nın notaları cevaplandı", "date > 1946.10.20\n", "Kars ve Ardahan'ı, Boğazlar'da üssü isteyen bir komşu. Kuzeydeki asker tarladaki adamdır. Bu, savaştan kalma bir derttir: erken cevap verirsen erken kapanır, beklersen senin yerine başkaları kapatır ve hesabını da onlar tutar.", [
    (_nb("t45_sovyet_anlasma") + "NOT = { has_global_flag = t45_sscb_dagildi }\n", 1.5, "Talepler masada duruyor (Stalin kuralına göre 0,7 ile 2,5 arası)"),
    ("has_global_flag = t45_iran_bunalimi\n", 0.8, "Kızıl Ordu İran'da"), ("date > 1946.4.15\nany_country = { original_tag = GRE has_civil_war = yes }\n", 0.4, "Yunanistan'da iç savaş"), (_b("t45_jupiter"), 0.4, "İzmir'de füze"),
    ("date > 1947.6.1\n", -1, "Moskova'nın başı başka yerde"), (vu("t45_west", 50), -0.7, "Batı'nın güveni"), (vu("t45_west", 75), -0.8, "Batı'nın tam güveni"), ("is_in_faction_with = USA\n", -2, "Atlantik Paktı"), (_b("t45_sovyet_anlasma"), -2, "Moskova'yla anlaşma"),
    ("has_idea = t45_silah_altinda\n", -0.6, "Silah altındaki kuşak"), ("has_global_flag = t45_sscb_dagildi\n", -4, "Karşında artık o devlet yok")], False),
 "ekmek": ("Ekmek ve Toprak", "t45_hard", True, 20, "", "", "Karne, kira, öküz, tapu. Köylünün toprağı az, şehirlinin ekmeği pahalı.", [
    ("has_idea = t45_silah_altinda\n", 1.2, "Tarlanın erkeği kışlada"), ("has_idea = t45_yarim_terhis\n", 0.5, "Terhis yarım kaldı"), ("has_idea = t45_karneli_yillar\n", 0.3, "Karne sürüyor"),
    ("date > 1954.6.1\n" + _nb("t45_silo"), 0.5, "Ambarsız kuraklık: 1954'ten sonra"), (vu("t45_borc", 50), 0.3, "Borçla alınan mal pahalı"), (_b("t45_kolay_fiyat"), 0.4, "Fiyat polisi malı karaborsaya itti"),
    (YOLV, 0.2, "Yol vergisi: ödeyemeyen yolda çalışıyor"), ("NOT = {\n" + gir(GEVSEK) + "\n}\n", 1, "Topraksız köylü, iki ailenin bir öküzü"), ("date > 1950.1.1\n" + _nb("t45_cozum_ekmek"), 0.5, "Köyden şehre göç: kira, su, yol"), ("", -0.7, "Barış"), ("date > 1947.1.1\n", -0.3, "Ticaret açılıyor"), ("date > 1948.7.4\n", -0.4, "Dış yardım yılları"), (GEVSEK, -0.3, "Toprak işleyenin"), ("has_idea = t45_bolluk\n", -0.5, "İyi yağmur")], False),
 "doviz": ("Fabrika ve Döviz", "t45_borc", True, 35, "42'den çok fabrika", "num_of_factories > 42\n", "Çiviyi dışarıdan alan ülke. Borçsuz ama fabrikasız da olunur, fabrikalı ama borçlu da. Dert, ikisini birden çözmek.", [
    ("has_idea = t45_marshall\n", 0.2, "Yardımın küçük puntolu satırı"), ("has_idea = t45_bolluk\n", 0.7, "Dolu vitrin, boşalan kasa"), (_b("t45_kolay_para"), 0.5, "Matbaada basılan para"), ("num_of_factories < 31\n", 0.15, "Çivi bile ithal"),
    ("num_of_factories > 42\n", -0.2, "Kendi malını yapan atölyeler"), (_b("t45_ihracat"), -0.3, "Krom, tütün, dokuma satılıyor"), ("has_idea = t45_istikrar_programi\n", -1, "Kemer sıkma")], False),
 "hurriyet": ("Hürriyet ve Kurumlar", "t45_kurum", False, 70, "sansür ve Kabuk Demokrasi yok", "NOT = { has_idea = t45_sansur }\nNOT = { has_idea = t45_kabuk }\n", "Seçim yapmak bir gündür. Kaybedenin eve dönebilmesi kurumdur. Bu dertte yüksek sayı iyidir.", [
    ("has_idea = t45_sansur\n", 0.2, "Sansür"), ("has_idea = t45_kabuk\n", 0.1, "Kabuk Demokrasi"), (rj("<", -0.7), 0.15, "Demir yumruk"), (_b("t45_cunta"), 0.4, "Kışladan yönetim"), ("date > 1954.8.1\n" + vu("t45_kolay", 3), 0.15, "Üst üste seçilen Kolay Yollar"),
    (_TEK + "date > 1946.2.1\n" + _nb("t45_dp_kuruldu"), 0.2, "Karşında parti yok, kimse seni düzeltmiyor"), (vu("t45_kurum", 45) + _nb("t45_cozum_hurriyet"), 0.3, "Freni sevmeyen iktidar: 45'ten sonra direnç"), (vu("t45_kurum", 70) + _nb("t45_bitti_hurriyet"), 0.3, "70'ten sonra her basamak daha dik"), ("NOT = { has_idea = t45_kabuk }\n" + rj(">", -0.15), -0.15, "Alışan kurumlar"), (_b("t45_cozum_hurriyet"), -0.3, "Kurulan çözüm işliyor")], False),
 "kisla": ("Kışla", "t45_subay", True, 12, "", "", "Maaşı bakkal defterinde biten yüzbaşı, kendini memleketin son bekçisi sanan albay. Kışlada ne konuşulduğunu tam bilemezsin, ne kadar sessiz olduğunu duyarsın.", [
    ("has_idea = t45_hileli_sandik\n", 0.9, "Hileli sandığın bekçisi yapıldılar"), ("has_idea = t45_silah_altinda\n", 0.5, "Bitmeyen seferberlik"), (vu("t45_hard", 70), 0.7, "Maaş ay sonunu görmüyor"), (rj("<", -0.45), 0.6, "Kapanan rejim"), ("has_idea = t45_kabuk\n", 0.5, "Kabuk Demokrasi"),
    (_b("t45_kolay_pasa"), 0.5, "Paşaya arpalık, yüzbaşıya nutuk"), ("date > 1954.11.1\n" + _nb("t45_cozum_kisla"), 0.9, "Genç subayların gizli masaları"), ("", -0.3, "Günlük talim"), (rj(">", 0.3), -1, "Meşru hükümet"), ("has_idea = t45_truman_yardimi\n", -0.4, "Yeni malzeme"), (_b("t45_cozum_kisla"), -0.8, "Kurulan çözüm işliyor")], False),
 "dogu": ("Doğu ve Kürt Meselesi", "t45_dogu", True, 18, "müfettişlik kalktı, sürgün döndü, hastane açıldı", "has_country_flag = t45_mufettis_kalkti\nhas_country_flag = t45_surgun_donus\nhas_country_flag = t45_dogu_hastane\n", "Devlet Doğu'ya karakolla gitti, 1938'den beri konuşmuyor. Köylünün dili resmen yok, sürgünün evinde başkası oturuyor, hastane üç gün uzakta. Bu yıllarda dağda silah yok; kırgınlık var.", [
    (_nb("t45_mufettis_kalkti"), 0.3, "Umumi müfettişlik: aynı vatanda ayrı usul"), (_nb("t45_surgun_donus"), 0.2, "Sürgün aileler dönemedi"), (_nb("t45_dil_serbest"), 0.2, "Dil yasak, türkü ıslıkla"), (JAN, 0.2, "Jandarma dayağı"),
    ("NOT = {\n" + gir(GEVSEK) + "\n}\n", 0.2, "Toprak ağanın"), ("date > 1958.7.14\n" + _nb("t45_cozum_dogu"), 0.3, "Bağdat'ta değişen hava"), (_b("t45_kolay_dogu"), 0.5, "Son sertliğin hatırası"), ("", -0.7, "Gündelik hayat: pazar, askerlik, evlilik"), (_b("t45_dogu_hastane"), -0.3, "Yol ve hastane"), (vu("t45_kurum", 50), -0.3, "İşleyen mahkeme"), (_b("t45_cozum_dogu"), -0.4, "Kurulan çözüm işliyor")], True),
 "azinlik": ("Eşit Yurttaş ve Kıbrıs", "t45_azinlik", True, 15, "1942'nin hesabı kapandı, Kıbrıs'a formül bulundu", "has_country_flag = t45_varlik_hesabi\nhas_country_flag = t45_kibris_formul\n", "Kâğıtta eşit, defterde ayrı sütunda. 1942'nin vergisini din ayırdı, 1941'de gayrimüslim erkekler silahsız askere alındı. Kıbrıs her kızıştığında Beyoğlu'nda bir terzi kepengine bakıyor.", [
    (_nb("t45_varlik_hesabi"), 0.4, "Varlık Vergisi'nin hesabı kapanmadı"), (_nb("t45_vakif_iade"), 0.3, "Vakıf malları, okul izinleri"), (_b("t45_kibris_gerginligi"), 0.5, "Kıbrıs gerginliği"), ("date > 1954.8.1\n" + _nb("t45_kibris_formul"), 0.7, "Ada tutuştu: 1954'ten sonra"),
    (_b("t45_kolay_miting"), 0.5, "Kürsüden gösterilen komşu"), ("", -0.5, "Gündelik hayat: aynı çarşı, aynı vapur"), (vu("t45_kurum", 45), -0.3, "İşleyen mahkeme"), (_b("t45_cozum_azinlik"), -0.4, "Kurulan çözüm işliyor")], True),
}
SAY = {d: f"t45_say_{d}" for d in SIRA}
AY = {"moskova": 4}  # kaç ay tutmalı; öbürleri 12
def bitebilir(d):
    _, v, kotu, es, _, ek, *_ = DERT[d]
    return (f"check_variable = {{ var = {v} value = {es} compare = {'less_than_or_equals' if kotu else 'greater_than_or_equals'} }}\n") + ek + _b(CZ(d))
GENEL = ""
for n, d in enumerate(SIRA):
    ad, v, kotu, es, ekad, ek, acik, seb, kendi = DERT[d]
    A_, K_ = (vu(v, 70), vu(v, 40)) if kotu else (va(v, 25), va(v, 50))
    hal = metin("Hal" + d, (_b(B(d)), "§GBitti§!"), *([(_b("t45_talep_rafta"), "Rafta")] if d == "moskova" else []), (A_, "§RAğır§!"), (K_, "§YSürüyor§!"), ("", "§GHafifledi§!"))
    sayi = "" if d == "kisla" else f" ({'Kurumlar ' if d == 'hurriyet' else ''}[?TUR.{v}|0])"
    GENEL += f"\\n{ad}: {hal}{sayi}"
    yol = metin("Yol" + d, (_b(CZ(d)), "§Gkuruldu§!"), ("", "§Ryok§!"))
    hedef = (f"huzursuzluk neredeyse bitsin" if d == "kisla" else f"{'Kurumlar' if d == 'hurriyet' else 'sayı'} {es} {'ya da altı' if kotu else 've üstü'}") + (f", {ekad}" if ekad else "")
    kategori(f"t45_dr_{d}", "Dert: " + ad, f"{acik}\\n\\nHâli: {hal}{sayi}\\n\\n§YHer ay sebepler{' (kurumları aşındıran +, güçlendiren -)' if d == 'hurriyet' else ''}:§!" + dokum(d.capitalize(), seb) +
             f"\\n\\n§YBitmesi için:§! {hedef}; bir büyük çözüm ({yol}); bu hâl {AY.get(d, 12)} ay sürsün ([?TUR.{SAY[d]}|0]/{AY.get(d, 12)}).", oncelik=180 - n,
             gorunur=f"NOT = {{ has_country_flag = {B(d)} }}" + (" NOT = { has_country_flag = t45_talep_kapandi } NOT = { has_country_flag = t45_birlikte } NOT = { is_in_faction_with = SOV }" if d == "moskova" else ""))
    if kendi:
        for k, s, _ in seb: (eger(k, ekle(v, s)) if k else M.append(ekle(v, s).strip()))
    M.append(f"clamp_variable = {{ var = {v} min = 0 max = 100 }}")
    eger(_nb(B(d)) + bitebilir(d), ekle(SAY[d], 1))
    eger("NOT = {\n" + gir("AND = {\n" + gir(bitebilir(d)) + "\n}") + "\n}", f"set_variable = {{ {SAY[d]} = 0 }}\n")
    eger(_nb(B(d)) + (_nb("t45_talep_rafta") if d == "moskova" else "") + vu(SAY[d], AY.get(d, 12)), bayrak(B(d)) + f"country_event = {{ id = t45.{500 + n} days = 2 }}\n")
# Mevcut göstergelere yeni eklenen sebepler
eger(_b("t45_kolay_fiyat"), ekle("t45_hard", 0.4)); eger(YOLV, ekle("t45_hard", 0.2)); eger(GEVSEK, ekle("t45_hard", -0.3)); eger("NOT = {\n" + gir(GEVSEK) + "\n}\n", ekle("t45_hard", 1)); eger("date > 1950.1.1\n" + _nb(CZ("ekmek")), ekle("t45_hard", 0.5)); eger("date > 1954.6.1\n" + _b("t45_silo"), ekle("t45_hard", -0.5))
eger(_b("t45_kolay_para"), ekle("t45_borc", 0.5)); eger("num_of_factories < 31", ekle("t45_borc", 0.15)); eger("num_of_factories > 42", ekle("t45_borc", -0.2)); eger(_b("t45_ihracat"), ekle("t45_borc", -0.3))
eger(_TEK + "date > 1946.2.1\n" + _nb("t45_dp_kuruldu"), ekle("t45_kurum", -0.2)); eger(_b(CZ("hurriyet")), ekle("t45_kurum", 0.3)); eger(vu("t45_kurum", 45) + _nb(CZ("hurriyet")), ekle("t45_kurum", -0.3)); eger(vu("t45_kurum", 70) + _nb(B("hurriyet")), ekle("t45_kurum", -0.3))
eger(_b("t45_kolay_pasa"), ekle("t45_subay", 0.5)); eger("date > 1954.11.1\n" + _nb(CZ("kisla")), ekle("t45_subay", 0.9)); eger(_b(CZ("kisla")), ekle("t45_subay", -0.8))
# Biten dert geri gelmez: göstergesi aşağıda tutulur
for d in SIRA:
    _, v, kotu, es, *_ = DERT[d]
    if d != "doviz": eger(_b(B(d)) + (vu(v, es) if kotu else va(v, es)), ekle(v, -2.5 if kotu else 2.5))

# ---------------------------------------------------------------- Demokratların gücü
G_ = "t45_dpguc"
# Baskıyla gelen sükûnet oy değildir: sansür ya da hileli sandık varken istikrarın katkısı azdır
_KISIK = "has_idea = t45_sansur\nhas_idea = t45_hileli_sandik\n"
ACIK_AGIZ, KISIK_AGIZ = "NOT = {\n\tOR = {\n" + gir(_KISIK, 2) + "\n\t}\n}\n", "OR = {\n" + gir(_KISIK) + "\n}\n"
DPS = [("", 10, "Yirmi yıllık iktidarın yorgunluğu"), (JAN + _nb("t45_jandarma_kayit"), 10, "Jandarma dayağı"), (JAN + _b("t45_jandarma_kayit"), 5, "Jandarma: dayağın artık kaydı var"), (YOLV, 10, "Yol vergisi"), (vu("t45_hard", 50), 15, "Pahalılık"), (vu("t45_hard", 30) + va("t45_hard", 50), 8, "Azalan pahalılık"),
       ("has_idea = t45_hileli_sandik\n", 18, "1946'nın sandığı"), ("has_idea = t45_sansur\n", 8, "Kapatılan gazete"), (rj("<", -0.3), 12, "Tek parti düzeni"), ("has_idea = t45_karneli_yillar\n", 6, "Karne"), (_nb("t45_ezan_serbest"), 7, "Ezan"),
       (ACIK_AGIZ + "has_stability > 0.8\n", -12, "Sakin memleket: kahvede siyaset değil hasat konuşuluyor"), (ACIK_AGIZ + "has_stability > 0.65\nNOT = { has_stability > 0.8 }\n", -7, "Düzen oturuyor"), (KISIK_AGIZ + "has_stability > 0.65\n", -7, "Sessiz memleket: kimse şikâyet etmiyor, çünkü soran yok"), ("has_stability < 0.35\n", 8, "Huzursuz memleket"),
       *TOPRAK_DP, *SECIM_DP, ("date > 1950.6.1\n", 8, "Yıpranma: beşinci yıl"), ("date > 1954.6.1\n", 10, "Yıpranma: dokuzuncu yıl"), ("date > 1958.6.1\n", 10, "Yıpranma: on üçüncü yıl"), ("date > 1955.1.1\nhas_country_flag = t45_jandarma_cekildi\n", 12, "Çözülen dert unutulur: genç seçmen jandarma dayağını bilmiyor"),
       (_b("t45_sehir_acik") + _nb("t45_bitti_sehir") + vu("t45_sehir", 50), 9, "Şehrin kenarında su bekleyenler"), (_b("t45_bitti_sehir"), -6, "Tapusunu alan mahalle"),
       (_b("t45_d_memur"), -8, "Partisiz memur"), (_b(CZ("ekmek")) + DEGIL_COK, -10, "Köyde çözülen toprak işi"), (_b("t45_dort_iceride"), -6, "Dördü de hâlâ senin partinde"), (_b(B("dogu")), -4, "Doğu'nun güveni")]
# Talepler bir açılış derdidir: çözülmezse de sonsuza kadar sürmez, rafa kalkar; ama rafa kalkan dert ödül vermez
eger(_b(B("moskova")) + _nb("t45_talep_kapandi"), bayrak("t45_talep_kapandi"))
eger(BARIS + _nb("t45_talep_kapandi") + _nb("t45_sovyet_anlasma") + va("t45_soviet", 85) + "OR = {\n\tAND = {\n\t\tdate > 1947.7.1\n\t\tNOT = { has_country_flag = t45_cb_moskova }\n\t\tNOT = { has_game_rule = { rule = t45_stalin option = SERT } }\n\t}\n\tdate > 1948.9.1\n}\n",
     bayrak("t45_talep_kapandi") + bayrak("t45_talep_rafta") + "country_event = { id = t45.2337 days = 5 }\n")
ESKI, M = M, []
M.append(f"set_variable = {{ {G_} = 0 }}")
for k, n, _ in DPS: (eger(k, ekle(G_, n)) if k else M.append(ekle(G_, n).strip()))
M.append(f"clamp_variable = {{ var = {G_} min = 0 max = 100 }}")
HESAP, M = M, ESKI + ["t45_dp_hesap = yes"]
ACIKYOL = "".join(_nb("t45_yol_" + y) for y in ("demokrat", "mukaddes", "demirag", "senato", "hanedan"))
# Şikâyet birikirken istikrar tavanda kalmasın: iki sayı birbirini yalanlıyordu
eger(_TEK + vu(G_, 70) + "has_stability > 0.55\n", ist(-0.015)); eger(_TEK + vu(G_, 50) + va(G_, 70) + "has_stability > 0.65\n", ist(-0.01))
# Parti gençken sebep oya hemen dönüşmez: t45_dp_yas kuruluştan beri geçen ay. Yaş sınırı hedefi keser; eski hâlde parti kurulduğu hafta iktidarı geçiyordu.
eger(_b("t45_dp_kuruldu"), ekle("t45_dp_yas", 1))
YAS = [(_nb("t45_dp_kuruldu"), 0.17), (_b("t45_dp_kuruldu") + va("t45_dp_yas", 7), 0.28), (_b("t45_dp_kuruldu") + vu("t45_dp_yas", 7) + va("t45_dp_yas", 19), 0.36), (_b("t45_dp_kuruldu") + vu("t45_dp_yas", 19), 1)]
for alt, ust, ham in ((70, None, 0.48), (50, 70, 0.40), (30, 50, 0.29), (None, 30, 0.18)):
    for yas, tavan in YAS:
        hedef = min(ham, tavan)
        k = _TEK + _nb("t45_dp_yasak") + yas + (vu(G_, alt) if alt else "") + (va(G_, ust) if ust else "")
        eger(k + f"NOT = {{ democratic > {hedef - 0.02:.2f} }}", pop("democratic", 0.01))
        eger(k + ACIKYOL + f"democratic > {hedef + 0.03:.2f}", pop("democratic", -0.012))
        eger(k + ACIKYOL + f"democratic > {hedef + 0.08:.2f}", pop("democratic", -0.015))
kategori("t45_sandik", "Sandık Hesabı", f"Muhalefet kendiliğinden büyümez, senin bıraktığın sebeplerle büyür. Köylünün oyu bir listeye değil, bir şikâyete gider.\\n\\nDemokratların Gücü: §Y[?TUR.{G_}|0]§! / 100" + dokum("Dp", DPS) +
         "\\n\\n§Y70 ve üstü:§! sandıkta ezer. §Y50:§! başa baş. §Y50'nin altı:§! Halk Partisi hakkıyla kazanır. Köyde şikâyet biterse köylü kahvede başka şey konuşur.\\n\\nYeni partinin ilçede adamı yok: sebep oya hemen değil, bir buçuk yılda yavaş yavaş döner. Sayı 50'nin üstündeyken istikrar da her ay biraz aşınır.", oncelik=185, gorunur="has_government = neutrality")
S_ = "t45_sandik"
for k, ad, acik, bedel, etki, gor, sart in [
 ("jandarma_kayit", "Dayağın Kaydı Tutulsun", "Karakola bir defter: kim getirildi, neden getirildi, nasıl çıktı. Jandarma köyde kalıyor, ama artık yazıyor. Başçavuş defterin ilk sayfasını boş bıraktı, belki gerekmez diye.", 25, bayrak("t45_jandarma_kayit") + kurum(1), JAN + _nb("t45_jandarma_kayit"), ""),
 ("jandarma", "Jandarma Köyden Çekilsin", "Başçavuş muhtarın sofrasından kalkacak, dayak kaydı savcıya gidecek. Başçavuş sordu: “Kaydı kim tutacak?” Savcı kalemini gösterdi.", 45, bayrak("t45_jandarma_cekildi") + kurum(4) + subay(3) + dogu(-4) + ist(0.02), JAN, ""),
 ("yolvergisi", "Yol Vergisini Kaldır", "Ödeyemeyen köylü yolda taş kırıyordu. Yol bitti, köylünün borcu bitmedi. Maliyeci boşalan sütunu cetvelle çizdi.", 45, bayrak("t45_yolvergisi_kalkti") + gecim(-3) + borc(3) + ist(0.02), YOLV, ""),
 ("ezan", "Minare Kavgası Bitsin", "Yasağı kaldıran bir Halk Partisi önergesi. Müezzin sordu: “Hangisini okuyayım?” Kaymakam ilk kez cevap vermek zorunda değildi. (Gerçekte Haziran 1950'de, CHP'lilerin de oyuyla kalktı.)", 50, bayrak("t45_ezan_serbest") + ist(0.03) + rejim(0.02), _nb("t45_ezan_serbest"), _TEK)]:
    karar(S_, "t45_sh_" + k, ad, acik, bedel, etki + "hidden_effect = { t45_dp_hesap = yes }\n", gor, sart, bir_kez=True, ai=0)

# ---------------------------------------------------------------- Sebebi kaldıran kararlar
def sebep(d, k, ad, acik, bedel, etki, gor="", sart="", sure=0, bitince=""):
    karar(f"t45_dr_{d}", f"t45_sb_{k}", ad, acik, bedel, etki, gor, sart, bir_kez=True, sure=sure, bitince=bitince, ai=1)
sebep("ekmek", "silo", "Bolluk Yılında Silo", "Ambar ihtiyacı en çok bolluk yılında unutulur. Müdür boş siloya baktı, sesi yankılandı, hoşuna gitti.", 60, borc(5), _nb("t45_silo"), "", 240, bayrak("t45_silo") + gecim(-4) + bina(346, "infrastructure"))
sebep("doviz", "ihracat", "Etikette “Türkiye’de Yapılmıştır”", "Krom ham gidiyordu, tütün dökme. Şimdi kutuya giriyor. İlk kutunun etiketi ters yapıştırılmıştı, Hamburglu tüccar onu sakladı.", 60, pp(-10), _nb("t45_ihracat"), "", 270, bayrak("t45_ihracat") + borc(-6) + itibar(3))
sebep("doviz", "atolye", "Usta Kredisi", "Karaköy'deki tornacıya, Bursa'daki dokumacıya küçük kredi. Bankacı teminat istedi, usta ellerini gösterdi.", 70, borc(6), "", "", 300, bina(797, "industrial_complex") + bina(340, "industrial_complex") + gecim(-3))
sebep("dogu", "mufettis", "Müfettişliği Kaldır", "Diyarbakır'daki konağın kapısı normal bir valiliğe açılacak. Kâtip olağanüstü yetki mührünü sordu. Mühür çekmecede, çekmece kilitli, anahtar kayıp. (Gerçekte 1947'den sonra işlemez oldu, 1952'de kanunen kalktı.)", 60, bayrak("t45_mufettis_kalkti") + dogu(-5) + kurum(3) + pp(-10), _nb("t45_mufettis_kalkti"))
sebep("dogu", "surgun", "Sürgünler Dönsün", "Batı'ya gönderilen aileler köylerine dönebilir. Köye varan bir adam kendi kapısını çaldı. İçeriden “Kim o?” dediler. (Gerçekte 1947 kanunuyla yirmi iki bin kişi döndü, çoğu evini yıkık buldu; yasak bölgeler 1951'i bekledi.)", 60, bayrak("t45_surgun_donus") + dogu(-6) + borc(2) + itibar(2), _nb("t45_surgun_donus"))
sebep("dogu", "dil", "Türküye İzin", "Kürtçe konuşmak, söylemek, basmak suç değil. Memur sordu: “Zabta ne yazayım?” “Türkü,” dediler. “Sözlü.” (Kurgu: gerçekte yasak onlarca yıl sürdü.)", 85, bayrak("t45_dil_serbest") + dogu(-8) + kurum(3) + itibar(4) + subay(7) + pop("fascism", 0.02), _nb("t45_dil_serbest"), kosul("kurum", 25))
sebep("dogu", "hastane", "Üç Gün Uzaktaki Hastane", "Van, Hakkâri ve Diyarbakır'a yol, hastane, doktor. Doktor ilk hastasının derdini tercümanla dinledi, ikinci hastasına kendisi sordu.", 65, borc(6), _nb("t45_dogu_hastane"), "", 300, bayrak("t45_dogu_hastane") + dogu(-5) + bina(800, "infrastructure") + bina(352, "infrastructure") + bina(350, "infrastructure"))
sebep("azinlik", "varlik", "1942'nin Hesabı", "Defterler açılsın: kime, neye göre, ne kadar? Listede M, G, D ve E sütunları var. Memur harflerin anlamını biliyor, söylemek için kalkıp kapıyı kapattı.", 75, bayrak("t45_varlik_hesabi") + azinlik(-9) + borc(6) + bati(5) + itibar(5) + pop("neutrality", -0.02), _nb("t45_varlik_hesabi"))
sebep("azinlik", "vakif", "Çatı İzni", "Kilise, havra ve okul vakıflarının malları ve tamir izinleri. Papaz on dört yıl önceki dilekçenin cevabını aldı. Çatı o arada çökmüştü, yenisi için dilekçe gerekmedi.", 55, bayrak("t45_vakif_iade") + azinlik(-7) + bati(3) + itibar(3), _nb("t45_vakif_iade"))
sebep("azinlik", "kibris", "Adada İki Dil", "Lefkoşa için hazır bir teklif: ne taksim ne enosis, iki toplumun ortak devleti. Atina taslağı okurken gülmedi, bu iyiye işaret. (Gerçekte benzer bir formül 1959'da bulundu, uzun yaşamadı.)", 90, bayrak("t45_kibris_formul") + ksil("t45_kibris_gerginligi") + azinlik(-6) + itibar(5) + bati(4) + sd(-0.02) + varsa("GRE", opinyon("GRE", "t45_yardim")), _nb("t45_kibris_formul"), kosul("itibar", 25) + "date > 1948.1.1\n")

# Kolay Yol: bugün işe yarar, kalıcı bir sebep bırakır
for d, k, ad, acik, etki in [
 ("ekmek", "fiyat", "Fiyat Polisi", "Bakkalın terazisine bir memur dikildi. Fiyat düştü. Ekmek de düştü, tezgâhın altına.", gecim(-12) + kurum(-2)),
 ("doviz", "para", "Matbaa Gece de Çalışsın", "Merkez Bankası'nın ışığı sabaha kadar yandı. Sabah herkesin cebi doluydu, öğlen etiketler değişti.", borc(-12) + gecim(5) + pp(30)),
 ("kisla", "pasa", "Paşalara Arpalık", "Emekli generale banka yönetim kurulu. Toplantıda uyudu, maaş uyanıktı. Kantindeki yüzbaşı haberi okuyup gazeteyi katladı.", subay(-14) + pp(10)),
 ("dogu", "dogu", "Bir Tabur Daha", "Karakol sayısı ikiye katlandı. Raporda “asayiş berkemal” yazıyor. Köyde köpekler bile havlamıyor, müfettiş bunu da iyiye yordu.", dogu(-14) + kurum(-3) + itibar(-3)),
 ("azinlik", "miting", "Kürsüden Bir Komşu Göster", "Kıbrıs için miting, kalabalık büyük, alkış uzun. Hatip kürsüden inerken kendi terzisini gördü. Terzi alkışlamıyordu, el sallıyordu.", azinlik(9) + pp(60) + sd(0.05) + pop("fascism", 0.01))]:
    karar(f"t45_dr_{d}", f"t45_ky_{k}x", "Kolay Yol: " + ad, acik + "\\n\\n§RKalıcı bir sebep bırakır.§!", 10, bayrak(f"t45_kolay_{k}") + etki + "add_to_variable = { var = t45_kolay value = 1 }\n", _nb(f"t45_kolay_{k}") + _nb(CZ(d)), "", bir_kez=True, ai=0)

# ---------------------------------------------------------------- Büyük çözümler: her dert için biri seçilir, biri ötekini kapatır
def cozum(d, k, ad, acik, bedel, hemen, sonuc, sart, gun=365):
    f = f"t45_cb_{d}"
    karar(f"t45_dr_{d}", f"t45_cz_{k}", "Büyük Çözüm: " + ad, acik + "\\n\\n§YBu dert için tek bir büyük çözüm seçilir.§!", bedel, bayrak(f) + hemen, _nb(f), sart, bir_kez=True, sure=gun, bitince=bayrak(CZ(d)) + sonuc, ai=1)
cozum("moskova", "atlantik", "Atlantik Kapısı", "Yalnız olmayan bir ülkeye nota yazmak zordur. Bedeli: kapının anahtarı ortak.", 90, pp(-10), sov(-12) + bati(5) + "army_experience = 20\n", "OR = {\n\thas_country_flag = t45_natoda\n" + gir(vu("t45_west", 50)) + "\n}\n", 180)
cozum("moskova", "komsu", "Sessiz Komşu", "Üs yok, ittifak yok, her yıl yenilenen sıkıcı bir antlaşma var. Hariciyede bir kâtip yalnız virgüllere bakıyor.", 90, bati(-8), sov(-18) + itibar(3), _nb("t45_natoda") + "NOT = { has_idea = t45_sovyet_ustleri }\n" + kosul("sov", 55, False), 180)
cozum("moskova", "kirpi", "Kirpi", "Kars'tan Erzurum'a her köyün bir planı, her okulun bir sığınağı var. Kimseyi yenmez, kimseye de yutulmaz.", 110, gecim(6) + borc(4), sov(-14) + sd(0.08) + "army_experience = 30\n" + bina(353, "infrastructure"), "has_idea = t45_erzurum_hatti\n", 210)
cozum("ekmek", "toprak", "Kanun Sonuna Kadar", "On yedinci madde, kadastro, tapu, tohum, öküz. Ağa Meclis'te, köylü tarlada, kadastrocu ikisinin arasında.", 165, ist(-0.06) + pop("neutrality", -0.03), gecim(-12) + ist(0.08), "has_country_flag = t45_toprak_tuttu\n")
cozum("ekmek", "traktor", "Traktör ve Kasaba", "Traktör gelince açıkta kalan yarıcıya kasabada iş. Un fabrikası, kiremit ocağı, bir de sinema. Yarıcı ilk maaşıyla sinemaya gitti, filmde traktör vardı.", 150, borc(9), gecim(-10) + bina(344, "industrial_complex") + bina(346, "industrial_complex"), kosul("borc", 65, False))
cozum("ekmek", "kooperatif", "Ortağın Harmanı", "Kredi, ambar ve pazar köylünün ortaklığında. Başkan her yıl değişiyor, bu yüzden hesap defteri okunaklı.", 150, pp(-20), gecim(-10) + kurum(5) + ist(0.04), kosul("kurum", 28))
cozum("doviz", "plan", "Plan ve Çelik", "Önce elektrik, sonra ara malı, en son ağır sanayi. Sıra atlayan bakan kapıda bekletiliyor.", 180, borc(9) + gecim(3), bina(355, "industrial_complex", 2) + bina(343, "industrial_complex") + bina(347, "industrial_complex"), "has_country_flag = t45_d_plan\n", 540)
cozum("doviz", "pazar", "Dünyaya Mal Satan Ülke", "Döviz kuru yalan söylemeyecek, liman çalışacak. Kısa vadede ekmek pahalanır, uzun vadede dikiş makinesi yerlidir.", 150, gecim(7) + ist(-0.03), borc(-15) + bina(339, "industrial_complex", 2) + bina(344, "industrial_complex") + itibar(4), _b("t45_ihracat"), 450)
cozum("doviz", "ortak", "Ortaklı Fabrika", "Yabancı sermaye gelsin, ustası bizden, patentin süresi yazılı. Avukat sözleşmenin son sayfasını başa aldırdı.", 150, bati(4) + sov(4), bina(347, "industrial_complex", 2) + bina(797, "industrial_complex") + borc(6), kosul("bati", 50), 400)
cozum("hurriyet", "kanun", "Kanunla: İktidara Fren", "Yargıç güvencesi, kanunu denetleyen mahkeme, ispat hakkı. Kendi elini kendin bağlıyorsun, düğümü de sağlam atman isteniyor.", 165, pp(-50), kurum(12) + bayrak("t45_fren_ispat") + bati(4), "has_country_flag = t45_d_hakim\n" + kosul("kurum", 40))
cozum("hurriyet", "sandik", "Sandıkla: Kaybetmeyi Öğrenmek", "Nispi temsil, tarafsız radyo, kaybedene mikrofon. İlk prova: belediye seçimini kaybettin, başkan anahtarı kapının altına bırakmadı, eliyle verdi.", 165, pop("democratic", 0.03) + pp(-30), kurum(12) + rejim(0.1) + bayrak("t45_erken_secim") + itibar(4), "has_country_flag = t45_serbest_secim\n" + kosul("kurum", 38))
cozum("hurriyet", "yerel", "Aşağıdan: Dernek, Sendika, Köy Meclisi", "Hürriyet Ankara'da ilan edilmez, kahvede alışılır. Köy meclisi ilk kararını aldı: çeşme. İkincisinde kavga çıktı, kimse jandarma çağırmadı.", 150, subay(4) + gecim(2), kurum(12) + ist(0.05) + dogu(-4), kosul("kurum", 32) + "NOT = { has_idea = t45_sansur }\n" + "has_country_flag = t45_jandarma_cekildi\n", 480)
cozum("kisla", "maas", "Yüzbaşının Ay Sonu", "Maaş, lojman, emeklilik, tayinde kura. Bakkal veresiye defterini kapatıp yüzbaşıya hediye etti.", 140, borc(7) + gecim(3), subay(-16) + bayrak("t45_fren_kisla"), "")
cozum("kisla", "sivil", "Sivil Bakan, Açık Bütçe", "Paşa bakana rapor verir, bakan Meclis'e. İlk toplantıda bakan en uzun masanın kısa tarafına oturdu. Oturduğu yer o günden sonra masanın başı sayıldı.", 165, subay(8) + pp(-30), subay(-22) + kurum(7) + bayrak("t45_fren_kisla"), kosul("kurum", 42))
cozum("kisla", "kucuk", "Küçük, Zırhlı, Meşgul", "Yarısı kadar asker, iki katı telsiz. Meşgul ordunun siyasete vakti kalmıyor; kalan vakitte tankı tamir ediyorlar.", 150, "add_manpower = 40000\n" + gecim(-4) + sov(4), subay(-16) + "army_experience = 40\n" + bayrak("t45_fren_kisla") + fikir_sil("t45_silah_altinda"), "OR = {\n\thas_country_flag = t45_natoda\n\thas_idea = t45_truman_yardimi\n\thas_country_flag = t45_bitti_moskova\n}\n")
cozum("dogu", "esit", "Aynı Kanun", "Diyarbakır'da geçen usul Denizli'dekinin aynısı. 1943'te Van'ın Özalp ilçesinde otuz üç köylüyü kurşuna dizdiren emrin dosyası da sonuna kadar açık. Savcı dosyanın ağırlığını tarttı, evrak çantasına sığmadı.", 165, subay(8) + pp(-30), dogu(-15) + kurum(7) + itibar(4), "has_country_flag = t45_mufettis_kalkti\nhas_country_flag = t45_surgun_donus\n")
cozum("dogu", "kalkinma", "Yol, Toprak, Fabrika", "Diyarbakır'da dokuma, Van'da iskele, ağanın köyünde tapu. Ağa fabrikaya ortak olmak istedi; ilk kez izin istedi.", 180, borc(10), dogu(-13) + bina(350, "industrial_complex") + bina(800, "industrial_complex") + gecim(-3), "has_country_flag = t45_dogu_hastane\n", 540)
cozum("dogu", "dil", "İki Dilli Tabela", "İlkokulun ilk üç yılı evde konuşulan dille başlıyor, Türkçe yanına geliyor, yerine değil. Müfettiş ikinci sınıfta iki dilde de düzeltilen bir çocuk buldu: ikisinde de konuşkan. (Kurgu.)", 195, subay(10) + pop("fascism", 0.03) + pp(-40), dogu(-20) + itibar(8) + kurum(5) + ist(0.04), "has_country_flag = t45_dil_serbest\n" + kosul("kurum", 45))
cozum("azinlik", "yurttas", "Tek Sütunlu Defter", "Subaylık, memurluk, mülk ve dernek için tek kanun. Nüfus memuru din hanesinin yanındaki küçük işareti sordu; o işaretin kanunu yokmuş, alışkanlıkmış.", 165, pp(-30) + pop("fascism", 0.02), azinlik(-16) + kurum(7) + bati(5), "has_country_flag = t45_varlik_hesabi\n" + kosul("kurum", 35))
cozum("azinlik", "iade", "Zararı Öde, Anahtarı Ver", "Satılan dükkânın, mühürlenen okulun bedeli. Aşkale'den dönen kürkçü parayı saydı, yarısını geri uzattı: “Bu faizi değil, çay parası.” Memur makbuz aradı.", 165, borc(10), azinlik(-18) + itibar(8) + bati(5) + ist(0.02), "has_country_flag = t45_varlik_hesabi\nhas_country_flag = t45_vakif_iade\n")
cozum("azinlik", "ada", "Ada Konuşur, Beyoğlu Dinlenir", "Kıbrıs'ta ortak devlet, İstanbul'da ve Batı Trakya'da karşılıklı güvence. Gümülcine'deki Türk öğretmenle Kurtuluş'taki Rum öğretmen aynı gün maaş aldı.", 180, pp(-40) + sd(-0.03), azinlik(-16) + itibar(6) + varsa("GRE", opinyon("GRE", "t45_ittifak")) + varsa("ENG", opinyon("ENG", "t45_yardim")), "has_country_flag = t45_kibris_formul\n")

# ---------------------------------------------------------------- Bitti
SP = {
 "moskova": ("Kuzeyde Sakin Sınır", "Arpaçay'ın iki yakasında çamaşır kuruyor. Nöbetçi nöbet tutuyor, alışkanlıktan.", "generic_fortify_the_borders", "consumer_goods_factor = -0.03\nwar_support_factor = 0.05\narmy_core_defence_factor = 0.1"),
 "ekmek": ("Tok Sofra", "Karneyi görmemiş bir kuşak ilkokula başladı. Öğretmen karneyi anlatınca not karnesi sandılar.", "generic_agrarian_reform", "stability_factor = 0.08\nmonthly_population = 0.1\nconsumer_goods_factor = -0.03"),
 "doviz": ("Kendi Çivisi", "Çivi, şeker, ampul, torna. Hepsinin üstünde aynı iki kelime.", "generic_central_management", "production_speed_buildings_factor = 0.1\nindustrial_capacity_factory = 0.1\ntrade_opinion_factor = 0.1"),
 "hurriyet": ("Kaybedenin Evi", "Bu ülkede seçim kaybeden akşam evinde yemek yiyor. Dünyada sanıldığından az yerde böyle.", "generic_democratic_drift_bonus", "stability_factor = 0.1\nresearch_speed_factor = 0.06\npolitical_power_factor = 0.05"),
 "kisla": ("Kışlasında Asker", "Harbiyeliler törenden sonra sinemaya gidiyor. Radyoevinin kapısında bir bekçi var, o da emekli postacı.", "generic_morale_bonus", "army_org_factor = 0.05\nexperience_gain_army_factor = 0.1\nstability_factor = 0.05"),
 "dogu": ("Aynı Hava Durumu", "Radyo hava durumunu sayarken Hakkâri'yi de söylüyor. İki dilde soğuk.", "generic_pp_unity_bonus", "stability_factor = 0.07\nmonthly_population = 0.05\nproduction_speed_buildings_factor = 0.05"),
 "azinlik": ("Aynı Çarşı", "Beyoğlu'nda kepenkler her sabah aynı gürültüyle açılıyor. Kimin hangi bayramda kapattığını çarşı ezbere biliyor.", "generic_flexible_foreign_policy", "trade_opinion_factor = 0.15\nresearch_speed_factor = 0.04\nstability_factor = 0.04")}
for d, (a, t, r, m) in SP.items(): fikir("t45_bitti_ruh_" + d, a, t, r, m)
def bitti(n, bas, met, sec, resim, notu):
    d = SIRA[n]; ruh = fikir_ekle("t45_bitti_ruh_" + d)
    O(f"t45.{500 + n}", "Bitti: " + bas, met + "\\n\\n§GBu dert bir daha gelmeyecek.§!", [(a, ruh + e + sonra(510 + n, 420), 8 - i) for i, (a, e) in enumerate(sec)], resim, {"n": notu})
bitti(0, "Nöbetçinin Çamaşırı", "Kars'ta sınır karakolu. Aylardır ne nota var ne manevra. Karşı kuledeki nöbetçi sabah çamaşırını korkuluğa astı. Bizimki rapor yazdı: “Gömlek, iki. Çorap, tek.” Yüzbaşı raporu okudu, arşive kaldırdı, sonra geri alıp duvara astı.", [("Askerin yarısı harmana gitsin.", gecim(-8) + "add_manpower = 60000\n" + ist(0.05)), ("Nöbet sürsün, çorabın teki bulunana kadar.", sd(0.05) + pp(120))], P + "turkish_soldiers", "Büyük tehlikelerin bittiği gün belli olmaz. Bir sabah raporda yazacak şey kalmamıştır.")
bitti(1, "Artan Ekmek", "Ankara'da bir fırıncı akşam dört ekmek artırdı. Şaşırdı, saydı, yine dört. On yıl önce bu kapıda karne yırtılıyordu. Ekmekleri kuşlara ufaladı; kuşlar alışık değildi, biraz bekledi.", [("Artan para okula.", itibar(5) + kurum(3) + ist(0.05)), ("Artan para makineye.", bina(346, "industrial_complex") + bina(344, "industrial_complex"))], OL, "Açlığın tarihi yazılır, tokluğunki yazılmaz. Oysa ikincisi daha çok iş ister.")
bitti(2, "Çivi", "Karabük'ten bir sandık çivi geldi, üstünde yabancı harf yok. Marangoz birini aldı, çaktı, eğildi. İkincisi girdi. “Bu oldu,” dedi. Eğileni cebine attı; evde çekmecede İsveç, Alman, Amerikan çivilerinin yanına koyacak.", [("Borcun son taksitini öde.", borc(-15) + bati(4) + itibar(5)), ("Bir fabrika daha.", bina(347, "industrial_complex") + bina(355, "industrial_complex"))], P + "upheaval_celebration", "Bir ülke kendi çivisini yapınca zengin olmaz. Ama fiyatını başkasına sormaz.")
bitti(3, "Anahtar", "Bir belediye seçimini iktidar kaybetti. Ertesi sabah eski başkan yenisine anahtarları verdi: kapı, kasa, arşiv, bir de ne olduğunu kimsenin bilmediği küçük bir tane. Bir saat oturdular, hangi musluğun aktığını anlattı. Gazeteler haberi dördüncü sayfaya koydu.", [("Dördüncü sayfa. İşte başardık.", ist(0.08) + bati(8) + itibar(6)), ("Küçük anahtarın kilidini bulun.", kurum(6) + pp(150))], MEC, "İktidarı almak haberdir, bırakmak değildir. Bırakmak haber olmaktan çıktığı gün iş bitmiştir.")
bitti(4, "Marş", "Radyoda sabah marş çaldı. Bir zamanlar bu saatte marş çalınca insanlar pencereye koşardı. Bu kez kimse koşmadı: programda yazıyormuş, bando günü. Albay evde tıraş olurken eşlik etti, detone.", [("Harbiye'ye kütüphane.", itibar(4) + "army_experience = 30\n"), ("Terhis olan subaya fabrika.", bina(49, "arms_factory") + "army_experience = 15\n")], P + "turkish_soldiers", "Ordusu siyasetten çekilen ülkede tarihçinin işi azalır. Şikâyetçi değiliz.")
bitti(5, "Vanlı Doktor", "Van Devlet Hastanesi'nin yeni doktoru Vanlı. Çocukken bu kapıdan tercümanla girmişti. İlk hastası yaşlı bir kadın, derdini anlattı, sonra durdu: “Sen anladın.” Doktor reçeteyi iki dilde yazdı. Eczacı ikisini de okudu, ilaç aynı ilaçtı.", [("Radyo hava durumunda Hakkâri'yi de söylesin.", ist(0.08) + itibar(6)), ("Bir üniversite. Van'a.", borc(6) + kurum(5) + itibar(8) + bina(800, "infrastructure"))], YAZ, "Bu meseleye onlarca yıl “yok” dendi, sonra “terör”. Kurgu olan bu sahnede ikisi de denmiyor: hasta, doktor, eczacı.")
bitti(6, "Kepenk", "Beyoğlu'nda Rum terzinin çırağı Müslüman, kalfası Ermeni, muhasebecisi Yahudi. Radyo Kıbrıs haberini okudu. Dükkânda kimse kepenge bakmadı; müşteri paçasının kısa olduğunu söylüyordu. Haklıydı, kısaydı.", [("Paçayı uzatın.", ist(0.06) + itibar(8) + bati(5)), ("Gidenlere mektup yaz: dükkân duruyor.", itibar(10) + borc(3) + "add_manpower = 8000\n")], YAZ, "Gerçekte o dükkânların çoğu el değiştirdi. Bir şehrin kaybettiği insanları saymak kolay, kaybettiği kısa paçaları saymak zordur.")

# ---------------------------------------------------------------- Başarının faturası: her çözüm yeni, daha küçük bir soru doğurur
for n, (bas, met, sec, resim, nt) in enumerate([
 ("Korku Gidince", "Moskova susalı bir yıl oldu. Parti grubunda ilk kez herkes ayrı şey söylüyor. Eskiden biri “Kars” derdi, salon ayağa kalkardı. Dün biri yine dedi, arka sıradan soru geldi: “Yol ne oldu?”", [("Yolu konuşalım.", kurum(4) + ist(0.02) + pp(-40), 9), ("Yeni bir düşman bul.", pp(80) + kurum(-5) + sd(0.03) + "add_to_variable = { var = t45_kolay value = 1 }\n", 3)], MEC, "Dış tehlike en ucuz tutkaldır. Kuruyunca parçaların aslında hiç yapışmadığı görülür."),
 ("Ucuz Buğday", "Ambarlar dolu, çiftçi kızgın: fiyat düştü. Traktörün taksidi düşmedi. Açlıkta susan köy, toklukta kongreye otuz kişi yolladı. İlk kez pankartta imla hatası yok.", [("Taban fiyat.", borc(7) + ist(0.04), 8), ("Kooperatif kendi pazarını kursun.", kurum(4) + gecim(2) + pp(-40), 6)], PROT, "Aç insan ekmek ister, tok insan hak. İkincisine şaşıran hükümet birincisinin bittiğini anlamamıştır."),
 ("Islık Saati", "Fabrikada vardiya ıslığı çaldı, kimse çıkmadı, kimse de çalışmadı. İşçi sözcüsü gömleğinin cebinden hesap kâğıdını çıkardı: çivi başına düşen kâr. Kâğıdın arkasında kızının matematik ödevi var, notu yüksek.", [("Masaya otur, payı konuş.", gecim(-3) + kurum(4) + pp(-50), 8), ("Islığı ikinci kez çal.", gecim(3) + ist(-0.05) + pop("communism", 0.02), 3)], E_ + "generic_strike", "Sanayi önce bacayı, sonra işçiyi, en son işçinin çocuğunu üretir. Hesabı o çocuk yapar."),
 ("Kaybettin", "Kurumlar çalışıyor, bu yüzden geçen hafta bir kanunun iptal edildi, bir bakanın ifade verdi, bir il kongren muhalefete geçti. Özel kalem sordu: “Bunları biz mi istemiştik?” Duvarda kendi imzan olan kanun var.", [("Evet. Çerçevesini de sil.", kurum(5) + itibar(4) + pp(-60), 9), ("Çerçeveyi çekmeceye koy.", kurum(-8) + pp(60), 2)], GOST, "Kendi koyduğu frene basıldığında kızmayan iktidar nadirdir. Fren zaten o gün içindir."),
 ("Emekli Paşanın Fıkrası", "Siyasetsiz kalan emekli paşalar hatırat yazıyor. Her hatıratta savaşı yazan kazanmış. Dördü aynı tepeyi almış. Yayınevi ciltleri yan yana koydu, tepe yoruldu.", [("Hepsini bas. Tarihçi ayıklar.", itibar(4) + subay(1), 9), ("Bir de er yazsın.", itibar(6) + ist(0.02) + pp(-20), 5)], YAZ, "Hatırat, yazanın kendine verdiği madalyadır. Yine de okunmalı: madalyanın arkasında tarih yazar."),
 ("Okuyan Gençler", "Diyarbakır'dan ilk iki yüz lise mezunu İstanbul'da. Hastaneye teşekkür ettiler, sonra ikinci sayfayı çevirdiler: kendi gazeteleri, kendi dernekleri, belediyede kendi listeleri. Vali alındı: “Daha ne istiyorlar?” Cevap ikinci sayfada yazıyordu.", [("Dernek defterini onayla.", kurum(5) + itibar(3) + ist(0.02), 9), ("Hastaneyi hatırlat.", dogu(8) + kurum(-3) + pp(40), 3)], YAZ, "Hizmet, söz hakkının yerine geçmez. Onu isteyecek insanı yetiştirir."),
 ("Dönenler", "Selanik'ten, Hayfa'dan, Marsilya'dan mektup geliyor: dönmek istiyoruz. Bazısının evinde başkası oturuyor, o da iyi niyetle almış, tapusu var. İki aile aynı salonda çay içti. Saat duvarda, ikisi de saatin kendisinin olduğunu biliyor.", [("İkisine de ev. Saati sahibine.", borc(7) + itibar(8) + ist(0.02), 8), ("Yalnız misafir olarak gelsinler.", itibar(-5) + azinlik(6), 3)], YAZ, "Haksızlık düzeltilirken ortada hep iyi niyetli biri oturur. Kanun ona da sandalye bulmalıdır.")]):
    O(f"t45.{510 + n}", "Faturası: " + bas, met, sec, resim, {"n": nt})

O("t45.2337", "Rafa Kalkan Dosya", "Hariciye arşivinde bir kavas “Kars, Ardahan, Boğazlar” yazılı dosyayı masadan aldı, rafa koydu. Cevaplanacak yeni nota yok. Moskova'nın gözü Berlin'de, Washington'unki Atina ile Ankara'da. Dosya kapanmadı, yalnız üstüne başka dosyalar geldi. Kavas etiketin yanına kurşun kalemle yazdı: “Açılırsa haber verin.”\\n\\n§YSovyet talepleri artık gündemin başında değil.§! Bunu sen bitirmedin, dünya değişti. Bundan sonrası tarlada, çarşıda, sandıkta.", [
    ("Kurşun kalemi sil, mürekkeple yaz.", sov(-14) + bati(3) + pp(-20), 8), ("Askerin bir kısmı tarlasına dönsün.", sov(-8) + gecim(-5) + ist(0.02), 7)], GOST, {
    "n": "Krizlerin çoğu çözülmez, sahibinin başka işi çıkar. Sovyet hükümeti taleplerinden ancak Mayıs 1953'te resmen vazgeçti. Aradaki altı yılda dosya rafta durdu, borcu ve ittifakı masada."})
# ---------------------------------------------------------------- Ağırlaşan dertlerin olayları
fikir("t45_dogu_agir", "Susan Doğu", "Diyarbakır'ın doğusunda devlet var, devlete inanan az. Rapor sakin, kahveler boş.", "generic_disjointed_gov", "stability_factor = -0.06\nproduction_speed_buildings_factor = -0.06\nconscription_factor = -0.04")
fikir("t45_azinlik_agir", "Hazır Bavullar", "Kurtuluş'ta, Balat'ta, Samatya'da bavullar yatağın altında. Giden ustanın dükkânını alan, mesleğini alamıyor.", "generic_disjointed_gov", "trade_opinion_factor = -0.1\nresearch_speed_factor = -0.04\nconsumer_goods_factor = 0.03")
for d, v in (("dogu", "t45_dogu"), ("azinlik", "t45_azinlik")):
    eger(vu(v, 68) + f"NOT = {{ has_idea = t45_{d}_agir }}", f"add_ideas = t45_{d}_agir\n"); eger(va(v, 60), fikir_sil(f"t45_{d}_agir"))
esik(_nb(B("hurriyet")) + va("t45_kurum", 12) + "date > 1946.1.1\n", "t45_f_kurumkriz", 520, 1100)
esik(_nb(B("dogu")) + vu("t45_dogu", 75), "t45_f_dogukriz", 521, 1100)
esik(_nb(B("azinlik")) + vu("t45_azinlik", 72), "t45_f_azkriz", 522, 1100)
O("t45.520", "Telefonla Karar", "Hâkim duruşmayı açtı, telefon çaldı, kararı okudu. Avukat daha konuşmamıştı. Sanık sordu: “Arayan kimdi?” Hâkim numarayı bilmiyordu, sesi tanıyordu. Aynı gün üç ayrı ilde üç ayrı hâkim aynı kelimelerle karar yazdı, birinde imla hatası da aynı.", [
    ("O telefonu kestir.", kurum(8) + pp(-70), 6), ("Hatayı düzelttir.", kurum(-4) + pp(40) + bati(-5) + subay(5), 8)], MEC, {"n": "Kurum çökünce gürültü çıkmaz. İşler hatta hızlanır, çünkü kimse sormaz."})
O("t45.521", "Boş Tercüman Sandalyesi", "Bitlis'te ağır ceza. Köylü ifade veriyor, zabıt kâtibi yazmıyor: “Türkçe konuşmadı.” Tercüman sandalyesi boş, kadrosu yok, çünkü dil yok. Köylü üç saat anlattı. Zabıtta tek satır var: “Diyeceği yoktur.” Dışarıda iki yüz kişi bekliyor, onlar da sessiz.", [
    ("Sandalyeye bir adam oturt. Baştan anlatsın.", dogu(-10) + kurum(5) + subay(3) + pp(-50), 6), ("Bekleyenleri dağıt.", dogu(7) + ist(-0.05) + "add_to_variable = { var = t45_kolay value = 1 }\n", 7), ("Yol yap, unuturlar.", dogu(-4) + borc(5) + bina(350, "infrastructure"), 5)], PROT, {
    "n": "Duyulmayan şikâyet, olmayan şikâyet sayılır. Sonraki kuşak daha yüksek sesle anlatır, başka yerde.", "s": "Köylü hem Kürt hem topraksız. İki derdini de aynı kâtip yazmadı."})
O("t45.522", "Tebeşir İşareti", "Sabah Kurtuluş'ta bazı kapılarda tebeşirle yapılmış birer işaret vardı. Kapıcı silmek istedi, bekçi durdurdu: “Delil.” Öğleye kadar kimse gelmedi. Bir çocuk bütün sokağın kapılarına aynı işareti koydu, akşam kimin kapısı olduğu anlaşılmıyordu. (Kurgu.)", [
    ("Çocuğa ve bekçiye bir de polis ekle. İşareti koyanı bul.", azinlik(-12) + kurum(5) + pp(-50), 6), ("Yağmur siler.", azinlik(7) + itibar(-6) + bati(-4), 7)], YAZ, {"n": "Yağmadan önce hep bir liste vardır. Listenin yapıldığı gün kimse yağmacı değildir."})

# ---------------------------------------------------------------- Demokrat Parti'nin doğmadığı, geç doğduğu ve yenildiği dünyalar
O("t45.530", "Dört Sandalye", "7 Ocak 1946. Gerçekte bu sabah Bayar bir dilekçe verecekti. Burada Takrir kabul edildi, jandarma köyden çekildi, dilekçenin yazılacağı masa boş. Bayar, Menderes, Köprülü ve Koraltan grupta arka sırada oturuyor, kendilerine “ıslahatçılar” deniyor. Menderes güzel konuştu. Bayar bastonunu sandalyeye astı.\\n\\nMemlekette rahat bir hava var. Sana yanlışını söyleyecek bir parti yok.", [
    ("Onlara komisyonları ver.", bayrak("t45_dort_iceride") + kurum(6) + rejim(0.08) + pp(-40), 9), ("Arka sıra yeter.", bayrak("t45_dort_iceride") + pp(60) + kurum(-3), 5), ("Gidin, kurun. Karşıma geçin.", bayrak("t45_dp_kuruldu") + parti("democratic", "dp") + kurum(8) + rejim(0.15) + bati(6) + pop("democratic", 0.05), 4)], MEC, {
    "n": "Bir muhalefeti doğmadan çözen iktidar akıllıdır. Kendi yerine kimin düzelteceğini düşünmemişse şanslıdır, o da bir süre.", "k": "Partimizin içinden çıkanı partimizin içinde tuttuk. Kolay olan kovmaktı."})
O("t45.531", "Geç Gelen Tabela", "Arka sıradaki dört sandalye bu sabah boş. Köyden gelen mektuplar yine aynı kelimelerle dolu: jandarma, vergi, fiyat. Bayar dilekçeyi elden getirdi. Kâtip tarihi sordu, birlikte takvime baktılar. “Bugün,” dedi. “Geç bile.”", [
    ("Hayırlı olsun.", ksil("t45_dort_iceride") + bayrak("t45_dp_kuruldu") + parti("democratic", "dp") + rejim(0.1) + bati(5) + kurum(4) + pop("democratic", 0.08), 9), ("Dilekçede imza eksik.", ksil("t45_dort_iceride") + bayrak("t45_dp_yasak") + rejim(-0.25) + bati(-12) + ist(-0.08) + subay(8) + kurum(-10), 2)], P + "menderes_opposition", {"n": "Sebepler geri gelince sonuç da gelir, yalnız tarihi değişir."})
esik(_TEK + _b("t45_dort_iceride") + _nb("t45_dp_kuruldu") + _nb("t45_dp_yasak") + "date > 1946.6.1\n" + vu(G_, 58), "t45_f_gecdp", 531, 9000)
O("t45.532", "Rakipsiz Sandık", "21 Temmuz 1946. Seçim var, rakip yok. Müşahit sandalyesi boş duruyor. Sandık başkanı kimin adına itiraz edileceğini bilmediği için itiraz sütununu çizdi. Bir köylü kabinden çıktı: “İçeride tek isim vardı. Ben de beğenmediğimi çizdim.” Çizilen oylar sayıldı, biri çok çıktı.", [
    ("Çizilenleri de ilan et.", bayrak("t45_serbest_secim") + kurum(8) + rejim(0.1) + bati(5) + ist(0.02), 8), ("Bağımsızlara liste aç.", bayrak("t45_serbest_secim") + kurum(5) + rejim(0.12) + pop("democratic", 0.03), 7), ("Katılım yüzde yüz yaz.", kurum(-8) + bati(-8) + subay(6) + rejim(-0.1), 3)], E_ + "election_vote", {"n": "Rakibi olmayan seçimde kazanmak kolaydır. Kazandığını bilmek zordur."})
def sandik(no, yil, metin_, notu):
    O(f"t45.{no}", yil + " Sandığı", metin_, [
        ("Demokratlar kazandı. Anahtarı teslim et.", iktidar("democratic", "bayar_l", True) + bayrak("t45_bayar_secildi") + fikir_sil("t45_milli_sef") + kurum(8) + rejim(0.15) + bati(6) + ist(0.04), 10, "democratic > 0.40\n"),
        ("Bir daha kazandık. Hakkıyla.", ist(0.06) + kurum(4) + pp(100) + bati(4), 10, "NOT = { democratic > 0.40 }\n"),
        ("Sonucu bekletin.", kurum(-15) + rejim(-0.25) + subay(18) + bati(-15) + fikir_ekle("t45_hileli_sandik") + "add_to_variable = { var = t45_kolay value = 1 }\n", 1)], E_ + "election_vote", {"n": notu})
sandik(533, "1954", "Mayıs 1954. İktidarda hâlâ Halk Partisi var, ama bu kez dört yılda bir izin alarak. Meydanlarda Menderes konuşuyor, kalabalık büyük. Köy kahvesinde hesap başka yapılıyor: jandarma geldi mi, yol vergisi duruyor mu, buğday kaça? Hesap uzun sürmedi.", "Hitabet kalabalık toplar, oyu sebep verir. Sebep yoksa meydan akşam evine döner.")
sandik(534, "1957", "Ekim 1957. On iki yıldır bu sandık dürüst, kimse haber saymıyor. Halk Partisi'nin sloganı yorgun, icraatı değil. Genç bir seçmen annesine sordu: “Tek parti nasıldı?” Annesi jandarmayı anlatmaya başladı, çocuk sandığın başına geçti.", "Uzun iktidarın en zor rakibi kendi başarısıdır: çözdüğü dert unutulur, çözmediği akılda kalır.")

# ---------------------------------------------------------------- Olmayan olaylar: sebebi kalkan tarih
def olmadi(no, bas, met, etki, resim=YAZ, a="Gazeteler bunu yazmadı. Yazacak bir şey yoktu."):
    O(f"t45.{no}", "Olmadı: " + bas, met, [(a, etki, 10)], resim)
olmadi(540, "Tan Matbaası", "4 Aralık 1945. Gerçekte bu sabah kalabalık Cağaloğlu'ndaki Tan Matbaası'nı basıp makineleri parçaladı. Senin Türkiye'nde gösteriyi haber veren telefon bu kez cevap buldu. Kalabalık toplandı, slogan atıldı, polis kapının önündeydi ve yüzü kalabalığa dönüktü. Mürettip öğle yemeğinde zeytinini yedi, sayfayı bağladı.", kurum(5) + bati(4) + rejim(0.03) + ist(0.02))
olmadi(541, "Fakültede Tasfiye", "1947. Gerçekte Boratav, Boran ve Berkes'in kürsüleri kapatıldı; bir kısmı yurtdışına gitti. Burada senato toplandı, bir sağcı ve bir solcu profesör aynı önergeyi imzaladı, ikisi de ötekinin kalemini kullanmamaya dikkat etti. Ders çarşamba günü saat dokuzda. Boratav masalın dördüncü türünü anlatıyor.", kurum(4) + itibar(6) + "add_tech_bonus = { name = t45_ordprof bonus = 0.5 uses = 1 category = electronics }\n")
olmadi(542, "Arslanköy'ün Sandığı", "1947. Gerçekte Mersin'in Arslanköy'ünde kadınlar seçim sandığını jandarmaya vermemek için üstüne oturdu, köylüler yargılandı. Burada jandarma karakolunda, sandık okulda. Oylar köyün önünde sayıldı, muhtar değişti. Kadınlar sandığın üstüne değil, sıraya oturdu. Kimse onların adını öğrenmedi, buna sevindiler.", kurum(4) + ist(0.03))
olmadi(543, "1951 Tevkifatı", "Gerçekte bu sonbahar Sansaryan Han'ın ışıkları hiç sönmedi, yüz elliden çok insan tutuklandı. Burada savcı delil istedi, emniyet kanaat gönderdi. Savcı kanaati geri yolladı: “Posta pulu eksik.” Dosya inceldi, beş kişi ifade verdi, akşam evlerinde yemek yediler.", kurum(5) + itibar(3) + bati(-2))
olmadi(544, "Ceza Alan Şehir", "1954 yazı. Gerçekte muhalefete oy veren Kırşehir il olmaktan çıkarıldı. Burada tasarı komisyona geldi. Komisyon başkanı kendi seçim bölgesini düşündü, raporu cebine koydu. Kırşehir'de vali konağının perdeleri yıkanıp yeniden asıldı. Levhacı o gün bir bakkal tabelası yazdı.", kurum(5) + ist(0.03))
olmadi(545, "1957 Sandığı", "Ekim 1957. Gerçekte iktidar yarının altında oyla üçte ikiden çok sandalye aldı. Burada oyların yarısı, sandalyelerin yarısı. Koalisyon pazarlığı on bir gün sürdü, bir bakanlık için üç kişi aynı ceketi giydi. Kışlada yüzbaşılar sonucu radyodan dinledi, kanalı değiştirdi.", kurum(6) + ist(0.04) + subay(-8) + pp(-40))
olmadi(546, "Radyoda İsim Listesi", "1958 güzü. Gerçekte radyo her akşam Vatan Cephesi'ne katılanların adını okudu. Burada o saatte muhalefet lideri konuşuyor, ertesi gün iktidar. Dinleyiciler ikisinde de çayı aynı yerde koydu. En çok mektubu ikisinin arasındaki türkü aldı.", kurum(4) + itibar(4))
olmadi(547, "Dokuz Subay", "Aralık 1957. Gerçekte Binbaşı Samet Kuşçu arkadaşlarını ihbar etti. Burada Kuşçu bu akşam lojmanda tavla oynuyor. Rakibi, ihbar edeceği adamlardan biri. Maaş ayın son günü de cepteydi, konuşulacak konu kalmadı. Kuşçu yenildi, bunu da kimseye ihbar etmedi.", subay(-6) + "army_experience = 10\n", P + "turkish_soldiers")
olmadi(548, "On Beş Milletvekili", "18 Nisan 1960. Gerçekte bugün Tahkikat Komisyonu kuruldu, otuz dokuz gün sonra da tanklar çıktı. Burada önergeyi yazan milletvekili kâğıdı arkadaşlarına gezdirdi. Biri mahkemeyi hatırlattı, biri gelecek seçimi, biri de karısının ne diyeceğini. Kâğıt uçak oldu, kürsünün önüne indi. Zabıtta yok.", kurum(6) + subay(-10) + ist(0.05) + bayrak("t45_erken_secim"), MEC)
olmadi(549, "Galata Rıhtımında Bavullar", "1948 güzü. Gerçekte binlerce Yahudi yurttaş bu rıhtımdan ayrıldı; sebebi yalnız 1942 değildi, ama 1942 de bavuldaydı. Burada defter açıldı, para ödendi. Gidenler yine var, rıhtım dolu değil. Balat'ta bir kuyumcu vitrinini boyuyor. Komşusu sordu: “Ne zaman?” “Kuruyunca,” dedi.", itibar(5) + azinlik(-4) + gecim(-2))

# ---------------------------------------------------------------- Beş dert bitti
eger(_b(B("doviz")) + vu("t45_borc", 50), ekle("t45_borc", -2))
bes = "set_variable = { t45_bittisay = 0 }"
M.append(bes)
for d in SIRA: eger(_b(B(d)), ekle("t45_bittisay", 1))
eger(vu("t45_bittisay", 5) + _nb("t45_bes_bitti"), bayrak("t45_bes_bitti") + "country_event = { id = t45.560 days = 20 }\n")
eger(vu("t45_bittisay", 7) + _nb("t45_yedi_bitti"), bayrak("t45_yedi_bitti") + "country_event = { id = t45.561 days = 20 }\n")
fikir("t45_dertsiz", "Dertleri Küçülen Ülke", "Gazetede kavga var: otobüs saatleri. Yurtdışından bir profesör gelip sordu: nasıl yaptınız? Herkes başka bir gün söyledi.", "generic_pp_unity_bonus", "stability_factor = 0.1\npolitical_power_factor = 0.15\nresearch_speed_factor = 0.08")
O("t45.560", "Küçük Dertler", "Bakanlar Kurulu gündemi: Kadıköy vapurunun saati, okul sütünün sıcaklığı, bir köyün adındaki harf. Yaşlı kâtip 1945'in gündem defterini çıkardı. O sayfada Kars, karne, kışla yazıyordu. İki sayfayı yan yana koydu. Yeni sayfadaki kavga daha uzun sürmüştü.\\n\\n§GYedi ana dertten beşini bitirdin.§! Geriye kalanlar ve çocukların soracakları duruyor.", [
    ("Vapur on dakika erken kalksın.", fikir_ekle("t45_dertsiz") + itibar(10), 10)], MEC, {"n": "İyi yönetilen ülkenin tarihi sıkıcı okunur. Bu, tarihçiye verilebilecek en güzel sıkıntıdır."})

O("t45.561", "Yedinci Dosya", "Kâtip 1945'in gündem defterini yine çıkardı. Kars, karne, çivi, sandık, kışla, Doğu, komşu: yedi satırın yedisi de çizili. Defterin sonunda boş sayfalar kalmış. Torununa verdi, resim yapsın diye. Çocuk ilk sayfaya bir ev çizdi, kapısını açık bıraktı.\\n\\n§GYedi ana derdin hepsini bitirdin.§! Bu ülke artık senin kurduğun ülke. Bundan sonraki dertler onun kendi dertleri.", [
    ("Kapı açık kalsın.", ist(0.1) + itibar(15) + pp(300), 10)], P + "upheaval_celebration", {"n": "Böyle bir ülke olmadı. Olamayacağını söyleyen belge de yok. Tarihçinin elinden gelen, kapıyı aralık bırakmaktır."})
# ---------------------------------------------------------------- Uyarılar ve son sınav: 1955, 1957, 1959
O("t45.550", "Hazır Bekleyen Kuvvet", "28 Ağustos 1955. Lefkoşa'dan mektup gelmişti: bugün Kıbrıs'ta Türklere saldırılacak. İstanbul'da valilik bir misillemeden korktu, polisi hazır tuttu. Gün olaysız bitti. Emniyet müdürü soruyor: kuvvet dağılsın mı? Fazla mesai defteri kabarmış, çay parası da yazılmış.", [
    ("Dağılsın. Korkulan olmadı." + T, pp(20), 10), ("Eylül bitene kadar yerinde kalsın.", bayrak("t45_hazirlik") + pp(-45) + kurum(2), 4)], MEC, {
    "n": "Dokuz gün sonra aynı şehirde aynı kuvvet lazım oldu. Demek ki tehlike öngörülmüştü. Öngörmek ayrı iştir, beklemek ayrı."})
O("t45.551", "Spaak'ın Kâğıdı", "Mayıs 1957. NATO'nun yeni genel sekreteri Spaak bir öneri gösterdi: ne Yunanistan'a ne ikiye bölünmüş, bağımsız bir Kıbrıs. Ankara'da resmî cümle hâlâ “ya taksim ya ölüm”. Genç bir diplomat kâğıdı iki kez okudu, sonra sustu. Çok makul şeyler tehlikelidir.", [
    ("Reddet." + T, pp(40) + sd(0.03) + azinlik(3), 10), ("Konuşalım.", bayrak("t45_kibris_formul") + ksil("t45_kibris_gerginligi") + azinlik(-8) + itibar(6) + bati(5) + pp(-60) + sd(-0.03) + pop("fascism", 0.01), 4)], P + "inonu_diplomacy", {
    "n": "Ankara iki yıl sonra buna benzeyen bir antlaşmayı imzaladı. Aradaki 1958 yazında adada yüzden fazla insan öldü.", "t": "Taksim derken haritaya baktık. Haritada komşu köyler görünmüyor."})
O("t45.552", "Kırk Dokuzlar", "17 Aralık 1959. Elli Kürt öğrenci, yazar, avukat aynı gün tutuklandı. Musa Anter de aralarında; o yaz Diyarbakır'da Kürtçe bir şiir basmıştı, konusu bir buğday böceği. İstihbarat birkaç gün önce yazmıştı: kırk elli kişi alınırsa bu iş uzun süre durur. Biri hücrede öldü. Adları Kırk Dokuzlar kaldı.", [
    ("Rapora uy." + T, dogu(14) + kurum(-5) + itibar(-4) + pp(40) + subay(-3), 10), ("Hepsini bırak. Şiiri de geri ver.", dogu(-8) + kurum(7) + itibar(4) + pp(-70) + subay(6), 4), ("Dosyayı açık mahkemeye gönder.", dogu(4) + kurum(3) + pp(-20), 6)], PROT, {
    "n": "Rapor, tutuklamanın işi durduracağını hesaplamıştı. Tutuklananlar sonraki kuşağın bildiği isimler oldu. Hesap tersine çalıştı.", "s": "Buğday böceğinden devlet sırrı çıkardılar. Böcek beraat etti."})
O("t45.553", "Olmadı: Kırk Dokuzlar", "17 Aralık 1959. Gerçekte bugün elli Kürt öğrenci, yazar ve avukat tutuklandı. Burada Diyarbakır'da iki dilli bir gazetenin sıradan bir sayısı çıktı: pamuk fiyatı, kayıp koyun, Musa Anter'in köşesi. Savcı bulmacanın Kürtçe yarısını çözemedi, gazeteyi arayıp cevabı istedi. Yarın yayımlanacakmış. (Kurgu.)", [
    ("Savcı yarını beklesin.", ist(0.03) + kurum(4) + itibar(4), 10)], YAZ, {"n": "Bir gazetenin sıradan olabilmesi için önce yasak olmaktan çıkması gerekir. Sıradanlık, uzun bir mücadelenin sonucudur."})

kategori("t45_dertler", "Ana Dertler", "1945'in Türkiye'si yedi dertle uyanıyor. Savaştan kalanı erken kapanır, köyden doğanı sonra gelir. Olaylar bu dertlerden doğar: sebebi kalkan kavga çıkmaz, bitirdiğin dert geri dönmez.\\n" + GENEL +
         "\\n\\nHer dert, memleketin gündemine girdiği gün aşağıda kendi başlığıyla açılır: sebepleri, sebebi kaldıran kararlar, aralarından birini seçeceğin üç büyük çözüm. §RKolay Yol§! bugünü kurtarır, yarına yeni bir sebep bırakır.", oncelik=188)
yaz("common/scripted_effects/t45_dert.txt", "# Demokratların gücü: sebeplerin toplamı\nt45_dp_hesap = {\n" + gir("\n".join(HESAP)) + "\n}\n")
yaz("common/scripted_effects/t45_dert.txt", "# Yedi ana dert: sebepler, sayaçlar, bitiş ve Demokratların gücü\nt45_dert_ay = {\n" + gir("\n".join(M)) + "\n}\n")
