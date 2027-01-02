"""Mod kimliği, başlangıç tarihi, dünya kurulumu, aylık döngü."""
from dsl import *

# --- Kimlik ------------------------------------------------------------------
yaz("descriptor.mod", '''
version="0.2.0"
tags={
	"Alternative History"
	"Events"
	"National Focuses"
	"Historical"
}
name="Türkiye 1945"
supported_version="OYUN_SURUMU"
replace_path="events"
''')
import ana_olaylar
yaz("events/00_ana_oyun_kapali.txt", ana_olaylar.metin())
yaz("common/decisions/TUR.txt", ana_olaylar.karar_metin())
yaz("common/decisions/PRU.txt", ana_olaylar.peru_metin())
import os
_GER = os.path.join(os.environ.get("HOI4_KAYNAK", ""), "history/countries/GER - Germany.txt")
_TUR = os.path.join(os.environ.get("HOI4_KAYNAK", ""), "history/countries/TUR - Turkey.txt")
if os.path.exists(_TUR): yaz("history/countries/TUR - Turkey.txt", ana_olaylar.turkiye_tarihi(_TUR))
if os.path.exists(_GER): yaz("history/countries/GER - Germany.txt", ana_olaylar.almanya_tarihi(_GER))
else: print("UYARI: oyun klasörü yok, Almanya'nın tarih dosyası yenilenmedi; dünya gerilimi 40 puan yüksek açılır")
loc("t45_gerilim", "Paylaşılamayan Avrupa")
yaz("common/defines/t45_defines.lua", 'NDefines.NGame.END_DATE = "1963.1.1.1"')

loc("T45_BOOKMARK_NAME", "Türkiye 1945")
loc("T45_BOOKMARK_DESC", "7 Haziran 1945. Avrupa'da savaş bir ay önce bitti. Moskova'da Molotov, Büyükelçi Selim Sarper'in karşısına Kars, Ardahan ve Boğazlar'la çıkıyor. Aynı gün Ankara'da dört milletvekili, partilerine demokrasi isteyen bir önerge veriyor. Bundan sonrası sende.")
loc("T45_TUR_DESC", "Türkiye savaşa girmedi ama savaşı yaşadı: bir milyona yakın asker silah altında, ekmek hâlâ karneyle; kasada altın var, sofrada yok. Millî Şef İnönü'nün önünde üç soru var. Sovyet talepleri nasıl karşılanacak? Tek parti nasıl bitecek, ya da bitecek mi? Ve bu ülke kendi hikâyesini hangi dille anlatacak?")
loc("T45_OTHER_DESC", "Savaş bitti, barış henüz gelmedi. Bu senaryo Türkiye için tasarlandı; öteki ülkeler sade bir içerikle gelir.")
yaz("common/bookmarks/t45_turkiye.txt", '''
bookmarks = {
	bookmark = {
		name = "T45_BOOKMARK_NAME"
		desc = "T45_BOOKMARK_DESC"
		date = 1945.6.7.12
		picture = "GFX_t45_senaryo"
		default_country = "TUR"
		TUR = {
			history = "T45_TUR_DESC"
			ideology = neutrality
			ideas = { t45_silah_altinda t45_milli_sef t45_koy_enstituleri }
			focuses = { T45_molotovun_talepleri T45_dortlu_takrir T45_ciftciyi_topraklandirma }
		}
		"---" = { history = "T45_OTHER_DESC" }
		effect = {
			randomize_weather = 19450607
		}
	}
}
''')

# --- Oyun kuralları -------------------------------------------------------------
loc("T45_GRUP", "Türkiye 1945")


def kural(id, ad, secenek):
    loc(id + "_ad", ad)
    s = [f'{id} = {{\n\tname = "{id}_ad"\n\tgroup = "T45_GRUP"']
    for i, (o, a, d) in enumerate(secenek):
        loc(f"{id}_{o}", a); loc(f"{id}_{o}_desc", d)
        s.append(f'\t{"default" if i == 0 else "option"} = {{\n\t\tname = {o}\n\t\ttext = "{id}_{o}"\n\t\tdesc = "{id}_{o}_desc"\n\t}}')
    yaz("common/game_rules/t45_kurallar.txt", "\n".join(s) + "\n}\n")


kural("t45_stalin", "Stalin'in sabrı", [
    ("TARIHI", "Tarihî", "Sovyet baskısı 1945-46'daki gibi yükselir; dengeyi tutturursan savaşsız atlatırsın."),
    ("SAKIN", "Sakin", "Baskı yavaş artar. Hikâyeyi görmek isteyenler için."),
    ("SERT", "Sert", "Her hata pahalıya patlar. Batı'nın desteği olmadan dayanmak çok zordur.")])
kural("t45_abd", "1948 ABD seçimi", [
    ("TRUMAN", "Truman kazanır", "Gazetelerin yanıldığı gece."),
    ("DEWEY", "Dewey kazanır", "Cumhuriyetçiler Beyaz Saray'a döner; Türkiye'ye yardım sürer, pazarlık sertleşir."),
    ("WALLACE", "Wallace kazanır", "Moskova'yla uzlaşma arayan bir başkan. Türkiye yalnızlaşabilir.")])
kural("t45_yunan", "Yunan iç savaşı", [
    ("SERBEST", "Cephede belli olsun", "Savaşı ordular ve senin yardımların belirler."),
    ("TARIHI", "Hükümet kazanır", "1949 sonbaharında sürmekteyse hükümet üstün gelir."),
    ("DSE", "Demokratik Ordu kazanır", "1949 sonbaharında sürmekteyse Vafiadis'in ordusu Atina'ya girer.")])
kural("t45_sscb", "Sovyetler Birliği'nin kaderi", [
    ("ACIK", "Kapı açık", "Sovyet Çatlağı 100'e ulaşırsa birlik dağılır. Yalnız Moskova'nın kendi krizinde: Stalin'in ölümünden sonra, savaşta ya da çatlak erken 60'a varıp 17. madde okunursa."),
    ("TARIHI", "Dağılmaz", "Çatlak ne kadar büyürse büyüsün birlik ayakta kalır."),
    ("KAOS", "Stalin'den sonra tufan", "5 Mart 1953 çatlağı bir anda büyütür.")])
kural("t45_cin", "Çin iç savaşı", [
    ("MAO", "Mao kazanır", "1949'da Halk Cumhuriyeti ilan edilir."),
    ("CAN", "Çan Kay-şek kazanır", "Milliyetçiler anakarada kalır.")])

# --- Görüş etkileri ----------------------------------------------------------------
OP = {"t45_dostluk": ("Ankara ile dostluk", 40), "t45_ittifak": ("Ankara ile ittifak", 80), "t45_gerginlik": ("Ankara ile gerginlik", -40),
      "t45_dusmanlik": ("Ankara'ya düşmanlık", -90), "t45_yardim": ("Ankara'nın yardımı", 25), "t45_talepler": ("Kars, Ardahan ve Boğazlar", -60)}
for k, (a, v) in OP.items(): loc(k, a)
yaz("common/opinion_modifiers/t45_gorusler.txt", "opinion_modifiers = {\n" + "\n".join(f"\t{k} = {{ value = {v} }}" for k, (a, v) in OP.items()) + "\n}")

# --- Geçim sıkıntısının yansıması -----------------------------------------------------
loc("t45_gecim_dm", "Çarşı Pazar"); loc("t45_gecim_dm_desc", "Şeker, kömür, kira ve ekmek. Geçim Sıkıntısı 30'un üstüne çıktıkça istikrar düşer ve siyasi güç erir; 30'un altında halkın yüzü güler.")
loc("t45_golge_dm", "Kuzeyin Gölgesi"); loc("t45_golge_dm_desc", "Sovyet Baskısı arttıkça halk savunmaya kenetlenir, ama hükümetin eli kolu bağlanır.")
yaz("common/dynamic_modifiers/t45_dinamik.txt", '''
t45_gecim_dm = {
	enable = { always = yes }
	icon = "GFX_idea_generic_agrarian_society"
	stability_factor = t45_gecim_istikrar
	political_power_factor = t45_gecim_siyaset
}
t45_golge_dm = {
	enable = { always = yes }
	icon = "GFX_idea_generic_foreign_capital"
	war_support_factor = t45_golge_savas
	political_power_factor = t45_golge_siyaset
}
''')
yaz("common/scripted_effects/t45_gostergeler.txt", '''
# Göstergeler 0-100 arasıdır: t45_soviet, t45_west, t45_hard
t45_gecim_yansit = {
	set_variable = { t45_gecim_istikrar = 30 }
	subtract_from_variable = { t45_gecim_istikrar = t45_hard }
	multiply_variable = { t45_gecim_istikrar = 0.003 }
	set_variable = { t45_gecim_siyaset = t45_gecim_istikrar }
	set_variable = { t45_golge_savas = t45_soviet }
	multiply_variable = { t45_golge_savas = 0.002 }
	set_variable = { t45_golge_siyaset = t45_soviet }
	multiply_variable = { t45_golge_siyaset = -0.002 }
}
t45_kelepce = {
	clamp_variable = { var = t45_soviet min = 0 max = 100 }
	clamp_variable = { var = t45_west min = 0 max = 100 }
	clamp_variable = { var = t45_hard min = 0 max = 100 }
	clamp_variable = { var = t45_subay min = 0 max = 100 }
	clamp_variable = { var = t45_pasa min = 0 max = 100 }
	clamp_variable = { var = t45_catlak min = 0 max = 100 }
	t45_gecim_yansit = yes
}
''')

