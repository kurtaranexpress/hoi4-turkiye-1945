"""Siyaset penceresi: toprak kanunu dosyasının kuvvetleri, söz defteri, durumu ve dört düğmesi. Kurallar icerik/irade.py'de.

Dosya açıkken şeridin altında küçük bir etiket durur (oylamaya kalan gün orada da yazar); pencere ondan açılır. Dosya kapanınca ikisi de kalkar.
Yalnız oyuncunun bilebileceği şey yazılır: görünen tutum (haber bozuksa o da yanılır), verilen söz, kalan gün. Gizli hamleler yazılmaz. Dokular: arac/gorsel/irade_ciz.py."""
from dsl import yaz, loc, gir
from icerik.temel import _b, _nb
from icerik.dert import vu, va
from icerik.cubuk import blok, dugme, resim, metin, pencere, yer, SEN
from icerik.arayuz import SEKME_YER, X0
from icerik.irade import V, AK, A_, SOZ, SEB, DUGME, SL, METIN, es, secim, GECTI, bitir
from icerik.sahip import SATIR, GORUNUR
from irade_ciz import PW, PH, Y_AK, SAT, Y_DOSYA, Y_DUGME, X_SOZ, SOZ_EN, DUG_EN, DUG_BOY, DUG_ARA, ET_EN, ET_BOY, KISI, HEDEF

L = lambda k, m: loc("t45_ir_p_" + k, m)
TAVIR = [(50, "ark", "§Garkanda§!"), (18, "egi", "§Geğilimli§!"), (-18, "kar", "kararsız"), (-50, "kay", "§Ymesafeli§!"), (-72, "kars", "§Riçten karşı§!"), (None, "sert", "§Raçıktan karşı§!")]
ic = resim("t45_ir_zemin", "GFX_t45_irade_pencere", 0, 0).replace("alwaystransparent = yes", "alwaystransparent = no") + dugme("t45_ir_kapat", "GFX_t45_kabine_kapat", PW - 56, 34, "CLOSE")
DURUM = secim("Durum", [(es("asama", 4), L("d4", "İcraat raporu okundu, dosya kapandı.")), (es("asama", 3), L("d3", "Kanun yürürlükte. Rapor Haziran 1947'de.")), (es("asama", 2), L("d2", "Tasarı gündemde değil.")),
                        (vu(V + "gun", 1), L("d1", f"Son oylamaya §Y[?{V}gun|0]§! gün.")), ("", L("d0", "Takvim bekliyor."))])
ic += metin("t45_ir_ad", L("ad", "Çiftçiyi Topraklandırma Kanunu"), 250, 34, 480, "right", "t45_m18") + metin("t45_ir_durum", DURUM, 250, 58, 480, "right", "t45_g16")
for i, a in enumerate(A_[:KISI]):
    y = Y_AK + i * SAT
    tavir = secim("T" + a, [(vu(f"{V}g_{a}", n) if n is not None else "", L("tv_" + k, m)) for n, k, m in TAVIR], bos=False)
    sebep = secim("N" + a, [(es("n_" + a, j), L(f"sb{j}", m)) for j, m in enumerate(SEB) if j] + [("", L("kim_" + a, AK[a][1]))], bos=False)
    ic += metin("t45_ir_ad_" + a, L("ad_" + a, AK[a][0]), 30, y + 2, 250, "left", "t45_m18") + metin("t45_ir_tv_" + a, tavir, 270, y + 4, 142, "right", "t45_g16") + metin("t45_ir_sb_" + a, sebep, 30, y + 24, 384, "left", "t45_s16")
KAPSAM = secim("Metin", [(es("kapsam", 3), L("k3", "Metin: on yedinci madde duruyor; işleyenin sürdüğü tarla ona verilebilir.")), (es("kapsam", 2), L("k2", "Metin: on yedinci madde var, sahibine kalan pay büyütüldü.")), ("", L("k1", "Metin: on yedinci madde yok; hazine toprağı ve en büyük çiftlikler."))], bos=False)
TAH = secim("Tahmin", [(es("asama", 4), L("t_son", "Bu dosyada yapılacak iş kalmadı.")), (es("asama", 3) + _nb("t45_toprak_ciddi") + _nb(V + "mudur") + va(V + "defter", 12), L("s0", "Saha: valiliklerden gelen kayda değer bir haber yok.")), (es("asama", 3) + va(V + "defter", 12), L("s1", "Saha: hazırlık sürüyor, ölçülen köy az.")), (es("asama", 3) + va(V + "defter", 40), L("s2", "Saha: raporlara göre dağıtım başladı.")), (es("asama", 3) + va(V + "defter", 70), L("s3", "Saha: raporlara göre iş yolunda.")), (es("asama", 3), L("s4", "Saha: raporlara göre sona yaklaşıldı.")),
                       (vu(V + "tahmin", 352), L("t3", "Oylama günü: §Gsalon dolu olur§!.")), (vu(V + "tahmin", 310), L("t2", "Oylama günü: geçer, §Yeleştirenler gelmez§!.")), ("", L("t1", "Oylama günü: §Rgrup bu hâliyle gündeme almak istemez§!."))], bos=False)
