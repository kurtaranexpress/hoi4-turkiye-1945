"""Siyasi İrade ve Direnç: ilk dosya, Çiftçiyi Topraklandırma Kanunu (prototip; öteki dosyalar bu beğenilmeden açılmaz).

Oyuncu 7 Haziran 1945'te birinci görüşmesi iki gün önce bitmiş, son oylaması dört gün sonraya konmuş bir tasarıyı devralır.
1945 tek parti dönemidir: herkes aynı partidendir, açık oylamada ret pazarlığı yoktur. Oylamaya konan kanun geçer. Direnç dört yerde yaşanır: parti grubunda (gündeme alınmaz),
komisyonda (raporu kim yazarsa; madde orada yumuşar), salonda (hayır diyen değil, gelmeyen çoktur) ve taşradaki uygulamada (gelmeyenler ilçelerinde işi ağırdan alır).
Meclis aritmetiği ve koalisyon çok partili seçimden sonra açılacak ayrı bir iştir; burada yapılmadı. Yeri: say() grup ağırlıklarını AK'den alır, ACIK, kanun çıkana kadar yalnız tek parti hükümetinde işler; çıkmış kanunun sahadaki işi hükümet değişse de sürer.

Aktörlerin tutumu kanunun o günkü metnine göredir, genel bir güç puanı değildir; ağırlıkları kuruma göre değişir (Meclis'te iskemle, sahada yavaşlatma gücü).
Oyuncu hiçbir şey istemese de sıraları gelince kendi hesaplarına davranırlar. Ekranda sayı yoktur, söz vardır; baskı arttıkça oyuncunun gördüğü tutum gerçekten uzaklaşır.

Görev ayrımı (aynı reform üç kez ödenmesin):
  bu dosya = kanunun metni, oylaması, sözler, sahadaki ilerleme. Geçim Sıkıntısı'na dokunmaz.
  T45_ciftciyi_topraklandirma = teşkilat hazırlığı. T45_on_yedinci_madde = maddeyi işletme emri. t45_ilk_kadastro = ölçümün ilk ayağı.
  surec("toprak") = tarladaki sonuç, geçim etkisini tek başına o verir. t45_cz_toprak = ana derdin kapanışı, sürecin başarısını ister.

Kaynak: TBMM Tutanak Dergisi, 7. dönem, c. 17-18: tasarı 14 Mayıs'ta açıldı; 17. madde 1 Haziran'da 321 imzalı önergeyle yeniden yazıldı; birinci görüşme 5 Haziran'da bitti
(69. birleşim); son oylama 11 Haziran (72. birleşim): üye 455, oy veren ve kabul 345, katılmayan 104, boş 6. Katılmayanlar arasında Menderes, Koraltan, Köprülü, Sazak, Arıkoğlu var.
Uygulama: Kayıran ve Metintaş 2018 (dergipark 604410): 4784 sayılı Toprak İşleri Genel Müdürlüğü kanunu Temmuz 1945; dağıtım 1947'de başladı; kredi alan aile azdı.
Aktörlerin iskemle sayıları ve tutum puanları model değeridir, tarihî ölçüm değildir. Yalnız tarihî yol 345'e ayarlandı. GRUP_ESIK (bu kadar boş sıra beklenirse grup maddeyi gündeme almaz) model kuralıdır, içtüzük hükmü değildir.
1945'te ret (tutanak taraması, c. 14-21): 15 Ocak Şirketihayriye 277'ye 7, 29 Mayıs bütçe 368'e 5, aynı gün güven oyu 359'a 7, 27 Aralık bütçesi 380'e 4. Ayrıntı: arastirma/29-meclis-1945-oylamalar-ve-toprak.md.
104 katılmayanın hepsi direnç değildir: kırktan fazlası mazeretli, en az otuzu 321 imzalı önergenin sahibi. Anlamlı olan, sert eleştirenlerin hepsinin mazeretsiz gelmemesi. Madde ve önerge üzerinde ise çekişme gerçektir:
9 Nisan 1945'te bir önerge işari oyla 73'e karşı 92 ile geçti (c. 16, 40. inikat); komisyonlarda 7'ye 6 çıkan kararlar var.
Kimlikler 7000-7099."""
import dsl
from dsl import *
from icerik.temel import _TEK, _NKOM, _b, _nb
from icerik.olaylar import O, MEC, YAZ, GOST, PROT
from icerik.dert import vu, va, metin, SL as DERT_SL
from icerik.surec import kr
from icerik.koltuk import E as KOL
from icerik.tanidik import R, KUR
from icerik.isler import is_ekle, is_sil

V = "t45_ir_"
_ONCEKI = len(DERT_SL)   # metin() parçaları: dert dosyası milli.py'de yazıldı, bizimkileri irade_pencere.py yazar
ACIK = _TEK + _nb("t45_cunta")
def es(v, n): return f"check_variable = {{ {V}{v} = {n} }}\n"
def kur_(v, n): return f"set_variable = {{ {V}{v} = {n} }}\n"
def ek(v, n): return f"add_to_variable = {{ var = {V}{v} value = {n} }}\n"
def sinir(v, a, b): return f"clamp_variable = {{ var = {V}{v} min = {a} max = {b} }}\n"
def gizli(e): return f"hidden_effect = {{\n{gir(e)}\n}}\n"
def ise(k, e, d=""): return f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n{gir(e)}\n" + (f"\telse = {{\n{gir(d, 2)}\n\t}}\n" if d else "") + "}\n"
def veya(*a): return "OR = {\n" + "".join("\tAND = {\n" + gir(x, 2) + "\n\t}\n" for x in a) + "}\n"
def degil(a): return "NOT = {\n\tAND = {\n" + gir(a, 2) + "\n\t}\n}\n"
def ipucu(k, m): return f"custom_effect_tooltip = {loc('t45_ir_' + k + '_tt', m)}\n"

# ---------------------------------------------------------------- Aktörler: (ad, kim oldukları, Meclis'teki iskemle, başlangıç tutumu)
AK = {
    "aga": ("Büyük toprak sahipleri", "Grupta sessiz, köyde söz sahibi.", 70, -55),
    "kadro": ("İdarî ve iktisadî kadrolar", "Ölçen, yazan, imzalayan. Saha onlardan sorulur.", 100, 55),
    "tic": ("Ticaret çevreleri", "Kredi, tahvil, pazar.", 55, -15),
    "tes": ("Parti teşkilatı", "Grubun çoğu, ilçenin kapısı.", 160, 35),
    "muh": ("Parti içi muhalefet", "Sayıları az, hepsi partili.", 20, -35),
    "koy": ("Topraksız köylü", "Ankara'da sözcüsü yok. Bekliyor.", 0, 45)}
A_ = list(AK)
# Son sebep: oyuncu bir aktörün neden değiştiğini sonradan okuyabilsin
SEB = ["Tasarıyı bu hâliyle tartıyor.", "Tavizi not etti.", "Metinden eksileni saydı.", "Para hesabını beğendi.", "Köye ayrılan krediyi duydu.", "Grup kararıyla sıraya girdi.", "Aday listesi tehdidini unutmuyor.",
       "Raporu kendi yazdı.", "Raporu karşı tarafın yazdığını biliyor.", "Ortak rapora adını koydu.", "Kürsüde konuştu.", "Tutulan sözü not etti.", "Tutulmayan sözü not etti.", "Kabine değişikliğini okudu.",
       "Bağış teklifi geri çevrildi.", "Kanunun bekletilmesine sevindi.", "Kanunun bekletilmesine kırıldı.", "On yedinci maddenin işletildiğini gördü.", "Aylardır tarlada bir şey değişmedi.",
       "Tarlada ekip gördü.", "Kapısına müfettiş geldi.", "Komisyonda yerini aldı.", "Komisyona alınmadı.", "İsteği geri çevrildi.", "Söz aldı, bekliyor.", "Tahvilin fiyatına bakıyor.", "Tarlaya jandarma geldi.", "Hürriyet bahsinde karşılık buldu.", "Ortakçılıktan çıkarıldı."]
def _sert(n): return ("yumuşar" if n > 0 else "sertleşir") if abs(n) < 25 else ("belirgin biçimde yumuşar" if n > 0 else "belirgin biçimde sertleşir")
def tut(**k):
    """tut(aga=(-15, 6)): tutum değişir, sebebi yazılır. Oyuncu yönü görür, sayıyı görmez."""
    r = ""
    for a, (n, s) in k.items():
        derece = ("p" if n > 0 else "m") + ("2" if abs(n) >= 25 else "1")
        ad = AK[a][0]; iyi = n > 0
        r += f"custom_effect_tooltip = {loc(f't45_ir_tut_{a}_{derece}', f'{ad}: §' + ('G' if iyi else 'R') + _sert(n) + '§!')}\n"
        r += gizli(ek("s_" + a, n) + sinir("s_" + a, -100, 100) + kur_("n_" + a, s))
    return r
