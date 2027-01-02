"""Hangi olay, odak ve kişi hangi görseli kullanır. Oyun içi metinlere dokunmaz; burada olmayan kimlik kendi resmini korur.

OYUN: ana oyunun kendi olay resimleri (GFX_report_event_ öneki olmadan) -> olay numaraları.
FOTO: arac/gorsel/kaynaklar.json içindeki dönem fotoğrafları -> olay numaraları. FOTO, OYUN'dan önce gelir.
"""
OYUN = {
    "journalists_speech": "4 2 168 101 132 138 355",
    "molotov_signing_pact": "1", "peasant_revolt": "3 228 130", "tur_the_montreux_convention": "5 8 61",
    "airplane_factory": "10 142", "tur_menderes_opposition": "6 232", "tur_inonu_diplomacy": "7 162 229 306", "gathering_protest": "9 47 351",
    "SOV_national_academy_of_sciences": "11 236", "tur_opposition_party": "12 156 81", "usa_heavy_cruiser": "13 115",
    "tur_political_rally": "14 157 158 137 315 311 347", "election_vote": "15 29 159 155 226 331 342", "SOV_demands": "16 62 330", "generic_stock_traders": "17 231 117 353",
    "generic_read_write": "18 41 48 186 171 104 103 305 173 23 215 348", "FDR_speech": "20", "physics_lab_01": "21", "tur_ataturk_inonu_parliament": "22 300",
    "gre_rural_rebels": "239 334", "generic_lend_lease": "24 184", "generic_rally": "25", "generic_usa_treaty": "27 206", "generic_funeral": "28 214 225",
    "tur_kemalists_positive": "30 304 33", "tur_turkish_soldiers": "31 37 72 318", "generic_sign_treaty1": "32 302", "communists_cheer": "35", "tur_military_affair": "36 150 166 320",
    "soviet_army_greeted": "50", "tur_kurdish_guerillas": "51 262", "PER_mohammed_reza_shah": "52 285", "generic_handshake": "53 163", "gre_city_siege": "54",
    "france_victory_syria": "55", "generic_train": "56 252 280 248 339", "gre_diplomacy": "57", "gre_enosis": "58 284", 
    "SOV_mongolia_fortify_border": "60 254", "soviet_tanks": "64", "american_hunger_march": "70 313", "generic_strike": "71 183", "bul_making_bricks_for_school": "80 90 100 310 317",
    "tur_politician_march": "91 160 165", "SWI_open_air_gathering": "131 287 116", "tur_sultan_in_istanbul": "88 217", "tur_sultan_and_pashas": "82 222", "tur_kurds_traditionalists_thwarted": "179 97",
    "military_planning": "83 255 303", "sailors_in_working_rig": "84 94 99", "SOV_purge_administration": "134 170 133 356", "communist_leader": "140", "tur_ataturk_writing_desk": "85 230",
    "tur_industry": "95 301", "generic_parliament": "135 40 43 161 164 169 174 218 319", "SWE_riksdag": "141 200", "carol_party": "107 123 106 108 92 110 345", "tur_britain": "209 211 233", "japanese_chinese_surrender": "201",
    "partition_of_india": "202", "generic_troops_in_iraq": "203 212", "yugoslavian_split": "204 249", "usa_election_generic": "205", "pla_in_beijing": "207", "gre_city_devastated": "208",
    "generic_dancing": "102 105 109 358", "airplane_crash": "273", "generic_construction_site": "86 96 341", "generic_conference": "227 256 272 278", "soviet_soldiers": "45 250", "soviet_purge_trial": "175 244 246 261 277 335",
    "SOV_tank_column": "46", "finnish_soldiers_snow": "210 245", "generic_destroyed_vehicles": "213", "chinese_soldiers_mountain": "38", "gre_greece_and_turkey_relations": "281", "gre_political_upheaval": "238",
    "tur_cakmak_general_staff": "42 151 152 98 93", "generic_soldiers_surrendering": "118", "generic_rifles": "119", "generic_factory": "120 224", "tur_upheaval_celebration": "26 257 167", "stalin_02": "44 240 247",
    "indian_famine": "241 290 333", "SWE_baltic_extradition": "242", "SOV_atomic_program_caught": "243", "generic_ruins": "251 289", "generic_bombers": "265 253", "chamberlain_announce": "260", "india_protests": "279 221", "PER_iran_invasion": "274",
    "gre_political_march": "275", "ENG_middle_eastern_conflict": "266 219 288", "tur_kemalist_officers": "267 269", "saf_coup": "268", "IRQ_ghazi_i_death": "286", "ARG_coup_detat": "276", "physics_lab_02": "282 283",
    "king_speech": "271", "crowd_in_prague": "264", "europe_funeral": "39", "merchant_ship_01": "177 292 121", "gre_athens": "237", "IRQ_bakr_sidqi": "270", "tur_soviets": "234 235 258", "generic_troops_at_rivier_in_iraq": "263",
    "gre_trial": "34 153 154 316 340", "tur_machine_gunners": "223", "generic_research_lab": "114", "worker_protests": "19 143",
    "destroyers": "337", "generic_communist_congress": "336", "stalin_propaganda": "332 338",
}

