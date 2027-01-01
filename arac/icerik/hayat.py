"""Hayat ve kültür, 1945-53: 09-hayat-ve-kultur araştırmasından."""
from dsl import *
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC
def sonra(i, g): return f"hidden_effect = {{ country_event = {{ id = {i} days = {g} }} }}\n"
AI = lambda y: f"has_country_flag = t45_yol_{y}"

O("t45.348", "Posta Kutusu", "Ankara Radyosu kayıp yakınlarını arayanların mektuplarını okuyor. On beş günde yüzlerce mektup. Kahvede otuz kişi bir radyonun başında. Bu akşam spiker bir kadının mektubunu okudu: kocası 1941'de askere gitmiş, köyün adını yanlış yazmışlar. Arka masadan bir adam ayağa kalktı, sonra geri oturdu. Sonra yine kalktı.", [
    ("Programı her akşam yap.", ist(0.03) + pp(-15), 9), ("O saate Radyo Gazetesi'ni koy.", sd(0.02) + rejim(-0.01), 5)], YAZ, {
    "n": "Yüz elli bin radyo, dört milyon dinleyici. Devlet radyoyu millete konuşmak için kurdu; bir programda milletin birbiriyle konuştuğunu fark etti."})
O("t45.354", "Bursa'dan Bir Zarf", "Aralık 1945. Ankara'da Kars konuşuluyor, İstanbul'da bir matbaa daha yeni yıkıldı. Bursa Cezaevi'nin mektup memuru bir zarf açtı: Nâzım Hikmet karısı Piraye'ye her akşam dokuzla on arasında şiir yazıyor. Memur siyasi bir şey aradı, üç kez okudu. Zarfı kapatmadan önce saatine baktı. Dokuza on vardı.", [
    ("Mühürle, gitsin.", ist(0.02) + rejim(0.01), 10), ("Bir suretini dosyaya koy.", pp(15) + rejim(-0.02), 5)], YAZ, {
    "n": "Aynı haftanın iki belgesi var: biri nota, biri aşk şiiri. Hangisinin kalacağını o gün kimse doğru tahmin etmezdi.",
    "s": "Onu içeride tuttular. Saati içeride tutamadılar."})
O("t45.352", "Listede Kaç Kadın?", "Aday listeleri yazılıyor. 1943 Meclisi'nde on altı kadın vardı. Çok partili seçim yaklaştıkça listelerde kadınlar aşağı kayıyor. Nakiye Elgün kalemi aldı, üstten saydı, alttan saydı. “İki türlü de az,” dedi.", [
    ("Her ilde bir kadın, ilk üç sırada.", rejim(0.04) + bati(2) + pp(-45) + ist(0.02) + pop("neutrality", 0.01), 4), ("Teşkilat bilir. (Tarihî)", pp(20) + ist(-0.01), 10)], MEC, {
    "n": "Tek parti kadınları yukarıdan koyuyordu, rekabet onları aşağıdan eledi. Demokrasinin gelişi her rakamı yükseltmedi.",
    "k": "Hakkı 1934'te verdik. Sırayı vermeyi unuttuk."})
O("t45.351", "Arslanköy'ün Sandığı", "1947, Mersin. Arslanköy'de muhtarlık seçimi köylünün istediği gibi yapılmadı. Köylüler sandığı vermedi. Jandarma geldi, kadınlar sandığın üstüne oturdu. Şimdi ağır cezayla yargılanıyorlar. Savcı sandığı delil olarak istedi. Köyden cevap: “Sandık bizde. İçindeki de bizim.”", [
    ("Davayı düşür, seçimi yenile.", rejim(0.08) + ist(0.03) + pp(-40) + pop("democratic", 0.02), 6), ("Kanun kanundur. (Tarihî)", rejim(-0.04) + ist(-0.03) + pop("democratic", 0.04) + sonra("t45.369", 150), 9)], E_ + "gathering_protest", {
    "n": "Demokrasi tarihini genellikle liderlerin nutuklarıyla anlatırız. Bir sandığın üstüne oturan kadınlar daha kısa bir cümle kurmuştu.",
    "s": "Ne parti gönderdi onları ne gazete. Kendileri geldiler."})
