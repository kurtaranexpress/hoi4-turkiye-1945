"""Partiler penceresi: üst şeritteki "Partiler" sekmesinden açılır. Her açık parti bir satır: amblem, ad, kuruluş yılı, kurucusu, çizgisi, durumu.

Veri ve açık kalma şartları icerik/partiler.py'den gelir; burada yalnız gösterim vardır. Kurulmamış parti listede durmaz.
Yalnız oyuncunun zaten gördüğü bilgi yazılır: siyaset ekranındaki destek ya da kabaca güç. Gizli gösterge ve yaklaşan olay yazılmaz.
Portre kurucunundur (başkan oyunda değişebilir); fotoğrafı olmayan kurucu için yer boş kalır. Dokular: arac/gorsel/parti_ciz.py.
"""
from dsl import yaz, loc, gir
from icerik.temel import _b, _nb
from icerik.partiler import PARTI, GUC, ACIK_REJIM, gor, _C
from icerik.cubuk import blok, dugme, resim, metin, pencere, yer, SEN, SENARYO
from icerik.arayuz import sekme, SEKME_YER, X0
import parti_ciz
from parti_ciz import ROZET, PW, BAS, SAT

def destek(i): return f"Destek: §Y%[?TUR.t45_pd_{i}|0]§!"   # Türkçe yazım: yüzde işareti önde. Oyun işareti sona koyduğu için değer ayrı değişkende yüzle çarpılır.


CIZGI = {  # tek satırlık, tarihe uygun tarif. Kurgu cemiyetlerinde boş: çizgileri oyunda anlaşılır.
    "chp": "Altı ok: cumhuriyetçi, milliyetçi, halkçı, devletçi, laik, inkılâpçı.",
    "mkp": "Serbest teşebbüs ve liberal iktisat; çok partili dönemin ilk partisi.",
    "dp": "Serbest seçim, liberal iktisat; köylünün ve eşrafın sesi.", "dg": "Serbest seçim, liberal iktisat; köylünün ve eşrafın sesi.",
    "tsp": "Sendikacı, meclis yoluyla sosyalizm.", "tsekp": "Marksist; işçiyi ve köylüyü örgütlemek ister.", "tkp": "Yasa dışı; Moskova çizgisinde komünist.",
    "mp": "Muhafazakâr ve milliyetçi; Demokratları yumuşak bulanlar.", "bd": "İslamcı; Necip Fazıl'ın Büyük Doğu davası.",
    "koylu": "Köycü, muhafazakâr.", "cmp": "Milliyetçi, muhafazakâr; kapatılan Millet Partisi'nin devamı.",
    "vatan": "Kıvılcımlı'nın sosyalist partisi.", "hp": "Demokratlardan kopan liberaller; ispat hakkı.",
    "ap": "Demokrat Parti tabanına seslenir.", "ytp": "Ilımlı, liberal iktisat.", "ckmp": "Cumhuriyetçi Millet Partisi ile Türkiye Köylü Partisi'nin birleşmesi.",
}
KURUCU = {"mp": "Hikmet Bayur, Kenan Öner, Osman Bölükbaşı", "ckmp": "", "chp": "Mustafa Kemal Atatürk"}
SIRA = list(ROZET)  # chp, partiler, ckmp
P = parti_ciz.HEDEF
var_kisi = {k for k in SIRA if (P / f"kisi_{k}.dds").exists()}

# (açık olma şartı, iktidar şartı ya da None, [(şart, durum metni)])
D = {}
for k in SIRA:
    if k == "chp":
        D[k] = (_C, _C + "has_government = neutrality\n" + _nb("t45_cunta"), [(_C + _b("t45_cunta"), "Yönetim askerde. " + destek("neutrality")), (_C + "has_government = neutrality\n", "İktidarda. " + destek("neutrality")), (_C, "Muhalefette. " + destek("neutrality"))])
    elif k == "ckmp":
        a = _b("t45_pt_koylu") + _b("t45_pt_cmp") + ACIK_REJIM + "date > 1958.10.16\n"; D[k] = (a, None, [(a, "Muhalefette. Gücü: küçük")])
    else:
        i = gor.get(k); a = _b(f"t45_pt_{k}") + PARTI[k][2] + ("" if i == "communism" else ACIK_REJIM); ikt = a + _b(f"t45_pa_{k}") + f"has_government = {i}\n" + _nb("t45_cunta") if i else None
        d = [(ikt, f"İktidarda. {destek(i)}"), (a + _b(f"t45_pa_{k}"), f"{'Yönetim askerde.' if i == 'neutrality' else 'Muhalefette.'} {destek(i)}")] if i else []
        D[k] = (a, ikt, d + [(a, f"Muhalefette. Gücü: {GUC[PARTI[k][3]]}")])


