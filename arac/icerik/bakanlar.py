"""Bakanların işi: koltukta kimin oturduğu, memleketin her gün önüne gelen işlerin nasıl bittiğini belirler.

Ekran bir görev listesi değil, yetki devridir (koordinatör kararı, 2027-01-02): hiç açılmasa da memleket yürür, kimin oturduğu fark eder.
Dört parça, hepsi Bakanlar Kurulu penceresindedir (icerik/kabine.py, icerik/bakan_pencere.py):
- Öncelik: her koltuğun üç işi var, oyuncu birini seçer. Bakan yatkınsa hızlı, değilse ağır yürütür; dolunca bir eser bırakır. Oyuncu seçmezse bakan kendi seçer, yarı hızla yürütür.
- Küçük iş (kucuk=True): bakan kendi huyuna göre kapatır, olay çıkmaz. Oyuncu pencerede ne yaptığını okur.
- Dosya: yalnız gerçek bir tercihte ya da iki bakan çekişince masaya düşer, seyrek gelir. Oyuncu bakmazsa bakan kendi bildiğini yapar; araları açık değilse işi tam yapar.
  Tersini emretmek siyasi güç ister, iş yarım olur, araları açılır. Dosyanın tarafı olan öteki bakan da sonuca göre yakınlaşır ya da küser.
- Arası: iyiyse bakan istemediği emri de tam yapar; koparsa çekilir, koltuk boş kalır.
Başka dosyalar dosya(...) ile yeni iş tanımlar, dosya_ac(ad) ile bir olayın seçeneğinden masaya koyar, t45_huy_<huy> = yes ile bakanın huyuna bakar.
Kimlikler 7200-7399: 7200-7204 düzen, 7210-7369 dosya sonuçları (her dosyaya iki), 7370-7387 eserler. Sahneler kurgudur, kişi adı metne yazılmaz.
"""
import re
import dsl
from dsl import *
from icerik.temel import _b, _nb
from icerik.dert import vu, va
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC, PROT
from icerik.surec import kr, KAD
from icerik.komsu import bk, KOM
from icerik.koltuk import KOLTUK, ADAY, ACIK, GV

S = list(KOLTUK); V = "t45_mk_"
from icerik.tanidik import KUR as KURGU
EMIR, YON_BEDEL = 25, 15          # istemediği işi emretmenin ve önceliği değiştirmenin siyasi güç bedeli
SURE = 40                         # dosyanın masada durduğu gün
ARALIK = (("1947.1.1", 75), ("1950.6.1", 110), ("1970.1.1", 150))   # iki dosya arasındaki en az gün
KUCUK = (("1947.1.1", 35), ("1950.6.1", 50), ("1970.1.1", 70))      # bakanların kendi kapattığı iki iş arasındaki gün
GUVEN = 45                        # araları bunun üstündeyse bakan, kendisine bırakılan dosyayı tam kapatır
DONER = 1300                      # aynı dosya bu kadar gün sonra yeniden gelebilir
HIZ = (3, 5, 8)                    # ayda ilerleme: ayak sürüyen, görevini yapan, canla başla çalışan
KAT = (0.4, 1, 1.5)               # aylık etkinin çarpanı
def es(v, n): return f"check_variable = {{ var = {v} value = {n} compare = equals }}\n"
def ata(v, n): return f"set_variable = {{ {v} = {n} }}\n"
def art(v, n): return f"add_to_variable = {{ var = {v} value = {n} }}\n"
def ise(k, e, d=""): return "if = {\n\tlimit = {\n" + gir(k, 2) + "\n\t}\n" + gir(e) + "\n" + (f"\telse = {{\n{gir(d, 2)}\n\t}}\n" if d else "") + "}\n"
def veya(*k): return "OR = {\n" + gir("".join(k)) + "\n}\n"
def ve(*k): return "AND = {\n" + gir("".join(k)) + "\n}\n"
def degil(k): return "NOT = {\n" + gir(k) + "\n}\n"

# ---------------------------------------------------------------- Kısa etki yazımı: "kurum+2 pp-10 bk.gre+4 kr.ziraat+3 fab.343+1"
def _parca(t):
    for p in t.split():
        m = re.fullmatch(r"([a-z]+)(?:\.(\w+))?([+-]\d+)", p); assert m, p
        yield m[1], m[2], int(m[3])