# --- Denge -------------------------------------------------------------------------
loc("t45_rejim", "Tek Parti mi, Çok Parti mi?"); loc("t45_rejim_desc", "1945'ten sonra her siyasi adım bu teraziye konuyor.")
loc("t45_tek_parti", "Tek Parti"); loc("t45_cok_parti", "Çok Parti")
loc("t45_rejim_kategori", "Rejim Terazisi"); loc("t45_rejim_kategori_desc", "Terazi sola kaydıkça Ankara daha hızlı karar alır ama toplum kapanır. Sağa kaydıkça istikrar ve Batı'nın güveni artar ama muhalefetle yaşamayı öğrenmek gerekir.")
R = [("t45_r_orta", -0.15, 0.15, "Geçiş Dönemi", "political_power_factor = -0.05", None),
     ("t45_r_t3", -1, -0.75, "Demir Yumruk", "political_power_factor = 0.2\nstability_factor = -0.1\nresearch_speed_factor = -0.05", "t"),
     ("t45_r_t2", -0.75, -0.45, "Millî Şef Düzeni", "political_power_factor = 0.1\nstability_factor = -0.03", "t"),
     ("t45_r_t1", -0.45, -0.15, "Gevşeyen Tek Parti", "political_power_factor = 0.05", "t"),
     ("t45_r_c1", 0.15, 0.45, "Muhalefet Mecliste", "stability_factor = 0.03\npolitical_power_factor = -0.03", "c"),
     ("t45_r_c2", 0.45, 0.75, "Serbest Seçim", "stability_factor = 0.07\nresearch_speed_factor = 0.03", "c"),
     ("t45_r_c3", 0.75, 1, "Çoğulcu Cumhuriyet", "stability_factor = 0.12\nresearch_speed_factor = 0.05\npolitical_power_factor = -0.05", "c")]
def _r(r):
    loc(r[0], r[3])
    return f"range = {{\n\tid = {r[0]}\n\tmin = {r[1]}\n\tmax = {r[2]}\n\tmodifier = {{\n{gir(r[4], 2)}\n\t}}\n}}"
yaz("common/bop/t45_rejim.txt", "t45_rejim = {\n\tinitial_value = -0.6\n\tleft_side = t45_tek_parti\n\tright_side = t45_cok_parti\n\tdecision_category = t45_rejim_kategori\n" +
    gir(_r(R[0])) + "\n\tside = {\n\t\tid = t45_tek_parti\n\t\ticon = GFX_bop_ITA_grand_council_side\n" + gir("\n".join(_r(r) for r in R if r[5] == "t"), 2) +
    "\n\t}\n\tside = {\n\t\tid = t45_cok_parti\n\t\ticon = GFX_bop_ITA_democratic_side\n" + gir("\n".join(_r(r) for r in R if r[5] == "c"), 2) + "\n\t}\n}")

# --- Dünya ------------------------------------------------------------------------------
TRANSFER = {
    "POL": [10, 85, 86, 87, 88, 90, 92, 97, 98, 762, 807, 63, 66, 67, 68, 5],
    "SOV": [89, 91, 93, 94, 95, 96, 784, 763, 73, 78, 80, 766, 146, 147, 722],
    "CZE": [9, 69, 70, 71, 72, 74, 75, 664, 972], "AUS": [4, 152, 153, 848, 975, 976],
    "WGR": [42, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 909, 978], "DDR": [60, 61, 62, 64, 65],
    "ROM": [76, 79, 81, 82, 83, 84, 46, 971], "HUN": [43, 154, 155], "ALB": [44, 805, 934], "YUG": [163, 852, 102], "GRE": [185],
    "ENG": [273, 448, 449, 450, 451, 661, 662, 663, 550, 559, 844, 164], "ETH": [271] + list(range(835, 844)), "TUR": [799],
    "BEL": [977, 980], "DEN": [37, 99, 910, 911, 912],
}
BASKENT = {"POL": 10, "CZE": 9, "AUS": 4, "WGR": 51, "DDR": 64, "ALB": 44, "ETH": 271}
#      tag: (ideoloji, {oranlar}, lider, alt ideoloji, portre, seçim)
def _p(d, n, f, k): return f"democratic = {d} neutrality = {n} fascism = {f} communism = {k}"
LIDER = {
    "USA": ("democratic", _p(92, 6, 1, 1), "Harry S. Truman", "liberalism", "GFX_portrait_Harry_S_Truman"),
    "ENG": ("democratic", _p(92, 4, 1, 3), "Winston Churchill", "conservatism", "GFX_portrait_ENG_winston_churchill"),
    "FRA": ("democratic", _p(68, 6, 0, 26), "Charles de Gaulle", "conservatism", "GFX_portrait_FRA_charles_de_gaulle"),
    "YUG": ("communism", _p(8, 7, 0, 85), "Josip Broz Tito", "leninism", "GFX_portrait_YUG_josip_broz_tito"),
    "ALB": ("communism", _p(4, 10, 0, 86), "Enver Hoca", "stalinism", "GFX_portrait_Enver_Hoxha"),
    "BUL": ("communism", _p(20, 15, 0, 65), "Georgi Dimitrov", "stalinism", "GFX_portrait_BUL_georgi_dimitrov"),
    "CZE": ("democratic", _p(60, 2, 0, 38), "Edvard Beneš", "socialism", "GFX_portrait_Edvard_Benes"),
    "AUS": ("democratic", _p(90, 4, 1, 5), "Karl Renner", "socialism", "GFX_portrait_AUS_karl_renner"),
    "DDR": ("communism", _p(20, 5, 5, 70), "Wilhelm Pieck", "stalinism", "GFX_portrait_Wilhelm_Pieck"),
    "WGR": ("democratic", _p(80, 8, 6, 6), "Müttefik Kontrol Konseyi", "conservatism", "GFX_Portrait_Europe_Generic_1"),
    "POL": ("communism", _p(25, 15, 0, 60), "Bolesław Bierut", "stalinism", "GFX_Portrait_Europe_Generic_2"),
    "ROM": ("communism", _p(25, 20, 0, 55), "Petru Groza", "marxism", "GFX_Portrait_Europe_Generic_3"),
    "HUN": ("communism", _p(40, 10, 0, 50), "Mátyás Rákosi", "stalinism", "GFX_Portrait_hungary_matyas_rakosi"),
    "ITA": ("democratic", _p(62, 6, 4, 28), "Ferruccio Parri", "liberalism", "GFX_Portrait_Europe_Generic_1"),
    "GRE": ("democratic", _p(58, 12, 2, 28), "Petros Vulgaris", "conservatism", "GFX_Portrait_Europe_Generic_2"),
}
TEKNIK = """infantry_weapons infantry_weapons1 infantry_weapons2 improved_infantry_weapons improved_infantry_weapons_2 advanced_infantry_weapons infantry_at infantry_at2 support_weapons support_weapons2 support_weapons3 support_weapons4
motorised_infantry mechanised_infantry basic_machine_tools improved_machine_tools advanced_machine_tools assembly_line_production construction1 construction2 construction3 construction4 excavation1 excavation2 excavation3 excavation4
fuel_silos fuel_refining fuel_refining2 fuel_refining3 electronic_mechanical_engineering radio improved_radio advanced_radio radio_detection cavity_magnatron centimetric_radar mechanical_computing computing_machine improved_computing_machine
tech_support tech_engineers tech_engineers2 tech_engineers3 tech_recon tech_recon2 tech_recon3 tech_maintenance_company tech_maintenance_company2 tech_field_hospital tech_field_hospital2 tech_logistics_company tech_logistics_company2 tech_signal_company tech_signal_company2""".split()
fikir("t45_zafer_ordusu", "Berlin'den Dönen Ordu", "Göğüsleri madalya dolu, çizmeleri delik. Dünyada bundan kalabalık bir ordu yok.", "generic_morale_bonus", "army_attack_factor = 0.1\narmy_org_factor = 0.1\nexperience_gain_army_factor = 0.1")
fikir("t45_yikik_birlik", "Yıkık Şehirler, Yirmi Yedi Milyon Ölü", "Zafer kürsüsünün arkasında Smolensk, Minsk, Kiev: bacalar ayakta, evler yok.", "generic_disjointed_gov", "industrial_capacity_factory = -0.2\nconscription_factor = -0.15\nsupply_consumption_factor = 0.1")
fikir("t45_borclu_imparatorluk", "Borçlu İmparatorluk", "Londra savaşı kazandı, kasayı kaybetti. Ekmek bile karneye girecek.", "generic_disjointed_gov", "industrial_capacity_factory = -0.15\nconsumer_goods_factor = 0.08")
s = ["""# Haziran 1945 dünyası. Yalnızca bu senaryoda çalışır.
t45_dunyayi_kur = {
	if = {
		limit = { NOT = { has_global_flag = t45_active } }
		set_global_flag = t45_active
		# Eski ittifaklar biter
		every_country = {
			limit = { is_faction_leader = yes }
			dismantle_faction = yes
		}
		GER = { delete_unit = { disband = yes } }
		SOV = {"""]
