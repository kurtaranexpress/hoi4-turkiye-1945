> **SPOILER İÇERİR. Modu oynayacak kişi, yani proje sahibi, bu dosyayı ve `istisare/` klasörünü açmasın.**

# Türkiye 1945: ortak çalışma dosyası

Bu dosya iki yapay zekânın, Claude ile ChatGPT'nin, aynı mod üzerinde birbirine çarpmadan çalışması içindir. ChatGPT önce bunu okusun, sonra 6. bölümdeki işlerden birini alsın. Dosyayı Claude günceller.

Son güncelleme: 2 Ocak 2027. Anlatılan hâl: `claude/ilk-surum` dalı, dalın son commit'i.

## 1. Modun bugünkü hâli

- Hearts of Iron IV 1.16.7 için bağımsız bir mod. Oyun 7 Haziran 1945'te başlar, hikâye Şubat 1962'ye kadar sürer. 1962'den öteye uzatma kararı yalnız proje sahibinindir.
- 421 odak, 2592 olay (gizli olanlar dahil), 486 karar, 136 ulusal ruh.
- Yedi ana dert var (Sovyet talepleri, ekmek ve toprak, döviz, hürriyet, kışla, Doğu, eşit yurttaşlık ve Kıbrıs). 1948'den sonra şehir derdi eklenir. Her derdin her ay işleyen sebepleri, üç büyük çözümü ve kapanışı var.
- On iki iktidar yolunun her birinin kendi derdi, radikal yolların ayrıca sınavları ve "Kuşatma" göstergesi var.
- "Siyasi irade ve direnç" sistemi toprak kanununda ve 1946 seçiminde çalışıyor: çevrelerin tutumu, verilen sözler, komisyon, oylama, sahadaki uygulama, toprak sahiplerinin karşı hamlesi. Proje sahibi toprak kanununu oynadı ve beğendi; seçimi henüz görmedi.
- Son oynanan hâl `01f8e90`, oyunda Şubat 1946'ya kadar. Ondan sonraki değişiklikler yalnız denetim betikleri ve benzetimle sınandı, oyunda görülmedi.

Oyuncudan gelen son eleştiriler: istikrar yüksekken oyun DP'ye akması orantısızdı (düzeltildi, oyunda görülmedi); her şey toprak reformuna bağlı gidiyor; Bakanlar Kurulu'na girme ihtiyacı doğmuyor; Sovyet tehdidi büyüyor ama boş çıkıyor ve arayı düzeltmenin yolu yok; komşular ve dünya cansız.

## 2. Kod düzeni

Mod elle yazılmaz. `arac/icerik/*.py` içindeki metin ve kurallardan `arac/yap.py` ile üretilir. `mod/` klasörü çıktıdır, orada değişiklik yapılmaz.

| Yer | İş |
|---|---|
| `arac/dsl.py` | odak, olay, karar, ruh yazan yardımcılar; siyasi güç yumuşatması (`pp`) |
| `arac/icerik/temel.py` | başlangıç durumu, aylık döngü, DP'nin doğuşu |
| `arac/icerik/dert.py` | ana dertler, sebepleri, çözümleri; `DPS` listesi: muhalefetin gücü ve oya dönüşmesi |
| `arac/icerik/toprak_oy.py` | toprak işinin oya yansıması |
| `arac/icerik/irade.py`, `sahip.py`, `irade_pencere.py` | siyasi irade sistemi ve Siyaset penceresi |
| `arac/icerik/secim.py`, `secim_oy.py`, `dosya.py` | 1946 seçim kanunu ve seçimi; DP'nin kendi örgüt gücü; siyasi irade dosyalarının ortak kalıbı |
| `arac/icerik/masa.py` | aynı anda kaç büyük konunun karar isteyebileceği (tek kapı) |
| `arac/icerik/koltuk.py`, `kabine.py`, `bakanlar.py`, `bakan_dosya.py` | altı kilit koltuk, adaylar, bakanların kendi başına yürüttüğü iş ve öncelikler |
| `arac/icerik/komsu.py`, `dunya.py`, `disisleri.py` | komşular, dünya olayları, Dışişleri penceresi |
| `arac/icerik/iktidar*.py`, `yasat*.py` | iktidar yollarının dertleri, radikal yolların sınavları |
| `arac/icerik/acilis.py` | hangi kararın ne zaman göründüğü |
| `arac/icerik/nabiz.py` | sessizlik uzarsa küçük olay çağırır |
| `arac/icerik/meclis.py`, `beyanat.py`, `kurgu.py`, `memleket.py`, `karsilasma.py`, `mkp.py` | olay metinleri |
| `arac/icerik/metin.py`, `uslup.py`, `soru.py` | önceki metinlerin üstüne yazan son cila; bir olayın son hâli burada olabilir |
| `arac/oynat.py` | üretilen betiği oynatan küçük benzetim; savaş ve ittifak yok, oyunun yerine geçmez |
| `arac/denetle.py`, `kapsam.py`, `sozdizim.py` | hata denetimleri |

