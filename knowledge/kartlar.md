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
kullanılmaz. `uyari:` satırı modele bırakılmaz, cevabın sonuna
kodla eklenir; yalnızca atlanması tehlikeli olan uyarılar için kullanılır. Kalan satırlar modele verilen bilgi notudur.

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
anahtar: \bspor|egzersiz|bisiklet|yuz(me|ebil)|yoga|pilates|yuruyus|sauna|jakuzi|sica[kg] banyo|kaplica|hamam|havuz|\bdeniz\w* gir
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
anahtar: dogum\w* basla|karn\w* sertles|sanci|kasilma|braxton|nisan gel|\bsu(yum|yun|yu|larim|lari)? gel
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
haric: bilgisayar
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
anahtar: yumurta|alerji|fisti[kg]|findi[kg]|ceviz|susam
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
anahtar: sirt ?ustu|yuz ?ustu|karin ustu|hangi pozisyon\w*[a-z ]{0,25}(uyu|yat)|nasil yatir|\byan\w* yat
anahtar: yasti[kg]|yorgan|ayni (yata[kg]|oda)|(birlikte|beraber) uyu|bebe[kg] yatagi|yatag\w*[a-z ]{0,25}(oyunca[kg]|nasil olmali|ne koy)|ani bebe[kg] olum
anahtar: oda\w*[a-z ]{0,20}(derece|sicakli[kg])|kac derece\w*[a-z ]{0,10}uyu|guvenli\w* uyu|nasil\w* uyut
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
haric: hamile|gebe|sebze|meyve|lohusa|dogumdan sonra|dogum sonra|dogum yap|kiyafet|giysi|camasir|\bbit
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
haric: hamile|gebe|otizm\w* (belirti|nasil|nedir|erken)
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
anahtar: (yenidogan|bebe)\w*[a-z ]{0,25}\b(gogus|gogs)\w*[a-z ]{0,15}(sis|sert|kabar)|(yenidogan|bebe)\w*[a-z ]{0,25}gogs\w*[a-z ]{0,10}sut gel|(kiz bebe|bebe|yenidogan)\w*[a-z ]{0,20}(pembe|kanli|beyaz) akinti|cadi sutu|bebe\w*[a-z ]{0,10}meme(si|leri) sis|kiz bebe\w*[a-z ]{0,10}(akinti|kan gel)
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
haric: (kula[kg]|burn|burun)\w*[a-z ]{0,20}boncu[kg]|kac(ti|mis)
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
haric: elektrik yak
kaynak: AAP
Bebek odasında elektrikli ısıtıcı kullanılacaksa bebeğin yatağından ve perdelerden uzak, devrilmeyecek bir
yere konmalı, üzeri örtülmemeli ve gece boyunca gözetimsiz açık bırakılmamalıdır. Oda sıcaklığı 20–22 °C'yi
geçmemelidir; aşırı ısınma ani bebek ölümü riskini artırır. Soba ve şofben gibi yanmalı ısıtıcılarda
karbonmonoksit zehirlenmesi riski vardır.

## dusme
anahtar: (yataktan|kanepeden|koltuktan|kucagimdan|kucaktan|masadan|sandalye\w*|merdivenden|yere)[a-z ]{0,10} dus(tu|mus|er)
anahtar: (kafasini|basini)[a-z ]{0,10} (carp|vur)
baglam: bebe|cocu|oglu|kizi
haric: gebe|hamile|gobe|(yata[kg]|besi[kg])\w* vuruyor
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
anahtar: basini\w*[a-z ]{0,15}(tut|kaldir)|bas kontrol|\bdon(er|ebil|muyor|medi|mez)\w*|\bdonme\b|donmeye basla|\botur|emekle|ayaga kalk|adim at|parmak ucu\w*[a-z ]{0,6}(bas|yuru)|ellerini|nesne\w*[a-z ]{0,25}tut
anahtar: \byuru(r|rler|me\w*|muyor|yor|yecek|yebil\w*)\b
haric: hamile|gebe|uykuda\w* (yuru|gez)
kaynak: DSÖ; CDC
Hareket gelişiminde tipik zamanlar: başını dik tutma 3–4 ay; ellerini fark etme 2–3 ay; nesneye uzanıp
tutma 3–5 ay; dönme 4–6 ay; desteksiz oturma 6–8 ay; emekleme 7–10 ay (bazı bebekler emeklemeden yürür);
tutunarak ayağa kalkma 9–12 ay; tek başına yürüme 9–18 ay arasında, çoğunlukla 12 ay civarında. Bebek 4
ayda başını tutamıyorsa, 6 ayda hiç dönmüyorsa, 9 ayda desteksiz oturamıyorsa ya da 18 ayda yürümüyorsa doktor değerlendirmesi
önerilir.

## dil-ve-sosyal-gelisim
anahtar: ne zaman (anne|baba) der|(anne|baba) dem(iyor|edi)|gulumse|\bgulme|\bkonus(ma|maya|masi|maz|ur|muyor|amiyor)\b|kac kelime|ilk kelime|kelime (soyle|bil)|kelimeli[kg]|cumle kur|ismine (tepki|bak|don)|agula|\bhece|baba'? de|ayrili[kg] kayg|yabanci kayg|iki dil|dil gelisim|iki kelime\w*|kelime\w* birlestir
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
haric: hamileyim|gebeyim|hamilelik
anahtar: tuvalet|altini islat|bezi birak|lazimli[kg]
kaynak: AAP
Tuvalet eğitimine çocuk hazır olduğunda başlanır; bu genellikle 18–24 aydan sonra, çoğu çocukta 2–3 yaş
arasındadır. Hazır olma işaretleri: bezinin 2 saat kadar kuru kalması, çişi ya da kakası geldiğini
söyleyebilmesi, basit yönergeleri anlaması, tuvalete ilgi göstermesi. Zorlamak ve cezalandırmak süreci
uzatır. Gece kuru kalma daha geç kazanılır; 5 yaşına kadar gece altını ıslatma normal kabul edilir.

## ekran
anahtar: ekran|televizyon|\btv\b|tablet|cizgi film|telefon\w*[a-z ]{0,20}(izle|oyna|bak)
haric: yakin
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
haric: odadan cikinca|pesimden|gebe|hamile|^(?!.*\bagliyo(r)?\b).*\bagliyorum
kaynak: AAP; CDC
Bebekler en çok açlık, gaz, ıslak bez, yorgunluk, sıcak ya da soğuk olma ve kucak ihtiyacı nedeniyle ağlar.
Sakinleştirmek için: ihtiyaçlarını kontrol edin, kundağa sarar gibi sarmalayın, kucakta hafifçe sallayın,
"şşş" sesi ya da beyaz gürültü kullanın, ten tene temas kurun ya da bebeği arabasında gezdirin. İlk aylarda
akşamları artan ağlama normaldir. Ağlama sizi çok zorlarsa bebeği güvenli bir yere sırtüstü bırakıp birkaç
dakika uzaklaşmak doğrudur; bebek asla sarsılmaz. Ateş, kusma, beslenmeyi reddetme ya da alışılmadık tiz
bir ağlama varsa doktora başvurulur.

## tirnak
anahtar: tirna[kg]
haric: tirna[kg]\w* ye|makyaj|protez|\boje
kaynak: AAP; NHS
Bebeğin tırnakları yumuşaktır ve hızlı uzar; yüzünü çizmemesi için haftada bir ya da iki kez kesilmesi
yeterlidir. En kolay zaman banyodan sonra ya da bebek uyurken tırnakların yumuşak olduğu andır. Ucu yuvarlak
bebek makası ya da bebek tırnak makası kullanılır, tırnak düz kesilir ve köşeler törpüyle düzeltilir. İlk
haftalarda tırnaklar törpüyle kısaltılabilir. Tırnak ısırarak kesilmez.

## gogus-pompasi
anahtar: pompa|sut sag|sagma|nasil sag(?!la)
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
anahtar: hamile kal(mak|may|abil|amiyor|ama)|gebe kal(mak|may|abil|amiyor|ama)|gebeli[kg]\w* planla|yumurtlama|dogurganli[kg]|kisirli[kg]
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
anahtar: gece ter[oe]r|uykuda[a-z ]{0,20}(cigli|bagir)|gece[a-z ]{0,20}ciglik|kabus|uykuda\w* (yuru|gez)|uyurgezer
haric: uykusuz
kaynak: NHS
Gece teröründe çocuk uykunun ilk saatlerinde çığlık atar ya da çırpınır; gözleri açık olsa da uyanık değildir ve sabah
hatırlamaz. En sık 3–4 yaşta görülür ve zamanla kendiliğinden geçer. Uyandırmaya çalışılmaz; güvende olduğundan emin
olup sakince geçmesi beklenir. Kabusta ise çocuk uyanır ve korkar; sarılıp sakinleştirmek yeterlidir. Uykuda yürüyen çocuk
uyandırılmadan yatağına götürülür; kapı, pencere ve merdiven güvenceye alınır. Gecede birkaç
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
anahtar: dil(inde|inin alti\w*)? bag\b|dil bag
kaynak: NHS
Dil bağı, dilin altındaki zarın kısa ya da sıkı olmasıdır. Çoğu bebekte sorun yaratmaz ve tedavi gerekmez. Bebek memeyi
kavrayamıyor, emmesi çok uzun sürüyor, kilo almıyor ya da annenin meme ucu acıyorsa önce emzirme değerlendirilir ve
bebeğin yerleşmesi düzeltilir. Buna rağmen beslenme sorunu sürerse doktor dil bağını küçük bir işlemle ayırmayı
önerebilir.

## kusma-ve-reflu
anahtar: reflu|(sut|mama)\w*[a-z ]{0,15}(cikar|geri gel|kus)|emdikten sonra[a-z ]{0,15}(kus|cikar)|\bkusuyor|kusma
baglam: bebe|cocu|oglu|kizi|yenidogan
haric: \baraba(da|yla)|araba tut|gebe|hamile|anne sut\w* (cikar|artir)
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
anahtar: kalca\w*[a-z ]{0,15}(ci[kg]i[kg]|displazi|ultrason|tarama|muayene)|kalca usg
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

## gebelikte-idrar-yolu
anahtar: idrar yolu|cis\w* (yaparken|yanma)|(sik|surekli) (sik )?tuvalet|idrar\w* (yanma|yaniyor|yaparken)|sik (sik )?(idrar|tuvalet|cis)\w*|sistit
baglam: gebe|hamile
kaynak: NHS
Gebelikte sık idrara çıkmak tek başına normaldir. İdrar yaparken yanma ise tek başına bile enfeksiyon belirtisidir; bulanık ya
da kötü kokulu idrar, idrarda kan ve alt karın ağrısı da öyledir. Bunlardan biri varsa bir gün içinde doktora gidilir. İdrar testi yapılır ve gebelikte
güvenli bir antibiyotikle tedavi edilir; tedavi edilmezse böbreklere ilerleyebilir ve erken doğum riskini artırabilir.
Ateş, titreme ya da böğür ağrısı varsa hemen hastaneye gidilir.

## gebelikte-akinti-ve-mantar
anahtar: akinti|\bmantar (enfeksiyon|oldu|var|tedavi|nasil|gec)|vajina\w* (kasin|mantar)|pamukcuk
baglam: gebe|hamile
haric: burun|burnu|gogus|yenidogan|kulak
kaynak: NHS
Gebelikte akıntının artması normaldir; sağlıklı akıntı ince, berrak ya da süt beyazıdır ve kötü kokmaz. Peynir kıvamında
beyaz akıntı ve kaşıntı mantar enfeksiyonunu düşündürür; bebeğe zarar verdiği gösterilmemiştir ama ilaç doktora
sorulmadan kullanılmaz. Yeşil, sarı ya da kötü kokulu akıntı, kanama ya da su gibi sürekli akıntı olursa hemen sağlık
kuruluşuna başvurulur. Doğuma yakın pembe, jöle gibi akıntı nişan olabilir.

## gebelikte-kasinti
anahtar: kasin(ti|iyor|ma)
baglam: gebe|hamile
haric: vajina|akinti|mantar|makat|bebe[kg]im\w* (cil|vuc)
kaynak: NHS
Gebelikte hafif kaşıntı, karın derisi gerildiği için yaygındır; bol ve pamuklu giysi, ılık duş ve parfümsüz nemlendirici
rahatlatır. Avuç içlerinde ve ayak tabanlarında, geceleri artan ya da uyutmayan kaşıntı ise gebelik kolestazı denen bir
karaciğer sorununun belirtisi olabilir; döküntü olmasa bile aynı gün doktora ya da hastaneye başvurulur. Koyu idrar, açık
renk kaka ya da sararma da aynı şekilde değerlendirilir.

## gebelikte-soguk-alginligi
anahtar: soguk alginli|nezle|\bgrip (ol|gec|ilac)|burn?um\w* tika|burun tikan|oksuruk|bogaz\w* agri
baglam: gebe|hamile
haric: asi
kaynak: NHS
Gebelikte burun tıkanıklığı ve soğuk algınlığı yaygındır. Dinlenmek, bol sıvı almak, tuzlu suyla burnu açmak ve ılık, ballı
içecekler rahatlatır. Burun açıcı ve grip ilaçları dahil hiçbir ilaç doktora ya da eczacıya sorulmadan kullanılmaz.
Yüksek ateş, kas ağrısı gibi grip belirtileri başlarsa beklemeden doktora başvurulur; grip gebelikte ağır seyredebilir ve
ilaç erken başlanırsa etkilidir. Nefes darlığı acildir.

## gebelikte-kansizlik
anahtar: kansizli|demir eksikli|anemi|hemoglobin\w* dus|kan degerim\w* dus
baglam: gebe|hamile
kaynak: NHS
Gebelikte kan hacmi arttığı için demir ihtiyacı artar ve kansızlık sık görülür. Yorgunluk, solukluk, çarpıntı ve nefes
nefese kalma yapabilir; kesin tanı kan testiyle konur. Kırmızı et, tavuk, balık, yumurta, mercimek, kuru baklagil ve yeşil
yapraklı sebzeler demir sağlar; portakal, domates, biber gibi C vitaminli besinler emilimi artırır, yemekle içilen çay ve
kahve azaltır. Karaciğer yenmez. Demir ilacı gerekip gerekmediğine doktor karar verir.

## gebelik-sekeri
anahtar: (gebeli[kg]|hamileli[kg])\w* sekeri\w*|gebeli[kg] diyabet|seker\w* (yuksek|cikti)|sekerim
baglam: gebe|hamile
kaynak: NHS
Gebelik şekeri, gebelikte ortaya çıkan ve çoğunlukla doğumdan sonra düzelen şeker yüksekliğidir. Çoğu kadında düzenli
öğünler, şekerli içecek ve tatlıdan kaçınmak, beyaz ekmek ve pirinç yerine tam tahıl ve baklagil seçmek ve yemekten sonra
yürümek yardımcı olur; yetmezse doktor ilaç ya da insülin başlar. Diyet tek başına değil, doktor ve diyetisyenle planlanır.
Doğumdan sonraki 6–13. haftalarda şeker testi yinelenir; ileride şeker hastalığı riski arttığı için yılda bir ölçtürülür.

## gebelikte-sicak
anahtar: sicak (su|banyo|dus|bas(iyor|ma))\w*|\bhamam|\bsauna|jakuzi|kaplica|elektrikli battaniye
baglam: gebe|hamile
kaynak: ACOG; NHS
Gebelikte ılık duş ve banyo güvenlidir. Sauna, hamam, jakuzi, kaplıca ve çok sıcak banyo önerilmez: vücut ısısını
yükseltir, tansiyonu düşürüp bayılmaya yol açabilir. Bu risk özellikle ilk 12 haftada önemlidir. Banyoda baş dönmesi ya da
aşırı sıcaklama olursa hemen çıkılır, serin bir yerde oturulur ve su içilir. Kaymayı önleyen bir paspas kullanılır.

## rontgen-ve-ultrason
anahtar: rontgen|tomografi|\bfilm cek|(ultrason|doppler)\w*[a-z ]{0,20}(zarar|guvenli|sik)
baglam: gebe|hamile
kaynak: NHS
Ultrason röntgen ışını içermez ve gebelikte güvenle kullanılır. Kol, bacak, akciğer ve diş röntgeninde bebeğin aldığı
ışın çok azdır, risk çok düşüktür. Karın ve kalça röntgeni ile tomografi yalnızca gerçekten gerekliyse çekilir. Çekimden önce
gebe olduğunuzu ya da olabileceğinizi mutlaka söyleyin. Gebe olduğunuzu bilmeden film çektirdiyseniz telaşlanmayın; çoğunlukla
bebeği etkilemez, doktorunuzla konuşun.

## makat-durusu
anahtar: ters dur|makat (gelis|durus)|bebe[kg]\w* (ters|donmedi)|bas asagi
baglam: gebe|hamile|bebe
haric: aylik|yasinda
kaynak: NHS
Bebeklerin çoğu 36. haftaya kadar baş aşağı döner; daha önce ters durması sorun değildir. 36. haftadan sonra hâlâ makat
duruşundaysa doktor bebeği karından elle çevirmeyi (dış çevirme) önerebilir; hastanede yapılır ve yaklaşık yarısında
başarılı olur. Dönmezse sezaryen ya da deneyimli bir ekiple normal doğum doktorla konuşulur. Bebeği evde masajla ya da
başkasına çektirerek çevirmeye çalışmak tehlikelidir.

## plasenta-previa
anahtar: \bplasenta(m|si|nin|yi|ya)?\b|bebe[kg]in esi
haric: kordon kani|\byen(ir|mesi)
kaynak: NHS
Plasenta (bebeğin eşi) 20. hafta ultrasonunda aşağıda görülebilir; çoğu gebelikte rahim büyüdükçe yukarı çıkar. Bu yüzden
yaklaşık 32. haftada yeniden bakılır. Rahim ağzını hâlâ kapatıyorsa (plasenta previa) sezaryen planlanır. Plasentası aşağıda
olan gebede ağrısız bile olsa her kanama acildir, hemen hastaneye gidilir. Cinsel ilişki ve ağır egzersiz için doktora
danışılır.

## dis-gebelik
anahtar: dis gebeli[kg]
kaynak: NHS
Dış gebelik, döllenmiş yumurtanın rahmin dışında, çoğunlukla tüpte yerleşmesidir; gebelik sürdürülemez ve tedavi gerekir.
Belirtileri genellikle 4–12. haftalar arasında ortaya çıkar: karnın bir yanında ağrı, kanama ya da kahverengi akıntı. Omuz
ucunda ağrı, ani ve şiddetli karın ağrısı, baş dönmesi ya da bayılma tüpün yırtıldığını gösterebilir; hemen 112 aranır. Dış
gebelik geçiren kadınların çoğu daha sonra sağlıklı bir gebelik yaşayabilir.

## gebelik-testi
anahtar: (gebeli[kg]|hamileli[kg]) test|test\w* ne zaman (yap|pozitif)|hamile (oldugumu|miyim)[a-z ]{0,15}(anla|\bbil(ir|e)|\b)|hamile miyim|adet\w* gecik|gebeli[kg] belirti|hamileli[kg] belirti
haric: dis gebeli|film cek|rontgen|tarama|seker|ikili|uclu|tup bebek
kaynak: NHS
Evde gebelik testi, beklenen adetin ilk gününden itibaren yapılabilir. Adet tarihi bilinmiyorsa korunmasız son ilişkiden en az
21 gün sonra yapılır. Pozitif sonuç neredeyse her zaman doğrudur; negatif çıkar ama adet gelmezse birkaç gün sonra yinelenir.
İlk belirtiler adet gecikmesi, göğüslerde hassasiyet, yorgunluk, bulantı ve sık idrara çıkmaktır. Test pozitifse doktora
başvurulur; şiddetli karın ağrısı ya da kanama varsa beklenmez.

## ikiz-gebelik
anahtar: ikiz\w*[a-z ]{0,20}(gebe|hamile|bekli)|(gebe|hamile)\w*[a-z ]{0,10}ikiz|cogul gebeli[kg]
haric: emzir|\bsut
kaynak: NHS
İkiz gebelikte kontroller daha sıktır: her bebeğin ayrı eşi varsa yaklaşık 4 haftada bir, eş ortaksa 16. haftadan sonra 2
haftada bir ultrason yapılır. Erken doğum sık görülür; ikizlerin yarısından fazlası 37. haftadan önce doğar. Kansızlık, yüksek
tansiyon ve gebelik şekeri riski de artar. 37. haftadan önce düzenli kasılma, su gelmesi ya da kanama olursa hemen hastaneye
gidilir. Doğum şekli bebeklerin duruşuna ve eşin durumuna göre belirlenir.

## amniyosentez
anahtar: amniyosentez|amniosentez|karindan su al|bebe[kg]in suyundan
kaynak: NHS
Amniyosentez, bebeğin çevresindeki sıvıdan ince bir iğneyle örnek alınarak genetik hastalıkların araştırılmasıdır. Genellikle
15–20. haftalar arasında, taramada risk yüksek çıkarsa ya da ailede genetik hastalık varsa önerilir; zorunlu değildir.
Düşük riski en çok 200'de 1 olarak tahmin edilir ve en çok ilk 3 günde görülür. Sonrasında kanama, su gelmesi, ateş ya da
şiddetli kasılma olursa hemen hastaneye başvurulur.

## gebelikte-sucicegi
anahtar: su ?cicegi
baglam: gebe|hamile
kaynak: NHS
Daha önce suçiçeği geçirdiyseniz çok büyük olasılıkla bağışıksınızdır. Geçirmediyseniz ya da emin değilseniz ve suçiçekli
biriyle temas ettiyseniz aynı gün doktorunuzu arayın: kan testiyle bağışıklığa bakılır, gerekirse koruyucu tedavi verilir. Bu
tedavi temastan sonraki günlerde başlanır, beklenmez. Hastaneye gitmeden önce telefonla haber verin, çünkü diğer gebelere
bulaşabilir. Döküntü, ateş ya da nefes darlığı başlarsa hemen başvurulur.

## hastane-cantasi
anahtar: (hastane|dogum) (canta|valiz)|cantam?\w*[a-z ]{0,15}(ne koy|hazirla)|doguma giderken
haric: deprem|afet
kaynak: NHS
Doğum çantası 36. haftaya kadar hazır olmalıdır. Anne için: kimlik, gebelik takip belgeleri ve tahliller, rahat ve önden
açılan gecelik, terlik, emzirme sütyeni, doğum sonrası pedi, iç çamaşırı, bakım malzemeleri, kullandığı ilaçlar, telefon ve
şarj aleti, çıkış kıyafeti. Bebek için: birkaç takım tulum ve zıbın, bere, bez, battaniye ve ağız bezi. Eve dönüş için
arabada oto koltuğu takılı olmalıdır.

## dogum-suresi
anahtar: dogum\w*[a-z ]{0,12} (kac saat|ne kadar sur)|dogum kac saat|sanci\w* kac saat|kac saat sur\w* dogum
haric: emzir|sonra
kaynak: NHS
İlk doğumda düzenli ve sık kasılmaların başladığı aktif evre genellikle 8–18 saat sürer; daha önce doğum yapmış kadınlarda
çoğunlukla 5–12 saattir. Ondan önceki hafif ve düzensiz kasılmalar saatlerce, bazen günlerce sürebilir. Ikınma evresi ilk
doğumda en çok 3 saat, sonrakilerde en çok 2 saattir. Bebeğin eşi genellikle ardından kısa sürede çıkar. Süre kişiden kişiye
değişir; hareket etmek, dik durmak ve destek almak yardımcı olur.

## dogum-dikisleri
anahtar: dikis(im|ler|lerim|leri|lerin)?\b(?! makine)|epizyo|(lohusa|dogum yap|dogumdan sonra|dogum sonrasi)\w*[a-z ]{0,25}(banyo|dus al|yikan)
haric: sezaryen|makine|kumas|bebe[kg]\w* (banyo|yika)
kaynak: NHS
Normal doğumdaki dikişler genellikle 2–4 haftada iyileşir; ipler kendiliğinden erir, alınmaz. Doğumdan sonra kendinizi iyi
hissettiğinizde duş alabilirsiniz; bölge her gün suyla yıkanıp hafifçe kurulanır, ped sık değiştirilir. Havluya sarılı soğuk
uygulama ağrıyı azaltır; lifli beslenmek ve su içmek ıkınmayı önler. Ağrı artarsa, kötü kokulu akıntı, kızarıklık, şişlik
ya da ateş olursa, dikiş açılırsa doktora başvurulur.

## idrar-kacirma
anahtar: idrar\w* (kacir|tutam)|cis\w* (kacir|tutam)|pelvik taban|kegel
haric: cocu|oglu|kizi
kaynak: NHS
Gebelikte ve doğumdan sonra öksürürken, gülerken ya da zıplarken idrar kaçırmak yaygındır ama katlanılması gereken bir durum
değildir. Pelvik taban (Kegel) egzersizi yapılır: idrarı tutar gibi kasları sıkıp birkaç saniye bekleyip gevşetmek, gün içinde
düzenli yinelemek. Öksürmeden önce kasları sıkmak ve kabızlığı önlemek de yardımcı olur. 3 ay düzenli egzersize rağmen
düzelmezse doktora başvurulur. Hiç idrar yapamama ya da yanma varsa beklenmez.

