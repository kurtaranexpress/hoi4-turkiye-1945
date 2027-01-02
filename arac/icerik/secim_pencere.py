"""Siyaset penceresinin ikinci dosyası: Seçim Kanunu. Yapı ve dokular toprak dosyasıyla aynıdır (irade_pencere.py), kurallar secim.py'de.

Etiketi toprak dosyasının etiketinin solunda durur; iki dosya aynı yerde açılır, biri açılınca öteki kapanır. Gizli sayılar (baskı, delik, gerçek pay) yazılmaz: taşranın hâli ancak bakılırsa okunur."""
from dsl import yaz, loc, gir
from icerik.temel import _b, _nb
from icerik.dert import vu, va
from icerik.cubuk import blok, dugme, resim, metin, pencere, yer, SEN
from icerik.arayuz import SEKME_YER, X0
from icerik.irade import veya
from icerik.secim import D, V, AK, A_, SEB, SOZ, DUGME, KANUN, KAMPANYA, SONRA, TEMIZ, KIR, BOY
from irade_ciz import PW, PH, Y_AK, SAT, Y_DOSYA, Y_DUGME, X_SOZ, SOZ_EN, DUG_EN, DUG_BOY, DUG_ARA, ET_EN, ET_BOY

L = lambda k, m: loc(V + "p_" + k, m)
es, secim = D.es, D.secim
TAVIR = [(45, "ark", "§Garkanda§!"), (15, "egi", "§Geğilimli§!"), (-18, "kar", "kararsız"), (-45, "kay", "§Ymesafeli§!"), (-70, "kars", "§Riçten karşı§!"), (None, "sert", "§Raçıktan karşı§!")]
ic = resim(V + "zemin", "GFX_t45_irade_pencere", 0, 0).replace("alwaystransparent = yes", "alwaystransparent = no") + dugme(V + "kapat", "GFX_t45_kabine_kapat", PW - 56, 34, "CLOSE")
DURUM = secim("Durum", [(KANUN + D.vu("bel", 1), L("d1b", f"Kanun §Y[?{V}gun|0]§! gün sonra, belediye seçimi §Y[?{V}bel|0]§! gün sonra.")), (KANUN, L("d1", f"Kanunun oylanmasına §Y[?{V}gun|0]§! gün.")), (es("asama", 2), L("d2", "Kanun çıktı. Seçimin günü belli değil.")),
                        (KAMPANYA, L("d3", f"Genel seçime §Y[?{V}gun|0]§! gün.")), (SONRA, L("d4", "Sandık kapandı."))])
ic += metin(V + "ad", L("ad", "Seçim Kanunu ve İlk Seçim"), 250, 34, 480, "right", "t45_m18") + metin(V + "durum", DURUM, 250, 58, 480, "right", "t45_g16")
for i, a in enumerate(A_):
    y = Y_AK + i * SAT
    tavir = secim("T" + a, [(D.vu("s_" + a, n) if n is not None else "", L("tv_" + k, m)) for n, k, m in TAVIR], bos=False)
    sebep = secim("N" + a, [(es("n_" + a, j), L(f"sb{j}", m)) for j, m in enumerate(SEB) if j] + [("", L("kim_" + a, AK[a][1]))], bos=False)
    ic += metin(V + "ad_" + a, L("ad_" + a, AK[a][0]), 30, y + 2, 250, "left", "t45_m18") + metin(V + "tv_" + a, tavir, 270, y + 4, 142, "right", "t45_g16") + metin(V + "sb_" + a, sebep, 30, y + 24, 384, "left", "t45_s16")

# Beş ayrı gelişme: söz defterinin altında, her biri kendi satırında
SATIR = [
    ("Mu", [(D.va("org", 40), "Muhalefet: kuruldu, birkaç ilde var"), (D.va("org", 65), "Muhalefet: illerin yarısında var"), (D.va("org", 85), "Muhalefet: illerin çoğunda var"), ("", "Muhalefet: §Gneredeyse her ilde var§!")]),
    ("Gi", [(es("girdi", 1), "Genel seçim: §Ggiriyorlar§!"), (es("girdi", 2), "Genel seçim: §Rgirmiyorlar§!"), ("", "Genel seçim: girip girmeyecekleri belli değil")]),
    ("Te", [(es("nisp", 1), "Temsil: sandalye oya göre bölüşülür"), ("", "Temsil: kazanan ilin hepsini alır")]),
    ("Sa", [(es("oy", 1) + es("say", 1) + D.vu("kur", 1), "Sandık: §Gbaşında yabancı göz var§!"), (es("say", 1), "Sandık: §Gsayım açık§!"), (D.vu("kur", 1), "Sandık: kurulda muhalefet de var"), ("", "Sandık: §Rkapı sayımda kapalı§!")]),
    ("De", [(es("itiraz", 2), "İtiraza §Gmahkeme§! bakar"), (es("itiraz", 1), "İtiraza iki parti birlikte bakar"), ("", "İtiraza Meclis'in çoğunluğu bakar")])]