HAB = secim("Haber", [(vu(V + "bilgi", 60), L("h3", "Gelen haber: açık ve birbirini tutuyor.")), (vu(V + "bilgi", 38), L("h2", "Gelen haber: kimi yerde eksik.")), ("", L("h1", "Gelen haber: §Rherkes memnun yazıyor§!."))], bos=False)
SOZD = secim("Itibar", [(vu(V + "itibar", 70), L("i4", "Sözün: §Gsenet sayılıyor§!.")), (vu(V + "itibar", 48), L("i3", "Sözün: dinleniyor.")), (vu(V + "itibar", 30), L("i2", "Sözün: §Ytartılıyor§!.")), ("", L("i1", "Sözün: §Rgeçmiyor§!."))], bos=False)
HAK = secim("Hak", [(va(V + "asama", 3), L("m1", f"Müdahale: [?{V}hamle|0] / 4")), (es("asama", 3), L("m2", f"Sahada müdahale: [?{V}shamle|0] / 4"))])
ic += metin("t45_ir_kapsam_y", KAPSAM, 30, Y_DOSYA + 26, 740, "left", "t45_m16") + metin("t45_ir_tahmin_y", TAH, 30, Y_DOSYA + 48, 520, "left", "t45_m16") + metin("t45_ir_hak_y", HAK, 560, Y_DOSYA + 48, 210, "right", "t45_s16")
ic += metin("t45_ir_haber_y", HAB, 30, Y_DOSYA + 70, 420, "left", "t45_m16") + metin("t45_ir_itibar_y", SOZD, 440, Y_DOSYA + 70, 330, "right", "t45_g16")
bitir()
YERI = {"taviz": 0, "para": 1, "disiplin": 2, "gundem": 2, "komisyon": 3, "kredi": 0, "heyet": 1, "teftis": 2, "tahvil": 3}
KAP = f"clr_country_flag = {V}acik\n"
etk, tet = blok("t45_ir_kapat_click", KAP), ""
for a, (ad, gor, kos, _, ip) in DUGME.items():
    x, y = (X_SOZ + SOZ_EN - DUG_EN, Y_AK + SAT * 6 - DUG_BOY - 2) if a == "masa" else (30 + YERI[a] * (DUG_EN + DUG_ARA), Y_DUGME)
    ic += dugme("t45_ir_dg_" + a, "GFX_t45_irade_dugme", x, y, L("ip_" + a, f"§Y{ad}§!\\n\\n{ip}")) + metin("t45_ir_dy_" + a, L("dg_" + a, ad), x, y + 8, DUG_EN, "center", "t45_m16")
    etk += blok(f"t45_ir_dg_{a}_click", KAP + blok("hidden_effect", f"{V}bas_{a} = yes"))
    tet += blok(f"t45_ir_dg_{a}_visible", gor) + blok(f"t45_ir_dy_{a}_visible", gor) + blok(f"t45_ir_dg_{a}_click_enabled", f"{V}dg_{a} = yes")
# Toprak sahiplerinin süren karşılığı: söz defterinin altı
karsi = "".join(secim(f"Kars{i}", [(k, L(f"kars{i}{j}", m + "\\n")) for j, (k, m) in enumerate(s)]) for i, s in enumerate(SATIR))
Y_KAR = Y_AK + SAT * 3 + 2
ic += metin("t45_ir_kars_ad", L("kars_ad", "Toprak sahiplerinin karşılığı"), X_SOZ, Y_KAR, SOZ_EN, "left", "t45_m18") + metin("t45_ir_kars", karsi, X_SOZ, Y_KAR + 20, SOZ_EN, "left", "t45_m16").replace("maxHeight = 22", "maxHeight = 84")
tet += blok("t45_ir_kars_ad_visible", GORUNUR) + blok("t45_ir_kars_visible", GORUNUR)
# Söz satırları
R_SOZ = lambda f: secim(f, [(f"check_variable = {{ t45_irs = {i} }}\n", k) for i, k in ((i, {"SozAd": f"t45_ir_soz_{i}", "SozKim": L("ad_" + SOZ[i][0], AK[SOZ[i][0]][0])}[f]) for i in SOZ)])
R_SOZ("SozAd"), R_SOZ("SozKim")
hal = []
for i in SOZ:
    b = f"check_variable = {{ t45_irs = {i} }}\n"
    hal += [(b + es(f"z{i}", 1), L(f"sg{i}", f"§Y[?TUR.{V}zg{i}|0]§! gün")), (b + es(f"z{i}", 2), L("s_tut", "§Gyerine getirildi§!")), (b + es(f"z{i}", 3), L("s_boz", "§Rtutulmadı§!"))]
