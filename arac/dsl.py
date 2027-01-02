"""Mod dosyalarını üreten küçük yardımcılar. İçerik arac/icerik/ altında, çıktı mod/turkiye1945/ altında."""
import json
import re
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
MOD = KOK / "mod" / "turkiye1945"

SURUM = json.loads((KOK / "arac" / "surum.json").read_text())  # hedef oyun sürümü ve Kars'ın eyalet numarası
LOC = {}                 # anahtar -> metin
DOSYA = {}               # yol -> içerik
FOCUS, OLAY, KARAR, FIKIR = [], [], {}, {}


def loc(k, v):
    v = v.replace('"', "”")
    if k in LOC and LOC[k] != v:
        raise ValueError(f"Aynı metin anahtarı iki kez: {k}")
    LOC[k] = v
    return k


def yaz(yol, metin):
    DOSYA[yol] = DOSYA.get(yol, "") + metin.strip("\n") + "\n"


def surume_uydur(m):
    """KARS_ID ve OYUN_SURUMU yer tutucularını doldurur, sürüme göre değişen etkileri çevirir."""
    m = m.replace("KARS_ID", str(SURUM["kars"])).replace("OYUN_SURUMU", SURUM["surum"])
    if not SURUM["ittifak_sablonu"]:
        m = re.sub(r"create_faction_from_template = \{ template = \w+ name = (\w+) \}", r"create_faction = \1", m)
    return m


def gir(s, n=1):
    return "\n".join("\t" * n + l if l.strip() else l for l in s.strip("\n").split("\n"))


# --- Göstergeler -----------------------------------------------------------
GOSTERGE = {
    "sov": ("t45_soviet", "Sovyet Baskısı", True),
    "bati": ("t45_west", "Batı'nın Güveni", False),
    "gecim": ("t45_hard", "Geçim Sıkıntısı", True),
    "ulku": ("t45_ulku", "Ülküye Yürüyüş", False),
    "catlak": ("t45_catlak", "Sovyet Çatlağı", False),
    "kurum": ("t45_kurum", "Kurumlar", False),
    "borc": ("t45_borc", "Dış Borç", True),
    "itibar": ("t45_itibar", "Kültürel Ağırlık", False),
    "dogu": ("t45_dogu", "Doğu'nun Kırgınlığı", True),
    "azinlik": ("t45_azinlik", "Azınlıkların Güvensizliği", True),
    "sehir": ("t45_sehir", "Şehrin Yükü", True),
    "iktidar": ("t45_iktidar", "İktidarın Derdi", True),
    "sinav": ("t45_sinav", "Sınavın Baskısı", True),
    "kusatma": ("t45_kusatma", "Kuşatma", True),
    "pasa": ("t45_pasa", "Enver Paşa'ya Kayış", True),
}


def _g(ad, n):
    var, isim, kotu = GOSTERGE[ad]
    renk = "R" if (n > 0) == kotu else "G"
    k = loc(f"t45_{ad}_{'p' if n > 0 else 'm'}{abs(n)}_tt", f"{isim}: §{renk}{n:+d}§!")
    return (f"custom_effect_tooltip = {k}\nhidden_effect = {{\n"
            f"\tadd_to_variable = {{ var = {var} value = {n} }}\n"
            f"\tclamp_variable = {{ var = {var} min = 0 max = 100 }}\n\tt45_gecim_yansit = yes\n}}\n")


def sov(n): return _g("sov", n)
def bati(n): return _g("bati", n)
def gecim(n): return _g("gecim", n)
def ulku(n): return _g("ulku", n)
def kurum(n): return _g("kurum", n)
def borc(n): return _g("borc", n)
def itibar(n): return _g("itibar", n)
def subay(n):
    """Gizli gösterge: subay huzursuzluğu. Oyuncu yalnızca yönünü görür, sayısını görmez."""
    k = loc("t45_subay_artar_tt", "Kışlada huzursuzluk §Rartar§!") if n > 0 else loc("t45_subay_azalir_tt", "Kışlada huzursuzluk §Gazalır§!")
    return (f"custom_effect_tooltip = {k}\nhidden_effect = {{\n\tadd_to_variable = {{ var = t45_subay value = {n} }}\n"
            f"\tclamp_variable = {{ var = t45_subay min = 0 max = 100 }}\n}}\n")
