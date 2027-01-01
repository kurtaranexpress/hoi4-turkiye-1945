"""On yedinci cumhuriyet: Sovyetler Birliği'ne katılma. Örnekler gerçek (Tuva 1944, Baltık 1940), Türkiye'nin katılması kurgudur."""
import dsl
from dsl import *
from icerik.odaklar import iktidar, parti
from icerik.olaylar import O, P, E_, YAZ, GOST, SOVY
from icerik.sovyet import catlak
F_, G = "GFX_focus_generic_", "GFX_goal_generic_"
B17 = "t45_birlikte"
def sonra(*l): return "hidden_effect = {\n" + "\n".join(f"\tcountry_event = {{ id = {i} days = {g} }}" for i, g in l) + "\n}\n"
IC = "has_country_flag = t45_birlikte\nis_subject_of = SOV"

fikir("t45_birlik_cumhuriyeti", "On Yedinci Cumhuriyet", "Tabela iki dilde. Üst satır büyük. Bakanlıkların yerinde komiserlikler, komiserlerin yanında ikinci sekreterler var. İkinci sekreterler Türkçe bilmiyor.", "generic_communist_army", "political_power_factor = -0.4\nindustrial_capacity_factory = 0.15\nproduction_speed_industrial_complex_factor = 0.2\nconsumer_goods_factor = 0.08\nstability_factor = -0.15\nconscription_factor = 0.1")
fikir("t45_zorla_kolhoz", "Zorla Kolektif", "Öküz devletin, borç köylünün.", "generic_disjointed_gov", "stability_factor = -0.1\nlocal_resources_factor = 0.1\nconsumer_goods_factor = 0.05\nproduction_speed_buildings_factor = 0.05")
fikir("t45_toros_direnisi", "Toros'taki Işıklar", "Geceleri dağda on iki ışık sayılıyor. Gündüz köylü hiçbirini görmemiş.", "generic_infantry_bonus", "stability_factor = -0.08\narmy_org_factor = -0.05\nproduction_speed_infrastructure_factor = -0.15")
fikir("t45_utopya_onyedi", "Maddeyi Okuyan Ülke", "Birlikten imzayla girildi, maddeyle çıkıldı. Bedeli: geride kalan yıllar. Geri dönmeyenlerin evlerinde ışık hâlâ açık bırakılıyor.", "generic_morale_bonus", "stability_factor = 0.1\nwar_support_factor = 0.15\npolitical_power_factor = 0.15\nproduction_speed_buildings_factor = 0.1\ndrift_defence_factor = 0.4\nconsumer_goods_factor = 0.03")
fikir("t45_utopya_cozulme", "Çözülen Buz", "Kampların kapısı aralandı, fabrikalar çalışıyor, sansür yarım gün. Bedeli: kapıyı aralayan el, istediği gün kapatabilir.", "generic_communist_army", "industrial_capacity_factory = 0.2\nresearch_speed_factor = 0.12\nproduction_speed_industrial_complex_factor = 0.2\nstability_factor = 0.03\npolitical_power_factor = -0.25")

odak("tuva_dilekcesi", "Tuva'nın Dilekçesi", "Ağustos 1944'te Tuva Halk Cumhuriyeti birliğe alınmayı istedi, ekimde kabul edildi. Dünya gazetelerinin çoğu fark etmedi. 1940'ta üç Baltık parlamentosu da istemişti; seçimde tek liste vardı.\\n\\n(Türkiye'de böyle bir başvuruyu isteyen örgütlü bir hareket bilinmiyor. Buradan sonrası kurgudur, yöntemler gerçektir.)", F_ + "soviet_politics", 11, 5,
     sov(-10) + bati(-15) + pp(30) + subay(20), ["halk_demokrasileri"], kosul_="has_government = communism\nis_subject = no\nhas_idea = t45_sovyet_ustleri\nNOT = { has_global_flag = t45_sscb_dagildi }", ai=0)
odak("on_yedinci_yildiz", "On Yedinci Yıldız", "Birlikte on altı cumhuriyet var. Dilekçe Rusça yazıldı, Türkçesi sonradan eklendi. Kuryenin valizinde Atatürk'ün Nisan 1920'de Lenin'e yazdığı mektubun kopyası da var; ek olarak konulmuş, neyin eki olduğu belli değil.\\n\\n§RDikkat:§! Ordunun önemli bir bölümü bunu kabul etmeyecek. Başvuru iç savaş demektir.", F_ + "join_comintern", 11, 6,
     "if = {\n\tlimit = { has_country_flag = t45_kars_affi }\n\tcountry_event = { id = t45.330 days = 10 }\n\telse = { country_event = { id = t45.477 days = 10 } }\n}\n", ["tuva_dilekcesi"], kosul_="has_government = communism\nis_subject = no\ncommunism > 0.4\nNOT = { has_civil_war = yes }\nNOT = { has_global_flag = t45_sscb_dagildi }", sure=10, ai=0)