def guven(n): return ipucu("guven_" + ("p" if n > 0 else "m"), f"Sözünün değeri §{'Gartar' if n > 0 else 'Rdüşer'}§!") + gizli(ek("itibar", n) + sinir("itibar", 0, 100))
def haber(n): return ipucu("haber_" + ("p" if n > 0 else "m"), "Ankara'ya gelen haber §Gdoğrulaşır§!" if n > 0 else "Ankara'ya gelen haber §Rbozulur§!: herkes duymak istediğini söyler") + gizli(ek("bilgi", n) + sinir("bilgi", 0, 100))
def saha(n): return ipucu("saha_" + ("p" if n > 0 else "m"), f"Sahadaki iş §{'Gilerler' if n > 0 else 'Rgeriler'}§!") + gizli(ek("yer", n) + ek("defter", n))
DEG = gizli(bayrak(V + "degisti"))   # bir şey gerçekten değişti: aynı oylama ancak bununla tekrarlanır
HAMLE = ipucu("hamle", "Bu dosyadaki dört müdahalenden biri harcanır.") + gizli(ek("hamle", 1)) + DEG
SHAMLE = ipucu("shamle", "Sahadaki dört müdahalenden biri harcanır.") + gizli(ek("shamle", 1))

# ---------------------------------------------------------------- Söz defteri: (muhatap, metin, vade günü, tutuldu mu, çiğnendi mi, çelişen sözler)
GECTI = _b(V + "gecti")
SOZ = {
    1: ("aga", "On yedinci madde işletilmeyecek", 700, "", _b(V + "17"), (2,)),
    2: ("koy", "İşleyenin tarlası bu yıl ölçülecek", 270, _b(V + "17"), "", (1,)),
    3: ("koy", "Tapuyla birlikte tohum ve öküz kredisi", 420, _b(V + "kredi"), "", ()),
    4: ("aga", "Tarım Bakanlığı onlardan birine", 150, KOL("tarim", 2), "", (5,)),
    5: ("kadro", "Tarım Bakanlığı toprakçı kadroda kalacak", 540, "", vu("t45_kl_tarim", 1) + degil(veya(KOL("tarim", 1), KOL("tarim", 3))), (4,)),
    6: ("muh", "Takrir grupta reddedilmeyecek", 12, _b("t45_takrir_kabul"), "", ()),
    7: ("tic", "Toprak tahvilini bankalar teminat sayacak", 210, _b(V + "tahvil"), "", ()),
    8: ("tes", "Köy komisyonunda partinin bir sandalyesi", 400, "", veya(_b(V + "kom_kadro"), _b(V + "kom_aga")), ())}
OLUR = lambda i: es(f"z{i}", 0) + "".join(f"NOT = {{ {es(f'z{j}', 1).strip()} }}\n" for j in SOZ[i][5]) + vu(V + "itibar", 30)
def soz(i):
    ki, m, g, *_ = SOZ[i]
    return f"custom_effect_tooltip = {loc(f't45_ir_soz{i}_tt', f'§YSöz verilir:§! {m}. Muhatap: {AK[ki][0].lower()}. Vade: {g} gün.')}\n" + gizli(kur_(f"z{i}", 1) + kur_(f"zg{i}", g) + "t45_ir_gor = yes\n")
for i, (ki, m, *_) in SOZ.items(): loc(f"t45_ir_soz_{i}", m)
SL = []
def secim(ad, satir, bos=True):
    s = ["text = {\n" + (f"\ttrigger = {{\n{gir(k, 2)}\n\t}}\n" if k else "") + f"\tlocalization_key = {a}\n}}" for k, a in satir]
    if bos: s.append(f"text = {{\n\tlocalization_key = {loc('t45_ir_bos', '')}\n}}")
    SL.append(f"defined_text = {{\n\tname = GetT45Ir{ad}\n" + gir("\n".join(s)) + "\n}\n"); return f"[GetT45Ir{ad}]"

# ---------------------------------------------------------------- Oylama hesabı
GRUP_ESIK = 310
def say(on, cikti):
    """Salona kaç kişi gelir: her çevre için 0,80 + tutum/200 + disiplin; -55'in altında hızla boşalır. Gelen kabul verir, istemeyen gelmez. Başlangıç tutumlarıyla 345 çıkar."""
    e = kur_("h_evet", 0)
    for a, (_, _, n, _) in AK.items():
        if not n: continue
        s = f"{V}{on}{a}"
        e += f"set_variable = {{ {V}h = {s} }}\nmultiply_variable = {{ {V}h = 0.005 }}\n" + ek("h", 0.8) + ek("h", f"{V}disiplin")
        e += ise(va(s, -55), f"set_variable = {{ {V}h2 = {s} }}\n" + ek("h2", 55) + f"multiply_variable = {{ {V}h2 = 0.01 }}\n" + ek("h", f"{V}h2"))
        e += sinir("h", 0, 1) + f"multiply_variable = {{ {V}h = {n} }}\n" + ek("h_evet", f"{V}h")
    return e + f"round_variable = {V}h_evet\nset_variable = {{ {V}{cikti} = {V}h_evet }}\n"

E_ = {}   # betik etkileri
# Görünen: bilgi düştükçe herkes olduğundan uysal görünür
# Sahiplerin karşılığı (sahip.py) söz defterinin altında durur: o görünürken en çok üç söz satırı çizilir, dördüncüsü sırası gelince görünür
KARS_YER = "OR = {\n\tNOT = {\n\t\tOR = {\n" + "".join(f"\t\t\thas_country_flag = {V}k_{a}\n" for a in ("ambar", "tahliye", "istifa", "dava")) + f"\t\t}}\n\t}}\n\tcheck_variable = {{ {V}sozler^num < 3 }}\n}}\n"
E_["gor"] = (f"set_variable = {{ {V}gul = 50 }}\nsubtract_from_variable = {{ {V}gul = {V}bilgi }}\n" + sinir("gul", 0, 50) + f"multiply_variable = {{ {V}gul = 0.8 }}\n"
             + "".join(f"set_variable = {{ {V}g_{a} = {V}s_{a} }}\n" + ek("g_" + a, f"{V}gul") + sinir("g_" + a, -100, 100) for a in A_) + ise(va(V + "asama", 3), say("g_", "tahmin"))
             + f"clear_array = {V}sozler\n" + "".join(ise(vu(f"{V}z{i}", 1) + KARS_YER, f"add_to_array = {{ {V}sozler = {i} }}\n") for i in SOZ))
OYLA_AD = loc("t45_ir_is_oylama", "Toprak kanununun son oylaması")
def takvim(g): return ipucu(f"gun{g}", f"Oylama §Y{g} gün§! sonra.") + _takvim(g)
def _takvim(g): return gizli(kur_("gun", g) + kur_("asama", 1)) + is_sil(OYLA_AD) + is_ekle(OYLA_AD, g)
TARIHI_GUN = ipucu("gun_t", "Oylama §Y11 Haziran'da§!.") + ise("date < 1945.6.8\n", _takvim(4), ise("date < 1945.6.9\n", _takvim(3), ise("date < 1945.6.10\n", _takvim(2), _takvim(1))))
E_["oyla"] = (say("s_", "kabul") + ise(_b(V + "tarihi") + es("hamle", 0) + es("kapsam", 3), kur_("kabul", 345))
              + f"set_variable = {{ {V}yok = 455 }}\nsubtract_from_variable = {{ {V}yok = {V}kabul }}\n" + kur_("disiplin", 0)
              + ise(vu(V + "kabul", GRUP_ESIK), bayrak(V + "gecti") + kur_("asama", 3) + kur_("ay", 30) + kur_("sira", 24) + olay("t45.7005"), kur_("asama", 2) + "clr_country_flag = " + V + "degisti\n" + olay("t45.7006")))

# ---------------------------------------------------------------- Kuruluş: aynı açılış, her oyunda biraz başka huy
E_["kur"] = ("".join(f"set_variable_to_random = {{ var = {V}s_{a} min = -6 max = 7 integer = yes }}\n" + ek("s_" + a, x[3]) + kur_("n_" + a, 0) for a, x in AK.items())
             + "".join(kur_(f"z{i}", 0) for i in SOZ) + kur_("itibar", 60) + kur_("bilgi", 68) + kur_("kapsam", 3) + kur_("asama", 1) + kur_("gun", 0) + kur_("sira", 2) + kur_("hamle", 0) + kur_("shamle", 0)
             + kur_("yer", 0) + kur_("defter", 0) + kur_("devir", 0) + kur_("ofke", 0) + kur_("masa", 0) + kur_("yok", 0) + kur_("disiplin", 0) + kur_("ay", 30) + kur_("bakan", 1) + bayrak(V + "basladi") + "t45_ir_gor = yes\n" + olay("t45.7000"))

# ---------------------------------------------------------------- Sözlerin vadesi: erken tutulan hemen, çiğnenen hemen, kalan vadesinde kapanır
def kapa(i, iyi):
    a = SOZ[i][0]; return kur_(f"z{i}", 2 if iyi else 3) + kur_("son", i) + ek("itibar", 8 if iyi else -22) + sinir("itibar", 0, 100) + ek("s_" + a, 18 if iyi else -35) + sinir("s_" + a, -100, 100) + kur_("n_" + a, 11 if iyi else 12) + DEG + olay("t45.7041" if iyi else "t45.7040")
