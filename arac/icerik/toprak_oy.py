"""Toprak kanunu dosyasının (irade.py) Sandık Hesabı'na yansıması. dert.py içe aktarır; irade.py ondan sonra geldiği için değişken adları burada düz yazılır.

Defterdeki sayı değil tarladaki iş sayılır: rapor güzel, satır yoksa rapor yanlıştır. Aynı iş iki kez ödenmesin diye ekmek derdinin çözüm satırı, buradaki büyük satırla birlikte çalışmaz."""
def _u(v, n): return f"check_variable = {{ var = t45_ir_{v} value = {n} compare = greater_than_or_equals }}\n"
def _a(v, n): return f"check_variable = {{ var = t45_ir_{v} value = {n} compare = less_than }}\n"
GECTI = "has_country_flag = t45_ir_gecti\n"
COK = GECTI + _u("yer", 55) + _u("s_koy", 20)          # dağıtım yarıyı geçti
DEGIL_COK = "NOT = {\n\tAND = {\n\t\t" + COK.strip().replace("\n", "\n\t\t") + "\n\t}\n}\n"
TOPRAK_DP = [(COK, -14, "Tapusunu alan köylü"), (GECTI + _u("yer", 12) + _a("yer", 55) + _u("s_koy", 20), -8, "Tarlasına ölçü ekibi giren köyler"),
             (GECTI + _a("s_aga", -50), 5, "Toprağı gidecek olanlar onlara yazıldı"), ("has_country_flag = t45_ir_k_istifa\nNOT = { has_country_flag = t45_ir_koylu_baskan }\n", 9, "Partiden ayrılan beyler"), ("has_country_flag = t45_ir_koylu_baskan\n", 3, "Beyler gitti, yerlerine köylü başkanlar geldi"),
             (GECTI + "date > 1946.6.1\n" + _a("yer", 12), 6, "Kanunu duydu, tarlada kimseyi görmedi")]
