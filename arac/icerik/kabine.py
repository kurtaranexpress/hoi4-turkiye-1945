"""Bakanlar Kurulu penceresi: altı koltuk, oturan kişi, adaylar, güç ve zaaf, bedel, atama düğmesi.

Atamanın mantığı icerik/koltuk.py'dedir. Buradaki t45_atanir_<koltuk>_<no> koşulu ile t45_ata_<koltuk>_<no> etkisi, üretim sırasında
aynı adlı atama kararının (t45_kl_<koltuk>_<no>) visible ve complete_effect bölümünden alınır; karar değişirse pencere de değişir.
Pencere aylık sayıları ve atamanın açtığı süreci göstermez.
"""
import dsl
from dsl import yaz, loc, gir
from icerik.koltuk import ADAY, KOLTUK, ACIK
from icerik.cubuk import blok, dugme, resim, metin, pencere, yer, SEN, SENARYO
from icerik.arayuz import sekme, SEKME_YER
from icerik import bakanlar
bakanlar.bitir()   # bütün dosyalar tanımlandı; yeni dosya yazan modül yap.py'de bundan önce gelmeli
MKA = bakanlar.V + "aday"   # bayrak: aday sayfası açık. Kapalıyken altta bakanın işi durur (icerik/bakan_pencere.py)

RESIM = dsl.MOD / "gfx/interface/kabine/t45"
S = list(KOLTUK)
KISI = [(s, a[0], 10 * (S.index(s) + 1) + a[0], a) for s in S for a in ADAY[s]]  # (koltuk, no, kod, aday)
def kisa(ad):
    """Koltuk kartına sığmayan ad: soyadı dışındakiler baş harfe iner."""
    p = ad.split(); return ad if len(ad) <= 16 else " ".join(x[0] + "." for x in p[:-1]) + " " + p[-1]
def sec(s): return f"check_variable = {{ t45_kb_sec = {S.index(s) + 1} }}\n"
def oturan(s, n): return f"check_variable = {{ t45_kl_{s} = {n} }}\n"
def kod(k): return f"check_variable = {{ t45_ka = {k} }}\n"
def eger(kosul, etki): return "if = {\n\tlimit = {\n" + gir(kosul, 2) + "\n\t}\n" + gir(etki) + "\n}\n"
def ve(*k): return blok("AND", "".join(k))
def secim(ad, satir, son): return blok("defined_text", f"name = {ad}\n" + "".join(blok("text", blok("trigger", k) + f"localization_key = {a}") for k, a in satir) + blok("text", f"localization_key = {son}"))
def resim_adi(s, n): return f"GFX_t45_kabine_{s}_{n}" if (RESIM / f"{s}_{n}.dds").exists() else "GFX_t45_kabine_bos"


loc("t45_kb_bos", " "); loc("t45_kb_kimse", "§gBoş§!"); loc("t45_kb_resim_bos", "GFX_t45_kabine_bos")
for s, n, k, a in KISI:
    loc(f"t45_kb_ad_{k}", a[1]); loc(f"t45_kb_kisa_{k}", kisa(a[1])); loc(f"t45_kb_guc_{k}", f"§G+§! {a[2]}"); loc(f"t45_kb_zaaf_{k}", f"§R-§! {a[3]}"); loc(f"t45_kb_resim_{k}", resim_adi(s, n))
    loc(f"t45_kb_tanit_{k}", f"§Y{a[1]}§!" + (f"\\n\\n{a[6]}" if a[6] else "") + f"\\n\\n§GGücü:§! {a[2]}\\n§RZaafı:§! {a[3]}")