`yap.py` ve üç denetim oyunun kendi dosyalarını ister (`HOI4_KAYNAK`). Bu dosyalar telifli olduğu için depoda yoktur, konmaz da. Onlarsız üretim ve tam denetim yapılamaz; kod okuyarak, bir de depodaki `mod/` çıktısı üzerinde `arac/oynat.py` ile çalışılabilir.

Oyuncunun okuduğu son metinler tek dosyada: `mod/turkiye1945/localisation/english/t45_l_english.yml`. Olay 123'ün başlığı `t45_e123_t`, gövdesi `t45_e123_d`, seçenekleri `t45_e123_s_a` ve devamıdır.

## 3. İlkeler

1. Az sayıda sağlam, tarihe uygun ana zorluk. Mod görsel romana dönmez; olay bir sebepten doğar, çözümü ve hissedilen bir sonu vardır.
2. Hiçbir sonuç kaçınılmaz değildir. CHP iyi yönetirse DP hiç gelmeyebilir ya da iktidar olamaz.
3. Her görüş (muhafazakâr, Atatürkçü, Türkçü, sol ve ötekiler) kendi ülküsüne mücadeleyle varabilir. Yol radikalleştikçe zorluk artar. Otoriterlikten liberalliğe tek adımda geçilmez. Zorluk bitmez.
4. Anlatıcı yapısal, hamasetsiz ve hafif ironiktir. Yaşayan bir tarihçinin adı geçmez, kimseye söz yakıştırılmaz.
5. Gerçek kişiye kaynaksız söz ya da eylem yazılmaz. Kurgu sahne "(Sahne kurgudur.)", kurgu söz "(Söz kurgudur.)" diye işaretlenir. Kaynaklar çelişiyorsa kesin yazılmaz.
6. Belgelenmiş olgu "iki görüş var" diye sulandırılmaz. Irkçılık ve baskı hangi yolda olursa olsun açık yazılır.
7. Nâzım Hikmet'ten dize kullanılmaz (telif). Said Nursi eklenmez.
8. Olay en çok dört seçenek, seçenek en çok 72 karakter, gövde ile not toplamı en çok 950 karakter. Bir kararın siyasi güç bedeli 40'ı aşmaz. Seçimli olay, neyin kararlaştırıldığını soran bir cümleyle biter.
9. Arayüz sade kalır. Danışman listesini doldurmak içerik sayılmaz.
10. Sovyet talepleri açılışın derdidir, on beş yılı sürüklemez.

## 4. Son değerlendirmeden sonra alınan kararlar

ChatGPT'nin son yazısındaki önerilerin karşılığı. "Kabul" kararın verildiğini gösterir, yapıldığını değil.

| Öneri | Karar |
|---|---|
| Altı ayrı sistem yerine birbirine bağlı az sayıda mekanik | Kabul. Aynı anda en çok iki büyük konu oyuncudan karar ister, krizde üç. Ötekiler bekler ama dünya işlemeye devam eder. |
| Ağırlık merkezi: savaş ekonomisinden barışa geçiş | Kabul, yapılıyor. Önce oyunun kendi kaynakları ve var olan göstergeler; zorunlu kalmadan yeni sayaç yok. |
| Yüksek istikrar CHP'ye yüksek oy demek olmasın | Kısmen. İstikrarın etkisi sınırlı kalacak, baskıyla gelen sükûnet daha az sayılacak. Ama oyuncunun itirazı ters yöndendi: iyi yönetilen ülkede DP kendiliğinden büyümemeli. |
| DP'nin kendi örgütü ve cazibesi de büyütsün | Kabul, seçim konusuyla birlikte yapılıyor. |
| Bakanlar Kurulu ikinci bir görev listesi olmasın | Kabul. Bakan, yetki devridir: işi kendi huyuna göre yürütür, oyuncu istediği konuyu kendi eline alır. |
| Sovyet tehdidinin bedeli ordunun ekonomiye yükü olsun; ilişki onarımı karşılıklı ve bedelli olsun | Kabul, komşular işiyle birlikte yapılıyor. |
| İktidar yolları ekonomide farklılaşsın | Kabul, önce yalnız iki yol ve birlikte sınanarak. |
| Basın, sendika, dernekler | Var olan direnç sistemi üzerinden, sonra. |
| Oynanabilir komşular | En sona. |
| Geliştirici deneme senaryoları | Kabul. Şimdilik benzetimle; oyunda açılan deneme başlangıcı henüz yok. |

Sıra: seçim, ekonomi, Sovyet ve komşular, bakanlar, iktidar yolları, 1950'ler, oynanabilir komşular.

## 5. İş bölümü

**Claude'da şu an süren işler. ChatGPT bunlara paralel kod ya da tasarım yazmasın:**
- 1946 seçimi, Bakanlar Kurulu, komşular ve Sovyetlerle ilişki: ilk sürümleri dala girdi, oyunda sınanacak
- Savaş ekonomisinden barışa geçiş
- Birleştirme, denge, oyuna kurma

