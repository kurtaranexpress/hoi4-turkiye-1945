"""Savaş sonrası sanayi planı ve Aydemir'den gelen kırılmalar. Plan bilgisi: İkinci Adam, cilt 2."""
from dsl import *
from icerik.olaylar import O, P, E_, YAZ, GOST, MEC
F_, EKO = "GFX_focus_generic_", "FOCUS_FILTER_INDUSTRY"
fikir("t45_bacali_anadolu", "Bacalı Anadolu", "Erzincan'da dokuma, Tunçbilek'te santral, Ereğli'de çelik. Akşam köyde ampul yanıyor. Bedeli: Amerikan parası az geliyor, her lira tartışılıyor.", "generic_central_management", "industrial_capacity_factory = 0.1\nproduction_speed_buildings_factor = 0.1\nstability_factor = 0.03\ntrade_opinion_factor = -0.1")
fikir("t45_uzmanlar", "Uzmanlar Cumhuriyeti", "“Önce kalkınma, sonra seçim.” Cümle her yıl haklı görünüyor, sıradaki yıl hiç gelmiyor.", "generic_central_management", "industrial_capacity_factory = 0.15\nresearch_speed_factor = 0.05\npolitical_power_factor = 0.05\nstability_factor = -0.1")
odak("oz_rapor", "7 Mayıs 1945 Tarihli Rapor", "Savaş sonrası sanayi planının özü hükümetin çekmecesinde hazır. Sekreteri Şevket Süreyya Aydemir, siyasi sahibi Bakan Fuat Sirmen. Parti Genel Sekreterliği yapmış Esendal ise fabrika medeniyetini hiç sevmiyor.", F_ + "industry_2", 88 + 14, 1, pp(25) + "add_tech_bonus = { name = t45_plan bonus = 0.5 uses = 1 category = industry }\n", ["ciftciyi_topraklandirma"], filtre=EKO)
loc("t45_plan", "Savaş Sonrası Sanayi Planı")
odak("izmir_erzincan", "İzmir'de Basma, Erzincan'da Dokuma", "Biri limanın yanında, öteki 1939 depreminin enkazında. İkincisini hesap uzmanı istemedi, Erzincanlılar istedi.", F_ + "industry_1", 87 + 14, 2, bina(339, "industrial_complex") + bina(353, "industrial_complex") + gecim(-2), ["oz_rapor"], filtre=EKO)
odak("tuncbilek", "Tunçbilek Santralı", "Linyit ocağının ağzına santral. Kömürü trene yüklemek yerine elektriği tele yüklemek.", F_ + "industry_3", 89 + 14, 2, bina(343, "industrial_complex") + "343 = { add_building_construction = { type = infrastructure level = 1 instant_build = yes } }\n", ["oz_rapor"], filtre=EKO)
odak("bacali_anadolu", "İktisadî Dumlupınar", "Aydemir'in sözü: askerî zafer sanayide tekrarlanacak. Halk planı beğenmezse planı değiştirmek de planın parçası olacak.", F_ + "workers", 87 + 14, 3, fikir_ekle("t45_bacali_anadolu") + bati(-6) + gecim(-6) + rejim(0.05), ["izmir_erzincan", "tuncbilek"], ["uzmanlar_cumhuriyeti", "liberal_donus"], kosul_="date > 1946.3.8", filtre=EKO)
odak("uzmanlar_cumhuriyeti", "Önce Kalkınma", "Uzman grafiği gösteriyor: seçim yapılırsa çizgi kırılıyor. Grafik doğru. Çizgiyi kimin çizdiğini soran yok.", "GFX_goal_generic_secret_weapon", 89 + 14, 3, fikir_ekle("t45_uzmanlar") + bina(356, "industrial_complex", 2) + rejim(-0.2) + bati(-10) + subay(5), ["izmir_erzincan", "tuncbilek"], ["liberal_donus"], kosul_="date > 1946.3.8", filtre=EKO, ai=0)
O("t45.228", "Ağanın Pazarlığı", "Eskişehirli Emin Sazak geldi, lafı uzatmadı: toprak kanunundan vazgeçilirse topraklarının bir bölümünü hükümete bağışlayacak. Şapkası dizinde, teklif samimi, bakışı da hesaplı.", [
    ("Bağışı kabul et, kanunu yavaşlat.", gecim(-3) + ist(0.03) + pp(40) + "clr_country_flag = t45_toprak_ciddi\n", 8), ("Kanun bağışla değişmez.", rejim(0.03) + ist(-0.02) + pop("democratic", 0.02) + pp(-20), 6)], MEC)
O("t45.232", "En Tehlikeli Adamınız", "İktisatçı Ahmet Hamdi Başar yeni partinin kurucularına Menderes'i işaret ediyor: “En kuvvetli adamınız, en tehlikeli adamınızdır.” Menderes karşı masada, güzel konuşuyor, herkes onu dinliyor.", [
    ("Kuvvetli olsun da.", pop("democratic", 0.02), 12), ("Not al. Bir gün lazım olur.", rejim(0.03) + pop("democratic", -0.01), 4)], P + "opposition_party")
O("t45.230", "Peker'in Dosyası", "Başbakan Peker masaya bir dosya koydu: Menderes tutuklansın, Demokrat Parti kapatılsın. Aydemir'in anlattığına göre Peker bunu düşündü, İnönü razı olmadı. Dosya önünde, kalem de.", [
    ("Dosyayı geri ver. (Tarihî)", rejim(0.06) + bati(2), 14),
    ("İmzala.", bayrak("t45_dp_yasak") + rejim(-0.3) + bati(-15) + ist(-0.08) + subay(12) + pp(120) + pop("democratic", 0.06) + "if = {\n\tlimit = { has_country_flag = t45_yol_devlet }\n" + gir(ulku(15)) + "\n}\n", 1)], MEC, {
    "n": "Kurumlar bazen imzalanmayan kâğıtlar sayesinde ayakta kalır. Arşivde en zor bulunan belge de odur."})
O("t45.229", "“On İki Sene Kâfidir”", "Kasım 1948. Hilmi Uran'ın hatıralarına göre İnönü cumhurbaşkanlığından çekilmek, partisini seçime meydandan kendisi götürmek istiyor. Bir cumhurbaşkanlığı için on iki yılın yeterli olduğunu söylüyor. Bunun için kurultay toplanması lazım, kimse acele etmiyor.", [
    ("Kurultay toplanmasın. (Tarihî)", pp(30), 14),
    ("Çekil ve meydana in.", pop("neutrality", 0.07) + rejim(0.15) + bati(4) + pp(-100) + ist(0.02) + subay(-5), 4)], P + "inonu_diplomacy", {
    "n": "Bu konuşma tek bir hatıraya dayanıyor. Gerçekleşseydi 1950'de seçmen, duvardaki resme değil terleyen bir adama oy verecek ya da vermeyecekti."})
O("t45.231", "Keçiler", "Seçimi kaybeden Halk Partili Süreyya Anamur'un açıklaması kısa: “Beni Koraltan değil keçiler mağlup etti.” Orman kanunu keçiyi yasaklamıştı, keçi sahibi de sandığı bekliyordu.", [
    ("Keçi de seçmendir.", ist(0.01) + gecim(-1), 10), ("Orman da seçmendir, ama oyu yok.", pp(15), 4)], E_ + "peasant_revolt")