for s in S: loc(f"t45_kb_koltuk_{s}", KOLTUK[s][0]); loc(f"t45_kb_bedel_{s}", f"Ata: {KOLTUK[s][1]} siyasi güç")
loc("t45_kb_baslik", "Bakanlar Kurulu"); loc("t45_kb_gorevde", "§YGörevde§!"); loc("t45_kb_adaylar", "[GetT45KbKoltuk] için adaylar")
loc("t45_kb_yok", "Şu an atanacak başka aday yok.")
loc("t45_kb_tanit", "[GetT45KbTanit]"); loc("t45_kb_dugme_ipucu", "§YBakanlar Kurulu§!\\n\\nAltı bakanın ne yaptığı, masalarında hangi dosyanın beklediği, yerlerine kimin gelebileceği.\\n\\nKırmızı sayı: karar bekleyen dosya.")
loc("t45_kb_koltuk_ipucu", "Tıkla: bu bakanın işini, masasındaki dosyayı ve yerine gelebilecekleri gör."); loc("t45_kb_ata_ipucu", "Atadığın kişiyle en az 180 gün çalışırsın, koltuk o süre değişmez.")
loc("t45_kb_bekle_tt", "Bu koltuğa son 180 günde atama yapılmamış olmalı"); loc("t45_kb_pp_tt", "[GetT45KbBedel]")

yaz("common/scripted_localisation/t45_kabine.txt", "".join(
    secim(f"GetT45KbOturan_{s}", [(ACIK + oturan(s, n), f"t45_kb_kisa_{k}") for q, n, k, _ in KISI if q == s], "t45_kb_kimse")
    + secim(f"GetT45KbResim_{s}", [(ACIK + oturan(s, n), f"t45_kb_resim_{k}") for q, n, k, _ in KISI if q == s], "t45_kb_resim_bos") for s in S)
    + "".join(secim(f"GetT45Kb{ad}", [(kod(k), f"t45_kb_{an}_{k}") for _, _, k, _ in KISI], son) for ad, an, son in (("Ad", "ad", "t45_kb_bos"), ("Guc", "guc", "t45_kb_bos"), ("Zaaf", "zaaf", "t45_kb_bos"), ("Resim", "resim", "t45_kb_resim_bos"), ("Tanit", "tanit", "t45_kb_bos")))
    + secim("GetT45KbKoltuk", [(sec(s), f"t45_kb_koltuk_{s}") for s in S], "t45_kb_bos") + secim("GetT45KbBedel", [(sec(s), f"t45_kb_bedel_{s}") for s in S], "t45_kb_bos"))

def bolum(karar, ad):
    """Kararın metninden bir bölümün içini alır."""
    i = karar.index(f"\n\t{ad} = {{") + len(f"\n\t{ad} = {{"); d, j = 1, i
    while d: d += {"{": 1, "}": -1}.get(karar[j], 0); j += 1
    return "\n".join(x[2:] for x in karar[i:j - 1].strip("\n").split("\n") if x.strip())


KARARI = {m.split(" =", 1)[0].strip(): m for m in dsl.KARAR["t45_koltuk"]}
yaz("common/scripted_triggers/t45_kabine.txt", "".join(blok(f"t45_atanir_{s}_{n}", bolum(KARARI[f"t45_kl_{s}_{n}"], "visible")) for s, n, _, _ in KISI))
yaz("common/scripted_effects/t45_kabine.txt", "".join(blok(f"t45_ata_{s}_{n}", bolum(KARARI[f"t45_kl_{s}_{n}"], "complete_effect")) for s, n, _, _ in KISI))

# Aday dizisi: önce oturan, sonra o an atanabilenler
doldur = "clear_array = t45_kb_aday\n" + bakanlar.V + "gor = yes\n" + "".join(eger(sec(s) + f"has_country_flag = {MKA}\n" + ACIK, "".join(eger(oturan(s, n), f"add_to_array = {{ t45_kb_aday = {k} }}") for q, n, k, _ in KISI if q == s)
         + "".join(eger(f"t45_atanir_{s}_{n} = yes\nNOT = {{ {oturan(s, n).strip()} }}\n", f"add_to_array = {{ t45_kb_aday = {k} }}") for q, n, k, _ in KISI if q == s)) for s in S)