for t in ("EST", "LAT", "LIT"):
    s.append(f"\t\t\tif = {{ limit = {{ country_exists = {t} }} annex_country = {{ target = {t} transfer_troops = no }} }}")
s.append("\t\t}")
for t, l in TRANSFER.items():
    s.append(f"\t\t{t} = {{")
    for i in l:
        s.append(f"\t\t\ttransfer_state = {i}")
        if t in ("POL", "CZE", "WGR", "DDR", "AUS", "TUR") or i in (763, 89, 91, 93, 94, 95, 96, 784, 73, 78, 80, 766, 163, 852): s.append(f"\t\t\tadd_state_core = {i}")
    if t in BASKENT: s.append(f"\t\t\tset_capital = {{ state = {BASKENT[t]} }}")
    s.append("\t\t}")
s.append("\t\tif = { limit = { country_exists = GER } WGR = { annex_country = { target = GER transfer_troops = no } } }  # kalan Alman toprağı")
s.append("\t\tif = { limit = { country_exists = SLO } CZE = { annex_country = { target = SLO transfer_troops = no } } }")
def _lider(t, ad, res, alt):
    yeni = f'''create_country_leader = {{
	name = "{ad}"
	picture = "{res}"
	expire = "1965.1.1"
	ideology = {alt}
	traits = {{ }}
}}'''
    v = VAR.get(t)
    if not v: return gir(yeni, 4)
    return gir(f"if = {{\n\tlimit = {{ has_character = {v} }}\n\tpromote_character = {{ character = {v} ideology = {alt} }}\n\telse = {{\n{gir(yeni, 2)}\n\t}}\n}}", 4)
VAR = {"ENG": "ENG_winston_churchill", "YUG": "YUG_josip_broz_tito", "AUS": "AUS_karl_renner", "DDR": "GER_wilhelm_pieck", "HUN": "HUN_matyas_rakosi"}  # ana oyunda karakteri olanlar
for t, (i, p, ad, alt, res) in LIDER.items():
    secim = "elections_allowed = no" if i == "communism" else 'elections_allowed = yes\n\t\t\t\t\tlast_election = "1945.1.1"\n\t\t\t\t\telection_frequency = 48'
    s.append(f"""\t\tif = {{
			limit = {{ country_exists = {t} }}
			{t} = {{
				set_politics = {{
					ruling_party = {i}
					{secim}
				}}
				set_popularities = {{ {p} }}
{_lider(t, ad, res, alt)}
			}}
		}}""")
s.append("""		SOV = {
			puppet = POL
			puppet = ROM
			puppet = BUL
			puppet = HUN
			puppet = DDR
			add_opinion_modifier = { target = TUR modifier = t45_talepler }
		}
		USA = { puppet = WGR }
		# Pasifik savaşı 201'de anlatılır; burada ilan edilirse açılışta onlarca savaş haberi düşüyor ve dünya gerilimi şişiyor
		SOV = { add_named_threat = { threat = 12 name = t45_gerilim } }
		USA = { t45_savas_teknigi = yes t45_buyuk_guc = yes add_offsite_building = { type = arms_factory level = 30 } }
		SOV = { t45_savas_teknigi = yes t45_buyuk_guc = yes add_offsite_building = { type = arms_factory level = 20 } add_ideas = t45_zafer_ordusu add_timed_idea = { idea = t45_yikik_birlik days = 1460 } }
		ENG = { t45_savas_teknigi = yes t45_buyuk_guc = yes add_timed_idea = { idea = t45_borclu_imparatorluk days = 1460 } }
		TUR = { t45_turkiyeyi_kur = yes }
	}
}
# 1939 başlangıcının tekniğini 1945'e taşır
t45_savas_teknigi = {
	set_technology = {
""" + "".join(f"\t\t{t} = 1\n" for t in TEKNIK) + """		popup = no
	}
}
t45_buyuk_guc = {
	add_manpower = 1500000
	add_equipment_to_stockpile = { type = infantry_equipment_2 amount = 60000 producer = THIS }
	add_equipment_to_stockpile = { type = support_equipment_1 amount = 5000 producer = THIS }
	add_equipment_to_stockpile = { type = artillery_equipment_2 amount = 4000 producer = THIS }
	army_experience = 200
	air_experience = 100
	navy_experience = 100
}
""")
yaz("common/scripted_effects/t45_dunya.txt", "\n".join(s))
CIKAR = ["partial_economic_mobilisation", "TUR_etatism", "TUR_etatism_2", "TUR_etatism_3", "TUR_disorganised_armed_forces", "TUR_disorganised_armed_forces_2", "TUR_disorganised_armed_forces_3",
         "TUR_tpda", "TUR_tpda_absorbed", "TUR_legacy_of_ataturk_preserved", "TUR_sukru_saracoglu_prime_minister", "TUR_fevzi_cakmak_command", "TUR_sabiha_gokcen",
         "TUR_second_five_year_plan_inonu", "TUR_sectarian_woes", "TUR_debt_council"] + [f"TUR_kemalist_army_officers_{g}_{s_}" for g in ("powerful", "extended_power", "limited_power", "decreased_power", "minimal_power") for s_ in ("loyal", "neutral", "disloyal")]
import kaynak
ruh = kaynak.fikirler()
CIKAR = [c for c in CIKAR if c in ruh]
DM = ["kemalist_loyalties", "kurdish_agitation", "kurdish_separatism", "islamist_opposition", "islamist_sedition"]
BIRLIK = {"KARS_ID": 3, 354: 1, 341: 4, 797: 3, 800: 1, 350: 1, 344: 1}
yaz("common/scripted_effects/t45_dunya.txt", "t45_turkiyeyi_kur = {\n" +
    "\n".join(f"\tif = {{ limit = {{ has_idea = {c} }} remove_ideas = {c} }}" for c in CIKAR) + """
	every_owned_state = {
""" + "\n".join(f"\t\tif = {{ limit = {{ has_dynamic_modifier = {{ modifier = {d} }} }} remove_dynamic_modifier = {{ modifier = {d} }} }}" for d in DM) + """
		add_core_of = TUR
		if = { limit = { has_resistance = yes } force_disable_resistance = TUR }
	}
	set_politics = {
		ruling_party = neutrality
		last_election = "1943.2.28"
		election_frequency = 48
		elections_allowed = no
	}
	set_popularities = { democratic = 14 neutrality = 74 fascism = 6 communism = 6 }
	set_stability = 0.55
	set_war_support = 0.40
	set_political_power = 120
	add_ideas = { war_economy t45_silah_altinda t45_milli_sef t45_koy_enstituleri t45_karneli_yillar t45_aktif_tarafsizlik }
	set_variable = { t45_soviet = 30 }
	set_variable = { t45_west = 15 }
	set_variable = { t45_hard = 55 }
	set_variable = { t45_subay = 20 }
	set_variable = { t45_catlak = 5 }
	set_variable = { t45_kurum = 15 }
	set_variable = { t45_borc = 10 }
	set_variable = { t45_itibar = 12 }
	set_variable = { t45_kolay = 0 }
	set_variable = { t45_dogu = 60 }
	set_variable = { t45_azinlik = 60 }
	set_variable = { t45_bk_savas = 0 }
	set_variable = { t45_bk_gre = 50 }
	set_variable = { t45_bp_gre = 0 }
	set_variable = { t45_bk_bul = 34 }
	set_variable = { t45_bp_bul = 0 }
	set_variable = { t45_bk_syr = 42 }
	set_variable = { t45_bp_syr = 0 }
	set_variable = { t45_bk_irq = 50 }
	set_variable = { t45_bp_irq = 0 }
	set_variable = { t45_bk_per = 50 }
	set_variable = { t45_bp_per = 0 }
	set_variable = { t45_bk_yug = 36 }
	set_variable = { t45_bp_yug = 0 }
	set_variable = { t45_dpguc = 58 }
	t45_surec_kur = yes
	add_ideas = t45_yer_0
	t45_gecim_yansit = yes
	add_dynamic_modifier = { modifier = t45_gecim_dm }
	add_dynamic_modifier = { modifier = t45_golge_dm }
	add_manpower = 250000
	add_equipment_to_stockpile = { type = infantry_equipment_1 amount = 12000 producer = ENG }
	add_equipment_to_stockpile = { type = support_equipment_1 amount = 500 producer = ENG }
	set_technology = {
		infantry_weapons2 = 1
		support_weapons = 1
		basic_machine_tools = 1
		improved_machine_tools = 1
		electronic_mechanical_engineering = 1
		radio = 1
		construction1 = 1
		construction2 = 1
		excavation1 = 1
		tech_engineers = 1
		tech_field_hospital = 1
		tech_signal_company = 1
		artillery1 = 1
		interwar_antitank = 1
		antitank1 = 1
		antiair1 = 1
		improved_light_tank = 1
		fighter1 = 1
		CAS1 = 1
		naval_bomber1 = 1
		tactical_bomber1 = 1
		basic_destroyer = 1
		basic_submarine = 1
		fuel_silos = 1
		excavation2 = 1
		popup = no
	}
	t45_ilim_kur = yes
""" + "\n".join(f'\t{e} = {{ create_unit = {{ division = "division_template = \\"Piyade Tümeni\\" start_experience_factor = 0.1 start_equipment_factor = 0.7" owner = TUR count = {n} }} }}' for e, n in BIRLIK.items()) + "\n}\n")