def _iyi(t, n): return (n > 0) != (dsl.GOSTERGE[t][2] if t in dsl.GOSTERGE else t == "subay")
def _yari(a, n): return 0 if a in ("fab", "yol") else (1 if n > 0 else -1) * (abs(n) // 2 if a == "gecim" else max(1, abs(n) // 2))
def etki(t, yarim=False):
    """yarim: kazancın yarısı gelir, bedelin tamamı kalır."""
    r = ""
    for a, b, n in _parca(t):
        if yarim and _iyi(a, n):
            n = _yari(a, n)
            if not n: continue
        r += (dsl._g(a, n) if a in dsl.GOSTERGE else pp(n) if a == "pp" else ist(n / 100) if a == "ist" else sd(n / 100) if a == "sd" else subay(n) if a == "subay" else bk(b, n) if a == "bk" else kr(b, n) if a == "kr"
              else f"army_experience = {n}\n" if a == "xp" else bina(int(b), "industrial_complex", n) if a == "fab" else bina(int(b), "infrastructure", n))
    return r
def yazi(t, yarim=False):
    """Aynı etkinin pencere ipucundaki hâli."""
    r = []
    for a, b, n in _parca(t):
        if yarim and _iyi(a, n): n = _yari(a, n)
        if not n: continue
        c = "G" if _iyi(a, n) else "R"
        if a == "subay": r.append(f"Kışlada huzursuzluk §{c}{'artar' if n > 0 else 'azalır'}§!"); continue
        ad = (dsl.GOSTERGE[a][1] if a in dsl.GOSTERGE else KOM[b][1] + " Bakışı" if a == "bk" else KAD[b] if a == "kr" else {"pp": "Siyasi güç", "ist": "İstikrar", "sd": "Savaş desteği", "xp": "Kara deneyimi", "fab": "Sivil fabrika", "yol": "Altyapı"}[a])
        r.append(f"{ad}: §{c}{'%' if a in ('ist', 'sd') else ''}{n:+d}§!".replace("%+", "+%").replace("%-", "-%"))
    return "\\n".join(r)

# ---------------------------------------------------------------- Huylar: dış olaylar ve başka dosyalar bunlara bakar
HUY = {"moskova": ("dis", 3), "bati": ("dis", 2, 5, 6, 7), "komsu": ("dis", 1, 4), "sert": ("ic", 2, 5), "kanun": ("ic", 3, 4), "toprak": ("tarim", 1, 7), "pamuk": ("tarim", 2, 4), "plan": ("tarim", 3, 6),
       "yeni_ordu": ("kurmay", 2), "sinir": ("kurmay", 1, 3), "kisla": ("kurmay", 4, 5)}
TET = {f"t45_huy_{h}": veya(*(es(f"t45_kl_{s}", n) for n in N)) for h, (s, *N) in HUY.items()}

# ---------------------------------------------------------------- Öncelikler: (ad, ne olduğu, aylık etki, canla başla yürütenler, ayak sürüyenler, eser)
YON = {
 "bas": [
  ("Çarşıyı rahatlat", "Fiyat, kuyruk, maaş. Başbakan haftada bir gününü çarşıya ayırır.", "gecim-0.25 borc+0.15", (1, 3, 5), (2,),
   ("Fiyat Cetveli Duvarda", "Başbakanlığın koridorunda bir cetvel asılı: on iki şehirde ekmek, şeker, gaz, kömür. İlk satırlar her hafta değişiyordu. Son üç ayda yalnız bir kalem oynamış, o da mevsiminden.\\n\\nMemurlar cetveli artık kendi alışverişleri için okuyor.", "gecim-5 ist+2")),
  ("Hükümeti hızlandır", "Kâğıt beklemez, karar aynı hafta çıkar. Sorulacak soru da azalır.", "pp+5 kurum-0.2", (2,), (4, 6, 7),
   ("Üç İmzalık Evrak", "Bir köprü izni eskiden on bir imzayla çıkıyordu. Yeni usulde üç imza yetiyor. Valiler memnun. Sayıştay, kalkan sekiz imzanın arasında kendisininkinin de bulunduğunu yazıyla bildirdi.", "pp+60 yol.350+1")),
  ("Muhalefetle konuş", "Karşı taraf kararı gazeteden değil, masadan öğrenir.", "kurum+0.2 pp-2", (4, 6, 7), (2, 5),
   ("Karşı Sıradaki İskemle", "Bütçe görüşmesinden önce iki taraf bir öğleden sonra aynı odada oturdu. Üç maddede anlaştılar, dokuz maddede anlaşamadılar. Anlaşamadıkları dokuz madde ilk kez tek bir kâğıda yazıldı; Meclis o kâğıttan başladı.", "kurum+6 ist+2 bati+3"))],
 "dis": [
  ("Moskova'yla konuş", "Kapı kapanmaz, telefon açık kalır. Batı başkentleri bunu not eder.", "sov-0.8 bati-0.3", (3,), (2, 6, 7),
   ("Tuz ve Kükürt", "Moskova'yla imzalanan kâğıtta siyaset yok: tuz, kükürt, canlı hayvan, dikiş makinesi. Ne toprak ne Boğaz geçiyor. Hariciye, geçmediğini ayrıca fark etti ve dosyanın kapağına bunu yazdı.", "sov-10 gecim-4 bati-3")),
  ("Batı'ya yaslan", "Londra ve Washington'da her ay yeni bir kapı çalınır.", "bati+0.6 sov+0.3", (2, 5, 6, 7), (3, 4),
   ("Askerî Heyetin Odası", "Ankara'da bir otelin ikinci katı Batılı heyetlere ayrıldı. Geçici diye tutulmuştu, kapıya pirinç levha çakıldı. Otel sahibi kirayı artık üç aylık değil, yıllık konuşuyor.", "bati+9 xp+15 sov+3")),
  ("Komşuları gözet", "Atina, Sofya, Şam, Bağdat, Tahran, Belgrad: her birine ayda bir mektup, bir misafir.", "", (1, 4), (2, 7),
   ("Altı Başkentten Altı Mektup", "Bakanlık altı komşuya aynı soruyu sormuştu: sınırda en çok neye kızıyorsunuz? Cevaplar geldi. Beşi gümrük memurunu yazmış. Gümrükte yeni bir talimat asıldı, kapılar bir saat erken açılıyor.", "bk.gre+6 bk.bul+6 bk.syr+6 bk.irq+6 bk.per+6 itibar+3"))],
 "ic": [
  ("Jandarmayı kanuna bağla", "Karakolda ne olduğu deftere yazılır, defteri savcı okur.", "kurum+0.2 dogu-0.3 pp-2", (3, 4), (2, 5),
   ("Numaralı Sayfalar", "Karakol defterlerinin sayfaları numaralandı, yırtılan sayfa belli oluyor. İlk yıl on dört sayfa eksik çıktı. Ertesi yıl bir. O da mürekkep dökülmüş diye tutanağa geçti.", "kurum+6 dogu-6")),
  ("Sokağı sakin tut", "Kalabalık büyümeden dağılır. Dağılanların adı bir yere yazılır.", "pp+4 kurum-0.2 dogu+0.2", (2, 5), (3, 4),
   ("Olaysız Yıl", "Emniyetin yıllık raporu tek sayfa: kayda değer olay yok. Ekinde, kayda değer bulunmayan olayların listesi var, kırk iki sayfa.", "ist+5 pp+40 kurum-2")),
  ("Taşrayı dinle", "Bakan her ay bir ile gider, dilekçeyi yerinde alır.", "gecim-0.1 dogu-0.2 pp-2", (1, 6, 7), (5,),
   ("Dilekçe Günü", "Kaymakamlıklarda salı günleri dilekçe günü oldu. En çok istenen şey yol, ikincisi ebe, üçüncüsü kaymakamın değişmesi. Üçüncüsü yazan ilçelerden ikisinde kaymakam gerçekten değişti.", "gecim-4 dogu-5 ist+2"))],
 "egitim": [
  ("Köye okul", "Bina, öğretmen, soba. Sırası gelen köy değil, çocuğu çok olan köy.", "gecim-0.1 itibar+0.1 borc+0.2", (4, 5), (3,),
   ("Yedi Yüzüncü Okul", "Yedi yüzüncü okulun kapısı kışa yetişmedi, öğretmen bir battaniye astı. Açılışta konuşan olmadı, çünkü yol kapalıydı. Ders saatinde başladı.", "itibar+5 gecim-4 ist+2")),
  ("Kitap ve sahne", "Tercüme, tiyatro, kütüphane. Köyden milletvekili çıkaran herkes bundan şikâyetçi.", "itibar+0.5 pp-2", (1, 3), (2, 5),
   ("Ödünç Defteri", "İl kütüphanelerinin ödünç defterleri toplandı. En çok okunan kitap bir yemek kitabı, ikincisi bir Yunan tragedyası. Maarif, ikisinin aynı okurda olup olmadığını merak etti. Dört okurda aynıymış.", "itibar+9")),
  ("Meslek okulu", "Torna, elektrik, muhasebe. Diploması olanı fabrika kapıda bekler.", "borc+0.2 gecim-0.1", (2,), (1,),
   ("Atölyenin İlk Siparişi", "Meslek okulunun son sınıfı ders diye kırk su pompası yaptı. Belediye pompaları görünce satın almak istedi. Okulun satış yapmaya yetkisi yokmuş. Bu yetki ertesi hafta verildi.", "fab.343+1 gecim-3"))],
 "tarim": [
  ("Topraksıza toprak", "Kadastro memuru sahada, tapu dairesi cumartesi de açık.", "gecim-0.15 pp-2", (1, 7), (2, 4),
   ("Kırk Dört Köyün Haritası", "Kırk dört köyde sınır taşları yerine kondu. Taşların yarısını köylü kendi getirmiş. Kalan anlaşmazlık altı tane, altısı da kardeşler arasında.", "gecim-5 ist+2 pp-10")),
  ("Makine ve pamuk", "Kredi büyük tarlaya, ürün limana. Yarıcı şehrin yolunu sorar.", "borc-0.4 gecim+0.1", (2, 4), (1, 7),
   ("Limanda Balya Sırası", "Mersin'de pamuk balyaları üç vapur bekliyor. Döviz hesabı ilk kez tahmini geçti. Aynı hafta Adana garından kalkan trende yer bulunamadı, binenlerin çoğu tarladan geliyordu.", "borc-9 gecim+2")),
  ("Hesap ve plan", "Ne ekilecek, kaça mal olacak, kim alacak: önce yazılır, sonra ekilir.", "kurum+0.1 gecim-0.1 borc+0.1", (3, 6), (2,),
   ("Yanlış Çıkan Tahmin", "Plan servisinin buğday tahmini yüzde dört şaştı. Servis özür dileyen bir rapor yazdı. Bakanlıkta kimse buna alışık değildi, çünkü daha önce şaşacak bir tahmin yoktu.", "gecim-5 borc-4 kurum+2"))],
 "kurmay": [
  ("Orduyu yenile", "Kamyon, telsiz, kurs. Eski usulü bilenler kenarda kalır.", "xp+2 borc+0.2 subay-0.1", (2,), (3, 4),
   ("Motor Kursu", "İlk motor kursu bitti: yüz seksen astsubay, on iki çalışmayan kamyonla başladı. Kamyonların dokuzu çalışıyor. Kalan üçünün parçasını öteki dokuzunda kullanmışlar.", "xp+30 subay-4")),
  ("Sınırı tahkim et", "Kars'ta siper, Boğaz'da batarya. Anadolu'nun çimentosu oraya gider.", "sov-0.5 gecim+0.2", (1, 3), (5,),
   ("Beton Kışı", "Doğu sınırında kırk iki mevzi bitti. Teftiş heyeti birine girip kapıyı kapattı, içerisi dışarıdan sıcaktı. Köylüler yazın orada yoğurt saklamak için izin istedi.", "sov-8 sd+4 yol.353+1")),
  ("Kışlayı siyasetten uzak tut", "Orduevinde gazete okunur, tartışılmaz. Terfi listesi kıdemle yürür.", "subay-0.5 kurum+0.1", (4, 5), (3,),
   ("Kıdem Sırası", "Terfi listesi bu yıl kimseyi şaşırtmadı. Şaşırtmaması da orduevinde iki akşam konuşuldu. Üçüncü akşam satranç turnuvası vardı.", "subay-10 kurum+2"))],
}
def uyum(s, j, n): y = YON[s][j - 1]; return 2 if n in y[3] else 0 if n in y[4] else 1
def sevdigi(s, n): return next((j for j in (1, 2, 3) if uyum(s, j, n) == 2), 3)
def ay_etki(t, c):
    r = ""
    for p in t.split():
        a, n = re.fullmatch(r"([a-z]+)([+-][\d.]+)", p).groups(); n = round(float(n) * c, 2)
        r += f"add_political_power = {n}\n" if a == "pp" else f"army_experience = {n}\n" if a == "xp" else art(GV.get(a) or dsl.GOSTERGE[a][0], n)
    return r
def ay_yazi(t):
    r = []
    for p in t.split():
        a, n = re.fullmatch(r"([a-z]+)([+-])[\d.]+", p).groups(); ar = n == "+"; c = "G" if _iyi(a, 1 if ar else -1) else "R"
        r.append(f"§{c}{'+' if ar else '-'}§! " + ("Kışlada huzursuzluk" if a == "subay" else {"pp": "Siyasi güç", "xp": "Kara deneyimi"}.get(a) or dsl.GOSTERGE[a][1]))
    return "\\n".join(r) or "§G+§! Komşuların bakışı"
_KOMSU = lambda c: "".join(ise(f"country_exists = {KOM[k][0]}\n", art(f"t45_bk_{k}", round(0.6 * c, 2))) for k in KOM)

# ---------------------------------------------------------------- Dosyalar
DOS = []; DNO = {}
def dosya(s, ad, baslik, metin_, a, b, a_diyen, kosul="", resim=YAZ, taraf=None, kucuk=False):
    """a, b: (düğme yazısı, etki, sonuç metni, yarım kalınca eklenen cümle). a_diyen: a yolunu seçecek adayların numaraları; öteki adaylar b'yi seçer.
    kosul: dosyanın kendiliğinden masaya düşmesi için; 'always = no' verilirse yalnız dosya_ac ile gelir.
    taraf: (koltuk, 1/2) dosyada o yolu isteyen öteki bakan. kucuk: bakan kendi kapatır, masaya düşmez, olayı yoktur."""
    assert not taraf or taraf[0] != s, ad
    assert ad not in DNO and len(metin_) <= 400 and max(len(a[0]), len(b[0])) <= 38, ad
    i = DNO[ad] = len(DOS) + 1; no = 7210 + 2 * (i - 1); assert no < 7369
    DOS.append((i, s, ad, baslik, metin_, a, b, a_diyen, kosul, taraf, kucuk))
    if kucuk: return
    bas = f"§Y[Root.GetT45MkAd_{s}]§!, {KOLTUK[s][0]}. [Root.GetT45MkNasil_{s}]\\n\\n"
    for q, x in enumerate((a, b)):
        ya = es(f"{V}yarim_{s}", 1)
        dsl.DESC_BASKA[f"t45.{no + q}"] = (ya, bas + x[2] + " " + x[3] + KURGU)
        O(f"t45.{no + q}", baslik, bas + x[2] + KURGU, [("Dosya kapansın.", etki(x[1]), 1, degil(ya)), ("Yarım da olsa kapansın.", etki(x[1], True), 1, ya)], resim)
loc("t45_mk_dosya_gelir", "§YBakanlar Kurulu'nda bir bakanın masasına dosya düşer.§!")
def dosya_ac(ad):
    """Olay seçeneğine konur: dosyayı bakanın masasına koyar. Masada başka dosya varsa bakan onu kendi bildiği gibi kapatır."""
    return f"custom_effect_tooltip = t45_mk_dosya_gelir\nhidden_effect = {{ {V}ac_{ad} = yes }}\n"
import icerik.bakan_dosya  # noqa: dosyaların metni

def eser_no(s, j): return 7370 + 3 * S.index(s) + j - 1
for s in S:
    for j, (ad, ne, ay, _, _, (eb, em, ee)) in enumerate(YON[s], 1):
        O(f"t45.{eser_no(s, j)}", eb, f"§Y[Root.GetT45MkAd_{s}]§!, {KOLTUK[s][0]}. Öncelik: {ad}.\\n\\n" + em + KURGU, [("Bu iş bitti. Yenisine bakalım.", etki(ee), 1)], YAZ)

# ---------------------------------------------------------------- Düzen olayları
def kap(): return "".join(f"clr_country_flag = {f}\n" for f in ("t45_di_acik", "t45_pr_acik", "t45_cb_pano", "t45_ir_acik"))
def pencere_ac(i=None): return "hidden_effect = {\n" + gir((ata("t45_kb_sec", i) if i else "") + kap() + f"set_country_flag = t45_kb_acik\nclr_country_flag = {V}aday\nt45_kb_doldur = yes") + "\n}\n"
O("t45.7200", "Kurulun İlk Dosyası", "Bakanlar Kurulu'nda altı koltuk var. Her bakanın masasında bir önceliği olur, gündelik işleri de kendi yürütür. Ekranı açmasan da bakanlık çalışır.\\n\\nSeyrek de olsa senin sözünü bekleyen bir dosya gelir, çoğunda iki bakan ayrı şey ister. Bakmazsan bakan kendi bildiğini yapar. Aynı işi kimse aynı biçimde kapatmaz, koltukta kimin oturduğu bu yüzden önemlidir.\\n\\nİlk dosya Millî Eğitim'de bekliyor. Kurul toplansın mı?",
  [("Toplansın. Dosyayı göreyim.", f"{V}ac_kitap_listesi = yes\n" + pencere_ac(4), 5), ("Bakan kendi halletsin.", f"hidden_effect = {{ {V}ac_kitap_listesi = yes }}\n" + pp(5), 4)], MEC)
IST = f"{V}ist"
O("t45.7201", "Masadaki Zarf", "§Y[Root.GetT45MkIst]§!\\n\\nZarfın içinde tek sayfa var: görevden affını istiyor. Gerekçe yazmamış. Özel kalem, son aylarda kaç dosyanın onun istemediği gibi kapandığını kenara kurşun kalemle not etmiş.\\n\\nKoltuk boşalırsa adayını sen bulacaksın. Bulana kadar işler vekâletle, yarım yürür." + KURGU,
  [("Kabul et. Yerine bakalım.", "hidden_effect = {\n" + gir("".join(ise(es(IST, i), ata(f"{V}eski_{s}", f"t45_kl_{s}") + ata(f"t45_kl_{s}", 0) + bayrak(f"t45_kl_sec_{s}") + f"clr_country_flag = t45_kl_bekle_{s}\n" + ata(f"{V}bos_{s}", 0) + ata("t45_kb_sec", i)) for i, s in enumerate(S, 1)) + kap() + f"set_country_flag = t45_kb_acik\nset_country_flag = {V}aday\nt45_kb_doldur = yes") + "\n}\n", 4),
   ("Yemeğe çağır, gönlünü al.", pp(-35) + "hidden_effect = {\n" + gir("".join(ise(es(IST, i), ata(f"{V}ara_{s}", 50)) for i, s in enumerate(S, 1))) + "\n}\n", 6)], GOST)
O("t45.7202", "Vekâlet Uzadı", "§Y[Root.GetT45MkIst]§!\\n\\nKoltuk iki aydır boştu. Parti grubu beklemekten yoruldu, kendi adayını oturttu. Yeni bakan işe başladı, masasında birikmiş kâğıt var." + KURGU, [("Hayırlı olsun.", pp(-10), 1)], MEC)

# ---------------------------------------------------------------- Betik
def k_ad(s, n): return f"t45_kb_ad_{10 * (S.index(s) + 1) + n}"
def bitir():
    """Bütün dosyalar tanımlandıktan sonra bir kez çağrılır (icerik/kabine.py)."""
    sl = ""
    def secim(ad, satir, son): return f"defined_text = {{\n\tname = {ad}\n" + "".join(f"\ttext = {{\n\t\ttrigger = {{\n{gir(k, 3)}\n\t\t}}\n\t\tlocalization_key = {a}\n\t}}\n" for k, a in satir) + f"\ttext = {{ localization_key = {son} }}\n}}\n"
    loc(V + "vekil", "Vekâleten")
    N1, N2, N3 = loc(V + "nasil1", "Kararı birlikte verdiniz."), loc(V + "nasil2", "Söz sende değildi, bakan kendi bildiği gibi kapattı."), loc(V + "nasil3", "İstemedi, senin emrinle yaptı.")
    ef = {}
    for s in S:
        kl, dos, gun, ara = f"t45_kl_{s}", f"{V}dos_{s}", f"{V}gun_{s}", f"{V}ara_{s}"
        sl += secim(f"GetT45MkAd_{s}", [(es(kl, a[0]), k_ad(s, a[0])) for a in ADAY[s]], V + "vekil")
        sl += secim(f"GetT45MkNasil_{s}", [(es(f"{V}nasil_{s}", 1), N1), (es(f"{V}nasil_{s}", 2), N2)], N3)
        D = [d for d in DOS if d[1] == s and not d[10]]
        # kapat: t45_mk_x (1/2) ve nasil_<s> hazır gelir
        ef[f"{V}kapat_{s}"] = (ata(f"{V}yarim_{s}", 0)
            + ise(es(f"{V}nasil_{s}", 3), f"add_political_power = -{EMIR}\n" + ise(va(ara, 70), ata(f"{V}yarim_{s}", 1)) + art(ara, -15)) + ise(es(f"{V}nasil_{s}", 1), art(ara, 5))
            + ise(veya(es(kl, 0), ve(es(f"{V}nasil_{s}", 2), va(ara, GUVEN))), ata(f"{V}yarim_{s}", 1)) + f"clamp_variable = {{ var = {ara} min = 0 max = 100 }}\n"
            + "".join(ise(es(dos, d[0]) + degil(es(f"{V}nasil_{s}", 2)) + vu(f"t45_kl_{d[9][0]}", 1), ise(es(V + "x", d[9][1]), art(f"{V}ara_{d[9][0]}", 3), art(f"{V}ara_{d[9][0]}", -8)) + f"clamp_variable = {{ var = {V}ara_{d[9][0]} min = 0 max = 100 }}\n") for d in D if d[9])
            + ata(V + "k", dos) + ata(dos, 0) + ata(gun, 0)
            + "".join(ise(es(V + "k", d[0]), ise(es(V + "x", 1), f"country_event = {{ id = t45.{7208 + 2 * d[0]} }}", f"country_event = {{ id = t45.{7209 + 2 * d[0]} }}")) for d in D))
        ef[f"{V}birak_{s}"] = ata(V + "x", 2) + "".join(ise(es(dos, d[0]) + f"{V}egi_{d[0]} = yes\n", ata(V + "x", 1)) for d in D) + ata(f"{V}nasil_{s}", 2) + f"{V}kapat_{s} = yes\n"
        for d in [d for d in DOS if d[1] == s and d[10]]:
            TET[f"{V}egi_{d[0]}"] = veya(*(es(kl, n) for n in d[7])) if d[7] else "always = no\n"
            def yap(q): return ata(f"{V}sonq_{s}", q) + ise(va(ara, GUVEN), ata(f"{V}sony_{s}", 1) + etki(d[4 + q][1], True), ata(f"{V}sony_{s}", 0) + etki(d[4 + q][1]))
            ef[f"{V}yap_{d[0]}"] = f"set_country_flag = {{ flag = {V}d{d[0]} days = {DONER} value = 1 }}\n" + ata(f"{V}son_{s}", d[0]) + ise(f"{V}egi_{d[0]} = yes\n", yap(1), yap(2))
        for d in D:
            TET[f"{V}egi_{d[0]}"] = veya(*(es(kl, n) for n in d[7])) if d[7] else "always = no\n"
            koy = ata(dos, d[0]) + ata(gun, SURE) + f"set_country_flag = {{ flag = {V}d{d[0]} days = {DONER} value = 1 }}\n"
            ef[f"{V}koy_{d[0]}"] = koy
            ef[f"{V}ac_{d[2]}"] = ise(vu(dos, 1), f"{V}birak_{s} = yes\n") + koy + f"{V}say_et = yes\n"
    # aylık: öncelik ilerler, araları yavaşça düzelir ya da bozulur
    ay = ""
    for i, s in enumerate(S, 1):
        kl, ara, y = f"t45_kl_{s}", f"{V}ara_{s}", f"{V}yon_{s}"
        ic = ise(es(y, 0), "".join(ise(es(kl, a[0]), ata(y, sevdigi(s, a[0]))) for a in ADAY[s]))
        for a in ADAY[s]:
            b = ""
            for j in (1, 2, 3):
                u = uyum(s, j, a[0]); il = f"{V}il_{s}_{j}"
                def g(c): return ay_etki(YON[s][j - 1][2], KAT[u] * c) or _KOMSU(KAT[u] * c)
                ben = _b(f"{V}ben_{s}")
                e = ise(ben, g(1), g(0.5)) + ise(va(il, 100), ise(ben, art(il, HIZ[u]), art(il, HIZ[u] / 2)) + ise(vu(il, 100), ata(il, 100) + f"country_event = {{ id = t45.{eser_no(s, j)} days = 2 }}\n"))
                b += ise(es(y, j), e + (art(ara, -2) if u == 0 else ise(va(ara, 60), art(ara, u), ise(vu(ara, 65), art(ara, -1)))))
            ic += ise(es(kl, a[0]), b)
        ic += f"clamp_variable = {{ var = {ara} min = 0 max = 100 }}\n" + ise(va(ara, 20) + vu(kl, 1) + _nb(V + "zarf"), f"set_country_flag = {{ flag = {V}zarf days = 120 value = 1 }}\n" + ata(IST, i) + "country_event = { id = t45.7201 days = 1 }\n")
        ay += ic
    ef[V + "ay"] = ay
    ef[V + "say_et"] = ata(V + "say", 0) + "".join(ise(vu(f"{V}dos_{s}", 1), art(V + "say", 1)) for s in S)
    kur = "".join(ata(f"{V}{a}_{s}", n) for s in S for a, n in (("dos", 0), ("gun", 0), ("yon", 0), ("ara", 50), ("nasil", 1), ("yarim", 0), ("bos", 0), ("son", 0), ("sonq", 0), ("sony", 0)))
    kur += "".join(ata(f"{V}il_{s}_{j}", 0) for s in S for j in (1, 2, 3)) + "".join(ata(f"{V}kim_{s}", f"t45_kl_{s}") for s in S) + ata(V + "say", 0)
    kur += bayrak(V + "kuruldu") + f"set_country_flag = {{ flag = {V}ay_b days = 30 value = 1 }}\nset_country_flag = {{ flag = {V}cek_b days = 45 value = 1 }}\ncountry_event = {{ id = t45.7200 days = 9 }}\n"
    gun_ = ""
    for i, s in enumerate(S, 1):
        kl, dos = f"t45_kl_{s}", f"{V}dos_{s}"
        # koltuğa yeni biri oturdu: yürüyen iş biraz geriler, oyuncunun seçmediği öncelik yeni bakanınkine döner
        gun_ += ise(degil(f"check_variable = {{ {V}kim_{s} = {kl} }}\n"), ata(f"{V}kim_{s}", kl) + ata(f"{V}bos_{s}", 0) + ise(_b("t45_kl_sec_" + s), ata(f"{V}ara_{s}", 60), ata(f"{V}ara_{s}", 50))
                    + "".join(ise(es(f"{V}yon_{s}", j) + va(f"{V}il_{s}_{j}", 100), f"multiply_variable = {{ {V}il_{s}_{j} = 0.7 }}\n") for j in (1, 2, 3)) + ise(_nb(f"{V}ben_{s}"), ata(f"{V}yon_{s}", 0)))
        gun_ += ise(vu(dos, 1), art(f"{V}gun_{s}", -1) + ise(va(f"{V}gun_{s}", 1), f"{V}birak_{s} = yes\n"))
        ada = ""
        for a in reversed(ADAY[s]): ada = ise(f"t45_atanir_{s}_{a[0]} = yes\n" + degil(es(f"{V}eski_{s}", a[0])), f"t45_ata_{s}_{a[0]} = yes\n", ada)
        gun_ += ise(es(kl, 0), art(f"{V}bos_{s}", 1) + ise(vu(f"{V}bos_{s}", 60), ada + ata(IST, i) + "country_event = { id = t45.7202 }\n"))
    gun_ += ise(_nb(V + "ay_b"), f"set_country_flag = {{ flag = {V}ay_b days = 30 value = 1 }}\n{V}ay = yes\n")
    def sec(dd, kos, ne):
        """Koşulu tutan işlerden birini eşit olasılıkla seçer."""
        return "random_list = {\n" + gir("1 = { }\n" + "".join(f"10 = {{\n\tmodifier = {{\n\t\tfactor = 0\n\t\tNOT = {{\n\t\t\tAND = {{\n{gir(kos(d) + _nb(f'{V}d{d[0]}') + d[8], 4)}\n\t\t\t}}\n\t\t}}\n\t}}\n\t{V}{ne}_{d[0]} = yes\n}}\n" for d in dd if "always = no" not in d[8])) + "\n}\n"
    def bekle(b, ar):
        r = ""
        for t, n in reversed(ar): r = ise(f"date < {t}\n", f"set_country_flag = {{ flag = {V}{b} days = {n} value = 1 }}\n", r)
        return r
    gun_ += ise(_nb(V + "cek_b") + va(V + "say", 1), bekle("cek_b", ARALIK) + sec([d for d in DOS if not d[10]], lambda d: es(f"{V}dos_{d[1]}", 0), "koy")) + V + "say_et = yes\n"
    gun_ += ise(_nb(V + "kuc_b"), bekle("kuc_b", KUCUK) + sec([d for d in DOS if d[10]], lambda d: vu(f"t45_kl_{d[1]}", 1), "yap"))
    bosalt = "".join(ata(f"{V}dos_{s}", 0) for s in S) + ata(V + "say", 0)
    ef[V + "gunluk"] = ise(_nb(V + "kuruldu"), kur) + ise(ACIK, gun_, bosalt)
    # Pencerenin okuduğu değerler: seçili koltuğun hâli
    gor = ""
    for i, s in enumerate(S, 1):
        kl = f"t45_kl_{s}"
        ic = "".join(ata(f"{V}g_{a}", f"{V}{a}_{s}") for a in ("dos", "gun", "yon", "ara", "son", "sonq", "sony")) + ata(V + "g_kod", 0) + ata(V + "g_egi", 2) + "".join(ata(f"{V}g_u{j}", 1) + ata(f"{V}g_i{j}", f"{V}il_{s}_{j}") for j in (1, 2, 3))
        ic += "".join(ise(es(kl, a[0]), ata(V + "g_kod", 10 * i + a[0]) + "".join(ata(f"{V}g_u{j}", uyum(s, j, a[0])) for j in (1, 2, 3) if uyum(s, j, a[0]) != 1)) for a in ADAY[s])
        ic += "".join(ise(es(V + "g_dos", d[0]) + f"{V}egi_{d[0]} = yes\n", ata(V + "g_egi", 1)) for d in DOS if d[1] == s and not d[10]) + ise(es(kl, 0), ata(V + "g_egi", 0))
        ic += ata(V + "g_il", 0) + "".join(ise(es(V + "g_yon", j), ata(V + "g_il", f"{V}g_i{j}")) for j in (1, 2, 3))
        gor += ise(es("t45_kb_sec", i), ic)
    ef[V + "gor"] = gor
    # Düğmeler
    for j in (1, 2, 3):
        ef[f"{V}yon_ver_{j}"] = f"add_political_power = -{YON_BEDEL}\n" + "".join(ise(es("t45_kb_sec", i), ata(f"{V}yon_{s}", j) + bayrak(f"{V}ben_{s}") + f"set_country_flag = {{ flag = {V}yb_{s} days = 90 value = 1 }}\n" + ise(es(f"{V}g_u{j}", 0), art(f"{V}ara_{s}", -8))) for i, s in enumerate(S, 1)) + V + "gor = yes\n"
    for x in (1, 2):
        ef[f"{V}bas_{x}"] = ata(V + "x", x) + "".join(ise(es("t45_kb_sec", i), ise(veya(es(V + "g_egi", x), es(V + "g_egi", 0)), ata(f"{V}nasil_{s}", 1), ata(f"{V}nasil_{s}", 3)) + f"{V}kapat_{s} = yes\n") for i, s in enumerate(S, 1)) + f"{V}say_et = yes\n{V}gor = yes\n"
    yaz("common/scripted_effects/t45_bakanlar.txt", "".join(f"{a} = {{\n{gir(m)}\n}}\n" for a, m in ef.items()))
    yaz("common/scripted_triggers/t45_bakanlar.txt", "".join(f"{a} = {{\n{gir(m)}\n}}\n" for a, m in TET.items()))
    yaz("common/on_actions/t45_bakanlar.txt", f"on_actions = {{\n\ton_daily_TUR = {{\n\t\teffect = {{\n\t\t\tif = {{\n\t\t\t\tlimit = {{ has_global_flag = t45_active original_tag = TUR }}\n\t\t\t\t{V}gunluk = yes\n\t\t\t}}\n\t\t}}\n\t}}\n}}\n")
    sl += secim("GetT45MkIst", [(es(IST, i), loc(f"{V}ist_{s}", f"{KOLTUK[s][0]}, [GetT45MkAd_{s}]")) for i, s in enumerate(S, 1)], "t45_kb_bos")
    yaz("common/scripted_localisation/t45_bakanlar.txt", sl)
