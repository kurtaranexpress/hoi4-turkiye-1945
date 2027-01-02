"""Dışişleri penceresi: üst şeritteki "Dışişleri" sekmesinden açılır. Altı komşunun bakışı (icerik/komsu.py) ve üç büyük devletle münasebet.

Yalnız oyuncunun zaten gördüğü bilgi yazılır: komşu bakışı ve sebepleri Komşular karar başlığında, Sovyet Baskısı ile Batı'nın Güveni üst çubukta durur.
Oyunun kendi diplomasi ekranı (ülke listesi, teklifler) şeritteki "Ülkeler" sekmesinde kalır. Doku: arac/gorsel/disisleri_ciz.py (bayraklar ve çizgiler dokuda).
"""
from dsl import yaz, loc, gir
from icerik.komsu import KOM, GENEL, BK
from icerik.cubuk import blok, dugme, resim, metin, pencere, SEN, SENARYO
from icerik.arayuz import sekme, SEKME_YER, X0
from disisleri_ciz import KOMSU, DEVLET, PW, PH, Y_KOMSU, Y_DEVLET, KS, DS, ALT
assert KOMSU == list(KOM)
D_AD = {"sov": ("SOV", "Sovyetler Birliği"), "usa": ("USA", "Amerika Birleşik Devletleri"), "eng": ("ENG", "Birleşik Krallık")}
SL = []


def sec(ad, *dal):
    s = ["text = {\n" + (f"\ttrigger = {{\n{gir(k, 2)}\n\t}}\n" if k else "") + f"\tlocalization_key = {loc(f't45_di_{ad}_{i}', m)}\n}}" for i, (k, m) in enumerate(dal)]
    if all(k for k, _ in dal): s.append(f"text = {{\n\tlocalization_key = {loc('t45_di_bos', '')}\n}}")
    SL.append(f"defined_text = {{\n\tname = GetT45Di{ad}\n" + gir("\n".join(s)) + "\n}\n"); return f"[GetT45Di{ad}]"


def u(v, n): return f"check_variable = {{ var = {v} value = {n} compare = greater_than_or_equals }}\n"
def cok(m, h=38): return m.replace("maxHeight = 22", f"maxHeight = {h}")


ic = resim("t45_di_zemin", "GFX_t45_disisleri_pencere", 0, 0).replace("alwaystransparent = yes", "alwaystransparent = no") + dugme("t45_di_kapat", "GFX_t45_kabine_kapat", PW - 56, 34, "CLOSE")
ic += metin("t45_di_ozet", loc("t45_di_ozet", "65'in üstü kapı açar, 25'in altı kapı kapar."), 300, 66, PW - 330, "right", "t45_s16")
for i, k in enumerate(KOMSU):
    t, ad, _, _, seb = KOM[k]; v = BK(k); y = Y_KOMSU + i * KS; var = f"country_exists = {t}\n"
    hal = sec(f"H{k}", (var + u(v, 65), f"§Gsıcak§!   [?TUR.{v}|0]"), (var + u(v, 45), f"ölçülü   [?TUR.{v}|0]"), (var + u(v, 26), f"§Ysoğuk§!   [?TUR.{v}|0]"), (var, f"§Rküskün§!   [?TUR.{v}|0]"), ("", "haritada yok"))
    neden = "".join(sec(f"S{k}{j}", (var + c, f"§{'G' if n > 0 else 'R'}{n:+d}§! {m}   ")) for j, (c, n, m) in enumerate(seb + GENEL))
    ic += metin(f"t45_di_ad_{k}", loc(f"t45_di_ad_{k}", ad), 96, y + 4, 360, "left", "t45_m18") + metin(f"t45_di_hal_{k}", hal, 470, y + 6, 300, "right", "t45_g16")
    ic += cok(metin(f"t45_di_neden_{k}", neden, 96, y + 25, 674, "left", "t45_s16"))
