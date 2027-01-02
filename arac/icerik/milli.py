"""Millî kurumlar: ehline verilirse güç, arpalık olursa yük.

Her kurumun görünür bir hâli (0-100) var. Kendi hâline bırakılan eskir; partisiz memur korur, partizan düzen kemirir.
60'ın üstü her ay işe yarar, 30'un altı her ay yük olur. Kuruluş tarihleri gerçektir; olay sahneleri kurgudur.
Kaynak: TMO 1938 (dergipark 757787), Sümerbank 1933 (ATAM 104), Etibank 1935 (CTAD 44), Hıfzıssıhha 1928, Halkevleri 1932, Merkez Bankası 1930/31, Dil ve Tarih kurumları 1931-32.
Ziraat Bankası ve demiryolları Cumhuriyet'ten eskidir, Cumhuriyet'te büyütüldü."""
import dsl
from dsl import *
from icerik.temel import _b, _nb, _TEK
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC, PROT
from icerik.dert import vu, va, metin, OL
from icerik.surec import KAD, H, HATIRA, S_M, miras, kr, K
from icerik.duzen import sonra
X = lambda v, n: (v, n)
KUR = {  # başlangıç, iyi aylık, kötü aylık, iyi metin, kötü metin, tanım, (hamle adı, metin, bedel, etki)
 "tmo": (34, [X("t45_hard", -0.3)], [X("t45_hard", 0.35)], "ekmek ucuz", "ekmek pahalı, köylü kırgın", "1938. Buğdayı alır, saklar, satar. Savaşta köylünün ambarına jandarmayla girdi, adı hâlâ fısıltıyla söyleniyor.",
   ("Silo ve Taban Fiyat", "Yüksek silolar, açık tartı, tabelada bugünün fiyatı. Köylü fiyatı okudu, iki kez, sonra kantarcıya baktı: ikisi aynı şeyi söylüyordu.", 75, borc(5) + gecim(-6) + bayrak("t45_silo"))),
 "ziraat": (45, [X("t45_hard", -0.2)], [X("t45_hard", 0.2), X("t45_borc", 0.1)], "köylünün kredisi var", "kredi yalnız ağaya", "Köylünün bankası. Kapısı köylüye açık, kasası genellikle kefili olana.",
   ("Kefilsiz Kredi", "Teminat olarak komşunun sözü. Genel müdür bunu duyunca oturdu. Birinci yıl geri ödeme yüzde doksan altı; kalan dördün ikisi ölmüş, oğulları ödedi.", 70, borc(6) + gecim(-6))),
 "demir": (50, [X("t45_hard", -0.15)], [X("t45_hard", 0.2)], "tren saatinde", "tren gecikiyor, yük bekliyor", "Savaş boyunca her şeyi taşıdı: er, buğday, göçmen. Lokomotiflerin yaşı makinistlerden büyük.",
   ("Lokomotif Atölyesi", "Eskişehir'de onarılan makine, sonunda yapılan makine. Ustabaşı ilk yerli parçayı cebinde taşıyor, karısı pantolonu delindiği için kızgın.", 80, borc(6) + bina(343, "industrial_complex"))),
 "sumer": (55, [X("t45_borc", -0.2)], [X("t45_borc", 0.3)], "basma ucuz, kasa dolu", "zarar ediyor, kumaş çekiyor", "1933. Adını Atatürk koydu. Kayseri'de, Nazilli'de dokur; fabrikanın sineması, kreşi, futbol takımı var.",
   ("Her Kasabaya Dokuma Değil", "Fabrika yeri için kırk bir vekil kırk bir kasaba önerdi. Mühendis suya, yola ve pamuğa baktı, üç yer seçti. Otuz sekiz vekil mühendisin suya bakmasını kınadı.", 85, borc(7) + pp(-30) + bina(348, "industrial_complex") + bina(339, "industrial_complex") + gecim(-3))),
 "eti": (50, [X("t45_borc", -0.2)], [X("t45_borc", 0.2)], "krom ve bakır satılıyor", "cevher ham gidiyor", "1935. Madenin ve elektriğin bankası. Krom ona dünyanın kapısını açar, çoğu zaman ham olarak.",
   ("Cevheri Burada Erit", "Krom gemiyle taş olarak gidip çatal olarak dönüyordu. Artık yolun yarısı burada. Alıcı Londra'dan sordu: “Bir sorun mu var?” “Yok,” dendi, “bundan sonra pahalı.”", 85, borc(7) + bina(353, "industrial_complex") + bina(354, "industrial_complex") + itibar(2))),
 "merkez": (60, [X("t45_borc", -0.3)], [X("t45_borc", 0.4), X("t45_hard", 0.25)], "para sözünü tutuyor", "matbaa gece de çalışıyor", "1931'de kapısını açtı. Görevi hükümete hayır diyebilmek. Telefonu çok çalar.",
   ("Kesik Telefon", "Başbakanlıktan gelen hattın ucuna bir kâğıt asıldı: “Kredi talepleri yazılı, gerekçeli ve kamuya açıktır.” İlk hafta hiç talep gelmedi, telefon bozuk sanıldı.", 90, kurum(6) + borc(-6) + pp(-40))),
 "dil": (50, [X("t45_itibar", 0.25)], [X("t45_itibar", -0.2)], "sözlük satıyor", "toplantı var, kitap yok", "Atatürk ikisine vasiyetinden pay bıraktı. Biri kelime arar, biri belge. Kimi yıllar birbirlerini ararlar.",
   ("Sözlük ve Arşiv", "On bin fiş, yüz derleyici, bir kamyon. Yörük bir nine derleyiciye bulutun on bir adını saydı, on ikincisini söylemedi: “O, bizim aramızda.”", 60, itibar(8) + borc(1) + kurum(2))),
 "halkev": (45, [X("t45_itibar", 0.15), X("t45_kurum", 0.1)], [X("t45_kurum", -0.1)], "salon dolu", "parti lokali oldu, salon boş", "1932. Tiyatro, kütüphane, kurs; duvarda altı ok. Köylü sahneyi sever, oku sormaya çekinir.",
   ("Oku İndir, Işığı Yak", "Duvardaki parti levhası kaldırıldı, kapı kasabaya açıldı. Levhanın yeri beyaz kaldı, oraya piyes afişi astılar. Kimse neyin indiğini sormadı, herkes neyin oynadığını sordu.", 60, kurum(5) + rejim(0.04) + ist(0.02) + bayrak("t45_halkevi_kasabanin"))),
 "hifzi": (55, [X("t45_hard", -0.1), X("t45_itibar", 0.1)], [X("t45_hard", 0.15)], "aşı yerli, su temiz", "aşı ithal, kuyruk uzun", "1928. Aşıyı, serumu burada yapar. Çin'e kolera aşısı yolladığı anlatılır, duvarda teşekkür mektubunun çerçevesi var.",
   ("Aşı Ahırı", "Serum için kırk at, aşı için yeni bina. Atların her birine bakan adıyla sesleniliyor, kabinede kimse bunu bilmiyor.", 60, borc(4) + itibar(5) + gecim(-2))),
}
GRUP = {"toprak": ("Millî Kurumlar: Ambar ve Ray", ["tmo", "ziraat", "demir"]), "kasa": ("Millî Kurumlar: Fabrika ve Kasa", ["sumer", "eti", "merkez"]), "soz": ("Millî Kurumlar: Söz ve Sağlık", ["dil", "halkev", "hifzi"])}
ACIK = {"halkev": "OR = {\n\thas_idea = t45_milli_sef\n\thas_country_flag = t45_halkevi_kasabanin\n\tdate < 1951.8.11\n\thas_government = neutrality\n}\n"}
for g, (ad, ks) in GRUP.items():
    satir = ""
    for k in ks:
        bas, iyi, kotu, im, km, tn, h = KUR[k]
        satir += f"\\n\\n§Y{KAD[k]}§! ([?TUR.t45_kr_{k}|0]): " + metin("Kr" + k, (K(k, 60), f"§G{im}§!"), (va(f"t45_kr_{k}", 30), f"§R{km}§!"), ("", "idare ediyor")) + f"\\n{tn}"
    kategori(f"t45_kr_{g}", ad, "Cumhuriyet'in kurduğu ya da büyüttüğü kurumlar. Ehline verilen her ay işe yarar, kendi hâline bırakılan eskir, eşe dosta verilen çürür." + satir, oncelik=150)
