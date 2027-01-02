#!/usr/bin/env python3
"""Üretilen betiği küçük bir yorumlayıcıyla oynatır: aylık döngü, takvim olayları, kararlar ve ana dertler.
Oyunun yerine geçmez (odak, savaş, ittifak yok; bilmediği koşulu yanlış sayar). Amacı: iyi oynayanla ihmal edenin ayrıldığını görmek.
python3 arac/oynat.py [tohum sayısı] [oyuncu tipi 0-3]"""
import random, re, sys
from datetime import date, timedelta
from pathlib import Path
M = Path(__file__).resolve().parent.parent / "mod" / "turkiye1945"
def coz(t):
    tok = re.findall(r'"[^"]*"|[{}=<>]|[^\s{}=<>"]+', re.sub(r"#[^\n]*", "", t)); i = 0
    def blok():
        nonlocal i; r = []
        while i < len(tok) and tok[i] != "}":
            k = tok[i]; i += 1
            if i < len(tok) and tok[i] in "=<>":
                o = tok[i]; i += 1
                if tok[i] == "{": i += 1; v = blok(); i += 1
                else: v = tok[i]; i += 1
                r.append((k, o, v))
            else: r.append((None, "", k))
        return r
    return blok()
def oku(y): return coz((M / y).read_text("utf-8-sig"))
def al(a, k, d=None): return next((v for q, _, v in a if q == k), d)
ETKI = {k: v for f in (M / "common/scripted_effects").glob("*.txt") for k, _, v in coz(f.read_text("utf-8"))}
KOSUL = {k: v for f in (M / "common/scripted_triggers").glob("*.txt") for k, _, v in coz(f.read_text("utf-8-sig"))}
OLAY = {al(v, "id"): v for k, _, v in oku("events/t45_olaylar.txt") if k in ("country_event", "news_event")}
KARAR = {k: v for _, _, kat in oku("common/decisions/t45_kararlar.txt") for k, _, v in kat}
KATEGORI = {k: v for k, _, v in oku("common/decisions/categories/t45_kategoriler.txt")}
BASLIK = {k: al(KATEGORI.get(a, []), "visible", []) for a, _, kat in oku("common/decisions/t45_kararlar.txt") for k, _, v in kat}
BAS = date(1945, 6, 7)
KANUN = "undisturbed_isolation isolation civilian_economy low_economic_mobilisation partial_economic_mobilisation war_economy tot_economic_mobilisation".split()
def gun(s): y, a, g = (list(map(int, s.split("."))) + [1, 1])[:3]; return date(y, a, g)
class D:
    def __init__(s, tohum):
        s.r = random.Random(tohum); s.t = BAS; s.v = {}; s.f = {}; s.g = {"t45_active"}; s.i = {}; s.pp = 120.; s.bop = -.6; s.fab = 24.
        s.pop = dict(democratic=.14, neutrality=.74, fascism=.06, communism=.06); s.ist = .51; s.gov = "neutrality"; s.kuy = []; s.gor = []; s.yapilan = {}; s.odak = {}  # odak: bittiği gün
        T = "".join(f.read_text("utf-8-sig") for f in (M / "history").rglob("*.txt")) + "".join(f.read_text("utf-8-sig") for f in (M / "common/bookmarks").glob("*.txt")) + "".join(f.read_text("utf-8-sig") for f in (M / "common/scripted_effects").glob("*.txt") if "t45_dogu = " in f.read_text("utf-8-sig"))
        for a, b in re.findall(r"set_variable = \{ (t45_\w+) = ([\d.]+) \}", T): s.v[a] = float(b)
        for i in "t45_silah_altinda t45_milli_sef t45_karneli_yillar war_economy".split(): s.i[i] = None
        s.v["t45_bg_yol"] = 1.; s.f["t45_bg_tmv"] = None; s.e(ETKI["t45_surec_kur"]); s.e(ETKI["t45_baris_hesap"])
        for l in re.findall(r"country_event = \{ id = (t45\.\d+) days = (\d+) \}", str((M / "common/scripted_effects/t45_dunya.txt").read_text())): s.kuy.append((BAS + timedelta(int(l[1])), l[0]))
    def say(s, x):
        if x == "num_of_civilian_factories": return float(int(s.fab * .7))
        if x == "deployed_army_manpower_k": return 600.
        try: return float(x)
        except ValueError: return s.v.get(x.replace("TUR.", ""), 0.)
    def k(s, a, hep=True):
        R = [s.bir(*x) for x in a if x[0] not in ("tooltip",)]; return all(R) if hep else any(R)
    def bir(s, k, o, v):
        kr = lambda a: {"<": a[0] < a[1], ">": a[0] > a[1], "=": a[0] == a[1]}
        if k in ("AND", "TUR", "ROOT", "custom_trigger_tooltip"): return s.k(v)
        if k == "OR": return s.k(v, False)
        if k == "NOT": return not s.k(v, False)
        if k == "count_triggers": return sum(s.bir(*x) for x in v if x[0] != "amount") >= int(al(v, "amount"))
        if k == "has_country_flag": return (v if isinstance(v, str) else al(v, "flag")) in s.f
        if k == "has_global_flag": return v in s.g
        if k == "has_completed_focus": return v in s.odak and s.odak[v] <= s.t
        if k == "has_idea": return v in s.i
        if k == "has_government": return s.gov == v
        if k == "date": return kr((s.t, gun(v)))[o]
        if k in s.pop: return kr((s.pop[k], float(v)))[o]
        if k == "has_stability": return kr((min(1, max(0, s.ist)), float(v)))[o]
        if k == "has_political_power": return kr((s.pp, float(v)))[o]
        if k == "num_of_factories": return kr((s.fab, float(v)))[o]
        if k == "power_balance_value": return next(kr((s.bop, float(z)))[q] for w, q, z in v if w == "value")
        if k == "check_variable":
            if al(v, "var"): a, b, c = s.say(al(v, "var")), s.say(al(v, "value")), al(v, "compare")
            else: (x, q, y), = v; return kr((s.say(x), s.say(y)))[q]
            return dict(greater_than_or_equals=a >= b, less_than=a < b, less_than_or_equals=a <= b, greater_than=a > b, equals=a == b)[c]
        if k == "has_game_rule": return al(v, "option") in ("TARIHI",) if al(v, "rule") == "t45_stalin" else False
        if k in ("country_exists", "original_tag", "exists"): return True
        if re.fullmatch(r"[A-Z]{3}", k or ""): return s.k(v) if all(q in ("exists", "has_government", "NOT") for q, _, _ in v) and not al(v, "has_government") else False
        if k == "always": return v == "yes"
        if k in KOSUL and v == "yes": return s.k(KOSUL[k])
        return False
    def e(s, a):
        for k, o, v in a:
            if k == "if":
                if s.k(al(v, "limit", [])): s.e([x for x in v if x[0] not in ("limit", "else", "else_if")])
                elif al(v, "else"): s.e(al(v, "else"))
            elif k in ("hidden_effect", "TUR", "ROOT"): s.e(v)
            elif k in ("set_variable", "add_to_variable", "subtract_from_variable", "multiply_variable"):
                n, x = (al(v, "var"), al(v, "value")) if al(v, "var") else (v[0][0], v[0][2]); x = s.say(x); c = s.v.get(n, 0.)
                s.v[n] = {"s": x, "a": c + x, "u": c - x, "m": c * x}["u" if k[:2] == "su" else k[0]]
            elif k == "clamp_variable": n = al(v, "var"); s.v[n] = min(float(al(v, "max")), max(float(al(v, "min")), s.v.get(n, 0.)))
            elif k == "set_variable_to_random": s.v[al(v, "var")] = float(s.r.randrange(int(al(v, "min", 0)), int(al(v, "max", 1))))
            elif k == "round_variable": s.v[v] = float(round(s.v.get(v, 0.)))
            elif k == "set_country_flag":
                if isinstance(v, str): s.f[v] = None
                else: s.f[al(v, "flag")] = s.t + timedelta(int(al(v, "days", 99999)))
            elif k == "clr_country_flag": s.f.pop(v, None)
            elif k == "set_global_flag" and isinstance(v, str): s.g.add(v)
            elif k == "add_ideas" and v in KANUN: [s.i.pop(x, None) for x in KANUN]; s.i[v] = None
            elif k == "add_ideas": [s.i.setdefault(x, None) for x in ([v] if isinstance(v, str) else [z[2] for z in v])]
            elif k == "remove_ideas": s.i.pop(v, None)
            elif k == "add_timed_idea": s.i[al(v, "idea")] = s.t + timedelta(int(al(v, "days")))
            elif k in ("country_event", "news_event"): s.kuy.append((s.t + timedelta(int(al(v, "days", 0)) + s.r.randint(0, int(al(v, "random_days", 0))) if not isinstance(v, str) else 0), v if isinstance(v, str) else al(v, "id")))
            elif k == "add_political_power": s.pp += float(v)
            elif k == "add_power_balance_value": s.bop = max(-1, min(1, s.bop + float(al(v, "value"))))
            elif k == "set_politics": s.gov = al(v, "ruling_party")
            elif k == "add_stability": s.ist = min(1, max(0, s.ist + float(v)))
            elif k == "add_popularity":
                i = al(v, "ideology"); y = max(0., min(1., s.pop[i] + float(al(v, "popularity")))); z = 1 - s.pop[i]
                for q in s.pop: s.pop[q] = y if q == i else s.pop[q] * (1 - y) / z if z else 0
            elif k == "random_list":
                W = [(float(q) * (0 if any(w == "modifier" and s.k([x for x in z if x[0] != "factor"]) for w, _, z in b) else 1), b) for q, _, b in v]
                s.e([x for x in s.r.choices([b for _, b in W], [w for w, _ in W])[0] if x[0] != "modifier"])
            elif k == "random": s.r.random() * 100 < float(al(v, "chance")) and s.e([x for x in v if x[0] != "chance"])
            elif re.fullmatch(r"\d+", k or "") and isinstance(v, list): s.fab += sum(float(al(w, "level", 1)) for _, _, w in _bul(v) if al(w, "type") in ("industrial_complex", "arms_factory"))
            elif k in ETKI and v == "yes": s.e(ETKI[k])
    def olay(s, i, sec):
        a = OLAY[i]; s.e(al(a, "immediate", [])); O = [v for k, _, v in a if k == "option" and s.k(al(v, "trigger", []))]
        if al(a, "hidden"): return
        s.gor.append((s.t, i))
        if O: s.e([x for x in sec(s, i, O) if x[0] not in ("trigger", "ai_chance", "name")])
