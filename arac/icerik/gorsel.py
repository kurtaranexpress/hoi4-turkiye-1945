"""Görsel eşlemesini üretilen dosyalara işler. dsl.bitir çağırır; içerik dosyalarındaki resim ve ikonlar varsayılan kalır."""
import re
import dsl
from icerik.gorsel_esleme import OYUN, FOTO, ODAK, DANISMAN, LIDER, RUH, ADAYLI, KARARG, KATEGORI

DERT = "moskova ekmek doviz hurriyet kisla dogu azinlik sehir".split()  # mühürleri arac/gorsel/dert_ciz.py çizer
GFX = dsl.MOD / "gfx"
TUR = {  # tür: (klasör, sprite öneki)
    "olay": ("event_pictures/t45", "GFX_t45_olay_"), "odak": ("interface/goals/t45", "GFX_t45_odak_"),
    "danisman": ("interface/ideas/t45", "GFX_idea_t45_"), "lider": ("leaders/T45", "GFX_portrait_t45_"),
    "ruh": ("interface/ideas/t45_ruh", "GFX_idea_t45_ruh_"),
    "karar": ("interface/decisions/t45", "GFX_decision_"), "kategori": ("interface/decisions/t45_kategori", "GFX_decision_category_")}
PARLA = """	SpriteType = {{
		name = "{ad}_shine"
		texturefile = "{yol}"
		effectFile = "gfx/FX/buttonstate.lua"
{anim}
		legacy_lazy_load = no
	}}
"""
ANIM = """		animation = {{
			animationmaskfile = "{yol}"
			animationtexturefile = "gfx/interface/goals/shine_overlay.dds"
			animationrotation = {aci}
			animationlooping = no
			animationtime = 0.75
			animationdelay = 0
			animationblendmode = "add"
			animationtype = "scrolling"
			animationrotationoffset = {{ x = 0.0 y = 0.0 }}
			animationtexturescale = {{ x = {olcek} y = 1.0 }}
		}}"""


def var(tur, ad): return (GFX / TUR[tur][0] / f"{ad}.dds").exists()
def isim(tur, ad): return TUR[tur][1] + ad


def olay_resmi():
    r = {f"t45.{n}": "GFX_report_event_" + k for k, v in OYUN.items() for n in v.split()}
    r.update({f"t45.{n}": isim("olay", k) for k, v in FOTO.items() if var("olay", k) for n in v.split()})
    for n, v in ADAYLI.items():
        h = [k for k in v if var("olay", k)]
        if h: r[f"t45.{n}"] = isim("olay", h[0])
    return r


def uygula():
    r = olay_resmi()
    dsl.OLAY[:] = [(i, re.sub(r"picture = \S+", "picture = " + r[i], m) if i in r else m) for i, m in dsl.OLAY]
    for f in dsl.FOCUS:
        k = f["id"].removeprefix("T45_")
        if k in ODAK and var("odak", k): f["ikon"] = isim("odak", k)
    for k in RUH:
        if k in dsl.FIKIR and var("ruh", k): dsl.FIKIR[k] = re.sub(r"picture = \S+", "picture = t45_ruh_" + k, dsl.FIKIR[k], count=1)
    for l in dsl.KARAR.values():  # karar kimliği = simge adı
        for i, m in enumerate(l):
            k = m.split(" =", 1)[0].strip()
            if k in KARARG and var("karar", k): l[i] = re.sub(r"icon = \S+", "icon = " + k, m, count=1)
    y = "common/decisions/categories/t45_kategoriler.txt"
    for k in KATEGORI:
        if var("kategori", k): dsl.DOSYA[y] = re.sub(r"(^%s = \{\n\ticon = )\S+" % k, r"\g<1>" + k, dsl.DOSYA[y], count=1, flags=re.M)
    for d in DERT:  # dert mühürleri fotoğraflı simgenin yerine geçer
        k = f"t45_bitti_ruh_{d}"
        if k in dsl.FIKIR and (GFX / f"interface/ideas/t45_dert/bitti_{d}.dds").exists(): dsl.FIKIR[k] = re.sub(r"picture = \S+", f"picture = t45_dert_bitti_{d}", dsl.FIKIR[k], count=1)
        if (GFX / f"interface/decisions/t45_dert/{d}.dds").exists(): dsl.DOSYA[y] = re.sub(r"(^t45_dr_%s = \{\n\ticon = )\S+" % d, r"\g<1>t45_dert_" + d, dsl.DOSYA[y], count=1, flags=re.M)
    y = "common/characters/t45_kadro.txt"
    for tur, esleme, olcu in (("danisman", DANISMAN, "small"), ("lider", LIDER, "large")):
        for k in esleme:
            if var(tur, k):
                dsl.DOSYA[y] = re.sub(r"(\n?\tT45_%s = \{\n(?:(?!\n\t\}).)*?%s = )\"[^\"]*\"" % (k, olcu), lambda m: f'{m[1]}"{isim(tur, k)}"', dsl.DOSYA[y], count=1, flags=re.S)
    s = ["spriteTypes = {\n"]
    for tur, (kl, on) in TUR.items():
        for p in sorted((GFX / kl).glob("*.dds")):
            yol = f"gfx/{kl}/{p.name}"; ad = on + p.stem
            s.append(f'\tspriteType = {{\n\t\tname = "{ad}"\n\t\ttexturefile = "{yol}"\n\t}}\n')
            if tur == "odak": s.append(PARLA.format(ad=ad, yol=yol, anim="\n".join(ANIM.format(yol=yol, aci=a, olcek=o) for a, o in (("-90.0", "2.0"), ("90.0", "1.0")))))
    for kl, on in (("interface/ideas/t45_dert", "GFX_idea_t45_dert_"), ("interface/decisions/t45_dert", "GFX_decision_category_t45_dert_")):
        for p in sorted((GFX / kl).glob("*.dds")): s.append(f'\tspriteType = {{\n\t\tname = "{on}{p.stem}"\n\t\ttexturefile = "gfx/{kl}/{p.name}"\n\t}}\n')
    dsl.yaz("interface/t45_gorseller.gfx", "".join(s) + "}")