SOZ_HAL = secim("SozHal", hal)
ic += metin("t45_ir_sozyok", L("sozyok", "Verilmiş söz yok."), X_SOZ, Y_AK + 4, SOZ_EN, "left", "t45_s16")
tet += blok("t45_ir_sozyok_visible", f"check_variable = {{ {V}sozler^num < 1 }}")
ic += blok("gridboxtype", f'name = "t45_ir_liste"\n{yer(X_SOZ, Y_AK)}size = {{ width = {SOZ_EN} height = {SAT * 6} }}\nslotsize = {{ width = {SOZ_EN} height = {SAT} }}\nmax_slots_horizontal = 1\nadd_horizontal = no\nformat = "UPPER_LEFT"')
ACIKKEN = SEN + _b(V + "basladi") + va(V + "asama", 5)
ET = secim("Etiket", [(es("asama", 4), L("e4", "Toprak kanunu: rapor okundu")), (es("asama", 3), L("e3", "Toprak kanunu: yürürlükte")), (es("asama", 2), L("e2", "Toprak kanunu: bekliyor")), (vu(V + "gun", 1), L("e1", f"Toprak kanunu: oylamaya [?{V}gun|0] gün")), ("", L("e0", "Toprak kanunu"))], bos=False)
yaz("common/scripted_localisation/t45_irade.txt", "".join(SL) + "\n".join(METIN) + "\n")
AC = f"if = {{\n\tlimit = {{ has_country_flag = {V}acik }}\n\t{KAP.strip()}\n\telse = {{\n\t\tset_country_flag = {V}acik\n" + "".join(f"\t\tclr_country_flag = {f}\n" for f in ("t45_kb_acik", "t45_pr_acik", "t45_di_acik", "t45_cb_pano", "t45_sc_acik")) + "\t\tt45_ir_gor = yes\n\t}\n}"
yaz("common/scripted_guis/t45_irade.txt", blok("scripted_gui",
    blok("t45_ir_etiket_gui", 'context_type = player_context\nwindow_name = "t45_ir_etiket_pencere"\nparent_window_token = top_bar\n' + blok("visible", ACIKKEN) + blok("effects", blok("t45_ir_etiket_click", AC)))
    + blok("t45_ir_gui", 'context_type = player_context\nwindow_name = "t45_ir_pencere"\nparent_window_token = top_bar\n' + blok("visible", ACIKKEN + _b(V + "acik") + "".join(_nb(f) for f in ("t45_kb_acik", "t45_pr_acik", "t45_di_acik")))
           + blok("dynamic_lists", blok("t45_ir_liste", f'array = {V}sozler\nvalue = t45_irs\nindex = t45_irsi\nentry_container = "t45_ir_soz_satir"')) + blok("effects", etk) + blok("triggers", tet))))
yaz("interface/t45_irade.gui", blok("guiTypes",
    pencere("t45_ir_etiket_pencere", X0 + SEKME_YER["son"] - ET_EN, 84, ET_EN, ET_BOY, dugme("t45_ir_etiket", "GFX_t45_irade_etiket", 0, 0, L("et_ip", "§YSiyaset§!\\n\\nKanunun dosyası: kim nerede duruyor, kime ne söz verildi, oylamaya kaç gün var.")) + metin("t45_ir_etiket_yazi", ET, 14, 6, ET_EN - 20, "center", "t45_m16"))
    + pencere("t45_ir_pencere", 368, 118, PW, PH, ic)
    + pencere("t45_ir_soz_satir", 0, 0, SOZ_EN, SAT, resim("t45_ir_soz_zemin", "GFX_t45_irade_soz", 0, 0) + metin("t45_ir_soz_ad", "[GetT45IrSozAd]", 0, 2, SOZ_EN, "left", "t45_m16")
              + metin("t45_ir_soz_kim", "[GetT45IrSozKim]", 0, 24, 220, "left", "t45_s16") + metin("t45_ir_soz_hal", "[GetT45IrSozHal]", 200, 24, SOZ_EN - 200, "right", "t45_g16"))))
def sprite(a, dug): return blok("spriteType", f'name = "GFX_t45_irade_{a}"\ntexturefile = "gfx/interface/irade/t45/{a}.dds"' + ('\neffectFile = "gfx/FX/buttonstate.lua"' if dug else ""))
yaz("interface/t45_irade.gfx", blok("spriteTypes", "".join(sprite(f.stem, f.stem in ("dugme", "etiket")) for f in sorted(HEDEF.glob("*.dds")))))