def rejim(x): return f"add_power_balance_value = {{ id = t45_rejim value = {x} }}\n"
def pp(n):   # 40'ın üstündeki kesinti yumuşar: tek seçenek oyuncuyu aylarca kilitlemesin (60 yerine 45, 90 yerine 55)
    return f"add_political_power = {n if n >= -40 else -5 * round((40 + (-n - 40) * 0.3) / 5)}\n"
def ist(x): return f"add_stability = {x}\n"
def sd(x): return f"add_war_support = {x}\n"
def pop(i, x): return f"add_popularity = {{ ideology = {i} popularity = {x} }}\n"
def bayrak(f): return f"set_country_flag = {f}\n"
def olay(i, d=0): return f"country_event = {{ id = {i} days = {d} }}\n" if d else f"country_event = {{ id = {i} }}\n"
def fikir_ekle(*i): return "add_ideas = { " + " ".join(i) + " }\n" if len(i) > 1 else f"add_ideas = {i[0]}\n"
def sureli(i, g): return f"add_timed_idea = {{ idea = {i} days = {g} }}\n"
def tazele(i, g):
    """Süreli ruh: yoksa ekle, varsa süresini uzat. Üst üste binmez."""
    return f"if = {{\n\tlimit = {{ has_idea = {i} }}\n\tmodify_timed_idea = {{ idea = {i} days = {g} }}\n\telse = {{ add_timed_idea = {{ idea = {i} days = {g} }} }}\n}}\n"
def moral(etki):
    """Tekrarlanan kararlarda kalıcı istikrarı süreli ruha çevirir; yoksa kararlar yılda yüzde 35 kalıcı istikrar veriyordu."""
    def c(m): return tazele("t45_moral_2" if float(m[1]) >= 0.03 else "t45_moral_1", 120)
    return re.sub(r"add_stability = (0\.\d+)\n", c, etki)
def fikir_sil(i): return f"if = {{ limit = {{ has_idea = {i} }} remove_ideas = {i} }}\n"
def var_ust(v, n): return f"check_variable = {{ var = {v} value = {n} compare = greater_than_or_equals }}\n"
def var_alt(v, n): return f"check_variable = {{ var = {v} value = {n} compare = less_than }}\n"


def kosul(ad, n, ust=True):
    """Okunur açıklamalı gösterge koşulu."""
    var, isim, _ = GOSTERGE[ad]
    k = loc(f"t45_{ad}_{'ust' if ust else 'alt'}{n}_tt", f"{isim} {'en az' if ust else 'şundan düşük:'} §Y{n}§!")
    return f"custom_trigger_tooltip = {{ tooltip = {k} {(var_ust if ust else var_alt)(var, n).strip()} }}\n"


def opinyon(tag, mod): return f"{tag} = {{ add_opinion_modifier = {{ target = TUR modifier = {mod} }} }}\n"
def varsa(tag, e): return f"if = {{\n\tlimit = {{ country_exists = {tag} }}\n{gir(e)}\n}}\n"


def bina(eyalet, tip, n=1):
    yer = "add_extra_state_shared_building_slots = 1\n" if tip in ("industrial_complex", "arms_factory", "dockyard") else ""
    return (f"{eyalet} = {{\n\tif = {{\n\t\tlimit = {{ is_owned_by = TUR }}\n" + gir(yer, 2) + ("\n" if yer else "") +
            f"\t\tadd_building_construction = {{ type = {tip} level = {n} instant_build = yes }}\n\t}}\n}}\n")


def tahkimat(eyalet, n, tip="bunker", sinir="limit_to_border = yes"):
    return (f"{eyalet} = {{\n\tif = {{\n\t\tlimit = {{ is_owned_by = TUR }}\n\t\tadd_building_construction = {{ type = {tip} level = {n} "
            f"instant_build = yes province = {{ all_provinces = yes {sinir} }} }}\n\t}}\n}}\n")