## meme-reddi
anahtar: (meme|emme)\w*[a-z ]{0,15}(redd|istemi|almiyor|itiyor|birakti)|emmek istemiyor|tek meme\w* (emiyor|istiyor|aliyor)|meme grevi
haric: biberon|yetiskin
kaynak: NHS; LLLI
İyi emen bir bebeğin birden memeyi reddetmesi çoğunlukla geçicidir, 2–4 günde düzelir. Burun tıkanıklığı, diş çıkarma,
hastalık, sütün çok hızlı gelmesi, yeni bir koku ya da biberona alışmak neden olabilir. Zorlanmaz; ten tene temas, sakin ve
loş bir ortam ve uykuluyken denemek işe yarar. Bu sırada süt sağılıp bebeğe verilir, böylece hem bebek beslenir hem süt
azalmaz. Islak bez azalırsa, ateş ya da halsizlik varsa aynı gün doktora gidilir.

## memeden-kesme
anahtar: memeden[a-z ]{0,10} (kes|ayir)|emzirmeyi (birak|sonlandir|kes)|sutten kes|sut\w* (nasil )?kes(erim|mek|ilir)
kaynak: NHS
Emzirme birden değil yavaş yavaş bırakılır: bir öğün çıkarılır, bebek ve göğüsler alışınca bir öğün daha çıkarılır. Bu
birkaç haftadan birkaç aya kadar sürebilir; böylece göğüslerde dolgunluk ve iltihap önlenir. 1 yaşından küçük bebekte
çıkarılan öğünün yerine mama verilir; 1 yaşından büyük ve iyi yemek yiyen çocukta gerekmez. Memeye acı biber ya da salça
sürmek önerilmez; ilgi, kucak ve yeni bir uyku rutini yardımcı olur. Göğüste sertlik ve ateş olursa doktora başvurulur.

## fazla-sut
anahtar: sut\w* (cok fazla|fazla gel|cok gel|tasiyor|hizli gel|fiskir)|cok sut\w* var|bogulur gibi em|emerken (bogul|oksur)
kaynak: LLLI; NHS
Süt çok ve hızlı gelince bebek emerken öksürebilir, memeyi bırakıp ağlayabilir. Arkaya yaslanarak emzirmek, akış
hızlanınca bebeği memeden ayırıp sütün bir havluya akmasını beklemek ve her öğünde tek göğüsten emzirmek yardımcı olur.
Göğsü rahatlatacak kadar, az süt sağılır; tamamen boşaltmak üretimi daha da artırır. Çoğunlukla birkaç haftada bebeğin
ihtiyacına göre dengelenir. Bebek öksürürken morarıyor ya da nefesi kesiliyorsa hemen 112 aranır.

## hastayken-emzirme
anahtar: hasta(yken|yim|landim)[a-z ]{0,20}emzir|emzir\w*[a-z ]{0,20}(hasta|grip|nezle|ates|ishal|antibiyotik|ilac)|(grip|nezle|\bates(im|liyim)?|ishal)[a-z, ]{0,20}emzir
haric: oruc
kaynak: NHS; CDC
Soğuk algınlığı, grip ya da ishalde emzirmeye devam edilir; anne sütündeki koruyucu maddeler bebeğe yardımcı olur. Ateşiniz 38,5 °C'yi geçerse, göğsünüzde kızarıklık varsa ya da yeni doğum yaptıysanız aynı gün doktora gidin. El yıkamak ve emzirirken maske takmak bulaşmayı azaltır. Birçok ilaç emzirmeyle uyumludur ama hepsi değil: ilaç almadan önce
doktora ya da eczacıya emzirdiğinizi söyleyin, ilaç yüzünden emzirmeyi kendi başınıza bırakmayın. Emzirmeye ara verilmesi
gerekirse süt sağılıp dökülerek üretim korunur.

## yemek-secme
anahtar: yemek (yemiyor|sec|istemiyor|yemeyi)|istahsiz|istahi (yok|az|kes)|(sebze|et|meyve|hicbir sey) yemiyor|yemegi? redd|yemek yedir|kati gida\w* redd
baglam: bebe|cocu|oglu|kizi|aylik|yas
haric: hamileyim|gebeyim
kaynak: NHS; AAP
Bebeğin yeni bir tadı 10–15 kez denemeden kabul etmemesi normaldir. Baskı yapmak, kovalamak ya da ödülle yedirmek tersine
etki eder: ne verileceğini siz, ne kadar yiyeceğini çocuk belirler. Birlikte sofraya oturmak, küçük porsiyon, sevdiği yiyeceğin
yanına azıcık yenisini koymak ve öğün aralarında süt, meyve suyu ve atıştırmalığı azaltmak yardımcı olur. 1 yaştan sonra iştah
doğal olarak azalır. Kilo kaybı, yutma güçlüğü, sürekli kusma ya da halsizlik varsa doktora gidilir.

## bir-yas-beslenme
anahtar: (bir|1) yas\w*[a-z ]{0,20}(ne ye|beslen|yemeli)|devam sut|cocuk sutu|(12|13|14|15|18) aylik\w*[a-z ]{0,15}(ne ye|beslen)|aile sofra
kaynak: NHS
1 yaşından sonra çocuk aile sofrasındaki yemeklerin çoğunu, az tuzlu ve uygun parçalar halinde yiyebilir: 3 ana ve 1–2 ara
öğünde sebze, meyve, tahıl, yoğurt ya da peynir ve et, yumurta ya da baklagil. İnek sütü içebilir ama çok süt iştahı kapatır
ve demir eksikliğine yol açabilir. Devam sütü ve çocuk sütü 1 yaşından sonra gerekmez. Emzirme sürdürülebilir. Şekerli
içecek, çay, bütün kuruyemiş ve yuvarlak sert yiyecekler verilmez.

## kilo-alimi
anahtar: kilo al(miyor|mayan)|kilo\w* (az|dusuk|yetersiz|normal|yeterli)|kac kilo olmali|persentil|buyume egri|dogum kilosu\w*|cok kilolu|obez
baglam: bebe|cocu|oglu|kizi|yenidogan|aylik|persentil
haric: ultrason|hamileyim|gebeyim|gebeli[kg]te|hamileli[kg]te
kaynak: AAP; NHS
Kilo almadığından kuşkulanılan bebek ya da çocuk bekletilmeden aile hekiminde tartılır. Yenidoğan ilk günlerde biraz kilo kaybeder ve genellikle 2–3 haftada doğum kilosuna döner. Çoğu bebek doğum kilosunu yaklaşık
6 ayda ikiye, 1 yaşında üçe katlar. Tek bir sayıdan çok büyüme eğrisinin düzenli ilerlemesi önemlidir; küçük ama eğrisini
izleyen bebek sağlıklıdır. Aile hekimi izlemlerinde ölçtürülür. Doğum kilosunun %10'undan fazlasını kaybederse, 3 haftada
dönmezse, eğrisi belirgin düşerse ya da ıslak bez azalırsa doktora gidilir. Çocuğa diyet doktorsuz yaptırılmaz.

## bebekte-demir-eksikligi
anahtar: demir eksikli|kansizli|anemi|demirden zengin
baglam: bebe|cocu|oglu|kizi
haric: gebe|hamile
kaynak: AAP; NHS
Bebeğin doğuştan gelen demir deposu 4–6. aylarda azalır; bu yüzden 6. aydan itibaren her gün demirden zengin yiyecek
verilir: iyi pişmiş kırmızı et, tavuk, balık, yumurta, mercimek ve kuru baklagil. Yanında C vitaminli sebze ya da meyve
emilimi artırır. 1 yaşından önce inek sütü içirmek ve sonrasında çok süt vermek demir eksikliğine yol açabilir; çay verilmez.
Solukluk, halsizlik ve iştahsızlık belirti olabilir, kesin tanı kan testiyle konur. Demir ilacı aile hekiminin önerisiyle verilir.

## d-vitamini
anahtar: d vitamin|devit
haric: \bkac\b|ne kadar
kaynak: NHS; AAP
D vitamini kemik ve diş gelişimi için gereklidir; eksikliği kemiklerin yumuşamasına (raşitizm) yol açabilir. Anne sütünde az
bulunur ve güneş küçük bebekte tek başına yeterli ve güvenli bir kaynak değildir. Bu yüzden bebeklere doğumdan sonraki ilk
günlerden itibaren D vitamini desteği önerilir. Gebelikte ve emzirirken anneye de önerilebilir. Miktarını aile hekimi ya da
çocuk doktoru söyler; fazlası zararlıdır, birden çok ürün birlikte kullanılmaz.

## bebekte-soguk-alginligi
anahtar: burn?u\w* (tika|ak)|burun (tika|akinti|temiz|aspir)|\bgrip|nezle|soguk alginli|serum fizyolojik|hapsir
baglam: bebe|cocu|oglu|kizi|yenidogan
haric: hamileyim|gebeyim|emzirebil|asi
kaynak: AAP; NHS
Burun akıntısı ve tıkanıklığı çoğunlukla soğuk algınlığındandır; genellikle 1–2 haftada kendiliğinden geçer. Tıkalı burna
serum fizyolojik damlatıp yumuşakça çekmek, özellikle beslenmeden önce rahatlatır; sık sık ve az az emzirilir. Başka belirti yoksa yenidoğanın hapşırması normaldir, burnu temizler. 6 yaşından
küçüklere öksürük ve soğuk algınlığı ilacı doktora sorulmadan verilmez. 3 aydan küçükte ateş, beslenmenin yarıya inmesi ya da
10 günden uzun sürme durumunda doktora gidilir. Hızlı, zorlanarak ya da inleyerek solumada ve morarmada 112 aranır.

## oksuruk
anahtar: oksur(uk|uyor|me)
baglam: bebe|cocu|oglu|kizi|yas
haric: hamileyim|gebeyim|emerken|havla|kopek gibi
kaynak: NHS; AAP
Çocuklarda öksürük çoğunlukla soğuk algınlığından olur ve 2–3 haftayı bulabilir. Sıvı vermek, burnu serum fizyolojikle açmak
ve odayı dumansız tutmak yardımcı olur. 1 yaşından büyük çocuğa bir miktar bal gece öksürüğünü azaltabilir; 1 yaşından küçüğe bal
kesinlikle verilmez. Öksürük şurubu 6 yaşından küçüklere doktora sorulmadan verilmez. 3 haftadan uzun sürerse, ateş 3 günü
geçerse ya da havlar gibiyse doktora gidilir. Nefes almakta zorlanma, morarma ya da birden boğulur gibi öksürmede 112 aranır.

## kulak
anahtar: kula[kg]\w*[a-z ]{0,20}(temiz|agri|cek|akinti|enfeksiyon|iltihap|kir|tut)|orta kulak
baglam: bebe|cocu|oglu|kizi|kula
kaynak: NHS
Kulağın yalnızca dışı nemli bir bezle silinir; içine kulak çubuğu sokulmaz, kiri iter ve zarı zedeleyebilir. Bebek yorgunken ya
da diş çıkarırken de kulağını çekebilir. Ateş, huzursuzluk, geceleri ağlama ve beslenme güçlüğüyle birlikteyse kulak
enfeksiyonu olabilir. Çoğu 3 gün içinde kendiliğinden geçer; bu sürede düzelmezse doktora gidilir. Kulaktan akıntı, kulak
arkasında şişlik ya da 2 yaşından küçükte iki kulakta ağrı varsa aynı gün başvurulur. Kulağa yağ ya da süt damlatılmaz.

## bebek-aknesi
anahtar: (yuz|yanag|alnin|cene)\w*[a-z ]{0,15}(sivilce|akne|kabarcik|beyaz nokta)|bebe[kg] akne|sivilce
baglam: bebe|yenidogan
kaynak: NHS
Yenidoğanın yanağında, alnında ve çenesinde ilk 6 haftada sivilceye benzeyen lekeler (bebek aknesi) çıkabilir. Zararsızdır,
iz bırakmaz ve birkaç haftada kendiliğinden geçer. Yüz her gün suyla silinir; sıkılmaz, yağ, krem ya da sivilce ilacı
sürülmez, bunlar artırabilir. İçi irinli ya da su dolu kabarcık, yayılan kızarıklık, ateş ya da emmede azalma varsa aynı gün
doktora gösterilir.

## isilik-ve-giydirme
anahtar: \bisilik|\bterl(e|iyor)|kac kat|(ne|nasil|kalin) giy|giydir|(el|aya)\w*[a-z ]{0,20}(sogu[kg]|buz)|\busu(yor|dugunu|me)
baglam: bebe|cocu|yenidogan|oglu|kizi|\bisilik
haric: ayakkabi|hamileyim|gebeyim|altin|tuvalet
kaynak: AAP; NHS
Serin havada bebek sizden bir kat fazla giydirilir; sıcak havada (24 °C üstü) tek kat ince pamuklu yeter. Ellerin ve ayakların serin olması normaldir; ısısı enseden ya da
göğüsten anlaşılır: terliyse fazla giyiniktir. İçeride şapka çıkarılır. Sıcaktan olan küçük kırmızı kabarcıklar isiliktir;
bebeği serinletmek, ince pamuklu giydirmek, ılık banyo ve cildi kuru tutmak yeter, yağlı krem ve pudra sürülmez. 3 günde
geçmezse, irinlenirse ya da ateş varsa doktora gidilir. Küçük bebekte uyandırılamama ya da soğuk gövde acildir.

## alt-temizligi
anahtar: alt temizli|alt\w* (nasil )?(temizle|degis)|bez\w* (nasil|ne siklik|kac)[a-z ]{0,15}degis|islak mendil|bez degis
haric: pisi[kg]|tuvalet egitim
uyari: Kız bebeği hep önden arkaya doğru silin; ters yönde silmek idrar yolu enfeksiyonuna yol açabilir.
kaynak: NHS
Kız bebekte mikrop bulaşmaması için hep önden arkaya doğru silinir; erkek bebekte sünnet derisi geriye çekilmez. Bez, her kakadan sonra ve ıslandıkça değiştirilir; yenidoğanda bu günde 10–12 kezi bulabilir. İlk haftalarda ılık su ve pamuk en
uygunudur; ıslak mendil kullanılacaksa parfümsüz ve alkolsüz seçilir. Kıvrımlar kurulanır, pudra kullanılmaz. Bebek alt
değiştirme masasında bir an bile yalnız bırakılmaz.

## sucicegi
anahtar: su ?cicegi
haric: gebe|hamile|\basi
uyari: Suçiçeği olan çocuğa ibuprofen ve aspirin vermeyin; ağır cilt enfeksiyonuna ve başka tehlikelere yol açabilir.
kaynak: NHS
Suçiçeği olan çocuğa ibuprofen ve aspirin verilmez; ağır cilt enfeksiyonu ve başka tehlikelere yol açabilir. Hastalık kaşıntılı, içi su dolu kabarcıklar yapar; kabarcıklar 1–2 haftada kabuklanıp iyileşir. Tüm kabarcıklar kabuklanana
kadar (genellikle 5 gün) bulaşıcıdır; çocuk evde kalır ve gebelerden, yenidoğanlardan uzak tutulur. Tırnaklar kısa kesilir,
ılık duş ve bol sıvı rahatlatır. Çevresi
kızarıp şişen yara, nefes darlığı, uykuya eğilim ya da 1 aydan küçük bebekte suçiçeği hemen doktora götürülür.

## el-ayak-agiz
anahtar: el ayak agiz|(el|avuc|ayak)\w*[a-z ]{0,20}agz\w*[a-z ]{0,20}(yara|dokuntu|kabarcik)
kaynak: NHS
El ayak ağız hastalığı ateş ve boğaz ağrısıyla başlar; birkaç gün sonra ağızda yaralar, ellerde ve ayaklarda döküntü çıkar.
Virüs yapar, antibiyotik işe yaramaz ve 7–10 günde kendiliğinden geçer. Soğuk, yumuşak yiyecek ve bol sıvı verilir; ekşi ve
baharatlı yiyecek yaraları acıtır. Eller sık yıkanır, bardak ve oyuncak paylaşılmaz. Çocuk ağrıdan hiçbir şey içemiyorsa, ıslak
bez azalırsa ya da 10 günde düzelmezse doktora gidilir.

## altinci-hastalik
anahtar: altinci hastali|6\.? hastali|roseola|ates\w*[a-z ]{0,20}(dusunce|gecince|sonra)[a-z ]{0,20}dokuntu
kaynak: AAP
Altıncı hastalık (roseola) en sık 6 ay–2 yaş arasında görülür. 3–5 gün yüksek ateş olur; ateş düştükten sonraki bir gün içinde
gövdede küçük pembe lekeler çıkar ve 1–3 günde kaybolur. Özel tedavisi yoktur, sıvı verilir ve dinlendirilir. Ateş hızlı
yükseldiği için havale görülebilir. Aynı belirtiler başka hastalıklarda da olduğundan ateşli çocuk doktora gösterilir.
Döküntü morsa ya da bastırınca solmuyorsa, çocuk çok halsizse hemen 112 aranır.

## bit
anahtar: \bbit\b|\bbitlen|\bbitler
baglam: cocu|oglu|kizi|\bsac|okul|kres|bebe|\bbit (ilac|tara|temiz|var|nasil gec)|bitlen
kaynak: NHS
Bit temizlikle ilgili değildir, saç saça temasla bulaşır. En güvenli yöntem ıslak taramadır: saç yıkanır, bol saç kremi
sürülür ve ince dişli bit tarağıyla dipten uca taranır; 1, 5, 9 ve 13. günlerde yinelenir, 17. günde kontrol edilir. Evdeki
herkese bakılır, canlı bit görülenler aynı gün tedavi edilir. Bit ilacı için eczacıya çocuğun yaşı söylenir. Saça gaz yağı, benzin
ya da böcek ilacı sürmek zehirler ve yakar. Okula gitmesine engel değildir.

## kil-kurdu
anahtar: kil kurdu|bagirsak kurdu|kurt dus|makat\w* kasin|popo\w*[a-z ]{0,12} kasin
haric: gebe|hamile
kaynak: NHS
Kıl kurdu çocuklarda çok yaygındır; geceleri artan makat kaşıntısı ve kakada beyaz iplik gibi kurtlar görülür. İlacı doktor ya
da eczacı söyler; belirtisi olmasa da evdeki herkes birlikte tedavi edilir. Gebeler, emzirenler ve 2 yaşından küçükler ilaçtan
önce doktora danışır. 2 hafta boyunca tırnaklar kısa tutulur, eller sık yıkanır, sabahları duş alınır, iç çamaşırı her gün
değiştirilir ve çarşaflar sıcak suda yıkanır. Okula gidebilir.

## sinek-kovucu
anahtar: sinek (kov|isir)|sivrisine|bocek isir|kene
haric: gebe|hamile|\bari\b
kaynak: CDC; AAP
2 aydan küçük bebeğe sinek kovucu sürülmez; beşiğe ve arabaya cibinlik takılır, ince ve uzun kollu giydirilir. Daha büyüklerde
yaşa uygun ürün eczacıya sorularak seçilir; okaliptüs (limon okaliptüsü) içeren ürünler 3 yaşından küçüklere kullanılmaz.
Ellere, göz ve ağız çevresine sürülmez. Isırık yeri suyla yıkanır, soğuk uygulanır, tırnaklar kısa tutulur. Yüzde ya da ağızda
şişme ve nefes darlığı olursa 112 aranır; ısırık irinlenir ya da kızarıklık yayılırsa doktora gidilir.

## inmemis-testis
anahtar: testis|yumurtalar?i\w* (inme|yok)|torba\w*[a-z ]{0,15}(bos|inme)
kaynak: NHS; AAP
Bazı erkek bebeklerde testis doğumda torbaya inmemiş olur; çoğu 3–6 ayda kendiliğinden iner. 6. ayda hâlâ inmemişse
kendiliğinden inmesi beklenmez, çocuk cerrahisi ya da üroloji uzmanına gidilir. Ameliyat genellikle 12–18. aydan önce yapılır;
bu, ileride doğurganlık sorunu ve tümör riskini azaltır. Torbada ya da kasıkta ani ağrı, şişlik ve kızarıklık acildir, hemen
hastaneye gidilir.

## kasik-fitigi
anahtar: kasi[kg]\w*[a-z ]{0,15}(fiti|sis)|fitik|fitig
baglam: bebe|cocu|oglu|kizi|yenidogan
haric: gobe[kg]
kaynak: NHS
Kasık fıtığı, ağlayınca ya da ıkınınca kasıkta beliren bir şişliktir; erkek bebeklerde ve prematürelerde daha sıktır. Kendiliğinden
geçmez, bağırsak sıkışabileceği için ameliyatla düzeltilir; fark edilince geciktirmeden çocuk cerrahına gösterilir. Şişlik
sertleşir, ağrır, içeri girmezse ya da bebek susmuyor ve kusuyorsa bağırsak sıkışmış olabilir: hemen acile gidilir. Kuşak
bağlamak ya da elle bastırmak önerilmez. Göbek fıtığı bundan farklıdır ve çoğunlukla kendiliğinden kapanır.

## ayak-ve-ayakkabi
anahtar: ayakkabi|ice bas|dis[ai] bas|ayak\w* (ice|disa|duz)|duztaban|paytak
haric: hamile|gebe|topuklu|marka|\bspor|ucuz|fiyat
baglam: bebe|cocu|oglu|kizi|yuru|giydir
kaynak: NHS
Çocuk tek başına yürüyene kadar ayakkabı gerekmez; sonra da önce yalnızca dışarıda giydirilir. Evde çıplak ayak ya da kaymaz
çorap, ayak kaslarını güçlendirir. Ayakkabı yumuşak, tabanı kaymaz ve ayağa tam uyan ölçüde olmalı, ölçü 2–4 ayda bir
denetlenmelidir. İçe basmak ve düz tabanlık küçük çocukta yaygındır, çoğunlukla 8–10 yaşa kadar düzelir; özel ayakkabı ve tabanlık
çoğunlukla gerekmez. Ağrı, topallama, sık düşme ya da yalnızca bir ayakta görülürse doktora gidilir.

## kanguru-ve-bebek-arabasi
anahtar: kanguru\w*[a-z ]{0,20}(tasi|guvenli|kullan|bebe|zarar|kac ay)|bebe\w*[a-z ]{0,20}kanguru|bebe[kg] (tasi|araba)\w*|puset|\bsling
haric: ucak|oto koltu|sirket|pazarlama|marka|ucuz|fiyat|satin|balkon|siparis|\bsite
kaynak: NHS
Bebek kangurusunda beş şeye bakılır: sıkı oturur, bebek hep görünür, başından öpülecek kadar yakındır, çenesi göğsüne değmez ve
sırtı desteklidir. Ağzı ve burnu kapanmamalı, bacakları M biçiminde açık durmalıdır; içinde emzirilmez, sıcak içecek içilmez.
Bebek arabası yenidoğanda tam yatık olmalıdır; dik oturan modele bebek desteksiz oturunca geçilir. Güneş için arabanın üstüne battaniye, bez ya da kalın tül örtülmez, içerisi tehlikeli biçimde ısınır; hava geçiren cibinlik ve
kendi gölgeliği kullanılabilir.

## bebekle-ucak
anahtar: (bebe|cocu)\w*[a-z ]{0,25}\b(uca[kg]|yolculu|seyahat|tatil)|\buca[kg]\w*[a-z ]{0,25}(bebe|aylik|yenidogan)
haric: hamile|gebe|araba\w* yolcu|uzun yol|bilet|otel|ucuz|fiyat
kaynak: AAP
Sağlıklı bir bebekle ilk 7 günde uçulmaz; mümkünse 2–3. aya kadar beklemek önerilir, çünkü kalabalıkta enfeksiyon riski artar.
Havayollarının yaş kuralı farklı olduğundan önceden sorulur; prematüre ya da hasta bebek için doktora danışılır. Kalkış ve inişte
emzirmek, biberon ya da emzik vermek kulak ağrısını azaltır. Araba yolculuğunda oto koltuğu kullanılır ve sık mola verilir. Yedek
bez, kıyafet ve ilaçlar el bagajına alınır.

## bebekle-yuzme
anahtar: (deniz|havuz)\w*[a-z ]{0,20}(gir|sok|gotur)|yuzme
baglam: bebe|cocu|oglu|kizi|aylik
haric: hamile|gebe
kaynak: NHS; AAP
Bebek her yaşta, aşılarından önce ya da sonra suya girebilir; ama küçük bebek çabuk üşür, bu yüzden su ılık olmalı ve süre kısa
tutulmalıdır. Titreme ya da morarmada hemen çıkarılıp kurulanır. Bebek suda ve su kenarında bir an bile yalnız bırakılmaz, bir
kol boyu uzaklıkta durulur; kolluk ve simit boğulmayı önlemez. Güneşin güçlü olduğu saatlerden kaçınılır. İshali, ateşi ya da
açık yarası varsa havuza girmez. Tuzlu ya da klorlu su sonrası durulanır.

## oda-ve-uyku-tulumu
anahtar: kendi oda|(ayri|farkli) (oda|yata)|odasin(da|a) (yat|uyu|ne zaman)|uyku tulum
baglam: bebe|cocu|aylik|tulum|oda
kaynak: AAP; NHS
Bebeğin en az ilk 6 ay anne babayla aynı odada, ama kendi yatağında uyuması önerilir; bu, ani bebek ölümü riskini azaltır. 6. aydan
sonra kendi odasına geçebilir, zorunlu değildir. Yorgan yerine uyku tulumu güvenlidir: bedenine uygun, başı içine kaymayacak
kadar dar boyunlu, kapüşonsuz ve mevsime göre ince ya da kalın seçilir. Kolları saran modeller bebek dönmeye başlayınca bırakılır.
Tulumla birlikte battaniye örtülmez.