O("t45.341", "Çatı Kapandı mı?", "Zeytinburnu, gece iki. Dört aile aynı anda çalışıyor. Yapı hâlindeyken yakalanırsa polis yıkar, çatısı kapanıp içine girilmişse mahkeme kararı ister. Çatı, fabrikanın attığı tenekelerden. Güneş altıda doğuyor. Yedi yaşındaki Hatice yatağı içeri taşıdı, teneke gelmeden yattı.", [
    ("Polis altıdan önce gelmesin.", ist(0.03) + gecim(-3) + sonra("t45.342", 1000), 9), ("Dörtte gelsin.", ist(-0.05) + rejim(-0.02) + gecim(2), 3), ("Arsa ver, yol aç, suyu getir.", gecim(4) + pp(-60) + ist(0.05) + bina(797, "infrastructure"), 5)], E_ + "generic_construction_site", {
    "n": "Şehir planını belediyeler çizer, şehri gece çalışanlar kurar. İkisi uzun yıllar birbirini görmezden gelecek.",
    "s": "Fabrikanın attığı tenekeyle fabrikanın işçisi ev yapıyor. Özeti bu."})
O("t45.342", "Tapu Sözü", "Seçim yaklaşıyor. Hatice'nin mahallesinde artık iki bin ev var, su bir çeşmeden. Üç ayrı partinin üç ayrı adayı aynı kahvede aynı sözü verdi: tapu. Hatice'nin babası her birine aynı soruyu sordu: “Çeşme ne olacak?”", [
    ("Önce su, sonra tapu.", gecim(3) + ist(0.04) + pp(-30), 7), ("Tapu kâğıdı dağıt, çeşmeye bakarız.", pop("neutrality", 0.02) + pop("democratic", 0.02) + ist(-0.01) + pp(20), 8), ("Yık.", ist(-0.08) + pop("communism", 0.02), 1)], P + "political_rally")
O("t45.345", "Bilet Vergisi", "1948 yazı. Belediyeler yabancı filmden yüzde yetmiş, yerli filmden yüzde yirmi beşe kadar vergi alabilecek. Hollywood'un İstanbul temsilcisi bağırıyor, Amerikan konsolosluğu rapor yazıyor. Beyoğlu'nda bir ışıkçı ilk kez bir yerli filmde çalışıyor; ışığın nereye düşeceğini Mısır filmlerinden öğrenmiş.", [
    ("Yerli film büyüsün. (Tarihî)", ist(0.02) + gecim(-2) + bati(-2) + sonra("t45.355", 430), 10), ("Hollywood'la aynı vergi.", bati(3) + pp(15), 4), ("Kahire filmlerine de indirim.", ist(0.03) + bati(-1) + varsa("EGY", opinyon("EGY", "t45_yardim")), 4)], P + "upheaval_celebration", {
    "n": "Amerikan yardımının sürdüğü günlerde iki ülke sinema bileti yüzünden çekişti. Yeşilçam bir sanat manifestosundan değil, bir vergi cetvelinden doğdu."})
O("t45.355", "Üç Kez Sansür", "Ömer Lütfi Akad ilk filmini çekti: Vurun Kahpeye. Komisyon onayladı, baskı gelince geri aldı, yine onayladı, yine baktı. Makinist filmi üç kez taktı, üç kez çıkardı. Son seferde komisyon üyelerinden biri aynı yerde yine ağladı.", [
    ("Göster, kesmeden.", ist(0.01) + rejim(0.04) + pop("neutrality", 0.01), 8), ("Sonunu değiştir.", rejim(-0.03) + pp(15), 5)], YAZ, {
    "k": "Aliye öğretmeni bir kez köyde, üç kez komisyonda taşladılar.", "m": "Filmde bizi yalnız bir türlü gösteriyorlar. Taşı atanı da yazın, atmayanı da."})
O("t45.343", "Şampiyona Ev", "Londra'dan altı altınla dönen güreşçiler Sirkeci'de omuzlarda. Gazeteler kampanya açtı: şampiyonlara ev ve para. Yaşar Doğu'ya bir zarf uzattılar. Zarfı annesine verdi, annesi fırıncıya.", [
    ("Devlet de versin. Hak ettiler.", ist(0.05) + sd(0.02) + gecim(1) + bayrak("t45_sampiyon_para") + sonra("t45.344", 1400), 10), ("Para değil iş verelim: beden terbiyesi hocalığı.", ist(0.03) + pp(-20) + sonra("t45.344", 1400), 4)], P + "upheaval_celebration")