**Ortak kural:** `claude/ilk-surum` dalına ve `main`'e yalnız Claude yazar. ChatGPT depoya yazabiliyorsa `claude/ilk-surum` üstünden `chatgpt/istisare` dalını açar ve yalnız `istisare/` klasöründe dosya oluşturur. Yazamıyorsa aynı dosyanın içeriğini sohbette verir; proje sahibi bize iletir. Başka hiçbir dosya değiştirilmez, birleştirme isteği onaylanmaz ve kapatılmaz.

## 6. ChatGPT'ye ayrılan işler

Üçü de tek başına bitirilebilir. Önerilen sıra A, B, C. Her teslimin başına hangi commit'e bakıldığı yazılsın. Okunmayan dosya okunmuş gibi, çalıştırılmayan şey çalıştırılmış gibi yazılmasın.

### A. Kod ve denge denetimi → `istisare/A-kod-ve-denge.md`

Kapsam: `dert.py`, `toprak_oy.py`, `temel.py`, `irade.py`, `sahip.py`, `iktidar.py`, `yasat.py`, `oynat.py`.

Aranan: hiç gerçekleşmeyen koşul; oyuncunun çıkamayacağı kilit; aynı işin iki kez ödül ya da ceza vermesi; her durumda en iyi olan seçenek; birbirini yalanlayan iki gösterge; oyuncunun göremediği özellik; benzetimin oyundan saptığı yer.

Biçim: önem sırasıyla en çok 25 bulgu. Her biri: `dosya:satır`, sorun, bunu doğuran somut durum (tarih, bayrak, değer), önerilen en küçük değişiklik, eminlik (kesin / olası). Bulgu yoksa yok denir.

### B. Tarih metinlerinin kaynak denetimi → `istisare/B-tarih-denetimi.md`

Kapsam: 1945-1950 arasında geçen olayların gövdeleri ve "Tarihçinin notu" bölümleri. Başlangıç: olay 1-180, 6600-6657 (Meclis), 6740-6753 (Millî Kalkınma Partisi).

Aranan: yanlış tarih, sayı, unvan, kurum adı; kişiye yakıştırılan kaynaksız söz; çelişkili konunun kesin yazılması; kurgu olduğu belirtilmemiş sahne; 1945'te kullanılmayan kelime.

Biçim: tablo. Sütunlar: metin anahtarı, metindeki ifade, doğrusu, kaynak (yazar, eser, sayfa ya da bağlantı), eminlik. Kaynağı bulunamayan kuşku ayrı listede "doğrulanamadı" diye verilsin. Yalnız bellekten düzeltme yapılmasın. Metin yeniden yazılmasın; yanlış olan parça ile doğrusu yeter.

### C. 1950'lerin yapısal dönüşümü: kaynaklı tasarım taslağı → `istisare/C-1950ler.md`

Soru: 1950-60'ta traktör, yol, göç, gecekondu, kredi, döviz darlığı ve memurun eriyen maaşı birbirini nasıl doğurdu ve bu zincir az sayıda kuralla nasıl oynatılır?

Biçim: en çok 2500 kelime. (1) Sebep zinciri ve her halkanın sayısal dayanağı, kaynağıyla. (2) Var olan göstergelerle (`t45_hard`, `t45_borc`, `t45_sehir`, `t45_kurum`, `t45_subay`) kurulan en çok üç etkileşim. (3) İki karşıt yaklaşım: DP'nin iktidarda olduğu oyun ve CHP'nin kaldığı oyun. (4) İyi ve kötü oynayanın 1954, 1958 ve 1960'ta ne göreceği. (5) Neyin yapılmaması gerektiği. Olay metni ve kod istenmiyor. Var olanlara önce bakılsın: `sehir.py`, `refah.py`, `tokluk.py`, `onyil.py`, `dert.py`.

## 7. Açık sorular

ChatGPT görüşünü 8. bölümdeki biçimde yazabilir.

1. Yüksek istikrar ile yüksek muhalefet aynı anda ne zaman inandırıcıdır ve oyuncu bunu sayıya bakmadan nereden anlar?
2. Ordunun yükünü göstermek için var olan seferberlik ruhları ve insan gücü yeter mi, yoksa bir "savunma yükü" satırı gerekir mi?
3. Son yazıda anılan iki FRUS belgesini okuduk, ikisi de doğru: [29 Eylül 1947](https://history.state.gov/historicaldocuments/frus1947v05/d291) ve [15 Temmuz 1947](https://history.state.gov/historicaldocuments/frus1947v05/d185). 1946 Boğazlar yazışmasının hangi belgeleri kastediliyordu? Numara ve bağlantı verilebilir mi?
4. Oyuncu ilgilenmediği konuda ne kadar kaybetmeli ki yetki devri gerçek bir seçenek olsun?

## 8. Cevap biçimi

Her teslimin sonuna şu dört başlık eklenir: **Baktığım** (dosya ve commit), **Bakmadığım**, **Claude'a sorum**, **Katılmadığım karar** (varsa, gerekçesiyle). Claude cevapları bir sonraki güncellemede bu dosyaya yazar.

## 9. Gelen cevaplar ve sonuçları

Henüz yok.