O("t45.330", "Moskova'nın Dört Şartı", "Cevap üç haftada geldi, teşekkür cümlesiz. Kars Ermenistan'a, Artvin kıyısı Gürcistan'a verilecek. Boğazlar doğrudan Birlik komutasında. Ordu Kızıl Ordu'ya katılacak, albaydan yukarısı “yeniden incelenecek”. Parti yönetimini Moskova onaylayacak. Son sayfada imza için ayrılan yer, şartlardan büyük.\\n\\nErzurum'daki kolordu komutanı telefonlara çıkmıyor.", [
    ("İmzala. Ordu ne yaparsa yapsın.", "start_civil_war = { ideology = neutrality size = 0.45 }\n" + bati(-40) + ist(-0.2) + sonra(("t45.331", 60)), 3, "NOT = { communism > 0.6 }"),
    ("İmzala. Kışlaların yarısı bizimle.", "start_civil_war = { ideology = neutrality size = 0.3 }\n" + bati(-40) + ist(-0.15) + sonra(("t45.331", 60)), 4, "communism > 0.6"),
    ("Dilekçeyi geri çek. “Yazım hatası vardı.”", sov(25) + bati(10) + ist(0.05) + sd(0.05) + catlak(4), 8)], SOVY, {
    "n": "Küçük devlet büyük devlete şartla girmez, şartları içeride öğrenir. Estonya, Letonya ve Litvanya 1940'ta bunu bir yaz içinde öğrendi.",
    "s": "Halkların birliğini istemiştik. Gelen kâğıtta halk kelimesi bir kez geçiyor, onda da “düşmanı”.",
    "k": "Bağımsızlık karakterimdir diyenin masasında yazılıyor bu. Masa da utansın.",
    "t": "Kırım'ı, Ahıska'yı trene bindirenler şimdi bilet gişesi açtı."})
O("t45.331", "Yüzde 98,7", "Referandum yapıldı. Tek soru, tek kutu, kabin yok. Katılım yüzde 99,2, evet yüzde 98,7. Bilecik'te bir sandık görevlisi sayıma başlamadan önce sonucu radyodan duydu, yine de saydı. Kendi sayısını cebine koydu.", [
    ("Birliğe hoş geldik.", "set_country_flag = t45_birlikte\n" + "add_ideas = t45_birlik_cumhuriyeti\n" + "SOV = {\n\ttransfer_state = KARS_ID\n\tif = {\n\t\tlimit = { has_dlc = \"Together for Victory\" }\n\t\tset_autonomy = { target = TUR autonomy_state = autonomy_integrated_puppet }\n\t\telse = { set_autonomy = { target = TUR autonomy_state = autonomy_puppet } }\n\t}\n}\n" + fikir_sil("t45_truman_yardimi") + sov(-100) + bati(-60) + parti("communism", "tkp") + varsa("GRE", "USA = { give_guarantee = GRE }") + sonra(("t45.332", 90), ("t45.333", 200), ("t45.334", 320), ("t45.335", 450)), 10, "NOT = { has_civil_war = yes }"),
    ("Sayım bitmedi. Dağda hâlâ bir hükümet daha var.", sonra(("t45.331", 60)), 10, "has_civil_war = yes")], E_ + "election_vote", {
    "n": "Sonucu önceden belli seçimlerde rakam, oy vereni değil okuyanı hedef alır. Yüzde 98,7, “itiraz eden yüzde 1,3'ü tanıyoruz” demektir.",
    "s": "Yüzde elli bir olsaydı belki inanırdık."})
O("t45.332", "Harfler Yine Değişiyor", "1928'de Arap harflerinden Latin harflerine geçilmişti. Azerbaycan da Latin harflerini kullanıyordu, 1939-40'ta Kiril'e geçirildi. Şimdi Ankara'ya kutular geldi: Ж, Ы, Щ. Yaşlı bir öğretmen tahtaya bir harf yazdı, sildi, ceketindeki tebeşir tozunu silkti. Bu, üçüncü alfabesi olacak.", [
    ("Kiril'e geç, beş yılda.", ist(-0.06) + pp(40) + catlak(2), 7), ("İki alfabe birlikte okutulsun, rapora “geçiş sürüyor” yaz.", pp(-60) + ist(0.02) + catlak(3) + bayrak("t45_birlik_inat"), 6)], YAZ, {
    "n": "Alfabe değiştirmek geçmişle mesafeyi ayarlama işidir. 1928 eskiyle, Kiril komşuyla arayı açmak içindi: Türkiye'dekiler Bakü'yü, Bakü'dekiler Türkiye'yi okuyamasın.",
    "k": "Harf devrimi bir kapıydı. Bunu da kapıya benzetmişler, kilidi dışarıda."})
