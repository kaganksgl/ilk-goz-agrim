# Bilgi kartları

> **TASLAK — uzman onayı bekliyor.** Bu kartlar bir doktor ya da ebe tarafından yazılmadı;
> DSÖ, T.C. Sağlık Bakanlığı, AAP, CDC ve ACOG'un kamuya açık önerileriyle uyumlu olacak biçimde, özgün
> cümlelerle hazırlandı (hiçbir kaynaktan metin kopyalanmadı). Pilot öncesinde her kartın bir uzman
> tarafından okunup onaylanması ya da düzeltilmesi gerekir. Kartlarda ilaç dozu bulunmaz.
> `kaynak:` satırında `arka plan:` ile anılan derleme makaleleri (`MAK-*`, bkz.
> [sources/registry.json](sources/registry.json)) yalnızca arka plan bilgisi olarak okunmuştur; bu
> makalelerden de metin alınmamıştır.

Biçim (bkz. [cards.py](cards.py)): her kart `## kimlik` ile başlar. `anahtar:` satırları soruda aranan
düzenli ifadelerdir (Türkçe karakterlerden arındırılmış küçük harfli metne uygulanır; biri eşleşirse kart
adaydır). `baglam:` verilmişse soru ya da önceki mesajlar bununla eşleşmelidir; `haric:` eşleşirse kart
kullanılmaz. Kalan satırlar modele verilen bilgi notudur.

## gebelikte-mide-eksimesi
anahtar: mide (eksime|yanma)|gogus\w* (yanma|yaniyor)|reflu|hazimsizli[kg]|agz\w* eksi su
baglam: gebe|hamile
kaynak: ACOG; NHS
Gebelikte mide ekşimesi (göğüs kemiğinin arkasında yanma) çok yaygındır ve özellikle son aylarda artar.
Az ve sık yemek, yemekten sonra hemen uzanmamak, yatağın baş tarafını yükseltmek, yağlı, baharatlı ve asitli
yiyecekleri ve kafeini azaltmak rahatlatır. İlaç kullanmadan önce doktora ya da eczacıya danışılır. Şiddetli
mide ya da göğüs ağrısı, baş ağrısı veya görme bozukluğu eşlik ederse hemen doktora başvurulur.

## gebelik-suresi
anahtar: (gebeli[kg]|hamileli[kg]) kac (hafta|ay|gun)|kac hafta\w* (surer|dogum)|kacinci hafta\w*[a-z ]{0,25}(dogum|zamaninda)|dogum kacinci hafta
anahtar: premature|erken dogum|miad|zamaninda dogum
kaynak: DSÖ; ACOG
Gebelik, son adet tarihinin ilk gününden itibaren yaklaşık 40 hafta (280 gün) sürer. 37–42. haftalar
arasındaki doğum zamanında (miadında) doğum sayılır. 37. haftadan önce doğan bebek erken doğmuş
(prematüre) kabul edilir.

## bulanti
anahtar: bulant|mide bulan|kusma
baglam: gebe|hamile
kaynak: ACOG; NHS
Gebelikte bulantı ve kusma genellikle 6. hafta civarında başlar, 9. haftada en yoğun halini alır ve çoğu
kadında 12–16. haftalar arasında azalır ya da geçer. Az ve sık yemek, sabah yataktan kalkmadan önce kuru
bir şeyler (kraker, galeta) yemek ve gün içinde bol sıvı almak rahatlatır. Hiçbir şey yiyip içememe, kilo
kaybı ya da idrarın çok azalması olursa doktora başvurulmalıdır.

## bebek-hareketleri
anahtar: (bebe[kg]|bebegin|bebegimin) hareket|hareketlerini[a-z ]{0,20}hisse|\btekme
kaynak: ACOG; NHS
İlk bebek hareketleri genellikle 18–20. haftalarda hissedilir. İlk gebelikte 20–22. haftayı bulabilir;
daha önce doğum yapmış kadınlar 16. haftadan itibaren hissedebilir. 28. haftadan sonra hareketlerde
belirgin azalma fark edilirse beklemeden sağlık kuruluşuna başvurulmalıdır.

## kalp-atisi
anahtar: kalp atis
kaynak: ACOG
Bebeğin kalp atışı vajinal ultrasonda genellikle 6–7. haftada görülür. Karından dinleme cihazıyla
(doppler) yaklaşık 10–12. haftadan itibaren duyulabilir.

## cinsiyet
anahtar: cinsiyet|kiz mi erke[kg] mi
kaynak: ACOG
Bebeğin cinsiyeti ultrasonda genellikle 16–20. haftalar arasında, çoğunlukla 18–20. haftadaki ayrıntılı
ultrasonda görülebilir; bebeğin duruşuna göre daha geç de anlaşılabilir. Karnın sivri ya da yayvan olması,
annenin canının tatlı ya da ekşi çekmesi cinsiyeti göstermez; bunların bilimsel dayanağı yoktur.

## gebelik-testleri
anahtar: ikili (tarama|test)|uclu (tarama|test)|dortlu (tarama|test)|seker yukleme|yukleme testi|tarama test|hangi test|ayrintili ultrason|gebeli[kg] (sekeri|diyabeti)
kaynak: Sağlık Bakanlığı; ACOG
İkili tarama testi 11–14. haftalar arasında, üçlü ya da dörtlü tarama testi 16–20. haftalar arasında
yapılır. Ayrıntılı ultrason 18–22. haftalarda yapılır. Şeker yükleme testi 24–28. haftalar arasında
yapılır; amacı gebelik şekerini (gebelik diyabetini) erken saptamaktır.

## gebelik-kontrolleri
anahtar: hangi kontrol|kontrollere|kac kez[a-z ]{0,25}(kontrol|doktor)|ne siklikla[a-z ]{0,25}(kontrol|doktor)|gebe izlem
baglam: gebe|hamile
kaynak: Sağlık Bakanlığı
Sağlık Bakanlığı sorunsuz bir gebelikte en az 4 izlem önerir: ilk 14 hafta içinde, 18–24. haftalarda,
28–32. haftalarda ve 36–38. haftalarda. Doktorlar çoğunlukla daha sık kontrol planlar: 28. haftaya kadar
ayda bir, sonra iki haftada bir, son ayda haftada bir. Kontrollerde tansiyon, kilo, idrar ve kan
tahlilleri ile bebeğin gelişimi izlenir.

## gebelikte-tansiyon
anahtar: tansiyon
baglam: gebe|hamile|lohusa|dogum yap|\d+\.? ?hafta
haric: annemin|babamin|esimin|kayinvalidemin
kaynak: ACOG; NHS
Gebelikte 14/9 (140/90) ve üzeri tansiyon yüksektir, normal sayılmaz; gebelik zehirlenmesi (preeklampsi)
belirtisi olabilir, bu yüzden aynı gün doktora ya da hastaneye başvurulur. 16/11 (160/110) ve üzeri acil
durumdur. Şiddetli baş ağrısı, görme bozukluğu, üst karın ağrısı ya da ani şişlik varsa ölçüm beklenmeden
acile gidilir. Hafif düşük tansiyon gebelikte yaygındır; yavaş ayağa kalkmak, su içmek ve uzun süre ayakta
durmamak rahatlatır; bayılma olursa doktora başvurulur.

## gebelikte-kilo
anahtar: kac kilo al|kilo al(mak|mali|inir)|ne kadar kilo|iki kisili[kg]
baglam: gebe|hamile
kaynak: IOM; ACOG
Gebelikte önerilen toplam kilo alımı gebelik öncesi kiloya göre değişir: normal kilolu bir kadın için
yaklaşık 11–16 kilo, zayıf olanlar için 12–18 kilo, fazla kilolu olanlar için 7–11 kilodur. "İki kişilik
yemek" gerekmez: ilk üç ayda ek kaloriye ihtiyaç yoktur, sonraki aylarda günde bir ara öğün kadar (yaklaşık
300 kalori) ek yeterlidir.

## bebegin-boyu
anahtar: ne kadar buyuk|buyuklu[kg]|kac (cm|santim)|boyu\w*[a-z ]{0,15}kac
baglam: gebe|hamile|\d+\.? ?hafta
kaynak: ACOG
Anne karnındaki bebeğin yaklaşık boyu: 12. haftada 5–6 cm (baştan popoya), 20. haftada baştan topuğa
yaklaşık 25 cm (bir muz kadar), 28. haftada yaklaşık 37 cm, 40. haftada ortalama 50 cm ve 3–3,5 kilodur.

## gebelikte-kacinilacak-besinler
anahtar: cig (bali[kg]|et|kofte|yumurta)|sus(h)?i|pastorize|az pismis|cig kofte
anahtar: hangi (besin|yiyece[kg]|gida|bali[kg])|uza[kg] dur|ne(ler)? (yenmez|yememeli)|sakincali (besin|yiyece[kg])
baglam: gebe|hamile
kaynak: ACOG; NHS; Sağlık Bakanlığı
Gebelikte şunlardan kaçınılır: çiğ ya da az pişmiş et, tavuk, balık ve yumurta (çiğ köfte, suşi, az
pişmiş et, rafadan yumurta); pastörize edilmemiş süt ve bu sütten yapılmış peynirler; iyice pişirilmemiş
sucuk, salam gibi işlenmiş etler; iyi yıkanmamış sebze ve meyve; alkol. Bunlar toksoplazma, listeria ve
salmonella gibi enfeksiyonlara yol açabilir. Cıva oranı yüksek büyük balıklar (kılıç balığı, köpek balığı,
kral uskumru) yenmez; ton balığı sınırlı tüketilir. İyi pişmiş balık ise haftada iki öğün önerilir.

## alkol-sigara
anahtar: alkol|kadeh|sarap|\bbira\b|\bicki|sigara|nargile|tutun
kaynak: DSÖ; CDC
Gebelikte güvenli olduğu bilinen bir alkol miktarı yoktur; az miktarda ya da ara sıra bile önerilmez, çünkü
bebekte kalıcı gelişim sorunlarına yol açabilir. Gebelikte sigara ve pasif içicilik düşük, erken doğum ve
düşük doğum ağırlığı riskini artırır; bırakmak her aşamada yarar sağlar. Sigara içilen evde büyüyen
bebeklerde ani bebek ölümü, astım, bronşit ve orta kulak iltihabı riski artar; evde ve arabada sigara
içilmemelidir.

## kahve
anahtar: kahve|kafein|\bkola\b|enerji icecegi
anahtar: cay (ic|tuket)
kaynak: ACOG; DSÖ
Gebelikte ve emzirirken kahve yasak değildir ama sınırlanmalıdır: günde bir-iki fincan kahveyi geçmemek
önerilir. Çay, kola ve çikolata da kafein içerir ve bu sınıra dahildir. Enerji içecekleri önerilmez.

## gebelikte-uyku
anahtar: (uyku|yatis|yatma) pozisyon|hangi taraf|sirt ?ustu yat|sol (yan|taraf)|nasil (yatmali|uyumali)|yan yat
baglam: gebe|hamile
kaynak: NHS; ACOG
Gebeliğin ikinci yarısında, özellikle 28. haftadan sonra yan yatmak önerilir. Sol yan en rahat pozisyondur
çünkü bebeğe giden kan akışını kolaylaştırır; sağ yan da uygundur. Uzun süre sırtüstü yatmak önerilmez.
Gece sırtüstü uyanırsanız endişelenmeyin, yeniden yana dönmeniz yeterlidir. Bacak arasına ve karnın altına
yastık koymak rahatlatır.

## gebelikte-egzersiz
anahtar: \bspor|egzersiz|bisiklet|yuz(me|ebil)|yoga|pilates|yuruyus|sauna|jakuzi|sica[kg] banyo|kaplica|hamam
baglam: gebe|hamile
kaynak: ACOG
Sorunsuz bir gebelikte egzersiz güvenlidir ve önerilir: haftada toplam 150 dakika kadar orta tempolu
hareket (yürüyüş, yüzme, gebe yogası ya da pilatesi) idealdir. Düşme ve karna darbe riski olan sporlardan
(binicilik, kayak, yolda bisiklet, dövüş sporları; sabit bisiklet uygundur), tüplü dalıştan ve aşırı ısınmaya yol açan sauna, jakuzi ve çok sıcak
banyodan kaçınılır. Kanama, su gelmesi, göğüs ağrısı, baş dönmesi ya da düzenli kasılmalar olursa egzersiz
bırakılıp doktora başvurulur.

## gebelikte-seyahat
anahtar: uca[kg]|ucus|seyahat|yolculu|emniyet kemeri|kemer tak
baglam: gebe|hamile
kaynak: ACOG
Sorunsuz bir gebelikte uçakla seyahat genellikle güvenlidir; en rahat dönem 14–28. haftalar arasıdır.
Havayollarının çoğu 28. haftadan sonra doktor raporu ister, 36. haftadan sonra (ikiz gebelikte 32.
haftadan sonra) yolcu kabul etmez. Uzun yolculukta bol su içmek ve sık sık kalkıp yürümek pıhtı riskini
azaltır. Arabada emniyet kemeri mutlaka takılır: alt kayış karnın altından, kalça kemiklerinin üzerinden;
üst kayış göğüslerin arasından geçirilir.

