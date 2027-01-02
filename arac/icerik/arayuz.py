"""Sade görünüm: üst çubuktaki yazılı sekmeler ve harp işlerinin kapağı.

Oyunun kendi düğmeleri yerinde durur (adları, kısayolları, açtıkları ekranlar aynı); yalnız resimleri ve yerleri değişir, bkz. gorsel/sekme.py.
Üretim, birlikler, ikmal ve subaylar şeridin sonunda soluk durur ve bir kapağın arkasındadır: "Harp İşleri"ne tıklanınca açılır.
Oyun kendi düğmesini gizletmediği için kapak, düğmelerin üstüne çizilen bir kâğıt parçasıdır. Kısayol tuşları kapak kapalıyken de çalışır.
Dokular: arac/gorsel/arayuz_ciz.py.
"""
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "gorsel"))
import sekme
from dsl import yaz, loc
from icerik.cubuk import blok, dugme, pencere, SEN

SEKME_YER = sekme.yerler()
X0 = 217  # oyunun country_menu_window kutusunun üst çubuktaki x'i; sekmelerin x'i buna göredir
KAPAK_X, KAPAK_EN = X0 + SEKME_YER["harp"] - 4, SEKME_YER["son"] - SEKME_YER["harp"] + 22

loc("t45_harp_kapak_ipucu", "§YHarp İşleri§!\\n\\nÜretim, birlikler, ikmal ve subaylar. Memleketin asıl işi başka yerde; lazım olunca buradan açılır.\\n\\n§gKısayol tuşları kapalıyken de çalışır.§!")
loc("t45_harp_kapat_ipucu", "Harp işlerini kapat")
yaz("common/scripted_guis/t45_arayuz.txt", blok("scripted_gui",
    blok("t45_harp_kapak_gui", 'context_type = player_context\nwindow_name = "t45_harp_kapak_pencere"\nparent_window_token = top_bar\n' + blok("visible", SEN + "NOT = { has_country_flag = t45_harp_acik }")
         + blok("effects", blok("t45_harp_kapak_click", "set_country_flag = t45_harp_acik")))
    + blok("t45_harp_kapat_gui", 'context_type = player_context\nwindow_name = "t45_harp_kapat_pencere"\nparent_window_token = top_bar\n' + blok("visible", SEN + "has_country_flag = t45_harp_acik")
           + blok("effects", blok("t45_harp_kapat_click", "clr_country_flag = t45_harp_acik")))))
yaz("interface/t45_arayuz.gui", blok("guiTypes",
    pencere("t45_harp_kapak_pencere", KAPAK_X, 36 + sekme.Y, KAPAK_EN, sekme.YUK, dugme("t45_harp_kapak", "GFX_t45_harp_kapak", 0, 0, "t45_harp_kapak_ipucu"))
    + pencere("t45_harp_kapat_pencere", X0 + SEKME_YER["son"], 36 + sekme.Y, 22, sekme.YUK, dugme("t45_harp_kapat", "GFX_t45_harp_kapat", 0, 0, "t45_harp_kapat_ipucu"))))


def sprite(ad, ek): return blok("spriteType", f'name = "GFX_t45_{ad}"\ntexturefile = "gfx/interface/t45/{ad}.dds"\n{ek}')
def doseme(ad, boy, kenar): return blok("corneredTileSpriteType", f'name = "GFX_t45_{ad}"\ntexturefile = "gfx/interface/t45/{ad}.dds"\nsize = {{ x = {boy} y = {boy} }}\nborderSize = {{ x = {kenar} y = {kenar} }}')
yaz("interface/t45_arayuz.gfx", blok("spriteTypes",
    "".join(sprite(f"sekme_{ad}", "noOfFrames = 2" if d else 'effectFile = "gfx/FX/buttonstate.lua"') for ad, d, _, _, _ in sekme.SEKME)
    + sprite("harp_kapak", 'effectFile = "gfx/FX/buttonstate.lua"') + sprite("harp_kapat", 'effectFile = "gfx/FX/buttonstate.lua"')
    + doseme("kagit_kose", 48, 8) + doseme("kagit_ic", 24, 4) + doseme("koyu", 64, 4) + sprite("karar_baslik", "") + sprite("ilim_baslik", "") + sprite("kapat", "") + sprite("ac_kapa", "noOfFrames = 2") + sprite("bos", "")))

# --- Oyunun üç penceresi: dosyalar oyundan okunur, yalnız yazı tipi, zemin ve yer değişir. Depoya konmaz.
import re, kaynak


def oyundan(ad, degis):
    f = kaynak.K + "/interface/" + ad
    if not os.path.exists(f): print(f"UYARI: oyun klasörü yok, {ad} yenilenmedi"); return
    t = kaynak.oku(f)
    for eski, yeni, en_az in degis:
        t, n = re.subn(eski, yeni, t); assert n >= en_az, f"{ad}: {eski} bulunamadı"
    yaz("interface/" + ad, t)