def kur(k):
    ku = KURUCU.get(k, PARTI[k][1] if k in PARTI else "")
    yil = {"chp": "1923", "ckmp": "1958"}.get(k, f"[?TUR.t45_py_{k}|0]")
    return f"Kuruluş: {yil}" + (f"   {'Kurucuları' if ',' in ku else 'Kurucusu'}: {ku}" if ku else "")


def secim(ad, satir):
    s = [f"text = {{\n\ttrigger = {{\n\t\tcheck_variable = {{ t45_pi = {n} }}\n" + (gir(k, 2) + "\n" if k else "") + f"\t}}\n\tlocalization_key = {a}\n}}" for n, k, a in satir]
    return f"defined_text = {{\n\tname = {ad}\n" + gir("\n".join(s)) + "\n}\n"


ad, kurulus, cizgi, durum, logo, kisi = [], [], [], [], [], []
loc("t45_pr_bos", "")
for n, k in enumerate(SIRA, 1):
    tam = {"chp": "Cumhuriyet Halk Partisi", "ckmp": "Cumhuriyetçi Köylü Millet Partisi"}.get(k) or PARTI[k][0]
    ad.append((n, "", loc(f"t45_pr_ad_{k}", tam))); kurulus.append((n, "", loc(f"t45_pr_kur_{k}", kur(k))))
    cizgi.append((n, "", loc(f"t45_pr_cizgi_{k}", CIZGI[k]) if k in CIZGI else "t45_pr_bos"))
    for j, (kosul, m) in enumerate(D[k][2]): durum.append((n, kosul, loc(f"t45_pr_durum_{k}_{j}", m)))
    logo.append((n, "", loc(f"t45_pr_logo_{k}", f"GFX_t45_parti_logo_{k}"))); kisi.append((n, "", loc(f"t45_pr_kisi_{k}", f"GFX_t45_parti_kisi_{k}" if k in var_kisi else "GFX_t45_bos")))
yaz("common/scripted_localisation/t45_parti_pencere.txt", secim("GetT45PrAd", ad) + secim("GetT45PrKur", kurulus) + secim("GetT45PrCizgi", cizgi) + secim("GetT45PrDurum", durum) + secim("GetT45PrLogo", logo) + secim("GetT45PrKisi", kisi))