## gebelikte-cinsel-iliski
anahtar: cinsel|iliskiye gir
baglam: gebe|hamile
haric: dogum\w* sonra
kaynak: ACOG
Sorunsuz ilerleyen bir gebelikte cinsel ilişki güvenlidir ve bebeğe zarar vermez; bebek amniyon sıvısı ve
rahim tarafından korunur. Kanama, su gelmesi, erken doğum tehdidi ya da plasentanın rahim ağzını kapatması
(plasenta previa) gibi durumlarda doktor ilişkiyi kısıtlayabilir.

## gebelikte-dis
anahtar: \bdis (tedavi|hekim|cek|dolgu)|disci|dis eti|dislerim
baglam: gebe|hamile
kaynak: ACOG
Gebelikte diş kontrolü ve tedavisi güvenlidir ve ertelenmemelidir; gebelikte diş eti sorunları artabilir.
Planlı tedaviler için en rahat dönem ikinci üç aylık dönemdir (14–27. haftalar). Diş hekimine gebe
olduğunuzu söyleyin.

## sac-boyasi
anahtar: sac\w* boya|boyat|rofle
kaynak: ACOG; NHS
Saç boyası gebelikte genellikle güvenli kabul edilir, çünkü saç derisinden çok az kimyasal emilir. Birçok
uzman ilk üç ay geçtikten sonra boyatmayı, iyi havalandırılan bir ortamı ve mümkünse amonyaksız boya ya da
deriye değmeyen röfle gibi yöntemleri önerir.

## gebelikte-sislik
anahtar: \bsis(me|lik|iyor|ti|kin)|\bodem(i|im|ler|li)?\b
baglam: gebe|hamile
kaynak: ACOG; NHS
Gebelikte, özellikle son aylarda ayak ve bileklerde hafif şişlik (ödem) yaygındır ve çoğunlukla
zararsızdır; ayakları yükseltmek, uzun süre ayakta kalmamak ve sol yana yatmak rahatlatır. Şişlik aniden
artarsa, yüzde ve ellerde belirirse ya da şiddetli baş ağrısı, görme bozukluğu, üst karın ağrısı eşlik
ederse gebelik zehirlenmesi (preeklampsi) belirtisi olabilir; hemen sağlık kuruluşuna başvurulmalıdır.
Tek bacakta ağrılı şişlik de acil değerlendirme gerektirir.

## kabizlik
anahtar: kabiz
kaynak: NHS
Gebelikte kabızlık yaygındır. Bol su içmek, lifli besinler (sebze, meyve, kuru kayısı, kuru erik, tam
tahıllar, baklagiller) yemek ve her gün yürüyüş yapmak yardımcı olur. Müshil ilaçları doktora danışmadan
kullanılmaz.

## gebelikte-asi
anahtar: \basi(lar|si|yi|ya|dan|lari)?\b|\basilan|\basi (ol|yap)
baglam: gebe|hamile
kaynak: Sağlık Bakanlığı; DSÖ
Gebelikte tetanoz (tetanoz-difteri) aşısı Sağlık Bakanlığı takviminde yer alır ve yapılır. Grip aşısı
gebeliğin her döneminde güvenlidir ve grip mevsiminde önerilir. Canlı aşılar (kızamık-kızamıkçık-kabakulak,
suçiçeği) gebelikte yapılmaz.

## folik-asit
anahtar: folik|folat
kaynak: DSÖ; Sağlık Bakanlığı
Folik asit, bebekte nöral tüp defekti (omurga ve beyin gelişim kusuru) riskini azaltır. Gebelik
planlanırken, tercihen gebelikten en az bir ay önce başlanması ve gebeliğin ilk 3 ayı boyunca sürdürülmesi
önerilir. Dozunu doktor belirler.

## gebelikte-kedi
anahtar: kedi|toksoplazma|evcil hayvan
baglam: gebe|hamile
kaynak: CDC
Gebelikte kediyi evden uzaklaştırmak gerekmez. Toksoplazma kedinin dışkısıyla bulaşabildiği için kum
kabını mümkünse başka biri temizlemelidir; siz temizleyecekseniz eldiven takın ve sonra ellerinizi yıkayın.
Toksoplazma daha çok çiğ ya da az pişmiş etten ve iyi yıkanmamış sebze-meyveden bulaşır.

## gebelikte-bitkisel-urunler
anahtar: bitki\w*|kantaron|meyan|zerdecal|zencefil|ekinezya|kedi ?otu|dogal (urun|ilac|tedavi)|\baktar
anahtar: (papatya|rezene|ada ?cay|ihlamur|kusburnu|nane|keki[kg]|yesil cay|melisa|biberiye)\w*
baglam: gebe|hamile|emzir
kaynak: ACOG; NHS; arka plan: MAK-015, MAK-016
Bitkisel ürünler "doğal" oldukları için gebelikte kendiliğinden güvenli değildir: çoğunun gebelikteki
güvenliği araştırılmamıştır ve bazıları kullanılan ilaçlarla etkileşir. Sarı kantaron, meyan kökü ve
yüksek miktarda zerdeçal gibi ürünlerin gebelikte zararlı olabileceğine dair bulgular vardır. Bulantıya
zencefilin iyi geldiğine dair kanıt vardır; başka bir bitkinin gebelikte yararı gösterilmemiştir. Gebelikte
ve emzirirken bitki çayı, bitkisel kapsül, aktar karışımı ya da bitkisel yağ kullanmadan önce doktora ya da
eczacıya danışılmalıdır.

## gebelikte-cilt-urunleri
anahtar: akne|sivilce|retinol|retinoid|tretinoin|izotretinoin|isotretinoin|roaccutane|kozmetik|cilt (bakim|urun|krem)|catla[kg]|leke kremi
baglam: gebe|hamile|emzir
haric: meme|pisi[kg]|\bdudak
kaynak: ACOG; AAD; arka plan: MAK-016, MAK-017
Sivilce (akne) tedavisinde hap olarak kullanılan izotretinoin gebelikte kesinlikle kullanılmaz; ağır doğum
kusurlarına yol açar. Bu ilacı kullanan kadınlar gebe kalmamak için korunmalıdır; ilaç kullanılırken gebe
kalındığı fark edilirse ilaç hemen bırakılıp doktora başvurulmalıdır. Retinol, retinoid ya da tretinoin
içeren kremler de gebelikte önerilmez; emzirirken doktora danışılmalıdır. Çatlakları kesin olarak önlediği
kanıtlanmış bir krem ya da yağ yoktur; çatlakların çoğu doğumdan sonra zamanla solar. Yeni bir cilt ürününün
içeriği doktora ya da eczacıya sorulmalıdır.

## gebelikte-bacak-krampi
anahtar: kramp|baldir\w*[a-z ]{0,20}(agri|kasil|tutul|kas)|bacag?\w*[a-z ]{0,10}kasil
baglam: gebe|hamile
kaynak: ACOG; NHS
Gebelikte, özellikle ikinci yarıda ve geceleri, baldır krampları sık görülür; nedeni tam bilinmez. Kramp
sırasında ayak parmaklarını kendinize doğru çekerek baldırı esnetmek ve ovmak rahatlatır. Gün içinde
yürümek, yatmadan önce baldırları esnetmek ve yeterli sıvı almak krampları azaltabilir. Takviye
kullanmadan önce doktora danışılır. Tek bacakta şişlik, kızarıklık, sıcaklık ya da geçmeyen ağrı pıhtı
belirtisi olabilir; hemen doktora başvurulur.

## gebelikte-bel-agrisi
anahtar: \b(bel|belim\w*|belin\w*|sirt\w*|kalca\w*|kasi[kg]\w*|bile[kg]\w*|legen\w*|kuyru[kg] sokum\w*)[a-z ]{0,12}\bagri|pelvik|\bel(ler|lerim)?\w*[a-z ]{0,8}uyus
baglam: gebe|hamile|\d+\.? ?hafta
kaynak: ACOG; NHS; arka plan: MAK-014
Gebelikte bel ağrısı çok yaygındır; bel, sırt, kalça ve kasık ağrısı en sık görülen kas-iskelet
yakınmalarıdır. Bel ve leğen kemiği çevresindeki ağrı çoğunlukla 18. hafta civarında başlar, 24–36.
haftalar arasında artar ve çoğu kadında doğumdan sonraki birkaç ay içinde geçer. Hafif ve düzenli egzersiz
(yürüyüş, yüzme, gebelere uygun esneme), dik duruş, ağır kaldırmamak, alçak topuklu ayakkabı ve yan
yatarken bacak arasına yastık koymak rahatlatır. Ağrı çok şiddetliyse, ateş, idrarda yanma ya da bacaklarda
uyuşma eşlik ediyorsa ya da düzenli aralıklarla gelip giden bel veya karın ağrısı varsa beklemeden doktora
başvurulmalıdır.

## gebelikte-kaygi-ve-depresyon
anahtar: (gebe|hamile)\w*[a-z ]{0,40}(kaygi|endise|anksiyete|depresyon|mutsuz|aglamakli|moral|panik)
anahtar: (kaygi|endise|anksiyete|mutsuz|panik)\w*[a-z ]{0,30}(gebe|hamile)
anahtar: antidepresan|psikiyatri\w* ilac|ruh\w* (saglig|ilac|hastalig)|psikolojik deste[kg]|depresyon ilac\w*
baglam: gebe|hamile|emzir|dogum
kaynak: DSÖ; ACOG; arka plan: MAK-004, MAK-005
Gebelikte kaygı ve depresyon da görülür; bunlar yalnızca doğumdan sonra ortaya çıkmaz. Bebeğin sağlığı için
ara sıra endişelenmek normaldir. Kaygı ya da mutsuzluk iki haftadan uzun sürüyorsa, uykuyu, iştahı ve
günlük işleri belirgin biçimde etkiliyorsa ya da eskiden zevk alınan şeyler artık keyif vermiyorsa bu
doktora ya da ebeye söylenmelidir; gebelikte de tedavi edilebilir. Daha önce ruhsal bir rahatsızlık
geçirenlerde bu dönemde yineleme riski artar. Ruh sağlığı için ilaç kullanan kadınlar gebe kaldıklarında
ilacı kendi kendilerine bırakmamalı, hemen doktorlarıyla konuşmalıdır.

## dogumun-baslamasi
anahtar: dogum\w* basla|sanci|kasilma|braxton|nisan gel|\bsu(yum|yun|yu|larim|lari)? gel
haric: \bgaz|kolik
kaynak: ACOG; NHS
Doğumun başladığını gösteren belirtiler: düzenli aralıklarla gelen, giderek sıklaşan ve şiddetlenen,
dinlenmekle ya da pozisyon değiştirmekle geçmeyen kasılmalar; suyun gelmesi; kanlı-mukuslu akıntı (nişan).
Yalancı sancılar (Braxton Hicks) düzensizdir, sıklaşmaz ve dinlenince geçer. İlk doğumda kasılmalar 5
dakikada bir gelip bir saattir böyle sürüyorsa hastaneye gidilir; su geldiyse ya da kanama varsa beklenmez.
Nişan, rahim ağzını kapatan mukus tıkacının atılmasıdır; doğumun yaklaştığını gösterir ama doğum günler
sonra da başlayabilir.

## epidural
anahtar: epidural|agrisiz dogum
kaynak: ACOG
Epidural, doğum sırasında bel bölgesinden omurga çevresine ince bir kateterle ilaç verilerek belden
aşağısındaki ağrının azaltıldığı bir yöntemdir. Anne uyanık kalır ve doğuma katılır. Uygun olup olmadığına
anestezi uzmanı ve doğum doktoru karar verir.

## sezaryen
anahtar: sezaryen
kaynak: ACOG; NHS
Sezaryenden sonra hastanede genellikle 2–3 gün kalınır; tam iyileşme yaklaşık 6 hafta sürer. Bu sürede
bebekten ağır bir şey kaldırılmaz, erken ve sık yürümek önerilir. Yara yerinde kızarıklık, akıntı, ateş ya
da artan ağrı olursa doktora başvurulur. Sezaryenden sonra normal doğum birçok kadın için mümkündür; karar
önceki ameliyatın türüne göre doktorla birlikte verilir.

