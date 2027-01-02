"""Toprak sahiplerinin karşılığı (irade.py'nin eki). Cüneyt'in ilk oyununda sahiplere kötü davranmanın hiçbir yaptırımı yoktu.

Öfke yalnız kanun sahada işlerken birikir ve dört basamakta karşılık bulur: ambar, tahliye, istifa, dava. Her basamak önce pencerede "huzursuz" diye görünür, sonra olayla gelir, sonra pencerede durur.
Kural: sahibin gücü devletin ona muhtaç olduğu yerdedir. O yüzden her basamağın üç çıkışı var: sahibe taviz, zor (öfkeyi ve haberi bozar), devletin o işi kendisinin yapması (pahalı ama kalıcı).
Masaya oturma düğmesi dört müdahaleden sayılmaz; doksan günde bir açılır.
Gerçek olan: Emin Sazak ve Fevzi Lütfi Karaosmanoğlu gibi büyük mülk sahipleri Demokrat Parti'ye geçti (dergipark 2965300). Ambar, tahliye, istifa ve dava sahneleri kurgudur, sayıları model değeridir.
Kimlikler 7060-7069. Eski kayıtta değişkenler boştur, boş değişken sıfır sayılır."""
from dsl import *
from icerik.temel import _b, _nb
from icerik.olaylar import O
from icerik.dert import vu, va
from icerik.tanidik import R, KUR
from icerik.irade import V, SAHA, DUGME, bir, tut, haber, saha, soz, gizli, ise, ek, kur_, sinir, ipucu, veya, yap, VAZ, OLUR, es, ses, loc

AMBAR, TAHLIYE, ISTIFA, DAVA = (V + "k_" + a for a in ("ambar", "tahliye", "istifa", "dava"))
def sil(f): return f"clr_country_flag = {f}\n"
AMBAR_AC = sil(AMBAR) + fikir_sil("t45_ir_ambar")
SUREN = "OR = {\n" + "".join("\t" + _b(f) for f in (AMBAR, TAHLIYE, DAVA)) + "}\n"
fikir("t45_ir_ambar", "Kilitli Ambar", "Büyük çiftlikler buğdayı satmıyor. Yasak bir iş yapmıyorlar: “Fiyat bekliyoruz,” diyorlar.", "generic_agrarian_reform", "stability_factor = -0.04\nconsumer_goods_factor = 0.02")
def ofke(n): return ipucu("ofke_" + ("p" if n > 0 else "m"), "Toprak sahiplerinin öfkesi §" + ("Rbirikir§!" if n > 0 else "Gazalır§!")) + gizli(ek("ofke", n) + sinir("ofke", 0, 40))

# ---------------------------------------------------------------- Ayda bir: öfke, süren karşılıkların bedeli, sıradaki basamak
ISLIYOR = veya(_b(V + "17"), vu(V + "yer", 12))
def basamak(no, esik, k=""): return ise(vu(V + "ofke", esik) + bir(no) + _nb(V + "k_ay") + k, bayrak(f"{V}o{no}") + bayrak(V + "k_ay") + olay(f"t45.{no}", 3))
KARSILIK = (sil(V + "k_ay")
    + ise(ISLIYOR, "".join(ise(va(V + "s_aga", n), ek("ofke", 1)) for n in (-20, -50, -80))) + ise(vu(V + "s_aga", 0), ek("ofke", -2)) + sinir("ofke", 0, 40)
    + ise(_b(AMBAR), gecim(1)) + ise(_b(TAHLIYE), ek("yer", -4) + ek("defter", -1) + sinir("yer", 0, 100) + ses(koy=(-4, 28))) + ise(_b(DAVA), ek("yer", -1) + sinir("yer", 0, 100))
    + ise(SUREN + vu(V + "s_aga", 10), AMBAR_AC + sil(TAHLIYE) + sil(DAVA) + kur_("ofke", 0) + olay("t45.7064"))
    + basamak(7060, 4) + basamak(7061, 9) + basamak(7062, 14, _b("t45_dp_kuruldu") + _nb("t45_dp_yasak")) + basamak(7063, 19)
    + ise(vu(V + "masa", 1), ek("masa", -30)))
# Dosya kapanınca (Haziran 1947) ambar da açılır: süren bedel dosyayla birlikte biter
BITIR = AMBAR_AC + sil(TAHLIYE) + sil(DAVA)
yaz("common/scripted_effects/t45_sahip.txt", f"{V}karsilik = {{\n{gir(KARSILIK)}\n}}\n{V}karsilik_bitir = {{\n{gir(BITIR)}\n}}\n")