## otizm-belirtileri
anahtar: otizm\w*|otistik|goz temasi|(ismin|adin)\w*[a-z ]{0,10}(bakmiyor|donmuyor|tepki vermiyor)|adini soyle\w*[a-z ]{0,12}bakmiyor
haric: \basi
kaynak: CDC; AAP; NHS
Erken belirtiler şunlardır: 9. aya kadar adına tepki vermemek ve göz teması kurmamak, 12. aya kadar el sallama gibi jestleri
kullanmamak, 18. aya kadar ilgisini çeken şeyi parmakla göstermemek, gülümsemeye karşılık vermemek. Tek bir belirti otizm demek
değildir, işitme sorunu da benzer görünebilir. Birkaçı varsa ya da kazandığı bir beceriyi kaybettiyse beklemeden çocuk doktoruna
gidilir; 18. ve 24. aylarda tarama önerilir. Erken destek gelişimi belirgin iyileştirir. Aşılar otizme neden olmaz.

## kekemelik
anahtar: konus\w*[a-z ]{0,10}takil|kekel|kekeme|takilarak konus
kaynak: NHS
2–5 yaş arasında, konuşma hızla gelişirken heceleri yinelemek ve takılmak sık görülür; birçok çocukta kendiliğinden geçer. Sözü
kesilmez, "yavaş konuş" denmez, cümlesi tamamlanmaz; göz teması kurup sakin ve yavaş konuşmak yardımcı olur. Kekemeliğe anne baba
neden olmaz. Birkaç aydan uzun sürüyor, artıyor, çocuk zorlanıyor ya da üzülüyorsa ya da ailede kekemelik varsa geçmesi
beklenmeden doktora ve dil-konuşma terapistine başvurulur.

## vurma-ve-isirma
anahtar: (vur|isir)(uyor|iyor|ma|dugun)|sinir koy|cocu\w*[a-z ]{0,15}disiplin|disiplin\w*[a-z ]{0,15}cocu|cocu\w* vur(mak|ulur)|tokat|ceza ver
baglam: bebe|cocu|oglu|kizi|yas
haric: basini|kafasini|kopek|kedi|esim|kocam|meme|\bemer
kaynak: AAP; NHS
Küçük çocuklar öfkelenince ya da kendini anlatamayınca vurabilir ve ısırabilir; canını yaktığını çoğu zaman anlamaz. Hemen araya
girip sakin ve kısa söylemek ("Dur, vurmak yok, acıtıyor"), önce canı yanan çocukla ilgilenmek ve ne hissettiğini söze dökmek
işe yarar. Karşılık olarak vurmak ya da ısırmak bunu öğretir. Çocuğa dayak atmak ve bağırmak önerilmez; davranışı düzeltmez,
zarar verir. Az sayıda, net ve hep aynı kurallar koymak, iyi davranışı övmek daha etkilidir. Sık ve şiddetliyse doktora danışılır.

## oruc
anahtar: \boruc|ramazan
baglam: gebe|hamile|emzir|lohusa|oruc
haric: cocu|oglu|kizi
kaynak: NHS
Gebelikte, lohusalıkta ve emzirirken oruç tutmak zorunlu değildir; dinen de sonraya bırakılabilir. Oruç tutmanın gebeliğe
etkisi kesin bilinmediği için karar vermeden önce doktora ya da ebeye danışılır. Gebelik şekeri, kansızlık, yüksek tansiyon,
ikiz gebelik ya da bebeğin gelişim geriliği varsa oruç önerilmez. Tutuluyorsa iftardan sahura kadar bol su içilir. Koyu
idrar, çok susama, baş dönmesi, sütün azalması ya da bebeğin ıslak bezinin azalması olursa oruç bozulur. Bebek hareketleri
azalırsa hemen hastaneye gidilir.

## ek-gida-cesitleri
anahtar: (tahil|pirinc|bulgur|makarna|yulaf|irmik|ekmek|tarhana|corba|ispanak|zeytinyag|tereyag|kiyma|\bet\b|tavuk|balik|peynir|kefir|cikolata|biskuvi|mercimek|avokado)\w*[a-z ]{0,25}(ver|yedir|yiyebil|yer mi|ne zaman|basla|kon(ur|ul|ma))|kavanoz mama|hazir mama kavanoz
baglam: bebe|aylik|ek gida|kavanoz
haric: hamile|gebe|emzir|emziren|alerji
kaynak: NHS; DSÖ
6. aydan itibaren iyi pişmiş kılçıksız balık, kemiksiz et ve tavuk, mercimek, pirinç, makarna, bulgur, yulaf, ekmek, sebze
ve pastörize yoğurt ile peynir verilebilir; peynirin az tuzlusu seçilir. Yemeğe tuz, şeker ve bulyon eklenmez, zeytinyağı
eklenebilir. Tarhana gibi tuzlu çorbalar, çikolata, bisküvi ve tatlı 1 yaşından önce önerilmez. Köpek balığı ve kılıç balığı cıva
nedeniyle verilmez. Kavanoz mama ara sıra kullanılabilir, evde pişen yemeğin yerini tutmaz. Yeni besinler tek tek denenir.

## gebelikte-uykusuzluk
anahtar: uykusuz|uyuyamiyor|uyku tutm|cok yorgun|surekli yorgun|halsizli
baglam: gebe|hamile
kaynak: NHS
Gebelikte, özellikle ilk 12 haftada çok yorgun hissetmek ve son aylarda uyumakta zorlanmak normaldir; bebeğe zarar vermez. Her
gün aynı saatte yatmak, akşam kafeinden kaçınmak, öğleden sonra uzun uyumamak, gündüz yürümek, ılık duş ve karnın altına
yastık koyup yan yatmak yardımcı olur. Yakınlardan yardım istemek gerekir. Uyku ilacı ve bitkisel ürün doktora sorulmadan
kullanılmaz. Umutsuzluk, isteksizlik, solukluk ya da çarpıntı varsa veya uykusuzluk bir aydan uzun sürerse doktora başvurulur.

## anne-yorgunlugu-ve-yalnizlik
anahtar: uykusuzluktan|\bbitkinim|tukendim|cok yoruldum|yalniz hissed|yalnizi?m|kimse(yle|m) (gorus|yok|konus)|yetersiz (hissed|anne)|kotu (bir )?anneyim|sikismis hissed
haric: hamileyim|gebeyim|yalniz birak|sinav|\bders|patron|proje
kaynak: NHS
Bebekle geçen ilk aylarda tükenmiş, yalnız ya da yetersiz hissetmek çok yaygındır; kötü bir anne olduğunuz anlamına gelmez.
Bebek uyurken dinlenmek, gece nöbetini eşinizle ya da bir yakınınızla paylaşmak, ev işini azaltmak ve somut yardım istemek işe
yarar. Her gün kısa bir yürüyüş ve başka annelerle konuşmak yalnızlığı azaltır. Bebek uyurken bile uyuyamıyorsanız, sürekli
yorgun ya da mutsuzsanız ve bu 2 haftadan uzun sürüyorsa doktora başvurun: doğum sonrası depresyon, kansızlık ya da tiroid sorunu
olabilir ve tedavi edilir.

## kres-ve-ayrilik
anahtar: \bkres|anaokul|ayrilik (kaygi|korku)|birakinca agli|ayrilirken agli
haric: kres ac|fiyat|ucuz|hangi kres
kaynak: AAP; NHS
Ayrılınca ağlamak 6 ay–3 yaş arasında normaldir ve çocuğun size bağlandığını gösterir; kreşe başlamak için herkese uyan tek bir yaş
yoktur. Kreşi önceden birlikte gezmek, ilk günlerde süreyi yavaş yavaş uzatmak ve sevdiği bir eşyayı yanına vermek yardımcı olur.
Vedayı kısa, sevgi dolu ve hep aynı biçimde yapın; gizlice çıkmayın, ne zaman döneceğinizi söyleyin ve sözünüzde durun. Çocuk aç ya
da uykusuzken bırakmamak iyidir. Çok yoğun sıkıntı haftalarca azalmazsa öğretmeniyle ve doktorla konuşun.

## gebelikte-bas-agrisi
anahtar: \bbas\w* (cok )?(agri|zonkl)|migren
baglam: gebe|hamile
haric: basla
uyari: Şiddetli ya da geçmeyen baş ağrısı, bulanık görme, ışık çakması ya da ani şişlik varsa hemen hastaneye gidin.
kaynak: NHS
Gebelikte baş ağrısı, özellikle ilk aylarda sık görülür; susuzluk, açlık, uykusuzluk ve stres tetikleyebilir. Bol su içmek,
öğün atlamamak, dinlenmek ve düzenli uyumak rahatlatır. İlaç almadan önce doktora ya da eczacıya danışılır; ibuprofen gibi ağrı
kesiciler doktor önermedikçe kullanılmaz. 20. haftadan sonra şiddetli ya da geçmeyen baş ağrısı, bulanık görme, ışık çakması,
kaburga altında ağrı, kusma ya da yüzde ve ellerde ani şişlik gebelik zehirlenmesi belirtisi olabilir; hemen hastaneye gidilir.

## gebelikte-bas-donmesi
anahtar: bas\w* don|goz\w* karar|bayila?c?a[kg]|sersem
baglam: gebe|hamile
kaynak: NHS
Gebelikte baş dönmesi hormon değişiklikleri yüzünden sık görülür. Yataktan ve sandalyeden yavaş kalkmak, uzun süre ayakta
durmamak, su içmek ve öğün atlamamak önler. Baş dönmesi başlayınca hemen oturulur; geçmezse yan yatılır. Sırtüstü yatarken
olursa yana dönülür. Sık sık oluyorsa kansızlık için doktora söylenir. Bayılma, düşüp karnını çarpma, çarpıntı, kanama, şiddetli
ağrı ya da bebek hareketlerinde azalma varsa hemen sağlık kuruluşuna başvurulur.

## gebelikte-varis
anahtar: varis|damar\w*[a-z ]{0,15}(cik|sis|belirgin)
baglam: gebe|hamile|dogum
kaynak: NHS
Gebelikte bacak varisleri yaygındır ve doğumdan sonra çoğunlukla hafifler. Uzun süre ayakta durmamak, bacak bacak üstüne
atmamak, fırsat buldukça ayakları yükseltmek, yürümek ve yüzmek rahatlatır. Varis çorabı varisi önlemez ama şikâyeti azaltır;
ölçüsü eczacıya ya da doktora sorulur. Tek bacakta ağrı, şişlik, kızarıklık ve sıcaklık pıhtı belirtisi olabilir; hemen
hastaneye gidilir.

## gebelikte-cilt-lekeleri
anahtar: (siyah|koyu|kahverengi) cizgi|gebelik maskesi|melazma|(yuz|cilt)\w*[a-z ]{0,20}leke|leke\w*[a-z ]{0,20}(yuz|cilt)|koyulas
baglam: gebe|hamile|gebelik
kaynak: ACOG
Gebelikte karnın ortasında koyu bir çizgi, yüzde kahverengi lekeler (gebelik maskesi) ve meme uçlarında koyulaşma normaldir;
hormonların cilt rengini artırmasından olur ve bebeğe zararı yoktur. Her gün güneş koruyucu sürmek ve şapka takmak lekelerin
artmasını önler. Çoğu doğumdan sonra kendiliğinden solar, bazılarında yıllarca sürebilir. Leke açıcı kremler gebelikte doktora
sorulmadan kullanılmaz. Şekli değişen, kanayan ya da büyüyen bir ben doktora gösterilir.

## gebelikte-gogus-degisiklikleri
anahtar: (gogus|gogs|meme)\w*[a-z ]{0,25}(sut gel|akinti|akiyor|sizi|agri|hassas|buyu)|kolostrum\w* gel
baglam: gebe|hamile
haric: emzir|yanma|mide
kaynak: NHS; ACOG
Gebelikte göğüslerin hassaslaşması, büyümesi ve ağrıması normaldir; destekleyici, telsiz bir sütyen rahatlatır. Göğüsten
sarımsı ilk süt (kolostrum) sızması da normaldir ve doğumdan haftalar önce başlayabilir; göğüs pedi kullanılabilir, sıkılmaz.
Hiç süt gelmemesi de sorun değildir, emzirememe anlamına gelmez. Meme ucundan kan gelmesi, ele gelen sert bir kitle ya da tek
göğüste kızarıklık ve ateş varsa doktora gidilir.

## asermek-ve-pika
anahtar: aser(me|iyor)|(toprak|kil|buz|kagit|kirec|tebesir|deterjan)\w*[a-z ]{0,12} (yeme|yiyor|istiyor|cani)|\bpika\b
baglam: gebe|hamile|cocu|oglu|kizi|pika|aser
kaynak: NHS
Gebelikte bazı yiyecekleri çok istemek (aşerme) hormonlara bağlıdır ve zararsızdır. Toprak, kil, buz ya da kâğıt gibi yiyecek
olmayan şeyleri yeme isteğine pika denir; gebelikte de çocuklarda da demir eksikliğinin belirtisi olabilir. Bunlar ağır metal,
parazit ve mikrop taşıyabildiği için yenmemeli, utanmadan doktora söylenmeli ve kan testi yapılmalıdır. Çocuk 2 yaşından sonra
da sürekli yiyecek olmayan şeyler yiyorsa çocuk doktoruna gösterilir.

## gebelikte-calisma-ve-agir-kaldirma
anahtar: agir (kaldir|esya|is)|(calis|ise git|mesai|ayakta dur)\w*
baglam: gebe|hamile
haric: calisir mi|kalmaya calis|spor|izin|izn
kaynak: CDC
Sorunsuz bir gebelikte çoğu kadın doğuma yaklaşana kadar çalışabilir; ne zaman bırakılacağı işe ve sağlığa göre doktorla
belirlenir. Sık ağır kaldırmak, günde 4 saatten uzun ayakta durmak, sürekli eğilmek ve gece vardiyası erken doğum ve düşük riskini
bir miktar artırabilir; azaltılması önerilir. Bir şey kaldırırken dizler bükülür, yük bedene yakın tutulur. Kimyasal madde, ışın ya
da yoğun gürültü varsa işyerine gebelik bildirilir. Kasılma, kanama ya da baş dönmesi olursa iş bırakılıp başvurulur.

## gebelikte-vejetaryen
anahtar: vejetaryen|\bvegan|et yemiyorum|et yemeden
baglam: gebe|hamile|emzir
kaynak: NHS
Vejetaryen ve vegan beslenerek sağlıklı bir gebelik geçirilebilir, ama demir, B12, iyot, D vitamini ve kalsiyum eksik
kalabilir. Mercimek, nohut, kuru fasulye, yeşil yapraklı sebze ve tam tahıl, C vitaminli besinlerle birlikte yenir. Yumurta ve
süt ürünleri yiyenler çoğunlukla yeterli B12 alır; veganlar için B12 desteği gerekir. Deniz yosunu iyodu aşırı yükseltebileceği
için sık yenmez. Hangi desteklerin gerektiği ilk kontrolde doktorla ya da diyetisyenle konuşulur.

## gebelikte-surekli-ilac
anahtar: astim|epilepsi|sara hasta|(surekli|duzenli) (kullandigim )?ilac|ilac\w* (birak|kes|devam)
baglam: gebe|hamile
haric: tiroi|depres|sivilce
uyari: Sürekli kullandığınız ilacı doktorunuza sormadan bırakmayın.
kaynak: NHS
Astım, epilepsi, tansiyon ya da başka bir hastalık için kullanılan ilaç gebe kalınca kendi başına bırakılmaz; hastalığın
kontrolden çıkması anneye ve bebeğe ilaçtan daha çok zarar verebilir. Astım spreylerinin çoğu gebelikte güvenle sürdürülür. Bazı
epilepsi ve tansiyon ilaçları ise değiştirilmelidir; bu yüzden mümkünse gebelikten önce, değilse öğrenir öğrenmez doktora gidilir.
Nöbet geçirme ya da nefes darlığında hemen 112 aranır.

## toksoplazma
anahtar: toksoplazma|toxo
uyari: Gebelikte kedi kumunu başkası temizlesin; siz yapmak zorundaysanız eldiven giyin ve sonra ellerinizi yıkayın.
kaynak: NHS; CDC
Toksoplazma, çiğ etten, yıkanmamış sebzeden ve kedi dışkısından bulaşan bir parazittir. Çoğu insanda belirti vermez ama gebelikte
ilk kez geçirilirse bebeğe zarar verebilir. Et iyice pişirilir, çiğ köfte ve kurutulmuş çiğ et yenmez, sebze ve meyve bol suyla
yıkanır, çiğ ete değen eller ve tahta yıkanır, bahçede eldiven giyilir. Kedi kumunu başkası her gün temizler. Kan testinde IgG
pozitifliği çoğunlukla eski ve koruyucu bir enfeksiyonu gösterir; sonucu ve gerekirse tedaviyi doktor değerlendirir.

## gebelikte-hepatit-b
anahtar: hepatit b\w*[a-z ]{0,25}(tasiyici|pozitif|gec)|hepatit\w*[a-z, ]{0,30}(bebe|gebe|hamile|emzir)
uyari: Taşıyıcı olduğunuzu hastaneye önceden söyleyin; bebeğe aşı ve koruyucu iğne doğumdan sonraki ilk 12 saatte yapılmalı.
kaynak: CDC
Hepatit B taşıyıcısı bir anneden bebeğe geçiş, doğumdan sonraki ilk 12 saat içinde yapılan aşı ve koruyucu iğne
(immünoglobulin) ile büyük ölçüde önlenir. Bu yüzden taşıyıcı olduğunuzu doğum yapacağınız hastaneye önceden bildirin. Bebeğin
sonraki aşıları zamanında tamamlanır ve ardından kan testiyle korunduğu doğrulanır. Aşısı yapılan bebek emzirilebilir. Virüs
miktarı yüksekse gebeliğin son aylarında ilaç gerekebilir; bunun için doktor takibi gerekir.

## b-grubu-streptokok
anahtar: streptokok|\bgbs\b|strep\b
baglam: gebe|hamile|bebe|dogum|b grubu|gbs
kaynak: ACOG; NHS
B grubu streptokok, birçok sağlıklı kadının bağırsağında ve vajinasında belirti vermeden bulunan bir bakteridir; cinsel yolla
bulaşan bir hastalık değildir. Doğumda bebeğe geçip nadiren ağır enfeksiyon yapabilir. Bazı ülkelerde 36–37. haftada sürüntü testi
yapılır. Pozitifse doğum başlayınca damardan antibiyotik verilir; önceden ilaç almak yarar sağlamaz. Doğumdan sonra bebekte ateş,
inleme, emmeme ya da aşırı uyku hali olursa hemen acile gidilir.

## amniyon-sivisi
anahtar: amniyon siv|bebe[kg]in suyu|(bebe[kg]in )?suy?u\w* (az(al\w*)?|fazla|cok|eksil\w*)\b|oligohidramnios|polihidramnios
baglam: gebe|hamile|amniyon|ultrason|hafta|dendi|dediler|dedi\b
haric: suyundan|\bic(me|iyor|er)|bebe[kg]e su
kaynak: NHS
Amniyon sıvısı (bebeğin suyu) ultrasonla ölçülür. Az olması suyun sızması, bebeğin yavaş büyümesi, böbreklerle ilgili bir sorun ya
da günün geçmesiyle ilgili olabilir; fazla olması gebelik şekeri ya da ikiz gebelikte görülebilir, çoğu zaman nedeni bulunmaz.
İkisinde de daha sık kontrol, ultrason ve NST yapılır; hafif olanlar çoğunlukla sorunsuz ilerler. Su içmek tek başına tedavi
değildir. Su gelmesi, kasılma, nefes darlığı ya da bebek hareketlerinde azalma olursa hemen hastaneye gidilir.

## kordon-dolanmasi
anahtar: kordon\w*[a-z ]{0,20}(dolan|boyn)|boyn\w*[a-z ]{0,20}kordon
uyari: Bebeğin hareketleri belirgin azalırsa beklemeden hastaneye gidin.
kaynak: genel bilgi
Göbek kordonunun bebeğin boynuna dolanması sık görülür ve çoğu bebek sorunsuz, normal yolla doğar. Bebek karında akciğeriyle nefes
almadığı için dolanma onu boğmaz; kordon jöle gibi bir dokuyla korunur. Annenin kolunu kaldırması ya da örgü örmesi kordonu
dolamaz. Ultrasonda görülmesi tek başına sezaryen nedeni değildir; doğumda bebeğin kalp atışları izlenir ve ebe dolanmayı
açar. Önemli olan hareketlerdir: belirgin azalma olursa hemen hastaneye gidilir.

## gelisme-geriligi
anahtar: gelisme geriligi|gelisim\w*[a-z ]{0,10} (geri|yavas)|geriden gel|haftasindan kucuk|bebe[kg]\w* kucuk (dedi|cikti|gorun)
baglam: gebe|hamile|ultrason|dedi|dendi|hafta
haric: yasinda|aylik|premature
kaynak: NHS
Bebeğin gebelik haftasına göre küçük ölçülmesi bazen yalnızca yapısaldır, bazen eşin yeterince çalışmamasına bağlıdır. İkisini
ayırmak için 2–3 haftada bir ultrason, kordon kan akımı ölçümü (doppler), bebeğin suyu ve NST ile izlenir. Sigarayı bırakmak en
etkili adımdır; tansiyon ve kansızlık tedavi edilir. Çok yemek bebeği büyütmez. Büyüme durursa ya da kan akımı bozulursa erken
doğum planlanabilir. Bebek hareketleri her gün izlenir; azalırsa beklemeden hastaneye gidilir.

## kisa-rahim-agzi
anahtar: rahim agz\w*[a-z ]{0,15}(kisa|acil|yetmez|dikis)|rahim dikis|serklaj|rahim\w* dikis
kaynak: NHS
Rahim ağzının kısa olması erken doğum riskini artırır. Ultrasonla izlenir; gerekirse progesteron verilir ya da rahim ağzına dikiş
(serklaj) atılır. Dikiş genellikle 12–24. haftalar arasında atılır ve 36–37. haftada, çoğunlukla uyuşturmadan alınır. Sonrasında
hafif lekelenme ve kramp olabilir. Ağır kaldırma ve cinsel ilişki için doktorun önerisine uyulur; tam yatak istirahati çoğunlukla
gerekmez. Kanama, su gelmesi, ateş ya da düzenli kasılma olursa hemen hastaneye gidilir.

## miyom-ve-pcos
anahtar: miyom|polikistik|\bpcos\b
kaynak: NHS
Miyomlar çoğunlukla gebe kalmayı engellemez; rahmin iç boşluğuna yerleşen ya da büyük olanlar güçleştirebilir. Polikistik over
sendromu (PCOS) yumurtlamayı düzensizleştirir ama tedaviyle kadınların çoğu gebe kalabilir. Fazla kilo varsa ağırlığın %5–10'unu
vermek yumurtlamayı düzeltebilir; gerekirse yumurtlama ilacı verilir. İkisinde de gebelikte daha yakın takip gerekir. Düzensiz adet
varsa 1 yıl beklenmeden kadın doğum uzmanına gidilir.

## mol-gebelik
anahtar: mol gebeli[kg]|molar gebeli[kg]|uzum gebeli[kg]
uyari: Takip bitmeden yeniden gebe kalmayın; yoğun kanama ya da nefes darlığında hemen hastaneye gidin.
kaynak: NHS
Mol gebelik, döllenmede oluşan bir hata yüzünden bebeğin yerine eş dokusunun anormal çoğalmasıdır; annenin yaptığı bir şeyden
kaynaklanmaz ve gebelik sürdürülemez. Belirtileri kanama, çok şiddetli bulantı ve rahmin beklenenden büyük olmasıdır. Rahim küçük bir
işlemle boşaltılır, ardından gebelik hormonu (hCG) normale dönene kadar düzenli ölçülür; bu süre bitmeden yeniden gebe kalınmaz.
Kadınların çoğu sonra sağlıklı bir gebelik yaşar. Yoğun kanama ya da nefes darlığında hemen hastaneye gidilir.

## nst
anahtar: \bnst\b|non ?stres
kaynak: ACOG
NST, bebeğin kalp atışlarının ve kasılmaların karna bağlanan iki kemerle izlenmesidir; ağrısızdır, bebeğe zarar vermez ve en az 20
dakika sürer. Bebek hareket edince kalp atışının hızlanması iyi işarettir. Genellikle 32. haftadan sonra, riskli gebeliklerde ya da
gün geçince yapılır. "Reaktif olmayan" sonuç çoğu zaman bebeğin uyuduğu anlamına gelir; test uzatılır ya da ultrasonla
desteklenir. Öncesinde bir şeyler yemek ve tuvalete gitmek rahatlık sağlar. NST normal olsa bile hareketler azalırsa yeniden
başvurulur.

## perine-masaji
anahtar: perine masaj|dogum\w* yirtil|yirtik\w*[a-z ]{0,15}onle
kaynak: NHS
Perine masajı, vajina girişiyle makat arasındaki bölgeyi doğuma hazırlar ve dikiş gerektiren yırtık olasılığını bir miktar
azaltır. 34. haftadan sonra, haftada 3–4 gün, 5–10 dakika yapılır: eller yıkanır, tırnaklar kısa tutulur, zeytinyağı gibi kokusuz
bir yağla başparmaklar vajinanın içine konup aşağıya ve yanlara yavaşça gerilir. Ağrı olmamalıdır. Su geldiyse, kanama, mantar ya da
başka bir enfeksiyon varsa ve plasenta aşağıdaysa yapılmaz. Emin değilseniz ebenize sorun.