def _bul(v):
    for k, o, w in v:
        if k == "add_building_construction": yield k, o, w
        elif isinstance(w, list): yield from _bul(w)
def ai(o): return float(al(al(o, "ai_chance"), "factor"))
def tarihi(s, i, O): return max(O, key=ai)
IYI = {"t45.2": 2, "t45.6": 1, "t45.9": 2, "t45.15": 1, "t45.72": 0, "t45.483": 1, "t45.484": 1, "t45.485": 1, "t45.550": 1, "t45.551": 1}
def iyi(s, i, O):
    if i in IYI: n = IYI[i]; return O[min(n, len(O) - 1)]
    def puan(o):
        t = str(o); d = lambda v: sum(map(float, re.findall(rf"'{v}'\), \('value', '=', '([-\d.]+)'", t)))
        return d("t45_kurum") + .5 * d("t45_west") + .4 * d("t45_itibar") - d("t45_hard") - .8 * d("t45_soviet") - d("t45_subay") - .6 * d("t45_borc") - d("t45_dogu") - d("t45_azinlik") + .1 * ai(o)
    return max(O, key=puan)
SIRA_IYI = ("t45_bg_tmv t45_bg_terhis t45_bg_gevset t45_i_karneye_son t45_sh_jandarma t45_sh_yolvergisi t45_sh_ezan t45_dz_hakim t45_dz_seker t45_dz_memur t45_sb_mufettis t45_sb_surgun t45_sb_varlik t45_cz_kooperatif t45_dz_yol t45_sb_hastane t45_dz_universite t45_sb_ihracat t45_sb_vakif "
            "t45_cz_atlantik t45_dz_plan t45_cz_esit t45_cz_yurttas t45_dz_sendika t45_cz_maas t45_sb_kibris t45_sb_atolye t45_cz_pazar t45_cz_kanun t45_dz_yuksek t45_sb_silo t45_dz_borc_ode").split()