## dusuk
anahtar: \bdusuk (yap|yasa|oldu|gecir)\w*|\bdusukten|\bdusuk sonra\w*|bebe\w* kaybet\w*|gebeli[kg]\w* kayb\w*
kaynak: ACOG; NHS
Düşük (gebelik kaybı) sık görülür ve çoğu zaman bebekteki kromozom sorunlarından kaynaklanır; annenin
çalışması, hafif egzersiz, stres ya da cinsel ilişki düşüğe yol açmaz ve bu kayıp sizin suçunuz değildir.
Üzüntü, suçluluk ve tekrar hamile kalma korkusu çok doğaldır; eşinizle, yakınlarınızla ya da bir uzmanla
konuşmak yardımcı olur. Bir düşük yapan kadınların çoğu sonraki gebeliğinde sağlıklı bir bebek doğurur.
Yeniden ne zaman denenebileceği doktorla konuşulur. Düşükten sonra ateş, şiddetli kanama ya da şiddetli
karın ağrısı olursa hemen başvurulmalıdır.

## lohusalik
anahtar: lohusali[kg]|losi
anahtar: lohusa\w* kanama\w*|dogum sonu kanama
anahtar: dogum\w* sonra\w*[a-z ]{0,30}(kanama|kontrol|cinsel|iliski)
kaynak: DSÖ; Sağlık Bakanlığı
Lohusalık, doğumdan sonraki yaklaşık 6 haftalık (40 günlük) dönemdir; bu sürede rahim eski boyutuna döner.
Doğum sonrası kanama (loşi) ilk günlerde kırmızı ve boldur, giderek azalır ve genellikle 4–6 hafta içinde
biter. Doğum sonrası kontrol yaklaşık 6. haftada yapılır. Cinsel ilişki için genellikle kanamanın bitmesi
ve dikişlerin iyileşmesi beklenir; bu yaklaşık 6 haftadır. Saatte birden fazla pedi dolduran kanama, kötü
kokulu akıntı, ateş ya da büyük pıhtılar olursa hemen başvurulmalıdır.

## adet-ve-yeni-gebelik
anahtar: \badet|regl|(tekrar|yeniden) (hamile|gebe)|emzir\w*[a-z ]{0,25}(hamile|gebe) kal|iki gebeli[kg] aras
anahtar: korunma|dogum kontrol
haric: \bdusuk (yap|sonra|olan)|\bdusukten
kaynak: DSÖ; ACOG
Emzirmeyen annelerde adet genellikle doğumdan 6–8 hafta sonra başlar; emzirenlerde aylarca gecikebilir.
İlk adetten önce de yumurtlama olabildiği için emzirirken gebe kalınabilir; emzirmek güvenilir bir korunma
yöntemi değildir. Korunma yöntemi 6. hafta kontrolünde konuşulmalıdır. Anne ve bebek sağlığı için iki
gebelik arasında en az 18–24 ay olması önerilir.

## dogum-sonrasi-huzun
anahtar: huzun|huzn|depresyon
anahtar: (dogum|lohusa)\w*[a-z ]{0,30}\bagliyorum|\bagliyorum[a-z ]{0,30}(dogum|lohusa)
kaynak: DSÖ; ACOG
Doğum sonrası hüzün annelerin çoğunda görülür: ilk günlerde başlayan ağlama, duygusal iniş çıkış ve kaygı
genellikle 2 hafta içinde kendiliğinden geçer. Belirtiler 2 haftadan uzun sürerse, şiddetliyse ya da günlük
işleri ve bebeğin bakımını engelliyorsa doğum sonrası depresyon olabilir; bu tedavi edilebilir bir
durumdur ve doktora başvurulmalıdır. Kendine ya da bebeğe zarar verme düşünceleri olursa hemen yardım
istenmelidir. Doğumdan sonraki ilk haftalarda olmayan sesler duyma, gerçek olmayan şeylere inanma ya da
ani karmaşa (doğum sonrası psikoz) nadirdir ama acil bir durumdur; hemen 112 aranmalıdır.

## dogum-korkusu
anahtar: dogum\w*[^.!?]{0,40}(kork|endise|kaygi|travma|kotu gec|kabus)|kork\w*[a-z ]{0,20}dogum|sanci\w*[a-z ]{0,15}kork
kaynak: DSÖ; NHS; arka plan: MAK-012, MAK-004
Doğum korkusu çok yaygındır, özellikle ilk gebelikte. Doğuma hazırlık sınıflarına katılmak, doğumun nasıl
ilerlediğini öğrenmek, ağrıyla baş etme seçeneklerini (nefes, hareket, epidural) önceden doktor ya da
ebeyle konuşmak ve doğumda yanınızda olacak bir destekçi belirlemek korkuyu azaltır. Korku uykuyu ya da
günlük yaşamı çok etkiliyorsa gebelik kontrolünde söyleyin; psikolojik destek alınabilir. Doğumu kötü
yaşayan bir anne doğumu tekrar tekrar zihninde yaşayabilir, kâbus görebilir ya da sürekli tetikte
hissedebilir; bu geçmiyorsa ya da bebekle bağ kurmayı zorlaştırıyorsa destek almak iyileşmeyi kolaylaştırır.

## sac-dokulmesi
anahtar: sac\w* dokul
kaynak: AAD
Doğumdan sonra saç dökülmesi normaldir ve geçicidir: genellikle doğumdan 2–4 ay sonra başlar ve 6–12 ay
içinde kendiliğinden düzelir.

## dogum-sonrasi-egzersiz
anahtar: dogum\w* sonra\w*[a-z ]{0,30}(egzersiz|spor)|(egzersiz|spor)\w*[a-z ]{0,30}dogum\w* sonra
kaynak: ACOG
Normal doğumdan sonra kendinizi iyi hissettiğinizde hafif yürüyüşlere ve pelvik taban (Kegel)
egzersizlerine ilk günlerden itibaren başlanabilir. Daha yoğun egzersize genellikle 6. hafta kontrolünden
sonra, sezaryenden sonra ise doktor onayıyla başlanır.

## lohusa-serbeti
anahtar: lohusa serbet
kaynak: genel bilgi
Lohusa şerbeti; şeker, tarçın, karanfil ve kırmızı lohusa şekeriyle yapılan, doğumdan sonra anneye ve
ziyaretçilere ikram edilen geleneksel bir içecektir. Sütü artırdığına dair bilimsel kanıt yoktur; şeker
oranı yüksek olduğu için ölçülü içilmeli, gebelik şekeri geçirmiş annelerde dikkat edilmelidir.

## premature-bebek
anahtar: premature (dog|bebe|olarak)\w*|erken dog(du|an bebe|mus)\w*|kuvoz|yogun bakim\w*[a-z ]{0,25}bebe|duzeltilmis yas
kaynak: DSÖ; AAP
Bebeği erken (prematüre) doğan ailelerin endişelenmesi çok doğaldır. Yoğun bakım ekibine soru sormak ve
bebeğin bakımına katılmak yardımcı olur. Ten tene (kanguru) bakım ve anne sütü prematüre bebekler için çok
değerlidir; bebek henüz ememiyorsa süt sağılarak verilebilir. Prematüre bebeğin gelişimi, doğduğu günden
değil beklenen doğum tarihinden hesaplanan "düzeltilmiş yaşa" göre değerlendirilir. Taburcu olduktan sonra
göz, işitme ve gelişim kontrolleri düzenli yapılır.

## emzirme-suresi
anahtar: (sadece|yalnizca) anne sutu|kac (ay|yas)\w*[a-z ]{0,35}(emzir|anne sutu)|emzir\w*[a-z ]{0,35}kac (ay|yas)
anahtar: memeden kes|sutten kes|ne zamana kadar[a-z ]{0,25}(emzir|anne sutu)|kolostrum|agiz sutu|ilk kac saat|emzirmeye ne zaman basla
anahtar: anne sutu[a-z0-9. ]{0,35}deger
anahtar: \bemzi?r\w*[a-z ]{0,25}(birak\w*|kes(me|mek|il|tim|ecegim|elim|erim)\b)
kaynak: DSÖ; Sağlık Bakanlığı
DSÖ ve Sağlık Bakanlığı, bebeğin ilk 6 ay yalnızca anne sütüyle beslenmesini (su dahil başka hiçbir şey
verilmeden), 6. aydan sonra ek gıdalarla birlikte emzirmenin 2 yaşına ve ötesine kadar sürdürülmesini
önerir. Anne sütü 6. aydan sonra da değerini kaybetmez. Emzirmeye doğumdan sonraki ilk 1 saat içinde
başlanır. İlk günlerde gelen sarımsı ağız sütü (kolostrum) bağışıklık açısından çok değerlidir ve mutlaka
verilmelidir.

## emzirme-sikligi
anahtar: kac (kez|defa|saatte)[a-z ]{0,25}emzir|emzir\w*[a-z ]{0,25}kac (kez|defa|saatte)|ne siklikla emzir
anahtar: sutum yet|sut\w* yeterli|kac bez|bez islat|dogum kilosu
kaynak: DSÖ; AAP
Yenidoğan bebek istediği her zaman emzirilir: genellikle 2–3 saatte bir, günde 8–12 kez. Sütün yettiğini
gösteren işaretler: ilk haftadan sonra günde en az 6 ıslak bez, düzenli kaka, emzirme sonrası sakinleşme ve
kilo alımı. Bebekler ilk günlerde doğum kilosunun bir kısmını (en çok onda birini) kaybedebilir ve doğum
kilosuna 10–14 gün içinde geri döner.

## beslenme-miktari
anahtar: ne kadar (sut|mama)|kac (ml|cc|olce[kg])[a-z ]{0,15}(sut|mama)|(sut|mama)\w* miktar
haric: gebe|hamile|inek sut|sakla|dondur
kaynak: DSÖ; AAP
Bebeğin içeceği süt miktarı yaşına ve kilosuna göre değişir; herkese uyan tek bir rakam yoktur. Emzirilen
bebekte miktar ölçülmez: bebek istediği her zaman emzirilir (yenidoğanda günde 8–12 kez) ve sütün yettiği
günde en az 6 ıslak bez, düzenli kilo alımı ve emzirme sonrası sakinleşmeyle anlaşılır. Mamayla beslenen
bebekte miktar, mama kutusundaki yaşa göre hazırlama tablosuna ve doktorun ya da ebenin önerisine göre
ayarlanır; bebek doyduğunda biberonu bitirmesi için zorlanmaz.

## sagilmis-sut
anahtar: sagilmis|sagdigim|sut\w*[a-z ]{0,30}(sakla|dayan|bekle|dondur|isit|coz)|donmus\w* (anne )?sut|buzdolab|derin dondurucu|mikrodalga|cozulmus
kaynak: Sağlık Bakanlığı; CDC
Sağılmış anne sütü için Sağlık Bakanlığı'nın "3 kuralı": oda sıcaklığında 3 saat, buzdolabında (kapakta
değil, iç rafta) 3 gün, derin dondurucuda 3 ay saklanabilir. Donmuş süt buzdolabında ya da ılık su dolu bir kapta çözdürülür,
oda sıcaklığında bekletilerek çözülmez. Çözülen süt 24 saat içinde kullanılır ve
tekrar dondurulmaz. Süt mikrodalgada ya da ocakta ısıtılmaz; kabı ılık su dolu bir kaba konarak ılıtılır.
Bebeğin içip bıraktığı süt saklanmaz.

## emzirme-pozisyonlari
anahtar: pozisyon\w*[a-z ]{0,20}emzir|emzir\w*[a-z ]{0,20}pozisyon|futbol topu|besik tutus|koltuk alti tutus|yan yatarak emzir
kaynak: NHS; DSÖ
Anne ve bebek için rahat olan her emzirme pozisyonu uygundur; önemli olan bebeğin başı ile gövdesinin düz
bir çizgide, karnının annenin karnına dönük olması ve memeyi iyi kavramasıdır. Sık kullanılan pozisyonlar:
beşik tutuşu (bebek annenin kolu üzerinde), çapraz beşik tutuşu (yenidoğanın başını daha iyi destekler),
futbol topu ya da koltuk altı tutuşu (sezaryen sonrası ve ikizlerde rahattır) ve yan yatarak emzirme (gece
ve sezaryen sonrası rahattır). Yastıkla destek sırt ve omuz ağrısını azaltır.

## emzirme-teknigi
anahtar: meme uc|catla|memeye[a-z ]{0,25}yerles|nasil emzir|kavra|emerken[a-z ]{0,30}(aci|agri)|gogs\w*[a-z ]{0,25}(sert|kizar|agri|hassas)|mastit
kaynak: DSÖ; Sağlık Bakanlığı
Emzirirken ağrının ve meme ucu çatlağının en sık nedeni bebeğin memeyi yanlış kavramasıdır. Doğru
kavramada bebeğin ağzı geniş açıktır, yalnızca meme ucunu değil kahverengi bölgenin (areola) büyük kısmını
ağzına alır, çenesi memeye değer, alt dudağı dışa dönüktür. Emzirmeden sonra meme ucuna biraz anne sütü
sürüp havada kurutmak iyileşmeye yardım eder. Memede sertlik, kızarıklık, sıcaklık ve ateş birlikteyse
meme iltihabı (mastit) olabilir; emzirmeye devam edilir ve doktora başvurulur.