def vade(i):
    _, _, _, tut_, bozuk, _ = SOZ[i]
    ic = ""
    if tut_: ic = ise(tut_, kapa(i, True), f"subtract_from_variable = {{ {V}zg{i} = 1 }}\n" + ise(va(f"{V}zg{i}", 1), kapa(i, False)))
    else: ic = ise(bozuk, kapa(i, False), f"subtract_from_variable = {{ {V}zg{i} = 1 }}\n" + ise(va(f"{V}zg{i}", 1), kapa(i, True)))
    return ise(es(f"z{i}", 1), ic)
E_["sozler_gun"] = "".join(vade(i) for i in SOZ)

# ---------------------------------------------------------------- Kabine: atama gerçek yetki devridir. Boş koltuk (istifa, 0) değişiklik de söz bozma da sayılmaz; yeni bakan gelince sayılır
TOPRAKCI = "OR = {\n" + gir(KOL("tarim", 1) + KOL("tarim", 3)) + "\n}\n"; SAHIPCI = "OR = {\n" + gir(KOL("tarim", 2) + KOL("tarim", 6)) + "\n}\n"
def ses(**k): return "".join(ek("s_" + a, n) + sinir("s_" + a, -100, 100) + kur_("n_" + a, s) for a, (n, s) in k.items())
E_["kabine"] = ise(vu("t45_kl_tarim", 1) + f"NOT = {{ check_variable = {{ {V}bakan = t45_kl_tarim }} }}\n", f"set_variable = {{ {V}bakan = t45_kl_tarim }}\n" + bayrak(V + "degisti") + ise(SAHIPCI, ses(aga=(20, 13), kadro=(-20, 13), koy=(-8, 13))) + ise(TOPRAKCI, ses(aga=(-12, 13), kadro=(18, 13))))

# ---------------------------------------------------------------- Saha: ayda bir. yer = gerçek, defter = Ankara'ya yazılan
hiz = kur_("hiz", 1) + "".join(ise(k, ek("hiz", n)) for k, n in (
    (_b("t45_toprak_ciddi"), 1), (_b(V + "hazir"), 1), (_b(V + "kredi"), 1), (_b(V + "17"), 2), (_b(V + "kom_kadro"), 1), (_b(V + "kom_parti"), 1), (_b(V + "kom_aga"), -1), (_b(V + "ertelendi"), -1),
    (TOPRAKCI, 1), (SAHIPCI, -1), ("check_variable = { t45_mk_yon_tarim = 1 }\n", 1), (vu(V + "s_kadro", 30), 1), (va(V + "s_kadro", 0), -1), (va(V + "s_aga", -10), -1), (va(V + "s_aga", -50), -1), (va("t45_kurum", 20), -1), (vu("t45_kurum", 35), 1), (va(V + "bilgi", 35), -1),
    (vu(V + "yok", 125), -1), (vu(V + "yok", 145), -1), (_b(V + "zor"), -1)))   # 110 o yılın olağan sayısıdır (77-171), ceza ancak fazlasına; zorla getirilen de ağırdan alır
E_["saha_ay"] = (hiz + sinir("hiz", 0, 8) + ek("yer", f"{V}hiz") + ek("defter", f"{V}hiz")
    + ise(va(V + "bilgi", 55), f"set_variable = {{ {V}h = 55 }}\nsubtract_from_variable = {{ {V}h = {V}bilgi }}\nmultiply_variable = {{ {V}h = 0.12 }}\n" + ek("defter", f"{V}h"))
    + "".join(ise(es("kapsam", n), sinir("yer", 0, c)) for n, c in ((1, 45), (2, 75), (3, 100))) + sinir("defter", 0, 100)
    + ise(vu(V + "hiz", 4), ses(koy=(3, 19)), ise(va(V + "hiz", 2), ses(koy=(-3, 18)))) + ise(_b(V + "17"), ses(aga=(-1, 17)))
    + ise(va(V + "bilgi", 60), ek("bilgi", 1)) + ise(vu(V + "yer", 26) + _nb(V + "tapu"), bayrak(V + "tapu")) + "t45_ir_karsilik = yes\nt45_dp_hesap = yes\n")   # karsilik: sahip.py; Sandık Hesabı: toprak_oy.py

# ---------------------------------------------------------------- Aktörlerin kendi hamleleri. Oyuncu istemese de sıra gelir.
ONCE, SAHA = va(V + "asama", 3), es("asama", 3)
def bir(no): return _nb(f"{V}o{no}")
GIR = {  # olay: (ağırlık, koşul)
    7032: (45, ONCE + es("kapsam", 3) + vu(V + "gun", 4) + va(V + "s_aga", -15) + "date > 1945.6.11\n" + bir(7032)),
    228: (40, ONCE + va(V + "s_aga", -20) + bir(228)),
    7021: (28, SAHA + va(V + "s_aga", 20) + vu(V + "itibar", 30) + es("z5", 0) + es("z4", 0) + KOL("tarim", 1) + bir(7021)),
    7022: (26, SAHA + vu(V + "s_kadro", 15) + es("z4", 0) + es("z5", 0) + KOL("tarim", 1) + bir(7022)),
    7023: (30, SAHA + vu(V + "devir", 15) + vu(V + "bilgi", 45) + bir(7023)),
    7024: (24, SAHA + va(V + "s_kadro", 15) + bir(7024)),
    7025: (20, SAHA + va(V + "s_tic", 25) + bir(7025)),
    7026: (24, SAHA + bir(7026) + _nb(V + "kom_kadro") + _nb(V + "kom_aga")),
    7027: (34, va(V + "s_muh", 0) + "date > 1945.6.13\n" + _nb("t45_dp_kuruldu") + bir(7027)),
    7028: (30, SAHA + vu(V + "s_koy", 30) + va(V + "yer", 30) + "date > 1945.9.1\n" + bir(7028)),
    7029: (30, va(V + "s_koy", 5) + "date > 1945.9.1\n" + bir(7029)),
    7030: (18, SAHA + _b(V + "pesin") + "date > 1945.8.1\n" + bir(7030)),
    7031: (26, es("asama", 2) + va(V + "s_kadro", 45) + "date > 1945.8.1\n" + bir(7031))}
gizli_devir = f"modifier = {{\n\tfactor = 0\n{gir(degil(vu(V + 'asama', 1) + va(V + 's_aga', 10)))}\n}}\n" + ek("devir", 8)   # kimseye haber vermeden
E_["sira_gel"] = "random_list = {\n" + "".join(f"\t{w} = {{\n\t\tmodifier = {{\n\t\t\tfactor = 0\n{gir(degil(k), 3)}\n\t\t}}\n\t\tset_country_flag = {V}o{n}\n\t\tcountry_event = {{ id = t45.{n} }}\n\t}}\n" for n, (w, k) in GIR.items()) + f"\t25 = {{\n{gir(gizli_devir, 2)}\n\t}}\n\t4 = {{ }}\n}}\n" + f"set_variable_to_random = {{ var = {V}sira min = 26 max = 48 integer = yes }}\n" + ise(es("asama", 1), f"set_variable_to_random = {{ var = {V}sira min = 9 max = 17 integer = yes }}\n")   # kanun tartışılırken herkes daha aceleci

E_["gun_"] = ("t45_ir_kabine = yes\nt45_ir_sozler_gun = yes\n"
    + ise(ONCE + vu(V + "gun", 1), f"subtract_from_variable = {{ {V}gun = 1 }}\n" + ise(va(V + "gun", 1), "t45_ir_oyla = yes\n"))
    + f"subtract_from_variable = {{ {V}sira = 1 }}\n" + ise(va(V + "sira", 1), "t45_ir_sira_gel = yes\n")
    + ise(SAHA, f"subtract_from_variable = {{ {V}ay = 1 }}\n" + ise(va(V + "ay", 1), kur_("ay", 30) + "t45_ir_saha_ay = yes\n"))
    + ise("date > 1947.5.31\n", kur_("asama", 4) + "t45_ir_karsilik_bitir = yes\n" + is_sil(OYLA_AD) + olay("t45.7090")) + "t45_ir_gor = yes\n")
E_["gunluk"] = ise(_nb(V + "basladi") + "date < 1945.6.20\n", "t45_ir_kur = yes\n") + ise(_b(V + "basladi") + va(V + "asama", 4), ise(veya(ACIK, SAHA + _nb("t45_cunta")), "t45_ir_gun_ = yes\n", kur_("asama", 5) + is_sil(OYLA_AD)))