## epilasyon-ve-dovme
anahtar: epilasyon|agda|lazer|\bdovme|botoks|dolgu yap
baglam: gebe|hamile|emzir
kaynak: ACOG; NHS
Gebelikte ağda, cımbız ve tıraşla tüy almak güvenlidir; cilt daha hassas olduğu için tahriş ve batık olabilir. Lazer epilasyonun
gebelikte güvenli olduğunu gösteren yeterli çalışma yoktur, doğum sonrasına bırakılması önerilir. Dövme sildirmek de ertelenir. Yeni
dövme yaptırmak kan yoluyla bulaşan hastalık riski taşır; gebelikte ve emzirirken beklemek en güvenlisidir. Botoks ve dolgu için
yeterli bilgi olmadığından bu dönemde önerilmez.

## mudahaleli-dogum
anahtar: vakum\w*|forseps|mudahaleli dogum
baglam: dogum|bebe|vakum|forseps
haric: supurge|poset|makine
kaynak: NHS
Vakum ve forseps, ıkınma uzadığında ya da bebeğin hızla doğması gerektiğinde kullanılır. Vakum başlığı bebeğin başında bir şişlik
bırakabilir, izi çoğunlukla 48 saatte kaybolur; altında morluk oluşursa haftalar sürebilir ve sarılığı artırabilir. Forsepsin yüzdeki
izi 1–2 günde solar. Annede dikiş gerekme olasılığı artar. Şişlik büyürse, bebek emmezse, çok uyursa ya da teni sararırsa hemen
doktora götürülür.

## dogumda-agri
anahtar: dogum\w*[a-z ]{0,20}(agri|nefes|suda|havuz)|suda dogum|nefes egzersiz|agrisiz dogum|evde dogum|dogum\w* evde
haric: dogumdan sonra|dogum sonra|nefes darlig|nefes al(ami|ma)
kaynak: NHS
Doğumda yavaş ve derin nefes almak, hareket etmek, masaj, ılık duş ve güvendiğiniz birinin yanınızda olması ağrıyı azaltır; epidural
en güçlü seçenektir. Kasılma gelince burundan derin alıp ağızdan uzun verin, aralarda gevşeyin. Ilık suda beklemek ağrıyı hafifletir;
suda doğum yalnızca düşük riskli gebelikte, deneyimli ekiple ve uygun merkezde yapılır, su 37,5 °C'yi geçmez. Evde doğum, acil durumda
hastaneye hızla ulaşılamıyorsa risklidir; ebe olmadan planlanmaz.

## kordon-kesilmesi-ve-kordon-kani
anahtar: kordon kani|kordon\w*[a-z ]{0,15}(ne zaman kes|gec kes|kesil)|kok hucre
haric: dus(er|tu)|dolan
kaynak: DSÖ; ACOG; AAP
Göbek kordonunun doğumdan sonra en az 1 dakika beklenip kesilmesi önerilir: bebeğe daha çok kan geçer, demir deposu artar ve
kansızlık azalır; anneye zararı yoktur. Bebeğin acil yardıma ihtiyacı varsa beklenmez. Kordon kanının özel bankada saklanması her aile
için önerilmez, çünkü çocuğun kendi kanına ihtiyaç duyma olasılığı çok düşüktür ve pahalıdır. Ailede kök hücreyle tedavi edilen bir
hastalık varsa doktorla konuşulur. Kan toplamak için kordon erken kesilmemelidir.

## yenidogan-ilk-islemler
anahtar: k vitamin|apgar|dogunca (yapilan|ne yap)|ilk muayene
kaynak: AAP; CDC
K vitamini kanın pıhtılaşması için gereklidir ve yenidoğanda çok azdır; doğumdan sonraki ilk saatlerde bacağa yapılan tek iğne, beyin
kanamasına kadar varabilen kanamaları önler. Apgar skoru doğumdan 1 ve 5 dakika sonra kalp atışı, solunum, kas gücü, refleks ve renge
verilen 0–10 arası puandır; 7 ve üzeri iyidir, 10 almak nadirdir. Düşük puan yalnızca o anda yardım gerektiğini gösterir, zekâyı ya da
geleceği göstermez.

## isitme-testi
anahtar: isitme (test|tarama)|duy(uyor|up|mu)\w*[a-z ]{0,20}(anla|test)|isitme kayb|sesle\w* (tepki verm|donm)
baglam: bebe|yenidogan|cocu|isitme
kaynak: Sağlık Bakanlığı
Yenidoğan işitme taraması her bebeğe, taburcu olmadan ve ilk 72 saat içinde yapılır; ağrısızdır ve birkaç dakika sürer. İlk testten
geçememek çoğu zaman kulaktaki sıvıya ya da huzursuzluğa bağlıdır, test ilk 1 ay içinde yinelenir. Yine geçemezse 3. aydan önce kesin
tanı konur, 6. aydan önce tedaviye başlanır; erken tedavi konuşmayı korur. Bebek yüksek sese irkilmiyor, 6. ayda sese dönmüyor ya da 9.
ayda agulamıyorsa testi geçmiş olsa bile doktora götürülür.

## karin-kaslari-ve-korse
anahtar: karin kas|karn\w*[a-z ]{0,20}(ne zaman in|inmedi|sarkt|ayril)|diastaz|\bkorse
baglam: dogum|lohusa|korse|kas
kaynak: NHS
Doğumdan sonra karnın aylarca belirgin kalması normaldir. Karın kaslarının ortadan ayrılması (diastaz) yaygındır ve çoğunlukla ilk 8
haftada kapanır. Yandan dönerek kalkmak, karnı nefes verirken içeri çekmek ve pelvik taban egzersizi yardımcı olur; ilk haftalarda mekik
ve plank yapılmaz. 8 hafta sonra göbek çevresinde iki parmaktan geniş boşluk ya da kabarma varsa doktora ve fizyoterapiste gidilir.
Korse destek verir ama kasları güçlendirmez ve karnı eritmez; sıkı ve uzun süre takılmaz.

## dogum-sonrasi-korunma
anahtar: (nasil|ne zaman) korun|dogum kontrol|korunma\w* (yontem|nasil)|\bspiral|prezervatif|korunma hap
haric: hamile kalmak ist
kaynak: NHS
Doğumdan sonra 3. haftadan itibaren, adet görmeden ve emzirirken bile gebe kalınabilir. Prezervatif hemen kullanılabilir. Spiral
doğumdan sonraki 48 saat içinde ya da 4. haftadan sonra takılabilir. Yalnızca progesteron içeren hap, iğne ve implant emzirirken
kullanılabilir. Östrojenli hap, bant ve halka emziren kadına en erken 6 hafta sonra, pıhtı riski yoksa verilir. Hangi yöntemin uygun
olduğuna aile hekimi ya da kadın doğum uzmanıyla karar verilir.

## lohusalikta-terleme-ve-kuruluk
anahtar: (gece )?terl(eme|iyor)|vajina\w* kuru|kuruluk
baglam: dogum|lohusa|emzir
haric: bebe[kg]im\w* terl
kaynak: NHS; ACOG
Doğumdan sonraki haftalarda geceleri çok terlemek, östrojen düştüğü ve vücut fazla suyu attığı için olur ve kendiliğinden geçer.
Vajinal kuruluk da özellikle emzirirken sık görülür; su bazlı kayganlaştırıcı rahatlatır, vazelin ve yağlar prezervatifi bozar. Hormonlu
krem emzirirken doktora sorulmadan kullanılmaz. Terlemeyle birlikte ateş, titreme, kötü kokulu akıntı ya da göğüste kızarıklık varsa
enfeksiyon olabilir, aynı gün doktora gidilir.

## emerken-uyuma
anahtar: (emerken|memede|biberonda)[a-z ]{0,15}uyu|uyku\w* (cok )?emmiyor|emzirmek icin uyandir
kaynak: NHS
Yenidoğanlar emerken sık sık uyuyakalır. Uyandırmak için ten tene temas, altını değiştirmek, ayağını gıdıklamak ve emme yavaşlayınca
göğsü sıkıp süt akıtmak ya da diğer göğse geçmek işe yarar. Doğum kilosuna dönene kadar 3–4 saatten uzun uyuyan bebek beslenmek için
uyandırılır. Yeterli ıslak bez ve kilo alımı iyi beslendiğini gösterir. Bebek hiç uyandırılamıyor, emmiyor, çok gevşek ya da
sarıysa hemen acile gidilir.

## anne-sutunun-rengi
anahtar: (anne )?sut\w*[a-z ]{0,15}(renk|rengi|sari|mavi|yesil|pembe|kanli|sulu)|on sut|son sut|sut\w* yagli
baglam: emzir|anne sut|on sut|son sut|gogus|sag
haric: kaka|inek|ek gida
kaynak: LLLI
Anne sütü beyaz, sarı, hafif mavi ya da saydam olabilir; hepsi normaldir. İlk günlerin sütü sarıdır. Yeşil sebze ve renkli içecekler
rengi değiştirebilir. İlk günlerde kahverengimsi süt, genişleyen damarlardan sızan az miktarda kandandır ve birkaç günde geçer. Göğüste
tek tür süt yapılır: emzirmenin başında sulu, göğüs boşaldıkça yağlı gelir; ön süt ve son süt diye ayırmaya gerek yoktur. Pembe
süt ya da birkaç günden uzun süren kan görülürse sağılan süt verilmeden doktora sorulur.

## meme-ameliyati-ve-sekli
anahtar: (gogus|meme)\w* (estet|kucult|buyut|ameliyat|protez)|silikon\w*[a-z ]{0,20}emzir|(gogus|meme)\w* (farkli|kucuk|esit degil)
baglam: emzir|sut|bebe|gogus|meme
kaynak: NHS; CDC
Göğüslerin küçük ya da farklı boyda olması süt miktarını etkilemez. Protezli göğüsle çoğunlukla emzirilebilir; silikonun bebeğe zarar
verdiği gösterilmemiştir. Kesi göğüs altından ya da koltuk altından yapıldıysa sorun beklenmez; meme ucu çevresinden yapıldıysa süt
kanalları kesilmiş olabilir. Küçültme ameliyatından sonra süt gelebilir ama yetmeyebilir. Ameliyatınızı ebenize söyleyin; bebeğin ıslak
bezi ve kilosu yakından izlenir, gerekirse mama eklenir.

## kendi-kendine-yeme
anahtar: \bblw\b|bebek liderlig|kendi kendine (ye|beslen)|(kasi[kg]|catal)\w*[a-z ]{0,20}(tut|kullan|ne zaman|kendi)|bardak\w*[a-z ]{0,20}(ic|gec|ne zaman)|ogur(me|uyor)
baglam: bebe|cocu|aylik|blw|oglu|kizi
haric: hamile|gebe|biberondan
uyari: Ses çıkaramıyor, nefes alamıyor ya da morarıyorsa bebek boğuluyordur; hemen 112'yi arayın.
kaynak: NHS; AAP
Bebek 6. aydan sonra, dik oturabiliyorsa eline alabileceği yumuşak, parmak boyunda yiyeceklerle kendi kendine yiyebilir (BLW);
kaşıkla beslemeyle birlikte de yapılabilir. Doğru hazırlanınca boğulma riski kaşıkla beslemeden fazla değildir. Öğürmek seslidir ve
normaldir; boğulmak sessizdir: ses çıkaramaz, morarır, hemen 112 aranır. Yemekte hiç yalnız bırakılmaz. Bardaktan içmeye 6. ayda
başlanabilir, akıtmayan kapaklı bardak yerine açık bardak seçilir. Kaşığı 7–9. ayda dener, dökerek öğrenir.

## gluten-ve-colyak
anahtar: gluten|colyak
uyari: Çölyak kuşkusunda doktora gitmeden gluteni kesmeyin; test yanlış çıkabilir.
kaynak: NHS
Ekmek, makarna ve irmik gibi glutenli yiyecekler 6. aydan itibaren verilebilir; geciktirmek çölyağı önlemez. Çölyak hastalığında
gluten bağırsağa zarar verir. Belirtileri kilo alamama, şiş karın, soluk, bol ve kötü kokulu kaka, sık kusma, huzursuzluk ve
kansızlıktır. Şüphe varsa gluten kesilmeden doktora gidilir; önceden kesmek kan testini yanlış çıkarır. Tanı konursa ömür boyu glutensiz
beslenilir ve çocuk normal büyür. Ailede çölyak varsa doktora söylenir.

## mama-secimi
anahtar: mama\w*[a-z ]{0,20}(degistir|hangi|marka|secim|iyi)|hangi mama|hipoalerjenik|(keci|soya)\w* mama|keci sutu mama|gaz yapmayan mama
haric: sandalye|mama hazir
baglam: bebe|mama|aylik
kaynak: NHS
Yasal olarak satılan bebek mamalarının içeriği birbirine çok benzer; bir markanın diğerinden iyi olduğu gösterilmemiştir ve marka
değiştirmek zararlı değildir. İlk 1 yıl 1 numaralı mama yeter. "Aç bebek", gaz ve reflü mamalarının yararı kanıtlanmamıştır. Soya,
laktozsuz ve hipoalerjenik mamalar yalnızca doktor önerisiyle kullanılır. Kanlı kaka, yaygın döküntü, sürekli kusma ya da kilo alamama
süt alerjisi olabilir; mama değiştirilmeden doktora gidilir. Evde yapılan mama ve bitkisel sütler ilk yıl verilmez.

## abur-cubur
anahtar: abur cubur|\bcips|\bgazoz|\bkola\b|seker\w* (cok|yiyor|istiyor)|tatli\w* (cok|istiyor)|kahvalti yapm|sut icmiyor
baglam: cocu|oglu|kizi|yas
kaynak: NHS; AAP
Çocuğa abur cubur yasaklamak yerine eve az almak, belirli zamanlarda ve küçük porsiyonda vermek daha iyi sonuç verir. Tatlı ödül ya da
susturma aracı yapılmaz. Şekerli içecek yerine su ve sade süt verilir; dişler için şekerli yiyecek öğün sonuna bırakılır. Ara öğünde
meyve, yoğurt, peynir ve ekmek sunulur. Süt içmeyen çocuk kalsiyumu yoğurt, peynir ve ayrandan alır. Kahvaltıda küçük ve basit
seçenekler yeter. Birlikte sofraya oturmak ve örnek olmak en etkili yoldur.

## salya
anahtar: salya
baglam: bebe|cocu|oglu|kizi|aylik|salya
haric: hamile|gebe|kedi|kope[kg]|ates
kaynak: genel bilgi
Bebekte salya 2–3. aylarda artar, çünkü tükürük bezleri çalışmaya başlar ve bebek yutmayı henüz tam bilmez; her salya diş çıktığı
anlamına gelmez. Çoğunlukla 15–18. aylarda azalır. Çene ve boyun yumuşakça kurulanır, ıslak önlük değiştirilir, tahriş için koruyucu
krem sürülebilir; boyuna bağlı önlükle uyutulmaz. Salyanın çok olması tek başına acil değildir; bebek yutamıyor ya da nefes almakta
zorlanıyorsa hemen 112 aranır.

## dogum-lekesi
anahtar: dogum leke|hemanjiom|cilek leke|mogol leke|leylek leke
kaynak: NHS
Ensedeki, alındaki ve göz kapağındaki düz, pembe-kırmızı lekeler çok yaygın ve zararsızdır; yüzdekiler çoğunlukla 2 yaşa kadar solar,
ensedekiler kalabilir. Çilek lekesi (hemanjiom) bunlardan farklıdır: kabarık ve parlak kırmızıdır, ilk 6–12 ay büyür, sonra küçülür ve çoğu
7 yaşa kadar kaybolur. Sırttaki mavi-gri Moğol lekeleri morluk değildir, zararsızdır ve yıllar içinde solar. Lekeler annenin yediği ya da
dokunduğu bir şeyden olmaz. Göze, buruna, ağza ya da makata yakın, hızla büyüyen, kanayan ya da yara olan leke doktora gösterilir.

## horlama-ve-geniz-eti
anahtar: horl(ama|uyor)|geniz eti|bademci[kg]\w* (buyu|ameliyat|alin)|agzi acik uyu
baglam: bebe|cocu|oglu|kizi|geniz|bademci
haric: hamileyim|gebeyim|kocam|esim
kaynak: genel bilgi
Soğuk algınlığında horlamak ya da yenidoğanın burnundan hırıltılı ses çıkması çoğunlukla geçicidir. Her gece horlama, ağzı açık uyuma,
uykuda nefesin durup kesilmesi, terleme ve gündüz huzursuzluk geniz eti ya da bademcik büyüklüğüne bağlı uyku apnesi olabilir;
kulak burun boğaz uzmanına gidilir. Uyurken kısa bir video çekmek doktora yardımcı olur. Büyük bademcik tek başına ameliyat nedeni
değildir. Uyanıkken de nefes almakta zorlanma ya da morarma varsa hemen 112 aranır.

## bebek-masaji
anahtar: masaj
baglam: bebe|yenidogan
haric: hamile|gebe|perine|gogus|meme|kalp
kaynak: NHS
Bebek masajı bağı güçlendirir, gazı ve huzursuzluğu hafifletebilir. Sıcak bir odada, bebek tok ama yeni beslenmemişken ve sakinken
yapılır. Eller ısıtılır, ayçiçeği gibi kokusuz bitkisel yağ önce küçük bir yerde denenir; uçucu yağlar kullanılmaz. Bacaklar ve
kollar yukarıdan aşağıya, karın saat yönünde yavaşça okşanır. Bebek başını çevirir ya da ağlarsa bırakılır. Ateşli, hasta ya da yeni aşı
olmuş bebeğe yapılmaz, aşı yerine bastırılmaz. Kayganlaşan bebek kucağa dikkatle alınır.

## ne-zaman-doktora
anahtar: (doktora|acile|hastaneye) ne zaman (git|gotur|basvur)|ne zaman (doktora|acile) (git|gotur)|hangi durum\w* (doktor|acil)|tehlike belirti
baglam: bebe|cocu|oglu|kizi|yenidogan
haric: hamile|gebe|oksuruk|ishal|kasinti
uyari: 3 aydan küçük bebekte 38 °C ve üzeri ateş varsa beklemeden doktora ya da acile gidin.
kaynak: NHS
Hemen 112 aranır: nefes almakta zorlanma, morarma ya da çok solukluk, uyandırılamama, gevşeklik, nöbet, bastırınca solmayan döküntü,
durmayan kanama. Aynı gün doktora gidilir: 3 aydan küçükte 38 °C, 3–6 aylıkta 39 °C ve üzeri ateş, beslenmenin yarıya inmesi, 12 saat
ıslak bez olmaması, sürekli ya da yeşil kusma, kanlı kaka, tiz ve durdurulamayan ağlama, alışılmadık uyku hali. Tek bir belirti yeter;
belirti olmasa da çocuğunuz size "her zamanki gibi değil" geliyorsa içgüdünüze güvenip başvurun.

## bogaz-agrisi
anahtar: bogaz\w*[a-z ]{0,10} (agri|sis|kizar|iltihap)|bademcik iltihab|tonsil|yutkun
baglam: cocu|oglu|kizi|bebe|yas|bademcik
haric: hamileyim|gebeyim
kaynak: NHS
Çocukta boğaz ağrısı çoğunlukla virüslere bağlıdır ve yaklaşık 1 haftada geçer; antibiyotik gerekmez. Ilık ya da soğuk içecek, yumuşak
yiyecek ve dinlenme rahatlatır; 1 yaşından büyükse bir miktar bal verilebilir. Bademcikte beyaz iltihap, 5 günden uzun ateş, boyunda
büyük şişlik, yaygın döküntü ya da ağrıdan hiç içememe varsa doktora gidilir. Yutamadığı için salyasının akması, sesinin boğuklaşması
ya da nefes almakta zorlanması acildir, 112 aranır.

## bronsiolit
anahtar: bronsi?yolit|bronsiolit|hirilti|hisilti|rsv\b
baglam: bebe|cocu|oglu|kizi|bron|rsv
haric: hamile|gebe|kedi|kope[kg]
kaynak: NHS
Bronşiolit, 2 yaşından küçüklerde virüslerin yaptığı bir akciğer enfeksiyonudur: burun akıntısıyla başlar, öksürük ve hırıltı eklenir.
Çoğu bebek 2 haftada evde iyileşir, öksürük 4 haftayı bulabilir. Burnu açmak, az az ve sık beslemek ve dumandan korumak yeter;
antibiyotik işe yaramaz. Bebek her zamankinin yarısı kadar emiyorsa, ıslak bezi azaldıysa ya da çok halsizse aynı gün doktora gidilir. Hızlı ve
zorlanarak soluma, göğsün içe çekilmesi, solunumun duraklaması ya da morarmada hemen 112 aranır.

## krup
anahtar: \bkrup|havla(r|ma|yan)\w*[a-z ]{0,10}(gibi|oksur)|kopek gibi oksur
uyari: Dinlenirken de nefesi sesliyse, göğsü içe çekiliyorsa ya da morarıyorsa hemen 112'yi arayın.
kaynak: NHS
Krup, virüslerin ses telleri çevresini şişirmesiyle olur; havlar gibi öksürük, ses kısıklığı ve nefes alırken kaba bir ses yapar, geceleri
artar. Çocuk sakin tutulur ve dik oturtulur, çünkü ağlamak nefesi zorlaştırır; serin hava ve az az su rahatlatabilir. Sıcak su buharı
işe yaramaz ve yakabilir, öksürük şurubu verilmez. Belirtiler başlayınca doktora gösterilir. Dinlenirken bile ses geliyorsa, göğsü içe
çekiliyorsa, salyasını yutamıyorsa, morarıyor ya da çok halsizse hemen 112 aranır.

## zaturre
anahtar: zat?urre|pnomoni|akciger enfeksiyon
uyari: Zatürre şüphesinde aynı gün doktora gidin; göğsü içe çekiliyor, inliyor ya da morarıyorsa 112'yi arayın.
kaynak: DSÖ; AAP
Zatürre akciğer enfeksiyonudur. Çocukta ateş, öksürük, hızlı soluma, iştahsızlık ve halsizlik yapar; bazen karın ağrısıyla başlar. 1–5
yaşta sakinken dakikada 40 ve üzeri soluma hızlı sayılır. Şüphe varsa aynı gün doktora gidilir; bakteriye bağlıysa antibiyotik verilir ve
önerilen süre tamamlanır. Tedavi başladıktan 2 gün sonra ateş düşmezse yeniden başvurulur. Göğsün içe çekilmesi, inleme, morarma, su
içememe ya da uykuya eğilimde hemen 112 aranır. Aşılar zatürrenin önemli nedenlerinden korur.

## bogmaca
anahtar: bogmaca
haric: \basi
uyari: 6 aydan küçük bebekte boğmaca şüphesinde hemen hastaneye gidin; nefesi durur ya da morarırsa 112'yi arayın.
kaynak: NHS
Boğmaca, ardı ardına gelen öksürük nöbetleri yapar; nöbetin sonunda ötme sesi, kusma ya da morarma olabilir ve haftalarca sürer. 6 aydan
küçük bebeklerde çok tehlikelidir: ötme sesi olmayabilir, tek belirti nefesin kısa süre durması olabilir. 6 aydan küçük bebekte şüphe
varsa hemen hastaneye gidilir; nefes durur ya da morarırsa 112 aranır. Erken başlanan antibiyotik bulaşmayı azaltır. Bebeği en iyi, annenin
gebelikte olduğu aşı ve bebeğin kendi aşılarının zamanında yapılması korur.

## kabakulak
anahtar: kabakula[kg]
haric: \basi
kaynak: NHS
Kabakulak, kulak altındaki tükürük bezlerini şişiren bir virüs hastalığıdır; ateş, baş ağrısı ve çiğnerken ağrı yapar, şişlik bir ya
da iki yanda olabilir. Özel tedavisi yoktur, 1–2 haftada geçer; bol sıvı ve yumuşak yiyecek verilir, ekşi yiyecek ağrıyı artırır.
Şişlik başladıktan sonra 5 gün okula gönderilmez. KKK aşısı korur. Şiddetli baş ağrısı, ense sertliği, sürekli kusma ve uykuya eğilimde
112 aranır; testiste ya da karında ağrı olursa aynı gün doktora gidilir.

## kizil
anahtar: \bkizil (hastali|oldu|dokuntu|nedir|bulas)
baglam: cocu|oglu|kizi|bebe|hastali|okul|nedir
haric: sac|renk|\bkizilay
kaynak: NHS
Kızıl, boğazdaki bir bakterinin yaptığı bulaşıcı hastalıktır. Ateş ve boğaz ağrısından 1–2 gün sonra zımpara gibi pürüzlü, pembe-kırmızı
bir döküntü çıkar; dil önce beyazlaşır, sonra çilek gibi kızarır. Doktora gidilir ve antibiyotikle tedavi edilir; iyileşse de verilen
süre tamamlanır, çünkü kalp ve böbrek sorunlarını önler. İlk antibiyotikten 24 saat sonra okula dönebilir. Tedaviye rağmen kötüleşirse,
su içemezse ya da nefes almakta zorlanırsa hemen acile gidilir.