# Sonradan eklenen olaylar (360-482) ve önceki boşluklar
for _k, _v in {
    "tur_political_rally": "384 401 411 426", "generic_read_write": "361 379 402 433", "journalists_speech": "366 382 412", "tur_menderes_opposition": "404 367", "SOV_national_academy_of_sciences": "372 395", "generic_conference": "363 444 471",
    "generic_parliament": "415 428 447", "election_vote": "419 369 475", "gathering_protest": "416 407", "tur_kemalist_officers": "391 417 461", "gre_trial": "368 418 482", "generic_strike": "380", "generic_stock_traders": "403 429 462", "generic_ruins": "408 373",
    "europe_funeral": "360 383", "generic_funeral": "375", "physics_lab_02": "425x", "indian_famine": "405 455", "soviet_army_greeted": "470", "communist_leader": "472", "bul_making_bricks_for_school": "399 430", "peasant_revolt": "473", "communists_cheer": "474", "stalin_02": "477 478",
    "SOV_tank_column": "410 480", "finnish_soldiers_snow": "481", "yugoslavian_split": "479", "generic_communist_congress": "434 437", "SOV_purge_administration": "435 451 452", "soviet_soldiers": "449", "generic_handshake": "439", "stalin_propaganda": "450", "king_speech": "442 443", "tur_sultan_and_pashas": "398",
    "tur_kurdish_guerillas": "386", "tur_kurds_traditionalists_thwarted": "389 432", "gre_diplomacy": "387 424", "worker_protests": "378 457", "generic_dancing": "374 376 401x", "airplane_factory": "436", "airplane_crash": "414", "tur_industry": "392", "generic_construction_site": "394 459",
    "tur_turkish_soldiers": "446 448", "military_planning": "393 423", "tur_upheaval_celebration": "357 397 377", "generic_research_lab": "396", "tur_opposition_party": "431 388 458", "tur_ataturk_writing_desk": "362 370 438", "IRQ_ghazi_i_death": "413", "ENG_middle_eastern_conflict": "409", "generic_train": "422", "tur_soviets": "364",
    "tur_kemalists_positive": "365 371", "generic_rifles": "441", "SWI_open_air_gathering": "445 390", "gre_rural_rebels": "460", "tur_politician_march": "406 456", "SOV_mongolia_fortify_border": "440", "merchant_ship_01": "111 385",
    "tur_politician_march ": "483", "gathering_protest ": "484 427", "tur_military_affair": "485 467", "election_vote ": "486x 469", "tur_kemalist_officers ": "487 420", "generic_dancing ": "491x", "tur_upheaval_celebration ": "491", "generic_read_write ": "492 466",
    "generic_construction_site ": "490", "journalists_speech ": "489", "SOV_purge_administration ": "493", "generic_bombers": "495", "generic_train ": "486x", "tur_inonu_diplomacy": "463", "tur_ataturk_inonu_parliament": "465", "tur_industry ": "468 494", "tur_turkish_soldiers ": "464x", "generic_lend_lease": "464",
    "SOV_tank_column ": "421", "molotov_signing_pact": "496", "SWI_open_air_gathering ": "488x",
}.items():
    _k = _k.strip()
    OYUN[_k] = (OYUN.get(_k, "") + " " + " ".join(n for n in _v.split() if not n.endswith("x"))).strip()

# Dertler ve sonuçları (500-561)
for _k, _v in {
    "SOV_mongolia_fortify_border": "500", "gre_trial": "520 521 543", "tur_kemalist_officers": "547", "gathering_protest": "511 552", "generic_parliament": "503 510 530 544 545 548 560", "generic_strike": "512", "tur_political_rally": "513", "election_vote": "532 533 534 542",
    "generic_read_write": "505 506 514 515 540 541 546 549 553", "tur_upheaval_celebration": "501 502 561", "tur_turkish_soldiers": "504 522 550", "generic_train": "516", "tur_menderes_opposition": "531", "tur_inonu_diplomacy": "551",
}.items():
    OYUN[_k] = (OYUN.get(_k, "") + " " + _v).strip()