# Eski dosyaların bu sisteme bıraktığı izler (odaklar.py, ilkhafta.py, plan.py çağırır)
def _ol(e): return ise(_b(V + "basladi"), e)
E_["hazirlik"] = bayrak(V + "hazir") + _ol(ses(kadro=(8, 21)))
E_["onyedi"] = bayrak(V + "17") + _ol(ses(aga=(-25, 17), koy=(20, 17), kadro=(5, 17), tic=(-8, 17)))
E_["olcum"] = _ol(ek("yer", 7) + ek("defter", 7)); E_["olcum_az"] = _ol(ek("yer", 5) + ek("defter", 5)); E_["olcum_dogru"] = _ol(ek("bilgi", 15) + sinir("bilgi", 0, 100) + ek("yer", 2) + ek("defter", 2))
E_["yukaridan"] = bayrak(V + "gecti") + bayrak(V + "17") + _ol(kur_("kapsam", 3) + ek("yer", 30) + ek("defter", 30) + ise(va(V + "asama", 3), kur_("asama", 3)))
E_["bagis"] = _ol(ses(aga=(35, 15), koy=(-22, 16), kadro=(-22, 16), tes=(-5, 16)) + kur_("asama", 2) + kur_("gun", 0) + bayrak(V + "ertelendi") + f"clr_country_flag = {V}tarihi\nclr_country_flag = {V}degisti\n") + is_sil(OYLA_AD)
E_["bagisret"] = _ol(ses(aga=(-10, 14)))
loc("t45_ir_bagis_tt", "Tasarı §Ygündemden çekilir§!. Toprak sahipleri §Gyumuşar§!; bakanlık kadrosu ile köylü §Rkırılır§!."); loc("t45_ir_bagisret_tt", "Toprak sahipleri: §Rsertleşir§!. Oylama takvimi değişmez.")
loc("t45_ir_hazirlik_tt", "§YToprak kanunu:§! ölçecek ve dağıtacak teşkilat hazır. Kanun çıkarsa saha daha hızlı yürür."); loc("t45_ir_onyedi_tt", "§YOn yedinci madde işletilir.§! Sahiplere verilmiş ters bir söz varsa bozulur.")
loc("t45_ir_kanun_var_tt", "Toprak kanunu Meclis'ten geçti ve on yedinci madde metinde duruyor"); loc("t45_ir_kanun_tt", "Toprak kanunu Meclis'ten geçti")

# ================================================================ 1. Devralınan dosya
O("t45.7000", "Masada Bulduğun Tasarı", "Çiftçiye toprak dağıtılması hakkındaki tasarı 14 Mayıs'tan beri kürsüde. On yedinci madde 321 imzalı bir önergeyle yeniden yazıldı, hükümet de arkasında durdu; 4 Haziran'da kabul edildi. Birinci görüşme ertesi gün bitti, son oylama 11 Haziran'a kondu.\\n\\nMadde kısa: ortakçının, kiracının, tarım işçisinin sürdüğü arazi, sahibine elli dönümden az olmayan bir pay bırakılarak ona verilebilir. Kürsüde en sert itiraz Adana ve Ege'den geldi. Bu metni sen yazmadın, ama oylama senin dönemine düşüyor. Takvim nasıl işleyecek?", [
    ("Tasarı bu hâliyle, 11 Haziran'da oylansın. (Tarihî)", gizli(bayrak(V + "tarihi")) + TARIHI_GUN, 12),
    ("İtiraz edilen maddelere bir daha bakılsın.", takvim(30) + tut(aga=(10, 1), kadro=(-8, 2)), 4),
    ("Görüşme ertelensin, önce mutabakat.", gizli(bayrak(V + "ertelendi") + kur_("asama", 2)) + tut(aga=(20, 15), muh=(8, 15), kadro=(-15, 16), koy=(-18, 16)) + pp(25), 3)], R("meclis2"), {
    "n": "Tek partinin Meclis'inde hayır oyu nadirdi. Pazarlık kürsüden önce biterdi: komisyonda, imza toplanan koridorda, Başbakan'ın odasında."})

# ================================================================ 2. Oyuncunun dört hamlesi
def VAZ(n): return ("Şimdi değil.", gizli(f"clr_country_flag = {V}y{n}\n"), 1)
O("t45.7010", "Mülkiyetten Taviz", "Kamulaştırma bahsi açıldığında toprak sahibi mebusların sorusu hep aynı yere geliyor: sahibine ne kalacak, kim seçecek, hangi büyüklükten başlanacak?\\n\\nMetinden ne çıkarsan kürsü yumuşar, tarla daralır. Metne dokunmadan söz de verebilirsin; o zaman kanun kitapta başka, köyde başka olur. Ne vereceksin?", [
    ("Sahibine kalan pay büyüsün.", HAMLE + ipucu("k2", "Kanunun kapsamı §Ydaralır§!.") + gizli(kur_("kapsam", 2)) + tut(aga=(28, 1), tic=(10, 1), muh=(10, 1), kadro=(-15, 2), koy=(-15, 2)) + pp(-15), 6, es("kapsam", 3)),
    ("On yedinci madde çıksın, beş bin dönümden başlansın.", HAMLE + ipucu("k1", "Kanunun kapsamı §Rçok daralır§!: ortakçının sürdüğü tarla dışarıda kalır.") + gizli(kur_("kapsam", 1)) + tut(aga=(50, 1), tic=(15, 1), muh=(15, 1), kadro=(-35, 2), koy=(-40, 2)) + pp(-10), 3, vu(V + "kapsam", 2)),
    ("Madde kalsın, işletilmeyeceğine söz ver.", HAMLE + soz(1) + tut(aga=(30, 24), kadro=(-8, 2)), 4, es("kapsam", 3) + _nb(V + "17") + OLUR(1)), VAZ(1)], R("p_uran"), {
    "n": "Kanunun iki yüzü vardı: beş bin dönümün üstüne dokunan hükümler ve büyüklüğe bakmadan işleyeni sayan on yedinci madde. 1950'de kaldırılan ikincisiydi."})
O("t45.7011", "Tazminat ve Kredi", "Tasarıya göre alınan toprağın bedeli yirmi yıla yayılan devlet tahviliyle ödenecek. Toprak sahibi kâğıt istemediğini söylüyor, tüccar kâğıdın kaça kırılacağını soruyor.\\n\\nÖbür uçta toprağı alacak olan var. Tapusu olacak; öküzü, tohumu, hasada kadar yiyeceği yok. Maliye, kasada hepsine yetecek para bulunmadığını bildirdi. Para kime gidecek?", [
    ("Bedelin yarısı peşin ödensin.", HAMLE + borc(5) + gizli(bayrak(V + "pesin")) + tut(aga=(25, 3), tic=(12, 3), koy=(-5, 3)), 4, _nb(V + "pesin")),
    ("Köylüye tohum ve öküz kredisi sözü ver.", HAMLE + soz(3) + tut(koy=(20, 4), kadro=(12, 4), tic=(-5, 4)), 6, OLUR(3)),
    ("Bankalar tahvili teminat sayacak, söz ver.", HAMLE + soz(7) + tut(tic=(30, 24), aga=(10, 3)), 5, OLUR(7)), VAZ(2)], R("ziraatb"), {
    "n": "Meclis son anda tahvilin ilk bin lirasının peşin ödenmesini kabul etti. Kanun kredi de vaat ediyordu. 1947-50 arasında toprak alanların küçük bir bölümü kredi alabildi; aile başına ortalama iki yüz lira kadardı."})
O("t45.7012", "Parti Disiplini", "Herkes aynı partiden. Grupta karar alırsın, kimse ayağa kalkıp hayır demez; en fazla o gün hasta olur. Genel Sekreterlik iki taslak hazırladı: biri grup kararı, öteki gelmeyenlerin adını Divan'a isteyen bir yazı. Aday listesini de Divan yapıyor.\\n\\nYazının altına not düşülmüş: bu yazı gittikten sonra illerden gelen raporlarda herkes kanunu destekliyor görünür. Disiplin nereye kadar?", [
    ("Grup kararı alınsın.", HAMLE + ipucu("dis1", "Oylamaya katılım §Gartar§!.") + gizli(ek("disiplin", 0.10)) + tut(tes=(12, 5), muh=(-15, 5), aga=(-6, 5)) + haber(-15), 6),
    ("Gelmeyenin adı bir sonraki aday listesine yazılmasın.", HAMLE + ipucu("dis2", "Oylamaya katılım §Gçok artar§!.") + gizli(ek("disiplin", 0.28) + bayrak(V + "zor")) + tut(tes=(5, 6), muh=(-35, 6), aga=(-20, 6)) + haber(-35) + rejim(-0.03) + gizli(ek("devir", 8)), 2),
    ("Takrir grupta reddedilmeyecek, söz ver.", HAMLE + soz(6) + tut(muh=(35, 24), tes=(-12, 23)), 4, "date < 1945.6.11\n" + OLUR(6)),
    VAZ(3)], R("meclis28"), {
    "n": "Gerçekte tasarının metni parti grubuna hiç getirilmedi; Kemalettin Kamu bundan 4 Haziran'da kürsüden yakındı. Hayır demenin bedeli ise biliniyordu: aday listesini Parti Divanı belirlerdi."})