# İlk gün: ağaçlar, kadro, olay takvimi
from datetime import date
_BAS = date(1945, 6, 7)
def _g1(s): return (date.fromisoformat(s) - _BAS).days
TAKVIM = [(u, o, _g1(t)) for u, o, t in [  # (ülke, olay, tarih)
    ("TUR", "t45.1", "1945-06-09"),
    ("TUR", "t45.2", "1945-06-12"),
    ("TUR", "t45.2250", "1945-06-17"),
    ("TUR", "t45.2251", "1945-06-26"),
    ("TUR", "t45.2252", "1945-08-18"),
    ("TUR", "t45.2254", "1946-02-13"),
    ("TUR", "t45.2255", "1946-05-06"),
    ("TUR", "t45.2253", "1945-09-27"),
    ("TUR", "t45.10", "1945-07-07"),
    ("ENG", "t45.200", "1945-07-26"),
    ("TUR", "t45.5", "1945-08-02"),
    ("TUR", "t45.201", "1945-08-15"),
    ("TUR", "t45.6", "1945-09-21"),
    ("TUR", "t45.39", "1945-10-20"),
    ("TUR", "t45.45", "1945-10-27"),
    ("TUR", "t45.7", "1945-11-01"),
    ("TUR", "t45.8", "1945-11-02"),
    ("TUR", "t45.240", "1945-11-28"),
    ("TUR", "t45.9", "1945-12-04"),
    ("TUR", "t45.50", "1945-12-12"),
    ("TUR", "t45.11", "1945-12-20"),
    ("TUR", "t45.40", "1945-12-22"),
    ("TUR", "t45.12", "1946-01-07"),
    ("TUR", "t45.232", "1946-01-14"),
    ("TUR", "t45.51", "1946-01-22"),
    ("TUR", "t45.46", "1946-03-18"),
    ("TUR", "t45.157", "1946-05-12"),
    ("TUR", "t45.53", "1946-04-11"),
    ("TUR", "t45.54", "1946-04-27"),
    ("TUR", "t45.13", "1946-04-05"),
    ("TUR", "t45.55", "1946-04-17"),
    ("TUR", "t45.153", "1946-05-30"),
    ("TUR", "t45.14", "1946-06-05"),
    ("TUR", "t45.158", "1946-07-06"),
    ("TUR", "t45.15", "1946-07-21"),
    ("TUR", "t45.159", "1946-07-27"),
    ("TUR", "t45.160", "1946-08-03"),
    ("TUR", "t45.16", "1946-08-07"),
    ("TUR", "t45.17", "1946-09-07"),
    ("TUR", "t45.41", "1946-10-17"),
    ("TUR", "t45.18", "1946-11-25"),
    ("TUR", "t45.52", "1946-12-12"),
    ("TUR", "t45.19", "1946-12-16"),
    ("TUR", "t45.161", "1946-12-18"),
    ("TUR", "t45.230", "1947-01-20"),
    ("TUR", "t45.241", "1947-02-05"),
    ("TUR", "t45.20", "1947-03-12"),
    ("TUR", "t45.21", "1947-04-10"),
    ("TUR", "t45.163", "1947-06-10"),
    ("TUR", "t45.22", "1947-07-12"),
    ("TUR", "t45.202", "1947-08-15"),
    ("TUR", "t45.43", "1947-08-26"),
    ("TUR", "t45.42", "1947-11-10"),
    ("TUR", "t45.162", "1947-09-28"),
    ("TUR", "t45.174", "1947-11-17"),
    ("TUR", "t45.23", "1948-04-02"),
    ("TUR", "t45.203", "1948-05-14"),
    ("TUR", "t45.204", "1948-06-28"),
    ("TUR", "t45.24", "1948-07-04"),
    ("TUR", "t45.25", "1948-07-20"),
    ("TUR", "t45.26", "1948-08-02"),
    ("TUR", "t45.221", "1948-09-18"),
    ("TUR", "t45.205", "1948-11-03"),
    ("TUR", "t45.229", "1948-11-14"),
    ("TUR", "t45.173", "1949-02-01"),
    ("TUR", "t45.213", "1949-03-02"),
    ("TUR", "t45.242", "1949-03-29"),
    ("TUR", "t45.27", "1949-04-04"),
    ("TUR", "t45.206", "1949-04-05"),
    ("TUR", "t45.243", "1949-09-23"),
    ("TUR", "t45.207", "1949-10-01"),
    ("TUR", "t45.208", "1949-10-16"),
    ("TUR", "t45.58", "1950-01-20"),
    ("TUR", "t45.164", "1950-02-10"),
    ("TUR", "t45.34", "1950-04-08"),
    ("TUR", "t45.28", "1950-04-11"),
    ("TUR", "t45.29", "1950-05-14"),
    ("TUR", "t45.231", "1950-05-19"),
    ("TUR", "t45.169", "1950-05-24"),
    ("TUR", "t45.166", "1950-06-05"),
    ("TUR", "t45.30", "1950-06-16"),
    ("TUR", "t45.31", "1950-07-25"),
    ("TUR", "t45.56", "1950-08-10"),
    ("TUR", "t45.38", "1950-11-29"),
    ("TUR", "t45.177", "1951-06-18"),
    ("TUR", "t45.179", "1951-07-25"),
    ("TUR", "t45.178", "1951-08-10"),
    ("TUR", "t45.184", "1951-09-20"),
    ("TUR", "t45.175", "1951-10-26"),
    ("TUR", "t45.244", "1951-11-20"),
    ("TUR", "t45.32", "1952-02-18"),
    ("TUR", "t45.222", "1952-06-16"),
    ("TUR", "t45.183", "1952-07-31"),
    ("TUR", "t45.176", "1952-11-23"),
    ("TUR", "t45.245", "1953-03-06"),
    ("TUR", "t45.44", "1953-05-30"),
    ("TUR", "t45.246", "1953-07-10"),
    ("TUR", "t45.33", "1953-10-12"),
    # Ankara'nın Defteri (icerik/defter.py)
    ("TUR", "t45.360", "1945-06-23"),
    ("TUR", "t45.383", "1945-06-29"),
    ("TUR", "t45.425", "1945-07-02"),
    ("TUR", "t45.429", "1946-02-20"),
    ("TUR", "t45.375", "1946-03-28"),
    ("TUR", "t45.426", "1959-05-02"),
    ("TUR", "t45.428", "1957-11-04"),
    # Ortak iskelet (icerik/duzen.py)
    # Ara basamaklar (icerik/onyil.py)
    ("TUR", "t45.464", "1945-07-24"),
    ("TUR", "t45.496", "1945-07-09"),
    ("TUR", "t45.494", "1947-08-22"),
    ("TUR", "t45.483", "1955-08-12"),
    ("TUR", "t45.484", "1955-08-26"),
    ("TUR", "t45.485", "1955-09-04"),
    ("TUR", "t45.486", "1955-09-06"),
    ("TUR", "t45.487", "1957-12-23"),
    ("TUR", "t45.490", "1956-09-24"),
    ("TUR", "t45.491", "1954-03-18"),
    ("TUR", "t45.492", "1956-12-16"),
    ("TUR", "t45.495", "1959-10-26"),
    ("TUR", "t45.463", "1960-04-12"),
    ("TUR", "t45.404", "1950-10-15"),
    ("TUR", "t45.405", "1954-08-20"),
    ("TUR", "t45.406", "1954-06-30"),
    ("TUR", "t45.407", "1955-09-06"),
    ("TUR", "t45.409", "1956-11-06"),
    ("TUR", "t45.410", "1957-10-10"),
    ("TUR", "t45.411", "1957-10-27"),
    ("TUR", "t45.412", "1958-10-20"),
    ("TUR", "t45.533", "1954-05-02"),
    ("TUR", "t45.534", "1957-10-27"),
    ("TUR", "t45.550", "1955-08-28"),
    ("TUR", "t45.551", "1957-05-10"),
    ("TUR", "t45.552", "1959-12-17"),
    ("TUR", "t45.413", "1958-07-14"),
    ("TUR", "t45.414", "1959-02-20"),
    ("TUR", "t45.415", "1960-04-18"),
    # Hayat ve kültür (icerik/hayat.py)
    ("TUR", "t45.348", "1945-07-16"),
    ("TUR", "t45.354", "1945-12-10"),
    ("TUR", "t45.352", "1946-07-04"),
    ("TUR", "t45.351", "1947-03-01"),
    ("TUR", "t45.341", "1947-05-20"),
    ("TUR", "t45.345", "1948-07-10"),
    ("TUR", "t45.343", "1948-08-18"),
    ("TUR", "t45.349", "1949-01-04"),
    ("TUR", "t45.353", "1949-12-19"),
    ("TUR", "t45.356", "1950-03-12"),
    ("TUR", "t45.340", "1950-03-29"),
    ("TUR", "t45.347", "1950-04-22"),
    ("TUR", "t45.350", "1950-11-14"),
    ("TUR", "t45.358", "1951-01-02"),
    ("TUR", "t45.346", "1952-11-28"),
    # İkinci Adam sahneleri
    ("TUR", "t45.312", "1948-01-26"),
    ("TUR", "t45.336", "1953-07-16"),
    ("TUR", "t45.306", "1946-01-25"),
    ("TUR", "t45.304", "1946-05-19"),
    ("TUR", "t45.300", "1946-07-11"),
    ("TUR", "t45.303", "1946-10-25"),
    ("TUR", "t45.301", "1947-02-20"),
    ("TUR", "t45.305", "1947-07-25"),
    ("TUR", "t45.302", "1947-09-10"),
    # Dünya ve komşular (icerik/dunya.py)
    ("TUR", "t45.233", "1945-09-06"),
    ("TUR", "t45.237", "1946-08-22"),
    ("TUR", "t45.248", "1946-09-17"),
    ("TUR", "t45.238", "1947-04-16"),
    ("TUR", "t45.239", "1947-11-13"),
    ("TUR", "t45.249", "1948-02-13"),
    ("TUR", "t45.235", "1948-09-10"),
    ("TUR", "t45.292", "1948-10-20"),
    ("TUR", "t45.284", "1948-11-29"),
    ("TUR", "t45.234", "1949-01-15"),
    ("TUR", "t45.236", "1951-08-20"),
    ("TUR", "t45.290", "1952-03-14"),
    ("TUR", "t45.277", "1945-11-21"),
    ("TUR", "t45.288", "1945-12-15"),
    ("TUR", "t45.260", "1946-03-06"),
    ("TUR", "t45.262", "1947-05-28"),
    ("TUR", "t45.261", "1947-09-24"),
    ("TUR", "t45.271", "1947-12-31"),
    ("TUR", "t45.270", "1948-01-28"),
    ("TUR", "t45.279", "1948-01-31"),
    ("TUR", "t45.273", "1948-02-10"),
    ("TUR", "t45.264", "1948-03-11"),
    ("TUR", "t45.265", "1948-06-26"),
    ("TUR", "t45.278", "1948-12-11"),
    ("TUR", "t45.266", "1948-12-14"),
    ("TUR", "t45.285", "1949-02-05"),
    ("TUR", "t45.267", "1949-03-31"),
    ("TUR", "t45.268", "1949-08-13"),
    ("TUR", "t45.272", "1949-08-20"),
    ("TUR", "t45.274", "1951-04-29"),
    ("TUR", "t45.286", "1951-07-21"),
    ("TUR", "t45.276", "1952-07-24"),
    ("TUR", "t45.282", "1952-11-05"),
    ("TUR", "t45.281", "1952-11-28"),
    ("TUR", "t45.287", "1953-02-28"),
    ("TUR", "t45.283", "1953-06-04"),
    ("TUR", "t45.280", "1953-07-28"),
    ("TUR", "t45.275", "1953-08-19"),
]]
# Tarihî olay, dünyası hâlâ duruyorsa gelir
_TEK, _DEM = "has_government = neutrality\n", "has_government = democratic\n"
_NKOM, _NFAS = "NOT = { has_government = communism }\n", "NOT = { has_government = fascism }\n"
_DUR = "NOT = { has_global_flag = t45_sscb_dagildi }\n"
_BAR = _DUR + "NOT = { has_country_flag = t45_birlikte }\nNOT = { has_war_with = SOV }\nNOT = { is_in_faction_with = SOV }\n"
_GER = _BAR + "NOT = { has_country_flag = t45_sovyet_anlasma }\n"
def _b(f): return f"has_country_flag = {f}\n"
def _nb(f): return f"NOT = {{ has_country_flag = {f} }}\n"
_DP = _TEK + _b("t45_dp_kuruldu") + _nb("t45_dp_yasak") + _nb("t45_sal")
NU_ = "NOT = { has_country_flag = t45_utopya }\n"
SART = {
    496: _TEK + _BAR, 494: _TEK, 429: _b('t45_altin'), 426: _DEM + _b('t45_bayar_secildi') + NU_, 428: _DEM + _b('t45_bayar_secildi') + NU_, 406: _DEM + _b('t45_bayar_secildi') + NU_, 407: _DEM + _b('t45_bayar_secildi') + NU_ + "GRE = { exists = yes }\nNOT = { has_war = yes }\n" + "OR = {\n\thas_country_flag = t45_izin_salon\n\thas_country_flag = t45_izin_meydan\n\thas_country_flag = t45_izin_bekle\n}\n", 486: _DEM + _b('t45_bayar_secildi') + NU_ + "GRE = { exists = yes }\nNOT = { has_war = yes }\n" + "NOT = { " + "OR = {\n\thas_country_flag = t45_izin_salon\n\thas_country_flag = t45_izin_meydan\n\thas_country_flag = t45_izin_bekle\n}\n" + "}\n", 483: _DEM + _b('t45_bayar_secildi') + NU_ + "GRE = { exists = yes }\nNOT = { has_war = yes }\n", 484: _DEM + _b('t45_bayar_secildi') + NU_ + "GRE = { exists = yes }\nNOT = { has_war = yes }\n", 485: _DEM + _b('t45_bayar_secildi') + NU_ + "GRE = { exists = yes }\nNOT = { has_war = yes }\n", 487: _DEM + _b('t45_bayar_secildi') + NU_, 490: _DEM + _b('t45_bayar_secildi') + NU_, 463: _DEM + _b('t45_bayar_secildi') + NU_ + _BAR, 491: _DUR, 492: _NKOM, 495: _GER + _NKOM + _b('t45_natoda'), 409: _BAR + "country_exists = EGY\nHUN = { has_government = communism }\n", 410: _BAR + "country_exists = SYR\n", 411: _DEM + _b('t45_bayar_secildi') + NU_, 412: _DEM + _b('t45_bayar_secildi') + NU_, 413: "country_exists = IRQ\n", 414: _DEM + _b('t45_bayar_secildi') + NU_, 415: _DEM + _b('t45_bayar_secildi') + NU_ + "NOT = { has_country_flag = t45_erken_secim }\nNOT = {\n\t" + var_ust("t45_kurum", 55) + "}\n",
    6: _TEK, 7: _TEK, 8: _BAR, 9: _NKOM, 11: _GER, 12: _TEK, 13: _BAR, 14: _TEK, 15: _TEK + _nb("t45_sal"), 16: _GER, 17: _TEK, 18: _NFAS + _NKOM,
    19: _NKOM + _b("t45_sol_yasal"), 20: _GER + _NKOM + "NOT = { has_idea = t45_truman_yardimi }\n", 21: _NKOM, 22: _TEK + _nb("t45_hakem") + _nb("t45_truman_ret"), 23: _NKOM, 24: _GER + _NKOM,
    25: _NFAS + _NKOM, 27: _BAR, 30: _DEM, 31: _BAR + _NKOM, 32: _BAR + "NOT = { has_global_flag = t45_wallace }\n", 34: _NKOM + _nb("t45_nazim_ozgur"), 39: _TEK, 40: _GER, 41: _TEK, 43: _TEK,
    44: _BAR, 45: _GER, 46: _GER, 48: _TEK,
    153: _TEK, 157: _b("t45_dp_kuruldu") + _nb("t45_ad_dogangunes") + _nb("t45_dp_yasak"), 158: _DP, 159: "has_idea = t45_hileli_sandik\n" + _TEK, 160: "has_idea = t45_hileli_sandik\n" + _DP, 161: _DP, 162: _TEK + _b("t45_hakem"), 163: _DP,
    164: _NFAS + _NKOM + _nb("t45_sal"), 166: _DEM + _nb("t45_secim_iptal"), 169: _DEM + _b("t45_bayar_secildi"), 173: _TEK, 174: _TEK, 175: _NKOM, 176: _NFAS + _NKOM + _nb("t45_yalman_korundu"), 177: _b("t45_nazim_kacacak"), 178: _DEM, 179: _DEM,
    **{n: _DUR for n in range(240, 247)}, 221: _b("t45_yol_hanedan") + "NOT = { has_country_flag = t45_utopya }\n", 222: _DEM + "NOT = { has_idea = t45_utopya_sessiz }\nNOT = { has_idea = t45_utopya_tacli }\n", 229: _TEK + _nb("t45_cunta"), 230: _DP, 231: _DEM + _b("t45_bayar_secildi"), 232: _DP,
    183: _NFAS + _NKOM, 184: _GER + _NKOM + _nb("t45_natoda") + "NOT = { has_global_flag = t45_wallace }\n",
    340: _NKOM, 351: _TEK, 352: _TEK, 353: _NKOM, 356: _TEK, 346: _NKOM, 349: _NKOM, 29: _nb("t45_birlikte"), 336: _DUR + "has_country_flag = t45_birlikte\n", 300: _DP, 301: "has_completed_focus = T45_oz_rapor\n", 302: "OR = {\n\t" + "\n\t".join(f"has_country_flag = t45_yol_{y}" for y in ("enver", "turan", "hanedan")) + "\n}\n", 303: "has_completed_focus = T45_oz_rapor\n", 306: _TEK,
    233: _BAR, 234: _BAR, 235: _DUR, 236: _DUR, 237: "GRE = { exists = yes }\n", 238: "GRE = { has_civil_war = yes }\n", 239: "GRE = { has_civil_war = yes }\n", 248: "BUL = { has_government = communism }\n", 249: _DUR + "BUL = { has_government = communism }\nYUG = { has_government = communism }\n", 284: "ENG = { exists = yes }\n",
    260: _DUR, 261: "BUL = { has_government = communism }\n", 262: "country_exists = PER\ncountry_exists = IRQ\n", 264: _DUR, 265: _DUR + "NOT = { SOV = { has_war_with = USA } }\n", 266: _NKOM, 267: "country_exists = SYR\n", 268: "country_exists = SYR\n",
    270: "country_exists = IRQ\n", 271: "ROM = { has_government = communism }\n", 272: _NKOM, 273: _BAR + "country_exists = BUL\n", 274: "country_exists = PER\nPER = { NOT = { has_government = communism } }\n", 275: "country_exists = PER\nPER = { NOT = { has_government = communism } }\n",
    276: "country_exists = EGY\n", 281: _b("t45_bayar_secildi") + "GRE = { exists = yes NOT = { has_government = communism } }\n", 285: "country_exists = PER\nPER = { NOT = { has_government = communism } }\n", 286: "country_exists = JOR\n",
    287: _BAR + _NKOM + "country_exists = YUG\nGRE = { exists = yes NOT = { has_government = communism } }\n",
}
# İç olayların sebebi: sebep kalkmışsa olay gelmez, yerine dert.py'deki 'olmayan olay' gelir
def _rj(op, v): return f"power_balance_value = {{ id = t45_rejim value {op} {v} }}\n"
_KR = lambda n: var_alt("t45_kurum", n)
_TAKRIR = _nb("t45_takrir_kabul") + _nb("t45_dp_kuruldu")
SEBEP = {
    9: (_rj("<", -0.25), 540), 21: ("OR = {\n\t" + _rj("<", -0.2) + "\t" + _KR(25) + "}\n", 541), 351: (_nb("t45_jandarma_cekildi"), 542), 175: (_KR(45), 543), 406: (_KR(45), 544),
    411: (_KR(55), 545), 412: (_KR(50), 546), 487: (_nb("t45_cozum_kisla") + var_ust("t45_subay", 20), 547), 415: (_nb("t45_erken_secim") + _KR(55), 548), 292: (_nb("t45_varlik_hesabi"), 549),
    12: ("OR = {\n\thas_country_flag = t45_dp_kuruldu\n\tNOT = { has_country_flag = t45_takrir_kabul }\n\t" + var_ust("t45_dpguc", 30) + "}\n", 530),
    15: ("OR = {\n\thas_country_flag = t45_dp_kuruldu\n\thas_country_flag = t45_dp_yasak\n}\n", 532), 552: (_nb("t45_bitti_dogu") + _nb("t45_cozum_dogu"), 553)}