O("t45.333", "Öküzün Adı Sarı", "Kolektif çiftlik memuru Haymana'ya geldi, hayvanları yazdı. Köylü Satılmış öküzünün adını söyledi: Sarı. Formda ad sütunu yok. Gece köyde bıçak sesleri duyuldu; sabah memur saydı, hayvan sayısı yarıya inmişti. 1930'da Ukrayna ve Kazakistan'da da böyle olmuştu, arkasından açlık gelmişti.", [
    ("Plan plandır. Hepsini al.", fikir_ekle("t45_zorla_kolhoz") + gecim(12) + ist(-0.08) + "add_offsite_building = { type = industrial_complex level = 2 }\n" + catlak(3), 5),
    ("Gönüllü kooperatif yaz, altına “kolhoz” de.", gecim(4) + pp(-70) + bayrak("t45_birlik_inat") + ist(0.03), 7)], E_ + "gathering_protest", {
    "n": "Köylü hayvanını devletten kaçırmak için keser. Bu, verimsiz bir protesto değil, son mülkiyet hakkıdır.",
    "s": "Toprak işleyenin olacaktı. İşleyen hâlâ aynı, toprak da onun değil."})
O("t45.334", "Toros'ta On İki Işık", "İç savaşın bitmeyen subayları Toros'ta. Litvanya'nın ormanlarındaki gibi, bir gün Amerikalıların geleceğine inanıyorlar. Adana'daki komutan akşamları dağdaki ışıkları sayıyor. Dün on üçtü. Kardeşi dağda.", [
    ("Köyleri boşalt, dağı aç bırak.", fikir_ekle("t45_toros_direnisi") + ist(-0.08) + sd(-0.05) + catlak(4) + "add_manpower = -20000\n", 4),
    ("Af çıkar. Gelene iş, kimseye isim sorma.", ist(0.05) + pp(-60) + bayrak("t45_birlik_inat") + catlak(2), 7),
    ("Saymayı bırak. Raporda ışık yok.", fikir_ekle("t45_toros_direnisi") + catlak(5) + pp(-20), 5)], P + "turkish_soldiers", {
    "n": "Ormandakiler ve dağdakiler aynı radyoyu dinledi, aynı orduyu bekledi. O ordu gelmedi. Gelmeyeceğini Washington biliyordu, onlara söylemedi.",
    "t": "On iki ışık az mı? Bir ateş de bir kişiyle yanar."})
O("t45.335", "Listede Senin Adın", "Budapeşte'de Rajk, Sofya'da Kostov, Prag'da Slánský: birer birer kendi partilerinin mahkemesinde. Şimdi Moskova Ankara'dan bir dava istiyor. Zarfta yirmi boş satır var. İkinci sekreter kalemi uzattı ve ilk kez Türkçe konuştu: “Siz yazmazsanız biz yazarız. Bizimki yirmi bir satır.”", [
    ("Yirmi satırı doldur.", pp(100) + ist(-0.1) + pop("communism", -0.05) + rejim(-0.15) + "army_experience = -20\n", 5),
    ("Ölmüşlerin adlarını yaz.", pp(-100) + ist(0.02) + catlak(4) + bayrak("t45_birlik_inat"), 6),
    ("Kendi adını yaz, başa.", ist(0.06) + rejim(0.05) + catlak(6) + bayrak("t45_birlik_inat") + "SOV = { add_opinion_modifier = { target = TUR modifier = t45_dusmanlik } }\n", 2)], SOVY, {
    "n": "Kostov mahkemede itirafını geri aldı, duruşma onsuz sürdü. Bu davalarda sanık konuşmacı değil, dekordur.",
    "s": "Bizi yıllarca polis aradı. Bulan yoldaşlar oldu.", "k": "İstiklal Mahkemeleri'ni savunurken de bu kalemi gördük. O zaman da birileri uzatmıştı."})