O("t45.7013", "Komisyona Geri", "Tasarı geçici komisyona dönerse takvim en az üç hafta uzar. Raporu kimin yazacağı, kaç madde değişeceğinden önemli: komisyon masaya hangi rakamların konacağını da seçer.\\n\\nElde otuz yedi ilin anketi var; altmış bir bin aile büsbütün topraksız görünüyor. Ankete itiraz eden de var, onu kürsüde okumak isteyen de. Raporu kim yazsın?", [
    ("Bakanlığın adamları yazsın.", HAMLE + takvim(24) + gizli(ise(va(V + "kapsam", 3), ek("kapsam", 1))) + ipucu("rk", "Kanunun kapsamı daralmışsa bir basamak §Ggenişler§!.") + tut(kadro=(22, 7), koy=(6, 9), aga=(-18, 8)), 4),
    ("Toprak sahibi mebuslar yazsın.", HAMLE + takvim(24) + gizli(ise(vu(V + "kapsam", 2), ek("kapsam", -1))) + ipucu("ra", "Kanunun kapsamı bir basamak §Rdaralır§!.") + tut(aga=(38, 7), tic=(6, 9), kadro=(-22, 8), koy=(-15, 8)), 3),
    ("İki taraf birlikte, anketi açıp yazsın.", HAMLE + takvim(30) + haber(18) + tut(aga=(10, 9), kadro=(6, 9), tes=(8, 9), muh=(12, 9), tic=(6, 9)) + pp(-25), 5), VAZ(4)], R("meclisbahce"), {
    "n": "On yedinci madde komisyondan bir hâlde çıktı, Genel Kurul'da başka hâl aldı. Bir kanunun tarihi çoğu zaman tek bir maddenin kaç kez yazıldığıdır."})

# ================================================================ 3. Oylama
KAPS = metin("IrKapsam", (es("kapsam", 3), "On yedinci madde metinde duruyor: işleyenin sürdüğü tarla ona verilebilir."), (es("kapsam", 2), "On yedinci madde kaldı, sahibine bırakılan pay büyütüldü."), ("", "On yedinci madde metinden çıktı; dağıtım hazine toprağı ile en büyük çiftliklere kaldı."))
YOKLUK = metin("IrYokluk", (vu(V + "yok", 125), "Salondan çıkanlar kabul sayısını değil, gelmeyenlerin adlarını konuşuyordu. Birkaçı o sabah ilinin trenine binmiş."), (vu(V + "yok", 92), "Gelmeyenlerin çoğu izinli ya da görevde. Kanunu kürsüde en sert eleştirenler de hayır demedi, gelmedi."), (_b(V + "zor"), "Salon doluydu. Kimse niçin geldiğini söylemedi."), ("", "Salon doluydu. Kürsüde itiraz edenlerin bir kısmı da kabul verdi."))
BAS = bayrak("t45_toprak_ciddi")
O("t45.7005", "Açık Oyun Sonucu", f"TÜRKİYE BÜYÜK MİLLET MECLİSİ. Zabıt özeti.\\n\\nÇiftçiyi Topraklandırma Kanunu kabul edildi. Üye sayısı 455. Kabul: [?{V}kabul|0]. Ret: yok. Oya katılmayan ve boş: [?{V}yok|0].\\n\\n{KAPS} {YOKLUK}\\n\\nKanunu yürütecek olan Bakanlar Kurulu. İlk emir ne olacak?", [
    ("Kadastro ekipleri bu yaz köye insin.", BAS + borc(2) + ist(-0.02) + tut(koy=(10, 19), aga=(-8, 19), kadro=(8, 19)), 5),
    ("Önce teşkilat kurulsun, sonra ölçü.", kurum(2) + pp(-25) + gizli(bayrak(V + "mudur")) + tut(kadro=(18, 21), koy=(-6, 18)), 6),
    ("Hazine toprağından başlansın.", saha(5) + tut(aga=(15, 1), koy=(-10, 2), kadro=(-5, 2)), 8),
    ("Kanun çıktı, uygulamayı zamana bırakalım. (Tarihî)", ist(0.02) + pp(25) + tut(aga=(10, 15), koy=(-10, 18), kadro=(-12, 18)), 12)], R("ulusmeclis"), {
    "n": "11 Haziran 1945'te 455 üyeden 345'i oy verdi, hepsi kabul dedi; 104 kişi katılmadı, bu o yıl olağan bir sayıydı. Ama Menderes, Koraltan, Köprülü, Sazak ve Bayar mazeretsiz yoktu. İki hafta önce bütçeye hayır diyebilmişlerdi.",
    "k": "Toprak reformu Atatürk'ün 1937 Meclis konuşmasındaki vasiyetiydi: topraksız çiftçi bırakılmamalı. Onu kendi sıralarımızdaki ağalar boğdu.",
    "m": "Jandarma dipçiğiyle vergi toplayan devlet birden köylünün dostu kesildi. Köylü tapudan önce bir gün rahat bırakılmak istiyordu.",
    "t": "Köy, milletin ruh köküdür. Ona toprak vermek iyi; ruhunu Ankara'dan gönderilen broşürle değiştirmeye kalkmak başka.",
    "s": "Ağanın partisi ağanın toprağını dağıtmaz. On yedinci maddenin altına imza atanların yarısı, maddenin uygulanmamasını da bekliyor."})
NEDEN = metin("IrNeden", (va(V + "s_kadro", 0), "Bakanlığın kendi adamları bu metni tanımadıklarını söylüyor."), (va(V + "itibar", 35), "Verilen sözlerin tutulmadığı konuşuluyor; kimse yeni bir söze dayanarak gelmek istemiyor."), (va(V + "s_tes", 0), "Taşra mebusları o hafta illerinde işleri olduğunu bildirmiş."), ("", "Toprak sahipleriyle tüccarlara yakın mebuslar aynı hafta için izin istemiş."))
O("t45.7006", "Gündemden Çıkan Madde", f"Grup başkanvekilinin notu: “Oya konursa geçer, hayır diyen çıkmaz. Ama bugün salona [?{V}kabul|0] kişi gelir. O kadar boş sırayı gazeteler de sayar.”\\n\\n{NEDEN} Tasarı oya konmadan gündemden çıkarıldı; gerekçe olarak metnin yeniden incelenmesi yazıldı. Hiçbir şey değişmeden geri gelirse aynı izin kâğıtları da geri gelir. Şimdi ne yapılacak?", [
    ("İzin isteyenlerle tek tek görüşülsün.", haber(12) + pp(-30) + tut(tes=(8, 9), tic=(6, 9), kadro=(6, 9)) + DEG, 6),
    ("İzin isteyenlerin listesi grupta okunsun.", haber(-20) + tut(aga=(-10, 6), muh=(-15, 6), tes=(6, 5)), 3),
    ("Dosya bir süre beklesin.", ist(0.01) + tut(aga=(10, 15), koy=(-15, 16)), 6)], R("eskimeclis"), {
    "n": "Bu oyun gerçeğinden burada ayrıldı: 1945'te tasarı oya kondu ve ret almadan geçti. O yıl açık oylamada hayır çıkması nadirdi; 29 Mayıs bütçesinde beş kişi ret vermiş, bu bile olay olmuştu."})

# ================================================================ 4. Aktörlerin kendi hamleleri (KUR: sahne kurgudur)
BAKAN_AD = "Cavit Oral"
O("t45.7021", "Koltuk Konuşması", "Seyhan ve Aydın'dan gelen mebuslar randevuyu bakanla değil, seninle istedi. Kanuna bir şey demediler; kanunu kimin yürüteceğini konuşmak istiyorlar.\\n\\nÖnerdikleri ad Cavit Oral. Oral on yedinci maddeye kürsüde karşı çıkmıştı, tarlayı da bilir. Bakan değişirse onların işi kolaylaşır, toprakçı kadronun elindeki dosya el değiştirir. Ne cevap vereceksin?" + KUR, [
    ("Bakanlık sizden birine verilecek.", soz(4) + tut(aga=(25, 24), kadro=(-15, 23)), 4, OLUR(4)), ("Bakan yerinde kalıyor.", tut(aga=(-15, 23), kadro=(10, 21)), 6), ("Bakan kalsın, komisyona adamınızı yazdırın.", gizli(bayrak(V + "kom_aga")) + tut(aga=(15, 21), kadro=(-15, 22), koy=(-10, 22)), 4, _nb(V + "kom_kadro"))], R("p_oral"), {
    "n": "Gerçek olan: kanunu hazırlayan Şevket Raşit Hatipoğlu sonraki yıllarda bakanlıktan ayrıldı; 17. maddeye kürsüde karşı çıkan Cavit Oral 1948'de Tarım Bakanı oldu."})
O("t45.7022", "Dairenin Dilekçesi", "Tarım Bakanlığı'nın toprak işlerine bakan memurları bir yazı gönderdi. Dört imza, tek sayfa. Kanunu ölçmeye başladıklarını, yarısında başka bir bakanla karşılaşırlarsa ölçüyü baştan alacaklarını yazıyorlar.\\n\\nYazının isteği açık: dağıtım bitene kadar bakanlık toprağı bilen kadroda kalsın. Kabul edersen başkasına bu koltuğu söz veremezsin. Yazıya ne karşılık verilecek?" + KUR, [
    ("Bakanlık sizde kalacak, söz.", soz(5) + gizli(bayrak("t45_kl_sec_tarim")) + tut(kadro=(25, 24), aga=(-12, 23)), 5, OLUR(5)), ("Kadro verelim, koltuk sözü vermeyelim.", borc(1) + kurum(1) + tut(kadro=(10, 21)), 6), ("Memur bakan seçmez.", tut(kadro=(-22, 23), aga=(6, 1)), 3)], R("p_sevket_rasit_hatipoglu"), {
    "n": "Gerçek olan: Toprak İşleri Genel Müdürlüğü Temmuz 1945'te 4784 sayılı kanunla kuruldu. Kanundan kısa süre sonra bakan değişti, dağıtım 1947'yi bekledi. Dilekçe kurgudur."})