SART[23] += _nb("t45_sabahattin_yasiyor") + "OR = {\n\thas_country_flag = t45_sr_sabahattin\n\tpower_balance_value = { id = t45_rejim value < 0.1 }\n}\n"   # yazarı sıkıştırmayan ülkede kaçış da yoktur
SART[213] = SART.get(213, "") + _nb("t45_barut_tasindi")
SART[173] = SART.get(173, "") + "OR = {\n\thas_country_flag = t45_dp_kuruldu\n\thas_completed_focus = T45_ilahiyat_fakultesi\n}\n"
SART[178] = SART.get(178, "") + _nb("t45_halkevi_vakif")
for _n in (43, 161, 230): SART[_n] += "check_variable = { var = t45_kl_bas value = 2 compare = equals }\n"
SART[415] = _DEM + _b("t45_bayar_secildi") + NU_
SART[22] += SEBEP[15][0]; SART[6] += _nb("t45_takrir_kabul"); SART[552] = _NKOM + _nb("t45_cunta")
SART[550] = SART[483] + _nb("t45_izin_bekle"); SART[551] = _NKOM + _nb("t45_kibris_formul") + "GRE = { exists = yes }\nENG = { exists = yes }\n"
SART[533] = SART[534] = _TEK + _b("t45_dp_kuruldu") + _nb("t45_dp_yasak") + _b("t45_serbest_secim") + _nb("t45_cunta")
for _n in (483, 484, 485, 407): SART[_n] += _nb("t45_bitti_azinlik")
_ONLEM = "NOT = {\n\tAND = {\n\t\thas_country_flag = t45_hazirlik\n\t\tNOT = { has_country_flag = t45_izin_bekle }\n\t}\n}\n"
SART[407] += _ONLEM
SART[486] = SART[483].replace(_nb("t45_bitti_azinlik"), "") + "OR = {\n\thas_country_flag = t45_bitti_azinlik\n\tAND = {\n\t\thas_country_flag = t45_hazirlik\n\t\tNOT = { has_country_flag = t45_izin_bekle }\n\t}\n\tNOT = {\n\t\tOR = {\n\t\t\thas_country_flag = t45_izin_salon\n\t\t\thas_country_flag = t45_izin_meydan\n\t\t\thas_country_flag = t45_izin_bekle\n\t\t}\n\t}\n}\n"
SART[41] += _b("t45_dp_kuruldu"); SART[25] += _b("t45_dp_kuruldu"); SART[153] += _b("t45_dp_kuruldu")
# Seçim dosyası (secim.py) açıkken 21 Temmuz oradan gelir; 153'ün metni mayıstaki belediye seçimine girilmediğini söylüyor
SART[15] += _nb("t45_sc_sayildi") + "NOT = {\n\tAND = {\n\t\thas_country_flag = t45_sc_basladi\n\t\tcheck_variable = { var = t45_sc_asama value = 5 compare = less_than }\n\t}\n}\n"
SART[153] += _nb("t45_sc_bel_gec") + _nb("t45_sc_bel_girdi")
# Küçük iç olaylar: her oyunda bir bölümü gelir, üst üste gelmez. Ana olaylar bu sınıra girmez.
KUCUK = {240, 232, 46, 158, 241, 163, 162, 221, 229, 242, 231, 179, 222, 246, 383, 490, 491, 492, 463, 236, 301, 306, 300, 277, 264, 265, 278, 234, 356, 228, 360, 375, 425, 464, 348, 354, 42, 58, 304, 305, 312, 341, 343, 345, 347, 350, 358, 290, 7, 40, 41, 174, 183, 340, 346, 349, 352, 353, 494}
# İlk bir buçuk yılda küçük olaylar sıklaşır (oyuncu daha uzun süreli işler başlatmamıştır), sonra seyrelir.
ARA = "if = {\n\tlimit = { date < 1947.1.1 }\n\tset_country_flag = { flag = t45_ara days = 16 value = 1 }\n\telse = { set_country_flag = { flag = t45_ara days = 45 value = 1 } }\n}\n"
def _takvim_no(o):
    n = int(o.split(".")[1])
    if n in KUCUK:
        OLAY.append((f"t45.{n + 1000}", f"country_event = {{\n\tid = t45.{n + 1000}\n\thidden = yes\n\tis_triggered_only = yes\n\timmediate = {{\n\t\tif = {{\n\t\t\tlimit = {{\n{gir(SART.get(n, '') + _nb('t45_ara') + _nb(f't45_kc_{n}'), 4)}\n\t\t\t}}\n"
                         f"\t\t\trandom = {{\n\t\t\t\tchance = 60\n\t\t\t\t{ARA.strip()}\n\t\t\t\tset_country_flag = t45_kc_{n}\n\t\t\t\tcountry_event = {{ id = {o} }}\n\t\t\t}}\n\t\t}}\n\t}}\n}}\n"))
        return f"t45.{n + 1000}"
    if n not in SART and n not in SEBEP: return o
    perde(f"t45.{n + 1000}", o, SART.get(n, ""), *((SEBEP[n][0], f"t45.{SEBEP[n][1]}") if n in SEBEP else ()))
    return f"t45.{n + 1000}"