O("t45.336", "Maddeyi Kim Okuyacak?", "Temmuz 1953. Stalin yok, Beria tutuklu. Merkezdekiler birbirine bakıyor. Ankara'da parti salonunda herkes aynı küçük kitaba elini koymuş, kimse açmıyor: Sovyet Anayasası, sayfa kenarı 17. maddede kıvrık. Bilecikli sandık görevlisi kapıda, cebinden yıllar önceki kâğıdı çıkarıyor. Üstünde bir sayı var: yüzde 31.", [
    ("Aç ve oku. Ayrılıyoruz.", sonra(("t45.337", 20)) + catlak(20) + sd(0.1), 6, "has_country_flag = t45_birlik_inat"),
    ("Aç ve oku. Ne olacaksa olsun.", sonra(("t45.337", 20)) + catlak(12) + ist(-0.1), 3, "NOT = { has_country_flag = t45_birlik_inat }"),
    ("Kitabı kapat. Kampların listesini iste, af çıkar.", sonra(("t45.339", 30)) + catlak(3) + ist(0.05), 7)], E_ + "generic_communist_congress", {
    "n": "Merkez zayıflayınca çevre iki şey ister: gitmek ya da rahat bırakılmak. Hangisini isteyeceğini son sekiz yılda neye boyun eğdiği belirler."})
AYR = "SOV = { end_puppet = TUR }\n" + "clr_country_flag = t45_birlikte\n" + fikir_sil("t45_birlik_cumhuriyeti") + fikir_sil("t45_zorla_kolhoz") + fikir_sil("t45_toros_direnisi")
O("t45.337", "Arpaçay'dan Cevap", "Ayrılma kararı Moskova'ya telgrafla bildirildi. İki gün ses yok. Üçüncü gün Boğaz'daki Birlik filosu kazanlarını yaktı. Gitmek için mi, ateş etmek için mi, dumandan anlaşılmıyor.", [
    ("Duman kuzeye gidiyor.", AYR + bati(50) + rejim(0.3) + "set_politics = { ruling_party = communism elections_allowed = yes }\n" + catlak(15) + sonra(("t45.338", 60)), 10, kosul("catlak", 60) + "has_country_flag = t45_birlik_inat"),
    ("Toplar bize dönük. Toros'takilere haber verin.", AYR + "SOV = { declare_war_on = { target = TUR type = puppet_wargoal_focus } }\n" + sd(0.4) + bati(40) + "add_manpower = 100000\n" + sonra(("t45.338", 240)), 9, "NOT = { AND = {\n" + kosul("catlak", 60) + "has_country_flag = t45_birlik_inat\n} }"),
    ("Telgrafı geri al.", ist(-0.15) + pp(-100) + "add_ideas = t45_toros_direnisi\n", 1)], SOVY)
O("t45.338", "Cebindeki Sayı", "Bilecikli sandık görevlisi emekli oldu. Torunu okulda yeni kitaptan okuyor: “Ülkemiz 17. maddeye dayanarak ayrıldı.” Dede ona bir kâğıt gösterdi: yüzde 31.\\n\\n“Bu ne?” “O gün evet diyenler.” “Kitapta 98,7 yazıyor.” “O, korkanlarla birlikte.”", [
    ("Kâğıdı müzeye ver.", fikir_ekle("t45_utopya_onyedi") + bayrak("t45_utopya") + ist(0.05) + pp(150), 10, "NOT = { has_war_with = SOV }"),
    ("Savaş bitsin, sonra veririz.", sonra(("t45.338", 180)), 10, "has_war_with = SOV")], P + "upheaval_celebration")
O("t45.339", "Çözülme", "Trenler bu kez batıya geliyor. Kamplardan dönenler Haydarpaşa'da iniyor, kimse karşılamaya cesaret edemedi, sonra herkes geldi. Haymanalı Satılmış bir öküz aldı, kolhoz defterine yazdırdı: ad sütunu açtırmış. Sarı.\\n\\nMoskova'dan gelen telgraf kutluyor. Telgrafın altında “şimdilik” kelimesi yok, tercüman ekledi, sonra sildi.", [
    ("Defteri imzala.", fikir_sil("t45_zorla_kolhoz") + fikir_sil("t45_toros_direnisi") + fikir_ekle("t45_utopya_cozulme") + bayrak("t45_utopya") + ist(0.1) + pp(100), 10)], E_ + "generic_train", {
    "n": "Bulgaristan'ın lideri Jivkov 1963'te birliğe katılmayı kendisi önerdi; Moskova hayır dedi. Uydu, cumhuriyetten ucuzdu. Bu senaryodaki Ankara'nın pazarlık gücü de oradan gelir."})