# --- Odak --------------------------------------------------------------------
def odak(id, ad, acik, ikon, x, y, odul, on=(), dislar=(), sure=5, kosul_="", ai=1, atla="", filtre="FOCUS_FILTER_POLITICAL"):
    """on: liste; her öğe metin (VE) ya da demet (VEYA)."""
    if id.startswith("yol_"): kosul_ = f"custom_trigger_tooltip = {{\n\ttooltip = {loc('t45_yol_vakti_tt', '1946 yazından sonra açılır. Ülke yönünü, ilk yılda verdiğin kararların ardından seçer.')}\n\tdate > 1946.6.1\n}}\n" + kosul_.replace("date > 1946.6.1", "")   # yol, ilk bir yılın kararlarından sonra adını alır
    if id == "yol_demirag": kosul_ = f"custom_trigger_tooltip = {{\n\ttooltip = {loc('t45_yol_demirag_tt', 'Millî Kalkınma Partisi kurulduysa 1946 başında, kurulmadıysa 1946 yazından sonra açılır.')}\n\tOR = {{\n\t\tdate > 1946.6.1\n\t\tAND = {{\n\t\t\tdate > 1946.1.1\n\t\t\thas_country_flag = t45_pt_mkp\n\t\t}}\n\t}}\n}}\n"   # partiyi kurduran oyuncu yolu bulamıyordu (Cüneyt, 2 Ocak)
    id = "T45_" + id
    loc(id, ad); loc(id + "_desc", acik)
    FOCUS.append(dict(id=id, ikon=ikon, x=x, y=y, odul=odul, on=[(o,) if isinstance(o, str) else tuple(o) for o in on],
                      dislar=list(dislar), sure=sure, kosul=kosul_, ai=ai, atla=atla, filtre=filtre))


# Ekranın üstündeki kestirmeler: (ad, hedef odak). Ağaç geniştir; başlıklar olmadan sağdaki dallar fark edilmiyor.
KESTIRME = [("Dışişleri", "molotovun_talepleri"), ("Kültür", "tercume_burosu"), ("Toprak ve Sanayi", "ciftciyi_topraklandirma"), ("Ordu", "orbayin_karargahi"), ("Meclis", "dortlu_takrir"), ("Ülküler: 1946 yazından sonra", "yol_demokrat"), ("Kuzu Partisi'nin Yolu", "yol_demirag", "has_country_flag = t45_pt_mkp\n")]


def _kok(i, idx):
    while idx[i]["on"]: i = "T45_" + idx[i]["on"][0][0]
    return i


def odak_yaz():
    idx = {f["id"]: f for f in FOCUS}
    # Kültür, toprak ve ordu dalları dışişlerinin hemen sağına; uzun siyaset ağacı onların arkasına
    KAY = {"T45_tercume_burosu": -84, "T45_ciftciyi_topraklandirma": -84, "T45_orbayin_karargahi": -88, "T45_dortlu_takrir": 23}
    for f, k in [(f, KAY.get(_kok(f["id"], idx), 0)) for f in FOCUS]: f["x"] += k
    for o in ("toganin_yolu", "turkiyat", "utopya_kultur"): idx["T45_" + o]["x"] -= 1   # komşusuna değiyordu
    for f in FOCUS:
        f["on"] = [tuple("T45_" + o for o in g) for g in f["on"]]
        f["dislar"] = ["T45_" + d for d in f["dislar"]]
    for f in FOCUS:
        for d in f["dislar"]:
            if f["id"] not in idx[d]["dislar"]:
                idx[d]["dislar"].append(f["id"])
    s = ["focus_tree = {\n\tid = t45_turkiye\n\tcountry = {\n\t\tfactor = 0\n\t\tmodifier = {\n\t\t\tadd = 1000\n\t\t\toriginal_tag = TUR\n"
         "\t\t}\n\t}\n\tdefault = no\n\tcontinuous_focus_position = { x = 1200 y = 1500 }\n"
         "\tinitial_show_position = { focus = T45_molotovun_talepleri }"]
    s += [f"\tshortcut = {{\n\t\tname = {loc(f't45_kestirme_{i}', a)}\n\t\ttarget = T45_{h}\n" + (f"\t\ttrigger = {{\n{gir(g[0], 3)}\n\t\t}}\n" if g else "") + "\t}" for i, (a, h, *g) in enumerate(KESTIRME, 1)]
    for f in FOCUS:
        b = [f"id = {f['id']}", f"icon = {f['ikon']}", f"x = {f['x']}", f"y = {f['y']}", f"cost = {f['sure']}"]
        b += ["prerequisite = { " + " ".join(f"focus = {o}" for o in g) + " }" for g in f["on"]]
        if f["dislar"]:
            b.append("mutually_exclusive = { " + " ".join(f"focus = {d}" for d in f["dislar"]) + " }")
        b.append(f"search_filters = {{ {f['filtre']} }}")
        if f["kosul"]:
            b.append("available = {\n" + gir(f["kosul"]) + "\n}")
            if not f["id"].startswith(("T45_ys_", "T45_yd_")): b.append("cancel_if_invalid = no\ncontinue_if_invalid = yes")   # Ülkü her ay bir azalır; 100 isteyen odak yarıda düşmesin
        if f.get("dal"): b.append("allow_branch = {\n" + gir(f["dal"]) + "\n}")
        if f["atla"]: b.append("bypass = {\n" + gir(f["atla"]) + "\n}")
        b.append(f"ai_will_do = {{ factor = {f['ai']} }}")
        b.append("completion_reward = {\n" + gir(f["odul"]) + "\n}")
        s.append("\tfocus = {\n" + gir("\n".join(b), 2) + "\n\t}")
    s.append("}")
    yaz("common/national_focus/t45_turkiye.txt", "\n".join(s))


