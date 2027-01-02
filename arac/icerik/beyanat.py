"""Siyasal beyanatlar: dönemin birebir, kaynaklı sözleri üç katmanda oyuna girer.

BÜYÜK  : tam olay. Oyuncu cevap verir, susturur, cevabı başkasına bırakır ya da kendi beyanatını verir; her yolun sonucu vardır.
ORTA   : bir ya da iki seçenekli kısa olay.
MANŞET : olay açmaz, oyunu durdurmaz. "Günün Gazetesi" karar başlığında son üç manşet okunur.

Kurallar: söz birebir alıntıdır ve kaynağı notta yazar (derleme: arastirma/ klasöründeki beyanat dosyaları). Her beyanat, sözün söylenebildiği
gidişata bağlıdır (hükümet, bayrak, gösterge); koşul tutmuyorsa hiç gelmez. Alternatif gidişatta gerçek kişiye söz uydurulmaz.
Olaylar ortak t45_ara aralığına ve kendi t45_byn_ara aralığına (90 gün) uyar; manşetler ayda en çok bir tane düşer.
Kimlikler 2500-2799. icerik.milli'den önce içe aktarılır.
"""
import dsl
from dsl import *
from icerik.temel import _b, _nb, _TEK, _DEM, _NKOM, _NFAS, NU_, ARA
from icerik.olaylar import O, P
from icerik.surec import S_M

PR = "\\n\\n"
CUNTASIZ = _nb("t45_cunta")
CHP = _TEK + CUNTASIZ                                    # tek parti ya da CHP hükümeti
DPH = _DEM + _b("t45_bayar_secildi") + NU_ + CUNTASIZ    # seçimle gelmiş Demokrat Parti hükümeti
DPM = _TEK + _b("t45_dp_kuruldu") + _nb("t45_dp_yasak") + CUNTASIZ   # DP muhalefette
YER = {"kursu": ("Meclis kürsüsü", P + "opposition_party"), "radyo": ("Radyo", "GFX_report_event_generic_read_write"),
       "gazete": ("Gazete", "GFX_report_event_generic_read_write"), "meydan": ("Meydan", P + "political_rally"),
       "beyanname": ("Beyanname", "GFX_report_event_generic_read_write"), "dis": ("Dış basın", P + "inonu_diplomacy")}
BYN_ARA = "set_country_flag = { flag = t45_byn_ara days = 90 value = 1 }\n"
MANSET = []   # (sıra no, metin)


def _pencere(bas, son): return f"date > {bas}\ndate < {son}\n"


def beyanat(no, ad, yer, bas, son, kosul_, giris, alinti, baglam, secenek, kaynak, resim=None):
    """Tam ya da kısa olay. giris: kim, nerede, ne zaman (anlatıcı). alinti: birebir söz, tırnaksız verilir. kaynak: notta görünür."""
    assert 1 <= len(secenek) <= 4, no
    assert "“" not in alinti and '"' not in alinti, no
    govde = giris + PR + "“" + alinti + "”" + (PR + baglam if baglam else "")
    O(f"t45.{no}", ad, govde, secenek, resim or YER[yer][1], {"n": f"{YER[yer][0]}. Söz birebirdir. Kaynak: {kaynak}"})
    k = _pencere(bas, son) + kosul_ + _nb("t45_ara") + _nb("t45_byn_ara") + _nb(f"t45_byn_{no}")
    S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n\tset_country_flag = t45_byn_{no}\n\t{ARA.strip()}\n\t{BYN_ARA.strip()}\n\tcountry_event = {{ id = t45.{no} days = 1 random_days = 8 }}\n}}")


def manset(bas, son, kosul_, metin):
    """Olay açmayan gazete satırı. metin tek paragraf: tarih ve yer, sonra birebir söz ya da haber."""
    n = len(MANSET) + 1
    loc(f"t45_ms_{n}", "\\n\\n§Y•§! " + metin)
    MANSET.append(n)
    k = _pencere(bas, son) + kosul_ + _nb("t45_ms_ay") + _nb(f"t45_ms_g{n}")
    S_M.append(f"if = {{\n\tlimit = {{\n{gir(k, 2)}\n\t}}\n\tset_country_flag = t45_ms_g{n}\n\tset_country_flag = {{ flag = t45_ms_ay days = 25 value = 1 }}\n"
               f"\tset_variable = {{ t45_ms3 = t45_ms2 }}\n\tset_variable = {{ t45_ms2 = t45_ms1 }}\n\tset_variable = {{ t45_ms1 = {n} }}\n}}")


def bitir():
    """Manşet başlığını ve seçici metinleri yazar; bütün beyanatlar tanımlandıktan sonra çağrılır."""
    if not MANSET: return
    loc("t45_ms_bos", "")
    kategori("t45_gazete", "Günün Gazetesi", "Ankara'ya gelen gazetelerin son manşetleri. Okumak için durman gerekmez; cevap gerektiren söz ayrıca önüne gelir."
             "[Root.GetT45Manset1][Root.GetT45Manset2][Root.GetT45Manset3]", "generic_political_actions", 40)
    s = ""
    for i in (1, 2, 3):
        s += f"defined_text = {{\n\tname = GetT45Manset{i}\n" + "".join(
            f"\ttext = {{\n\t\ttrigger = {{ check_variable = {{ t45_ms{i} = {n} }} }}\n\t\tlocalization_key = t45_ms_{n}\n\t}}\n" for n in MANSET) + "\ttext = { localization_key = t45_ms_bos }\n}\n"
    yaz("common/scripted_localisation/t45_beyanat.txt", s)


# ---------------------------------------------------------------- beyanatlar (derleme geldikçe buraya eklenir)

bitir()
