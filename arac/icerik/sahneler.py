"""İkinci Adam cilt 2'den sahneler: hatırat anlatısıdır, 'anlatılır' diye verilir."""
from dsl import *
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC
from icerik.dunya import iyi
Y = lambda a: f"has_country_flag = t45_yol_{a}"
O("t45.306", "Salonda Palto", "Ocak 1946. Dolmabahçe'nin büyük salonu buz gibi. İnönü sırtında paltosuyla tüccarları dinliyor, ihracat rakamlarını tek tek soruyor. Karşısındaki fındıkçı terliyor, çünkü defterin ikinci nüshası evde.", [
    ("“İkinci defteri de getir.”", gecim(-3) + pp(-15) + rejim(-0.01), 7), ("Soba yaktır, sonra konuşalım.", ist(0.01) + gecim(1), 6), ("Kotayı kaldır, fındık gitsin.", gecim(-2) + ist(-0.01) + bati(2), 5)], P + "political_rally", {
    "n": "Saray koca, soba küçük, devlet ikisinin arasında. Cumhuriyet'in iktisadını bir fotoğrafa sığdırmak gerekse bu olurdu."})
O("t45.304", "Bin Çocuğun Dansı", "19 Mayıs 1946. Stadyumda bin çocuk aynı anda kollarını kaldırıyor. İki yıl önce İnönü, ilköğretim meselesinin on yılda biteceğini söylemişti. Tribünde oturan Tonguç kalemle koltuğun arkasına bir sayı yazdı: 8.", [
    ("Sekiz yıl. Ödeneği ikiye katla.", gecim(5) + pp(-50) + ulku(3) + ist(0.02) + "add_tech_bonus = { name = t45_sekiz bonus = 0.5 uses = 1 category = industry }\n", 5), ("Çocuklar güzel dans etti.", ist(0.01) + pp(10), 10)], GOST, {
    "k": "Bir ülkenin takvimi okul sayısıyla tutulabilir. Bir süre öyle tutuldu.", "m": "Kollarını kaldırdılar. Ellerini açmayı da öğreten olsa.", "n": "Söz on yıllıktı. Sözün sahibi dört yıl sonra seçimi kaybedecek, programı ondan önce kendi partisi budayacak."})
loc("t45_sekiz", "Koltuğun Arkasındaki Sayı")
O("t45.300", "Kâtibin Sesi", "Seçime on gün var. CHP arşivinde bir tutanak bulundu: 26 Aralık 1938 olağanüstü kurultayı. Başkan Celal Bayar. İnönü “değişmez genel başkan” seçiliyor. Bağlılık takririni kürsüden okuyan kâtip: Adnan Menderes.", [
    ("Tutanağı bastır, meydanlarda oku.", pop("democratic", -0.04) + ist(-0.02) + pp(30) + rejim(-0.02), 6), ("Rafa koy. O gün hepimiz oradaydık.", ist(0.02) + rejim(0.03), 9)], YAZ, {
    "n": "Türkiye'de iktidar ile muhalefet uzun süre aynı fotoğraftan kesildi. Makas kimin elindeyse öteki yarıyı o attı.",
    "s": "Birbirlerini çok iyi tanıyorlar. Bizi de ikisi birlikte tanıyor."})
O("t45.303", "Sesimiz Kısılıyor", "Plan dosyası masada. İnönü'nün bir dert yanışı anlatılır: büyüklerle siyaset konuşurken dik duruyoruz, söz iktisada gelince sesimiz kısılıyor. Washington'dan gelen uzman planı okudu, ağır sanayi sayfasını nazikçe ters çevirdi.", [
    ("Sayfayı geri çevir. Yüksek sesle oku.", ulku(6) + bati(-5) + sd(0.02) + pp(-20), 6), ("Ağır sanayiyi dipnota al, krediyi al.", bati(6) + gecim(-4) + ulku(-3), 8)], E_ + "generic_conference", {
    "n": "Borç isteyen ile borç veren aynı masada oturur, ama sandalyelerin yüksekliği farklıdır."})
O("t45.301", "On Yedi Dil", "Plan Bakanlar Kurulu'nda. Hüsnü Çakır'ın eski bir şikâyeti hatırlandı: kabinede on yedi bakan var, on yedisi de başka dil konuşuyor. Tarım vekili traktör diyor, Ulaştırma ray, Maliye hiç. İsmail Hüsrev Tökin cetvelini masaya bıraktı, tam ortasına.", [
    ("Bir plan dairesi kur, son sözü cetvel söylesin.", ulku(8) + pp(-70) + rejim(-0.03), 7), ("Her bakana bir fabrika.", gecim(3) + bina(348, "industrial_complex") + ulku(2), 6), ("Planı kısalt: ray, kömür, okul.", ulku(4) + bina(349, "infrastructure") + pp(-20), 7)], MEC)
O("t45.302", "Neye Bedel?", "Savaşta Almanlar Kırım'a kadar toprak vaat etmiş, Sovyetler Batı Trakya'yı konuşmuştu. İnönü'nün bunu anlatırken sorduğu soru dolaşıyor: Neye bedel? Cevabı da kendisinden: Tarafsızlığa. Bugün masana yine bir harita geldi, kenarında yine fiyat yazmıyor.", [
    ("Haritayı ters çevir, arkasına bak.", ist(0.03) + ulku(-3) + bati(3), 7), ("Fiyatı sormak korkaklıktır.", ulku(8) + sd(0.04) + bati(-5) + ist(-0.02), 7), ("Haritayı duvara as, altına fiyatını yaz.", ulku(3) + pp(-25) + ist(0.01), 5)], YAZ, {
    "n": "Bedava toprak tarihte en pahalı maldır. Faturası da çoğunlukla hediyeyi alanın torununa gelir.", "t": "Bedelini biliyoruz. Bilmeyen bize masal anlatmasın.", "m": "Cennet de bedelsiz değil. Ama harita da cennet değil."})
O("t45.305", "Kolaya Kaçış", "1947 yazı. Tunceli'nin yasak bölgeleri kalkmak üzere, 1938'de sürülenler dönüş için bekliyor. Sürgündeki bir kadın Balıkesir'de komşusuna kilim öğretmiş, adını sormuşlar, “dağ çiçeği” demiş; başka bir adı var, söylememiş. Müfettişin raporunda bir cümlenin altı çizili: toprak dağıtılsaydı köylü bizim olurdu.", [
    ("Dönsünler. Köylerine tapu ve okul.", ist(0.05) + gecim(4) + pp(-60) + rejim(0.05) + bina(350, "infrastructure"), 6), ("Dönsünler, ama rapor kapansın. (Tarihî)", ist(0.01), 10), ("Yasak bölge kalsın.", ist(-0.05) + sd(0.01) + pp(20) + rejim(-0.05), 2)], YAZ, {
    "n": "1937-38'de binlerce insan öldürüldü, binlercesi sürüldü. “Kürt yoktur” demek devlete bir cümleye mal oldu, ülkeye bir yüzyıla.",
    "s": "Ağaya dokunmadan köylüyle barışmak istediler. Köylüye dokunup ağayla barıştılar.", "k": "Cumhuriyet'in en karanlık dosyası bu. Kapağını açmayan onu savunmuş sayılmaz."})
