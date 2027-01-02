"""Süren İşler: alınan kararın ne başlattığı, ne zaman biteceği ve bittiği görünsün.

Kararların yarısı aylar süren bir iş başlatıyor, biterken de oyuncuya haber vermiyordu (244 süreli karardan 234'ü sessiz bitiyordu).
- Karar alınınca iş "Süren İşler" defterine kalan günüyle yazılır; her gün bir düşer, biten iş "Son bitenler" satırına geçer.
- Uzun iş bitince kısa bir tamamlanma olayı gelir; seçeneğin ipucunda işin ne değiştirdiği yazar. Etki kararın kendi remove_effect'inde kalır, olay yalnız gösterir.
Kimlikler 6000-6399, kararların tanım sırasına göre dağıtılır.
"""
import re
import dsl
from dsl import *
from icerik.sonuc import BAGLA

YUVA, BITEN = 8, 3
ILK = 6000
KAPALI_KAT = {"t45_koltuk"}   # bakan ataması karar değil pencere işidir


EK = []   # karar olmayan süreli işler (kanun vadesi, verilen söz): metin anahtarları


def is_ekle(anahtar, gun):
    """Karar dışından deftere iş yazar. anahtar: loc() ile tanımlı ad. Dönen metin bir etki satırıdır; uygula()'dan önce çağrılmalı."""
    if anahtar not in EK: EK.append(anahtar)
    return f"hidden_effect = {{\n\tset_variable = {{ t45_yeni_is = {1000 + EK.index(anahtar)} }}\n\tset_variable = {{ t45_yeni_gun = {gun} }}\n\tt45_is_ekle = yes\n}}\n"


def is_sil(anahtar):
    """Vadesinden önce kapanan işi defterden düşürür ('Son bitenler'e geçmez)."""
    if anahtar not in EK: EK.append(anahtar)
    n = 1000 + EK.index(anahtar)
    return "hidden_effect = {\n" + "".join(f"\tif = {{\n\t\tlimit = {{ check_variable = {{ t45_is{i} = {n} }} }}\n\t\tset_variable = {{ t45_is{i} = 0 }}\n\t}}\n" for i in range(1, YUVA + 1)) + "}\n"


def _dolu(v): return f"check_variable = {{ var = {v} value = 0 compare = greater_than }}"


def _ekle(i):
    ic = f"set_variable = {{ t45_is{i} = t45_yeni_is }}\nset_variable = {{ t45_ig{i} = t45_yeni_gun }}"
    son = f"else = {{\n{gir(_ekle(i + 1))}\n}}" if i < YUVA else ""
    return f"if = {{\n\tlimit = {{ NOT = {{ {_dolu(f't45_is{i}')} }} }}\n{gir(ic)}\n{gir(son) if son else ''}\n}}"


def _ay(g):
    a = round(g / 30.4)
    return f"{'bir iki üç dört beş altı yedi sekiz dokuz on'.split()[a - 1] if 1 <= a <= 10 else a} ay"


def _hatirla(acik):
    p = re.sub(r"§.", "", acik.split("\\n")[0]).replace("“", "‘").replace("”", "’").strip()
    return p