# --- Olay --------------------------------------------------------------------
ANLATI = {"k": ("kemalist", "Atatürkçü anlatı"), "m": ("muhafazakar", "Muhafazakâr anlatı"),
          "t": ("turkcu", "Türkçü anlatı"), "s": ("sol", "Sol anlatı")}


DESC_BASKA = {}   # olay id: (koşul, metin) ; koşul tutuyorsa gövde bu olur
def olay_tanim(id, baslik, metin, secenek, resim="GFX_report_event_generic_read_write", anlati=None, haber=False, oncelik="", gizli=False):
    """secenek: [(metin, etki, ai)] ya da [(metin, etki, ai, koşul)]"""
    k = id.replace("t45.", "t45_e")
    loc(k + "_t", baslik)
    d = []
    loc(k + "_d", metin)
    if anlati:
        var = {q: z for q, z in ANLATI.items() if q in anlati}
        for kod, (bay, ad) in var.items():
            loc(f"{k}_d_{kod}", f"{metin}\\n\\n§Y{ad}:§! {anlati[kod]}")
            d.append(f"desc = {{\n\ttext = {k}_d_{kod}\n\ttrigger = {{ has_country_flag = t45_anlati_{bay} }}\n}}")
        yok = " ".join(f"has_country_flag = t45_anlati_{b}" for b, _ in var.values()) or "always = no"
        if "n" in anlati:
            LOC[k + "_d"] = f"{metin}\\n\\n§YTarihçinin notu:§! {anlati['n']}"
        d.append(f"desc = {{\n\ttext = {k}_d\n\ttrigger = {{ NOT = {{ OR = {{ {yok} }} }} }}\n}}")
    else:
        d.append(f"desc = {k}_d")
    if id in DESC_BASKA:
        ko, me = DESC_BASKA[id]; loc(k + "_d_baska", me)
        d = [x.replace("trigger = {", "trigger = {\n\t\tNOT = {\n\t\t\tAND = {\n" + gir(ko, 4) + "\n\t\t\t}\n\t\t}\n\t\t", 1) if "trigger" in x else f"desc = {{\n\ttext = {k}_d\n\ttrigger = {{\n\t\tNOT = {{\n\t\t\tAND = {{\n{gir(ko, 4)}\n\t\t\t}}\n\t\t}}\n\t}}\n}}" for x in d]
        d.insert(0, f"desc = {{\n\ttext = {k}_d_baska\n\ttrigger = {{\n{gir(ko, 2)}\n\t}}\n}}")
    s = [f"id = {id}", f"title = {k}_t", *d, f"picture = {resim}", "is_triggered_only = yes"]
    if haber: s.append("major = yes")
    else: s.append("timeout_days = 60")   # oyunda 13 gün: saat akarken okunmayan olayı oyun kendi seçiyordu
    if oncelik: s.append(oncelik)
    s.append("immediate = { hidden_effect = { t45_olay_geldi = yes } }")   # nabız (icerik/nabiz.py) son görünen olayı bundan bilir
    for i, o in enumerate(secenek):
        h = "abcdefghij"[i]
        loc(f"{k}_s_{h}", o[0])
        t = f"\ttrigger = {{\n{gir(o[3], 2)}\n\t}}\n" if len(o) > 3 and o[3] else ""
        s.append(f"option = {{\n\tname = {k}_s_{h}\n{t}\tai_chance = {{ factor = {o[2]} }}\n" + (gir(o[1]) + "\n" if o[1].strip() else "") + "}")
    OLAY.append((id, ("news_event" if haber else "country_event") + " = {\n" + gir("\n".join(s)) + "\n}\n"))


