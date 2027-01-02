"""Üst gösterge çubuğu: üst çubuğun altında simge ve sayıdan oluşan kutular.

Düzen Millennium Dawn'ın gösterge çubuğuna benzer, kod ve simgeler burada yazıldı. Görünen kutular t45_cubuk dizisindedir; dizi
bayraklardan kurulur, bu yüzden eski kayıtlarda da bir gün içinde kendiliğinden gelir. Gizli göstergeler (t45_subay, t45_pasa) buraya eklenmez.
"""
from dsl import yaz, loc, gir

YOLLAR = "aydinlanma demokrat mukaddes turan sosyalist devlet demirag enver hanedan karabekir senato".split()
YOLDA = "OR = {\n" + "\n".join(f"\thas_country_flag = t45_yol_{y}" for y in YOLLAR) + "\n}\nNOT = { has_country_flag = t45_utopya }\n"
# (ad, değişken, yüksekse kötü mü: True/False/None, sarı eşiği, üst eşik, koşul, açıklama)
GOSTERGELER = [
    ("Sovyet Baskısı", "t45_soviet", True, 45, 65, "NOT = { has_country_flag = t45_talep_kapandi }\n", "Moskova'nın Boğazlar ve Kars üzerindeki ağırlığı. Yükseldikçe millet savaşa hazırlanır, hükümetin siyasi gücü erir. 45, 65 ve 85 sınırda yeni bir basamaktır.\\n\\nBatı'nın Güveni 50'yi aşınca Moskova temkinli davranır."),
    ("Batı'nın Güveni", "t45_west", False, 25, 50, "", "Londra ve Washington'un sana ne kadar inandığı. Yardımın, kredinin ve ittifakın kapısı buradan açılır; Moskova da bu sayıya bakar."),
    ("Geçim Sıkıntısı", "t45_hard", True, 45, 70, "", "Ekmeğin, bezin ve kiranın ağırlığı. 30'un altı istikrar ve siyasi güç kazandırır, üstü ikisini de yer. 70'ten sonra çarşı, 85'ten sonra fabrika karışır."),
    ("Kurumlar", "t45_kurum", False, 42, 60, "", "Mahkeme, üniversite, sendika, basın, memur. Yavaş büyür. Serbest seçimi taşımak için 42, çoğulculuğu taşımak için 60 gerekir; hürriyet kurumlardan hızlı açılırsa içi boş kalır."),
    ("Dış Borç", "t45_borc", True, 50, 78, "", "Fabrikanın ve yolun parası bir yerden geliyor. 50'den sonra pahalılık getirir, 78'de alacaklı kapıyı çalar."),
    ("Kültürel Ağırlık", "t45_itibar", False, 25, 45, "", "Kitabın, sahnenin, kazının ve üniversitenin dışarıdaki sesi. Dünyadaki yerini fabrikayla birlikte bu belirler."),
    ("Doğu'nun Kırgınlığı", "t45_dogu", True, 40, 70, "", "Devletle Doğu arasındaki mesafe. Yükselirse istikrarı, üretimi ve askere alımı vurur. Sürgünün dönüşü, hastane ve işleyen mahkeme düşürür."),
    ("Azınlıkların Güvensizliği", "t45_azinlik", True, 40, 70, "", "Kâğıttaki eşitlikle defterdeki ayrı sütun arasındaki fark. Yükselirse ticaret ve araştırma zarar görür. Kıbrıs kızıştıkça büyür."),
    ("Ülküye Yürüyüş", "t45_ulku", None, 0, 0, YOLDA, "Seçtiğin yolun ne kadarını yürüdüğün. Yolun kendi odakları ve kararları ilerletir."),
    ("Sovyet Çatlağı", "t45_catlak", None, 0, 0, "NOT = { has_global_flag = t45_sscb_dagildi }\n", "Dışarıdan tek parça görünen komşunun içindeki kırıklar. Zaman kapatır, kriz büyütür."),
    ("Şehrin Yükü", "t45_sehir", True, 35, 65, "has_country_flag = t45_sehir_acik\nNOT = { has_country_flag = t45_bitti_sehir }\n", "Köyden gelenin evi, suyu, yolu. 50'den sonra istikrarı yer ve sandıkta sorulur. Köyde tutunan insan, borusu döşenen mahalle düşürür."),
    ("Muhalefetin Gücü", "t45_dpguc", True, 50, 70, "has_country_flag = t45_talep_kapandi\nhas_government = neutrality\nNOT = { has_country_flag = t45_dp_yasak }\n", "Demokratların bıraktığın sebeplerle büyüyen gücü. 50 başa baş, 70 sandıkta ezer. Sebeplerin dökümü Sandık Hesabı'nda."),
]
DIZI = [1, 12, 11, 3, 5, 2, 4, 6, 7, 8, 9, 10]  # soldan sağa: önce dönemin derdi. Sovyet talepleri kapanınca yerine içerinin dertleri geçer
KAPALI = [10]  # başta gizli gelen kutular
SEN = "has_global_flag = t45_active\noriginal_tag = TUR\n"
GEN = 58


