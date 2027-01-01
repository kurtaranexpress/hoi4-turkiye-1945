# Türkiye 1945

Hearts of Iron IV için ayrı bir mod. 7 Haziran 1945'te, Molotov'un talepleri ile Dörtlü Takrir'in aynı güne düştüğü hafta başlar. Merkezde Türkiye var.

**Durum: 0.1, oyunda henüz açılıp denenmedi.** Hedef sürüm 1.16.7; yazım denetimi bu sürümün dosyalarına göre yapıldı. Daha yeni sürümlerde harita ve bazı etkiler farklı olduğundan uyarlama gerekir (`arac/surum.json`).

## Kurulum

`map/buildings.txt` oyunun kendi dosyasından üretildiği için depoda yok. Zip paketinde bulunur ya da `arac/yap.py` ile üretilir; onsuz kurma.

1. `mod` klasörünün içindekileri (`turkiye1945` klasörü ve `turkiye1945.mod`) `Belgeler\Paradox Interactive\Hearts of Iron IV\mod\` içine kopyala.
2. Oyunun başlatıcısında Tüm Modlar bölümünden "Türkiye 1945"i oynatma listesine ekle.
3. Oyunu aç, Tek Oyunculu, "Türkiye 1945" senaryosu, Türkiye.

Hata olursa `Belgeler\Paradox Interactive\Hearts of Iron IV\logs\error.log` dosyası sebebi gösterir.

## Ne var

- Yedi görüşün kendi ülküsüne giden yolu. Her yolun iki engeli, bazılarının iki ayrı sonu, her sonun da bir bedeli var.
- Üç gösterge: Sovyet Baskısı, Batı'nın Güveni, Geçim Sıkıntısı. Komşular her ay bunları iter.
- Sayısı gösterilmeyen dördüncü bir gösterge: kışladaki huzursuzluk. Hileli seçim, yoksulluk ve kapanan rejim büyütür; büyürse subaylar kendi yoluna gider.
- Şal kararı, ertelenen seçim, 1950 öncesi sandık sistemi seçimi, seçim gecesi, tasfiyelerin içeride bıraktığı yara.
- Haziran 1945'ten 1953'e tarihli olaylar. Önemli olaylarda dört anlatı (Atatürkçü, muhafazakâr, Türkçü, sol) ve varsayılan olarak tarihçinin notu. Olgular hepsinde aynıdır, yorum değişir.
- Oyun kuralları: Stalin'in sabrı (zorluk), 1948 ABD seçimi, Yunan ve Çin iç savaşlarının sonucu.

## Bilinen eksikler

- Çoğu ek kişi geçici, genel portre kullanıyor.
- Türkiye dışındaki ülkelerin içeriği çok sade.

## Geliştirme

Mod dosyaları elle değil `arac/icerik/` altındaki metinlerden üretilir:

```
HOI4_KAYNAK="<oyun klasörü>" python3 arac/yap.py   # mod/ klasörünü üretir
HOI4_KAYNAK="<oyun klasörü>" python3 arac/denetle.py   # hataları arar
python3 arac/benzetim.py   # göstergelerin dengesini kabaca sınar
```