OFIS = ipucu("k_ofis", "Ofis buğdayı küçük çiftçiden peşin alır. Büyük ambarın kilidi artık §Gişe yaramaz§!.") + gizli(bayrak(V + "ofis") + AMBAR_AC)
O("t45.7060", "Fiyat Bekliyoruz", "Toprak Mahsulleri Ofisi'nin alım ekibi Adana'dan boş döndü. Ekip şefinin yazısında tek cümle var: büyük çiftliklerin ambarı dolu, satılık buğday yok.\\n\\nYaptıkları kanuna aykırı değil. Kimse toprak kanununun adını da anmıyor. Ama Ofis şehirlerin ekmeğini bu çiftliklerden topluyor ve bunu iki taraf da biliyor. Ekmeğin buğdayı nereden gelecek?" + KUR, [
    ("Ofis küçük çiftçiden alsın, parasını peşin versin.", OFIS + borc(5) + pp(-20) + tut(koy=(8, 4), aga=(-5, 23)), 6),
    ("Alım fiyatını yükselt.", gecim(5) + tut(aga=(15, 3), tic=(5, 3)) + ofke(-3), 5),
    ("Ambarları mühürle, mahsulü zorla al.", kurum(-2) + haber(-15) + tut(aga=(-15, 20), tic=(-12, 23)) + ofke(4), 2),
    ("Beklesinler. Hasat ambarda çürümez mi?", ipucu("k_ambar", "§RAmbar kilitli kalır:§! Geçim Sıkıntısı her ay artar.") + gizli(bayrak(AMBAR) + fikir_ekle("t45_ir_ambar")), 4)], R("ziraatb"), {
    "n": "Gerçek olan: savaş yıllarında çiftçi hububatının bir bölümünü Ofis'e zorunlu teslim etti; şehir ekmeği Ofis'in topladığı buğdaya bağlıydı. Boykot sahnesi kurgudur."})
O("t45.7061", "Ortakçının Çıkını", "Söke'den, Ceyhan'dan, Siverek'ten aynı haber: bu yıl ortakçıya “gelme” denmiş. Üç yüz kırk aile, yıllardır sürdükleri tarladan çıkarılmış. Kâhya gerekçe göstermemiş.\\n\\nGerekçe kanunun kendisi. On yedinci madde tarlayı orada çalışana veriyor; çalışan kalmazsa verilecek kimse de kalmaz. Aileler kasabanın girişinde çadırda. Onlara ne denecek?" + KUR, [
    ("Ölçü bitene kadar herkes tarlasında kalır. Karar Bakanlar Kurulu'nun.", kurum(1) + pp(-25) + ofke(2) + tut(koy=(20, 19), aga=(-12, 23), kadro=(8, 21)), 5),
    ("Onlara hazine toprağı bulunsun.", borc(3) + saha(3) + ofke(-3) + tut(aga=(15, 1), koy=(4, 19)), 7),
    ("Tarla sahibinindir, karışılmaz.", ipucu("k_tah", "§RTahliye sürer:§! ölçülen tarla her ay azalır, köylü uzaklaşır.") + gizli(bayrak(TAHLIYE)) + tut(aga=(12, 15), koy=(-25, 18)), 4)], R("yukgari"), {
    "n": "Gerçek olan: on yedinci madde toprağı orada işleyen ortakçıya, kiracıya ve tarım işçisine vermeyi öngörüyordu. Tahliye haberi ve sayı kurgudur."})
KOYLU_BASKAN = V + "koylu_baskan"
O("t45.7062", "Beş İstifa", "Aynı postadan beş zarf çıktı. Üçü ilçe başkanı, ikisi mebus; hepsi sağlık sebebiyle partiden ayrılıyor. Sağlıkları ertesi gün düzelmiş, beşi de Demokrat Parti'nin ilçe binasında görülmüş.\\n\\nBinayı da onlar tutmuş. Partinin o ilçelerdeki kamyonu, telefonu, kahvesi zaten onların malıydı. Boşalan sandalyelere kim oturacak?" + KUR, [
    ("İlçelere köylüden başkan seçilsin.", bayrak(V + "k_istifa") + bayrak(KOYLU_BASKAN) + pp(-25) + tut(tes=(-12, 23), koy=(15, 21)) + ipucu("k_koybas", "Muhalefet güçlenir, ama köyde §Gyeni bir teşkilat§! kurulur."), 5, vu(V + "s_koy", 10)),
    ("Geri dönsünler. Tarım Bakanlığı onlardan birine verilecek.", soz(4) + ofke(-8) + tut(aga=(35, 24), kadro=(-20, 23), koy=(-15, 23)), 3, OLUR(4)),
    ("Kapı açık, giden gitsin.", bayrak(V + "k_istifa") + pp(15) + tut(tes=(-15, 23)) + ipucu("k_ist", "O ilçelerde parti boş kalır, §Rmuhalefet güçlenir§!."), 6)], R("p_sazak"), {
    "n": "Gerçek olan: Eskişehir'in büyük toprak sahibi Emin Sazak ile Manisalı Fevzi Lütfi Karaosmanoğlu Demokrat Parti'ye geçti. Beş zarf ve ilçe binası kurgudur."})
