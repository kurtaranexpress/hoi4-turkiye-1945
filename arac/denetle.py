#!/usr/bin/env python3
"""Üretilen modu denetler. Oyun klasörü: HOI4_KAYNAK."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kaynak
from dsl import MOD
H = []
BEKLEYEN = []   # henüz hiçbir olayda karşına çıkmayan kişiler
def hata(*a): H.append(" ".join(map(str, a)))
def belirtec(t):
    t = re.sub(r"#[^\n]*", "", t)
    return re.findall(r'"(?:\\.|[^"\\])*"|[{}=<>]|[^\s{}=<>"]+', t)
def ayristir(tok, yol):
    yigin, kok = [], []
    cur, i = kok, 0
    while i < len(tok):
        k = tok[i]
        if k == "}":
            if not yigin: hata(yol, "fazla }"); return kok
            cur = yigin.pop(); i += 1; continue
        if k == "{": yeni = []; cur.append((None, "=", yeni)); yigin.append(cur); cur = yeni; i += 1; continue
        if i + 1 < len(tok) and tok[i + 1] in "=<>":
            op = tok[i + 1]
            if i + 2 >= len(tok): hata(yol, "yarım ifade", k); break
            v = tok[i + 2]
            if v == "{": yeni = []; cur.append((k, op, yeni)); yigin.append(cur); cur = yeni
            elif v in "}=<>": hata(yol, "değer yok", k)
            else: cur.append((k, op, v.strip('"')))
            i += 3
        else: cur.append((None, "", k)); i += 1
    if yigin: hata(yol, "kapanmamış {", len(yigin))
    return kok
def gez(a, ust=()):
    for k, o, v in a:
        yield ust, k, v
        if isinstance(v, list): yield from gez(v, ust + (k,))
dosya = {}
for p in sorted(MOD.rglob("*.txt")):
    if p.name in ("GER - Germany.txt", "TUR - Turkey.txt"): continue  # ana oyunun dosyası, yalnız bir satırı çıkarıldı
    b = p.read_bytes()
    if b[:3] == b"\xef\xbb\xbf": hata(p.name, "BOM olmamalı")
    dosya[str(p.relative_to(MOD))] = ayristir(belirtec(b.decode()), p.name)
L = MOD / "localisation/english/t45_l_english.yml"
assert L.read_bytes()[:3] == b"\xef\xbb\xbf"
locs = set(re.findall(r"^ ([\w.]+): \"", L.read_text("utf-8-sig"), re.M))
for s in L.read_text("utf-8-sig").split("\n")[1:]:
    if s and not re.fullmatch(r' [\w.\-]+: ".*"', s): hata("metin biçimi", s[:80])
    if s.count("§") % 2: hata("renk kodu kapanmamış", s[:80])
def al(a, k): return [v for kk, _, v in a if kk == k]
spr = set(kaynak.sprite())
for g in (MOD / "interface").glob("*.gfx"):  # modun kendi görselleri: adı tanı, dosyası yerinde mi bak
    t = g.read_text("utf-8"); ad = re.findall(r'name = "(GFX_[\w]+)"', t); spr |= set(ad)
    if len(ad) != len(set(ad)): hata("sprite iki kez", g.name)
    for d in set(re.findall(r'texturefile = "(gfx/[^"]+/t45/[^"]+)"', t, re.I)):
        if not (MOD / d).exists(): hata("görsel dosyası yok", d)
kosulAd = {k for y, a in dosya.items() if "scripted_triggers" in y for k, _, v in a if isinstance(v, list)}  # modun betik koşulları
# odaklar
F = {}
for y, a in dosya.items():
    if "national_focus" in y:
        for t in al(a, "focus_tree"):
            for f in al(t, "focus"): F[al(f, "id")[0]] = f
yer = {}
for i, f in F.items():
    for o in al(f, "prerequisite"):
        for x in al(o, "focus"):
            if x not in F: hata("önkoşul yok", i, x)
            elif int(al(F[x], "y")[0]) >= int(al(f, "y")[0]): hata("önkoşul altta", i, x)
    for o in al(f, "mutually_exclusive"):
        for x in al(o, "focus"):
            if x not in F: hata("dışlama yok", i, x)
            elif i not in [z for m in al(F[x], "mutually_exclusive") for z in al(m, "focus")]: hata("tek yönlü dışlama", i, x)
    ic = al(f, "icon")[0]
    if ic not in spr: hata("odak ikonu yok", i, ic)
    for k in (i, i + "_desc"):
        if k not in locs: hata("metin yok", k)
    if i not in ("T45_yeniden_insa", "T45_yeni_sanayi", "T45_soguk_barisa_alismak"):
        k = (al(f, "x")[0], al(f, "y")[0], str(al(f, "allow_branch")))
        if k in yer: hata("aynı yerde iki odak", i, yer[k])
        yer[k] = i
# olay penceresi: seçenek ızgarası 206 pikselde dört satır alır, seçenek kutusu iki satır yazı
COK = {"t45.15", "t45.29", "t45.255"}  # koşulları birbirini dışlıyor, aynı anda en çok dördü görünür
for _ev in re.split(r"\n(?=country_event|news_event)", (MOD / "events/t45_olaylar.txt").read_text("utf-8")):
    _i = re.search(r"id = (t45\.\d+)", _ev); _n = _ev.count("\n\toption = {")
    if _i and _n > 4 and _i[1] not in COK: hata("seçenekler pencereye sığmaz", _i[1], _n)
for _k, _v in re.findall(r'(?m)^ (t45_e\d+_[sd]\w*): "(.*)"', L.read_text("utf-8-sig")):
    _u = len(re.sub(r"§.", "", _v))
    if "_s_" in _k and _u > 72: hata("seçenek yazısı uzun", _k, _u)
    if re.fullmatch(r"t45_e\d+_d\w*", _k) and _u > 950: hata("olay metni uzun", _k, _u)
# olaylar
E = {}
for t, k, v in gez(dosya["events/t45_olaylar.txt"]):
    if t == () and k in ("country_event", "news_event"):
        i = al(v, "id")[0]
        if i in E: hata("olay iki kez", i)
        E[i] = v
        if al(v, "hidden"): continue
        if al(v, "picture")[0] not in spr: hata("olay resmi yok", i, al(v, "picture")[0])
        if not al(v, "option"): hata("seçeneksiz olay", i)
# ruhlar
ruh = {k for t, k, v in gez(dosya["common/ideas/t45_ruhlar.txt"]) if t == ("ideas", "country")}
for t, k, v in gez(dosya["common/ideas/t45_ruhlar.txt"]):
    if k == "picture" and "GFX_idea_" + v not in spr: hata("ruh resmi yok", v)
vf = kaynak.fikirler()
dan = {v for t, k, v in gez(dosya["common/characters/t45_kadro.txt"]) if k == "idea_token"}
kar = {k for t, k, v in gez(dosya["common/characters/t45_kadro.txt"]) if t == ("characters",)}
for t, k, v in gez(dosya["common/characters/t45_kadro.txt"]):
    if k in ("small", "large") and v not in spr: hata("portre yok", v)
se = {k for y in dosya if "scripted_effects" in y for k, _, v in dosya[y]}
vkar = kaynak.anahtar("common/characters")
# sözlük: bilinen etki/koşul adları
bil = kaynak.sozluk()
ATLA = {"option", "modifier", "ROOT", "PREV", "FROM", "OVERLORD"}
SERBEST = {"random_list", "ai_chance", "ai_will_do"}
bayrakS, bayrakH = set(), {}
gorulen_olay = set()
for y, a in dosya.items():
    for t, k, v in gez(a):
        if k in ("country_event", "news_event") and t and not (len(t) == 0):
            i = v if isinstance(v, str) else al(v, "id")[0]
            gorulen_olay.add(i)
            if i not in E: hata(y, "olmayan olay", i)
        if k in ("add_ideas", "remove_ideas", "has_idea", "idea"):
            for i in ([v] if isinstance(v, str) else [x[2] for x in v]):
                if i not in ruh | vf | dan: hata(y, "olmayan ruh", i)
        if k in ("set_country_flag", "has_country_flag", "set_global_flag", "has_global_flag"):
            i = v if isinstance(v, str) else al(v, "flag")[0]
            (bayrakS.add(i) if k[0] == "s" else bayrakH.setdefault(i, y))
        if k in ("custom_effect_tooltip", "tooltip", "name", "desc", "text", "title") and isinstance(v, str) and re.match(r"[tT]45", v) and v not in locs: hata(y, "metin yok", v)
        if k and re.match(r"t45_\w+$", k) and v == "yes" and t and ("bookmark" in t or "on_startup" in t) and not any(re.fullmatch(r"[A-Z]{3}|every_\w*country", str(x)) for x in t): hata(y, "betik etkisi ülke kapsamı dışında çağrılmış", k)
        if k and re.match(r"t45_\w+$", k) and v == "yes" and k not in se | kosulAd: hata(y, "olmayan betik etkisi", k)
        if k in ("promote_character", "recruit_character", "character", "retire_character", "has_character", "activate_advisor"):
            i = v if isinstance(v, str) else al(v, "character")[0]
            if i not in kar | vkar | dan: hata(y, "olmayan kişi", i)
        if k in ("infantry_weapons",): pass
        if t and k and ("effect" in " ".join(map(str, t)) or "completion_reward" in t or "option" in t or "available" in t or "limit" in t) and isinstance(k, str):
            if not re.fullmatch(r"\d+|[A-Z]{3}|t45_\w+", k) and k not in bil: hata(y, "bilinmeyen anahtar", k, "<", "/".join(map(str, t[-3:])))
for f, y in bayrakH.items():
    if f not in bayrakS and "/00_" not in str(y) and "/TUR_" not in str(y): hata("hiç verilmeyen bayrak", f, y)   # oyundan üretilen kategori dosyaları oyunun kendi bayraklarını sorar
_m = {f: f.read_text("utf-8-sig", errors="ignore") for f in MOD.rglob("*") if f.suffix in (".txt", ".gui", ".yml")}   # metinde çağrılıp hiç tanımlanmayan GetT45… parçası oyunda boş çıkar
_t = set(re.findall(r"name = (GetT45\w+)", "".join(m for f, m in _m.items() if "scripted_localisation" in str(f))))
for g in sorted(set(re.findall(r"\[(?:\w+\.)*(GetT45\w+)\]", "".join(_m.values()))) - _t): hata("tanımsız metin parçası", g)
for f in bayrakS - set(bayrakH):
    if not f.startswith("t45_rol_"): hata("verilip hiç okunmayan bayrak", f)
# Her durumda en az bir geçerli seçenek var mı? Koşul atomlarının bütün birleşimleri denenir.
import itertools
def atom(a, s):
    for k, o, v in a:
        if k in ("AND", "OR", "NOT"): atom(v, s)
        else: s.add(anah(k, o, v))
def anah(k, o, v):
    if k == "has_game_rule": return ("kural:" + al(v, "rule")[0], al(v, "option")[0])
    if k == "has_government": return ("hükümet", v)
    return (str(k) + o + str(v), True)
def dogru(a, d, b=all):
    def bir(k, o, v):
        if k == "AND": return dogru(v, d)
        if k == "OR": return dogru(v, d, any)
        if k == "NOT": return not dogru(v, d, any)
        x = anah(k, o, v); return d[x[0]] == x[1]
    return b(bir(*x) for x in a)
DEGER = {"hükümet": ["democratic", "neutrality", "fascism", "communism"]}
for rid, body in dosya.get("common/game_rules/t45_kurallar.txt", []) and [(k, v) for k, _, v in dosya["common/game_rules/t45_kurallar.txt"]]:
    DEGER["kural:" + rid] = [al(x, "name")[0] for kk, _, x in body if kk in ("option", "default")]
for i, v in E.items():
    op = al(v, "option")
    if not op or any(not al(o, "trigger") for o in op): continue
    s = set(); [atom(al(o, "trigger")[0], s) for o in op]
    ad = sorted({x[0] for x in s})
    if len(ad) > 18: hata("çok karmaşık seçenek koşulu", i); continue
    for c in itertools.product(*[DEGER.get(x, [True, False]) for x in ad]):
        d = dict(zip(ad, c))
        if not any(dogru(al(o, "trigger")[0], d) for o in op):
            hata("seçeneksiz kalabilen olay", i, {k: z for k, z in d.items() if z}); break
for i in E:
    if i not in gorulen_olay: hata("çağrılmayan olay", i)
# değiştiriciler
mod = kaynak.degistirici()
for y, a in dosya.items():
    for t, k, v in gez(a):
        if t and ((t[-1] == "modifier" and ("ideas" in t or "bop" in y)) or (y.endswith("t45_ozellikler.txt") and len(t) == 2)) and k not in mod and k != "random": hata(y, "bilinmeyen değiştirici", k)
# etki yerinde koşul, koşul yerinde etki var mı?
KT, ET = kaynak.kural_adlari("trigger"), kaynak.kural_adlari("effect")
KOS = {"limit", "available", "visible", "trigger", "bypass", "allowed"}
def tarz(a, yer, y):
    for k, _, v in a:
        if k is None: continue
        ic = isinstance(v, list)
        if k in KOS: tarz(v, "k", y); continue
        if k in ("complete_effect", "remove_effect", "completion_reward", "option", "effect", "hidden_effect"): tarz(v, "e", y); continue
        if re.fullmatch(r"\d+|[A-Z]{3}|PREV|ROOT|OVERLORD|t45_\w+|T45_\w+|else|if|AND|OR|NOT|random_list", k):
            if ic: tarz(v, yer, y)
            continue
        if yer == "k" and k not in KT and k in ET: hata(y, "koşul yerinde etki", k)
        if yer == "e" and k not in ET and k in KT: hata(y, "etki yerinde koşul", k)
        if yer and k not in KT | ET and k not in ("name", "ai_chance", "modifier", "factor", "tooltip", "democratic", "communism", "fascism", "neutrality"): hata(y, "kural listesinde yok", k, yer)
        if ic and (k.startswith(("every_", "any_", "random_")) or k == "custom_trigger_tooltip"): tarz(v, yer, y)
for y, a in dosya.items():
    if "scripted_effects" in y:
        for k, _, v in a: tarz(v, "e", y)
    elif y.startswith(("events", "common/national_focus", "common/decisions/t45")):
        for k, _, v in a:
            if isinstance(v, list): tarz([x for x in v if x[0] in KOS | {"option"}] , None, y); [tarz([z for z in x[2] if z[0] in KOS | {"completion_reward", "complete_effect", "remove_effect"}], None, y) for x in v if isinstance(x[2], list) and x[0] not in KOS | {"option"}]
for h in sorted(set(H)): print(h)
_ol = (MOD / "events/t45_olaylar.txt").read_text("utf-8")
BEKLEYEN = [f[7:] for f in bayrakH if f.startswith("t45_ac_") and f"t45_tani_{f[7:]} = yes" not in _ol]
print(f"{len(set(BEKLEYEN))} kişi henüz hiçbir olayda görünmüyor")
print(f"{len(set(H))} sorun. {len(F)} odak, {len(E)} olay, {len(ruh)} ruh, {len(kar)} kişi, {len(locs)} metin.")
if __name__ == "__main__": sys.exit(bool(H))