## besinci-hastalik
anahtar: besinci hastali|5\.? hastali|tokat (yemis|atilmis) gibi|parvovirus
uyari: Gebeyseniz ve bu hastalığı geçiren biriyle temas ettiyseniz belirti beklemeden doktorunuzu arayın.
kaynak: NHS
Beşinci hastalık hafif ateş ve nezleyle başlar; birkaç gün sonra yanaklar tokat yemiş gibi kızarır, gövdede ve kollarda dantel gibi bir
döküntü çıkar. Çoğunlukla kendiliğinden geçer; döküntü güneşte ve sıcakta haftalarca yeniden belirebilir. Döküntü çıkınca bulaşma
bitmiş sayılır, okula gidebilir. Gebeler, kan hastalığı ya da bağışıklık sorunu olanlar temas ettiyse belirti beklemeden doktora
başvurur; gebelikte bebek nadiren etkilenir ama kan testi ve takip gerekir.

## uyuz
anahtar: \buyuz
haric: kope[kg]|kedi
uyari: Kaşıntısı olmasa bile evdeki herkes aynı gün tedavi edilmelidir.
kaynak: NHS
Uyuz, derinin altına giren küçük bir akarın yaptığı, geceleri artan şiddetli kaşıntıdır; parmak araları, bilek, bel ve bebeklerde avuç
içi ve ayak tabanında kabarcıklar görülür. Kirlilikle ilgisi yoktur, uzun ten temasıyla bulaşır. Doktorun verdiği ilaç, kaşıntısı
olmasa bile evdeki herkese aynı gün uygulanır ve 1 hafta sonra yinelenir. Çarşaf, havlu ve giysiler 60 °C'de yıkanır, yıkanamayanlar 3 gün
kapalı torbada bekletilir. Kaşıntı tedaviden sonra 2–4 hafta sürebilir. Bebek ve gebede ilacı mutlaka doktor seçer.

## ucuk-ve-opme
anahtar: \bucu[kg]|bebe\w*[a-z ]{0,15}op(mek|meyin|ulur|sun|tu|uyor)|op(mek|ulur)\w*[a-z ]{0,15}bebe
haric: hamile kal
uyari: Uçuğu olan kimse bebeği öpmemeli; küçük bebekte ateş ya da su dolu kabarcık görülürse hemen acile gidin.
kaynak: NHS
Uçuk virüsü yetişkinde önemsizdir ama yenidoğanda ölümcül olabilir; risk ilk 4–6 haftada en yüksektir. Uçuğu olan ya da yeni geçirmiş
kimse bebeği öpmez, uçuğa dokununca ellerini yıkar; uçuk tamamen kuruyana kadar bulaşır. Ziyaretçilerden bebeği yüzünden ve elinden
öpmemelerini istemek hakkınızdır. Emziren annenin göğsünde uçuk varsa o göğüsten emzirilmez. Küçük bebekte ateş, emmeme, huzursuzluk ya
da ciltte, gözde, ağızda su dolu kabarcık görülürse hemen acile gidilir.

## cocukta-idrar-yolu
anahtar: idrar\w*[a-z ]{0,12}(yan|enfeksiyon|koku|kanli|turuncu|yolu|bulanik)|cis\w*[a-z ]{0,12}(yan|koku|kanli|turuncu)|bez\w*[a-z ]{0,15}(turuncu|pembe leke)
baglam: bebe|cocu|oglu|kizi|yenidogan
haric: hamileyim|gebeyim|gebelikte|hamilelikte
uyari: İdrar yolu enfeksiyonu şüphesinde aynı gün doktora gidin; 3 aydan küçük bebekte ateş acildir.
kaynak: NHS
Bebekte idrar yolu enfeksiyonu yalnızca nedeni bulunamayan ateş, huzursuzluk, emmeme, kusma ya da kötü kokulu idrarla belli olabilir;
büyük çocukta yanma, sık idrar ve altına kaçırma görülür. Şüphe varsa aynı gün doktora gidilir, idrar testi yapılır ve antibiyotik
verilir. 3 aydan küçükte ateş acildir. İlk günlerde bezde görülen turuncu-pembe leke çoğunlukla idrardaki kristallerdendir ve daha sık
emzirince kaybolur; sürerse ya da ıslak bez azsa doktora gösterilir. Kız çocuk önden arkaya silinir, kabızlık önlenir.

## burun-kanamasi
anahtar: burn?u\w*[a-z ]{0,15}kan(iyor|adi|ama)|burun kana
uyari: Başı geriye atmayın; dik oturup öne eğilin ve burnun yumuşak ucunu bırakmadan sıkın.
kaynak: NHS
Burun kanaması çocuklarda da gebelikte de yaygındır ve çoğunlukla önemsizdir. Dik oturup hafifçe öne eğilin, burnun yumuşak ucunu 10–15
dakika hiç bırakmadan sıkın, ağızdan nefes alın ve ağıza gelen kanı tükürün. Baş geriye atılmaz, buruna pamuk sokulmaz. Sonrasında bir
gün sümkürmemek ve sıcak içecekten kaçınmak iyidir. 2 yaşından küçükte olursa, sık yineliyorsa ya da başa darbeden sonraysa doktora
gidilir. 20–30 dakikada durmazsa, çok kan gelirse ya da bayılma olursa acile gidilir.

## ari-sokmasi
anahtar: \bari\w* sok|esek arisi|\bari igne
haric: kovan|\bbal
kaynak: NHS
Arı sokunca iğne ciltte kaldıysa tırnakla ya da bir kartla yandan kazınarak hemen çıkarılır; cımbızla sıkılmaz. Bölge sabunla yıkanır,
beze sarılı buz 10 dakika uygulanır, kol ya da bacak yükseltilir. Ağrı, kızarıklık ve şişlik birkaç gün sürebilir. Diş macunu, çamur ve
sirke sürülmez. Dudak, dil ya da yüzde şişme, nefes darlığı, yaygın döküntü, kusma ya da bayılma ağır alerjidir: hemen 112 aranır, varsa
adrenalin kalemi uygulanır. Ağız içinden sokma da acildir.

## dis-bakimi
anahtar: dis\w*[a-z ]{0,15}(fircala|curu[kgy]|macun|hekim|doktor)|florur|dis fircasi
baglam: bebe|cocu|oglu|kizi|sut dis|yas|macun|florur|fircala
haric: hamile|gebe|marka
kaynak: NHS; AAP
Diş fırçalamaya ilk diş çıkınca başlanır: günde 2 kez, biri yatmadan önce, florürlü macunla. 3 yaşına kadar pirinç tanesi, 3–6 yaşta
bezelye kadar macun yeter; bu miktarda florür güvenlidir ve çürüğü önler. Tükürtülür ama ağız çalkalatılmaz. 7 yaşına kadar siz
fırçalar ya da denetlersiniz. Biberonla ya da emzik tatlandırarak uyutmak ve sık şekerli içecek çürük yapar. İlk diş hekimi ziyareti
1 yaşında yapılır. Dişte beyaz ya da kahverengi leke
çürük başlangıcı olabilir; süt dişi de olsa beklemeden diş hekimine gidilir.

## dis-yaralanmasi
anahtar: dis\w*[a-z ]{0,10}(kiril|cik(ti|mis)[a-z ]{0,10}(dus|carp)|yerinden|salla)|(dus|carp)\w*[a-z, ]{0,20}dis\w*[a-z ]{0,10}(kiril|cik|salla)
baglam: cocu|oglu|kizi|bebe
haric: sut dis\w* ne zaman
uyari: Yerinden çıkan süt dişini yerine takmayın; kalıcı dişi sütün içinde, 30–60 dakika içinde diş hekimine götürün.
kaynak: NHS
Düşünce dişi kırılan, sallanan ya da çıkan çocuk aynı gün diş hekimine götürülür. Önce kanayan yere temiz bezle bastırılır ve dışarıdan
soğuk uygulanır. Çıkan süt dişi yerine takılmaz; alttaki kalıcı dişe zarar verebilir. Çıkan kalıcı diş kökünden tutulmaz, sütün içine
konur ve 30–60 dakika içinde diş hekimine yetiştirilir. Süt dişi mi kalıcı mı bilinmiyorsa sütte götürülür. Kırılan parça da saklanır.
Diş bulunamıyor ve çocuk öksürüyorsa ya da düştükten sonra kusuyor, uykuya eğilim gösteriyorsa acile gidilir.

## titreme-ve-refleksler
anahtar: titr(iyor|eme)|\bmoro|irkil(iyor|me|ip)|refleks|sicr(ayarak|iyor|ama)|uykuda (atma|sicr)
baglam: bebe|yenidogan|moro|aylik
haric: hamileyim|gebeyim|soguk su
uyari: Tutunca durmayan ya da art arda gelen kasılma, gözlerin kayması veya dalma nöbet olabilir; hemen 112'yi arayın.
kaynak: AAP
Yenidoğanın ağlarken çenesinin ve ellerinin titremesi, sesle irkilip kollarını açması (Moro refleksi) ve uykuda sıçraması normaldir. Titreme
1–2 ayda, irkilme refleksi 2–4 ayda kaybolur. Zararsız titreme eli tutunca ya da emzirince durur. Tutunca durmayan, 10 saniyeden uzun
süren, uyanıkken yineleyen kasılmalar, gözlerin bir yana kayması, dalma ya da ağız şapırdatma nöbet olabilir: hemen 112 aranır,
mümkünse videoya çekilir. Sakinken sürekli titreyen bebek aynı gün doktora götürülür.

## bebek-ne-gorur
anahtar: (ne zaman|kac aylik\w*)[a-z ]{0,25}(gor(ur|uyor|meye)|renk\w* (gor|ayirt)|tani(r|yor))|gorme\w* gelis|goz muayene|gozluk\w* (gerek|ne zaman|tak)
baglam: bebe|yenidogan|cocu|aylik
haric: adet|hareket
kaynak: AAP; NHS
Yenidoğan en iyi 20–30 cm uzağı, yani emerken sizin yüzünüzü görür; sesinizi ve kokunuzu ilk günlerden tanır. 2–3. ayda nesneleri
gözüyle izler, 4. ayda renkleri iyi ayırt eder. Gözlerin ilk aylarda ara sıra kayması normaldir; 4. aydan sonra sürüyorsa ya da hep
kayıksa göz doktoruna gidilir. Göz bebeğinde ya da fotoğrafta beyaz parlama, 3. ayda hiç izlememe ve sürekli sulanma da doktora
gösterilir. Televizyona çok yaklaşma ve gözünü kısma görme kusuru belirtisi olabilir.

## bas-vurma-ve-sallanma
anahtar: (bas|kafa)\w*[a-z ]{0,15}(duvar|besi[kg]|yere|yata[kg])\w*[a-z ]{0,10}vur|bas\w* (surekli )?salli|kendini salli|one arkaya sallan
baglam: bebe|cocu|oglu|kizi
haric: carpti|yataktan|dustu|kustu
kaynak: NHS
Bazı bebekler 6. aydan sonra uykuya dalarken ya da öfkelenince başını hafifçe vurur ya da sallanır; kendini yatıştırma yoludur,
çoğunlukla 3–5 yaşa kadar geçer ve beyne zarar vermez. Yatağı sağlamlaştırmak, sakin bir uyku rutini ve gündüz bol hareket yardımcı
olur; yastık konmaz, azarlanmaz. 3 yaşından sonra sürüyorsa, kendini yaralıyorsa, az göz teması kuruyor ya da geç konuşuyorsa doktora gidilir. Birden
başlayan, art arda öne kapanma biçimindeki kasılmalar farklıdır; aynı gün doktora götürülür.

## antibiyotik
anahtar: antibiyoti[kg]
baglam: bebe|cocu|oglu|kizi|yas|antibiyoti
haric: makale|odev|tez\b|hamile|gebe|emzir|\bkac\b
kaynak: AAP
Antibiyotik yalnızca bakterilere etki eder; soğuk algınlığı, grip ve çoğu boğaz ağrısı virüse bağlı olduğundan işe yaramaz. Yalnızca doktor
yazınca, söylenen biçimde ve süre boyunca kullanılır; çocuk iyileşti diye erken kesilmez, artan ilaç saklanıp başka zaman ya da başka
çocuğa verilmez. İshal, bulantı ve hafif pişik sık yan etkilerdir. Gereksiz kullanım, bakterileri dirençli yapar. Kurdeşen, yüzde
şişme ya da nefes darlığı olursa ilaç verilmez ve hemen 112 aranır.

## ates-bakimi
anahtar: ates\w*[a-z ]{0,30}(dus(ur|er|mesi)|ilik (dus|su)|sirke|kolonya|dus yap|soy|giydir|olc)|sirkeli su|termometre|derece hangi|atesli cocu
haric: hamile|gebe|havale|ilac\w* (doz|kac)|\bkac ml
uyari: Çocuğa aspirin vermeyin; ateşli çocuğun cildine kolonya, sirke ya da alkol sürmeyin.
kaynak: NHS
Ateş koltuk altından dijital termometreyle ölçülür; alın ölçümü güvenilir değildir. Ateşli çocuğa bol sıvı verilir, ince giydirilir, oda
serin tutulur. Soğuk su, sirke, kolonya ve alkol sürülmez: titretir, zehirleyebilir; ılık suyla silmek de önerilmez. Ateş düşürücünün
amacı rakamı değil huzursuzluğu azaltmaktır; hangisinin ve ne kadar verileceği doktora ya da eczacıya sorulur, aspirin verilmez. 3
aydan küçükte 38 °C ve üzeri, 5 günü bulan ateş, ense sertliği, bastırınca solmayan döküntü ya da uykuya eğilimde hemen başvurulur.

## kalpte-ufurum
anahtar: ufurum
uyari: Emerken terleme, çabuk yorulma, kilo alamama ya da hızlı soluma varsa aynı gün doktora gidin; morarmada 112'yi arayın.
kaynak: NHS
Üfürüm, kanın kalpten geçerken çıkardığı fazladan sestir. Bebek ve çocuklarda çok yaygındır ve çoğu masumdur: kalp sağlamdır, ateşliyken
daha belirgin duyulur, tedavi ve kısıtlama gerekmez. Doktor gerekli görürse kalp ultrasonu (eko) ister. Emerken terleme ve çabuk
yorulma, kilo alamama, hızlı soluma, morarma, büyük çocukta bayılma ya da göğüs ağrısı kalp hastalığı belirtisi olabilir; aynı gün
doktora gidilir. Dudaklarda morarma ve nefes almakta zorlanmada hemen 112 aranır.

## cocukta-karin-agrisi
anahtar: (karn|karin)\w*[a-z ]{0,12}agri|mide\w* agri|apandisit
baglam: cocu|oglu|kizi|bebe|yas|apandisit
haric: hamileyim|gebeyim|gebelikte|hamilelikte|adet
uyari: Sağ alta yerleşen, giderek artan ağrı apandisit olabilir; hemen hastaneye gidin.
kaynak: NHS
Çocuklarda karın ağrısı çoğunlukla kabızlık, gaz, mide enfeksiyonu ya da kaygıdandır ve kendiliğinden geçer. Dinlendirmek, az az su vermek
ve tuvalete oturtmak yardımcı olur; nedeni anlaşılmadan ağrı kesici ve müshil verilmez. Göbekten başlayıp sağ alta yerleşen, giderek artan,
yürürken ya da zıplarken şiddetlenen ağrı apandisit olabilir: hemen hastaneye gidilir. Yeşil ya da kanlı kusma, kanlı kaka, sert ve şiş
karın, testiste ağrı ya da çok halsizlik de acildir. Sık yineliyorsa doktora gösterilir.

## bacak-egriligi
anahtar: baca[kg]\w*[a-z ]{0,10}(egri|carpik|yay)|(o|x) bacak
haric: yuruyemiyor
kaynak: AAP; NHS
Bebeklerin bacaklarının dışa doğru yay gibi görünmesi 2–3 yaşa kadar normaldir. Ardından dizler içe yaklaşır (X bacak) ve 7–8 yaşa kadar
kendiliğinden düzelir. Kundaklamak, bacakları bağlamak, özel ayakkabı ve egzersiz düzeltmez; sıkı kundak kalçaya zarar verir. D vitamini
desteği düzenli verilir, çünkü eksikliği de eğrilik yapar. 3 yaşından sonra süren yay bacak, 8 yaşından sonra süren X bacak, yalnızca
bir bacakta olan ya da artan eğrilik, ağrı ve topallama varsa doktora gidilir.

## dehb
anahtar: hiperaktiv|\bdehb|dikkat eksikli|(cok|asiri) hareketli|dikkatini (topla|ver)|yerinde duram
baglam: cocu|oglu|kizi|yas|dehb|hiperaktiv
haric: hamileyim|gebeyim|bebe[kg]im karn
kaynak: NHS
5 yaşından küçük çocukların çoğu hareketli, sabırsız ve kısa dikkatlidir; bu, dikkat eksikliği ve hiperaktivite bozukluğu (DEHB) demek
değildir. DEHB'de belirtiler yaşıtlarından belirgin fazladır, en az 6 ay sürer, hem evde hem okulda görülür ve günlük yaşamı bozar. Tanı
bir testle değil, uzman değerlendirmesiyle konur. Düzenli uyku, her gün açık havada hareket, kısa ve tek adımlı yönergeler ve az ekran
yardımcı olur. Küçük çocukta ilk yaklaşım anne baba eğitimidir. Tehlike duygusu hiç yoksa ya da konuşması geriyse beklenmeden
başvurulur.

## cinsel-merak
anahtar: cinsel organ|cinselli[kg]|bebek(ler)? nasil oluyor|pipi\w*|mahrem|kendi bedenine dokun|masturbasyon
baglam: cocu|oglu|kizi|yas
haric: sunnet|yara|kizar|sis
kaynak: AAP
Küçük çocuğun cinsel organına dokunması ve bedenleri merak etmesi normaldir; cinsel bir anlam taşımaz ve istismar belirtisi sayılmaz.
Kızmadan, utandırmadan "bu özel bir yerdir, yalnızken" denip dikkati başka yöne çekilir. Organların doğru adları öğretilir, sorulara
kısa ve yaşına uygun cevap verilir. Bedeninin kendisine ait olduğu, kimsenin özel yerlerine dokunamayacağı ve bunu size
söyleyebileceği anlatılır. Yetişkin davranışı taklidi, zorlama, sürekli yineleme, ağrı ya da korku varsa çocuk doktoruna ya da ALO 183'e
başvurulur.

## olum-ve-ayriligi-anlatmak
anahtar: olum\w*[a-z ]{0,20}(anlat|soyle|acikla)|(dede|anneanne|babaanne|buyukanne)\w* (oldu\b|vefat)|vefat|bosan(ma|iyoruz|dik)|esim\w* ayril
baglam: cocu|oglu|kizi|anlat
kaynak: AAP
Ölüm çocuğa kısa, dürüst ve açık sözcüklerle anlatılır; örneğin "Deden öldü, bedeni artık çalışmıyor ve geri gelmeyecek" denebilir. "Uyudu" ya da "yolculuğa
çıktı" demek korkutur ve kafasını karıştırır. Boşanmada mümkünse birlikte, ayrıntıya ve suçlamaya girmeden, ikinizin de onu sevmeye
devam edeceği söylenir. İkisinde de "senin yüzünden olmadı" açıkça ve sık yinelenir. Aynı soruyu defalarca sorması normaldir. Günlük
düzen korunur, onun önünde tartışılmaz. Uyku, yemek ve oyun haftalarca bozuksa çocuk doktoruna ya da psikoloğa danışılır.

## korkular
anahtar: karanlik\w*[a-z ]{0,10}kork|(canavar|gok gurultu|yalniz yat|doktordan|kopekten|sesten)\w*[a-z ]{0,15}kork|kork(uyor|usu)\w*
baglam: cocu|oglu|kizi|yas
haric: sunnet|hamileyim|gebeyim|zarar|esim|kocam
kaynak: AAP; NHS
Karanlık, canavar, köpek ya da gürültü korkusu küçük çocukta normaldir ve zamanla geçer. Alay edilmez, zorlanmaz; "korktuğunu anlıyorum,
buradayım" denir. Kısa ve hep aynı bir yatma rutini, koridorda loş ışık ve sevdiği bir oyuncak yardımcı olur. Korktuğu şeye küçük
adımlarla, birlikte yaklaşılır ve cesareti övülür. Yatmadan önce korkutucu görüntü izletilmez, "öcü gelir" diye korkutulmaz. Korku
uykusunu, kreşini ya da oyununu haftalarca engelliyorsa çocuk doktoruna danışılır.

## oyun-ve-oyuncak
anahtar: oyuncak\w*[a-z ]{0,20}(sec|al(mali|ayim)|uygun|hangi)|hangi oyunca|(hangi|ne|nasil) oyun\w*|oyun oyna|vakit gecir|etkinlik
baglam: bebe|cocu|oglu|kizi|aylik|oyuncak
haric: bilgisayar oyun|telefon oyun|oynamiyor|ucuz|marka|kopek|kedi
kaynak: AAP
En iyi oyuncak sizsiniz: konuşmak, şarkı söylemek, kitap bakmak ve yüz yüze oynamak gelişimi en çok destekler. İlk aylarda
çıngırak, ayna ve yüzüstü zaman; 6–12 ayda ce-ee, kutuya koyup çıkarma ve tencere-kaşık; 1–3 yaşta blok, top, basit yapboz ve
-mış gibi oyunları uygundur. Işıklı, sesli ve pahalı oyuncak gerekmez, konuşmayı azaltabilir. Yaş etiketi okunur; küçük parça,
düğme pil, mıknatıs ve uzun ip bulunmaz. Çocuğun ilgisi izlenir, yorulunca bırakılır.

## paylasma
anahtar: paylas(mi|ma|mayi)|oyuncagini verm|arkadas\w* oynam
baglam: cocu|oglu|kizi|yas
haric: sosyal medya|fotograf|foto|yata[kg]
kaynak: AAP
3 yaşından küçük bir çocuğun paylaşmaması bencillik değildir; başkasının ne istediğini anlamaya ve sıra beklemeye yaklaşık 3 yaşında
başlar, o zaman bile her zaman beceremez. Elinden zorla almak işe yaramaz. "Önce sen, sonra o" diye sıra öğretmek, süre tutmak, takas
önermek ve paylaşınca övmek yardımcı olur. Çok sevdiği oyuncak misafir gelmeden kaldırılabilir. Siz paylaşırken görmesi en iyi
derstir. Küçük çocukların yan yana ama ayrı oynaması da normaldir.

## gebelikte-agiz-tadi-ve-tukuruk
anahtar: (metal|metalik|demir|pas)\w* (bir )?tad|tukuru[kg]|agz\w*[a-z ]{0,15}(tat|tad)\b
baglam: gebe|hamile
kaynak: genel bilgi
Gebelikte ağızda metalik tat ve tükürük artışı, özellikle ilk 3 ayda bulantıyla birlikte sık görülür; hormonlardandır, bebeğe zararı yoktur
ve çoğunlukla 14. haftadan sonra azalır. Sık sık su yudumlamak, ağzı karbonatlı suyla çalkalamak, şekersiz sakız çiğnemek ve az az, sık
yemek rahatlatabilir. Tükürük yutulabilir. Kusma yüzünden su bile içilemiyorsa, idrar çok azaldıysa ya da kilo kaybı varsa aynı gün doktora
gidilir.

## gebelikte-unutkanlik
anahtar: unutkan|unutuyorum|dikkat\w* daginik|odaklanam
baglam: gebe|hamile|dogum|lohusa
kaynak: genel bilgi
Gebelikte ve doğumdan sonra unutkanlık ve dalgınlık yaygındır; uykusuzluk, hormonlar ve zihnin meşguliyeti etkilidir, kalıcı değildir ve
zekâyı etkilemez. Liste tutmak, telefona hatırlatıcı kurmak, fırsat buldukça uyumak ve işleri paylaşmak yardımcı olur. Unutkanlıkla birlikte
sürekli üzüntü, ilgisizlik ya da yoğun kaygı varsa depresyon olabilir; aşırı yorgunluk ve üşüme kansızlık ya da tiroid sorununa bağlı
olabilir: doktora söylenir.

## gebelikte-araba-ve-ayakkabi
anahtar: topuklu|araba (kullan|sur)|arac (kullan|sur)|direksiyon
baglam: gebe|hamile
haric: bebe[kg]im
kaynak: genel bilgi
Gebelikte araba kullanılabilir; baş dönmesi, bulantı ya da çok uykusuzluk varsa kullanılmaz. Uzun yolda en az 2 saatte bir mola verip yürünür,
direksiyonla karın arasında boşluk bırakılır. Emniyet kemerinin alt bandı karnın altından, üst bandı göğüslerin arasından geçirilir. Yüksek
topuk, karın büyüdükçe dengeyi bozar ve bel ağrısını artırır; alçak, geniş tabanlı ve kaymayan ayakkabı daha uygundur. Kaza geçirildiyse ağrı
olmasa bile hastaneye gidilir.

## gebelikte-covid
anahtar: covid|korona|kovid
baglam: gebe|hamile|emzir
uyari: Nefes darlığı, göğüs ağrısı ya da düşmeyen ateş varsa veya bebeğin hareketleri azaldıysa hemen hastaneye gidin.
kaynak: NHS; CDC
Gebeler covid'i çoğunlukla hafif geçirir, ama özellikle son 3 ayda ağır hastalık ve erken doğum riski biraz artar. Belirti varsa ya da test
pozitifse doktor ya da ebe aranır; gerekirse gebelikte kullanılabilen ilaçlar vardır. Evde dinlenilir ve bol sıvı içilir. Covid aşısı
gebelikte ve emzirirken yapılabilir. Emzirme sürdürülür: süt virüsü geçirmez, koruyucu antikor taşır; emzirirken maske takılır ve eller
yıkanır.

