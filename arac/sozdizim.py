"""Moddaki her anahtarı oyunun kendi belgeleriyle karşılaştırır: bilinmeyen etki, tetikleyici ya da değiştirici kalmasın."""
import os, re, sys
from pathlib import Path
K = Path(os.environ["HOI4_KAYNAK"]); M = Path(__file__).resolve().parent.parent / "mod" / "turkiye1945"
bil = set("decision_category days_re_enable on_monthly_TUR opinion_modifiers initial_value visible_when_empty".split())  # belgede olmayan ama ana oyunda kullanılanlar
for f in (K / "documentation").glob("*"): bil |= set(re.findall(r"\w+", f.read_text(encoding="utf-8", errors="ignore")))
for f in [*(K / "common").rglob("*.txt"), *(K.parent / "common--Hearts of Iron IV" / "events").glob("*.txt"), *(K.parent / "common--Hearts of Iron IV" / "common").rglob("*.txt")]: bil |= set(re.findall(r"(\w+)\s*[=<>]", f.read_text(encoding="utf-8-sig", errors="ignore")))
n = 0
for f in M.rglob("*.txt"):
    if "map" in f.parts or "history" in f.parts: continue
    for i, l in enumerate(f.read_text(encoding="utf-8-sig").splitlines(), 1):
        for k in re.findall(r"(\w+)\s*[=<>]", re.sub(r'"[^"]*"', '""', l.split("#")[0])):
            if k not in bil and not k.startswith(("t45_", "T45_", "TUR_t45")) and not re.fullmatch(r"[A-Z]{3}|\d+|on_daily_TUR|country_event|desc|title|picture|option", k):
                n += 1; print(f"{f.name}:{i} bilinmeyen anahtar: {k}")
print(n, "bilinmeyen anahtar"); sys.exit(bool(n))