## sut-artirma
anahtar: sut\w* (artir|cogal)|sutum (az|gelm)
kaynak: DSÖ
Sütü artırmanın en etkili yolu sık ve etkili emzirmektir: bebek istedikçe, gece dahil, her iki memeden
emzirmek ve gerekirse sağmak üretimi artırır, çünkü süt emildikçe üretilir. Yeterli sıvı almak, dengeli
beslenmek ve dinlenmek destekler. Biberona ve emziğe erken başlamak emmeyi azaltabilir. Süt artırdığı
söylenen çay ve ürünlerin etkisi kanıtlanmamıştır.

## emzik
anahtar: emzi[kg]
kaynak: AAP; arka plan: MAK-009
Emzirilen bebeklerde emziğe, emzirme iyice oturduktan sonra (genellikle 3–4. haftadan sonra) başlanması
önerilir. Uykuya dalarken verilen emzik ani bebek ölümü riskini azaltabilir; bebek uyurken emziği
düşürürse yeniden takmak gerekmez ve emzik zorla verilmez. Uzun süreli ve sık kullanım orta kulak
iltihabı riskini ve ileride diş dizilimi sorunlarını artırabilir. Emziğin ipi, zinciri ya da boyna asılan
askısı olmamalıdır; boğulma riski taşır. Emziğe bal, pekmez ya da şeker sürülmez.

## emziren-anne
anahtar: emzir\w*[a-z ]{0,30}(diyet|kilo ver|zayifla|beslen)|emziren anne
kaynak: DSÖ; ACOG
Emzirirken çok düşük kalorili, sıkı diyetler önerilmez; süt üretimi için günde yaklaşık 500 kalorilik ek
enerji gerekir. Dengeli beslenme ve yürüyüşle yavaş kilo vermek (haftada yarım kilo kadar) sütü etkilemez.
Bol su içilir; alkol ve sigaradan kaçınılır.

## gece-emzirme
anahtar: gece emzir|gece beslen
kaynak: DSÖ; AAP; arka plan: MAK-001
Gece emzirmeleri ilk 6 ayda bebeğin büyümesi ve süt üretimi için gereklidir. Gece sütünün içeriği gündüz
sütünden farklıdır ve bebeğin gece ile gündüzü ayırt etmeyi öğrenmesine yardımcı olabilir. 6 aydan sonra,
ek gıdaya geçmiş ve kilo alımı iyi olan birçok bebek gece beslenmeden daha uzun uyuyabilir; gece
emzirmeleri bebek hazır oldukça yavaş yavaş azaltılabilir. Bunun için kesin bir yaş sınırı yoktur.

## ek-gida
anahtar: ek gida|tamamlayici beslenme|kati gida|kac ogun|ne yedir|ilk besin|yogurt
kaynak: DSÖ; Sağlık Bakanlığı
DSÖ ve Sağlık Bakanlığı ek gıdaya (tamamlayıcı beslenme) bebek 6 ayını doldurduğunda, yani 6. ayda
başlanmasını önerir; daha erken başlanması önerilmez. İlk besinler: yoğurt, sebze ve meyve püreleri, iyi
pişmiş et, yumurta sarısı ve baklagiller gibi demirden zengin besinler. Yeni besinler tek tek ve yaklaşık 3
gün arayla denenir; böylece alerji fark edilebilir. Öğün sayısı 6–8 ayda günde 2–3, 9–11 ayda 3–4, 1
yaşından sonra 3 ana öğün ve 1–2 ara öğündür. Emzirme sürdürülür.

## parmak-gida-ve-bogulma
anahtar: parma[kg] gida|bogul\w*[a-z ]{0,35}(yiyece[kg]|besin|gida)|(yiyece[kg]|besin|gida)\w*[a-z ]{0,35}bogul|kuruyemis|findi[kg]|patlamis misir|\bmisir\w*[a-z ]{0,10}(ver|yedir|yiy|ye\b|tane)|cekirde[kg]
kaynak: AAP; Sağlık Bakanlığı
Parmak gıdalar, bebeğin eliyle tutup kendi yiyebileceği yumuşak, parmak boyutunda yiyeceklerdir (haşlanmış
havuç, kabak, muz, avokado dilimleri); genellikle 8–9. aydan itibaren, bebek otururken ve gözetim altında
verilir. Boğulma riski taşıyan yiyecekler 4–5 yaşına kadar verilmez ya da küçültülür: bütün üzüm ve kiraz
domatesi (dörde bölünür), fındık ve fıstık gibi bütün kuruyemişler, patlamış mısır, sert şekerler, sosis
dilimleri, bütün mısır taneleri, çiğ havuç ve elma parçaları. Meyvelerin çekirdekleri çıkarılır.

## bal
anahtar: \bbal(i|a|in|dan|la|li|ini)?\b
kaynak: DSÖ; AAP; CDC
Bal, bebek botulizmi riski nedeniyle 1 yaşından (12 aydan) önce hiçbir biçimde verilmez: emziğe ya da ağza
sürmek, mamaya ya da yiyeceklere katmak da buna dahildir. Öksürük için de 1 yaşından küçük bebeğe bal
verilmez. 1 yaşından sonra verilebilir.

## su
anahtar: \bsu(yu)? (ver|ic)|\bsu(ya)? ihtiyac
kaynak: DSÖ; Sağlık Bakanlığı
İlk 6 ay yalnızca anne sütü (ya da mama) alan bebeğe su verilmez; sıcak havada bile gerekmez, çünkü anne
sütünün büyük bölümü sudur. Sıcakta bebek daha sık emzirilir. Su, 6. aydan sonra ek gıdayla birlikte,
bardakla ve azar azar verilmeye başlanır.

## inek-sutu
anahtar: inek sutu|keci sutu
kaynak: DSÖ; AAP
İnek sütü ve keçi sütü 1 yaşından önce içecek olarak verilmez: demir açısından yetersizdir ve bebeğin
böbreklerini yorar. 1 yaşından sonra tam yağlı, pastörize inek sütü verilebilir. Yoğurt ve peynir gibi süt
ürünleri ise ek gıdaya geçildiğinde verilebilir.

## tuz-seker-cay
anahtar: \btuz\b|\btuzlu|seker\w*[a-z ]{0,20}(ver|ekle|kat)|sekerli su|meyve suyu|pekmez|recel
anahtar: \bcay\w*[a-z ]{0,25}ver|bebe\w* cay|bitki cay|rezene|papatya
haric: hamile|gebe
kaynak: DSÖ; AAP; Sağlık Bakanlığı
1 yaşından önce bebeğin yemeklerine tuz, şeker ve pekmez eklenmez. Meyve suyu 1 yaşından önce önerilmez; meyvenin
kendisi tercih edilir. Bebeklere çay (bitki çayları dahil) verilmez: demir emilimini azaltır ve uykuya
yardımcı olmaz. Şekerli su da verilmez; gaz sancısına iyi gelmez ve emmeyi azaltır.

## yumurta-ve-alerjenler
anahtar: yumurta|alerji
haric: cig yumurta
kaynak: AAP; Sağlık Bakanlığı
Yumurta, 6. aydan itibaren ek gıdayla birlikte, iyi pişmiş olarak verilebilir; genellikle sarısıyla ve az
miktarda başlanır. Alerji yapabilecek besinleri (yumurta, balık, yer fıstığı ezmesi, süt ürünleri)
geciktirmek alerjiyi önlemez; 6. aydan sonra tek tek, az miktarda ve birkaç gün arayla denenir. Dudaklarda
şişme, yaygın döküntü, tekrarlayan kusma ya da nefes darlığı olursa acil yardım alınır.

## gaz-ve-kolik
anahtar: \bgaz\w*|kolik
kaynak: AAP; NHS
Gaz sancısı için: her beslenmeden sonra bebeği dik tutup sırtını sıvazlayarak gazını çıkarın, karnına saat
yönünde hafif masaj yapın, bacaklarını bisiklet çevirir gibi hareket ettirin. Kolik, sağlıklı bir bebeğin
günde 3 saatten fazla, haftada en az 3 gün süren, çoğunlukla akşamları yoğunlaşan nedensiz ağlamasıdır;
2–3. haftada başlar, 6. haftada en yoğun halini alır ve genellikle 3–4. ayda kendiliğinden geçer. Şekerli
su, çay ya da bitkisel karışımlar verilmez. Ateş, kusma, beslenmeyi reddetme ya da alışılmadık bir ağlama
varsa doktora başvurulur.

## uyku-sureleri
anahtar: kac saat uyu|gunde\w*[a-z ]{0,25}uyu|gece\w*[a-z ]{0,30}(uyan|uyu)|ogle uykusu|gunduz uykusu|uyku suresi
haric: hamile|gebe
kaynak: AASM; AAP
Yenidoğanlar günde toplam 14–17 saat uyur; uyku kısa aralıklara bölünmüştür ve 2–3 saatte bir beslenmek
için uyanırlar. Gece uyanmaları ilk aylarda normaldir; birçok bebek 3–6. aylar arasında gece 5–6 saat
kesintisiz uyumaya başlar. 4–12 aylık bebekler günde 12–16 saat, 1–2 yaş arası çocuklar 11–14 saat uyur.
Öğle uykusu çoğu çocukta 3–5 yaş arasında biter.

## guvenli-uyku
anahtar: sirt ?ustu|yuz ?ustu|karin ustu|hangi pozisyon\w*[a-z ]{0,25}(uyu|yat)|nasil yatir
anahtar: yasti[kg]|yorgan|ayni (yata[kg]|oda)|(birlikte|beraber) uyu|bebe[kg] yatagi|yatag\w*[a-z ]{0,25}(oyunca[kg]|nasil olmali)|ani bebe[kg] olum
anahtar: oda\w*[a-z ]{0,20}(derece|sicakli[kg])|guvenli\w* uyu|nasil\w* uyut
haric: hamile|gebe|sagil|\bsut\b|\bmama\b
kaynak: AAP; Sağlık Bakanlığı
Güvenli uyku kuralları: bebek 1 yaşına kadar her uykuda sırtüstü yatırılır; yüzüstü ya da yan yatırılmaz.
Yatak sert ve düz olmalı; içinde yastık, yorgan, yan koruyucu ve oyuncak bulunmamalıdır. Bebeğin en az ilk
6 ay ebeveynle aynı odada ama kendi yatağında uyuması önerilir; aynı yatakta ya da koltukta birlikte uyumak
ani bebek ölümü riskini artırır. Oda sıcaklığı 20–22 °C olmalı, bebek fazla giydirilmemeli, yanında sigara
içilmemelidir. Uyanıkken ve gözetim altında yüzüstü yatırmak (karın üstü zaman) ise kasları güçlendirir ve
önerilir.

## banyo
anahtar: banyo|yika(ma|n|y)
haric: hamile|gebe|sebze|meyve
kaynak: DSÖ; AAP
Yenidoğanı haftada 2–3 kez yıkamak yeterlidir; her gün banyo cildi kurutabilir. Göbek kordonu düşene kadar
silme banyosu, düştükten sonra küvet banyosu yapılır. Su sıcaklığı 37–38 °C olmalıdır; su önce dirsekle ya
da termometreyle kontrol edilir. Bebek banyoda, sığ suda bile, bir an için dahi yalnız bırakılmaz: boğulma
saniyeler içinde ve sessizce olur.

## gobek
anahtar: gobe[kg]
kaynak: DSÖ; AAP
Göbek kordonu kalıntısı bebeğin göbeğindedir ve genellikle doğumdan sonraki 1–3 hafta içinde kendiliğinden
kuruyup düşer. Bakımı: kuru ve temiz tutulur, bez göbeğin altında kalacak şekilde bağlanır, üzerine bir
şey sürülmez ve çekilmez. Göbeğe bozuk para ya da bez bağlanmaz; göbek fıtığını önlemez, enfeksiyona yol
açabilir. Göbek fıtığı çoğunlukla 2 yaşına kadar kendiliğinden kapanır. Kızarıklık, şişlik, kötü koku,
akıntı ya da kanama olursa doktora başvurulur.

## ates
anahtar: \bates
haric: asi
kaynak: AAP; Sağlık Bakanlığı
Bebeklerde 38 °C ve üzeri ateş sayılır. 3 aydan küçük bir bebekte 38 °C ve üzeri ateş acil durumdur; hemen
sağlık kuruluşuna başvurulmalıdır. Diş çıkarma hafif huzursuzluk ve salya artışı yapar ama yüksek ateşe
neden olmaz; 38 °C üzerinde ateş varsa başka bir neden (enfeksiyon) aranmalıdır. 3 aydan büyük bebekte ateş
39 °C'yi aşarsa, 24 saatten uzun sürerse ya da bebek halsizse doktora başvurulur.