def yedek(secenekler, ek=""):
    """Verilen seçeneklerin hiçbiri geçerli değilse doğru olan koşul."""
    return "NOT = {\n\tOR = {\n" + "\n".join("\t\tAND = {\n" + gir(o[3], 3) + "\n\t\t}" for o in secenekler) + "\n\t}\n}\n" + ek


def sirala(id, ic):
    """Bugün başka olay geldiyse iki gün bekle: aynı güne yığılan takvim olayları ayrı günlere dağılır."""
    return f"if = {{\n\tlimit = {{ has_country_flag = t45_bugun }}\n\tcountry_event = {{ id = {id} days = 2 }}\n\telse = {{\n\t\tset_country_flag = {{ flag = t45_bugun days = 1 value = 1 }}\n{gir(ic, 2)}\n\t}}\n}}"


def perde(id, olay_id, kosul_, sebep="", yerine=""):
    """Gizli kapı olayı: takvim bunu çağırır, koşul o gün hâlâ geçerliyse asıl olay gelir."""
    if sebep:  # sebebi kalkmış tarihî olay gelmez, yerine 'olmayan olay' gelir
        yok = f"if = {{\n\tlimit = {{\n{gir(kosul_, 2)}\n\t\tNOT = {{\n\t\t\tAND = {{\n{gir(sebep, 4)}\n\t\t\t}}\n\t\t}}\n\t}}\n\tcountry_event = {{ id = {yerine} }}\n}}"
        var = f"if = {{\n\tlimit = {{\n{gir(kosul_ + sebep, 2)}\n\t}}\n\tcountry_event = {{ id = {olay_id} }}\n}}"
        OLAY.append((id, f"country_event = {{\n\tid = {id}\n\thidden = yes\n\tis_triggered_only = yes\n\timmediate = {{\n{gir(sirala(id, var + chr(10) + yok), 2)}\n\t}}\n}}\n"))
        return
    ic = f"if = {{\n\tlimit = {{\n{gir(kosul_, 2)}\n\t}}\n\tcountry_event = {{ id = {olay_id} }}\n}}"
    OLAY.append((id, f"country_event = {{\n\tid = {id}\n\thidden = yes\n\tis_triggered_only = yes\n\timmediate = {{\n{gir(sirala(id, ic), 2)}\n\t}}\n}}\n"))


def olay_yaz():
    yaz("events/t45_olaylar.txt", "add_namespace = t45\n\n" + "\n".join(o for _, o in OLAY))


# --- Karar -------------------------------------------------------------------
def kategori(id, ad, acik, ikon="generic_political_actions", oncelik=50, gorunur=""):
    loc(id, ad); loc(id + "_desc", acik)
    KARAR[id] = []
    yaz("common/decisions/categories/t45_kategoriler.txt",
        f"{id} = {{\n\ticon = {ikon}\n\tpriority = {oncelik}\n\tvisible_when_empty = yes\n\tallowed = {{ original_tag = TUR }}\n"
        f"\tvisible = {{ has_global_flag = t45_active {gorunur} }}\n}}\n")


SURELI = {}   # karar: (süre, bitince, etki); icerik/isler.py okur


def karar(kat, id, ad, acik, maliyet, etki, gorunur="", kosul_="", tekrar=0, bir_kez=False, ikon="generic_decision", ai=1, sure=0, bitince=""):
    loc(id, ad); loc(id + "_desc", acik)
    # Süreler gerçek saate göre kısaltıldı: bir yıllık iş oyuncunun 80 dakikası. Büyük çözümler (cz_) uzun kalır.
    if sure >= 150 and "cz_" not in id: sure = round(sure * 0.6)
    SURELI[id] = (sure, bitince, etki)
    if tekrar: etki = moral(etki)
    b = [f"icon = {ikon}", f"cost = {maliyet}", f"fire_only_once = {'yes' if bir_kez else 'no'}"]
    if gorunur: b.append("visible = {\n" + gir(gorunur) + "\n}")
    if kosul_: b.append("available = {\n" + gir(kosul_) + "\n}")
    if sure: b.append(f"days_remove = {sure}")
    if tekrar: b.append(f"days_re_enable = {tekrar}")
    b.append("complete_effect = {\n" + gir(etki) + "\n}")
    if bitince: b.append("remove_effect = {\n" + gir(bitince) + "\n}")
    b.append(f"ai_will_do = {{ factor = {ai} }}")
    KARAR[kat].append(f"{id} = {{\n" + gir("\n".join(b)) + "\n}\n")


