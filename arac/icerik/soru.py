"""Seçimli olayların sonuna, oyuncunun önündeki kararı açıkça soran bir cümle ekler.

Cüneyt'in oyun notu (2027-01-02): "event metinlerinde soru yok". Metin sahneyi anlatıp seçeneklere geçiyordu; neye karar verildiği
anlaşılmıyordu. Burada her olaya kendi sorusu yazılır, kalıp soru yok. Soru gövdenin sonuna, "Tarihçinin notu"ndan ve
"(Sahne kurgudur.)" etiketinden önce girer. Olayın kimliği, seçenekleri ve etkisi değişmez. metin.py'nin sonunda çağrılır.
Tek seçenekli haberlere ve gidişatı seçtiren dünya olaylarına soru yazılmaz.
"""
import dsl

NOT = "\\n\\n§YTarihçinin notu:§! "
KUR = "\\n\\n§g(Sahne kurgudur.)§!"

S = {
 # defter
 361: "Kararnamede boşalan yerlerden yalnız birine kendi adamını yazdırabilirsin; ötekilere sıradaki ad gider. Hangisine ağırlık koyacaksın?",
 362: "Kasadaki imar parası bu yıl tek şehre yetiyor. Hangisine?",
 363: "Hariciye'nin bu yıl tek bir yere ayıracak adamı ve ödeneği var. Hangi mektup cevaplanacak?",
 364: "Moskova'ya kim gidecek?",
 365: "Üç vekilin üç işi var; bu ay yalnız birinin arkasında durabilirsin. Hangisi?",
 366: "İstifa kabul edilecek mi?",
 367: "Genç mebuslarla Peker arasında Çankaya kimi tutacak?",
 368: "Hücrenin dosyası önünde. Ne yapılacak?",
 369: "Dava için talimatın ne?",
 370: "Kütüphanenin üç isteğinden hangisini kanuna bağlayacaksın?",
 371: "Bakanlık listeyi bekliyor. Verilecek mi?",
 372: "Zarflar cevap bekliyor. Kim geri çağrılacak?",
 373: "Bu yılın kazı ödeneği tek bir yere yetiyor. Neresi kazılacak?",
 375: "Orkestranın kürsüsüne kim çıkacak?",
 376: "Sahneden gelen bu üç haberden hangisine devlet karşılık verecek?",
 377: "Olimpiyat kafilesi ne kadar geniş gidecek?",
 378: "Sürgün ve gözetim listesi önünde. Ne yapacaksın?",
 379: "Cezaevinden gelen postaya nasıl cevap verilecek?",
 382: "Gazete kâğıdı nasıl paylaştırılacak?",
 384: "Muhalefet ocak açarken senin karşılığın ne olacak?",
 385: "Dört dilekçeden hangisinin gereği yapılacak?",
 386: "Doğu'dan gelen kâğıtlar masada. Hangisini imzalayacaksın?",
 389: "Kurslar için emrin ne?",
 390: "Kültür ödeneğinden bu yıl kime pay çıkacak?",
 391: "Kantinde duyduklarına karşılık ne yapacaksın?",
 392: "Döviz tek bir işe yetiyor. Hangi dosya imzalanacak?",
 393: "Dernek senden bir tavır bekliyor. Hangisi?",
 395: "Üniversitenin kıt parası kime gidecek?",
 396: "Sağlıkta hangi plan yürüyecek?",
 397: "Tribünden gelen bu haberlerden hangisine el atacaksın?",
 398: "Hatay dosyası açıldı. Hangi yoldan gideceksin?",
 425: "Altın kasada. Ne yapılacak?",
 429: "Washington'a nasıl cevap verilecek?",
 426: "Atılan taşın hesabı nasıl görülecek?",
 428: "Koğuşta edilen yemin sayılacak mı?",
 # olaylar
 1: "Moskova'ya ne cevap verilecek?",
 2: "Dört imzaya iktidarın cevabı ne olacak?",
 3: "Kanun nasıl uygulanacak?",
 5: "Ankara üç devlete ne bildirecek?",
 10: "Dilekçeye ne cevap verilecek?",
 6: "İhraç kararı kesinleşsin mi?",
 7: "Aralanan kapı ne kadar açılacak?",
 8: "Notaya cevabın ne olacak?",
 11: "Ankara buna nasıl karşılık verecek?",
 12: "Dilekçe kabul edilecek mi?",
 13: "Gemi nasıl karşılanacak?",
 14: "Sol partilere ve sendikalara izin verilecek mi?",
 16: "Notaya cevap nasıl yazılacak?",
 17: "Kararlar böyle mi yürürlüğe girecek?",
 18: "Markopaşa'ya dokunulacak mı?",
 19: "Kapatma kararına ne diyeceksin?",
 20: "Yardım hangi şartla kabul edilecek?",
 21: "Kürsülerin ödeneği silinsin mi?",
 22: "Beyannamenin arkasında nasıl durulacak?",
 23: "Bu dosyayla ne yapılacak?",
 24: "Listeye ne yazdıracaksın?",
 25: "Yeni partiye nasıl bakılacak?",
 27: "Bundan sonra yol ne?",
 28: "Cenazede devlet ne yapacak?",
 30: "Arapça ezan yasağı kalkacak mı?",
 34: "Nâzım Hikmet için kararın ne?",
 37: "Kaç tertip terhis edilecek?",
 50: "Ankara Tebriz'e nasıl bakacak?",
 51: "Mahabad karşısında ne yapılacak?",
 52: "Ankara bundan hangi sonucu çıkaracak?",
 53: "İmza atılacak mı?",
 54: "Ankara bu savaşta nerede duracak?",
 55: "Şam'la ilişki neye bağlanacak?",
 56: "Sınır kapısında ne yapılacak?",
 57: "Ne isteyeceksin?",
 58: "Ankara'nın Kıbrıs'ta sözü ne olacak?",
 61: "İlk hamle ne olacak?",
 62: "Moskova'ya cevap ne?",
 70: "Pahalılığa karşı ne yapılacak?",
 130: "Öğretmen için ne yapılacak?",
 136: "Yücel kalacak mı?",
 131: "Arslanköy'ü nasıl ele alacaksın?",
 137: "Teşkilata ne cevap vereceksin?",
 132: "Dergi ne yapacak?",
 133: "Abone listesi için ne yapılacak?",
 139: "Gençlere hangi cevap verilecek?",
 134: "Örgüt bundan sonra nasıl davranacak?",
 140: "Moskova'nın teklifine cevabın ne?",
 135: "Geciken el için ne yapılacak?",
 141: "Hangi rapora inanacaksın?",
 203: "İsrail tanınacak mı?",
 204: "Ankara bundan nasıl yararlanacak?",
 100: "Enstitüye bir şey gönderilecek mi?",
 101: "Veysel'in sesi için ne yapılacak?",
 102: "Tercüme dizisi nereye yürüyecek?",
 106: "Berksoy sahneye çıkacak mı?",
 107: "Gencer için ne yapılacak?",
 116: "Buğday içeride mi kalacak, dışarıya mı satılacak?",
 117: "Kitabın çıkmasına izin verilecek mi?",
 118: "Boraltan araştırılacak mı?",
 119: "Dosya açılacak mı?",
 120: "Fabrika için kararın ne?",
 121: "Hac yolu ne kadar açık kalacak?",
 122: "Devlet bu kadınların yanında nasıl duracak?",
 # ek
 142: "Atölye nasıl ayakta kalacak?",
 143: "Programdaki işçi maddesi ne olacak?",
 39: "Dosya nasıl kapanacak?",
 48: "Bu ölümün ardından ne yapılacak?",
 45: "Kime güveneceksin?",
 46: "Bu kış nasıl geçirilecek?",
 40: "Paşa'ya bir görev verilecek mi?",
 41: "Cemiyete izin verilecek mi?",
 42: "Dönmesine izin var mı?",
 43: "Otuz beşlere nasıl karşılık verilecek?",
 38: "Gazeteler Kunuri'yi nasıl yazacak?",
 44: "Bu notayla ne yapılacak?",
 # ilkhafta
 2240: "Hangi sözü vereceksin?",
 2242: "Moskova'ya hangi taslak gidecek?",
 2243: "Hangi kutu açılacak?",
 2244: "Dağıtım nereden başlayacak?",
 2245: "Çizme işi nasıl çözülecek?",
 2246: "İnecek misin?",
 2247: "Gazetecilere ne cevap vereceksin?",
 2252: "Şart onaylanırken ne yapılacak?",
 2253: "Boş sıralar nasıl dolacak?",
 2249: "Bu vagondan hangi ders çıkarılacak?",
 2254: "Kışın bu haftası için ne yapılacak?",
 2255: "Dileklerle ne yapılacak?",
 # plan, sahneler
 228: "Sazak'ın teklifine ne diyeceksin?",
 229: "Kurultay toplanacak mı?",
 306: "Fındıkçıya ne diyeceksin?",
 304: "Tonguç'un sayısına bütçe verilecek mi?",
 300: "Tutanak kullanılacak mı?",
 303: "Ağır sanayi sayfası ne olacak?",
 301: "Planı kim, nasıl yapacak?",
 305: "Sürgünler köylerine dönecek mi?",
}


def uygula():
    L = dsl.LOC
    for no, soru in S.items():
        k = f"t45_e{no}_d"
        if k not in L: raise KeyError(f"soru.py: {k} yok; olay silinmiş ya da kimliği değişmiş")
        for a in [x for x in L if x == k or (x.startswith(k + "_") and len(x) <= len(k) + 2)]:
            v = L[a]
            i = v.find(NOT)
            govde, son = (v, "") if i < 0 else (v[:i], v[i:])
            if govde.endswith(KUR): govde, son = govde[:-len(KUR)], KUR + son
            L[a] = govde + "\\n\\n" + soru + son
    for ek in list(getattr(dsl, "DESC_BASKA", {})):
        pass  # koşula göre değişen gövdelere dokunulmaz
