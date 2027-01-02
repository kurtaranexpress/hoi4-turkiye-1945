# A — Kod ve denge denetimi

**İncelenen commit:** `9637dc841d58b562c8312d382d8429101d2784fd` (`claude/ilk-surum`)

**Claude'a yönelik çalışma belgesi; oyuncuya gösterilmemeli.** Kod ve durum geçişleri üzerinden inceleme. Kaynak satırları yukarıdaki commit'e aittir; oyun içindeki üretilmiş dosyaların satırları değildir. HOI4 1.16.7 çalıştırılmadı. Benzetimin yorumlayıcısından izole edilmiş birkaç küçük Python doğrulaması yapıldı; tam senaryo çalıştırması yapılmadı. Aşağıdaki sayısal başlangıç durumları regresyon girdileridir, gerçek bir oynanışın kaydı değildir. **Kesin** = kaynakta gösterilebilen sonuç; **olası** = motorun zamanlama/kapsam davranışına, ulaşılabilirliğe veya tasarım niyetine bağlı. Öncelik sırası ilk iki yılın ve test güvenilirliğinin etkisine göredir.

## Bulgular

### 1. [P0] Benzetimin siyasi güç ve istikrarı gerçek ekonomiden kopuk

- **Yer:** `arac/oynat.py:35–36,55–60,73–106,136`; `arac/icerik/temel.py:96–132,294–298`; `arac/icerik/dert.py:108,123`.
- **Sorun:** Benzetim ruhların varlığını tutuyor, fakat dinamik değiştiricileri ve ruhların etkilerini siyasi güç ve istikrar hesabına uygulamıyor. Her ay sabit +42 PP veriyor. Gerçek başlangıç betiğinde taban istikrar 0,55; benzetimde 0,51. Bu değerler aynı kavram olmayabilir (taban/etkin istikrar), ama benzetim ayrımı yapmıyor. Hem karar satın alma sıklığı hem DP'nin istikrar kaynaklı gücü sapıyor.
- **Somut durum:** `t45_hard=80`, `t45_soviet=70`: gerçek değiştirici formülleri istikrar/PP için -0,15 ve Sovyet kaynaklı PP için -0,14 üretir. Benzetimde `has_stability` doğrudan `s.ist` üzerinden; PP hâlâ +42/ay. Aynı göstergelerle aynı kararların hangi tarihte alınabileceği veya 0,65/0,8 eşiklerinin aşılıp aşılmadığı karşılaştırılamaz.
- **En küçük değişiklik:** Başlangıç ve etkin istikrarı ayır; en azından bu iki dinamik değiştiricinin ve rejim terazisinin PP/istikrar etkisini hesapla. Bu yapılana kadar benzetim raporuna PP/istikrar sonuçlarının gerçek oyun kalibrasyonu olmadığı uyarısını koy.
- **Eminlik:** kesin (eksik hesap); miktarsal gerçek oyun farkı ölçülmedi.

### 2. [P0] Yabancı ülke durumu yorumlayıcıda sistematik olarak yok sayılıyor

- **Yer:** `arac/oynat.py:41,47–72,78,93,106–111`; `arac/icerik/temel.py:367–377,651,708,735–743,756–759,786–801`.
- **Sorun:** Zamanlanmış olaylar ülke kapsamından kopartılıp aynı kuyruğa konuyor. `any_country`, yabancı savaş/ittifak/iç savaş koşulları ve çoğu yabancı tag bloğu yanlış kabul ediliyor, `country_exists` ise her zaman doğru. Bu, sadece savaş simülasyonunun olmaması değil; Türkiye'nin iç göstergelerine doğrudan giren komşu etkilerinin de yokluğu. Tersi koşullarda desteklenmeyen koşul doğruya dönüşebiliyor.
- **Somut durum:** Temel'deki 1945-07-26 ENG takvim girdisi ülke bilgisi kaybolarak işlenir. 1946 Nisan sonrası Yunanistan iç savaşı gerçekleşmişse `any_country = { original_tag = GRE has_civil_war = yes }` gerçek aylığa +0,4 Sovyet, +0,2 geçim verir; izole D.k testinde bu koşul daima yanlış. Demokratik GRE için 1947 sonrası dış güven katkısı da değerlendirilemiyor. `NOT = { is_in_faction_with = SOV }` ise ittifaktan bağımsız doğru olur.
- **En küçük değişiklik:** Ülke kapsamını olay kuyruğunda tut; tam dünya motoru yerine test senaryosu girdisi olarak GRE/SOV/USA gibi sınırlı ülke durumları ver. Desteklenmeyen kritik koşula sessiz false yerine raporlanabilir UNKNOWN/uyarı üret. Türkiye dışındaki olayları Türkiye seçeneği gibi seçme.
- **Eminlik:** kesin; iki örnek koşul izole yorumlayıcıda doğrulandı.

### 3. [P0] Benzetimin oyun kuralları menüsü tek seçeneğe sabit