## asi-takvimi
anahtar: \basi(lar|si|yi|ya|dan|lari|nin)?\b|asilan|otizm|kizami[kg]|karma asi|hepatit
haric: hamile|gebe
kaynak: Sağlık Bakanlığı; DSÖ
Türkiye'de çocukluk aşıları Sağlık Bakanlığı takvimine göre aile sağlığı merkezlerinde ücretsiz yapılır.
İlk aşı, doğumda yapılan Hepatit B aşısıdır. Kızamık aşısı (kızamık-kızamıkçık-kabakulak, KKK) 12. ayda
yapılır; suçiçeği aşısı da 12. ayda yapılır. Karma aşılar ise 2., 4. ve 6. aylarda yapılır. Aşılar otizme neden olmaz; bu iddia büyük bilimsel
çalışmalarla çürütülmüştür. Aşıdan sonraki ilk 1–2 gün hafif ateş, huzursuzluk ve aşı yerinde kızarıklık
beklenen, zararsız yan etkilerdir.

## topuk-kani
anahtar: topu[kg]\w* kan
kaynak: Sağlık Bakanlığı
Topuk kanı, bebek beslenmeye başladıktan 48–72 saat sonra, ilk hafta içinde (tercihen 3–5. günlerde)
alınır. Bu taramayla fenilketonüri, doğumsal hipotiroidi, biyotinidaz eksikliği ve kistik fibrozis gibi
erken tedaviyle zararı önlenebilen hastalıklar araştırılır.

## bingildak
anahtar: bingilda[kg]|fontanel
kaynak: AAP
Bıngıldak, bebeğin kafatası kemikleri arasındaki yumuşak açıklıktır. Arkadaki küçük bıngıldak ilk 2–3 ayda,
tepedeki büyük (ön) bıngıldak genellikle 9–18 ay arasında kapanır. Hafifçe atması normaldir. Belirgin
biçimde çökük ya da kabarık ve gergin görünüyorsa hemen doktora başvurulur.

## konak
anahtar: kona[kg]|sari kabu[kg]|bas\w*[a-z ]{0,20}kabu[kg]
kaynak: AAP; NHS
Konak, bebeğin saçlı derisindeki sarı, yağlı kabuklardır; zararsızdır, bulaşıcı değildir ve genellikle
birkaç ay içinde kendiliğinden geçer. Banyodan önce bebek yağı ya da zeytinyağıyla yumuşatılır, yumuşak
bir fırça ya da tarakla nazikçe temizlenir ve bebek şampuanıyla yıkanır. Kabuklar kazınmaz, zorla
koparılmaz.

## yenidogan-hormon-etkileri
anahtar: (yenidogan|bebe)\w*[a-z ]{0,25}\b(gogus|gogs)\w*[a-z ]{0,15}(sis|sert|kabar)|(yenidogan|bebe)\w*[a-z ]{0,25}gogs\w*[a-z ]{0,10}sut gel|(kiz bebe|bebe|yenidogan)\w*[a-z ]{0,20}(pembe|kanli|beyaz) akinti|cadi sutu
kaynak: AAP
Anneden geçen hormonlar nedeniyle ilk haftalarda kız ve erkek bebeklerin göğüslerinde şişlik olabilir,
bazen az miktarda süt gelebilir; kız bebeklerde beyaz ya da pembe akıntı ve hafif lekelenme görülebilir.
Bunlar normaldir ve birkaç hafta içinde kendiliğinden geçer; göğüsler sıkılmaz. Göğüste kızarıklık,
sıcaklık, büyüyen şişlik ya da ateş olursa doktora başvurulur.

## sarilik
anahtar: sarili[kg]
kaynak: AAP; Sağlık Bakanlığı
Yenidoğan sarılığı, bebeğin cildinin ve göz aklarının sararmasıdır; bebeklerin yaklaşık yarısında görülür,
genellikle 2–3. günde başlar ve 1–2 hafta içinde geçer. Sık emzirmek yardımcı olur; şekerli su verilmez.
Sarılık ilk 24 saatte başlarsa, karna ve bacaklara yayılırsa, bebek çok uykuluysa ve emmiyorsa ya da 2
haftadan uzun sürerse hemen doktora başvurulur.

## hickirik
anahtar: hickir
kaynak: AAP
Bebeklerde hıçkırık çok yaygındır, zararsızdır ve bebeği rahatsız etmez; genellikle birkaç dakikada
kendiliğinden geçer. Beslenme sırasında ara verip gazını çıkarmak yardımcı olabilir. Su ya da şekerli su
verilmez.

## kaka-rengi
anahtar: \bkaka|\bdiski
haric: hamile|gebe|kedi
kaynak: AAP
Anne sütü alan bebekte kaka sarı-hardal rengi ve sulu olur; yeşil kaka da çoğunlukla normaldir. Beyaz ya
da kil rengi, ilk günlerden sonra siyah ya da kanlı kaka ise hemen doktora gösterilmelidir.

## kirk-basmasi
anahtar: kirk\w* (bas|kar)|kirklama|kirk karis
kaynak: AAP; Sağlık Bakanlığı
"Kırk basması" ve "kırk karışması" (iki lohusanın ya da iki yeni doğanın karşılaşmasının, 40 gün dolmadan
yapılan ziyaretin bebeğe zarar vereceği inancı) bir halk inancıdır; bilimsel dayanağı yoktur. İki bebeğin
karşılaşması ya da karşılaştırılması bebeğe zarar vermez. İlk haftalarda dikkat edilmesi gereken,
enfeksiyondan korunmaktır: hasta kişilerle temas ve kalabalık, kapalı ortamlar sınırlanır, bebeğe
dokunmadan önce eller yıkanır.

## disari-cikarma
anahtar: kirk\w* (cik|uc)|40 gun|kirk gun|disari cik
kaynak: AAP; Sağlık Bakanlığı
Bebeği dışarı çıkarmak için 40 gün beklemek tıbbi bir zorunluluk değildir; sağlıklı bir bebek havaya uygun
giydirilerek ilk günlerden itibaren kısa süreli açık havaya çıkarılabilir. İlk 2 ayda kalabalık ve kapalı
ortamlardan, hasta kişilerden uzak tutmak, bebeği öptürmemek ve dokunmadan önce el yıkatmak önerilir.

## tuzlama-ve-kundak
anahtar: tuzla|kunda[kg]
kaynak: Sağlık Bakanlığı; AAP
Yenidoğanı tuzlamak zararlıdır ve yapılmamalıdır: cildi tahriş eder ve ciddi sıvı kaybına, tuz
zehirlenmesine yol açabilir; terin kokmasını önlemez. Sıkı kundak da önerilmez: bacakları düzleştirmez,
kalça çıkığı riskini artırır. Kundak yapılacaksa kalça ve bacaklar serbestçe hareket edebilmeli, bebek
sırtüstü yatırılmalı ve bebek dönmeye başlayınca bırakılmalıdır.

## kolye-ve-nazar-boncugu
anahtar: nazar|kolye|emzi[kg] ip|zincir|cengelli igne|boncu[kg]
kaynak: AAP
Bebeğin boynuna, bileğine ya da giysisine takılan kolye, zincir, emzik ipi, nazar boncuğu ve çengelli iğne
boğulma, yutma ve batma riski taşır; bebeğin üzerine takılması güvenli değildir. Nazar boncuğu
takılacaksa bebeğin ulaşamayacağı bir yere, örneğin odanın duvarına asılabilir.

## kucak
anahtar: simar|kuca[kg]\w*[a-z ]{0,25}(alis|tut)|kucaga alis
kaynak: AAP
Bebek kucakta tutulmakla şımarmaz. İlk aylarda ağlayan bebeğe hemen karşılık vermek ve onu kucaklamak
güven duygusunu ve sağlıklı bağlanmayı geliştirir.

## sallama-ve-sarsma
anahtar: salla|sars
kaynak: AAP; CDC
Bebeği kucakta ya da beşikte yavaşça, nazikçe sallamak zararlı değildir ve sakinleştirir. Ancak bebek asla
sarsılmamalıdır: sert sallama ya da sarsma beyin kanamasına ve kalıcı hasara yol açabilir (sarsılmış bebek
sendromu). Ağlama sizi çok zorladığında bebeği güvenli bir yere, yatağına sırtüstü bırakıp birkaç dakika
uzaklaşmak ve yardım istemek doğrudur.

## oto-koltugu
anahtar: oto koltu|araba\w*[a-z ]{0,30}(kuca[kg]|tasi|koltu[kg])|arac\w*[a-z ]{0,30}(kuca[kg]|koltu[kg])|on koltu|arkaya donuk|mama sandalye|puset|ana kucag
kaynak: AAP; DSÖ
Bebek ve çocuklar her yolculukta, kısa mesafede bile, yaşına uygun oto koltuğunda taşınır; kucakta taşımak
güvenli değildir. Oto koltuğu arka koltuğa takılır; hava yastığı açık ön koltuğa arkaya dönük koltuk
kesinlikle takılmaz. Çocuk en az 2 yaşına kadar mümkün olduğunca uzun süre arkaya dönük oturtulur.
Yolculukta oto koltuğunda uyumak sorun değildir, ama yolculuk bitince bebek kendi yatağına sırtüstü
yatırılır; oto koltuğu ve puset uyku yeri olarak kullanılmaz. Mama sandalyesi ve pusette de emniyet kemeri her zaman takılır.

## isitici
anahtar: isitici|\bsoba|\bklima
kaynak: AAP
Bebek odasında elektrikli ısıtıcı kullanılacaksa bebeğin yatağından ve perdelerden uzak, devrilmeyecek bir
yere konmalı, üzeri örtülmemeli ve gece boyunca gözetimsiz açık bırakılmamalıdır. Oda sıcaklığı 20–22 °C'yi
geçmemelidir; aşırı ısınma ani bebek ölümü riskini artırır. Soba ve şofben gibi yanmalı ısıtıcılarda
karbonmonoksit zehirlenmesi riski vardır.

## dusme
anahtar: (yataktan|kanepeden|koltuktan|kucagimdan|kucaktan|masadan|sandalye\w*|merdivenden|yere)[a-z ]{0,10} dus(tu|mus|er)
anahtar: (kafasini|basini)[a-z ]{0,10} (carp|vur)
baglam: bebe|cocu|oglu|kizi
haric: gebe|hamile|gobe
kaynak: AAP; NHS
Yataktan ya da kanepeden düşen bebeklerin çoğunda ciddi bir yaralanma olmaz, ama bebek ilk 24 saat yakından
izlenir. Kusma, uyandırmada zorluk ya da alışılmadık uyku hali, bayılma, nöbet, kafada şişlik, kulaktan ya da
burundan kan veya sıvı gelmesi, bir kolu ya da bacağı oynatmama veya susturulamayan ağlama varsa hemen 112
aranır ya da acile gidilir. 1 yaşından küçük bebek kafasını çarptıysa belirti olmasa da aynı gün doktora
gösterilir.

## atesli-havale
anahtar: havale
haric: banka|para|\beft|iban|hesa[bp]
kaynak: AAP; NHS
Ateşli havale, küçük çocuklarda ateş sırasında görülen nöbettir; en sık 6 ay ile 5 yaş arasında olur.
Çoğunlukla birkaç dakikada kendiliğinden geçer ve kalıcı zarar bırakmaz. Kesin olarak önlenemez; ateş
düşürmek havaleyi önlemez. Havale sırasında çocuk yan yatırılır, ağzına hiçbir şey konmaz, sıkıca tutulmaz
ve 112 aranır. Havale geçiren her çocuk doktora gösterilmelidir.

## ev-guvenligi
anahtar: zehirlenme\w*[a-z ]{0,10} (onle|korun)
anahtar: ilac\w*[a-z ]{0,25}(sakla|nerede\b|koy|kilit)|temizlik (malzeme|urun)\w*|camasir suyu|deterjan|merdiven|\bpriz|mobilya\w*[a-z ]{0,15}(sabitle|devril)|balkon\w*[a-z ]{0,20}(dus|tirman|guvenli)|pencere\w*[a-z ]{0,20}(kilit|dus|tirman)|ev\w*[a-z ]{0,20}guvenli hale
haric: hamile|gebe|\byut|\bic(ti|mis)|\bisir
kaynak: AAP; Sağlık Bakanlığı
Bebek emeklemeye başlamadan önce ev güvenli hale getirilir: merdivenlerin başına ve sonuna güvenlik kapısı
takılır, prizlere kapak ve keskin köşelere koruyucu konur, devrilebilecek mobilya ve televizyon duvara
sabitlenir. İlaçlar, vitaminler, temizlik malzemeleri ve çamaşır suyu çocuğun ulaşamayacağı yüksek ve
kilitli bir dolapta, kendi kutusunda saklanır; başka şişelere aktarılmaz. Pencere ve balkon önüne
tırmanılabilecek eşya konmaz. Çocuk ilaç ya da temizlik malzemesi yuttuysa 112 veya Ulusal Zehir Danışma
Merkezi (114) aranır.

