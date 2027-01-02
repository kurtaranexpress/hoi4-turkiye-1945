"""Muhalefetin kendi gücü: Sandık Hesabı'nın, CHP'nin bıraktığı şikâyetlerden gelmeyen satırları. dert.py içe aktarır; secim.py sonra geldiği için adlar düz yazılır.

İlke (Cüneyt): ülke gerçekten iyi yönetilirse Demokratlar iktidara hiç gelmeyebilir. Bu yüzden örgütün katkısı küçüktür: sebepsiz memlekette sonucu çevirmez, sebep varken farkı açar."""
def _v(n, ust=True): return f"check_variable = {{ var = t45_sc_org value = {n} compare = {'greater_than_or_equals' if ust else 'less_than'} }}\n"
def _b(f): return f"has_country_flag = {f}\n"
ACIK = _b("t45_dp_kuruldu") + _b("t45_sc_basladi")
SECIM_DP = [(ACIK + _v(80), 6, "Demokratların kendi emeği: her ilçede açık bir kapı"), (ACIK + _v(55) + _v(80, False), 2, "Demokratların kendi emeği: illerin yarısında tabela"), (ACIK + _v(36, False), -5, "Demokratların kapısı çoğu ilde kapalı"),
            (_b("t45_sc_radyo"), 2, "Radyoda duyulan ses"), (_b("t45_sc_maresal") + "date < 1948.7.20\n", 3, "Mareşal'in adı"), (_b("t45_sc_duzeldi"), -6, "Yanlış sayımı kendi düzelten hükümet"), (_b("t45_sc_liste_yeni"), -3, "Halk Partisi'nin yeni yüzleri")]