- **Yer:** `arac/oynat.py:67,72`; `arac/icerik/temel.py:709–711,800–801`; `arac/icerik/dert.py:114`.
- **Sorun:** Yalnız `t45_stalin=TARIHI` doğru; geri kalan bütün oyun kuralları yanlış. Böylece başka kuralın TARIHI seçeneğini dışlayan koşul otomatik doğru. Sonuç yanlış kural altında üretilen tarih/denge.
- **Somut durum:** `t45_sscb=TARIHI` istendiğinde bile `NOT = { has_game_rule = { rule = t45_sscb option = TARIHI } }` yorumlayıcıda doğru (izole test). 1953 sonrası `t45_catlak=100` ve diğer koşullar da sağlanırsa tarihî kuralın dışladığı eşiği açabilir. Stalin SERT veya SAKIN için de 1945 ay artışı 2,5 veya 0,7 değil hep 1,5.
- **En küçük değişiklik:** D kurucusuna kural-seçenek sözlüğü; varsayılanı bookmark/oyun kuralı tanımından al, bilinmeyen kuralı bildir. Üç Stalin seçeneği ve iki SSCB seçeneği için küçük koşul testi.
- **Eminlik:** kesin.

### 4. [P0] Açılış değerleri kaynak sırasındaki atamalardan toplanıyor, açılış betiği yürütülmüyor

- **Yer:** `arac/oynat.py:35–41,142`; `arac/icerik/temel.py:294–324,634–654,661–689`; `arac/icerik/irade.py:129–131,145–147,346`; yardımcı `koltuk.py:14,176–184`.
- **Sorun:** Regex, `t45_dogu = ` içeren scripted_effect dosyalarının tüm sayı atamalarını bağlamsız okuyor (başka etki veya ülke içerisindeki son atama açılışın üstüne yazabilir). `t45_ilk_gun` yerine yalnız `t45_surec_kur` çalışıyor; gerçek açılışın `t45_kadroyu_kur` ve diğer çağrılarının eşdeğerleri doğrulanmamış. Gerçek irade daily girişi `t45_ilk_gun_tamam` ister, benzetim doğrudan etkisini çağırır.
- **Somut durum:** 1945-06-07, gerçek açılış Türkiye için kabineyi kurar. İlk irade hesabında `t45_kl_tarim` 1 veya 3 olması ayda +1 saha hızıdır. Benzetim ancak regex tesadüfen bu değeri topladıysa aynı sonucu verir; sıfır/yok veya başka bir atama gelirse o katkı yoktur. Açılış sırası hatasını da benzetim hiç göstermez.
- **En küçük değişiklik:** Sadece TUR için başlangıç etkilerini gerçek yürütme sırasıyla ve aynı flag kontrolüyle çağır; yabancı olayları #2'deki basit kapsamla ayır. İlk gün sonu değişkenleri ve fikirler için sabit snapshot karşılaştırması.
- **Eminlik:** kesin (kurulum yolları aynı değil); spesifik başlangıç değerlerinin ne ölçüde farklı olduğu olası, tüm üretilmiş dosyalar çalıştırılmadı.

### 5. [P1] Toprak ilerledikçe bir eşikte CHP'nin sandık kazancı düşüyor

- **Yer:** `arac/icerik/toprak_oy.py:7–10`; `arac/icerik/dert.py:106–111,117–119`.
- **Sorun:** Toprak reformunun orta katkısı ekmek çözümünün katkısıyla birikiyor; büyük katkı ise ekmek çözümünü dışlıyor. Bu, aynı işi iki kez ödememe hedefinin tersine dönmüş basamağı.
- **Somut durum:** `t45_ir_gecti=yes`, `t45_cozum_ekmek=yes`, `s_koy=20`, diğer DPS koşulları değişmiyor ve toplam 0/100'e kırpılmıyor. `yer=54`: -8-10=-18 DP puanı. `yer=55`: -14; ekmek -10 satırı kapanır. Daha iyi saha sonucu DP'yi 4 puan güçlendirir.
- **En küçük değişiklik:** Orta ve büyük toprak katkısını bir ortak "en güçlü katkı" hesabına bağla veya ekmek -10 satırını iki toprak basamağı ile de dışla; o durumda orta basamakta da ters atlama olmaması için orta katkıyı en az 10 yap. Alternatif ekmek çözümlerinin gerçek bağımsız faydası amaçlanıyorsa üst üste binmenin her iki basamakta aynı kuralı olsun. 11/12/54/55 sınır testi.
- **Eminlik:** kesin (aritmetik ayrıca doğrulandı).

### 6. [P1] Toprak sahiplerinin süren yaptırımı rejim değişince kalıcı ruh olabilir

- **Yer:** `arac/icerik/irade.py:180–185`; `arac/icerik/sahip.py:17–19,25–33`; yardımcı `irade_pencere.py:58,63–65`.
- **Sorun:** Normal kapanış `t45_ir_karsilik_bitir` çağırır; başka rejime/cuntaya geçişte iptal dalı çağırmaz. 5. aşamaya geçildiğinde günlük işleyiş ve ekran biter. Aktif ambar ruhu kalabilir, onu kaldıran karşılık döngüsü çalışmaz.
- **Somut durum:** 1946'da `asama=3`, `t45_ir_k_ambar=yes`, `has_idea=t45_ir_ambar`; ardından `t45_cunta=yes` ve ACIK yanlış. `asama=5`; ay döngüsü yok, 1947 kapanış kontrolü de artık yok. -0,04 stability_factor ve +0,02 consumer_goods_factor taşıyan ruhun bu sistemde bir çıkışı kalmaz.
- **En küçük değişiklik:** İptal dalında da ortak temizlik etkisini çağır (veya iptal değil askıya alma isteniyorsa geri dönüşü ve yaptırımın sahibi olan aktif sistemi belirt).
- **Eminlik:** kesin, bu dosyanın iptal dalı için; dışarıda bağımsız bir fikir silme yolu aranmadı.

