# Türkiye 1945

Hearts of Iron IV için ayrı bir mod. 7 Haziran 1945'te, Molotov'un talepleri ile Dörtlü Takrir'in aynı güne düştüğü hafta başlar. Merkezde Türkiye var.

**Durum: 0.1, oyunda henüz açılıp denenmedi.** Yazım denetimi oyunun 1.14 sürümünün dosyalarına göre yapıldı; hedef sürüm 1.20.

## Kurulum

1. `mod` klasörünün içindekileri (`turkiye1945` klasörü ve `turkiye1945.mod`) `Belgeler\Paradox Interactive\Hearts of Iron IV\mod\` içine kopyala.
2. Oyunun başlatıcısında Tüm Modlar bölümünden "Türkiye 1945"i oynatma listesine ekle.
3. Oyunu aç, Tek Oyunculu, "Türkiye 1945" senaryosu, Türkiye.

Hata olursa `Belgeler\Paradox Interactive\Hearts of Iron IV\logs\error.log` dosyası sebebi gösterir.

## Ne var

- Yedi görüşün kendi ülküsüne giden yolu. Her yolun iki engeli, bazılarının iki ayrı sonu, her sonun da bir bedeli var.
- Üç gösterge: Sovyet Baskısı, Batı'nın Güveni, Geçim Sıkıntısı. Komşular her ay bunları iter.
- Haziran 1945'ten 1953'e tarihli olaylar. Önemli olaylarda dört anlatı (Atatürkçü, muhafazakâr, Türkçü, sol) ve varsayılan olarak tarihçinin notu. Olgular hepsinde aynıdır, yorum değişir.
- Oyun kuralları: Stalin'in sabrı (zorluk), 1948 ABD seçimi, Yunan ve Çin iç savaşlarının sonucu.

## Bilinen eksikler

- Kars ayrı bir eyalet değil, oyundaki "Trabzon" eyaletinin içinde.
- Çoğu ek kişi geçici, genel portre kullanıyor.
- Türkiye dışındaki ülkelerin içeriği çok sade.

## Geliştirme

Mod dosyaları elle değil `arac/icerik/` altındaki metinlerden üretilir:

```
python3 arac/yap.py        # mod/ klasörünü üretir
HOI4_KAYNAK="<oyun klasörü>" python3 arac/denetle.py   # hataları arar
python3 arac/benzetim.py   # göstergelerin dengesini kabaca sınar
```
