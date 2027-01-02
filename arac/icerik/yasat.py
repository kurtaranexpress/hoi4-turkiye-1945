"""Kurmak bir gün, yaşatmak on yıl: her yolun iktidardan sonraki aşamaları, sınavları, kuşatma ve yola göre değişen ülke düzeni.

Radikal yolda beş aşama ve dört sınav, ılımlı yolda üç aşama ve iki sınav vardır; sınav geçilmeden sonraki aşama açılmaz.
Sınavın baskısı her ay oyuncunun eski kararlarına göre artar ya da azalır. Kuşatma yalnız sert yollarda işler: ülke sertleştikçe büyür, sınavları ağırlaştırır.
Yol seçilince öteki yollar ve uymayan ortak dallar ağaçtan kalkar (allow_branch). Olay kimlikleri 5000-5410."""
import re
import dsl
from dsl import *
from icerik.temel import _b, _nb
from icerik.dert import vu, va, metin, dokum, ekle
from icerik.duzen import sonra
from icerik.iktidar import O_, ayda, K_
from icerik.surec import S_M
from icerik.yasat_metin import YOLLAR
from icerik.yasat_alan import ALAN, KAPALI
G_ = lambda g, n: dsl._g(g, n) if n else ""
def E(s):
    """Etki kodu: k kurum, b borç, g geçim, i itibar, w Batı, v Sovyet, s subay, z azınlık, d Doğu, q istikrar (yüzde), h savaş desteği (yüzde), p güç, r rejim (yüzde), a kara deneyimi,
    f sivil fabrika (eyalet), m/M askerî fabrika (eyalet), n yol (eyalet), R sanayi araştırması, T Kars tahkimatı, H hava deneyimi."""
    o = ""
    for t in s.split():
        c, n = t[0], t[1:]; n = int(n) if n else 0
        o += {"k": lambda: kurum(n), "b": lambda: borc(n), "g": lambda: gecim(n), "i": lambda: itibar(n), "w": lambda: bati(n), "v": lambda: sov(n), "s": lambda: subay(n), "z": lambda: dsl._g("azinlik", n), "d": lambda: dsl._g("dogu", n),
              "q": lambda: ist(n / 100), "h": lambda: sd(n / 100), "p": lambda: pp(n), "r": lambda: rejim(n / 100), "a": lambda: f"army_experience = {n}\n", "f": lambda: bina(n, "industrial_complex"), "m": lambda: bina(n, "arms_factory"), "M": lambda: bina(n, "arms_factory"),
              "n": lambda: f"{n} = {{\n\tif = {{\n\t\tlimit = {{ is_owned_by = TUR }}\n\t\tadd_building_construction = {{ type = infrastructure level = 1 instant_build = yes }}\n\t}}\n}}\n",
              "R": lambda: f"add_tech_bonus = {{ name = {loc('t45_duzen_ar', 'Ülkenin Düzeni')} bonus = 0.5 uses = 1 category = industry }}\n", "T": lambda: tahkimat("KARS_ID", 1), "H": lambda: "air_experience = 15\n"}[c]()
    return o
OD = {f["id"][4:]: f for f in FOCUS}
SIMGE = {"GFX_focus_generic_": "self_management agricultural_subsidies military_mission military_academy universal_suffrage treaty farmland workers_and_farmers_rise workers university_1 university_2 university_3 industry_1 industry_2 industry_3 railroad diplomatic_treaty improve_roads".split()}
def simge(k): return ("GFX_focus_generic_" if k in SIMGE["GFX_focus_generic_"] else "GFX_goal_generic_") + k
def dal(ko): return ko   # okunurluk: allow_branch koşulu

# ---------------------------------------------------------------- Ağaç: süreler ve seçilince kapanan dallar
TUMYOL = [k[4:] for k in OD if k.startswith("yol_")]
def _kokten(k, kok, gor=None):
    gor = gor or set()
    if k == kok: return True
    if k in gor or k not in OD: return False
    return any(_kokten(o, kok, gor | {k}) for g in OD[k]["on"] for o in g)
