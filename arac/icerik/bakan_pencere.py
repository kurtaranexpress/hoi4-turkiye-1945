"""Bakanlar Kurulu penceresinin iş sayfası. Kurallar icerik/bakanlar.py'de, dokular arac/gorsel/bakan_ciz.py'de.
Koltuk kartlarının altında iki sayfa vardır: bakanın işi (burası) ve adaylar (icerik/kabine.py). Aradaki düğme t45_mk_aday bayrağını çevirir.
Sayfa yalnız t45_mk_g_* değişkenlerini okur; onları t45_mk_gor seçili koltuğa göre doldurur."""
from dsl import yaz, loc, gir
from icerik.temel import _b, _nb
from icerik.dert import vu, va
from icerik.cubuk import blok, dugme, resim, metin, pencere, SEN
from icerik.koltuk import KOLTUK, ADAY, ACIK
from icerik.bakanlar import V, S, YON, DOS, EMIR, YON_BEDEL, es, degil, veya, ve, uyum, yazi, ay_yazi
from bakan_ciz import PW, PH, UST, Y_YON, YON_EN, YON_ARA, Y_DOS, Y_KARAR, KAR_EN, HEDEF

SL = []
def secim(ad, satir):
    """satir: (koşul, metin anahtarı); koşulsuz sonuncu yoksa boş."""
    if satir[-1][0]: satir = [*satir, ("", "t45_kb_bos")]
    SL.append(blok("defined_text", f"name = GetT45Mk{ad}\n" + "".join(blok("text", (blok("trigger", k) if k else "") + f"localization_key = {a}") for k, a in satir))); return f"[GetT45Mk{ad}]"
L = lambda k, m: loc(V + "p_" + k, m)
def gm(t): return t.replace("maxHeight = 22", "maxHeight = 84")
SEC = lambda i: es("t45_kb_sec", i)
G = V + "g_"
KODLAR = [(10 * i + a[0], s, a) for i, s in enumerate(S, 1) for a in ADAY[s]]
ic = resim("t45_mk_sayfa", "GFX_t45_bakan_sayfa", 0, 0).replace("alwaystransparent = yes", "alwaystransparent = no")
ic += metin("t45_mk_ad", secim("Ad", [(es(G + "kod", k), f"t45_kb_ad_{k}") for k, _, _ in KODLAR] + [("", L("bos", "Koltuk boş, işler vekâletle yürüyor"))]), 30, 6, 480, "left", "t45_m24")
ic += metin("t45_mk_ara", secim("Ara", [(es(G + "kod", 0), "t45_kb_bos"), (vu(G + "ara", 70), L("a4", "Aranız: §Gsözünden çıkmaz§!")), (vu(G + "ara", 45), L("a3", "Aranız: iyi")), (vu(G + "ara", 30), L("a2", "Aranız: §Ymesafeli§!")), ("", L("a1", "Aranız: §Rkopmak üzere§!"))]), 510, 8, 260, "right", "t45_g16")
ic += metin("t45_mk_guc", secim("Guc", [(es(G + "kod", k), f"t45_kb_guc_{k}") for k, _, _ in KODLAR]), 30, 30, 740, "left", "t45_m16") + metin("t45_mk_zaaf", secim("Zaaf", [(es(G + "kod", k), f"t45_kb_zaaf_{k}") for k, _, _ in KODLAR]), 30, 50, 740, "left", "t45_m16")
tet, etk = "", ""
U = [L("u0", "§Rayak sürür§!"), L("u1", "görevini yapar"), L("u2", "§Gcanla başla yürütür§!")]
for j in (1, 2, 3):
    x = 30 + (j - 1) * (YON_EN + YON_ARA)
    ad = secim(f"Yon{j}", [(SEC(i), L(f"y_{s}_{j}", YON[s][j - 1][0])) for i, s in enumerate(S, 1)])
    ip = secim(f"YonIp{j}", [(SEC(i), L(f"yi_{s}_{j}", f"§Y{YON[s][j - 1][0]}§!\\n\\n{YON[s][j - 1][1]}\\n\\n{ay_yazi(YON[s][j - 1][2])}\\n\\nİş dolunca ülkede bir eser bırakır.\\n\\n§gÖncelik vermek {YON_BEDEL} siyasi güç. Sen vermezsen bakan kendi seçer, yarı hızla yürütür. Yarım kalan iş silinmez.§!")) for i, s in enumerate(S, 1)])
    ic += dugme(f"t45_mk_yon_{j}", "GFX_t45_bakan_yon", x, Y_YON, L(f"yip{j}", ip)) + metin(f"t45_mk_yon_y_{j}", ad, x, Y_YON + 7, YON_EN, "center", "t45_m16") + resim(f"t45_mk_yon_s_{j}", "GFX_t45_bakan_secili", x, Y_YON + 33)
    ic += metin(f"t45_mk_yon_u_{j}", secim(f"Uyum{j}", [(es(G + "kod", 0), "t45_kb_bos"), *((es(f"{G}u{j}", n), U[n]) for n in (0, 1, 2))]), x, Y_YON + 38, YON_EN, "center", "t45_s16")
    tet += blok(f"t45_mk_yon_s_{j}_visible", es(G + "yon", j))
    tet += blok(f"t45_mk_yon_{j}_click_enabled", blok("custom_trigger_tooltip", f"tooltip = {L('t_ayni', 'Öncelik şu an bu olmamalı')}\n" + veya(degil(es(G + "yon", j)), *(ve(SEC(i), _nb(f"{V}ben_{s}")) for i, s in enumerate(S, 1)))) + blok("custom_trigger_tooltip", f"tooltip = {L('t_dolu', 'Koltuk boş olmamalı')}\n" + vu(G + "kod", 1))
                + blok("custom_trigger_tooltip", f"tooltip = {L('t_bek', 'Bu bakanın önceliği son 90 günde değişmemiş olmalı')}\n" + degil(veya(*(ve(SEC(i), _b(f"{V}yb_{s}")) for i, s in enumerate(S, 1))))) + blok("custom_trigger_tooltip", f"tooltip = {L('t_pp', f'En az {YON_BEDEL} siyasi güç')}\nhas_political_power > {YON_BEDEL - 0.01}"))
    etk += blok(f"t45_mk_yon_{j}_click", blok("hidden_effect", f"{V}yon_ver_{j} = yes"))
