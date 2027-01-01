#!/usr/bin/env python3
"""Kapsam denetimi: her etki, oyunun belgelerinde izin verilen kapsamda mı çağrılıyor?
İlk oyun içi denemede 1945 kurulumunu durduran hata bu türdendi (betik etkisi boş kapsamda çağrılmıştı)."""
import re, sys, os
import kaynak, denetle as D
md = kaynak.oku(kaynak.K + "/documentation/effects_documentation.md")
EV = {}
for b in re.split(r"^## ", md, flags=re.M)[1:]:
    m = re.search(r"Supported Scopes?: *(.+)", b)
    if m: EV.setdefault(b.split("\n")[0].strip(), set()).update(x.strip().upper() for x in m.group(1).split(","))
SE = {}
for y, a in D.dosya.items():
    if "scripted_effects" in y:
        for k, _, v in a: SE[k] = v
UL, EY, KI, BOS = "COUNTRY", "STATE", "CHARACTER", "NONE"
KOSUL = {"limit", "trigger", "available", "visible", "allowed", "ai_chance", "ai_will_do", "modifier", "activation", "cancel_trigger", "bypass"}
S, gorulen, say = set(), set(), 0
def ic(k, s, r):
    if re.fullmatch(r"[A-Z]{3}", k): return UL
    if re.fullmatch(r"\d+|KARS_ID", k) or re.search(r"(every|random)_\w*state$|capital_scope", k): return EY
    if re.search(r"(every|random)_\w*(country|ally|member|subject|enemy)\w*$", k) or k in ("owner", "controller", "overlord", "OWNER", "OVERLORD"): return UL
    if re.search(r"(every|random)_\w*(leader|character|commander|operative)", k): return KI
    if k == "ROOT": return r
    return None
def yuru(a, s, r, yer, liste=False):
    global say
    for k, o, v in a:
        if not isinstance(k, str) or k in KOSUL: continue
        if k in SE and v == "yes":
            if s == BOS: S.add(f"{yer}: {k} boş kapsamda")
            if (k, s) not in gorulen: gorulen.add((k, s)); yuru(SE[k], s, s, k)
            continue
        if k in EV:
            say += 1
            if "ANY" not in EV[k] and s not in EV[k]: S.add(f"{yer}: {k} {s} kapsamında, izinli: {', '.join(sorted(EV[k]))}")
        if isinstance(v, list):
            y = None if liste else ic(k, s, r)
            if y: yuru(v, y, r, yer)
            elif k in ("if", "else", "else_if", "hidden_effect", "random_list", "random", "option", "immediate", "after", "effect_tooltip") or liste: yuru(v, s, r, yer, k == "random_list")
for y, a in D.dosya.items():
    if "ana_oyun" in y or y.endswith("/TUR.txt"): continue
    if y.startswith("events"):
        for k, _, v in a:
            if isinstance(v, list): yuru([x for x in v if x[0] in ("option", "immediate", "after")], UL, UL, D.al(v, "id")[0] if D.al(v, "id") else y)
    elif "on_actions" in y:
        for _, _, v in a:
            for k, _, w in v:
                for e in D.al(w, "effect"): yuru(e, UL if re.search(r"_[A-Z]{3}$", k) else BOS, BOS, k)
    elif "bookmarks" in y:
        for t, k, v in D.gez(a):
            if k == "effect": yuru(v, BOS, BOS, y)
    else:
        for t, k, v in D.gez(a):
            if k in ("completion_reward", "complete_effect", "remove_effect", "timeout_effect", "cancel_effect", "on_add", "on_remove", "on_activate") and isinstance(v, list): yuru(v, UL, UL, f"{y} {t[-1] if t else ''}")
for x in sorted(S): print(x)
print(f"kapsam: {say} etki çağrısı, {len(SE)} betik etkisi, {len(S)} sorun")
