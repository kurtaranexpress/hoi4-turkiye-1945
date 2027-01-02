"""Yükleme ekranı sözleri ve açılış metinleri: oyunun İkinci Dünya Savaşı alıntıları yerine 1945-49'un kaynaklı sözleri.

Sözler arac/veri/sozler.json'dadır: araştırma derlemesinden (/mnt/project-files/arastirma/beyanat, yalnız kaynağında harfi harfine okunan [K] kayıtlar)
seçilmiş, kimliği ve kaynağı yanında. Dört tanesi şiir dizesidir. Söz uydurulmaz; yeni söz ancak kaynağıyla eklenir.
Oyunda LOADING_TIP_0..153 vardır; eski söz araya karışmasın diye hepsi doldurulur, bizim sözler sırayla döner.
Yükleme yazısının fontu (hoi_24header) Ğ taşımadığı için interface/load_screen_font.gfx aynı adla yeniden tanımlanır (hoi_20bs, Türkçe harfler tam).
Kapsam dışı bırakılan: 1950 sonrasının sözleri, oyunda başka türlü gidebilecek gelişmeleri peşinen söylerdi.
"""
import json
from pathlib import Path
from dsl import yaz

OYUN_SOZ = 154
S = json.loads((Path(__file__).resolve().parents[1] / "veri/sozler.json").read_text("utf-8"))
def satir(x): return x["soz"].replace("…", "...") + "\\n- " + x["kim"] + ", " + x["yil"] + (" (çeviri)" if x["ceviri"] else "")
# aynı söz art arda gelmesin diye her turda sıra kaydırılır
sira = [S[(i * 7 + (i // len(S)) * 3) % len(S)] for i in range(OYUN_SOZ)]
METIN = {
    "LOADING_GUI": "Masa hazırlanıyor", "LOADING_HISTORY": "Tarih açılıyor", "LOADING_SAVEGAME": "Kayıt açılıyor: $NAME$", "LOADING_SAVEGAME_NO_NAME": "Kayıt açılıyor",
    "LOADING_DATABASES": "Defterler açılıyor", "LOADING_MAP_SPRITES": "Harita işaretleri diziliyor", "LOADING_MAIN_MENU": "Ana sayfa açılıyor",
    "LOAD_GFX_PDXMAP_SHADERS": "Harita çiziliyor (ışık)...", "LOAD_GFX_PDXMAP_TERRAIN": "Harita çiziliyor (arazi)...", "LOAD_GFX_PDXMAP_BORDERS": "Harita çiziliyor (sınırlar)...",
    "LOAD_GFX_PDXMAP_TEXTURES": "Harita çiziliyor (toprak)...", "LOAD_GFX_PDXMAP_TREES": "Harita çiziliyor (ormanlar)...", "LOAD_GFX_PDXMAP_RIVERS": "Harita çiziliyor (ırmaklar)...",
    "LOAD_GFX_PDXMAP_STATIC_OBJECTS": "Harita çiziliyor (şehirler)...", "LOAD_INIT": "Haziran 1945 hazırlanıyor...", "LOAD_EVENTS": "Olaylar sıraya giriyor", "LOAD_GFX": "Resimler asılıyor", "LOAD_FLAGS": "Bayraklar çekiliyor",
    "FE_LOADING_HISTORY": "Tarih güncelleniyor...",
    "FE_SINGLE_PLAYER": "Tek Başına", "FE_MULTI_PLAYER": "Çok Oyunculu", "FE_TUTORIAL": "Alıştırma", "FE_CREDITS": "Emeği Geçenler", "FE_EXIT": "Çıkış", "FE_CONTINUE": "Kaldığın Yerden", "FE_NEW": "Yeni Oyun",
    "SM_OPTIONS": "Ayarlar", "FE_START": "BAŞLA", "FE_YES": "Evet", "FE_NO": "Hayır", "YES": "Evet", "NO": "Hayır",
    "FE_CHANGE_SCENARIO": "Senaryoyu Değiştir", "FE_INTERESTING_COUNTRIES": "Öne Çıkan Ülkeler", "FE_SELECT_COUNTRY": "Ülke Seç", "FE_NO_COUNTRY_SELECTED": "Ülke seçilmedi",
    "FE_SELECTED_NATION": "$NATION$ ile oyna", "FE_COUNTRY_INFO_TITLE": "Künye", "FE_COUNTRY_SPIRIT": "Millî Ruh", "FE_COUNTRY_HISTORY_TITLE": "Kısa Tarihçe", "FE_MISC_STATS": "Öteki Bilgiler",
    "INTERESTING_COUNTRIES_OTHER_COUNTRIES": "Öteki ülkeler", "GAMESETUP_SELECT_SCENARIO": "Bir senaryo seç ya da kayıtlı oyunu aç",
    "FE_DIFFICULTY": "Zorluk", "FE_DIFFICULTY_VERY_EASY": "Seyirci", "FE_DIFFICULTY_EASY": "Kâtip", "FE_DIFFICULTY_NORMAL": "Vekil", "FE_DIFFICULTY_HARD": "Başvekil", "FE_DIFFICULTY_VERY_HARD": "Millî Şef",
    "FE_DIFFICULTY_VERY_EASY_TOOLTIP": "§LHer şey yolunda gider, çoğu zaman.§!", "FE_DIFFICULTY_EASY_TOOLTIP": "§LDefter senin, hesap kolay.§!", "FE_DIFFICULTY_NORMAL_TOOLTIP": "§LMemleket nasılsa oyun da öyle.§!",
    "FE_DIFFICULTY_HARD_TOOLTIP": "§LKasa dar, komşu huysuz, Meclis sabırsız.§!", "FE_DIFFICULTY_VERY_HARD_TOOLTIP": "§LHer karar bir bedelle gelir, bedel de gecikmez.§!",
    "FE_DIFFICULTY_CUSTOM": "Oyun kurallarını kendin ayarla.", "FE_DIFFICULTY_CUSTOM_BTN": "Özel Kurallar", "FE_IRONMAN": "Geri dönüşsüz oyun", "FE_HISTORICAL": "Öteki ülkeler tarihteki yoldan gitsin",
}
yaz("localisation/english/replace/t45_soz_l_english.yml", "\ufeffl_english:\n" + "".join(f' LOADING_TIP_{i}: "{satir(x)}"\n' for i, x in enumerate(sira)) + "".join(f' {k}: "{v}"\n' for k, v in METIN.items()))
RENK = "color = 0xffffffff\ntextcolors = {\n\tG = { 86 172 91 }\n\tR = { 222 86 70 }\n\tY = { 238 201 35 }\n\tH = { 238 201 35 }\n\tT = { 255 255 255 }\n}"
def font(ad): return "bitmapfont = {\n\tname = \"" + ad + "\"\n\tfontfiles = { \"gfx/fonts/hoi_20bs\" \"gfx/fonts/hoi_20bs_cryllic\" }\n\t" + RENK.replace("\n", "\n\t") + "\n}\n"
yaz("interface/load_screen_font.gfx", "bitmapfonts = {\n" + "".join("\t" + l + "\n" for l in (font("loadscreen_header") + font("loadscreen_tip")).splitlines()) + "}\n")