### 7. [P1] Süresi dolmamış sözler dosya kapanışında donuyor

- **Yer:** `arac/icerik/irade.py:80–92,134–142,180–185,313–317`.
- **Sorun:** Sözlerin vade sayacı sadece `gun_` içinde. Haziran 1947 raporu `asama=4` yapar; rejim iptali 5 yapar. Açık sözler ne sona eriyor ne sonraki siyasi hafızaya devrediliyor.
- **Somut durum:** 1947 Nisan'ında bir aktörün 150 gün vadeli bakanlık sözü `z4=1,zg4=150`. Mayıs sonuna gelindiğinde hâlâ açık; 1 Haziran sonrası `asama=4` ve vade hareket etmez. Rapor yalnız z=2/3'ü saydığı için bu yükümlülüğü de atlar. Söz defterinin "fatura sonra gelir" vaadi gerçekleşmez.
- **En küçük değişiklik:** Söz vadesini dosyanın aşamasından ayır, sadece başlangıç ve bekleyen z=1 koşuluyla yürüt. Rapor açık sözleri ayrı saymalı. İptalde hangi sözlerin geçerli kalacağına açık bir kural koy.
- **Eminlik:** kesin.

### 8. [P1] Gündeme dönme düğmesi, gerçekten değişen bazı tutumları tanımıyor

- **Yer:** `arac/icerik/irade.py:62–75,124–126,245–248,283–289,328–335`.
- **Sorun:** `t45_ir_degisti` yeni oylama için zorunlu; ancak `tut` bu bayrağı koymuyor. Bazı seçenekler tutumu gerçekten değiştirirken DEG yok. Bu görünür kuralla çelişiyor; dört müdahale kullanıldıysa oyuncu masadan çıkamaz, dışarıdan kabine değişimi veya başka bir olay beklemek zorunda kalır.
- **Somut durum:** Başarısız ilk sayım `asama=2, gun=0`, `hamle=4`, `degisti=no`, açık söz yok. 7006'nın bekletme seçeneği aga +10, koy -15 verir ama DEG yok. Sonraki 7031'in ikinci seçeneği de aga +8, kadro -15 verirken aynı kilit kalır. `gundem` koşulu karşılanmaz; tutumlar değişmiş olmalarına rağmen.
- **En küçük değişiklik:** Başarısız sayım sonrası eski gerçek oy tahmini ile yeni tahmini karşılaştır; bu değişmişse veya metin/kabine/söz değişmişse yeniden gündem açılsın. En küçük geçici yama: ilgili aşamada gerçek `tut` değişimine DEG ekle.
- **Eminlik:** kesin (koşul çelişkisi); tamamen kaçışsız olması olası değil, kabine değişimi gibi dış yollar var.

### 9. [P1] Açık bırakılmış olay penceresi eski aşamayı geri getirebilir

- **Yer:** `arac/icerik/irade.py:121–126,180–185,193,224–227,330–335`; yardımcı `arac/dsl.py:206–215`, `arac/icerik/plan.py:14`.
- **Sorun:** Düğmelerin koşulu açılış anında, olay seçeneklerinin çoğu ise seçildiğinde aşamayı yeniden doğrulamıyor. Eski komisyon seçeneği `_takvim` ile aşama 1'e döner, ama `gecti` silinmez. Aynı mantık bekletme etkisinde de var.
- **Somut durum:** `asama=1,gun=1` iken 7013 aç; saati ilerlet, 7005 kabulü `asama=3,gecti=yes` yapsın; sonra eski 7013'te 24 günlük takvimi seç. Son durumda `asama=1,gecti=yes`; ikinci oylama ve kabul seçeneği mümkün. Aktif ambar/söz/karşılıklarla geçersiz geçiş de oluşabilir.
- **En küçük değişiklik:** Aşama değiştiren (ve kaynak harcayan) seçeneklerin etki başlangıcında tekrar geçerlilik kontrolü; eskiyse yalnız "dosya artık bu aşamada değil" ve gizli durum değişikliği yok. Geçiş fonksiyonlarını asama/gecti için idempotent yap. Düğmenin zaten denetlediği koşula güvenme.
- **Eminlik:** olası: HOI4'te olay penceresi açıkken saat ilerletilmesi ve seçeneğin yeniden değerlendirilmesi gerçek oyunda denenmeli. Gecikmiş seçeneğin betik etkisi kesin.

### 10. [P1] Sınavın biten süreli kararı yeni sınavı da kolaylaştırıyor