# "p_" ile başlayanlar kişi portresi, ötekiler olay ve yer fotoğrafı.
# Önce bunlar, sonra FOTO uygulanır: aynı olay ikisinde de varsa ve FOTO'daki görsel hazırsa o kazanır.
FOTO_ONCE = {
    "galatakopru": "560",
    "saglikb": "505",
    "missouri46": "13", "istsiluet": "115 292 549", "bogazgecis": "16 471", "potsdam_n": "5 330", "ziraatb": "17", "radyoevi": "151 348 374 412 504 546", "gazeteci": "18", "gazetebayi": "171 382 489 553", "istsinema": "345", "ddt": "114", "mekke": "121",
    "nurnberg": "277", "bmafis": "278", "panmunjom": "280", "kore_siper": "38", "ivy": "282", "berlinyolcu": "265", "musaddik": "274 275", "faruk": "276", "sam": "219", "bagdat": "270", "batumsahil": "254", "berlintank": "45", "yetimler": "310 445",
    "tito_ankara": "287", "tito_masa": "479", "marshall_atina": "24", "yamut52": "32", "ulgen49": "27 424", "meclis2": "135 164 367 415 544", "meclisbahce": "218 545", "kosk": "167 431", "mahalle": "365", "kizilaygm": "416 486 503 534",
    "opera52": "106", "konservatuvar": "107 375", "etnografya": "370", "gaziens": "340 371", "merdiven": "30 97", "ankaraev": "342", "izmirliman": "422 462 516", "cibali": "183 380 512", "ballik": "70 434 488", "koysinema": "178 80", "london48": "377 26", "dizgi": "94 99 383 493", "baski": "9 84 168 451 540",
    "fulton": "260", "hirosima3": "201", "gandiates": "279", "israilbelge": "203", "lefkosa": "58 284 550", "kibrisbag": "452", "batumbain": "250", "leninakan": "256 257", "gurcu": "253", "mugan": "252", "angorameclis": "137", "kurtkoy": "386", "artvin": "234 389", "sokak20": "225 522",
    "trumanbelge": "20", "bentdere": "165", "bmimza": "278", "mulkgar": "162 426", "ulusgar": "361", "eskimeclis": "14 19 532", "bogaz": "8", "bgazi": "88 222", "p_karabekir": "40 317", "taksim49": "353", "trumanmarshall": "205", "incesu": "360 511",
    "koykadin": "388 542", "anafartalar": "163 404 501 506", "ankcadde": "47", "aoc": "3", "kizilaypark": "95", "guvenpark": "85", "ulusmeclis": "15 29 456 513", "genclik": "91 304", "hintharita": "202",
    "merkezbank": "425 429", "disisleri": "363 423 551", "dtcf": "21 395 515 541", "ankgar": "401", "sinema50": "355", "sergievi": "394", "ulusgece": "36 427", "ankkale50": "341 459", "sehir37": "450", "macar": "409", "adana43c": "302", "kahire43": "303", "ertegun42": "306", "ikeankara1": "495", "ikeankara2": "412", "kayserimeydan": "384", "kayseribayram": "92", "samcemal": "267", "samgenel": "55 268", "bagdatkale": "413", "ankbanka": "153", "ankuzak": "4",
    "sayistay": "439 561", "hifzissihha": "396", "hruscovhindi": "410", "adanairmak": "378", "ike_hruscov": "463",
}
FOTO = {
    "missouri": "13 115", "ertegun_cenaze": "306", "molotov": "1 16", "talep": "11", "potsdam": "5", "potsdam_masa": "209", "bevin": "200", "p_koraltan": "2", "inonukoraltan": "33", "p_menderes": "6 232 533", "menderes38": "300", "p_demirag": "10",
    "inonubayar": "22 282x", "p_yucel": "102 136", "nazim_cankiri": "354", "p_nazim": "34 177", "p_sabahattin": "23 186", "marshall": "24",
    "dpkazandi": "29", "bayar50": "169", "p_koprulu": "156", "demirkirat": "157", "yeter": "81", "hilmiuran": "229", "saracoglu46": "15", "p_dogu": "26 343 344", "tugay": "31", "tugay_k": "38",
    "cakmak_kabir": "28", "p_cakmak": "25 41 448", "truman_dok": "20", "p_peker": "43 161 230", "karabekir": "40", "p_ethem": "42", "p_tandogan": "39 48",
    "pisevari": "50", "kadi": "51", "barzani_m": "262 263", "kavam": "52", "p_nurisaid": "53", "markos": "54", "grammos": "208", "dse": "238", "elas": "239", "yunan_multeci": "237", "paris46": "57", "enosis": "58 284",
    "sah": "285", "japon": "201", "hint_tren": "202", "israil": "203", "filistin2": "266", "gandi": "279", "nehru": "221", "stalin42": "44 240", "cenaze_st": "245", "beria": "246",
    "kore_atesk": "280", "churchill48": "272", "hasanoglan": "100", "enst_tarla": "80 90", "veysel": "101", "p_yahya": "103", "p_tanpinar": "104",
    "p_berger": "112", "galata2": "115x", "p_killigil": "120 211 213 441", "p_agaoglu": "122", "p_sonku": "123", "p_yalman": "176", 
    "sarikamis": "210", "sarikamis3": "214", "p_kut": "212", "enver": "87", "halife": "88", "omer": "217", "durru": "222", "halife_cami": "225", "p_abdulmecid": "226", "kadinvekil": "218x 352x",
    "kadinata": "247x", "nud36": "86 142", "vecihi14": "96", "raman": "301x", "p_halide": "300x", "inonu_hatay": "7",
    "erzincan": "289", "p_ruhisu": "108 346", "p_yalcin": "171", "p_muglali": "119", "p_sazak": "228", "p_falih": "168", "p_atsiz": "83 133", "p_togan": "139", "p_sarper": "8",
    "attlee2": "209x", "sov_piyade": "45", "p_bayar": "12 158 281 531", "sinop": "170", "meclis28": "164 510 530 548", "mao": "207", "zonguldak": "71 502", "p_necipfazil": "82 132", "haydarpasa": "302x",
    "ist52": "211x", "p_kurtbek": "166", "p_uran": "174", "p_groza": "271",
    "orhanveli": "350", "garip": "349", "karabekir2": "312 514", "p_tito": "204 249", "karabekir3": "314", "kadinvekil": "352",
}
FOTO = {k: " ".join(n for n in v.split() if not n.endswith("x")) for k, v in FOTO.items()}
FOTO = {k: v for k, v in FOTO.items() if v}
FOTO = {k: v for k, v in FOTO_ONCE.items() if k not in FOTO} | FOTO
# Odakta asıl fotoğraf yoksa kullanılacak fotoğraf.
YEDEK = dict(x.split("=") for x in """molotov=yalta sanfran=bmimza missouri=missouri46 sovyetelci=bogazgecis stenia=bogaz galata=istsiluet inonu_mos=kahire43 p_nurisaid=bagdat bgazi=istsiluet meclis=lozan kurultay=meclis2 p_dogu=london48
 zonguldak=cibali nazilli=cibali nazilli2=aoc_sut sumerbank=cibali enst_tarla=aoc sirkeci=mulkgar p_tito=tito_ankara p_sonku=istsinema meclis28=ulusmeclis p_sertel=gazeteci p_yalcin=gazetebayi vahdettin=vahdettin_f karabekir3=yetimler enver_batum=batumsahil
 p_kut=cephe15 tugay_s=kore_siper walker=ulgen49 marshall=marshallberlin anafartalar=ziraatb truman_kore=missouri_pire churchill48=potsdam_n hasanoglan=aoc seyhan=adanairmak churchill_inonu=adana43b halife_oda=vahdettin_f harp2=kizilaypark inonubayarfab=mahalle bayar_kongre=meclisbahce haydarpasa=ulusgar""".split())