## gebelikte-kizamikcik
anahtar: kizamikci[kg]|rubella
uyari: Gebeyken döküntünüz çıktıysa ya da kızamıkçıklı biriyle temas ettiyseniz hemen doktorunuzu arayın.
kaynak: NHS
Kızamıkçık gebeliğin ilk aylarında geçirilirse düşüğe ya da bebekte kalp, göz ve işitme sorunlarına yol açabilir; 20. haftadan sonra bebeğe zararı
bilinmemektedir. Aşı sayesinde çok nadirdir. Bağışıklık yoksa aşı gebelikte yapılmaz, çünkü canlı aşıdır; doğumdan sonra yapılır ve emzirmeye
engel değildir. Gebelik planlanıyorsa önce aşı olunur ve 1 ay gebe kalınmaz. Gebeyken döküntüsü olan biriyle temas edildiyse kan testiyle
bağışıklığa bakılır.

## ileri-yas-gebelik
anahtar: \b(3[5-9]|4\d)\w* yas\w*[a-z, ]{0,25}(gebe|hamile|dogum|anne|riskli)|(ileri|gec) yas\w*[a-z ]{0,15}(gebe|hamile|anne|dogum)|yas\w* gebeli[kg]\w* risk
kaynak: Mayo Clinic
35 yaşından sonra gebeliklerin çoğu sağlıklı sonuçlanır; 35 keskin bir sınır değildir, riskler yaşla yavaş yavaş artar. Gebe kalma şansı
azalır; düşük, kromozom farklılığı, gebelik şekeri, yüksek tansiyon ve sezaryen olasılığı biraz yükselir. Bu yüzden tarama testleri ve
kontroller aksatılmaz; isteyen gebeye tanı testleri de önerilebilir. Folik asit almak, sigarayı bırakmak ve süregelen hastalıkları kontrol
altına almak riski azaltır. 35 yaş üstünde 6 ayda gebelik olmazsa doktora başvurulur.

## kurtaj-sonrasi-gebelik
anahtar: kurtaj
uyari: Yeni kürtaj olduysanız ateş, kötü kokulu akıntı, şiddetli ağrı ya da yoğun kanamada hemen hastaneye gidin.
kaynak: NHS; Mayo Clinic
Kürtaj, sonradan gebe kalma şansını çoğunlukla etkilemez; sonraki gebelikler genellikle sağlıklı geçer. Tedavi edilmeyen bir rahim enfeksiyonu
ya da birden çok kez yapılan işlem küçük bir risk taşır. Yumurtlama 2–3 hafta içinde başlayabilir, bu yüzden hemen gebelik istenmiyorsa
korunmak gerekir. Yeni gebelikte doktora önceki işlemden söz edilir. Üzüntü, rahatlama ya da karışık duygular olağandır; uzun sürerse destek
almak iyi gelir.

## bos-ve-kimyasal-gebelik
anahtar: bos gebeli[kg]|bos kese|kimyasal gebeli[kg]|kese\w* bos|anembriyonik
kaynak: Mayo Clinic
Boş gebelikte gebelik kesesi oluşur ama içinde embriyo gelişmez; kesin tanı için çoğu kez 1–2 hafta sonra ultrason yinelenir. Kimyasal gebelik,
testin pozitif çıktığı ama kese ultrasonda görülmeden, 5. haftadan önce sonlanan çok erken kayıptır. İkisi de çoğunlukla rastlantısal bir
kromozom hatasındandır; yediğiniz, yaptığınız ya da kaldırdığınız bir şeyden olmaz. Yinelemesi beklenmez, kadınların çoğu sonra sağlıklı
gebelik yaşar. Art arda kayıplarda doktor nedenini araştırır.

## olu-dogum-ve-yas
anahtar: olu dogum|olu dogdu|bebe\w*[a-z ]{0,15}(kaybettik|kaybettim|oldu\b.*yas)|anne karninda oldu|bebe[kg]im vefat
kaynak: NHS
Bebeğini kaybetmek çok ağır bir acıdır ve annenin suçu değildir. Yoğun üzüntü, öfke, boşluk ve suçluluk hissi olağandır; yasın süresi ve doğru biçimi yoktur, eşinizin
yası farklı olabilir. Bebeği görmek, kucağa almak ya da ondan bir anı saklamak size kalmıştır. Birkaç gün içinde süt gelebilir: sıkı olmayan
destekleyici sütyen ve soğuk uygulama rahatlatır, doktor sütü kesen ilaç önerebilir. Yeni gebeliğe ne zaman hazır olunacağı doktorla konuşulur.
Bir yakınınıza ya da psikoloğa anlatmak yardımcı olur.

## es-destegi-ve-dogumda-es
anahtar: \bes(im|i|in)?\b[a-z ]{0,30}(dogum\w* gir|nasil destek|ne yapabilir)|dogum\w*[a-z ]{0,15}(esim|refakat|yanimda)|(erkek|baba) es\w*
baglam: gebe|hamile|dogum
haric: sonra|lohusa
kaynak: genel bilgi
Doğumda güvenilen bir kişinin anneye eşlik etmesi önerilir: doğumu kolaylaştırır, ağrıyla baş etmeyi ve memnuniyeti artırır. Eşin doğuma
girip giremeyeceği hastaneye göre değişir; önceden sorulur. Eş gebelikte kontrollere gelerek, ev işlerini üstlenerek, sigarayı bırakarak ve
dinleyerek destek olur. Doğumda elini tutmak, belini ovmak, nefesine eşlik etmek, su vermek ve isteklerini ekibe iletmek işe yarar. Sezaryenin
genel anestezili olduğu durumlarda eş çoğunlukla içeri alınmaz.

## dogum-plani-ve-kursu
anahtar: dogum plan|dogum kurs|gebe (okul|egitim|sinif)|hamile\w* (egitim|kurs|okul|sinif)|dogum\w* hazirlik
kaynak: genel bilgi
Doğum planı, doğumda neler istediğinizi yazdığınız kısa bir nottur: yanınızda kimin olacağı, hareket ve doğum pozisyonu, ağrı kesme yöntemi,
kordonun geç kesilmesi, ten tene temas ve ilk emzirme. 32–36. haftalarda hazırlanıp doktor ya da ebeyle konuşulur; bir sayfayı geçmez. Doğumun
gidişi değişirse plan da değişebilir. Gebe okulları nefes, doğum ve bebek bakımını öğretir, kaygıyı azaltır; birçok devlet hastanesinde ve
sağlıklı hayat merkezinde ücretsizdir.

## dogum-sonrasi-bel-ve-eklem-agrisi
anahtar: (\bbel\w*|sirt\w*|eklem\w*|bile[kg]\w*|kuyruk soku\w*)[a-z ]{0,20}(agri|tutul)
baglam: dogum\w* (sonra|yap)|dogurdum|lohusa|emzir|sezaryen|epidural
haric: hamileyim|gebeyim|gebelikte|hamilelikte
uyari: Bacakta güçsüzlük, kasıklarda uyuşma, idrar tutamama, ateş ya da şiddetli ve artan ağrı varsa hemen hastaneye gidin.
kaynak: NHS
Doğumdan sonra bel, sırt ve bilek ağrısı sık görülür; gevşeyen bağlar, zayıflayan karın kasları ve bebeği sürekli taşımak etkilidir, çoğunlukla
birkaç ayda azalır. Bebeği dizleri büküp bedene yakın tutarak kaldırmak, emzirirken sırtı yastıkla desteklemek ve bebeği memeye getirmek, alt
değiştirme yüzeyini bel hizasında tutmak yardımcı olur. Kısa yürüyüş ve ılık uygulama rahatlatır. Birkaç haftada geçmezse doktora ya da
fizyoterapiste gidilir.

## tek-gogus-az-sut
anahtar: (tek|bir|sag|sol) (gogs|gogus|meme)\w*[a-z ]{0,25}(az|kucu[kg]|daha|almiyor|emmiyor|istemiyor|sut)|gogs?\w* (farkli|esit degil)|gogus\w* sark
haric: agri|kizar|sert|kitle|hamile|gebe
kaynak: genel bilgi
İki göğsün farklı miktarda süt vermesi yaygındır ve sorun değildir; bebek tek göğüsle bile yeterince beslenebilir. Az veren göğsü artırmak için
emzirmeye birkaç gün önce ondan başlanır, emzirme sonrası o göğüs sağılır. Göğüslerin geçici olarak farklı büyüklükte görünmesi de olağandır.
Emzirmek göğsü sarkıtmaz; gebelik, kilo değişimi ve yaş etkilidir. Bebek bir göğsü birden bırakırsa, o göğüste ele gelen kitle, şekil
bozukluğu ya da kanlı akıntı varsa doktora gidilir.

## emerken-isirma
anahtar: (emerken|emzirirken)[a-z ]{0,20}isir|meme\w*[a-z ]{0,15}isir|isir\w*[a-z ]{0,20}(emerken|emzir|meme)
kaynak: La Leche League
Bebek etkin emerken ısıramaz; ısırma çoğunlukla emzirmenin başında ya da sonunda, diş çıkarırken ya da dikkati dağılınca olur. Isırınca bebeği
çekmek meme ucunu yaralar: temiz parmağınızı ağzının kenarından sokup emişi keserek ayırın, sakince "ısırmak yok" deyip kısa ara verin.
Emmesi yavaşlayınca memeden ayırın, emzirmeden önce soğuk diş kaşıyıcı verin. Yüksek sesle tepki bebeği memeden soğutabilir. Yara olursa
birkaç damla süt ya da saf lanolin sürülür.

## meme-ucu-kremi
anahtar: (meme|gogus) uc\w*[a-z ]{0,10}krem|lanolin
kaynak: La Leche League
Meme ucuna sürülen saf lanolin ya da kendi sütünüz emzirmeden önce silinmez; bebek için güvenlidir. Emzirme sonrası temiz elle ince bir tabaka
yeter. Başka bir krem ya da doktorun verdiği ilaçlı krem kullanılıyorsa silinip silinmeyeceği eczacıya sorulur. Sabunla yıkamak ucu kurutur.
Krem ağrının nedenini gidermez: çatlak çoğunlukla bebeğin memeyi yüzeysel kavramasındandır, yerleşme düzeltilir. İrin, artan kızarıklık,
ateş ya da yanıcı ağrı varsa doktora gidilir.

## evlat-edinme-ve-emzirme
anahtar: evlat edin\w*[a-z, ]{0,40}(emzir|sut)|dogurmadan emzir|(emzir|sut)\w*[a-z ]{0,30}evlat edin|sutum kesildi[a-z, ]{0,30}(yeniden|tekrar)
kaynak: AAP; Mayo Clinic
Evlat edinen anne de emzirebilir: göğsü düzenli uyarmak süt yapımını başlatabilir. Günde birçok kez süt pompasıyla sağmak gerekir, sütün gelmesi
ortalama 4 haftayı bulur. Süt çoğunlukla tek başına yetmez; mama ile desteklenir ve bebeğin kilosu izlenir. Memeye takılan ince tüplü
destekleyici, bebeğin emerken mama almasını sağlar. İlaç ya da bitkisel ürün doktora sorulmadan kullanılmaz. Miktar az olsa da ten tene temas
ve yakınlık değerlidir. Emzirme danışmanıyla plan yapılır.

## buyume-atagi
anahtar: buyume ata[kg]|atak donem|surekli em(mek|iyor)|hic birakmadan em|kume emzirme|ust uste em
kaynak: WIC
Birkaç gün süren çok sık emme çoğunlukla sütün yetmediğini değil, büyüme atağını gösterir; en çok 2–3. hafta, 6. hafta, 3. ay ve 6. ay civarında
görülür ve 1–7 gün sürer. Sık emmek süt yapımını artırır, bu yüzden mama eklemeden istedikçe emzirilir. Akşam
saatlerinde art arda emmek de ilk aylarda olağandır. Islak bez sayısı ve kilo alımı iyiyse sorun yoktur; ıslak bez azalır, kilo alımı durur ya
da bebek halsizleşirse doktora gidilir.

## ilk-sut-ve-kolostrum
anahtar: kolostrum|agiz sutu|sut(um|un)? (ne zaman gel|gelmedi|gelmeden|hala gelmiyor)|ilk sut
haric: hamile|gebe|inek
uyari: Bebek az çiş yapıyor, çok uyuyor ya da sararıyorsa veya 5. güne kadar süt artmadıysa aynı gün doktora gidin.
kaynak: genel bilgi
Sütün doğumdan 2–5 gün sonra bollaşması olağandır; ilk 3 günde az gelmesi tek başına sorun göstermez. İlk günlerde gelen koyu, sarı süt (kolostrum) az ama
bebeğe yeter: yenidoğanın midesi çok küçüktür ve bu süt bağışıklık sağlar. Sezaryen, zor doğum ya da şeker hastalığında süt gecikebilir. Hızlandırmak için
ten tene temas, günde 8–12 kez emzirme, bebek ememiyorsa elle sağma önerilir. Su ve şekerli su verilmez. 5. güne kadar süt artmadıysa ya da bebek az çiş
yapıyor, çok uyuyor ve sararıyorsa aynı gün doktora gidilir.

## emzirirken-yenenler
anahtar: (sogan|sarimsa[kg]|cikolata|aci|baharat|baklagil|sus(h)?i|cilek|bal|fistik)\w*[a-z ]{0,25}(yiyebil|yesem|yersem|yenir|yemek|zarar|dokunur)|hangi (yiyecek|besin)\w*[a-z ]{0,15}dokun
baglam: emzir|sutum|lohusa
haric: bebegime|hamile|gebe
kaynak: genel bilgi
Emziren annenin yasak listesi yoktur; soğan, sarımsak, baharat, baklagil ve çilek çoğu bebeği rahatsız etmez, tat çeşitliliği ek gıdaya alışmayı
kolaylaştırabilir. Çikolata, kahve ve çaydaki kafein çok alınırsa bebeği uykusuz bırakabilir, ölçülü tüketilir. Bal yemenizin emzirdiğiniz
bebeğe zararı yoktur. Bir yiyecekten sonra her seferinde huzursuzluk, döküntü ya da kanlı kaka oluyorsa doktora danışılır; geniş diyetler kendi
kendine uygulanmaz.

## gece-gunduz-karisikligi
anahtar: gece\w*[a-z ]{0,10}gunduz\w*[a-z ]{0,10}karis|gunduz uyuyup gece|gece uyanik gunduz|gunduz\w*[a-z ]{0,10}(uyumuyor|uyumaz|uyutam)
baglam: bebe|yenidogan|aylik|haftalik|oglu|kizi|cocu
kaynak: genel bilgi
Yenidoğan gece ile gündüzü ayırt edemez; bedenin saati çoğunlukla 2–4. ayda oturur. Yardımcı olmak için gündüz perdeler açılır, ses kısılmaz, oyun
oynanır; gece ışık loş tutulur, konuşma ve oyun azaltılır, alt değiştirme kısa sürer. Gündüz uykusunu engellemek geceyi düzeltmez: aşırı
yorulan bebek daha zor uyur. Esneme, göz ovuşturma ve bakışını kaçırma uyku işaretidir, o anda yatırılır. Bebek beslenmek için de
uyandırılamıyorsa hemen doktora gidilir.

## kucakta-uyuma
anahtar: (kuca[kg]\w*|ustumde|gogsumde|sallayarak|sallanarak)[a-z ]{0,20}uy(uyor|utuyor|uyan|umak)|yatagina (koyunca|birakinca)|yata[kg]\w* (koyunca|birakinca)[a-z ]{0,10}uyan|sadece kuca[kg]
baglam: bebe|yenidogan|aylik|haftalik|oglu|kizi|uyan
haric: araba|hamile|gebe
uyari: Uykunuz varken bebekle kanepeye ya da koltuğa oturmayın; siz uyuyakalırsanız bebek boğulabilir.
kaynak: Lullaby Trust
İlk aylarda bebeğin yalnızca kucakta uyumak istemesi olağandır; sıcaklık ve kalp sesi yatıştırır, bu onu şımartmaz. Yatağa alıştırmak için uykusu
gelmiş ama tam dalmamışken sırtüstü yatırılır, önce ayakları ve kalçası, sonra başı bırakılır, el bir süre göğsünde tutulur. Günün ilk
uykusunda denemek daha kolaydır. Gündüz bebek taşıyıcı kullanılabilir. Uyku kendi yatağında, sert ve boş bir yüzeyde güvenlidir. Yorulunca bebek
başka birine verilir.

## uyku-gerilemesi
anahtar: uyku gerile|uyku regres|\b(4|8|18|dort|sekiz)\w*[. ]*ay\w* uyku|uykusu (birden )?(bozuldu|kotulesti)|birden uyumamaya
kaynak: Cleveland Clinic
Uyku gerilemesi, iyi uyuyan bebeğin birden sık uyanmaya başlamasıdır; en çok 4. ay civarında, uyku düzeni olgunlaşırken görülür ve her bebekte
olmaz. Hastalık değildir, çoğunlukla 2–6 haftada geçer. Aynı saatte kısa bir yatma rutini, karanlık ve sakin oda, uykulu ama uyanıkken yatırmak
ve gece uyanınca birkaç an bekleyip kendi dalmasına fırsat vermek yardımcı olur. Yeni alışkanlıklardan kaçınılır. Ateş, az emme, kulak çekme ya
da durmayan ağlama varsa neden hastalık olabilir, doktora gidilir.

## beyaz-gurultu
anahtar: beyaz gurultu|white noise|sac kurutma sesi|supurge sesi|uyku makine|ninni makine
kaynak: AAP
Beyaz gürültü bebeğin dalmasını kolaylaştırabilir, ama yüksek ses işitmeye zarar verebilir. Cihaz bebeğin yatağından olabildiğince uzağa, en az 2
metre öteye konur, en kısık seste (50 desibelin altında; alçak sesli konuşma kadar) çalıştırılır ve bebek dalınca kapatılır. Yatağın içine ya
da kenarına konmaz. Telefondan açılıyorsa telefon da uzakta tutulur. Gerçek saç kurutma makinesi ya da süpürge uyutmak için kullanılmaz: ses,
ısı ve yanık riski vardır. Bebek onsuz da uyuyabiliyorsa gerekmez.

## kendi-yataginda-uyuma
anahtar: kendi yata[kg]\w*[a-z ]{0,20}(yatmak istemi|yatmiyor|uyumuyor|gecir)|bizim yata[kg]|yatagimiza geliyor|yanimizda yat
baglam: cocu|oglu|kizi|yas
kaynak: genel bilgi
Küçük çocuğun kendi yatağında yatmak istememesi yaygındır; korku, ayrılık kaygısı ya da değişen düzen etkili olabilir. Her gece aynı kısa rutin,
seçebileceği bir oyuncak, loş gece lambası ve "birazdan yine bakacağım" sözünü tutmak işe yarar. Yatağınıza gelirse sakince, az konuşarak geri
götürülür; tutarlı olmak önemlidir. Sabah övgü ve çıkartma özendirir. Azarlamak ve yatağı ceza olarak kullanmak korkuyu artırır. Kardeş, taşınma
ya da hastalık döneminde geriye dönüş olağandır.

## bebek-pudrasi
anahtar: \w*[a-z ]{0,30}pudra\w*[a-z ]{0,15}|\btalk\b
kaynak: AAP
Bebeğe pudra sürülmez: havaya karışan toz solununca akciğere zarar verebilir, talkın içinde asbest bulunabilir. Mısır nişastası da solunduğunda
hava yollarını tahriş eder. Bez bölgesini kuru tutmak için sık alt değiştirmek, nazikçe silip havalandırmak ve çinko oksitli koruyucu krem
yeterlidir. Boyun ve kasık kıvrımları banyodan sonra yumuşak bezle bastırılarak kurulanır. Pudra kutusu bebeğin eline verilmez; bebek pudra
soluyup öksürür ya da nefes almakta zorlanırsa hemen 112 aranır.

## bebek-camasiri
anahtar: (camasir|kiyafet|giysi|zibin|tulum)\w*[a-z ]{0,25}(yika|deterjan)|deterjan|yumusatici
baglam: bebe|yenidogan
haric: ictti|yuttu|icti|goz|sut leke
kaynak: genel bilgi
Bebeğin yeni alınan giysileri giydirilmeden önce yıkanır. Parfümsüz ve boyasız, hassas ciltler için bir deterjan yeterlidir; özel bebek
deterjanı şart değildir. İyi durulamak için ek durulama seçilir, yumuşatıcı ve çamaşır suyu kokusu cildi tahriş edebilir. Kakalı ve kusmuklu
giysiler önce soğuk suyla durulanır, 40–60 °C'de yıkanır ve iyice kurutulur. Ütü şart değildir. Kapsül deterjanlar çocuğun ulaşamayacağı,
kilitli yerde saklanır. Kızarıklık olursa deterjan değiştirilir.

## bebekle-dus
anahtar: (birlikte|beraber|benimle|kucagimda) (dus|banyo|yikan)|dus\w* (birlikte|beraber)|bebe\w*[a-z ]{0,20}dus al
baglam: bebe|cocu|aylik|oglu|kizi
haric: hamile|gebe
kaynak: genel bilgi
Göbek kordonu düşüp yeri kuruduktan sonra bebekle birlikte banyo yapılabilir. Islak ten çok kaygandır: ayakta duşta kucakta tutmak yerine az su
dolu küvette oturmak daha güvenlidir ve bebeği verip alacak ikinci bir yetişkin bulunmalıdır. Su 37–38 °C olmalı, dirsekle denetlenir;
duş suyu doğrudan yüzüne tutulmaz. 5–10 dakika yeter, çıkınca hemen havluya sarılır. Kaymaz paspas kullanılır. Bebek suda bir an bile yalnız
bırakılmaz.

## kulak-deldirme
anahtar: kula\w*[a-z ]{0,15}del|kupe
baglam: bebe|kizi|aylik|cocu|yas
kaynak: AAP
Kulak deldirmenin kesin bir yaşı yoktur; temiz koşullarda yapılırsa risk her yaşta düşüktür. AAP, çocuk bakımını kendisi yapabilecek yaşa gelene
kadar beklemeyi önerir; bebekte yapılacaksa en azından ilk aşıları beklemek yaygın bir öneridir. Tek kullanımlık steril iğneyle, sağlık
çalışanına yaptırılır. Nikelsiz, küçük ve arkası vidalı küpe seçilir, eller yıkanıp delik günde iki kez temizlenir. Küpe düşerse yutulabilir.
Kızarıklık, irin, şişlik ya da ateşte doktora gidilir.

## sac-kazitma
anahtar: sac\w*[a-z ]{0,20}(kazi|kestir|sifir|usturaya)|\bakika
baglam: bebe|cocu|oglu|kizi|yenidogan
haric: dokul
kaynak: genel bilgi
Saçı kazıtmak saçı gürleştirmez ve hızlandırmaz; saçın kalınlığını kökler ve kalıtım belirler. Doğum saçının ilk aylarda dökülüp yerine yenisinin
gelmesi olağandır. Kazıtmak tıbben gerekli değildir. Gelenek gereği yapılacaksa bıngıldağa bastırmadan, ustura yerine temiz ve koruyucu başlıklı
bir makineyle, bebek sakinken yapılır; ustura kesiğe ve enfeksiyona yol açabilir. Kazınan baş üşümeden ve güneşten korunur. Yer yer açılan,
pullu ya da kızarık alan varsa doktora gösterilir.

## yara-ve-siyrik
anahtar: \byara(yi|si|ladi|landi|lar)?\b|siyr(il|ik|di)|(diz|dirse[kg]|\bel|parma[kg])\w*[a-z ]{0,15}(kana|kani|yara|siyr)|kesti\b|kesik|kiymik|diken bat|dikis gerek
baglam: cocu|oglu|kizi|bebe|kiymik
haric: hamile|sezaryen|agz|dogum|sunnet|gobe|pisik|meme|yatak|dikis atil|yarayan
uyari: 10 dakika bastırınca durmayan kanama, derin ya da açık yara, yüzde kesik ve ısırık yarası varsa hemen acile gidin.
kaynak: NHS
Eller yıkanır, kanayan yere temiz bezle birkaç dakika bastırılır. Yara akan içme suyuyla yıkanır, çevresi sabunla temizlenir, kurulanıp yara
bandıyla kapatılır; bant ıslanınca değiştirilir. Kolonya, tentürdiyot, diş macunu, kahve ve tütün sürülmez. Yüzeydeki kıymık, temizlenmiş
cımbızla girdiği yönde çekilir; derindeyse zorlanmaz, doktora gidilir. Kir çıkmıyorsa ya da tetanos aşısı eksikse aynı gün doktora gidilir.
Artan kızarıklık, şişlik, irin ya da ateş enfeksiyon belirtisidir.

## parmak-sikismasi
anahtar: parma\w*[a-z ]{0,20}(sikis|ezil|kapi)|el(i|ini)[a-z ]{0,15}(kapiya|cekmeceye|kapida)|tirna\w*[a-z ]{0,10}(morar|dustu|kopt)
baglam: bebe|cocu|oglu|kizi
kaynak: AAP
Sıkışan parmak hemen 10 dakika serin suya tutulur ya da beze sarılı buz uygulanır, sonra el yüksekte tutulur; varsa yüzük çıkarılır. Kanama varsa
temiz bezle bastırılır. Tırnak altında morluk olabilir ve tırnak haftalar içinde düşüp yeniden çıkabilir. Parmağın şekli bozuksa, bükülmüyorsa,
çok şişmişse, tırnak kalkmış ya da kopmuşsa, derin kesik varsa ya da ağrı birkaç saatte azalmıyorsa acile gidilir; kırık olabilir. Tırnak altı
evde delinmez. Kapılara sıkışma önleyici takılır.

