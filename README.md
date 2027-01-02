# Türkiye 1945

Hearts of Iron IV için ayrı bir mod. 7 Haziran 1945'te, Molotov'un talepleri ile Dörtlü Takrir'in aynı güne düştüğü hafta başlar. Merkezde Türkiye var.

**Durum: 0.2 geliştiriliyor.** İlk sürüm oyunda açıldı ama 1945 kurulumu çalışmadı (betik etkisi ülke kapsamı dışında çağrılmıştı). 0.2 bunu düzeltir, kendisi oyunda henüz denenmedi. Hedef sürüm 1.16.7; yazım denetimi bu sürümün dosyalarına göre yapıldı. Daha yeni sürümlerde harita ve bazı etkiler farklı olduğundan uyarlama gerekir (`arac/surum.json`).

## Kurulum

`map/buildings.txt` oyunun kendi dosyasından üretildiği için depoda yok. Zip paketinde bulunur ya da `arac/yap.py` ile üretilir; onsuz kurma.

1. `mod` klasörünün içindekileri (`turkiye1945` klasörü ve `turkiye1945.mod`) `Belgeler\Paradox Interactive\Hearts of Iron IV\mod\` içine kopyala.
2. Oyunun başlatıcısında Tüm Modlar bölümünden "Türkiye 1945"i oynatma listesine ekle.
   Başlatıcı açılmıyor ve oyun doğrudan başlıyorsa `Hearts of Iron IV\dlc_load.json` dosyasına `{"enabled_mods":["mod/turkiye1945.mod"],"disabled_dlcs":[]}` yaz.
3. Oyunu aç, Tek Oyunculu, "Türkiye 1945" senaryosu, Türkiye.

Hata olursa `Belgeler\Paradox Interactive\Hearts of Iron IV\logs\error.log` dosyası sebebi gösterir.

Mod açıkken ana oyunun 1936-45 olayları ve eski Türkiye kararları kapalıdır (`arac/ana_olaylar.py`). `arac/kapsam.py` her etkinin doğru kapsamda çağrıldığını denetler.

## Ne var

- Küçük süreçler, dokuz millî kurum, altı kilit koltuk ve 29 aday; hepsinin artısı ve bedeli var.
- Bakanlar Kurulu penceresi: ana çubukta komuta gücünün sağındaki düğmeyle açılır, altı koltuğa ilk günden atama yapılır. Her bakanın bir önceliği ve masasına düşen süreli dosyaları vardır; dosyanın nasıl biteceğini koltukta kimin oturduğu belirler (`arac/icerik/bakanlar.py`, dosyalar `bakan_dosya.py`). İlk ayların işleri karar ekranında ayrı bir başlıktadır.
- On bir görüşün (Envercilik, Osmanlıcılık, Karabekir ve Millet Partisi dahil) kendi ülküsüne giden yolu. Her yolun iki engeli, bazılarının iki ayrı sonu, her sonun da bir bedeli var.
- Üç gösterge: Sovyet Baskısı, Batı'nın Güveni, Geçim Sıkıntısı. Komşular her ay bunları iter.
- Sayısı gösterilmeyen dördüncü bir gösterge: kışladaki huzursuzluk. Hileli seçim, yoksulluk ve kapanan rejim büyütür; büyürse subaylar kendi yoluna gider.
- Beşinci gösterge Sovyet Çatlağı: Moskova'nın kendi krizinde birlik dağılabilir, her yol buna ayrı cevap verir, gizli bir Kafkasya Konfederasyonu sonu vardır. Dağılma kurgudur; 1945-53'te sınırdaki cumhuriyetler ayrılmaya yaklaşmadı.
- Ters yön de açık: Moskova'nın yörüngesine yedi basamakla giriliyor, üçüncüye kadar geri dönülebiliyor. Dört son var: Dost Komşu, Halk Cumhuriyeti, Ankara'nın Tito'su ve nadiren on yedinci cumhuriyet. İç savaş, Kars'ın kaybı, kolhoz, tasfiye ve Stalin'den sonra iki son. Kurgudur, yöntemleri 1940-53 örneklerinden alınmıştır.
- Komşular ve dünya: Batı Trakya, Bulgaristan, Suriye'nin üç darbesi, Musaddık, Filistin, Kıbrıs, Doğu Türkistan göçü. Bazı zincirlerde tarih değiştirilebilir.
- Şal kararı, ertelenen seçim, 1950 öncesi sandık sistemi seçimi, seçim gecesi, tasfiyelerin içeride bıraktığı yara.
- Ortak iskelet: Kurumlar, Dış Borç, Kültürel Ağırlık. Türkiye'nin dünyadaki yerini en zayıf ayak belirler. Seçim kurumlardan hızlı açılırsa Kabuk Demokrasi doğar.
- Ülküye varmak oyunu bitirmez: her ülkünün kendi ertesi sabahı ve dönüp duran ortak sınavlar var.
- Dönemin yaklaşık 300 gerçek kişisi danışman, komutan ya da olaylarda. Seçimlerin sonuçları kurgudur.
- Haziran 1945'ten 1962'ye tarihli olaylar. 27 Mayıs son ayda değil, 1955-58'de verilen kararlarla önlenebilir; olursa komitenin içinde dört ayrı son var. Önemli olaylarda dört anlatı (Atatürkçü, muhafazakâr, Türkçü, sol) ve varsayılan olarak tarihçinin notu. Olgular hepsinde aynıdır, yorum değişir.
- Kendi yükleme ekranları ve ana menü fonu (1935 Ankara, Kayseri, Adana fotoğrafları; `arac/gorsel/yukleme_ciz.py`). Oyunun `load_8` ve sonraki ekranları yerinde durur. Pencereler aynı renklerde: sıcak siyah, krem, kızıl.
- Oyun kuralları: Stalin'in sabrı (zorluk), 1948 ABD seçimi, Yunan ve Çin iç savaşlarının sonucu.

## Bilinen eksikler

- Çoğu ek kişi geçici, genel portre kullanıyor. Olayların ve odakların bir bölümünde dönem fotoğrafı var, kalanı oyunun kendi resimlerini kullanıyor. Kaynak ve lisanslar: `arac/gorsel/kaynaklar.json`.
- Türkiye dışındaki ülkelerin içeriği çok sade.

## Geliştirme

Mod dosyaları elle değil `arac/icerik/` altındaki metinlerden üretilir:

```
HOI4_KAYNAK="<oyun klasörü>" python3 arac/yap.py   # mod/ klasörünü üretir
HOI4_KAYNAK="<oyun klasörü>" python3 arac/denetle.py   # hataları arar
python3 arac/benzetim.py   # göstergelerin dengesini kabaca sınar
HOI4_KAYNAK="<oyun klasörü>" python3 arac/sozdizim.py   # bilinmeyen etki ve tetikleyicileri bulur
```