SANDIK = "t45_sh_jandarma t45_sh_yolvergisi t45_sh_ezan".split()
def oyna(tohum, sec, kararlar, son=date(1962, 2, 1), her_gun=None):
    s = D(tohum); bek = []; iz = {}
    while s.t < son:
        s.f = {k: v for k, v in s.f.items() if v is None or v > s.t}; s.i = {k: v for k, v in s.i.items() if v is None or v > s.t}
        for b in [b for b in bek if b[0] <= s.t]: bek.remove(b); s.e(b[1])
        while (q := [x for x in s.kuy if x[0] <= s.t]):
            x = min(q); s.kuy.remove(x)
            if x[1] in OLAY: s.olay(x[1], sec)
        if s.t.day == 1:
            s.e(ETKI["t45_aylik"]); s.pp = min(1000, s.pp + 42); s.fab += .12
            if s.t == date(1946, 2, 1) and "t45_silah_altinda" in s.i: s.e(ETKI["t45_terhis_kademe"]); s.v["t45_hard"] -= 2   # odaktaki "Ne Kadar Terhis?" olayının tarihî seçeneği
            if s.t == date(1947, 1, 1): s.i.pop("t45_karneli_yillar", 0)
            for f_, d_ in (("t45_karneli_yillar", .003), ("t45_hileli_sandik", .012)):
                if f_ in s.i: s.pop["democratic"] += d_; s.pop["neutrality"] -= d_
            if s.t.month == 1: iz[s.t.year] = {k[4:]: round(s.v.get(k, 0)) for k in "t45_soviet t45_west t45_hard t45_borc t45_bg_acik t45_bg_ordu t45_kurum t45_subay t45_dogu t45_azinlik t45_dpguc".split()} | dict(dem=round(s.pop["democratic"], 2), gov=s.gov[:3], rej=round(s.bop, 2), pp=round(s.pp), fab=round(s.fab))
        if s.t > BAS: s.e(ETKI.get("t45_gunluk", [])); s.e(ETKI.get("t45_ir_gunluk", [])); s.e(ETKI.get("t45_sc_gunluk", [])); s.e(ETKI.get("t45_mk_gunluk", []))
        if her_gun: her_gun(s)
        for k in kararlar:
            b = KARAR[k]
            if k in s.yapilan and (al(b, "fire_only_once") == "yes" or (s.t - s.yapilan[k]).days < int(al(b, "days_re_enable", 0))): continue
            if not s.k(BASLIK[k]) or not s.k(al(b, "visible", [])) or not s.k(al(b, "available", [])): continue
            if s.pp < float(al(b, "cost")): break
            s.pp -= float(al(b, "cost")); s.yapilan[k] = s.t; s.e(al(b, "complete_effect", []))
            if al(b, "remove_effect"): bek.append((s.t + timedelta(int(al(b, "days_remove"))), al(b, "remove_effect")))
        s.t += timedelta(1)
    return s, iz