## goze-kacan-seyler
anahtar: goz\w*[a-z ]{0,20}(sampuan|sabun|kum|toz|kacti|sicra|deterjan|camasir suyu|krem)|(sampuan|sabun|deterjan|kum|camasir suyu)\w*[a-z ]{0,20}goz
baglam: bebe|cocu|oglu|kizi
haric: capak
uyari: Çamaşır suyu, deterjan ya da başka bir kimyasal kaçtıysa gözü 20 dakika suyla yıkarken 112'yi ya da 114'ü arayın.
kaynak: NHS
Göze bebek şampuanı, sabun ya da kum kaçtıysa göz açık tutularak ılık, hafif akan temiz suyla birkaç dakika yıkanır; ovuşturulmaz, damla
damlatılmaz. Şampuanın yaptığı kızarıklık çoğunlukla bir gün içinde geçer. Küçük çocuk küvette yatırılarak ya da başı lavaboya eğilerek yıkanır.
Göze batan bir cisim çıkarılmaya çalışılmaz. Ağrı, ışığa bakamama, bulanık görme ya da kızarıklık sürüyorsa aynı gün göz doktoruna gidilir.

## kulaga-buruna-cisim
anahtar: (kula[kg]|burn|burun)\w*[a-z ]{0,20}(boncuk|nohut|fasulye|cisim|oyuncak|pil|bir sey)[a-z ]{0,15}(kac|sok|kald|tik)
baglam: bebe|cocu|oglu|kizi
uyari: Cımbız ya da çubukla çıkarmaya çalışmayın, daha derine gider; kaçan şey düğme pil ya da mıknatıssa hemen acile gidin.
kaynak: NHS
Kulağa ya da buruna kaçan cisim cımbız, pamuklu çubuk ya da parmakla çıkarılmaya çalışılmaz; daha derine gider. Kulağa su ya da yağ
damlatılmaz: nohut ve fasulye şişer. Burundaki cisimde çocuk öbür delik kapatılarak sümkürtülebilir, burnuna çekmesi istenmez. Çıkmazsa aynı gün
kulak burun boğaz uzmanına ya da acile gidilir. Tek burun deliğinden gelen kötü kokulu akıntı unutulmuş bir cisme bağlı olabilir. Öksürük ya da
nefes darlığı başlarsa hemen 112 aranır.

## kedi-tirmalamasi-ve-evcil-hayvan
anahtar: (kedi|kope[kg]|evcil|hayvan)\w*[a-z ]{0,25}(tirmal|cizdi|bebe\w* (zarar|yan|guven)|zarar)|evde (kedi|kope[kg]|kus)|(kedi|kope[kg])\w*[a-z, ]{0,20}(bebek|bebege)|bebe\w*[a-z ]{0,20}(kedi|kope[kg])
baglam: bebe|cocu|oglu|kizi
haric: hamile|gebe|\bisir|mama(si|sini) yemiyor|\bkus(uyor|tu)
uyari: Hayvan ısırdıysa ya da derin tırmaladıysa yarayı 15 dakika sabunlu suyla yıkayın ve aynı gün kuduz aşısı için hastaneye gidin.
kaynak: Sağlık Bakanlığı; HSE
Evde kedi ya da köpekle bebek birlikte büyüyebilir; hayvanın aşıları ve parazit ilaçları tam olmalıdır. Bebek uyurken bile hayvanla yalnız
bırakılmaz, hayvan bebeğin yatağına ve uyuduğu odaya alınmaz. Eve gelmeden önce bebeğin kokusunu taşıyan bir bez koklatılır, ilk tanışma kısa ve
sakin olur. Hayvana dokunduktan sonra eller yıkanır, kum ve mama kapları ulaşılmayacak yerde durur. Çocuk hayvanı yemek yerken ve uyurken rahatsız
etmemeyi öğrenir.

## balik-yagi-ve-vitamin
anahtar: bali[kg] yag|omega ?-?3|multivitamin|vitamin\w*[a-z ]{0,20}(ver|gerek|al|kullan|sur[uü]p)|takviye|bagisiklik\w*[a-z ]{0,15}(guclen|surup)
baglam: cocu|oglu|kizi|bebe|yas
haric: hamile|gebe|emzir|d vitamin|demir|devit
uyari: Doktorun bebeğinize verdiği D vitamini ve demiri kendi kendinize bırakmayın.
kaynak: AAP
Sağlıklı ve çeşitli beslenen çocuğa genellikle multivitamin, balık yağı ya da bağışıklık şurubu gerekmez; bunların hastalıktan koruduğu
gösterilmemiştir. Omega-3 için haftada 1–2 kez balık yeter. İstisna, bebeklere aile hekiminin verdiği D vitamini ve demir desteğidir. Vegan
beslenme, çok seçici yeme, süregelen hastalık ya da prematüre doğumda doktor destek önerebilir. Fazla A ve D vitamini ile demir zararlıdır; şeker
gibi vitaminler ulaşılmayacak yerde saklanır. Çok sayıda yutulursa 114 aranır.

## gebelikte-omega-ve-iyot
anahtar: omega ?-?3|bali[kg] yag|\biyot|\bsut icmek|tatlandirici|dondurma|peynir|hurma
baglam: gebe|hamile
haric: emzir|\bmg\b|\bdoz
kaynak: NHS
Gebelikte pastörize sütten yapılmış peynir, yoğurt ve dondurma yenebilir; çiğ sütten yapılan taze peynir listeria riski nedeniyle yenmez. Omega-3
için haftada 1–2 kez iyi pişmiş, cıvası düşük balık (sardalya, hamsi) yeterlidir; balık karaciğeri yağı A vitamini içerdiğinden kullanılmaz.
İyotlu tuz seçilir, tuz artırılmaz; iyot bebeğin beyni için gereklidir. Süt sevmeyen yoğurt, ayran ve peynirle kalsiyum alır. Onaylı
tatlandırıcılar ölçülü kullanılabilir. Hurma yenebilir; gebelik şekeri varsa miktarı doktora sorulur.

## gebelikte-su
anahtar: \bsu\b[a-z ]{0,15}(ne kadar|kac|icmeli|icmek)|(ne kadar|kac \w+) su\b|susuz kal
baglam: gebe|hamile
haric: suyum|su gel|bebegin suyu|suyu az
kaynak: genel bilgi
Gebelikte günde yaklaşık 8–10 bardak sıvı içilir; sıcak havada, egzersizde ve kusma varsa artar. En iyi içecek sudur; süt ve ayran da sayılır. En
pratik ölçü idrar rengidir: açık sarıysa yeterlidir, koyuysa daha çok içilir. Yeterli su kabızlığı, baş ağrısını ve idrar yolu enfeksiyonunu
azaltmaya yardımcı olur. Kahve ve çaydaki kafein sınırlanır. Hiçbir şey içilemiyor, idrar çok azalıyor ya da baş dönüyorsa aynı gün doktora
gidilir.

## gebelikte-masaj-ve-kozmetik
anahtar: masaj|\boje|kalici makyaj|botoks|manikur|cilt bakim|deodorant|parfum
baglam: gebe|hamile
haric: perine|epilasyon|bebe\w* masaj
kaynak: NCT
Gebelikte oje, makyaj, deodorant ve manikür kullanılabilir; oje ve aseton iyi havalandırılan yerde sürülür, manikürde steril araç aranır. Masaj
ilk 3 aydan sonra, gebelik konusunda eğitimli birine, yan yatarak yaptırılabilir; karna derin baskı uygulanmaz, bazı uçucu yağlar kullanılmaz.
Botoks, dolgu ve kalıcı makyaj doğum sonrasına bırakılır. Bacakta tek taraflı ağrı ve şişlik varsa oraya masaj yapılmaz: pıhtı olabilir, hemen
hastaneye gidilir.

## gebelikte-temizlik-ve-telefon
anahtar: temizli[kg]\w*|camasir suyu|deterjan|\bboya(si|mak)? (kokusu|yap)|ev boya|telefon\w*[a-z ]{0,20}(zarar|kullan|radyasyon|guvenli)|wifi|wi-fi|bilgisayar|mikrodalga
baglam: gebe|hamile
haric: icti|yuttu
kaynak: HSE
Gebelikte ev temizliği yapılabilir; çamaşır suyunu eldivenle, camı açık bir yerde ve tek başına kullanmanın bebeğe zarar vermesi beklenmez. Çamaşır suyu tuz
ruhu ya da başka ürünle asla karıştırılmaz; zehirli gaz çıkar. Fırın temizleyici, böcek ilacı ve boya sökücüden uzak durulur; ev boyasını başkası yapar.
Merdivene çıkılmaz, ağır eşya itilmez. Cep telefonu, kablosuz internet, bilgisayar ve mikrodalga fırın gebelikte güvenle kullanılabilir. Kimyasal
koklandıktan sonra baş dönmesi, öksürük ya da nefes darlığı olursa temiz havaya çıkılır ve 114 aranır.

## gebelikte-kan-sulandirici-igne
anahtar: kan sulandir|pihti\w*[a-z ]{0,15}(igne|ilac|onle)|heparin|igne\w*[a-z ]{0,15}pihti|trombofili
baglam: gebe|hamile|dogum|emzir|lohusa|heparin
uyari: İğneyi kendi kendinize bırakmayın; tek bacakta şişlik ve ağrı, göğüs ağrısı ya da nefes darlığı olursa hemen 112'yi arayın.
kaynak: RCOG
Gebelikte ve doğumdan sonraki 6 haftada damarda pıhtı riski artar; daha önce pıhtı, pıhtılaşma bozukluğu ya da başka riskler varsa doktor karın
derisine yapılan kan sulandırıcı iğne verebilir. Bu iğneler (düşük molekül ağırlıklı heparin) plasentadan geçmez, bebeğe zarar vermez ve emzirirken
kullanılabilir. İğne yerinde küçük morluk olağandır. Doğum başlarsa ya da epidural düşünülüyorsa ekibe söylenir. Bol su içmek ve hareket etmek de
riski azaltır.

## bebek-karinda-ne-duyar
anahtar: (bebe\w*|karnim\w*)[a-z ]{0,30}(duy(ar|uyor|maya)|sesimi)|sesimi (duy|tani)|karn\w*[a-z ]{0,20}(muzik|konus)|(muzik|ninni)\w*[a-z ]{0,20}dinlet
baglam: gebe|hamile|karnim|bebe
haric: aylik|duymuyor|yenidogan|kac ayli
kaynak: genel bilgi
Karındaki bebek yaklaşık 18–20. haftada sesleri algılamaya başlar, 24–26. haftadan sonra dış seslere tepki verebilir; en iyi annesinin sesini duyar
ve doğunca onu tanır. Onunla konuşmak, kitap okumak ve ninni söylemek bağ kurmaya yardımcı olur. Müziğin zekâyı artırdığı gösterilmemiştir;
normal sesle dinlemek yeterlidir, karna kulaklık dayanmaz. Doğumdan sonra da canlı ninni ve şarkı, kayıttan daha çok gelişim destekler. Çok yüksek
sesli ortamlarda uzun süre kalınmaz.

## bebekte-el-ayak-morarmasi
anahtar: (el|ayak|aya[kg])\w*[a-z ]{0,20}(mor|mavi)|akrosiyanoz
baglam: bebe|yenidogan|aylik|haftalik
haric: hamile|gebe|sikis|kapi
uyari: Dudaklar, dil ya da yüz morarıyorsa hemen 112'yi arayın.
kaynak: Cleveland Clinic
Yenidoğanın el ve ayaklarının morumsu ve serin olması ilk günlerde ve üşüyünce sık görülür; dolaşım henüz olgunlaşmamıştır ve zararsızdır. Isınınca
renk düzelir. Ciltte mermer gibi alacalı görünüm de üşümekten olabilir. Bebeğin ısısına ensesinden ve göğsünden bakılır, gerekirse bir kat
eklenir. Isıtınca geçmeyen morluk, emmeme, uyuşukluk, hızlı soluma ya da soğuk gövde varsa hemen acile gidilir. Tek elde ya da ayakta renk
değişikliği varsa parmağa dolanmış saç ya da iplik aranır.

## kurdesen
anahtar: kurdesen|urtiker
haric: hamileyim|gebeyim
uyari: Dudak, dil ya da yüz şişerse, nefes almakta zorlanır ya da birden solup gevşerse hemen 112'yi arayın.
kaynak: NHS
Kurdeşen, ciltte birden çıkan, kaşıntılı ve yer değiştiren kabarık döküntüdür. Çocuklarda en sık nedeni virüslerdir; yiyecek, ilaç ve böcek ısırığı
da yapabilir. Çoğunlukla 24 saat ile birkaç gün içinde geçer. Serin uygulama, bol giysi ve kaşımamak rahatlatır; kaşıntı ilacını yaşına göre
doktor ya da eczacı önerir. 2 günde azalmazsa, yayılırsa, yinelerse ya da yeni bir ilaçtan veya yiyecekten sonra çıktıysa doktora gidilir; o ilaç
ya da yiyecek doktora sorulmadan yeniden verilmez.

## cocukta-astim-ve-hisilti
anahtar: \basti?m
baglam: cocu|oglu|kizi|bebe|yas
haric: hamile|gebe|\basim
uyari: Nefes almakta zorlanıyor, konuşamıyor, dudakları morarıyor ya da sprey işe yaramıyorsa hemen 112'yi arayın.
kaynak: NHS
Astım yineleyen hışıltı, öksürük, nefes darlığı ve göğüste sıkışma yapar; belirtiler gece, sabaha karşı, koşunca ya da gülünce artar. 5 yaşından
küçüklerde nezleyle gelen hışıltı çok yaygındır ve her zaman astım değildir; kesin tanı için çoğunlukla 5–6 yaş beklenir, bu arada doktor deneme
tedavisi verebilir. Sprey, ara hazneyle verilir ve doktorun planına göre kullanılır. Evde ve arabada sigara içilmez. Hışıltı yineliyorsa ya da
öksürük 3 haftayı geçtiyse doktora gidilir.

## araba-tutmasi
anahtar: (araba|arac|otobus|yol)\w* tut(uyor|masi|ar)|arabada (kus|mide)
baglam: cocu|oglu|kizi|bebe|yas|tutmasi
haric: hamile|gebe|koltu[kg]|kucak
kaynak: AAP; Mayo Clinic
Araba tutması en çok 2–12 yaşta görülür. Çocuğun dışarıyı, uzaktaki sabit bir noktayı izlemesi sağlanır; tablet, telefon ve kitap verilmez. Yola
çıkmadan hafif yemek yenir, araba serin ve havadar tutulur, sigara içilmez, şarkı ve oyunla dikkat dağıtılır. Yolculuk uyku saatine denk
getirilir, sık mola verilir. Bulantı başlayınca güvenli yerde durup yürümek ve serin hava iyi gelir. Çocuk her zaman kendi oto koltuğunda oturur.
Bulantı ilacı doktora sorulmadan verilmez. Araba dışında da kusuyor ya da başı ağrıyorsa doktora gidilir.

## ayak-mantari
anahtar: mantar
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|agz|dil|pisik|bez|yiye|yedir|yemek|zehir|corba
kaynak: NHS
Ayak mantarı parmak aralarında kaşıntılı, beyaz, soyulan ve çatlayan deri yapar; kendiliğinden geçmez ama kolay tedavi edilir. Her mantar kremi
çocuğa uygun değildir: hangisinin kullanılacağı doktora ya da eczacıya sorulur ve belirtiler geçtikten sonra da önerilen süre sürdürülür.
Ayaklar yıkanıp parmak araları iyice kurulanır, pamuklu çorap her gün değiştirilir, havlu paylaşılmaz, havuzda terlik giyilir. Okula gidebilir. 2
haftada düzelmezse, yayılırsa ya da ayak şiş ve ağrılıysa doktora gidilir.

## agizda-aft
anahtar: \baft|agz\w*[a-z ]{0,15}(yara|beyaz leke)|dudag?\w*[a-z ]{0,15}(catl|yara|kuru)
baglam: cocu|oglu|kizi|bebe|yas
haric: hamile|gebe|pamukcuk|ucu[kg]|yari[kg]
kaynak: NHS
Aft, yanak içi, dudak ya da dilde küçük, beyaz ve ağrılı yaradır; bulaşmaz ve 1–2 haftada kendiliğinden geçer. Yumuşak, ılık ya da serin yiyecek
verilir; ekşi, tuzlu ve baharatlı yiyecekten kaçınılır, yumuşak diş fırçası kullanılır. Çatlayan dudağa parfümsüz vazelin sürülür, yalaması
engellenir. Ağız jeli ve gargara yaşına uygunluğu sorulmadan kullanılmaz. Ellerde de döküntü varsa el ayak ağız hastalığı olabilir. İçemiyor,
ateşi var, yaralar 3 haftayı geçti ya da sık yineliyorsa doktora gidilir.

## sigil
anahtar: \bsigil
baglam: cocu|oglu|kizi|bebe|sigil
haric: hamile|gebe|genital|cinsel
kaynak: NHS
Siğil, ciltte bir virüsün yaptığı zararsız, pürtüklü kabarıklıktır; tedavisiz de geçer ama aylar, bazen yıllar sürebilir. Koparılmaz ve kaşınmaz,
yayılabilir. Bulaşmayı azaltmak için yara bandıyla kapatılır, havlu paylaşılmaz, havuzda terlik giyilir. Eczanedeki siğil ilaçları yüze ve küçük
çocuğa doktora sorulmadan sürülmez. İncir sütü, sarımsak ve yakma cildi yaralar. Ağrıyan, kanayan, hızla çoğalan, yüzde ya da genital bölgede olan
siğil doktora gösterilir.

## kirmizi-goz-ve-arpacik
anahtar: konjonktivit|arpaci[kg]|itdirse|goz\w*[a-z ]{0,20}(kizar|kirmizi|kanli)|kirmizi goz
baglam: cocu|oglu|kizi|bebe|yenidogan|aylik|arpaci
haric: hamile|gebe|sampuan|sabun|kacti|carp|flas
uyari: Bebek 28 günden küçükse, göz çok ağrıyor, ışığa bakamıyor ya da görmesi bozulduysa aynı gün acile gidin.
kaynak: NHS
Gözde kızarıklık, çapak ve batma çoğunlukla konjonktivittir; 1–2 haftada kendiliğinden geçebilir ve bulaşıcıdır. Her göz ayrı bir pamukla, kaynatılıp
ılıtılmış suyla içten dışa silinir, eller sık yıkanır, havlu paylaşılmaz. Damla gerekip gerekmediğine doktor karar verir. Arpacık, kirpik dibinde
ağrılı şişliktir: günde birkaç kez 5–10 dakika ılık, temiz bez uygulanır, sıkılmaz; çoğu 1–2 haftada iyileşir. Göz kapağı çok şişer, kızarıklık yayılır
ya da ateş olursa hemen doktora gidilir.

## dis-gicirdatma
anahtar: gicirdat|dis sik(iyor|ma)
baglam: cocu|oglu|kizi|bebe|yas|dis
haric: hamile|gebe|esim|kulakli[kg]|\bfren
kaynak: AAP
Diş gıcırdatma küçük çocuklarda çok yaygındır ve çoğunlukla 6 yaşa kadar kendiliğinden geçer; davranış ya da kişilik sorunu göstermez, kurtlarla
ilgisi gösterilmemiştir. Süt dişleri çıkarken, yorgunken ve heyecanlı günlerde artabilir. Sakin bir yatma rutini, düzenli uyku ve gündüz stresini
konuşmak yardımcı olur; uyandırmak gerekmez. Sabah çene ya da yüz ağrısı, dişlerde aşınma, horlama ya da nefes durması varsa diş hekimine ya da
doktora gidilir.

## gozluk-ve-gorme
anahtar: gozlu[kg]|goz (muayene|bozuk|doktor|tarama)|televizyon\w*[a-z ]{0,15}yakin|gorme (bozuk|sorun|tarama)|miyop|goz tembel
baglam: cocu|oglu|kizi|bebe|yas
haric: hamile|gebe|gunes gozlu
kaynak: AAP
Televizyona çok yaklaşan, gözünü kısan ya da başını eğen çocuk iyi göremiyor olabilir; göz muayenesi yaptırılır. Şikâyet olmasa da 3 yaş
civarında ve okuldan önce göz muayenesi gerekir, çünkü göz tembelliği belirti vermeyebilir ve erken tedaviyle düzelir. Gözlük bebeklikte bile takılabilir.
Bebekte 4. aydan sonra gözlerin kayması olağan değildir. Göz bebeğinde ya da flaşlı fotoğrafta beyaz parlaklık görülürse birkaç gün içinde göz doktoruna
gidilir.

## gece-alt-islatma
anahtar: (gece|yata[kg])\w*[a-z ]{0,20}(altin|cisin|isla|kacir|cis yap)|alt(in|ina|ini) (kacir|isla|cis)|gece bezi|yata[kg] islat
baglam: cocu|oglu|kizi|yas|gece bez
haric: hamile|gebe|emzir
kaynak: NHS
Gece altını ıslatmak 5 yaşından küçüklerde çok yaygındır ve tedavi gerektirmez; çocuk bunu bilerek yapmaz, azarlamak ve ceza sorunu uzatır. Gündüz
yeterince su içirilir, yatmadan 1 saat önce sıvı azaltılır, yatmadan tuvalete gidilir, gece lambası ve su geçirmez alez kullanılır. Kabızlık
varsa giderilir. Kuru gece yerine "yatmadan tuvalete gittin" gibi çabası övülür. 5 yaşından sonra sürüyorsa, 6 aydan uzun kuru kaldıktan sonra
yeniden başladıysa, idrarda yanma ya da çok su içme varsa doktora gidilir.

## kaka-tutma
anahtar: kaka\w*[a-z ]{0,15}(tut(uyor|ma)|yapmak istemi|yapmaktan kork|kaciriyor)|kakaya cikmak istemi|kilotuna kaka
baglam: cocu|oglu|kizi|yas|bebe
haric: hamile|gebe
kaynak: NHS
Çocuk çoğunlukla bir kez canı yandığı için kakasını tutar; tuttukça kaka sertleşir ve daha çok acıtır. Kilotta sulu kaka lekesi ishal değil, birikmiş
sert kakanın çevresinden sızıntı olabilir; bilerek yapılmaz, kızılmaz. Yemeklerden sonra 5–10 dakika, ayakları basamağa basarak oturtulur, çabası
övülür. Su, meyve, sebze ve hareket artırılır; tuvalet eğitimine bir süre ara verilebilir. Tedavide doktorun verdiği yumuşatıcı ilaç aylarca
gerekebilir, erken bırakılmaz. Karın şişliği, kusma, kanlı kaka ya da kilo kaybında doktora gidilir.

## cocukta-kilo-fazlaligi
anahtar: (fazla|asiri) kilolu|kilo\w* fazla|sisman|cok yiyor|kilo (vermeli|versin)|diyet yap
baglam: cocu|oglu|kizi
haric: hamile|gebe|emzir
kaynak: NHS; AAP
Çocuğun fazla kilolu olup olmadığına göz kararıyla karar verilmez; aile hekimi boyunu, kilosunu ve yaşını büyüme eğrisinde değerlendirir. Çocuğa kendi
başınıza diyet uygulanmaz, plan doktorla yapılır. Şekerli içecek kesilir, porsiyon yaşına göre küçültülür, sofrada ekran kapatılır, her gün en az 1 saat
hareket ve yeterli uyku sağlanır. Değişikliği bütün aile yapar. Kilosuyla alay edilmez, yemek ödül ya da ceza olmaz. Hızlı kilo artışı, horlama
ya da çok su içme varsa doktora gidilir.

## zayif-ve-kisa-cocuk
anahtar: (cok|cok da) zayif|boy\w*[a-z ]{0,15}(kisa|uzam|gecer mi)|kisa boylu|yasit\w*[a-z ]{0,15}(kucu[kg]|kisa)
baglam: cocu|oglu|kizi
haric: hamile|gebe|\bbebe[kg]im
kaynak: NHS
Çocukların boyu ve kilosu çok değişir; anne ve babası kısa ya da ince olan çocuk da öyle olabilir. Önemli olan tek ölçüm değil, kendi büyüme eğrisini
izlemesidir: aile hekiminde düzenli ölçtürülür. Enerjik, iyi uyuyan ve gelişimi yolunda bir çocuk zayıf görünse de çoğunlukla sağlıklıdır; zorla
yedirmek ve iştah şurubu önerilmez. Büyümesi yavaşladıysa, eğrisinde aşağı düşüyorsa, kıyafet numarası bir yıldır değişmediyse, sık hasta oluyor, ishal
ya da halsizlik yaşıyorsa çocuk doktoruna gidilir.

## harf-soyleyememe
anahtar: \b(r|s|k|l)\b (harf|ses)|harf\w*[a-z ]{0,15}(soyle|cikar|yut)|peltek|telaffuz|konusmasi anlasilmi
baglam: cocu|oglu|kizi|yas
haric: okuma|yazma|alfabe
kaynak: ASHA
Çocuklar sesleri sırayla öğrenir; "r", "s", "ş" ve "l" en geç oturan seslerdir ve 5–6 yaşa, "r" bazen daha geç yaşa kadar yanlış söylenebilir.
Yanlışı düzelttirip yineletmek yerine doğrusu doğal biçimde söylenir: "Ayaba" derse "Evet, kırmızı araba" denir. Kitap okumak ve karşılıklı konuşmak
yardımcı olur. 3 yaşında yabancılar konuşmasının çoğunu, 4 yaşında neredeyse tamamını anlamalıdır. Anlaşılmıyorsa, konuşmaktan kaçınıyorsa ya da
işitmesinden kuşku varsa dil ve konuşma terapistine gidilir ve işitme testi yapılır.

