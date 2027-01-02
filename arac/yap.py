#!/usr/bin/env python3
"""python3 arac/yap.py : modu üretir. python3 arac/denetle.py : hataları arar."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dsl
import icerik.temel, icerik.kadro, icerik.odaklar, icerik.olaylar, icerik.ek, icerik.kirilma, icerik.imparatorluk, icerik.plan, icerik.sovyet, icerik.dunya, icerik.muhacir, icerik.sahneler, icerik.iki_pasa, icerik.birlik, icerik.hayat, icerik.duzen, icerik.defter, icerik.uydu, icerik.onyil, icerik.dert, icerik.surec, icerik.yasam, icerik.koltuk, icerik.omur, icerik.itiraz, icerik.yasam2, icerik.karsilasma, icerik.kurgu, icerik.beyanat, icerik.meclis, icerik.mkp, icerik.tanidik, icerik.sonuc, icerik.ilkhafta, icerik.refah, icerik.tokluk, icerik.sehir, icerik.memleket, icerik.iktidar, icerik.yasat, icerik.komsu, icerik.cevre, icerik.cevre2, icerik.ilim, icerik.bakanlar, icerik.baris, icerik.partiler, icerik.milli, icerik.kararlar, icerik.cubuk, icerik.arayuz, icerik.harita_renk, icerik.kabine, icerik.parti_pencere, icerik.disisleri, icerik.irade, icerik.sahip, icerik.irade_pencere, icerik.secim, icerik.secim_pencere, icerik.sozler, icerik.acilis, icerik.tema, icerik.yerler
import harita
harita.yaz()
import icerik.tanisma
import icerik.metin  # metin cilası: en son içe aktarılır, yalnız metni değiştirir
dsl.bitir()