# odak: (görsel, çerçeve rengi). Renk yolu gösterir: aynı yolun odakları aynı çerçeveyi taşır.
_O = {
    "lacivert": "molotovun_talepleri=molotov london=x londra_ile_ittifak=churchill_inonu san_francisco=sanfran missouri=missouri truman_doktrini=truman_kore avrupa_konseyi=churchill48 atlantige_basvuru=bayar_kongre kuzey_atlantik=bayar_eis "
                "yeni_bir_1925=sovyetelci montro_masada=stenia bahar_ticareti=galata finlandiya_yolu=inonu_mos bogaz_ussu=yavuz46 halk_demokrasileri=mao tuva_dilekcesi=stalin42 on_yedinci_yildiz=sovyetelci sadabat_ruhu=p_aras belgrada_mektup=p_tito arap_baskentleri=p_nurisaid "
                "nehrunun_selami=nehru istanbul_konferansi=bgazi misaki_milli=meclis musul_dosyasi=serbest on_iki_ada=rodos kibris_dosyasi=enosis",
    "gri": "dortlu_takrir=p_koprulu degismez_baskan=p_inonu eksigimiz_muhalefet=inonubayar turancilik_davasi=p_togan dortler_parti_kuruyor=p_bayar sinif_esasi=p_husnu yol_devlet=p_peker parti_devlet=p_tandogan is_kanunu_duzeni=nazilli yedi_duvel_raporu=sumerbank "
           "yedi_eylul=merkezbank susan_gazeteler=p_yalcin peker_basbakan=p_peker kimseye_muhtac_olmadan=nazilli2 utopya_devlet=kurultay",
    "gok": "yol_aydinlanma=p_yucel tonguc_baba=enst_tarla agaya_ragmen=p_oral halkevi_isigi=koysinema imece_kooperatifi=hasanoglan yucelin_bakanligi=p_yucel aydinlik_sandik=kadinvekil utopya_aydinlanma=kadinata "
           "tercume_burosu=dtcf devlet_konservatuvari=konservatuvar yurttan_sesler=veysel garip_siiri=garip bizim_koy=ballik devlet_tiyatrosu=p_muhsin halk_bilgisi=veysel beyaz_perde=p_sonku londra_1948=p_dogu ord_prof=etnografya",
    "kirmizi": "yol_demokrat=p_bayar kahve_kahve=demirkirat hurriyet_misaki=dp46 on_iki_temmuz=inonubayar hakim_teminati=p_koraltan beyaz_ihtilal=yeter cogunluk_sarhoslugu=dp50 traktorun_izinde=p_menderes utopya_demokrat=bayar50",
    "yesil": "yol_mukaddes=p_necipfazil maresalin_gonlu=p_cakmak buyuk_dogu_dergisi=p_necipfazil millet_partisi=p_bolukbasi ilahiyat_fakultesi=p_gunaltay ezan=merdiven anadolunun_sandigi=p_hbayur vakif_medeniyeti=halife_cami siyah_sapka_beyaz_takke=ist62 utopya_mukaddes=bgazi utopya_basyucelik=p_necipfazil",
    "kizil": "tspnin_odasi=gazeteci yol_sosyalist=p_nazim eski_tufek=p_husnu zonguldak_iscisi=zonguldak nazima_ozgurluk=nazim_cankiri genel_grev=galata2 sandikta_sol=p_sertel ihtilal_gecesi=haydarpasa kendi_yolumuz=p_sabahattin insan_manzaralari=p_sabahattin utopya_sosyalist=p_nazim utopya_halkcum=stalin42",
    "mor": "yol_turan=p_atsiz orkun_dergisi=p_sancar kislada_ant=harp esir_turkler=p_resulzade bolukten_orduya=harp2 bozkurtlarin_dirilisi=p_atsiz turk_birligi_daveti=p_togan tebriz_musul=pisevari baku_yolu=p_killigil utopya_turan=turkocagi toganin_yolu=p_togan turkiyat=p_koprulu utopya_kultur=semerkant",
    "toprak": "ciftciyi_topraklandirma=enst_tarla on_yedinci_madde=p_sazak buyuk_ciftlik=p_menderes terhis=sirkeci yeni_plan=inonubayarfab liberal_donus=anafartalar demir_aglar=ankgar marshall_plani=marshall ramandag=raman seyhan_baraji=seyhan yerli_kanatlar=nud36 "
              "oz_rapor=p_saracoglu izmir_erzincan=nazilli tuncbilek=zonguldak karabuk_eregli=zonguldak karayollari=saglikb bacali_anadolu=nazilli2 uzmanlar_cumhuriyeti=inonubayarfab",
    "haki": "orbayin_karargahi=p_orbay erzurum_hatti=erzurum19 bogaz_tahkimati=goeben motorlu_birlikler=tugay gerilla_plani=piyade amerikan_heyeti=walker milli_ekol=harp2 general_ihtiyaci=p_orbay kunuriye=tugay_s",
    "kanat": "yol_demirag=p_demirag besiktas_atolyesi=nud36 ulasin_meclisi=p_ulas gok_okulu=vecihi14 teskilatsiz_parti=p_demirag halkin_sectigi=meclis28 utopya_demirag=p_hurkus",
    "siyah": "sutlucedeki_fabrika=p_killigil yol_enver=enver adaslar=enver_hur bakunun_hatirasi=p_killigil kis_talimi=sarikamis2 amcanin_defteri=p_kut cankaya_kapisi=kosk giden_sandiklar=p_killigil utopya_cephane=p_killigil bes_bayrakli_masa=enver_batum utopya_kafkas=batumsahil kis_seferi=sarikamis",
    "bakir": "yakilan_kitap=karabekir2 yol_karabekir=p_karabekir yetim_yurdu=yetimler izmir_1923=p_karabekir turkiyenin_beli=karabekir on_yil_program=karabekir pasa_cankayada=p_karabekir utopya_yetim=koysinema kayseri_konya=etnografya utopya_gurbuz=erzurum19",
    "zumrut": "aldogan_dosyasi=meclis2 emekli_maresal=p_cakmak yol_senato=cakmak_ata bayurun_taslagi=p_hbayur bolukbasi_kursude=p_bolukbasi yirmi_temmuz=p_cakmak alti_ok_disari=kurultay utopya_senato=meclis28 utopya_nobet=cakmak_ata",
    "altin": "bekleyen_tabut=p_abdulmecid yol_hanedan=halife haydarabad_mektubu=durru beyrut_rihtimi=p_zoya kanun_431=vahdettin cenaze_namazi=halife_cami utopya_sessiz=ksabiha referandum=omer utopya_tacli=halife_oda sark_talebeleri=gaziens esitler_masasi=p_nurisaid utopya_dogu=bgazi",
}
ODAK = {o.split("=")[0]: (o.split("=")[1], r) for r, v in _O.items() for o in v.split() if not o.endswith("=x")}

