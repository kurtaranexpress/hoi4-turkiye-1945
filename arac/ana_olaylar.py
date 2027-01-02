"""Ana oyunun 1936-45 olaylarını kapatır: replace_path ile hiçbiri yüklenmez, kimlikleri boş gölge olarak durur.
Böylece ana oyunun odak, karar ve on_actions dosyalarındaki çağrılar hata vermeden boşa düşer.
Liste oyun klasöründen bir kez çıkarılır: python3 -I ana_olaylar.py <events klasörü> <decisions/TUR.txt>"""
import re, sys, glob, json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ana_olaylar.json")
TUR = "country_event|news_event|state_event|unit_leader_event|operative_leader_event"
def cikar(klasor):
    ns, ol = [], {}
    for f in sorted(glob.glob(klasor + "/*.txt")):
        t = re.sub(r"#[^\n]*", "", open(f, encoding="utf-8-sig", errors="replace").read())
        t = re.sub(r'"[^"\n]*"', '""', t)
        ns += re.findall(r"^\s*add_namespace\s*=\s*([\w.\-]+)", t, re.M)
        d = 0
        for m in re.finditer(r"[{}]|\b(" + TUR + r")\s*=\s*(?=\{)", t):
            if m.group(1):
                if d == 0:
                    # üst düzey olay: ilk derinlik 1 'id'
                    i, k = t.index("{", m.end() - 1), 0
                    for x in re.finditer(r"[{}]|\bid\s*=\s*([\w.\-]+)", t[i:]):
                        if x.group(1):
                            if k == 1: ol[x.group(1)] = m.group(1); break
                        else:
                            k += 1 if x.group() == "{" else -1
                            if not k: print("kimliksiz olay", f); break
            else: d += 1 if m.group() == "{" else -1
        if d: print("parantez", f, d)
    json.dump({"ns": sorted(set(ns)), "olay": ol}, open(B, "w"), indent=0, sort_keys=True)
    print(len(set(ns)), "ad alanı", len(ol), "olay")
def kararlar(dosya):
    """Ana oyunun Türkiye kararları (1936 ağacına bağlı) da gölgelenir: {kategori: {karar: görev mi}}"""
    t = re.sub(r"#[^\n]*", "", open(dosya, encoding="utf-8-sig", errors="replace").read())
    r, d, kat, kar = {}, 0, None, None
    for m in re.finditer(r"([\w.\-]+)\s*=\s*\{|[{}]|\bdays_mission_timeout\b", t):
        s = m.group()
        if s == "}": d -= 1
        elif s == "days_mission_timeout":
            if d == 2: r[kat][kar] = 1
        else:
            if d == 0: kat = m.group(1); r.setdefault(kat, {})
            elif d == 1: kar = m.group(1); r[kat][kar] = 0
            d += 1
    v = json.load(open(B)); v["karar"] = r; json.dump(v, open(B, "w"), indent=0, sort_keys=True)
    print(sum(map(len, r.values())), "karar", "parantez", d)
def karar_metin():
    G = " days_mission_timeout = 1 activation = { always = no }"
    return "# Ana oyunun 1936 Türkiye kararları bu senaryoda kapalıdır. arac/ana_olaylar.py üretir.\n" + "\n".join(
        k + " = {\n" + "\n".join(f"\t{a} = {{ icon = generic_decision allowed = {{ always = no }} available = {{ always = no }}{G if g else ''} }}" for a, g in v.items()) + "\n}"
        for k, v in json.load(open(B))["karar"].items()) + "\n"
PRU = ("PRU_start_military_conflict_with_ecuador", "PRU_force_peace_ecuador_good", "PRU_force_peace_ecuador_bad")  # 1941 savaşını 1945'te açan kararlar
def peru_metin():
    return "# Ana oyunun 1941 Peru-Ekvador savaşı bu senaryoda kapalıdır. arac/ana_olaylar.py üretir.\nPRU_pastaza_conflict = {\n" + "\n".join(
        f"\t{a} = {{ icon = generic_decision allowed = {{ always = no }} available = {{ always = no }} }}" for a in PRU) + "\n}\n"
def almanya_tarihi(kaynak_dosya):
    """1939 açılışının Almanya'ya yazdığı 40 puanlık dünya gerilimini çıkarır. Dosyanın gerisi ana oyunundur; depoya girmez, yalnız kurulumda durur."""
    t = open(kaynak_dosya, encoding="utf-8-sig").read()
    t, n = re.subn(r"\tadd_named_threat = \{[^}]*1939_bookmark_threat[^}]*\}\n", "", t)
    assert n == 1, "GER tarih dosyası değişmiş"
    return t
def turkiye_tarihi(kaynak_dosya):
    """Ülke seçme ekranındaki sıradaki seçim, oyunun 1939 kaydından hesaplanıp Şubat 1944 çıkıyordu. Son seçim 28 Şubat 1943, süre dört yıl."""
    t = open(kaynak_dosya, encoding="utf-8-sig").read()
    t, n = re.subn(r'last_election = "19\d\d\.\d+\.\d+"\n(\s*election_frequency = \d+\n)?', 'last_election = "1943.2.28"\n\telection_frequency = 48\n', t)
    assert n == 2, "TUR tarih dosyası değişmiş"
    return t
def metin():
    v = json.load(open(B))
    return "\n".join(["# Ana oyunun olayları bu senaryoda kapalıdır. arac/ana_olaylar.py üretir."] +
        [f"add_namespace = {n}" for n in v["ns"]] +
        [f"{t} = {{ id = {i} hidden = yes is_triggered_only = yes trigger = {{ always = no }} }}" for i, t in sorted(v["olay"].items())]) + "\n"
if __name__ == "__main__": cikar(sys.argv[1]); kararlar(sys.argv[2])