yaz("common/scripted_effects/t45_dunya.txt", """t45_ilk_gun = {
	every_country = {
		limit = { NOT = { original_tag = TUR } }
		load_focus_tree = { tree = t45_dunya_agaci keep_completed = no }
		add_ideas = t45_yorgun_dunya
	}
	SOV = { add_ideas = t45_yaralarini_saran_dev }
	TUR = {
		load_focus_tree = { tree = t45_turkiye keep_completed = no }
		set_power_balance = {
			id = t45_rejim
			left_side = t45_tek_parti
			right_side = t45_cok_parti
			set_value = -0.6
		}
		t45_ilk_tanisma = yes
		t45_kadroyu_kur = yes
""" + "\n".join(f"\t\t{t + ' = { ' if t != 'TUR' else ''}country_event = {{ id = {_takvim_no(o)} days = {g} }}{' }' if t != 'TUR' else ''}" for t, o, g in TAKVIM) + """
	}
	set_global_flag = t45_ilk_gun_tamam
}
""")

# --- Aylık döngü ----------------------------------------------------------------------------
yaz("common/on_actions/t45_on_actions.txt", """
on_actions = {
	# Senaryo ve açılış etkilerinin kapsamı boştur; betik etkisi ancak bir ülkenin içinden çağrılabilir.
	on_startup = {
		effect = {
			if = {
				limit = {
					has_start_date > 1945.6.1
					NOT = { has_global_flag = t45_ilk_gun_tamam }
				}
				TUR = {
					t45_dunyayi_kur = yes
					t45_ilk_gun = yes
				}
			}
		}
	}
	# Yedek: açılışta bir aksilik olursa kurulum ilk günün sonunda yapılır.
	on_daily_TUR = {
		effect = {
			if = {
				limit = {
					has_start_date > 1945.6.1
					NOT = { has_global_flag = t45_ilk_gun_tamam }
				}
				t45_dunyayi_kur = yes
				t45_ilk_gun = yes
			}
			if = {
				limit = { has_global_flag = t45_active original_tag = TUR }
				t45_gunluk = yes
			}
		}
	}
	on_monthly_TUR = {
		effect = {
			if = {
				limit = { has_global_flag = t45_active original_tag = TUR }
				t45_aylik = yes
				t45_adaylar = yes
			}
		}
	}
}
""")
A = []
def ay(ko, *d):
    """koşul, [(gösterge, değer)...]"""
    b = "\n".join(f"\tadd_to_variable = {{ {GOSTERGE[g][0] if g in GOSTERGE else g} = {n} }}" for g, n in d)
    A.append(f"if = {{\n\tlimit = {{\n{gir(ko, 2)}\n\t}}\n{b}\n}}" if ko else b.replace("\n\t", "\n").lstrip("\t"))
