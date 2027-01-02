"""Nabız: oyuncu uzun süre sessiz kalmasın.

Ölçü yıllık ortalama değil, iki olay arasındaki sessizliktir: Cüneyt'in oyununda bir gün yaklaşık 13 saniye sürdü, 20 günlük boşluk dört dakikadır.
Görünen her olay t45_yeni_olay bayrağını kurar. Bayrak düşünce her birkaç günde bir küçük olayların havuzuna bakılır ve koşulu tutan bir olay çağrılır.
Havuz yeni olay üretmez: ay başında kura bekleyen kişi, kurgu, beyanat, kültür ve takvim olaylarını daha erken çağırır. Koşullar aynıdır.
Aynı güne düşen takvim olayları da birer gün arayla gelir (dsl.perde).
"""
import re
import dsl
from dsl import *
from icerik import temel
from icerik.temel import _nb, ARA
from icerik.surec import S_M

SESSIZ = (("1947.1.1", 6), ("1950.6.1", 11), ("1963.1.1", 18))   # bu tarihe kadar, son görünen olaydan kaç gün sonra
GERI = 330   # takvimdeki küçük olay kaçtıysa kaç gün daha havuzda kalır


def _yakin(s):
    """Havuzdan gelen olay beklemez: 1-4 gün içinde gelir."""
    s = re.sub(r"(country_event = \{ id = t45\.\d+) (?:days = \d+ )?(?:random_days = \d+ |random_hours = \d+ )?\}", r"\1 days = 1 random_days = 3 }", s)
    s = s.replace("var = t45_kultur_say value = 9 compare", "var = t45_kultur_say value = 14 compare")
    s = re.sub(r"chance = \d+", "chance = 85", s)
    return re.sub(r"(?m)^(\s*)(?:36|55|35) = \{ \}$", r"\g<1>4 = { }", s)


def _bol(l, n): return [l[i::n] for i in range(n)]


def uygula():
    havuz = [s for s in S_M + temel.A if "NOT = { has_country_flag = t45_ara }" in s]
    from datetime import date, timedelta
    for t, o, g in temel.TAKVIM:
        n = int(o.split(".")[1])
        if t != "TUR" or n not in temel.KUCUK: continue
        a = date(1945, 6, 7) + timedelta(int(g)); b = a + timedelta(GERI)
        havuz.append(f"if = {{\n\tlimit = {{\n\t\tdate > {a.year}.{a.month}.{a.day}\n\t\tdate < {b.year}.{b.month}.{b.day}\n{gir(_nb('t45_ara') + _nb(f't45_kc_{n}') + temel.SART.get(n, ''), 2)}\n\t}}\n\trandom = {{\n\t\tchance = 85\n\t\tset_country_flag = t45_kc_{n}\n{gir(ARA, 2)}\n\t\tcountry_event = {{ id = {o} }}\n\t}}\n}}")
    N = 6
    par = _bol([_yakin(s) for s in havuz], N)
    m = "".join(f"t45_havuz_{i} = {{\n{gir(chr(10).join(p))}\n}}\n" for i, p in enumerate(par))
    # sıra her seferinde başka yerden başlar, yoksa listenin başındakiler hep öne geçer
    m += "t45_havuz = {\n\trandom_list = {\n" + "".join(f"\t\t1 = {{ " + " ".join(f"t45_havuz_{(i + j) % N} = yes" for j in range(N)) + " }\n" for i in range(N)) + "\t}\n}\n"
    g = ""
    for i, (t, n) in reversed(list(enumerate(SESSIZ))):
        s = f"set_country_flag = {{ flag = t45_yeni_olay days = {n} value = 1 }}"
        g = f"if = {{\n\tlimit = {{ date < {t} }}\n\t{s}\n" + (f"\telse = {{\n{gir(g, 2)}\n\t}}\n" if g else "") + "}"
    m += f"t45_olay_geldi = {{\n\tif = {{\n\t\tlimit = {{ original_tag = TUR }}\n\t\tset_country_flag = {{ flag = t45_bugun days = 2 value = 1 }}\n{gir(g, 2)}\n\t}}\n}}\n"
    m += f"""t45_gunluk = {{
	t45_isler_gun = yes
	if = {{
		limit = {{
			NOT = {{ has_country_flag = t45_yeni_olay }}
			NOT = {{ has_country_flag = t45_nabiz }}
			date > 1945.6.16
		}}
		set_country_flag = {{ flag = t45_nabiz days = 3 value = 1 }}
		clr_country_flag = t45_ara
		clr_country_flag = t45_byn_ara
		t45_havuz = yes
		if = {{
			limit = {{ has_country_flag = t45_ara }}
			set_country_flag = {{ flag = t45_nabiz days = 7 value = 1 }}
		}}
	}}
	if = {{
		limit = {{ NOT = {{ has_country_flag = t45_ms_ay }} }}
		t45_gazete_bas = yes
	}}
}}
"""
    yaz("common/scripted_effects/t45_nabiz.txt", m)