M = S_M
def eger(k_, e): M.append(f"if = {{\n\tlimit = {{\n{gir(k_, 2)}\n\t}}\n{gir(e)}\n}}")
ekle = lambda v, n: f"add_to_variable = {{ var = {v} value = {n} }}\n"
EHIL = {"tmo": "Kantarı ehline ver. Yeni müdür ilk gün kantarı kendi tarttı: kantar üç kilo yalan söylüyormuş.", "ziraat": "Yeni müdür kravatını çıkardı, harmanda dolaştı. Köylü parayı kimden alacağını ilk kez yüzünden öğrendi.", "demir": "Genel müdür makinist maaşıyla bir hafta yaşadı, ikinci hafta tarife düzeldi.",
        "sumer": "Müdürlük sınavla. Kazanan kadın mühendis tezgâhın sesinden bozuk mekiği buldu, müdür yardımcıları sesten başka bir şey duymamıştı.", "eti": "Haritayı jeolog çizsin. Jeolog dört köyde maden buldu, birinde vekilin yazlığı vardı.", "merkez": "Guvernör faiz kararını basından önce bakana söylemedi. Bakan gazeteden okudu, kupürü kesip sakladı.",
        "dil": "Başkanlığa partinin değil, kürsünün seçtiği kişi. İlk toplantıda bir saat tek bir ekin kökeni konuşuldu, herkes mutluydu.", "halkev": "Tiyatroyu tiyatrocu yönetsin. İlk oyunda kaymakam rol istedi, elendi.", "hifzi": "Laboratuvarı bilim insanı yönetsin. Ziyarete gelen bakana önlük giydirdi, ellerini yıkattı."}
