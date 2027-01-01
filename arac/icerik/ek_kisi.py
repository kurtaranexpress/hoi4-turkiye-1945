"""Araştırmadan gelen, çoğu az bilinen isimler."""
B = "GFX_idea_europe_generic_"
EK_OZ = {
 "uran": ("Sandıkların Bakanı", "political_power_factor = 0.08\nstability_factor = -0.03"), "sirer": ("Maarif'te Fren", "political_power_factor = 0.06\nresearch_speed_factor = -0.03"),
 "irmak": ("İlk Çalışma Bakanı", "stability_factor = 0.03\nindustrial_capacity_factory = 0.02"), "oral": ("Çukurova'nın Vekili", "production_speed_buildings_factor = 0.04\nstability_factor = -0.02"),
 "sadak": ("Ölçülü Hariciyeci", "trade_opinion_factor = 0.1"), "falih": ("Çankaya'nın Kalemi", "drift_defence_factor = 0.15"), "karabekir": ("Şark Cephesi Kumandanı", "army_core_defence_factor = 0.08\nwar_support_factor = 0.04"),
 "cebesoy": ("Uzlaştırıcı Paşa", "stability_factor = 0.04\ntrade_opinion_factor = 0.04"), "sazak": ("Eskişehir'in Toprağı", "democratic_drift = 0.03\nproduction_speed_buildings_factor = 0.03"),
 "oner": ("Davacı Avukat", "democratic_drift = 0.04\nstability_factor = -0.02"), "ulas": ("İkinci Grup'tan Kalan", "democratic_drift = 0.03\ndrift_defence_factor = 0.1"), "hbayur": ("Kopuşun Tarihçisi", "democratic_drift = 0.03\nresearch_speed_factor = 0.02"),
 "aras": ("Moskova'yı Bilen Adam", "trade_opinion_factor = 0.08"), "cami": ("Millî Mücadele Solu", "communism_drift = 0.03\nstability_factor = 0.02"), "dervis": ("Takma Adlı Romancı", "communism_drift = 0.02\nwar_support_factor = 0.02"),
 "kivilcimli": ("Mahpus Kuramcı", "communism_drift = 0.04\nresearch_speed_factor = 0.02"), "borkluce": ("Sendika Sorumlusu", "industrial_capacity_factory = 0.04\ncommunism_drift = 0.02"), "belli": ("Dağa Giden Öğrenci", "communism_drift = 0.03\narmy_attack_factor = 0.02"),
 "turkkan": ("Rakip Bozkurt", "fascism_drift = 0.05\nstability_factor = -0.03"), "esref": ("Sebilürreşad", "democratic_drift = 0.02\nstability_factor = 0.03"), "yalman": ("Vatan Gazetesi", "democratic_drift = 0.04"),
 "azra": ("Homeros'un Dili", "research_speed_factor = 0.03"),
}
F = lambda f: f"has_country_flag = {f}"
EK_KISI = [
 ("uran", "Hilmi Uran", "GFX_idea_tur_hilmi_uran", 100, "", "İçişleri Bakanı. 1946 sandıkları onun masasından geçecek."),
 ("sirer", "Reşat Şemsettin Sirer", B + "3", 80, "", "Sivas milletvekili. Enstitülere parti içinden karşı çıkanların başında."),
 ("irmak", "Sadi Irmak", B + "4", 90, "", "Hekim, profesör, Çalışma Bakanı."),
 ("oral", "Ali Cavit Oral", B + "5", 90, "", "Adana milletvekili. Toprak kanununun on yedinci maddesine karşı konuştu."),
 ("sadak", "Necmettin Sadak", B + "6", 110, "date > 1947.9.1", "Gazeteci, toplumbilimci. 1947'den sonra dışişlerinin başında."),
 ("falih", "Falih Rıfkı Atay", B + "1", 90, "", "Milletvekili ve başyazar. Partinin sesi, bazen vicdanı."),
 ("karabekir", "Kâzım Karabekir", "GFX_idea_tur_kazim_karabekir", 130, "date < 1948.1.26", "Kars'ı 1920'de geri alan komutan, 1925'in kapatılan muhalifi, yeniden milletvekili."),
 ("cebesoy", "Ali Fuat Cebesoy", "GFX_idea_tur_ali_fuat_cebesoy", 110, "", "Millî Mücadele'nin ilk komutanlarından. Hem Ankara'nın hem muhaliflerin dinlediği paşa."),
 ("sazak", "Emin Sazak", B + "2", 80, "", "Eskişehirli toprak sahibi. Mayıs 1945 bütçesine ret veren beşinci isim."),
 ("oner", "Kenan Öner", B + "3", 100, F("t45_dp_kuruldu"), "İstanbullu avukat. Demokratların en sert kanadı."),
 ("ulas", "Hüseyin Avni Ulaş", B + "4", 90, "", "Birinci Meclis'te İkinci Grup'un önderlerindendi. Yirmi yıldır aynı şeyi söylüyor: Meclis üstündür."),
 ("hbayur", "Yusuf Hikmet Bayur", B + "5", 100, "date > 1946.1.1", "İnkılap tarihçisi, partisinden ihraç edilmiş milletvekili."),
 ("aras", "Tevfik Rüştü Aras", B + "6", 110, "", "On üç yıl dışişleri bakanlığı yaptı. Moskova'yla dostluğun son tanıklarından."),
 ("cami", "Cami Baykurt", B + "1", 100, "date < 1949.1.1", "1920'nin ilk İçişleri Bakanı, şimdi Tan yazarı. Mareşal'le sosyalistleri aynı masada düşünebilen tek kişi."),
 ("dervis", "Suat Derviş", B + "2", 80, "", "Romancı ve gazeteci. Adı yasak olunca takma adla yazıyor."),
 ("kivilcimli", "Dr. Hikmet Kıvılcımlı", B + "3", 110, "date > 1950.7.15", "1938'den beri içeride. Hücresini kütüphaneye çevirdi."),
 ("borkluce", "Mustafa Börklüce", B + "4", 80, F("t45_sol_yasal"), "Türkiye Sosyalist Partisi'nin sendika işlerine bakan adam. Tarih kitapları adını pek anmaz."),
 ("belli", "Mihri Belli", B + "5", 80, F("t45_sol_yasal"), "Yunanistan dağlarına gidip dövüşen Türkiyeli komünist."),
 ("turkkan", "Reha Oğuz Türkkan", B + "6", 90, F("t45_turkcu_serbest"), "Bozkurt dergisinin genç yöneticisi, Atsız'ın rakibi ve davadaki arkadaşı."),
 ("esref", "Eşref Edip Fergan", B + "1", 90, "", "Mehmed Âkif'in Sebilürreşad'daki arkadaşı. Dergiyi yeniden çıkarmanın peşinde."),
 ("yalman", "Ahmet Emin Yalman", B + "2", 100, "", "Vatan gazetesinin sahibi. Hem Demokratları hem Nâzım'ın affını savunuyor."),
 ("azra", "Azra Erhat", B + "3", 70, "NOT = { has_idea = t45_beyin_gocu }", "Otuz yaşında klasik filolog. Homeros'u Türkçeye konuşturuyor."),
]