def parasi(s): return f"has_political_power > {KOLTUK[s][1] - 0.01}\n"
def bekler(s): return f"has_country_flag = t45_kl_bekle_{s}\n"
ata = "".join(eger(kod(k) + f"t45_atanir_{s}_{n} = yes\n" + parasi(s) + blok("NOT", bekler(s)), f"add_political_power = -{KOLTUK[s][1]}\nt45_ata_{s}_{n} = yes\nclr_country_flag = {MKA}") for s, n, k, _ in KISI) + "t45_kb_doldur = yes"
yaz("common/scripted_effects/t45_kabine.txt", blok("t45_kb_doldur", doldur) + blok("t45_kb_ata", ata))
yaz("common/on_actions/t45_kabine.txt", blok("on_actions", blok("on_daily_TUR", blok("effect", eger(SENARYO + "\nhas_country_flag = t45_kb_acik", "t45_kb_doldur = yes")))))

ac = "if = {\n\tlimit = { has_country_flag = t45_kb_acik }\n\tclr_country_flag = t45_kb_acik\n\telse = {\n\t\tset_country_flag = t45_kb_acik\n\t\tclr_country_flag = t45_cb_pano\n\t\tclr_country_flag = t45_di_acik\n\t\tclr_country_flag = t45_pr_acik\n\t\tif = {\n\t\t\tlimit = { NOT = { check_variable = { t45_kb_sec > 0 } } }\n\t\t\tset_variable = { t45_kb_sec = 1 }\n\t\t}\n\t\tt45_kb_doldur = yes\n\t}\n}"
gui = ("context_type = player_context\nwindow_name = \"t45_kb_pencere\"\nparent_window_token = top_bar\n" + blok("visible", SEN + "has_country_flag = t45_kb_acik")
       + blok("dynamic_lists", blok("t45_kb_liste", 'array = t45_kb_aday\nvalue = t45_ka\nindex = t45_kai\nentry_container = "t45_kb_satir"'))
       + blok("properties", "".join(blok(f"t45_kb_portre_{s}", f'image = "[GetT45KbResim_{s}]"') for s in S) + blok("t45_kb_portre", 'image = "[GetT45KbResim]"'))
       + blok("effects", blok("t45_kb_kapat_click", "clr_country_flag = t45_kb_acik") + "".join(blok(f"t45_kb_koltuk_{i}_click", f"set_variable = {{ t45_kb_sec = {i} }}\n" + eger(f"check_variable = {{ t45_kl_{S[i - 1]} = 0 }}", f"set_country_flag = {MKA}") + "t45_kb_doldur = yes") for i in range(1, 7))
              + blok("t45_mk_gecis_click", f"if = {{\n\tlimit = {{ has_country_flag = {MKA} }}\n\tclr_country_flag = {MKA}\n\telse = {{ set_country_flag = {MKA} }}\n}}\nt45_kb_doldur = yes")
              + blok("t45_kb_ata_click", "hidden_effect = { t45_kb_ata = yes }"))
       + blok("triggers", "".join(blok(f"t45_kb_secili_{i}_visible", f"check_variable = {{ t45_kb_sec = {i} }}") for i in range(1, 7))
              + blok("t45_kb_yok_visible", f"check_variable = {{ t45_kb_aday^num < 2 }}\nhas_country_flag = {MKA}")
              + "".join(blok(f"t45_mk_et_{s}_visible", bakanlar.vu(f"{bakanlar.V}dos_{s}", 1)) for s in S)
              + "".join(blok(f"{e}_visible", blok("NOT", blok("OR", "".join(ve(kod(k), oturan(s, n)) for s, n, k, _ in KISI)))) for e in ("t45_kb_ata", "t45_kb_ata_yazi"))
              + blok("t45_kb_gorevde_visible", blok("OR", "".join(ve(kod(k), oturan(s, n)) for s, n, k, _ in KISI)))
              + blok("t45_kb_ata_click_enabled", blok("custom_trigger_tooltip", "tooltip = t45_kb_bekle_tt\n" + blok("NOT", blok("OR", "".join(ve(sec(s), bekler(s)) for s in S))))
                     + blok("custom_trigger_tooltip", "tooltip = t45_kb_pp_tt\n" + blok("OR", "".join(ve(sec(s), parasi(s)) for s in S))))))