def _renkler(var, kotu, a, b):
    """(koşul, renk) listesi; sonuncusu koşulsuz."""
    if kotu is None: return [("", "W")]
    u = lambda n: f"check_variable = {{ var = {var} value = {n} compare = greater_than_or_equals }}"
    return [(u(b), "R" if kotu else "G"), (u(a), "Y"), ("", "G" if kotu else "R")]


def _secim(ad, satir):
    """Kutunun numarasına göre metin seçen betik metni. satir: [(numara, ek koşul, anahtar)]"""
    s = [f"text = {{\n\ttrigger = {{\n\t\tcheck_variable = {{ t45_c = {n} }}\n" + (f"\t\t{k}\n" if k else "") + f"\t}}\n\tlocalization_key = {a}\n}}" for n, k, a in satir]
    return f"defined_text = {{\n\tname = {ad}\n" + gir("\n".join(s)) + "\n}\n"


deger, ikon, ipucu = [], [], []
for i, (ad, var, kotu, a, b, _, acik) in enumerate(GOSTERGELER, 1):
    for kosul, r in _renkler(var, kotu, a, b):
        deger.append((i, kosul, loc(f"t45_cubuk_deger_{i}_{r}", f"§{r}[?TUR.{var}|0]§!")))
    ikon.append((i, "", loc(f"t45_cubuk_ikon_{i}", f"GFX_t45_cubuk_k{i}")))
    ipucu.append((i, "", loc(f"t45_cubuk_ipucu_{i}", f"§Y{ad}:§! [?TUR.{var}|0] / 100\\n\\n{acik}\\n\\n§gTıkla: göstergeleri seç. Sağ tık: bunu gizle.§!")))
    loc(f"t45_cubuk_ad_{i}", ad)
loc("t45_cubuk_ipucu", "[GetT45CubukIpucu]")
loc("t45_cubuk_arti_ipucu", "Göstergeleri seç"); loc("t45_cubuk_baslik", "Göstergeler")
loc("t45_cubuk_satir_ipucu", "Tıkla: çubukta göster ya da gizle.\\n\\nÜlküye Yürüyüş bir yola girdiğinde görünür.")
yaz("common/scripted_localisation/t45_cubuk.txt", _secim("GetT45CubukDeger", deger) + _secim("GetT45CubukIkon", ikon) + _secim("GetT45CubukIpucu", ipucu))

# --- Etkiler: dizi her gün ve her tıklamada bayraklardan yeniden kurulur
N = range(1, len(GOSTERGELER) + 1)
tazele = "clear_array = t45_cubuk\n" + "".join(
    f"if = {{\n\tlimit = {{\n\t\tcheck_variable = {{ var = t45_cubuk^num value = 10 compare = less_than }}\n\t\tNOT = {{ has_country_flag = t45_cb_gizli_{i} }}\n" + (gir(GOSTERGELER[i - 1][5], 2) + "\n" if GOSTERGELER[i - 1][5] else "") + f"\t}}\n\tadd_to_array = {{ t45_cubuk = {i} }}\n}}\n" for i in DIZI)