def uygula():
    adlar = []
    no = ILK
    for kat, l in KARAR.items():
        if kat in KAPALI_KAT: continue
        for i, m in enumerate(l):
            id = m.split(" = {", 1)[0]
            sure, bitince, etki = dsl.SURELI[id]
            gec = [int(x) for x in re.findall(r"country_event = \{ id = t45\.\d+ days = (\d+)", etki)]
            gun = sure or (BAGLA[id][1] if id in BAGLA else max(gec, default=0))
            if gun < 5: continue
            n = len(adlar) + 1; adlar.append(id)
            m = m.replace("\tcomplete_effect = {\n", f"\tcomplete_effect = {{\n\t\thidden_effect = {{\n\t\t\tset_variable = {{ t45_yeni_is = {n} }}\n\t\t\tset_variable = {{ t45_yeni_gun = {gun} }}\n\t\t\tt45_is_ekle = yes\n\t\t}}\n", 1)
            if sure >= 60 and "country_event" not in bitince:
                ad = LOC[id]
                olay_tanim(f"t45.{no}", ad, f"{_ay(sure).capitalize().replace('i̇', 'i')} önce başlattığın iş tamamlandı.\\n\\nDosyanın ilk sayfasında şu yazıyor: “{_hatirla(LOC[id + '_desc'])}”",
                           [("Dosya kapansın.", f"effect_tooltip = {{\n{gir(bitince)}\n}}\n", 1)])
                m = m.replace("\tremove_effect = {\n", f"\tremove_effect = {{\n\t\thidden_effect = {{ country_event = {{ id = t45.{no} }} }}\n", 1)
                assert f"id = t45.{no} " in m, id
                no += 1
            l[i] = m
    assert no < ILK + 400
    g = ""
    for i in range(1, YUVA + 1):
        kay = "".join(f"set_variable = {{ t45_ib{b} = t45_ib{b - 1} }}\n" for b in range(BITEN, 1, -1))
        g += f"if = {{\n\tlimit = {{ {_dolu(f't45_is{i}')} }}\n\tsubtract_from_variable = {{ t45_ig{i} = 1 }}\n\tif = {{\n\t\tlimit = {{ NOT = {{ {_dolu(f't45_ig{i}')} }} }}\n{gir(kay, 2)}\n\t\tset_variable = {{ t45_ib1 = t45_is{i} }}\n\t\tset_variable = {{ t45_is{i} = 0 }}\n\t}}\n}}\n"
    yaz("common/scripted_effects/t45_isler.txt", f"t45_is_ekle = {{\n{gir(_ekle(1))}\n}}\nt45_isler_gun = {{\n{gir(g)}\n}}\n")
    s = ""
    def secim(ad, v): return f"defined_text = {{\n\tname = {ad}\n" + "".join(f"\ttext = {{\n\t\ttrigger = {{ check_variable = {{ {v} = {n} }} }}\n\t\tlocalization_key = {k}\n\t}}\n" for n, k in [*enumerate(adlar, 1), *enumerate(EK, 1000)]) + "\ttext = { localization_key = t45_is_bos }\n}\n"
    def ikili(ad, ko, e, h): return f"defined_text = {{\n\tname = {ad}\n\ttext = {{\n\t\ttrigger = {{ {ko} }}\n\t\tlocalization_key = {e}\n\t}}\n\ttext = {{ localization_key = {h} }}\n}}\n"
    loc("t45_is_bos", ""); loc("t45_is_on", "\\n- "); loc("t45_is_yok", "\\n§gŞu an süren iş yok.§!"); loc("t45_is_bitti", "\\n\\n§GSon bitenler:§! "); loc("t45_is_ara", ", ")
    for i in range(1, YUVA + 1):
        loc(f"t45_is_kalan{i}", f": §Y[?t45_ig{i}|0]§! gün kaldı")
        s += ikili(f"GetT45IsOn{i}", _dolu(f"t45_is{i}"), "t45_is_on", "t45_is_bos") + secim(f"GetT45Is{i}", f"t45_is{i}") + ikili(f"GetT45IsKalan{i}", _dolu(f"t45_is{i}"), f"t45_is_kalan{i}", "t45_is_bos")
    s += ikili("GetT45IsYok", "OR = { " + " ".join(_dolu(f"t45_is{i}") for i in range(1, YUVA + 1)) + " }", "t45_is_bos", "t45_is_yok")
    for b in range(1, BITEN + 1): s += ikili(f"GetT45BitenOn{b}", _dolu(f"t45_ib{b}"), "t45_is_bitti" if b == 1 else "t45_is_ara", "t45_is_bos") + secim(f"GetT45Biten{b}", f"t45_ib{b}")
    yaz("common/scripted_localisation/t45_isler.txt", s)
    R = lambda *a: "".join(f"[Root.{x}]" for x in a)
    kategori("t45_isler", "Süren İşler", "Kararla başlattığın işler ve kalan günleri. İş bitince haberi gelir.\\n" + R("GetT45IsYok") + "".join(R(f"GetT45IsOn{i}", f"GetT45Is{i}", f"GetT45IsKalan{i}") for i in range(1, YUVA + 1))
             + "".join(R(f"GetT45BitenOn{b}", f"GetT45Biten{b}") for b in range(1, BITEN + 1)), "generic_political_actions", 195)
    print(f"süren işler: {len(adlar)} karar, {no - ILK} tamamlanma olayı")