# ilerleme: on kutu
Y_IL = Y_YON + 62
ic += metin("t45_mk_il_y", secim("Il", [(es(G + "yon", 0), L("il0", "Öncelik verilmedi, kendi seçip ağır yürütür.")), (vu(G + "il", 100), L("il2", "Bu iş §Gbitti§!, günlük yararı sürüyor.")), (veya(*(ve(SEC(i), _nb(f"{V}ben_{s}")) for i, s in enumerate(S, 1))), L("il3", f"Kendi seçti, ağır yürüyor: %[?{G}il|0]")), ("", L("il1", f"Bu işte alınan yol: %[?{G}il|0]"))]), 30, Y_IL, 360, "left", "t45_m16")
for n in range(1, 11):
    ic += resim(f"t45_mk_kb_{n}", "GFX_t45_bakan_bos", 600 + 17 * (n - 1), Y_IL + 7) + resim(f"t45_mk_kd_{n}", "GFX_t45_bakan_dolu", 600 + 17 * (n - 1), Y_IL + 7)
    tet += blok(f"t45_mk_kd_{n}_visible", vu(G + "il", 10 * n))
# dosya
DD = lambda d: es(G + "dos", d[0])
MASA, KUCUK = [d for d in DOS if not d[10]], [d for d in DOS if d[10]]
SD = lambda d, q=0: va(G + "dos", 1) + es(G + "son", d[0]) + (es(G + "sonq", q) if q else "")   # masa boşsa bakanın kendi kapattığı son iş
ic += metin("t45_mk_d_bas", secim("DBas", [(DD(d), L(f"d{d[0]}_b", d[3])) for d in MASA] + [(SD(d), L(f"d{d[0]}_b", "Kendi kapattı: " + d[3])) for d in KUCUK] + [("", L("d_yok", "Masasında senin sözünü bekleyen iş yok."))]), 30, Y_DOS + 22, 540, "left", "t45_m18")
ic += metin("t45_mk_d_gun", secim("DGun", [(va(G + "dos", 1), "t45_kb_bos"), (va(G + "gun", 11), L("g1", f"§R[?{G}gun|0] gün içinde karar ver§!")), ("", L("g2", f"[?{G}gun|0] gün içinde karar ver"))]), 470, Y_DOS + 22, 300, "right", "t45_g16")
ic += gm(metin("t45_mk_d_met", secim("DMet", [(DD(d), L(f"d{d[0]}_m", d[4])) for d in MASA] + [(SD(d, q), L(f"d{d[0]}_m{q}", f"{d[4]}\\n§YKararı: {d[4 + q][0]}.§! {d[4 + q][2]}")) for d in KUCUK for q in (1, 2)]), 30, Y_DOS + 46, 740, "left", "t45_m16"))
# dosyanın tarafı olan öteki bakan; masa boşsa kapanan işin etkisi
ic += metin("t45_mk_d_taraf", secim("Taraf", [(DD(d) + vu(f"t45_kl_{d[9][0]}", 1), L(f"d{d[0]}_t", f"§Y{KOLTUK[d[9][0]][0]}§!, [GetT45MkAd_{d[9][0]}] de söz istiyor: “{d[4 + d[9][1]][0]}.”")) for d in MASA if d[9]]), 30, Y_KARAR - 26, 740, "left", "t45_m16")
ic += metin("t45_mk_d_sonuc", secim("Sonuc", [(SD(d, q) + es(G + "sony", y), L(f"d{d[0]}_s{q}{y}", ("Aranız açık, işi yarım bıraktı. " if y else "") + "Sonucu: " + yazi(d[4 + q][1], bool(y)).replace("\\n", ", "))) for d in KUCUK for q in (1, 2) for y in (0, 1)]), 30, Y_KARAR + 7, 740, "left", "t45_m16")
for q, x in ((1, 30), (2, 408)):
    ist, bos = es(G + "egi", q), es(G + "egi", 0)
    ic += dugme(f"t45_mk_k_{q}", "GFX_t45_bakan_karar", x, Y_KARAR, L(f"kip{q}", secim(f"KIp{q}", [(DD(d), L(f"d{d[0]}_i{q}", f"§Y{d[4 + q][0]}§!\\n\\nTam yapılırsa:\\n{yazi(d[4 + q][1])}\\n\\n§gYarım kalırsa yararın yarısı gelir, bedeli aynı kalır.§!")) for d in MASA])))
    ic += metin(f"t45_mk_ky_{q}", secim(f"K{q}", [(DD(d), L(f"d{d[0]}_k{q}", d[4 + q][0])) for d in MASA]), x, Y_KARAR + 7, KAR_EN, "center", "t45_m16")
    ic += metin(f"t45_mk_ka_{q}", secim(f"KAlt{q}", [(va(G + "dos", 1), "t45_kb_bos"), (bos, L("k_bos", "Koltuk boş: bedelsiz, iş yarım kalır.")), (ist, L("k_ist", "§GBakan da bunu istiyor:§! bedelsiz, tam.")), (vu(G + "ara", 70), L("k_soz", f"Bakan istemiyor: {EMIR} siyasi güç, yine de tam.")), ("", L("k_zor", f"§RBakan istemiyor:§! {EMIR} siyasi güç, yarım, aranız açılır."))]), x, Y_KARAR + 35, KAR_EN, "center", "t45_g16")
    for e in (f"t45_mk_k_{q}", f"t45_mk_ky_{q}"): tet += blok(e + "_visible", vu(G + "dos", 1))
    tet += blok(f"t45_mk_k_{q}_click_enabled", blok("custom_trigger_tooltip", f"tooltip = {L('t_emir', f'Bakanın istemediği iş için en az {EMIR} siyasi güç')}\n" + veya(ist, bos, f"has_political_power > {EMIR - 0.01}\n")))
    etk += blok(f"t45_mk_k_{q}_click", blok("hidden_effect", f"{V}bas_{q} = yes"))
