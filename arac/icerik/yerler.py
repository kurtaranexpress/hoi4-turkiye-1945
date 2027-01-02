"""Haritadaki yer adları: Türkiye'nin bütün eyaletleri ve şehirleri 1945'te resmî yazışmada geçen adlarıyla.

Oyunun 1.16.7 metinleri Elâzığ, Siirt, Cizre, Erzincan ve Karaköse'yi Kürtçe adlarıyla yazıyor, İzmir ve İstanbul'u noktasız harfle.
Yalnız 1945'te Türkiye sınırı içinde kalan yerler değişir; sınırın ötesine dokunulmaz.
İki adın yeri de düzeltildi (harita konumundan ölçüldü): oyunun "Batman" dediği nokta Mardin'in üstüne düşüyor, Batman 1945'te daha İluh köyüdür;
oyunun iki Maraş'ından batıdaki Kozan'ın yerinde. "Kahraman" unvanı Maraş'a 1973'te verildi. Karaköse, Ağrı vilayetinin merkezidir.
"""
from dsl import yaz
SEHIR = {876: "Elâzığ", 10497: "Siirt", 7530: "Cizre", 9868: "Erzincan", 12376: "Karaköse", 6813: "Maraş", 886: "Kozan", 12387: "Mardin", 4112: "İzmir", 9833: "İstanbul",
         11811: "İzmit", 12476: "Hakkâri", 9823: "Urfa", 4512: "Diyarbakır", 9860: "Tunceli", 9893: "Gaziantep", 12029: "Antakya", 4583: "Iğdır"}
EYALET = {339: "İzmir", 797: "İstanbul", 347: "Kocaeli", 352: "Hakkâri"}
yaz("localisation/english/replace/t45_yer_l_english.yml", "\ufeffl_english:\n" + "".join(f' VICTORY_POINTS_{i}: "{a}"\n' for i, a in SEHIR.items()) + "".join(f' STATE_{i}: "{a}"\n' for i, a in EYALET.items()))