## oyuncak-guvenligi
anahtar: oyunca[kg]\w*[a-z ]{0,35}(bogul|risk|guvenli|tehlike)|hangi oyunca[kg]|kucuk parca|dugme pil|\bpil\b|miknatis|balon
kaynak: AAP; CPSC
3 yaşından küçük çocuklara küçük parçalı oyuncaklar verilmez: tuvalet kâğıdı rulosunun içinden geçebilen
her şey boğulma riski taşır. Düğme piller ve küçük mıknatıslar yutulursa çok tehlikelidir. Balonlar,
misketler, boncuklar ve bozuk paralar da risklidir.

## biberon
anahtar: biberon
kaynak: AAP
Bebek biberonla yatakta yalnız bırakılmaz ve biberon yastıkla desteklenerek verilmez: boğulma, orta kulak
iltihabı ve diş çürüğü riski taşır. Bebek her zaman kucakta, yarı dik pozisyonda beslenir.

## gunes
anahtar: gunes
kaynak: AAP
6 aydan küçük bebekler doğrudan güneş ışığına çıkarılmaz; gölgede tutulur, şapka ve ince uzun kollu
giysilerle korunur. 6 aydan sonra bebeklere uygun güneş koruyucu kullanılabilir. Güneşin en dik olduğu öğle
saatlerinde dışarıda uzun süre kalınmaz. Sarılık için bebeği güneşe tutmak önerilmez.

## yurutec
anahtar: yurutec|orumce[kg]
kaynak: AAP; Sağlık Bakanlığı
Yürüteç önerilmez: yürümeyi hızlandırmaz, hatta geciktirebilir; merdivenden düşme, devrilme ve tehlikeli
nesnelere ulaşma nedeniyle ciddi kazalara yol açar. Bunun yerine bebeğin yerde, güvenli bir alanda
serbestçe hareket etmesi önerilir.

## hareket-gelisimi
anahtar: basini\w*[a-z ]{0,15}(tut|kaldir)|bas kontrol|\bdon(er|ebil|muyor|medi|mez)\w*|\bdonme\b|donmeye basla|\botur|emekle|ayaga kalk|adim at|ellerini|nesne\w*[a-z ]{0,25}tut
anahtar: \byuru(r|rler|me\w*|muyor|yor|yecek|yebil\w*)\b
haric: hamile|gebe
kaynak: DSÖ; CDC
Hareket gelişiminde tipik zamanlar: başını dik tutma 3–4 ay; ellerini fark etme 2–3 ay; nesneye uzanıp
tutma 3–5 ay; dönme 4–6 ay; desteksiz oturma 6–8 ay; emekleme 7–10 ay (bazı bebekler emeklemeden yürür);
tutunarak ayağa kalkma 9–12 ay; tek başına yürüme 9–18 ay arasında, çoğunlukla 12 ay civarında. Bebek 4
ayda başını tutamıyorsa, 6 ayda hiç dönmüyorsa, 9 ayda desteksiz oturamıyorsa ya da 18 ayda yürümüyorsa doktor değerlendirmesi
önerilir.

## dil-ve-sosyal-gelisim
anahtar: gulumse|\bgulme|\bkonus(ma|maya|masi|maz|ur|muyor|amiyor)\b|kac kelime|ilk kelime|kelime (soyle|bil)|kelimeli[kg]|cumle kur|ismine (tepki|bak|don)|agula|\bhece|baba'? de|ayrili[kg] kayg|yabanci kayg|iki dil|dil gelisim|iki kelime\w*|kelime\w* birlestir
kaynak: CDC; AAP
Dil ve sosyal gelişimde tipik zamanlar: bilinçli (sosyal) gülümseme 6–8 hafta; agulama 2–3 ay; ismine
dönüp bakma 6–9 ay; "ma-ma", "ba-ba" gibi heceler 6–9 ay; anlamlı ilk kelimeler ("anne", "baba") 9–12 ay,
çoğunlukla 12 ay civarında; 2 yaşta yaklaşık 50 kelime ve iki kelimelik cümleler ("anne gel"); 3 yaşta üç
kelimelik cümleler. Ayrılık kaygısı 6–9 ayda başlar, 10–18 ayda en yoğun halini alır. 18 ayda hiç kelimesi
olmayan ya da 2 yaşta iki kelimeyi birleştiremeyen çocuk için doktor değerlendirmesi önerilir. İki dille
büyümek zararlı değildir ve konuşmayı kalıcı olarak geciktirmez.

## el-cirpma-ve-el-sallama
anahtar: el\w* cirp|bay ?bay|el salla|parmag\w* (ile )?goster|cee ?e?
kaynak: CDC; AAP
El çırpma, el sallayarak "bay bay" yapma ve "cee" oyunu genellikle 9–12 ay arasında başlar; parmakla
gösterme çoğunlukla 12 ay civarında görülür. 12 ayda el sallamayan, parmakla göstermeyen ya da göz teması
kurmayan bebek için doktor değerlendirmesi önerilir.

## kahkaha-ve-goz-takibi
anahtar: kahkaha|sesli gul\w*|goz\w*[a-z ]{0,20}takip|takip et(miyor|mez|meli|er)|gozuyle izle
haric: hamile|gebe
kaynak: CDC; AAP
Yenidoğan yakındaki yüzlere bakar; 2 aylık bebeğin hareket eden yüzü gözüyle izlemesi beklenir. 2 aylık
bebek sizi gözüyle izlemiyorsa bunu doktora söylemek gerekir; 3 ayda hâlâ izlemiyorsa göz ve gelişim
değerlendirmesi yapılmalıdır. Sesli gülme (kahkaha) genellikle 4 ay civarında, çoğu bebekte 3–6 ay
arasında başlar; 6 ayda hiç sesli gülmeyen bebek için de doktor değerlendirmesi önerilir.

## el-tercihi
anahtar: (sol|sag) el\w*[a-z ]{0,25}(kullan|tercih)|solak|el tercih|hangi el\w*[a-z ]{0,15}kullan
haric: hamile|gebe
kaynak: AAP
Bir yaşından küçük bebeğin bir elini belirgin şekilde daha çok kullanması beklenen bir durum değildir:
diğer kolda güçsüzlük ya da hareket sorunu olabileceği için doktor değerlendirmesi önerilir. Bebekler ilk
yılda iki elini de kullanır; belirgin el tercihi ancak iki-üç yaş civarında yerleşir ve o yaştan sonra
solaklık tamamen normaldir.

## kitap-okuma
anahtar: (bebe|cocu)\w*[a-z ]{0,25}kitap|kitap\w*[a-z ]{0,25}(bebe|cocu)|kitap okuma\w*[a-z ]{0,15}(basla|ne zaman)
haric: hamile|gebe
kaynak: AAP
Bebeğe kitap okumaya doğumdan itibaren, ilk aylarda başlanabilir. Bebek kelimeleri anlamasa da sesinizi
duymak, resimlere bakmak ve birlikte vakit geçirmek dil gelişimini ve bağlanmayı destekler. Kalın sayfalı,
büyük ve renkli resimli kitaplar uygundur; resimleri göstermek, adlandırmak ve sesleri taklit etmek
etkileşimi artırır. Her gün kısa süreli okumak yeterlidir.

## dis-cikarma
anahtar: \bdis(i|ler|leri)? cik|ilk dis|dis kasiyici|disler\w* ne zaman
kaynak: AAP; Türk Diş Hekimleri Birliği
İlk diş genellikle 6 ay civarında (4–10 ay arasında) çıkar; bazı bebeklerde 12–13 aya kadar gecikmesi
normaldir. Belirtileri: salya artışı, diş etinde kızarıklık ve kaşıntı, huzursuzluk, her şeyi ağzına
götürme. Temiz, soğutulmuş diş kaşıyıcı ve diş etine temiz parmakla masaj rahatlatır. Diş çıkarma yüksek
ateşe, ishale ya da döküntüye neden olmaz; bunlar varsa başka bir neden aranmalıdır. İlk diş çıkınca
yumuşak bir fırçayla temizliğe başlanır.

## tuvalet-egitimi
anahtar: tuvalet|altini islat|bezi birak|lazimli[kg]
kaynak: AAP
Tuvalet eğitimine çocuk hazır olduğunda başlanır; bu genellikle 18–24 aydan sonra, çoğu çocukta 2–3 yaş
arasındadır. Hazır olma işaretleri: bezinin 2 saat kadar kuru kalması, çişi ya da kakası geldiğini
söyleyebilmesi, basit yönergeleri anlaması, tuvalete ilgi göstermesi. Zorlamak ve cezalandırmak süreci
uzatır. Gece kuru kalma daha geç kazanılır; 5 yaşına kadar gece altını ıslatma normal kabul edilir.

## ekran
anahtar: ekran|televizyon|\btv\b|tablet|cizgi film|telefon\w*[a-z ]{0,20}(izle|oyna|bak)
kaynak: DSÖ; AAP
2 yaşından küçük çocuklara ekran (televizyon, telefon, tablet) önerilmez; aileyle yapılan görüntülü
görüşmeler bunun dışındadır. 2–5 yaş arasında günde en fazla 1 saat, yetişkin eşliğinde ve nitelikli
içerik önerilir.

## parmak-emme
anahtar: parma\w* em
kaynak: AAP
Parmak emme bebeklerde ve küçük çocuklarda kendini sakinleştirmenin doğal bir yoludur ve 2–4 yaşa kadar
normal kabul edilir; çoğu çocuk kendiliğinden bırakır. 4–5 yaşından sonra sürerse diş hekimine danışılır.

## goz-rengi-ve-kayma
anahtar: goz reng|goz\w* kay|\bsasi
kaynak: AAP; AAO
Bebeklerin göz rengi çoğunlukla 6–12 ay arasında belirginleşir; kesin rengini alması 3 yaşına kadar
sürebilir. İlk 2–3 ayda gözlerin ara sıra kayması normaldir; 4 aydan sonra süren ya da sürekli olan kaymada
göz doktoru değerlendirmesi gerekir.

## pisik
anahtar: pisi[kg]|bez dermatit|popo\w*[a-z ]{0,20}(kizar|yara)
kaynak: AAP; NHS
Pişik, bez bölgesindeki cildin idrar, kaka ve nemle tahriş olmasıdır ve çok yaygındır. Bezi sık değiştirin,
bölgeyi ılık suyla nazikçe temizleyip iyice kurulayın, mümkünse bebeği bir süre bezsiz bırakın ve bez
değişiminde ince bir tabaka çinko oksitli bariyer kremi sürün. Parfümlü ıslak mendil ve pudra kullanılmaz.
2–3 günde düzelmeyen, sulanan, kabarcıklı ya da ateşle birlikte olan pişik doktora gösterilir.

## aglayan-bebek
anahtar: \bagli(yor|ma|masi|yan|r)|\baglar\b|\bagliyo|sakinles|susmuyor|huzursuz
haric: gebe|hamile|^(?!.*\bagliyo(r)?\b).*\bagliyorum
kaynak: AAP; CDC
Bebekler en çok açlık, gaz, ıslak bez, yorgunluk, sıcak ya da soğuk olma ve kucak ihtiyacı nedeniyle ağlar.
Sakinleştirmek için: ihtiyaçlarını kontrol edin, kundağa sarar gibi sarmalayın, kucakta hafifçe sallayın,
"şşş" sesi ya da beyaz gürültü kullanın, ten tene temas kurun ya da bebeği arabasında gezdirin. İlk aylarda
akşamları artan ağlama normaldir. Ağlama sizi çok zorlarsa bebeği güvenli bir yere sırtüstü bırakıp birkaç
dakika uzaklaşmak doğrudur; bebek asla sarsılmaz. Ateş, kusma, beslenmeyi reddetme ya da alışılmadık tiz
bir ağlama varsa doktora başvurulur.

## tirnak
anahtar: tirna[kg]
kaynak: AAP; NHS
Bebeğin tırnakları yumuşaktır ve hızlı uzar; yüzünü çizmemesi için haftada bir ya da iki kez kesilmesi
yeterlidir. En kolay zaman banyodan sonra ya da bebek uyurken tırnakların yumuşak olduğu andır. Ucu yuvarlak
bebek makası ya da bebek tırnak makası kullanılır, tırnak düz kesilir ve köşeler törpüyle düzeltilir. İlk
haftalarda tırnaklar törpüyle kısaltılabilir. Tırnak ısırarak kesilmez.

## gogus-pompasi
anahtar: pompa|sut sag|sagma|nasil sag
kaynak: Sağlık Bakanlığı; NHS
Göğüs pompası kullanmadan önce eller yıkanır ve pompanın parçaları temiz olmalıdır. Rahat oturup memeye
ılık kompres ya da hafif masaj yapmak süt akışını kolaylaştırır. Huni meme ucunu ortalayacak biçimde
yerleştirilir; meme ucu tünelde sürtünmeden rahatça hareket etmelidir. Düşük emiş gücüyle başlanır, acıtmayacak
kadar artırılır; her memeden yaklaşık 15–20 dakika ya da süt akışı azalana kadar sağılır. Pompa acıtıyorsa
huni boyu ya da emiş gücü uygun değildir. Kullanımdan sonra parçalar sıcak sabunlu suyla yıkanıp kurutulur.