yaz("common/scripted_guis/t45_bakan.txt", blok("scripted_gui", blok("t45_mk_gui", 'context_type = player_context\nwindow_name = "t45_mk_pencere"\nparent_window_token = top_bar\n' + blok("visible", SEN + _b("t45_kb_acik") + _nb(V + "aday") + _b(V + "kuruldu") + ACIK) + blok("effects", etk) + blok("triggers", tet))))
yaz("interface/t45_bakan.gui", blok("guiTypes", pencere("t45_mk_pencere", 368, 132 + UST, PW, PH, ic)))
def sprite(a, d): return blok("spriteType", f'name = "GFX_t45_bakan_{a}"\ntexturefile = "gfx/interface/bakan/t45/{a}.dds"' + ('\neffectFile = "gfx/FX/buttonstate.lua"' if d else ""))
yaz("interface/t45_bakan.gfx", blok("spriteTypes", "".join(sprite(f.stem, f.stem in ("yon", "karar", "gecis")) for f in sorted(HEDEF.glob("*.dds")))))

# Aday satırında: masadaki dosya varsa adayın ne yapacağı, yoksa yürüyen önceliğe yatkınlığı
ka = lambda ks: veya(*(f"check_variable = {{ t45_ka = {k} }}\n" for k in ks))
eg = []
for d in MASA:
    i = S.index(d[1]) + 1; A = [10 * i + n for n in d[7]]
    for q, ks in ((1, A), (2, [10 * i + a[0] for a in ADAY[d[1]] if 10 * i + a[0] not in A])):
        if ks: eg.append((DD(d) + ka(ks), L(f"d{d[0]}_e{q}", f"Dosyada: {d[4 + q][0]}")))
for i, s in enumerate(S, 1):
    for j in (1, 2, 3):
        for n in (0, 1, 2):
            ks = [10 * i + a[0] for a in ADAY[s] if uyum(s, j, a[0]) == n]
            if ks: eg.append((SEC(i) + es(G + "yon", j) + ka(ks), L(f"e_{n}", "Bugünkü önceliği " + ("§Rayak sürür§!", "görev bilip yapar", "§Gcanla başla yürütür§!")[n])))
EGILIM = secim("Egilim", eg)
GECIS = secim("Gecis", [(_b(V + "aday"), L("gec1", "Bakanın işine dön")), ("", L("gec0", "Başka aday ara"))])
BASLIK = secim("Baslik", [(_b(V + "aday"), "t45_kb_adaylar"), ("", L("isi", "[GetT45KbKoltuk]: kim, ne yapıyor"))])
yaz("common/scripted_localisation/t45_bakan.txt", "".join(SL))
