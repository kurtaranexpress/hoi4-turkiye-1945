"""Üst çubuktaki sekme şeridinin düzeni. Çizim (arayuz_ciz.py) ve yerleşim (icerik/arayuz.py) aynı listeyi okur.

(ad, oyundaki düğme, yazı, genişlik, soluk mu). Genişlikler Oswald 14 ile ölçülüp elle yuvarlandı.
Sıra oyunun kendi sırası değil: önce memleketin işleri, sonda harp işleri. Harp sekmeleri bir kapağın arkasında durur.
"""
BAS = -113   # country_menu_window içinde ilk sekmenin x'i: bayrağın hemen sağı
Y = 7        # sekmelerin y'si; şerit dokuda 42-80 arası
YUK = 36
KABINE = 138  # Bakanlar Kurulu sekmesinin genişliği (betik arayüzünden gelir, Kararlar'dan sonra durur)
ARA = 18     # harp işlerinden önceki boşluk
SEKME = [
    ("kararlar", "decisionview_button", "KARARLAR", 116, False),
    ("kabine", None, "BAKANLAR KURULU", KABINE, False),
    ("partiler", None, "PARTİLER", 84, False),
    ("ilim", "technology_button", "İLİM", 52, False),
    ("disisleri", None, "DIŞİŞLERİ", 86, False),
    ("ulkeler", "diplomacy_button", "ÜLKELER", 72, False),
    ("ticaret", "trade_button", "TİCARET", 74, False),
    ("imar", "construction_button", "İMAR", 56, False),
    ("uretim", "production_button", "ÜRETİM", 70, True),
    ("birlikler", "deployment_button", "BİRLİKLER", 84, True),
    ("ikmal", "logistics_button", "İKMAL", 60, True),
    ("subaylar", "officer_corp_button", "SUBAYLAR", 82, True),
]
EMNIYET = 56  # istihbarat düğmesinin yeri: La Résistance yoksa oyun onu gizler ve sonrakileri bu kadar sola çeker


def yerler():
    """{ad: x}. İstihbarat düğmesi Kararlar ile sonraki kap arasında oyunun beklediği 56 pikseli tutar; kabın içindekiler buna göre yazılır."""
    x, r = BAS, {}
    for ad, _, _, w, soluk in SEKME:
        if soluk and "harp" not in r: x += ARA; r["harp"] = x
        r[ad] = x; x += w
    r["son"] = x
    return r


def ust_cubuk(t):
    """Oyunun topbar.gui metninde düğmeleri yazılı sekmelere çevirir ve şeride dizer. Düğmelerin adı, kısayolu ve işi aynı kalır."""
    import re
    y = yerler(); w = {ad: g for ad, _, _, g, _ in SEKME}

    def oge(ad, x, yy, resim=None):
        nonlocal t
        m = re.search(r'name\s*=\s*"?%s"?\s' % ad, t); assert m, f"topbar.gui içinde {ad} yok"
        a = t.rfind("{", 0, m.start()); b, d = a, 0
        while True:  # ögenin kapanan ayracı
            d += {"{": 1, "}": -1}.get(t[b], 0); b += 1
            if d == 0: break
        s = t[a:b]; s, n = re.subn(r"(?m)^([^#\n]*)position\s*=\s*\{[^}]*\}", lambda q: f"{q[1]}position = {{ x = {x} y = {yy} }}", s, 1); assert n, ad  # yorum satırları atlanır
        if resim: s, n = re.subn(r'(?m)^([^#\n]*)(quadTextureSprite|spriteType)\s*=\s*"[^"]*"', lambda q: f'{q[1]}quadTextureSprite = "{resim}"', s, 1); assert n, ad
        t = t[:a] + s + t[b:]

    for ad, dugme, _, _, _ in SEKME:
        if dugme: oge(dugme, y[ad], Y, f"GFX_t45_sekme_{ad}")
    k = y["kararlar"] + w["kararlar"] - 32  # sayaçlar yazının sağında, ayrı durur
    for ad, x, yy in (("decision_view_alert_glow", -9000, -9000), ("production_button_glow", -9000, -9000),
                      ("decisionview_amount_timeout_bg", k + 18, Y + 9), ("decisionview_amount_timeout_items", k + 16, Y + 9),
                      ("decisionview_amount_to_take_bg", k, Y + 9), ("decisionview_amount_to_take_items", k - 2, Y + 9),
                      ("prototype_rewards_aquired_bg", y["ilim"] + w["ilim"] - 12, Y + 18), ("prototype_rewards_aquired", y["ilim"] + w["ilim"] - 14, Y + 18),
                      ("non_delivering_contracts", y["ticaret"] + w["ticaret"] - 12, Y + 2), ("delivering_contracts", y["ticaret"] + w["ticaret"] - 12, Y + 18)):
        oge(ad, x, yy)
    return t