AILE = {y: {k for k in OD if _kokten(k, "yol_" + y)} for y in TUMYOL}
_aile = set().union(*AILE.values())
for k, f in OD.items():
    if k in _aile: f["sure"] = {5: 8, 10: 14}.get(f["sure"], f["sure"])
    elif f["y"] >= 2 and "date <" not in f["kosul"]: f["sure"] = max(f["sure"], 7)
DIRTY = "hidden_effect = { mark_focus_tree_layout_dirty = yes }\n"
for y in TUMYOL:
    f = OD["yol_" + y]; f["odul"] += DIRTY
    f["dal"] = "NOT = {\n\tOR = {\n" + "".join(f"\t\thas_country_flag = t45_yol_{z}\n" for z in TUMYOL if z != y) + "\t}\n}"
for k in ("toganin_yolu", "utopya_basyucelik", "bozkurtlarin_dirilisi", "utopya_mukaddes"): OD[k]["odul"] += DIRTY
_kap = {}
for y, l in KAPALI.items():
    for k in l.split(): _kap.setdefault(k, []).append(y)
for k, l in _kap.items():
    OD[k]["dal"] = f"OR = {{\n\thas_completed_focus = T45_{k}\n\tNOT = {{\n\t\tOR = {{\n" + "".join(f"\t\t\thas_country_flag = t45_yol_{y}\n" for y in l) + "\t\t}\n\t}\n}"

# ---------------------------------------------------------------- Kuşatma: dünya sana karşı ne kadar birleşti
KU = "t45_kusatma"; KUA = _b("t45_kusatma_acik")
SEB = [("has_government = fascism\n", 2.9, "Irk ya da tek adam devleti: komşular aynı masada"), ("has_government = communism\n", 2.7, "Devrim: iki blok da senden korkuyor"), (_b("t45_cunta"), 2.3, "Üniformalı hükûmet"), (_b("t45_dp_yasak"), 1.8, "Kapatılmış muhalefet"),
       ("has_idea = t45_sansur\n", 0.2, "Sansür: dışarıda yalnız söylenti var"), (va("t45_west", 25), 0.3, "Batı sana kefil değil"), (vu("t45_soviet", 55), 0.3, "Kuzey sınırında tümenler"), (vu("t45_azinlik", 40), 0.3, "Giden komşuların anlattıkları"), (vu("t45_dogu", 45), 0.2, "Dağdan gelen haberler"),
       (vu("t45_itibar", 45), -0.3, "Kitabı, filmi, hocası bilinen ülke"), (vu("t45_kurum", 45), -0.3, "Sözünü tutan kurumlar"), (_b("t45_serbest_secim"), -0.3, "Sayılan oylar"), (_b("t45_d_hakim"), -0.2, "Bağımsız hâkim"), (_b("t45_yol_tamam"), -0.4, "Yolunu bitirmiş, kimseye ispat derdi kalmamış ülke"), (vu("t45_kusatma", 60), -1.6, "Kimse sonsuza dek kızgın kalamıyor"), ("", -0.1, "Dünya da unutuyor")]
_h = metin("KusHal", (vu(KU, 70), "§RÇember§!"), (vu(KU, 40), "§YYalnızlık§!"), ("", "§GNefes alınıyor§!"))
kategori("t45_kusatma_kat", "Kuşatma", f"Sert yola giren ülkeyi dünya seyretmez. Hâl: {_h}, [?TUR.{KU}|0] / 100.\\n\\n§YHer ay sebepler:§!" + dokum("Kus", SEB) + "\\n\\n40'ın üstünde her sınav ağırlaşır, 70'in üstünde ticaret de boğulur. Attığın adımlar büyütür, açtığın kapılar küçültür.", oncelik=186, gorunur=KUA.strip())
fikir("t45_cember", "Çember", "Sigorta şirketi gemiyi, banka çeki, komşu selamı kabul etmiyor.", "generic_disjointed_gov", "trade_opinion_factor = -0.25\nconsumer_goods_factor = 0.05\nproduction_speed_buildings_factor = -0.1\nstability_factor = -0.05")
for k, ad, acik, bedel, d, e, ko in (
    ("elci", "Gezgin Elçi", "Yedi başkent, tek bavul. Elçi her şehirde aynı soruyu duydu, yedincide cevabı düzeltti.", 75, -8, "i2", ""),
    ("gazeteci", "Yabancı Gazeteciye Anahtar", "İstediği ile gitsin, istediği kapıyı çalsın. Kapıyı açan kadın ona da çay verdi, dert de.", 70, -9, "i3 p-10", "NOT = { has_idea = t45_sansur }\n"),
    ("liman", "Serbest Liman", "Gümrüksüz bir rıhtım. Herkes malını getirdi, kimse bayrağını sormadı.", 80, -7, "b-4 k-1", "")):
    karar("t45_kusatma_kat", "t45_ks_" + k, ad, acik, bedel, "", KUA + vu(KU, 15), ko, tekrar=500, sure=120, bitince=dsl._g("kusatma", d) + E(e), ai=2)