yaz("common/scripted_guis/t45_kabine.txt", blok("scripted_gui", blok("t45_kb_dugme_gui", "context_type = player_context\nwindow_name = \"t45_kb_dugme_pencere\"\nparent_window_token = top_bar\n" + blok("visible", SEN) + blok("effects", blok("t45_kb_dugme_click", ac))
                                                       + blok("triggers", "".join(blok(f"{e}_visible", bakanlar.vu(bakanlar.V + "say", 1)) for e in ("t45_mk_sayi", "t45_mk_sayi_y"))))
                                                       + blok("t45_kb_gui", gui)))

# Sade görünüm: krem kâğıt pencere, tepede dar çini bandı, koyu mürekkep yazı. Ölçüler arac/gorsel/kabine_ciz.py ile aynıdır.
# Koyu yazı için oyunun kendi yazı tipleri başka renkle yeniden tanımlanır; yeni harf dosyası yoktur.
def yazi(ad, dosyalar, renk, sari="43 26 15"): return blok("bitmapfont", f'name = "{ad}"\n' + blok("fontfiles", "\n".join(f'"gfx/fonts/{d}"' for d in dosyalar)) + f"color = 0x{renk}\n" + blok("textcolors", "G = { 35 117 63 }\nR = { 168 42 32 }\nY = { " + sari + " }\nH = { 43 26 15 }\nT = { 43 26 15 }\nW = { 43 26 15 }\ng = { 138 118 92 }"))
# Gölgesiz dosyalar seçildi: hoi_16mbs/18mbs harfin çevresine koyu kontur çizer, koyu renkte bulanık durur. hoi_18, hoi_20b ve daktilo dosyaları düz beyazdır.
DAKTILO = "G = { 35 117 63 }\nR = { 168 42 32 }\nY = { 150 30 24 }\nH = { 150 30 24 }\nT = { 43 26 15 }\nW = { 43 26 15 }\ng = { 110 94 74 }\nO = { 166 104 8 }\nB = { 28 63 122 }"
def daktilo(ad, dosyalar): return blok("bitmapfont", f'name = "{ad}"\n' + blok("fontfiles", "\n".join(f'"gfx/fonts/{d}"' for d in dosyalar)) + "color = 0xff000000\n" + blok("textcolors", DAKTILO))
yaz("interface/t45_yazi.gfx", blok("bitmapfonts", yazi("t45_m16", ("hoi_18", "hoi_18_cryllic"), "ff2b1a0f") + yazi("t45_s16", ("hoi_18", "hoi_18_cryllic"), "ff8a765c") + yazi("t45_g16", ("hoi_18", "hoi_18_cryllic"), "ff2b1a0f", "166 104 8")
                                   + yazi("t45_m18", ("hoi_20b", "hoi_20b_cryllic"), "ff2b1a0f") + yazi("t45_m24", ("hoi_20b", "hoi_20b_cryllic"), "ff2b1a0f")
                                   + daktilo("t45_d16", ("hoi4_typewriter16", "hoi_16typewriter")) + daktilo("t45_d22", ("hoi4_typewriter22", "hoi_22typewriter"))))
PW, PH, AD = 800, 304, 128  # pencere yalnız baş kısımdır; aday satırları kendi kâğıdını taşır, pencere aday sayısı kadar uzar
kartlar = ""
import icerik.bakan_pencere as bp
for i, s in enumerate(S, 1):
    x = 30 + AD * (i - 1)
    kartlar += (dugme(f"t45_kb_koltuk_{i}", "GFX_t45_kabine_koltuk", x, 76, "t45_kb_koltuk_ipucu") + resim(f"t45_kb_portre_{s}", "GFX_t45_kabine_bos", x, 76) + resim(f"t45_mk_et_{s}", "GFX_t45_bakan_etiket", x + 54, 183)
                + metin(f"t45_kb_koltuk_ad_{i}", f"t45_kb_koltuk_{s}", x, 205, 124, "left", "t45_s16")
                + metin(f"t45_kb_oturan_{i}", f"[GetT45KbOturan_{s}]", x, 222, 124, "left", "t45_m16").replace("maxHeight = 22", "maxHeight = 36")
                + resim(f"t45_kb_secili_{i}", "GFX_t45_kabine_secili", x, 262))
