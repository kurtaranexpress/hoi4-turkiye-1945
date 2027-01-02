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
yaz("interface/t45_arayuz.gfx", blok("spriteTypes",
    "".join(sprite(f"sekme_{ad}", "noOfFrames = 2" if d else 'effectFile = "gfx/FX/buttonstate.lua"') for ad, d, _, _, _ in sekme.SEKME)
    + sprite("harp_kapak", 'effectFile = "gfx/FX/buttonstate.lua"') + sprite("harp_kapat", 'effectFile = "gfx/FX/buttonstate.lua"')))