ayda("OR = {\n" + "\n".join("\tAND = {\n" + gir(y["ko"], 2) + "\n\t}" for y in YOLLAR if y["der"] != "D") + "\n}\n" + _nb("t45_kusatma_acik"), bayrak("t45_kusatma_acik") + f"set_variable = {{ {KU} = 10 }}\n")
ayda(KUA + "has_government = democratic\n", "clr_country_flag = t45_kusatma_acik\n" + fikir_sil("t45_cember"))
for k, s, _ in SEB: ayda(KUA + k, ekle(KU, s))
S_M.append(f"clamp_variable = {{ var = {KU} min = 0 max = 100 }}")
ayda(KUA + vu(KU, 70) + "NOT = { has_idea = t45_cember }\n", fikir_ekle("t45_cember")); ayda("has_idea = t45_cember\n" + va(KU, 60), fikir_sil("t45_cember"))
SOL, SAG = "has_government = communism\n", "NOT = { has_government = communism }\n"
for i, (es, ko, bas, met, sec, res, nt) in enumerate((
    (30, SOL, "Geri Dönen Mektuplar", "Dışişleri'ne bir çuval mektup geri geldi. New York bankası, Londra sigortası, Cenevre'deki çocuk fonu. Zarflarda aynı damga: “Muhatap değişmiştir.” Memur çuvalı boşalttı, aralarında bir kartpostal buldu, Belgradlı bir öğretmenden: “Bizde de böyle başladı. Kış uzun, odun biriktirin.”",
     [("Öğretmene uzun bir mektup yaz.", -4, "i2"), ("Odun biriktirin.", 0, "b2 g-2"), ("Damgayı sen de kullan.", 5, "w-4 h2")], "radyoevi", "Devrimlerin ilk dış haberi bankadan gelir. Ordular sonra düşünülür."),
    (55, SOL, "İki Yerden Aynı Teklif", "Aynı hafta iki zarf. Kuzeyden gelen, sizi kardeşçe korumayı öneriyor. Batıdan gelen, sizi kuzeyden korumayı. Koşullar neredeyse aynı: birer üs, birer danışman, bir de susmak. Tercüman iki metni üst üste koydu, pencereye tuttu, satırlar denk geldi.",
     [("İkisini de aynı gazetede yayımla.", -8, "i4 v4 w-3"), ("Kuzeyin zarfını cevapla.", 4, "v-8 w-8 k-3"), ("Batınınkini cevapla.", 4, "w8 v8 q-3")], "disisleri", "Küçük devrimlerin asıl sınavı düşmanlarıyla değil, kurtarıcılarıyladır."),
    (80, SOL, "Çember", "Haritada bir kırmızı kalem kaldı, çizecek yer kalmadı. Dört sınırda da tatbikat var. Hastanede ameliyat ipliği yok, balıkçı misinası kaynatıldı. Komitede ilk kez biri o soruyu sordu: “Haklıyız. Yetiyor mu?” Gaz lambası sönmeden cevap vermek gerekiyor.",
     [("Seçim takvimi açıkla, kapıları aç.", -25, "r15 w6 i5 k4"), ("Dağlara hazırlan.", 0, "h6 g8 q-5 a20"), ("Komşulara tek tek git, yürüyerek.", -14, "i4 p-60")], "leninakan", "Haklı olmak ile ayakta kalmak ayrı derslerdir. Aynı sınıfta nadiren okutulurlar."),
    (30, SAG, "Boş Sandalyeler", "Cumhuriyet balosuna altmış davetiye gitti, on dört kişi geldi. On ikisi garson sandı kendini, çünkü kimseyle konuşmadılar. Kalan ikisinden biri kapıdaki bayrağa baktı, birine benzetti, söylemedi. Mutfakta altmış kişilik yemek var.",
     [("Yemeği hastaneye gönder, sebebini düşün.", -4, "q1 k1"), ("Gelmeyenleri listele.", 5, "h2 w-4"), ("İkisine sor: neye benziyor?", -6, "i3 h-1")], "kosk", "1945'ten sonra dünyanın belli üniformalara sabrı kalmamıştı. Terzi suçsuz olabilir, kesim tanıdıktı."),
    (55, SAG, "Aynı Masada Komşular", "Dört komşu bir kentte buluştu. Yıllardır birbirleriyle konuşmuyorlardı, konuyu sen verdin. Bildiri kısa: ortak sınır devriyesi, ortak telsiz, ortak kaygı. Fotoğrafta el sıkışıyorlar. Ataşemiz not düşmüş: “İlk kez gülüyorlar.”",
     [("Beşinci sandalyeyi iste.", -9, "i3 h-3"), ("Sınıra tümen.", 6, "h3 b5 v4"), ("Birini ötekinden ayırmayı dene.", -3, "p-45 i-2")], "bagdatyan", "Barışı bazen ortak korku kurar. Korkulan için bu, tuhaf bir başarıdır."),
    (80, SAG, "Çember", "Dört sınır kapısı aynı sabah kapandı. Tankerler denizde bekliyor, kaptanlar balık tutuyor. Radyonda marş, onlarınkinde senin arananların adresi. Genelkurmay yakıtı hesapladı: on dokuz gün. Maliye hesapladı: on bir. Kapıcı apartmanın kömürünü saydı, kimseye söylemedi.",
     [("Geri adım: komisyon, gözlemci, af.", -25, "k5 w6 i4 h-5 s5"), ("On dokuz gün yeter.", 4, "h6 v10 g8 q-6"), ("Kapıcıyı dinle: önce kömür.", -10, "g-4 b6 p-50")], "zonguldak", "Çember, dışarıdan çizilir gibi görünür. Pergelin ucu hep içeridedir."))):
    f = f"t45_ks_olay{i}"
    ayda(KUA + ko + vu(KU, es) + _nb(f) + _nb("t45_ara"), bayrak(f) + f"country_event = {{ id = t45.{5400 + i} days = 4 }}\n")
    O_(5400 + i, bas, met + K_, [(a, G_("kusatma", d) + E(e), w) for (a, d, e), w in zip(sec, (6, 5, 4))], "GFX_t45_olay_" + res, nt)

