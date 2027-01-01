"""Ana oyunun dosyalarından doğrulama listeleri. Yol: HOI4_KAYNAK ortam değişkeni (oyun klasörü)."""
import os, re, glob
from functools import lru_cache
K = os.environ.get("HOI4_KAYNAK", "/home/claude/cbrzeczysz/hoi4-history")
def oku(p): return open(p, encoding="utf-8-sig", errors="replace").read()
@lru_cache(None)
def fikirler():
    r = set()
    for f in glob.glob(K + "/common/ideas/*.txt"): r |= set(re.findall(r"^\s*([\w]+)\s*=\s*\{", oku(f), re.M))
    return r
@lru_cache(None)
def sprite():
    r = set()
    for f in glob.glob(K + "/interface/**/*.gfx", recursive=True): r |= set(re.findall(r'name\s*=\s*"?(GFX_[\w\-.]+)', oku(f)))
    for f in glob.glob(K + "/common/characters/*.txt"): r |= set(re.findall(r'(?:large|small)\s*=\s*"?(GFX_[\w\-.]+)', oku(f)))
    return r
@lru_cache(None)
def anahtar(alt):
    r = set()
    for f in glob.glob(f"{K}/{alt}/**/*.txt", recursive=True): r |= set(re.findall(r"^\s*([\w]+)\s*=\s*\{", oku(f), re.M))
    return r
CWT = os.environ.get("CWT_KURAL", "/home/claude/cwtools/cwtools-hoi4-config/Config")
@lru_cache(None)
def sozluk():
    """Ana oyunda geçen bütün anahtarlar: kaba ama etkili bir yazım denetimi."""
    r = set()
    for d in ("common", "events", "history"):
        for f in glob.glob(f"{K}/{d}/**/*.txt", recursive=True): r |= set(re.findall(r"([\w]+)\s*[=<>]", oku(f)))
    for f in glob.glob(CWT + "/**/*.cwt", recursive=True): r |= set(re.findall(r"\balias\[\w+:(\w+)\]", oku(f))) | set(re.findall(r"^\s*(\w+)\s*=", oku(f), re.M))
    return r
@lru_cache(None)
def degistirici():
    r = set(re.findall(r"^\s*\"?(\w+)", "\n".join(oku(f) for f in glob.glob(CWT + "/modifiers.cwt")), re.M))
    for d in ("ideas", "bop", "country_leader", "national_focus", "autonomous_states"):
        for f in glob.glob(f"{K}/common/{d}/*.txt"):
            r |= set(re.findall(r"^\s*([a-z]\w+)\s*=\s*-?[\d.]+", oku(f), re.M))
    return r

@lru_cache(None)
def kural_adlari(tur):
    r = set()
    for f in glob.glob(CWT + "/**/*.cwt", recursive=True): r |= set(re.findall(r"\balias\[" + tur + r":(\w+)\]", oku(f)))
    return r