ilk = ("if = {\n\tlimit = { NOT = { has_country_flag = t45_cb_kuruldu } }\n\tset_country_flag = t45_cb_kuruldu\n" + "".join(f"\tset_country_flag = t45_cb_gizli_{i}\n" for i in KAPALI) + "}\n")
yaz("common/scripted_effects/t45_cubuk.txt", "t45_cubuk_tazele = {\n" + gir(ilk + tazele) + "\n}\n")
SENARYO = "has_start_date > 1945.6.1"
yaz("common/on_actions/t45_cubuk.txt", f"""on_actions = {{
	on_startup = {{
		effect = {{
			if = {{
				limit = {{ {SENARYO} }}
				TUR = {{ t45_cubuk_tazele = yes }}
			}}
		}}
	}}
	on_daily_TUR = {{
		effect = {{
			if = {{
				limit = {{ {SENARYO} }}
				t45_cubuk_tazele = yes
			}}
		}}
	}}
}}
""")

# --- Arayüz
gizle = "".join(f"if = {{\n\tlimit = {{ check_variable = {{ t45_c = {i} }} }}\n\tset_country_flag = t45_cb_gizli_{i}\n}}\n" for i in N) + "t45_cubuk_tazele = yes"
cevir = lambda i: f"if = {{\n\tlimit = {{ has_country_flag = t45_cb_gizli_{i} }}\n\tclr_country_flag = t45_cb_gizli_{i}\n\telse = {{ set_country_flag = t45_cb_gizli_{i} }}\n}}\nt45_cubuk_tazele = yes"
pano = "if = {\n\tlimit = { has_country_flag = t45_cb_pano }\n\tclr_country_flag = t45_cb_pano\n\telse = { set_country_flag = t45_cb_pano }\n}"
def blok(ad, ic): return f"{ad} = {{\n{gir(ic)}\n}}\n"
yaz("common/scripted_guis/t45_cubuk.txt", blok("scripted_gui",
    blok("t45_cubuk_gui", "context_type = player_context\nwindow_name = \"t45_cubuk_pencere\"\nparent_window_token = top_bar\n" + blok("visible", SEN)
         + blok("dynamic_lists", blok("t45_cubuk_liste", "array = t45_cubuk\nvalue = t45_c\nindex = t45_ci\nentry_container = \"t45_cubuk_kutu\""))
         + blok("properties", blok("t45_cubuk_simge", 'image = "[GetT45CubukIkon]"'))
         + blok("effects", blok("t45_cubuk_arti_click", pano) + blok("t45_cubuk_zemin_click", pano) + blok("t45_cubuk_zemin_right_click", gizle))
         + blok("triggers", blok("t45_cubuk_arti_visible", "check_variable = { t45_cubuk^num < 1 }")))
    + blok("t45_cubuk_pano_gui", "context_type = player_context\nwindow_name = \"t45_cubuk_pano\"\nparent_window_token = top_bar\n" + blok("visible", SEN + "has_country_flag = t45_cb_pano")
           + blok("effects", blok("t45_cubuk_kapat_click", "clr_country_flag = t45_cb_pano") + "".join(blok(f"t45_cubuk_satir_{i}_click", cevir(i)) for i in N))
           + blok("triggers", "".join(blok(f"t45_cubuk_tik_{i}_visible", f"NOT = {{ has_country_flag = t45_cb_gizli_{i} }}") for i in N)))))


def yer(x, y): return f"position = {{ x = {x} y = {y} }}\n"
def dugme(ad, sp, x, y, ipucu=""): return blok("buttonType", f'name = "{ad}"\nspriteType = "{sp}"\n{yer(x, y)}orientation = "UPPER_LEFT"\n' + (f'pdx_tooltip = "{ipucu}"\n' if ipucu else "") + "clicksound = click_default\noversound = ui_menu_over")
def resim(ad, sp, x, y): return blok("iconType", f'name = "{ad}"\nspriteType = "{sp}"\n{yer(x, y)}orientation = "UPPER_LEFT"\nalwaystransparent = yes')
def metin(ad, t, x, y, w, hiza, font="hoi_18mbs"): return blok("instantTextBoxType", f'name = "{ad}"\n{yer(x, y)}font = "{font}"\ntext = "{t}"\nformat = {hiza}\nmaxWidth = {w}\nmaxHeight = 22\nfixedsize = yes\nalwaystransparent = yes')
def pencere(ad, x, y, w, h, ic): return blok("containerWindowType", f'name = "{ad}"\n{yer(x, y)}size = {{ width = {w} height = {h} }}\norientation = UPPER_LEFT\n{ic}')


