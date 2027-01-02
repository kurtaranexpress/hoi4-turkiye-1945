"""Siyasal beyanatlar: dönemin birebir, kaynaklı sözleri üç katmanda oyuna girer.

BÜYÜK  : tam olay. Oyuncu cevap verir, susturur, cevabı başkasına bırakır ya da kendi beyanatını verir; her yolun sonucu vardır.
ORTA   : bir ya da iki seçenekli kısa olay.
MANŞET : olay açmaz, oyunu durdurmaz. "Günün Gazetesi" karar başlığında son üç manşet okunur.

Kurallar: söz birebir alıntıdır ve kaynağı notta yazar (derleme: arastirma/ klasöründeki beyanat dosyaları). Her beyanat, sözün söylenebildiği
gidişata bağlıdır (hükümet, bayrak, gösterge); koşul tutmuyorsa hiç gelmez. Alternatif gidişatta gerçek kişiye söz uydurulmaz.
Olaylar ortak t45_ara aralığına ve kendi t45_byn_ara aralığına (90 gün) uyar; manşetler ayda en çok bir tane düşer.
Kimlikler 2500-2799. icerik.milli'den önce içe aktarılır.
"""
import dsl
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
BYN_ARA = "set_country_flag = { flag = t45_byn_ara days = 90 value = 1 }\n"
MANSET = []   # (sıra no, metin)


def _pencere(bas, son): return f"date > {bas}\ndate < {son}\n"


def beyanat(no, ad, yer, bas, son, kosul_, giris, alinti, baglam, secenek, kaynak, resim=None, ceviri=False, gun=None):
    """Tam ya da kısa olay. giris: kim, nerede, ne zaman (anlatıcı). alinti: birebir söz, tırnaksız verilir. kaynak: notta görünür."""
    assert 1 <= len(secenek) <= 4, no
    assert "“" not in alinti and '"' not in alinti, no
    govde = giris + PR + "“" + alinti + "”" + (PR + baglam if baglam else "")
    O(f"t45.{no}", ad, govde, secenek, resim or YER[yer][1], {"n": f"{YER[yer][0]}. " + ("Sözün aslı İngilizcedir, çeviridir. " if ceviri else "Söz birebirdir. ") + f"Kaynak: {kaynak}"})
    k = _pencere(bas, son) + kosul_ + _nb("t45_ara") + _nb("t45_byn_ara") + _nb(f"t45_byn_{no}")
    S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n\tset_country_flag = t45_byn_{no}\n\t{ARA.strip()}\n\t{BYN_ARA.strip()}\n\tcountry_event = {{ id = t45.{no} days = {gun or 1} random_days = {3 if gun else 8} }}\n}}")


def manset(bas, son, kosul_, metin):
    """Olay açmayan gazete satırı. metin tek paragraf: tarih ve yer, sonra birebir söz ya da haber."""
    n = len(MANSET) + 1
    loc(f"t45_ms_{n}", "\\n\\n§Y•§! " + metin)
    MANSET.append(n)
    k = _pencere(bas, son) + kosul_ + _nb("t45_ms_ay") + _nb(f"t45_ms_g{n}")
    S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n\tset_country_flag = t45_ms_g{n}\n\tset_country_flag = {{ flag = t45_ms_ay days = 25 value = 1 }}\n"
               f"\tset_variable = {{ t45_ms3 = t45_ms2 }}\n\tset_variable = {{ t45_ms2 = t45_ms1 }}\n\tset_variable = {{ t45_ms1 = {n} }}\n}}")


def bitir():
    """Manşet başlığını ve seçici metinleri yazar; bütün beyanatlar tanımlandıktan sonra çağrılır."""
    if not MANSET: return
    loc("t45_ms_bos", "")
    kategori("t45_gazete", "Günün Gazetesi", "Ankara'ya gelen gazetelerin son manşetleri. Okumak için durman gerekmez; cevap gerektiren söz ayrıca önüne gelir."
             "[Root.GetT45Manset1][Root.GetT45Manset2][Root.GetT45Manset3]", "generic_political_actions", 40)
    s = ""
    for i in (1, 2, 3):
        s += f"defined_text = {{\n\tname = GetT45Manset{i}\n" + "".join(
            f"\ttext = {{\n\t\ttrigger = {{ check_variable = {{ t45_ms{i} = {n} }} }}\n\t\tlocalization_key = t45_ms_{n}\n\t}}\n" for n in MANSET) + "\ttext = { localization_key = t45_ms_bos }\n}\n"
    yaz("common/scripted_localisation/t45_beyanat.txt", s)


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
        [("Sulh kararı Meclis'te de konuşulur. Görüşme aç.", rejim(0.06) + kurum(3) + pp(-40), 5),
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

manset("1960.5.27", "1960.8.1", _b("t45_cunta") + YENI_CUNTA, "27 Mayıs 1960, sabaha karşı, Ankara Radyosu. Kurmay Albay Alparslan Türkeş'in okuduğu bildiriden: “Türk Silahlı Kuvvetleri memleketin idaresini ele almıştır.”")
beyanat(2526, "“Hiçbir Şahsa veya Zümreye”", "radyo", "1960.5.27", "1960.9.1", _b("t45_cunta") + YENI_CUNTA,
        "27 Mayıs 1960, Ankara Radyosu. Kurmay Albay Alparslan Türkeş'in sabaha karşı okuduğu bildiride bir söz de vardı:",
        "Girişilmiş olan bu teşebbüs hiçbir şahsa veya zümreye karşı değildir.",
        "Söz havaya verildi. Tutulup tutulmayacağı bundan sonra verilecek kararlarda belli olacak.",
        [("Söz sözdür. Yargılama olağan mahkemede olsun.", kurum(6) + rejim(0.06) + subay(6) + pp(-60), 3),
         ("Bildiri o sabahın bildirisiydi.", kurum(-5) + rejim(-0.05) + pp(30), 8)], TEKIN)
beyanat(2527, "Elçiye Verilen Söz", "kulis", "1960.5.28", "1960.9.1", _b("t45_cunta") + YENI_CUNTA + _NKOM + "country_exists = USA\n",
        "28 Mayıs 1960, Genelkurmay. Amerikan Büyükelçisi Warren, tutuklu hükümet üyelerinin durumunu sordu. Elçinin raporuna göre Cemal Gürsel'in cevabı:",
        "Sizi temin ederim, kötü muamele olmadı ve olmayacak.", "",
        [("Söz elçiye verildi. Tutulsun.", bati(4) + kurum(3) + pp(-20), 6),
         ("Elçiye söylenen elçide kalır.", bati(-4) + kurum(-3) + pp(15), 5)], "FRUS 1958-60, X/2, belge 365", ceviri=True)
manset("1960.5.27", "1960.9.1", _b("t45_cunta") + YENI_CUNTA + _b("t45_natoda"), "27 Mayıs 1960, Ankara Radyosu. Bildirinin dış siyaset cümlesi: “Bütün ittifaklarımıza ve taahhütlerimize sadığız.”")


bitir()