O("t45.7023", "Tapu Dairesinde Kalabalık", "Üç ilin tapu müdürü aynı hafta aynı şeyi bildirdi: büyük çiftliklerin kaydı bölünüyor. Yeni sahipler yeğen, damat, kâhya; hepsi aynı adreste oturuyor.\\n\\nKayıtlar usulüne uygun. Kanun yürürlüğe girdiğinden beri sessizce sürüyormuş; hiç kimse hükümetten bir şey istememiş, yalnızca tarlalar kâğıt üstünde küçülmüş. Bu devirler ne olacak?" + KUR, [
    ("Haziran'dan sonraki devirler yok sayılsın.", kurum(1) + pp(-30) + gizli(kur_("devir", 4)) + tut(aga=(-25, 20), koy=(12, 19)), 4), ("Yenisi durdurulsun, eskisi kalsın.", pp(-15) + gizli(ek("devir", -5)) + tut(aga=(-8, 20)), 7), ("Usulüne uygunsa karışılmaz.", tut(aga=(12, 15), kadro=(-12, 23), koy=(-8, 18)) + gizli(ek("devir", 8)), 4)], R("ankaraev"), {
    "n": "Gerçek olan: toprak reformu konuşulan hemen her ülkede kanun çıkmadan ya da çıkar çıkmaz mülkler kâğıt üstünde bölündü. Bu üç il ve kayıtlar kurgudur."})
O("t45.7024", "Evrak Yolda", "Kanunun nasıl uygulanacağını gösteren tüzük taslağı altı haftadır imzada. Bir daire ötekinin görüşünü istemiş, öteki aslını. Kimse karşı çıkmıyor; yalnızca kimse altına ilk imzayı koymak istemiyor.\\n\\nMüsteşarın notu kısa: sahada iş yapanın arkasında durulmayacağı düşünülüyor. Tüzük nasıl çıkacak?" + KUR, [
    ("İmzayı Bakanlar Kurulu atsın, sorumluluk bizde.", pp(-25) + kurum(1) + tut(kadro=(25, 21)) + saha(2), 5), ("İmzalamayan daire açığa alınsın.", haber(-20) + tut(kadro=(-10, 6)) + saha(4), 3), ("Sırası gelince çıkar.", tut(kadro=(-8, 18), aga=(8, 15)), 6)], R("ankcadde"), {
    "n": "Gerçek olan: kanun Haziran 1945'te çıktı, uygulama 1947'de başlayabildi. Reformu kürsüde durduramayanın elinde hâlâ takvim vardı. Yazışma kurgudur."})
O("t45.7025", "Tahvilin Fiyatı", "İstanbul'da iki banka ile bir zahire tüccarı daha basılmamış toprak tahviline fiyat biçmiş: yazılı değerinin altında. Duyan toprak sahibi, devletin kendisine ucuz kâğıt vereceğini söylüyor.\\n\\nTicaret Odası'nın teklifi hazır: bankalar kâğıdı teminat sayarsa fiyat düşmez. Karşılığını Hazine taşır. Bu kâğıda kim kefil olacak?" + KUR, [
    ("Hazine kefil. Bankalar teminat saysın.", borc(4) + gizli(bayrak(V + "tahvil")) + tut(tic=(25, 25), aga=(10, 25)), 5), ("Fiyatı düşük tutanı Ticaret Bakanlığı çağırsın.", haber(-10) + tut(tic=(-25, 23), koy=(5, 25)), 3), ("Kâğıt piyasasına karışılmaz.", tut(tic=(-6, 25), aga=(-12, 25)), 6)], R("merkezbank"), {
    "n": "Gerçek olan: kanunun 45. maddesi bedelin yirmi yıllık “Toprak tahvilleri” ile ödenmesini öngörüyordu. Fiyat konuşması kurgudur."})
O("t45.7026", "İlçeden Gelen Liste", "Bir ilçe başkanı, toprak verilecek ailelerin listesini kanunla birlikte yollamış. Yirmi dokuz ad. Kaymakam karşılaştırmış: on bir aile partinin ocak üyesi, dördünün zaten tarlası var.\\n\\nTeşkilat, köyü kendilerinin tanıdığını söylüyor; listeyi memur yaparsa partinin köyde yüzü kalmaz. Köy komisyonunu kim kuracak?" + KUR, [
    ("Partinin bir sandalyesi olacak, söz.", soz(8) + gizli(bayrak(V + "kom_parti")) + tut(tes=(25, 24), koy=(-8, 22), kadro=(-8, 22)), 5, OLUR(8)), ("Listeyi memur ve öğretmen yapsın.", gizli(bayrak(V + "kom_kadro")) + tut(tes=(-25, 22), kadro=(15, 21), koy=(12, 21)) + pp(-20), 5), ("Liste köy meydanında okunsun, itiraz orada.", haber(12) + tut(koy=(15, 21), tes=(-12, 22)) + pp(-10), 4)], R("adana43c"), {
    "n": "Gerçek olan: dağıtımı toprak komisyonları yaptı; 1947-50 arasında bir komisyon yılda ortalama dokuz köye yetişebildi. İlçe ve liste kurgudur."})
O("t45.7027", "İki Ayrı Dilekçe", "Partinin içindeki itirazcılar iki şeyi aynı nefeste söylüyor: seçim, basın ve dernek serbest olsun; toprak kanunu da geri alınsın. Birincisini isteyen herkes ikincisini istemiyor.\\n\\nGrup yönetimi ikisine tek cevap hazırladı. Ayrı ayrı cevap verirsen itirazcılar da ayrılabilir. Tek cevap verirsen toprak sahibi ile hürriyet isteyen aynı masaya oturur. Nasıl cevap verilecek?" + KUR, [
    ("Hürriyet bahsi görüşülsün, toprak geri alınmaz.", rejim(0.05) + bati(2) + pp(-30) + tut(muh=(32, 27), aga=(-10, 23), tes=(-8, 23)), 5), ("Toprakta geri adım, hürriyette değil.", ipucu("k_bir", "Sahadaki iş §Ryavaşlar§!.") + gizli(ek("yer", -4) + ek("defter", -4)) + tut(aga=(22, 1), muh=(-6, 23), koy=(-18, 2), kadro=(-12, 2)), 4), ("İkisine de hayır.", pp(20) + haber(-10) + gizli(bayrak(V + "cephe")) + tut(muh=(-22, 23), aga=(-12, 23)), 6)], R("p_menderes"), {
    "n": "Gerçek olan: kanuna en sert karşı çıkanlardan Menderes ile Koraltan, Dörtlü Takrir'i de imzaladı. Hürriyet isteği gerçekti, toprak kaygısı da. Dilekçe kurgudur."})
O("t45.7028", "Sürülen Tarla", "Kanunu duyan otuz kadar aile, yıllardır yarıya sürdüğü tarlayı bu yıl kendi adına sürmüş. Muhtar tutanak tuttu, tarla sahibi kaymakama dilekçe verdi. Aileler kanunun geçtiğini gazeteden okuttuklarını söylüyor.\\n\\nTapu yok, ölçü yok, kanun var. Kaymakam telefonda bekliyor: hangi tarafa adam gönderecek?" + KUR, [
    ("Ölçü ekibi gönder. Bu tarla bu yıl ölçülecek, söz.", soz(2) + tut(koy=(20, 24), aga=(-20, 24)), 5, OLUR(2) + es("kapsam", 3)), ("Jandarma gitsin, tarla boşaltılsın.", haber(-15) + tut(koy=(-40, 26), aga=(20, 15)) + ist(-0.01), 4), ("Hasat kaldırılsın, ürünün yarısı emanete alınsın.", pp(-25) + tut(koy=(-5, 18), aga=(-5, 20)), 6)], R("koykadin"), {
    "n": "Gerçek olan: kanun ortakçının sürdüğü tarlayı ona verme yolunu açtı, ama bu hüküm neredeyse hiç işletilmedi. Köy ve aileler kurgudur."})
O("t45.7029", "Kaydını Aldıranlar", "Nüfus müdürlüğünün üç aylık cetveli: aynı dört köyden elli iki aile kaydını şehre aldırmış. Gerekçe sütununda tek kelime yazıyor: iş.\\n\\nÖğretmenin eklediği notta başka bir şey var. Köyde toprak dağıtılacağı söylenmiş, ekip beklenmiş, ekilmeyen tarlanın kirası yine istenmiş. Kalanlara ne söylenecek?" + KUR, [
    ("Yol ve tohum için para ayrılsın.", borc(3) + tut(koy=(22, 4)), 5), ("Muhtarlara yazı: dağıtım sürüyor.", haber(-8) + tut(koy=(-8, 18)), 5), ("Gidene engel olunmaz.", pop("democratic", 0.01) + tut(koy=(-15, 18)) + pp(15), 4)], R("yukgari"), {
    "n": "Gerçek olan: köyden kente büyük göç 1950'lerde hızlandı. Cetvel ve köyler kurgudur; beklentinin boşa çıkmasının da yola çıkaran bir sebep olduğu bilinir."})