# kişi kartları ve lider portreleri: oyundaki kişi -> fotoğraf
DANISMAN = {k: "p_" + k for k in """yucel peker saka gunaltay nihaterim sarper acikalin koprulu koraltan bolukbasi halide sertel sabahattin turkes necipfazil hurkus bayar menderes demirag
 gulek kurtbek sadak falih sazak ulas hbayur aras cami yalman killigil kut belen tonguc boran aybar topcu akseki koc nesin esatadil sirer irmak oral oner dervis kivilcimli belli turkkan esref azra resulzade saidsamil caferoglu mirzabala orbay""".split()}
DANISMAN["sabahattin"] = "sabahattin"
DANISMAN["erim"] = "p_nihaterim"
LIDER = {k: "p_" + k.removesuffix("_l") for k in "peker_l yucel_l bayar_l cakmak_l necipfazil_l esatadil_l atsiz_l turkes_l demirag_l belen_l".split()}
LIDER["basyuce_l"] = "p_necipfazil"
LIDER |= {"killigil_l": "p_killigil", "nihad_l": "p_nihad", "omerfaruk_l": "p_omerfaruk"}
DANISMAN["durrusehvar"] = "durru"
LIDER |= {k + "_l": "p_" + k for k in ("karabekir", "cebesoy", "hbayur")}
LIDER["cakmakn_l"] = "p_cakmak"
# 200 kişilik kadrodan serbest lisanslı portresi bulunanlar; karakter T45_<kimlik> ya da T45_<kimlik>_l adıyla eklenince bağlanır
KADRO = """sevket_rasit_hatipoglu cemil_cahit_toydemir sukru_sokmensuer tahsin_banguoglu nafi_atuf_kansu hamdullah_suphi_tanriover halil_ozyoruk sukru_kocak feridun_cemal_erkin numan_menemencioglu yakup_kadri_karaosmanoglu tevfik_kamil_koperler enis_akaygen mustafa_muglali abdurrahman_nafiz_gurman nuri_yamut zeki_dogan mehmet_ali_ulgen huseyin_husnu_emir_erkilet hasan_polatkan sadri_maksudi_arsal sedat_simavi""".split()
DANISMAN |= {k: "p_" + k for k in KADRO}
LIDER |= {k + "_l": "p_" + k for k in KADRO}

# Ulusal ruh simgeleri: ruh -> (görsel, çerçeve rengi)
_R = {
    "kanat": "havacilik=nud36 yol_demirag=p_demirag utopya_demirag=nud36",
    "gri": "zafer_ordusu=berlintank milli_sef=p_inonu/kosk sansur=baski yol_devlet=p_peker utopya_devlet=meclis2 devletcilik=merkezbank uzmanlar=sayistay kabuk=ulusmeclis istikrar_programi=ziraatb cunta_ruhu=ulusgece ic_yara=ankkale50 dort_yil=hifzissihha yedek_parca=mulkgar hileli_sandik=eskimeclis yipranma=ankuzak dogu_agir=kurtkoy azinlik_agir=izmirliman",
    "gok": "koy_enstituleri=enst_tarla/aoc koy_enstituleri_2=hasanoglan/koysinema yol_aydinlanma=p_yucel utopya_aydinlanma=konservatuvar beyin_gocu=dtcf olimpiyat=london48 moral_1=genclik moral_2=radyoevi bitti_ruh_kisla=opera52 bitti_ruh_dogu=veysel bitti_ruh_azinlik=anafartalar dertsiz=kizilaypark",
    "toprak": "karneli_yillar=cibali terhis=anafartalar toprak=aoc liberal=sinema50 marshall=marshallberlin bacali_anadolu=aoc_sut bolluk=seyhan/adanairmak gocmenler=macar bitti_ruh_ekmek=aoc_sut bitti_ruh_doviz=zonguldak",
    "lacivert": "truman_yardimi=missouri abd_egitimi=ulgen49 nato=yamut52 ucuncu_yol=disisleri aktif_tarafsizlik=kahire43 borclu_imparatorluk=bevin yorgun_dunya=berlinyolcu utopya_tito=tito_ankara yer_1=bogaz yer_2=izmirliman yer_3=sergievi yer_4=guvenpark yer_0=ankaraev utopya_onyedi=batumbain utopya_cozulme=bentdere utopya_dostkomsu=bogazgecis bitti_ruh_moskova=artvin",
    "haki": "kore=kore_siper silah_altinda=radyoevi yarim_terhis=ulusgar kis_seferi_ruhu=cephe15 utopya_nobet=p_cakmak",
    "kirmizi": "yol_demokrat=p_bayar utopya_demokrat=bayar50 koalisyon=meclisbahce ezici_cogunluk=p_menderes bitti_ruh_hurriyet=meclis28",
    "kizil": "yaralarini_saran_dev=molotov sovyet_ustleri=bogazgecis yol_sosyalist=p_nazim utopya_sosyalist=ballik yikik_birlik=stalin42 utopya_halkcum=stalin42 birlik_cumhuriyeti=molotov zorla_kolhoz=aoc",
    "yesil": "yol_mukaddes=p_necipfazil utopya_mukaddes=merdiven utopya_basyucelik=etnografya",
    "mor": "yol_turan=p_atsiz utopya_turan=semerkant utopya_kultur=dizgi milliyetler=mugan",
    "siyah": "yol_enver=p_killigil utopya_kafkas=batumsahil utopya_cephane=p_killigil",
    "altin": "yol_hanedan=vahdettin_f utopya_sessiz=istsiluet utopya_dogu=bagdat utopya_tacli=bgazi",
    "bakir": "yol_karabekir=p_karabekir utopya_yetim=yetimler dort_imza=leninakan utopya_gurbuz=karabekir3",
    "zumrut": "yol_senato=p_cakmak utopya_senato=eskimeclis",
}
RUH = {"t45_" + o.split("=")[0]: (o.split("=")[1].split("/")[0], r) for r, v in _R.items() for o in v.split()}
YEDEK |= {a.split("/")[0]: a.split("/")[1] for v in _R.values() for o in v.split() for a in [o.split("=")[1]] if "/" in a and a.split("/")[0] not in YEDEK}

