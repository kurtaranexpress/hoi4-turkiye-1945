"""Danışman listesi: kişi listeye kendiliğinden düşmez, bir olayda karşına çıkınca gelir.

Olayın metninde adı geçen kişi o olayla 'tanınır' (t45_gor_<kişi>) ve listede yer varsa on üç ay danışman adayı olur (t45_ac_<kişi>).
Yolun insanları, yol seçildikten sonra yer açıldıkça gelir. Ataması yapılan danışman süre dolunca görevde kalır: bayrak yalnız listeyi süzer.
Ek adlar ve olaysız kişiler AC sözlüğüyle olaya bağlanır. kadro.py'deki özgün görünürlük koşulları ayrıca geçerlidir."""
import re
import dsl
from dsl import *
from icerik.kadro import KISI
EN_COK, EN_AZ = 8, 7   # listede 8 kişi varken yenisi alınmaz (Demokratların kuruluşunda dördü birden açılınca en çok 12); 7'nin altına inerse ayda bir, daha önce tanışılan biri yeniden uğrar
BASTA = ("saracoglu", "yucel", "peker", "saka", "tonguc", "numan_menemencioglu", "nihaterim")   # Haziran 1945'te masada olanlar
SAY = "check_variable = { var = t45_aday_say value = %d compare = less_than }\n"
def ac(k): return f"set_country_flag = {{ flag = t45_ac_{k} value = 1 days = 400 }}\nset_country_flag = {{ flag = t45_kap_{k} value = 1 days = 1000 }}\nadd_to_variable = {{ var = t45_aday_say value = 1 }}\n"
YOLCU = {k[0] for k in KISI if "t45_yol_" in k[4]}
def tani(k): return ("" if k in YOLCU else f"set_country_flag = t45_gor_{k}\n") + f"if = {{\n\tlimit = {{\n\t\tNOT = {{ has_country_flag = t45_ac_{k} }}\n\t\t{SAY % EN_COK}\t}}\n{gir(ac(k))}\n}}\n"
UNVAN = r"^(Mareşal|Dr\.|Üsteğmen) "
# tam adı yazılmadan da kim olduğu belli olanlar
KISA = {"tonguc": "Tonguç", "saracoglu": "Saracoğlu", "peker": "Peker", "saka": "Saka", "gunaltay": "Günaltay", "sarper": "Sarper", "acikalin": "Açıkalın", "aydemir": "Şevket Süreyya",
        "koprulu": "Köprülü", "koraltan": "Koraltan", "bolukbasi": "Bölükbaşı", "cakmak": "Mareşal", "halide": "Halide Edib", "atsiz": "Atsız", "togan": "Zeki Velidi", "sertel": "Sertel", "boran": "Boran",
        "necipfazil": "Necip Fazıl", "topcu": "Topçu'", "resulzade": "Resulzade", "gulek": "Gülek", "sirer": "Sirer", "hbayur": "Hikmet Bayur", "sukru_sokmensuer": "Sökmensüer", "feridun_cemal_erkin": "Erkin",
        "numan_menemencioglu": "Menemencioğlu", "yakup_kadri_karaosmanoglu": "Yakup Kadri", "fatin_rustu_zorlu": "Zorlu", "samet_agaoglu": "Samet Ağaoğlu", "osmanfuad": "Osman Fuad",
        "durrusehvar": "Dürrüşehvar", "falih": "Falih Rıfkı", "yalman": "Yalman", "nazim": "Nâzım", "adnan_otuken": "Ötüken", "koc": "Vehbi", "nesin": "Aziz Nesin", "esatadil": "Esat Adil", "husnu": "Şefik Hüsnü"}
AC = {}   # olay no: (kişiler) ; metinde adı geçmeyenler
def bagla(no, *k): AC.setdefault(no, []).extend(k)
def _sinir(a): return re.compile(r"(?<!\w)" + re.escape(a) + (r"(?!\w)" if a[-1] != "'" else ""))
def esle():
    """{olay no: [kişi]} : son metinlere göre, en son çağrılır."""
    govde = {}
    for k, v in dsl.LOC.items():
        m = re.match(r"t45_e(\d+)_(t|d|s_\w)$", k)
        if m: govde.setdefault(int(m[1]), []).append(v.split("§YTarihçinin")[0])
    r = {}
    for no, l in govde.items():
        t = " ".join(l).replace("\\n", " ")
        for k in KISI:
            if _sinir(re.sub(UNVAN, "", k[1])).search(t) or (k[0] in KISA and _sinir(KISA[k[0]]).search(t)): r.setdefault(no, []).append(k[0])
    for no, l in AC.items():
        for x in l:
            assert x in {k[0] for k in KISI}, x
            if x not in r.setdefault(no, []): r[no].append(x)
    return r
def uygula():
    e = esle()
    for i, (id_, g) in enumerate(dsl.OLAY):
        no = int(id_.split(".")[1])
        if no not in e or "hidden = yes" in g: continue
        blok = f"\thidden_effect = {{\n\t\tTUR = {{\n{gir(chr(10).join(f't45_tani_{x} = yes' for x in e[no]), 3)}\n\t\t}}\n\t}}"
        if "\n\timmediate = {\n" in g: g = g.replace("\n\timmediate = {\n", "\n\timmediate = {\n" + gir(blok.replace("\t", "", 0)) + "\n", 1)
        else: g = g.replace("\n\toption = {", "\n\timmediate = {\n" + gir(blok) + "\n\t}\n\toption = {", 1)
        dsl.OLAY[i] = (id_, g)
    return e
# Her ay: kaç aday var say, azaldıysa tanışılmış birini (ya da seçilen yolun insanlarından birini) listeye al
def betik():
    s = "".join(f"t45_tani_{k[0]} = {{\n{gir(tani(k[0]))}\n}}\n" for k in KISI)
    s += "t45_ilk_tanisma = {\n\tset_variable = { t45_aday_say = 0 }\n" + "".join(f"\tt45_tani_{k} = yes\n" for k in BASTA) + "}\nt45_adaylar = {\n\tset_variable = { t45_aday_say = 0 }\n"
    for k in KISI:
        s += f"\tif = {{\n\t\tlimit = {{\n\t\t\thas_country_flag = t45_ac_{k[0]}\n{gir(k[4], 3) + chr(10) if k[4] else ''}\t\t}}\n\t\tadd_to_variable = {{ var = t45_aday_say value = 1 }}\n\t}}\n"
    s += f"\tif = {{\n\t\tlimit = {{\n\t\t\t{SAY % EN_AZ}\t\t}}\n\t\trandom_list = {{\n\t\t\t1 = {{ }}\n"
    for k in KISI:
        tan = "" if "t45_yol_" in k[4] else f"has_country_flag = t45_gor_{k[0]}\n"
        s += f"\t\t\t10 = {{\n\t\t\t\tmodifier = {{\n\t\t\t\t\tfactor = 0\n\t\t\t\t\tNOT = {{\n\t\t\t\t\t\tAND = {{\n{gir(tan + (k[4] + chr(10) if k[4] else '') + f'NOT = {{ has_country_flag = t45_kap_{k[0]} }}', 7)}\n\t\t\t\t\t\t}}\n\t\t\t\t\t}}\n\t\t\t\t}}\n{gir(ac(k[0]), 4)}\n\t\t\t}}\n"
    return s + "\t\t}\n\t}\n}\n"
yaz("common/scripted_effects/t45_tanisma.txt", "# Danışman adayları. Kişi bir olayda karşına çıkınca listeye gelir; liste hiçbir zaman kalabalıklaşmaz.\n" + betik())