def _sonuc_bagla():
    """Sonucu yazılmış her kararı (icerik/sonuc.py) kendi sonuç olayına bağlar; karar hangi dosyada tanımlanmış olursa olsun."""
    from icerik.sonuc import BAGLA
    kalan = set(BAGLA)
    loc("t45_sonuc_gelir", "§GBu kararın sonucu birkaç hafta içinde önüne gelecek.§!")
    for l in KARAR.values():
        for i, m in enumerate(l):
            id = m.split(" = {", 1)[0]
            if id not in BAGLA: continue
            o, gun = BAGLA[id]; kalan.discard(id)
            l[i] = m.replace("\tcomplete_effect = {\n", f"\tcomplete_effect = {{\n\t\tif = {{\n\t\t\tlimit = {{ NOT = {{ has_country_flag = t45_sb_{o[4:]} }} }}\n\t\t\tcustom_effect_tooltip = t45_sonuc_gelir\n\t\t}}\n"
                             f"\t\thidden_effect = {{\n\t\t\tset_country_flag = t45_sb_{o[4:]}\n\t\t\tcountry_event = {{ id = {o} days = {gun} }}\n\t\t}}\n", 1)
            assert l[i] != m, id
    assert not kalan, f"sonucu var, kararı yok: {kalan}"


def karar_yaz():
    for k, v in KARAR.items():
        yaz("common/decisions/t45_kararlar.txt", f"{k} = {{\n" + gir("\n".join(v)) + "\n}\n" if v else "")


# --- Ulusal ruh ----------------------------------------------------------------
def fikir(id, ad, acik, resim, mod, ek=""):
    loc(id, ad); loc(id + "_desc", acik)
    FIKIR[id] = (f"{id} = {{\n\tpicture = {resim}\n\tallowed_civil_war = {{ always = yes }}\n\tremoval_cost = -1\n"
                 f"\tmodifier = {{\n{gir(mod, 2)}\n\t}}\n" + (gir(ek) + "\n" if ek else "") + "}\n")


def fikir_yaz():
    yaz("common/ideas/t45_ruhlar.txt", "ideas = {\n\tcountry = {\n" + gir("\n".join(FIKIR.values()), 2) + "\n\t}\n}")


def loc_yaz():
    s = ["l_english:"]
    for k in sorted(LOC):
        s.append(f' {k}: "{LOC[k].replace("•", "-")}"')   # oyunun yazı dosyalarında madde imi yok, "?" çıkıyor
    DOSYA["localisation/english/t45_l_english.yml"] = "\ufeff" + "\n".join(s) + "\n"


def bitir():
    from icerik import gorsel; gorsel.uygula()
    from icerik import tanisma; tanisma.uygula()
    from icerik import acilis; acilis.uygula()
    from icerik import nabiz; nabiz.uygula()
    _sonuc_bagla()
    from icerik import isler; isler.uygula()
    from icerik import masa; masa.uygula()
    odak_yaz(); olay_yaz(); karar_yaz(); fikir_yaz(); loc_yaz()
    for y in DOSYA: DOSYA[y] = surume_uydur(DOSYA[y])
    (KOK / "mod" / "turkiye1945.mod").write_text(DOSYA["descriptor.mod"] + 'path="mod/turkiye1945"\n', encoding="utf-8")
    eski = {p for p in MOD.rglob("*") if p.is_file() and p.suffix in (".txt", ".yml", ".lua", ".gfx", ".gui")}
    yeni = set()
    for y, m in DOSYA.items():
        p = MOD / y; p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(m, encoding="utf-8", newline="\n"); yeni.add(p)
    for p in eski - yeni:
        if p.name.startswith(("t45", "zz_t45")):
            p.unlink()
    print(f"{len(FOCUS)} odak, {len(OLAY)} olay, {sum(map(len, KARAR.values()))} karar, {len(FIKIR)} ruh, {len(LOC)} metin, {len(DOSYA)} dosya")