for i, k in enumerate(DEVLET):
    t, ad = D_AD[k]; v = f"t45_di_{k}"; y = Y_DEVLET + i * DS
    hal = sec(f"H{k}", (u(v, 50), f"§Gsıcak§!   [?TUR.{v}|0]"), (u(v, 10), f"ölçülü   [?TUR.{v}|0]"), (u(v, -20), f"§Ysoğuk§!   [?TUR.{v}|0]"), ("", f"§Rküskün§!   [?TUR.{v}|0]"))
    ek = {"sov": sec("Esov", ("NOT = { has_country_flag = t45_talep_kapandi }\n", "Sovyet Baskısı: [?TUR.t45_soviet|0]")), "usa": loc("t45_di_ek_bati", "Batı'nın Güveni: [?TUR.t45_west|0]"), "eng": "t45_di_ek_bati"}[k]
    ic += metin(f"t45_di_ad_{k}", loc(f"t45_di_ad_{k}", ad), 96, y + 9, 300, "left", "t45_m18") + metin(f"t45_di_ek_{k}", ek, 380, y + 11, 220, "left", "t45_s16") + metin(f"t45_di_hal_{k}", hal, 570, y + 11, 200, "right", "t45_g16")
ic += metin("t45_di_alt", loc("t45_di_alt", "Bütün ülkeler, teklifler ve antlaşmalar için şeritteki §YÜlkeler§! sekmesine geç."), 30, PH - ALT + 12, PW - 60, "left", "t45_s16")
yaz("common/scripted_localisation/t45_disisleri.txt", "".join(SL))

doldur = "".join(f"if = {{\n\tlimit = {{ country_exists = {D_AD[k][0]} }}\n\t{D_AD[k][0]} = {{ set_variable = {{ TUR.t45_di_{k} = opinion@TUR }} }}\n}}\n" for k in DEVLET)
yaz("common/scripted_effects/t45_disisleri.txt", blok("t45_di_doldur", doldur))
yaz("common/on_actions/t45_disisleri.txt", blok("on_actions", blok("on_daily_TUR", blok("effect", f"if = {{\n\tlimit = {{\n\t\t{SENARYO}\n\t\thas_country_flag = t45_di_acik\n\t}}\n\tt45_di_doldur = yes\n}}"))))
ac = "if = {\n\tlimit = { has_country_flag = t45_di_acik }\n\tclr_country_flag = t45_di_acik\n\telse = {\n\t\tset_country_flag = t45_di_acik\n\t\tclr_country_flag = t45_kb_acik\n\t\tclr_country_flag = t45_pr_acik\n\t\tclr_country_flag = t45_cb_pano\n\t\tt45_di_doldur = yes\n\t}\n}"
loc("t45_di_dugme_ipucu", "§YDışişleri§!\\n\\nKomşuların sana bakışı ve büyük devletlerle münasebet, tek kâğıtta.")
yaz("common/scripted_guis/t45_disisleri.txt", blok("scripted_gui",
    blok("t45_di_dugme_gui", 'context_type = player_context\nwindow_name = "t45_di_dugme_pencere"\nparent_window_token = top_bar\n' + blok("visible", SEN) + blok("effects", blok("t45_di_dugme_click", ac)))
    + blok("t45_di_gui", 'context_type = player_context\nwindow_name = "t45_di_pencere"\nparent_window_token = top_bar\n' + blok("visible", SEN + "has_country_flag = t45_di_acik")
           + blok("effects", blok("t45_di_kapat_click", "clr_country_flag = t45_di_acik")))))
yaz("interface/t45_disisleri.gui", blok("guiTypes",
    pencere("t45_di_dugme_pencere", X0 + SEKME_YER["disisleri"], 36 + sekme.Y, 86, sekme.YUK, dugme("t45_di_dugme", "GFX_t45_sekme_disisleri", 0, 0, "t45_di_dugme_ipucu"))
    + pencere("t45_di_pencere", 368, 100, PW, PH, ic)))
yaz("interface/t45_disisleri.gfx", blok("spriteTypes", blok("spriteType", 'name = "GFX_t45_disisleri_pencere"\ntexturefile = "gfx/interface/disisleri/t45/pencere.dds"')))