doldur = "clear_array = t45_pr\n" + "".join(f"set_variable = {{ t45_pd_{i} = party_popularity@{i} }}\nmultiply_variable = {{ t45_pd_{i} = 100 }}\n" for i in ("neutrality", "democratic", "communism", "fascism")) + "".join(f"if = {{\n\tlimit = {{\n{gir(D[k][0], 2)}\n\t}}\n\tadd_to_array = {{ t45_pr = {n} }}\n}}\n" for n, k in enumerate(SIRA, 1))
yaz("common/scripted_effects/t45_parti_pencere.txt", blok("t45_pr_doldur", doldur))
yaz("common/on_actions/t45_parti_pencere.txt", blok("on_actions", blok("on_daily_TUR", blok("effect", f"if = {{\n\tlimit = {{\n\t\t{SENARYO}\n\t\thas_country_flag = t45_pr_acik\n\t}}\n\tt45_pr_doldur = yes\n}}"))))
ac = "if = {\n\tlimit = { has_country_flag = t45_pr_acik }\n\tclr_country_flag = t45_pr_acik\n\telse = {\n\t\tset_country_flag = t45_pr_acik\n\t\tclr_country_flag = t45_kb_acik\n\t\tclr_country_flag = t45_cb_pano\n\t\tclr_country_flag = t45_di_acik\n\t\tt45_pr_doldur = yes\n\t}\n}"
iktidar = blok("OR", "".join(blok("AND", f"check_variable = {{ t45_pi = {n} }}\n" + D[k][1]) for n, k in enumerate(SIRA, 1) if D[k][1]))
loc("t45_pr_dugme_ipucu", "§YPartiler§!\\n\\nMemlekette bugün açık olan partiler: kim kurdu, neyi savunuyor, ne kadar güçlü.")
yaz("common/scripted_guis/t45_parti_pencere.txt", blok("scripted_gui",
    blok("t45_pr_dugme_gui", 'context_type = player_context\nwindow_name = "t45_pr_dugme_pencere"\nparent_window_token = top_bar\n' + blok("visible", SEN) + blok("effects", blok("t45_pr_dugme_click", ac)))
    + blok("t45_pr_gui", 'context_type = player_context\nwindow_name = "t45_pr_pencere"\nparent_window_token = top_bar\n' + blok("visible", SEN + "has_country_flag = t45_pr_acik")
           + blok("dynamic_lists", blok("t45_pr_liste", 'array = t45_pr\nvalue = t45_pi\nindex = t45_pii\nentry_container = "t45_pr_satir"'))
           + blok("properties", blok("t45_pr_logo", 'image = "[GetT45PrLogo]"') + blok("t45_pr_kisi", 'image = "[GetT45PrKisi]"'))
           + blok("effects", blok("t45_pr_kapat_click", "clr_country_flag = t45_pr_acik"))
           + blok("triggers", blok("t45_pr_iktidar_visible", iktidar)))))
kesik = lambda s, n=1: s.replace("orientation = UPPER_LEFT", "orientation = UPPER_LEFT\nclipping = no", n)
yaz("interface/t45_parti_pencere.gui", blok("guiTypes",
    pencere("t45_pr_dugme_pencere", X0 + SEKME_YER["partiler"], 36 + sekme.Y, 84, sekme.YUK, dugme("t45_pr_dugme", "GFX_t45_sekme_partiler", 0, 0, "t45_pr_dugme_ipucu"))
    + kesik(pencere("t45_pr_pencere", 368, 100, PW, BAS, resim("t45_pr_zemin", "GFX_t45_parti_pencere", 0, 0).replace("alwaystransparent = yes", "alwaystransparent = no")
                    + dugme("t45_pr_kapat", "GFX_t45_kabine_kapat", PW - 56, 34, "CLOSE")
                    + blok("gridboxtype", f'name = "t45_pr_liste"\n{yer(0, BAS)}size = {{ width = {PW} height = {SAT * 10} }}\nslotsize = {{ width = {PW} height = {SAT} }}\nmax_slots_horizontal = 1\nadd_horizontal = no\nformat = "UPPER_LEFT"')))
    + kesik(pencere("t45_pr_satir", 0, 0, PW, SAT, resim("t45_pr_satir_zemin", "GFX_t45_parti_satir", 0, 0).replace("alwaystransparent = yes", "alwaystransparent = no")
                    + resim("t45_pr_iktidar", "GFX_t45_parti_iktidar", 14, 6) + resim("t45_pr_logo", "GFX_t45_parti_logo_chp", 30, 4)
                    + metin("t45_pr_ad", "[GetT45PrAd]", 100, 2, 400, "left", "t45_m18") + metin("t45_pr_durum", "[GetT45PrDurum]", 440, 4, 260, "right", "t45_g16")
                    + metin("t45_pr_kur", "[GetT45PrKur]", 100, 22, 600, "left", "t45_m16") + metin("t45_pr_cizgi", "[GetT45PrCizgi]", 100, 40, 600, "left", "t45_s16")
                    + resim("t45_pr_kisi", "GFX_t45_bos", 716, 4).replace("alwaystransparent = yes", "scale = 0.44\nalwaystransparent = yes")))))
def sprite(a): return blok("spriteType", f'name = "GFX_t45_parti_{a}"\ntexturefile = "gfx/interface/parti/t45/{a}.dds"')
yaz("interface/t45_parti_pencere.gfx", blok("spriteTypes", "".join(sprite(f.stem) for f in sorted(P.glob("*.dds")))))