ARPA = {"tmo": "İl başkanının kayınbiraderi buğdaydan anlar: ekmeği çok sever.", "ziraat": "Seçim ilçesinde krediler kefilsiz. Kefil sandıktı.", "demir": "Dört yeni müdür yardımcısı. Üçü trenden korkuyor.", "sumer": "Fabrikaya iki yüz memur. Makine sayısı aynı, çay ocağı ikiye çıktı.", "eti": "Maden idaresi emekli bir vekile. Kömürün siyah olduğunu teyit etti.",
        "merkez": "Guvernör ikna edildi. Yeni guvernör ikna edilmesine gerek olmayan biri.", "dil": "Kurula üç şair, üçü de aynı bakana kaside yazmış.", "halkev": "Salon kongreye ayrıldı, piyes ertelendi, perde bayrak yapıldı.", "hifzi": "Laboratuvara bir akraba. Mikroskobu dürbün sanıp karşı apartmanı inceledi."}
for g, (ad, ks) in GRUP.items():
    for k in ks:
        bas, iyi, kotu, im, km, tn, (ha, hm, hb, he) = KUR[k]; v = f"t45_kr_{k}"; gor = ACIK.get(k, "")
        eger(_nb("t45_d_memur") + K(k, 20), ekle(v, -0.45)); eger(_b("t45_d_memur") + K(k, 20), ekle(v, -0.2)); eger(K(k, 70), ekle(v, -0.35)); eger("OR = {\n\thas_idea = t45_kabuk\n\t" + va("t45_kurum", 20).strip() + "\n}\n", ekle(v, -0.25))
        M.append(f"clamp_variable = {{ var = {v} min = 0 max = 100 }}")
        eger(gor + K(k, 60), "".join(ekle(*x) for x in iyi)); eger(gor + va(v, 30), "".join(ekle(*x) for x in kotu))
        karar(f"t45_kr_{g}", f"t45_kr_{k}_ehil", KAD[k] + ": Ehline Ver", EHIL[k], 45, kr(k, 15) + kurum(1), gor, "", tekrar=540, ai=2)
        karar(f"t45_kr_{g}", f"t45_kr_{k}_arpa", KAD[k] + ": Hatır Gönül", ARPA[k], 0, pp(55) + kr(k, -20) + kurum(-2), gor, K(k, 20), tekrar=540, ai=0)
        karar(f"t45_kr_{g}", f"t45_kr_{k}_hamle", KAD[k] + ": " + ha, hm, hb, kr(k, 6) + bayrak(f"t45_kh_{k}"), gor + _nb(f"t45_kh_{k}"), K(k, 50), bir_kez=True, sure=300, bitince=he, ai=1)