# Yer: ana çubuğun içi. Kara, deniz ve hava deneyimi kutuları buradaydı; sayıları subay ve tasarım ekranlarında duruyor.
# 1536 genişlikte tarih bölümü 1133'te başlıyor, bu yüzden iki sıra ve sırada beş kutu.
X, Y = 834, 3


def ust_cubuk():
    """Oyunun topbar.gui dosyasında üç deneyim kutusunu ekran dışına, atom bombası kutusunu bayrağın altına alır. Dosya oyundan üretilir, depoya konmaz."""
    import os, re, kaynak
    f = kaynak.K + "/interface/topbar.gui"
    if not os.path.exists(f): print("UYARI: oyun klasörü yok, topbar.gui yenilenmedi; göstergeler deneyim kutularının üstüne biner"); return
    t = kaynak.oku(f)
    for ad, x, y in (("land", -9000, -9000), ("navy", -9000, -9000), ("air", -9000, -9000), ("nukes", 20, 58)):
        t, n = re.subn(r'(containerWindowType\s*=\s*\{\s*name\s*=\s*"%s"\s*position\s*=\s*)\{[^}]*\}' % ad, lambda m: f"{m[1]}{{ x = {x} y = {y} }}", t)
        assert n == 1, f"topbar.gui içinde {ad} kutusu bulunamadı"
    import sys; sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "gorsel")); import sekme
    yaz("interface/topbar.gui", sekme.ust_cubuk(t))  # düğmeler yazılı sekmelere döner, sırası değişir


ust_cubuk()
satirlar = "".join(dugme(f"t45_cubuk_satir_{i}", "GFX_t45_cubuk_satir", 10, 10 + 28 * i, "t45_cubuk_satir_ipucu") + resim(f"t45_cubuk_satir_simge_{i}", f"GFX_t45_cubuk_{i}", 14, 13 + 28 * i)
                   + metin(f"t45_cubuk_satir_ad_{i}", f"t45_cubuk_ad_{i}", 40, 14 + 28 * i, 168, "left", "t45_m18") + resim(f"t45_cubuk_tik_{i}", "GFX_t45_cubuk_tik", 214, 13 + 28 * i) for i in N)
yaz("interface/t45_cubuk.gui", blok("guiTypes",
    pencere("t45_cubuk_pencere", X, Y, 5 * GEN, 37, dugme("t45_cubuk_arti", "GFX_t45_cubuk_arti", 0, 5, "t45_cubuk_arti_ipucu")
            + blok("gridboxtype", f'name = "t45_cubuk_liste"\n{yer(0, 0)}size = {{ width = {5 * GEN} height = 37 }}\nslotsize = {{ width = {GEN} height = 19 }}\nmax_slots_horizontal = 5\nadd_horizontal = yes\nformat = "UPPER_LEFT"'))
    + pencere("t45_cubuk_kutu", 0, 0, GEN, 19, dugme("t45_cubuk_zemin", "GFX_t45_cubuk_kutu", 0, 0, "t45_cubuk_ipucu") + resim("t45_cubuk_simge", "GFX_t45_cubuk_k1", 4, 1) + metin("t45_cubuk_sayi", "[GetT45CubukDeger]", 22, 1, 32, "center", "t45_g16"))
    + pencere("t45_cubuk_pano", X, 84, 250, 382, resim("t45_cubuk_pano_zemin", "GFX_t45_cubuk_pano", 0, 0).replace("alwaystransparent = yes", "alwaystransparent = no") + metin("t45_cubuk_pano_baslik", "t45_cubuk_baslik", 12, 10, 190, "left", "t45_m18")
              + dugme("t45_cubuk_kapat", "GFX_t45_cubuk_kapat", 214, 7, "CLOSE") + satirlar)))
def sprite(ad, dosya, dug=False): return blok("spriteType", f'name = "GFX_t45_cubuk_{ad}"\ntexturefile = "gfx/interface/cubuk/t45/{dosya}.dds"' + ('\neffectFile = "gfx/FX/buttonstate.lua"' if dug else ""))
yaz("interface/t45_cubuk.gfx", blok("spriteTypes", "".join(sprite(i, f"gosterge_{i}") for i in N) + "".join(sprite(f"k{i}", f"kucuk_{i}") for i in N) + sprite("tik", "tik") + sprite("pano", "pano") + "".join(sprite(a, a, True) for a in ("kutu", "satir", "arti", "kapat"))))