O("t45.7030", "Bütçede İki Kalem", "Genelkurmay'dan gelen yazı kısa. Toprak bedelinin yarısını peşin ödeyen karar, bu yılın giyim ve yem ödeneğiyle aynı aya düşüyor. Ordu hâlâ silah altında, sınırda iki kış geçirdi.\\n\\nYazıda kanun hakkında tek söz yok. Ordu toprağı tartışmıyor, parayı soruyor. Hangi kalem bekleyecek?" + KUR, [
    ("Peşin ödeme seneye kalsın.", gizli("clr_country_flag = " + V + "pesin\n") + tut(aga=(-25, 12), tic=(-10, 12)) + guven(-6), 5), ("Ordunun kalemi beklesin.", subay(6) + sd(-0.01), 4), ("İkisi de ödensin, borçla.", borc(5), 6)], R("sarikamis3"), {
    "n": "Gerçek olan: 1945'te ordunun büyük kısmı hâlâ silah altındaydı ve savunma bütçenin en büyük kalemiydi. Yazışma kurgudur."})
O("t45.7032", "Komisyondan Dönen Madde", "Geçici Komisyon dün gece bir kez daha toplandı. Masaya gelen nüshada on yedinci maddenin altına kurşun kalemle bir fıkra eklenmiş: sahibine kalacak pay büyüyor.\\n\\nFıkrayı kimin yazdığını soran olmadı. Toplantıda herkes kanundan yana konuşmuş, sonra herkes bir kelime değiştirmiş. Metin bu gece basılacak. Hangi nüsha matbaaya gidecek?" + KUR, [
    ("Fıkra kalsın, metin böyle basılsın.", ipucu("k2", "Kanunun kapsamı §Ydaralır§!.") + gizli(kur_("kapsam", 2)) + DEG + tut(aga=(22, 1), tes=(6, 9), koy=(-12, 2), kadro=(-12, 2)), 5),
    ("Eski nüsha basılsın. Komisyona ben gideceğim.", pp(-25) + tut(aga=(-14, 23), tes=(-8, 23), kadro=(10, 21)), 5),
    ("Fıkranın sahibi çıkıp kürsüde savunsun.", haber(12) + pp(-15) + tut(muh=(10, 10), aga=(-6, 23), tes=(-12, 23)), 4)], R("dizgi"), {
    "n": "Gerçek olan: komisyon orta mülke iki bin dönümlük taban koymuştu; Başbakan Saraçoğlu komisyona geldikten sonra taban elli dönüme kadar indi, madde üçüncü kez yazıldı. Fıkra ve gece toplantısı kurgudur."})
O("t45.7031", "Çekmecede Hazır Metin", "Bakanlıktaki kadro beklerken boş durmamış. Gündemden çekilen tasarının yerine yeni bir metin yazmışlar; bedel cetveli, tip sözleşme, köy köy takvim eklemişler.\\n\\nBunu senden izin almadan yaptılar. Metin şimdi üç gazetecinin elinde de var. Tasarı bu hâliyle eskisinden sağlam, ama gündemi artık sen değil onlar belirliyor. Ne yapılacak?" + KUR, [
    ("Metni sahiplen. Hükümetin tasarısı budur.", tut(kadro=(18, 7), tes=(12, 9), aga=(-12, 8), koy=(10, 9)) + DEG + pp(-15), 5), ("Teşekkür et, çekmeceye koy.", tut(kadro=(-15, 23), aga=(8, 15)), 6), ("Kim sızdırdı, bulunsun.", haber(-20) + tut(kadro=(-28, 6)), 3)], R("disisleri"), {
    "n": "Gerçek olan: toprak tasarısı 1930'lardan beri bakanlıklarda yazılıp bekletilmişti. Kanunu yaşatan, hükümetlerden uzun süre masada kalan memurlardı. Bu metin kurgudur."})

# ================================================================ 5. Sahadaki müdahaleler
O("t45.7050", "Kimin Komisyonu", "Köye gidecek komisyon üç kişiden fazla olmayacak; yol parası ona yetiyor. Kimin adı ilk sıraya yazılırsa köy onun sözüne bakacak.\\n\\nTeknisyen ölçüyü bilir, köyü bilmez. Toprak sahibi köyü bilir, ölçüsü kendine göredir. Komisyonun başı kim olacak?", [
    ("Ziraatçı ve kadastrocu.", SHAMLE + gizli(bayrak(V + "kom_kadro") + f"clr_country_flag = {V}kom_aga\n") + tut(kadro=(15, 21), koy=(10, 21), aga=(-12, 22), tes=(-8, 22)) + pp(-25), 6, _nb(V + "kom_kadro")),
    ("Sahiplerin de kabul ettiği biri.", SHAMLE + gizli(bayrak(V + "kom_aga") + f"clr_country_flag = {V}kom_kadro\n") + tut(aga=(28, 21), kadro=(-15, 22), koy=(-15, 22)), 3, _nb(V + "kom_aga")), VAZ(5)], R("adanairmak"), {
    "n": "Toprak komisyonlarının raporu hâlâ arşivdedir: kaç köye gidildiği, kaç günde dönüldüğü, hangi köyde ekibin kimin evinde kaldığı."})
O("t45.7051", "Müfettişin Yolu", f"Defterde iş yürüyor görünüyor. Valilerin yazıları birbirine benziyor, hatta iki ilin yazısında aynı cümle var.\\n\\nMüfettiş gönderirsen gerçeği öğrenirsin; öğrendiğin şey hoşuna gitmeyebilir, kapısı çalınan da bunu unutmaz. Kim gitsin?", [
    ("Maliye müfettişleri, habersiz.", SHAMLE + haber(35) + pp(-25) + ipucu("defter", "Deftere gerçek sayı yazılır.") + gizli(f"set_variable = {{ {V}defter = {V}yer }}\n" + ise(vu(V + "devir", 15) + bir(7023), bayrak(V + "o7023") + olay("t45.7023", 20))) + tut(aga=(-12, 20), tes=(-10, 20), kadro=(-4, 20)), 6),
    ("Parti müfettişleri, kendi illeri dışına.", SHAMLE + haber(12) + pp(-10) + tut(tes=(8, 21), aga=(6, 21)), 5), VAZ(6)], R("ankgar"), {
    "n": "Parti müfettişleri başka illerin mebuslarından seçilirdi, emir verme yetkileri yoktu. Raporlarında yol, doktor, tohum şikâyeti doğru, siyaset kısmı çoğu zaman iyimserdi."})
E_["kredi_ver"] = bayrak(V + "kredi") + _ol(ek("shamle", 1) + ses(koy=(18, 4), kadro=(6, 4)) + "t45_ir_gor = yes\n")
E_["tahvil_ver"] = bayrak(V + "tahvil") + _ol(ek("shamle", 1) + ses(tic=(15, 25), aga=(8, 25)) + "t45_ir_gor = yes\n")

# ================================================================ 6. Sözün vadesi
SOZ_AD = metin("IrSonSoz", *((es("son", i), m) for i, (_, m, *_) in SOZ.items())); KIME = metin("IrKime", *((es("son", i), AK[x[0]][0]) for i, x in SOZ.items()))
O("t45.7040", "Tutulmayan Söz", f"Defterde bir satırın karşısı boş kaldı.\\n\\nSöz: {SOZ_AD}. Muhatap: {KIME}.\\n\\nKimse kapını çalmadı, kimse bağırmadı. Ama bundan sonra masaya koyacağın her söz bu satırla birlikte tartılacak; kabineyi değiştirsen de satır yerinde duruyor. Ne söyleyeceksin?", [
    ("Sözün tutulmadığını açıkça söyle.", guven(6) + pp(-20), 5), ("Şartlar değişti, de.", "", 6), ("Hiçbir şey söyleme.", guven(-5) + pp(10), 3)], GOST)
O("t45.7041", "Kapanan Satır", f"Söz defterinde bir satır kapandı.\\n\\nSöz: {SOZ_AD}. Muhatap: {KIME}. Karşısına “yerine getirildi” yazıldı.", [("Kaydedilsin.", "", 1)], YAZ, {
    "n": "Söz kürsüden verilince iş görürdü: Haziran 1945'te Recep Peker, istediği güvenceyi komisyon sözcüsü tutanağa geçirince önergesini geri çekti."})

