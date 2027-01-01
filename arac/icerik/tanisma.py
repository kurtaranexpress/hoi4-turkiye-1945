"""Danışman listesi: kişi listeye kendiliğinden düşmez, bir olayda karşına çıkınca gelir.

Olayın metninde adı geçen kişi o olayla 'tanınır' (t45_ac_<kişi>, süreli bayrak) ve bir buçuk yıl boyunca danışman adayıdır.
Yolun insanları, yol seçildikten sonra ayda en çok bir kişi gelir. Ataması yapılan danışman süre dolunca görevde kalır: bayrak yalnız listeyi süzer.
Ek adlar ve olaysız kişiler AC sözlüğüyle olaya bağlanır. kadro.py'deki özgün görünürlük koşulları ayrıca geçerlidir."""
import re
import dsl
from dsl import *
from icerik.kadro import KISI
GUN = 540
BASTA = ("saracoglu", "yucel", "peker", "saka", "nihaterim", "tonguc", "numan_menemencioglu", "koc")   # Haziran 1945'te masada olanlar
def ac(*k, gun=GUN): return "".join(f"set_country_flag = {{ flag = t45_ac_{x} value = 1 days = {gun} }}\n" for x in k)
UNVAN = r"^(Mareşal|Dr\.|Üsteğmen) "
# tam adı yazılmadan da kim olduğu belli olanlar
KISA = {"tonguc": "Tonguç", "saracoglu": "Saracoğlu", "peker": "Peker", "saka": "Saka", "gunaltay": "Günaltay", "sarper": "Sarper", "acikalin": "Açıkalın", "aydemir": "Şevket Süreyya",
        "koprulu": "Köprülü", "koraltan": "Koraltan", "bolukbasi": "Bölükbaşı", "cakmak": "Mareşal", "halide": "Halide Edib", "atsiz": "Atsız", "togan": "Zeki Velidi", "sertel": "Sertel", "boran": "Boran",
        "necipfazil": "Necip Fazıl", "topcu": "Topçu'", "resulzade": "Resulzade", "gulek": "Gülek", "sirer": "Sirer", "hbayur": "Hikmet Bayur", "sokmensuer": "Sökmensüer", "feridun_cemal_erkin": "Erkin",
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
        t = " ".join(l)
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
        blok = f"\thidden_effect = {{\n\t\tTUR = {{\n{gir(ac(*e[no]), 3)}\n\t\t}}\n\t}}"
        if "\n\timmediate = {\n" in g: g = g.replace("\n\timmediate = {\n", "\n\timmediate = {\n" + gir(blok.replace("\t", "", 0)) + "\n", 1)
        else: g = g.replace("\n\toption = {", "\n\timmediate = {\n" + gir(blok) + "\n\t}\n\toption = {", 1)
        dsl.OLAY[i] = (id_, g)
    return e
# Yolun insanları: yol seçildikten sonra ayda en çok biri, zar üçte bir
YOLCU = [k[0] for k in KISI if "t45_yol_" in k[4]]
def yol_betigi():
    s = "t45_yolcular = {\n\trandom_list = {\n\t\t70 = { }\n"
    for k in KISI:
        if k[0] in YOLCU: s += f"\t\t5 = {{\n\t\t\tmodifier = {{\n\t\t\t\tfactor = 0\n\t\t\t\tOR = {{\n\t\t\t\t\thas_country_flag = t45_gor_{k[0]}\n\t\t\t\t\tNOT = {{\n\t\t\t\t\t\tAND = {{\n{gir(k[4], 7)}\n\t\t\t\t\t\t}}\n\t\t\t\t\t}}\n\t\t\t\t}}\n\t\t\t}}\n\t\t\tset_country_flag = t45_gor_{k[0]}\n{gir(ac(k[0], gun=900), 3)}\n\t\t}}\n"
    return s + "\t}\n}\n"
yaz("common/scripted_effects/t45_tanisma.txt", "# Danışman adayları: açılışta masada olanlar ve yolun insanları\nt45_ilk_tanisma = {\n" + gir(ac(*BASTA)) + "\n}\n" + yol_betigi())
