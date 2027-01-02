"""Siyasal beyanatlar: dönemin birebir, kaynaklı sözleri üç katmanda oyuna girer.

BÜYÜK  : tam olay. Oyuncu cevap verir, susturur, cevabı başkasına bırakır ya da kendi beyanatını verir; her yolun sonucu vardır.
ORTA   : bir ya da iki seçenekli kısa olay.
MANŞET : olay açmaz, oyunu durdurmaz. "Günün Gazetesi" karar başlığında son üç manşet okunur.

Kurallar: söz birebir alıntıdır ve kaynağı notta yazar (derleme: arastirma/ klasöründeki beyanat dosyaları). Her beyanat, sözün söylenebildiği
gidişata bağlıdır (hükümet, bayrak, gösterge); koşul tutmuyorsa hiç gelmez. Alternatif gidişatta gerçek kişiye söz uydurulmaz.
Olaylar ortak t45_ara aralığına ve kendi t45_byn_ara aralığına (1950'ye kadar 90, sonra 50 gün) uyar; uygun olanlar arasından kura çekilir; manşetler ayda en çok bir tane düşer.
Kimlikler 2500-2799. icerik.milli'den önce içe aktarılır.
"""
import dsl
import re
from dsl import *
from icerik.temel import _b, _nb, _TEK, _DEM, _NKOM, _NFAS, NU_, ARA
from icerik.olaylar import O, P
from icerik.surec import S_M
from icerik.dert import azinlik

PR = "\\n\\n"
CUNTASIZ = _nb("t45_cunta")
CHP = _TEK + CUNTASIZ                                    # tek parti ya da CHP hükümeti
DPH = _DEM + _b("t45_bayar_secildi") + NU_ + CUNTASIZ    # seçimle gelmiş Demokrat Parti hükümeti
DPM = _TEK + _b("t45_dp_kuruldu") + _nb("t45_dp_yasak") + CUNTASIZ   # DP muhalefette
YER = {"kursu": ("Meclis kürsüsü", P + "opposition_party"), "radyo": ("Radyo", "GFX_report_event_generic_read_write"),
       "gazete": ("Gazete", "GFX_report_event_generic_read_write"), "meydan": ("Meydan", P + "political_rally"),
       "beyanname": ("Beyanname", "GFX_report_event_generic_read_write"), "dis": ("Dış basın", P + "inonu_diplomacy"),
       "kulis": ("Kapalı oturum; söz gazeteye düşmedi, sonradan aktarıldı", P + "opposition_party"), "kongre": ("Parti kongresi", P + "political_rally"),
       "mektup": ("Mektup", "GFX_report_event_generic_read_write"), "kitap": ("Kitap", "GFX_report_event_generic_read_write"),
       "basin": ("Basın toplantısı", "GFX_report_event_generic_read_write")}