Y_BES = Y_AK + SAT * 3 + 2
ic += metin(V + "bes_ad", L("bes_ad", "Nereye gelindi"), X_SOZ, Y_BES, SOZ_EN, "left", "t45_m18")
bes = "".join(secim("B" + k, [(c, L(f"b_{k}{j}", m + "\\n")) for j, (c, m) in enumerate(s)], bos=False) for k, s in SATIR)
ic += metin(V + "bes", bes, X_SOZ, Y_BES + 20, SOZ_EN, "left", "t45_m16").replace("maxHeight = 22", "maxHeight = 104")

OYK = secim("Oyk", [(es("oy", 1) + es("say", 1), L("o1", "Oy kapalı yerde, sayım herkesin önünde.")), (es("say", 1), L("o2", "Oy da sayım da herkesin önünde.")), (es("oy", 1), L("o3", "Oy kapalı yerde, sayım kurulun kendi arasında.")), ("", L("o4", "Oy herkesin önünde, sayım kurulun kendi arasında."))], bos=False)
KRK = secim("Krk", [(es("kur", 2), L("k2", " Kurulun başında hâkim.")), (es("kur", 1), L("k1", " Kurulda her partiden biri.")), ("", L("k0", " Kurul belediyeden."))], bos=False)
TAH = secim("Tah", [(KANUN + D.va("grup", -46), L("t3", "Grupta: §Rbu metinden birkaç madde çizilir§!.")), (KANUN + D.va("grup", -24), L("t2", "Grupta: §Yyeni maddelere itiraz var§!.")), (KANUN, L("t1", "Grupta: metne itiraz eden az.")), (es("asama", 2), L("t4", "Matbaada.")),
    (KAMPANYA + D.b("teftis") + D.vu("baski", 50), L("t5", "Taşra: §Rkaymakamlar sandığın başında duruyor§!.")), (KAMPANYA + D.b("teftis") + D.vu("baski", 28), L("t6", "Taşra: §Ykarışan da var, karışmayan da§!.")), (KAMPANYA + D.b("teftis"), L("t7", "Taşra: §Gsakin, gidip bakanlar da öyle diyor§!.")),
    (KAMPANYA, L("t8", "Taşra: raporlara göre her yer sakin. Gidip bakan yok.")), (SONRA + BOY, L("t9", "Tek liste vardı.")), (SONRA + D.b("sayildi"), L("t10", f"Halk Partisi §Y[?{V}chp|0]§!, Demokratlar §Y[?{V}sandalye|0]§!, bağımsızlar 7.")), ("", L("t11", "Sayım sürüyor."))], bos=False)
EMIR = secim("Emir", [(D.b("tarafsiz"), L("e1", "Valilere yazılan: §Gkarışmayın§!.")), (D.b("kazan"), L("e2", "Valilere söylenen: §Rkazanılacak§!.")), ("", L("e3", "Valilere bir şey yazılmadı."))], bos=False)
SOZD = secim("Itibar", [(D.vu("itibar", 70), L("i4", "Sözün: §Gsenet sayılıyor§!.")), (D.vu("itibar", 48), L("i3", "Sözün: dinleniyor.")), (D.vu("itibar", 30), L("i2", "Sözün: §Ytartılıyor§!.")), ("", L("i1", "Sözün: §Rgeçmiyor§!."))], bos=False)
HAK = secim("Hak", [(KANUN, L("m1", f"Kanuna müdahale: [?{V}hamle|0] / 4")), (KAMPANYA, L("m2", f"Kampanyada müdahale: [?{V}shamle|0] / 4"))])
ic += metin(V + "oyk_y", OYK + KRK, 30, Y_DOSYA + 26, 740, "left", "t45_m16") + metin(V + "tah_y", TAH, 30, Y_DOSYA + 48, 520, "left", "t45_m16") + metin(V + "hak_y", HAK, 540, Y_DOSYA + 48, 230, "right", "t45_s16")
ic += metin(V + "emir_y", EMIR, 30, Y_DOSYA + 70, 420, "left", "t45_m16") + metin(V + "itibar_y", SOZD, 440, Y_DOSYA + 70, 330, "right", "t45_g16")

YERI = {"sayim": 0, "kurul": 1, "temsil": 2, "dp": 3, "genelge": 0, "radyo": 1, "liste": 2, "mufettis": 3}
KAP = f"clr_country_flag = {V}acik\n"
etk, tet = blok(V + "kapat_click", KAP), ""
for a, (ad, gor, _, _, ip) in DUGME.items():
    x, y = (X_SOZ + SOZ_EN - DUG_EN, Y_DOSYA + 6) if a == "grup" else (30 + YERI[a] * (DUG_EN + DUG_ARA), Y_DUGME)
    ic += dugme(V + "dg_" + a, "GFX_t45_irade_dugme", x, y, L("ip_" + a, f"§Y{ad}§!\\n\\n{ip}")) + metin(V + "dy_" + a, L("dg_" + a, ad), x, y + 8, DUG_EN, "center", "t45_m16")
    etk += blok(f"{V}dg_{a}_click", KAP + blok("hidden_effect", f"{V}bas_{a} = yes"))
    tet += blok(f"{V}dg_{a}_visible", gor) + blok(f"{V}dy_{a}_visible", gor) + blok(f"{V}dg_{a}_click_enabled", f"{V}dg_{a} = yes")