# Wikimedia'dan ikinci tarama: danışman kartı ve komutan/lider portresi
_EK = """nurullah_esat_sumer cemil_sait_barlas faik_ahmet_barutcu behcet_uz abdulhalik_renda vildan_asir_savasir burhan_belge hasan_riza_soyak tevfik_ileri fatin_rustu_zorlu refik_sevket_ince ethem_menderes ahmet_hamdi_basar hilmi_ziya_ulken
 halet_cambel peyami_safa resat_nuri_guntekin sureyya_agaoglu tezer_taskiran celalettin_okten muzaffer_serif sukru_kanatli kurtcebe_noyan muzaffer_tugsavul nurettin_baransel ismail_hakki_tunaboylu nuri_berkoz""".split()
DANISMAN |= {k: "p_" + k for k in _EK + ["nazim", "atsiz", "togan", "karabekir", "cebesoy", "cakmak", "inonu", "saracoglu", "husnu", "uran", "sadak"]}
DANISMAN["sabahattin"] = "p_sabahattin"
LIDER |= {k: "p_" + k for k in _EK + KADRO}

_ALB = """abdulhalik_renda ahmet_hamdi_basar ahmet_tahtakilic aras avni_dogan bayar behcet_uz bolukbasi cakmak cami cebesoy cemil_sait_barlas coskan demirag emin_onat enis_akaygen erisirgil faik_ahmet_barutcu falih fatin_rustu_zorlu fethi_celikbas fevzi_lutfi_karaosmanoglu gedik gole gulek gunaltay halil_ozyoruk hasan_polatkan hasan_riza_soyak hasene_ilgaz hbayur inonu irmak karabekir kazim_taskent kemal_zaim_sunel koraltan kurdoglu kurtbek menderes nadir_nadi nafi_atuf_kansu nasuhioglu nihaterim numan_menemencioglu nuri_yamut nurullah_esat_sumer okmen omer_riza_dogrul oral peker refik_sevket_ince remzi_oguz_arik resat_nuri_guntekin sadak sadik_aldogan sadri_maksudi_arsal saka samet_agaoglu saracoglu sazak sevket_rasit_hatipoglu sirer sitki_yircali sukru_kocak sukru_sokmensuer tahsin_banguoglu tevfik_ileri tevfik_kamil_koperler tezer_taskiran ulas uran yakup_kadri_karaosmanoglu yucel yumnu_uresin yusuf_azizoglu""".split()  # TBMM Albümü
DANISMAN |= {k: "p_" + k for k in _ALB}
LIDER |= {k + e: "p_" + k for k in _ALB for e in ("", "_l")}