# ================================================================ 7. 1947 yazı: icraat raporu
SOZ_SAY = lambda d, n: f"check_variable = {{ var = {V}h_{d} value = {n} compare = greater_than_or_equals }}\n"
E_["rapor_say"] = kur_("h_t", 0) + kur_("h_b", 0) + "".join(ise(es(f"z{i}", 2), ek("h_t", 1)) + ise(es(f"z{i}", 3), ek("h_b", 1)) for i in SOZ)
R1 = metin("IrR1", (_nb(V + "gecti"), "Kanun: çıkmadı. Tasarı hâlâ dosyada."), (es("kapsam", 3) + _b(V + "17"), "Kanun: on yedinci maddesiyle yürürlükte ve işletiliyor."), (es("kapsam", 3), "Kanun: tam metin yürürlükte; on yedinci maddeye bugüne kadar başvurulmadı."), (es("kapsam", 2), "Kanun: yürürlükte, sahibin payı büyütülmüş hâliyle."), ("", "Kanun: yürürlükte; ortakçının sürdüğü toprak kapsam dışında."))
R2 = metin("IrR2", (_nb(V + "gecti") + _b(V + "pesin"), "Bütçe: bedel için ayrılan para kullanılmadı."), (_nb(V + "gecti"), "Bütçe: bu iş için para harcanmadı."), (_b(V + "kredi") + _b(V + "pesin"), "Bütçe: hem eski sahibine hem yeni sahibine ödeme yapıldı, borçla."), (_b(V + "kredi"), "Bütçe: toprak alana tohum ve öküz kredisi açıldı."), (_b(V + "pesin"), "Bütçe: para eski sahibine gitti, yeni sahibine kredi açılamadı."), ("", "Bütçe: krediye karşılık bulunamadı."))
R3 = metin("IrR3", (_nb(V + "gecti"), "Kapasite: ölçüye çıkılmadı."), (vu(V + "yer", 60), "Kapasite: ekipler takvimin önünde; tapular köyde dağıtılıyor."), (f"check_variable = {{ var = {V}fark value = 18 compare = greater_than_or_equals }}\n", "Kapasite: deftere yazılan dağıtımla yerinde bulunan birbirini tutmuyor."), (vu(V + "yer", 25), "Kapasite: dağıtım başladı, ağır yürüyor."), ("", "Kapasite: iki yılda ölçülen köy bir elin parmaklarını geçmiyor."))
R4 = metin("IrR4", (SOZ_SAY("b", 2), "Sözler: birden çok satır boş. Bundan sonra verilecek söze kimse güvenmiyor."), (SOZ_SAY("b", 1) + SOZ_SAY("t", 1), "Sözler: tutulan da var, tutulmayan da."), (SOZ_SAY("b", 1), "Sözler: verilen söz tutulmadı."), (SOZ_SAY("t", 1), "Sözler: verilen tutuldu."), ("", "Sözler: kapanmış satır yok."))
R5 = metin("IrR5", (vu(V + "s_koy", 50), "Topraksız köylü: kanunu kendi kanunu sayıyor."), (vu(V + "s_koy", 10), "Topraksız köylü: bekliyor, umudunu kesmedi."), (vu(V + "s_koy", -30), "Topraksız köylü: kendi işine döndü, sormuyor."), ("", "Topraksız köylü: kandırıldığını söylüyor."))
R6 = metin("IrR6", (_b(V + "cephe") + va(V + "s_muh", -30), "\\n\\nGeriye bakınca: hürriyet isteyenle toprağını koruyan, ikisine birden hayır dendiği gün yan yana geldi."), (vu(V + "ofke", 9), "\\n\\nGeriye bakınca: toprak sahipleri kanuna Meclis'te hayır demedi. Cevaplarını ambarda, tarlada ve ilçe binalarında verdiler."), (vu(V + "devir", 20), "\\n\\nGeriye bakınca: büyük çiftlikler kanunla değil, tapuda bölünerek küçüldü. Ankara'ya kimse haber vermedi."), (va(V + "bilgi", 40), "\\n\\nGeriye bakınca: baskı arttıkça raporlar güzelleşti. Yanlış olanı kimse yazmadı."),
           (va(V + "s_kadro", 0) + GECTI, "\\n\\nGeriye bakınca: kanuna kimse hayır demedi, imza bekleyen evrak durdurdu."), (_nb(V + "gecti"), "\\n\\nGeriye bakınca: bekletmek sahipleri yatıştırdı, mesele de olduğu yerde kaldı."), (vu(V + "yok", 125), "\\n\\nGeriye bakınca: kanuna hayır diyen çıkmamıştı. İşin en ağır yürüdüğü iller, oylamaya gelmeyenlerin illeri."), ("", ""))
IYI_, DAR_, YOK_ = GECTI + es("kapsam", 3) + vu(V + "yer", 55), GECTI + degil(es("kapsam", 3) + vu(V + "yer", 55)), _nb(V + "gecti")
O("t45.7090", "İcraat Raporu", f"HÜKÜMET RAPORU. Toprak işleri, Haziran 1945 ile Haziran 1947 arası.\\n\\n{R1}\\n{R2}\\n{R3}\\n{R4}\\n{R5}{R6}\\n\\nRapor Meclis'e böyle mi gidecek?", [
    ("Olduğu gibi okunsun.", kurum(3) + pp(-25) + guven(8), 6), ("Eksikler takvime bağlansın, sonra okunsun.", kurum(1) + borc(2) + saha(4), 5, GECTI), ("Özet yeter.", pp(35) + haber(-15), 5), ], R("sayistay"), {
    "n": "1947-50 arasında dağıtılan bir buçuk milyon dönüme yakın toprağın büyük kısmı hazine arazisi ve meraydı. Kanunun yapabilecekleri ile yapılanlar arasındaki açı, 1950 seçimine giden açılardan biridir."})
dsl.OLAY[:] = [(i, m.replace("immediate = { hidden_effect = { t45_olay_geldi = yes } }", f"immediate = {{\n\t\thidden_effect = {{\n\t\t\tt45_olay_geldi = yes\n\t\t\tt45_ir_rapor_say = yes\n\t\t\tset_variable = {{ {V}fark = {V}defter }}\n\t\t\tsubtract_from_variable = {{ {V}fark = {V}yer }}\n\t\t}}\n\t}}") if i == "t45.7090" else m) for i, m in dsl.OLAY]

# ---------------------------------------------------------------- Pencerenin düğmeleri (icerik/irade_pencere.py) ve benzetim aynı koşulları okur
HAK = va(V + "hamle", 4); SHAK = va(V + "shamle", 4)
def yap(no): return bayrak(f"{V}y{no}")
DUGME = {  # ad: (yazı, görünür, basılabilir, etki, ipucu)
    "taviz": ("Mülkiyetten taviz", ONCE, HAK + _nb(V + "y1") + vu(V + "kapsam", 2), yap(1) + olay("t45.7010"), "Kamulaştırmanın sınırını ya da uygulamasını pazarlık konusu yap."),
    "para": ("Tazminat ve kredi", ONCE, HAK + _nb(V + "y2"), yap(2) + olay("t45.7011"), "Toprağın bedelini ve köylüye verilecek krediyi konuş."),
    "disiplin": ("Parti disiplini", ONCE + vu(V + "gun", 1), HAK + _nb(V + "y3"), yap(3) + olay("t45.7012"), "Gelmeyecek olanı getir. Bedeli, sana söylenmeyenlerdir."),
    "komisyon": ("Komisyona geri gönder", ONCE, HAK + _nb(V + "y4"), yap(4) + olay("t45.7013"), "Oylama ertelenir, metin yeniden yazılır. Raporu kimin yazacağını sen seçersin."),
    "gundem": ("Yeniden gündeme al", es("asama", 2) + va(V + "gun", 1), _b(V + "degisti"), f"clr_country_flag = {V}degisti\nclr_country_flag = {V}tarihi\n" + takvim(14), "Tasarı on dört gün sonra oylanır. Ancak son oylamadan ya da ertelemeden beri metin, kabine, tutumlar ya da bir söz değiştiyse."),
    "kredi": ("Köye kredi aç", SAHA, SHAK + _nb(V + "kredi") + "has_political_power > 24\n", "add_political_power = -25\n" + borc(6) + kr("ziraat", 4) + "t45_ir_kredi_ver = yes\n", "Toprak alana tohum ve öküz kredisi. 25 siyasi güç, Dış Borç +6."),
    "heyet": ("Komisyonu kur", SAHA, SHAK + _nb(V + "y5"), yap(5) + olay("t45.7050"), "Köye kimin gideceğine karar ver."),
    "teftis": ("Müfettiş gönder", SAHA, SHAK + _nb(V + "y6"), yap(6) + olay("t45.7051"), "Defterle tarlayı karşılaştır."),
    "tahvil": ("Tahvile kefil ol", SAHA, SHAK + _nb(V + "tahvil"), borc(4) + "t45_ir_tahvil_ver = yes\n", "Bankalar toprak tahvilini teminat sayar. Dış Borç +4."),
}
def bitir():
    """Ek dosyalar (sahip.py) düğmelerini ekledikten sonra irade_pencere.py çağırır."""
    yaz("common/scripted_triggers/t45_irade.txt", "".join(f"{V}dg_{a} = {{\n{gir(g + k)}\n}}\n" for a, (_, g, k, _, _) in DUGME.items()))
    for a, (_, _, _, e, _) in DUGME.items(): E_["bas_" + a] = e
    yaz("common/scripted_effects/t45_irade.txt", "".join(f"{V}{a} = {{\n{gir(e)}\n}}\n" for a, e in E_.items()))
yaz("common/on_actions/t45_irade.txt", "on_actions = {\n\ton_daily_TUR = {\n\t\teffect = {\n\t\t\tif = {\n\t\t\t\tlimit = {\n\t\t\t\t\thas_start_date > 1945.6.1\n\t\t\t\t\thas_global_flag = t45_active\n\t\t\t\t\thas_global_flag = t45_ilk_gun_tamam\n\t\t\t\t}\n\t\t\t\tt45_ir_gunluk = yes\n\t\t\t}\n\t\t}\n\t}\n}\n")
METIN = DERT_SL[_ONCEKI:]