O("t45.7063", "Üç Yüz On İki Dosya", "Aynı avukatın yazdığı üç yüz on iki dilekçe bir haftada mahkemelere verildi. Kanuna göre dava açmak ölçüyü durdurmuyor. Ama kadastrocu davalı tarlaya gitmek istemiyor; yanlış ölçerse zararı kendisinden isteneceği söylenmiş.\\n\\nBakanlığın bu işe bakan bir avukatı var, o da yarım gün çalışıyor. Davalar nasıl karşılanacak?" + KUR, [
    ("Bakanlığa hukuk bürosu kurulsun, memurun arkasında durulsun.", borc(2) + pp(-20) + kurum(2) + tut(kadro=(15, 21), aga=(-5, 20)), 6),
    ("Davalı tarlalar atlansın, ötekilere geçilsin.", saha(-5) + ofke(-5) + tut(aga=(15, 1), koy=(-10, 2), kadro=(-5, 23)), 5),
    ("Mahkemeyi bekleyelim.", ipucu("k_dava", "§RDavalar sürdükçe§! ölçülen tarla her ay biraz geriler.") + gizli(bayrak(DAVA)), 4)], R("ankcadde"), {
    "n": "Gerçek olan: hükümetin ilk metninde son söz bakanlıktaki kuruldaydı; yargı yolunu Meclis komisyonu açtı, ama davanın işlemi durdurmayacağını da yazdı. Dosyalar kurgudur."})
O("t45.7064", "Kilit Açıldı", "Ofis'in telgrafı: Adana'da alım başladı. Ambarlar açılmış, kâhyalar tartı başında. Mahkemedeki dosyaların bir kısmı geri çekilmiş, ortakçıların bir kısmı tarlasına dönmüş.\\n\\nKimse özür dilemedi, kimse sebep de göstermedi. Toprak sahipleriyle aradaki buz çözüldü.", [("Kaydedilsin.", "", 1)], R("ziraatb"))

# ---------------------------------------------------------------- Masa: süren karşılığı bitirmenin yolu hep açık dursun
O("t45.7065", "Karşılıklı İki Sandalye", "Görüşme Bakanlıkta değil, Ankara Palas'ın küçük salonunda. Karşında üç kişi var; biri kahve söyledi, biri hiç konuşmadı, üçüncüsü bir kâğıt çıkardı.\\n\\nKâğıtta ambar, tahliye ya da dava yazmıyor. Üç sayı yazıyor: kaç dönüm, kaç lira, kaç yıl. Bunlardan birini alırlarsa gerisinin kendiliğinden çözüleceğini söylüyorlar. Ne vereceksin?" + KUR, [
    ("Dönüm. Sahibine kalan pay büyüsün.", gizli(kur_("kapsam", 2)) + ipucu("k2", "Kanunun kapsamı §Ydaralır§!.") + ofke(-10) + tut(aga=(45, 1), kadro=(-12, 2), koy=(-18, 2)), 4, es("kapsam", 3)),
    ("Lira. Bedelin yarısı peşin ödensin.", borc(6) + gizli(bayrak(V + "pesin")) + ofke(-8) + tut(aga=(40, 3), koy=(-5, 3)), 5, _nb(V + "pesin")),
    ("Kâğıdı geri ver. Devlet kendi işini kendi görsün.", OFIS + gizli(sil(TAHLIYE) + sil(DAVA)) + ipucu("k_hep", "Süren bütün karşılıklar biter; sahiplerin öfkesi §Rkalır§!.") + borc(8) + kurum(1) + pp(-30), 4, kosul("kurum", 30)),
    ("Kahveni iç, kalk.", ofke(1), 2)], R("ankcadde"), {
    "n": "Gerçek olan: Saraçoğlu 4 Haziran 1945'te kürsüde, aralarında Menderes ve Sazak'ın bulunduğu yedi sekiz kişinin Başbakanlığa geldiğini ve hepsinin ayrı şey istediğini anlattı. Bu görüşme kurgudur."})
DUGME["masa"] = ("Sahiplerle masaya otur", SAHA + SUREN, va(V + "masa", 1), kur_("masa", 90) + olay("t45.7065"), "Süren karşılığı görüşerek bitir. Dört müdahaleden sayılmaz, üç ayda bir yapılabilir.")
# Pencerede duran satırlar: (koşul, metin)
SATIR = [[(SAHA + _b(AMBAR), "Ambar kilitli: §Rgeçim her ay zorlaşıyor§!"), (SAHA + _b(V + "ofis"), "Ofis küçük çiftçiden alıyor, §Gambar boşa kilitli§!")], [(SAHA + _b(TAHLIYE), "Ortakçı çıkarılıyor: §Rölçülen tarla azalıyor§!")], [(SAHA + _b(DAVA), "Üç yüz dava: §Rkadastrocu gitmiyor§!")],
         [(SAHA + _b(V + "k_istifa") + _nb(KOYLU_BASKAN), "Beş istifa: §Rmuhalefet güçlendi§!"), (SAHA + _b(KOYLU_BASKAN), "Beş istifa, yerlerine köylü başkanlar")],
         [(SAHA + vu(V + "ofke", 2) + va(V + "s_aga", -20) + "NOT = {\n" + gir(SUREN) + "\n}\n", "§YHuzursuzlar. Aralarında toplanıyorlar.§!")]]
GORUNUR = "OR = {\n" + "".join("\tAND = {\n" + gir(k, 2) + "\n\t}\n" for s in SATIR for k, _ in s) + "}\n"