- **Yer:** `arac/icerik/yasat.py:93–105,115–130,141`; `arac/icerik/iktidar.py:20,37,47,52,54–65`; yardımcı `arac/dsl.py:256–268`.
- **Sorun:** Bütün aşamalar ortak `t45_sinav`, iktidar yolları da ortak `t45_iktidar` kullanıyor. Süreli kararların bitiş etkileri kaynak aşamanın/yolun hâlâ etkin olup olmadığını kontrol etmiyor. Gecikmeli olay seçeneklerinde de aynı durum var.
- **Somut durum:** Bir sınavın SAY sayacı TUT-1, baskı eşik altında; son ay bir 150 günlük karar başlatılır (DSL'de 90 güne kısalır). Aylık kontrolde sınav geçilir, sonraki odak başka aşamanın V'sini sıfırlar/yeni başlangıca kurar; eski kararın süre sonu bu yeni V'yi düşürür. İktidar yolunun 540 günlük büyük çözümü sırasında hükümet değişirse `-9` yeni yolun göstergesine yazılabilir.
- **En küçük değişiklik:** Biten karar/olayın tarihsel ve bütçe etkisi kalabilir; sınav/iktidar baskısı etkisini yalnız kaynak `SUR` (veya değişmez aktif-yol kimliği) ile koşullandır. Böylece önceki soruna harcanan PP iki soruna birden ödeme olmaz.
- **Eminlik:** olası (aşama gizlenince motor aktif kararın remove_effect'ini hangi koşulda çalıştırıyor, gerçek oyunda ölçülmeli; benzetim 131/150'de koşulsuz yürütür).

### 11. [P1] İktidar göstergesinin sahibini takip etmeyen tek ortak durum

- **Yer:** `arac/icerik/iktidar.py:20,27–43,66–68`; yardımcı `arac/icerik/iktidar_metin.py:13–18,49,80–81`.
- **Sorun:** Yolu açan AC bayrağı kalıcı, V ve SAY ise ortak. İlk A→B geçişinde B'nin AC yoksa sayaçlar sıfırlanır; sonra A'ya dönüldüğünde AC zaten var, yeni kurulum yapılmaz. Yorumdaki "iktidar değişip yeni yol başlarsa gösterge o yolun başından sayılır" yalnız ilk kez doğru.
- **Somut durum:** 1951 CHP + DP kurulmuş (kazanan açık); sonra `t45_dp_yasak` ile kapalı yol açılır, V 42 ve SAY 0 olur. Başka bir aşamada açık yola dönüldüğünde önceki AC korunuyorsa A, B'nin basıncını/sayacını kullanır. KAPSIZ geçici olarak geçişi önlüyor, ancak kapalı dert tamamlandığında engel kalkabiliyor. Daha önce A'nın üç küçük işi ve çözümü yapılmışsa ortak SAY değerinin taşınması kapanışı da etkileyebilir.
- **En küçük değişiklik:** Aktif yol ID'si ve her yolun V/SAY değerini ayrı sakla; en küçük çözüm yol değiştiğinde ortak V/SAY'ı sahibine göre başlat, AC bayrağını yalnız açılış olayının tekrarını önlemek için kullan.
- **Eminlik:** kesin (durum sahipliği hatası); verilen geçişi normal oyunla tetiklemek test edilmeli.

### 12. [P1] Kanunun kapanmış/iptal edilmiş hâli ile sonradan uygulama odağı uyuşmuyor

- **Yer:** `arac/icerik/irade.py:185,187–193,321–325`; yardımcı `arac/icerik/odaklar.py:84,126,170–171`, `irade_pencere.py:58–59`.
- **Sorun:** `yukaridan` her durumda gecti ve 17 bayrağı, +30 gerçek/defter, tam kapsam verir. Yalnız asama<3 ise 3'e geçirir. Kapalı (4) veya iptal (5) dosyada saha aylığını başlatmaz; fakat DP hesabı ve diğer sistemler yeni sonucu kanun geçmiş gibi okur. `onyedi` de dosya kapanınca aktör tutumlarına yazabilir, artık vadesi çalışan söz defteri yoktur.
- **Somut durum:** Haziran 1947'den sonra `asama=4,yer=90,defter=95`; ilgili alternatif yol odağı tamamlanır. `yer=120,defter=125,asama=4`; artık aylık saha clamp ve günlük görünüm güncellemesi yok. `asama=5` ise etiket de görünmezken gecti verilebilir.
- **En küçük değişiklik:** 1947'yi sonradan reform yapılmasının yasağına dönüştürme. Kapalı dosya için ayrı "sonradan uygulama" geçişi veya eski raporu değiştirmeyen yeni uygulama durumu; en azından sayıları hemen clamp et, gecti/asama invarianta uyumlu olsun. Odak etkisi özel yolun kanunu geçirmesi ise bunu açıktan modelle.
- **Eminlik:** kesin (koşul ve clamp yokluğu); geç tarihte odak erişimi oyuncu yolu üzerinden sınanmalı.

### 13. [P1] Gerçekte dağıtılan tarla ve rapor sayaçları ortak sınırı korumuyor

- **Yer:** `arac/icerik/irade.py:73,154–158,191–192,323`; `arac/icerik/sahip.py:27,62`.
- **Sorun:** Normal aylıkta yer kapsamla (45/75/100), defter 100 ile kısılır; sonra karşılıklar ve olay etkileri bu değerleri sınır dışında bırakabilir. Ayrıca kapsam daraltmak mevcut dağıtımı bir sonraki ay geriye doğru siler.
- **Somut durum:** `TAHLIYE=yes,yer=0,defter=0,hiz=0`: aylık clamp sonrası `defter=-1`. `kapsam=3,yer=90` iken 7065'te kapsam 2 yapılırsa sonraki ay yer ne kadar ilerlerse ilerlesin 75'e kısılır. Haziran 1947 raporunda saha(4) zaten kapanmış göstergeyi sınırsız artırabilir.
- **En küçük değişiklik:** Tek merkezî yer/defter normalizasyonu bütün sayaç güncellemelerinin sonunda; kapsam değişimini mevcut kazanımı silen üst sınır değil yeni dağıtımın kapasitesi olarak uygula (geri alma amaçlıysa ayrı bedeli ve açık açıklaması olsun).
- **Eminlik:** kesin (aritmetik); kapsam daralmasının tasarımda geri alma niyeti olası.

### 14. [P1] Söz defterinde gerçekleşen iş yerine bayrak kontrol ediliyor

- **Yer:** `arac/icerik/irade.py:80–88,134–142,190,274–276,301,336`; yardımcı `arac/icerik/odaklar.py:170–171`.
- **Sorun:** 2 numaralı söz tarlanın bu yıl ölçülmesi, fakat ölçüm yerine 17 uygulama emrini doğru sayar. 3 numaralı söz tapu ile kredi iken yalnız kredi bayrağına bakar. İkisi de vade dolmadan erken başarı verir ve aktör/itibar ödülünü öder.
- **Somut durum:** `yer=0,z2=1,17=yes`: ertesi günlükte söz yerine getirilmiş (z2=2) ve köylü +18, itibar +8. Hiçbir ekip tarlaya gitmemiş olabilir. Benzer şekilde `z3=1,kredi=yes,tapu=no` z3=2.
- **En küçük değişiklik:** 2 için en azından gerçek ölçümde başlangıca göre ilerleme (söz verildiği günün yer snapshot'u) ve 17, 3 için kredi ve tapu; eğer sözü "emir verilecek/kredi açılacak" diye kastediyorsan metni buna göre düzelt. Emir ile sonuç farklı ödül olmalı.
- **Eminlik:** kesin.

### 15. [P1] Sözlerin aynı gün kapanması yanlış muhatap gösterebilir, aktif sözler arayüzden kaybolur

- **Yer:** `arac/icerik/irade.py:116–119,134–142,305–309`; yardımcı `arac/icerik/irade_pencere.py:48–57`, `sahip.py:49–51`.
- **Sorun:** Her kapanış ortak `t45_ir_son` değişkenini yazıp aynı iki olay kimliğinden birini tetikler. Olayın içeriği o günkü tek global değerden okunur. Söz satırları ayrıca z>=1 olanları, yani sonuçlanmışları da önce ID sırasıyla koyar. Karşılık bayraklarından birinin varlığında üç satırla keser; `k_istifa` geçici yaptırım gibi bitmiyor.
- **Somut durum:** Aynı günlükte z2 ve z3 kapanır, son=3. Önceki olay daha sonra görüntüleniyorsa o da 3'ü gösterebilir. Ayrı bir durumda z1=2,z3=3,z4=2,z7=1, k_istifa=yes: ilk üç eski satır yer kaplar, vadesi süren 7 hiç görünmez.
- **En küçük değişiklik:** Söz kimliğini olay kimliğinde ya da bağımsız olay hedefinde taşı; eş gün kapanış testi. Arayüzde önce açık sözler (vadesi yakın olanlar), sonra özetlenmiş geçmiş sözler. Kalıcı istifa durumunu geçici karşılık sütunundan ayrı say.
- **Eminlik:** kesin (liste kırpımı); aynı gün yerelleştirme yarışı olası (event description'ın motorca okunduğu an test edilmeli).

### 16. [P2] Sahiplerin öfkesi tüketilebilen dört basamaktan sonra yaptırım üretmeyebilir

- **Yer:** `arac/icerik/sahip.py:20–30,35–56,67–72`; `arac/icerik/irade.py:162,178`.
- **Sorun:** Her basamak için bir kere kullanılan o7060–63 var, tekrar silinmiyor. Oyuncu bunların süren yaptırım bırakmayan karşılıklarını seçerse sonra sahiplerin tutumunun/öfkesinin kötüleşmesi artık yeni yaptırım üretmiyor. Öfke göstergesi görünür uyarı verebilir, ama yaptırım mantığı tükenmiş.
- **Somut durum:** 1946 sonu, `asama=3,17=yes,s_aga=-90,ofke=40`, o7060–63 evet, AMBAR/TAHLIYE/DAVA hayır (önceki çözümlerle kapanmış), DP kurulmuş. Her basamak bir(no) yüzünden kapalı; sonraki aylarda öfke yüksek kalır, bu modülde öfkenin kendisinden yeni maliyet yok. Saha hızı ve DP'de s_aga bedeli yine vardır; tüm bedeller yok demiyorum.
- **En küçük değişiklik:** Tekrar olay bombardımanı yerine son basamaktan sonra yüksek öfkeye tek geri döndürülebilir süreli saha bedeli koy veya çözümün sürdüğü müddetçe öfkenin artık niçin etkisiz olduğunu açık göster. Karşılık kalıcı çözüm ise ayrı bayrakla bağla.
- **Eminlik:** kesin (basamaklar tek kullanımlık); ne kadar sömürülebileceği olası, oyun dengesi testi gerekir.

### 17. [P2] Moskova dosyası kapalıyken en ağır eşikler yeniden açılabiliyor

- **Yer:** `arac/icerik/dert.py:87,93,113–115`; `arac/icerik/temel.py:709–721,756–760,786–792`.
- **Sorun:** Kapanan talep bayrağı ana dosyayı ve ilk iki eşik olayını kapatıyor, ama en ağır eşik ve savaş kontrolünde aynı filtre yok. Basınç değişkeninin diğer kaynaklardan büyümesi de mümkün. Eski talep ile daha sonraki genel Sovyet ilişkileri aynı değişkeni ve eşik zincirini kullanıyor.
- **Somut durum:** `t45_talep_kapandi=yes,t45_talep_rafta=yes`, bağımsız ve barışta TUR, `t45_soviet=85`, t45_f_ultimatom yok. 786–789 koşulu yeni t45.62 tetikler; alttaki iki kademe ve dosya görünmez. Üst eşik 99, batı<50 ve ultimatom ret bayrağı da oluşmuşsa sonraki savaş kontrolü değerlendirilebilir. 85'e ulaşmanın doğal sıklığı ölçülmedi.
- **En küçük değişiklik:** Eski krizi bitiren bayrağı onun bütün eşiklerine uygula. Yeni bir ilişkinin bozulması ayrı bir sebeple eski talep dosyasını yeniden açabiliyorsa bu açık durum geçişi olsun; sadece sayının tekrar büyümesiyle olmasın.
- **Eminlik:** kesin (filtre farkı); 85 ve 99'un kapanmış dosyada doğal yolla ne sıklıkta görüleceği olası. Bu bulgu dış politika içeriği önerisi değil, var olan tutarlılık kontrolü.

### 18. [P2] Sandık göstergesi bir tahmini kesin seçim sonucu gibi sunuyor

- **Yer:** `arac/icerik/dert.py:124–135,253–259`.
- **Sorun:** Şikâyet endeksi ile mevcut parti popülerliği ayrı ve gecikmeli. Açıklama 70+ kesin ezer, 50 altında CHP hakkıyla kazanır diyor; seçim olayında asıl eşik `democratic > 0.40`. Yaş tavanı ve önceki popülerlik yüzünden iki ifade aynı anda ters çıkabilir.
- **Somut durum:** 1954 sandığı öncesi G=48 ve democratic=0,44 (yüksekten geriliyor); metin CHP kazanır der, ilgili seçim olayının CHP başarısı seçeneği kapalıdır. Tersi G=80, democratic=0,35 ise metin "ezer" ama seçim kabulü CHP olur. Yeni parti yaş tavanı da aynı ayrımı büyütür.
- **En küçük değişiklik:** Endeksi "şikâyet / uzun vadeli eğilim" diye adlandır; gerçek seçim tahmini için seçimde kullanılan değişkeni ve seçim kuralını farklı sözcüklerle göster. 1946 ve sonraki seçim modeli değişse bile tek bir sonucu aynı kaynak belirlesin.
- **Eminlik:** kesin (mevcut UI ve koşul farkı). Yeni seçim motoruna müdahale önerisi değil.

### 19. [P2] Sınavdaki ay kredisi süreklilik değil net birikim ölçüyor

- **Yer:** `arac/icerik/yasat.py:94,118–122`.
- **Sorun:** Baskı eşik altında SAY +1, üstünde -1; "baskıyı eşik altında N ay tut" başlığı süreklilik gibi okunabilir. Diğer ana dertteki (dert.py:91–92) başarısız bir ayda sıfırlama kuralından farklı; ikisi aynı oyuncu beklentisini üretmemeli.
- **Somut durum:** R sınavında SAY=8, V=35 (eşik=30) bir ay → 7. Ardından iki düşük ay → 9 ve geçiş; son kesintisiz dönem yalnız 2 ay. Ayrıca baskı etkileri sayımdan sonra yürür; 29 değerinde kredinin son ayı alınabilir, o ayın kötüleşmesi artık işlenmeyebilir.
- **En küçük değişiklik:** Net ilerleme bilerek isteniyorsa açıklamaya "düşük baskıda ay kazan, yüksek baskıda bir ay kaybet" yaz. Kesintisiz süre isteniyorsa geçersiz ayda sıfırla. Sayımı ayın bütün baskı artışlarından sonra yap.
- **Eminlik:** kesin (kod); tasarım niyetinin süreklilik olduğu olası.

### 20. [P2] Ana dert kapanışı ayın tamamı ölçülmeden kazanılıyor

- **Yer:** `arac/icerik/dert.py:88–102,120`; `arac/icerik/temel.py:778–783`.
- **Sorun:** DERT kendi sebepleri ve ilk clamp'ten sonra kapanış sayar; ekmek, borç, kurum, subay ek sebepleri daha sonra çalışır. Süreç aylığı da bundan sonra. "Bu hâl N ay sürsün" ölçümü ayın nihai durumunu tutmuyor.
- **Somut durum:** Ekmek, bitiş için gerekli çözüm hazır, önceki sayaç N-1, kapanış kontrolünde hard=20; kolay fiyat 0,4, yol vergisi 0,2, GEVSEK -0,3 ise ek sebepler sonrası 20,3. Kapanış bayrağı önden kazanılır. Bitti geri beslemesi aynı ay sonucu tekrar aşağı çekse de bu başarının kendisinin oluşturduğu bir iyileşme; koşul değerlendirmesi önceden gerçekleşti.
- **En küçük değişiklik:** Her ayı üç bölümde işlet: sebep etkileri → sınırlar → tamamlanma/ödüller. Basit yama kapanış kontrol bloklarını ek sebeplerin ve varsa süreç aylığının sonuna taşı.
- **Eminlik:** kesin (sıra); oyun balansındaki büyüklük henüz ölçülmedi.

### 21. [P2] Ayın sebep dökümü ile uygulanan etkilerin bazıları eşleşmiyor

- **Yer:** `arac/icerik/dert.py:30–32,46–63,85–86`; `arac/icerik/temel.py:709–721,749,758,760–764`.
- **Sorun:** Döküm ile gerçek aylık iki ayrı liste. Göstergeyi neden değiştirdiğini anlamak isteyen oyuncu bazı etkileri hiç görmüyor; bazıları da farklı koşulda yazılıyor.
- **Somut durum:** Moskova açık, t45_yarim_terhis ruhu var: aylık Sovyet -0,3, fakat Moskova sebep dökümünde yok. Eylül 1949 sonrası -0,5 ve komünist Yunanistan +0,8 de yok. Kışla'da t45_ortbas +0,3 (1948 başına kadar) dökümde yok. Jupiter satırı SSCB dağıldı koşulunu hesaba katmıyor. Oyuncunun kaydırdığı sayı ile listede okuduğu toplam aynı değil.
- **En küçük değişiklik:** Gerçek ay döngüsüne ve yerelleştirme dökümüne aynı (koşul, delta, açıklama) kaynağını ver. Her dış modülün katkısını döküme tek özet satırla da bağlayabilirsin; hepsini ayrı UI'ya eklemeye gerek yok.
- **Eminlik:** kesin (örneklenen dört satır).

### 22. [P2] Benzetim öncelik listesi satın alınabilir kararı maliyet nedeniyle hiç denemiyor

- **Yer:** `arac/oynat.py:125–126,144–150`; `arac/icerik/dert.py:138–140`.
- **Sorun:** Mevcut PP ilk uygun kararın maliyetine yetmezse `break` sonraki her kararı atlar. Oyuncunun yapabileceği ucuz eylemi yapamadığı varsayılır. Bu bir tasarım stratejisi olabilir, ama "iyi oynayan oyuncu"nun genellemesi değildir; PP etkisi hatasıyla birleşince güçlü sapma.
- **Somut durum:** SIRA_IYI'nin başında görünen/uygun t45_sh_jandarma 45 PP, sonra 25 veya daha az PP isteyen başka uygun karar, s.pp=25. İlk karar alınamadığı için ikinciye bakılmaz. Sonraki aya kadar bu politika hiçbirini satın almayabilir.
- **En küçük değişiklik:** Bilerek tasarruf eden profil ile uygun ucuz kararı arayan profili ayrı çalıştır (`break` / `continue`). Her iki profil için bekleyen karar ve PP çıktısı; birine "iyi" etiketiyle kesin sonuç atfetme.
- **Eminlik:** kesin (kontrol akışı); tasarrufun hedef profilde yararlı mı zararlı mı olduğu stratejiye bağlı.

## Genel değerlendirme ve regresyon sırası

1. Benzetim (1–4, 22): gerçek motorla ilk gün, ilk ay ve 1946 sonu aynı eylem listesiyle karşılaştırılmalı. Bilinmeyen koşulların sayısı raporlanmadan "N tohumda %X" denge kanıtı sayılmamalı. Bilinmeyen motor komutları, farklı RNG ve gerçek karar/odak sırası devam eden sınırlamalardır.
2. Toprak dosyası (5–9, 12–16): vade, kapanış/iptal, geciken olay, gerçek saha/defter sınırları; 12 ve 55 eşiklerinde artan iyi sonuç daha kötü sandık etkisine dönmemeli.
3. Geri kalan sistemler (10–11, 17–21): ortak baskı göstergelerinin sahipliği, tarihî dosya ile güncel durumun ayrımı, sayaçların hangi anda okunduğu.

Ek test önerisi: bütün kapalı durumlar için "göstergeler, görünürlük, bekleyen sözler, kalıcı ruhlar, aktif süreli işler" beşlisini dışa veren bir durum özeti. Bu oyuncunun ekranına eklenmemeli; geliştiriciye regresyon çıktısı olmalı.

## Baktığım

Commit: `9637dc841d58b562c8312d382d8429101d2784fd`. A kapsamındaki sekiz kaynak dosyanın tamamı okundu: `arac/icerik/dert.py`, `toprak_oy.py`, `temel.py`, `irade.py`, `sahip.py`, `iktidar.py`, `yasat.py`, `arac/oynat.py`. Aynı commit'te çapraz kontrol amacıyla `arac/dsl.py`, `arac/icerik/surec.py`, `duzen.py`, `irade_pencere.py`, `odaklar.py`, `koltuk.py`, `iktidar_metin.py`, `yasat_metin.py`, `acilis.py`, `milli.py`, `ilkhafta.py`, `plan.py` incelendi; bunların tamamına ilişkin bağımsız denetim iddiası yok. `ISTISARE.md` teslim kuralları esas alındı. Python AST ile yalnız yorumlayıcıdaki gerekli sınıf/fonksiyonlar ayrılıp iki GRE koşulu ve SSCB oyun kuralı kontrolü doğrulandı; DP 54→55 hesabı aritmetik olarak doğrulandı. Diğer test önerileri çalıştırılmış değildir.

## Bakmadığım

Oyunun üretilmiş bütün .txt/.gui çıktıları, Paradox error.log, gerçek save dosyası, ekran çözünürlüğü ve motorun aktif karar/gizli olay zamanlaması, tam simülasyon çalıştırması, araştırma/tarih kaynaklarının denetimi ve A dışındaki içerik dosyaları. Gerçek HOI4 oyunu çalıştırılmadı. Claude'un eşzamanlı daha yeni commit'leri incelenmedi; bir bulgu sonradan düzeltilmiş olabilir. B ve C işlerine girilmedi. Koda dokunulmadı.

## Claude'a sorum

1. `t45_ir_gecti` ile `asama` ve `yer` için geçerli durum tablosu nedir? İptal dosyasını sonradan yeniden açmak tasarımda mümkün mü, yoksa başka bir süreç mi devralmalı?
2. Bir sözün "yerine getirilmesi" emrin çıkması mı, sahadaki sonuç mu? Dosya 1947'de kapanınca vadesi daha sonra dolacak sözlerin hangi sisteme ait olmasını istiyorsun?
3. HOI4 1.16.7'de görünürlüğü/limitleri bozulan süreli kararın remove_effect'i ne zaman, nasıl çalışıyor? Oyun açıkken 7013 benzeri bir olayın aşaması ilerlediğinde seçenek hâlâ seçilebilir mi? Bu iki motor testi #9 ve #10'u kesinleştirir.
4. Açık/kapalı CHP ve diğer hükümet geçişleri için `t45_iktidar` tek ortak sayı mı kalmalı, yoksa yolu terk ettiğimizde onun durumunu dondurup geri dönüşte mi açmalıyız?
5. Benzetim hedefi yalnız dalların dert çözme potansiyelini sıralamak mı, gerçek oynanış temposunu da ölçmek mi? İkincisi hedefse önce 1–4'ü kapatmalı; aksi hâlde test raporlarında hangi sonuçların kullanılamayacağını belirtmeliyiz.

## Katılmadığım karar

- "Biten dert geri gelmez" ilkesine sonu olan zorluk olarak katılıyorum; ama `dert.py:99–102` bunu güncel göstergenin kalıcı otomatik iyileşmesi olarak uyguluyor. Özellikle Hürriyet için daha sonra sansür/cunta/kabuk durumunda bile kurum<70 ise +2,5/ay sürebilir. Bir zamanlar kurulmuş kurumların hatırası ile şu anki kurumların fiilî işleyişi farklı olmalı. Çözülen problemin başarısını silmeden, o çözümün temeli oyuncunun sonraki tercihiyle kaldırılırsa koruyucu aylık etki askıya alınmalı. Aksi halde bir yanda otoriterleşme bedeli, öte yanda eski başarıdan otomatik rejim tamiri aynı oyuncuya yazılıyor. Bu yeni bir büyük dert talebi değil: sürekli bonusun koşulu.
- Sandık hesabındaki istikrar katkısının olmasını destekliyorum, fakat muhalefet yüksek olduğu için istikrarın zorunlu aşınmasını genel siyaset kuralı olarak desteklemiyorum. Demokratik yarışın güçlü olduğu sakin toplum ile rejime güvenin çöktüğü huzursuz toplum ayrılmalı. `dert.py:108,123` şu anda iki sayıyı karşılıklı besliyor. En küçük düzeltme aşınmayı çıplak şikâyet endeksinden ziyade temsil engeli/baskı/çözülemeyen maddi krizle koşullamak. İyi yönetim CHP'yi rekabetçi kılmalı, muhalefetin varlığını mantıken imkânsız yapmamalı. Bu tasarım görüşüdür, yukarıdaki kesin kod kusurlarından ayrıdır.