YUN_K = "any_country = { original_tag = GRE has_government = communism has_civil_war = no }"
ay("has_game_rule = { rule = t45_stalin option = TARIHI }\nNOT = { has_country_flag = t45_sovyet_anlasma }\nNOT = { has_country_flag = t45_talep_kapandi }", ("sov", 1.5))
ay("has_game_rule = { rule = t45_stalin option = SAKIN }\nNOT = { has_country_flag = t45_sovyet_anlasma }\nNOT = { has_country_flag = t45_talep_kapandi }", ("sov", 0.7))
ay("has_game_rule = { rule = t45_stalin option = SERT }\nNOT = { has_country_flag = t45_sovyet_anlasma }\nNOT = { has_country_flag = t45_talep_kapandi }", ("sov", 2.5))
ay("has_country_flag = t45_birlikte", ("t45_catlak", 0.3))
ay("has_country_flag = t45_sovyet_anlasma", ("sov", -2), ("bati", -0.5))
ay("has_country_flag = t45_jupiter\nNOT = { has_global_flag = t45_sscb_dagildi }", ("sov", 0.4))
ay("date > 1947.6.1", ("sov", -1))
ay("date > 1949.9.1", ("sov", -0.5))
ay(var_ust("t45_west", 50), ("sov", -0.7))
ay(var_ust("t45_west", 75), ("sov", -0.8))
ay("is_in_faction_with = USA", ("sov", -2))
ay("has_idea = t45_silah_altinda", ("sov", -0.6), ("gecim", 1.2))
ay("has_idea = t45_yarim_terhis", ("sov", -0.3), ("gecim", 0.5))
ay("has_idea = t45_karneli_yillar", ("gecim", 0.3))
ay(None, ("gecim", -0.7))
# Savaş ekonomisinden yavaş yavaş çıkış
ay("date > 1947.1.1", ("gecim", -0.3))
ay("date > 1948.7.4", ("gecim", -0.4))
# Söz verilenlerin, göz yumulanların faturası
ay("has_country_flag = t45_revizyonist", ("bati", -0.3))
ay("has_country_flag = t45_insan_haklari\ndate < 1948.1.1", ("bati", 0.2))
ay("has_country_flag = t45_dp_yasak", ("bati", -0.4), ("t45_subay", 0.5))
ay("has_country_flag = t45_secim_iptal", ("bati", -0.6), ("t45_subay", 0.5))
ay("has_country_flag = t45_sal", ("bati", -0.3), ("t45_subay", 0.4))
ay("has_country_flag = t45_iran_destek\nhas_global_flag = t45_iran_bunalimi", ("bati", 0.3))
ay("has_country_flag = t45_tebriz_yasiyor", ("sov", 0.3), ("bati", -0.3))
ay("has_country_flag = t45_atina_destek\nany_country = { original_tag = GRE has_civil_war = yes }", ("bati", 0.3))
ay("has_country_flag = t45_dse_destek\nany_country = { original_tag = GRE has_civil_war = yes }", ("bati", -0.5), ("sov", -0.4))
# Sovyet Çatlağı
ay("NOT = { has_global_flag = t45_sscb_dagildi }", ("t45_catlak", -0.2))
ay("date > 1948.6.28\nYUG = { has_government = communism is_subject = no }", ("t45_catlak", 0.2))
ay("date > 1953.3.6", ("t45_catlak", 0.4))
ay("SOV = { has_war_with = USA }", ("t45_catlak", 3))
ay("SOV = { has_war_with = TUR }", ("t45_catlak", 1.5))
ay("SOV = { has_idea = t45_milliyetler }", ("t45_catlak", 1.5))
ay("has_global_flag = t45_sscb_dagildi", ("sov", -4))
# Kışla: görünmeyen gösterge
ay(None, ("t45_subay", -0.3))
ay("has_idea = t45_hileli_sandik", ("t45_subay", 0.9))
ay("has_idea = t45_silah_altinda", ("t45_subay", 0.5))
ay("has_country_flag = t45_ortbas\ndate < 1948.1.1", ("t45_subay", 0.3))
ay(var_ust("t45_hard", 70), ("t45_subay", 0.7))
ay("power_balance_value = { id = t45_rejim value < -0.45 }", ("t45_subay", 0.6))
ay("power_balance_value = { id = t45_rejim value > 0.3 }", ("t45_subay", -1))
ay("has_idea = t45_truman_yardimi", ("t45_subay", -0.4))
ay("has_country_flag = t45_yol_enver\nhas_idea = t45_sansur", ("t45_pasa", 1))
# Komşular
ay("has_global_flag = t45_iran_bunalimi", ("sov", 0.8))
ay("date > 1946.4.15\nany_country = { original_tag = GRE has_civil_war = yes }", ("sov", 0.4), ("gecim", 0.2))
ay(YUN_K, ("sov", 0.8))
ay("date > 1947.1.1\nGRE = { has_government = democratic has_civil_war = no }", ("bati", 0.3))
ay("has_country_flag = t45_bulgar_siniri_kapali", ("sov", 0.3), ("gecim", -0.1))
ay("has_country_flag = t45_gocmen_kabul", ("gecim", 0.4))
ay("has_country_flag = t45_irak_antlasmasi", ("gecim", -0.3))
ay("has_country_flag = t45_suriye_ticareti", ("gecim", -0.3))
ay("has_country_flag = t45_hatay_gerginligi", ("gecim", 0.2), ("bati", -0.2))
ay("has_country_flag = t45_kibris_gerginligi", ("bati", -0.4))
ay("has_country_flag = t45_ingiliz_ittifaki", ("bati", 0.3))
# Rejim ve Batı
ay("power_balance_value = { id = t45_rejim value > 0.3 }", ("bati", 0.5))
ay("power_balance_value = { id = t45_rejim value < -0.7 }", ("bati", -0.5))
A.append("""if = {
	limit = {
		check_variable = { var = t45_ulku value = 0 compare = greater_than }
		NOT = { has_country_flag = t45_utopya }
	}
	subtract_from_variable = { t45_ulku = 1 }
	clamp_variable = { var = t45_ulku min = 0 max = 100 }
}
t45_duzen_ay = yes
t45_dert_ay = yes
t45_surec_ay = yes
t45_kelepce = yes""")
ay(var_ust("t45_west", 55) + "NOT = { is_in_faction_with = USA }", ("bati", -0.6))  # ilgi başka yere kayar, güven her yıl yeniden kazanılır
ay(var_ust("t45_west", 75), ("bati", -0.8))
# Eşikler
def esik(ko, fl, ol, gun): A.append(f"if = {{\n\tlimit = {{\n{gir(ko, 2)}\n\t\tNOT = {{ has_country_flag = {fl} }}\n\t}}\n\tset_country_flag = {{ flag = {fl} days = {gun} value = 1 }}\n\tcountry_event = {{ id = {ol} days = 3 }}\n}}")
BARIS = "NOT = { has_global_flag = t45_sscb_dagildi }\nNOT = { has_country_flag = t45_birlikte }\nNOT = { has_war_with = SOV }\nNOT = { is_in_faction_with = SOV }\n"
esik(BARIS + "NOT = { has_country_flag = t45_talep_kapandi }\n" + var_ust("t45_soviet", 45), "t45_f_sinir", "t45.60", 300)
esik(BARIS + "NOT = { has_country_flag = t45_talep_kapandi }\n" + var_ust("t45_soviet", 65), "t45_f_yiginak", "t45.61", 365)
esik(BARIS + var_ust("t45_soviet", 85), "t45_f_ultimatom", "t45.62", 540)
# Savaş ancak Türkiye hem yalnız hem hazırlıksızsa çıkar; o zaman bile her ay yarı yarıya ihtimalle
A.append("if = {\n\tlimit = {\n" + gir(BARIS + var_ust("t45_soviet", 99) + var_alt("t45_west", 50) + "has_country_flag = t45_ultimatom_ret\nNOT = { has_idea = t45_erzurum_hatti }\nNOT = { has_country_flag = t45_f_savas }", 2) +
         "\n\t}\n\trandom = {\n\t\tchance = 50\n\t\tset_country_flag = t45_f_savas\n\t\tcountry_event = { id = t45.64 days = 3 }\n\t}\n}")