DAKTILO = [(r'"hoi4_typewriter16"', '"t45_d16"', 1), (r'"hoi4_typewriter22"', '"t45_d22"', 1)]
# Olay penceresi: krem kâğıtta oyunun sarısı okunmuyor; aynı daktilo harfleri koyu renk kodlarıyla (t45_d16, t45_d22; tanım kabine.py'de).
oyundan("eventwindow.gui", DAKTILO)
# Uyarı simgeleri oyunda düğmelerin sağında, ikinci sırada durur; orası artık sekme şeridi. Şeridin altına, Kararlar panelinin sağına iner.
oyundan("alerts.gui", [(r'(name\s*=\s*"alerticon_startposition(?:_extended)?"\s*position\s*=\s*)\{[^}]*\}', r"\1{ x = 562 y = 84 }", 2)])
# Kararlar ekranı: krem kâğıt zemin, koyu yazı. Satır ve başlık dokuları oyunun aynı adlı dosyasının yerine geçer (arayuz_ciz.py).
oyundan("countrydecisionview.gui", DAKTILO + [
    (r'"hoi_16mbs"', '"t45_m16"', 10), (r'font = "hoi_20b"', 'font = "t45_m18"', 1),
    (r'"GFX_tiled_window2_1b_border"', '"GFX_t45_kagit_kose"', 1), (r'"GFX_tiled_decisions_bg_small"', '"GFX_t45_kagit_ic"', 1),
    (r'"GFX_header_bg"', '"GFX_t45_karar_baslik"', 1), (r'"GFX_category_end_bg"', '"GFX_t45_bos"', 1),
    (r'"DECISIONVIEW_TITLE"', '"t45_bosluk"', 1), (r'"GFX_closebutton"', '"GFX_t45_kapat"', 1), (r'"GFX_conveyor_collapse_btn"', '"GFX_t45_ac_kapa"', 1)])
# Araştırma paneli: kâğıt zemin, satırlarda koyu yazı (baştaki ceviz şeritte oyunun açık yazısı kalır). Ağaç fonları arayuz_ciz.py'de sepyaya çekilir.
def _ilim(m): return m[0].replace('"hoi_18mbs"', '"t45_m16"')
oyundan("countrytechnologyview.gui", [(r'"GFX_tiled_plain_bg"', '"GFX_t45_kagit_kose"', 1), (r'"GFX_tiled_window2_1b_border"', '"GFX_t45_kagit_kose"', 1), (r'"GFX_tiled_generic_overlay_bg1"', '"GFX_t45_bos"', 1),
                                      (r'"GFX_header_bg"', '"GFX_t45_ilim_baslik"', 1), (r'"RESEARCH_RESEARCH"', '"t45_bosluk"', 1), (r'"GFX_closebutton"', '"GFX_t45_kapat"', 1), (r'(?s)name = "research_slot_entry".*', _ilim, 1)])
# Odak ekranı: oyunun çelik çerçevesi ve defne çelengi kalkar, zemin mat koyu ceviz olur; odak levhaları ve bağ çizgileri oyunun kendi dokularıyla kalır.
oyundan("nationalfocusview.gui", [(r'"GFX_tiled_plain_bg2"', '"GFX_t45_koyu"', 1), (r'"GFX_tiled_bg"', '"GFX_t45_koyu"', 1), (r'"GFX_tiled_focus_bg"', '"GFX_t45_bos"', 1), (r'"GFX_closebutton"', '"GFX_t45_kapat"', 1)])
yaz("localisation/english/replace/t45_oyun_l_english.yml", '\ufeffl_english:\n DECISIONVIEW_TITLE:0 "Olaylar ve Kararlar"\n DECISIONSVIEW_EVENT_HEADER:0 "Olaylar"\n FE_SELECT_SCENARIO:0 "Senaryoyu Seç"\n BM_HISTORY_TITLE:0 "Kısa Tarihçe"\n BACK:0 "Geri"\n RESEARCH_RESEARCH:0 "Fen ve Teknik"\n t45_bosluk:0 " "\n')

# Senaryo seçme ekranı: oyunun 1936 ve 1939 senaryoları boş gölge dosyayla kapanır, yalnız 7 Haziran 1945 kalır. Pencere dokuları arayuz_ciz.senaryo'dan.
for ad in ("blitzkrieg", "the_gathering_storm"): yaz(f"common/bookmarks/{ad}.txt", "bookmarks = {\n}\n")
yaz("interface/t45_senaryo.gfx", blok("spriteTypes", blok("spriteType", 'name = "GFX_t45_senaryo"\ntexturefile = "gfx/interface/t45/senaryo.dds"')))