# Süreç, koltuk ve kurum olayları: olay -> aday fotoğraflar (ilk hazır olan kullanılır), hiçbiri yoksa dosyadaki varsayılan resim kalır.
ADAYLI = dict(x.split("=") for x in """
600=enst_tarla/kayserimeydan 601=aoc 602=p_sevket_rasit_hatipoglu/disisleri 603=kibrisbag 606=ziraatb 607=adanairmak 608=ankaraev
610=istsinema 611=marshall 612=aoc 613=ulusgar 616=ballik 617=ziraatb 618=ankuzak
620=mulkgar 621=kizilaygm 622=ankgar 626=mulkgar 627=ankgar 628=ulusgar
630=p_tonguc/hasanoglan/koysinema 631=p_yucel 632=artvin 633=gaziens 636=dizgi 637=konservatuvar 638=aoc_sut
650=p_hamdullah_suphi_tanriover/etnografya 651=opera52 652=dizgi 656=sergievi 657=konservatuvar 658=istsinema
660=ddt 661=saglikb 662=hifzissihha 666=kizilaypark 667=saglikb 668=yetimler
670=zonguldak 671=zonguldak 672=cibali 676=zonguldak 677=kizilaygm 678=zonguldak
690=ulusgece 691=merkezbank 692=meclis28 696=sayistay 697=ankbanka 698=sinema50
640=p_husnu/dizgi 641=baski 642=cibali 643=p_nazim 645=dtcf 646=opera52 647=meclis28 648=p_inonu 649=gazetebayi 770=dtcf
710=p_nazim 711=p_nazim 712=p_nazim 716=galatakopru 717=p_nazim 718=berlintank
720=p_sabahattin/dizgi 721=konservatuvar 722=p_sabahattin/ulusgar 726=baski 727=p_sabahattin/gazetebayi 728=p_sabahattin/bentdere
730=ulgen49 731=p_demirag 732=nud36 736=nud36 737=nud36 738=aoc_sut
740=raman/bagdat 741=hifzissihha 742=meclis2 746=raman/disisleri 747=zonguldak 748=raman/trumanmarshall
750=radyoevi 751=p_bayar 752=radyoevi 756=radyoevi 757=veysel 758=radyoevi
760=ankaraev 761=saglikb 762=kurtkoy 766=mugan 767=bentdere 768=saglikb
900=kurtkoy 901=leninakan 902=angorameclis 906=aoc 907=meclis2 908=barzani_m
680=ballik 681=anafartalar 682=sayistay 686=aoc_sut 687=ballik 688=ulgen49
800=p_peker 801=p_peker 802=p_peker 803=p_peker 805=p_saka/meclis2 806=p_saka/ankbanka 807=p_saka/ziraatb 808=p_saka/kayseribayram
810=p_gunaltay 811=p_gunaltay 812=p_gunaltay 813=p_gunaltay 815=p_koprulu 816=p_koprulu 817=p_koprulu 818=p_koprulu
820=p_aras/disisleri 821=p_aras/disisleri 822=p_aras/bogazgecis 823=p_aras/gazetebayi 825=p_numan_menemencioglu/izmirliman 826=adana43c 827=p_numan_menemencioglu/disisleri 828=p_numan_menemencioglu/izmirliman
830=p_acikalin/bevin 831=p_acikalin/trumanmarshall 832=p_acikalin/yamut52 833=p_acikalin/disisleri 835=p_fatin_rustu_zorlu/disisleri 836=lefkosa 837=p_fatin_rustu_zorlu/lefkosa 838=p_fatin_rustu_zorlu/disisleri
840=p_sukru_sokmensuer/sayistay 841=cibali 842=p_sukru_sokmensuer/ulusmeclis 843=p_sukru_sokmensuer/sayistay 845=p_erisirgil/dtcf 846=p_erisirgil/eskimeclis 847=p_erisirgil/kayserimeydan 848=p_erisirgil/ulusgar
850=p_fevzi_lutfi_karaosmanoglu 851=gazetebayi 852=p_fevzi_lutfi_karaosmanoglu 853=meclis28 855=p_sirer 856=gaziens 857=p_sirer 858=aoc
860=p_tahsin_banguoglu/dtcf 861=dizgi 862=p_tahsin_banguoglu/dtcf 863=p_tahsin_banguoglu/baski 865=p_tonguc 866=meclis28 867=p_tonguc 868=angorameclis
870=p_oral/adanairmak 871=kayseribayram 872=izmirliman 873=ddt 875=p_aydemir 876=ankbanka 877=p_aydemir 878=sayistay
880=p_omurtak/kosk 881=ulgen49 882=p_omurtak/yamut52 883=p_omurtak/radyoevi 885=p_cakmak 886=merdiven 887=p_cakmak 888=p_cakmak
890=p_abdurrahman_nafiz_gurman/kosk 891=ulusgece 892=p_abdurrahman_nafiz_gurman/radyoevi 893=p_abdurrahman_nafiz_gurman/ulusgece
700=p_demirag 701=p_demirag 702=p_demirag 703=bogaz 706=nud36 707=p_demirag 708=p_demirag
780=ziraatb 781=ziraatb 782=ankgar 783=cibali 784=zonguldak 785=merkezbank 786=mugan 787=opera52 788=hifzissihha
790=cibali 791=ziraatb 792=mulkgar 793=cibali 794=izmirliman 795=ankbanka 796=dtcf 797=etnografya 798=saglikb
406=p_bolukbasi 418=p_menderes 436=p_demirag 362=p_kirdar 364=p_gerede 366=p_urguplu 369=p_refik_sevket_ince 385=p_turker 392=p_kazim_taskent 393=p_asya 398=p_tayfur_sokmen 399=p_baltacioglu 428=p_bolukbasi 470=p_aras
150=p_kurtbek 229=p_uran 245=cenaze_st/stalin42 244=beria 403=p_hasan_polatkan 402=p_fevzi_lutfi_karaosmanoglu 117=p_saracoglu 46=p_saracoglu 184=p_koprulu 173=p_tahsin_banguoglu 397=p_dogu 33=etnografya 60=leninakan 104=p_tanpinar 7=p_inonu
62=bogaz 138=p_yalman 405=adanairmak 455=adanairmak 414=lefkosa 437=p_necipfazil 417=radyoevi 411=ulusmeclis 420=kosk 206=bevin 354=p_nazim
2000=dtcf 2001=meclis2 2006=veysel 2007=dtcf 2008=galatakopru
2010=p_gulek 2011=p_gulek 2012=izmirliman 2013=gazetebayi 2016=p_gulek 2017=p_gulek 2018=ulusgece
2020=p_halide 2021=p_halide 2022=ulusgar 2026=p_halide 2027=gazetebayi 2028=meclis28
2030=izmirliman 2031=gazetebayi 2032=sayistay 2036=izmirliman 2037=kayserimeydan 2038=baski
2040=p_sertel2/baski 2041=p_sertel2/baski 2042=p_sertel2/disisleri 2046=dizgi 2047=baski 2048=radyoevi 2060=kosk
990=eskimeclis 991=ankaraev 992=genclik 993=dtcf 994=ziraatb 995=istsinema 996=anafartalar 997=kizilaygm 998=ulusgar 999=artvin
2100=gazetebayi 2101=artvin 2102=kosk 2106=sayistay 2107=kosk 2108=artvin
2110=p_yalman 2111=baski 2112=p_yalman 2116=ankgar 2117=baski 2118=dizgi
2120=p_bolukbasi 2121=p_bolukbasi 2122=meclis2 2126=p_bolukbasi 2127=sayistay 2128=ulusmeclis
2130=ankkale50 2131=p_nafi_atuf_kansu 2132=baski 2133=p_sukru_kocak 2135=p_tito 2136=p_oral 2137=p_ahmet_hamdi_basar 2138=p_omer_riza_dogrul 2139=p_huseyin_husnu_emir_erkilet 2140=p_hasene_ilgaz 2141=sergievi 2142=ulgen49 2143=dizgi
2206=mahalle 2207=p_cebesoy 2208=p_sadri_maksudi_arsal 2211=p_tevfik_ileri 2215=p_hilmi_ziya_ulken 2216=ankcadde 2218=p_enis_akaygen 2219=p_hasan_riza_soyak 2220=p_faik_ahmet_barutcu 2221=kayseribayram 2223=p_resulzade/bagdatkale 2226=dizgi 2229=p_peyami_safa/baski 2209=sokak20
2134=etnografya 2150=p_yakup_kadri_karaosmanoglu 2151=p_fethi_celikbas 2152=cibali 2153=sokak20 2155=dtcf 2156=ilyada 2157=p_nurullah_esat_sumer 2158=p_faik_ahmet_barutcu 2159=p_osman_turan 2160=izmirliman 2161=bogaz 2162=ankkale50
2230=p_sukru_sokmensuer 2231=p_halil_ozyoruk 2232=p_remzi_oguz_arik
2240=p_saracoglu 2241=eskimeclis 2242=disisleri 2243=ankkale50 2244=artvin 2245=p_orbay 2246=mulkgar 2247=p_yalman 2248=ziraatb 2249=ankgar 2250=ulusmeclis 2251=p_saka 2252=meclis28 2253=gaziens 2254=ankaraev 2255=bentdere
2163=meclis2 2164=ankgar 2165=adanairmak 2166=bentdere 2167=disisleri 2168=ballik 2169=eskimeclis 2170=galatakopru 2171=bagdat 2172=sokak20 2173=p_gagarin 2174=berlinduvar
2070=sayistay 2071=gazetebayi 2072=eskimeclis 2076=sayistay 2077=merkezbank 2078=ankaraev 2080=cibali 2081=artvin 2082=meclisbahce 2086=zonguldak 2087=ziraatb 2088=gazetebayi 2090=ankkale50 2091=gaziens 2092=ballik 2096=saglikb 2097=hifzissihha 2098=artvin
2180=kizilaygm 2181=ankbanka 2182=ballik 2186=ankbanka 2187=ankaraev 2188=mahalle 2190=mahalle 2191=ankuzak 2192=ankcadde 2196=ankkale50 2197=ulusgar 2198=ulusgece
2300=bentdere 2301=ballik 2302=bulgarkadin 2303=bentdere 2304=musulcarsi 2305=halepsokak 2306=kerkuk3 2307=bagdatyan 2308=tahrangar 2309=disisleri 2310=izmirliman 2311=belgradpazar 2312=ulusgece 2313=ankaraev
2320=bagdatmidan 2321=radyoevi 2322=bogazgecis 2323=ankgar 2324=gazetebayi 2325=p_nazim 2326=tahranperon 2327=urdun 2328=bandung 2329=halife_cami 2330=disisleri 2331=kurtkoy 2332=gazeteci 2333=bogaz
2334=sanfran 2335=yukgari 2336=musuldicle 2337=disisleri 2340=ankkale50 2341=ankaraev 2342=sadirvan 2343=mahalle 2344=cibali 2345=meclis2 2346=kahvebaraka 2347=eminonucadde 2348=iskelehalk 2349=ahsapev 2350=yamacev
2360=atarabasi 2361=kenarcocuk 2362=hamal 2366=darsokak 2367=carsi62 2368=koykadin
""".split())
# 910-989 kişi süreçleri: her onluk bir kişinin; ilk numaralar sahne, 6-8 sonuç
for _o, _p, _t in (("91", "orbay", "kosk yamut52 ulusgece"), ("92", "koprulu", "dtcf meclis28 disisleri"), ("93", "gunaltay", "dtcf meclis2 ulusmeclis"), ("94", "sarper", "disisleri disisleri disisleri"),
                   ("95", "urguplu", "meclis2 gazetebayi disisleri"), ("96", "cakmak", "ulusgar ulusmeclis merdiven"), ("97", "numan_menemencioglu", "disisleri izmirliman bogazgecis"), ("98", "peker", "meclis28 ulusmeclis sayistay")):
    _t = _t.split()
    for _n in range(10): ADAYLI[_o + str(_n)] = f"p_{_p}/{_t[_n % 3]}" if _n in (0, 2, 6, 8) else f"{_t[_n % 3]}/p_{_p}"