# Parlayan ve çürüyen kurumun hikâyesi, birer kez
ESYA = {
 "tmo": (("Dürüst Kantar", "Ofis'in önünde kuyruk var ama kavga yok. Köylü çuvalı tarttı, memur da tarttı, aynı çıktı. Yaşlı biri kantara kendisi çıktı, yıllardır merak ediyormuş.", dict(ist=0.02, tuketim=-0.02)), ("Çuvalın Dibindeki Taş", "Ofis'in aldığı buğdayın dibinde taş, sattığı unun içinde arpa. Köylü müdürü kandırdı, müdür şehirliyi. Değirmen taşı ikisini de öğüttü.", dict(ist=-0.02, tuketim=0.02))),
 "ziraat": (("Borcunu Erken Ödeyen Köy", "Köy borcunu erken ödedi. Müdür telaşlandı: sistemde bunun sütunu yok. Köylüler özür diledi, seneye geciktirebileceklerini söyledi.", dict(yapi=0.03)), ("Üç Yüz Öküzlü Ağa", "Kredi defterinde aynı ad otuz kez: küçük çiftçi Hilmi, orta çiftçi Hilmi, dul Hilmi. Otuz Hilmi'nin otuzu da aynı at arabasıyla geldi.", dict(yapi=-0.03))),
 "demir": (("Saati Ayarlayan Tren", "Kayseri'de saatçi, dükkânın saatini 14.20 trenine göre ayarlıyor. Tren bir kez iki dakika geç geldi, şehirde üç nişan atıldı.", dict(ikmal=-0.04)), ("Üçüncü Mevki", "Vagonun camı yok, kapısı ipli. Yolcular aralarında sobacı seçti. Tren gecikti, sobacı yeniden seçildi.", dict(ikmal=0.04))),
 "sumer": (("Basma Entari", "Nazilli basması Atina'da görüldü, bir pencerede perde olmuş. Ateşe rapor yazdı, desen numarasını da ekledi. Nazilli'de kimse şaşırmadı, annesi de onu asmıştı.", dict(sanayi=0.03, ticaret=0.03)), ("Hesapta Kayıp Top", "Ambar sayımı: on iki bin top kumaş eksik. Müdür güvelere bağladı. Güvenin aynı yaz yazlık yaptırdığı anlaşıldı.", dict(sanayi=-0.03))),
 "eti": (("Ergani'nin Işığı", "Maden kasabasına elektrik geldi. İlk gece herkes lambayı açıp karşısına oturdu, kimse konuşmadı. Sonra biri kapatıp bir daha açtı, alkışladılar.", dict(sanayi=0.03, yapi=0.02)), ("Giden Taş", "Krom yine taş gitti. Liman hamalı sordu: “Bunlar orada ne yapıyor?” Kâtip cebinden ithal çakmağını çıkardı: “Bunu.”", dict(ticaret=-0.03, sanayi=-0.02))),
 "merkez": (("Guvernörün Hayırı", "Başbakan kredi istedi, guvernör hayır dedi, gazete yazdı, kıyamet kopmadı. Ertesi sabah çarşıda fiyatlar yerindeydi. Bakkal etiketçi çocuğu işten çıkarmadı ama çocuğun canı sıkılıyor.", dict(tuketim=-0.02, pp=0.02)), ("Islak Mürekkep", "Yeni banknotun mürekkebi ele çıkıyor. Kasap parayı ipe astı, kurusun diye. Kuruyana kadar et zamlandı.", dict(tuketim=0.03))),
 "dil": (("Bulutun On İkinci Adı", "Derleyici Yörük nineye sözlüğün ilk baskısını götürdü. Nine on bir adı saydı, hepsi orada. Derleyicinin kulağına on ikincisini fısıldadı: “Bunu ikinci baskıya.”", dict(arge=0.03)), ("Kelime Bulma Komisyonu", "Komisyon iki yılda tek kelime buldu, onu da kimse söyleyemedi. Tutanağa “yankı uyandırdı” yazdılar. Yankı kelimesi tartışma yarattı.", dict(arge=-0.02))),
 "halkev": (("Hamlet Kastamonu'da", "Halkevi'nde Hamlet. Hayaleti orman müdürü oynuyor, kralı zahireci. “Çürümüş bir şey var” denince salondan biri bağırdı: “Ofiste!” Piyes üç dakika durdu, kaymakam da güldü.", dict(ist=0.02, arge=0.02)), ("Kilitli Kütüphane", "Halkevi kütüphanesi kilitli, anahtar ilçe başkanında, ilçe başkanı Ankara'da. Bir çocuk her gün gelip cama bakıyor; raftaki kitabın sırtını ezberledi.", dict(ist=-0.01, arge=-0.02))),
 "hifzi": (("Otuz Dokuzuncu At", "Serum atlarından biri emekli oldu. Laboratuvar tören yaptı, şeker verdiler. Hesaplamışlar: dört bin çocuk. At şekeri yedi, başka bir şey demedi.", dict(nufus=0.05)), ("Soğuk Zincir", "Aşı geldi, buzdolabı gelmedi. Kaymakam aşıyı karlı dağa gömdürdü. Baharda kar eridi, iyi bir fikirdi, kışın.", dict(nufus=-0.04)))}