O("t45.344", "“Beynimizden Vuruldu”", "1952. Helsinki Olimpiyatı'na haftalar var. Milletlerarası kurul, 1948'de para alan şampiyonları profesyonel saydı. Yaşar Doğu cumhurbaşkanına telgraf çekti: bu haber bizi beynimizden vurdu. Minderin kenarında çantası hazır, içinde bir havlu, bir de annesinin koyduğu ekmek.", [
    ("İtiraz et, geç kalındı.", ist(-0.05) + bati(-1), 10, "has_country_flag = t45_sampiyon_para"),
    ("Hocaların listesini gönder: hiçbiri para almadı.", ist(0.06) + sd(0.04) + pp(40), 10, "NOT = { has_country_flag = t45_sampiyon_para }")], YAZ, {
    "n": "İyi niyetle açılan zarfın faturası dört yıl sonra geldi. Yönetmeliği okuyan bir memur, birkaç madalya ederdi."})
O("t45.349", "Yaprak", "Ocak 1949. Orhan Veli Ankara'da tek yapraklık bir dergi çıkarıyor. Parayı bir diplomat buldu, matbaa korkup basmayınca başka matbaa bulundu. Şair paltosunu sattı; dergi çıktı, üşüdü. İlk sayfada Nâzım'ın serbest bırakılması isteniyor.", [
    ("Bırak çıksın.", ist(0.02) + rejim(0.02), 9), ("Diplomatı merkeze çek.", rejim(-0.03) + pp(15) + bati(-1), 5), ("Devlet aboneliği al, gizlice.", pp(-10) + ist(0.03), 4)], YAZ)
O("t45.353", "19.15'te Amerika", "19 Aralık 1949. Amerika'nın Sesi her akşam 19.15'te Türkçe. Sokakta çocuklar birbirine Bill diyor, sayışmada Amerika birinci geliyor. Mahallenin yaşlı hattatı çırağına Tom Mix'in adını sülüsle yazdırdı. “Güzel oldu,” dedi, “keşke bizden olsaydı.”", [
    ("Çocuk bu, büyür.", bati(3) + ist(0.01), 10), ("Nasreddin Hoca'nın çizgi romanını bastır.", ist(0.03) + pp(-15) + gecim(1), 6), ("Yerli dalgada aynı saate Karagöz.", ist(0.02) + bati(-2) + ulku(2), 4)], GOST, {
    "n": "Yardım gemiyle gelir, hayranlık çizgi romanla. Gemi sayılabilir, öteki sayılmaz.", "t": "Bozkurt'un yerine kovboy. Atı olan kazanıyor galiba.", "s": "Traktörü parayla, kahramanı bedavaya veriyorlar. Pahalı olan ikincisi."})
O("t45.356", "Çorap Teftişi", "Mart 1950. Niğde Valisi bir köyde halkı sıraya dizdi, ayaklarını uzattırdı: çorap giyen var mı? Orhan Veli bunu yazdı. Köyden biri çorabını o gün ilk kez giymişti, vali bakmadan geçti. Adam hâlâ buna kızıyor.", [
    ("Valiyi merkeze al.", ist(0.03) + rejim(0.03) + pp(-20), 7), ("Çorap dağıt.", gecim(1) + ist(0.02), 6), ("Teftiş usulüne uygundur.", ist(-0.03) + pop("democratic", 0.03), 4)], P + "political_rally", {
    "n": "Devletle köylü arasındaki mesafe kilometreyle ölçülmez. Bazen bir çorap boyudur."})
O("t45.340", "Öğretmeni Tutukladılar", "29 Mart 1950. Bizim Köy'ün yazarı, yirmi yaşındaki öğretmen Mahmut Makal tutuklandı. Ulus kitabı komplo sayıyor, muhalefetin gazetesi Zafer yakında ona “mukaddes kitap” diyecek. Kendi köyünde de kızgınlar: “Rezil ettin bizi.” Avukatı Süreyya Ağaoğlu kitabı masaya koydu: “Hangi satır yalan?” (Sahne ve söz kurgudur; Makal bir ay sonra duruşma görmeden bırakıldı.)", [
    ("Serbest bırak, köye yol götür.", rejim(0.05) + gecim(2) + ist(0.03) + pp(-35), 7), ("Seçime kadar içeride kalsın.", rejim(-0.06) + pop("democratic", 0.05) + ist(-0.02), 5), ("Kitabı bütün vekillere dağıt.", rejim(0.03) + pp(-20) + ist(0.01) + ulku(2), 4)], YAZ, {
    "k": "Enstitülerin kendi çocuğu aynayı tuttu. Aynayı tutuklamak bize yakışmadı.",
    "m": "Kitapta yokluk var, doğru. Sabırla yaşayanların sabrı da yazılsaydı.",
    "s": "Köyü seven herkes köyden uzakta oturuyordu. Bu çocuk içeriden yazdı.",
    "n": "Kitabı muhalefetteyken kutsal sayanlar iktidarda onu tekrar okudular. Kitap değişmemişti."})