## ten-tene-temas
anahtar: ten ?tene|kanguru bakim|dogum\w* sonra\w*[a-z ]{0,20}(gogs|kucag)|ilk saat\w*[a-z ]{0,25}(emzir|bebe)
anahtar: \b(asi|topu[kg]\w* kan|igne|kan al)\w*[a-z ]{0,30}\b(agri|aglama|acimasin|aci\b|acir)
kaynak: DSÖ; AAP; arka plan: MAK-002, MAK-010, MAK-011
Ten tene temas, bebeğin çıplak olarak annenin (ya da babanın) çıplak göğsüne yatırılıp üzerinin
örtülmesidir. Sağlıklı bebeklerde doğumdan hemen sonra başlanması ve en az bir saat kesintisiz
sürdürülmesi önerilir; sezaryenle doğumda da çoğu zaman mümkündür. Bebeğin vücut ısısını korur, ağlamayı
azaltır, kalp atışını ve solunumunu düzenler, emzirmeyi kolaylaştırır ve bağlanmayı destekler. İlk
emzirmeye ilk saat içinde başlanması önerilir. Aşı ya da topuk kanı gibi iğneli işlemler sırasında bebeği
emzirmek ya da ten tene tutmak ağrısını azaltır.

## baba-katilimi
anahtar: \bbaba(lar|nin|ya|yla|lik|ligi|si)?\b[a-z ]{0,40}(deste[kg]|katil|\bbag|yardim|\brol|ne yap|nasil)|baba aday|babali[kg]
anahtar: \bes(im|imin|imle|im de)\b[a-z ]{0,40}(deste[kg]|yardim|ilgilen|katil|yalniz|aram|iliski)
kaynak: DSÖ; UNICEF; arka plan: MAK-003, MAK-011
Babanın gebelik ve doğuma katılımı anneyi bedensel ve duygusal olarak destekler, doğum deneyimini
olumlu etkiler ve doğum sonrası depresyon riskini azaltabilir. Baba gebelik kontrollerine ve doğuma hazırlık
sınıflarına katılabilir, doğumda annenin yanında olabilir. Bebeği kucaklamak, ten tene tutmak, altını
değiştirmek, yıkamak, onunla konuşmak ve göz teması kurmak babanın bebekle bağ kurmasını sağlar; anneyi
dinlendirmek emzirmeyi de destekler. Bakım işlerini açıkça konuşup paylaşmak iki ebeveyni de rahatlatır.
Babalarda da doğum sonrası depresyon görülebilir.

## baglanma
anahtar: baglan(ama|amiyor|amadim|mak|ma)\w*|bag kur|kotu (bir )?anne|bebe\w*[a-z ]{0,25}(sevemiyorum|sevgi hissetmiyorum|bir sey hissetmiyorum|yabanci)
kaynak: DSÖ; NHS; arka plan: MAK-011, MAK-012, MAK-013
Bebeğe bağlanma zamanla gelişen bir süreçtir; doğumdan hemen sonra yoğun bir sevgi hissetmemek sık
görülür ve kötü bir anne olduğunuz anlamına gelmez. Zor geçen bir doğum, ağrı, yorgunluk ve uykusuzluk bu
duyguyu geciktirebilir. Ten tene temas, bebeği sık kucağa almak, göz teması kurmak, yumuşak bir sesle
konuşmak ve ağladığında yanıt vermek bağı güçlendirir; emzirmeyen anneler de bebekleriyle güçlü bağ kurar.
Bu his haftalar içinde düzelmiyorsa ya da sürekli üzüntü ve umutsuzluk eşlik ediyorsa ebe, hemşire ya da
doktorla konuşmak önemlidir; destekle düzelir.

## hamile-kalma
anahtar: hamile kal(mak|abil|amiyor|ama)|gebe kal(mak|abil|amiyor|ama)|gebeli[kg]\w* planla|yumurtlama|dogurganli[kg]|kisirli[kg]
haric: emzir|lohusa|dogumdan sonra|dogum yap|dusuk|tup bebek
kaynak: ACOG; NHS
Gebelik şansı en çok yumurtlamadan önceki 5 gün ile yumurtlama gününde yüksektir; her gün ilişki gerekmez.
Gebelikten önce folik asit konusunda doktora danışmak, sigara ve alkolü bırakmak ve kontrole gitmek önerilir.
35 yaşından küçüklerde korunmasız düzenli ilişkiye rağmen 1 yıl, 35 yaşından büyüklerde 6 ay içinde gebelik
olmazsa doktora başvurulur. Düzensiz adet ya da bilinen bir hastalık varsa daha erken gidilir.

## tup-bebek
anahtar: tup bebe[kg]|\bivf\b|embriyo transfer|asilama tedavi
kaynak: NHS; HFEA
Tüp bebekte (IVF) yumurta ile sperm laboratuvarda döllenir ve embriyo rahme yerleştirilir. Bir tedavi dönemi
genellikle 3–6 hafta sürer; gebelik testi transferden yaklaşık 2 hafta sonra yapılır. Başarı en çok annenin
yaşına bağlıdır ve yaş ilerledikçe azalır; ilk denemede sonuç alınamaması sık görülür. Uygun olup olmadığına
kadın doğum ya da tüp bebek uzmanı karar verir.

## gebelikte-basur
anahtar: basur|hemoroi[dt]|makat\w*[a-z ]{0,20}(sis|kasin|agri|meme)
haric: bebe[kg]im|bebeginin|cocu
kaynak: NHS
Basur (hemoroid) gebelikte ve doğumdan sonra sık görülür; çoğunlukla doğumdan sonra kendiliğinden geriler.
Lifli beslenmek ve bol su içmek kabızlığı önler; tuvalette ıkınmamak, uzun süre ayakta kalmamak ve soğuk suyla
ıslatılmış temiz bir bezi hafifçe bastırmak rahatlatır. Krem ya da ilaç doktora, ebeye ya da eczacıya sorulmadan
kullanılmaz. Makattan kanama olursa nedeninin anlaşılması için doktora başvurulur.

## gebelikte-tiroid
anahtar: tiroi[dt]|guatr|\btsh\b
haric: topuk
kaynak: NHS
Tiroid hormonu bebeğin beyin gelişimi için önemlidir; bebek özellikle ilk 12 haftada annenin hormonuna
bağımlıdır. Tiroid ilacı kullanan bir kadın gebe kaldığında ilacını kendiliğinden bırakmaz; ihtiyaç değişebildiği
için gebeliği öğrenir öğrenmez doktoruna başvurur. Gebelik boyunca kan testleri düzenli tekrarlanır. Kontrol
altındaki tiroid hastalığıyla sağlıklı bir gebelik mümkündür.

## kan-uyusmazligi
anahtar: kan (grubu )?uyusmazli[kg]|\brh\b|uyusmazlik igne|\banti ?-?d\b
kaynak: NHS
Kan uyuşmazlığı, annenin kan grubu Rh negatif, bebeğinki Rh pozitif olduğunda görülür. İlk gebelikte bebeği
genellikle etkilemez, sonraki gebeliklerde sorun yaratabilir. Koruyucu iğne (anti-D) bunu büyük ölçüde önler:
çoğunlukla 28. hafta civarında ve bebek Rh pozitifse doğumdan sonraki ilk 72 saat içinde yapılır. Gebelikte
kanama, düşük ya da karna darbe olursa hemen doktora haber verilir.

## beden-algisi
anahtar: (vucudum|bedenim|gobegim|karnim)\w*[a-z ]{0,30}(begenm|sevm|utan|eskisi gibi|toparla|cirkin)|kendimi[a-z ]{0,15}(cirkin|begenm)|(dogum\w* )?kilo\w*[a-z ]{0,15}verem
haric: hamileyim|gebeyim
kaynak: NHS
Doğumdan sonra bedeni yabancı bulmak ya da beğenmemek çok yaygındır; beden gebelikte aylarca değişti ve
toparlanması da aylar alır. Rahim yaklaşık 6 haftada küçülür, karın ve kilo daha yavaş toparlanır. Hızlı ve sıkı
diyet önerilmez; dengeli beslenmek, yürümek ve kendini başkalarıyla kıyaslamamak iyi gelir. Mutsuzluk 2 haftadan
uzun sürerse, yemek yemeyi ya da günlük yaşamı etkilerse doktora ya da ebeye anlatılmalıdır.

## bebege-sinirlenme
anahtar: (sinirlen|ofkelen|tahammul|sabrim|sabrede|cildir|deliriyor|delirecek|bagir(dim|iyorum)|kendimi kaybed)
baglam: bebe|cocu|oglu|kizi|agla
kaynak: AAP; NHS
Ağlayan bir bebeğe sinirlenmek pek çok anne babanın yaşadığı bir duygudur ve sizi kötü bir ebeveyn yapmaz.
Bunaldığınızda bebeği beşiği gibi güvenli bir yere sırtüstü yatırıp odadan çıkmak, birkaç dakika nefes almak ve
sakinleşince dönüp bakmak doğrudur. Eşinizden ya da bir yakınınızdan destek isteyin. Bebek asla sarsılmaz ve ona
vurulmaz. Öfke sık sık geliyorsa ya da bebeğe zarar vermekten korkuyorsanız hemen doktora başvurun.

## tek-ebeveyn
anahtar: tek bas(ima|ina)[a-z ]{0,25}(bebe|cocu|bak|buyut|anne)|bekar anne|tek ebeveyn|yardim edecek kimse|\bkimsem yok|bana destek (olan )?yok
kaynak: NHS
Tek başına bebek büyütmek yorucudur; zorlanmak yetersizlik değildir. Bebek için en önemlisi sevgi ve ilgi gösteren
bir bakım verendir. Yakınlardan somut işler istemek (yemek, alışveriş, bir saat bebeğe bakmak), bebek uyuyunca
dinlenmek ve başka annelerle görüşmek yükü azaltır. Aile sağlığı merkezindeki ebe ve hemşireden, sosyal destek için
ALO 183 hattından yardım istenebilir. Mutsuzluk 2 haftadan uzun sürerse doktora başvurulur.

## kardes-kiskancligi
anahtar: kardes\w*[a-z ]{0,30}(kiskan|vur|alis|hazirla|tanistir)|kiskan(iyor|cli|di|ma)|(buyuk|ilk) (cocugum|oglum|kizim)[a-z ]{0,30}(bebe|kardes)
haric: esim|kocam
kaynak: AAP; NHS
Yeni bebek gelince büyük çocuğun kıskanması, altına kaçırması ya da biberon istemesi gibi bebeksi davranışlara dönmesi
normaldir ve geçicidir. Her gün yalnızca ona ayrılan kısa bir zaman, küçük görevler (bez getirmek, şarkı söylemek) ve
duygusunu kabul etmek işe yarar; "sen artık büyüksün" diye azarlamak önerilmez. Küçük çocuk bebeğe istemeden
zarar verebileceği için ikisi yan yanayken bir yetişkin yanlarında durur.

## ofke-nobeti
anahtar: ofke nobet|ofke kriz|iki yas (sendrom|kriz)|2 yas (sendrom|kriz)|kendini yere at|inatlas|tuttur(uyor|ma)
kaynak: NHS
Öfke nöbetleri genellikle 18 ay civarında başlar, 2–3 yaşta çok yaygındır ve 4 yaşına doğru belirgin biçimde azalır.
Nöbet sırasında sakin kalmak, çocuğun kendine zarar vermeyeceğinden emin olmak ve geçmesini beklemek önerilir;
bağırmak ya da vurmak işe yaramaz, "hayır" denen şeye nöbet yüzünden izin verilmez. Açlık ve yorgunluğu önlemek,
küçük seçenekler sunmak azaltır. Nefesini tutup bayılıyor ya da kendine zarar veriyorsa doktora başvurulur.

## gece-teroru
anahtar: gece ter[oe]r|uykuda[a-z ]{0,20}(cigli|bagir)|gece[a-z ]{0,20}ciglik|kabus
haric: uykusuz
kaynak: NHS
Gece teröründe çocuk uykunun ilk saatlerinde çığlık atar ya da çırpınır; gözleri açık olsa da uyanık değildir ve sabah
hatırlamaz. En sık 3–4 yaşta görülür ve zamanla kendiliğinden geçer. Uyandırmaya çalışılmaz; güvende olduğundan emin
olup sakince geçmesi beklenir. Kabusta ise çocuk uyanır ve korkar; sarılıp sakinleştirmek yeterlidir. Gecede birkaç
kez ya da çoğu gece oluyorsa, kasılma ya da titreme eşlik ediyorsa doktora başvurulur.