for n, k in enumerate(KAD):
    (ib, im_, ih), (kb, km_, kh) = ESYA[k]; v = f"t45_kr_{k}"; gor = ACIK.get(k, "")
    eger(gor + K(k, 78) + _nb(f"t45_kp_{k}"), bayrak(f"t45_kp_{k}") + f"country_event = {{ id = t45.{780 + n} days = 8 }}\n")
    eger(gor + va(v, 18) + _nb(f"t45_kc_{k}"), bayrak(f"t45_kc_{k}") + f"country_event = {{ id = t45.{790 + n} days = 8 }}\n")
    O(f"t45.{780 + n}", ib, im_, [("Dokunmayın, çalışıyor.", miras(f"kr_{k}_iyi", f"{KAD[k]}: {ib}", **ih), 9), ("Ustasını ödüllendir.", miras(f"kr_{k}_iyi", f"{KAD[k]}: {ib}", **ih) + kr(k, 8) + pp(-25), 6)], OL)
    O(f"t45.{790 + n}", kb, km_, [("Hepsini görevden al, sınav aç.", kr(k, 25) + pp(-70) + kurum(2), 6), ("İdare edin.", miras(f"kr_{k}_kotu", f"{KAD[k]}: {kb}", **kh), 7)], GOST)

# ---------------------------------------------------------------- Ülkenin Hafızası: değiştirici ve defter
yaz("common/dynamic_modifiers/t45_dinamik.txt", 't45_hafiza_dm = {\n\tenable = { always = yes }\n\ticon = "GFX_idea_generic_pp_unity_bonus"\n' + "".join(f"\t{m} = t45_hf_{a}\n" for a, (m, _, _) in H.items()) + "}\n")
loc("t45_hafiza_dm", "Ülkenin Hafızası"); loc("t45_hafiza_dm_desc", "Doğru yapılan işlerin ve yarım bırakılanların bu ülkede bıraktığı kalıcı izler. Ne yaptığını §YÜlkenin Hafızası§! kararlarında okuyabilirsin.")
gor_ = {}
for f, t, iyi in HATIRA: gor_[f] = (t, iyi)
kategori("t45_hafiza", "Ülkenin Hafızası", "Başladığın her iş bir iz bırakır." + "".join(metin("Iz" + f[7:].replace("_", ""), (_b(f), f"\\n§{'G' if i else 'R'}•§! {t}")) for f, (t, i) in gor_.items()), oncelik=40, gorunur="OR = { " + " ".join(f"has_country_flag = {f}" for f in gor_) + " }")
yaz("common/scripted_effects/t45_surec.txt", "# Küçük süreçlerin başlangıcı, millî kurumların aylığı\nt45_surec_ay = {\n" + gir("\n".join(M)) + "\n}\nt45_surec_kur = {\n" + gir("\n".join(f"set_variable = {{ t45_kr_{k} = {v[0]} }}" for k, v in KUR.items()) + "\n" + "\n".join(f"set_variable = {{ t45_hf_{a} = 0 }}" for a in H) + "\n" + "\n".join(f"set_variable = {{ t45_kl_{s} = 1 }}" for s in "bas dis ic egitim tarim kurmay".split()) + "\nset_variable = { t45_acik = 0 }\nadd_dynamic_modifier = { modifier = t45_hafiza_dm }") + "\n}\n")
from icerik.dert import SL
yaz("common/scripted_localisation/t45_dert.txt", "\n".join(SL) + "\n")