if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    for no, (ad, sec, kr) in enumerate((("İHMAL (tarihî seçenek, karar yok)", tarihi, []), ("İYİ HALK PARTİSİ, dörtler içeride", lambda s, i, O: O[0] if i == "t45.530" else iyi(s, i, O), SIRA_IYI), ("İYİ HALK PARTİSİ, DP serbest", iyi, SIRA_IYI), ("YALNIZ SANDIK HESABI", tarihi, SANDIK))):
        if len(sys.argv) > 2 and int(sys.argv[2]) != no: continue   # tek oyuncu tipi: dördü ayrı süreçte koşulabilsin
        R = [oyna(i, sec, kr) for i in range(N)]; print("\n==", ad)
        for y in (1946, 1948, 1950, 1952, 1955, 1958, 1961): print(y, R[0][1][y])
        var = lambda i: sum(any(g[1] == i for g in s.gor) for s, _ in R) * 100 // N
        print("biten dert %:", {d: sum(f"t45_bitti_{d}" in s.f for s, _ in R) * 100 // N for d in "moskova ekmek doviz hurriyet kisla dogu azinlik baris".split()}, [str(t) for t, i in R[0][0].gor if i in ("t45.8020", "t45.8021")], [(str(t)[:7], i[4:]) for t, i in R[0][0].gor if i[:5] == "t45.8" and len(i) == 8])
        print("ilk oyunda bitiş:", [(str(t), i) for t, i in R[0][0].gor if i in {f"t45.{n}" for n in range(500, 507)}])
        print("gelen olay %:", {n: var(f"t45.{n}") for n in (9, 540, 12, 530, 531, 15, 532, 533, 534, 21, 541, 351, 542, 175, 543, 407, 486, 411, 545, 415, 548, 416, 552, 553, 520, 521, 522, 60, 62, 70, 150, 151, 560, 561, *range(455, 463))})