O("t45.347", "Brezilya Ne Kadar?", "Türkiye Suriye'yi yedi sıfır yenip 1950 Dünya Kupası'na hak kazandı. Federasyon bilet fiyatını öğrendi, sessizlik oldu. Kaleci çantasını topladı, sonra boşalttı, sonra yine topladı.", [
    ("Gemiyle gitsinler. Topu yolda bulurlar.", gecim(2) + pp(-50) + ist(0.06) + bati(2) + sonra("t45.357", 70), 4), ("Para yok. (Tarihî)", ist(-0.02) + pp(20), 10)], GOST)
O("t45.357", "Belo Horizonte'de Türk Bayrağı", "Takım on dokuz günde vardı, ikisi deniz tuttuğu için oynayamadı. İlk maçta Lefter Küçükandonyadis'in ortası, kafa, gol. İkinci yarı beş gol yediler. Dönüşte Galata rıhtımında on bin kişi vardı ve hiçbiri beşi saymadı.", [
    ("“Kaç kaç bitti?” “Bir.”", ist(0.06) + sd(0.03) + bati(2), 10)], P + "upheaval_celebration", {
    "n": "Türkiye gerçekte gitmedi. Bu sayfayı bir bilet parası yazdı."})
O("t45.350", "Çukura Düşen Şair", "10 Kasım 1950 gecesi Orhan Veli Ankara'da belediyenin kazdığı bir çukura düştü. Dört gün sonra İstanbul'da öldü, otuz altı yaşındaydı. Cebinden yirmi sekiz kuruş çıktığı anlatılır. Aşiyan'a gömülürken bir simitçi durdu, kim olduğunu sordu. “Süleyman Efendi'yi yazan,” dediler. “Nasırı olan mı?” dedi simitçi.", [
    ("Çukuru kapat, yerine adını yaz.", ist(0.02) + pp(-10), 10), ("Şiirlerini okul kitabına koy.", ist(0.03) + rejim(0.02), 6)], E_ + "europe_funeral", {
    "n": "Türk şiirinin en hafif adamı, en ağır ölümü seçmedi. Belediye seçti."})
O("t45.358", "Yeni Yılda Yeni Ses", "1 Ocak 1951. İstanbul Radyosu'nda on dokuz yaşında bir öğrenci canlı yayına çıktı: Zeki Müren. Yayından sonra stüdyonun telefonu çaldı, arayan Hamiyet Yüceses'ti. Telefonu açan nöbetçi, kimin aradığını üç kez sordu, üçünde de ayağa kalktı.", [
    ("Haftada bir yayına al.", ist(0.04), 10), ("Önce kostümünü konuşalım.", pp(10) + ist(0.01), 2)], E_ + "journalists_speech")
O("t45.346", "Paspas Tahtasından Bağlama", "Kasım 1952. Bas-bariton Ruhi Su ve eşi Sıdıka Su tutuklandı. Sansaryan Han'da işkence gördü. Koğuşta bir mahkûm paspasın sapından ve tahtasından ona bir bağlama yaptı. Telleri nereden bulduğunu söylemedi. Gardiyan sesi duydu, kapıya geldi, kapıyı açmadı.", [
    ("Türkülerini radyoya geri ver.", rejim(0.06) + ist(0.03) + pop("communism", 0.01) + pp(-30), 4), ("Bağlamaya el koyun.", rejim(-0.05) + ist(-0.03), 4), ("Kapıyı açmayan gardiyana dokunmayın.", ist(0.02) + rejim(0.01), 8)], YAZ, {
    "s": "Deyişi yasakladılar, paspas kaldı. Paspastan da deyiş çıktı.", "n": "Bu işkence iddia değil, tanıklıklarla kayıtlı. Dosyada ise yalnız “ifadesi alındı” yazıyor."})