yaz("interface/t45_kabine.gui", blok("guiTypes",
    pencere("t45_kb_dugme_pencere", 217 + SEKME_YER["kabine"], 36 + sekme.Y, sekme.KABINE, sekme.YUK, dugme("t45_kb_dugme", "GFX_t45_sekme_kabine", 0, 0, "t45_kb_dugme_ipucu") + resim("t45_mk_sayi", "GFX_t45_bakan_sayi", sekme.KABINE - 12, -2) + metin("t45_mk_sayi_y", loc("t45_mk_sayi_m", f"[?{bakanlar.V}say|0]"), sekme.KABINE - 13, -2, 20, "center", "hoi_16mbs"))  # sekme şeridinde, Kararlar'ın sağında
    + pencere("t45_kb_pencere", 368, 132, PW, PH, resim("t45_kb_zemin", "GFX_t45_kabine_pencere", 0, 0).replace("alwaystransparent = yes", "alwaystransparent = no")
              + dugme("t45_kb_kapat", "GFX_t45_kabine_kapat", PW - 56, 34, "CLOSE") + kartlar + metin("t45_kb_adaylar_yazi", bp.BASLIK, 30, 274, 340, "left", "t45_m16") + dugme("t45_mk_gecis", "GFX_t45_bakan_gecis", 620, 268, loc("t45_mk_gecis_ip", "Bakanın işi ile yerine gelebilecek adaylar arasında geçiş.")) + metin("t45_mk_gecis_y", bp.GECIS, 620, 272, 150, "center", "t45_m16")
              + blok("gridboxtype", f'name = "t45_kb_liste"\n{yer(0, 304)}size = {{ width = 800 height = 420 }}\nslotsize = {{ width = 800 height = 60 }}\nmax_slots_horizontal = 1\nadd_horizontal = no\nformat = "UPPER_LEFT"')
              + metin("t45_kb_yok", "t45_kb_yok", 380, 274, 230, "right", "t45_s16")).replace("orientation = UPPER_LEFT", "orientation = UPPER_LEFT\nclipping = no", 2)
    + pencere("t45_kb_satir", 0, 0, 800, 60, dugme("t45_kb_satir_zemin", "GFX_t45_kabine_satir", 0, 0, "t45_kb_tanit") + resim("t45_kb_portre", "GFX_t45_kabine_bos", 30, 2).replace("alwaystransparent = yes", "scale = 0.44\nalwaystransparent = yes")
              + metin("t45_kb_ad", "[GetT45KbAd]", 88, 3, 210, "left", "t45_m18") + metin("t45_mk_egilim", bp.EGILIM, 290, 4, 304, "right", "t45_s16")
              + metin("t45_kb_guc", "[GetT45KbGuc]", 88, 23, 505, "left", "t45_m16") + metin("t45_kb_zaaf", "[GetT45KbZaaf]", 88, 39, 505, "left", "t45_m16")
              + dugme("t45_kb_ata", "GFX_t45_kabine_ata", 600, 13, "t45_kb_ata_ipucu") + metin("t45_kb_ata_yazi", "[GetT45KbBedel]", 600, 21, 170, "center", "t45_m16") + resim("t45_kb_gorevde", "GFX_t45_kabine_gorevde", 626, 6)).replace("orientation = UPPER_LEFT", "orientation = UPPER_LEFT\nclipping = no", 1)))
def sprite(ad, dug=False): return blok("spriteType", f'name = "GFX_t45_kabine_{ad}"\ntexturefile = "gfx/interface/kabine/t45/{ad}.dds"' + ('\neffectFile = "gfx/FX/buttonstate.lua"' if dug else ""))
yaz("interface/t45_kabine.gfx", blok("spriteTypes", "".join(sprite(f.stem, f.stem in ("dugme", "koltuk", "satir", "ata", "kapat")) for f in sorted(RESIM.glob("*.dds")))))