for _k in ("tonguc", "aydemir"): DANISMAN[_k] = LIDER[_k] = "p_" + _k
ADAYLI = {k: [f for f in v.split("/") if f != "x"] for k, v in ADAYLI.items()}
for _v in ADAYLI.values():
    for _k in _v: FOTO.setdefault(_k, "")

# Karar simgeleri: koltuk adaylarının portreleri (koltuk -> sıradaki kişiler, koltuk.py ile aynı sıra) ve karar kategorilerinin fotoğrafları.
_K = """bas lacivert saracoglu peker saka gunaltay menderes koprulu urguplu
dis gok saka sadak aras numan_menemencioglu acikalin koprulu fatin_rustu_zorlu
ic gri uran sukru_sokmensuer erisirgil fevzi_lutfi_karaosmanoglu gedik nasuhioglu gole
egitim kirmizi yucel sirer tahsin_banguoglu tonguc tevfik_ileri
tarim yesil sevket_rasit_hatipoglu oral aydemir okmen - kurdoglu coskan
kurmay haki orbay omurtak cakmak abdurrahman_nafiz_gurman nuri_yamut"""
KARARG = {f"t45_kl_{s}_{n}": ("p_" + k, r) for s, r, *v in map(str.split, _K.splitlines()) for n, k in enumerate(v, 1) if k != "-"}
KATEGORI = {"t45_" + a: (k, r) for a, k, r in (x.split("/") for x in """duzen/meclis2/lacivert defter/meclis28/gri kuzey/leninakan/kizil dr_moskova/bogaz/kizil dr_ekmek/ziraatb/yesil dr_doviz/zonguldak/bakir dr_hurriyet/baski/lacivert
 dr_kisla/ulusgece/haki dr_dogu/kurtkoy/toprak dr_azinlik/kibrisbag/gok sandik/ulusmeclis/kirmizi dertler/ankaraev/gri koltuk/eskimeclis/altin kr_toprak/mulkgar/yesil kr_kasa/merkezbank/bakir kr_soz/radyoevi/gok
 hafiza/etnografya/mor durum/kayserimeydan/toprak anlatici/dizgi/gri ulku_kat/angorameclis/altin enver_kat/enver/zumrut komsular/disisleri/gok ic/ankgar/kirmizi kultur/opera52/mor savas/yamut52/haki ilk/saracoglu46/kirmizi""".split())}

for _k in ("koc", "nesin"):  # bulunan serbest görsel mezar ve pano fotoğrafı, portre değil
    DANISMAN.pop(_k, None); LIDER.pop(_k, None); LIDER.pop(_k + "_l", None)