# ---------------------------------------------------------------- Aşamalar ve sınavlar
V = "t45_sinav"
TEM = {"R": 1.1, "M": 1.1, "D": 0.8}; BAS = {"R": 48, "M": 38, "D": 32}; SURE = {"R": 15, "M": 16, "D": 20}; TUT = {"R": 9, "M": 10, "D": 10}; OLCEK = {"R": 0.85, "M": 0.75, "D": 0.8}; ESIK = {"R": 30, "M": 28, "D": 25}; SAY = "t45_sinav_ay"
GORUN = {  # aynı ülküden ayrılan iki yol ağaçta aynı anda görünmez
 "turan": _b("t45_yol_turan") + "NOT = { has_completed_focus = T45_toganin_yolu }\n", "kursu": "has_completed_focus = T45_toganin_yolu\n",
 "basyuce": "has_completed_focus = T45_utopya_basyucelik\n", "vicdan": _b("t45_yol_mukaddes") + "NOT = { has_completed_focus = T45_utopya_basyucelik }\n"}
KISA = []; AKTIF = []
for p, y in enumerate(YOLLAR):
    key, der, ko, x, no = y["key"], y["der"], y["ko"], y["x"] - 23, 5000 + 30 * p
    gor = GORUN.get(key, _b("t45_yol_" + key)); KISA.append((y["ad"], "ys_" + y["caglar"][0][0][0][0], gor))
    onceki, sart = [tuple(y["kok"])], ""
    for n, (odaklar, sin) in enumerate(y["caglar"]):
        AC, GE = f"t45_ys_{key}_{n}", f"t45_ys_{key}_{n}_g"; yy = 11 + 2 * n
        basla = bayrak(AC) + f"hidden_effect = {{\n\tset_variable = {{ {V} = {BAS[der] + 4 * n} }}\n\tset_variable = {{ {SAY} = 0 }}\n" + (gir(dsl._g("kusatma", {"R": 7, "M": 4}[der])) + "\n" if der != "D" else "") + (f"\tif = {{\n\t\tlimit = {{\n{gir(KUA + vu(KU, 50), 3)}\n\t\t}}\n\t\tadd_to_variable = {{ var = {V} value = 10 }}\n\t}}\n" if der != "D" else "") + f"\tcountry_event = {{ id = t45.{no + 3 * n} days = 25 random_days = 20 }}\n}}\n" if sin else ""
        for j, (k, ad, acik, et, sm) in enumerate(odaklar):
            k = "ys_" + re.sub("[^a-z0-9_]", "", k.replace("ç", "c").replace("ı", "i"))
            odak(k, ad, acik, simge(sm), x + (0, -1, 1)[j], yy + (j > 0), E(et) + ulku(4) + (basla if j == 0 else (dsl._g("sinav", -4) if sin else "")), onceki if j == 0 else [acan], sure=SURE[der], kosul_=ko + (sart if j == 0 else ""), ai=10)
            FOCUS[-1]["dal"] = gor
            if j == 0: acan = k
            else: onceki = [k] if j == 1 else onceki + [k]
        if not sin: continue
        sart = f"custom_trigger_tooltip = {{\n\ttooltip = {loc(f't45_ys_{key}_{n}_tt', '“' + sin[0] + '” sınavı geçilmiş')}\n\thas_country_flag = {GE}\n}}\n"
        ad, met, sec, sebep, kararlar, gecti, batti, res, nt = sin
        SUR = ko + _b(AC) + _nb(GE) + _b(AC + "_b"); AKTIF.append(SUR)
        sb = [("", TEM[der] + (0.2 * n if der == "R" else 0), "Zaman senin aleyhine işliyor")] + sebep + [(_b(AC + "_ders"), -0.7, "Bedeli bir kez ödendi, ders alındı")] + ([(KUA + vu(KU, 40), 0.5, "Kuşatma: yalnızlık"), (KUA + vu(KU, 70), 0.9, "Kuşatma: çember")] if der != "D" else [])
        kat = f"t45_ysk_{key}_{n}"
        kategori(kat, "Sınav: " + ad, f"{y['ad']} yolunun {n + 1}. sınavı. Baskı: §Y[?TUR.{V}|0]§! / 100\\n\\n§YHer ay sebepler:§!" + dokum(f"Ys{key}{n}", sb) + f"\\n\\nGeçmek için baskıyı {ESIK[der]} sayısının altında {TUT[der]} ay tut (§Y[?TUR.{SAY}|0]§! / {TUT[der]}). 100 olursa bedelini ödersin, sınav yarıdan devam eder. Geçmeden sonraki aşama açılmaz.", oncelik=188, gorunur=SUR.replace("\n", " ").strip())
        ayda(SUR + vu(V, 100) + _nb("t45_ys_bedel"), bayrak(AC + "_ders") + "set_country_flag = { flag = t45_ys_bedel days = 420 value = 1 }\n" + f"set_variable = {{ {V} = 62 }}\ncountry_event = {{ id = t45.{no + 3 * n + 2} days = 2 }}\n")
        ayda(SUR + va(V, ESIK[der]), ekle(SAY, 1)); ayda(SUR + vu(V, ESIK[der]) + vu(SAY, 1), ekle(SAY, -1))
        ayda(SUR + vu(SAY, TUT[der]), bayrak(GE) + f"country_event = {{ id = t45.{no + 3 * n + 1} days = 3 }}\n")
        for k_, s_, _ in sb: ayda(SUR + k_, ekle(V, s_))
        for j, (a, d, bedel, dus, kus, et) in enumerate(kararlar):
            sert = j == len(kararlar) - 1
            karar(kat, f"t45_ys{key}_{n}_{j}", a, d, bedel, "", SUR, "", tekrar={"R": 320, "M": 390, "D": 420}[der], sure=45 if sert else 150, bitince=dsl._g("sinav", -max(3, round(dus * OLCEK[der]))) + (G_("kusatma", kus) if der != "D" else "") + E(et), ai=1 if sert else 3)
        etk = lambda a, k_, et: G_("sinav", a) + (G_("kusatma", k_) if der != "D" else "") + E(et)
        R_ = "GFX_t45_olay_" + res
        O_(no + 3 * n, "Sınav: " + ad, met + K_, [(a, bayrak(AC + "_b") + etk(d, k_, e), w) for (a, d, k_, e), w in zip(sec, (6, 5, 4))], R_, nt)
        O_(no + 3 * n + 1, "Geçildi: " + ad, gecti[0] + K_, [(gecti[1], E(gecti[2]) + ulku(8) + pp(60) + (dsl._g("kusatma", -4) if der != "D" else ""), 10)], R_, nt)
        O_(no + 3 * n + 2, "Bedeli: " + ad, batti[0] + K_, [(batti[1], E(batti[2]) + (dsl._g("kusatma", 5) if der != "D" else ""), 10)], R_, nt)
    k, ad, acik, sm = y["son"]; rid = f"t45_yasayan_{key}"
    fikir(rid, *y["ruh"][:2], "generic_pp_unity_bonus", y["ruh"][2])
    odak("ys_" + k, ad, acik + "\\n\\n§GYolun sonu: bu düzen artık sensiz de yürür.§!", simge(sm), x, 11 + 2 * len(y["caglar"]), fikir_ekle(rid) + bayrak("t45_yol_tamam") + ist(0.05) + f"country_event = {{ id = t45.{no + 25} days = 2 }}\n", onceki, sure=20, kosul_=ko + "date > 1956.6.1\n", ai=10)
    FOCUS[-1]["dal"] = gor
    b = y["bitis"]; O_(no + 25, b[0], b[1] + K_, [(b[2], pp(150), 10)], "GFX_t45_olay_" + b[4], b[3])
    # Ülkenin Düzeni: ortak ağacın yerine bu yola ait altı alan
    AL = ("egitim toprak is sanat ev hayat").split(); SM = "university_2 farmland industry_1 self_management workers_and_farmers_rise national_unity".split()
    for j, (a, d, et) in enumerate(ALAN[key]):
        odak(f"yd_{key}_{AL[j]}", a, d, simge(SM[j]), 24 + 4 * (j % 3), 7 + j // 3, E(et), [f"yd_{key}_{AL[j - 3]}"] if j > 2 else [], sure=16, kosul_=ko, ai=6, filtre=("FOCUS_FILTER_RESEARCH", "FOCUS_FILTER_INDUSTRY", "FOCUS_FILTER_INDUSTRY", "FOCUS_FILTER_POLITICAL", "FOCUS_FILTER_STABILITY", "FOCUS_FILTER_STABILITY")[j])
        FOCUS[-1]["dal"] = gor
S_M.append(f"clamp_variable = {{ var = {V} min = 0 max = 100 }}")
dsl.KESTIRME[-1] = ("Ülküler: 1946 yazından sonra", "dortler_parti_kuruyor")
dsl.KESTIRME += [(a, h, g) for a, h, g in KISA] + [("Ülkenin Düzeni: " + y["ad"], f"yd_{y['key']}_egitim", GORUN.get(y["key"], _b("t45_yol_" + y["key"]))) for y in YOLLAR]