## uyku-egitimi
anahtar: uyku egitim|kendi kendine (uyu|dal)|kendi basina uyu|aglatarak uyut|uyku rutin
kaynak: AAP; NHS
İlk 4 ayda uyku eğitimi yapılmaz. 4. aydan sonra bebek uykulu ama henüz uyanıkken yatağına konup kendi kendine
dalmaya alıştırılabilir. Her akşam aynı sırayla kısa bir rutin (banyo, kitap, ninni), loş ışık ve gece sakin, sessiz
beslenme yardımcı olur. Gece uyanmak ilk yıl normaldir; 6 aydan sonra bazı bebekler gece beslenmesine ihtiyaç duymaz.
Bebeği uzun süre ağlatma yöntemi konusunda uzmanlar aynı görüşte değildir ve zorunlu değildir.

## mama-hazirlama
anahtar: mama\w*[a-z ]{0,15}(hazirla|yap(ilir|mali)|sulandir|sakla|isit|bekle)|mama suyu|mama\w*[a-z ]{0,15}(derece|su(yla|ya)\b)[a-z ]{0,10}yap|(mama\w*|formul\w*)[a-z ]{0,25}(anne sut|karistir)|anne sut\w*[a-z ]{0,20}(mama|formul)
haric: ek gida|sandalye|puresi
kaynak: NHS; DSÖ
Toz mama steril değildir: su kaynatılır, en fazla 30 dakika bekletilir ve en az 70 °C iken mama eklenir; sonra ılıtılıp
bilekte denenir. Önce su, sonra kutudaki ölçü kadar mama konur; fazla ya da az koymak zararlıdır. Her öğün taze
hazırlanır, içilmeyen kısım dökülür. Mama anne sütüyle birlikte kullanılabilir; önce emzirmek sütün azalmasını önler.
Aynı biberonda karıştırılacaksa mama önce suyla hazırlanır; toz mama doğrudan anne sütüne eklenmez.

## ikiz-emzirme
anahtar: ikiz\w*[a-z ]{0,30}(emzir|sut|besle|doyur)|(emzir|sut)\w*[a-z ]{0,20}ikiz
kaynak: NHS
Annelerin çoğu ikizlere yetecek kadar süt üretebilir; süt, bebekler emdikçe artar. Başlangıçta bebekleri ayrı ayrı
emzirmek daha kolaydır; alışınca ikisi aynı anda emzirilebilir ve bu zaman kazandırır. Bebeklerin göğüsleri değiştirerek
emmesi iki göğsün de uyarılmasını sağlar. Yeterli ıslak bez ve kilo alımı, doyduklarını gösterir. Süt yetmezse
emzirmeyi bırakmadan mama desteği verilebilir; ebe ya da emzirme danışmanından yardım alın.

## ise-donus-emzirme
anahtar: ise (don|basla|geri)\w*|calisan anne|calisirken[a-z ]{0,20}(emzir|sut)|is yerinde[a-z ]{0,20}(sut|emzir|sag)|isyerinde[a-z ]{0,20}(sut|emzir|sag)
baglam: emzir|sut|bebe
haric: sakla
kaynak: Sağlık Bakanlığı; NHS
İşe dönünce emzirmeye devam edilebilir. Bebek işe gitmeden önce ve eve gelince emzirilir; işteyken yaklaşık 3 saatte bir
süt sağmak hem bebeğe süt sağlar hem sütün azalmasını önler. Sağılan süt temiz bir kapta, buzdolabında ya da soğutucu
çantada saklanır. İşe dönmeden birkaç hafta önce sağmaya ve bebeği bardak, kaşık ya da biberona alıştırmaya başlamak
geçişi kolaylaştırır. Göğüsler dolup ağrırsa beklemeden süt boşaltılır.

## sut-kanali-ve-mastit
anahtar: sut kanal|kanal\w* tikan|mastit|(gogsum|mememde|gogus|meme)\w*[a-z ]{0,25}(sert|kitle|kizar|yumru|dolgun|tas gibi)
haric: bebe[kg]im\w* gog|yenidogan
baglam: emzir|sut|lohusa|dogum|mastit|gogs
kaynak: NHS
Emzirirken göğüste ağrılı sertlik ya da yumru çoğunlukla tıkalı süt kanalıdır. Emzirmeye devam edilir; bırakmak
tıkanıklığı artırır. Bebeğin göğse iyi yerleşmesi, göğsün boşalması, dinlenmek ve emzirme sonrası soğuk uygulama
rahatlatır; sert masaj yapılmaz. Kızarıklık, sıcaklık, ateş ve halsizlik eklenirse mastit olabilir: 12–24 saatte
düzelmezse ya da kötüleşirse doktora başvurulur. Mastitte de emzirmek bebeğe zarar vermez. Emzirmeyle ilgisi olmayan ya da
geçmeyen kitle mutlaka doktora gösterilir.

## pamukcuk
anahtar: pamukcu[kg]|(agz|dil)\w*[a-z ]{0,20}(beyaz|mantar)|beyaz (leke|tabaka)[a-z ]{0,20}(agz|dil)
kaynak: NHS
Pamukçuk, bebeğin dilinde, yanaklarının içinde ya da damağında görülen beyaz lekelerdir; temiz bir bezle silinince
çıkmaz. Kolayca silinen beyazlık çoğunlukla süt kalıntısıdır. Emmede huzursuzluk ve geçmeyen pişik eşlik edebilir, annenin
meme ucuna da geçebilir. Doktora gösterilir; gerekirse anne ve bebek aynı anda tedavi edilir. Emzirmeye devam edilir;
emzik ve biberon başlıkları iyice temizlenir. Bebek beslenmeyi belirgin azaltırsa aynı gün başvurulur.

## dil-bagi
anahtar: dil bag
kaynak: NHS
Dil bağı, dilin altındaki zarın kısa ya da sıkı olmasıdır. Çoğu bebekte sorun yaratmaz ve tedavi gerekmez. Bebek memeyi
kavrayamıyor, emmesi çok uzun sürüyor, kilo almıyor ya da annenin meme ucu acıyorsa önce emzirme değerlendirilir ve
bebeğin yerleşmesi düzeltilir. Buna rağmen beslenme sorunu sürerse doktor dil bağını küçük bir işlemle ayırmayı
önerebilir.

## kusma-ve-reflu
anahtar: reflu|(sut|mama)\w*[a-z ]{0,15}(cikar|geri gel|kus)|emdikten sonra[a-z ]{0,15}(kus|cikar)|\bkusuyor|kusma
baglam: bebe|cocu|oglu|kizi|yenidogan
haric: gebe|hamile|anne sut\w* (cikar|artir)
kaynak: NHS
Bebeklerin beslendikten sonra biraz süt çıkarması (reflü) çok yaygındır ve çoğunlukla 1 yaşına kadar geçer. Beslenirken ve
sonrasında dik tutmak, sık sık gazını çıkarmak yardımcı olur; bebek yine sırtüstü yatırılır. Mutlu ve kilo alan bebekte
tedavi gerekmez. Kilo almıyorsa, 6 aydan sonra ilk kez başladıysa ya da 1 yaşından sonra sürüyorsa doktora başvurulur.
Fışkırır gibi, yeşil ya da kanlı kusma veya beslenmeyi reddetme varsa hemen başvurulur.

## ishal
anahtar: \bishal|sulu kaka|cok sik kaka
haric: hamileyim|gebeyim|kope[kg]|\bkedi
kaynak: NHS; DSÖ
İshalde en önemli tehlike susuz kalmaktır; küçük bebekler daha çabuk susuz kalır. Emzirmeye ya da mamaya devam edilir, mama
fazladan sulandırılmaz; az az ve sık sık sıvı verilir. Meyve suyu ve gazlı içecek verilmez; ishal kesici ilaç doktora
sorulmadan kullanılmaz. İshal genellikle 5–7 günde geçer. Islak bez belirgin azalırsa, ağız kuruysa, bıngıldak ya da gözler
çöktüyse, kakada kan varsa, bebek içmiyor ya da çok halsizse hemen doktora başvurulur. 6 aydan küçük bebek beklenmeden
doktora gösterilir.

## yassi-kafa
anahtar: (kafa|bas)\w*[a-z ]{0,20}(yassi|duzles|duz\b|egri|yamuk|sekil)|yassi kafa|kask teda
haric: hamile|gebe
baglam: bebe|kafa|yenidogan
kaynak: NHS
Sürekli sırtüstü yatmaya bağlı kafa yassılığı bebeklerde yaygındır, beyin gelişimini etkilemez ve hafif olanlar 1–2 yaşa
kadar çoğunlukla düzelir. Uyanıkken ve gözetim altında yüzüstü zaman geçirmek, bebeğin baktığı yönü ve kucakta tutma
şeklini değiştirmek yardımcı olur; uykuda yine sırtüstü yatırılır, yastık kullanılmaz. Kask rutin önerilmez. Bebek başını
hep aynı yöne çeviriyorsa ya da şekil bozukluğu artıyorsa doktora gösterilir.

## kalca-cikigi
anahtar: kalca\w*[a-z ]{0,15}(cikig|displazi|ultrason|tarama|muayene)|kalca usg
haric: hamileyim|gebeyim
kaynak: Sağlık Bakanlığı
Gelişimsel kalça çıkıklığı erken bulunursa kolay tedavi edilir. Bebeğin kalçası doğumdan sonra ve aile hekimi izlemlerinde
muayene edilir; risk varsa kalça ultrasonu ilk 3–6 haftada yapılır. Makat duruşu, ailede kalça çıkığı ve bacakları düz
tutan sıkı kundak riski artırır; bebeğin bacakları serbestçe açılabilmelidir. Bacaklarda uzunluk farkı, bir bacağın az
açılması ya da yürürken aksama olursa doktora başvurulur.

## goz-capagi
anahtar: capa[kg]|goz\w*[a-z ]{0,20}(akinti|sulan|yasar|iltihap)|gozyasi kanal|goz kanal
haric: hamileyim|gebeyim
kaynak: NHS
Bebekte göz sulanması ve çapaklanma çoğunlukla gözyaşı kanalının henüz açılmamasından olur; göze zarar vermez ve çoğu
bebekte 1 yaşına kadar kendiliğinden geçer. Göz, kaynatılıp soğutulmuş suyla ıslatılmış temiz bir pamukla içten dışa
silinir; her silişte yeni pamuk kullanılır. Göze anne sütü ya da çay damlatılmaz. Gözün beyazı kızarırsa, kapak şişerse,
yeşil akıntı olursa ya da bebek 1 aydan küçükse doktora gösterilir.

## egzama
anahtar: egzama|atopik|cil(t|di)\w*[a-z ]{0,20}(kuru|pul pul|kasin)
baglam: bebe|cocu|oglu|kizi|egzama|atopik
haric: hamile|gebe
kaynak: NHS; AAP
Atopik egzama bebeklerde yaygın, kaşıntılı ve kuru bir cilt sorunudur; bulaşıcı değildir ve çoğu çocukta büyüdükçe azalır.
Temel bakım, cilt iyiyken bile her gün parfümsüz nemlendirici sürmektir. Ilık ve kısa banyo, sabun yerine parfümsüz
temizleyici, pamuklu giysi ve kısa tırnak yardımcı olur. Kortizonlu ürün yalnızca doktor önerisiyle kullanılır. Cilt
sulanır, kabuklanır, hızla kötüleşir ya da ateş eklenirse doktora başvurulur.

## sunnet
anahtar: sunnet
kaynak: Sağlık Bakanlığı
Sünnet için tıbben zorunlu tek bir yaş yoktur. Hekimler çoğunlukla ilk 1–2 yaşı ya da 6 yaş sonrasını önerir; 2–6 yaş arası
çocuğun korkusu ve kaygısı nedeniyle genellikle tercih edilmez. Sünnet hastane ya da klinikte, hekim tarafından ve uyuşturularak
yapılmalıdır. İdrar deliği farklı yerdeyse (hipospadias) sünnet yapılmaz, önce uzmana gidilir. Sonrasında durmayan kanama,
artan şişlik, ateş ya da idrar yapamama olursa hemen doktora başvurulur.

## meyve
anahtar: (kivi|cilek|portakal|mandalina|muz|elma|armut|avokado|seftali|kayisi|karpuz|kavun|erik|incir|nar|ananas|mango|meyve)\w*[a-z ]{0,25}(ver|yedir|yiyebil|yer mi|ne zaman|basla)
haric: hamile|gebe|emzir|meyve suyu|cekirde[kg]
baglam: bebe|cocu|oglu|kizi|ay(lik|dan)
kaynak: DSÖ; NHS
Meyveler 6. aydan itibaren ek gıdayla birlikte verilebilir. Kivi, çilek ve portakal gibi asitli meyveler de 6. aydan sonra
denenebilir; ağız çevresinde hafif kızarıklık çoğunlukla tahriştendir. Yeni besinler tek tek ve az miktarda denenir.
Meyve yumuşak olmalı, ezilerek ya da ince uzun dilimlenerek verilir; çekirdek ve sert kabuk çıkarılır, elma gibi sert
meyveler pişirilir ya da rendelenir, üzüm boyuna dörde bölünür. Şeker ya da bal eklenmez. Yüzde şişme, kusma ya da nefes
darlığı olursa hemen 112 aranır.