R_SOZ = lambda f: secim(f, [(f"check_variable = {{ t45_scs = {i} }}\n", {"SozAd": f"{V}soz_{i}", "SozKim": L("ad_" + SOZ[i][0], AK[SOZ[i][0]][0])}[f]) for i in SOZ])
R_SOZ("SozAd"), R_SOZ("SozKim")
secim("SozHal", [h for i in SOZ for b in [f"check_variable = {{ t45_scs = {i} }}\n"] for h in ((b + es(f"z{i}", 1), L(f"sg{i}", f"§Y{SOZ[i][2]}§!")), (b + es(f"z{i}", 2), L("s_tut", "§Gyerine getirildi§!")), (b + es(f"z{i}", 3), L("s_boz", "§Rtutulmadı§!")))])
ic += metin(V + "sozyok", L("sozyok", "Verilmiş söz yok."), X_SOZ, Y_AK + 4, SOZ_EN, "left", "t45_s16")
tet += blok(V + "sozyok_visible", f"check_variable = {{ {V}sozler^num < 1 }}")
ic += blok("gridboxtype", f'name = "{V}liste"\n{yer(X_SOZ, Y_AK)}size = {{ width = {SOZ_EN} height = {SAT * 3} }}\nslotsize = {{ width = {SOZ_EN} height = {SAT} }}\nmax_slots_horizontal = 1\nadd_horizontal = no\nformat = "UPPER_LEFT"')
ACIKKEN = SEN + _b(V + "basladi") + D.va("asama", 5)
ET = secim("Etiket", [(SONRA, L("e_4", "Seçim: sandık kapandı")), (KAMPANYA, L("e_3", f"Genel seçime [?{V}gun|0] gün")), (es("asama", 2), L("e_2", "Seçim kanunu çıktı")), ("", L("e_1", f"Seçim kanunu: [?{V}gun|0] gün"))], bos=False)
yaz("common/scripted_localisation/t45_secim.txt", "".join(D.SL))
AC = f"if = {{\n\tlimit = {{ has_country_flag = {V}acik }}\n\t{KAP.strip()}\n\telse = {{\n\t\tset_country_flag = {V}acik\n" + "".join(f"\t\tclr_country_flag = {f}\n" for f in ("t45_kb_acik", "t45_pr_acik", "t45_di_acik", "t45_cb_pano", "t45_ir_acik")) + f"\t\t{V}gor = yes\n\t}}\n}}"
yaz("common/scripted_guis/t45_secim.txt", blok("scripted_gui",
    blok(V + "etiket_gui", f'context_type = player_context\nwindow_name = "{V}etiket_pencere"\nparent_window_token = top_bar\n' + blok("visible", ACIKKEN) + blok("effects", blok(V + "etiket_click", AC)))
    + blok(V + "gui", f'context_type = player_context\nwindow_name = "{V}pencere"\nparent_window_token = top_bar\n' + blok("visible", ACIKKEN + _b(V + "acik") + "".join(_nb(f) for f in ("t45_kb_acik", "t45_pr_acik", "t45_di_acik")))
           + blok("dynamic_lists", blok(V + "liste", f'array = {V}sozler\nvalue = t45_scs\nindex = t45_scsi\nentry_container = "{V}soz_satir"')) + blok("effects", etk) + blok("triggers", tet))))
yaz("interface/t45_secim.gui", blok("guiTypes",
    pencere(V + "etiket_pencere", X0 + SEKME_YER["son"] - 2 * ET_EN - 8, 84, ET_EN, ET_BOY, dugme(V + "etiket", "GFX_t45_irade_etiket", 0, 0, L("et_ip", "§YSiyaset§!\\n\\nSeçim kanununun dosyası: kim ne istiyor, kime ne söz verildi, sandığa kaç gün var.")) + metin(V + "etiket_yazi", ET, 14, 6, ET_EN - 20, "center", "t45_m16"))
    + pencere(V + "pencere", 368, 118, PW, PH, ic)
    + pencere(V + "soz_satir", 0, 0, SOZ_EN, SAT, resim(V + "soz_zemin", "GFX_t45_irade_soz", 0, 0) + metin(V + "soz_ad", "[GetT45ScSozAd]", 0, 2, SOZ_EN, "left", "t45_m16")
              + metin(V + "soz_kim", "[GetT45ScSozKim]", 0, 24, 180, "left", "t45_s16") + metin(V + "soz_hal", "[GetT45ScSozHal]", 170, 24, SOZ_EN - 170, "right", "t45_g16"))))