## yalan-soyleme
anahtar: yalan (soyl|uydur)|hikaye uydur|yalanci|inkar edi
baglam: cocu|oglu|kizi|yas
kaynak: AACAP
Çocuklarda yalan ve uydurma çok yaygındır ve çoğunlukla gelişimin olağan bir parçasıdır; 4–5 yaşta çocuk hayal ile gerçeği tam ayıramaz. Büyüdükçe cezadan kaçmak ya da sizi üzmemek
için yalan söyleyebilir. "Yalancı" demek ve ağır ceza yalanı artırır. Bildiğiniz bir şeyi sorup tuzak kurmayın; "Süt dökülmüş, birlikte silelim" deyin.
Doğruyu söylediğinde övün ve siz de ona karşı dürüst olun. Sık ve başkasına zarar veren yalan, çalma ya da büyük bir korku varsa çocuk doktoruna ya
da psikoloğa danışılır.

## kufur
anahtar: kufur|kotu (soz|kelime)|ayip (soz|kelime)
baglam: cocu|oglu|kizi|yas
kaynak: genel bilgi
3–5 yaşta çocuk duyduğu kötü sözü anlamını bilmeden, tepki görmek için yineler; yaygındır ve çoğunlukla geçer. Gülmek ya da çok kızmak ilgiyi artırır.
Sakin ve kısa konuşulur: "Bu söz insanları üzer, evimizde kullanmıyoruz." Öfkesi için başka söz öğretilir: "Çok kızdım" gibi. İlk seferde görmezden
gelmek işe yarayabilir. Evdekiler ve izledikleri örnek olur. Dövmek ya da ağzına biber sürmek zararlıdır. Sözle birlikte sürekli saldırganlık varsa
uzmana danışılır.

## utangac-cocuk
anahtar: utangac|cekingen|yabanci\w*[a-z ]{0,15}(kork|agli)|kimseyle (konus|oyna)mi
baglam: cocu|oglu|kizi|bebe|yas
haric: canavar|karanlik
kaynak: genel bilgi
Utangaçlık bir mizaç özelliğidir, hastalık değildir; bebeklerde 8–9. ayda başlayan yabancı korkusu da olağandır. Çocuk zorla öne itilmez ve yanında
"o utangaç" denmez. Yeni ortama erken gidilir, yanında kalınıp alışması beklenir, önce tek bir arkadaşla kısa oyunlar kurulur, küçük adımları övülür.
Ne olacağı önceden anlatılır. Evde konuşup okulda 1 aydan uzun hiç konuşmuyorsa, göz teması ve ilgi azsa ya da korku günlük yaşamını engelliyorsa
çocuk doktoruna danışılır.

## ayrilik-kaygisi
anahtar: (benden|annesinden|yanimdan) (hic )?ayril|yapis(iyor|ik)|tuvalete bile|odadan cikinca agl\w*|pesimden
baglam: cocu|oglu|kizi|bebe|aylik|yas
haric: \besim|\bes(im|imden)\b|surekli yapisik meme|kulagi
kaynak: AAP
Ayrılık kaygısı 8. ay civarında başlar, 10–18. aylarda artar ve 2–3 yaşta azalır; size bağlandığını gösterir. Ce-ee ve saklambaç, gidenin geri
döndüğünü öğretir. Giderken gizlice kaçılmaz: kısa, güler yüzlü bir vedayla ne zaman dönüleceği söylenir ve söz tutulur. Önce kısa ayrılıklar
denenir, tanıdığı biriyle bırakılır. Tok ve uykusunu almışken ayrılmak kolaydır. Sevdiği bir oyuncak yardımcı olur. Okul çağında yoğun sürüyor ya da
kusma, karın ağrısı yapıyorsa doktora danışılır.

## hayir-deme-ve-inat
anahtar: hep hayir|hayir diyor|\binat|soz dinlemi|laf dinlemi|2 yas (krizi|sendrom)|iki yas (krizi|sendrom)
baglam: cocu|oglu|kizi|yas
kaynak: genel bilgi
1,5–3 yaşta sürekli "hayır" demek, çocuğun kendi başına karar verme isteğindendir ve sağlıklı bir gelişim basamağıdır. Evet-hayır sorusu yerine iki
seçenek sunulur: "Mavi mi kırmızı mı?" Komutlar kısa ve olumlu söylenir, geçişler önceden haber verilir. Az sayıda, açık ve değişmeyen kural konur;
güvenlikte pazarlık yapılmaz. Uyduğunda hemen övülür. Küçük inatlaşmalar görmezden gelinir. Açlık ve yorgunluk inadı artırır. Dövmek ve bağırmak işe
yaramaz, korkutur ve saldırganlığı artırır.

## odul-ve-mola
anahtar: \bmola (yontem|ver)|dusunme (kosesi|sandalye)|time ?out|odul|rusvet|cikartma tablo
baglam: cocu|oglu|kizi|yas|yontem|mola
haric: yarisma|kitap odul
kaynak: AAP
En etkili yöntem iyi davranışı hemen ve belirterek övmektir: "Oyuncağını toplaman çok yardımcı oldu." Çıkartma gibi küçük ödüller yeni alışkanlıkta kısa
süre işe yarar; şeker ve ekran ödül yapılmaz, ağlayınca susturmak için verilen ödül ağlamayı artırır. Mola, kural bozulunca çocuğu sıkıcı ama güvenli bir
yerde, yaşı kadar dakika sakinleştirmektir; 2–3 yaştan önce anlamlı değildir. Önce bir kez uyarılır, bitince konu kapatılır. Karanlık odaya kapatmak ve
utandırmak zararlıdır.

## cocuga-vurduktan-sonra
anahtar: (cocug|oglu|kizi|bebe)\w*[a-z ]{0,15}(vurdum|dovdum|tokat attim)|(vurdum|dovdum)[a-z, ]{0,20}(pisman|uzgun)|elim kalkti
uyari: Kendinizi yine tutamayacağınızı hissederseniz çocuğu güvenli bir yere bırakıp uzaklaşın; destek için ALO 183'ü arayın.
kaynak: AAP
Pişman olmak, anne babanın değişmek istediğini gösterir. Çocuktan kısa ve açık biçimde özür dilenir: vurmanın yanlış olduğu, bunun çocuğun suçu
olmadığı ve bir daha başka yol bulunacağı ona söylenir. Vurmak çocuğa zarar verir ve davranışı düzeltmez. Öfke yükselince çocuğu güvenli yerde bırakıp
birkaç dakika uzaklaşmak, su içmek ve birini aramak işe yarar. Uykusuzluk ve yalnızlık öfkeyi artırır, yardım istenir. Yineliyorsa aile hekimine ya
da psikoloğa gidilir. Çocukta ağrı, morluk ya da halsizlik varsa hemen doktora götürülür.

## hayali-arkadas
anahtar: hayali arkadas|gorunmez arkadas
baglam: cocu|oglu|kizi|yas|bebe
kaynak: AAP
Hayali arkadaş 3–6 yaşta yaygın ve olağandır; yalnızlık ya da hastalık göstermez, çocuk onunla duygularını ve ilişkileri dener. Alay edilmez, oyununa saygı
gösterilir ama yaptığı şeyin sorumluluğu hayali arkadaşa yüklenmez. Oyuna siz yön vermeyin, çocuk isterse katılın. Çoğu çocuk okul çağında kendiliğinden
bırakır. Hayali arkadaş şiddete itiyor ya da çocuğu korkutuyorsa, çocuk gerçek arkadaş hiç istemiyorsa ya da davranışı birden değiştiyse çocuk doktoruna
danışılır.

## battaniyeye-baglanma
anahtar: battaniye\w*[a-z ]{0,20}(ayril|birak|birlikte|tasi)|(oyunca[kg]|ayici[kg])\w*[a-z ]{0,10}ayrilm|uyku arkadas
baglam: cocu|oglu|kizi|yas|bebe
uyari: 1 yaşından küçük bebeğin yatağına battaniye ve yumuşak oyuncak koymayın; boğulma riski vardır.
kaynak: AAP
Battaniyeye ya da yumuşak bir oyuncağa bağlanmak küçük çocuklarda olağan ve sağlıklıdır; uykuya geçerken ve ayrılıkta çocuğu rahatlatır. Zorla alınmaz,
saklanmaz ve bununla alay edilmez; çoğu çocuk okul çağında kendisi bırakır. Aynısından bir yedek bulundurmak ve sık yıkamak işe yarar. Zamanla yalnızca
uyku ve yolculukla sınırlanabilir.

## hayvana-kotu-davranma
anahtar: (hayvan|kedi|kope[kg])\w*[a-z ]{0,20}(kotu davran|vuruyor|eziyet|canini yak|kuyrug)
baglam: cocu|oglu|kizi|yas
kaynak: genel bilgi
Küçük çocuk hayvanın canının yandığını bilmeden kuyruğunu çekebilir ya da vurabilir; bu yaşta çoğunlukla merak ve güç denemesidir. Hemen araya girilir,
"Canı yanıyor, yumuşak seviyoruz" denip açık elle okşamak gösterilir. Çocuk hayvanla yalnız bırakılmaz; tepki veren hayvan ısırabilir. Mama ya da su
verme gibi küçük görevler şefkati öğretir. Okul çağında bilerek, yineleyen biçimde acı vermek ciddi bir işarettir: çocuk şiddet görüyor ya da izliyor
olabilir, çocuk psikiyatristine başvurulur.

## renk-kalem-ve-okul-olgunlugu
anahtar: renk\w*[a-z ]{0,15}(ogren|say|bil|taniy)|kalem tut|resim yap|saymayi|sayi\w*[a-z ]{0,10}ogren|okul olgunlu|okula hazir|ilkokul\w*[a-z ]{0,15}(basla|hazir)
baglam: cocu|oglu|kizi|bebe|yas|ne zaman|olgunlu
kaynak: genel bilgi
Çocuk 1,5 yaş civarında karalar, 3 yaşta daire çizmeye başlar, 4 yaşta kalemi parmaklarıyla tutar. Renkleri 3 yaşta ayırt eder, 4 yaşta birkaçının adını
söyler; 5 yaşta 10'a kadar sayar. Okula hazır olmak harf bilmekten çok kendini anlatmak, sırasını beklemek, tuvalete tek başına gitmek ve
anneden ayrılabilmektir. Oyun, kitap, kalın boya kalemi ve günlük işlerde birlikte saymak yeter; ders gibi çalıştırmak gerekmez. Kazandığı beceriyi
yitirirse ya da belirgin geriyse doktora danışılır.

## nesne-atma-ve-agza-goturme
anahtar: (nesne|oyunca[kg]|yemek|kasi[kg]|her sey)\w*[a-z ]{0,15}(at(iyor|ar)|firlat|agz)|agzina (al|gotur|sok)
baglam: bebe|aylik|oglu|kizi|cocu
haric: hap|ilac|yuttu|pil|deterjan|sigara
kaynak: genel bilgi
Bebeğin her şeyi ağzına götürmesi dünyayı tanıma yoludur; 3–4. ayda başlar, 2 yaşa doğru azalır. 8–12. aylarda eşyaları bırakıp düşüşünü izlemesi de
neden-sonuç öğrenmesidir, yaramazlık değildir. Güvenli, yıkanabilir ve tuvalet kâğıdı rulosundan büyük oyuncaklar verilir; düğme pil, bozuk para ve balon
ulaşamayacağı yere kaldırılır. Atmaması istenen şey sakince alınır, yerine top ve kutu oyunu verilir. Bu dönemde
bebek yakından izlenir.

## down-sendromu
anahtar: \bdown (sendrom|risk|test|bebe|cocu|lu)|trizomi ?21
kaynak: NHS
Down sendromu, fazladan bir 21. kromozomla olur; anne ya da babanın yaptığı bir şeyden kaynaklanmaz. Tarama testi yalnızca olasılık verir, kesin tanı
amniyosentez gibi bir testle konur. Tanı sonrası her duygu olağandır; kararlar aceleye getirilmeden genetik danışmanla konuşulur. Çocuklar gelişim
basamaklarına daha geç ulaşır ama öğrenir, okula gider ve sevgiyle büyür. Yaklaşık yarısında kalp sorunu vardır, bu yüzden kalp ultrasonu, işitme, göz ve
tiroid kontrolleri yapılır. Erken fizik tedavi, dil terapisi ve özel eğitim çok yararlıdır.

## yarik-dudak-damak
anahtar: yari[kg] (dudak|damak)|(dudak|dama)\w* yari|tavsan dudak
kaynak: NHS
Yarık dudak ve damak sık görülen, ameliyatla düzeltilebilen bir doğum farklılığıdır; çoğunlukla annenin yaptığı bir şeyden olmaz. Dudak ameliyatı
genellikle 3–6. ayda, damak ameliyatı 6–12. ayda yapılır. Yarık dudaklı bebek çoğunlukla emebilir; yarık damaklı bebek yeterli emiş yapamayabilir, özel
yumuşak biberonla sağılmış süt verilir ve dik tutulur. Kilo alımı yakından izlenir. Kulak iltihabı ve konuşma için kulak burun boğaz ve dil terapisi
takibi gerekir. Bu konuda deneyimli bir ekibin olduğu merkeze erken başvurulur.

## pes-ekinovarus
anahtar: (aya[kg]|ayak)\w*[a-z ]{0,15}(ice donuk|carpik|yamuk)[a-z ]{0,10}dog|carpik ayak|yumru ayak|ekinovarus|clubfoot
kaynak: NHS
Doğuştan çarpık ayakta (yumru ayak) ayak içe ve aşağı dönüktür; bebeğe ağrı vermez ve annenin yaptığı bir şeyden olmaz. Tedaviye ilk 1–3 haftada, doku
yumuşakken başlanır: Ponseti yönteminde ayak nazikçe düzeltilip her hafta alçı yenilenir, 5–8 hafta sürer, çoğu bebekte küçük bir tendon işlemi eklenir.
Ardından tekrarı önlemek için özel ayakkabılı cihaz 4–5 yaşa kadar, çoğunlukla uykuda takılır. Cihazı bırakmak en sık tekrar nedenidir. Çoğu çocuk
normal yürür ve koşar. Elle kolayca düzelen ayak ise duruşa bağlıdır ve kendiliğinden geçebilir.

## depremde-bebek
anahtar: deprem\w*|afet cant|sarsinti
baglam: bebe|cocu|canta|sirasinda|aninda|olursa|ne yap
haric: siddet|nerede|kac buyuk
kaynak: AFAD
Sarsıntı sırasında koşulmaz, merdiven, balkon ve asansör kullanılmaz. Bebek yanınızdaysa göğsünüze alıp sağlam bir masanın altında ya da yanında çökün,
üzerine kapanıp başını koruyun, tutunun. Sarsıntı durunca ayakkabı giyilip dışarı çıkılır, gaz ve elektrik kapatılır. Bebeğin yatağı pencereden uzağa konur,
dolaplar duvara sabitlenir. Çantaya bez, ıslak mendil, yedek giysi, battaniye, su, ilaçları, kimlik ve aşı bilgisi konur; mama alıyorsa mama ve
temiz su eklenir. Emzirme afette en güvenli beslenmedir, sürdürülür.

## sicak-havada-bebek
anahtar: (cok )?sica[kg]\w*[a-z ]{0,25}(bebe|koru|serin)|sicak carp|gunes carp|bebe\w*[a-z ]{0,20}(serinlet|sicaktan)|klima\w*[a-z ]{0,20}|vantilator
baglam: bebe|yenidogan|cocu|aylik|oglu|kizi
haric: hamile|gebe|su sicak|corba|yemek|mama
uyari: Çok sıcak ve halsiz, uykuya eğilimli, kusan ya da bilinci bulanık çocuk için hemen 112'yi arayın.
kaynak: NHS
Sıcakta bebek 11–16 arasında güneşe çıkarılmaz, gölgede tutulur ve tek kat ince giydirilir; içeride yalnız bez yeter. Bebek arabası örtüyle kapatılmaz,
içi çok ısınır; şemsiye kullanılır. Daha sık emzirilir; 6 aydan küçük, anne sütü alan bebeğe su gerekmez, mama alana aralarda az kaynatılmış ılık su
verilebilir. Oda serinletilir: klima çok soğuğa ayarlanmaz, hava akımı bebeğe yöneltilmez. Ilık banyo rahatlatır. Bebek arabada bir an bile
bırakılmaz. Az çiş, kuru ağız ve çökük bıngıldak susuzluktur, hemen doktora gidilir.

## bebekle-araba-yolculugu
anahtar: uzun yol|araba\w* yolcul|(bebe|cocu)\w*[a-z ]{0,20}(otobus|tren)
baglam: bebe|yenidogan|cocu|aylik
haric: hamile|gebe|tutuyor|tutmasi
kaynak: AAP
Bebekle uzun yola çıkılabilir. Her yolculukta arkaya dönük oto koltuğu kullanılır, kemer altında kalın mont giydirilmez; kucakta taşınmaz. En çok 2 saatte
bir durulur, bebek koltuktan alınıp beslenir, altı değiştirilir ve sırtüstü uzatılır; araç giderken koltuktan çıkarılmaz. Oto koltuğu uyku yeri değildir,
varınca düz yatağa alınır. Yenidoğanda ve prematürede yolculuk kısa tutulur. Cam güneşliği, yedek giysi ve su alınır. Araçta sigara içilmez ve bebek
bir an bile yalnız bırakılmaz.

## bebegi-yalniz-birakma
anahtar: (evde|odada|yalniz) [a-z ]{0,15}yalniz birak|yalniz birak|evde tek basina|(cocu|oglu|kizi)\w*[a-z ]{0,15}evde yalniz
baglam: bebe|cocu|oglu|kizi|yas
kaynak: genel bilgi
Bebek ve küçük çocuk evde, arabada ya da banyoda kısa süreliğine bile yalnız bırakılmaz; markete ya da komşuya giderken yanınıza alın ya da bir
yetişkinden yardım isteyin. Aynı evde başka odadayken bebek boş ve güvenli yatağında birkaç dakika kalabilir, onu duyabilmeniz gerekir. Küçük kardeş,
çocuk yaştaki ağabey ya da ablaya emanet edilmez. 12 yaşından küçük çocuk uzun süre tek başına kalmaya hazır sayılmaz. Yardım alacak kimseniz yoksa aile
hekiminize ya da ALO 183'e danışabilirsiniz.

## bakici-ve-buyukanne
anahtar: bakici|dadi\b|(buyukanne|anneanne|babaanne|dede)\w*[a-z ]{0,15}bak(iyor|sin|acak|masi)
baglam: bebe|cocu|bakici|oglu|kizi
haric: hasta bakici|ucret|maas|fiyat
kaynak: genel bilgi
Bebeğe değişmeyen, sevgi dolu ve güvenilir bir kişinin bakması gelişimini destekler; büyükanne ya da bakıcı annenin yerini almaz. Bakıcıda deneyim,
referans, sağlık durumu ve ilk yardım bilgisi aranır; işe başlamadan birkaç gün birlikte vakit geçirilir. Kurallar yazılı ve net konuşulur: sırtüstü
uyku, bebeği asla sarsmamak, 1 yaşından önce bal vermemek, sigara içmemek, ekran, ilaç ve acil numaralar. Çocukta açıklanamayan morluk, birden başlayan
korku ya da içe kapanma ciddiye alınır.

## esle-catisma
anahtar: \besim(le|le de)?\b[a-z ]{0,30}(kavga|tartis|anlasam|soguk|uzaklas)|evlili[kg]\w*[a-z ]{0,20}(kotu|bozul|sorun)
baglam: bebe|dogum|cocu|hamile|gebe|esim
haric: bosan|dava|avukat|vur|dov|siddet|korkuyorum|tehdit
uyari: Eşiniz size vuruyor, tehdit ediyor ya da korkutuyorsa bu bir tartışma değil şiddettir; ALO 183'ü, tehlikede 112'yi arayın.
kaynak: genel bilgi
Bebekten sonra çiftlerin daha çok tartışması yaygındır; uykusuzluk, iş yükü ve az zaman etkilidir. Yorgun ya da kızgınken değil, sakin bir anda
konuşulur; "Sen hiç…" yerine "Gece kalkınca çok yoruluyorum, sabah sen alır mısın?" gibi somut istekte bulunulur. İşler açıkça bölüşülür, her gün 10
dakika bebek dışında bir şey konuşulur. Çocuğun önünde bağırılmaz. Biriniz sürekli mutsuz ya da öfkeliyse doğum sonrası depresyon olabilir. Çözülemiyorsa
aile danışmanı yardımcı olur.

## aile-buyukleri-karismasi
anahtar: (kayinvalide|kaynana|annem|babaannesi|anneannesi|akraba|herkes)\w*[a-z ]{0,30}(karis|elestir|mudahale|ogut|baski)
baglam: bebe|cocu|dogum|kayinvalide|kaynana|hamile|gebe
haric: siddet|vur|dov
kaynak: genel bilgi
Aile büyüklerinin bebeğin bakımına karışması çok yaygındır ve yorucudur; çoğu iyi niyetlidir ama bilgisi eski olabilir. Kısa ve kararlı bir yanıt işe
yarar: "Teşekkür ederim, doktorumuz böyle önerdi." Eşinizle önce ikiniz karar verin, kendi ailesine o söylesin. Yardım isteyeceğiniz işi siz belirleyin:
yemek ya da ütü gibi. Bal, su, kundak, tuzlama ve yüzüstü yatırma gibi zararlı önerilerde geri adım atılmaz. Sınır koymak saygısızlık değildir. Sürekli
üzgün ya da baskı altındaysanız destek alın.

## uvey-ebeveyn
anahtar: uvey (anne|baba|cocu|kardes|kiz|og[lu])|esimin (onceki|ilk) (evlili|cocu)
kaynak: genel bilgi
Üvey çocukla bağ kurmak zaman ister, çoğunlukla yıllarla ölçülür; hemen sevmesi ya da "anne" demesi beklenmez. Önce güvenilir bir yetişkin olarak birlikte
hoş vakit geçirilir, disiplini ilk dönemde öz ebeveyni üstlenir. Öbür ebeveyni hakkında kötü konuşulmaz, onu sevmesi size ihanet sayılmaz. Kurallar
eşinizle birlikte belirlenir ve bütün çocuklara eşit uygulanır. Öfke ve mesafe kişisel algılanmaz. Çocuk uzun süre içine kapanır, okulu bozulur ya da
evde sürekli çatışma olursa aile danışmanı yardımcı olur.

## bebek-kan-grubu
anahtar: kan grub\w*
baglam: bebe|cocu|yenidogan|kimden
haric: uyusmaz|\brh\b|negatif
kaynak: genel bilgi
Bebeğin kan grubu anne ve babadan gelen genlerle belirlenir, ikisinden de farklı olabilir: örneğin A ve B grubu anne babanın çocuğu A, B, AB ya da 0
olabilir. İki 0 grubu ebeveynin çocuğu ise 0 olur. Kesin sonuç kan testiyle öğrenilir; annenin kan grubu 0 ya da Rh negatifse doğumda kordon kanından
bakılır, öbür bebeklerde rutin değildir. Kan grubu kişiliği ve sağlığı belirlemez. Bebekte ilk gün başlayan ya da hızla artan sarılık kan uyuşmazlığından
olabilir, hemen doktora gidilir.

## karin-sisligi-bebekte
anahtar: karn\w*[a-z ]{0,15}(sis\b|sis(ti|kin)|davul|gergin)
baglam: bebe|yenidogan|aylik|oglu|kizi|cocu
haric: hamile|gebe|dogumdan sonra
uyari: Karın sert ve gergin, bebek yeşil kusuyor, kaka ya da gaz yapamıyor ya da çok halsizse hemen acile gidin.
kaynak: AAP
Bebeklerin karnı beslenme sonrası yuvarlak ve dolgun görünür; karın kasları zayıf olduğundan bu olağandır. Beslenmeler arasında yumuşak olmalıdır. Gazdan
şişen karın için bebek beslenince dik tutulup gazı çıkarılır, karnı saat yönünde ovulur, bacaklarına bisiklet hareketi yaptırılır. Birkaç gün kaka
yapmayan ama yumuşak kaka yapan, emen ve neşeli bebekte çoğunlukla sorun yoktur. Kilo almıyor, sık kusuyor ya da karnı giderek büyüyorsa doktora
gösterilir.

## asiri-besleme
anahtar: kusana kadar|asiri besl|doydugunu (anla|bilm)|fazla (mama|sut) (ver|ic)|cok (mama|sut) (iciyor|emiyor)
baglam: bebe|aylik|haftalik|yenidogan|oglu|kizi
haric: inek
kaynak: WIC
Emzirilen bebek çoğunlukla doyunca bırakır; memeyi yalnız açlıktan değil rahatlamak için de ister. Çok hızlı akan süt ya da biberon ise gerektiğinden fazla
almasına ve kusmasına yol açabilir. Başını çevirmesi, ağzını kapaması, ellerini gevşetmesi ve yavaşlaması doyduğunu gösterir; biberonu bitirmesi için
zorlanmaz. Biberon yataya yakın tutulur, sık ara verilir, yavaş akışlı emzik seçilir. Doyduktan sonra emmek istiyorsa emzik ya da kucak denenebilir. Fışkırır
gibi ya da yeşil kusma varsa hemen doktora gidilir.