def KL(s, n): return f"check_variable = {{ var = t45_kl_{s} value = {n} compare = equals }}\n"   # koltukta kim oturuyor (koltuk.py)
SANSURSUZ = "NOT = { has_idea = t45_sansur }\n"
# 1950'ye kadar olay zaten sık, sonrası seyrek: beyanat aralığı ona göre
BYN_ARA = "if = {\n\tlimit = { date < 1950.1.1 }\n\tset_country_flag = { flag = t45_byn_ara days = 90 value = 1 }\n\telse = { set_country_flag = { flag = t45_byn_ara days = 50 value = 1 } }\n}\n"
ADAY = []   # (no, koşul, gün, ağırlık): uygun olanlar arasından kura çekilir, listedeki ilk olan kazanmaz
MANSET = []   # (sıra no, metin)
BASKI = []    # gazetenin baskı denetimleri: on iki günde en çok bir yeni manşet (nabiz.py her gün çağırır)
AYLAR = {a: i + 1 for i, a in enumerate("Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split())}


def _taze(son, metin):
    """Metni belli bir ayın haberiyse pencere o aydan iki ay sonra kapanır: gazete eski haber basmaz."""
    m = re.match(r"(?:\d+ )?(" + "|".join(AYLAR) + r") (19\d\d)", metin)
    if not m: return son
    a = int(m[2]) * 12 + AYLAR[m[1]] - 1 + 3
    return min(son, f"{a // 12}.{a % 12 + 1}.1", key=lambda t: tuple(map(int, t.split("."))))


def _pencere(bas, son): return f"date > {bas}\ndate < {son}\n"


def beyanat(no, ad, yer, bas, son, kosul_, giris, alinti, baglam, secenek, kaynak, resim=None, ceviri=False, gun=None):
    """Tam ya da kısa olay. giris: kim, nerede, ne zaman (anlatıcı). alinti: birebir söz, tırnaksız verilir. kaynak: notta görünür."""
    assert 1 <= len(secenek) <= 4, no
    assert "“" not in alinti and '"' not in alinti, no
    govde = giris + PR + "“" + alinti + "”" + (PR + baglam if baglam else "")
    O(f"t45.{no}", ad, govde, secenek, resim or YER[yer][1], {"n": f"{YER[yer][0]}. " + ("Sözün aslı İngilizcedir, çeviridir. " if ceviri else "Söz birebirdir. ") + f"Kaynak: {kaynak}"})
    ADAY.append((no, _pencere(bas, son) + kosul_ + _nb(f"t45_byn_{no}"), gun, 30 if gun else 10))   # günü belli olan kurada öne geçer


def manset(bas, son, kosul_, metin):
    """Olay açmayan gazete satırı. metin tek paragraf: tarih ve yer, sonra birebir söz ya da haber."""
    n = len(MANSET) + 1
    loc(f"t45_ms_{n}", "\\n\\n§Y-§! " + metin)
    MANSET.append(n)
    k = _pencere(bas, _taze(son, metin)) + kosul_ + _nb("t45_ms_ay") + _nb(f"t45_ms_g{n}")
    BASKI.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n\tset_country_flag = t45_ms_g{n}\n\tset_country_flag = {{ flag = t45_ms_ay days = 12 value = 1 }}\n"
               f"\tset_variable = {{ t45_ms3 = t45_ms2 }}\n\tset_variable = {{ t45_mg3 = t45_mg2 }}\n\tset_variable = {{ t45_ms2 = t45_ms1 }}\n\tset_variable = {{ t45_mg2 = t45_mg1 }}\n"
               f"\tset_variable = {{ t45_ms1 = {n} }}\n\tset_variable = {{ t45_mg1 = 0 }}\n}}")


def bitir():
    """Manşet başlığını ve seçici metinleri yazar; bütün beyanatlar tanımlandıktan sonra çağrılır."""
    acik = "\n".join(f"AND = {{\n{gir(k)}\n}}" for _, k, _, _ in ADAY)
    dal = "\n".join(f"{w} = {{\n\tmodifier = {{\n\t\tfactor = 0\n\t\tNOT = {{\n\t\t\tAND = {{\n{gir(k, 4)}\n\t\t\t}}\n\t\t}}\n\t}}\n\tset_country_flag = t45_byn_{no}\n"
                    f"\tcountry_event = {{ id = t45.{no} days = {g or 1} random_days = {3 if g else 8} }}\n}}" for no, k, g, w in ADAY)
    S_M.append(f"if = {{\n\tlimit = {{\n{gir(_nb('t45_ara') + _nb('t45_byn_ara'), 2)}\n\t\tOR = {{\n{gir(acik, 3)}\n\t\t}}\n\t}}\n{gir(ARA)}\n{gir(BYN_ARA)}\n\trandom_list = {{\n{gir(dal, 2)}\n\t}}\n}}")
    if not MANSET: return
    loc("t45_ms_bos", ""); loc("t45_ms_yok", "\\n\\nBu günlerde kayda değer manşet yok.")
    # Ayda bir yaşlanır, iki ayı dolan düşer. Baskı kendi etkisindedir, aylık denetimde değil.
    for i in (1, 2, 3): S_M.append(f"add_to_variable = {{ t45_mg{i} = 1 }}\nif = {{\n\tlimit = {{ check_variable = {{ var = t45_mg{i} value = 2 compare = greater_than_or_equals }} }}\n\tset_variable = {{ t45_ms{i} = 0 }}\n}}")
    yaz("common/scripted_effects/t45_gazete.txt", "t45_gazete_bas = {\n" + gir("\n".join(BASKI)) + "\n}\n")
    kategori("t45_gazete", "Günün Gazetesi", "Ankara'ya gelen gazetelerin son manşetleri. Okumak için durman gerekmez; cevap gerektiren söz ayrıca önüne gelir."
             "[Root.GetT45Manset1][Root.GetT45Manset2][Root.GetT45Manset3]", "generic_political_actions", 40)
    s = ""
    for i in (1, 2, 3):
        s += f"defined_text = {{\n\tname = GetT45Manset{i}\n" + "".join(
            f"\ttext = {{\n\t\ttrigger = {{ check_variable = {{ t45_ms{i} = {n} }} }}\n\t\tlocalization_key = t45_ms_{n}\n\t}}\n" for n in MANSET) + ("\ttext = {\n\t\ttrigger = { NOT = { check_variable = { t45_ms2 > 0 } } NOT = { check_variable = { t45_ms3 > 0 } } }\n\t\tlocalization_key = t45_ms_yok\n\t}\n" if i == 1 else "") + "\ttext = { localization_key = t45_ms_bos }\n}\n"
    yaz("common/scripted_localisation/t45_beyanat.txt", s)


# Haberler: söz değil, herkesçe bilinen olay. 1945-46'da derlemeden gelen manşet az olduğu için buradadır.
for _b1, _s1, _m in [
 ("1945.6.27", "1945.8.1", "26 Haziran 1945, San Francisco. Elli ülke Birleşmiş Milletler Antlaşması'nı imzaladı. Türkiye imzalayanlar arasında."),
 ("1945.7.18", "1945.8.5", "17 Temmuz 1945, Potsdam. Truman, Stalin ve Churchill yıkılmış Berlin'in yanı başında masaya oturdu."),
 ("1945.7.27", "1945.9.1", "26 Temmuz 1945, Londra. Sandıklar açıldı: savaşı kazanan Churchill seçimi kaybetti. Yeni başbakan Clement Attlee."),
 ("1945.8.7", "1945.9.10", "6 Ağustos 1945, Hiroşima. Bir uçak, bir bomba, bir şehir. Gazeteler “atom” kelimesini açıklamaya çalışıyor."),
 ("1945.8.16", "1945.10.1", "15 Ağustos 1945, Tokyo. Japon İmparatoru radyodan teslim kararını okudu. Halkı onun sesini ilk kez duydu."),
 ("1945.9.3", "1945.11.1", "2 Eylül 1945, Tokyo Körfezi. Teslim belgesi Missouri zırhlısının güvertesinde imzalandı. İkinci Dünya Harbi bitti."),
 ("1945.10.25", "1945.12.15", "24 Ekim 1945. Birleşmiş Milletler Antlaşması yürürlüğe girdi."),
 ("1945.11.21", "1946.1.15", "20 Kasım 1945, Nürnberg. Nazi yöneticileri hâkim karşısında. Davayı dört devletin savcıları yürütüyor."),
 ("1946.1.11", "1946.3.1", "10 Ocak 1946, Londra. Birleşmiş Milletler Genel Kurulu ilk kez toplandı. Elli bir ülkenin sandalyesi var."),
 ("1946.3.6", "1946.5.1", "5 Mart 1946, Fulton. Churchill bir üniversite salonunda konuştu: Avrupa'nın ortasına bir “demir perde” indi."),
]: manset(_b1, _s1, "", _m)

# ---------------------------------------------------------------- beyanatlar (derleme geldikçe buraya eklenir)
# Parti 01 (arastirma/beyanat/24-beyanat-01). Atlananlar: B1-02, B1-06, B1-11, B1-48 modda zaten olay; B1-55 rivayet.

UZMAN = "N. Uzman, TAD 36/62 (2017)"
TUNA = "I. Tuna, Dörtlü Takrir, ÇTTAD XV/30 (2015)"
ZABIT = "TBMM Tutanak Dergisi, "
KAAN1 = "O. Kaan, DP Birinci Kongresi, Akademik Hassasiyetler 8/15 (2021)"
KAAN2 = "O. Kaan, Milli Teminat Andı, Adıyaman Üni. SBE Dergisi 14/37 (2021)"
GULMEZ = "N. Gülmez, A. Cibil Yıldırım, Yücel-Öner Davası (2021)"
DUMAN = "D. Duman, ÇTTAD XIX/39 (2019)"
KAPCI = "Kapcı, ÇTTAD XIV/29 (2014)"
ESEN = "S. Esen, Mülkiye 267 (2010)"
VURAL = "M. K. Vural, ÇTTAD XX Özel Sayı (2020)"
TEKIN = "F. Tekin (2021), Taylak 1977'den"
RED = _nb("t45_takrir_kabul")          # takrir reddedilmiş gidişat
KOMISYON = DPH + _nb("t45_erken_secim") + "NOT = {\n\t" + var_ust("t45_kurum", 55) + "}\n"   # 1960 baharı, t45.415 ile aynı koşul
YENI_CUNTA = "has_country_flag = { flag = t45_cunta days < 150 }\n"

# ================================================================ 1945: takrir ve 1 Kasım nutku
beyanat(2500, "“Rejim Sağlam ve Temizdir”", "kulis", "1945.6.12", "1945.9.1", CHP + RED + KL("bas", 1),
        "12 Haziran 1945, parti grubunun kapalı oturumu. Dört imzalı takrir uzun uzun konuşuldu. Samet Ağaoğlu'nun aktardığına göre Şükrü Saraçoğlu görüşmeyi şu cümleyle bağladı:",
        "Rejim sağlam ve temizdir. Bu takriri ret edeceksiniz arkadaşlar.",
        "Oturum kapalıydı. Cümle gazeteye düşmedi, koridorda dolaştı.",
        [("Cümle grupta kalsın.", pp(20) + rejim(-0.03), 8),
         ("Koridora bırak, duyulsun: mesele kapanmıştır.", pp(40) + rejim(-0.06) + kurum(-2), 4),
         ("Saraçoğlu'na söyle: ret başka, üslup başka.", pp(-25) + rejim(0.04), 3)], UZMAN)

beyanat(2501, "Kürsüden Verilen Tarih", "kursu", "1945.11.1", "1946.2.1", CHP + NU_ + SANSURSUZ,
        "1 Kasım 1945, Meclis'in açılışı. İnönü nutkunda takvimi de verdi:",
        "1947 seçiminde, milletin çoklukla vereceği oylar gelecek iktidarı tâyin edecektir.",
        "Söz zabıtlara geçti. Bundan sonra takvimi tutmak da bozmak da hükümetin işi.",
        [("Söz verildi. Seçim kanunu hazırlansın.", rejim(0.06) + kurum(4) + pp(-40), 8),
         ("Tarih dursun, kanun acele etmesin.", pp(20) + rejim(-0.03), 5),
         ("Seçimi öne almayı parti içinde yokla.", pp(-20) + rejim(0.02), 3)], ZABIT + "1 Kasım 1945")

manset("1945.6.8", "1945.9.1", CHP, "19 Mayıs 1945, Ankara. İnönü'nün gençlik bayramındaki nutkundan, takrir sahiplerinin aktardığı hâliyle: “Siyaset ve fikir hayatımızda demokrasi prensiplerinin daha geniş bir ölçüde hüküm süreceği…”")
manset("1945.9.5", "1945.12.1", CHP + RED + KL("bas", 1), "5 Eylül 1945, Anadolu Kulübü. Saraçoğlu basın toplantısında demokrasi isteyenlere şu sözü yakıştırdı: “Hürriyet isteriz, demokrasi isteriz. Bunları süratle vermezseniz yabancı devletler zorla bunu…”")
manset("1945.9.7", "1945.12.1", CHP + RED, "Eylül 1945, Vatan. Fuad Köprülü yazdı: “…biz memleketin menfaati icap ettirdiği zaman, hiçbir şeyden çekinmeyerek…”")
manset("1945.11.1", "1946.4.1", CHP, "1 Kasım 1945, Meclis. İnönü toprak kanunu için: “Çalışan çiftçinin kendi işliyeceği toprağın kendi malı olması prensibi…” Zabıt alkışları yazıyor.")
manset("1945.11.1", "1946.4.1", CHP + _NKOM, "1 Kasım 1945, Meclis. İnönü dış siyaset bahsinde: “Amerika Birleşik Devletleri ile münasebetlerimiz artan bir dostluk içinde gelişmektedir.”")
manset("1945.11.2", "1946.4.1", CHP + NU_ + SANSURSUZ, "2 Kasım 1945, Ulus. Falih Rıfkı Atay açış nutkunu başyazısında yorumladı: “…Erzurum ve Sivas Kongreleri gibi bir tekâmül yolu üzerinden…”")
manset("1946.1.3", "1946.5.1", CHP + _NKOM, "3 Ocak 1946. Ankara Radyosu birkaç dilde Gürcü profesörlere cevap verdi. Amerikan elçisinin telgrafındaki İngilizcesinden: “…Gürcistan denen ülkenin sınırları içinde bu toprakların küçük bir parçası bile hiç bulunmamıştır…”")

# ================================================================ 1946-47: iki partili Meclis, Hürriyet Misakı, Yücel-Öner
beyanat(2502, "“Ümit Bağladılar”", "kursu", "1946.11.1", "1947.1.5", DPM,
        "1 Kasım 1946, Meclis'in açılışı. Salonda ilk kez muhalefet sıraları var. İnönü yaz seçimlerinden söz ederken:",
        "…seçim çekişmelerinin, memlekette karışıklıklar ve ayaklanmalar çıkaracağına ümit bağladılar.",
        "Zabıt, sıralardan “Kahrolsunlar” sesleri yükseldiğini yazıyor.",
        [("Ulus bu cümleyi manşete çeksin.", pp(30) + rejim(-0.04), 6),
         ("Cümle zabıtta kalsın, büyütülmesin.", rejim(0.03) + kurum(2), 6)], ZABIT + "1 Kasım 1946")
manset("1946.11.1", "1947.4.1", DPM, "1 Kasım 1946, Meclis. İnönü: “Artık, Büyük Mecliste, belediye ve il idarelerinde, karşılıklı siyasi partilerle çalışıyoruz.”")
manset("1946.11.1", "1947.4.1", CHP + _NKOM + _nb("t45_sovyet_anlasma"), "1 Kasım 1946, Meclis. İnönü: “Sovyetler Birliği ile, dostça ve emniyetle iki komşu olarak münasebette bulunmak, ciddi ve samimî arzumuzdur.”")

beyanat(2504, "Hürriyet Misakı", "beyanname", "1947.1.11", "1947.3.15", DPM,
        "11 Ocak 1947, Ankara. Demokrat Parti'nin ilk büyük kongresi bir kararla kapandı: anayasaya aykırı kanunlar kalkacak, seçim güvenliği sağlanacak, devlet başkanlığı parti başkanlığından ayrılacak. İstekler yerine gelmezse ne olacağı da yazılı:",
        "…Meclis'ten çekilmesi, partimiz için içtinabı mümkün olmayan tabii bir karar…",
        "Kongre metne Hürriyet Misakı adını verdi. Cevap sırası iktidarda.",
        [("Kanunları gözden geçirecek bir komisyon kur.", rejim(0.08) + kurum(5) + pp(-60), 5),
         ("Cevabı partinin kalemlerine bırak.", bayrak("t45_byn_misak_cevap") + rejim(-0.03) + pp(20), 8),
         ("Bu bir tehdittir. Savcılık metni incelesin.", rejim(-0.1) + kurum(-5) + pp(40) + bati(-3), 2)], KAAN1)
beyanat(2503, "Kılıç ve Araba", "kongre", "1947.1.7", "1947.4.1", DPM,
        "7 Ocak 1947, Ankara. Demokrat Parti'nin ilk büyük kongresi. Adnan Menderes iktidar partisini kürsüden şöyle tarif etti:",
        "Devlet Partisi devlet kılıcını kuşanmış, hükümet arabasına binmiş.",
        "Cevap sırası iktidar partisinde.",
        [("Genel sekreterlik cevap versin: “zehirli telkinler”. (Tarihî)", pp(25) + rejim(-0.04), 8),
         ("Cevap verme. Kılıcı kınına sok, arabadan in.", rejim(0.06) + kurum(3) + pp(-40), 3)], KAAN1)
beyanat(2505, "“İsyan Delili”", "gazete", "1947.1.12", "1947.5.1", DPM + _b("t45_byn_misak_cevap"),
        "Ocak 1947, Ulus. Hürriyet Misakı'na cevabı Nihat Erim yazdı. Metin için hükmü:",
        "Teslim etsinler ki bu bir ihtilal, bir isyan delilidir.",
        "Demokratlar yasal yolda kaldıklarını söylüyor.",
        [("Erim partinin sesidir. Arkasında dur.", rejim(-0.05) + pp(30), 6),
         ("Kalem sert kaçtı. Ulus tonu indirsin.", rejim(0.04) + pp(-20), 5)], KAAN1)
manset("1947.1.8", "1947.5.1", DPM, "8 Ocak 1947, Ankara. Demokrat Parti kongresinin ikinci günü, delege Samet Ağaoğlu: “Bizi buraya hürriyet hasreti topladı.”")
manset("1947.1.19", "1947.6.1", DPM + _b("t45_byn_misak_cevap"), "19 Ocak 1947, Ulus. Nazım Poroy, Hürriyet Misakı için: “Anarşi Misakı ve bir ultimatom.”")

beyanat(2507, "Açık Mektup", "gazete", "1947.2.11", "1947.5.1", DPM + _b("t45_yucel_gitti"),
        "11 Şubat 1947, Yeni Sabah. Demokrat Parti İstanbul İl Başkanı Kenan Öner bir açık mektup yayımladı. Komünistleri koruduğunu söylediği bakanın kim olduğunu bu mektupla açıklıyor. Muhatabı Hasan Âli Yücel:",
        "Evet, o Maarif vekili sizsiniz…",
        "Yücel artık bakan değil. Hakaret davası açmaya hazırlanıyor.",
        [("Parti Yücel'in arkasında dursun.", itibar(3) + pp(-40), 5),
         ("Dava Yücel'in şahsi işidir. Parti karışmaz.", pp(10) + itibar(-2), 8),
         ("Enstitüler için Meclis soruşturması aç.", itibar(-5) + rejim(-0.03) + pp(30), 2)], GULMEZ)
beyanat(2506, "Mareşal Konuştu", "gazete", "1947.2.5", "1947.5.1", DPM,
        "Şubat 1947. Adı Meclis'te anılınca İstanbul milletvekili Mareşal Fevzi Çakmak basına konuştu:",
        "Ben komünistliği bu memleket için muzır telakki edenlerdenim.",
        "Demeç, Hasanoğlan ve Hamidiye enstitülerini tartışmanın ortasına çekti.",
        [("Mareşal'le polemiğe girilmez.", pp(-10) + subay(-2), 8),
         ("Enstitülerde inceleme başlat.", itibar(-3) + pp(30) + rejim(-0.02), 4),
         ("Enstitülere sahip çıkan bir açıklama yap.", itibar(3) + pp(-40) + subay(2), 3)], GULMEZ)
beyanat(2508, "Davam", "kitap", "1947.8.1", "1948.8.1", _TEK + CUNTASIZ + _b("t45_byn_2507"),
        "1947. Hasan Âli Yücel, Kenan Öner'le davasını kitap yaptı, adını Davam koydu. Sorduğu sorular kendisi için olduğu kadar okuyan için:",
        "Komünistliğin ölçüsü nedir? Ben komünist miyim? Komünistleri destekler miyim?", "",
        [("Kitap Halkevi kütüphanelerine girsin.", itibar(3) + pp(-20), 4),
         ("Kitap kitapçıda kalsın.", pp(5), 8)], GULMEZ)
manset("1947.9.10", "1948.1.1", _TEK + CUNTASIZ + _b("t45_hakem"), "10 Eylül 1947, Vatan'ın manşeti: “Tek Partiden miras kalan tahakküm kalesi çöktü”")

# ================================================================ 1949-50: Milli Teminat Andı, seçim arifesi, Kıbrıs
beyanat(2511, "Ant", "beyanname", "1949.6.25", "1949.10.1", DPM + _nb("t45_serbest_secim"),
        "25 Haziran 1949, Ankara. Demokrat Parti'nin ikinci büyük kongresi bir ant metniyle kapandı. Metin 1946 sandığını unutmamış. Seçim güvenliğini çiğneyecek olanları neyin beklediğini yazıyor:",
        "…milli vicdanın ifadesi olan millet husumetine maruz kalmak gibi ağır…",
        "Demokratlar metne Milli Teminat Andı diyor, karşıtları Husumet Andı.",
        [("Yargı denetimli bir seçim kanunu hazırlat.", rejim(0.1) + kurum(6) + pp(-70) + bati(3), 6),
         ("Resmî bir bildiriyle cevap ver.", bayrak("t45_byn_and_bildiri") + rejim(-0.03) + pp(20), 7),
         ("Kapatma davasını parti grubuna getir.", rejim(-0.12) + kurum(-6) + pp(40) + bati(-4) + subay(3), 1)],
        "A. Öztürkci, Mediterranean Journal of Humanities IX/1 (2019)")
beyanat(2512, "Hükümetin Bildirisi", "beyanname", "1949.6.27", "1949.12.1", _TEK + CUNTASIZ + _b("t45_byn_and_bildiri"),
        "Haziran 1949 sonu. Başbakanlık, Demokrat Parti kongresinin ant metnine resmî bir bildiriyle cevap verdi. Bildiri andı şöyle niteliyor:",
        "…bir hukuk ve nizam devleti mefhumu ile telifi asla kabil olmayacak…",
        "Ardından Bayar imzalı bir karşı bildiri çıktı.",
        [("Son söz söylendi. Karşı bildiriye cevap yok.", rejim(0.02) + pp(10), 8),
         ("Radyo hükümet bildirisini üç akşam okusun.", rejim(-0.05) + pp(25) + kurum(-2), 4)], KAAN2)
beyanat(2509, "Bayar'ın Çizgisi", "kongre", "1949.6.24", "1949.12.1", DPM,
        "Haziran 1949, Ankara. Demokrat Parti'nin ikinci büyük kongresinde sert konuşan delege çok. Genel Başkan Celâl Bayar çizgiyi çekti:",
        "Biz başka memleketlerde çıkarılan isyan ve ihtilallere ayak uyduramayız.", "",
        [("Bu sözü kayda geçir: muhatap Bayar'dır.", rejim(0.05) + kurum(3), 7),
         ("Söze değil, salondaki öteki seslere bak.", rejim(-0.04) + pp(20), 4)], KAAN2)
beyanat(2510, "Kürsüdeki Delege", "kongre", "1949.6.22", "1949.12.1", DPM,
        "Haziran 1949. Demokrat Parti kongresinde İzmir delegesi Pertev Arat kürsüde:",
        "Ölmek icabederse öleceğiz. Öldürmek icabederse öldüreceğiz.",
        "Genel Başkan Bayar isyan yolunu reddetti.",
        [("Savcılık tutanağı istesin.", rejim(-0.06) + pp(25) + kurum(-2), 4),
         ("Bir delegenin öfkesi. Dosya açılmasın.", rejim(0.03) + pp(-15), 7)], KAAN2)
manset("1949.6.22", "1949.11.1", DPM, "Haziran 1949, Ankara. Demokrat Parti kongresinde Balıkesir delegesi Sıtkı Yırcalı: “Bu hürriyetlere karşı gelecek her hareket millet suçu sayılacaktır.”")

beyanat(2513, "Muhalefetin Emniyeti", "kursu", "1949.11.1", "1950.2.1", DPM + SANSURSUZ,
        "1 Kasım 1949, Meclis'in açılışı. Seçime aylar var. İnönü muhalefetten söz ederken:",
        "…demokratik rejim, muhalefet müessesesinin emniyet içinde çalışmasına bağlıdır.",
        "Zabıt “bravo” seslerini ve alkışları yazıyor.",
        [("Valilere yaz: muhalefet toplantısına engel çıkarılmayacak.", rejim(0.06) + kurum(4) + pp(-40), 6),
         ("Söz kürsüde güzel. Taşra kendi bildiğini okusun.", rejim(-0.04) + kurum(-3) + pp(20), 4)], ZABIT + "1 Kasım 1949")
manset("1949.11.1", "1950.4.1", DPM, "1 Kasım 1949, Meclis. İnönü: “Siyasi hayatta her hastalık tedavi edilebilir.” Zabıt “bravo” seslerini yazıyor.")
manset("1949.11.1", "1950.4.1", DPM + SANSURSUZ, "1 Kasım 1949, Meclis. İnönü: “Türkiye tarihinde ilk defa olarak çok partili hayat tabiî bir şekil halinde kök salmaktadır.”")
manset("1949.11.1", "1950.4.1", CHP, "1 Kasım 1949, Meclis. İnönü maarif bahsinde: “Bu yıl ilkokullarımızdan 133 bin çocuk mezun oldu, 700 köy yeniden okula kavuştu…”")

beyanat(2514, "“Diye Bir Mesele Yoktur”", "kursu", "1950.1.23", "1950.4.15", CHP + KL("dis", 2) + _nb("t45_kibris_erken"),
        "23 Ocak 1950, Meclis. Kıbrıs üzerine bir soru önergesi var. Hariciye adına Necmettin Sadak cevap verdi:",
        "Kıbrıs meselesi diye bir mesele yoktur. Çünkü Kıbrıs İngiltere'nin hâkimiyeti altındadır.",
        "CHP sıralarından Cevdet Kerim İncedayı hükümetin Kıbrıs siyasetini eleştirdi.",
        [("Hükümetin sözü budur. Konu kapanmıştır.", bati(3) + pp(10) + sd(-0.01), 8),
         ("Cümleye ek yap: adadaki Türkleri izliyoruz.", bati(-2) + pp(-20) + sd(0.01), 5),
         ("İncedayı haklı. Londra'nın nabzını yokla.", bati(-5) + sd(0.02) + pp(-40), 2)], KAPCI)

# ================================================================ 1950-55: Demokrat Parti hükümeti
beyanat(2515, "Devri Sabık", "kulis", "1950.5.28", "1950.8.15", DPH,
        "28 Mayıs 1950, Demokrat Parti grubunun kapalı oturumu. İktidar yeni. Yarın okunacak hükümet programı eski devirden hesap sorulmayacağını söylüyor. Milletvekili Bahadır Dülger itiraz etti:",
        "Devri Sabık kendi kendini yaratmıştır.",
        "Menderes, suçların yalnız kanun yoluyla kovuşturulacağını söyledi.",
        [("Programdaki söz tutulur: devri sabık yaratılmayacak.", kurum(5) + rejim(0.05) + pp(-40), 7),
         ("Grup haklı. Dosyalar açılsın.", kurum(-5) + rejim(-0.06) + pp(40) + subay(4), 4)], "A. Öztürkçi, GTTAD (2025)")
beyanat(2517, "“Harp Kararı Değildir”", "radyo", "1950.7.28", "1950.10.1", DPH + _b("t45_korede") + KL("bas", 5),
        "28 Temmuz 1950. Adnan Menderes'in basın toplantısı radyodan canlı veriliyor. Kore'ye gidecek tugayı anlatıyor:",
        "Hükümetimizin almış olduğu karar bir harp kararı değildir, sulhu koruma teşebbüsü ve kararıdır.",
        "Cümle söylendi. Sıra arkasını doldurmakta.",
        [("Sulh kararı Meclis'te de konuşulur. Görüşme aç.", rejim(0.06) + kurum(3) + pp(-40) + bayrak("t45_kore_meclis"), 5),
         ("Cümle yeter. Karşı bildiriler toplatılsın.", rejim(-0.08) + kurum(-4) + pp(30) + bati(2), 7),
         ("Tugayı uğurlamaya git, başka söz ekleme.", sd(0.02) + pp(10), 5)], DUMAN)
beyanat(2516, "Karara Değil, Usule", "gazete", "1950.7.27", "1950.10.15", DPH + _b("t45_korede") + _nb("t45_kore_meclis"),
        "27 Temmuz 1950. Kore'ye asker kararı Meclis'e ve partilere sorulmadan alındı. CHP Genel Sekreteri Kasım Gülek, Ulus'a ve Akşam'a konuştu:",
        "Birleşmiş Milletlere karşı olan vecibelerimizi tanıyoruz.",
        "Muhalefet kararın kendisine değil, alınış biçimine itiraz ediyor.",
        [("İtiraz yerinde. Meclis'e bilgi ver.", rejim(0.05) + kurum(3) + pp(-30), 5),
         ("Karar hükümetindir. Tartışma yok.", rejim(-0.04) + pp(20), 7)], DUMAN)
beyanat(2518, "“Komünist Basını Hariç”", "gazete", "1950.8.1", "1950.11.15", DPH + _b("t45_korede") + KL("dis", 6),
        "1 Ağustos 1950, Yeni Sabah. Hariciye adına Fuad Köprülü, Kore kararının nasıl karşılandığını anlattı:",
        "…komünist basını hariç memleketin her köşesinde ve dünyanın her tarafında büyük bir memnunlukla karşılanmış…",
        "Kararı eleştiren gazeteler kendilerini zor bir yerde buldu.",
        [("Köprülü haklı. Eleştiren kendini açıklasın.", rejim(-0.05) + kurum(-2) + pp(20), 6),
         ("Bu cümle fazla. Eleştiri komünistlik değildir.", rejim(0.04) + kurum(2) + pp(-20), 4)], DUMAN)
manset("1950.8.1", "1950.12.1", DPH + _b("t45_korede"), "1 Ağustos 1950, Kudret. Millet Partili Hikmet Bayur “Küçük Marifetler ve Büyük İşler” başlıklı yazısında: “Bizim bugünkü coğrafi konumumuz talihsizdir.”")
manset("1950.12.6", "1951.4.1", DPH + _b("t45_korede") + KL("bas", 5), "Aralık 1950, Meclis. Kore gensorusunda Menderes: “Kore Meselesi'nde bir harp hali değil, bir tedip ve tecziye durumu vardır.”")

beyanat(2519, "Atina'da Bir Cevap", "dis", "1950.9.1", "1951.9.1", DPH + KL("dis", 6) + _nb("t45_kibris_erken") + _nb("t45_kibris_gerginligi") + "country_exists = GRE\n",
        "Atina. Yunan gazeteciler Kıbrıs'ı sordu. Fuad Köprülü'nün cevabı:",
        "Türkiye ile Yunanistan arasında Kıbrıs sorunu diye bir sorun yoktur.", "",
        [("Dostluk cümlesidir. Arkasında dur.", bati(3) + sd(-0.01), 8),
         ("Hariciye'ye not: ada için kapı açık kalsın.", pp(-20) + sd(0.01), 4)], KAPCI + ". Gün belli değil, 1950-51")
beyanat(2520, "Memnunlukla Kaydedilir", "dis", "1953.7.20", "1953.11.1", _NKOM + NU_ + CUNTASIZ + _nb("t45_sovyet_anlasma") + "country_exists = SOV\n",
        "20 Temmuz 1953. Moskova 30 Mayıs'ta Türkiye'den toprak talebi olmadığını bildirmişti. Ankara'nın cevabı Moskova gazetelerinde çıktı. Dış basının aktardığı metin şöyle başlıyor:",
        "Türkiye Cumhuriyeti Hükümeti … bildirisini memnunlukla kaydeder…", "",
        [("Kaydetmek yeter. Ötesi yok.", sov(-3) + bati(2), 8),
         ("Kapı aralandı. Ticaret için yokla.", sov(-6) + bati(-4) + pp(-20), 3)], "The Press (Yeni Zelanda), 21 Temmuz 1953", ceviri=True)
manset("1954.1.27", "1954.5.1", DPH + _b("t45_natoda"), "27 Ocak 1954, Beyaz Saray. Celâl Bayar devlet yemeğinde, İngilizce kayıttan çeviriyle: “Türkiye, hür dünya ülkülerinin gerçekleşmesi için çalışan milletlerle işbirliğini insanî ve millî bir görev sayar…”")

beyanat(2521, "İhsan ve Gazap", "kursu", "1954.6.30", "1954.10.1", DPH + _b("t45_kirsehir_ilce"),
        "30 Haziran 1954, Meclis. Kırşehir'i ilçe yapan kanun görüşülüyor. Cumhuriyetçi Millet Partisi'nin Kırşehir milletvekili Ahmet Bilgin kürsüde:",
        "Devri sabıkta bir ihsanı şahane bir de gazabı şahane vardır.",
        "Kanun 39'a karşı 259 oyla geçti.",
        [("Oylar sayıldı. Söz cevapsız kalsın.", pp(10) + rejim(-0.02), 8),
         ("Cevap ver: bu ceza değil, idari düzenlemedir.", rejim(-0.05) + kurum(-3) + pp(25), 5),
         ("Söz ağır ama yerinde. Dönüş yolunu ara.", kurum(6) + rejim(0.06) + pp(-60), 2)], "H. V. Gök, DTCF Dergisi 64/1 (2024)")
beyanat(2522, "Liman Lokantası", "basin", "1955.7.25", "1955.8.25", DPH + KL("bas", 5) + _b("t45_kibris_gerginligi"),
        "24 Ağustos 1955, İstanbul. Londra'daki Kıbrıs konferansına günler var. Adnan Menderes Liman Lokantası'nda gazetecilere adadaki Türkleri anlattı:",
        "Oradaki halkımız, son derecelere kadar tahrik edilmiş ve silahlandırılmış bir ekseriyet…",
        "İnönü ve Bölükbaşı Kıbrıs'ta hükümeti destekledi. Şehirde hava gergin.",
        [("Söz söylendi. Basına ölçü telkin et.", azinlik(-3) + sd(-0.01) + pp(-20), 4),
         ("Londra'ya giden heyet bu sözle gitsin.", sd(0.02) + bati(-2) + azinlik(2), 7),
         ("Radyo konuşmayı akşam yeniden versin.", sd(0.03) + azinlik(5) + pp(20), 5)], KAPCI, gun=22)
manset("1955.8.25", "1955.9.6", DPH + _b("t45_byn_2522"), "25 Ağustos 1955, Milliyet'in manşeti: “Menderes Yunanlılara Hak Ettikleri Cevabı Verdi Kıbrıs Türktür”")

# ================================================================ 1960
beyanat(2525, "Kara Kuvvetleri Komutanının Mektubu", "mektup", "1960.5.3", "1960.5.24", DPH + KL("bas", 5),
        "3 Mayıs 1960. Sokakta gösteriler sürüyor. Kara Kuvvetleri Komutanı Cemal Gürsel, Millî Savunma Bakanı Ethem Menderes'e bir mektup yazdı. İstekleri arasında cumhurbaşkanının değişmesi var. Yerine düşündüğü ad Adnan Menderes:",
        "Bu muhterem zatı her şeye rağmen milletin çoğunluğunun sevmekte olduğuna kaniim.",
        "Mektup bakanın masasında. Kimseye gösterilip gösterilmeyeceği belli değil.",
        [("Mektubu oku, istekleri tek tek konuş.", kurum(5) + rejim(0.06) + subay(-10) + pp(-60), 3),
         ("Dosyaya kalksın.", subay(6) + pp(10), 8),
         ("Ordu siyasete karışmaz. Yazana bildirilsin.", subay(10) + rejim(-0.04) + pp(20), 4)], VURAL)
beyanat(2523, "“Siz Meclissiniz Beyler”", "kulis", "1960.4.7", "1960.4.30", KOMISYON + KL("bas", 5),
        "7 Nisan 1960, Demokrat Parti grubunun kapalı oturumu. Muhalefetle kavga sertleşti. Adnan Menderes grubuna hitap ediyor:",
        "Siz Meclissiniz beyler.", "",
        [("Grup sözü duydu. Gerisi onlarındır.", rejim(-0.05) + pp(30) + subay(4), 8),
         ("Aynı oturumda ekle: Meclis her şey değildir.", rejim(0.05) + kurum(3) + pp(-40), 2)], ESEN)
beyanat(2524, "Meclisin Yetmediği Yer", "kursu", "1960.4.27", "1960.5.24", KOMISYON,
        "27 Nisan 1960, Meclis. Tahkikat Encümeni'ne olağanüstü yetki veren kanun görüşülüyor. CHP milletvekili Turhan Feyzioğlu kürsüde:",
        "Türkiye Büyük Millet Meclisi Türklerin amme haklarını iptal etmek selahiyetini haiz değildir.",
        "Kanun aynı gün oylanacak.",
        [("Oylansın. Kürsüde söylenen kürsüde kalır.", rejim(-0.06) + kurum(-4) + subay(5) + pp(20), 8),
         ("Yetkileri daralt, kanunu öyle geçir.", rejim(0.04) + kurum(4) + subay(-4) + pp(-50), 3)], ESEN)

manset("1960.5.27", "1960.8.1", _b("t45_cunta") + _b("t45_byn_27mayis"), "27 Mayıs 1960, sabaha karşı, Ankara Radyosu. Kurmay Albay Alparslan Türkeş'in okuduğu bildiriden: “Türk Silahlı Kuvvetleri memleketin idaresini ele almıştır.”")
beyanat(2526, "“Hiçbir Şahsa veya Zümreye”", "radyo", "1960.5.27", "1960.9.1", _b("t45_cunta") + _b("t45_byn_27mayis"),
        "27 Mayıs 1960, Ankara Radyosu. Kurmay Albay Alparslan Türkeş'in sabaha karşı okuduğu bildiride bir söz de vardı:",
        "Girişilmiş olan bu teşebbüs hiçbir şahsa veya zümreye karşı değildir.",
        "Söz havaya verildi. Tutulup tutulmayacağı bundan sonra verilecek kararlarda belli olacak.",
        [("Söz sözdür. Yargılama olağan mahkemede olsun.", kurum(6) + rejim(0.06) + subay(6) + pp(-60), 3),
         ("Bildiri o sabahın bildirisiydi.", kurum(-5) + rejim(-0.05) + pp(30), 8)], TEKIN)
beyanat(2527, "Elçiye Verilen Söz", "kulis", "1960.5.28", "1960.9.1", _b("t45_cunta") + _b("t45_byn_27mayis") + _NKOM + "country_exists = USA\n",
        "28 Mayıs 1960, Genelkurmay. Amerikan Büyükelçisi Warren, tutuklu hükümet üyelerinin durumunu sordu. Elçinin raporuna göre Cemal Gürsel'in cevabı:",
        "Sizi temin ederim, kötü muamele olmadı ve olmayacak.", "",
        [("Söz elçiye verildi. Tutulsun.", bati(4) + kurum(3) + pp(-20), 6),
         ("Elçiye söylenen elçide kalır.", bati(-4) + kurum(-3) + pp(15), 5)], "FRUS 1958-60, X/2, belge 365", ceviri=True)
manset("1960.5.27", "1960.9.1", _b("t45_cunta") + _b("t45_byn_27mayis") + _b("t45_natoda"), "27 Mayıs 1960, Ankara Radyosu. Bildirinin dış siyaset cümlesi: “Bütün ittifaklarımıza ve taahhütlerimize sadığız.”")


# ================================================================ Parti 02 (arastirma/beyanat/24-beyanat-02), 1945-49
# Atlananlar: B2-33, B2-34 modda (t45.22); B2-11 aktarmadır, birebir değil; B2-14, B2-27, B2-28, B2-49 gizli ya da kapalı ve küçük; B2-46, B2-52.
GULEN = "Gülen, Atatürk Dergisi X/1 (2021)"
AKALIN = "C. Akalın, Missouri'nin Ziyareti"
SALIM = "Salimoğlu, CHP'nin Yedinci Kurultayı ve Din Politikası, Nosyon 4 (2020)"
CAYLAK = "A. Çaylak, AÜSBFD 62-1 (2007)"
AKIN = "F. Akın, 12 Temmuz Beyannamesi"
OZT_G = "A. Öztürkci, Günaltay Hükümeti'nin Programı, Iğdır Üni. SBD 23 (2020)"
YANIK = "L. K. Yanık, Uluslararası İlişkiler 9/34 (2012)"
KURULTAY = _TEK + CUNTASIZ + NU_ + _b("t45_dp_kuruldu")

manset("1945.6.8", "1945.11.1", CHP, "Mayıs 1945, Meclis. Toprak kanunu görüşülürken Manisa milletvekili F. Uslu: “Benim gönlüm arkadaşlar, Türk çiftçisinin, şunun, bunun kulu, kölesi olmasına katiyen razı olmuyor.”")
manset("1945.6.8", "1945.11.1", CHP, "Mayıs 1945, Meclis. Toprak kanunu görüşülürken İçel milletvekili Refik Koraltan: “Bunu genişletmeye başladınız mı bu anlayış giderek Anayasada sınırını genişletir, bu doğru değildir.”")

# ---- Missouri, 1946 baharı
beyanat(2530, "“Ne Kadar Yakın Bulunursa”", "dis", "1946.4.6", "1946.6.15", CHP + _NKOM + "country_exists = USA\n",
        "6 Nisan 1946, Ankara. Missouri zırhlısı İstanbul'da demirli. İnönü yabancı gazetecileri kabul etti:",
        "Amerikan Donanmasına mensup gemiler bize ne kadar yakın bulunursa, o kadar iyi olur.",
        "Moskova'da İzvestiya, Türk basınını ziyareti fırsat bilip Sovyetler Birliği'ne saldırmakla suçladı.",
        [("Söz söylendi. Basın da dilediğini yazsın.", bati(4) + sov(4) + sd(0.02), 7),
         ("Söz yeter. Basına ölçü telkin et.", bati(2) + sov(-2) + pp(-20), 5),
         ("Moskova'ya ayrıca bildir: ziyaret kimseye karşı değil.", bati(-2) + sov(-5) + pp(-30), 2)], AKALIN)
manset("1946.4.5", "1946.7.1", CHP + _NKOM, "5 Nisan 1946, Ulus, “Welcome Missouri” başlıklı haber: “Yeryüzünün en büyük devleti Birleşik Amerika'nın en büyük zırhlısı Missouri bu sabah erkenden İstanbul'a varmış…”")
manset("1946.4.6", "1946.7.1", CHP + _NKOM + KL("bas", 1), "Nisan 1946. Saraçoğlu yabancı gazetecilere: “…varlığımız uğruna döğüşmekten başka bir ihtimal hatırımıza gelmez.”")
manset("1946.4.10", "1946.8.1", _NKOM + "country_exists = GRE\n", "Nisan 1946, Pire. Yunanistan Dışişleri Bakanı Çaldaris, Amerikan filosu onuruna verilen yemekte: “Missouri hepimiz için değerli bir mesaj getirdi. Bu, güç ve demokrasi mesajıdır.”")
manset("1946.4.15", "1946.8.1", "country_exists = GRE\n", "15 Nisan 1946, Cumhuriyet, Selanik'ten. Yunanistan Komünist Partisi lideri Zahariadis: “İngilizlerin yaşamlarını imkansız hale getirmek için elimizden geleni yapmalıyız.”")

# ---- 1946 seçim kampanyası
beyanat(2531, "Öne Alınan Sandık", "beyanname", "1946.5.8", "1946.7.1", DPM + _nb("t45_sc_basladi"),   # seçim dosyası (secim.py) açıkken aynı konu oradan gelir
        "8 Mayıs 1946. Belediye seçimleri öne alındı. Demokrat Parti Genel İdare Kurulu bir bildiri yayımladı; metin ertesi gün Yeni Sabah'ta:",
        "Hiçbir mucip sebep yokken seçim tarihinin geri alınması Halk partisinin bir devir daha siyasî hayatta fiilen tek kalmak istediğini gösterir.",
        "Demokrat Parti belediye seçimine girmiyor.",
        [("Takvim değişmez. Girmeyen kendi bilir.", rejim(-0.06) + pp(30) + kurum(-3), 8),
         ("Muhalefete hazırlık için süre tanı.", rejim(0.08) + kurum(4) + pp(-60), 3),
         ("Bildiriye Ulus cevap versin, hükümet susmasın.", rejim(-0.03) + pp(15), 5)], GULEN)
beyanat(2532, "Adana'da Bir Soru", "meydan", "1946.6.25", "1946.7.18", DPM,
        "30 Haziran 1946, Adana, Demokrat Parti binası. Kampanyada muhalefete “kızıl” diyenler var. Celâl Bayar bu soruya cevap verdi:",
        "Biz ne mütareke devrinin Sait Mollasıyız, ne de Stalin kırıntısıyız.", "",
        [("Bu suçlama parti ağzından düşsün.", rejim(0.04) + kurum(2) + pp(-20), 5),
         ("Kampanya kampanyadır. Herkes bildiğini söyler.", rejim(-0.04) + pp(20), 7)], GULEN, gun=2)
beyanat(2533, "Radyo Kimin", "mektup", "1946.6.25", "1946.7.15", DPM + KL("bas", 1) + _nb("t45_sc_basladi"),
        "7 Temmuz 1946. Seçime iki hafta var. Celâl Bayar, Şükrü Saraçoğlu'na bir yazı gönderdi. Şikâyeti:",
        "Radyo idaresi C.H.P'nin propagandasını yapmakta…", "",
        [("Radyo Basın Yayın'a bağlıdır. Cevap budur. (Tarihî)", rejim(-0.05) + kurum(-3) + pp(25), 8),
         ("Muhalefete de radyoda süre ver.", rejim(0.07) + kurum(5) + pp(-50), 3)], GULEN, gun=8)
manset("1946.5.6", "1946.8.1", DPM, "6 Mayıs 1946, Ulus. İnönü Akşehir'de: “Dünya vaziyeti kararsız ve karanlık olarak uzun bir sürünceme devresine girmiş bulunuyor.”")
manset("1946.5.10", "1946.8.1", DPM, "10 Mayıs 1946, CHP Olağanüstü Kurultayı. İnönü: “…hiçbir politika, otoritesinden şüphe edilen bir Büyük Millet Meclisi ile yürütülemez…”")
manset("1946.7.1", "1946.9.1", DPM, "1 Temmuz 1946, Tarsus. Emniyet amiri Celâl Bayar'dan konuşmamasını istedi. Bayar'ın cevabı: “Ben yapacağımı bilirim.” Kalabalığa kısa bir konuşmayla dağılmasını rica etti.")
manset("1946.7.4", "1946.9.1", DPM, "4 Temmuz 1946, Ulus. Falih Rıfkı Atay'ın başyazısından: “Demokrat Parti bir siyasi parti olmaktan çıkmıştır. Bu bir yıkıcılar ve intikamcılar hareketidir.”")
manset("1946.3.1", "1946.12.1", DPM, "Ankara, Cebeci. Demokrat Parti ocağının açılışında Celâl Bayar: “Biz siyasî hayatımızın ikindi namazını kılan insanlarız.” Omuzlarda üst kata çıkarıldı.")
manset("1946.8.25", "1946.12.1", CHP + _NKOM, "25 Ağustos 1946, Cumhuriyet, Boğazlar notası üzerine: “Amerika, İngiltere ve Fransa, Türkiye'yi tehdit eden tehlikeye karşı aynı blok içinde yer alıyorlar.”")

# ---- Aralık 1946: din ve komünizm tartışması
beyanat(2534, "Dinimiz, Milliyetimiz", "kursu", "1946.12.1", "1947.3.1", DPM,
        "Aralık 1946, Meclis. Komünizmle nasıl mücadele edileceği konuşuluyor. CHP'nin İstanbul milletvekili Hamdullah Suphi Tanrıöver çareyi polisten başka bir yerde gösterdi:",
        "Bizi en müşkül zamanlarda ayakta tutmuş olan dinimiz, milliyetimiz ve tarihi şuurumuzdur.",
        "Söz iktidar sıralarından geldi. Cevap da oradan gelecek.",
        [("Cevabı hükümet versin, sert versin.", bayrak("t45_byn_din_cevap") + pp(20) + pop("democratic", 0.01), 7),
         ("Öneri parti içinde konuşulsun.", pp(-20) + pop("democratic", -0.01) + itibar(-1), 4),
         ("Söz Tanrıöver'in şahsi fikridir. Geçilsin.", pp(5), 6)], SALIM)
beyanat(2535, "Zehir ve Zehir", "kursu", "1946.12.1", "1947.4.1", DPM + _b("t45_byn_din_cevap") + KL("bas", 2),
        "Aralık 1946, Meclis. Tanrıöver'e cevabı Recep Peker verdi:",
        "Bir şeriat hayatının ikamesi ihtimalini tedbir diye düşünmek… öldürücü zehrin… başka bir zehirle tedavi edileceğini zannetmekten ibarettir.", "",
        [("Hükümetin görüşü budur.", pp(20) + pop("democratic", 0.02) + itibar(1), 7),
         ("Söz ağır kaçtı. Zabıt yeter, tekrar edilmesin.", pp(-15) + pop("democratic", 0.01), 5)], SALIM)
manset("1946.12.1", "1947.4.1", DPM, "Aralık 1946, Meclis. Hamdullah Suphi Tanrıöver komünizm tehlikesi için: “Mahkemeler bunu tedavi etmeye kâfi gelmez, polis, jandarma, ceza buna deva değildir.”")
manset("1947.1.8", "1947.6.1", DPM, "Ocak 1947, Demokrat Parti kongresi. Bursa delegesi Fuat Ama: “Bugün de biz iktidar sevdalılarına, senden büyük millet var diyoruz.”")
manset("1947.1.8", "1947.6.1", DPM, "Ocak 1947, Demokrat Parti kongresi. General Sadık Aldoğan: “23 senede değişen sadece şekildir. Üst tarafı eski hamam eski tas.”")
manset("1947.1.8", "1947.6.1", DPM, "Ocak 1947, Demokrat Parti kongresi. Osman Bölükbaşı, kendi düzelttiği hâliyle: “Taçsız-tahtsız sultan istemiyoruz. 23 senelik idarenin adı ile tadı bir olmamıştır.”")

# ---- 1947: 12 Temmuz'a giden yol, 1 Kasım nutku, Yedinci Kurultay
beyanat(2536, "“Demek Bile Gücüme Gidiyor”", "kulis", "1947.5.25", "1947.7.8", DPM + _nb("t45_hakem"),
        "17 Haziran 1947, Çankaya. İnönü iki partiyi ayrı ayrı dinliyor. Kendi defterine yazdığına göre Celâl Bayar özel görüşmede şunu söyledi:",
        "Kanun dışı hareket, ihtilal teşebbüsleri düşünmüyoruz demek bile gücüme gidiyor.",
        "Görüşme özeldi. Cümle defterde kaldı.",
        [("Bu kırgınlık not edilsin. Hükümet de dinlenecek.", rejim(0.05) + kurum(3) + pp(-30), 6),
         ("Söz yetmez. Yazılı teminat iste.", rejim(-0.04) + pp(20), 4)], AKIN, gun=17)
beyanat(2537, "En Büyük Tehlike", "kursu", "1947.11.1", "1948.2.1", DPM + _b("t45_hakem"),
        "1 Kasım 1947, Meclis'in açılışı. 12 Temmuz'un üstünden dört ay geçti. İnönü iki partiye birden konuştu:",
        "Vatandaşlarımın siyaset mücadelesi yaparken birbirine düşman haline gelmelerini memleketimiz için en büyük tehlike sayıyorum.",
        "Zabıt “bravo” seslerini yazıyor.",
        [("Valilere yaz: iki partiye eşit mesafe.", rejim(0.05) + kurum(4) + pp(-40), 6),
         ("Nutuk nutuktur. Teşkilata ayrıca yazılmasın.", rejim(-0.03) + pp(15), 5)], ZABIT + "1 Kasım 1947")
manset("1947.11.1", "1948.4.1", CHP + _NKOM + _nb("t45_sovyet_anlasma"), "1 Kasım 1947, Meclis. İnönü: “Sovyetler Birliği tarafından haksız tarizlere uğramaktayız…” Emin Sazak yerinden “Lanet ederiz” diye bağırdı.")
manset("1947.11.1", "1948.4.1", CHP + "has_idea = t45_truman_yardimi\n", "1 Kasım 1947, Meclis. İnönü: “Amerika Birleşik Devletleri ile sıkı dostluk bağlarımız hergün daha fazla kuvvetlenmektedir.” Zabıt alkışları yazıyor.")

beyanat(2538, "Tavizin Adı", "kongre", "1947.11.17", "1948.3.1", KURULTAY,
        "Kasım 1947, Ankara. CHP'nin Yedinci Kurultayı. Salonda asıl tartışma din eğitimi: sandıkta kaybedilen oyu buna bağlayan delege çok. Erzincan milletvekili Behçet Kemal Çağlar karşı çıktı:",
        "İnkılaplarımızdan belki hoşa gideriz diye fedakârlıklarda bulunmak, halkı kazanacağız batıl zannıyla, prensiplerimizden tavizler vermek şiarımızdan değildir.",
        "Kurultay karar bekliyor.",
        [("Çağlar haklı. Kurultay eski çizgide kalsın.", itibar(3) + pop("democratic", 0.02) + pp(-20), 4),
         ("Yumuşama yolu açılsın: din eğitimi konuşulsun.", bayrak("t45_byn_kurultay_din") + pop("democratic", -0.02) + itibar(-2) + pp(20), 8),
         ("Kararı delegeye bırak, ağırlığını koyma.", pp(-10), 4)], SALIM)
beyanat(2539, "Bakanın Cümlesi", "kongre", "1947.11.17", "1948.6.1", KURULTAY + _b("t45_byn_kurultay_din") + KL("egitim", 2),
        "Kasım 1947, CHP Kurultayı. Din eğitimi tartışmasında söz Maarif adına Reşat Şemsettin Sirer'de:",
        "Türk milleti Müslüman bir millet olduğuna göre bu camiada İslam dininin akidelerini öğrenmek ve öğretmek isteyen vatandaşlar bulunacaktır.", "",
        [("Öğretim okulun dışında, devlet denetiminde olsun.", pop("democratic", -0.01) + pp(10), 7),
         ("İsteyen çocuğa okulda ders verilsin.", pop("democratic", -0.03) + itibar(-2) + pp(20), 4)], SALIM)
beyanat(2541, "Türbelerin Kapısı", "kongre", "1947.11.17", "1948.5.1", KURULTAY,
        "Kasım 1947, CHP Kurultayı. Türbelerin açılması için bir önerge var. Hamdullah Suphi Tanrıöver, yabancı bir diplomata vaktiyle verdiği cevabı kürsüden anlattı:",
        "Bir müddet mazi ile alakamızı kesmek istedik, onun için türbeleri kapattık.",
        "Oturumu yöneten Şükrü Saraçoğlu önergeyi oya koymak istemiyor. Onun sözü: “Vazifemiz türbe açmak kapamak değildir.”",
        [("Önerge oya konmasın. (Tarihî)", pp(10) + pop("democratic", 0.01), 8),
         ("Büyük türbeler ziyarete açılsın.", pop("democratic", -0.02) + itibar(-1) + pp(-20), 4)], "Kılıç, ÇTTAD XII/24 (2012); " + SALIM)
manset("1947.11.17", "1948.5.1", KURULTAY, "Kasım 1947, CHP Kurultayı. Maraş delegesi Emin Karpuzoğlu din meselesindeki oy kaybı için: “Bana ne derlerse desinler CHP'nin bu uğurdaki kaybı büyüktür.”")
manset("1947.11.17", "1948.5.1", KURULTAY, "Kasım 1947, CHP Kurultayı. Seyhan milletvekili Sinan Tekelioğlu: “Anaya, babaya, büyüğe itaat kalmadı…” Salon alkışladı.")
manset("1947.11.17", "1948.5.1", KURULTAY, "Kasım 1947, CHP Kurultayı. Bingöl milletvekili Tahsin Banguoğlu: “Dinin artık dünya politikasında işi yoktur ve biz dini bir politika olarak kullanmayacağız.”")
manset("1947.11.17", "1948.5.1", KURULTAY, "Kasım 1947, CHP Kurultayı. Gaziantep milletvekili Cemil Sait Barlas: “Türk milletinin son bekası ne dinde ne imandadır. Türk'ün kendi vicdanı ile Allah arasındadır.”")

# ---- 1948: muhalefet bölünüyor, Saka programı
beyanat(2543, "Mareşal'in Yeni Adresi", "gazete", "1948.7.20", "1948.11.1", DPM,
        "Temmuz 1948. Demokrat Parti'den kopanlar Millet Partisi'ni kuruyor. Mareşal Fevzi Çakmak, Demokratlarla arasındaki hesabı şöyle kapattı:",
        "Yurda iyilik yapmak isteyen herkes gibi ben de Demokrat Parti'yi desteklemekten asla çekinmedim.",
        "Mareşal Demokratların gevşediğini söylüyor. Yeni partinin fahri başkanlığını aldı.",
        [("Muhalefet bölünüyor. Karışma, seyret.", pp(25) + rejim(-0.02), 8),
         ("Mareşal'e saygıda kusur edilmesin: yeni partiye engel yok.", rejim(0.05) + kurum(3) + subay(-3) + pp(-20), 4),
         ("Yeni partinin kürsülerini yakından izlet.", rejim(-0.06) + kurum(-3) + pp(15), 3)], "A. Limoncuoğlu, Akademik Hassasiyetler 5/10 (2018)")
beyanat(2542, "“Sadece Taktiğimiz”", "meydan", "1948.2.15", "1948.5.15", DPM + _b("t45_hakem"),
        "15 Şubat 1948, İzmir. Demokrat Parti'nin içinde bir kanat, 12 Temmuz'dan beri iktidarla danışıklı dövüş yapıldığını söylüyor. Adnan Menderes bu suçlamaya cevap verdi:",
        "12 Temmuz'dan sonra bizim sadece taktiğimiz değişmiştir.", "",
        [("Söz kendi partisine söylendi. Üstüne alınma.", pp(10), 8),
         ("Taktik değiştiyse teminat da konuşulur.", rejim(-0.05) + pp(25) + kurum(-2), 3)], AKIN)
beyanat(2544, "Bütçenin Yarısı", "kursu", "1948.6.18", "1948.9.15", CHP + KL("bas", 3),
        "18 Haziran 1948, Meclis. Hasan Saka ikinci hükümetinin programını okuyor. Paranın nereye gittiğini tek cümleyle anlattı:",
        "Sekiz yıldır Devlet Bütçesinin yarısına yakın, hattâ zaman, zaman yarısından fazlası vatan müdafaasına ayrılmaktadır.",
        "Hükümet güvenoyu aldı. Rakam yerinde duruyor.",
        [("Pay korunur. Sınır beklemeye gelmez.", sd(0.02) + gecim(3), 7),
         ("Payın bir bölümü geçime kaydırılsın.", gecim(-4) + sd(-0.02) + subay(4), 5)], ZABIT + "18 Haziran 1948")
beyanat(2545, "Sandığın Başındaki Hâkim", "kursu", "1948.6.18", "1948.10.1", DPM + _nb("t45_serbest_secim"),
        "18 Haziran 1948, Meclis. Güvenoyu görüşmesinde Demokrat Parti'nin Eskişehir milletvekili İsmail Hakkı Çevik, seçimde yargı denetimi istedi:",
        "Hâkimin seçime nezaret etmesi politika ile iştigali demek değildir.", "",
        [("İstek haklı. Seçim kanunu yeniden ele alınsın.", rejim(0.07) + kurum(5) + pp(-50), 4),
         ("Hâkim siyasete karıştırılmaz. Kanun yerinde kalsın.", rejim(-0.05) + kurum(-3) + pp(20), 7)], ZABIT + "18 Haziran 1948")
beyanat(2549, "“Bizzat Koruyun Diyeceğiz”", "meydan", "1948.9.7", "1948.12.15", DPM + _nb("t45_serbest_secim"),
        "Eylül 1948. Demokrat Parti yöneticileri meydanlarda seçim kanununu anlatıyor. Yeni Asır'ın 7 Eylül'de verdiği söz:",
        "1950 yılına kadar böyle giderse millete mesuliyetler onlara ait olmak üzere mukaddes haklarını bizzat koruyun diyeceğiz.", "",
        [("Kanun değişecek. Takvimini açıkla.", rejim(0.08) + kurum(5) + pp(-60), 5),
         ("Meydan sözüdür. Kanun meydanda yazılmaz.", rejim(-0.05) + pp(20) + kurum(-2), 6)], OZT_G)
manset("1948.1.10", "1948.5.1", DPM, "Ocak 1948. Demokrat Parti milletvekili General Sadık Aldoğan, ödenek tartışmasında partisine: “Ben bu işlerde kimseden emir ve akıl alabilecek yapıda değilim…”")
manset("1948.2.10", "1948.6.1", DPM, "10 Şubat 1948, Yeni Sabah. Hikmet Bayur, Bayar'ın Balıkesir nutkundaki sözü aktarıp diktatörlük belirtisi saydı: “Nizamname hududu dışına çıkanlar kulaklarından tutulup Haysiyet Divanı'nda atılırlar.”")
manset("1948.6.22", "1948.10.1", DPM, "22 Haziran 1948, Kütahya. Adnan Menderes: “Halk partisi yıpranmış ve heyecanını kaybetmiş kadrosuyla eskimiş…”")
manset("1948.6.18", "1948.10.1", CHP + KL("bas", 3), "18 Haziran 1948, Meclis. Hasan Saka hükümet programında: “…bütçe masrafları için hiçbir suretle emisyon tedbirine gitmiyeceğiz.”")
manset("1948.6.18", "1948.10.1", DPM + var_ust("t45_hard", 40), "18 Haziran 1948, Meclis. Demokrat Partili İsmail Hakkı Çevik ekmek ve şeker fiyatları için, alayla: “Hükümetin hayatı ucuzlatma işindeki maharetinin canlı bir misali olarak ileri sürülebilir.”")

# ---- 1949: Günaltay, Atlantik Paktı
beyanat(2546, "Vicdan Hürriyeti", "kursu", "1949.1.24", "1949.4.15", _TEK + CUNTASIZ + NU_ + KL("bas", 4),
        "24 Ocak 1949, Meclis. Şemsettin Günaltay hükümet programını okuyor. Medresede okumuş bir tarih profesörü; programa bir cümle koymuş:",
        "Bütün diğer hürriyetler gibi vatandaşın vicdan hürriyetini de mukaddes tanırız.",
        "Muhalefet sıralarından Menderes programı iyi karşıladı.",
        [("Cümlenin karşılığı olsun: isteyene ilkokulda din dersi.", bayrak("t45_byn_din_dersi") + pop("democratic", -0.03) + itibar(-2) + pp(20), 8),
         ("Cümle programda kalsın, okul olduğu gibi.", pop("democratic", 0.01) + itibar(1) + pp(-10), 4)], OZT_G)
beyanat(2548, "Başbakanın Cevabı", "kursu", "1949.6.8", "1949.10.1", _TEK + CUNTASIZ + KL("bas", 4) + _b("t45_byn_din_dersi"),
        "8 Haziran 1949, Meclis. Millet Partili Osman Nuri Köni hükümeti din işlerine karışmakla suçlamıştı. Şemsettin Günaltay kürsüden cevap verdi:",
        "İlk mekteplerde din dersleri okutturmaya başlayan hükümetin başkanıyım.",
        "Aynı günlerde Ceza Kanunu'nun dini siyasete alet etmeyi cezalandıran 163. maddesi Meclis'te.",
        [("İkisi birlikte: hem ders hem ağır ceza. (Tarihî)", pp(20) + rejim(-0.03) + pop("democratic", -0.01), 8),
         ("Ders yeter. Ceza kanununa dokunma.", rejim(0.03) + pp(-20) + pop("democratic", -0.02), 4),
         ("İmam hatip kursları da açılsın.", pop("democratic", -0.03) + itibar(-2) + pp(10), 5)], OZT_G)
manset("1949.1.24", "1949.6.1", _TEK + CUNTASIZ + KL("bas", 4), "24 Ocak 1949, Meclis. Millet Partili Osman Nuri Köni hükümet programına cevabında: “Devlet adamlarının da din işlerine ve müesseselerine müdahale etmemeleri esastır.”")

beyanat(2550, "Paktın Dışında", "kursu", "1949.3.16", "1949.6.1", CHP + _NKOM + KL("dis", 2) + _nb("t45_natoda"),
        "16 Mart 1949, Meclis. Atlantik Paktı kuruluyor, Türkiye listede yok. Hariciye adına Necmettin Sadak konuştu:",
        "…sulha ve emniyete hizmet eden her andlaşmanın gerçekleşmesini Türkiye memnuniyetle karşılar.",
        "Kürsüye çıkan eski Hariciye Vekili Yusuf Kemal Tengirşenk daha kısa söyledi: “Atlantik Paktına girememişiz. Giremezdik zaten.”",
        [("Memnuniyet yeter. Kapıyı zorlamayız.", bati(-2) + sov(-2) + pp(10), 5),
         ("Kapı zorlanacak. Washington'a heyet gitsin.", bati(3) + sov(3) + pp(-30), 8)], YANIK)
beyanat(2552, "“İhtimali Zayıf Görüyorum”", "kulis", "1949.4.12", "1949.7.1", CHP + _NKOM + KL("dis", 2) + _nb("t45_natoda") + "country_exists = USA\n",
        "12 Nisan 1949, Washington. Necmettin Sadak, Amerikan Dışişleri Bakanı Dean Acheson'a sordu: bir yıl içinde Türkiye'yle yazılı bir ittifak olur mu? Acheson'ın kendi görüşme notuna göre cevabı:",
        "Açıkça söyledim, bunun gerçekleşme ihtimalini zayıf görüyorum.",
        "Görüşme gizliydi. Sadak iki gün sonra gazetecilere başka bir cümle kurdu.",
        [("Israr edilecek. Her kapı yeniden çalınsın.", bati(3) + pp(-30), 8),
         ("Cevap alındı. Yardım sürüyor, ötesi beklesin.", bati(-2) + sov(-2) + pp(10), 4)], "Truman Library, Acheson-Sadak görüşme notu, 12 Nisan 1949", ceviri=True)
manset("1949.3.16", "1949.7.1", DPM + _NKOM + _nb("t45_natoda"), "16 Mart 1949, Meclis. Atlantik Paktı görüşmesinde Fuad Köprülü: “Türk millet… hizmetini satan ücretli bir millet, ücretli asker değildir.”")
manset("1949.4.14", "1949.8.1", CHP + _NKOM + KL("dis", 2) + _nb("t45_natoda"), "14 Nisan 1949, Washington. Necmettin Sadak yabancı basına, İngilizce haberden çeviriyle: “Türkiye manen kendini Atlantik Paktı'nın siyasetine çok bağlı sayar.”")


# ================================================================ Parti 03 (arastirma/beyanat/24-beyanat-03), 1950-57
# Atlananlar: B3-12 ve B3-60 kırık parça; B3-50 birebir değil; B3-28, B3-43, B3-61, B3-65, B3-69, B3-73, B3-76, B3-77 küçük ya da kapalı; B3-17, B3-20 yineleme.
KIRIS = "Ö. Yıldırım Kırış, 1950 Seçimleri Sürecinde Söylem ve Tartışmalar"
YILDIRMAZ = "S. Yıldırmaz, 1950 Seçimleri ve Propaganda"
ASYA = "Asya (2024)"
LEVENT = "R. Levent, DP'nin Din Politikası (2021)"
UZUN = "H. Uzun, DP'nin Atatürk ve Türk İnkılabı ile İmtihanı, Atatürk Yolu 74"
YILMAZ54 = "E. Yılmaz, 1954 seçimleri, NWSA 5/4"
ERYILMAZ = "Eryılmaz (2019)"
DCAKMAK = "D. Çakmak, Akademik Bakış 2/3 (2008)"
ALBAYRAK = "M. Albayrak, Hürriyet Partisi"
SECIM50 = DPM + "date < 1950.5.14\n"
MEND = DPH + KL("bas", 5)
EYLUL = "OR = {\n\thas_country_flag = t45_izin_salon\n\thas_country_flag = t45_izin_meydan\n\thas_country_flag = t45_izin_bekle\n}\n"

# ---- 1950 seçimi
beyanat(2560, "Altı Ok ve Anayasa", "gazete", "1950.3.26", "1950.5.10", SECIM50,
        "26 Mart 1950. Seçime yedi hafta var. İnönü'nün demeci Cumhuriyet'te ve Ulus'ta çıktı. Muhatabı kendi partililer:",
        "Halk Partili vatandaşlarıma söyleyeyim ki, bizim inandığımız altı oklu prensiplerin anayasadan çıkarılması tabii olacaktır.",
        "Parti programı 1937'den beri anayasanın içinde. Söz partide soğuk karşılandı diyen de var, geç kaldı diyen de.",
        [("Sözün arkasında dur: devlet partiden ayrılacak.", rejim(0.08) + kurum(5) + pp(-50) + pop("democratic", -0.01), 6),
         ("Teşkilatı yatıştır: bu bir niyet, takvimi yok.", rejim(0.02) + pp(-10), 7),
         ("Demeç düzeltilsin. Altı ok yerinde kalır.", rejim(-0.06) + pp(30) + kurum(-3), 2)], YILDIRMAZ)
beyanat(2561, "“Tabiatıyla Çekilecektir”", "gazete", "1950.4.25", "1950.5.5", SECIM50,
        "10 Mayıs 1950. Seçime dört gün var. İnönü'nün demeci Cumhuriyet'te ve Ulus'ta. Kendinden üçüncü şahıs gibi söz ediyor:",
        "CHP seçimde çoğunluğu kaybederse İsmet İnönü tabiatıyla Cumhurbaşkanlığından çekilecektir.",
        "Cümle basit. Yirmi yedi yıldır bu memlekette kimse böyle bir cümle kurmadı.",
        [("Söz verildi. Valilere de aynı cümle yazılsın.", rejim(0.08) + kurum(6) + pp(-40), 8),
         ("Söz söylendi. Teşkilat yine de elinden geleni yapsın.", rejim(-0.03) + kurum(-3) + pp(20), 4)], YILDIRMAZ, gun=9)
beyanat(2562, "“Dediler”", "kongre", "1950.1.8", "1950.4.1", SECIM50,
        "8 Ocak 1950, CHP İzmir il kongresi. Cemil Sait Barlas, kampanyada köylere yayılan söylentileri saydı:",
        "…askerlik kalkacak dediler, eski harfler dönecek dediler…",
        "Barlas muhalefetten bu yola girmeyeceğine dair söz istedi.",
        [("İki parti ortak bir kampanya ahlakı bildirisi imzalasın.", rejim(0.05) + kurum(3) + pp(-30), 4),
         ("Söylentiyi söylentiyle karşıla. Teşkilat bilir.", rejim(-0.04) + pp(20), 6)], KIRIS)
beyanat(2563, "Ya Bugünkü Hal, Ya Yeni Devir", "meydan", "1950.3.6", "1950.5.10", SECIM50,
        "6 Mart 1950, Adana. Celâl Bayar meydanda seçimi iki cümleye indirdi:",
        "Siz reylerinizle ya bugünkü halin devamını istemiş olacaksınız yahut yeni bir devrin açılmasına hizmet edeceksiniz.",
        "Kalabalık “Hazırız” diye karşılık verdi.",
        [("Cevabı meydanda ver. İnönü de geziye çıksın.", pp(-30) + pop("democratic", -0.01) + rejim(0.02), 7),
         ("Cevabı icraat versin: seçime kadar ucuzluk.", gecim(-3) + borc(3) + pp(-20), 5)], KIRIS)
beyanat(2564, "Pehlivanın Sözü", "kongre", "1950.4.2", "1950.5.10", SECIM50,
        "2 Nisan 1950, Vatan. Demokrat Parti kongresinde kürsüye bir köylü çıktı: İdris Çamlıbel.",
        "Ben çok az tahsil görmüş eski pehlivanlardan bir köylüyüm, sizin gibi bir topluluk karşısında konuşma fırsatını ilk defa Demokrat Parti'de buldum.", "",
        [("Bizim kongrelerde de kürsü köylüye açılsın.", pop("democratic", -0.01) + pp(-25), 6),
         ("Bir delegenin sözü. Geçilsin.", pp(5), 6)], ASYA)
beyanat(2565, "Kadere Boyun Eğmek", "meydan", "1950.4.25", "1950.5.8", SECIM50,
        "4 Mayıs 1950, Cumhuriyet. İnönü seçim gezisinde. Sonucu nasıl karşılayacağını şöyle anlattı:",
        "Seçimlerin neticesi ne olursa olsun kadere boyun eğmek lazım gelecek.", "",
        [("Aynı cümle orduya ve idareye de duyurulsun.", rejim(0.06) + kurum(4) + subay(-4) + pp(-30), 7),
         ("Meydanda söylendi, meydanda kalsın.", pp(10), 5)], YILDIRMAZ, gun=4)
manset("1950.1.7", "1950.4.1", SECIM50, "7 Ocak 1950, Ulus. Peyami Safa muhalefet için: “Karşı tarafın en büyük hatası yaşını unutmasıdır.”")
manset("1950.1.30", "1950.5.1", SECIM50, "30 Ocak 1950, Manisa. CHP Genel Başkan Vekili Hilmi Uran: “Biz seçimleri parti seferberliği halinde hep birlikte çalışarak kazanacağız.”")
manset("1950.2.10", "1950.5.1", SECIM50, "Şubat 1950, Meclis. Seçim kanunu görüşülürken Demokrat Partili Nuri Özsan: “Arkadaşlar propaganda, seçimin ruhudur. Propagandasız seçim olmaz.”")
manset("1950.2.27", "1950.5.10", SECIM50, "27 Şubat 1950. Millet Partili Hikmet Bayur parti toplantısında: “Bizim için en büyük ümit delili işte bu baskıdır.”")
manset("1950.3.5", "1950.5.10", SECIM50, "5 Mart 1950, Zafer. Muhip Dıranas: “İktidarda yıpranmış bir partiye en büyük deva muhalefete geçmektir.”")
manset("1950.3.13", "1950.5.10", SECIM50, "13 Mart 1950, Zafer'in birinci sayfası: “Vatandaş Dikkat! Seçim listeleri çok yanlıştır. Listeyi kontrol etmezsen oyunu kullanamazsın.”")
manset("1950.4.1", "1950.5.10", SECIM50, "1 Nisan 1950, İstanbul. Celâl Bayar il kongresinde: “Şimdiye kadar milletin iradesiyle hükümetin değiştiği görülmemiştir. Bir kere bunu tahakkuk ettirelim.”")
manset("1950.4.20", "1950.5.12", SECIM50, "Mayıs 1950, Cumhuriyet. Demokrat Parti meydanlarda: “Bugünkü halinizden memnun iseniz oylarınızı iktidara, değilseniz bize veriniz.”")
manset("1950.4.20", "1950.5.12", SECIM50, "Mayıs 1950. Demokrat Parti mitinglerinden: “…ısmarlama milletvekili istemiyoruz, yalan vaatlere inanmıyoruz…”")
manset("1950.4.20", "1950.5.12", SECIM50, "Mayıs 1950. CHP'nin seçim ilanı, Demokratlardan kopanları hatırlatıyor: “Hürriyet istediler, hürriyeti kendi içlerinden kovdular.”")
manset("1950.4.25", "1950.5.12", SECIM50, "7 Mayıs 1950, Cumhuriyet. İnönü seçim gezisinde: “Bir seçim zamanında her gün, memleketin en az otuz yerinde toplantılar yapılan bir diktatörlük ülkesi görülmüş müdür?”")
manset("1950.4.25", "1950.5.12", SECIM50, "7 Mayıs 1950, Ulus. Nihat Erim: “CHP'yi iktidardan bir tek şey uzaklaştırabilir; o da aziz vatandaşların güvenini kaybetmektir.”")
manset("1950.5.14", "1950.7.1", _b("t45_dp_kuruldu") + NU_ + CUNTASIZ, "14 Mayıs 1950, Ulus, seçim sabahı: “Bugünün parolası şudur: Kanun içinde sonsuz seçim hürriyeti, kanun dışında hiçbir şey!”")
manset("1950.5.19", "1950.8.1", DPH, "19 Mayıs 1950, Kudret'in manşeti: “Fiili bir diktatörlük halkın vermiş olduğu oy pusulalarıyla sona ermiş bulunuyor.”")

# ---- 1950-52: yeni iktidar, ezan, Atatürk kanunu
beyanat(2566, "Millete Mal Olmuş", "kursu", "1950.5.29", "1950.8.1", MEND,
        "Mayıs 1950 sonu, Meclis. Adnan Menderes hükümet programını okuyor. İnkılaplar için bir ölçü koydu:",
        "Seçim beyannamemizde yazıldığı üzere millete mal olmuş inkılâplarımızı mahfuz tutacağız.",
        "Hangisinin mal olduğunu, hangisinin olmadığını program söylemiyor.",
        [("Ölçü böyle kalsın. Listesini zaman yazar.", pop("neutrality", -0.02) + pp(20) + itibar(-1), 8),
         ("Açıkla: geri alınacak bir inkılap yoktur.", pop("neutrality", 0.02) + pp(-30) + itibar(2), 4)], LEVENT)
beyanat(2567, "“Kendileridir”", "kulis", "1950.6.13", "1950.9.1", MEND + _b("t45_ezan_serbest"),
        "13 Haziran 1950, Demokrat Parti grubunun kapalı oturumu. Ezan kanunu görüşülecek. Muhalefet “inkılaplar elden gidiyor” diyor. Adnan Menderes grupta cevap verdi:",
        "Türbeleri açanlar kendileridir, din derslerini kabul edenler kendileridir.", "",
        [("Aynı cümle kürsüde de söylensin.", pp(25) + pop("neutrality", -0.01), 7),
         ("Grupta kalsın. Kanun tartışmasız geçsin.", pp(5) + rejim(0.02), 6)], "Salimoğlu, Nosyon 4 (2020)")
manset("1950.6.6", "1950.9.1", DPH + _b("t45_ezan_serbest"), "6 Haziran 1950, Ulus. Kemal Zeki Gençosman: “Ezanın Arapça okunacağını öğrendiğim bu sabahtan beri perişan bir halde olduğumu sizden neye gizleyeyim.”")
manset("1950.6.16", "1950.10.1", DPH + _b("t45_ezan_serbest"), "Haziran 1950, Sebilürreşad. Alaeddin Yılmaztürk ve 187 İstanbul Üniversitesi öğrencisinin Menderes'e telgrafı, ezan kararı için: “…hakiki vicdan hürriyetine doğru ilk adımı…”")

beyanat(2568, "İzmir'de Bir Cümle", "kongre", "1951.2.1", "1951.4.15", MEND,
        "Şubat 1951, Demokrat Parti İzmir il kongresi. Adnan Menderes delegelere konuştu:",
        "Türkiye bir Müslüman devletidir ve Müslüman kalacaktır. Müslümanlığın bütün icapları yerine getirilecektir.",
        "Necip Fazıl sözü coşkuyla karşıladı. Aynı ay Kırşehir'de Atatürk büstüne saldırıldı.",
        [("Söz söylendi. Teşkilat anlatsın.", pop("neutrality", -0.03) + pp(30) + itibar(-2) + subay(3), 7),
         ("Sözün yanına bir cümle ekle: laiklik teminattır.", pop("neutrality", 0.01) + pp(-20) + kurum(2), 5),
         ("Bir daha tekrar edilmesin.", pp(-10), 3)], "Ö. F. Kırmıt, Necip Fazıl'ın Menderes ile İlişkileri, Mukaddime (2021)")
beyanat(2572, "Kanunla Sevgi", "kursu", "1951.5.7", "1951.7.20", DPH,
        "7 Mayıs 1951, Meclis. Büstlere saldırılar üzerine hükümet Atatürk'ü koruma kanununu getirdi. İzmir'in bağımsız milletvekili Halide Edip Adıvar kürsüde. Saldırıları kınıyor, kanuna karşı çıkıyor. Ona göre bu, Atatürk'ü",
        "…Allahlaştırılmış, putlaştırılmış insanlar arasına koymak isteyen bir kanunla gelmek…",
        "Kanun komisyondan 9'a karşı 7 oyla geçmişti. Demokrat Parti grubunda da istemeyen var.",
        [("Kanun çıksın. (Tarihî)", kurum(2) + pop("neutrality", 0.02) + rejim(-0.02) + pp(20), 8),
         ("Daralt: yalnız heykele ve kabre saldırı suç olsun.", kurum(4) + rejim(0.03) + pp(-30), 5),
         ("Tasarıyı geri çek. Ceza kanunu yeter.", rejim(0.04) + pop("neutrality", -0.02) + subay(5) + pp(-20), 2)], UZUN)
beyanat(2569, "Kırşehir'de Öğrenciler", "meydan", "1951.3.6", "1951.5.15", DPH,
        "6 Mart 1951, Kırşehir. Şubat sonunda şehirdeki Atatürk büstü kırıldı. İstanbul Üniversitesi öğrenci birliği miting yaptı. Başkan Temel Enderoğlu:",
        "Biz son zamanlarda Atatürk düşmanlığının gitgide kuvvetlendiğini görerek üzülüyoruz.", "",
        [("Failler bulunsun, bu kadarı yeter.", kurum(2) + pp(-10), 7),
         ("Mitingin arkasında muhalefet var. Öyle söylensin.", rejim(-0.04) + pp(20) + subay(3), 5)], UZUN)
beyanat(2570, "İki Büklüm", "kulis", "1951.3.29", "1951.6.1", MEND,
        "29 Mart 1951, Demokrat Parti grubunun kapalı oturumu. Antalya milletvekili Burhanettin Onat, Adnan Menderes'in bakanlarına nasıl davrandığını anlattı:",
        "Bakan arkadaşlarından iki büklüm inkıyadı sabır bekleyen bir hali var maalesef.",
        "Grup huzursuz. Kabine sarsılıyor.",
        [("Kabineyi yenile, yine sen kur. (Tarihî)", pp(20) + rejim(-0.03) + kurum(-2), 8),
         ("Şikâyeti dinle. Bakanlara söz hakkı ver.", rejim(0.04) + kurum(3) + pp(-40), 4)], ALBAYRAK)
manset("1951.3.14", "1951.6.1", DPH, "14 Mart 1951, Yeni Konya. Ahmet Emin Yalman'ın “Kızıl Ruhlu Kara Kuvvet” yazısına başyazıyla cevap: “Bir yalan ve iftira karşısındayız.”")
manset("1951.3.15", "1951.6.1", DPH, "15 Mart 1951. İçişleri Bakanı Halil Özyürek gazetecilere: “Konya'da hadise diye bir şey yoktur.”")
manset("1951.3.17", "1951.6.1", DPH, "17 Mart 1951, Konya mitingi. Millet Partisi adına İsmail Küçükkeleş: “Konya otuz senedir isyankâr damgası taşımaktadır.”")
manset("1951.3.18", "1951.6.1", MEND, "18 Mart 1951, Cumhuriyet. Menderes mülakatında: “Atatürk inkılaplarının tek bekçisi Türk milletidir…”")
manset("1951.3.20", "1951.6.1", DPH, "20 Mart 1951. Şevket Rado, geri dönüş isteyenleri alaya alan yazısına şu başlığı koydu: “Atatürk hata etmiş!”")
manset("1951.4.10", "1951.7.1", DPH, "10 Nisan 1951, Zafer. Halide Edip Adıvar komisyonda: “Atatürk'ün heykeline tecavüzü yalnız Türkiye değil, Türkiye'nin dışındaki milyonlarca Müslüman da tasvip etmez.”")
manset("1951.4.17", "1951.7.1", DPH, "17 Nisan 1951, Ulus. Demokrat Partili General Selahattin Adil komisyonda: “Memlekette Kemalist zihniyeti belli edecek bir kanunun çıkarılmasını doğru bulmuyorum.”")
manset("1951.4.19", "1951.7.1", DPH, "19 Nisan 1951, Vatan. Ahmet Emin Yalman Atatürk kanunu için: “Böyle faydalı bir kanunu hazırlayıp, milleti bu bakımdan huzura kavuşturanlar varolsunlar.”")
manset("1951.5.4", "1951.8.1", MEND, "4 Mayıs 1951, Meclis. Menderes: “Atatürk heykellerini hükümete bir hücum vasıtası olmaktan çıkarmamız çok yerinde olur.”")
manset("1951.7.27", "1951.11.1", DPH, "27 Temmuz 1951, Akşam. Şevket Rado: “Atatürk sevgisi kanunla yaşatılamaz. Atatürk'ün adını ceza tehdidiyle yaşar tutmak istiyorsak yazık bize!”")

beyanat(2573, "Hürriyetin Düşmanları", "gazete", "1952.11.25", "1953.2.15", MEND + _nb("t45_yalman_korundu"),
        "Kasım 1952. Ahmet Emin Yalman Malatya'da vuruldu. Adnan Menderes suikastın ardından düşmanı tarif etti:",
        "Siyasi mürteci, dini mürteci, komünist ve diğer sapıklar hürriyetin düşmanıdırlar. Bunlarla mücadele edeceğiz.",
        "Liste uzun. Nereden başlanacağı hükümetin elinde.",
        [("Hepsiyle birden. Dergiler, dernekler, partiler.", kurum(-5) + rejim(-0.08) + pp(40) + pop("democratic", -0.01), 7),
         ("Yalnız tetiği çekenler ve azmettirenler.", kurum(5) + rejim(0.03) + pp(-30), 5)], LEVENT)
manset("1953.10.24", "1954.2.1", MEND, "24 Ekim 1953, Cumhuriyet. Menderes, Ulus'un eleştirileri için: “Moskova Radyosu'nun yayınları kadar iğrenç…”")
manset("1954.1.20", "1954.5.1", DPH + "has_idea = t45_koy_enstituleri\n", "20 Ocak 1954, Meclis. Millî Eğitim Bakanı Rıfkı Salim Burçak, enstitüleri öğretmen okullarıyla birleştiren tasarıyı savunurken: “Şimdi biz şehirli ve köylü çocuklarını bir arada okutacağız.”")

# ---- 1954: basın kanunu, seçim, Kırşehir
beyanat(2575, "Yabancı Emeller", "meydan", "1954.3.25", "1954.4.25", DPH,
        "18 Nisan 1954, Hergün. Seçime iki hafta var. Petrol ve yabancı sermaye kanunları yeni çıktı. İsmet İnönü seçim gezisinde:",
        "Biz bu memleketi yabancı emellere kaptırmayız.", "",
        [("Cevabı meydanda ver: bu kanunlar kalkınmadır.", pp(20) + bati(2) + rejim(-0.02), 8),
         ("Kanunlara bir teminat maddesi ekleneceğini söyle.", pp(-30) + bati(-3) + kurum(3), 4),
         ("Cevap verme. Sandık konuşsun.", pp(5), 5)], YILMAZ54, gun=18)
beyanat(2574, "Korkusuz Yaşama Hakkı", "kursu", "1954.3.9", "1954.5.1", MEND,
        "9 Mart 1954, Meclis. Yeni basın kanunu gazeteciye hapis ve para cezası getiriyor. Adnan Menderes kanunu şöyle savundu:",
        "Bütün vatandaşlarımızın namus, şeref ve haysiyetlerinden emin olarak korkusuz yaşama hakkına sahip olmalarını temin etmek icap eder.",
        "Gazeteciler, yazdığını ispat etme hakkının kanunda olmadığını söylüyor.",
        [("Kanun olduğu gibi çıksın. (Tarihî)", kurum(-6) + rejim(-0.07) + pp(40), 8),
         ("Kanuna ispat hakkını ekle.", kurum(6) + rejim(0.05) + pp(-50), 3)], ALBAYRAK)
beyanat(2576, "“Siyasi Zorba”", "meydan", "1954.3.25", "1954.4.28", MEND,
        "25 Nisan 1954, Samsun. Son Posta'nın verdiği mitingde Adnan Menderes İnönü'yü anlattı:",
        "Memlekete bir ölüm sükûtu getirmiş olan siyasi zorba İnönü milletin reylerini çalarak kendisini haksız yere mebus ve Reisicumhur yaptırmıştır.", "",
        [("Kampanyanın dili budur.", pp(20) + rejim(-0.04) + subay(4), 8),
         ("Bu cümle bir daha kurulmasın.", pp(-20) + rejim(0.03) + subay(-3), 4)], YILMAZ54, gun=25)
beyanat(2577, "Aspirin ve Optalidon", "kulis", "1954.5.5", "1954.8.15", MEND,
        "Mayıs 1954. Seçim kazanıldı. Ahmet Emin Yalman, Adnan Menderes'le baş başa konuştu; öğüt vermek istiyordu. Yalman'ın hatıralarına göre aldığı cevap:",
        "Ben kendi kendime son kararı vereceğim, dilersem aspirin dilersem optalidon kullanacağım…",
        "Görüşme özeldi.",
        [("Kapı yine de açık kalsın. Dinlemek bedava.", kurum(3) + rejim(0.03) + pp(-20), 5),
         ("Karar verilmiştir. Öğüt istenmiyor.", kurum(-3) + rejim(-0.04) + pp(20), 7)], DCAKMAK)
beyanat(2578, "Ortaçağ İşi", "kursu", "1954.11.15", "1955.2.1", MEND + _b("t45_kirsehir_ilce"),
        "15 Kasım 1954, Meclis. İsmet İnönü, ilçe yapılan Kırşehir için konuştu:",
        "Bir kasaba halkına reyinden dolayı ceza tertip edilmesi Ortaçağ'da yapılan işlerdendir.",
        "Adnan Menderes'in cevabı da zabıtta: “Gözüme bak Paşa, gözüme bak! Senin kazip şöhretinden çekinecek, korkarak kimse yok burada…”",
        [("Cevap verildi. Konu kapandı.", pp(20) + rejim(-0.04), 8),
         ("Kavga ayrı, Kırşehir ayrı. Dönüş yolunu düşün.", kurum(5) + rejim(0.04) + pp(-40), 3)], ERYILMAZ)
manset("1954.4.5", "1954.5.1", DPH, "Nisan 1954. Celâl Bayar seçim gezisinde, suç işlese oğlunu bile görevden indireceğini söyledikten sonra: “Bizim Atatürk'ten aldığımız devlet terbiyesinin icabı budur.”")
manset("1954.4.22", "1954.6.1", MEND, "22 Nisan 1954, Rize. Menderes: “Reylerinizi şimdiye kadar yaptıklarımız için değil bundan sonra yapacağımız büyük hizmetler için istiyoruz.”")
manset("1954.4.23", "1954.6.1", MEND + _b("t45_natoda"), "23 Nisan 1954, Ordu. Menderes: “Türkiye, Kanuni devirlerinden beri şimdiki kadar büyük bir dış itibara sahip olmamıştır.”")
manset("1954.4.26", "1954.6.1", DPH + var_ust("t45_hard", 40), "26 Nisan 1954, Son Posta. CHP'nin seçim propagandasından: “…ucuzluk vadettiler, pahalılık getirdiler…”")
manset("1954.5.3", "1954.7.1", DPH, "3 Mayıs 1954, Zafer'in manşeti: “Halk Partisi'nin Müthiş Hezimeti”")

# ---- 1955: bahar havası, ispat hakkı, kabinenin düşmesi
beyanat(2583, "“Şahsım Adına”", "kulis", "1955.11.29", "1956.1.20", MEND,
        "29 Kasım 1955, Demokrat Parti grubu. Grup bakanlara ateş püskürüyor; kabine ayakta duramıyor. Adnan Menderes kürsüye çıktı ve oyu bakanları için değil, kendisi için istedi:",
        "Şahsım adına ve kendim için sizden itimat istiyorum.",
        "Bakanlar çekildi. Güven yalnız bir kişiye verildi.",
        [("Yeni kabineyi aynı elle kur. (Tarihî)", pp(40) + rejim(-0.06) + kurum(-4), 8),
         ("Grubun istediği adları kabineye al.", pp(-20) + rejim(0.04) + kurum(3), 5),
         ("Grubun asıl şikâyetini dinle: basın ve pahalılık.", pp(-50) + rejim(0.06) + kurum(5) + gecim(-2), 2)], ERYILMAZ)
beyanat(2579, "İspat Hakkı", "gazete", "1955.7.21", "1955.10.1", DPH + _nb("t45_fren_ispat"),
        "21 Temmuz 1955. Gazeteci, yazdığını mahkemede ispat edebilsin mi? Demokrat Parti'nin içi bu soruyla ikiye ayrıldı. Kuruculardan Fevzi Lütfi Karaosmanoğlu açık konuştu:",
        "Matbuata ispat hakkının tanınmasından yanayım.", "",
        [("Parti içi mesele. Grupta konuşulur, gazetede değil.", rejim(-0.04) + pp(20) + kurum(-2), 7),
         ("Teklif gruba gelsin, serbest oylansın.", rejim(0.05) + kurum(4) + pp(-40), 4)], DCAKMAK)
beyanat(2580, "Partiyi Tekmeleyenler", "kongre", "1955.10.15", "1956.1.1", MEND + _nb("t45_fren_ispat"),
        "Ekim 1955, Demokrat Parti'nin dördüncü büyük kongresi. İspat hakkını isteyen milletvekilleri salonda. Adnan Menderes onlara kürsüden seslendi:",
        "Mebus seçildikten sonra partiyi tekmeleyenlere karşı elbette tedbir bulacağız.", "",
        [("Tedbir bulunsun: ihraç.", rejim(-0.06) + kurum(-4) + pp(40), 8),
         ("Söz kongrede kalsın. Kimse çıkarılmasın.", rejim(0.04) + kurum(3) + pp(-30), 4)], ERYILMAZ)
beyanat(2582, "Hiçbir Sebep ve Bahane", "kursu", "1955.11.1", "1956.1.15", DPH + EYLUL,
        "1 Kasım 1955, Meclis'in açılışı. 6 ve 7 Eylül gecesinin üstünden iki ay geçmedi. Celâl Bayar açış nutkunda o geceye geldi:",
        "Türkiye, vatandaş hakkına tecavüz etmek için hiçbir sebep ve bahaneyi meşru addetmiyen bir diyardır.",
        "Zabıt alkışları yazıyor. Kırılan camların, yıkılan dükkânların hesabı ise henüz görülmedi.",
        [("Cümlenin karşılığı olsun: zarar eksiksiz ödensin.", azinlik(-6) + borc(3) + bati(3) + pp(-40), 6),
         ("Nutuk yeter. Mesele kapanmıştır.", azinlik(4) + bati(-3) + pp(15), 6)], "TBMM Zabıt Ceridesi, 1 Kasım 1955")
beyanat(2581, "Ürdün'e Verilen Söz", "kursu", "1955.11.10", "1956.2.15", DPH + _NKOM + "country_exists = JOR\n",
        "Kasım 1955. Celâl Bayar'ın Ürdün gezisinde söylediği bir cümle Meclis'e geldi; kürsüden Fuad Köprülü okudu:",
        "Eğer kardeş Ürdün'ün ordusu bir gün haksız bir tecavüze uğrarsa o zaman Türk ordusu onların yanında görülürse bundan hayret duyulmamalıdır.",
        "Kars milletvekili Kemal Güven bu söz için soru önergesi verdi.",
        [("Söz sözdür. Amman'a bir askerî heyet gitsin.", bati(3) + sov(3) + sd(0.01) + pp(-20), 5),
         ("Bir dostluk cümlesiydi. Taahhüt değildir.", bati(-2) + pp(10), 8)], "TBMM Zabıt Ceridesi, 23 Aralık 1955")
beyanat(2584, "Askerî Uçak", "kursu", "1955.12.23", "1956.3.15", DPH,
        "23 Aralık 1955, Meclis. Diyarbakır milletvekili Mustafa Ekinci, partililerin askerî uçakla taşınmasını sordu:",
        "Bugün askerî uçakların kullanılmasını bilhassa vicdanım tasvibetmiyor, aklım, kafam almıyor.",
        "Cevabı Ethem Menderes verdi: “Fakat her şey bu kürsüden konuşulamaz.” Soru kapandı.",
        [("Kapandıysa kapanmıştır.", kurum(-3) + subay(3) + pp(10), 8),
         ("Askerî araç parti işinde kullanılmaz. Genelge çıksın.", kurum(4) + subay(-4) + pp(-30), 4)], "TBMM Zabıt Ceridesi, 23 Aralık 1955")
manset("1955.3.1", "1955.8.1", DPH, "1955, New York. CHP Genel Sekreteri Kasım Gülek gazetecilere: “Biz dünyaya karşı birbirimizi kötüleyecek insanlar değiliz, hepimiz Türk'üz.”")
manset("1955.8.14", "1955.11.13", DPH, "14 Ağustos 1955, Zafer. Muhalefetin belediye seçimine girmeme kararı için: “Buna muhalefet değil, sadece hıyanet denir.”")
manset("1955.11.12", "1956.2.1", DPH + _nb("t45_fren_ispat"), "12 Kasım 1955, Cumhuriyet. Demokrat Parti'den kopan Fethi Çelikbaş: “Bizim mücadelemiz şahıslarla değil, zihniyet iledir.”")
manset("1955.12.1", "1956.3.1", DPH + _b("t45_byn_2583"), "Aralık 1955, Ulus. Hüseyin Cahit Yalçın: “Düşen bir kabine değildir. Bir zihniyet düşüyor. Bir felaket sona eriyor.”")
manset("1955.12.10", "1956.3.1", DPH, "Aralık 1955, Meclis. İnönü hükümet programı üzerine: “…biz ciddi bir rejim buhranı ile karşı karşıyayız.”")


# ================================================================ Parti 04 (arastirma/beyanat/24-beyanat-04), 1957-61
# Atlananlar: B4-37 modda (t45.415); B4-47, B4-48 modda (t45.465); B4-17, B4-31, B4-40, B4-44, B4-67 küçük; B4-04 ve B4-21 yineleme.
OZDURGUN = "Y. Özdurğun, 1957 seçimleri, Van YYÜ SBE Dergisi 51 (2021)"
INCE = "D. İnce Erdoğan, Vatan Cephesi, Belgi 19 (2020)"
ARSLAN = "Arslan, Türk Parlamento Tarihi XI. Dönem, C. 1"
SANLI = "Sanlı, CTAD 27"
EMEKDER = "Emekder, 1961 halkoylaması"
TUGLU = "F. Tuğluoğlu, 1961 Anayasa Referandumu, Akademik Bakış 12/24"
# 27 Mayıs 1960'ta kurulan yönetim (başka tarihli bir cuntayla karışmasın): bayrağı aylık denetim diker
S_M.append("if = {\n\tlimit = {\n\t\tdate > 1960.5.26\n\t\tdate < 1960.8.1\n\t\thas_country_flag = { flag = t45_cunta days < 70 }\n\t\tNOT = { has_country_flag = t45_byn_27mayis }\n\t}\n\tset_country_flag = t45_byn_27mayis\n}")
M27 = _b("t45_cunta") + _b("t45_byn_27mayis")
MBK = M27 + "NOT = { has_idea = t45_dort_yil }\n"
OYLAMA = MBK + _nb("t45_secim_61")      # anayasa halkoyuna gidiyor
SECIM57 = DPH + "date < 1957.10.27\n"

# ---- 1957 seçimi
beyanat(2602, "Kahve ve Baraj", "meydan", "1957.9.25", "1957.10.15", SECIM57 + KL("bas", 5) + var_ust("t45_borc", 40),
        "Ekim 1957, İzmir. Seçim haftaları. Çarşıda kahve bulunmuyor, döviz yok. Adnan Menderes meydanda, yapılmakta olan barajları göstererek cevap verdi:",
        "Bize lazım olan kahve değil, bunlardır.",
        "Söz ertesi gün kahvehanelerde tekrarlanıyor. Kimi gülerek, kimi gülmeyerek.",
        [("Söz doğrudur. Döviz yatırıma gider.", borc(2) + gecim(3) + pp(20), 7),
         ("Seçime kadar bir gemi kahve getirt.", borc(4) + gecim(-3) + pp(-20), 6),
         ("İkisini de anlat: baraj bitince kahve de gelecek.", pp(-10) + ist(0.01), 4)], OZDURGUN, gun=12)
beyanat(2600, "“Tahakkuk Etmiştir”", "meydan", "1957.5.26", "1957.8.15", MEND,
        "26 Mayıs 1957, Sivas. Seçim öne alınacak. Muhalefet seçim güvenliği yok diyor. Adnan Menderes aksini söyledi:",
        "Serbest seçim rejimi bütün şartları ve icapları ile tahakkuk etmiştir.", "",
        [("Öyleyse seçim kanununa dokunulmaz.", rejim(-0.05) + kurum(-3) + pp(25), 8),
         ("Söz doğru çıksın: sandık kurullarına muhalefet de girsin.", rejim(0.06) + kurum(5) + pp(-50), 3)], OZDURGUN)
beyanat(2601, "Ortak Liste", "kursu", "1957.9.5", "1957.10.20", SECIM57,
        "Eylül 1957, Meclis. Muhalefet partileri seçime ortak listeyle girmek istiyor; hükümetin tasarısı bunu yasaklıyor. Tasarıyı Demokrat Parti sıralarından Hikmet Bayur savundu:",
        "İş birliği gayretleri son derece zararlı bir düşüncedir.",
        "İnönü'nün cevabı da zabıtta: “…biz hakkı Millet Meclisi korusun diyoruz.”",
        [("Kanun çıksın. (Tarihî)", rejim(-0.08) + kurum(-5) + pp(40) + subay(4), 8),
         ("Tasarıyı geri çek. Kim kiminle isterse girsin.", rejim(0.08) + kurum(5) + pp(-60), 3)], INCE)
manset("1957.3.1", "1957.9.1", DPH + _b("t45_kirsehir_ilce"), "1957, Meclis. Kırşehir milletvekili Osman Bölükbaşı sordu: “Rejimi bu hale getiren kindar adam kimdir?” Cevabını kendisi verdi: Bayar.")
manset("1957.10.5", "1957.10.26", SECIM57 + KL("bas", 5), "Ekim 1957, Giresun. Menderes, altı ayda demokrasi vaat eden CHP'ye: “Bu iş madem bu kadar kolaydı da 27 sene neden yapmadın?”")
manset("1957.10.13", "1957.12.1", DPH + KL("bas", 5), "13 Ekim 1957, Erzurum. Menderes: “İktisadi buhrandan bahsediyorlar, sebep göstermiyorlar… Pahalılıktan bahsediyorlar. Bunu nasıl gidereceklerini söylemiyorlar.”")
manset("1957.10.13", "1957.12.1", DPH + KL("bas", 5), "13 Ekim 1957, Trabzon. Menderes İnönü için: “O hastalığın adı da ‘Daüliktidar' yani iktidar hastalığıdır.”")
manset("1957.10.14", "1957.12.1", DPH + var_ust("t45_borc", 40), "14 Ekim 1957, Giresun ve Ordu. İnönü: “Ben para buhranını iktidarımızda dört beş defa geçirdim. Ömrüm boyunca ıstırabını unutamadım.”")
manset("1957.10.15", "1957.12.1", DPH + var_ust("t45_hard", 40), "15 Ekim 1957, Samsun. İnönü: “…hayat pahalılığından bahsetmek kusur hale getirildi. Para değerinden bahsetmek resmi ithamlara maruz bırakıldı.”")
manset("1957.10.17", "1957.12.1", DPH, "17 Ekim 1957, Urfa. Celâl Bayar: “Bize Demirkırat'ı çok koşturuyorsunuz diyorlar. Biz koşturmakta devam edeceğiz, korkmasınlar bu at çatlamaz idmanı yerindedir.”")
manset("1957.10.21", "1957.12.1", DPH, "21 Ekim 1957, İstanbul mitingi. İnönü: “…yabancı sermayeye, yerli sermaye üzerinde imtiyaz verilmesin.”")
manset("1957.10.22", "1957.12.15", DPH + _nb("t45_fren_ispat"), "22 Ekim 1957, Balıkesir. Demokrat Parti'nin kurucularından Fuad Köprülü, şimdi Hürriyet Partisi adına: “Bu seçim mücadelesi, tek parti, tek şef sistemini canlandırmak isteyen bir adama karşı koca bir milletin mücadelesidir.”")
manset("1957.10.23", "1957.12.15", DPH + _nb("t45_fren_ispat"), "23 Ekim 1957, Vatan. Hürriyet Partili Fevzi Lütfi Karaosmanoğlu: “Türk milleti huzursuzdur. Bu memleket karanlıklar içindedir.”")
manset("1957.10.23", "1957.12.15", DPH, "23 Ekim 1957, Balıkesir. İnönü iktidara: “1950'de aldığınız o seçimi ne hale getirdiniz?”")
manset("1957.11.22", "1958.2.1", DPH, "22 Kasım 1957, Meclis. CHP'li Faik Ahmet Barutçu: “…17 günden beri memleket muvakkat bir Hükümetle idare edilmektedir.”")
manset("1957.12.4", "1958.3.1", DPH, "4 Aralık 1957, Meclis. İnönü hükümet programı üzerine: “Bizim tarihten gelen tabiatımız odur ki, çok şikayet ettiğimiz bir idare altında bulunsak bile, vatan müdafaası günü, hudut boyunda, vazife uğrunda, can vermekten başka bir hareket bilmeyiz.”")
beyanat(2603, "“Meclis Yıkılıyor”", "kursu", "1957.12.4", "1958.3.1", DPH,
        "4 Aralık 1957, Meclis. Tartışmalı bir oylama, sıralar ayakta. Demokrat Parti'nin Manisa milletvekili Samet Ağaoğlu kendi sıralarına seslendi:",
        "Meclis yıkılıyor, dikkat edin.. Biz yıkmayalım Meclisi",
        "Aynı oturumda bir muhalefet milletvekili iki oturum için Meclis'ten çıkarıldı.",
        [("Ağaoğlu haklı. Başkanlık usule dönsün.", rejim(0.05) + kurum(4) + pp(-30), 4),
         ("Çoğunluk bizde. Usul de bizde.", rejim(-0.06) + kurum(-4) + pp(25) + subay(3), 8)], ARSLAN)

# ---- 1958-59: Irak, Vatan Cephesi
beyanat(2605, "“Asıl ve Esastan Âri”", "kursu", "1958.8.21", "1958.11.1", DPH + KL("dis", 7) + "country_exists = IRQ\n",
        "21 Ağustos 1958, Meclis olağanüstü toplandı. Bağdat'ta darbe oldu, kral öldürüldü. Sınıra asker yığıldığı, Irak'a girileceği konuşuluyor. Fatin Rüştü Zorlu kürsüden yalanladı:",
        "…bizim asker göndermemiz, Irak'a girmemiz ve saire hususundaki bütün haberler herhangi bir asıl ve esastan âridir.",
        "Yaygın kanı başka: karar verilmişti, Washington durdurdu.",
        [("Yalanlama yeter. Dosya kapansın.", kurum(-3) + pp(15), 8),
         ("Muhalefete kapalı oturumda bilgi ver.", kurum(5) + rejim(0.04) + pp(-40), 4),
         ("Sınırdaki birlikler geri çekilsin, bu da duyurulsun.", sd(-0.02) + bati(2) + subay(3) + pp(-20), 3)], ARSLAN)
beyanat(2606, "İdam Sehpaları", "meydan", "1958.9.6", "1958.11.20", MEND,
        "6 Eylül 1958, Balıkesir. Bağdat'taki darbenin üstünden iki ay geçmedi. Adnan Menderes, ihtilal kışkırtıcılığıyla suçladığı muhalefete seslendi:",
        "Buna cüret edenlerin idam sehpalarında can verdiklerini hatırlasınlar onlardan ibret alsınlar.",
        "Cümle bütün gazetelerde.",
        [("Söz söylendi. Geri alınmaz.", rejim(-0.08) + kurum(-4) + subay(6) + pp(30), 7),
         ("Ertesi gün yumuşat: kasıt tarihteki örneklerdi.", rejim(0.02) + pp(-20), 5),
         ("Radyo bu cümleyi vermesin.", kurum(-2) + subay(3) + pp(-5), 3)], INCE)
beyanat(2608, "Vatan Cephesi", "meydan", "1958.10.12", "1959.1.15", MEND,
        "12 Ekim 1958, Manisa. Muhalefet partileri güç birliğine gidiyor. Adnan Menderes karşısına yeni bir ad koydu:",
        "Aziz Vatandaşlarım, Vatan Cephesi'nde birleşerek eserlerimizi hep birlikte muhafaza edeceğiz.",
        "Ertesi gün Zafer'in manşeti: “Nifak Cephesine Karşı, Vatan Cephesi'nin Teşkili Zaruridir!”",
        [("Katılanların adını radyo her akşam okusun. (Tarihî)", rejim(-0.08) + kurum(-6) + pp(40) + subay(5), 8),
         ("Cephe parti işidir. Radyo karışmasın.", rejim(-0.02) + pp(10), 5),
         ("Cepheye cephe açılmaz. Sözü geri çek.", rejim(0.06) + kurum(4) + pp(-60), 2)], "Tunç, Vatan Cephesi (Eskişehir); " + INCE)
beyanat(2607, "Paydos", "gazete", "1958.9.23", "1958.12.15", MEND,
        "23 Eylül 1958, Ulus. İsmet İnönü, Başbakan'ın “demokrasiye paydos” dediğini öne sürerek yazdı:",
        "…demokrasiye paydos demeğe D.P. Genel Başkanının gücü yetmiyecektir.",
        "Adnan Menderes böyle bir söz söylemediğini açıkladı. Aydın il kongresinde şunu dedi: “Biz, demokrasiye paydos demek ve onu yıkmak değil, fitneyi yok etmek azmindeyiz.”",
        [("Fitne lafının arkasında dur.", rejim(-0.05) + pp(25) + subay(3), 8),
         ("Tekzip yeter. Fitne sözü tekrarlanmasın.", rejim(0.03) + pp(-15), 5)], ARSLAN)
beyanat(2609, "Alpu'dan Bir Telgraf", "radyo", "1959.1.5", "1959.6.1", MEND + _b("t45_byn_2608"),
        "1959. Vatan Cephesi'ne katılma telgrafları geliyor. Biri Eskişehir'in Alpu ilçesinden, CHP ilçe yöneticisi Resmi Tarhan'dan. Ailesi ve yirmi bir arkadaşıyla geçiyor; gerekçesi:",
        "Mensubu bulunduğum Cumhuriyet Halk Partisinin inkârcı zihniyetini daha fazla taşımamak için…",
        "Telgraflardaki rakam tartışmalı: iki yüz bin diyen var, bir milyon diyen var.",
        [("Telgraf radyoda okunsun.", rejim(-0.04) + kurum(-3) + pp(20), 8),
         ("Teşekkür yazılsın, radyoya verilmesin.", pp(5) + rejim(0.02), 5)], "Tunç, Vatan Cephesi (Eskişehir)")
manset("1958.8.21", "1958.11.15", DPH + "country_exists = IRQ\n", "21 Ağustos 1958, Meclis. İnönü, Bağdat darbesi üzerine: “Bölgemizdeki memleketlerin demokratik rejim içinde insan haklarından istifade eden cemiyetler halinde bulunmalarının her bakımdan kuvvet ve itibar kaynağı olduğu bir kere daha anlaşılmıştır.”")
manset("1958.9.21", "1958.12.1", MEND, "21 Eylül 1958, İzmir. Menderes il kongresinde: “Halk Partisi, ömrü boyunca dış tehlikeleri ileri sürerek içte tek parti, tek millet, tek şef idaresinin müdafaasını yapmış…”")
manset("1958.10.5", "1959.1.1", MEND, "Ekim 1958. Menderes yurt gezisinde, muhalefetin güç birliği için: “Bir Ehli Salip Cephesi olarak karşımıza dikilecekler.”")
manset("1958.11.28", "1959.3.1", DPH, "28 Kasım 1958, Çorum. Celâl Bayar: “Eğer bir mâni çıkarsa, bu milletin azim ve iradesi o mâniyi iyi bir karınca gibi ayağının altında ezmeye muktedirdir.”")
manset("1959.1.12", "1959.5.1", DPH, "12 Ocak 1959, CHP Kurultayı. Kasım Gülek: “1957 seçimlerinden sonra anlaşılmıştır ki seçim Kanununda emniyet ve eşitlik şartları tesis olunmadıkça…”")
manset("1959.11.1", "1960.3.1", DPH + _b("t45_kibris_gerginligi") + _nb("t45_kibris_formul") + _nb("t45_kibris_erken"), "1 Kasım 1959, Meclis. Celâl Bayar açış nutkunda: “…Kıbrıs meselesi, bu devre içinde halledilmiştir.”")

# ---- 1960 baharı
beyanat(2612, "Kore Milleti", "kursu", "1960.4.27", "1960.5.22", KOMISYON,
        "27 Nisan 1960, Meclis. Tahkikat Encümeni'ne yetki veren kanun görüşülüyor. Seul'de öğrenciler günlerdir sokakta; dün Syngman Rhee çekildi. İsmet İnönü kürsüde:",
        "Baskı tertipçileri bilsinler ki, Türk Milleti Kore Milletinden daha az haysiyetli değildir.",
        "Çoğunluk ayakta. Başkanlık ceza istiyor.",
        [("On iki oturum çıkarılsın, söz zabıttan silinsin. (Tarihî)", rejim(-0.1) + kurum(-6) + subay(10) + pp(30), 8),
         ("Ceza verilmesin. Söz zabıtta kalsın.", rejim(0.05) + kurum(4) + subay(-4) + pp(-50), 3),
         ("Oturumu kapat, kanunu bir hafta ertele.", rejim(0.03) + subay(-2) + pp(-30), 3)], ARSLAN)
beyanat(2614, "Son Toplantı", "kursu", "1960.4.25", "1960.5.20", KOMISYON,
        "25 Mayıs 1960, Meclis. Tatilden önceki son oturum. Sokakta öğrenci, caddede asker var. Osman Bölükbaşı iktidar sıralarına konuştu:",
        "Bu memlekette gece uykularınızı kaçıran hâdiseler bir gün vukubulursa bunun mesulleri sizler olacaksınız. Zulmünüz olmazsa ayaklanma olmaz.",
        "Meclis tatile giriyor.",
        [("Meclis tatile girsin. (Tarihî)", rejim(-0.04) + subay(6) + pp(10), 8),
         ("Tatili ertele. Komisyonun yetkileri yeniden konuşulsun.", rejim(0.08) + kurum(6) + subay(-10) + pp(-70), 2)], ARSLAN, gun=22)
beyanat(2613, "Temelinin Altına", "kulis", "1960.4.29", "1960.5.24", KOMISYON + KL("bas", 5),
        "29 Nisan 1960, Demokrat Parti grubunun kapalı oturumu. Dün İstanbul'da, bugün Ankara'da üniversite karıştı. Tutanak yıllarca açılmadı. Adnan Menderes grupta:",
        "Üniversiteye girmek değil, temelinin altına gireceğiz.",
        "Aynı oturumdan iki cümle daha: “Bugün fiilen ihtilal içindeyiz.” Ve: “Bu gazeteleri kapatacağız, bu adamları içeri tıkacağız.”",
        [("Üniversiteler kapatılsın, gazeteler de. (Tarihî)", rejim(-0.1) + kurum(-8) + subay(10) + itibar(-4) + pp(30), 8),
         ("Öfke grupta kalsın. Üniversiteyle konuşacak biri gitsin.", rejim(0.05) + kurum(4) + subay(-5) + pp(-50), 3)], "Sözcü, 22 Kasım 2022, DP grup tutanağı haberi")
beyanat(2611, "“Yazıklar Olsun Paşa”", "kursu", "1960.4.18", "1960.5.20", KOMISYON,
        "18 Nisan 1960, Meclis. Tahkikat önergesi görüşülüyor; İnönü bir ihtilalden söz etti. Demokrat Parti milletvekili Osman Kavrakoğlu cevap verdi:",
        "Neden ve kime karşı isyan olacak? Bize karşı mı?.. Demokrat iktidara karşı mı? Yazıklar olsun Paşa!..", "",
        [("Kavrakoğlu grubun sesidir.", rejim(-0.04) + pp(20) + subay(3), 8),
         ("Soru yerinde: kime karşı? Cevabını sessizce ara.", kurum(3) + subay(-3) + pp(-20), 3)], ARSLAN)

# ---- 27 Mayıs'tan sonra
beyanat(2619, "Tebliğ", "radyo", "1960.11.25", "1961.2.1", MBK,
        "13 Kasım 1960, radyo. Cemal Gürsel imzalı tebliğ Millî Birlik Komitesi'nin dağıtıldığını, yeniden kurulduğunu duyurdu. Gerekçe tek cümle:",
        "MBK'nın çalışmaları, memleketin yüksek menfaatlerini tehlikeye sokacak bir duruma düşürdüğünden…",
        "On dört üye yurt dışı görevlere gönderildi. Akis'in başlığı: “Hizmet ettiler ve bitti, sağ olsunlar!”",
        [("Tebliğ yeter. Gerekçe ayrıca açıklanmasın.", kurum(-2) + subay(3) + pp(15), 8),
         ("Gerekçe açıklansın: ayrılık neydi, millet bilsin.", kurum(4) + rejim(0.04) + subay(5) + pp(-40), 4),
         ("Seçim tarihini şimdi ilan et, tebliğin yanına koy.", kurum(5) + rejim(0.08) + bati(4) + pp(-50), 4)], "Eryaman, Akis ve 14'ler")
beyanat(2615, "Saat On Altı", "radyo", "1960.5.27", "1960.8.1", M27,
        "27 Mayıs 1960, saat 16.00, radyo. Cemal Gürsel ilk kez kendi sesiyle konuştu:",
        "…asla bir diktatörlük hevesinde değilim.", "",
        [("Sözün yanına tarih koy: seçim en geç bir yıl içinde.", rejim(0.06) + kurum(4) + bati(4) + subay(4) + pp(-40), 5),
         ("Söz yeter. Tarih vermek için erken.", rejim(-0.03) + pp(15), 8)], "Durmuş, Kırpık, Ondörtlerin Tasfiyesinde Madanoğlu'nun Rolü")
beyanat(2618, "Komitenin İki Yakası", "kulis", "1960.8.1", "1960.11.10", MBK,
        "1960 yazı, Millî Birlik Komitesi. Toplantılar kapalı, tartışma tek: ne zaman gidilecek? Cemal Madanoğlu'nun önerisi kısa:",
        "Çağıralım İsmet Paşa'yı iktidarı devredelim, biz kenara çekilelim.",
        "Karşı yakadan iki ses. Alparslan Türkeş: “…memleketi oy kaygusuna düşen politikacılara bırakamayız.” Muzaffer Özdağ: “Şunu bilin ki biz, İsmet Paşa'nın askerleri değiliz.”",
        [("Madanoğlu'nun yakasına ağırlık koy.", rejim(0.05) + kurum(3) + subay(5) + pp(-30), 6),
         ("Türkeş'in yakasına ağırlık koy.", rejim(-0.06) + kurum(-4) + pop("fascism", 0.02) + pp(20), 3),
         ("Tartışma sürsün. Şimdilik taraf tutma.", subay(3), 6)], "Durmuş, Kırpık; Sanlı, CTAD 27; Tatlısu, MBK içindeki ayrılık")
beyanat(2617, "Ordunun Başına Dönmek", "radyo", "1960.6.8", "1960.9.1", M27,
        "8 Haziran 1960. Cemal Gürsel bir konuşmasında Komite'deki subaylara da işittirerek şunu söyledi:",
        "Ordunun başına dönmeyi en büyük ülkü bilmeliyiz.",
        "Aynı gün Akis'te Metin Toker yazdı: “Askeri ihtilaller çok zaman böyle iyi niyetlerle başlar…”",
        [("Söz kışlalara da okunsun.", kurum(4) + rejim(0.04) + subay(4) + pp(-20), 6),
         ("Söz söylendi. Dönüşün günü belli değil.", rejim(-0.03) + pp(15), 7)], SANLI)
beyanat(2616, "Üçüncü Selim'den Beri", "gazete", "1960.7.17", "1960.11.10", MBK,
        "1960 yazı, Cumhuriyet. Kurmay Albay Alparslan Türkeş bir mülakat verdi. 27 Mayıs'ı uzun bir çizginin ucuna koydu:",
        "Bizim hürriyet mücadelemiz yeni değildir. III. Selimle beraber başlamıştır…", "",
        [("Albaylar mülakat vermesin. Komite tek sesle konuşur.", subay(4) + kurum(2) + pp(-10), 7),
         ("Konuşsun. Millet kimin ne düşündüğünü bilsin.", rejim(0.02) + subay(-2) + pop("fascism", 0.01), 5)], SANLI + ". Gazete tarihi kaynakta 17 Haziran ya da 17 Temmuz")
beyanat(2620, "Babıâli'ye Kanun", "kulis", "1961.1.1", "1961.3.1", MBK,
        "Ocak 1961. Gazetecinin iş güvencesini düzenleyen kanun hazırlanıyor. Babıâli'de gazeteciler arasında Komite üyesi Ahmet Yıldız'ın bir sözü dolaşıyor:",
        "Öyle bir kanun getireceğiz ki, Babıali'deki patron hakimiyeti hemen son nefesini verecek.",
        "Gazete sahipleri kanuna karşı birleşiyor.",
        [("Kanun çıksın. Patron ne yaparsa yapsın. (Tarihî)", kurum(4) + gecim(-1) + pp(-20), 8),
         ("Kanunu patronlarla konuşarak yumuşat.", kurum(-3) + pp(15), 4)], "Kaya, Avşar, 27 Mayıs ve basın")
beyanat(2621, "İsim Değişikliği", "gazete", "1961.5.13", "1961.7.5", OYLAMA,
        "13 Mayıs 1961. Partiler yeniden kuruluyor; kapatılan Demokrat Parti'nin seçmeni yeni bir adres arıyor. Cemal Gürsel bir açıklama yaptı:",
        "İntikam almak isteyen gafiller bir partiyi isim değişikliği ile DP olarak kurmaya çalışıyorlar.", "",
        [("Uyarı yeter. Partilere dokunulmasın.", rejim(0.04) + kurum(3) + subay(5) + pp(-20), 7),
         ("Uyarının arkası gelsin: yeni partiler izlensin.", rejim(-0.06) + kurum(-4) + subay(-3) + pp(20), 5)], TUGLU)
beyanat(2622, "Ne Evet Ne Hayır", "beyanname", "1961.6.27", "1961.7.8", OYLAMA,
        "27 Haziran 1961. Anayasa oylamasına günler var. Adalet Partisi Genel Başkanı Ragıp Gümüşpala'nın bildirisi ne evet diyor ne hayır. Atatürk'ten bir cümleyle bitiyor:",
        "Hiçbir kuvvet Türk milletinin kendi kaderini kendisinin tayin etmesine mâni olamayacaktır.", "",
        [("Açık bir evet istensin.", rejim(-0.04) + kurum(-3) + pp(20), 7),
         ("Susmak da bir haktır. Baskı yapılmasın.", rejim(0.05) + kurum(4) + subay(3) + pp(-30), 5)], EMEKDER, gun=27)
beyanat(2623, "Hayır Diyene Hürmet", "radyo", "1961.7.17", "1961.9.15", M27 + _b("t45_secim_61"),
        "Temmuz 1961, radyo. Anayasa kabul edildi ama hayır oyları beklenenden çok. Cemal Gürsel sonucu yorumladı:",
        "Vatandaş kendi görüş, düşünüş ve araştırmasıyla hayır demek kararına varmışsa vazifemiz ona hürmet etmektir.",
        "Konuşmanın devamında, vatandaş kandırıldıysa tahrikçileri lanetledi.",
        [("Birinci cümle esas alınsın.", rejim(0.05) + kurum(4) + pp(-20), 7),
         ("İkinci cümle esas alınsın: tahrikçiler aransın.", rejim(-0.06) + kurum(-4) + pp(20), 4)], EMEKDER)
beyanat(2624, "Tatmin Olmayan Ordu", "kulis", "1961.10.16", "1962.1.1", M27 + _b("t45_secim_61"),
        "Ekim 1961. Seçim yapıldı, sandıktan tek başına iktidar çıkmadı. Orhan Erkanlı'nın anlattığına göre Genelkurmay Başkanı Cevdet Sunay'dan yurt dışındaki on dörtlere bir mesaj gitti:",
        "Seçim sonuçları ordunun büyük bir kısmını tatmin etmemiştir.",
        "Mesaj özeldi. Meclis'in açılmasına günler var.",
        [("Meclis açılacak. Ordunun tatmini sandıktan sonra gelir.", rejim(0.08) + kurum(6) + subay(10) + pp(-50), 6),
         ("Partilere bir protokol imzalat, sonra Meclis açılsın.", rejim(-0.04) + kurum(-3) + subay(-8) + pp(20), 6)], "Eryaman, Akis ve 14'ler")
manset("1960.6.5", "1960.9.1", M27, "Haziran 1960, Çankaya. Cemal Gürsel gazete sahiplerine: “Biz basının nurundan daimi olarak istifade edeceğiz.”")
manset("1961.5.29", "1961.7.8", OYLAMA, "29 Mayıs 1961, Tercüman'ın manşeti, Cemal Gürsel'in sözüyle: “Milletin Çilesi Artık Yeter”")
manset("1961.6.30", "1961.7.9", OYLAMA, "30 Haziran 1961, Hürriyet. Adalet Partili Tahsin Demiray yeni anayasa için: “Sosyal haklar bölümüne gelince burada bir an duraklıyoruz.”")
manset("1961.7.1", "1961.7.9", OYLAMA, "1 Temmuz 1961, Hürriyet'in başlığı: “Anayasa: CHP Yürekten, AP ise üstünkörü ‘Evet' diyor”")
manset("1961.7.3", "1961.7.9", OYLAMA, "3 Temmuz 1961, Milliyet. İnönü: “Hazırlanan bu Anayasa ızdırapların tecrübelerin mahsulüdür.”")
manset("1961.6.20", "1961.7.9", OYLAMA, "Temmuz 1961, Konya. Komite üyesi Kadri Kaplan: “Biz bu Anayasanın yepyeni bir ışık getireceğine ve mükemmelliğine Allaha inanır gibi inanıyoruz.”")
manset("1961.6.20", "1961.7.9", OYLAMA, "5 Temmuz 1961, Son Havadis. Turhan Feyzioğlu: “Anayasa vatanseverlerle işbirliğinin mahsulüdür. Anayasa hiçbir partinin eseri değildir.”")
manset("1961.7.10", "1961.9.1", M27 + _b("t45_secim_61"), "10 Temmuz 1961, Demokrat İzmir'in manşeti: “Millet dimdik durmasını bildi”. İzmir'de hayır oyları evetten çok çıktı.")
manset("1961.7.13", "1961.10.1", M27 + _b("t45_secim_61"), "13 Temmuz 1961, Ulus. Komite üyesi Kadri Kaplan: “Yüzde 60'ın üstünde evet ve gerisi de hayırdır. Bu muvazene ile demokrasiyi kuracağız.”")


# ================================================================ Parti 05 (arastirma/beyanat/24-beyanat-05): sol, Türkçü, muhafazakâr sesler, Kıbrıs, taşra
# Atlananlar: B5-01, 02, 03, 07, 09 gizli Sovyet ve Amerikan yazışması (Sovyet talepleri kendi akışında); B5-12, 14, 33 birebir değil; B5-19, 30, 38 küçük.
GOK = "Gök, Büyük Doğu'da inkılap, JHF 9/1 (2023)"
DUZENLI = "Düzenli, Mehmet Ali Aybar'ın Erken Dönem Yazıları"
KIRMIT = "Ö. F. Kırmıt, Necip Fazıl'ın Menderes ile İlişkileri, Mukaddime (2021)"
SAVRUN = "Savrun, Kıbrıs'ın BM'ye götürülmesi, Ufuk Üni. SBED 7/1"
KESER55 = "U. Keser, 6/7 Eylül 1955 Olayları, ÇTTAD XII/25 (2012)"
KESERKB = "U. Keser, Kıbrıs Türk basını, ÇTTAD XII/24 (2012)"
ENST = "has_idea = t45_koy_enstituleri\n"
KIBRIS = _b("t45_kibris_gerginligi") + _nb("t45_kibris_formul") + _nb("t45_kibris_erken")

# ---- tek parti yıllarında dergiler ve Meclis'e gelen taşra
beyanat(2652, "Zincir", "gazete", "1947.4.19", "1947.7.10", DPM + _NKOM,
        "19 Nisan 1947, Zincirli Hürriyet. Amerikan yardımı Ankara'da bayram havasıyla karşılanıyor. Mehmet Ali Aybar haftalardır tersini yazıyor. Bu haftaki cümlesi:",
        "Amerikan yardımını bir kere şimdiden istiklalimizden mahrum edeceği ve Amerikan himayesi altına koyacağı için istemiyorum.",
        "Gazete küçük, sesi büyük. Başlığının üstünde zincir resmi var.",
        [("Gazete kapatılsın.", rejim(-0.06) + kurum(-4) + bati(2) + pp(20), 7),
         ("Cevabı kalemle ver: yardım antlaşmasının metni yayımlansın.", kurum(4) + rejim(0.03) + pp(-40), 4),
         ("Okuyan az. Dokunma.", rejim(0.03) + pp(-5), 5)], DUZENLI)
beyanat(2650, "Kulak", "gazete", "1946.11.15", "1947.3.1", DPM,
        "1946 sonu. Büyük Doğu'nun 58. sayısı bayilerde. Kapakta kocaman bir kulak resmi var, altında tek satır:",
        "Başımızda Kulak İstiyoruz",
        "İşitmesi ağır olan İnönü'ye laf sayıldı.",
        [("Dergi kapatılsın. (Tarihî)", rejim(-0.05) + kurum(-3) + pp(15) + pop("democratic", -0.01), 8),
         ("Kapağa gülünür, dergi kapatılmaz.", rejim(0.04) + kurum(3) + pp(-20), 4)], "Şahin, Büyük Doğu")
beyanat(2653, "İnanmıyoruz", "gazete", "1947.4.25", "1947.8.1", DPM,
        "25 Nisan 1947, Büyük Doğu. Necip Fazıl Kısakürek'in başyazısının adı “İnanmıyoruz”. Muhatabını adıyla anmıyor, herkes anlıyor:",
        "Sana inanan tek kişi kalmadığını bile anladığına inanmıyoruz.", "",
        [("Sayı toplatılsın, yazarı mahkemeye.", rejim(-0.05) + kurum(-3) + pp(15), 7),
         ("Hakaret davası yeter. Dergi çıksın.", rejim(0.02) + pp(-10), 6)], GOK)
beyanat(2651, "Enstitü Kürsüde", "kursu", "1946.8.14", "1946.11.15", DPM + ENST,
        "14 Ağustos 1946, Meclis. Yeni hükümetin programı görüşülüyor. Demokrat Parti'nin Denizli milletvekili Reşat Aydınlı, Köy Enstitülerine geldi:",
        "Köy Enstitülerinde esaslı meslek bilgisi verildiğini iddia edemeyiz.", "",
        [("Enstitüleri kürsüden savun.", itibar(2) + pp(-25), 5),
         ("Program gözden geçirilecek de.", itibar(-3) + pp(15) + pop("democratic", -0.01), 7)], "Atmaca vd., Zabıt Ceridelerinde Köy Enstitüleri (2025)")
beyanat(2654, "Ne Onların İstediği Gibi", "kursu", "1947.8.5", "1947.11.15", DPM + ENST + KL("egitim", 2),
        "Ağustos 1947, Meclis. Milletvekili Emin Soysal enstitüleri sordu. Maarif adına Reşat Şemsettin Sirer cevap verdi:",
        "Köy Enstitülerimiz ne Markopaşa'yı çıkaranların ne de benzerlerinin istedikleri gibi müesseseler olmayacaklardır.",
        "Soysal bakana teşekkür etti.",
        [("Bakanın çizgisi hükümetin çizgisidir.", itibar(-4) + pp(20) + pop("democratic", -0.01), 8),
         ("Enstitü ile Markopaşa aynı cümlede anılmasın.", itibar(3) + pp(-30), 3)], "F. Çakmak, Köy Enstitülerine Yönelik Muhalefet, ÇTTAD VI/15 (2007)")
beyanat(2655, "On Bin Lira", "kursu", "1947.9.3", "1947.12.15", DPM,
        "3 Eylül 1947, Meclis. Köy okulları konuşuluyor. Elâzığ milletvekili Fahri Karakaya, salondan yükselen “kâfi” sesleri arasında bir rakam verdi:",
        "Köylüden bir okul inşası için on bin lira alındı.", "",
        [("Okulun parası bütçeden çıksın.", borc(3) + gecim(-3) + pp(-20), 5),
         ("Okulu köylü yapar. Usul değişmez.", gecim(2) + pp(10), 7)], ZABIT + "3 Eylül 1947")
beyanat(2656, "Pirinç Tarlası", "kursu", "1947.9.3", "1948.1.1", DPM,
        "3 Eylül 1947, Meclis. CHP'nin Çanakkale milletvekili Ali Rıza Kırsever, Meriç kıyısındaki pirinç tarlalarında çalışan işçileri anlattı:",
        "Hastalanıp da köylerine dönmek istiyenlere terki vazife ettikleri için işlemiş günlerin ücreti verilmiyor.",
        "Çalışma Bakanı Sadi Irmak, İş Kanunu'nun tarım işçisini kapsamadığını söyledi.",
        [("Kanun tarım işçisini de kapsasın. Tasarı hazırlansın.", gecim(-3) + kurum(3) + pp(-40), 4),
         ("Kanun böyle. Valilik işverenle konuşsun.", pp(5), 8)], ZABIT + "3 Eylül 1947")
beyanat(2657, "Laik Meclis", "kursu", "1949.2.1", "1949.12.1", _TEK + CUNTASIZ + KL("bas", 4),
        "1949, Meclis. Din dersleri konuşulurken tartışma dinin kendisine kaydı. Şemsettin Günaltay kürsüden sınırı çizdi:",
        "Laik bir devletin laik Meclisinde hiçbir dinin esası hakkında hiçbir ferdin konuşma hakkı yoktur. Biz burada din kurucu bir heyet değiliz.", "",
        [("Sınır budur. Başkanlık da böyle yönetsin.", kurum(3) + pop("democratic", 0.01) + pp(10), 8),
         ("Milletvekili dilediğini söyler. Sınırı başkanlık çizmez.", rejim(0.03) + pp(-15), 4)], SALIM)
beyanat(2658, "Açık Mücadele", "gazete", "1950.3.29", "1950.5.12", SECIM50,
        "29 Mart 1950, Gerçek. Türkiye Sosyalist Partisi yeniden açıldı. Lideri Esat Adil Müstecaplıoğlu, gizli çalışan solculara karşı yazdı:",
        "Açık mücadele namuslu ve dürüst insanların sanatıdır.", "",
        [("Açık çalışan parti açık kalsın.", rejim(0.04) + kurum(3) + bati(-1) + pp(-20), 5),
         ("Açık da olsa izlensin.", rejim(-0.03) + pp(10), 7)], "Efe, TSP ve Gerçek gazetesi")
manset("1945.11.29", "1946.4.1", CHP, "29 Kasım 1945, Büyük Doğu. Burhan Belge: “İnkılapları yaşatan fikirdir.”")
manset("1945.12.24", "1946.5.1", CHP, "24 Aralık 1945, Meclis. Antalya milletvekili Hikmet Turhan Dağlıoğlu: “Binalarımız eksiktir, haraptır ve ilkokul hocalarımız muztariptir.”")
manset("1946.7.12", "1946.10.1", DPM, "12 Temmuz 1946, Büyük Doğu, “Beklediğimiz İnkılap”: “Hiçbir ahmak taklit, ezbere tatbik, deri üstü ıslah ve yamalı bohça inkılabına inanmıyoruz.”")
manset("1946.9.24", "1947.1.1", CHP + _NKOM + _nb("t45_talep_kapandi") + "country_exists = SOV\n", "24 Eylül 1946. Moskova'nın ikinci Boğazlar notasından, İngilizce metinden çeviriyle: “…Türk hükümeti kendi açıklamalarıyla tam bir çelişki içindedir…”")
manset("1947.4.5", "1947.7.1", DPM + _NKOM, "5 Nisan 1947, Zincirli Hürriyet. Mehmet Ali Aybar: “Amerikan yardımı bedelini er geç kanımız ile ödeyeceğimiz bir esaret zinciridir…”")
manset("1947.4.12", "1947.7.1", DPM + _NKOM, "12 Nisan 1947, Zincirli Hürriyet. Mehmet Ali Aybar: “Zincirde olduktan sonra ister Ağanın zincirinde ol ister karaborsacının ister Halk Partisinin ister Amerikalıların. Fark etmez. Zincir hep zincirdir.”")
manset("1947.10.17", "1948.2.1", DPM, "17 Ekim 1947, Büyük Doğu'nun gençlik anketinden bir cevap: “İdealizm! Din istiyorum! Gerçek inkılabı bekliyorum!”")
manset("1947.11.20", "1948.5.1", KURULTAY, "Kasım 1947, CHP Kurultayı. Ankara delegesi Muhterem Evinay: “Halkın elindeki kalem affınıza mağruren söylüyorum, biraz nankördür. İyilikleri yazarken tek uçla yazar…”")
manset("1947.11.20", "1948.5.1", KURULTAY, "20 Kasım 1947, CHP Kurultayı. Kocaeli delegesi Enver Balkan: “CHP diye bir zümre vardı. Fakat hiç bir şeye karışmazdı. Atatürk ne dilerse, İsmet İnönü ne isterse o olurdu.”")
manset("1948.12.13", "1949.4.1", KURULTAY, "13 Aralık 1948, Meclis. Yozgat milletvekili İhsan Olgun din dersleri için: “Bu hizmetin ifası biraz geç kalmıştır.”")
manset("1949.2.1", "1949.12.1", KURULTAY + KL("egitim", 3), "1949, Meclis. Van milletvekili İbrahim Arvas, imam hatip kursları görüşülürken Tahsin Banguoğlu için: “Bu adam bu işi benimsemiyor. Bu zat bu işi yapmak istemiyor.”")
manset("1949.4.6", "1949.8.1", DPM + ENST, "6 Nisan 1949, Her Gün'ün manşeti: “Köy Enstitülerinde Gizli Kızıl Faaliyet”")
manset("1950.2.17", "1950.5.12", SECIM50, "17 Şubat 1950, Kayseri. Necip Fazıl Kısakürek, Büyük Doğu Cemiyeti şubesinin açılışında: “Laf inkılabı değil hakikat inkılabı.”")
manset("1950.4.26", "1950.8.1", NU_ + CUNTASIZ + _NKOM, "26 Nisan 1950, Nuhun Gemisi: “30 sene evvel yüzbinlerce Türk'ün kanı pahasına memleketten kovulan yabancı sermaye emperyalizmin ta kendisidir.”")

# ---- 1950-52: Büyük Doğu, Orkun, Konya
beyanat(2661, "Kızıl Ruhlu Kara Kuvvet", "gazete", "1951.3.12", "1951.5.15", DPH,
        "12 Mart 1951, Vatan. Ahmet Emin Yalman'ın başyazısının adı “Kızıl Ruhlu Kara Kuvvet”. Büst saldırılarını Konya'ya ve Moskova'ya bağlıyor:",
        "Moskova tarafından tertip edilen irtica hareketinin son günlerde Konya'da, Demokrat Parti kongresinde bir feveran sahası bulması insana pek çok elem vermektedir.",
        "Konya gazeteleri ayağa kalktı. Şehirde protesto mitingi hazırlanıyor.",
        [("Konya'ya müfettiş gönder, raporu yayımla.", kurum(4) + pp(-25), 6),
         ("Konya'da hadise yoktur. Yalman özür dilesin.", kurum(-3) + pp(20) + pop("neutrality", -0.01), 6)], "İ. Türkmen, B. Tekinsoy, TDA 250 (2021)")
beyanat(2659, "Müshil ve Gıda", "gazete", "1950.8.18", "1950.11.15", DPH,
        "18 Ağustos 1950, Büyük Doğu. Yeni iktidar üç aylık. Necip Fazıl Kısakürek ona bir görev biçti, bir de sınır:",
        "DP bir müshil rolü oynamıştır. Gıda rolünü oynayamaz.", "",
        [("Muhafazakâr basınla köprü kur. Gıdayı da veririz.", pop("neutrality", -0.02) + itibar(-2) + pp(20), 6),
         ("Dergi dergidir. Hükümet ona göre ayar tutmaz.", pp(-5) + kurum(2), 6)], KIRMIT)
beyanat(2660, "Türkçülere Teklif", "gazete", "1950.10.5", "1951.2.1", DPH,
        "Ekim 1950, Orkun. Nihal Atsız yeniden dergi çıkarıyor. “Türkçülere Teklif” yazısında işin nereden başlayacağını söyledi:",
        "İlk düşüneceğimiz şey Türkiye'de Türk kültürünü hâkim kılmak, yabancı tesirlerden silkip atmaktır.", "",
        [("Dergi çıksın. Kimse dokunmasın.", rejim(0.02) + pop("fascism", 0.01), 7),
         ("Dergi ve çevresi izlensin.", rejim(-0.03) + pop("fascism", -0.01) + pp(10), 5)], "H. Cin, Orkun dergisi")
manset("1950.8.25", "1950.12.1", DPH + _b("t45_ezan_serbest"), "25 Ağustos 1950, Büyük Doğu. Necip Fazıl radyodaki Kur'an yayını için: “Evvelki iktidar Kur'an'a hürmetinden değil, nefretinden onu dinletmiyordu. Şimdikiyse nefreti olmadığını ilan ihtiyacıyla dinletiyor.”")
manset("1950.12.5", "1951.4.1", DPH, "Aralık 1950, Orkun. 10 Kasım sayısında niçin Atatürk yazısı olmadığını soran okura cevap: “Biz hiçbir kimsenin putlaştırılmasını doğru bulmuyoruz.”")
manset("1951.2.16", "1951.5.1", DPH + _b("t45_byn_2568"), "16 Şubat 1951, Büyük Doğu. Necip Fazıl, İzmir konuşması üzerine: “…Başbakanın kölesi olduğumuzu ilan etmekle şeref duyarız…”")
manset("1951.3.30", "1951.7.1", DPH, "30 Mart 1951, Büyük Doğu. Necip Fazıl: “Uyanın Müslüman Türkler yetti artık uykumuz.” Sayı toplatıldı.")
manset("1952.1.18", "1952.5.1", DPH, "18 Ocak 1952, Orkun, “Veda” başyazısı. Nihal Atsız: “Uzun konuşma, tartışma ve danışmalardan sonra yapılacak başka bir şey olmadığı için bu neticeye varılmıştır.”")

# ---- Kıbrıs 1951-60
beyanat(2662, "“Tamamı ile Kapanmıştır”", "gazete", "1954.12.18", "1955.3.1", MEND + _nb("t45_kibris_erken") + _nb("t45_kibris_formul"),
        "Aralık 1954. Yunanistan Kıbrıs'ı Birleşmiş Milletler'e götürdü; Genel Kurul konuyu şimdilik görüşmeme kararı aldı. Adnan Menderes kararı şöyle okudu:",
        "Bu mesele tamamı ile kapanmıştır.",
        "Adadan gelen haberler aynı şeyi söylemiyor.",
        [("Kapandı. Hariciye başka işlere baksın.", bati(2) + sd(-0.01) + pp(10), 6),
         ("Kapanmış sayma. Hariciye'de bir Kıbrıs masası kurulsun.", pp(-30) + sd(0.01) + kurum(2), 6),
         ("Londra ile sessizce konuş: statü değişirse biz de varız.", bati(-2) + pp(-20) + sd(0.01), 4)], SAVRUN)
beyanat(2663, "Florya'da Bir Heyet", "kulis", "1954.9.5", "1954.12.15", MEND + _nb("t45_kibris_erken") + _nb("t45_kibris_formul"),
        "Eylül 1954, Florya. Kıbrıs'tan bir Türk heyeti geldi; başlarında Faiz Kaymak var. Adanın Yunanistan'a bağlanmasından korkuyorlar. Adnan Menderes onları şöyle uğurladı:",
        "Korkmayınız İlhak olmaz. Ben Amerika'ya başvurdum.", "",
        [("Söz verildi. Washington'la temas sıklaşsın.", bati(2) + pp(-20), 7),
         ("Heyete bir de okul ve gazete yardımı çıkar.", borc(1) + itibar(2) + pp(-20), 5)], SAVRUN)
beyanat(2664, "Birinci Derecede Alakalı", "dis", "1955.8.28", "1955.10.5", DPH + KIBRIS + "country_exists = ENG\n",
        "1 Eylül 1955, Londra. İngiltere, Yunanistan ve Türkiye Kıbrıs için aynı masada. Fatin Rüştü Zorlu Ankara'nın yerini tarif etti:",
        "…Kıbrıs adası statüsünün şu veya bu şekilde değiştirilmesi mevzubahis olursa Türkiye kendisini bu meselede birinci derecede alakalı sayacaktır.",
        "Konferans dağılmak üzere.",
        [("Tarif yeter. Masadan kalkan biz olmayalım.", bati(2) + pp(-10), 7),
         ("Tarifi sertleştir: ada eski sahibine döner.", sd(0.02) + bati(-3) + azinlik(3) + pp(15), 5)], KESER55)
beyanat(2665, "Komutanın Toplantısı", "basin", "1955.9.10", "1955.12.1", DPH + EYLUL + "has_idea = t45_sansur\n",
        "10 Eylül 1955, İstanbul. Sıkıyönetim ilan edildi. Komutan General Aknoz gazetecileri topladı:",
        "Hükümeti tenkit etmek yasaktır. Böyle bir şey yaparsanız gazetenizi kapatırım.",
        "Yasağın sınırı belli değil. Darlık, kıtlık haberi de tenkit sayılabilir.",
        [("Komutan haklı. Yasağı o çizer.", kurum(-6) + rejim(-0.08) + pp(30) + subay(3), 7),
         ("Yasak yalnız kışkırtmaya. Darlık haberi serbest.", kurum(3) + rejim(0.03) + pp(-30), 5),
         ("Sıkıyönetim kısa tutulsun, tarihi şimdiden ilan et.", kurum(5) + rejim(0.06) + bati(3) + pp(-50), 3)], KESER55)
beyanat(2666, "Kimin Darbesi", "kursu", "1955.9.12", "1955.11.20", MEND + EYLUL,
        "12 Eylül 1955, Meclis. 6 ve 7 Eylül'ün hesabı kürsüde. Adnan Menderes suçluyu gösterdi:",
        "Katiyetle ifade ediyorum ki şekilleriyle hazırlanmış olan büyük bir komünist darbesinin karşısında bulunuyoruz.",
        "Aynı oturumda İsmet İnönü: “Hakikatlerin ne kadar acı, hatta ne kadar utandırıcı olsa bile olduğu gibi gösterilmesi büyük milletimize karşı temize çıkmanın tek çaresidir.”",
        [("Solcu yazarlar toplansın. (Tarihî)", kurum(-6) + rejim(-0.06) + azinlik(3) + pp(25), 7),
         ("Listeyi tutanlar, kamyonu getirenler bulunsun.", kurum(6) + azinlik(-5) + bati(3) + subay(4) + pp(-60), 4)], KESER55)
beyanat(2669, "Tehlike Çanları", "dis", "1959.8.14", "1959.12.1", DPH + KIBRIS,
        "14 Ağustos 1959, Lefkoşa, Nacak gazetesi. Antlaşmalar imzalandı, cumhuriyet henüz kurulmadı. Kıbrıs Türk Kurumları Federasyonu Başkanı Rauf Denktaş yazdı:",
        "Kıbrıs'ta tehlike çanları çalıyor. Bunun farkındayız.",
        "Aynı gazete bir kampanya yürütüyor: “Her Türk, bütün ihtiyacını Türk'ten temin edecek, yabancıya para vermeyecek.”",
        [("Ankara sesini duydu: adaya gidecek birlik hazırlansın.", sd(0.02) + bati(-2) + pp(-20), 6),
         ("Antlaşma imzalandı. Lefkoşa'ya sükûnet tavsiye et.", bati(2) + sd(-0.01) + pp(10), 6)], KESERKB)
beyanat(2670, "Harfiyen Tatbik", "dis", "1960.6.5", "1960.8.15", M27 + KIBRIS,
        "Haziran 1960, Ankara. Yönetim değişti; Kıbrıs Türk heyeti yeni muhatabını görmeye geldi. Cemal Gürsel onlara şunu söyledi:",
        "Zürih ve Londra anlaşmalarının harfiyen tatbikinde sonuna kadar ısrar edeceğiz.", "",
        [("Söz tutulur. Dış siyaset değişmedi.", bati(3) + pp(-10), 8),
         ("Söz yeter. Adaya şimdilik ne para ne asker.", pp(10) + sd(-0.01), 4)], KESERKB)
manset("1951.11.10", "1952.3.1", NU_ + _NKOM + "country_exists = ENG\ncountry_exists = GRE\n", "Kasım 1951. İngiltere Dışişleri Bakanı Eden, üs karşılığında ada isteyen Yunan meslektaşına: “İngiliz İmparatorluğu satılık değildir ve Kıbrıs sorunu diye bir sorun da yoktur.”")
manset("1954.3.16", "1954.6.1", NU_ + "country_exists = ENG\ncountry_exists = GRE\n", "16 Mart 1954, Milliyet'in manşeti: “İngiltere, Kıbrıs hakkında Yunan teklifini reddetti”")
manset("1954.3.20", "1954.7.1", NU_ + "country_exists = ENG\ncountry_exists = GRE\n", "20 Mart 1954. Rodos'ta İngiliz konsolosluğu taşlandı. Yunanistan Başbakanı Papagos: “Kıbrıs meselesi bulanık bir hava içinde İngiliz-Yunan dostluğuna zarar veren hareketlerle halledilemez.”")
manset("1954.8.20", "1954.12.15", MEND + _nb("t45_kibris_erken"), "1954. Yunanistan Kıbrıs'ı Birleşmiş Milletler'e götürürken Menderes: “Kıbrıs asla Yunanistan'ın olmayacaktır.”")
manset("1954.8.20", "1954.12.15", NU_ + "country_exists = GRE\n", "1954, Kıbrıs. Başpiskopos Makarios vaazında: “Tarih ispat etmiştir ki, Kıbrıs ezelden beri Yunandır.”")
manset("1955.4.5", "1955.8.1", NU_ + _nb("t45_kibris_formul"), "1955, Kıbrıs. Bombalarla ortaya çıkan EOKA'nın bildirisinden: “Karşımızda iki düşman vardır: Birincisi İngilizler, ikincisi Türklerdir.”")
manset("1955.8.24", "1955.9.5", DPH + KIBRIS, "24 Ağustos 1955. İnönü'nün demeci: “Kıbrıs'taki kardeşlerimizin can ve mallarını tehlikeden kurtarmak için hükümeti gayretlerinde destekleyeceğiz.”")
manset("1955.8.27", "1955.9.6", DPH + _b("t45_byn_2522"), "27 Ağustos 1955, Atina. Acropolis'in manşeti, Menderes'in konuşması için: “Bu konuşma Başbakanın değil, İngiliz ajanının konuşmasıdır.”")
manset("1960.8.23", "1960.12.1", NU_ + KIBRIS, "23 Ağustos 1960, Lefkoşa. Birlikte yaşamayı savunan Türkçe Cumhuriyet gazetesi: “Bu memlekette artık iki cemaat bir arada yaşayamaz gibi müfrit fikirlere yer yoktur.”")
manset("1960.9.9", "1961.1.1", NU_ + KIBRIS, "9 Eylül 1960, Lefkoşa, Nacak: “Rum basınına şunu hatırlatmak isteriz ki 82 yıldan sonra tekrar Kıbrıs'a gelen Mehmetçiğin tuttuğu Türk bayrağı ebediyen bu semalarda dalgalanacaktır.”")

# ---- Vatan Partisi ve 1959
beyanat(2667, "Makina Yapan Fabrika", "meydan", "1957.10.15", "1957.12.20", DPH,
        "15 Ekim 1957, İstanbul, Eyüp. Seçim meydanlarının en küçüğü. Vatan Partisi'nin kurucusu Doktor Hikmet Kıvılcımlı, iktidarın övündüğü şeker fabrikalarına baktı:",
        "Bu memlekete şeker fabrikasından evvel, makina yapan fabrika lazım, vatandaşlarım.",
        "Dinleyen az, polis notu uzun.",
        [("Seçimden sonra partililer toplansın. (Tarihî)", rejim(-0.06) + kurum(-4) + bati(1) + pp(15), 7),
         ("Adama dokunma. Söylediği şeyi Plan'a sor.", kurum(3) + rejim(0.03) + pp(-25), 4),
         ("Miting mitingdir. Dosya açılmasın.", rejim(0.03) + pp(-5), 5)], "bianet, Kıvılcımlı'nın 1957 Eyüp konuşması")
manset("1957.10.15", "1957.12.20", DPH, "15 Ekim 1957, Eyüp. Hikmet Kıvılcımlı, memurlukla mebusluğu birleştirenler için: “Bunlar yukarıdan, amirden emir almaya alışmış insanlar.”")
manset("1959.3.1", "1959.10.1", MEND, "1959. Necip Fazıl Kısakürek, Menderes'e sesleniyor: “Tıkın içeriye tüm hak ve hakikat düşmanlarını!”")
manset("1959.6.16", "1959.10.1", DPH, "16 Haziran 1959. Hikmet Kıvılcımlı mahkemede: “Vicdanım ‘Bu millete doğruyu söylemeye mecbursun!' diyor.” Dava beraatle bitti.")


# ================================================================ Parti 06 (arastirma/beyanat/24-beyanat-06), 1951-60
# Atlananlar: B6-15, 23, 32, 60 kapalı ya da günlük; B6-04, 28, 45, 46, 50, 56, 57, 62, 65, 85 küçük; B6-81 sahnesi modda (t45.426), söz manşete indi.
GULEN52 = "A. Gülen, Demokrat Parti Döneminde Siyasal Şiddet"
DURSUN = "S. Dursun, Menderes ile Bölükbaşı'nın Karşılaştırması"
GENCKAYA = "Ö. F. Gençkaya, U. Ülger, Toplantı ve Gösteri Yürüyüşleri Kanunu"
CETIN = "S. Göktürk Çetinkaya, Basına İspat Hakkı"
AYDIN = "M. K. Aydın, Bağdat Paktı ve Türkiye'nin Yaklaşımları"
KUBILAY = "Ç. Kubilay, Cevap ve Düzeltme Hakkı: Ulus Örneği"
KILINC = "Ö. Kılınççeker, Kasım Gülek'in Sohbet Seyahati"
SAGAN = "A. Şağan, Demokrat Parti İktidarı ve Grev Hakkı"
BUTCE59 = "Ö. Yıldırım Kırış, 1959 Yılı Bütçe Tartışmaları"
KARAYAMAN = "M. Karayaman, İnönü'nün Uşak'ta Taşlanması"
PAKT = DPH + _NKOM + "country_exists = IRQ\n"

# ---- 1951-53
beyanat(2700, "İzmir Konuşması", "meydan", "1952.10.5", "1952.12.20", MEND,
        "5 Ekim 1952, İzmir. İsmet İnönü Ege gezisinde. Yol boyunca iki partinin taraftarı birbirine girdi. Meydanda şunu söyledi:",
        "Zulüm ile partizan ihtiraslarını tatmin etmek yanlış yoldur, Türklerin nihayete kadar zulme boyun eğeceklerini zannetmek yanlış hesaptır, nifak bir defa patlarsa çok uzun sürer ve derin yaralar açar",
        "İki gün sonra Zafer'de Adnan Menderes'in cevabı: “İnönü ağır bir mesuliyet altına girdiğini bilmelidir”.",
        [("Cevap yerindedir: bu bir ihtilal beyannamesi.", rejim(-0.06) + pp(25) + subay(4), 8),
         ("Cevap verildi. Valilere yaz: gezi korunacak.", rejim(0.05) + kurum(4) + pp(-40), 4)], GULEN52)
beyanat(2701, "Koparılanlar", "radyo", "1951.1.1", "1951.4.1", DPH + "country_exists = BUL\n",
        "1 Ocak 1951, radyo. Bulgaristan'dan göç sürüyor; sınır kapısında her gün yeni kafileler. Meclis Başkanı Refik Koraltan yılbaşı konuşmasında onlara geldi:",
        "Bulgaristan da yaşayan yüz binlerce Türk kardeşimiz, bilinen bir sistem ve rejimin kurbanı olarak asırlar boyunca yaşadıkları yurtlarından ve yuvalarından koparılarak…", "",
        [("Radyo yardım seferberliğini her akşam duyursun.", gecim(2) + ist(0.01) + itibar(1) + pp(-15), 8),
         ("Yardım yetmez. İskân için ayrı ödenek çıkar.", borc(3) + gecim(-2) + pp(-30), 5)], "N. Hayta, Ö. Yıldırım Kırış, Refik Koraltan")
beyanat(2702, "Ayrılık Yoktur", "gazete", "1951.10.25", "1952.2.1", DPH + _NKOM,
        "25 Ekim 1951. İç siyasette her gün kavga var. İsmet İnönü bir demeçte dış siyaseti kavganın dışında tuttu:",
        "Dış mesele üzerinde esasen bizim memlekette fikir ve prensip ayrılığı yoktur.", "",
        [("Karşılığını ver: muhalefete dış siyaset bilgisi düzenli gitsin.", kurum(4) + rejim(0.04) + pp(-25), 5),
         ("Ayrılık yoksa danışmaya da gerek yok.", rejim(-0.02) + pp(10), 7)], "H. Alanoğlu, DP Dönemi Türk Dış Politikası")
beyanat(2705, "Belkemiği", "kulis", "1953.5.26", "1953.8.20", MEND + _NKOM + "country_exists = USA\n",
        "26 Mayıs 1953, Ankara. Amerikan Dışişleri Bakanı Dulles, Orta Doğu için bir savunma örgütü arıyor. Görüşme kapalı. Amerikan tutanağına göre Celâl Bayar açık konuştu:",
        "Benim kanaatime göre, Orta Doğu Savunma Teşkilâtı kurulamaz. Bugünkü tutumları ile Arap ülkelerinin, yarın da bizim yanımızda olacağına inanmıyorum…",
        "Aynı tutanakta Adnan Menderes'in cümlesi başka yöne bakıyor: “Orta Doğu'nun savunmasında Türkiye belkemiği … olmalıdır”.",
        [("Bayar'ın ihtiyatı esas olsun.", bati(-2) + sov(-2) + pp(10), 5),
         ("Menderes'in iddiası esas olsun: örgütü biz kuralım.", bati(4) + sov(3) + pp(-30), 7)], "F. Armaoğlu, Orta Doğu Komutanlığı'ndan Bağdat Paktı'na", ceviri=True)
beyanat(2703, "“Diktatör!”", "kursu", "1953.7.8", "1953.10.20", MEND,
        "8 Temmuz 1953, Meclis. Millet Partisi hakkında soruşturma var; parti kapatılabilir. Osman Bölükbaşı yerinden Adnan Menderes'e bağırdı:",
        "Diktatör! ha şöyle kararını açıkla",
        "Menderes'in cevabı: “Hükmü ben değil mahkeme verecektir.”",
        [("Öyleyse hükümet sussun, dava bitene kadar.", kurum(5) + rejim(0.04) + pp(-30), 5),
         ("Mahkeme karar verir, meydan da konuşur.", kurum(-4) + rejim(-0.05) + pp(25), 7)], DURSUN)
beyanat(2704, "Sözden Korkmak", "kursu", "1953.7.23", "1953.10.20", DPH,
        "23 Temmuz 1953, Meclis. Toplanma hürriyetini daraltan kanun görüşülüyor. Türkiye Köylü Partisi'nden Cezmi Türk iktidara eski günlerini hatırlattı:",
        "Sözlerden bu kadar korkmayınız; Sözle kazandınız, büyük sözler söylediniz", "",
        [("Kanun çıksın. (Tarihî)", kurum(-4) + rejim(-0.05) + pp(25), 8),
         ("Kanun geri çekilsin.", kurum(4) + rejim(0.05) + pp(-40), 3)], GENCKAYA)
manset("1951.11.17", "1952.3.1", DPH + "country_exists = BUL\n", "17 Kasım 1951, Mersin. Refik Koraltan ilk göçmen köyü Homurlu'da, tapuları dağıtırken: “Sizleri en insafsız şartlar içinde göçe mecbur edenler ağır bir siyasi suç işlemişlerdir.”")
manset("1952.3.30", "1952.7.1", DPH, "30 Mart 1952, Zonguldak. Osman Bölükbaşı: “Bugünkü idarede düne göre olan değişiklik yalnız şahısların değişmesidir. Hiç olmazsa Halk Partisi, 27 senelik iktidarın verdiği bir çelebiliğe sahipti. Bunlarda şımarıklık var.”")
manset("1952.10.3", "1952.12.1", DPH, "Ekim 1952, Turgutlu. Demokrat Partili Fevzi Lütfi Karaosmanoğlu, İnönü'nün Ege gezisi için: “Gelirse ağzının payını alır”")
manset("1952.10.6", "1953.1.1", DPH, "6 Ekim 1952, Ulus. İnönü İzmir'de: “Hususî kanun yolu ile siyasî partileri kaldırmak sevdası meş'um maceradır”")
manset("1952.10.8", "1953.1.1", DPH, "8 Ekim 1952, Balıkesir, Cumhuriyet'in haberi. Miting alanında bir Demokrat, yaşlı bir Halk Partiliye: “iktidara gelip gene milleti dinsiz mi yapacaksınız?” Kavga bu sözden sonra çıktı.")
manset("1952.10.9", "1953.1.1", DPH, "9 Ekim 1952, Cumhuriyet. İnönü Bursa'da gezisini yarıda kesti: “Toplanma ve konuşma fiilen imkânsız hale geldi. Hükûmetten hakkımız olan himayeyi göremedik.”")
manset("1952.10.9", "1953.1.1", DPH, "9 Ekim 1952, Zafer: “koyu Demokrat Parti merkezi olan Balıkesir'e giremeyen İnönü Bursa'ya kaçtı”")
manset("1952.10.12", "1953.2.1", DPH, "Ekim 1952. Osman Bölükbaşı Ege olayları üzerine: “Siyasette zorbalık memlekette yangın çıkarmak demektir. Yangın bir kere başlayınca nerede duracağını ve kimlerin evinin yanacağını kimse tahmin edemez.”")
manset("1953.1.18", "1953.5.1", MEND, "18 Ocak 1953, Zafer. Menderes Gaziantep'te: “Ortada sanki dinlerine dokunan varmış gibi maksadı mahsusla hareket eden bir avuç insanın şu yaygaralarına bakınız.”")
manset("1953.10.27", "1954.1.20", MEND, "27 Ekim 1953, Mersin. Menderes, davası süren Millet Partisi için: “Bir Parti bütün Partiler için teminat istiyor. Hayır! Bu Parti bir Parti değil…Bir şekavet grubudur.”")

# ---- 1954-55: basın, Bağdat Paktı, ispat hakkı
beyanat(2707, "Dünya Emniyeti", "kursu", "1955.2.25", "1955.5.15", PAKT + KL("dis", 6),
        "25 Şubat 1955, Meclis. Bağdat'ta imzalanan Türk-Irak antlaşması onaya geldi. Hariciye adına Fuad Köprülü savundu:",
        "Bu Andlaşma ile, şimdiye kadar takib ettiğimiz gibi yalnız kendi emniyetimizi değil, kendi emniyetimizin en büyük mesnedini teşkil eden dünya emniyetini…",
        "Oturumdaki 449 milletvekilinin hepsi kabul oyu verdi. Osman Bölükbaşı bile: “…Hükümeti bu başarıdan dolayı tebrik ettiğimizi ifadeden zevk duyarız.”",
        [("Pakt genişlesin. Tahran ve Karaçi'ye heyet.", bati(4) + sov(4) + pp(-25), 8),
         ("Burada dur. Kahire'yi büsbütün karşına alma.", bati(-2) + sov(-2) + itibar(2) + pp(10), 4)], AYDIN)
beyanat(2708, "Şam'dan Gelen Haber", "gazete", "1955.3.6", "1955.5.15", MEND + _NKOM + "country_exists = SYR\ncountry_exists = EGY\n",
        "6 Mart 1955, Akşam. Mısır, Bağdat'taki antlaşmaya karşı kendi paktını kuruyor; Suriye ona katıldı. Adnan Menderes bir demeç verdi:",
        "Mısır idarecilerinin bize karşı hasmane hareket ve tasavvurlarına, Suriye'nin, anlaşma akdetmek suretiyle iltihak etmesi ciddiyetle karşılamamız lazım gelen bir hadisedir.",
        "Şam'dan cevap: paktın tek amacı Arap dünyasını İsrail'e karşı korumak.",
        [("Suriye'ye nota verilsin. (Tarihî)", bati(2) + sov(3) + itibar(-2) + pp(15), 8),
         ("Nota yerine elçi: Şam'la konuş.", itibar(2) + bati(-2) + pp(-25), 4)], AYDIN)
beyanat(2709, "Mağdurun Adı", "kursu", "1955.4.27", "1955.7.15", DPH,
        "27 Nisan 1955, Meclis. Zonguldak milletvekili Edibe Sayar'ın teklifi: gazete, saldırıya uğrayan kadının ve çocuğun adını yazamayacak. Gerekçesi bir cümle:",
        "Hadiseyi ve suçluyu yazacak, mağdurun ismini yazmayacaktır.", "",
        [("Teklif kanun olsun. (Tarihî)", kurum(3) + ist(0.01) + pp(-10), 8),
         ("Kanun değil, basının kendi ahlak yasası olsun.", rejim(0.02) + pp(-5), 4)], CETIN)
beyanat(2706, "Kâfi Değildir", "gazete", "1955.3.1", "1955.8.1", DPH,
        "1955, Forum dergisi. Siyasal Bilgiler'in genç profesörü Turhan Feyzioğlu, seçim kazanmış olmanın neye yetip neye yetmediğini yazdı:",
        "Serbest seçim, hürriyetler için şüphesiz bir teminat teşkil eder; fakat asla kâfi değildir…", "",
        [("Profesör yazar. Hükümet okur, geçer.", rejim(0.02) + kurum(2) + pp(-5), 6),
         ("Hocalar siyaset yazmasın. Rektörlüğe bildirilsin.", rejim(-0.05) + kurum(-4) + itibar(-2) + pp(15), 6)], "A. Göbel, Turhan Feyzioğlu, DEÜ SBE Dergisi 27/2")
manset("1954.11.5", "1955.3.1", DPH, "Kasım 1954, Uluslararası Basın Enstitüsü dergisi. Ahmet Emin Yalman: “Hürriyet yalnız bir hoşgörü havası içinde yaşayabilir.”")
manset("1955.1.31", "1955.4.1", PAKT, "31 Ocak 1955, Bağdat, resmî tebliğ: “Bugün sabaha karşı, komünist veya Siyonist oldukları tahmin edilen kimseler tarafından Türk büyükelçiliği binasına bir bomba atılmıştır.” Ölen yok.")
manset("1955.3.11", "1955.6.1", PAKT + "country_exists = SYR\n", "11 Mart 1955, Şam. Suriye Dışişleri Bakanı Halid el-Azm: “Mısır'ın teklif ettiği paktın tek gayesi Arap dünyasını İsrail'in tecavüzlerine karşı korumaktır.”")
manset("1955.9.12", "1955.12.1", DPH + EYLUL, "12 Eylül 1955, Meclis. Demokrat Parti'nin İstanbul milletvekili Aleksandros Hacopulos: “Türk milletinin bütünlüğünü bozan, galeyana getiren maalesef bazı gazeteciler olmuştur.”")
manset("1955.10.9", "1956.1.1", DPH + _nb("t45_fren_ispat"), "9 Ekim 1955, Cumhuriyet. Demokrat Partili Fethi Çelikbaş: “İspat hakkı memlekete lazımdır; ağızdan ağza bir sürü dedikodu dolaşmakta olduğu cihetle, bunları önlemek için ispat hakkına ihtiyaç vardır.”")
manset("1955.10.14", "1956.1.1", DPH + _nb("t45_fren_ispat"), "14 Ekim 1955, Ankara Palas. Demokrat Partili Ekrem Hayri Üstündağ basın toplantısında: “Unutulmasın ki her şeyde olduğu gibi siyasette de en büyük silah hakikattir”")
manset("1955.10.16", "1956.1.1", MEND + _nb("t45_fren_ispat"), "16 Ekim 1955, Demokrat Parti kongresi. Menderes ispat hakkını isteyenler için: “Bunlar asi çocuklardır, günün birinde gene haneye avdet edeceklerdir diye pek çok sabrettik; fakat olmadı.”")
manset("1955.10.20", "1956.1.1", DPH + _nb("t45_fren_ispat"), "Ekim 1955. Fevzi Lütfi Karaosmanoğlu kongreden sonra: “Artık DP bana o kadar uzak ki açık olduğu söylenen kapıya varabilmem için yola çıksam ömrüm kifayet etmez…”")
manset("1955.12.5", "1956.3.1", PAKT + "country_exists = RAJ\n", "5 Aralık 1955, The Times. Hindistan Başbakanı Nehru Bağdat Paktı için: “Anlaşmaya katılan ülkeler açısından bu anlaşmanın talihsiz ve üzücü olduğu kanaatindeyiz.”")
manset("1956.1.8", "1956.4.1", PAKT + "country_exists = YUG\n", "8 Ocak 1956, Kahire. Tito'nun The Times'taki mülakatından: “Bağdat Paktı, ne herhangi birisine karşı bir ‘duvarı' temsil etmektedir ne de ona bağlı halkların ve ülkelerin çıkarlarına hizmet etmektedir”")

# ---- 1956-57: toplantı kanunu, basın, üniversite, sendika
beyanat(2712, "Mutlakıyetten Bugüne", "kursu", "1956.6.27", "1956.9.20", MEND,
        "27 Haziran 1956, Meclis. Toplantı ve gösteri yürüyüşleri kanunu görüşülüyor: seçim dönemi dışında siyasi toplantı izne bağlanıyor, polise silah kullanma yetkisi veriliyor. İsmet İnönü kürsüde, sözü sık sık kesiliyor:",
        "Biz mutlakıyetten bugüne geldik, siz ise bugünden mutlakiyete gidiyorsunuz",
        "Adnan Menderes silah yetkisi için şunu söyledi: “Şurasını arz edeyim ki, bizim memleketimizde, kanun bu şekilde tedvin edildikten sonra, inşallah kanunun tatbikine lüzum kalmıyacaktır”.",
        [("Kanun olduğu gibi çıksın. (Tarihî)", kurum(-7) + rejim(-0.1) + subay(6) + pp(40), 8),
         ("Silah yetkisi çıkarılsın, gerisi kalsın.", kurum(-3) + rejim(-0.04) + pp(10), 5),
         ("Tasarı geri çekilsin.", kurum(5) + rejim(0.07) + pp(-60), 2)], GENCKAYA)
beyanat(2711, "Korkunç İfratlar", "kursu", "1956.6.6", "1956.8.20", MEND,
        "6 Haziran 1956, Meclis. Basın kanunu yeniden sertleşiyor. İsmet İnönü tasarıyı şöyle adlandırdı:",
        "kapalı ve karanlık bir rejime kati olarak dönmek kararının en kuvvetli delili",
        "Adnan Menderes 1950'de basına tanınan serbestliği hatırlattı: “Matbuat Kanununda yaptığımız tadiller ve tashihler nelerdir? Korkunç ifratlar.” Ertesi gün Vatan'ın başlığı: “Karanlık devre başlıyor”.",
        [("Kanun çıksın. (Tarihî)", kurum(-6) + rejim(-0.07) + pp(30), 8),
         ("1950'nin kanununa dönülsün.", kurum(6) + rejim(0.06) + pp(-50), 3)], KUBILAY)
beyanat(2713, "Denizden Çıkarılan Adam", "gazete", "1956.8.1", "1956.10.20", DPH,
        "1 Ağustos 1956, Rize. CHP Genel Sekreteri Kasım Gülek Karadeniz'de “sohbet gezisi”nde. Toplantı kanunu yürürlükte; polis her iskelede. Gülek gazetecilere anlattı:",
        "Vatandaşlar, coplarla dağıtıldı, denizde yüzen vatandaş, Gülek denize girdi diye sudan çıkarıldı.",
        "İstanbul'a dönünce bir cümle daha: “El sıktığım için suçüstü mahkemesine verildim”.",
        [("Kanun kanundur. Davalar açılsın. (Tarihî)", kurum(-4) + rejim(-0.05) + pp(20), 8),
         ("Valilere yaz: el sıkmak toplantı değildir.", kurum(3) + rejim(0.04) + pp(-30), 4)], KILINC)
beyanat(2714, "Politikanın Oyuncağı", "kursu", "1956.12.19", "1957.3.15", MEND,
        "19 Aralık 1956, Meclis. Geçen ay Siyasal Bilgiler Fakültesi'nin dekanı Turhan Feyzioğlu açış konuşmasında şunu demişti: “…asla nabza göre şerbet sunan; kötüye, zararlıya fetva veren sözde münevver hâline gelmeyelim”. Bakanlık emrine alındı. Adnan Menderes kürsüden üniversiteye seslendi:",
        "Üniversitelerimizi politikanın oyuncağı halinden çıkarmak mutlaka lâzımdır ve buna karar vermişizdir.",
        "Genç hocalar birer birer istifa ediyor.",
        [("Karar verildi. Bakanlık emri yetkisi kullanılsın.", kurum(-6) + rejim(-0.06) + itibar(-4) + pp(25), 7),
         ("Rektörlerle otur. Yetki rafta kalsın.", kurum(4) + itibar(2) + pp(-30), 5),
         ("Feyzioğlu görevine dönsün.", kurum(6) + rejim(0.05) + itibar(3) + pp(-50), 2)], "S. Göktürk Çetinkaya, 27 Mayıs'ın Akademik Eksenli Gerekçeleri; A. Göbel, DEÜ SBE Dergisi 27/2")
beyanat(2710, "Yalnız Ücret mi", "gazete", "1956.2.5", "1956.5.15", DPH + var_ust("t45_hard", 35),
        "Şubat 1956. Çalışma Bakanı pahalılığı ücret artışlarına bağladı. Tekstil ve Örme Sanayi İşçileri Sendikası Başkanı Bahir Ersoy cevap verdi:",
        "Fiyatları yükselten sadece işçi ücretleri midir?",
        "İstanbul sendikalarının grev komitesi de bakanı eleştiren bir tebliğ yayımladı.",
        [("Altı yıldır söz verilen grev hakkı tasarısı hazırlansın.", gecim(-3) + kurum(4) + pp(-40), 4),
         ("Sendikalar siyaset yapıyor. Komite dağıtılsın.", gecim(2) + kurum(-4) + rejim(-0.03) + pp(15), 7)], SAGAN)
beyanat(2715, "Vasıtasız", "kongre", "1957.6.20", "1957.9.15", DPH,
        "20 Haziran 1957, Ankara. Türk-İş'in üçüncü genel kurulu. Çalışma Bakanı Mümtaz Tarhan kürsüde:",
        "Biz Türk işçisi ile vasıtasız bir şekilde, doğrudan doğruya görüşmek istiyoruz.",
        "Salondan bir delege cevap verdi: “Bizler hakarete uğradığımızı, sendikalarımızın peş peşe kapatıldığını unutmadık, unutmayacağız.”",
        [("Bakan doğru söyledi. Sendika aracıdır, şart değil.", gecim(2) + kurum(-3) + pp(15), 7),
         ("Delege haklı. Kapatılan sendikalar açılsın.", gecim(-2) + kurum(4) + rejim(0.03) + pp(-30), 4)], SAGAN)
manset("1956.3.24", "1956.6.1", DPH + var_ust("t45_hard", 35), "24 Mart 1956, Akis. Muhalefet toplantılarına akan kalabalık için: “İhtimal ki hiçbir şey halkın ciddi bir sıkıntı içinde bunaldığını bundan daha iyi ortaya koyamazdı”")
manset("1956.6.1", "1956.8.1", DPH, "1 Haziran 1956, Ulus. Basın tasarısı için: “Bu tasarı namuslu insanların değil, gizli faaliyette bulunan insanların hamisi olacaktır”")
manset("1956.6.27", "1956.9.1", DPH, "27 Haziran 1956, Meclis. Demokrat Partili Nurettin Ertürk, İnönü'nün sözünü keserek: “Vatandaşın hak ve hürriyeti lâfları, senin ağzına yakışmıyor, İsmet Paşa”")
manset("1956.7.29", "1956.10.1", DPH, "29 Temmuz 1956, Samsun. Kasım Gülek CHP binasında: “Adalete inanıyorum. Af asla istemem. Hakkımı istiyorum”")
manset("1956.7.30", "1956.10.1", DPH, "30 Temmuz 1956, Ordu. Bir CHP'linin “Kanuni haklarımızı sonuna kadar kullanacağız” sözüne Emniyet Müdürü'nün cevabı: “Ben de kanunu sonuna kadar tatbik edeceğim”. Topluluk konuşma yapılmadan dağıldı.")
manset("1956.7.30", "1956.10.1", DPH, "30 Temmuz 1956, Giresun. Kasım Gülek: “Bizden korkuyorlar. Geceleri uykuları kaçıyor”")
manset("1957.9.8", "1957.10.26", DPH, "8 Eylül 1957, Ulus, “Tekzip Hastalığı”: “cevap ve tekzip hakkının siperinde muhalefet partilerinin fikirlerine taarruzdan başka çare bulamayan iktidarın…”")

# ---- 1958-60: bütçe, Irak, Uşak
beyanat(2717, "Bahis Mevzuu Değildir", "basin", "1958.7.17", "1958.8.20", DPH + KL("dis", 7) + "country_exists = IRQ\n",
        "17 Temmuz 1958. Bağdat'ta darbe üç günlük. Kral öldürüldü, Bağdat Paktı başkentsiz kaldı. Fatin Rüştü Zorlu gazetecilere konuştu:",
        "Bize göre yeni bir Irak Hükûmeti bahis mevzuu değildir.", "",
        [("Öyle kalsın. Yeni yönetim tanınmayacak.", bati(2) + sov(3) + sd(0.01) + pp(10), 4),
         ("Söz söylendi, gerçek başka. İki hafta içinde tanı. (Tarihî)", bati(-1) + sov(-2) + pp(-15), 8)], "M. Bostancı, 1958 Irak Askerî Darbesi, TTK")
beyanat(2716, "Veli Nimet", "kursu", "1958.2.21", "1958.5.15", DPH + _NKOM,
        "21 Şubat 1958, Meclis, bütçe görüşmesi. Partisiz Manisa milletvekili Hikmet Bayur Amerikan yardımının dilini eleştirdi:",
        "Böyle «veli nimet, veli nimet» diye … hava yaratmamak lâzımdır. Kimse kimsenin veli nimeti değildir.",
        "Rakam da verdi: “Meselâ, biz istediğimiz 300 milyon doları alamadık, ama … Hindistan'a 400 milyon dolar verdiler.”",
        [("Bayur haklı. Yardım dili ölçülü olsun.", itibar(2) + bati(-2) + pp(-10), 6),
         ("Yardım yardımdır. Teşekkür ayıp değil.", bati(2) + itibar(-1) + pp(5), 6)], "TBMM Zabıt Ceridesi, 21 Şubat 1958")
beyanat(2718, "Hâlâ İşbaşında", "kursu", "1959.2.20", "1959.5.15", DPH + var_ust("t45_borc", 40),
        "20 Şubat 1959, Meclis, bütçe görüşmesi. Geçen yaz para değer kaybetti, dışarıdan kredi geldi. CHP grubu adına İsmail Rüştü Aksal konuştu:",
        "Bir hükûmet ki, muhalefetin yıllarca bu kürsüden yaptığı ikaz ve tavsiyeleri hiçe sayar, sonra bir dış yardım olmaksızın kurtuluş çaresi bulamayınca bu yardımı temin için aynı tavsiyeleri kabul etmek zorunda kalır. Ve bu hükûmet hâlâ işbaşındadır",
        "Ertesi gün iktidar adına Samet Ağaoğlu: “Evet, fiyat yükselmesi var. Fakat istihsal azalması yok. İşsizlik yok”.",
        [("Cevap Ağaoğlu'nun cevabıdır.", pp(15) + rejim(-0.02), 8),
         ("Bütçeye muhalefetin iki önergesini al.", kurum(4) + borc(-2) + pp(-35), 4)], BUTCE59)
manset("1958.2.21", "1958.5.1", DPH, "Şubat 1958, Meclis. Demokrat Partili Himmet Ölçmen'in bütçe konuşmasından: “Cumhuriyet Halk Partisinin 27 yılda … oldukları bütün işleri bir tek barajımızın temeline gömer biliriz.”")
manset("1958.2.21", "1958.5.1", DPH + var_ust("t45_borc", 40), "21 Şubat 1958, Meclis. CHP'li Sırrı Atalay: “Sizin iktidarınız maalesef gösterişçi bir zihniyettedir, memleketin imkânlarını son haddine kadar kullanmaktır.”")
manset("1958.5.23", "1958.8.1", DPH, "23 Mayıs 1958, Ulus'un manşeti: “Atatürk'ün öğüdünü gömemezsiniz”. Gazetenin mesul müdürü sorgulandı.")
manset("1958.7.10", "1958.8.4", DPH + var_ust("t45_borc", 40), "10 Temmuz 1958, Ulus. Devlet Bakanı Emin Kalafat'ın dört sütunluk tekzibinden: “İnönü'nün hesapları tamamiyle yanlıştır”")
manset("1958.7.15", "1958.9.1", DPH + "country_exists = IRQ\n", "15 Temmuz 1958, Hürriyet. Adnan Semih Bağdat'ı yazdı: “Darbe indi. Bir gece içinde. Krallık yıkıldı.”")
manset("1958.7.15", "1958.9.1", DPH + "country_exists = IRQ\n", "15 Temmuz 1958, Milliyet. Peyami Safa: “Arap milliyetçiliğinin bir feveranı gibi görünen bu hadisenin, sinsi bir ustalıkla evvelden hazırlandığı bellidir.”")
manset("1959.2.23", "1959.5.1", DPH, "23 Şubat 1959, Akşam. CHP'li İbrahim Saffet Omay bütçe görüşmesinde: “Hürriyetleri prangaya vuruyorsunuz, ondan sonra da gelip burada müdafaasını yapıyorsunuz”")
manset("1959.2.26", "1959.5.1", DPH + _NKOM, "26 Şubat 1959, Akşam. Maliye Bakanı Hasan Polatkan: “…yardımsız yaşayan millet var mı? Allah bir Amerika'ya vermiş. Demokrasi cephesindekiler hep ondan alıyorlar.”")
manset("1959.4.30", "1959.7.1", DPH, "30 Nisan 1959, Uşak. İnönü CHP binasının balkonundan: “Ben otuz yedi yıl önce Uşak'a geldiğimde Yunan Başkumandanının kılıcını teslim alarak, Atatürk'e teslim ettim. Bu belde böyle bir beldedir.”")
manset("1959.5.1", "1959.7.1", DPH, "1 Mayıs 1959, Uşak istasyonu. İnönü, yolunu kesen kalabalığa ve önüne geçen kendi milletvekillerine: “Siz çekilin ben yolumu açmasını bilirim”")
manset("1959.5.1", "1959.7.1", DPH, "1 Mayıs 1959, Uşak istasyonu. Yaşlı köylüler ellerindeki pankartları yere attı: “Affet Paşam, dediler, bize başka söylediler”")
manset("1960.4.27", "1960.5.26", KOMISYON, "27 Nisan 1960, Cumhuriyet. Profesör Tarık Zafer Tunaya, Meclis'in bir komisyona olağanüstü yetki veremeyeceğini yazdı: “…ona memlekette fevkalade tedbirler almak salahiyetini verecek bir kanun teklif edemez.”")
manset("1960.4.29", "1960.5.26", KOMISYON, "29 Nisan 1960, Meclis. CHP'li Nüvit Yetkin: “Anayasanın cari olmadığı bir memlekette Anayasa dersine talebeler girmemiş, talebe bahçede toplanmış.” Kürsüde uyarıldı.")


# ================================================================ Parti 07 (arastirma/beyanat/24-beyanat-07), 1951-61, iktidardan bağımsız sözler
# Kim yönetirse yönetsin söylenecek sözler: dil, göç, sahne, sinema, sendika, spor, dış dünya. Pencereler bilerek geniş.
# Atlananlar: B7-11 (Koraltan'lı sahne parti 06'da), B7-16 (Stalin'in ölümü t45.245), B7-33/34 ve 35-37 olay değil manşet (t45.409 var), B7-05 04 ile birleşti.
HER = _NKOM + _NFAS + CUNTASIZ
KORE = HER + _b("t45_korede")
NATO = HER + _b("t45_natoda")
KIB2 = HER + _b("t45_kibris_formul")
ARI = "E. Arı, Ataç'ın Sözcükleri ve Dile Müdahale Konusu"
DIVAN = "Dil tartışmaları ve Türk Dili dergisi, Divan Edebiyatı Araştırmaları Dergisi 28"
GURUN = "D. Gürün, 1950'ler ve Tiyatro Sanatının Yönelimleri"
TEZCAN = "S. Tezcan, C. Ağın, H. Zengin Çelik, Göç ve Gecekondu Olgusunun Yazılı Medyada Yer Alma Biçimleri"
KOCAK = "M. H. Koçak, İstanbul İşçi Sendikaları Birliği Örneği (1948-1962)"
SEKER = "A. Şeker, İstanbul'un Kentleşme Deneyiminin Edebiyatçı Tanıklığı: Yaşar Kemal"
SINE = "Şakir Sırmalı ve 1950'ler sineması üzerine makale, sinecine"
PRESS = "The Press (Christchurch), Papers Past"
AKSEL = "S. C. Yağcı Aksel, Türk Basınında 1956 Macar İhtilali"
U2 = "N. Gülmez, B. Tahancı, U-2 Uçak Krizi"

beyanat(2730, "Tek Doğru Yol", "gazete", "1951.1.1", "1952.6.1", HER,
        "Nurullah Ataç yazılarında her hafta yeni bir kelime deniyor. Okurun yarısı alkışlıyor, yarısı sözlük arıyor. Kendisi yolundan emin:",
        "büğünkü koşullar içinde, tek doğru yol, usul yol bence öz-türkçedir.",
        "Türk Dil Kurumu ise dergisinin ilk sayısında daha ölçülü konuştu: “Dil devrimi kökten kazıma bir yol takip etmemektedir. Yüzde yüz tasfiyecilik arkasından koşulmuyor.”",
        [("Devlet yazışması sade olsun, gerisi yazarın işi.", kurum(1) + pp(-5), 8),
         ("Kuruma ödenek: sözlük hızlansın.", borc(1) + ist(0.01) + pp(-10), 4),
         ("Devlet dile karışmaz.", "", 5)], ARI + "; " + DIVAN)
beyanat(2731, "Çorlulu Ali", "dis", "1951.2.19", "1951.12.1", HER + "has_idea = t45_marshall\n",
        "19 Şubat 1951, Time dergisi. Muhabir Çorlu'da kırk iki yaşındaki çiftçi Ali Kumyol'la konuştu. Kumyol yeni traktörünü gösterdi; buğdayı ve arpayı ikiye katladığını söyledi. Sonra şunu ekledi:",
        "Evlendiğimden beri ilk kez karımı tarladan uzak tutabiliyorum.",
        "Bir cümlesi daha var: “Bunların hepsi Marshall yardımı sayesinde. Allah'a şükür!”",
        [("Traktör kredisi genişlesin.", borc(2) + gecim(-2) + pp(-15), 7),
         ("Traktörün boşa çıkardığı ortakçıyı da hesapla.", kurum(2) + pp(-10), 5)], "Time, 19 Şubat 1951", ceviri=True)
beyanat(2732, "Çekiç, Keser, Testere", "gazete", "1951.9.18", "1952.9.1", HER,
        "18 Eylül 1951, Cumhuriyet. Haberin başlığı: “Şişlide yapılan gecekondulardan şikayet”. Mahalleli yıkım istemiyor, başka bir şey istiyor:",
        "Binaların çıktığına alıştık, fakat geceleri çekiç, keser ve testere gürültüsünden uyumak kabil değil…",
        "Belediyeden istenen, hiç olmazsa gündüz çalıştırılmaları.",
        [("Gündüz yapsınlar. Gece yapılan zaten yıkılamıyor.", gecim(-1) + kurum(-1), 6),
         ("Belediye arsa göstersin, plan çizsin.", borc(2) + kurum(2) + pp(-20), 5),
         ("Yıkım ekibi gönderilsin.", gecim(2) + pp(10), 3)], TEZCAN)
beyanat(2733, "Londra'dan Bakınca", "dis", "1951.11.2", "1952.11.1", HER,
        "2 Kasım 1951, The Spectator, Londra. L. P. Kirwan “Bugünkü Türkiye” başlıklı yazısında iki cümleyle iki eksik saydı. Birincisi:",
        "Büyük şehirlerin dışında sağlık hizmeti yok.",
        "İkincisi: “Yeterli ulaşım, pek çok bakımdan Türkiye'nin sanayi ve iktisat meselelerinin anahtarıdır.”",
        [("Önce yol.", borc(2) + gecim(-1) + pp(-15), 6),
         ("Önce sağlık ocağı ve ebe.", borc(2) + ist(0.01) + pp(-15), 6),
         ("Yazı dosyaya.", "", 4)], "L. P. Kirwan, Turkey Today, The Spectator, 2 Kasım 1951", ceviri=True)
beyanat(2734, "Ankara'daki Makas", "gazete", "1952.1.1", "1953.12.1", HER,
        "Yönetmen Şakir Sırmalı'nın filmi sansürle uğraşmak zorunda kaldı. Sırmalı gazeteye yazdı:",
        "Ankara film sansürü, farkında olmadan filmlerimiz üstünde yıkıcı tesirler göstermektedir.",
        "Bir başka yazısında yapımcıların, sansür üyelerinin yazdığı senaryoları satın almaktan başka çare bulamadığını anlatıyor.",
        [("Nizamname gözden geçirilsin.", rejim(0.02) + kurum(2) + pp(-15), 6),
         ("Kurul işini bilir.", rejim(-0.01), 6)], SINE)
beyanat(2735, "Kerpiç", "dis", "1953.10.1", "1954.10.1", HER,
        "Ekim 1953, Time dergisi. Türkiye üzerine uzun bir yazı çıktı. Övgünün arasında bir sayı var:",
        "21 milyon insanının yüzde sekseni ücra köylerde kerpiç evlerde yaşıyor; bu köylerin yarısında ilkokul yok.", "",
        [("Sayı doğru. Köy okulu bütçesi artsın.", borc(2) + ist(0.01) + pp(-15), 7),
         ("Basın ataşesi bir düzeltme yollasın.", itibar(-1) + pp(5), 4)], "Time, Ekim 1953", ceviri=True)
beyanat(2736, "Köy Kilisesinde", "dis", "1954.8.8", "1955.3.1", HER + "country_exists = ENG\n" + _nb("t45_kibris_formul") + _nb("t45_kibris_erken"),
        "8 Ağustos 1954, Kıbrıs. İngiliz idaresi birleşme propagandasını yasaklayan bir kararname çıkarmıştı. Başpiskopos Makarios bir köy kilisesinde vaaz verdi ve vaazı şu sözle bitirdi:",
        "Yaşasın enosis",
        "İngiliz idaresinin dava için delil topladığı yazılıyor. Ada'da 12 Ağustos'a genel grev çağrısı var.",
        [("Londra'ya hatırlat: Ada'da Türkler de yaşıyor.", bati(-1) + sd(0.01) + pp(-10), 7),
         ("İngiliz'in iç işi. Ankara susar.", bati(1), 5)], PRESS, ceviri=True, gun=8)
beyanat(2737, "Sanatçının İşi", "gazete", "1954.11.1", "1955.11.1", HER + SANSURSUZ,
        "1 Kasım 1954, Akşam. Şair Melih Cevdet Anday'ın yazısının başlığı bir soru: “Sanatçının İşine Karışılır mı?” Cevabı beklenenin tersi:",
        "“Sanatçının işine karışılmaz” diyenlere aldırmayın; onlar gerçekte sanatçıyı sade kendi buyruklarında tutmak isteyenlerdir.".replace("“", "‘").replace("”", "’"),
        "Aynı gün Türk Dili'nde Orhan Hançerlioğlu tiyatroyu bir ulusun kalkınma gücünün “en belirli ölçü”sü sayıyor.",
        [("Devlet Tiyatrosu'na yerli oyun ödeneği.", borc(1) + ist(0.01) + pp(-10), 6),
         ("Tartışma güzel. Devlet seyirci kalsın.", "", 6)], GURUN)
beyanat(2738, "Ceryansız Ampul", "kongre", "1956.1.1", "1957.1.1", HER + _nb("t45_grev_erken"),
        "İstanbul İşçi Sendikaları Birliği iki yıllık çalışma raporunu yayımladı. Birlik siyasi grev istemediğini yazıyor. Ama raporda şu da belirtiliyor:",
        "Grevsiz sendikaların ceryansız ampülden farksız olduğu",
        "",
        [("Grev hakkı tasarısı hazırlansın.", gecim(-2) + kurum(3) + pp(-40), 4),
         ("Hakem kurulları yeter.", gecim(1) + kurum(-1), 7)], KOCAK)
beyanat(2739, "Üç Bir", "gazete", "1956.2.19", "1956.4.15", HER,
        "19 Şubat 1956. Millî takım, dünyanın en iyisi sayılan Macaristan'ı 3-1 yendi. İlk gol altıncı dakikada Lefter'den geldi. Seyirci maç bitince futbolcuları omuzlara aldı. Ertesi gün Pertev Tunaseli ilk golü şöyle yazdı:",
        "Çaktı çalımı İsfendiyar, rüzgar gibi gidiyor sağ açıktan.",
        "Doğan Koloğlu'nun cümlesi daha soğukkanlı: “Rakiplerimizin pasları her zaman istedikleri yere gidemeden kesildi.”",
        [("Takıma tebrik telgrafı.", sd(0.01), 7),
         ("Telgraf yetmez: çim saha ve antrenör ödeneği.", borc(1) + sd(0.01) + pp(-10), 5)], "19 Şubat 1956: Millî Takımın Macar maçı, GZT, 2017", gun=20)
beyanat(2740, "Yirmi Beş Milyon Lira", "kongre", "1957.5.1", "1958.5.1", HER + var_ust("t45_borc", 30),
        "Mayıs 1957. Döviz kıt, eczanelerde ithal ilaç bulunmuyor. Sanayici Nejat Eczacıbaşı bir toplantıda hesabını söyledi:",
        "Yılda 25 milyon liralık döviz verilse, Türkiye'nin ilaç ihtiyacı ülke içinden sağlanabilir", "",
        [("Döviz ham maddeye ayrılsın.", borc(1) + gecim(-2) + pp(-15), 7),
         ("İlaç devlet fabrikasında yapılsın.", borc(3) + gecim(-1) + pp(-20), 3),
         ("Döviz yok. Kimseye yok.", gecim(1), 4)], "O. Çakmak, Eczacıbaşı Firması ve Nejat F. Eczacıbaşı Dönemi, Vakanüvis 9")
beyanat(2741, "Dürbünle Görülen Şey", "dis", "1957.10.5", "1958.2.1", HER + "country_exists = SOV\n",
        "5 Ekim 1957, Pravda. Moskova dün gece gökyüzüne bir şey gönderdi. Sabah ve akşam alacasında dürbünle görülebileceği bildiriliyor. Resmî duyuru:",
        "Bilimsel araştırma enstitüleri ile tasarım bürolarının çok yoğun çalışması sonucunda dünyanın ilk yapay uydusu meydana getirilmiştir.", "",
        [("Fen fakültelerine ödenek, liselere laboratuvar.", borc(2) + ist(0.01) + pp(-20), 7),
         ("Uydu uydudur. Sınırdaki tümenler aynı yerde.", sov(1), 5)], "Pravda, 5 Ekim 1957; Wilson Center çevirisi", ceviri=True, gun=6)
beyanat(2742, "Dokunulmaz Sığınak", "basin", "1957.10.16", "1958.1.15", NATO + "country_exists = USA\ncountry_exists = SYR\n",
        "16 Ekim 1957, Washington. Suriye sınırında gerginlik var; Moskova Türkiye'yi uyarıyor. Amerikan Dışişleri Bakanı Dulles'a basın toplantısında soruldu: Sovyetler Türkiye'ye saldırırsa? Dulles cevap verdi:",
        "Bu, ABD'nin salt savunma harekâtı yapacağı, Sovyetler Birliği'nin de Türkiye'ye saldırmak için dokunulmaz bir sığınak olacağı anlamına gelmez.", "",
        [("Washington'a teşekkür mektubu. (Tarihî)", bati(3) + sov(2), 8),
         ("Teşekkür et, sınırdaki birlikleri de geri çek.", bati(1) + sov(-3) + subay(2), 5)], "FRUS 1955-57, XXIV, belge 369", ceviri=True, gun=17)
beyanat(2743, "11553 Sayılı Cevap", "beyanname", "1958.5.29", "1959.5.1", HER,
        "29 Mayıs 1958, Ankara. Diyanet İşleri Başkanlığı'na bir soru gelmişti: tercümeye Kur'an denir mi? Başkanlığın cevabı kısa:",
        "Türkçe Kur’an olmaz ve Türkçe Kur’an diye de okunmaz.",
        "",
        [("Diyanet'in işi, Diyanet'in cevabı.", pp(5), 8),
         ("Meal basımı yine de desteklensin.", ist(0.01) + pp(-10), 5)], "Y. Pişgin, Kur'an'ın Tercümesi Meselesine Eyüp Sabri Hayırlıoğlu'nun Bakışı")
beyanat(2744, "Atina'nın Notası", "dis", "1958.6.21", "1958.12.1", HER + KIBRIS + "country_exists = GRE\ncountry_exists = ENG\n",
        "21 Haziran 1958, Atina. Londra Kıbrıs için yeni bir plan açıkladı; İngiliz askerleri Ada'da kapı kapı bildiri dağıtıyor. Yunan hükümeti İngiliz büyükelçisine nota verdi:",
        "Bu planın ana hükümleri Kıbrıs halkının birliğini yıkmakta, ikiye bölünmesini anayasa eliyle onaylamaktadır.",
        "Lefkoşa'daki Rum çevreleri ise tek cümleyle yetindi: “Başpiskopos Makarios bir açıklama yapmadan bir şey söyleyemeyiz.”",
        [("Planı eksik bul ama masada kal.", bati(2) + sd(-0.01), 7),
         ("Atina'nın reddettiğini Ankara da reddetsin: ya taksim ya hiç.", bati(-2) + sd(0.02) + pp(10), 5)], PRESS, ceviri=True, gun=23)
beyanat(2745, "İkiye Bölünen", "gazete", "1958.8.9", "1959.8.1", HER + SANSURSUZ,
        "9 Ağustos 1958, Pazar Postası. Aziz Nesin bir yazarın kimin için yazdığını soruyor: kendi seyircisi için mi, Batı'nın ölçüsü için mi? Vardığı yer:",
        "bu ilerilikle gerilik arasında sıkışan aydın, ister istemez ikiye bölünmüştür", "",
        [("Yazar yazsın. Cevabı okur verir.", rejim(0.01), 7),
         ("Halkevleri yok; köye tiyatro götürecek bir kurum gerek.", borc(1) + ist(0.01) + pp(-15), 4)], GURUN)
beyanat(2746, "Başka Semtte Gene", "gazete", "1959.1.1", "1960.1.1", HER,
        "Yaşar Kemal İstanbul'un kıyılarını dolaşıp “Anadoludan Gelenler”i yazıyor. Gecekondular için gördüğü şu:",
        "Yıkılıyorlar, perişan ediliyorlar, başka yerde, başka semtte gene binlercesi çıkıyor.", "",
        [("Yıkım dursun. Tapu ve su verilsin.", borc(2) + gecim(-2) + kurum(-1) + pp(-20), 5),
         ("Şehrin dışında ucuz konut bölgesi.", borc(3) + kurum(2) + pp(-25), 5),
         ("Kanun kanundur.", gecim(2), 4)], SEKER)
beyanat(2747, "Atatürk Dönemindeki Dostluk", "dis", "1959.1.1", "1960.1.1", NATO + "country_exists = SOV\n",
        "1959, Moskova. Nikita Hruşçov Yüksek Şûra'da Türkiye'den söz etti. Ankara'nın yardım karşılığında üs verdiğini söyledi, sonra elini uzattı:",
        "Rusya, Atatürk döneminde kurulan dostluğu canlandırmak istemektedir.", "",
        [("Duyduk. Bir ticaret heyeti gitsin, o kadar.", sov(-3) + bati(-1), 7),
         ("Cevap yok. Üsler yerinde.", bati(2) + sov(2), 6)], U2 + ". Türkçesi makale yazarlarınındır")
beyanat(2748, "İki Ülke", "dis", "1959.2.19", "1959.6.1", KIB2 + "country_exists = ENG\ncountry_exists = GRE\n",
        "19 Şubat 1959, Londra. Kıbrıs anlaşmaları imzalandı. Başbakan Macmillan Avam Kamarası'nda Türkiye ile Yunanistan için şunu söyledi:",
        "Bu anlaşmalar, iki ülke arasında hepimizin güvenliği için bu kadar gerekli olan dostluk ve ittifakı yeniden kuruyor.", "",
        [("Öyle olsun. Atina'ya ilk ziyareti biz yapalım.", bati(2) + itibar(2) + pp(-10), 7),
         ("Kâğıt güzel. Ada'daki alayı unutma.", sd(0.01) + subay(-1), 5)], "Hansard, Avam Kamarası, 19 Şubat 1959", ceviri=True, gun=20)
beyanat(2749, "Bu Çeşit Kahramanlar", "dis", "1959.8.15", "1959.12.15", KIB2,
        "15 Ağustos 1959, Kıbrıs. Anlaşmaya karşı bildiri dağıtan yeni bir gizli örgüt ortaya çıktı. Başpiskopos Makarios Kykko Manastırı'nda onlara seslendi:",
        "Kıbrıslılar bu çeşit kahramanlara tahammül etmeyecektir.",
        "Aynı gün Lefkoşa'da Rauf Denktaş, Grivas için basına şunu söyledi: “Başpiskopos Makarios ona bu işlerden uzak durmasını ne kadar erken söylerse hepimiz için o kadar iyi olur.”",
        [("Makarios'a güven, anlaşmayı yürüt.", bati(1) + itibar(1), 6),
         ("Güvenme. Ada'daki Türklere sessizce destek.", sd(0.01) + bati(-1) + pp(-10), 6)], PRESS, ceviri=True, gun=17)
beyanat(2750, "Bir Kuşak Önce", "radyo", "1959.12.6", "1960.2.1", NATO + "country_exists = USA\n",
        "6 Aralık 1959, Ankara. Amerikan Başkanı Eisenhower şehirde; yollar kalabalık. Akşam yemeğinde kadehini kaldırırken şunu söyledi:",
        "Siz Türkler, bir kuşak önce kendi çabanızla ve bilerek verdiğiniz kararla çağdaş bir millet kurmaya azmettiniz.",
        "Ertesi gün ayrılırken bir cümle daha bıraktı: “Bu ülke kalbimi fethediyor.”",
        [("Güzel söz. Kredi dosyası da çantasına konsun.", bati(2) + borc(-1) + itibar(-1), 7),
         ("Güzel söz. Yalnız söz olarak kalsın.", bati(1) + itibar(1), 5)], "Eisenhower'ın Ankara konuşmaları, 6-7 Aralık 1959, The American Presidency Project", ceviri=True, gun=7)
beyanat(2751, "Ver Elini Gurbet", "gazete", "1960.1.1", "1961.1.1", HER,
        "Yaşar Kemal'in yeni röportajının adı bir soru: “Neden Geliyorlar?” Kuraklığı da sayıyor, traktörü de. En kısa cevabı şu:",
        "Köyden ayrılışların türlü sebepleri var. Nüfus artıyor, tarla bütün aileye yetmiyor, ver elini gurbet.", "",
        [("Köyde iş: sulama ve küçük sanayi kredisi.", borc(3) + gecim(-2) + pp(-20), 6),
         ("Şehirde iş: gelen geldi, fabrika açılsın.", borc(3) + gecim(-1) + pp(-20), 6),
         ("Göç kendi yolunu bulur.", gecim(1), 3)], SEKER)
beyanat(2752, "Siz Yakınsınız", "dis", "1960.5.8", "1960.8.1", _NKOM + _b("t45_natoda") + "country_exists = SOV\ncountry_exists = USA\n",
        "8 Mayıs 1960, Moskova. Sovyetler bir Amerikan keşif uçağını düşürdü. Hruşçov, Çekoslovakya büyükelçiliğindeki davette Norveç, Pakistan ve Türkiye elçilerine döndü:",
        "Bir daha kendi üslerinizden Sovyet topraklarına uçuş izni verirseniz, sizi vuracağız, unutmayın ki onlar (ABD) bizden uzak ama siz yakınsınız.", "",
        [("Uçuşlar için Washington'dan yazılı bilgi istenecek.", bati(-2) + sov(-3) + itibar(2), 6),
         ("Tehdide cevap verilmez. Üsler yerinde.", bati(2) + sov(3), 6)], U2 + ". Türkçesi makale yazarlarınındır", gun=10)
beyanat(2753, "Tabak", "kulis", "1960.10.2", "1961.2.1", _NKOM + _b("t45_natoda") + "country_exists = SOV\n",
        "2 Ekim 1960, New York. Birleşmiş Milletler toplantısının kenarında Hruşçov, Türkiye'nin Dışişleri Bakanı'yla görüştü. Sovyet tutanağına göre savaşta neyin yıkılacağını anlatırken şunu söyledi, tehdit için söylemediğini de ekledi:",
        "Ama üsleri yok etmek tabak kırmaya benzemez.",
        "Aynı görüşmede Stalin'in geçmişte hatalar yaptığını kabul etti. Bir cümlesi de şu: “İki ülke arasındaki ilişkiler Lenin ile Atatürk'ün özlediği gibi olsa ne güzel olurdu.”",
        [("Kapı aralık kalsın: ziyaret alışverişi konuşulur.", sov(-4) + bati(-2), 6),
         ("Tutanak Washington'la paylaşılsın.", bati(3) + sov(1), 5)], "Hruşçov'un 2 Ekim 1960 görüşmesinin Sovyet tutanağı, İngilizce çevirisi", ceviri=True, gun=4)
beyanat(2754, "Darbeci Bir Ordu", "kulis", "1960.8.11", "1960.12.1", M27 + "country_exists = USA\n",
        "11 Ağustos 1960, Ankara. Generallerin yüzde doksanı emekli edildi. Amerikan Büyükelçisi Fletcher Warren'ın Washington'a yazdığı gizli rapordan bir cümle elimize geçti:",
        "Türkiye'nin artık darbeci bir ordusu var.", "",
        [("Büyükelçi yemeğe çağrılsın: takvim anlatılacak.", bati(2) + pp(-10), 7),
         ("Rapor onun, ordu bizim.", bati(-1) + subay(-1), 5)], "FRUS 1958-60, X/2, belge 376", ceviri=True, gun=14)
beyanat(2755, "Saraçhane", "meydan", "1961.12.31", "1962.4.1", _NKOM + _NFAS + _nb("t45_grev_erken"),
        "31 Aralık 1961, İstanbul. İşçiler Saraçhane'de açık havada toplandı; istedikleri grev hakkı. İstanbul İşçi Sendikaları Birliği son çalışma raporunda o günü şöyle andı:",
        "15 Mart 1953'te yarım kalan açık havada toplanma hasretini gidermenin zevki", "",
        [("Grev ve toplu sözleşme kanunu çıkarılsın.", gecim(-2) + kurum(4) + pp(-40), 7),
         ("Miting yapıldı, hasret giderildi.", gecim(1) + kurum(-2), 4)], KOCAK, gun=3)

manset("1951.1.6", "1951.5.1", HER + "OR = {\n\thas_country_flag = t45_gocmen_kabul\n\thas_idea = t45_gocmenler\n}\n", "6 Ocak 1951, Muğla, Halk gazetesi. 116 kişilik göçmen kafilesi otobüslerle geldi: “Eşyaları gasp edilen, paraları alınan kardeşlerimiz canlarını kurtarıp Anavatana kavuşmanın sevinci içindedirler.” Üç Muğlalı otuz dört göçmeni yanına aldı.")
manset("1951.2.1", "1951.6.1", KORE, "Ocak 1951, Kore. Amerikan piyade subayı Yarbay Blair, Kumyangjangni için: “Türklerin bu taarruzu, gördüğüm muharebelerin en kanlısıydı.”")
manset("1951.3.1", "1951.7.1", KORE, "1 Mart 1951, Kaynak dergisi: “Bu sayıda Kore’ye ayrılan sayfalar, hür dünya için şehit ve gazi olan ve hâlâ kahramanca savaşanlara armağandır.”")
manset("1952.1.1", "1952.8.1", HER, "Ocak 1952, Türk Dili. Halil Nimetullah Öztürk: “Osmanlıca denilen bu yabancı ve yapma dil, yüzyıllar boyunca Türk toplumunun kültür dili olmuş, bunun sonucu olarak toplum öz varlığından uzaklaşmış, ulus birliğini yitirmiş, sanki iki ayrı toplum olmuştur.”")
manset("1953.1.1", "1953.7.1", KORE, "Ocak 1953, Kore. 25. Amerikan Tümeni'nin gazetesinde Türk askerlerinin köşesinden bir fıkra: Kremlin'i bit basar, Stalin çareyi ihtiyar bir köylüye sorar. Köylü: “Bitleri kolektif hale getirin, çoğu ölecek, geri kalanları da kaçacaktır”")
manset("1953.3.23", "1953.6.1", HER, "23 Mart 1953, Cenevre. Batı Anadolu'daki depremden sonra Kızılhaç Dernekleri Birliği dünyadan çadır ve ilaç istedi. Çağrıya göre on beş bin kişi kar ve yağmurda açık araziye kaçtı.")
manset("1953.6.1", "1954.6.1", HER, "1953. Yönetmen Şakir Sırmalı, “Bizim Sansür Sistemi” yazısında: “himayesiz filmciliğimiz, tepesinde başıboş bırakılmış bu sansürden tirtir titremeğe başladı.”")
manset("1953.10.12", "1954.3.1", KORE, "12 Ekim 1953, Time: Kore'ye giden ilk Türk birliğinde her yer için altı gönüllü başvurdu.")
manset("1953.10.12", "1954.3.1", NATO + _nb("t45_sovyet_anlasma"), "12 Ekim 1953, Time. Dergi Türklerin ağzından bir söz aktarıyor: Moskofun İstanbul'a gelebilmesinin tek yolu Şark Ekspresi'ne bilet almaktır.")
manset("1955.1.1", "1956.1.1", HER, "1955. Nurullah Ataç, kendisine “gıyabî” sözüyle ithaflı kitap yollayan bir okura: “Size şunu da söyleyeyim: Ben bağnazım (mutaassıbım). Dil alanında bağnazım.”")
manset("1955.2.1", "1955.9.1", HER, "Şubat 1955, Türk Dili. Agâh Sırrı Levend, dile gereksiz yere sokulan yabancı kelimeler için: “Bu gibi kelimeler günün birinde bir devrim hamlesiyle dilden atılır.”")
manset("1955.4.1", "1956.4.1", HER, "1955, Hisar dergisinin Edebiyat Günü. Şair Mehmet Çınarlı: “Hisar gibi bir dergi insana ne şöhret getirir ne de para.” Dergiyi karda kışta bayi bayi kendileri dağıtıyor.")
manset("1955.6.1", "1956.6.1", HER, "1955. Yaşar Kemal'in Cumhuriyet'te çıkan orman röportajları “Yanan Ormanlarda 50 Gün” adıyla kitap oldu. Türkiye Ormancılar Cemiyeti'nin önsözünden: “Asıl mühimi yazarın orman dertlerini kendine dert edinmiş olmasıdır.”")
manset("1955.10.18", "1956.3.1", HER + SANSURSUZ, "18 Ekim 1955, Tan. Selami İzzet Sedes: “Benim için gerçek tiyatro hayattır! Alelumum hayat. Hudut, ırk, mezhep, din tefrik edilmeksizin hayat.”")
manset("1956.9.1", "1957.3.1", HER, "Eylül 1956, Türk Yurdu. Profesör Mehmet Kaplan dil tartışmasında: “Ben o yazımda… dilin normal değişmesine değil bu ‘sistemci hareketin’ aleyhinde bulundum…”")
manset("1956.9.15", "1956.10.28", HER + "country_exists = EGY\n", "15 Eylül 1956, Mısır. Cemal Abdünnâsır: İngiltere ile Fransa, Süveyş Kanalı sanki Fransa'nın ya da İngiltere'nin bir parçasıymış gibi Mısır onu gasbetti dediler.")
manset("1956.10.26", "1956.11.5", HER + _nb("t45_sovyet_anlasma"), "26 Ekim 1956, Hürriyet'in manşeti: “Macaristan’da Hürriyet Kanla Boğuldu”. Ertesi gün Cumhuriyet: “Macar İhtilali Kan ve Ateş İçinde Yayılıyor”")
manset("1956.11.6", "1957.1.1", HER + _nb("t45_sovyet_anlasma"), "6 Kasım 1956, Cumhuriyet'in manşeti: “Demirperde Kan ve Ateş İçindeki Macaristan’ın Üstüne Tekrar Kapandı”")
manset("1956.11.19", "1957.2.1", HER, "19 Kasım 1956, Sports Illustrated, Melbourne Olimpiyatı öncesi: bugün dünyanın en iyi ağır siklet güreşçisi, soyadı kaplan demek olan genç Türk Hamit Kaplan'dır.")
manset("1957.1.16", "1957.8.1", HER + SANSURSUZ, "Ocak 1957. Eleştirmen Yılmaz Gruda, Kamelyalı Kadın filmi üzerine: “Tek kelime ile: yıkılıyoruz”")
manset("1957.1.1", "1957.6.1", HER, "Ocak 1957. İstanbul İşçi Sendikaları Birliği'nin açıklamasında komünizm: “bir içtimai müsavat (sosyal eşitlik) ideolojisi değil emperyazlizmin ta kendisi”")
manset("1957.4.11", "1957.8.1", HER + KIBRIS + "country_exists = ENG\n", "11 Nisan 1957, Londra. İngiltere Adalet Bakanı Lord Kilmuir: hükümet, Başpiskopos Makarios'u Kıbrıs halkının görüşünün tek temsilcisi olarak kabul etmeye hazır değildir.")
manset("1957.4.22", "1957.9.1", HER + KIBRIS, "22 Nisan 1957, The Press. Keith Renshaw'ın Makarios portresinden: İngilizlerin siyasetle dini ayrı tutma fikrinin Kıbrıs'ta bir anlamı yoktur.")
manset("1957.5.17", "1958.1.1", HER, "1957. Nurullah Ataç 17 Mayıs'ta öldü. Hasan Âli Yücel ardından yazdı: “hangi sürede neyi ileri sürmüşse inandığı odur.”")
manset("1957.9.1", "1958.2.1", HER + SANSURSUZ, "1 Eylül 1957, Pazar Postası. Özdemir Nutku: “…bıkmadan usanmadan bu formüle sarılıp karagöz motifleriyle bütün yeni oyunları sahneye koymak bizi yeknesaklığa götürmeyecek midir?”")
manset("1958.1.1", "1959.1.1", HER, "1958. Dilci Talat Tekin, Türk Dili üzerine: “çimmek ve tüm de boş yere yazı diline sokulmak istenmiştir.” Yüzmek ve bütün zaten Türkçe, diyor.")
manset("1958.3.1", "1959.3.1", HER, "1958. Peyami Safa dil yazılarında: “Milletler arasında zaruri kültür mübadeleleri neticesinde her dil yabancı dillerden kelime almıştır. Her dil mürekkeptir.”")
manset("1958.2.21", "1958.6.1", _DEM + CUNTASIZ + "country_exists = SOV\n", "21 Şubat 1958, Meclis. Hikmet Bayur: “Sputniklerin fırlatılışı Rusların da hiç olmazsa bâzı sahalarda çok ileri olduğunu göstermiş bulunmaktadır.”")
manset("1958.4.29", "1958.9.1", HER, "29 Nisan 1958, gazeteler: “İstanbul'a işsiz akınının önlenmesine çalışılıyor”")
manset("1958.6.20", "1958.10.1", HER + KIBRIS + "country_exists = GRE\n", "Haziran 1958, Atina. Kral Pavlos parlamentoyu açarken: Yunanistan, Kıbrıslılar için kendi kaderini tayin hakkını istemekten vazgeçmeyecektir.")
manset("1958.9.1", "1959.3.1", HER, "Eylül 1958, Türk Dili. Agâh Sırrı Levend: “Arap harflerini liselerde öğretmek, Osmanlıcayı ders olarak programlara almak da -zararı bir yana- faydasızdır”")
manset("1959.3.5", "1959.12.1", HER, "Hürriyet'in başlığı: “Taşradan İstanbul'a her yıl yirmi bin hizmetçi geliyor”")
manset("1960.3.1", "1961.3.1", HER, "1960. Ömer Asım Aksoy, Ataç üzerine: “Ataç, en geniş anlamiyle arıtıcı idi.”")
manset("1960.11.19", "1961.4.1", _NKOM + _NFAS, "19 Kasım 1960, The Press. Gezgin Imogen Tallents iki ciple, kızıl toz içinde Ankara'dan Hitit başkentine gitti: yollar o kadar kötü ki otomobil işe yaramıyor. Bir cümlesi daha: Türkiye bir tezatlar ülkesidir.")


# ================================================================ Parti 08 (arastirma/beyanat/24-beyanat-08): boş kalan aylar, 1955-56, 1957-58, 1960-61
# 1960-61 sözleri cunta olsa da olmasa da gelir (HER2). Atlananlar: B8-14 [R]; B8-01, 02 olay 2760'ın bağlamında; B8-27, 37 bağlamda.
HER2 = _NKOM + _NFAS
DAR = HER + "OR = {\n\tcheck_variable = { t45_hard > 34 }\n\tcheck_variable = { t45_borc > 29 }\n}\n"
AKBABA = "Saygılı, Konar, Akbaba dergisi ve 1950'ler, Akademik Tarih ve Düşünce Dergisi 8/2"
ASCI = "E. Aşcı, Akis Dergisine Göre Üniversite Gençliğinin Meseleleri (1954-1967)"
GENEL = "M. G. Genel, Almanya'ya Giden İlk Türk İşçi Göçünün Türk Basınındaki İzdüşümü"
SARAC = "M. H. Koçak, A. Çelik, Saraçhane Mitingi, Çalışma ve Toplum 2016/49"
BOY = "A. Boy, Kıbrıs Olaylarının 1958 Yılında Basına Yansımaları, Turkish Studies 13/16"

beyanat(2760, "Elli Yıl, Beş Yıl", "dis", "1955.10.24", "1956.3.15", DAR,
        "24 Ekim 1955, Time. Yazının başlığı “Dardaki Dost”. Kahvenin neredeyse bulunmadığını, bir işçinin bir çift ayakkabı için üç gün çalıştığını, fabrikaların boya ve yün bulamadığı için kapandığını yazıyor. Adı verilmeyen bir Amerikalı yetkili Ankara için şunu söylemiş:",
        "Elli yılın ilerlemesini beş yıla sıkıştırmaya çalıştılar.", "",
        [("Haklı. Yatırımlar sıraya konsun.", borc(-2) + gecim(1) + pp(-25), 6),
         ("Elli yıl bekleyecek vaktimiz yok.", borc(2) + pp(10), 6)], "A Friend in Trouble, Time, 24 Ekim 1955", ceviri=True)
beyanat(2761, "Sabah Şerifleriniz", "gazete", "1955.12.8", "1956.4.15", DAR + SANSURSUZ,
        "8 Aralık 1955, Akbaba. Yusuf Ziya Ortaç'ın başyazısının adı “Sabah Şerifleriniz Hayır Olsun!”. Okura soruyor:",
        "Gözlerinizi açınca ne gördünüz? Altın doksan altı kağıt!... Zeytin dört yüz elli kuruş!..", "",
        [("Mizahçı haklı çıkmasın: narh ve denetim.", gecim(-2) + kurum(-1) + pp(-15), 6),
         ("Gülmek serbest. Fiyat da.", gecim(1), 5)], AKBABA)
beyanat(2762, "Yirmi Lira Kitaba", "gazete", "1956.1.1", "1956.8.1", HER,
        "Ocak 1956, Akis. Dergi öğrenci yurtlarını gezdi. Burslu öğrencinin parasının Ankara'da yirmi, İstanbul'da yirmi beş lirası yurda gidiyor; yemek çıkınca kitaba yirmi lira kalıyor. Yurtlar için yazılan cümle:",
        "Havalandırılmamış, temizlenmemiş, silinmemiş, bir nizama konulmamış yurtların bugünkü hali", "",
        [("Yurt yapımına ödenek.", borc(2) + ist(0.01) + pp(-15), 7),
         ("Burs artsın, yurdu öğrenci seçsin.", borc(1) + pp(-10), 5),
         ("Sırası değil.", "", 3)], ASCI)
beyanat(2763, "Şam'da Bir Başlık", "dis", "1957.11.30", "1958.3.15", HER + "country_exists = SYR\n" + _nb("t45_suriye_ticareti"),
        "30 Kasım 1957, Şam. Filistin'in taksiminin yıldönümü; okullar tatil, meydanda miting var. Barada gazetesinin başlığı:",
        "Hatayımız’dan acı hatıralar, İskenderun ve Filistin’in geri alınması bize kuvvet bahşeder", "",
        [("Şam'a nota.", sov(1) + itibar(-1) + pp(10), 5),
         ("Gazete başlığına nota verilmez.", itibar(1), 7)], "Korkmaz, Türkiye-Suriye ilişkileri üzerine makale")
beyanat(2764, "Münazara", "kongre", "1958.1.1", "1958.7.1", HER + SANSURSUZ,
        "Ankara Üniversitesi'nde münazara var; salonu hukuk öğrencileri kazandı. Tezlerinden bir cümle gazetelere geçti:",
        "Göklerde güdümlü mermilerin dolaştığı bir devirde, 1957 yılının son günlerinde biz hâlâ düşünmeyen kafaların acısını çeken bir milletiz.",
        "Bir cümle daha: “Türkiye, Yul Bryner için kafasını kazıtan veya saçlarını Audrey Hepburn'a benzetmeye çalışan bir gençlik istemiyor.”",
        [("Gençler konuşsun. Salon açık kalsın.", rejim(0.01) + kurum(1), 7),
         ("Rektörlük münazara konularını görsün.", rejim(-0.02) + kurum(-2) + pp(5), 3)], ASCI)
beyanat(2765, "İnsafına Bırakmak", "basin", "1958.1.28", "1958.5.1", HER + KIBRIS,
        "Ocak 1958 sonu, Ankara. Kıbrıs'ta İngiliz askeriyle çatışmada yedi Kıbrıslı Türk öldü. Meclis'te iki taraf da üç dakika ayakta sustu. Dr. Fazıl Küçük Ankara'da; Time'a göre şunu söyledi:",
        "Kıbrıs Türklerini Yunan hükümetinin insafına bırakmak, ölümleri demek olur.", "",
        [("Londra'ya sert nota, Ada'ya yardım.", bati(-2) + sd(0.02) + pp(-10), 7),
         ("Yas tutulur, masa devrilmez.", bati(1) + sd(-0.01), 5)], "Cyprus: Worst Yet, Time, 10 Şubat 1958", ceviri=True)
beyanat(2766, "Şafak", "dis", "1958.2.10", "1958.5.15", HER + "country_exists = EGY\ncountry_exists = IRQ\n",
        "Şubat 1958, Kahire. Mısır ile Suriye tek devlet oldu: Birleşik Arap Cumhuriyeti. Cemal Abdünnâsır Meclis'te konuştu:",
        "Bugün yeni ve şanlı bir şafağı yaşıyoruz; birliğimizin şafağı nihayet söktü.",
        "Bağdat'tan Nuri Said'in cevabı: “Ülkelerden biri silinince buna birlik denmez.” Ankara'da Akis'in başlığı: “İki iken bir oldu”.",
        [("Yeni devlet tanınsın. Komşu komşudur.", itibar(2) + bati(-1), 7),
         ("Bağdat'la birlikte dur, tanımayı geciktir.", bati(2) + sov(2) + itibar(-1), 5)], "The Middle East: Sunrise in Cairo, Time, 17 Şubat 1958; M. Kasapsaraçoğlu, DEÜ SBE Dergisi 22/3", ceviri=True)
beyanat(2767, "Uykularından Uyandıkları Vakit", "beyanname", "1958.4.2", "1958.7.1", HER + KIBRIS,
        "2 Nisan 1958, Kıbrıs. EOKA'nın kuruluş yıldönümünde Ada'da Grivas imzalı bir mektup dağıtıldı. Cumhuriyet'in aktardığı cümle:",
        "Uykularından uyandıkları vakit çok geç olacak",
        "Üç hafta sonra aynı gazetenin başlığı: “Kıbrıs’ın Taksimine Doğru Mühim Bir Adım Atılıyor”. Ada'da ayrı Türk belediyeleri kuruluyor.",
        [("Belediyelere para ve memur gönder.", borc(1) + sd(0.01) + bati(-1), 7),
         ("Londra'yla konuş: önce silahlar sussun.", bati(2) + pp(-10), 5)], BOY, gun=4)
beyanat(2768, "Beş Romancı", "kitap", "1960.2.1", "1961.6.1", HER2 + SANSURSUZ,
        "Beş romancı bir masada köy romanını tartıştı; konuşma kitap oldu. Fakir Baykurt: ‘Adeta köy romanı yazmaya mahkûmum. İstesem de şehir romanı yazamam.’ Orhan Kemal: ‘Ben ilk önce “köy romanı” diye bir şey okumadım.’ Talip Apaydın: ‘Her köyü yaşayan, köy romancısı değildir.’ Kemal Tahir işi başa aldı: ‘Roman, cemiyetin umumî değişmelerinden çıkmış. Ondan evvel roman yok.’ Son sözü Mahmut Makal söyledi:",
        "Köyü yaşamış olmak şart değil, iyi niyetli bir insan olmak şart.", "",
        [("Kitap köy okullarının kitaplığına girsin.", ist(0.01) + pp(-10), 6),
         ("Roman romancının işi.", "", 6)], "Beş Romancı Tartışıyor, Düşün Yayınevi, 1960; aktaran D. Hızlan, Hürriyet, 15 Ekim 2020")
beyanat(2769, "Léopoldville", "dis", "1960.6.30", "1960.10.15", HER2,
        "30 Haziran 1960, Léopoldville. Belçika Kongosu bağımsız oldu. Törende Başbakan Patrice Lumumba, Belçika Kralı'nın önünde konuştu:",
        "Siyah adamın özgürlük içinde çalışınca neler yapabileceğini dünyaya göstereceğiz.",
        "İstediği barışı da tarif etti: “Tüfeklerin ve süngülerin barışı değil, insanların yüreğinden gelen barış.”",
        [("Yeni devleti hemen tanı, elçi gönder.", itibar(2) + bati(-1), 7),
         ("Brüksel ne diyorsa o: bekle.", bati(1) + itibar(-1), 4)], "Lumumba'nın 30 Haziran 1960 konuşması", ceviri=True, gun=3)
beyanat(2770, "Milletler Ailesi", "dis", "1960.8.16", "1960.11.15", HER2 + _b("t45_kibris_formul") + "country_exists = USA\n",
        "16 Ağustos 1960. Kıbrıs Cumhuriyeti ilan edildi. Amerikan Başkanı Eisenhower, Cumhurbaşkanı Makarios'a bir mesaj yolladı; Cumhurbaşkanı Yardımcısı Küçük'ün payını da andı:",
        "Bağımsız ve demokratik Kıbrıs Cumhuriyeti'ne milletler ailesine hoş geldin diyoruz.", "",
        [("Lefkoşa'ya ilk büyükelçi hemen gitsin.", itibar(1) + bati(1) + pp(-10), 7),
         ("Kutla, ama Ada'daki alayın kışlasını da bitir.", sd(0.01) + borc(1), 6)], "Eisenhower'ın Makarios'a mesajı, 16 Ağustos 1960, The American Presidency Project", ceviri=True, gun=3)
beyanat(2771, "Ayda Üç Yüz", "gazete", "1960.10.25", "1961.6.1", HER2,
        "25 Ekim 1960, Cumhuriyet. Pasaport işleri yüzünden ayda ancak yüz kırk kişinin gidebildiği yazılıyor. Haberin başlığı:",
        "Batı Almanya ayda 300 Türk işçisi istiyor",
        "Birkaç ay sonra Milliyet'in başlığı: “Türk İşçisi Almanya’da ARANIYOR, FAKAT….”",
        [("Pasaport kolaylaşsın, gitmek isteyen gitsin.", gecim(-2) + kurum(1) + pp(-10), 7),
         ("Devlet eliyle, anlaşmayla, sırayla.", gecim(-1) + kurum(2) + pp(-20), 6),
         ("Usta işçi lazım. Kapı dar kalsın.", gecim(1), 3)], GENEL)
beyanat(2772, "Kırk Sekiz Yıl Sonra", "dis", "1960.12.2", "1961.9.1", HER2,
        "2 Aralık 1960, The Spectator. Yaşlı İngiliz gezgin M. Philips Price, kırk sekiz yıl önce at sırtında geçtiği Erzincan, Gümüşhane ve Trabzon yolunu bu kez köy otobüsüyle gitti. Otobüs bir günde üç kez bozuldu. Köylülerin gübreyi tarlaya vermek yerine yaktığını yazıyor; nüfus için de şunu:",
        "Bu iş on yıl içinde ele alınmazsa sonu kıtlık olur.",
        "Bir cümlesi de kendine: “Herkes çok nazikti ama bana Merihli gibi bakıyorlardı.”",
        [("Doğu'ya kömür ve gübre: tezek tarlaya dönsün.", borc(2) + gecim(-2) + pp(-20), 7),
         ("Gezgin yazar, köylü bilir.", "", 4)], "M. Philips Price, The Spectator, 2 Aralık 1960", ceviri=True)
beyanat(2773, "Sorma", "radyo", "1961.1.20", "1961.4.15", HER2 + "country_exists = USA\n",
        "20 Ocak 1961, Washington. Amerika'nın yeni başkanı John F. Kennedy göreve başladı. Konuşmasından bir cümle bütün ajanslarda:",
        "Ülken senin için ne yapabilir diye sorma; sen ülken için ne yapabilirsin, onu sor.", "",
        [("Yeni başkana tebrik; yardım dosyası da yenilensin.", bati(2) + itibar(-1), 7),
         ("Tebrik yeter.", bati(1), 5)], "Kennedy'nin göreve başlama konuşması, 20 Ocak 1961", ceviri=True, gun=2)
beyanat(2774, "Bugün Değilse", "kongre", "1961.3.25", "1961.8.15", HER2 + _nb("t45_grev_erken"),
        "25 Mart 1961, İstanbul. İşçiler bir salonda toplandı; konu grev hakkı. Sendikacı Mustafa Şahin kürsüde, sözleri alkışlandı:",
        "Haklarımızı bugün tahakkuk ettiremezsek bir daha asla ettiremeyiz", "",
        [("Sendikacılar Ankara'ya çağrılsın.", kurum(2) + pp(-15), 7),
         ("Toplantı serbest, söz yok.", "", 5)], SARAC, gun=2)
beyanat(2775, "Binbaşı Gagarin", "dis", "1961.4.12", "1961.7.1", HER2 + "country_exists = SOV\n",
        "12 Nisan 1961, Moskova. TASS ajansı bir uçuşu duyurdu; bu kez uydunun içinde bir insan var:",
        "Vostok'un pilotu Sovyet vatandaşı Binbaşı Yuri Alekseyeviç Gagarin'dir.",
        "Amerikalı astronot Virgil Grissom haberi duyunca şunu söyledi: “İlk biz olamadığımız için üzgünüm elbette.”",
        [("Moskova'ya tebrik telgrafı.", sov(-2) + itibar(1), 6),
         ("Üniversitelere fizik ve makine kürsüsü.", borc(2) + ist(0.01) + pp(-15), 6),
         ("Gökyüzü onların olsun.", "", 3)], "TASS bildirisi ve o günkü ajans haberleri, BTA dosyası", ceviri=True, gun=2)
beyanat(2776, "Berlin", "radyo", "1961.7.25", "1961.10.15", HER2 + "country_exists = USA\ncountry_exists = SOV\n",
        "25 Temmuz 1961. Berlin yüzünden Moskova ile Washington karşı karşıya. Kennedy televizyonda konuştu. Amerika'nın şehirden nasıl çıkarılamayacağını iki kelimeyle söyledi:",
        "Berlin'den, ne yavaş yavaş ne de zorla", "",
        [("Müttefikin yanındayız: bildiri yayımlansın.", bati(2) + sov(2), 7),
         ("Berlin uzak. Ordu alarma geçmesin.", bati(-1) + sov(-1), 5)], "FRUS 1961-63, XIV, belge 81. Kaynakta yalnız bu parça tırnak içindedir", ceviri=True, gun=3)
beyanat(2777, "İzin Yok", "gazete", "1961.8.9", "1962.1.1", HER2,
        "1961 yazı. Almanya'ya gitmek isteyenlerin kuyruğu uzuyor; gazeteler iki yandan yazıyor. Haziranda Akşam'ın başlığı “Almanya siyaset yapan işçi almıyor” idi. 9 Ağustos'ta aynı gazete:",
        "Türk sanayisinin muhtaç olduğu işçiye izin yok", "",
        [("Kalifiye işçi kalsın, vasıfsız gidebilir.", gecim(-1) + kurum(1), 7),
         ("Kimseye yasak yok.", gecim(-2) + borc(-1) + pp(-10), 5)], GENEL)
beyanat(2778, "İlk Yıldönümü", "dis", "1961.8.26", "1961.12.15", HER2 + _b("t45_kibris_formul"),
        "26 Ağustos 1961. Kıbrıs Cumhuriyeti bir yaşında; resmî kutlama yapılmadı. Yeni Zelanda'da çıkan The Press uzaktan şunu yazdı:",
        "Bağımsızlık anlaşması Rumlarla Türkler arasındaki husumeti keskinleştirdi.", "",
        [("Garantör olarak iki toplumu Ankara'ya çağır.", itibar(2) + bati(1) + pp(-15), 6),
         ("Ada'daki Türk toplumuna bütçe desteği.", borc(1) + sd(0.01), 6)], PRESS, ceviri=True)

manset("1955.12.8", "1956.3.1", HER + SANSURSUZ, "8 Aralık 1955, Akbaba'da bir karikatürün yazısı: “Bir Mebus, Ayda 4000 Lira İle Yaşayamadığını Söyledi. İmdaaat!.. Ölüyoruuum!”")
manset("1955.12.29", "1956.3.1", HER, "29 Aralık 1955, Akbaba. Karikatürde Noel Baba yeni apartmanlara bakıyor: “O Kadar Çok Yapmışlar ki, Hangisine Gireceğimi Şaşırdım!”")
manset("1957.12.16", "1958.3.1", NATO + "country_exists = USA\n", "16 Aralık 1957, Paris. NATO'da ilk kez hükümet başkanları toplandı. Eisenhower açış konuşmasında: bu toplantı NATO tarihinde eşsizdir.")
manset("1958.1.9", "1958.6.1", HER, "9 Ocak 1958, Akbaba. Yusuf Ziya Ortaç, “İstanbul Köyü” yazısında: “Vapura, tramvaya, tünele bile saygıyla binen o efendiler neslini, şimdi Beyoğlu kaldırımlarında matrak geçenler tanımaz”")
manset("1960.12.2", "1961.5.1", HER2, "2 Aralık 1960, The Spectator. M. Philips Price Doğu'dan yazıyor: köylüler hayvan gübresini toprağa vereceklerine yakacak diye yakıyorlar.")
manset("1961.6.20", "1961.9.1", HER2, "20 Haziran 1961, Akşam'ın başlığı: “Almanya siyaset yapan işçi almıyor”")
manset("1961.10.30", "1962.2.1", HER2, "30 Ekim 1961, Demokrat İzmir'de bir ilan: “ALMANYA’DA çalışmak isteyenlere malûmat verilir, yol gösterilir.”")
manset("1961.12.16", "1962.3.1", HER2, "16 Aralık 1961, Milliyet'in başlığı: “İş aramak için Almanya’ya giden Türkler Güç durumda”")
manset("1961.12.31", "1962.3.1", HER2 + _nb("t45_grev_erken"), "31 Aralık 1961, Saraçhane. Eski sendikacı Üzeyir Kuran, “Üzeyir Baba”: “Güneş yere düşebilir fakat işçi artık bu memlekette ezilmeyecektir”")
manset("1961.12.31", "1962.3.1", HER2 + _nb("t45_grev_erken"), "31 Aralık 1961, Saraçhane. Maden-İş başkanı Kemal Türkler: “En mühim hürriyet iktisadi hürriyettir.” Bahir Ersoy: “Biz iktisadi ve ekonomik grev istiyoruz, siyasi grevi reddediyoruz.”")


# Meclis tutanaklarından satırlar (arastirma/tutanak/bulgu: T45-07, T46-06, T46-12). Doğrulanmamış söz dolaylı verildi.
manset("1945.8.15", "1945.11.1", CHP, "15 Ağustos 1945, Meclis. Tarım Bakanı Hatipoğlu, suçlusu bulunan 78 orman yangınının dökümünü verdi: 26'sı ormanda yakılan ateş, 16'sı sigara, 15'i tarla açmak, 12'si çoban ateşi, 5'i kömür ocağı, 2'si lokomotif kıvılcımı.")
manset("1946.12.16", "1947.2.15", CHP, "16 Aralık 1946, Meclis. Üniversite bütçesinde Rize mebusu Dr. Dilemre, İstanbul'a dağılmış fakülte ve hastaneleri anlatırken şehrin ortasını tarif etti: “Bunun topoğrafik merkezi Kızkulesidir, doğrusu budur.”")
manset("1946.12.23", "1947.2.20", CHP, "23 Aralık 1946, Meclis. Millî Eğitim bütçesinde Çanakkale mebusu Nurettin Ünen, ipek böceği yetiştirmek için kurs açıldığını hatırlattı; çocuk yetiştirmek için de kurs açılmasını istedi.")

# Tutanak, ikinci parti (T48-04, T48-02, T48-11)
manset("1948.2.16", "1948.4.15", CHP, "16 Şubat 1948, Meclis. Atatürk'ün kız kardeşi Makbule Atadan'a hayatı boyunca bin lira aylık bağlandı; üç yüz lira önerisi kabul edilmedi. Giresun mebusu Ahmed Ulus bir kayıt istedi: “Bayan Makbule Atadan evlendiği takdirde bu para kesilir.” Öneri gülüşmelerle karşılandı, oya konmadı.")
manset("1948.1.12", "1948.3.10", CHP, "12 Ocak 1948, Meclis. Bingöl mebusu Düşünsel, at yarışlarında müşterek bahiste parasını kaybedip sefalete düşenleri sordu. İçişleri Bakanı, at neslinin ıslahı için bahisli yarışın gerekli olduğunu, denetim getiren bir kanunun hazırlandığını bildirdi.")
manset("1948.6.18", "1948.8.15", CHP, "18 Haziran 1948, Meclis. Güvenoyu görüşmesinde Siirt mebusu Ali Rıza Esen genç bakanların tahsilini ve yaşlarını tek tek saydı; salon “sadede” diye bağırdı. Cevabı: “Burada Sinan Tekelioğlu'nun safsatasını dinlersiniz de beni dinlemezsiniz...”")

# Tutanak, üçüncü parti (T49-08, T49-15)
manset("1949.2.2", "1949.4.1", CHP + _nb("t45_mc_iskele"), "2 Şubat 1949, Meclis. Çanakkale mebusu Nurettin Ünen iskeleyi yine sordu: söz veren bakanlar değişti, iskele de “suya düştü”. Keşif bedeli bir buçuk milyon lira. Bütün kıyıların iskele ihtiyacı 45 milyon, yıllık ödenek 300 bin. (Gülüşmeler.)")
manset("1949.3.14", "1949.5.10", DPM, "14 Mart 1949, Meclis. Mebus ödeneğine bir yıl önce yapılan zammın geri alınması teklif edildi. Denizli mebusu Reşad Aydınlı: “Milletvekilleri ödenekleri çok olursa, ihtiras da o nispette artar” (Gülüşmeler.) Teklif reddedildi.")

# Tutanak, dördüncü parti (T50-02, T52-08, T52-06)
manset("1950.12.11", "1951.3.1", DPH, "11 Aralık 1950, Meclis. Başkan, grubu olmayan mebusun söz için sıra beklemesi gerektiğini anlattı. Sıralardan ses geldi: “O da Bölükbaşı.” (Gülüşmeler.) Bölükbaşı, aynı Başkan'ın hükümet programında kendisine herkesten önce söz verdiğini hatırlattı.")
manset("1952.5.9", "1952.7.10", DPH, "9 Mayıs 1952, Meclis. Osman Bölükbaşı saatlerdir kürsüde. Zonguldak mebusu Suat Başol, yerinden: “Bölükbaşı, bırak artık Kandil aşkına.” (Gülüşmeler.)")
manset("1952.5.30", "1952.8.1", DPH, "30 Mayıs 1952, Meclis. Resmî ilan görüşmesinde Osman Bölükbaşı: “Deveye boynun eğri demişler de, mirim benim nerem doğru demiş.”")

# Tutanak, beşinci parti (T49-39, T49-38)
manset("1949.5.2", "1949.7.1", CHP, "2 Mayıs 1949, Meclis. Tıp Fakültesi binasının projesi eksiltmeye çıkarıldı: en ucuz teklifi veren çizecek. Rize mebusu Dr. Fahri Kurtuluş, mimar Vietti Violi'nin mektubunu kürsüde okudu: “Bir proje patates değildir ki, eksiltmeye konsun.”")
manset("1949.6.10", "1949.8.10", CHP, "10 Haziran 1949, Meclis. Tekke kanununa ek fıkra görüşülüyor. Seyhan mebusu Yüregir listeyi okurken Sinan Tekelioğlu yerinden sordu: “Masonluk var mı? Onu da oraya koyalım.” Cevap: Hayır, masonluk yok.")

bitir()