esik(var_ust("t45_hard", 70), "t45_f_ekmek", "t45.70", 240)
esik(var_ust("t45_hard", 85), "t45_f_grev", "t45.71", 365)
esik(var_ust("t45_hard", 60) + "has_idea = t45_silah_altinda", "t45_f_asker", "t45.72", 300)
SIVIL = "NOT = { has_government = fascism }\nNOT = { has_government = communism }\nNOT = { has_country_flag = t45_cunta }\nNOT = { has_war_with = SOV }\n"
esik(SIVIL + "date > 1946.8.15\n" + var_ust("t45_subay", 45), "t45_f_salon", "t45.150", 540)
esik(SIVIL + "date > 1947.1.1\n" + var_ust("t45_subay", 80), "t45_f_cunta", "t45.151", 540)
esik(var_ust("t45_west", 50) + "has_government = neutrality\ndate > 1946.6.1", "t45_f_rotatif", "t45.171", 9000)
esik("NOT = { has_global_flag = t45_sscb_dagildi }\nNOT = { has_game_rule = { rule = t45_sscb option = TARIHI } }\nOR = {\n\tdate > 1953.3.5\n\thas_global_flag = t45_moskova_krizi\n\tSOV = { has_war_with = USA }\n\tSOV = { has_war_with = TUR }\n}\n" + var_ust("t45_catlak", 100), "t45_f_dagilma", "t45.250", 9000)
esik("NOT = { has_global_flag = t45_sscb_dagildi }\nNOT = { has_game_rule = { rule = t45_sscb option = TARIHI } }\ndate > 1946.10.1\ndate < 1953.3.1\n" + var_ust("t45_catlak", 60), "t45_f_madde", "t45.247", 9000)
# Rastgele kültür ve toplum
# Her kültür olayı kendi yıllarında gelir; penceresi dar olanın payı büyüktür
KP = {100: (1945.6, 1947.6), 101: (1945.6, 1947.6), 102: (1946.12, 1949.1), 103: (1945.6, 1958.9), 104: (1948.2, 1948.7), 105: (1946.1, 1950.1), 106: (1945.6, 1950.1), 107: (1949.1, 1952.1), 108: (1945.6, 1951.9), 109: (1945.6, 1960.1),
      110: (1945.6, 1946.3), 111: (1946.1, 1950.1), 112: (1950.1, 1956.1), 113: (1947.9, 1948.4), 114: (1946.1, 1951.1), 115: (1946.3, 1946.6), 116: (1946.1, 1948.1), 117: (1945.9, 1951.1), 118: (1945.9, 1948.1), 119: (1946.6, 1950.3), 120: (1947.6, 1949.2),
      121: (1947.7, 1949.1), 122: (1946.1, 1948.1), 123: (1949.6, 1953.1)}
def _ka(x): a, b = f"{x}".split("."); return int(a), int(b)   # ekim yazılamaz (1946.10 = 1946.1)
def _kp(i):
    (a, b), (c, e) = map(_ka, KP[i]); ay_ = (c - a) * 12 + e - b
    return (20 if ay_ <= 8 else 6 if ay_ <= 25 else 3), f"modifier = {{ factor = 0 OR = {{ date < {a}.{b}.1 date > {c}.{e}.1 }} }}"
K = [f"{_kp(i)[0]} = {{ {_kp(i)[1]} modifier = {{ factor = 0 has_country_flag = t45_k{i} }} country_event = {{ id = t45.{i} random_hours = 200 }} set_country_flag = t45_k{i} {ARA.strip()} add_to_variable = {{ var = t45_kultur_say value = 1 }} }}" for i in range(100, 124)]
# Kültüre ağırlık veren daha çoğunu görür: 9, itibar 35'te 16, 60'ta hepsi
_KS = lambda n: "check_variable = { var = t45_kultur_say value = %d compare = less_than }\n" % n
A.append("if = {\n\tlimit = {\n" + gir(_nb("t45_ara") + "OR = {\n\t" + _KS(9) + "\tAND = {\n\t\t" + _KS(16) + "\t\t" + var_ust("t45_itibar", 35) + "\t}\n\t" + var_ust("t45_itibar", 60) + "}\n", 2) + "\n\t}\n\trandom_list = {\n\t\t36 = { }\n" + gir("\n".join(K), 2) + "\n\t}\n}")
yaz("common/scripted_effects/t45_aylik.txt", "# Her ay başı: komşuların, ordunun ve rejimin göstergelere etkisi\nt45_aylik = {\n" + gir("\n".join(A)) + "\n}\n")

# --- Öteki ülkeler için sade ağaç ----------------------------------------------------------------
loc("T45_yeniden_insa", "Yeniden İnşa"); loc("T45_yeniden_insa_desc", "Yıkılmış şehirler, boş ambarlar, dönen askerler. Önce bunlar.")
loc("T45_soguk_barisa_alismak", "Soğuk Barışa Alışmak"); loc("T45_soguk_barisa_alismak_desc", "Silahlar sustu, sözler sertleşti.")
loc("T45_yeni_sanayi", "Barış Sanayisi"); loc("T45_yeni_sanayi_desc", "Tank fabrikaları traktör üretmeye başlıyor.")
def _w(id, y, on, et, ik): return f"\tfocus = {{\n\t\tid = {id}\n\t\ticon = {ik}\n\t\tx = 1\n\t\ty = {y}\n\t\tcost = 50\n" + (f"\t\tprerequisite = {{ focus = {on} }}\n" if on else "") + f"\t\tai_will_do = {{ factor = 1 }}\n\t\tcompletion_reward = {{\n{gir(et, 3)}\n\t\t}}\n\t}}\n"
yaz("common/national_focus/t45_dunya.txt", "focus_tree = {\n\tid = t45_dunya_agaci\n\tcountry = { factor = 0 }\n\tdefault = no\n" +
    _w("T45_yeniden_insa", 0, "", "add_stability = 0.05", "GFX_goal_generic_construct_civ_factory") +
    _w("T45_yeni_sanayi", 1, "T45_yeniden_insa", "add_political_power = 50", "GFX_goal_generic_consumer_goods") +
    _w("T45_soguk_barisa_alismak", 2, "T45_yeni_sanayi", "add_stability = 0.05", "GFX_goal_generic_improve_relations") + "}")

for f, m in {"t45_serbest_secim": "Seçim güvenliği sağlandı", "t45_kislada_ant": "Kışladaki Ant içildi", "t45_yucel_gitti": "Hasan Âli Yücel görevden ayrıldı", "t45_sovyet_anlasma": "Moskova'yla anlaşma yapıldı",
             "t45_wallace": "ABD'de Başkan Wallace", "t45_kibris_gerginligi": "Kıbrıs gerginliği sürüyor", "t45_korede": "Tugay Kore'de", "t45_natoda": "NATO üyesiyiz"}.items():
    loc(f, m)

# İki Almanya oyunda sonradan kurulan etiketlerdir, ad listeleri yoktur; listesiz ülke komutan üretemez (error.log: Failed to generate a name).
_ALM = """male = { names = { Karl Wilhelm Heinrich Hans Otto Hermann Paul Walter Friedrich Ernst Willi Fritz Max Franz Gustav August Johannes Erich Kurt Werner Gerhard Helmut Horst Rudolf Ludwig } }
female = { names = { Anna Frieda Martha Erna Emma Marie Gertrud Margarethe Elisabeth Helene Johanna Hedwig Klara Ursula Ingeborg } }
surnames = { Becker Behrmann Blum Brandt Dietrich Fischer Haas Hartmann Hoffmann Huber Kraus Kuhn Lang Lehmann Meyer Roth Schmidt Schneider Schulz Sommer Vogt Wagner Weber Winkler Winter Wolff Zimmermann }
callsigns = { "Adler" "Falke" "Bussard" "Sperber" "Habicht" "Milan" "Storch" "Rabe" }
"""
yaz("common/names/t45_adlar.txt", "".join(f"{t} = {{\n{gir(_ALM)}\n}}\n" for t in ("WGR", "DDR")))
