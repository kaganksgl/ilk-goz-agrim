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
haric: emerken|dogdu|aylik bebe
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
haric: kahverengi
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
anahtar: \buca[kg]|ucus|seyahat|yolculu|emniyet kemeri|kemer tak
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
haric: su ic|\bgaz|kolik
kaynak: ACOG; NHS
Doğumun başladığını gösteren belirtiler: düzenli aralıklarla gelen, giderek sıklaşan ve şiddetlenen,
dinlenmekle ya da pozisyon değiştirmekle geçmeyen kasılmalar; suyun gelmesi; kanlı-mukuslu akıntı (nişan).
Yalancı sancılar (Braxton Hicks) düzensizdir, sıklaşmaz ve dinlenince geçer. İlk doğumda kasılmalar 5
dakikada bir gelip bir saattir böyle sürüyorsa hastaneye gidilir; su geldiyse ya da kanama varsa beklenmez.
Nişan, rahim ağzını kapatan mukus tıkacının atılmasıdır; doğumun yaklaştığını gösterir ama doğum günler
sonra da başlayabilir.

## epidural
anahtar: epidural|agrisiz dogum
haric: bas(i|im)? (cok )?agri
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
haric: atoni
kaynak: DSÖ; Sağlık Bakanlığı
Lohusalık, doğumdan sonraki yaklaşık 6 haftalık (40 günlük) dönemdir; bu sürede rahim eski boyutuna döner.
Doğum sonrası kanama (loşi) ilk günlerde kırmızı ve boldur, giderek azalır ve genellikle 4–6 hafta içinde
biter. Doğum sonrası kontrol yaklaşık 6. haftada yapılır. Cinsel ilişki için genellikle kanamanın bitmesi
ve dikişlerin iyileşmesi beklenir; bu yaklaşık 6 haftadır. Saatte birden fazla pedi dolduran kanama, kötü
kokulu akıntı, ateş ya da büyük pıhtılar olursa hemen başvurulmalıdır.

## adet-ve-yeni-gebelik
anahtar: dogum\w* sonra\w*[a-z ]{0,15}(hamile|gebe) kal\w*|\badet|regl|(tekrar|yeniden) (hamile|gebe)|emzir\w*[a-z ]{0,25}(hamile|gebe) kal|iki gebeli[kg] aras
anahtar: korunma|dogum kontrol
haric: bayram|\bdusuk (yap|sonra|olan)|\bdusukten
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
haric: tekrar tekrar yas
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
haric: \bapne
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
haric: surup|ilac|bilgisayar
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
anahtar: meme uc|(gogs|gogus|meme|uc)\w*[a-z ]{0,15}catla|memeye[a-z ]{0,25}yerles|nasil emzir|kavra|emerken[a-z ]{0,30}(aci|agri)|gogs\w*[a-z ]{0,25}(sert|kizar|agri|hassas)|mastit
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
haric: bal (rengi|sarisi)|kabu[kg]
anahtar: \bbal(i|a|in|dan|la|li|ini)?\b
kaynak: DSÖ; AAP; CDC
Bal, bebek botulizmi riski nedeniyle 1 yaşından (12 aydan) önce hiçbir biçimde verilmez: emziğe ya da ağza
sürmek, mamaya ya da yiyeceklere katmak da buna dahildir. Öksürük için de 1 yaşından küçük bebeğe bal
verilmez. 1 yaşından sonra verilebilir.

## su
anahtar: \bsu(yu)? (ver|ic)|\bsu(ya)? ihtiyac
haric: dogum sanci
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
haric: (kedi|kopek|hayvan|polen|bahar|ilac|antibiyotik)\w*[a-z ]{0,20}alerji|cig yumurta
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
anahtar: kac saat uyu|ne kadar uyu|gunde\w*[a-z ]{0,25}uyu|gece\w*[a-z ]{0,30}(uyan|uyu)|ogle uykusu|gunduz uykusu|uyku suresi
haric: gece bezi|hamile|gebe
kaynak: AASM; AAP
Yenidoğanlar günde toplam 14–17 saat uyur; uyku kısa aralıklara bölünmüştür ve 2–3 saatte bir beslenmek
için uyanırlar. Gece uyanmaları ilk aylarda normaldir; birçok bebek 3–6. aylar arasında gece 5–6 saat
kesintisiz uyumaya başlar. 4–12 aylık bebekler günde 12–16 saat, 1–2 yaş arası çocuklar 11–14 saat uyur.
Öğle uykusu çoğu çocukta 3–5 yaş arasında biter.

## guvenli-uyku
anahtar: sirt ?ustu|yuz ?ustu|karin ustu|hangi pozisyon\w*[a-z ]{0,25}(uyu|yat)|nasil yatir|\byan\w* yat
anahtar: yasti[kg]|yorgan|ayni (yata[kg]|oda)|(birlikte|beraber) uyu|bebe[kg] yatagi|yatag\w*[a-z ]{0,25}(oyunca[kg]|nasil olmali|ne koy)|ani bebe[kg] olum
anahtar: oda\w*[a-z ]{0,20}(derece|sicakli[kg])|kac derece\w*[a-z ]{0,10}uyu|guvenli\w* uyu|nasil\w* uyut
haric: klima|hamile|gebe|sagil|\bsut\b|\bmama\b
kaynak: AAP; Sağlık Bakanlığı
Güvenli uyku kuralları: bebek 1 yaşına kadar her uykuda sırtüstü yatırılır; yüzüstü ya da yan yatırılmaz.
Yatak sert ve düz olmalı; içinde yastık, yorgan, yan koruyucu ve oyuncak bulunmamalıdır. Bebeğin en az ilk
6 ay ebeveynle aynı odada ama kendi yatağında uyuması önerilir; aynı yatakta ya da koltukta birlikte uyumak
ani bebek ölümü riskini artırır. Oda sıcaklığı 20–22 °C olmalı, bebek fazla giydirilmemeli, yanında sigara
içilmemelidir. Uyanıkken ve gözetim altında yüzüstü yatırmak (karın üstü zaman) ise kasları güçlendirir ve
önerilir.

## banyo
anahtar: banyo|yika(ma|n|y)
haric: yikan\w*[a-z ]{0,8}agl|hamile|gebe|sebze|meyve|lohusa|dogumdan sonra|dogum sonra|dogum yap|kiyafet|giysi|camasir|\bbit
kaynak: DSÖ; AAP
Yenidoğanı haftada 2–3 kez yıkamak yeterlidir; her gün banyo cildi kurutabilir. Göbek kordonu düşene kadar
silme banyosu, düştükten sonra küvet banyosu yapılır. Su sıcaklığı 37–38 °C olmalıdır; su önce dirsekle ya
da termometreyle kontrol edilir. Bebek banyoda, sığ suda bile, bir an için dahi yalnız bırakılmaz: boğulma
saniyeler içinde ve sessizce olur.

## gobek
anahtar: gobe[kg]
haric: disari cik|fitig|hamile|\bgebe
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
anahtar: \basi(lar|si|yi|ya|dan|lari|nin)?\b|asilan|kizami[kg]|karma asi|hepatit
haric: emzirirken|emziriyorum|hamile|gebe|otizm\w* (belirti|nasil|nedir|erken)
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
haric: erken kapan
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
anahtar: bebe\w*[a-z ]{0,5}meme\w*[a-z ]{0,8}sut (gel|cik)\w*|(yenidogan|bebe)\w*[a-z ]{0,25}\b(gogus|gogs)\w*[a-z ]{0,15}(sis|sert|kabar)|(yenidogan|bebe)\w*[a-z ]{0,25}gogs\w*[a-z ]{0,10}sut gel|(kiz bebe|bebe|yenidogan)\w*[a-z ]{0,20}(pembe|kanli|beyaz) akinti|cadi sutu|bebe\w*[a-z ]{0,10}meme(si|leri) sis|kiz bebe\w*[a-z ]{0,10}(akinti|kan gel)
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
haric: anne karn|hamile|gebe|kedi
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
haric: gobe[kg]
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
haric: kemer\w*[a-z ]{0,10}(cozuyor|cikariyor|takmiyor|istemiyor)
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
haric: bilgisayar|telefon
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
haric: uykusunda (yuru|gez)|spinal|epidural|sinir|dinlem|hamile|gebe|uykuda\w* (yuru|gez)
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
anahtar: (telefon|internet|oyun) bagimli\w*|ekran|televizyon|\btv\b|tablet|cizgi film|telefon\w*[a-z ]{0,20}(izle|oyna|bak)
haric: devril|sabitle|oyun konsol|yakin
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
anahtar: \bagli(yor|ma|masi|yan|r)|\baglar\b|\bagliyo|sakinles|susmuyor|huzursuz|bebe\w*[a-z ]{0,15}mizmiz\w*
haric: banyo\w*[a-z ]{0,8}agl|yikan\w*[a-z ]{0,8}agl|odadan cikinca|pesimden|gebe|hamile|^(?!.*\bagliyo(r)?\b).*\bagliyorum
kaynak: AAP; CDC
Bebekler en çok açlık, gaz, ıslak bez, yorgunluk, sıcak ya da soğuk olma ve kucak ihtiyacı nedeniyle ağlar.
Sakinleştirmek için: ihtiyaçlarını kontrol edin, kundağa sarar gibi sarmalayın, kucakta hafifçe sallayın,
"şşş" sesi ya da beyaz gürültü kullanın, ten tene temas kurun ya da bebeği arabasında gezdirin. İlk aylarda
akşamları artan ağlama normaldir. Ağlama sizi çok zorlarsa bebeği güvenli bir yere sırtüstü bırakıp birkaç
dakika uzaklaşmak doğrudur; bebek asla sarsılmaz. Ateş, kusma, beslenmeyi reddetme ya da alışılmadık tiz
bir ağlama varsa doktora başvurulur.

## tirnak
anahtar: tirna[kg]
haric: tirna\w* (bat|kemir|isir)|tirna[kg]\w* ye|makyaj|protez|\boje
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
haric: sark|\bkarma asi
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
haric: tup mide|mide kucult|emzir|lohusa|dogumdan sonra|dogum yap|dusuk|tup bebek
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
haric: cocu[kg]|oglum|kizim|dogustan|dogum\w* sonra|topuk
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
haric: ikiz|ucuz
kaynak: NHS
Tek başına bebek büyütmek yorucudur; zorlanmak yetersizlik değildir. Bebek için en önemlisi sevgi ve ilgi gösteren
bir bakım verendir. Yakınlardan somut işler istemek (yemek, alışveriş, bir saat bebeğe bakmak), bebek uyuyunca
dinlenmek ve başka annelerle görüşmek yükü azaltır. Aile sağlığı merkezindeki ebe ve hemşireden, sosyal destek için
ALO 183 hattından yardım istenebilir. Mutsuzluk 2 haftadan uzun sürerse doktora başvurulur.

## kardes-kiskancligi
anahtar: kardes\w*[a-z ]{0,30}(kiskan|vur|alis|hazirla|tanistir)|kiskan(iyor|cli|di|ma)|(buyuk|ilk) (cocugum|oglum|kizim)[a-z ]{0,30}(bebe|kardes)
haric: arkadas|esim|kocam
kaynak: AAP; NHS
Yeni bebek gelince büyük çocuğun kıskanması, altına kaçırması ya da biberon istemesi gibi bebeksi davranışlara dönmesi
normaldir ve geçicidir. Her gün yalnızca ona ayrılan kısa bir zaman, küçük görevler (bez getirmek, şarkı söylemek) ve
duygusunu kabul etmek işe yarar; "sen artık büyüksün" diye azarlamak önerilmez. Küçük çocuk bebeğe istemeden
zarar verebileceği için ikisi yan yanayken bir yetişkin yanlarında durur.

## ofke-nobeti
anahtar: markette\w*[a-z ]{0,20}|her seyi istiyor\w*[a-z ]{0,20}agl\w*|ofke nobet|ofke kriz|iki yas (sendrom|kriz)|2 yas (sendrom|kriz)|kendini yere at|inatlas|tuttur(uyor|ma)
kaynak: NHS
Öfke nöbetleri genellikle 18 ay civarında başlar, 2–3 yaşta çok yaygındır ve 4 yaşına doğru belirgin biçimde azalır.
Nöbet sırasında sakin kalmak, çocuğun kendine zarar vermeyeceğinden emin olmak ve geçmesini beklemek önerilir;
bağırmak ya da vurmak işe yaramaz, "hayır" denen şeye nöbet yüzünden izin verilmez. Açlık ve yorgunluğu önlemek,
küçük seçenekler sunmak azaltır. Nefesini tutup bayılıyor ya da kendine zarar veriyorsa doktora başvurulur.

## gece-teroru
anahtar: gece ter[oe]r|uykuda[a-z ]{0,20}(cigli|bagir)|gece[a-z ]{0,20}ciglik|kabus|uykuda\w* (yuru|gez)|uyurgezer
haric: \bdogum|hamile|\bgebe|uykusuz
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
haric: bobre[kg]|\baraba(da|yla)|araba tut|gebe|hamile|anne sut\w* (cikar|artir)
kaynak: NHS
Bebeklerin beslendikten sonra biraz süt çıkarması (reflü) çok yaygındır ve çoğunlukla 1 yaşına kadar geçer. Beslenirken ve
sonrasında dik tutmak, sık sık gazını çıkarmak yardımcı olur; bebek yine sırtüstü yatırılır. Mutlu ve kilo alan bebekte
tedavi gerekmez. Kilo almıyorsa, 6 aydan sonra ilk kez başladıysa ya da 1 yaşından sonra sürüyorsa doktora başvurulur.
Fışkırır gibi, yeşil ya da kanlı kusma veya beslenmeyi reddetme varsa hemen başvurulur.

## ishal
anahtar: \bishal|sulu kaka|cok sik kaka
haric: hamile(yim|yken|likte)|\bgebe(yim|yken|likte)|kope[kg]|\bkedi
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
anahtar: \bakinti|\bmantar (enfeksiyon|oldu|var|tedavi|nasil|gec)|vajina\w* (kasin|mantar)|pamukcuk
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
haric: saman|alerji|asi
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
anahtar: (gebeli[kg]|hamileli[kg]) test|test\w* ne zaman (yap|pozitif)|hamile (oldugumu|miyim|olabilir miyim)[a-z ]{0,15}(anla|\bbil(ir|e)|\b)|hamile miyim|adet\w* gecik|gebeli[kg] belirti|hamileli[kg] belirti
haric: bilmeden|farkinda olmadan|\d\.? ?hafta\w* (gebelik|hamilelik) belirti|belirti\w*[a-z ]{0,12}(yok|kaybol|gecti)|dis gebeli|film cek|rontgen|tarama|seker|ikili|uclu|tup bebek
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
haric: beslenme canta|deprem|afet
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
haric: lohusa\w* (banyo|dus|yikan)|sezaryen|makine|kumas|bebe[kg]\w* (banyo|yika)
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
haric: sevdir|hamileyim|gebeyim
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
anahtar: (vur|isir)(uyor|iyor|iyo\b|uyo\b|ma|dugun)|sinir koy|cocu\w*[a-z ]{0,15}disiplin|disiplin\w*[a-z ]{0,15}cocu|cocu\w* vur(mak|ulur)|tokat|ceza ver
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
haric: \bbalik|hamile|gebe|emzir|emziren|alerji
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
anahtar: iyi (bir )?anne\w*[a-z ]{0,10}(degil|hissetm)\w*|uykusuzluktan|\bbitkinim|tukendim|cok yoruldum|yalniz hissed|yalnizi?m|kimse(yle|m) (gorus|yok|konus)|yetersiz (hissed|anne)|kotu (bir )?anneyim|sikismis hissed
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
haric: migren|basla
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
anahtar: karn\w*[a-z ]{0,10}cizgi\w*|(siyah|koyu|kahverengi) cizgi|gebelik maskesi|melazma|(yuz|cilt)\w*[a-z ]{0,20}leke|leke\w*[a-z ]{0,20}(yuz|cilt)|koyulas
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
anahtar: mama\w* (redded|almiyor|istemiyor|icmiyor)\w*|mama\w*[a-z ]{0,20}(degistir|hangi|marka|secim|iyi)|hangi mama|hipoalerjenik|(keci|soya)\w* mama|keci sutu mama|gaz yapmayan mama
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
haric: kahvalti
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
haric: ameliyat\w*[a-z, ]{0,20}(anlat|hazirl|kork)|hamileyim|gebeyim|kocam|esim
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
anahtar: tuvalet\w*[a-z ]{0,15}yan(iyor|ma)\w*|idrar\w*[a-z ]{0,12}(yan|enfeksiyon|koku|kanli|turuncu|yolu|bulanik)|cis\w*[a-z ]{0,12}(yan|koku|kanli|turuncu)|bez\w*[a-z ]{0,15}(turuncu|pembe leke)
baglam: bebe|cocu|oglu|kizi|yenidogan
haric: pembe|turuncu|hamileyim|gebeyim|gebelikte|hamilelikte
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
haric: apandis|hamileyim|gebeyim|gebelikte|hamilelikte|adet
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
anahtar: (penis|vajina)\w*[a-z ]{0,10}(elli|oyna|dokun)\w*|cinsel organ|cinselli[kg]|bebek(ler)? nasil oluyor|pipi\w*|mahrem|kendi bedenine dokun|masturbasyon
baglam: bebe|cocu|oglu|kizi|yas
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
haric: ogretmen|doktor|palyaco|supurge|asansor|igne|sunnet|hamileyim|gebeyim|zarar|esim|kocam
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
anahtar: dogum plan|dogum kurs|gebe (okul|egitim|sinif)|hamile\w* (egitim|kurs(u|lari)?\b|okul|sinif)|dogum\w* hazirlik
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
haric: istemiyor|redded|agri|kizar|sert|kitle|hamile|gebe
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
haric: tetanos|hamile|sezaryen|agz|dogum|sunnet|gobe|pisik|meme|yatak|dikis atil|yarayan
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
haric: dondurma|peynir|emzir|\bmg\b|\bdoz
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
anahtar: \bmakyaj|masaj|\boje|kalici makyaj|botoks|manikur|cilt bakim|deodorant|parfum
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
anahtar: boyu\w*[a-z ]{0,15}uza\w*|(cok|cok da) zayif|boy\w*[a-z ]{0,15}(kisa|uzam|gecer mi)|kisa boylu|yasit\w*[a-z ]{0,15}(kucu[kg]|kisa)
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
haric: kasi[kg]|hap|ilac|yuttu|pil|deterjan|sigara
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
anahtar: (cok )?sica[kg]\w*[a-z ]{0,25}(bebe|koru|serin)|sicak carp|gunes carp|bebe\w*[a-z ]{0,20}(serinlet|sicaktan)|\bklima\w*[a-z ]{0,20}|vantilator
baglam: bebe|yenidogan|cocu|aylik|oglu|kizi
haric: klima|vantilator|hamile|gebe|su sicak|corba|yemek|mama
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
anahtar: bakici|\bdadi(si|m|ya)?\b|(buyukanne|anneanne|babaanne|dede)\w*[a-z ]{0,15}bak(iyor|sin|acak|masi)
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

## gebelikte-carpinti-ve-terleme
anahtar: (kalp|kalbim)\w*[a-z ]{0,15}(carp|hizli at)\w*|\bcarpinti\w*|\b(cok|asiri) terli\w*|terleme\w*|sica[kg] bas(iyor|ma)\w*
baglam: gebe|hamile
haric: bebe[kg]in kalp|bebe[kg]imin kalp|kalp atis
uyari: Çarpıntıya göğüs ağrısı, belirgin nefes darlığı ya da bayılma eklenirse hemen 112'yi arayın.
kaynak: Cleveland Clinic
Gebelikte kan miktarı arttığı için kalp daha hızlı çalışır; ara sıra çarpıntı ve daha çok terleme yaygındır, çoğunlukla zararsızdır. Yavaşça oturup
dinlenmek, su içmek, kafeini azaltmak ve ince, pamuklu giyinmek rahatlatır. Çarpıntı sıklaşıyor, uzuyor ya da şiddetleniyorsa doktora söylenir;
kansızlık ve tiroid için kan tahlili istenebilir. Önceden kalp hastalığı olan gebe beklemeden doktorunu arar.

## gebelikte-legen-ve-siyatik-agrisi
anahtar: (pelvis|pelvi[kg]|legen|kasi[kg] kemi)\w*[a-z ]{0,20}(agri|sanci|aci)\w*|siyati\w*[a-z ]{0,15}(agri\w*)?|(yururken|yata[kg]ta donerken|merdiven)\w*[a-z ]{0,20}(kasi[kg]|legen|agri)\w*
baglam: gebe|hamile
kaynak: NHS
Gebelikte leğen kemiği eklemlerinde ağrı olabilir; yürürken, merdiven çıkarken ve yatakta dönerken artar. Bebeğe zarar vermez ama erken
başvurmak ağrının uzamasını önler: doktor fizyoterapiste yönlendirebilir, leğen kemiği kemeri önerebilir. Küçük adım atmak, tek ayak üstünde
durmamak, oturarak giyinmek, dizleri birleştirip yatakta dönmek ve bacak arasına yastık koymak rahatlatır. Kalçadan bacağa vuran ağrı siyatik
olabilir. Bacakta güçsüzlük, makat çevresinde uyuşma ya da idrarı tutamama olursa hemen acile gidilir.

## gebelikte-kaburga-agrisi
anahtar: kaburga\w*[a-z ]{0,20}(agri|aci|bat|tekme)?\w*
baglam: gebe|hamile
haric: kiril|dustum|trafik
uyari: Sağ kaburga altında geçmeyen ağrı gebelik zehirlenmesi belirtisi olabilir; aynı gün, baş ağrısı ya da görme bozukluğu varsa hemen hastaneye gidin.
kaynak: NHS
Son aylarda büyüyen rahim ve bebeğin tekmeleri kaburgalarda ağrı yapabilir. Dik oturmak, sırtı yastıkla desteklemek, bol giyinmek, sık konum
değiştirmek ve yan yatmak rahatlatır. Bebek leğene inince çoğunlukla azalır. Ağrı nefes alırken artıyor, tek noktada ve şiddetliyse ya da ateş
varsa doktora başvurulur.

## gebelikte-goz-ve-lens
anahtar: goz kurulu\w*|goz\w*[a-z ]{0,12}kuru\w*|\blens\w*|goz numara\w*
baglam: gebe|hamile
haric: bulani[kg]|karar|gormuyor|cift gor
uyari: Bulanık görme, ışık çakması ya da görme kaybı olursa hemen hastaneye gidin; gebelik zehirlenmesi belirtisi olabilir.
kaynak: genel bilgi
Gebelikte gözler kuruyabilir ve lens rahatsız edebilir; bu çoğunlukla doğumdan sonra düzelir. Lens süresini kısaltmak, gözlük takmak ve
ekrana bakarken sık göz kırpmak rahatlatır. Göz damlası eczacıya ya da doktora gebe olduğunuz söylenerek seçilir. Göz numarası geçici olarak
değişebildiği için yeni gözlük ve lazer ameliyatı genellikle doğum sonrasına bırakılır.

## gebelikte-koku-hassasiyeti
anahtar: koku\w*[a-z ]{0,20}(hassas|rahatsiz|dayanam|mide)\w*|kokusundan
baglam: gebe|hamile
haric: idrar|akinti|kotu kokulu
kaynak: genel bilgi
Gebeliğin ilk aylarında kokulara duyarlılığın artması çok yaygındır ve çoğunlukla mide bulantısıyla birlikte, ilk 3–4 ayın sonunda azalır.
Mutfağı havalandırmak, yemekleri soğuk ya da ılık yemek, yemek pişirme ve çöp atma işini başkasına bırakmak, parfüm kullanmamak ve taze limon
koklamak rahatlatabilir. Kokular yüzünden yemek yiyemiyor, kilo veriyor ya da içtiğinizi çıkarıyorsanız doktora başvurun.

## gebelikte-duygu-degisimi-ve-uzuntu
anahtar: (tartis|agla|uzul|sinirlen)\w*[a-z ,]{0,30}bebe\w*[a-z ]{0,15}(zarar|etkile)\w*[a-z ]{0,10}|(duygu\w*|ruh hali\w*)[a-z ]{0,15}(dalgalan|degis)\w*|cok (agliyorum|alingan|sinirliyim)|her seye agl\w*|(uzul|stres|sinirlen|aglama|kavga)\w*[a-z ]{0,25}(bebe\w*)?[a-z ]{0,15}(zarar|etkile)\w*|stres\w*
baglam: gebe|hamile
haric: vur|siddet|dov|dogumdan sonra
kaynak: NHS; ACOG
Gebelikte hormonlar, yorgunluk ve kaygı yüzünden kolay ağlamak ve çabuk sinirlenmek normaldir. Ara sıra üzülmek, ağlamak ya da tartışmak
bebeğe zarar vermez; bunun için kendinizi suçlamayın. Dinlenmek, hafif yürüyüş, duygunuzu güvendiğiniz biriyle paylaşmak ve yavaş nefes almak
iyi gelir. Haftalarca süren ağır stres ise hem size hem gebeliğe iyi gelmez. Üzüntü ya da kaygı iki haftadan uzun sürüyorsa, uykuyu ve iştahı
bozuyorsa doktora söyleyin; gebelikte de tedavi edilir.

## gebelikte-ruya
anahtar: ruya\w*|kabus\w*[a-z ]{0,20}(goruyorum|gorme)\w*
baglam: gebe|hamile
haric: tabir|\byorum(u|la)|ne anlama|cocugum|oglum|kizim
kaynak: genel bilgi
Gebelikte daha canlı, tuhaf ya da korkutucu rüyalar görmek yaygındır: uyku sık bölündüğü için rüyalar daha çok hatırlanır, doğum ve bebekle
ilgili kaygılar da rüyaya girer. Rüyalar bebeğe bir şey olacağını göstermez. Yatmadan önce haber izlememek, sakin bir rutin ve kaygıları
gündüz biriyle konuşmak iyi gelir. Kâbuslar uyumanızı engelliyorsa ya da yaşadığınız kötü bir olayı yineliyorsa doktora söyleyin.

## gebelikte-horlama
anahtar: horl\w*
baglam: gebe|hamile
haric: cocu|bebe[kg]im|oglum|kizim|esim
kaynak: genel bilgi
Gebelikte burun içi şiştiği ve kilo arttığı için horlamak yaygındır; doğumdan sonra çoğunlukla geçer. Yan yatmak, başı biraz yükseltmek ve
yatmadan önce burna serum fizyolojik sıkmak azaltır. Uykuda nefesiniz duruyor, boğulur gibi uyanıyor, sabah baş ağrısıyla kalkıyor ya da gündüz
çok uykulu oluyorsanız doktora söyleyin: uyku apnesi tansiyonu yükseltebilir ve tedavi edilir.

## karin-ne-zaman-cikar
anahtar: karn?\w*[a-z ]{0,15}(ne zaman (cik|belli|buyu)|kucu[kg]|cok buyu[kg]|belli (olmuyor|olur))\w*|gobe\w* ne zaman (cik|belli)\w*
baglam: gebe|hamile|\bkarnim|hafta
haric: agri|dogumdan sonra|dogum yapt
kaynak: NHS
Karın çoğunlukla ilk gebelikte 16–20. haftalarda, sonraki gebeliklerde daha erken belli olur. Boy, kilo, karın kasları ve bebeğin duruşu
görünümü değiştirir; karnın dışarıdan küçük ya da büyük görünmesi bebeğin büyüklüğünü göstermez, cinsiyeti de belli etmez. Bebeğin
büyümesi kontrolde rahim ölçümü ve ultrasonla izlenir. Karnınız haftalardır hiç büyümüyorsa ya da birden çok büyüdüyse bir sonraki kontrolü
beklemeden doktora sorun.

## bebegin-asagi-inmesi
anahtar: bebe\w*[a-z ]{0,20}(asagi|lege?n\w*|kanal\w*) (in|yerles|gir)\w*|bas\w* (asagi )?(kanala|legene) (gir|yerles|in)\w*|angaje\w*
haric: kaka|plasenta
kaynak: genel bilgi
İlk gebelikte bebeğin başı çoğunlukla doğumdan 2–4 hafta önce leğene yerleşir; sonraki gebeliklerde bu ancak doğum başlayınca olabilir. Bebek
inince nefes almak ve yemek yemek kolaylaşır, leğende baskı ve sık idrara çıkma artar. Başın inmesi doğumun hemen başlayacağı anlamına gelmez,
inmemiş olması da tek başına sorun değildir. 37. haftadan önce aşağı doğru baskıyla birlikte düzenli kasılma, bel ağrısı ya da akıntı artışı
olursa hemen hastaneye başvurulur.

## gebelikte-konser-ve-gurultu
anahtar: konser\w*|gurultu\w*|yuksek ses\w*|dugun\w*[a-z ]{0,20}(git|muzik|ses)\w*|dans et\w*
baglam: gebe|hamile
haric: tarih|bilet
kaynak: CDC
Gebelikte ara sıra bir konsere ya da düğüne gitmek genellikle sorun değildir. Hoparlörden uzak durmak, ara vermek, su içmek, sıcak ve kalabalık
yerde uzun kalmamak ve oturacak yer bulmak yeterlidir. Kulak tıkacı sizi korur ama bebeğe giden sesi azaltmaz; bu yüzden sürekli çok yüksek
gürültüde kalmak önerilmez. İşyerinde sesini duyurmak için bağırmak gereken bir gürültü varsa işveren ve doktorla konuşup daha sessiz bir yer
istenir.

## gebelikte-egilme-ve-merdiven
anahtar: \begil(mek|ip|irken|me|iyorum)?\w*|merdiven\w*|comel\w*|ev isi\w*|supurge yap\w*|kollar\w* (yukari|kaldir)\w*
baglam: gebe|hamile
haric: dustum|dusme|agri|cocu[kg]um dus
kaynak: genel bilgi
Sorunsuz bir gebelikte eğilmek, merdiven çıkmak ve hafif ev işi bebeğe zarar vermez; bebek su kesesi içinde korunur. Kolları yukarı kaldırmak da
kordonu dolamaz. Karın büyüdükçe denge değişir: belden değil dizlerden çömelin, yavaş kalkın, merdivende tırabzana tutunun ve kaymayan ayakkabı
giyin. Yüksekten bir şey almak için sandalyeye çıkmayın. Baş dönmesi, kasılma, kanama ya da belirgin ağrı olursa durup doktorunuzu arayın.

## gebelikte-kucaga-cocuk-alma
anahtar: (cocu[kg]\w*|oglum\w*|kizim\w*|bebe[kg]imi|yegen\w*|buyu[kg]\w*)[a-z ]{0,20}(kuca\w*|kaldir\w*|tasi\w*)
baglam: gebe|hamile
haric: araba|\buca[kg]|dogunca|yenidogan
kaynak: genel bilgi
Sorunsuz bir gebelikte küçük çocuğunuzu ara sıra kucağınıza almak genellikle sakıncalı değildir. Dizlerinizi bükerek çömelin, çocuğu bedeninize
yakın tutun ve bacak gücüyle kalkın; belden eğilip kaldırmayın, uzun süre taşımayın. Oturup kucağınıza almak ya da yanınıza çağırmak daha
rahattır. Kanama, erken doğum riski, kısa rahim ağzı ya da plasentanın aşağıda olması gibi bir durum varsa kaldırmadan önce doktora sorun.
Kaldırırken ağrı ya da kasılma olursa bırakın.

## gebelikte-sutyen
anahtar: sutyen\w*
haric: emzir
baglam: gebe|hamile|gebelik
kaynak: genel bilgi
Gebelikte göğüsler ilk aylardan başlayarak büyür, bu yüzden sütyen bedenini ara sıra yeniden ölçtürmek gerekir. Geniş askılı, pamuklu, göğsü
tam kavrayan ve sıkmayan bir sütyen rahattır; balen göğse batmıyorsa zararlı değildir. Gece isterseniz yumuşak, balensiz sütyen takabilirsiniz.
Emzirme sütyeni son ayda, içine göğüs pedi sığacak biraz boşlukla alınır. Göğüste ele gelen kitle ya da kanlı akıntı varsa doktora gösterin.

## gebelikte-kina
anahtar: \bkina\b|\bkina (yak|gece)\w*|hint kinasi
baglam: gebe|hamile|emzir|lohusa|bebe
kaynak: genel bilgi
Gebe kadın eline ya da saçına katkısız, doğal kına sürebilir; bu, karnındaki bebeğe zarar vermez. Doğal kına kahverengi-turuncu boyar. "Siyah kına" ya da "hemen boyayan" kına
kullanılmaz: içindeki PPD adlı boya ciltte ağır yanık ve alerji yapabilir. Önce küçük bir yerde deneyin, kokusu mide bulandırırsa hava alan yerde sürün. G6PD eksikliği (bakla hastalığı) olan
kına kullanmaz. Doğan bebeğin eline ve başına ise kına yakılmaz. Kabarma ya da su toplama olursa doktora başvurun.

## pasif-sigara
anahtar: pasif ici\w*|sigara duman\w*|(esim|kocam|evde|yanimda|kayin\w*)[a-z ]{0,25}sigara\w*|ucuncu el duman
kaynak: CDC; DSÖ
Sigara dumanı içmeyenlere de zarar verir. Gebelikte dumana maruz kalmak bebeğin düşük kilolu ve erken doğma riskini artırır; bebekte ani bebek
ölümü, bronşit, kulak iltihabı ve astım riski yükselir. Pencere açmak ya da başka odada içmek yetmez: ev ve araba bütünüyle dumansız tutulur.
İçen kişi dışarıda içer, sonra üstünü değiştirip ellerini yıkar ve bebekle aynı yatakta yatmaz. Eşiniz bırakmak isterse Alo 171 Sigara Bırakma
Danışma Hattı ücretsiz destek verir.

## gebelikte-et-ve-deniz-urunleri
anahtar: (sucu[kg]|salam|sosis|pastirma|\bjambon|ton bali[kg]|midye|karides|kalamar|cig ?er|ciger|kokorec|sakatat|deniz urun)\w*
baglam: gebe|hamile
haric: emzir|astar|akciger|karaciger (hasta|test|enzim)|agri
kaynak: NHS
Gebelikte sucuk, salam ve pastırma yalnızca iyice pişirilince yenebilir; çiğ ya da soğuk yenmez. Ciğer ve ciğer ezmesi A vitamini çok yüksek
olduğu için yenmez. Midye, karides ve kalamar iyi pişmişse yenebilir; çiğ olanı ve sokakta bekleyen midye dolma riskli olduğundan yenmez. Ton
balığı cıva nedeniyle sınırlanır: haftada en çok 4 orta boy konserve. Kılıç balığı ve köpek balığı yenmez. Bunlardan birini bilmeden yediyseniz
paniklemeyin; ateş, titreme, kusma ya da ishal olursa doktora başvurun.

## gebelikte-gunluk-beslenme
anahtar: protein\w*[a-z ]{0,25}(ne|yemeli|kac|al|icin)?\w*|kahvalti\w*[a-z ]{0,20}(ne|yemeli)?\w*|(tahin|pekmez|tursu|aci (yemek|biber|yiyo)|baharat|cikolata|ceviz|kuruyemis)\w*|nasil beslen\w*|beslenme (listesi|program)\w*|ne yemeliyim
baglam: gebe|hamile
haric: cikolata|gebelik sekeri|kan sekeri|emzir|kilo ver
kaynak: NHS
Gebelikte iki kişilik yemek gerekmez; çeşitli yemek yeterlidir. Her gün protein alınır: yumurta, iyi pişmiş et, tavuk ve balık, mercimek, nohut,
yoğurt, kuruyemiş. İyi bir kahvaltı tam pişmiş yumurta, pastörize peynir, tam tahıllı ekmek, domates ve meyveden oluşabilir. Tahin yenebilir;
pekmez ve çikolata şekerlidir, az yenir. Turşu tuzlu olduğundan ölçülü yenir. Acı yemek bebeğe zarar vermez ama mide yanmasını artırabilir. Son
3 ayda günde yaklaşık 200 kalori fazlası yeter, bu iki dilim ekmek kadardır.

## gebelikte-disarida-yemek
anahtar: disari\w*[a-z ]{0,10}(yemek|yiye|yedim)\w*|restoran\w*|lokanta\w*|sokak lezzet\w*|\b(doner\b|lahmacun|pide|hamburger|pizza)\w*
baglam: gebe|hamile
kaynak: NHS
Gebelikte dışarıda yemek yenebilir; temiz, işlek ve yemeği taze pişiren yerler seçilir. Sıcak servis edilen, içine kadar pişmiş yemekler güvenlidir:
çorba, ızgara, pide, lahmacun, iyi pişmiş döner. Uzun süre açıkta bekleyen salata ve mezelerden, çiğ köfteden, az pişmiş etten, çiğ yumurtalı
sos ve tatlılardan kaçının. Salatanın iyi yıkandığından emin değilseniz pişmiş sebze isteyin. Yemekten sonra ateş, kanlı ishal ya da durmayan
kusma olursa beklemeden doktora başvurun.

## gebelikte-ishal-ve-gaz
anahtar: ishal\w*|\bgaz(im|dan|li)?\b[a-z ]{0,20}|siskinli\w*|karnim sis\w*
baglam: \bhamile(yim|yken|likte)?\b|\bgebe(yim|yken|likte)?\b
haric: bebe[kg]im\w* (ishal|gaz)|odem|ayak|el(im|ler)|yuz
kaynak: NHS
Gebelikte bağırsaklar yavaşladığı için gaz ve şişkinlik yaygındır: az ve sık, yavaş yemek, yürümek, gazlı içeceği ve gaz yapan yiyeceği azaltmak
iyi gelir. İshalde en önemlisi sıvı kaybını yerine koymaktır: sık sık su, ayran, tuzlu çorba içilir; ishal kesici ilaç doktora sorulmadan
alınmaz. İshal 2 günden uzun sürerse, kan ya da ateş varsa, idrar azalıp koyulaştıysa ya da karında düzenli kasılma, bebek hareketinde azalma
olursa hemen başvurulur.

## gebelikte-hpv-ve-smear
anahtar: \bhpv\w*|genital sigil\w*|smear\w*|rahim agzi (yara|test|kanser)\w*
baglam: gebe|hamile|gebelik|dogum
haric: \basi(si|yi|lar)?\b
kaynak: genel bilgi
HPV çok yaygındır ve çoğu kadında gebeliği etkilemez, bebeğe geçmesi nadirdir. Genital siğiller gebelikte büyüyebilir; tedaviyi doktor seçer,
evde siğil ilacı kullanılmaz. Siğil tek başına sezaryen nedeni değildir, ancak doğum yolunu kapatıyorsa düşünülür. Zamanı gelen smear testinin
gebelikte mi yoksa doğumdan yaklaşık 3 ay sonra mı yapılacağına doktor karar verir. Rahim ağzı yarası denen durum gebelikte sıktır ve çoğunlukla
zararsızdır, ama gebelikte her kanama doktora gösterilir.

## gebelikte-zona
anahtar: \bzona\w*
kaynak: NHS
Suçiçeği geçirdiyseniz ya da aşılıysanız zonalı birinin yanına gidebilirsiniz, risk düşüktür; yalnızca kabarcıklara, havlusuna ve giysisine dokunmayın. Suçiçeği geçirmediyseniz ya da
bilmiyorsanız zonalı kişiden uzak durun; yakın temas olduysa döküntüyü beklemeden aynı gün doktorunuzu arayın. Zonayı gebeyken siz geçirirseniz bebeğe zarar vermesi beklenmez, ama döküntü
başlayınca hemen doktora başvurun: gebelikte kullanılabilen virüs ilacı erken başlanırsa daha etkilidir. Yüzde ya da göz çevresinde zona acildir.

## gebelikte-safra-ve-bobrek-tasi
anahtar: (safra|bobre[kg])\w*[a-z ]{0,15}(tas|kum|agri|sanci)\w*
baglam: gebe|hamile
uyari: Şiddetli yan ya da üst karın ağrısı, ateş, titreme, kusma veya sararma varsa beklemeden acile gidin.
haric: bobre\w* (hasta|yetmez)
kaynak: Cleveland Clinic
Gebelikte safra ve böbrek taşı ağrısı görülebilir. Safra taşı ağrısı çoğunlukla yağlı yemekten sonra sağ üst karında, böbrek taşı ağrısı ise yanda
ve kasığa doğru dalga dalga olur. Tanı bebeğe zararsız olan ultrasonla konur; çoğu taş ağrı kesici ve sıvı ile izlenir, ilacı doktor seçer. Bol
su içmek ve yağlı yemekten kaçınmak iyi gelir. Bu ağrılar gebelik zehirlenmesi ya da erken doğum sancısıyla karışabilir, bu yüzden evde
beklenmez.

## gebelikte-onceden-diyabet
anahtar: (diyabet|seker) (hasta\w*|liyim|im var)|diyabetli\w*|diyabetim\w*|insulin\w*|tip ?(1|2) diyabet\w*
baglam: gebe|hamile
haric: kac unite|doz|gebelik sekeri|cocu[kg]um
kaynak: NHS; Sağlık Bakanlığı
Gebelikten önce diyabeti olan kadınların çoğu sağlıklı bebek doğurur, ama kan şekerinin gebe kalmadan önce ve ilk haftalarda dengede olması çok
önemlidir. Gebe kalmayı planlarken ya da gebe olduğunuzu öğrenir öğrenmez diyabet doktorunuzu arayın: ilaçlar değişebilir, folik asit reçeteyle
daha yüksek miktarda verilir. İlaç ya da insülin kendiliğinden kesilmez. Göz ve böbrek kontrolleri yapılır, bebek daha sık ultrasonla izlenir.
Şeker düşüklüğünün belirtilerini yakınlarınıza da öğretin.

## talasemi-tasiyiciligi
anahtar: talasemi\w*|akdeniz (anemi|kansizli)\w*|ora[kg] hucre\w*
kaynak: NHS; Sağlık Bakanlığı
Akdeniz anemisi (talasemi) taşıyıcısı olmak hastalık değildir; yalnızca hafif kansızlık yapabilir. Önemli olan eşin de taşıyıcı olup olmadığıdır:
yalnız biri taşıyıcıysa bebek hasta olmaz, taşıyıcı olabilir. İkisi de taşıyıcıysa her gebelikte bebeğin hasta doğma olasılığı yüzde 25'tir. Bu
yüzden eş de kan testi yaptırır; ikisi de taşıyıcıysa gebelikten önce ya da gebeliğin ilk haftalarında genetik danışma alınır, bebeğe tanı testi
yapılabilir. Taşıyıcı, demir eksikliği kanıtlanmadan demir ilacı kullanmaz.

## sma-taramasi
anahtar: \bsma\b[a-z ]{0,25}(test|tara|tasiyici|hasta)?\w*|spinal muskuler
kaynak: Sağlık Bakanlığı
SMA, kasları güçsüzleştiren kalıtsal bir hastalıktır. Anne ve baba sağlıklı ama ikisi de taşıyıcıysa her gebelikte bebeğin hasta olma olasılığı yüzde
25'tir. Sağlık Bakanlığı evlenecek çiftlere aile sağlığı merkezinde ücretsiz taşıyıcılık testi yapar, yenidoğan bebeklere de tarama uygular. Test
yaptırmadıysanız gebeyken de doktorunuza sorabilirsiniz; ikiniz de taşıyıcı çıkarsanız genetik danışma verilir. Erken tanı tedaviyi çok daha
etkili kılar. Bebekte gevşeklik, başını tutamama ya da zayıf emme varsa beklemeden doktora gidin.

## akraba-evliligi
anahtar: (esim|kocam)\w*[a-z ]{0,10}(amca|dayi|hala|teyze|kuzen)\w*[a-z ]{0,10}|akraba evlili\w*|(kuzen|amca|teyze|dayi|hala)\w*[a-z ]{0,20}evli\w*|esim\w*[a-z ]{0,10}akraba\w*
kaynak: Sağlık Bakanlığı
Akraba evliliğinde doğan çocukların çoğu sağlıklıdır, ama eşler aynı hastalık genini taşıyabildiği için kalıtsal hastalık riski artar; yakınlık arttıkça
risk de artar. Gebe kalmadan önce, gebeyseniz en kısa sürede genetik danışma alın ve ailedeki hastalıkları, erken bebek kayıplarını anlatın.
Taşıyıcılık testleri yapılabilir, gebelik daha ayrıntılı ultrasonla izlenir. Bebeğin topuk kanı ve işitme taramaları mutlaka tamamlanır. Bu durum
kimsenin suçu değildir.

## rahim-sekli
anahtar: (cift|ters|kalp|perdeli|septumlu|bolmeli|tek boynuzlu) rahim\w*|rahm?im\w* (ters|cift|kalp|perdeli)\w*|rahm?im\w*[a-z ]{0,8}perde|bikorn\w*
kaynak: Tommy's
Rahimde perde olması, çift ya da kalp biçimli rahim doğuştan gelen farklılıklardır. Bunlarla sağlıklı gebelik mümkündür, ama düşük, erken doğum ve bebeğin ters durması daha sıktır; bu
yüzden gebelik daha yakından izlenir. Yineleyen düşükte perdenin küçük bir ameliyatla alınması doktorla konuşulur. Rahmin yalnızca geriye dönük ("ters") olması ise bunlardan ayrıdır: normaldir,
gebe kalmayı ve doğumu genellikle etkilemez. Kasılma, kanama ya da akıntı artışı olursa hemen başvurulur.

## ense-kalinligi
anahtar: ense (kalinli|sefaf)\w*[a-z ]{0,20}(kac)?\w*|ense olcum\w*
kaynak: genel bilgi
Ense kalınlığı 11–14. haftalarda, ikili testle birlikte ultrasonda ölçülür. Bebek büyüdükçe arttığı için tek bir "normal" sayı yoktur; 3,5 mm ve üzeri
çoğunlukla artmış sayılır. Artmış ölçüm bebeğin hasta olduğunu göstermez, yalnızca Down sendromu, kalp ve başka sorunlar için daha ayrıntılı
incelemeye neden olur; bu bebeklerin birçoğu sağlıklı doğar. Sonuç yaş ve kan testiyle birlikte yorumlanır. Gerekirse anne kanından DNA testi,
koryon villus örneklemesi ya da amniyosentez ve ayrıntılı kalp ultrasonu önerilir.

## ayrintili-ultrason
anahtar: (detayli|ayrintili|4 ?boyutlu|dort boyutlu|3 ?boyutlu|renkli) (ultrason|usg)\w*[a-z ]{0,20}(ne zaman|zarar|yapil|gerek)?\w*
kaynak: genel bilgi
Ayrıntılı (detaylı) ultrason 18–22. haftalarda yapılır; bebeğin beyni, kalbi, omurgası, böbrekleri, kolları ve bacakları tek tek incelenir. Her sorunu
gösteremez, ama önemli olanların çoğunu yakalar. 3 ve 4 boyutlu ultrason bebeğin yüzünü gösterir; ışın içermez, bilinen bir zararı yoktur, ama
tıbben şart değildir ve ayrıntılı incelemenin yerini tutmaz. Yalnızca hatıra için uzun ve sık çekim önerilmez. Bebek uygun durmuyorsa biraz
yürüyüp yeniden denenir ya da başka güne bırakılır.

## bebek-iri
anahtar: bebe\w*[a-z ]{0,20}(\biri\b|iriymis|cok (buyu[kg]|kilolu)|kilosu (fazla|buyu[kg]))\w*|\biri bebe\w*|makrozomi\w*
haric: yasinda|aylik
kaynak: NHS
Ultrasondaki kilo bir tahmindir ve belirgin ölçüde yanılabilir; "iri" denen bebeklerin çoğu normal kiloda ve normal yolla doğar. İri bebek
gebelik şekeriyle ilgili olabilir, bu yüzden şeker testi önemlidir. Doğum yaklaşınca doktorunuzla seçenekleri konuşun: doğumu beklemek, 39.
haftadan sonra başlatmak ya da bebek çok iriyse ve diyabet varsa sezaryen. Bebeği küçültmek için diyet yapılmaz; şekerli içecekleri azaltmak
ve yürümek iyidir.

## bebekte-bobrek-genislemesi
anahtar: bobre[kg]\w*[a-z ]{0,20}(genisle|buyume|genis|sis)\w*|hidronefroz\w*|pelvikaliektazi\w*|reflu\w* bobre[kg]
kaynak: genel bilgi
Anne karnında bebeğin böbreğinde hafif genişleme (hidronefroz) sık görülür ve çoğu bebekte doğumdan önce ya da ilk aylarda kendiliğinden geçer.
Gebelikte ultrasonla izlenir. Doğumdan sonra ilk ultrason çoğunlukla 2. günden sonra yapılır, bir de birkaç hafta sonra yinelenir; bu
kontrolleri atlamamak önemlidir. Orta ve ağır genişlemede çocuk nefrolojisi ya da ürolojisi ek inceleme ister. Doğduktan sonra ateş, kusma, emmeme
ya da çok az ve damla damla çiş olursa hemen doktora gidilir.

## plasenta-yaslanmasi
anahtar: plasenta\w*[a-z ]{0,15}(yaslan|kireclen|olgunlas|grade|evre)\w*
uyari: 36. haftadan önce görüldüyse kontrolleri aksatmayın; bebeğin hareketleri azalırsa ya da kanama olursa hemen hastaneye gidin.
kaynak: genel bilgi
36. haftadan önce plasentada kireçlenme görülürse doktor bebeğin büyümesini, suyunu ve kan akımını (Doppler) daha sık ölçer; bu, bebeğin zarar gördüğü anlamına gelmez, yalnızca yakın izlem
gerekir. 36. haftadan sonra ise kireçlenme beklenen bir değişikliktir ve bebek iyi büyüyorsa genellikle önemli değildir. Sigara plasentayı erken yıpratır, bırakmak önemlidir. Evde yapılabilecek
özel bir tedavisi yoktur.

## gun-asimi
anahtar: (dogum (tarihi|gunu)\w*|gunum|\bgun\w*)[a-z ]{0,15}(gecti|geciyor|asti|asimi)\w*|gun asim\w*|\b4[12]\b\.? ?hafta\w*|hala dogurmadim|dogum gecik\w*
baglam: gebe|hamile|dogum|hafta|dogur
haric: adet|regl|asi
uyari: Bebeğin hareketleri azalırsa günü beklemeden hemen hastaneye gidin.
kaynak: NHS
Bebeklerin çok azı tam tahmini günde doğar; 42. haftaya kadar doğum beklenebilir. 40. haftadan sonra kontroller sıklaşır, bebeğin kalp atışı ve suyu
izlenir. Rahim ağzı muayenesinde zarların sıyrılması doğumu başlatabilir. 41. haftadan sonra plasentanın yetmeme riski arttığı için genellikle
41–42. haftalar arasında doğumun başlatılması önerilir. Beklerken yürümek ve dinlenmek iyidir; hint yağı ve bitkisel karışımlar kullanılmaz.

## suni-sanci
anahtar: suni (sanci|agri)\w*[a-z ]{0,20}|dogum\w* (baslatil|baslatma|induksiyon)\w*|induksiyon\w*|balon (tak|ile dogum|yontem)\w*
haric: neden basla|kendiliginden
kaynak: NHS; NICE
Suni sancı, doğumun ilaçla başlatılması ya da hızlandırılmasıdır. Gün aşımında, su gelip sancı başlamayınca, tansiyon ya da şeker sorununda ve bebek
iyi büyümediğinde önerilir. Önce rahim ağzını yumuşatan fitil ya da balon uygulanabilir, sonra damardan ilaç verilir; bebeğin kalbi sürekli izlenir.
Kasılmalar doğal başlayan doğuma göre daha sık ve ağrılı olabilir, epidural istenebilir. Başlaması 1–2 gün sürebilir. Nedenini, seçenekleri ve
işe yaramazsa ne olacağını doktorunuza sorun.

## dogumda-muayene-ve-lavman
anahtar: lavman\w*|(vajinal|alttan|el ile|elle) muayene\w*|dogumda[a-z ]{0,15}(kaka|tiras|muayene)\w*|kasi[kg] tiras\w*
haric: bebe[kg]e|kabiz
kaynak: DSÖ
Doğumda ıkınırken biraz kaka gelmesi çok olağandır; ebeler buna alışıktır, hemen temizlenir ve çoğu kadın fark etmez. Bu yüzden her gebeye lavman ve
kasık tıraşı yapılması artık önerilmez. Vajinal muayene rahim ağzının açıklığını anlamak içindir; doğum eyleminde genellikle 4 saatte bir yapılır
ve onayınız alınmalıdır. Nedenini sorabilir, ara verilmesini, perde çekilmesini ya da kadın sağlık çalışanı isteyebilirsiniz. Ağrı olursa söyleyin,
nefes verip kasları gevşetmek kolaylaştırır.

## dogumda-neler-olur
anahtar: dogum\w*[a-z ]{0,15}(evre|asama|neler (hissed|olur|yasan))\w*|dogum(un)? nasil (olur|ilerler|gerceklesir)|dogum ani\w*|ikinma\w*
haric: kaka|kabiz|bebe[kg]im
kaynak: NHS
Doğum üç evredir. Birincisinde kasılmalar rahim ağzını 10 santime kadar açar; ilk doğumda saatler sürer, yürümek, konum değiştirmek ve yavaş nefes
yardımcı olur. İkincisinde makatta güçlü baskı ve ıkınma isteği gelir, bebek doğar; baş çıkarken yanma ve gerilme hissedilir, ebenin söylediği anda
kısa kısa üflemek yırtığı azaltır. Üçüncüsünde plasenta çıkar, çoğunlukla yarım saat içinde. Titreme, bulantı ve ağlama olağandır. Bebek iyiyse hemen
göğsünüze konur.

## plasentanin-cikmasi
anahtar: plasenta\w*[a-z ]{0,20}(cikmaz|cikmadi|cikma|parca|icerde|iceride|kal(di|ir))\w*|es\w* icerde kal\w*
uyari: Doğumdan sonra saatte bir pedi dolduran kanama, bayılma hissi ya da ateş varsa hemen 112'yi arayın.
kaynak: DSÖ
Plasenta çoğunlukla bebek doğduktan sonraki 30 dakika içinde çıkar. Bunu kolaylaştırmak ve kanamayı azaltmak için doğumdan hemen sonra bacağa ya da
damara ilaç verilir. Çıkmazsa doktor, ağrı kesici ya da anesteziyle elle çıkarır. İçeride parça kalırsa kanama uzar, büyük pıhtılar, kötü kokulu
akıntı, ateş ya da karın ağrısı olur; bu durumda beklemeden hastaneye gidilir, ultrasonla bakılır.

## ebe-ve-doktor
anahtar: \bebe(ler|nin|yle|si)?\b[a-z ]{0,20}(fark|ne (yapar|is)|dogum|doktor)\w*|\bdoula\w*
haric: ebe bulma|saklambac
kaynak: DSÖ
Ebe, gebelik izlemi, normal doğum, lohusalık ve yenidoğan bakımı konusunda eğitim almış sağlık çalışanıdır; sorunsuz gebelikte izlem yapar ve doğumda
yanınızda olur. Kadın doğum doktoru da izlem ve doğum yapar; riskli gebelik, ameliyat, vakum ve sezaryen onun işidir. İkisi birlikte çalışır.
Doula ise sağlık çalışanı değildir; doğumda duygusal ve bedensel destek verir, muayene ve tedavi yapmaz. Ebenize aile sağlığı merkezinden
ulaşabilirsiniz.

## sperm-sayisi
anahtar: sperm\w*[a-z ]{0,20}|erke[kg]\w* kisirli\w*|varikosel\w*
haric: bankasi
kaynak: NHS
Sperm sayısının düşük çıkması çocuk olmayacağı anlamına gelmez; birçok çift kendiliğinden gebe kalır. Tek test yetmez, sayı dalgalandığı için birkaç
hafta ile üç ay sonra yinelenir. Sigarayı bırakmak, alkolü azaltmak, fazla kiloyu vermek, sıcak küvet, sauna ve dizüstü bilgisayarı kucakta
kullanmaktan kaçınmak yardımcı olur; etkisi yaklaşık 3 ayda görülür. Kas yapıcı hormonlar üretimi durdurabilir. Düzenli ilişkiye karşın 1 yılda, kadın 35
yaşın üstündeyse 6 ayda gebelik olmazsa ikiniz birlikte doktora başvurun.

## rahim-filmi
anahtar: rahim filmi\w*[a-z ]{0,20}|\bhsg\b\w*|histerosalpingo\w*
kaynak: Cleveland Clinic
Rahim filmi (HSG), tüplerin açık olup olmadığını gösteren kısa bir röntgendir; adet bittikten sonraki ilk günlerde, gebelik yokken yapılır. Çoğu kadın
birkaç dakika süren adet sancısı gibi bir ağrı duyar, bazılarında daha güçlü olabilir; öncesinde alınacak ağrı kesiciyi doktorunuza sorun. Sonra 1–2
gün hafif lekelenme ve sancı olağandır. Yanınızda biri olması iyi gelir. İyot ya da ilaç alerjiniz varsa söyleyin. Ateş, kötü kokulu akıntı, artan
ağrı ya da çok kanama olursa hemen başvurun.

## gebelik-oncesi-hazirlik
anahtar: (hamile|gebe) kalmadan once\w*[a-z ]{0,30}|(gebeli[kg]|hamileli[kg]) oncesi\w*[a-z ]{0,20}|hamileli[gk]e hazirli\w*|bebe[kg] (planliyor|dusunuyor|istiyor)u[mz]\w*
haric: dogum kontrol|kilo hamile
kaynak: CDC; Sağlık Bakanlığı
Gebe kalmayı planlarken en az bir ay önceden folik asit başlanır. Doktor kontrolünde kan sayımı, kan grubu, şeker, tiroid, hepatit B ve kızamıkçık
bağışıklığına bakılır; eksik aşı varsa tamamlanır, kızamıkçık ve suçiçeği aşısından sonra bir ay gebe kalınmaz. Taşıyıcılık testleri (talasemi, SMA)
konuşulur. Sürekli kullandığınız ilaçları kesmeden doktora sorun. Sigara ve alkol bırakılır, sağlıklı kiloya yaklaşılır, diş tedavileri
tamamlanır. Eşin sigarayı bırakması da önemlidir.

## gebelik-araligi
anahtar: ikinci (cocu[kg]|bebe[kg]|gebeli[kg])\w*[a-z ]{0,25}(ne zaman|hazir|dusun|yap)?\w*|(iki|kardes)\w* (cocu[kg] )?aras\w*[a-z ]{0,15}(kac|yas|yil)\w*|kardes\w*[a-z ]{0,10}yas fark\w*|yas farki kac
haric: normal dogum|hazir miyim|sevebil|sevemez|karar|kiskan|dovus|kavga
kaynak: DSÖ; ACOG
Yeni gebelik için doğumdan sonra 18–24 ay beklemek önerilir; bedenin demir ve folik asit depoları dolar. 6 aydan kısa arada erken doğum ve düşük doğum
ağırlığı riski artar. Sezaryen olduysanız yaranın iyileşmesi için süreyi doktorla konuşun. İdeal bir kardeş yaş farkı yoktur: yakın yaşta olanlar
birlikte oynar ama bakım yorucudur, fark büyüyünce büyük çocuk yardım eder ama ilgi alanları ayrılır. Sağlığınız, desteğiniz ve bütçeniz hazır
olduğunda doğru zamandır.

## emzirirken-gebelik
anahtar: (hamile|gebe)(yken|yim|likte|lik)\w*[a-z ,]{0,30}emzir\w*|emzir\w*[a-z ,]{0,20}(hamileyim|gebeyim|hamile oldu|gebe oldu)\w*|tandem\w*
haric: hamile kalir|kalinir|kalabilir|gebe kal
kaynak: HSE; La Leche League
Sorunsuz bir gebelikte büyük çocuğu emzirmeye devam edebilirsiniz; düşük yaptığına dair kanıt yoktur. Meme uçları duyarlı olabilir, süt 4–5. aydan sonra
azalıp tadı değişebilir; bazı çocuklar kendiliğinden bırakır. Emen çocuk 1 yaşından küçükse kilosu izlenir, mama gerekebilir. Düşük ya da erken
doğum öyküsü, kanama, kasılma veya ikiz gebelik varsa önce doktora sorulur. Doğumdan sonra ikisi birlikte emzirilebilir; ilk süt için önce yenidoğan
emzirilir. Yeterince yemek, su ve dinlenme önemlidir.

## dogumdan-sonra-araba-ve-disari
anahtar: dogum\w*[a-z ]{0,20}(araba|direksiyon)\w*[a-z ]{0,15}|sezaryen\w*[a-z, ]{0,20}(araba|direksiyon)\w*|(lohusa|kirki)\w*[a-z ]{0,20}(disari|evden|gez|market)\w*[a-z ]{0,10}
kaynak: NHS
Lohusanın 40 gün evden çıkmaması gerekmez: kendinizi iyi hissedince kısa yürüyüşler iyi gelir, ruh halini de düzeltir. Kalabalık ve hasta insanlardan
uzak durmak yeterlidir. Araba kullanmak için ağrısız oturabilmek, arkaya dönebilmek ve ani fren yapabilmek gerekir; normal doğumdan sonra bu birkaç
gün ya da hafta, sezaryenden sonra çoğunlukla 4–6 hafta sürer. Uyku veren ağrı kesici alırken ve çok uykusuzken araba kullanılmaz. Kemer
takılır, sigortanın kuralı sorulur.

## rahim-sarkmasi
anahtar: (rahim|mesane|idrar kesesi|vajina)\w*[a-z ]{0,10}sark\w*|vajina\w*[a-z ]{0,20}(sis|agirli[kg]|dolgunlu[kg]|ele gel|bir sey (cik|in|sark))\w*|asagida agirli[kg]\w*
haric: bebe[kg]
kaynak: NHS
Doğumdan sonra kaslar gevşediği için rahim, idrar kesesi ya da bağırsak vajinaya doğru sarkabilir. Aşağıda ağırlık, dolgunluk ya da ele gelen bir
şişlik hissedilir, gün sonunda artar. Hayatı tehdit etmez ve çoğu kadında ilk aylarda düzelir. Her gün Kegel egzersizi yapmak, ağır kaldırmamak,
kabızlığı ve öksürüğü önlemek, fazla kiloyu vermek yardımcı olur; etkisi 6–12 haftada görülür. Doktor muayenesi gerekir: fizyoterapi, halka
(pesser) ya da ameliyat seçenekleri vardır.

## dogum-travmasi
anahtar: dogumu[a-z ]{0,20}yeniden yas\w*|dogumu tekrar tekrar yas\w*[a-z ,]{0,20}(kabus)?|dogum\w*[a-z ]{0,15}travma\w*[a-z ]{0,30}|dogum\w*[a-z ]{0,25}(aklimdan cikm|unutam|gozumun onun|tekrar tekrar|kabus)\w*[a-z ]{0,15}
haric: hamileyim|gebeyim
kaynak: NHS
Doğum beklenenden zor geçtiyse bunun etkisinde kalmak sizin güçsüzlüğünüz değildir. Doğumu yeniden yaşar gibi olmak, kâbuslar, sürekli tetikte
hissetmek, hastaneden ya da konuşmaktan kaçmak ve suçluluk doğum sonrası travma belirtisi olabilir. Güvendiğiniz birine anlatın; doktorunuzdan
doğumda ne olduğunu açıklamasını isteyebilirsiniz. Belirtiler bir aydan uzun sürüyor ya da bebekle ilişkinizi etkiliyorsa ruh sağlığı uzmanına
başvurun: travmaya yönelik terapi (EMDR, bilişsel davranışçı terapi) çok işe yarar.

## istemsiz-kotu-dusunceler
anahtar: (kotu|korkunc|istemsiz|tuhaf) (dusunce|seyler|goruntu)\w*[a-z ]{0,25}|akl?i\w*[a-z ]{0,20}(kotu|korkunc)\w*[a-z ]{0,20}|bebe\w*[a-z ]{0,20}zarar ver\w*[a-z ]{0,15}(kork|dusun)\w*
baglam: bebe|dogum|lohusa|cocu
haric: hamileyim|gebeyim
uyari: Zarar vermek istediğinizi hissediyor, sesler duyuyor ya da buna inanmaya başlıyorsanız bebeği güvendiğiniz birine verip hemen 112'yi arayın.
kaynak: IOCDF; DSÖ
"Ya bebeği düşürürsem, ya zarar verirsem" gibi istemeden gelen korkutucu düşünceler yeni annelerin çoğunda olur. Sizi dehşete düşürmesi bunu
istemediğinizi gösterir; kötü anne olduğunuz anlamına gelmez. Düşünceyi bastırmaya çalışmayın, "bu yalnızca bir düşünce" deyip geçmesine izin verin,
uyku ve yardım isteyin. Bunu utanmadan doktorunuza anlatın. Düşünceler çok sıklaşıyor, bebeğe bakmaktan kaçınmanıza ya da sürekli denetlemenize yol
açıyorsa takıntı ya da depresyon olabilir ve tedavi edilir.

## dogum-sonrasi-panik
anahtar: pani[kg] (ata[kg]|oluyorum|bozuk)\w*[a-z ]{0,20}
haric: hamileyim|gebeyim|gebelikte|hamilelikte
uyari: İlk kez olan göğüs ağrısı, nefes darlığı ya da bayılma panik sanılmamalı; hemen 112'yi arayın.
kaynak: genel bilgi
Panik atakta birden yoğun korku, çarpıntı, titreme, terleme ve nefes alamama hissi gelir; genellikle 10 dakikada en yoğun olur, sonra geçer. Doğumdan
sonra uykusuzluk ve kaygıyla sık görülebilir. Bebeği güvenli yatağına koyup oturun, burundan yavaşça alıp ağızdan daha uzun verin, çevrenizdeki beş
şeyi sayın. Kafeini azaltın, uykuyu paylaşın. Ataklar yineleniyor ya da evden çıkmaktan, bebekle yalnız kalmaktan kaçıyorsanız doktora başvurun;
emzirirken de tedavi edilir.

## bebegi-ziyaret
anahtar: ziyaret(ci|cil)\w*[a-z ]{0,25}|misafir\w*[a-z ]{0,25}|herkes\w*[a-z ]{0,10}(kuca[kg]|op)\w*
baglam: bebe|yenidogan|dogum|lohusa
haric: hastane ziyaret saat
kaynak: AAP
Ziyaretçi istememek hakkınızdır; ilk haftalarda dinlenmek ve emzirmeyi oturtmak önceliklidir. "Biraz toparlanınca haber vereceğiz" demek yeterlidir, bunu
eşiniz söyleyebilir. Gelenler az kişi ve kısa kalır, bebeğe dokunmadan önce ellerini yıkar, sigara içip gelmez, bebeği öpmez. Ateşi, öksürüğü,
ishali ya da uçuğu olan gelmez. Yakın aile boğmaca ve grip aşılarını tamamlarsa bebek korunur. Yardım isteyen misafirden yemek ya da ev işi
istemek ayıp değildir. 3 aydan küçük bebekte ateş olursa hemen doktora gidin.

## rahim-sancisi-emzirirken
anahtar: emzir\w*[a-z ]{0,25}(karn|rahim|kasi[kg]|kasil|sanci|kramp)\w*[a-z ]{0,20}(gir|agri|sanci|kasil)?\w*|dogum\w* sonra\w*[a-z ]{0,20}(sanci|kasilma|kramp)\w*
haric: gogus|meme (ucu|agri)|hamileyim|gebeyim
kaynak: genel bilgi
Emzirirken karında adet sancısı gibi kasılma olması normaldir: emzirme oksitosin salgılatır, rahim kasılıp küçülür ve kanama azalır. İlk günlerde en
güçlüdür, ikinci ve sonraki doğumlarda daha çok hissedilir, çoğunlukla bir hafta içinde geçer. Emzirmeden önce idrar yapmak, karna ılık uygulama ve
yavaş nefes rahatlatır; emzirirken alınabilecek ağrı kesiciyi doktora ya da eczacıya sorun. Ağrı artıyor, ateş, kötü kokulu akıntı ya da çok kanama
varsa hemen başvurun.

## hizli-gelen-sut
anahtar: sut\w*[a-z ]{0,15}(cok )?(hizli|fiskir|tazyikli)\w*[a-z ]{0,15}|\b(emerken|emiyor|emzirirken)[a-z ]{0,20}(genzine kac|oksur|tiksir|yutam)\w*
baglam: sut|emzir|\bem(er|iyor|zir)|meme
haric: inek sutu|morar|nefes al
kaynak: La Leche League
Süt hızlı geldiğinde bebek öksürebilir, memeyi bırakıp ağlayabilir ve gaz yutabilir. Arkaya yaslanıp bebeği göğsünüzün üstüne yüzüstü almak ya da onu
dik tutmak akışı yavaşlatır. İlk fışkıran sütü bir havluya akıtıp sonra yeniden tutturun, sık sık ara verip gazını çıkarın, çok acıkmadan emzirin. Süt
fazlaysa gereksiz sağmayın, bu üretimi artırır. Çoğu bebek birkaç haftada alışır. Her beslenmede öksürüyor, kilo almıyor ya da emerken morarıyorsa
doktora gidin.

## emzirirken-spor
anahtar: emzir\w*[a-z, ]{0,20}\b(spor|egzersiz|kos|yuzme|pilates|yoga|fitness)\w*
kaynak: ACOG; La Leche League
Emzirirken spor yapabilirsiniz; orta düzeyde egzersiz sütün miktarını ve tadını etkilemez. Önce emzirmek ya da sağmak göğüsleri rahatlatır; destekli bir
sütyen giyin, bol su için. Yürüyüşle başlayıp yavaş yavaş artırın; koşu, zıplama ve ağır karın hareketleri için doğumdan sonra yaklaşık 12 hafta
beklemek önerilir. Çok yorucu antrenmandan sonra bebek kısa süre isteksiz emebilir, zararı yoktur. Kanama artar, idrar kaçar ya da aşağıda ağırlık
hissederseniz durup doktora sorun.

## disarida-emzirme
anahtar: (toplum|disari|avm|kafe|misafir|insan\w* yan|kalabali)\w*[a-z ]{0,20}emzir\w*|emzir\w*[a-z ]{0,20}(toplum|disari|utan|cekin|ayip)\w*
kaynak: genel bilgi
Bebeğinizi acıktığı her yerde emzirebilirsiniz; bunda utanılacak bir şey yoktur. Önce evde ayna karşısında denemek, önden açılan ya da iki katlı giymek ve
omza ince bir örtü almak rahat hissettirir. Bebeğin yüzü tümüyle örtülmez, hava alması gerekir. Çok acıkmadan emzirmek daha sakin geçer. Sakin bir köşe,
alışveriş merkezlerindeki bebek bakım odası ya da araba kullanılabilir. İstemezseniz sağılmış süt götürebilirsiniz; sütü serin çantada taşıyın.

## sut-paylasma
anahtar: sut ann?e\w*|sut (kardes|bankasi|bagis)\w*|(baska|komsu|arkadas|eltim|kardesim)\w*[a-z ]{0,20}(sutu|emzir)\w*|bagis\w* (anne )?sut\w*
haric: inek|keci|dis
kaynak: FDA; AAP
Başka bir annenin sütü denetlenmeden verildiğinde hepatit ve HIV gibi enfeksiyonlar, ilaç kalıntısı ve yanlış saklamaya bağlı mikrop bulaşabilir; evde
kaynatmak bunu güvenli kılmaz. Bu yüzden internetten ya da tanıdıktan süt alınması önerilmez. Kendi sütünüz yetmiyorsa önce emzirme desteği alın;
gerekirse bebek maması güvenli seçenektir. Erken doğan bebeklerde hastanenin denetiminde süt kullanılabilir. Bir yakınınız emzirecekse önce doktorla
kan testlerini konuşun. Süt kardeşliğinin dinî yönü için Diyanet'e danışabilirsiniz.

## emzirirken-susama
anahtar: emzir\w*[a-z ]{0,20}(susu|su ic|kac (bardak|litre) (su|sivi)\b|agz\w* kuru|acik)\w*
kaynak: genel bilgi
Emzirirken susamak normaldir, süt için bedenin daha çok suya gereksinimi vardır. Her emzirmede yanınıza bir bardak su alın ve susadıkça için; idrarın açık
sarı olması yettiğini gösterir. Susuz kalmak sizi yorar, ama gereğinden çok su içmek sütü artırmaz; sütü artıran sık emzirmektir. Su, ayran ve sade süt
iyidir; kafein sınırlanır, şekerli içecek ve sütü artırdığı söylenen tatlılar gerekmez. İçmenize karşın sürekli susuyor, çok idrara çıkıyor ve kilo
veriyorsanız doktora gidin.

## bebek-doyuyor-mu
anahtar: (doydugun|doymadigin|doyup doymad|doyuyor|doymuyor|yetiyor mu|yeterli (sut|emiyor))\w*[a-z ]{0,20}(nasil|anla)?\w*
haric: hamile|esim|ben doy
kaynak: NHS; AAP
Bebeğin doyduğunu şunlar gösterir: 5. günden sonra günde en az 6 ağır ıslak bez, ilk haftalarda günde en az 2 sarı kaka, emerken yutma sesi, emdikten sonra
gevşeyip memeyi bırakması ve düzenli kilo alması. Göğüslerin yumuşaması, sağınca az süt çıkması ve bebeğin sık emmesi
olağandır, sütün azaldığı anlamına gelmez. Islak bez az, idrar koyu, bebek emerken hemen uyuyor ya da 2 haftada doğum kilosuna dönmediyse aynı gün
doktora gösterilir.

## bebekte-pirinc-unu-ve-yulaf
anahtar: pirinc (un|mama|patla|sut)\w*[a-z ]{0,20}|muhallebi\w*|nisasta\w*|(kinoa|yulaf|karabugday)\w*[a-z ]{0,20}
baglam: bebe|aylik|cocu
haric: hamile|gebe|pisi[kg]
kaynak: NHS
Pirinç unu muhallebisi doyurur ama besleyiciliği azdır, demiri düşüktür; tek başına öğün yapılmaz. Pirinç diğer tahıllardan daha çok arsenik içerebildiğinden
her gün yalnızca pirinç yerine yulaf, bulgur, irmik, mısır, kinoa gibi tahıllar dönüşümlü verilir. Pirinç sütü 5 yaşından küçüklere verilmez. Tahıla
yoğurt, meyve ya da mercimek katmak iyidir, şeker eklenmez. Ek gıdaya 6. ayda başlanır; biberona mama koyulaştırıcı ya da tahıl konmaz, bebeği daha uzun
uyutmaz, boğulma riski yaratır.

## yemekten-sonra-dokuntu
anahtar: (yemek|yedik|yiyince|yedirdi|mama)\w*[a-z ]{0,25}\b(dokuntu|kizar|kabar|kasin)\w*|agz\w* (cevresi|etrafi)[a-z ]{0,15}kizar\w*
baglam: bebe|aylik|cocu|oglu|kizi
uyari: Yüzde, dudakta ya da dilde şişme, hırıltı, durmayan kusma veya solukluk olursa hemen 112'yi arayın.
kaynak: NHS
Yumurta, süt, fıstık, fındık, balık ya da buğday yedikten sonra yüzde veya vücutta çıkan kızarıklık ve kabartı alerji olabilir: o besini kesin, doktora sormadan yeniden vermeyin,
fotoğrafını çekin ve doktora gidin. Alerji çoğunlukla dakikalar ile 2 saat içinde başlar, kaşıntılı ve kabarıktır, kusma eklenebilir. Domates, çilek ve turunçgil gibi asitli yiyecekler ise
yalnızca ağız çevresinde, yıkayınca kısa sürede geçen bir kızarıklık yapabilir; bu alerji değildir. Diğer besinleri gereksiz yere kesmeyin.

## bebek-yemegi-kivami
anahtar: blender\w*|rondo\w*|(pure|puturlu|parcacikli|catalla ez)\w*[a-z ]{0,20}(ne zaman|gec|nasil)?\w*|kivam\w*
baglam: bebe|aylik|ek gida|puturlu
kaynak: NHS; DSÖ
Ek gıdaya başlarken yemek çatalla ezilir ya da kısa süre pürüze çekilir; suyunun çoğu süzülüp koyu kıvamlı verilir, çok sulu yemek doyurmaz. Birkaç hafta
içinde pütürlü kıvama geçin, 8–9. ayda yumuşak parçalar ve elle yenecek besinler verin. Yemeği uzun süre blenderden geçirmek çiğnemeyi öğrenmeyi
geciktirir. Öğürmek öğrenmenin parçasıdır, boğulma değildir; bebek dik oturur ve yanında bir yetişkin kalır. 1 yaş civarında aile yemeğinin
tuzsuz, küçük doğranmış halini yer.

## bebek-yemegi-saklama
anahtar: (bebe\w*|mama\w*|yeme\w*|corba\w*|pure\w*)[a-z ]{0,20}(dondur|dondurul|buzlu[kg]|sakla|buzdolab|isit(?!me|ici))\w*
baglam: bebe|aylik|ek gida
haric: ilac|\bsut|sagil
kaynak: NHS
Evde pişen bebek yemeği hızla soğutulup 1–2 saat içinde buzdolabına konur ve 1–2 günde tüketilir; küçük porsiyonlarla dondurulup 1–3 ay saklanabilir.
Donmuş yemek buzdolabında çözülür, 24 saat içinde kullanılır, yeniden dondurulmaz. Isıtırken her yeri buhar çıkana kadar ısıtın, karıştırıp soğutun ve
vermeden önce tadına bakın. Yemek yalnız bir kez ısıtılır; bebeğin kaşığının değdiği artık atılır. Kaba o öğünlük kadar ayırmak israfı önler. Pirinç
oda sıcaklığında bekletilmez.

## kemik-suyu
anahtar: kemi[kg] suyu\w*|ili[kg] suyu\w*|(et|tavu[kg]) suyu\w*|bulyon\w*
baglam: bebe|aylik|cocu|ek gida
haric: hamile|gebe
kaynak: genel bilgi
Ev yapımı, tuzsuz kemik ya da et suyu 6. aydan sonra yemeğe katılabilir, ama sanıldığı kadar besleyici değildir: demiri ve proteini azdır, kemikleri
güçlendirdiği ya da bağışıklığı artırdığı kanıtlanmamıştır. Asıl besin etin kendisidir; suyuyla birlikte eti de ezip verin. Hazır bulyon ve et suyu tableti
çok tuzludur, 1 yaşından önce kullanılmaz. Yağını almak için soğutup üstünü sıyırın, küçük kaplarda dondurun. Kemik parçası kalmaması için süzün.

## bebekte-domates-cilek
anahtar: (domates|cile[kg]|portakal|mandalina|kivi|limon|patlican|bogurtlen)\w*[a-z ]{0,20}(ne zaman|ver|yedir|yiye|alerji)?\w*
baglam: bebe|aylik|ek gida
haric: hamile|gebe|dogum lekesi|leke
kaynak: NHS
Domates, çilek, portakal ve kivi 6. aydan sonra küçük miktarlarla verilebilir; alerji korkusuyla 1 yaşına kadar beklemek gerekmez. Asitli oldukları için
ağız çevresinde ve bezde geçici kızarıklık yapabilirler; öncesinde ağız çevresine ince bir koruyucu krem sürmek azaltır. İyi yıkayın; çeri domates, üzüm
ve iri çileği uzunlamasına dörde bölün, bütün hali boğulmaya yol açar. Yeni besini gündüz, tek başına deneyin. Yaygın kabartı, kusma ya da yüzde şişme
olursa kesip doktora başvurun.

## vegan-bebek
anahtar: \b(vegan|vejetaryen|vejeteryan|etsiz)\w*[a-z ]{0,20}
baglam: bebe|aylik|cocu|ek gida
haric: hamile|gebe
kaynak: NHS
Vejetaryen beslenen çocuk yumurta, süt ürünleri, mercimek, nohut ve yeşil sebzeyle sağlıklı büyüyebilir; demiri artırmak için yanında C vitaminli sebze ve
meyve verin. Vegan beslenme ise bebekte iyi planlama ister: B12, D vitamini, iyot, demir ve kalsiyum eksik kalabilir, B12 eksikliği beyin gelişimini
bozar. Çocuk doktoru ve diyetisyenle görüşmeden uygulanmaz, B12 desteği gerekir. 1 yaşından önce bitkisel sütler anne sütü ya da mama yerine verilmez.
Emziren vegan annenin de B12 alması gerekir. Büyüme düzenli ölçülür.

## bebekte-baharat
anahtar: (baharat|karabiber|kimyon|nane|tarcin|sarimsa[kg]|sogan|pul biber|zerdecal)\w*[a-z ]{0,20}
baglam: bebe|aylik|ek gida
haric: emzir|hamile|gebe|masaj|sur(ul|me|sem)|ates
kaynak: genel bilgi
6–7. aydan sonra yemeğe az miktarda kimyon, nane, tarçın, kekik, soğan ve sarımsak konabilir; tuz olmadan tat verir ve bebeği aile yemeğine alıştırır. Tek
tek ve az az deneyin. Acı biber ve çok karabiber ağzı ve mideyi yakar, 1 yaşından önce verilmez. Tuzlu karışım baharat ve hazır çeşni kullanılmaz.
Toz baharatı bebeğin yüzüne yakın serpmeyin, solursa öksürtür. Kızarıklık ya da kusma olursa bırakın.

## bebekte-kahvalti
anahtar: kahvalti\w*[a-z ]{0,30}
baglam: bebe|aylik
haric: hamile|gebe|seker
kaynak: genel bilgi
8–9 aylık bebeğin kahvaltısı basit olabilir: iyi pişmiş yumurta, tuzu az ya da suda bekletilip tuzu alınmış pastörize peynir, zeytinyağlı ekmek içi, sade
yoğurt ve ezilmiş ya da yumuşak meyve. Yulaf lapası da uygundur. Bal ve inek sütü içecek olarak 1 yaşından önce verilmez; zeytin tuzludur ve
çekirdeklidir, verilmez. Pekmez, reçel ve bisküvi gerekmez. Önce emzirip biraz sonra kahvaltı vermek çoğu bebekte iyi gider. Az yemesi olağandır,
zorlamayın.

## gece-biberonu-birakma
anahtar: gece\w*[a-z ]{0,20}(mama|biberon|sut)\w*[a-z ]{0,20}(birak|kes|ver|gerek)\w*|biberon\w*[a-z ]{0,20}(ne zaman )?(birak|kes)\w*
haric: yalniz|yatakta|yenidogan|sut\w* (sag|azal|yet)
kaynak: NHS; AAP
İlk 6 ayda gece beslenmesi gereklidir. Ek gıda yerleşince birçok bebek 6–12. aylar arasında gece mamasız uyuyabilir; 1 yaşından sonra çoğunlukla
gerekmez ve dişleri çürütür. Gece mamasını birden değil, birkaç gecede bir azaltarak bırakın; gündüz öğünlerini doyurucu yapın, uyanınca önce
sakinleştirin. 1 yaş civarında biberondan bardağa geçilir: önce öğlen biberonunu bardakla değiştirin, yatmadan önceki sonuncu kalsın. Biberonla yatağa
yatırılmaz. Bebek kilo almıyorsa bırakmadan önce doktora sorun.

## bardaga-gecis
anahtar: bardak\w*[a-z ]{0,20}(gec|ic|alis|ne zaman|kullan)\w*|alistirma bardag\w*|suluk\w*|pipet\w*
baglam: bardaktan icme|bebe|aylik|cocu|yas
haric: hamile|gebe|kac bardak
kaynak: NHS
6. aydan başlayarak öğünlerde bardakla birkaç yudum su verin. En iyisi açık, küçük bir bardak ya da damlatmayı önleyen vanası olmayan, kolay akan alıştırma
bardağıdır; böylece emmek yerine yudumlamayı öğrenir, dişleri de korunur. Başta bardağı siz tutup dudağına değdirin, dökmesi olağandır. 1 yaş civarında
biberonun yerini bardak alsın. Bardağa yalnız su ve süt konur; meyve suyu konmaz. Pipetle içmeyi çoğu çocuk 9–12. aylarda öğrenir.

## laktoz-ve-sut-alerjisi
anahtar: lakto[zs]\w*[a-z ]{0,20}|sut (alerji|protein)\w*[a-z ]{0,20}|inek sutu alerji\w*[a-z ]{0,20}
haric: hamileyim|gebeyim
uyari: Yüzde şişme, nefes darlığı ya da birden halsizleşme varsa hemen 112'yi arayın.
kaynak: NHS
Bu ikisi farklıdır. Süt alerjisi süt proteinine karşıdır: kabartı, egzama, kusma, ishal, kakada kan ya da emerken huzursuzluk yapar; çoğu çocukta 3–5 yaşa
kadar geçer. Laktoz intoleransı süt şekerini sindirememektir; bebekte doğuştan olanı çok nadirdir, çoğunlukla ishalden sonra birkaç hafta sürer. Şüphe
varsa doktora gidin; tanı konmadan emzirmeyi kesmeyin. Alerjide doktor emziren anneden süt ürünlerini geçici kesmesini isteyebilir ya da özel mama
verir. Laktozsuz ve keçi sütü ürünleri süt alerjisinde uygun değildir.

## ilk-gunlerde-kilo-kaybi
anahtar: (dogduktan sonra|dogunca|ilk gun\w*|yenidogan|hastaneden ciktiktan)[a-z ]{0,25}(kilo|zayifla)\w*[a-z ]{0,15}(kaybet|ver|dus|kayb)\w*|dogum kilosu\w*[a-z ]{0,20}
baglam: bebe|yenidogan|dogum
haric: hamile|gebe
uyari: Islak bez azsa, bebek uyuşuk ya da çok sarıysa aynı gün doktora gidin.
kaynak: NHS
Yenidoğanın ilk 3–4 günde doğum kilosunun bir bölümünü (çoğunlukla yüzde 5–7) kaybetmesi normaldir; fazla suyunu atar. Sonra her gün kilo alır, çoğu bebek
2 haftada, bazıları 3 haftada doğum kilosuna döner. Günde 8–12 kez emzirmek, uykucu bebeği uyandırıp beslemek ve memeyi iyi tutturmak önemlidir. Kayıp yüzde 8–10'u
geçerse, ıslak bez azsa, bebek uyuşuk ya da çok sarıysa aynı gün doktora gidilir. Tartı bezsiz ve aynı tartıyla yapılır.

## bebek-ikinma-ve-gerinme
anahtar: \b(ikin|gerin)(iyor|ma|me|ip|erek)\w*[a-z ]{0,20}(gerin|ikin|kizar)?\w*|kaka\w*[a-z ]{0,15}(zorlan|ikin|agl)\w*
baglam: bebe|yenidogan|aylik|haftalik
haric: hamile|gebe|dogum
kaynak: Cleveland Clinic; genel bilgi
İlk aylarda bebeğin gerinmesi, yüzü kızararak ıkınması ve kaka yapmadan önce birkaç dakika ağlaması çoğunlukla normaldir: karnını sıkarken makatını
gevşetmeyi henüz öğrenmemiştir. Kaka yumuşaksa kabız değildir ve birkaç haftada geçer. Bacaklarını karnına doğru bükmek ve karnını ovmak yardımcı olur.
Makata pamuk, sabun ya da termometre sokmayın, öğrenmesini geciktirir. Kaka sert ve top topsa, kanlıysa, karın şiş ve sertse, yeşil kusma ya da her
nefeste inleme varsa hemen doktora gidin.

## yenidogan-duzensiz-nefes
anahtar: bir hizli bir yavas[a-z ]{0,10}|nefes\w*[a-z ]{0,20}(duzensiz|duraksa|ara ver|bir hizli|sesli|hizli alip)\w*|(duzensiz|sesli) nefes\w*|periyodik solunum
baglam: bebe|yenidogan|aylik|haftalik
haric: yetiskin|hamile|gebe|morar
uyari: 10 saniyeden uzun nefes durması, morarma, her nefeste inleme ya da uyandırılamama varsa hemen 112'yi arayın.
kaynak: Cleveland Clinic
Yenidoğan uykuda düzensiz soluyabilir: birkaç hızlı nefes, ardından 5–10 saniyelik kısa bir duraklama, sonra yeniden nefes. Rengi iyiyse bu normaldir ve
çoğunlukla 6. aya kadar geçer. Dar burun yolları nedeniyle hırıltı ve küçük sesler de olağandır; tıkalı burna serum fizyolojik damlatmak rahatlatır.
Sakinken bir dakika boyunca nefesini saymak yol gösterir: uyurken dakikada 60'tan hızlıysa, kaburga araları içe çekiliyorsa ya da burun kanatları
açılıyorsa hemen başvurulur.

## burun-temizligi
anahtar: burn?u\w*[a-z ]{0,15}(temizle|temizli|ac(ilir|mak|arim)|aspirator|damla)\w*|serum fizyolojik\w*[a-z ]{0,20}|burun (aspirator|pompa|spre)\w*
baglam: bebe|cocu|yenidogan|serum fizyolojik|aylik
haric: hamileyim|gebeyim
kaynak: NHS; Alberta Health
Burun yalnız tıkalıysa ve beslenmeyi ya da uykuyu zorlaştırıyorsa temizlenir. Bebeği sırtüstü yatırın, her deliğe birkaç damla serum fizyolojik damlatın, bir
dakika bekleyin, sonra burun aspiratörünü yalnızca ağzına dayayıp yavaşça çekin ve silin. Beslenmeden önce yapılır, sonra yapılırsa kusturabilir. Günde
3–4'ten fazla çekmek burnu tahriş eder. Kulak çubuğu burna sokulmaz, içine anne sütü ya da ilaçlı sprey damlatılmaz. Tek dozluk ampul açılınca aynı gün
kullanılır. Bebek emmekte ya da solumakta zorlanıyorsa doktora gidin.

## bas-cevresi
anahtar: \b(kafasi\w*|basi\w*|bas cevre\w*|kafa cevre\w*)[a-z ]{0,15}(cok )?(buyu[kg]|kucu[kg]|cevre)\w*[a-z ]{0,10}
baglam: bebe|yenidogan|aylik|cocu
haric: hamile|gebe|agri|dus(tu|me)|sis|yassi|carp
kaynak: genel bilgi
Baş çevresi her kontrolde ölçülüp büyüme eğrisine işlenir; tek ölçümden çok gidişi önemlidir. Bebeğin başının büyük ya da küçük olması çoğunlukla aileden
gelir, anne ve babanın baş çevresine de bakılır. Gelişimi iyi ve eğrisi düzenliyse genellikle sorun değildir. Baş birden hızlı büyüyorsa, bıngıldak kabarıksa,
bebek sürekli kusuyor, gözleri aşağı kayıyor, çok uykulu ya da huzursuzsa hemen; baş hiç büyümüyor ya da gelişimi gecikiyorsa beklemeden doktora
gidilir. Ultrasonla incelenebilir.

## yenidogan-soyulma-ve-tuyler
anahtar: (cild|deri|el|aya[kg])\w*[a-z ]{0,15}soyul\w*|(sirt|omu[zs]|kula[kg]|vucu[td])\w*[a-z ]{0,15}(tuy|kil)\w*|lanugo\w*
baglam: bebe|yenidogan|haftalik|gunluk|aylik
haric: hamile|gebe|gunes|kizil|ates|dokuntu
kaynak: Cleveland Clinic
Yenidoğanın cildinin ilk 1–3 haftada, en çok el ve ayaklarda soyulması normaldir; gününü geçen bebeklerde daha belirgindir. Kendiliğinden geçer, soyulan
yerler koparılmaz. Çatlarsa kokusuz bir nemlendirici sürülebilir. Omuz, sırt ve kulaktaki ince tüyler de normaldir, birkaç haftada dökülür; tuz, hamur ya da
bezle ovup "tüy dökmek" cilde zarar verir. Soyulan yer kızarık, sulu ya da su toplamışsa, soyulma haftalarca sürüyorsa ya da ateş varsa doktora
gidilir.

## boyun-tutulmasi-ve-tek-yon
anahtar: \b(basi|kafasi)\w*[a-z ]{0,15}(hep|surekli|yalniz|sadece)?[a-z ]{0,10}(ayni|tek|bir) (taraf|yon|yan)\w*[a-z ]{0,15}|boyn?u\w*[a-z ]{0,10}(egri|tutul|don(mu|em))\w*|tortikolli\w*
baglam: bebe|yenidogan|aylik|haftalik
haric: duzles|yassi|hamile|gebe
uyari: Bebeği çocuk doktoruna gösterin; erken başlanan fizyoterapi çok iyi sonuç verir.
kaynak: NHS
Başını hep aynı yöne çeviren bebeği çocuk doktoruna gösterin: boynundaki bir kas kısa olabilir (tortikollis), başın o yanı da yassılaşabilir. Uyanıkken oyuncağı, sesinizi ve ışığı az
baktığı tarafa getirin, her gün yüzüstü oynatın, kucakta ve emzirirken yönü değiştirin, yatakta baş ve ayak ucunu değiştirin. Boynu zorla çevirmeyin.
Fizyoterapistin öğreteceği germe hareketleri erken başlanınca çok iyi sonuç verir. Boyunda şişlik, ateş ya da birden başlayan
eğrilik varsa beklemeyin.

## karin-ustu-zaman
anahtar: uyanik\w*[a-z ]{0,10}yuz ?ustu\w*[a-z ]{0,15}|tummy ?time\w*|karin ?ustu (zaman|oyun|yat|vakit)\w*|yuz ?ustu (oyna|zaman|yatmayi)\w*[a-z ]{0,20}
haric: hamile|gebe|uyu(yor|sun|r)
kaynak: AAP
Karın üstü zaman, bebeğin uyanıkken ve yanınızdayken yüzüstü oynamasıdır; boyun, sırt ve kol kaslarını güçlendirir, başın yassılaşmasını önler. Eve gelince
başlanabilir: günde 2–3 kez 3–5 dakika, 2 aylıkken toplam 15–30 dakika. Sevmiyorsa göğsünüze yüzüstü yatırın, kollarının altına küçük bir havlu rulosu
koyun, yere uzanıp yüz yüze konuşun, kısa ve sık yapın. Beslendikten hemen sonra yapılmaz. Uykusu gelirse sırtüstü yatağına alınır, çünkü uykuda
yüzüstü yatmak tehlikelidir.

## hoppala-ve-salincak
anahtar: hoppala\w*[a-z ]{0,20}|ziplatma\w*|salinca[kg]\w*[a-z ]{0,20}|ana kucag\w*[a-z ]{0,20}(kac|ne kadar|uyu)\w*|aya[kg]\w* (uzerine|ustune) bas\w*|ayakta bas\w*
baglam: bebe|aylik|cocu|hoppala
haric: salincak\w* uyu|hamile|gebe|hafta sonu park
kaynak: genel bilgi
Hoppala, zıplatma ve salıncak yürümeyi hızlandırmaz; bebek başını iyi tutmadan kullanılmaz ve bir seferde en çok 15–20 dakika tutulur. Kapıya asılanlar
çarpma ve düşme riski taşır. Bacakların bitişik sarkması yerine kalçaların açık desteklenmesi iyidir. Salıncak ve ana kucağı uyku yeri değildir: başı öne
düşüp soluğu kapanabilir, uyuyunca yatağına sırtüstü alın. Kucağınızda ayaklarına basıp yaylanması zararsızdır, bacağı eğriltmez. En iyi egzersiz yerde
serbest oyundur.

## cok-uyuyan-bebek
anahtar: (cok|surekli|hep) uyuyor\w*|uyandir(ayim|maliyim|malimi|ip|mak|mali)\w*[a-z ]{0,15}|emme(den|k) (uyuyor|icin uyan)\w*
baglam: bebe|yenidogan|haftalik|gunluk|aylik
haric: hamile|gebe|ates|dustu
kaynak: NHS
Yenidoğan günün çoğunu uyuyarak geçirir, ama ilk haftalarda 3–4 saatten uzun uyursa beslemek için uyandırılır; günde 8–12 kez emmesi beklenir. Üstünü açmak,
altını değiştirmek, ayağını okşamak ve ten tene tutmak uyandırır. Doğum kilosuna dönüp iyi kilo alınca gece uzun uyumasına izin verilir. Sarılığı olan
bebek uykuya eğilimli olur, uyandırılıp sık beslenir. Zor uyandırılıyor, emmek istemiyor, gevşek duruyor, az ıslatıyor ya da ateşi varsa hemen
doktora gidilir.

## erken-uyanan-cocuk
anahtar: (cok )?erken (uyaniyor|kalkiyor|uyanma)\w*|sabah\w*[a-z ]{0,20}(5|6|bes|alti)[a-z' ’]{0,12}(uyan|kalk)\w*
baglam: bebe|cocu|oglu|kizi|yas|aylik
haric: hamile
kaynak: NHS; Cleveland Clinic
Küçük çocukların sabah 6–7 arasında uyanması olağandır. Daha erkense oda karanlık ve sessiz tutulur, sabaha kadar ışık ve ekran açılmaz, günün ilk öğünü hemen
verilmez. Çok uzun ya da geç öğle uykusu kısaltılır. Çok geç yatırmak çoğunlukla işe yaramaz, aşırı yorgun çocuk daha erken uyanır; yatma saatini
haftada 10–15 dakika kaydırarak deneyin. Büyük çocuğa "ışık yanınca kalkabilirsin" diyen bir uyku saati yardımcı olur. Değişikliği en az bir hafta
sürdürün. Horluyor ya da gündüz çok yorgunsa doktora danışın.

## yatmak-istemeyen-cocuk
anahtar: (uyumak|yatmak|yataga girmek|uykuya) (istemiyor|gitmiyor|direniyor)\w*|uyku\w* (direniyor|reddediyor)\w*|gec (uyuyor|yatiyor)\w*
baglam: cocu|oglu|kizi|yas|bebe
haric: hamile|tek basina|bizim yata
kaynak: NHS
Her akşam aynı saatte, aynı sırayla 20–30 dakikalık sakin bir rutin yapın: banyo, pijama, diş, kitap, öpücük. Yatmadan bir saat önce ekranı kapatın, ışığı kısın.
"Hangi kitabı okuyalım?" gibi küçük seçenekler direnci azaltır. "Bir su daha" isteklerini önceden karşılayın. Kalkarsa kısa ve sakin sözle yatağına götürün,
her seferinde aynı davranın. Çok geç uyuyorsa saati birkaç günde bir 10–15 dakika öne alın. Öğle uykusu uzunsa kısaltın. Korku varsa dinleyin,
loş ışık bırakın.

## eldiven-ve-sapka
anahtar: (eldiven|sapka|bere|patik|corap)\w*[a-z ]{0,20}(tak|giy|gerek|sart)?\w*
baglam: bebe|yenidogan|aylik
haric: hamile|gebe|gunes|or(gu|mek|uyorum)|firin
kaynak: AAP; genel bilgi
Eldiven gerekmez: bebek elleriyle keşfeder, elini emerek sakinleşir; çizmesin diye tırnaklarını kısa tutmak yeterlidir. Doğumdan sonraki ilk saatlerden sonra
sağlıklı bebeğe evde ve uykuda şapka takılmaz, başından ısı veremezse çok ısınabilir ve şapka yüzüne kayabilir. Dışarıda soğukta şapka, sıcakta geniş
kenarlı güneş şapkası takılır. Ellerin ve ayakların serin olması üşüdüğünü göstermez, ense ve göğsüne bakın: terliyse bir kat çıkarın. Erken doğan
bebekte doktorun önerisine uyun.

## bebek-krem-ve-sampuan
anahtar: (sampuan|losyon|nemlendirici|bebe yagi|bebek yagi|vucut kremi|parfum|kolonya)\w*[a-z ]{0,25}|\bkrem (sur|kullan)\w*
baglam: bebe|yenidogan
haric: \boda|hava |cihaz|hamile|gebe|pisi[kg]|gunes krem|konak|egzama|meme ucu|ic(ti|mis)
kaynak: NHS
İlk ay bebeği yalnızca ılık suyla yıkamak yeterlidir. Sonra haftada birkaç kez az miktarda, kokusuz, bebeklere özel şampuan kullanılabilir. Sağlıklı cilde her gün
losyon sürmek şart değildir; kuruysa kokusuz, sade bir nemlendirici banyodan sonra sürülür. Zeytinyağı ve fıstık yağı içeren ürünler önerilmez, cildi
bozabilir ya da alerji yapabilir. Parfüm ve kolonya sürülmez: cildi yakar, soluk yolunu tahriş eder, kolonyadaki alkol ciltten emilebilir. Yeni ürün önce
küçük bir yerde denenir. Kızarıklık olursa bırakılır.

## bez-secimi
anahtar: (kumas|yikanabilir|pamuklu|hazir) bez\w*[a-z ]{0,20}|bez mi\b|bez (marka|beden|numara|alerji)\w*
baglam: bebe|bez
haric: islak mendil|temizlik bez
kaynak: genel bilgi
Hazır bez de yıkanabilir kumaş bez de bebek için uygundur; seçim bütçenize, zamanınıza ve yıkama olanağınıza bağlıdır. Hazır bez kolaydır ve ıslağı iyi çeker,
kumaş bez uzun sürede ucuzdur ama daha sık değiştirilir. Pişiği asıl önleyen sık değiştirmektir: günde 8 ya da daha çok, kakadan sonra hemen. Kumaş bezi
60 °C'de kokusuz deterjanla yıkayın, iyi durulayın, yumuşatıcı koymayın. Bez belde ve bacakta iz bırakıyor ya da sık sızdırıyorsa bir büyük bedene geçin.
Kabartı yapan markayı değiştirin.

## kiz-bebek-temizligi
anahtar: kiz (bebe|cocu)\w*[a-z ]{0,25}(temizli|temizle|yika|\bsil|akinti|kizar|\bkasin)\w*|(kizim|kiz cocu)\w*[a-z ]{0,25}(akinti|vajina|cinsel bolge|\bkasin)\w*|(vajina|cinsel bolge)\w*[a-z ]{0,15}(akinti|kizar|kasin|yan)\w*[a-z ]{0,20}(kizim|cocu)\w*|dudak yapisik\w*|labial
haric: kiz cocu\w* akinti|yasindaki kiz\w*[a-z ]{0,15}akinti|\bpopo|\bmaka[td]|gece gunduz|her yeri|hamileyim|gebeyim|bez\w* kan
kaynak: NHS
Kız çocuk her zaman önden arkaya silinir. Dış dudaklar ılık suyla nazikçe yıkanır, içi ovulmaz ve sabun sokulmaz; beyaz kalıntıyı kazımak gerekmez. Küçük kızlarda
kızarıklık, kaşıntı ve hafif akıntı sıktır: köpüklü banyo ve kokulu mendili bırakın, pamuklu ve bol çamaşır giydirin, ıslak mayoyu hemen çıkarın, çişini
bacakları açık yapsın. Akıntı kötü kokulu, yeşil ya da kanlıysa, çişte yanma ya da ateş varsa, içine bir cisim kaçmış olabilirse ya da birinin
dokunduğundan şüpheleniyorsanız doktora gidin.

## lenf-bezi-sisligi
anahtar: (lenf|\bbeze)\w*[a-z ]{0,20}(sis|buyu)?\w*|(boyn|kasi[kg]|koltuk alt|kula[kg] arka|ense)\w*[a-z ]{0,20}(sisli[kg]|sisti|\bsis\b|yumru|beze|nohut)\w*
baglam: bebe|cocu|oglu|kizi|yas|aylik
haric: beze yap|kaka|hamileyim|gebeyim|fitik|yumurtali[kg]
kaynak: NHS; AAP
Çocuklarda boyun, koltuk altı ve kasıkta nohut kadar, oynayan lenf bezleri sık bulunur; nezle, boğaz, kulak ya da diş enfeksiyonunda büyür ve haftalarca kalabilir.
2 santimden küçük, yumuşak ve çocuk iyiyse çoğunlukla önemsizdir, sık elleyip sıkmayın. İki haftadan uzun büyümeyi sürdürüyorsa, 2 santimi geçtiyse, sert ve
yerinden oynamıyorsa, köprücük kemiği üstündeyse ya da zayıflama, gece terlemesi, morluk varsa doktora gidin. Kızarık, sıcak ve ağrılıysa aynı gün;
yutma ya da nefes güçlüğünde hemen.

## cocukta-sinuzit
anahtar: sinuzit\w*[a-z ]{0,20}|(yesil|sari) (sumu[kg]|burun akinti)\w*|sumu[kg]\w* (yesil|sari)
haric: hamileyim|gebeyim
kaynak: AAP
Sümüğün sarı ya da yeşil olması tek başına sinüzit demek değildir; nezlede de renk koyulaşır ve antibiyotik gerekmez. Burun akıntısı ve gündüz öksürüğü 10 günden
uzun sürüp hiç düzelmiyorsa, iyileşirken yeniden kötüleşiyorsa ya da koyu akıntıyla 3–4 gün yüksek ateş varsa sinüzit olabilir, doktora gidin. Serum
fizyolojik, bol sıvı ve dinlenme rahatlatır; burun açıcı sprey doktora sorulmadan verilmez. Göz çevresinde şişlik ve kızarıklık, şiddetli baş ağrısı, ense sertliği
ya da uykuya eğilim varsa hemen acile gidin.

## kulak-akintisi
anahtar: kula[kg]\w*[a-z ]{0,20}(ak(iyor|ti|inti|mis)|irin|sivi gel|kan gel)\w*|kulak zari\w*[a-z ]{0,15}
haric: hamileyim|gebeyim
kaynak: NHS
Kulaktan sarı ya da kanlı akıntı gelmesi çoğunlukla orta kulak iltihabında zarın küçük bir delikle açılmasındandır; ağrı birden azalabilir ve zar genellikle birkaç
haftada kapanır. Aynı gün ya da ertesi gün doktora gidin. O zamana kadar kulağa damla, yağ, pamuk ya da çubuk sokmayın, dışını silin, su kaçırmayın ve
yüzdürmeyin. Bal kıvamında sarı-kahverengi akıntı yalnızca kulak kiri olabilir. Baş çarpmasından sonra kan ya da berrak su gelirse, kulak arkası şişip
kulak öne doğru itilirse hemen acile gidilir.

## bagisiklik-guclendirme
anahtar: bagisikli[kg]\w*[a-z ]{0,20}|(sik|surekli) hasta (olu|lan)\w*[a-z ]{0,15}|direnc\w*[a-z ]{0,15}(artir|dusu[kg]|guclen)\w*
baglam: bebe|cocu|oglu|kizi|bagisikli
haric: hamileyim|gebeyim|kizamikcik|kres|insulin
kaynak: NHS; AAP
Küçük çocukların yılda 6–10 kez, kreşe başlayınca daha çok üst solunum yolu enfeksiyonu geçirmesi olağandır; bağışıklık böyle öğrenir. En etkili koruma aşıların
tam olması, anne sütü, el yıkama, yeterli uyku, açık havada oyun, çeşitli beslenme ve sigara dumanından uzak durmaktır. Bağışıklık şurubu, propolis, arı sütü ve
yüksek miktarda vitamin yararı kanıtlanmamış ürünlerdir; bal ve arı ürünleri 1 yaşından önce verilmez. Yılda birkaç zatürre, ağır ya da alışılmadık
enfeksiyon, iyileşmeyen yara ya da kilo alamama varsa doktora gidin.

## cocukta-dokuntu
anahtar: dokuntu\w*[a-z ]{0,20}|(vucu|gogs|karn|sirt|kol|bacak)\w*[a-z ]{0,20}(kizar|benek|kabarci[kg]|nokta)\w*
baglam: bebe|cocu|oglu|kizi|yas|aylik
haric: antibiyotik|ilac(tan|i ictikten|a bagli) |hamileyim|gebeyim|bez\w* bolge|pisi[kg]
uyari: Bardakla bastırınca solmayan mor-kırmızı lekeler, ateş ve halsizlik varsa hemen 112'yi arayın.
kaynak: NHS
Çocuklarda döküntünün en sık nedeni virüslerdir; ateş düştükten sonra çıkan ve çocuğun keyfi yerindeyken görülen pembe döküntü çoğunlukla birkaç günde geçer. Isı
artışı, ilaç, deterjan ve besin de yapabilir. Serin tutun, bol pamuklu giydirin, tırnaklarını kesin, fotoğrafını çekin. Yeni ilaca başladıysa vermeden önce
doktoru arayın. Kabarcık, irin, ağrı, gözlerde kızarıklık, 5 günden uzun ateş varsa ya da 3 aydan küçükse aynı gün doktora gidin. Tanı görmeden
konamaz.

## molluskum
anahtar: mollusk?um\w*[a-z ]{0,20}|(ortasi|gobegi) (cuku?r|gobekli)\w*[a-z ]{0,10}(sivilce|kabarci[kg]|sigil)\w*|su sigil\w*
kaynak: NHS
Molluskum, ortası çukur, inci gibi parlak küçük kabarcıklar yapan zararsız bir deri virüsüdür. Çoğunlukla tedavisiz geçer ama 12–18 ay sürebilir. Dokunmakla ve
ortak havluyla bulaşır: havlu, bez ve banyo suyu paylaşılmaz, kabarcıklar sıkılmaz ve kaşınmaz, giysiyle ya da su geçirmez bantla kapatılır. Kreşe, okula ve
havuza gidebilir. Dondurma ve kazıma iz bırakabildiği için ancak gerekirse yapılır. Çevresi kızarıp irinlenirse, göz kapağında çıkarsa, çok yayılırsa ya
da emin değilseniz doktora gösterin.

## impetigo
anahtar: impetigo\w*[a-z ]{0,20}|bal (rengi|sarisi) kabu[kg]\w*|yara\w*[a-z ]{0,15}(sari kabu[kg]|bulas)\w*
kaynak: NHS
Ağız ve burun çevresinde bal renginde kabuklar impetigo olabilir: bulaşıcı bir deri enfeksiyonudur ve doktora gösterilmelidir, çünkü antibiyotikli krem ya da ilaç gerekir; tedaviyle 7–10
günde iz bırakmadan geçer. Yaralar suyla yıkanır, gevşekçe kapatılır, dokunulmaz; eller sık yıkanır, havlu ve yatak takımı ayrılıp sıcak suyla yıkanır. Yaralar kuruyup kabuklanana ya da
tedavinin 48. saatine kadar kreşe gidilmez. Yenidoğanda, ateş varsa ya da kızarıklık yayılıyorsa beklemeden doktora gidin.

## sackiran-ve-sac-mantari
anahtar: sackiran\w*[a-z ]{0,20}|sac\w*[a-z ]{0,20}(yer yer|bolgesel|para gibi|yuvarla[kg])\w*[a-z ]{0,15}(dokul|acil)?\w*|sac mantar\w*
baglam: bebe|cocu|oglu|kizi|yas
haric: kepekli|hamileyim|gebeyim
kaynak: genel bilgi
Saçta yuvarlak bir açıklık oluşan çocuk doktora gösterilmelidir, çünkü iki farklı nedeni ve tedavisi vardır. Pürüzsüz, kaşınmayan açıklık çoğunlukla saçkırandır: bulaşıcı değildir, saç
genellikle aylar içinde yeniden çıkar. Kaşıntılı, pullu, saçların dipten kırıldığı açıklık ise saç mantarı olabilir: bulaşıcıdır, krem yetmez, ağızdan ilaç gerekir. Neden belli olana kadar tarak,
havlu ve şapkayı ayırın. Sarımsak ya da asitli karışım sürmeyin, cildi yakar. Alan şiş, ağrılı ve irinliyse aynı gün gidin.

## beyaz-leke
anahtar: vitiligo\w*[a-z ]{0,20}|beyaz leke\w*[a-z ]{0,20}|(yana[kg]|yuz|cilt)\w*[a-z ]{0,20}beyaz(lik| alan)\w*
baglam: bebe|cocu|oglu|kizi|yas|vitiligo
haric: \bdis|dil|agiz|hamileyim|gebeyim|bademci[kg]
kaynak: Cleveland Clinic
Çocuğun yanağındaki soluk, beyazımsı lekelerin en sık nedeni kuru cilt ve hafif egzamadır; zararsızdır, güneşte belirginleşir, nemlendirici ve güneş korumasıyla aylar içinde geçer. Vitamin
eksikliği ya da kurt belirtisi değildir. Vitiligo daha az görülür: lekeler süt beyazı ve keskin sınırlıdır, bulaşıcı değildir, güneşte çabuk yanar ve tedavi seçenekleri vardır. Gövdedeki
küçük, pullu lekeler deri mantarı olabilir. Hangisi olduğunu anlamak için çocuk ya da deri doktoruna gösterin.

## denizanasi-ve-deniz-canlilari
anahtar: (deniz ?anasi|deniz kestanesi|denizanasi|trakonya)\w*[a-z ]{0,20}
haric: oyunca[kg]|boya
uyari: Nefes darlığı, yüzde şişme, bayılma, göğüs ağrısı ya da durmayan kusma olursa hemen 112'yi arayın.
kaynak: NHS
Çocuğu sudan çıkarın. Yeri deniz suyuyla yıkayın, tatlı su kullanmayın. Yapışan parçaları cımbızla ya da bir kart kenarıyla alın, elle tutmayın. Sonra dayanabileceği
kadar sıcak, ama yakmayan suda en az 30 dakika tutun ya da ılık-sıcak havlu koyun; ağrıyı en iyi bu azaltır. İdrar, sirke, buz ve kum sürülmez, ovulmaz. Deniz kestanesi
dikenleri cımbızla alınır; derinde kalan, eklem yakınındaki ya da kızaran diken için doktora gidilir. Yüz, göz ya da geniş alan etkilendiyse hemen
başvurun.

## yilan-ve-akrep
anahtar: (yilan|akrep)\w*[a-z ]{0,20}(sok|isir)\w*|(yilan|akrep) (sok|isir)
uyari: Yılan ya da akrep sokmasında hemen 112'yi, danışmak için 114'ü arayın.
kaynak: Sağlık Bakanlığı
Çocuğu sakinleştirip oturtun ya da yatırın, sokulan kolu ya da bacağı kıpırdatmayın ve kalp hizasında tutun; hareket zehri yayar. Yüzük, bilezik ve ayakkabıyı şişmeden
çıkarın. Yeri kesmeyin, emmeyin, sıkıca bağlamayın, buz ya da ilaç sürmeyin. Hayvanı yakalamaya çalışmayın, uzaktan görünüşünü aklınızda tutun. Saatini not edin. Küçük
çocukta akrep sokması ağır seyredebilir; belirtisi hafif olsa da hastanede izlenir, gerekirse panzehir verilir.

## burkulma-ve-topallama
anahtar: (aya[kg]|bile[kg]|diz|parma[kg])\w*[a-z ]{0,15}burk\w*|burkul\w*|topall\w*[a-z ]{0,15}|aksiyor|(aya[kg]|baca[kg])\w*[a-z ]{0,10}(uzerine|ustune) basam\w*
baglam: bebe|cocu|oglu|kizi|yas
haric: hamileyim|gebeyim|baglama
kaynak: NHS
Burkulmada oyunu bıraktırın, ilk günlerde havluya sarılı soğuk uygulamayı 15–20 dakika yapın, bacağı yükseltin; ovmayın, sıcak uygulamayın. Çoğu burkulma 1–2 haftada
düzelir. Üstüne basamıyorsa, çok şişmiş ya da biçimi bozulmuşsa, kemiğe dokununca acıyorsa kırık olabilir, aynı gün film çekilir. Düşme olmadan başlayan
topallama ciddiye alınır: ateş, halsizlik, eklemde şişlik ve kızarıklık varsa hemen, yoksa bir iki gün içinde doktora gidin. Yürümeye yeni başlayan çocukta küçük
düşmeyle bile kırık olabilir.

## kol-cikmasi
anahtar: kol\w*[a-z ]{0,15}(cikt|cikm|cik(mis|iyor|ma)|oynatm|kullanm|kaldirm)\w*|dirse[kg]\w*[a-z ]{0,15}(cikt|cikm)\w*|dadi dirsegi
baglam: bebe|cocu|oglu|kizi|yas|aylik
haric: hamileyim|gebeyim|asi
kaynak: AAP
5 yaşından küçük çocuk elinden çekilince ya da kollarından kaldırılınca dirsek ekleminde hafif kayma olabilir: kolunu yanında sarkıtır, kullanmaz, çoğunlukla şişlik
yoktur. Kendiniz yerine oturtmaya çalışmayın; aynı gün doktora ya da acile götürün. Doktor basit bir hareketle birkaç saniyede düzeltir ve çocuk kolunu kısa sürede yine
kullanır. Yinelenebilir: çocuğu ellerinden değil koltuk altlarından kaldırın, kolundan çekmeyin ve döndürmeyin. Düşme sonrasıysa, şişlik, morluk ya da biçim
bozukluğu varsa kırık olabilir, kolu oynatmadan acile gidin.

## buyume-agrisi
anahtar: gece\w*[a-z ]{0,10}(baca[kg]|\bdiz)\w*[a-z ]{0,10}agri\w*[a-z ]{0,25}|buyume agri\w*[a-z ]{0,15}|(baca[kg]|\bdiz|baldir)\w*[a-z ]{0,20}agri\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas|buyume
haric: hamileyim|gebeyim|dustu|\bdis\b
uyari: Ağrı hep aynı bacaktaysa, topallıyorsa ya da ateş, şişlik, morluk, halsizlik varsa beklemeden doktora gidin.
kaynak: NHS
3–12 yaşta akşam ya da gece iki bacakta gelen, sabaha geçen ağrı çoğunlukla büyüme ağrısıdır; zararsızdır ve gündüz oyunu bozmaz. Ovmak, germek, ılık uygulama ve
sarılmak rahatlatır; sık oluyorsa ağrı kesiciyi doktora sorun, çocuğa aspirin verilmez. Ağrı hep tek bacakta ya da bir eklemdeyse, sabah ve gündüz de sürüyorsa,
topallıyorsa, şişlik, kızarıklık, döküntü, ateş, morluk, halsizlik ya da kilo kaybı varsa beklemeden doktora gidin.

## duztabanlik
anahtar: duz ?taban\w*[a-z ]{0,20}|taban\w* (duz|cok[uk])\w*|iceri(ye)? bas\w*|ayak kemeri\w*
baglam: bebe|cocu|oglu|kizi|yas|taban|bas
haric: hamileyim|gebeyim
kaynak: NHS
Küçük çocukların tabanı yağ dokusu ve gevşek bağlar yüzünden düz görünür; kemer 3–10 yaş arasında belirginleşir. Parmak ucuna kalkınca kemer oluşuyorsa ve ağrı yoksa
tedavi gerekmez; tabanlık ve ortopedik ayakkabı ayağın biçimini değiştirmez. Güvenli yerde çıplak ayak yürümek, rahat ve esnek ayakkabı iyidir. Hafif içe basma da çoğu
çocukta büyüdükçe düzelir. Ayak ağrıyor, sert duruyor, parmak ucunda da düz kalıyor, sık düşüyor ya da yalnız bir ayak etkileniyorsa doktora gösterin.

## skolyoz-ve-durus
anahtar: skolyoz\w*[a-z ]{0,20}|(sirt|omurga|bel)\w*[a-z ]{0,10}(egri|kambur)\w*|kambur\w*[a-z ]{0,15}|okul cantasi\w*
baglam: cocu|oglu|kizi|yas|skolyoz|canta
haric: hamileyim|gebeyim
kaynak: NHS
Skolyoz omurganın yana eğrilmesidir; bir omzun ya da kürek kemiğinin yüksek durması, belin bir yanda daha çukur olması ve öne eğilince sırtın bir yanının kabarmasıyla
fark edilir. Duruş bozukluğu ve çanta skolyoza yol açmaz, ama ağır çanta sırtı ağrıtır: iki askılı ve hafif olsun. Çoğu eğrilik hafiftir ve yalnızca izlenir;
büyüme döneminde artabileceği için ortopedi muayenesi gerekir, bazen korse kullanılır. Ağrı, bacakta güçsüzlük ya da hızlı artış varsa beklemeyin.

## cocukta-seker-hastaligi
anahtar: (seker hasta|diyabet)\w*[a-z ]{0,25}|cok (su iciyor|susuyor|cise gidiyor|tuvalete gidiyor)\w*
baglam: bebe|cocu|oglu|kizi|yas
haric: hamileyim|gebeyim|gebeli[kg]|sicakta
uyari: Çok susama ve sık çiş varsa aynı gün şekerini ölçtürün; kusma, hızlı soluma ya da uykuya eğilim eklenirse hemen 112'yi arayın.
kaynak: NHS; Diabetes UK
Çocukta şeker hastalığının dört belirtisi akılda tutulmalıdır: çok çişe gitme (kuru kalan çocuğun yeniden altını ıslatması, bebekte ağır bezler), çok susama, yorgunluk ve
zayıflama. Birkaç günde ya da haftada gelişir. Bu belirtiler varsa aynı gün doktora gidip parmaktan şeker ölçtürün, randevu gününü beklemeyin; geciken tanı
hayatı tehlikeye atabilir. Şeker yemek tip 1 diyabete yol açmaz, kimsenin suçu değildir. Belirtisi yoksa sıcakta ve oyundan sonra çok su içmek olağandır.

## cocukta-kan-tahlili-ve-kontrol
anahtar: kan tahlil\w*[a-z ]{0,20}|check ?up\w*|kani dusu[kg]\w*|(saglam cocu[kg]|rutin|aylik|yillik) (kontrol|izle|muayene)\w*[a-z ]{0,15}|(ne zaman|kac ayda bir)[a-z ]{0,20}(kontrol|muayene)\w*
baglam: ne zaman yapil|bebe|cocu|oglu|kizi|yas|aylik|yenidogan
haric: hamileyim|gebeyim|topuk
kaynak: Sağlık Bakanlığı
Sağlam çocuk izlemi hasta olmayı beklemeden yapılır: ilk hafta, 15. gün, ilk aylarda sık, sonra birkaç ayda bir; aile hekiminiz takvimi verir. Boy, kilo, baş çevresi ve
gelişim ölçülür, aşılar yapılır. Kansızlık için kan sayımı çoğunlukla 9. ayda istenir; belirtisi olmayan çocuğa her yıl geniş tahlil gerekmez. Sonucu
yaşa göre doktor yorumlar, internetteki yetişkin sınırlarıyla karşılaştırmayın. Kan alınırken kucağınızda tutmak, emzirmek ya da oyalamak ağrıyı azaltır;
"acımayacak" demeyin.

## tikler
anahtar: \btik(i|leri|ler|ten)?\b[a-z ]{0,20}|goz kirp\w*|(omuz|bas) (silk|salla)\w*[a-z ]{0,10}tik|bogaz\w* temizle\w*|tourette\w*
baglam: cocu|oglu|kizi|yas|tik
haric: hamileyim|gebeyim|tiktok|bebe[kg]im
uyari: Çocuğu tik için uyarmayın; dikkat çekmek tikleri artırabilir.
kaynak: NHS
Tik istemsizdir, çocuk bunu bilerek yapmaz: uyarmayın, "yapma" demeyin, alay etmeyin ve tikten çok söz etmeyin, dikkat çekmek artırır. Göz kırpma, burun çekme, omuz silkme ve boğaz temizleme
5 yaş civarında sık başlar, çoğu birkaç ayda geçer. Yorgunluk, heyecan ve gerginlik artırır; uykusunu koruyun, öğretmenine de anlatın. Sık göz kırpmada göz muayenesi iyidir. Tik bir yıldan
uzun sürüyor, sıklaşıyor, acıtıyor, okulunu etkiliyorsa ya da bilinci kapanır gibi oluyorsa doktora gidin.

## cocukta-bas-agrisi
anahtar: \bbas(i|im|imin|inin)?\b[a-z ]{0,12}agri\w*[a-z ]{0,20}|migren\w*
baglam: cocu|oglu|kizi|yas
haric: migren|hamileyim|gebeyim|hamileli|gebeli|agriyorum|bas parma[kg]
uyari: Birden çok şiddetli baş ağrısı, ense sertliği, ateşle uykuya eğilim ya da baş çarpmasından sonra kusma varsa hemen 112'yi arayın.
kaynak: NHS
Çocuklarda baş ağrısı sıktır; çoğunlukla susuzluk, açlık, uykusuzluk, ekran, gerginlik ya da virüsler yapar. Su verin, sessiz ve loş yerde dinlendirin, düzenli uyku
ve öğün sağlayın. Ağrı kesiciyi doktora sorun, aspirin verilmez. Ağrıların gününü ve ne yediğini yazmak nedenini gösterir. Uykudan uyandıran ya da sabah kusmayla gelen,
giderek artan, öksürünce kötüleşen ağrıda, görme, denge ya da davranış değişikliğinde ve 4 yaşından küçükte beklemeden doktora gidin.

## erken-ergenlik
anahtar: (erken )?ergenli[kg]\w*[a-z ]{0,25}|(gogs|gogus|meme)\w*[a-z ]{0,15}(buyudu|buyuyor|tomurcu[kg]|cikti)\w*|(koltuk alt|kasi[kg])\w*[a-z ]{0,15}(kil|tuy)\w*|ter\w* kok\w*
baglam: ergenli[kg] belirti|erken ergen|kizi|oglu|cocu|yas
haric: hamileyim|gebeyim|bebe|yenidogan|aylik
uyari: Kızda 8, erkekte 9 yaşından önce ergenlik belirtisi görülürse çocuk doktoruna gidin.
kaynak: NHS
Kızda 8, erkekte 9 yaşından önce ergenlik belirtisi görülürse çocuk doktoruna gidilir. Kızda meme tomurcuğu, erkekte testislerin büyümesi, genital kıllanma, ter kokusu ve hızlı boy uzaması
belirtileridir. Doktor kemik yaşına ve hormonlara bakar; gerekirse ergenlik ilaçla durdurulabilir. Kızlarda çoğunlukla bir neden bulunmaz, erkeklerde altta yatan bir durum daha sıktır. Kilolu çocukta
yağ dokusu da meme gibi görünebilir, bunu muayene ayırır. Çocuğunuza bunun ayıp olmadığını sakin anlatın.

## yabanci-cisim-sakiz
anahtar: saki[zs]\w*[a-z ]{0,15}(yut|ver|cigne)\w*
baglam: cocu|oglu|kizi|yas|bebe
haric: hamile|gebe
kaynak: AAP
Yutulan bir sakız midede yıllarca kalmaz, birkaç günde kakayla çıkar. Çok sayıda sakızı sık yutmak ise bağırsakta tıkanıklık yapabilir. Sakız 5 yaşından önce
boğulma riski nedeniyle verilmez; sonra şekersiz olanı, yutmamayı öğrenmişse verilir. Ksilitollü sakız çocukta fazla yenirse ishal yapar. Yutarken öksürme, soluk
alamama ya da morarma olursa hemen 112'yi arayın. Karın ağrısı, kusma ya da kabızlık olursa doktora gidin. Nikotin sakızı yutulduysa hemen 114'ü arayın.

## sac-koparma-ve-burun-karistirma
anahtar: sac\w*[a-z ]{0,15}(yiyor|kopar|yol(uyor|ma)|cekiyor)\w*|burn?u\w*[a-z ]{0,12}karistir\w*|(kas|kirpi[kg])\w* yol\w*
baglam: cocu|oglu|kizi|yas|bebe
haric: hamileyim|gebeyim|sarma
kaynak: genel bilgi
Saç çevirme, saç koparma ve burun karıştırma küçük çocuklarda yaygın alışkanlıklardır; sıkıntı, yorgunluk ya da kaygı artırır. Bağırmak ve ceza işe yaramaz. Hangi anda yaptığını izleyin,
o sırada eline hamur ya da yumuşak bir oyuncak verin, saçını toplayın, yapmadığında övün. Burun için mendil kullanmayı öğretin, kuru burna serum fizyolojik damlatın. Saçsız alan açılıyorsa ya da
çocuk kaygılıysa doktora danışın. Kopardığı saçı yutuyorsa ve karın ağrısı, kusma ya da iştahsızlık varsa beklemeden gidin.

## babayi-istemiyor
anahtar: (baba|anne)\w*[a-z ]{0,15}istemiyor\w*[a-z ]{0,20}|(sadece|yalniz) (anne|baba|beni)\w*[a-z ]{0,15}(istiyor|gidiyor|duskun)\w*|(anneye|babaya|bana) (cok )?(duskun|yapisi[kg])\w*
baglam: bebe|cocu|oglu|kizi|yas|aylik
haric: esim\w* cocu[kg] istemiyor|bosan|hamileyim
kaynak: genel bilgi
Çocuğun bir dönem yalnız annesini ya da yalnız babasını istemesi çok olağandır; öbürünü sevmediğini göstermez ve değişir. İstenmeyen ebeveyn alınmasın, zorlamasın; her gün
yalnız ikisinin yaptığı bir iş olsun: banyo, kitap, park. İstenen ebeveyn ara sıra evden çıksın ve ona güvendiğini göstersin; "babası giydirecek" deyip sakince
kararında dursun. Çocuğun yanında birbirinizi övün. Çocuk birinden birden ve yoğun biçimde korkmaya başladıysa sakin bir anda nedenini dinleyin ve bir
uzmana danışın.

## surekli-kucak
anahtar: (surekli|hep|devamli) kuca[kg]\w*[a-z ]{0,20}|kuca[kg]\w*[a-z ]{0,15}(inmiyor|istiyor|birakmiyor)\w*|yere birak\w*[a-z ]{0,10}agl\w*
baglam: bebe|cocu|oglu|kizi|yas|aylik
haric: hamile|gebe|uyu
kaynak: genel bilgi
Bebeğin kucak istemesi gereksinimdir, kucağa almak şımartmaz; ilk aylarda ne kadar isterse alın. Kanguru kullanırsanız elleriniz serbest kalır. Daha büyük çocuk yorgunken, hastayken, yeni
kardeş ya da kreş gibi bir değişiklikte daha çok ister. Önce kısa süre sarılıp sonra birlikte yere oturun, yanında kalarak oyuna başlatın, "tabağı koyup geleceğim"
deyip sözünüzü tutun. Beliniz ağrıyorsa oturarak kucaklayın. Birden başlayan ve ateş, ağrı, emmeme ya da bacağına basmamayla giden kucak isteğinde
doktora gidin.

## zorbalik
anahtar: zorbali\w*[a-z ]{0,20}|(okul|kres|ana ?okul|arkadas)\w*[a-z ]{0,25}(alay|dislan|vuruyorlar|itiyorlar|oynamiyor)\w*|akran\w*
baglam: cocu|oglu|kizi|yas|kres|okul
haric: hamileyim|esim|kocam
kaynak: UNICEF; AAP
Çocuğu sakin dinleyin; anlattığı için onu övün ve bunun onun suçu olmadığını ona söyleyin. Ne olduğunu, nerede ve ne sıklıkta olduğunu yazın, kreş ya da okulla aynı hafta görüşüp somut bir plan
isteyin. Öteki çocukla ya da ailesiyle kendiniz yüzleşmeyin, çocuğa "sen de vur" demeyin. Evde kararlı sesle "Dur, bunu istemiyorum" demeyi, uzaklaşmayı ve büyüğe söylemeyi oyunla çalışın. Okula
gitmek istememe, karın ağrısı ve uyku bozulması ipucu olabilir. Sürüyorsa ya da çocuk çok mutsuzsa çocuk ruh sağlığı uzmanına başvurun.

## izinsiz-esya-alma
anahtar: hirsizli\w*[a-z ]{0,15}|\bcal(mis|iyor|di)\b[a-z ]{0,15}|izinsiz\w*[a-z ]{0,15}al\w*|baskasinin (oyunca[kg]|esya)\w*
baglam: cocu|oglu|kizi|yas
haric: hamile|kapi\w* cal|telefon\w* cal|muzik|eve hirsiz
kaynak: genel bilgi
3–5 yaşındaki çocuk "benim" ile "başkasının" ayrımını yeni öğrenir; hoşuna gideni alması bu yaşta hırsızlık sayılmaz ama geri verilmesi gerekir. Bağırmadan, "hırsız" demeden kısa anlatın: "Bu Ali'nin,
almadan önce sorarız." Birlikte geri götürüp özür dileyin; uzun utandırma yalan söylemeyi artırır. Doğruyu söylediğinde övün, evde de eşyalarını sormadan almayın.
6 yaşından sonra bunun yanlış olduğunu bilir; sık yineliyorsa kıskançlık, ilgi gereksinimi ya da akran baskısı olabilir. Sürüyorsa bir çocuk ruh sağlığı
uzmanına danışın.

## kaybetmeyi-ogrenme
anahtar: hep kazan\w*[a-z ]{0,15}|kaybet(me|mey|ince|tiginde)\w*[a-z ]{0,20}|yenil(me|gi|ince)\w*[a-z ]{0,20}|mukemmel\w*[a-z ]{0,15}|hata yap\w*[a-z ]{0,15}(korku|kork|agl|kiz)\w*
baglam: cocu|oglu|kizi|yas
haric: mukemmeliyet|hamileyim|gebeyim|esim|bebe[kg]imi kaybet
kaynak: genel bilgi
Kaybetmeye dayanamamak 3–6 yaşta olağandır. Önce çocuğa, kazanmayı çok istediğini ve üzüldüğünü anladığınızı söyleyin. Kısa, şansa dayalı ve birlikte kazanılan oyunlar oynayın; her zaman
bilerek yenilmeyin, kaybedince nasıl davrandığınızı gösterin. Sonuç yerine çocuğun çabasını övün. Kendi hatalarınızı gülerek anlatın, çalışmasını onun
yerine düzeltmeyin ve kardeşiyle karşılaştırmayın. Hata korkusu yüzünden oyundan, okuldan kaçıyor, kendine vuruyor ya da uykusu bozuluyorsa bir
uzmana danışın.

## ozguven-ve-sorumluluk
anahtar: ozguven\w*[a-z ]{0,20}|sorumlulu[kg]\w*[a-z ]{0,20}|ev isi\w*[a-z ]{0,20}|(kendi )?giyin\w*[a-z ]{0,15}istemiyor\w*|kendi basina (giyin|yap)\w*
baglam: ozguven\w* nasil gelis|cocu|oglu|kizi|yas
haric: \bev is|hamileyim|gebeyim|esim|kocam
kaynak: genel bilgi
Özgüven övgüden çok yapabilmekten doğar. Yaşına uygun küçük işler verin: 2–3 yaşta oyuncağını kutuya atmak, 4–5 yaşta sofraya peçete koymak, çiçek sulamak, 6 yaşta
yatağını toplamak. Acele etmeyin, yavaş ve eksik yapmasına izin verin, yaptığını yeniden düzeltmeyin. "Aferin" yerine gördüğünüzü söyleyin: "Fermuarını kendin çektin."
Giyinmek istemiyorsa akşamdan iki giysi arasından seçsin, kolay giysiler alın, küçük bir oyun yapın. Yapılacakları resimli bir listeye çizin. Korkutma,
karşılaştırma ve etiketleme özgüveni zedeler.

## cani-sikilan-cocuk
anahtar: (cani )?sikil(iyor|di|ma)\w*[a-z ]{0,20}|evde ne (yap|oyna)\w*|(oyun|etkinli[kg]|aktivite) (oner|fikir)\w*|montessori\w*[a-z ]{0,20}|(zeka|zihinsel)\w*[a-z ]{0,20}(oyun|gelis)\w*
baglam: cocu|oglu|kizi|yas|bebe|aylik|montessori
haric: hamileyim|gebeyim|utan|el\w* sikil|kapi\w* sikil
kaynak: AAP; genel bilgi
Zihni en çok geliştiren, sizinle konuşmak, kitap ve serbest oyundur; pahalı oyuncak ya da "zekâ" videosu gerekmez. Bebekle ce-ee, ayna, tencere-kaşık ve şarkı; 1–3 yaşla kutuya koyup
çıkarma, hamur, su kabı, blok; 3–6 yaşla evcilik, makas, yapboz, saklambaç, birlikte yemek yapma iyi gelir. Biraz sıkılmak zararsızdır, kendi oyununu kurmayı öğretir.
Oyuncakların bir kısmını kaldırıp dönüşümlü verin. Montessori, çocuğun boyuna uygun düzen ve kendi başına yapma fırsatı demektir; evde özel gereç almadan da
uygulanabilir.

## muzik-ve-zeka
anahtar: mozart\w* (etki|dinle)\w*[a-z ]{0,15}|(klasik )?muzi[kg]\w*[a-z ]{0,25}(zeka|gelis|dinlet|faydali|yarar)\w*
haric: indir|spotify|konser
kaynak: genel bilgi
Bebeğe klasik müzik dinletmenin onu daha zeki yaptığı kanıtlanmamıştır; "Mozart etkisi" yetişkinlerde yapılan ve kısa süren küçük bir sonuçtur. Yine de müzik keyiflidir: birlikte şarkı
söylemek, ninni, el çırpmak ve dans etmek dil gelişimini, dikkati ve aranızdaki bağı güçlendirir. Hangi müzik olduğu önemli değildir, sizin sesiniz en değerlisidir.
Ses konuşma düzeyini aşmamalı, bebeğe kulaklık takılmamalı, müzik gün boyu arkada açık kalmamalıdır. Gebelikte karna kulaklık dayamak gerekmez.

## kardes-kavgasi
anahtar: kardes\w*[a-z ]{0,25}(kavga|dovus|gecinem|itis)\w*[a-z ]{0,15}|(cocuklarim|ikizler)\w*[a-z ]{0,20}(kavga|dovus)\w*
haric: hamileyim|esim|kocam|benim kardesim
kaynak: Child Mind Institute
Kardeş kavgası olağandır ve sorun çözmeyi öğretir. Kimse incinmiyorsa biraz bekleyin. Vurma varsa hemen ayırın, önce ikisini de sakinleştirin; suçlu aramadan her birine ne
olduğunu sorun, "Bunu nasıl çözebiliriz?" deyin. Kuralları önceden koyun: vurmak yok, kırmak yok. Sürekli kavga çıkaran oyuncağı kaldırın ya da sırayla kullandırın.
İyi geçindikleri anları övün, karşılaştırmayın, her biriyle ayrı zaman geçirin. Biri ötekini sürekli eziyor, korkutuyor ya da yaralıyorsa uzmandan destek alın.

## tek-cocuk
anahtar: tek cocu[kg]\w*[a-z ]{0,20}|kardessiz\w*|kardes(i)? (sart|gerekli|yapmali|istiyor)\w*
haric: tekli hamile|cocu[kg] koltu
kaynak: genel bilgi
Tek çocuk olmak kötü değildir; araştırmalar tek çocukların mutluluk, başarı ve arkadaşlık bakımından kardeşlilerden geri olmadığını gösterir, "bencil olur" düşüncesi doğru değildir.
Paylaşmayı kreşte, parkta, kuzen ve komşu çocuklarıyla öğrenir. Her istediğini hemen yapmayın, evde küçük işler verin, yetişkin sorunlarına ortak etmeyin, yalnız oynamasına da
zaman bırakın. Yeni bir çocuğa başkaları istediği ya da birincisi yalnız kalmasın diye değil, siz istediğiniz ve hazır olduğunuz için karar verin.

## tasinma-ve-degisiklik
anahtar: tasin(ma|iyoruz|aca[kg]|di[kg]|mak)\w*[a-z ]{0,20}|yeni ev\w*[a-z ]{0,20}|(yurt ?disina|baska sehre)\w*[a-z ]{0,15}
baglam: cocu|oglu|kizi|yas|bebe|aylik
haric: hamileyim|gebeyim|vize|nakliye|kira
kaynak: genel bilgi
Taşınma küçük çocuğu birkaç hafta huysuz edebilir; uykusu bozulabilir, altına kaçırabilir, bu geçicidir. Birkaç hafta önceden basit sözlerle anlatın, varsa yeni evin fotoğrafını
gösterin. Kendi kutusunu hazırlasın; eşyaları atmayın. Yeni evde önce onun odasını, aynı yatak örtüsü ve oyuncaklarla kurun; yemek ve uyku saatlerini koruyun. Eski arkadaşlarıyla
vedalaşsın. Tuvalet eğitimi, memeden kesme ve kreş gibi büyük değişiklikleri aynı döneme koymayın. Yeni evin pencere, merdiven ve priz güvenliğini ilk gün
sağlayın. Aile hekimliği kaydını taşıyın.

## savas-ve-kotu-haber
anahtar: savas\w*[a-z ]{0,20}|haber(ler|lerden|leri|i)?\b[a-z ]{0,20}(kork|etkilen|izle|anlat)\w*|bomba\w*[a-z ]{0,15}|teror\w*
baglam: cocu|oglu|kizi|yas
haric: hamileyim|gebeyim|tarih|kac yilinda|oyun
kaynak: UNICEF
Önce ne duyduğunu ve ne hissettiğini sorun, sakin bir anda, uyku öncesi olmadan konuşun. Yaşına uygun, kısa ve doğru anlatın: "Uzakta insanlar kavga ediyor, büyükler durdurmaya
çalışıyor. Sen güvendesin, yanındayım." Bilmediğinize "bilmiyorum" deyin, ulusları ve insanları kötülemeyin. Küçük çocuğun yanında haber açmayın, görüntü izletmeyin. Yardım eden
insanlardan söz edin, birlikte resim yapın ya da yardım kolisi hazırlayın. Günlük düzeni koruyun. Kâbus, ayrılamama ya da korku birkaç haftadan uzun sürerse
uzmana danışın.

## cocuk-fotografi-paylasma
anahtar: (fotogra|resm|resim|video)\w*[a-z ]{0,20}(paylas|yayinla|sosyal medya|instagram)\w*|sosyal medya\w*[a-z ]{0,20}|instagram\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi
haric: hamileyim|takipci|gelir
kaynak: genel bilgi
Paylaşılan fotoğraf silinse de kopyalanabilir ve çocuğunuz büyüyünce rahatsız olabilir; en güvenlisi az paylaşmak ve yakınlara özel mesajla göndermektir. Paylaşacaksanız hesabı gizli
tutun; çıplak, banyo, hasta ya da utandırıcı görüntü, tam ad, doğum tarihi, okul, ev ve konum koymayın. Akrabalardan sizden izinsiz paylaşmamalarını isteyin. Çocuk 4–5 yaşından
sonra "Bunu koyabilir miyim?" diye sorun ve hayır derse uyun. Görüntüsü kötüye kullanılıyorsa ekran görüntüsü alıp siteye ve polise bildirin.

## cocuga-evcil-hayvan
anahtar: \b(evcil hayvan|kedi|kope[kg]|kus|muhabbet kusu|balik|hamster)\w*[a-z ]{0,20}(almak|alalim|sahiplen|istiyor|alsa[kg]|almali)\w*
baglam: cocu|oglu|kizi|yas|bebe
haric: hamileyim|gebeyim|isir|tirmala|yedir|yemek|kedi kumu
kaynak: AAP
Hayvan sevgi ve sorumluluk öğretebilir, ama bakımın asıl sahibi yetişkindir; bunu istiyorsanız alın. Çocuk 5–6 yaşına gelince su koymak gibi küçük işler yapabilir. Bebeği ya da küçük
çocuğu en uysal hayvanla bile yalnız bırakmayın; yemek yerken ve uyurken dokunmamasını, kuyruğunu çekmemesini öğretin. Aşı ve parazit ilaçları tam olsun, dokunduktan sonra eller
yıkansın. Kaplumbağa ve sürüngenler salmonella taşıdığından 5 yaşından küçük çocuğun olduğu eve önerilmez. Ailede alerji ya da astım varsa önce hayvanla birkaç kez
zaman geçirin.

## bisiklet-kask-trambolin
anahtar: bisiklet\w*[a-z ]{0,20}|\bkask\w*[a-z ]{0,15}|(trambolin|tramplen)\w*[a-z ]{0,20}|scooter\w*|paten\w*[a-z ]{0,15}
baglam: cocu|oglu|kizi|yas|bebe|tehlike|kask
haric: fiyat|tamir|hamile|gebe
kaynak: AAP
Denge bisikletine çoğu çocuk 2–3, pedallı iki tekerlekliye yaklaşık 5 yaşında hazır olur; aceleye gerek yoktur. Bisiklet, scooter ve patende her seferinde, kısa mesafede bile kask takılır:
kaşın iki parmak üstünde durur, çene kayışı bir parmak boşlukla kapanır, düşmede darbe alan kask değiştirilir. 8 yaşından küçük çocuk scooter'a yalnızca yetişkin gözetiminde biner. 1 yaşından küçük bebek bisikletle taşınmaz. 10 yaşına kadar trafiğe tek
başına çıkmaz. Trambolin 6 yaşından küçükler için önerilmez; kırık ve boyun yaralanmasına yol açar. Büyükler de tek tek, takla atmadan ve gözetimle zıplar.

## evde-yalniz-cocuk
anahtar: evde (tek|yalniz)\w*[a-z ]{0,20}(kal|birak)\w*|(tek|yalniz) basina (evde|okula|disari|market)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas
haric: hamileyim|gebeyim
kaynak: genel bilgi
Okul öncesi çocuk evde, arabada ya da banyoda kısa süre bile yalnız bırakılmaz. Genel olarak 10–12 yaşından önce çocuklar acil bir durumu tek başına yönetemez; yaş kadar olgunluğu da
önemlidir. Büyük çocuk için yarım saatle başlayın: adresini, sizin numaranızı ve 112'yi bilsin, kapıyı kimseye açmasın, ocak ve bıçak kullanmasın, komşu haberli olsun. Küçük
kardeşine bakmak daha ileri yaş ister. Korkuyorsa zorlamayın. İşiniz yüzünden bırakmak zorunda kalıyorsanız yakınlarınızdan, belediyenin gündüz bakımevinden ya da ALO 183'ten destek
sorun.

## dogum-gunu-partisi
anahtar: dogum gunu\w*[a-z ]{0,20}(parti|kutla|pasta|yemek|hazirl|ne yap)?\w*|bir yas (parti|gunu|pasta)\w*
baglam: bebe|cocu|oglu|kizi|yas
haric: site|html|\bkod|davetiye|restoran|hediye|hamile|gebe|dogum gunum|hesapla
kaynak: genel bilgi
Bir yaşındaki bebek partiyi anlamaz, kalabalık ve gürültü onu yorar; az kişiyle, uykusunu aldığı saatte, 1–2 saatlik kutlama yeterlidir. Pasta yerine muz, yoğurt ve yulafla şekersiz
küçük bir pasta yapabilirsiniz. Kuruyemiş, patlamış mısır, sert şeker, bütün üzüm ve sosis yuvarlağı boğulma riski taşır. Balonlar ve süs parçaları erişemeyeceği yerde olsun, patlayan
balon hemen toplansın. Mum ve maytabı yaklaştırmayın. Hasta olanlar gelmesin, isteyen herkes kucağına alıp öpmesin. Bebek ağlarsa sessiz bir odaya geçin.

## sayi-ve-okula-baslama
anahtar: sayi\w*[a-z ]{0,15}(say|ogren|bil)\w*|say(i|may)\w* (ogren|biliyor|saymiyor)\w*|okula basla\w*[a-z ]{0,15}|(resim|cizgi)\w*[a-z ]{0,15}ciz\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas
haric: nasil hazirla|ilk gun|hamile|gebe|kres|dogum sayisi|odev
kaynak: CDC; genel bilgi
Çocuklar 3 yaşta ezbere birkaç sayı söyler, 4 yaşta 4'e kadar, 5 yaşta 10'a kadar sayar; 3 yaşta daire, 4 yaşta basit insan resmi çizer. Zorlamadan günlük işte sayın: merdiven, kaşık, meyve. Resim
sevmiyorsa parmak boyası, tebeşir ve hamur deneyin, zorlamayın. Okula hazır olmak harf bilmek değildir: ailesinden ayrılabilmek, tuvaletini tek başına yapabilmek, sıra
beklemek ve yönergeyi izlemek daha önemlidir. Kayıt yaşını okulunuzdan ya da Milli Eğitim'den öğrenin. 5 yaşta hiç çizmiyor, kalem tutamıyor ya da anlaşılmıyorsa doktora
danışın.

## kelime-karistirma
anahtar: (kelime|soz|cumle)\w*[a-z ]{0,15}(karistir|yanlis|yutuyor|tersten)\w*|(konusmasi|soyledi[gk]i) anlasilm\w*
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|esim|bulmaca
kaynak: genel bilgi
2–4 yaşında sözcükleri karıştırmak, hece yutmak ve "makarna" yerine "karmana" demek olağandır. İki dilde büyüyen çocuk da dilleri bir cümlede karıştırabilir; bu gecikme değildir. Düzeltip yineletmek
yerine doğrusunu siz söyleyin: "Evet, makarna." Yavaş konuşun, sözünü kesmeyin, her gün kitap okuyun. Yabancıların konuşmasını 3 yaşta yarıdan çok, 4 yaşta çoğunlukla anlaması beklenir. Anlaşılmıyorsa,
söylediklerinizi anlamıyorsa, işittiğinden kuşkulanıyorsanız ya da bildiği sözcükleri yitiriyorsa doktora gidin.

## esya-kirma
anahtar: (oyunca[kg]|esya)\w*[a-z ]{0,15}(kir|parcal|bozuy)\w*
baglam: cocu|oglu|kizi|yas
haric: hamileyim|esim|kocam
kaynak: genel bilgi
Küçük çocuk çoğunlukla merak ettiği, gücünü ayarlayamadığı ya da kızdığı için kırar. Sakin ve kararlı olun: "Kızabilirsin ama kırmak yok," deyip oyuncağı kaldırın. Birlikte toplayın, onarılabiliyorsa onarın;
hemen yenisini almayın. Söküp takabileceği, vurabileceği ve atabileceği şeyler verin: blok, minder, top, hamur. Oyuncak sayısını azaltın. Kızgınlığını sözle anlatmayı öğretin. Bile bile,
sık sık ve büyük öfkeyle kırıyor, kendine ya da başkasına zarar veriyorsa uzmana danışın.

## bebekte-dis-curugu
anahtar: (dis\w*|biberon)[a-z ]{0,15}(curu[kg]?|siyah|kahverengi|kararma|leke)\w*[a-z ]{0,15}|curu[kg]\w*[a-z ]{0,10}dis\w*|bebekte curu[kg]\w*
baglam: bebe|cocu|oglu|kizi|yas|sut dis
haric: hamileyim|gebeyim
kaynak: NHS; AAP
Dişte kahverengi, siyah ya da mat beyaz leke görülünce beklemeden diş hekimine gidilir; çürüğün başlangıcı olabilir ve erken evrede florür cilasıyla durdurulabilir. Süt dişi de çürür, ağrı ve
apse yapabilir, "nasılsa düşecek" diye beklenmez. Demir damlası da dişi yüzeyden karartabilir, bunu hekim ayırır. Günde 2 kez florürlü macunla siz fırçalayın, biberonla uyutmayın, şekerli içecek ve ara
atıştırmayı azaltın. Yüzde şişlik, ateş ya da çocuğu uyutmayan ağrı varsa aynı gün başvurun.

## gebelikte-gobek-ve-tuylenme
anahtar: gobe[kg]\w*[a-z ]{0,20}(cik|disari|agri|bat|kasin)\w*[a-z ]{0,10}|tuylen\w*[a-z ]{0,15}|tuy\w*[a-z ]{0,10}(art|cik|cogal)\w*
baglam: \bhamile|\bgebe(yim|yken|li[kg])?\b
haric: ne zaman (cik|belli|buyu)|bebe[kg]imin gobe|epilasyon|agda
kaynak: genel bilgi
Gebeliğin ortalarından sonra büyüyen rahim göbek deliğini dışarı itebilir; bu normaldir, bebeğe zarar vermez ve doğumdan sonra çoğunlukla eski haline döner. Giysiye sürtüp
acıyorsa yumuşak bir bant ya da gebe tişörtü rahatlatır. Hormonlar yüzünden karında ve yüzde tüylerin artması da sıktır, doğumdan sonraki aylarda azalır; cımbız ve ağda
kullanılabilir. Göbekte sert, ağrılı, kızarık, içeri itilemeyen bir şişlik ya da kusma varsa sıkışmış fıtık olabilir, hemen hastaneye gidin.

## emzirirken-asi
anahtar: emzir\w*[a-z, ]{0,25}\basi\w*[a-z ]{0,20}|\basi\w*[a-z ]{0,25}emzir\w*
haric: asila|bebe[kg]im\w* asi|asidan sonra bebe
kaynak: CDC
Emziren anne grip, covid, tetanos, boğmaca, hepatit B, kızamık-kızamıkçık ve HPV gibi aşıların neredeyse hepsini olabilir; emzirmeye ara vermek ya da sütü dökmek gerekmez.
Annenin aşılı olması bebeği hastalıktan korur, sütle biraz koruyucu antikor da geçer. Sarıhumma aşısı ayrıdır: bebek küçükse genellikle ertelenir, yolculuk zorunluysa doktora
danışılır. Aşıdan sonra kol ağrısı, halsizlik ve hafif ateş 1–2 günde geçer. Aşı yaptırırken emzirdiğinizi söyleyin; ağır alerji öyküsünü de bildirin.

## cocukta-kepek
anahtar: \bkepek\w*[a-z ]{0,20}|\bkepeg\w*
baglam: bebe|cocu|oglu|kizi|yas
haric: hamileyim|gebeyim|ekme[kg]|yulaf|\bun\b
kaynak: genel bilgi
Çocukta hafif kepek çoğunlukla kuru deri ya da iyi durulanmayan şampuandan olur. Saçı haftada 2–3 kez ılık suyla yıkayın, iyi durulayın, tırnakla kazımayın. İlaçlı kepek şampuanı küçük çocukta doktora
ya da eczacıya sorularak kullanılır. Bebekte sarı, yağlı kabuklar konaktır ve zararsızdır. Saç diplerine yapışık, silkeleyince düşmeyen beyaz noktalar bit yumurtası olabilir. Kaşıntı, kızarıklık,
saç dökülmesi ya da saçsız alan varsa doktora gösterin.

## gebelikte-agri-kesici-ve-antibiyotik
anahtar: (agri kesici|antibiyotik|parasetamol|ibuprofen|aspirin)\w*[a-z ]{0,25}|kortizon\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: aspirin|coraspin|\bmg\b|\bdoz|kac tane|kac tablet|emzir
kaynak: NHS
Gebelikte ağrı kesici olarak ilk seçenek parasetamoldür; miktarını ve kaç gün kullanılacağını doktor ya da eczacı söyler. İbuprofen gibi ilaçlar gebelikte, özellikle 20. haftadan sonra doktor
yazmadıkça kullanılmaz, bebeğin böbreğini ve kalbini etkileyebilir. Bazı antibiyotikler gebelikte güvenlidir, bazıları değildir; evdeki ilaç kullanılmaz, doktorun verdiği ise yarım bırakılmaz,
tedavi edilmeyen enfeksiyon daha tehlikelidir. Kortizonlu kremi kısa süre sürmek çoğunlukla sorun olmaz. Bir ilaç aldıysanız paniklemeyin, adını not edip doktorunuzu arayın.

## gebelikte-huzursuz-bacak
anahtar: huzursuz baca[kg]\w*|baca[kg]\w*[a-z ]{0,25}(huzursuz|karincalan|kipirda|oynat)\w*|(aya[kg]|taban)\w*[a-z ]{0,10}yan(iyor|ma)\w*
baglam: gebe|hamile
kaynak: NHS; Tommy's
Akşam ve gece bacakları kıpırdatma isteği (huzursuz bacak) gebeliğin son aylarında sıktır ve doğumdan sonra çoğunlukla geçer. Demir eksikliği artırabilir, bu yüzden kan tahlili istenmelidir; demir ya da
magnezyum doktora sorulmadan alınmaz. Yatmadan önce bacakları germek ve ovmak, ılık duş, kısa yürüyüş, akşam kahve ve çaydan kaçınmak rahatlatır. Tabanlarda yanma şişlik ve sıcaktan olabilir, serin
su iyi gelir. Tek bacakta ağrı, şişlik ve kızarıklık pıhtı olabilir, hemen hastaneye gidin.

## gebelikte-agiz-kurulugu
anahtar: agz\w*[a-z ]{0,10}kuru\w*[a-z ]{0,10}|agiz kurulu\w*|cok susu\w*
baglam: gebe|hamile
haric: emzir
kaynak: genel bilgi
Gebelikte bedenin su gereksinimi arttığı için ağız kuruluğu ve susama yaygındır; burun tıkanıklığıyla ağızdan solumak da kurutur. Gün içinde sık sık su için, idrarın açık sarı olması yeter. Şekersiz
sakız ve odayı nemlendirmek yardımcı olur, kahve ve tuzlu yiyecek azaltılır. Çok susama, çok sık idrar ve yorgunluk birlikteyse gebelik şekeri olabilir, kan şekerinize baktırın. Kusma yüzünden su
içemiyor ve idrarınız azalıp koyulaşıyorsa aynı gün başvurun.

## idrarda-protein
anahtar: idrar\w*[a-z ]{0,15}protein\w*[a-z ]{0,20}|protein\w*[a-z ]{0,10}ka(cagi|cir)\w*|idrar tahlil\w*
baglam: gebe|hamile
haric: ne yemeli|kahvalti
uyari: Şiddetli baş ağrısı, görme bozukluğu, üst karın ağrısı ya da yüz ve ellerde ani şişme varsa hemen hastaneye gidin.
kaynak: NHS
Gebelikte her kontrolde idrara bakılır, çünkü idrarda protein gebelik zehirlenmesinin (preeklampsi) işareti olabilir. Bir kez az miktarda çıkması idrar yolu enfeksiyonu ya da akıntının karışmasından
da olabilir; bu yüzden test yinelenir, tansiyon ölçülür ve gerekirse 24 saatlik idrar istenir. Proteinli yemek yemek bunu yapmaz, et ve yumurtayı kesmek gerekmez. Sonucu bekletmeden doktorunuza
gösterin. İdrar örneğini temizlendikten sonra, ilk kısmını akıtıp ortasından alın.

## gebelikte-kan-tahlili-sonuclari
anahtar: trombosit\w*[a-z ]{0,20}|kolesterol\w*[a-z ]{0,20}|\bb ?12\w*[a-z ]{0,25}|karaciger (enzim|test|deger)\w*[a-z ]{0,15}|\bhellp\w*
baglam: gebe|hamile|hellp
haric: karaciger enzim|trombosit|hellp|vegan|bebe[kg]im\w* b
uyari: Sağ üst karın ağrısı, şiddetli baş ağrısı, görme bozukluğu ya da yaygın morarma varsa hemen hastaneye gidin.
kaynak: genel bilgi
Gebelikte kan değerleri değişir, bu yüzden sonuçlar gebelere göre yorumlanır; sayıyı doktorunuz değerlendirsin. Trombositin son aylarda biraz düşmesi çoğunlukla zararsızdır ve doğumdan sonra düzelir,
ama izlenir. Kolesterolün yükselmesi beklenen bir değişikliktir. B12 eksikliği tedavi edilir, et ve süt yemeyenlerde sıktır. Karaciğer enzimlerinin yükselmesi ise olağan sayılmaz: gebelik kaşıntısı,
gebelik zehirlenmesi ya da HELLP sendromu olabilir, aynı gün doktora danışılır.

## gebelikte-fitik
anahtar: (bel |kasik |gobek |mide )?fiti[gk]\w*[a-z ]{0,20}
baglam: gebe|hamile
kaynak: genel bilgi
Bel fıtığı olan kadınların çoğu gebeliği ve normal doğumu sorunsuz geçirir; fıtık tek başına sezaryen nedeni değildir, doğum biçimi doktorlarla konuşulur. Ağır kaldırmamak, dizlerden çömelmek, yan
yatıp bacak arasına yastık koymak, yürümek ve fizyoterapistin gösterdiği hareketler ağrıyı azaltır; ilaç doktora sorulur. Göbek ve kasık fıtığı gebelikte belirginleşebilir, çoğunlukla ameliyat doğum
sonrasına bırakılır. Bacakta güçsüzlük, makat çevresinde uyuşma, idrarı tutamama ya da fıtığın sertleşip çok ağrıması ve kusma acildir.

## yumurtalik-kisti
anahtar: (cikolata|yumurtali[kg]\w*|over\w*) kist\w*[a-z ]{0,20}|kist\w*[a-z ]{0,10}yumurtali[kg]\w*|endometrioz\w*[a-z ]{0,20}
kaynak: genel bilgi
Yumurtalık kistlerinin çoğu iyi huyludur ve kendiliğinden kaybolur. Gebeliğin başında görülen kist çoğunlukla gebeliği destekleyen doğal bir kisttir, 12–16. haftada küçülür; ultrasonla izlenir. Çikolata
kisti (endometriozis) gebe kalmayı zorlaştırabilir ama birçok kadın kendiliğinden ya da tedaviyle gebe kalır; 6 ay denediyseniz beklemeden doktora gidin. Ameliyat kararı yumurtalığı da etkilediği
için dikkatle verilir. Birden başlayan şiddetli kasık ağrısı, kusma ya da bayılma olursa kist dönmüş olabilir, hemen acile gidin.

## nipt-testi
anahtar: \bnipt\w*[a-z ]{0,20}|(anne|kandan|kanindan)\w*[a-z ]{0,10}(kanindan )?(dna|fetal)\w*[a-z ]{0,20}|fetal dna\w*
kaynak: ACOG; NHS
Anne kanından DNA testi (NIPT), bebeğe dokunmadan yalnızca anneden kan alınarak yapılır; 10. haftadan sonra uygulanır ve düşük riski yoktur. Down sendromunu yakalamada diğer tarama testlerinden daha güçlüdür
ama tanı koydurmaz: riskli çıkarsa sonuç koryon villus örneklemesi ya da amniyosentezle doğrulanır, yalnız bu teste bakılarak karar verilmez. Düşük riskli sonuç çok rahatlatıcıdır, yine de her hastalığı
dışlamaz ve ayrıntılı ultrasonun yerini tutmaz. Kime gerektiğini ve ücretini doktorunuza sorun.

## riskli-tarama-sonucu
anahtar: (ikili|uclu|dortlu|tarama|down)\w*( sendromu)?( test\w*)?[a-z ]{0,20}(riskli|yuksek|pozitif|kotu) ?(cik|gel)\w*[a-z ]{0,20}|riskli cikti\w*[a-z ]{0,15}
baglam: gebe|hamile|test|bebe
haric: tansiyon|covid
kaynak: NHS; ACOG
Tarama testinin riskli çıkması bebeğin hasta olduğu anlamına gelmez; yalnızca olasılığın sınırın üstünde olduğunu gösterir ve bu bebeklerin çoğu sağlıklı doğar. Kesin sonuç için koryon villus örneklemesi
(11–14. hafta) ya da amniyosentez (15. haftadan sonra) yapılır; küçük bir düşük riski vardır. İsterseniz önce anne kanından DNA testi yaptırabilirsiniz, bu da taramadır. Acele karar vermeyin: doktorunuzdan
oranı sayıyla açıklamasını isteyin, genetik danışma alın. Yaptırıp yaptırmamak sizin kararınızdır.

## ultrasonda-kucuk-isaretler
anahtar: (kalb\w*[a-z ]{0,10}parlak|parlak nokta|ekojenik|koroid|plek[sk]us)\w*[a-z ]{0,20}|(tek (gobek )?arter\w*|burun kemi[kg]\w*|femur\w*|uylu[kg] kemi[kg]\w*)[a-z ]{0,20}
baglam: bebe|gebe|hamile|dedi|gorul|ultrason|nedir
haric: kirik|kirild
kaynak: genel bilgi
Ultrasonda kalpte parlak nokta, beyinde koroid pleksus kisti, göbek kordonunda tek arter ya da uyluk kemiğinin biraz kısa olması "küçük işaret" sayılır. Tek başına görüldüğünde ve tarama testi düşük riskliyse
çoğu bebek sağlıklıdır; parlak nokta ve kist zarar vermez, çoğunlukla kaybolur. Birden çok işaret varsa ya da burun kemiği görülmüyorsa genetik danışma, anne kanından DNA testi veya amniyosentez
konuşulur. Tek arterde kalp ve böbreklere ayrıntılı bakılır, büyüme izlenir. Doktorunuza işaretin tek olup olmadığını sorun.

## bebekte-kalp-deligi
anahtar: kalp\w*[a-z ]{0,10}del(ik|ig)\w*[a-z ]{0,20}|kalb\w*[a-z ]{0,15}del(ik|ig)\w*[a-z ]{0,20}|\bvsd\b|\basd\b
kaynak: CDC
Kalpte delik en sık görülen doğuştan kalp farklılığıdır. Küçük delikler çoğunlukla belirti vermez ve ilk yıllarda kendiliğinden kapanır; çocuk kardiyoloğu belirli aralıklarla ultrasonla izler. Büyük deliklerde ilaç
ya da kapatma işlemi gerekebilir, sonuçlar çok iyidir. Anne karnında saptandıysa doğumun yeni doğan yoğun bakımı olan hastanede olması planlanır. Emerken çabuk yorulma, alnının terlemesi, hızlı soluma ve
kilo alamama varsa kontrolü beklemeden doktora gidin. Aşıları aksatmayın, diş bakımına özen gösterin.

## dusuk-tehdidi-ve-hematom
anahtar: dusu[kg] tehdi\w*[a-z ]{0,20}|hematom\w*[a-z ]{0,20}|yata[kg] istirahat\w*[a-z ]{0,15}|rahimde kan (topla|pihti)\w*|progesteron\w*[a-z ]{0,20}
haric: progesteron|kafa|topuk
uyari: Saatte bir pedi dolduran kanama, şiddetli ağrı, bayılma ya da ateş olursa hemen 112'yi arayın.
kaynak: genel bilgi
Gebeliğin ilk aylarında lekelenme ya da rahimde küçük kan birikmesi (hematom) sıktır; bebeğin kalp atışı görüldüyse gebeliklerin çoğu sürer ve hematom kendiliğinden erir. Sürekli yatmanın düşüğü önlediği
gösterilmemiştir, üstelik pıhtı riskini artırır; ağır kaldırmamak, dinlenmek ve doktor izin verene kadar cinsel ilişkiye ara vermek çoğunlukla yeter. Progesteron, kanaması olan ve daha önce düşük yapmış
kadınlara önerilebilir, herkese gerekmez. Ped kullanıp kanamayı izleyin. Olanlar sizin yaptığınız bir şeyden değildir.

## suyun-erken-gelmesi
anahtar: su(yu|yum|lari|lar)?\w*( kesesi)? erken (gel|acil|bosal|patla)\w*[a-z ]{0,15}|su kesesi\w*[a-z ]{0,15}|akciger (igne|gelis)\w*[a-z ]{0,15}|erken dogum risk\w*[a-z ]{0,25}
baglam: gebe|hamile|dogum|hafta|su kesesi
uyari: Suyunuz geldiyse sancı olmasa da beklemeden hastaneye gidin; ped takın, vajinaya bir şey sokmayın.
kaynak: NHS
Su, bacaktan sızan ya da birden boşalan, idrara benzemeyen berrak bir sıvıdır. 37. haftadan önce gelirse hastaneye yatılır: enfeksiyon ve erken doğum riski vardır. Antibiyotik verilir, bebeğin akciğerini
olgunlaştıran iğne yapılır, ateş ve bebeğin kalbi izlenir; durum iyiyse gebelik bir süre daha sürdürülebilir. Yeşil ya da kahverengi su, kötü koku, ateş ve bebeğin hareketinin azalması acildir. Bu iğne
bebeğin solunum sıkıntısını azaltır ve zararı düşüktür. Erken doğan bebeklerin yaşama şansı her haftayla artar.

## gebelikte-vajinal-batma
anahtar: (vajina|kasi[kg]|rahim agzi)\w*[a-z ]{0,20}(simse[kg]|elektrik|bicak|batma|saplan)\w*[a-z ]{0,15}|simse[kg] (cak|gibi)\w*[a-z ]{0,10}
baglam: gebe|hamile
haric: hava|firtina|carpti
kaynak: genel bilgi
Son aylarda vajina ya da kasıkta birkaç saniye süren, şimşek gibi ani batma sıktır; bebeğin başının sinirlere ve rahim ağzına basmasından olur, bebeğe zarar vermez ve doğumun başladığını göstermez. Konum
değiştirmek, yavaş kalkmak, ılık duş ve karın destek kemeri rahatlatır. Ağrı düzenli aralıklarla geliyorsa, dakikalarca sürüyorsa, 37. haftadan önce sıklaşıyorsa ya da kanama, su gelmesi, idrarda yanma
veya ateş eşlik ediyorsa hemen başvurun.

## gebelikte-dis-apsesi-ve-kulak
anahtar: \b(dis|disim)\w*[a-z ]{0,15}(apse|iltihap|sis)\w*[a-z ]{0,10}|kula[kg]\w*[a-z ]{0,15}(tikali|tikan|cinla|agri)\w*
baglam: gebe|hamile
kaynak: genel bilgi
Gebelikte diş apsesi bekletilmez: aynı gün diş hekimine gidin ve gebe olduğunuzu söyleyin. Lokal uyuşturma, kanal tedavisi, çekim ve gerekirse gebeliğe uygun antibiyotik verilebilir; tedavi edilmeyen enfeksiyon
gebelik için daha zararlıdır. Yüzde şişme, ateş ya da yutma güçlüğü varsa hastaneye gidin. Kulakta tıkanıklık gebelikte burun içi şiştiği için sıktır: yutkunmak, burna serum fizyolojik sıkmak yardımcı
olur. Kulak ağrısı, akıntı ya da işitme kaybı varsa doktora gösterin; çınlamaya baş ağrısı eklenirse tansiyonunuzu ölçtürün.

## gebelikte-sut-ve-bitkisel-sut
anahtar: cig sut\w*[a-z ]{0,20}|(soya|badem|yulaf|hindistan cevizi|bitkisel) sut\w*[a-z ]{0,15}|kaynatilmamis sut\w*
baglam: gebe|hamile
kaynak: NHS
Gebelikte çiğ süt ve bundan yapılan peynir, tereyağı ve dondurma yenmez: listeria, bruselloz ve toksoplazma bulaşabilir. Pastörize ya da kaynatılmış süt güvenlidir. Bilmeden çiğ süt içtiyseniz panik yapmayın;
bunu doktorunuza söyleyin, haftalar içinde ateş, titreme, kas ağrısı ya da ishal olursa hemen başvurun. Soya, badem ve yulaf sütü içilebilir, ancak kalsiyum eklenmiş ve şekersiz olanı seçilir; proteini
soya dışında azdır. Süt içemiyorsanız yoğurt, ayran ve pastörize peynir yeter.

## gebelikte-kilo-sorunlari
anahtar: (obez|cok kilolu|fazla kilo|asiri kilo)\w*[a-z ]{0,20}|cok kilo al\w*[a-z ]{0,20}|kilo alam\w*[a-z ]{0,15}|cok zayif\w*[a-z ]{0,10}
baglam: gebe|hamile
haric: bebe[kg]im|emzir
kaynak: NHS
Fazla kilolu gebelerin çoğu sağlıklı bebek doğurur, ama gebelik şekeri, tansiyon ve pıhtı riski arttığı için kontroller daha sık yapılır; şeker testi atlanmaz. Gebelikte zayıflama diyeti yapılmaz: şekerli içecek,
hamur işi ve kızartma azaltılır, sebze, protein ve tam tahıl artırılır, her gün yürünür. Çok zayıfsanız ya da kilo alamıyorsanız az ve sık, besleyici yiyin: yoğurt, yumurta, kuruyemiş, zeytinyağı. Bir haftada
birden 1 kilodan çok almak ve şişmek tansiyon sorununa işaret edebilir, ölçtürün. Kilo hedefini doktorunuzla belirleyin.

## genc-yasta-gebelik
anahtar: \b1[5-9]\w* yas\w*[a-z, ]{0,15}(hamile|gebe|anne)\w*|(hamileyim|gebeyim)[a-z, ]{0,10}\b1[5-9]\b\w*[a-z ]{0,10}|(genc|erken) yas\w*[a-z ]{0,10}(hamile|gebe|anne)\w*
haric: hafta
kaynak: DSÖ
Genç yaşta gebelikte kansızlık, erken doğum ve gebelik zehirlenmesi riski daha yüksektir, ama erken başlayan ve düzenli kontrollerle sağlıklı bir gebelik ve doğum mümkündür. İlk iş aile sağlığı merkezine ya da kadın
doğum doktoruna gitmektir; folik asit, demir, iyi beslenme ve uyku önemlidir, sigara ve alkol bırakılır. Bunu tek başınıza taşımayın: güvendiğiniz bir yetişkinle konuşun. Okulu sürdürmek için destek isteyin. Baskı,
şiddet ya da isteğiniz dışında bir ilişki varsa ALO 183'ü arayabilirsiniz.

## planlanmamis-gebelik
anahtar: plan(siz|lamadi|lanmamis|li degil)\w*[a-z ]{0,20}|istemeden (hamile|gebe)\w*|(hamile|gebe)\w*[a-z ]{0,20}ne yapacagimi bilm\w*|(esim|kocam|sevgilim)\w*[a-z ]{0,10}bebe[kg]i istemiyor\w*
haric: dugun|tatil
kaynak: genel bilgi
Planlanmamış bir gebelikte şaşkınlık, korku ve kararsızlık çok doğaldır; bunları hissetmek kötü biri olduğunuzu göstermez. Önce gebeliğin kaç haftalık olduğunu öğrenmek için en kısa sürede kadın doğum doktoruna ya da aile
hekimine gidin; seçenekleriniz haftaya bağlı olduğu için erken görüşmek önemlidir. Karar verene kadar folik asit alın, alkol ve sigaradan uzak durun. Güvendiğiniz biriyle ya da bir ruh sağlığı uzmanıyla konuşun. Kimse
sizi baskıyla bir karara zorlamamalı; baskı ya da şiddet varsa ALO 183'ü arayın.

## cinsiyet-hayal-kirikligi
anahtar: (kiz|erkek|oglan)\w*[a-z ]{0,25}(istiyordum|bekliyordu[mk]|hayal|umuyordum)\w*[a-z ,]{0,30}|cinsiyet\w*[a-z ]{0,15}(uzul|hayal kirik)\w*
baglam: gebe|hamile|bebe|cik
kaynak: genel bilgi
Bebeğin cinsiyeti beklediğiniz gibi çıkmayınca üzülmek yaygındır ve onu sevmeyeceğiniz anlamına gelmez; çoğu anne bu duyguyu bebeği tanıdıkça geride bırakır. Suçluluk duymak yerine duygunuzu eşinize ya da güvendiğiniz
birine söyleyin, bebeğe isim düşünmek ve küçük bir şey almak bağ kurmaya yardım eder. Cinsiyeti babanın spermi belirler; annenin yediği ya da yaptığı bir şeyle ilgisi yoktur, kimse sizi suçlayamaz. Üzüntü iki haftadan
uzun sürüyor ya da çevrenizden baskı görüyorsanız doktorunuza anlatın.

## gebelikte-zor-yasam-olaylari
anahtar: (bosan|isten cik|issiz|ayril(di|iyor)|yas tut|kaybett)\w*[a-z ]{0,25}|(yakinimi|annemi|babami) kaybet\w*
baglam: gebe|hamile
haric: bebe[kg]imi kaybet|dava|avukat|nafaka
kaynak: genel bilgi
Boşanma, iş kaybı ya da bir yakınını yitirmek gebelikte çok ağır gelebilir. Üzülmek ve ağlamak bebeğe tek başına zarar vermez; önemli olan yalnız kalmamanızdır. Her gün üç öğün yemek, uyku ve kısa yürüyüşü koruyun,
kontrolleri aksatmayın. Doğumda ve ilk haftalarda yanınızda olacak bir kişiyi şimdiden belirleyin, yardım tekliflerini kabul edin. Doktorunuza ya da ebenize yaşadığınızı anlatın. Uyuyamıyor, yemek yiyemiyor ya da
umutsuz hissediyorsanız iki haftayı beklemeden ruh sağlığı desteği alın. Sosyal destek için ALO 183 aranabilir.

## engelli-gebe
anahtar: engelli\w*[a-z ]{0,15}|tekerlekli sandalye\w*|gorme engel\w*|isitme engel\w*
baglam: gebe|hamile|anne
haric: cocu[kg]um|oglum|kizim|oto park
kaynak: genel bilgi
Engeli olan kadınların çoğu sağlıklı gebelik geçirir ve bebeğine bakabilir. Gebeliğin başında kadın doğum doktoruyla engelinizi izleyen doktoru bir araya getirin: kullandığınız ilaçlar, denge, idrar yolu, bası yarası ve doğum
biçimi önceden planlanır. Hastaneye erişimi, rampayı, işaret dili tercümanını ve yanınızda kalacak kişiyi doğumdan önce konuşun. Evde alçak alt değiştirme yeri, yandan açılan beşik ve kanguru kolaylık sağlar. Yardım istemek anneliğinizi
azaltmaz; sosyal destek için ALO 183 aranabilir.

## hastaneye-yetisememe
anahtar: (hastane|ambulans)\w*[a-z ]{0,15}yetis\w*[a-z ,]{0,25}|(evde|arabada|yolda) (dogur|dogar|dogum olur|dogum bas)\w*[a-z ]{0,15}|bebe[kg] (geliyor|cikiyor)
baglam: gebe|hamile|dogum|dogur|bebe
uyari: Bebek geliyorsa hemen 112'yi arayın, telefonu hoparlöre alın ve görevlinin söylediklerini yapın.
haric: evde dogurmak
kaynak: genel bilgi
112 yoldayken kapıyı açık bırakın, yalnız kalmayın, yere temiz havlu serip yan yatın ya da yarı oturun. İtme isteğini kısa kısa üfleyerek yavaşlatın. Bebek doğarken çekmeyin, yalnızca destekleyin. Doğunca hemen göğsünüze alın,
havluyla kurulayıp sırtını ovun, başını kapatıp ikinizi örtün. Kordonu çekmeyin ve kesmeyin; plasenta çıkarsa bir torbaya koyup bebeğin yanında tutun. Yola çıkma zamanını doktorunuzla önceden konuşun; önceki doğumu hızlı olan
erken çıkar.

## dogumda-bagirma
anahtar: dogum\w*[a-z ]{0,15}(bagir|ses cikar|utan|ayip)\w*[a-z ]{0,15}
haric: kaka
kaynak: genel bilgi
Doğumda bağırmak, inlemek, ağlamak ya da sinirlenmek ayıp değildir; bedenin ağrıyla baş etme yoludur ve sağlık çalışanları buna alışıktır. Derin, kalın bir "aaa" sesi çıkarmak çeneyi ve kasları gevşetir, tiz çığlık ise çabuk
yorar. Kasılma gelince burundan alıp ağızdan uzun verin, aralarda gevşeyin. Ağrı dayanılmazsa ilaç ya da epidural istemek de zayıflık değildir. Size bağıran, azarlayan ya da küçümseyen olursa yanınızdaki kişi başka bir görevli
isteyebilir, sonra hasta haklarına başvurabilirsiniz.

## spinal-sonrasi-bas-agrisi
anahtar: (spinal|epidural|belden igne)\w*[a-z, ]{0,40}\bbas(i|im)? (cok )?agri\w*[a-z ]{0,10}|(spinal|epidural|belden igne)\w*[a-z ]{0,20}(bas\w* agri|agri|sonra)\w*[a-z ]{0,20}
haric: mi olur|nedir|zararli
uyari: Ateş, ense sertliği, uykuya eğilim, görme bozukluğu ya da bacakta güçsüzlük varsa hemen acile gidin.
kaynak: NHS
Spinal ya da epiduralden sonraki günlerde oturunca ya da ayağa kalkınca artan, düz yatınca azalan baş ağrısı omurilik sıvısının sızmasından olabilir. Doğum yaptığınız hastaneyi arayıp anestezi doktoruna söyleyin. Yatarak
dinlenmek, bol sıvı ve emzirmeye uygun ağrı kesici çoğunlukla yeter; geçmezse sırttan küçük bir işlemle (kan yaması) çabuk düzelir. Bebeği yatarak emzirebilirsiniz. Doğumdan sonra her şiddetli baş ağrısında tansiyon da ölçülmelidir,
çünkü gebelik zehirlenmesi doğumdan sonra da olabilir.

## lohusada-ates
anahtar: (dogum\w*|lohusa\w*|sezaryen\w*)[a-z, ]{0,25}(ates|titri|titreme)\w*[a-z ]{0,15}|(lohusa|logusa) hummasi\w*[a-z ]{0,10}|al basmasi\w*
haric: bebe[kg]im\w* ates|\basi(si|dan)?\b|ates bas
uyari: Lohusalıkta 38 derece ve üzeri ateş ya da titreme varsa beklemeden hastaneye gidin.
kaynak: DSÖ; CDC
Doğumdan sonraki haftalarda ateş ciddiye alınır: rahim, dikiş ya da sezaryen yarası, meme veya idrar yolu enfeksiyonu olabilir. Eskiden "lohusa humması" ya da "al basması" denen ağır hastalıkların bir bölümü buydu; bugün antibiyotikle
tedavi edilir, ama gecikirse hayatı tehdit eder. Kötü kokulu akıntı, artan karın ağrısı, memede kızarık sert bölge, çarpıntı, hızlı soluma ya da kafa karışıklığı acildir. Emzirmeye çoğunlukla devam edilir. Kırmızı kurdele ya da muska
hastalığı önlemez, doktora gitmeyi geciktirmesin.

## dogum-sonrasi-sislik-ve-tansiyon
anahtar: (dogumdan sonra|dogum yapt|lohusa|sezaryen)\w*[a-z ,]{0,30}(sis(ti|lik|me|iyor)|odem|tansiyon)\w*[a-z ]{0,10}
haric: vajina|gogs|meme|dikis|karnim|gaz|bebe[kg]
uyari: Tansiyon 14/9 ve üzeriyse ya da şiddetli baş ağrısı, görme bozukluğu, nefes darlığı varsa hemen hastaneye gidin.
kaynak: CDC; NHS
Doğumdan sonraki ilk hafta ayak ve bileklerin şişmesi, serumlar ve bedendeki fazla su nedeniyle olağandır; 1–2 haftada idrar ve terle atılır. Ayakları yükseltmek, yürümek, su içmek ve tuzu azaltmak yardımcı olur. Gebelik zehirlenmesi ise
doğumdan sonraki 6 haftada da başlayabilir, bu yüzden tansiyonunuzu ölçtürün; gebelikte tansiyonu yükselenler evde her gün ölçer. Tek bacakta şişlik, ağrı, kızarıklık ve ısı artışı pıhtı olabilir: ovmadan hemen acile gidin.

## dogum-sonrasi-idrar-ve-kaka
anahtar: (dogum\w*|sezaryen\w*|dikis\w*)[a-z ]{0,25}(idrar yapam|cis\w* yapam|iseyem|idrarim gelm|ilk kaka|kaka\w* (kork|yapam)|tuvalet\w* (kork|cik[a-z]* kork|cikam))\w*[a-z ]{0,15}
haric: bebe[kg]im
kaynak: genel bilgi
Doğumdan ya da sonda çıktıktan sonra 6 saat içinde idrar yapamıyorsanız hemen ebeye söyleyin; dolu mesane zarar görür ve kanamayı artırır, gerekirse kısa süre sonda takılır. Ilık su dökmek, akan su sesi ve öne eğilmek yardımcı olur.
İlk kaka 2–4 günü bulabilir ve dikişleri açmaz: bol su için, kuru kayısı, sebze ve tam tahıl yiyin, ayaklarınızı küçük bir tabureye koyup acele etmeyin, dikişe temiz pedle hafifçe destek verin. Kabızlık sürerse emzirmeye uygun bir
yumuşatıcıyı doktora sorun. Kaka ya da gaz tutamıyorsanız söyleyin.

## dogum-sonrasi-halsizlik-ve-kontrol
anahtar: dogum\w*[a-z ]{0,20}(kansiz|halsiz|bitkin|hangi (test|kontrol)|tahlil)\w*[a-z ]{0,20}|lohusa\w*[a-z ]{0,20}(halsiz|kansiz)\w*
kaynak: DSÖ; Sağlık Bakanlığı
Doğumdan sonra yorgunluk beklenir, ama solukluk, çarpıntı, baş dönmesi ve merdivende nefes daralması kansızlık olabilir: kan sayımı ve demir depolarına baktırın, demir ilacını doktor önerdiği sürece kullanın. İlk günlerde ve yaklaşık 6.
haftada kontrole gidilir; tansiyon, kanama, dikiş ya da yara, rahim, ruh hali ve korunma konuşulur. Gebelik şekeri olanlara 6–12. haftada şeker testi yapılır; sürekli halsizlikte tiroide de bakılır. Et, yumurta, baklagil ve yeşil sebze yiyin.
Bayılma ya da çok kanama acildir.

## lohusa-beslenmesi
anahtar: lohusa\w*[a-z ]{0,20}(yeme|ne yer|ne ye|beslen|corba)\w*[a-z ]{0,20}|(dogumdan sonra|yeni dogum)\w*[a-z, ]{0,20}(ne yeme|beslen)\w*
haric: serbet|kilo ver
kaynak: DSÖ; genel bilgi
Lohusanın özel ya da çok tatlı yemeklere gereksinimi yoktur; çeşitli ve düzenli yemek iyileşmeyi hızlandırır. Her gün protein (yumurta, et, balık, baklagil, yoğurt), sebze, meyve ve tam tahıl yiyin, bol su için; demirli yemeğin yanına
limon ya da biber koyun. Soğuk su içmek, baklagil ya da soğan yemek yasak değildir. Sezaryenden sonra ilk gün hafif ve sıvı ağırlıklı başlanır. Ziyaretçilerden tencere yemeği isteyin, tek elle yenecek atıştırmalık hazır tutun. Vejetaryenler
B12 ve demire baktırır.

## lohusa-yalniz-birakilmaz
anahtar: (lohusa|kirki cikmamis)\w*[a-z ]{0,20}yalniz\w*[a-z ]{0,20}|\bal karisi\w*|lohusa\w*[a-z ]{0,10}sirt\w* ust?u\w*|dogum\w*[a-z ]{0,20}(usuyorum|usume|sirtim us)\w*
kaynak: genel bilgi
Lohusanın yalnız kalmasının doğaüstü bir tehlikesi yoktur; ama ilk günlerde yanında birinin olması gerçekten yararlıdır: kanama, bayılma ve ateş çabuk fark edilir, anne dinlenebilir. Bu bir yasak değil, destektir; yalnız kalmak
istediğinizde kalabilirsiniz. Doğumdan hemen sonra titremek olağandır, ılık bir örtü yeter; kat kat giyinmek gerekmez, terlemek de olağandır. Günler sonra üşüme ve titreme ateş belirtisi olabilir, ölçün. Olmayan şeyler görmek ya da duymak
"al karısı" değil, acil tedavi gerektiren bir hastalıktır, 112 aranır.

## emzirirken-ilac-ve-tetkik
anahtar: emzir\w*[a-z, ]{0,25}(agri kesici|parasetamol|ibuprofen|ilac|anestezi|narkoz|dis (cek|tedavi|dolgu)|rontgen|\bmr\b|\bemar|tomografi|ameliyat)\w*[a-z ]{0,20}
haric: \bmg\b|\bdoz|gebeyim|hamileyim|kac tane
kaynak: NHS
Emzirirken parasetamol ve ibuprofen kullanılabilir; miktarını eczacıya sorun. Aspirin ve kodein kullanılmaz; migren gibi özel ilaçlar için adını doktora söyleyin. Diş tedavisi, lokal uyuşturma ve röntgen emzirmeyi engellemez, sütü dökmek gerekmez. MR ve ilaçlı çekimlerin çoğunda da ara verilmez,
çekimi yapan doktora emzirdiğinizi söyleyin; radyoaktif madde kullanılan tetkikte ise ara vermek gerekir. Genel anesteziden sonra uyanıp bebeği tutabilecek duruma gelince emzirebilirsiniz; önceden süt sağıp saklayın. Her yeni ilaçta doktor ve eczacıya
emzirdiğinizi söyleyin.

## meme-ucunda-beyaz-nokta-ve-beyazlama
anahtar: (gogus|meme) ?uc\w*[a-z ]{0,25}(beyaz|bembeyaz|sogu[kg]ta|mor|renk)\w*[a-z ]{0,20}|meme ucunda (nokta|kabarci[kg])\w*
haric: hamile|gebe|pamukcu
kaynak: Cleveland Clinic; HSE
Meme ucunda ağrılı küçük beyaz nokta tıkanmış bir süt gözeneği olabilir: iğneyle delmeyin, sıkmayın; emzirmeye devam edin, bebeğin tutuşunu düzeltin, araya soğuk uygulama yapın. Birkaç haftada geçer, geçmezse doktor krem verebilir. Emzirmeden
sonra meme ucunun beyazlaşıp sonra morarıp kızarması ve yanması ise damar kasılmasıdır; soğuk artırır. Göğsü sıcak tutmak, emzirince hemen örtmek ve kuru sıcak uygulamak rahatlatır, önce tutuş düzeltilir. Memede kızarık sert bölge ya da ateş
varsa aynı gün doktora gidin.

## sut-inerken-huzun
anahtar: sut\w* (gelirken|gelince|inerken|inince)[a-z ]{0,20}(sikinti|huzun|uzgun|kotu|ic\w* daral|agla)\w*[a-z ]{0,15}|emzirirken\w*[a-z ]{0,20}(sikinti|ic\w* daral|huzun|uzgun|mutsuz)\w*[a-z ]{0,15}|d ?-?mer\b
haric: hamile|gebe
kaynak: genel bilgi
Süt inmeden hemen önce birden gelen ve birkaç dakikada geçen hüzün, sıkıntı ya da boşluk duygusuna D-MER denir. Hormonların ani değişmesinden olur; bebeği sevmediğiniz ya da kötü anne olduğunuz anlamına gelmez. Ne olduğunu bilmek, o anda su içmek,
yavaş nefes almak ve dikkatini dağıtmak yardımcı olur; uykusuzluk ve kafein artırabilir. Çoğunlukla aylar içinde azalır. Kötü duygu emzirme dışında da sürüyorsa, iki haftadan uzunsa ya da kendinize zarar verme düşüncesi varsa bu depresyon olabilir,
hemen doktora başvurun.

## emzirirken-kol-ve-durus
anahtar: emzir\w*[a-z ]{0,25}(\bel\w*|kol\w*|bile[kg]\w*|omuz\w*|omz\w*|sirt\w*|boyn\w*)[a-z ]{0,15}(uyus|agri|tutul)\w*[a-z ]{0,10}|emzirme (minder|yasti[gk])\w*[a-z ]{0,20}
kaynak: genel bilgi
Emzirirken öne eğilmek boyun, sırt ve bilek ağrısı yapar: siz bebeğe eğilmeyin, bebeği yastıkla meme hizasına kaldırın. Sırtınızı ve kolunuzu yastıkla destekleyin, ayaklarınızın altına tabure koyun, omuzları gevşetin, konumu ve tarafı değiştirin, yan yatarak da
emzirin. Emzirme minderi şart değildir ama işi kolaylaştırır; bebek minderde uyutulmaz. Ellerde gece artan uyuşma bilekte sinir sıkışması olabilir: bileği düz tutan atel iyi gelir, çoğunlukla aylar içinde geçer. Kolda güç kaybı ya da göğüs ağrısı
varsa doktora gidin.

## emerken-ses-ve-ter
anahtar: (emerken|emziriken|emzirirken bebe\w*)[a-z ]{0,20}(ses|sapirda|tikla|cikcik|ter(liyor|ler| dok))\w*[a-z ]{0,15}|sapirdat\w*
baglam: bebe|em(er|zir|iyor)|sut
uyari: Emerken çabuk yoruluyor, hızlı soluyor, morarıyor ya da kilo almıyorsa beklemeden doktora gidin.
kaynak: genel bilgi
Emerken yutma sesi iyidir; şapırtı ya da tıkırtı ise bebeğin memeyi tam tutmadığını, arada bıraktığını gösterir. Ağzı genişçe açılınca, burnu meme ucu hizasındayken yaklaştırın, çenesi memeye gömülsün; dudakları dışa dönük olmalı. Acıtıyorsa küçük
parmağınızla çıkarıp yeniden deneyin. Sürerse, kilo almıyorsa ya da meme ucunuz yaralanıyorsa dil bağına baktırın. Emerken başın biraz terlemesi olağandır: ince giydirin, oda serin olsun. Belirgin soğuk ter kalp sorunu belirtisi olabilir.

## sut-saklama-kabi
anahtar: sut\w*[a-z ]{0,15}(torba|poset|cam sise|kap\b|kabi)\w*[a-z ]{0,20}|(torba|cam sise)\w*[a-z ]{0,10}sut\w*
haric: inek
kaynak: CDC
Sağılan süt için kapaklı cam ya da BPA içermeyen sert plastik kap da, süt için üretilmiş torba da uygundur; sıradan buzdolabı poşeti ve tek kullanımlık şişe kullanılmaz. Cam yıkanıp yeniden kullanılır ama kırılabilir, torba az yer kaplar ve tek
kullanımlıktır. Her kaba yalnız bir öğünde içeceği kadar koyun, donunca genleştiği için üstte boşluk bırakın, tarih yazın, eskiyi önce kullanın. Torbayı yatık dondurup bir kutuya dizin. Süt buzdolabının kapağında değil, arka rafında durur.

## uzun-sure-emzirme
anahtar: (2|3|4|iki|uc|bucuk) yas\w*[a-z ,]{0,20}(hala )?\b(em(iyor|er|zir)|meme)\w*[a-z ]{0,20}|gece memesi\w*[a-z ]{0,20}|gece\w* emme\w*[a-z ]{0,15}(birak|kes)\w*
haric: emekl|hamile|gebe
kaynak: DSÖ; AAP
2 yaşında ve sonrasında emzirmek zararlı değildir; DSÖ 2 yaş ve ötesine kadar önerir, süt besleyici ve koruyucu olmayı sürdürür, çocuğu bağımlı yapmaz. Ne zaman bırakacağınıza siz ve çocuğunuz karar verirsiniz. Öğünlerin yerini almamalı, dişler gece
yatmadan fırçalanmalıdır. Yalnız geceyi bırakmak isterseniz birkaç geceye yayın: emzirmeyi kısaltın, "meme sabah güneş doğunca" gibi basit bir kural koyun, uyanınca su ve sarılma verin, geceyi eşiniz üstlensin. Memeye acı sürmek ve birden ortadan kaybolmak
önerilmez.

## emzirirken-uyuyakalma
anahtar: emzir\w*[a-z ]{0,25}(uyuyakal|uyuyup kal|goz\w* kapan|uykum gel|uykuya dal)\w*[a-z ]{0,10}
haric: bebe[kg] (memede )?uyu
kaynak: AAP
Emzirme hormonları uyku getirir, uyuyakalmak çok yaygındır; önemli olan yeri önceden güvenli yapmaktır. En tehlikeli yer koltuk ve kanepedir: uykunuz varsa bebeği orada emzirmeyin. Yatakta emzirecekseniz yastığı, yorganı ve başka çocuğu uzaklaştırın, uyanır
uyanmaz bebeği kendi yatağına sırtüstü koyun. Telefona alarm kurun, eşinizden 20 dakika sonra bakmasını isteyin, gündüz bebekle birlikte dinlenin. Sigara, alkol ya da uyku veren ilaç kullandıysanız ya da bebek erken doğduysa yatağınıza almayın.

## nefes-tutma-katilma
anahtar: katil(ma|iyor|di)\w*[a-z ]{0,20}|aglarken[a-z ]{0,15}(nefesi\w* tut|katil)\w*
baglam: bebe|cocu|oglu|kizi|nobet|agla
haric: hamile|gebe|gulmekten|toplanti|derse
uyari: Nefesi bir dakikada dönmüyorsa, uzun süre kasılıyor ya da kendine gelmiyorsa hemen 112'yi arayın.
kaynak: NHS; Royal Children's Hospital Melbourne
Katılma nöbetinde çocuk ağlarken ya da canı yanınca nefesini istemeden tutar, morarır ya da solar, kısa süre bayılabilir ve kendiliğinden düzelir. Bilerek yapmaz ve beyne zarar vermez; çoğunlukla 6 ay–6 yaş arasında görülür, sonra geçer. Yan yatırın,
çevresini boşaltın, sakin kalın; sarsmayın, yüzüne su çarpmayın, ağzına parmak sokmayın. İlk kez olduğunda doktora gösterin, demir eksikliğine baktırın, demir tedavisi nöbetleri azaltabilir. 6 aydan küçükse, sık oluyorsa ya da ağlamadan geliyorsa beklemeyin.

## emme-kabarcigi-ve-ic-isaretler
anahtar: duda[gk]\w*[a-z ]{0,20}(su topla|kabarci[kg]|soyul)\w*[a-z ]{0,10}|emme kabarci\w*|(damag|dis et)\w*[a-z ]{0,15}(beyaz|inci)\w*[a-z ]{0,10}
baglam: bebe|yenidogan|aylik|haftalik
haric: ucuk|hamile|gebe
kaynak: genel bilgi
Yeni doğan bebeğin üst dudağının ortasındaki küçük kabarcık ya da soyulma emmekten olur; ağrısızdır, patlatılmaz, krem sürülmez, kendiliğinden geçer. Damakta ve diş etinde görülen küçük beyaz inci gibi noktalar da zararsızdır, diş değildir ve haftalar içinde
kaybolur. Bebek emerken sizi acıtıyorsa tutuşu düzeltin. Kabarcıklar küme halinde, sulu ve ağrılıysa, yakınında uçuklu biri varsa ya da bebek ateşli ve halsizse uçuk olabilir: yenidoğanda uçuk acildir, hemen hastaneye gidin.

## dogumda-bas-sisligi
anahtar: \b(basi|kafasi)\w*[a-z, ]{0,20}(uzamis|dogum sisli|sefal|koni|sivri|yumusak sis)\w*[a-z ]{0,15}|sefal ?hematom\w*|dogumda[a-z ]{0,15}(basi|kafasi)\w* sis\w*
baglam: bebe|yenidogan|dogum
haric: dustu|carpti|hamile|gebe
kaynak: Cleveland Clinic
Normal doğumda ve vakumla doğan bebeğin başı uzamış, sivri ya da şiş olabilir. Yumuşak, yaygın şişlik birkaç günde iner. Başın bir yanındaki sert, yuvarlak şişlik ise kemik üstünde biriken kandır (sefal hematom): beyne zarar vermez, haftalar ya da 2–3 ay
içinde erir. Ovulmaz, bastırılmaz, iğneyle boşaltılmaz. Kan erirken sarılık artabilir, bu yüzden bebeğin rengine bakın. Bebek sararıyor, emmiyor, çok uykulu ya da huzursuzsa, şişlik büyüyor, kızarıyor ya da ısınıyorsa hemen doktora gidin.

## islak-bez-azligi
anahtar: (cis|idrar)\w*[a-z ]{0,10}(\baz\b|azal|yapmiyor|yapmadi)\w*[a-z ]{0,10}|bez\w*[a-z ]{0,10}(kuru|islanm)\w*[a-z ]{0,10}
baglam: bebe|yenidogan|cocu|oglu|kizi|aylik
haric: hamile|gebe|tuvalet egitim|altini islat
uyari: 8 saatten uzun süredir çiş yoksa, bıngıldak çökük, ağız kuru ya da bebek uyuşuksa hemen doktora gidin.
kaynak: NHS
Beşinci günden sonra bebek günde en az 6 ıslak bez yapmalıdır; ilk günlerde daha azdır. Çişin azalması çoğunlukla yeterince süt almadığını, ateş, ishal ya da kusma yüzünden susuz kaldığını gösterir. Daha sık emzirin ya da mama verin, ıslak bezleri sayın; yeni
bezler ıslağı gizlediği için ağırlığına bakın. 6 aydan küçük bebeğe su verilmez. İdrar koyu ve keskin kokuluysa da az sıvı alıyordur. Erkek bebekte çişin damla damla ve zorlanarak gelmesi doktora gösterilmelidir.

## agiz-kokusu
anahtar: ag(iz|zi)\w*[a-z ]{0,10}kok\w*[a-z ]{0,15}
baglam: bebe|cocu|oglu|kizi|yas|aylik
haric: hamile|gebe
kaynak: genel bilgi
Çocukta ağız kokusunun en sık nedeni diş ve dilin iyi fırçalanmaması, ağızdan soluma ve burun tıkanıklığıdır. Günde iki kez diş ve dil fırçalayın, su içirin. Bademcik iltihabı, sinüzit ve diş çürüğü de koku yapar. Tek burun deliğinden gelen kötü kokulu akıntı, buruna
kaçmış bir cisim demektir; aynı gün doktora gidin. Yalnız süt alan bebekte ekşi süt kokusu olağandır. Aseton ya da çürük meyve gibi koku çok susama, kusma veya halsizlikle birlikteyse şeker hastalığı olabilir, acildir. Koku haftalarca sürüyorsa diş hekimine
ve doktora gösterin.

## uykuda-gulme-aglama
anahtar: uyk\w*[a-z ]{0,20}(gul|agl|inle|inli|mirildan|konus)\w*[a-z, ]{0,30}|goz\w* (acik|yari acik) uyu\w*
baglam: bebe|cocu|oglu|kizi|yenidogan|aylik
haric: hamile|gebe|uyumak istem|gulmuyor
kaynak: genel bilgi
Bebekler uykularının yarısını hareketli uykuda geçirir; bu sırada gülümsemek, yüz buruşturmak, inlemek, kısa kısa ağlamak, kol bacak oynatmak ve gözü yarı açık uyumak olağandır. Hemen kucağa almayın: bir iki dakika bekleyin, çoğunlukla uyanmadan yatışır. Gerçekten
uyanıp ağlarsa ihtiyacına bakın. Çocuklarda uykuda konuşmak da zararsızdır. Her nefeste inleme ateş ya da soluma sıkıntısıyla birlikteyse, hareketler ritmik ve tutunca durmuyorsa, göz uyanıkken de kapanmıyorsa doktora gidin.

## dil-cikarma-ve-baloncuk
anahtar: dil\w*[a-z ]{0,10}(disari|cikar)\w*[a-z ]{0,15}|(agzi\w*|tukuru[kg]\w*)[a-z ]{0,10}(balon|kopu[kr])\w*[a-z ]{0,15}|baloncu[kg] cikar\w*[a-z ]{0,10}|yumru[kg]\w*[a-z ]{0,10}(yi|em)\w*
baglam: bebe|yenidogan|aylik
haric: hamile|gebe|oyunca[kg]|kopu[kr]lu kaka
kaynak: genel bilgi
Bebeğin dilini çıkarması, ağzından baloncuk yapması ve yumruğunu emmesi olağandır: ağzını tanır, sizi taklit eder, 3–4. aydan sonra tükürüğü de artar. Yumruğunu emmek ilk aylarda açlık belirtisi olabilir, tokken sakinleşme yoludur; engellemeyin, elini temiz tutun. Ek
gıdaya başlarken dilin kaşığı itmesi de doğaldır, birkaç gün sonra yeniden denenir. Dil hep dışarıda ve büyük duruyorsa, bebek gevşekse ya da emmekte zorlanıyorsa doktora gösterin. Yenidoğanda sürekli köpüklü salya, öksürük ve morarma acildir.

## bebek-kasinmasi
anahtar: (surekli|cok|gece gunduz|her yeri) (kasiniyor|kasinti)\w*[a-z ]{0,10}|kasin(iyor|ti|ma)\w*[a-z ]{0,10}
baglam: bebe|cocu|oglu|kizi|aylik|yas
haric: hamile|gebe|\bbit|maka[td]|gozu|sezaryen|kafasi
kaynak: NHS; genel bilgi
Çocukta kaşıntının en sık nedeni kuru cilt ve egzamadır: kısa ve ılık banyo, kokusuz nemlendirici, pamuklu giysi ve kısa tırnak rahatlatır; yünlü giysi ve kokulu deterjandan kaçının. Isı artışı, böcek ısırığı ve ürtiker de kaşındırır. Gece artan, parmak aralarında ve bilekte
olan, evde başkasında da bulunan kaşıntı uyuz olabilir, ev halkı birlikte tedavi edilir. Kaşıntı ilacı ve kortizonlu krem doktora sorulmadan kullanılmaz. Uykusunu bozuyorsa, yaralar sulanıyorsa ya da cilt sarıysa doktora gidin; yüzde şişme ve nefes darlığı acildir.

## gec-gulumseme-ve-uzanma
anahtar: gulm(uyor|edi)\w*[a-z ]{0,20}|gulumsem(iyor|edi)\w*[a-z ]{0,20}|(oyunca\w*|nesne\w*|esya\w*)[a-z ]{0,10}uzanm\w*[a-z ]{0,10}|(sesi|beni)\w*[a-z ]{0,10}duym(uyor|adi)\w*[a-z ]{0,10}
baglam: bebe|aylik
haric: henuz|hamile|gebe|\besim|telefon
uyari: 3 ayını doldurmuş bebek gülümsemiyor, sesinize ya da yüzünüze tepki vermiyorsa beklemeden çocuk doktoruna gidin.
kaynak: CDC
3 ayını dolduran bebeğin yüzünüze gülümsemesi beklenir; hiç gülümsemiyorsa çocuk doktoruna gösterilir. Çoğu bebek 2. ayda gülümser ve sesinize sakinleşir ya da bakar, 4. ayda oyuncağa uzanır, 6. ayda sesinize döner.
Erken doğanlarda süre beklenen doğum gününden hesaplanır. Yüzünüzü 20–30 santime yaklaştırıp konuşun, şarkı söyleyin, yanıt vermesi için bekleyin. Yüksek seste irkilmiyorsa yenidoğan taramasından geçmiş olsa bile işitme testi istenir. Göz göze gelmiyor, çok gevşek ya da çok sert
duruyorsa veya kazandığı bir beceriyi yitirdiyse hemen gösterin; erken destek çok işe yarar.

## tek-el-ve-farkli-emekleme
anahtar: tek (el|kol|baca[kg])\w*[a-z ]{0,10}kullan\w*[a-z ]{0,10}|pop(o|osu)\w*[a-z ]{0,20}(ilerl|kay|git|surun)\w*|(baca[kg]|kol)\w* surukl\w*[a-z ]{0,10}|geri geri (emekle|git)\w*
baglam: bebe|aylik|emekle
haric: hamile|gebe|pisi[kg]
kaynak: CDC
Emeklemenin tek bir doğru biçimi yoktur: poposunun üstünde kaymak, karnında sürünmek, geri geri gitmek ya da hiç emeklemeden yürümek olağandır. Önemli olan iki kolunu ve iki bacağını da kullanmasıdır. 1 yaşından önce hep tek elini kullanıyorsa, öbür elini yumruk tutuyorsa, bir
bacağını sürüklüyor ya da bir yanı daha sert veya zayıfsa çocuk doktoruna gösterin; bu "solak" olduğu anlamına gelmez, sinir ya da kas sorunu olabilir ve erken fizyoterapi önemlidir. Birden başlayan güçsüzlük, düşme ya da ateşten sonraysa acildir.

## probiyotik-ve-gaz-damlasi
anahtar: probiyoti\w*[a-z ]{0,20}|gaz (damla|ilac|gider)\w*[a-z ]{0,20}|simetikon\w*[a-z ]{0,15}
baglam: bebe|cocu|yenidogan|aylik
haric: hamile|gebe
kaynak: AAFP
Gaz damlasının kolikli bebeklerde boş damladan daha etkili olduğu gösterilememiştir. Bazı probiyotik damlalar anne sütü alan kolikli bebekte ağlamayı biraz azaltabilir, mama alanlarda yararı belirsizdir. İkisi de doktora sorulmadan başlanmaz; erken doğan, hasta ya da bağışıklığı zayıf
bebekte probiyotik enfeksiyona yol açabilir. Önce dik tutup gazını çıkarın, bacaklarını karnına bükün, karnını ovun, kucakta gezdirin; kolik 3–4. ayda geçer. Ağlama ateş, kusma, kanlı kaka ya da kilo alamamayla birlikteyse damla denemeyin, doktora gidin.

## alci-bakimi
anahtar: \balci\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi|yas|kol|baca[kg]
haric: \balcipan|tavan|duvar|hamile|gebe
uyari: Parmaklar morarır, soğur, uyuşur, çok şişerse ya da ağrı giderek artarsa beklemeden acile gidin.
kaynak: genel bilgi
Alçılı kolu ya da bacağı ilk 2–3 gün yastıkla kalpten yukarıda tutun, parmaklarını sık sık oynatsın ve rengine bakın. Alçıyı ıslatmayın: silerek yıkayın ya da su geçirmez kılıf kullanın. Kaşınınca içine çubuk, tarak ya da pudra sokmayın; soğuk üfleyen saç kurutma makinesi rahatlatır.
Bebekte bezi alçının kenarının altına yerleştirip sık değiştirin. Alçı çatlar, ıslanır, gevşer ya da içinden kötü koku gelirse hastaneye gidin. Taşırken alçının ağırlığını elinizle destekleyin. Çıkınca derinin kuru, bacağın ince olması olağandır.

## bebek-icin-su-secimi
anahtar: (musluk|damacana|sise|kaynak|maden|aritma) su\w*[a-z ]{0,20}|hangi su\w*[a-z ]{0,10}|su\w* kaynat\w*[a-z ]{0,15}
baglam: bebe|mama|biberon|aylik
haric: hamile|gebe|banyo
uyari: Mama için damacana ve şişe suyu da kaynatılır, en az 70 derecedeyken toz mamaya eklenir, sonra ılıtılır.
kaynak: DSÖ; NHS
Mama hazırlamak için içme suyu kaynatılır, en çok 30 dakika soğutulur ve en az 70 derecedeyken toz mamaya eklenir; sonra ılıtılır. Şişe suyu da steril değildir, o da kaynatılır; sodyumu düşük olanı seçilir. Maden suyu bebeğe verilmez. Musluk suyu bölgenizde içilebilir nitelikteyse kaynatılıp
kullanılabilir, borular eskiyse ve kuyu suyuysa kullanılmaz. Suyu yeniden yeniden kaynatmayın. Damacananın pompası düzenli temizlenir. 6. aydan sonra bardakla verilen içme suyu ilk aylarda kaynatılıp soğutulabilir. Aynı su yemeklerinde de kullanılır.

## oda-nemi-ve-telsiz
anahtar: (oda|ev)\w*[a-z ]{0,20}nem\w*[a-z ]{0,15}|(nem|buhar) (makine|cihaz)\w*[a-z ]{0,15}|bebe[kg] (telsiz|kamera|monitor)\w*[a-z ]{0,20}|solunum (monitor|takip)\w*
haric: \bkuf|hamile|gebe|rutubet boya
kaynak: AAP
Bebek odasında 20–22 °C ve yüzde 40–60 nem uygundur; nem ölçer ucuzdur. Hava çok kuruysa soğuk buhar makinesi kullanılabilir: sıcak buhar yanık yapar, suyu her gün değiştirilir ve makine temizlenir, yoksa küf ve mikrop yayar; içine uçucu yağ damlatılmaz. Odayı günde birkaç kez kısa süre
havalandırın. Bebek telsizi, bebeği başka odadan duyamıyorsanız işe yarar, şart değildir; kordonu beşikten en az 1 metre uzakta olsun. Nefes ve nabız izleyen aletlerin ani bebek ölümünü önlediği gösterilmemiştir, güvenli uyku kurallarının yerini tutmaz.

## bebek-ihtiyac-listesi
anahtar: (ihtiyac|gerekli esya|alisveris|ceyiz)\w*[a-z ]{0,10}(liste)?\w*|(bebe[kg]|yenidogan) icin (ne al|neler al|gerekli)\w*[a-z ]{0,15}|ikinci el\w*[a-z ]{0,20}
baglam: bebe|yenidogan|dogum
haric: hastane|uyku ihtiyac|su ihtiyac|dogum cantasi
kaynak: AAP; genel bilgi
İlk aylar için gerçekten gerekenler azdır: güvenli, sert yataklı beşik, oto koltuğu, 6–8 body ve tulum, bez, birkaç battaniye ve müslin, ateş ölçer, tırnak makası, bebek arabası ya da kanguru. Mama verecekseniz biberon. Şifonyer, bez kovası, ısıtıcı ve süslü yatak takımı şart değildir; ayakkabı,
yastık ve yan koruyucu alınmaz. İkinci el giysi, küvet ve oyuncak temizlenip kullanılabilir. Oto koltuğu ancak kaza geçirmediğini bildiğiniz birinden ve süresi dolmadıysa alınır; beşiğin çubuk aralığı 6 santimi geçmemeli, eksik parçası olmamalıdır.

## bebege-taki
anahtar: \b(taki\b|altin\b|kunye|bileklik|bilezik|yuzu[kg]|emzik zinciri|\bigne\w* tak)\w*[a-z ]{0,20}
baglam: bebe|yenidogan
haric: hamile|gebe|gram|fiyat|kupe|kula[kg]
kaynak: AAP
Bebeğe takı takılması önerilmez: kolye ve zincir boğabilir, bileklik ve yüzük parmağı sıkabilir, kopan parça yutulabilir. Çengelli iğneyle takılan altın ve nazarlık açılıp batabilir. Törende fotoğraf için takılacaksa siz yanındayken birkaç dakika kalsın, uykuda ve oto koltuğunda mutlaka çıkarılsın;
altınları bebeğe değil bir keseye ya da yastığa takmak daha güvenlidir. Kehribar ve diş kolyesi de kullanılmaz, diş ağrısına yararı yoktur. Parmağa ya da bileğe dolanan ip ve saç telini de denetleyin: parmak şiş ve morsa hemen acile gidin.

## bebegi-havaya-atma-ve-gidiklama
anahtar: havaya (at|firlat|zipla)\w*[a-z ]{0,15}|gidikla\w*[a-z ]{0,20}|omzu\w*[a-z ]{0,10}tasi\w*
baglam: bebe|cocu|aylik|yas
haric: hamile|gebe|top
kaynak: genel bilgi
Bebeği havaya atmak önerilmez: düşme tehlikesi vardır ve boyun kasları zayıf olduğundan başı savrulur; özellikle 1 yaşından küçüklerde yapılmaz. Bunun yerine sıkıca tutup yavaşça kaldırmak, dizde hafif sallamak ve ce-ee oynamak eğlencelidir. Kızgınlıkla sarsmak ise beyin kanamasına yol açar, asla
yapılmaz. Gıdıklamak kısa ve yumuşaksa zararsızdır; bebek başını çevirir, kasılır ya da nefessiz gülerse durun, gülmesi hoşlandığını göstermeyebilir. Büyük çocuk "dur" deyince hemen durmak, bedeninin ona ait olduğunu öğretir.

## bebekle-kis-yayla-ve-kalabalik
anahtar: \b(kis(in|ta)?\b|kar(da|li)?\b|kar yag\w*|sogu[kg]\w*|yayla\w*|yuksek (yer|rakim)\w*|dag(a|da)?\b)[a-z ]{0,20}(cik|gotur|gez|git)\w*[a-z ]{0,10}|\b(cami|cenaze|dugun|mevlit|avm|kalabalik)\w*[a-z ]{0,20}(gotur|git|cik|gir|gid)\w*[a-z ]{0,10}
baglam: bebe|yenidogan|aylik
haric: dugun|bayram|hamile|gebe|kirk
kaynak: AAP; genel bilgi
Soğukta bebeğinizle kısa süre dışarı çıkabilirsiniz: sizden bir kat fazla giydirin, başını, elini ve ayağını kapatın, yüzünü örtmeyin, içeri girince üstünü hafifletin; çok ayaz, rüzgâr ve tipide çıkmayın. İlk 2–3 ayda düğün, cenaze, mevlit ve AVM gibi kapalı kalabalıklara mümkünse götürmeyin, giderseniz
kısa kalın, elden ele vermeyin, yüksek hoparlörden uzak durun. Yayla ve 2500 metreye kadar yükseklik sağlıklı bebekte sorun olmaz; sık emzirin, güneşten koruyun. Erken doğan, kalp ya da akciğer hastası bebek için önce doktora sorun.

## goz-ovusturma-ve-tek-goz-kapatma
anahtar: goz\w*[a-z ]{0,10}(ovustur|ovala|kasi)\w*[a-z ]{0,10}|(tek|bir) goz\w*[a-z ]{0,10}(kapat|kis|kirp)\w*[a-z ]{0,10}|yakin\w*[a-z, ]{0,15}(tek|bir) goz\w*[a-z ]{0,10}
baglam: bebe|cocu|oglu|kizi|yas
haric: hamile|gebe|\besim
kaynak: AAP; genel bilgi
Çocuk en çok uykusu gelince gözünü ovuşturur. Gün boyu sürüyorsa alerji (kaşıntı, sulanma, hapşırma), kuru göz ya da kaçan bir toz olabilir: soğuk ıslak bez koyun, ellerini yıkayın; damlayı doktora sorun. Bir gözünü kapatması, başını eğerek bakması, gözünü kısması ya da kitaba çok yaklaşması görme
kusuru, göz kayması ya da göz tembelliği işaretidir ve göz doktoruna gösterilmelidir; göz tembelliği küçük yaşta tedavi edilir. Fotoğrafta bir gözbebeğinin beyaz parlaması, birden başlayan kayma, ağrı ya da ışığa bakamama varsa beklemeyin.

## cocuga-ilac-icirme
anahtar: ilac\w*[a-z ]{0,20}(icmiyor|icir|tukur|kus(tu|uyor)|karistir|almiyor|verirken)\w*[a-z ]{0,20}|suru[pb]\w*[a-z, ]{0,20}(icmiyor|icir|tukur|kus)\w*[a-z ]{0,10}
baglam: bebe|cocu|oglu|kizi|yas|aylik|suru[pb]
haric: hamile|gebe|\bmg\b|kac (ml|olcek|damla)|yanlislikla|\bfazla
kaynak: GOSH; Seattle Children's
İlacı kaşık yerine ölçülü enjektörle verin: çocuğu dik oturtun, ucu yanağın iç yanına koyun, azar azar sıkıp yutmasını bekleyin; boğazına fışkırtmayın, ağlarken ya da yatarken vermeyin. Önce ne olduğunu kısaca söyleyin, enjektörü ona tutturun, sonra sevdiği bir içecek verin. İlacın bir yiyeceğe katılıp
katılmayacağını eczacıya sorun; dolu biberona katılmaz, bitmezse ilaç eksik kalır. "Şeker" demeyin. Tükürür ya da kusarsa kendiliğinizden yeniden vermeyin, eczacıyı ya da doktoru arayın. Tadı ya da biçimi için başka seçenek isteyin.

## hastane-ve-ameliyata-hazirlik
anahtar: ameliyat\w*[a-z, ]{0,25}(hazirl|anlat|kork)\w*|(ameliyat|hastaneye yat|hastanede yat|kan aldir|asi ol)\w*[a-z ]{0,25}(hazirl|kork|nasil|anlat)?\w*|igne\w*[a-z ]{0,10}kork\w*[a-z ]{0,15}
baglam: cocu|oglu|kizi|yas
haric: igneden|hamile|gebe|sezaryen|sunnet|asidan sonra|asi takvim
kaynak: AAP; genel bilgi
Çocuğa doğruyu, yaşına uygun ve kısa anlatın: küçük çocuğa 1–2 gün, okul çağındakine bir hafta önce. Ne olacağını, acıyabileceğini, yanında olacağınızı söyleyin; "hiç acımayacak" ve "iğne yaptırırım" denmez. Oyuncağıyla doktorculuk oynayın. Sevdiği oyuncağı ve battaniyesini götürün, nerede bekleyeceğinizi
söyleyin. İğnede kucağınızda dik tutun, balon üfletin ya da öyküyle oyalayın, bebeği emzirin. Ameliyat öncesi açlık saatlerine tam uyun, nezle ve ateşi haber verin. Sonrasında bebeksi davranması ve kötü uyuması birkaç hafta sürebilir.

## ses-kisikligi
anahtar: (ses\w*[a-z ]{0,10}(kisil|kisi[kg]|cikmiyor|catalla))\w*[a-z ]{0,10}|ses kisikli\w*[a-z ]{0,10}
baglam: bebe|cocu|oglu|kizi|yas
haric: hamile|gebe|televizyon|telefon|bilgisayar
uyari: Dinlenirken nefes alırken ötme sesi, zor soluma, salya akıtma ya da yutamama varsa hemen 112'yi arayın.
kaynak: genel bilgi
Ses kısıklığı çoğunlukla nezleden, bağırmaktan ya da uzun ağlamaktan olur ve bir iki haftada geçer. Bol su verin, dumandan uzak tutun, odayı nemlendirin; sesini dinlendirsin ama fısıldamasın, fısıltı sesi daha çok yorar. Havlar gibi öksürük varsa krup olabilir, çocuğu sakin tutup doktora gösterin. Birden, oyun
ya da yemek sırasında başladıysa boğazına bir şey kaçmış olabilir, acile gidin. Üç haftadan uzun sürüyorsa, sık yineliyorsa ya da bebeğin ağlaması doğduğundan beri kısıksa kulak burun boğaz doktoru bakmalıdır.

## haritali-dil-ve-tirnak-lekesi
anahtar: (harita|cografi|catla[kg]|yarikli) ?\w*[a-z ]{0,10}dil\w*|dil\w*[a-z ]{0,15}(harita|cografi|kirmizi yama|desen)\w*[a-z ]{0,10}|tirna\w*[a-z ]{0,10}beyaz\w*[a-z ]{0,10}
baglam: bebe|cocu|oglu|kizi|yas|dil
haric: hamile|gebe|turkiye|konusma|\bders
kaynak: Mayo Clinic; genel bilgi
Dilde kenarı beyaz, ortası kırmızı ve yeri günden güne değişen harita gibi lekeler zararsızdır, bulaşıcı değildir ve tedavi gerekmez; aylar içinde kaybolup yeniden çıkabilir. Ekşi ve baharatlı yiyecek yakıyorsa ara verin, dili yumuşak fırçayla temizleyin. Tırnaktaki küçük beyaz lekeler çoğunlukla hafif
çarpmadandır, kalsiyum eksikliğini göstermez, tırnakla birlikte uzar gider. Dil çok ağrıyor, ateş var, leke silinmiyor ve hep aynı yerdeyse ya da dil çilek gibi kıpkırmızıysa doktora gidin. Tırnaklar kaşık gibi çukur ya da çok solgunsa demir eksikliğine bakılır.

## dis-degisimi-ve-caprasik-dis
anahtar: sut di(s|si)\w*[a-z ]{0,20}(dus|salla|cekil)\w*[a-z ]{0,10}|di(s|si|sleri)\w*[a-z ]{0,20}(caprasi[kg]|arali[kg]|ust uste|one cik|egri|arkadan cik)\w*[a-z ]{0,10}|(dis tel|ortodon)\w*[a-z ]{0,20}|dis et\w*[a-z ]{0,10}(sis|kana|apse)\w*
baglam: cocu|oglu|kizi|yas|sut di|bebe
haric: hamile|gebe|arasinda ip
kaynak: genel bilgi
Süt dişleri çoğunlukla 6 yaşında alt ön dişlerden başlayarak düşer, 12 yaşına kadar sürer; bir yıl erken ya da geç olması olağandır. Sallanan dişi çocuk diliyle oynatsın, ip bağlayıp çekmeyin. Süt dişlerinin aralıklı olması iyidir, kalıcı dişlere yer açar. Kalıcı diş arkadan çıktı ve süt dişi 2–3 ayda
düşmediyse diş hekimine gidin. Çapraşıklık, parmak emme ya da ağızdan soluma varsa 7 yaşında ortodonti muayenesi yaptırın. Diş etinde sivilce gibi şişlik çürük dişin apsesidir: aynı gün diş hekimine gidin; yüzde şişme ve ateş acildir.

## soguk-ve-hastalik-inanislari
anahtar: (\bterli\b|soguk su|ciplak aya[kg]|yalin ?aya[kg]|islak sac|sogu[kg]\w* (ic|bas)|cereyan)\w*[a-z ]{0,25}(hasta|usut|ic|bas|cik|kal|ol)?\w*
baglam: cocu|oglu|kizi|bebe|yas
haric: evde ciplak|evde yalin|hamile|gebe|dus al|sicak carp|ates
kaynak: genel bilgi
Nezle ve gribi soğuk değil virüsler yapar: terliyken su içmek, soğuk su, çıplak ayakla basmak ya da saçı ıslak çıkmak tek başına hastalık yapmaz. Susayan çocuğa su verin, terliyken de içebilir; çok soğuksa yavaş içsin. Güvenli yerde çıplak ayak yürümek ayağı güçlendirir. Kışın hastalıkların artması
kapalı ve havasız yerde birlikte olmaktandır; el yıkamak, havalandırmak ve aşı daha çok korur. Yine de üşümemesi için ıslak giysiyi değiştirin, soğukta saçını kurutup bere takın. Çok soğukta uzun kalmak gerçek donmaya yol açabilir.

## agiz-ici-yaralanma
anahtar: duda[gk]\w*[a-z ]{0,10}(patla|yaril|kana)\w*[a-z ]{0,10}|dil\w*[a-z ]{0,10}(isir|kana|yaril)\w*[a-z ]{0,10}|bagi yirtil\w*
baglam: bebe|cocu|oglu|kizi|yas
haric: hamile|gebe|kedi|kope[kg]|havuc
uyari: Ağzı açık duran ya da dudak kenarını aşan kesikte aynı gün hastaneye gidin; durmayan kanama ya da zor solumada 112'yi arayın.
kaynak: genel bilgi
Dudak ve dil kesiği çok kanar ama çabuk iyileşir. Çocuğu öne eğip oturtun, temiz ıslak bezle 10 dakika bastırın, dışarıdan soğuk uygulayın; büyük çocuk buz emebilir. Dudağın kenar çizgisini aşan, ağzı açık duran ya da dilde boydan boya kesik dikiş ister, aynı gün
hastaneye gidin. Küçük kesikler ve üst dudağı dişe bağlayan bağın yırtılması dikiş gerektirmez. Birkaç gün ekşi, tuzlu ve sıcak yemek vermeyin, yemekten sonra su içirin. Diş sallanıyor ya da kırıldıysa diş hekimi bakmalıdır.

## civi-batmasi
anahtar: (civi|pasli|teneke|igne|tel)\w*[a-z ]{0,15}(bat|kes|gir)\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas|aya[kg]|\bel
haric: hamile|gebe|kaynana|elektrik
uyari: Derine saplanmış cismi çıkarmayın; üstünü oynatmadan kapatıp acile gidin.
kaynak: genel bilgi
Çivi batması dışarıdan küçük görünür ama mikrobu derine taşır. Ellerinizi yıkayın, yarayı akan suyla 5 dakika yıkayıp temiz bezle örtün, sıkıca kapatmayın; tütün, salça ya da kahve basmayın. Aynı gün doktora gidin: tetanos aşısının tam olup olmadığına bakılır, içeride parça ya da ayakkabı lastiği kalmış
olabilir. Tetanos yalnız pastan değil, topraktan ve kirli yaradan bulaşır. Sonraki günlerde ağrı, kızarıklık, şişlik ya da akıntı artıyorsa, basamıyorsa veya ateş varsa beklemeyin. Atılmış enjektör battıysa hemen acile gidin, iğneyi kapalı kapta götürün.

## zararsiz-yenenler
anahtar: (pastel|boya|silika|tebesir|hamur|kedi mama|kope[kg] mama|kum|kagit|karinca|\bbocek)\w*[a-z ]{0,15}(yedi|yuttu|yemis|yalad|yiyor)\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|bebe|yas
haric: hamile|gebe
uyari: Ne yediğinden emin değilseniz ya da kusma, uyku hali, soluk güçlüğü varsa hemen 114 veya 112'yi arayın.
kaynak: genel bilgi
Çocuk boyası, oyun hamuru, kâğıt, kedi maması ya da bir böcek az miktarda yendiğinde çoğunlukla zararsızdır. Ağzını silin, su içirin, kusturmayın. Ürünün paketini elinize alıp 114 Ulusal Zehir Danışma Merkezi'ni arayın, ücretsizdir ve gün boyu açıktır. Silika jel poşeti zehirli değildir ama boğulmaya yol açabilir;
renkli olanı sorun. Duvar boyası, tiner, pil, mıknatıs, deterjan, ilaç, böcek ilacı ve bitki ise farklıdır: belirti beklemeden 114'ü ya da 112'yi arayın. Toprak ve kâğıt yemek haftalarca sürüyorsa demir eksikliğine baktırın.

## seker-ve-hareketlilik
anahtar: seker\w*[a-z ]{0,20}(hiperaktif|hareketli|kudur|azdir|bagimli|cok yi|yerse)\w*[a-z ]{0,15}|(hiperaktif|hareketli)\w*[a-z ]{0,15}seker\w*
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe
kaynak: AAP; genel bilgi
Şekerin çocukları hiperaktif yaptığı araştırmalarda gösterilememiştir; doğum günü ve bayram gibi zaten heyecanlı anlarda çok yendiği için öyle görünür. Yine de azaltmak iyidir: diş çürüğü, fazla kilo ve iştahsızlık yapar. Tip 1 şeker hastalığına yol açmaz, ama uzun süre çok şekerli beslenmek ve fazla kilo tip 2 riskini
artırır. 2 yaşından önce eklenmiş şeker verilmez; sonra tatlıyı ödül ya da ceza yapmadan, yemekle birlikte ve ara sıra verin. Şekerli içecek yerine su ve süt sunun. Hareketlilik her yerde ve aylardır sürüyorsa doktora danışın.

## tek-tip-ve-agizda-tutan
anahtar: (sadece|yalniz|hep)[a-z ]{0,15}(makarna|pilav|patates|ekme[kg]|ayni yeme)\w*[a-z ]{0,15}|(yeme[kg]|lokma|agzin)\w*[a-z ]{0,15}(agzinda tut|bekletiyor|cignemi|yutmuyor)\w*[a-z ]{0,10}|sofra\w*[a-z ]{0,10}otur\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas|bebe
haric: sofra|hamile|gebe|bogaz\w* takil
kaynak: NHS; genel bilgi
Bir dönem hep aynı yemeği istemek 2–5 yaşta olağandır. Sevdiğinin yanına her öğünde çok az yeni bir yiyecek koyun, yorum yapmadan siz de yiyin; bir besini kabul etmesi 10–15 deneme sürebilir. Öğünü 20–30 dakikada bitirin, peşinden tabakla koşmayın, ekran açmayın, arada süt ve abur cubur vermeyin. Lokmayı ağzında
tutuyorsa küçük ve yumuşak lokma verin, bir yudum suyla yuttuğunu görün, bu halde yatırmayın. Kilo veriyor, 20'den az çeşit yiyor, yutarken öksürüyor ya da belli dokuları görünce kusuyorsa çocuk doktoruna danışın.

## makat-kasintisi
anahtar: (maka[td]|popo|anus)\w*[a-z ]{0,15}(kasi|kasin|kizar)\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas|bebe
haric: hamile|gebe|pisi[kg]
uyari: Gece artan makat kaşıntısında kıl kurdu için doktora gidin; ilaç bütün ev halkına birlikte verilir.
kaynak: NHS
Çocukta gece artan makat kaşıntısının en sık nedeni kıl kurdudur: sabah tuvaletten önce makat çevresinde ya da kakada beyaz iplik gibi, kıpırdayan kurtlar görülebilir. Doktora gidin; ilaç bütün ev halkına birlikte verilir. Tırnakları kısa kesin, sabah yıkayın, çamaşır ve çarşafı değiştirin, elleri yemekten önce ve
tuvaletten sonra yıkatın. İyi silinmeme, ıslak mendil ve kabızlık çatlağı da kaşındırır. Makat çevresinde keskin sınırlı parlak kızarıklık ve ağrı bakteri enfeksiyonu olabilir. Kaşıntının yanında kanama ya da çocuğun korktuğu bir durum varsa mutlaka doktora anlatın.

## cis-tutma-ve-sik-cis
anahtar: cis\w*[a-z ]{0,10}tut(uyor|ma)\w*[a-z ]{0,10}|(sik|sik sik|dakikada bir|surekli)[a-z ]{0,15}(cis|tuvalet)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|susuyor|su iciyor|tuvalet egitim
uyari: Birden başlayan sık çişte idrar tahlili yaptırın; yanma, ateş ya da çok susama varsa aynı gün doktora gidin.
kaynak: NHS; genel bilgi
Oyuna dalan çocuk çişini tutabilir; bu, kaçırmaya ve idrar yolu enfeksiyonuna yol açar. 2–3 saatte bir kısa tuvalet molası koyun, ayakları yere ya da tabureye değsin, acele ettirmeyin, kızmayın; okul tuvaletinden çekiniyorsa öğretmeniyle konuşun. Bol su verin, kabızlığı düzeltin. Birden başlayan, yalnız gündüz
olan ve ağrısız sık çiş çoğunlukla gerginliktendir, haftalar içinde geçer; yine de idrar tahlili yaptırın. Yanma, ateş, kan, bel ağrısı ya da yeniden altına kaçırma varsa aynı gün, çok susama ve kilo kaybı varsa beklemeden doktora gidin.

## pipi-sorunlari
anahtar: (pipi|penis|sunnet deri|testis|torba)\w*[a-z ]{0,20}(kizar|sis|kucu[kg]|yapisi[kg]|agri|iltihap|su topla|hidrosel|balon)\w*[a-z ]{0,10}|hidrosel\w*[a-z ]{0,15}
baglam: bebe|cocu|oglu|yas|hidrosel
haric: hamile|gebe|\besim|kocam|sunnet oldu|sunnetten sonra|cop
uyari: Testiste birden başlayan ağrı ve şişlik ya da geri çekilip yerine gelmeyen sünnet derisi acildir, hemen hastaneye gidin.
kaynak: NHS
Küçük çocukta sünnet derisinin yapışık olması olağandır, zorla geri çekilmez; yıllar içinde ayrılır. Uçta kızarıklık ve şişlik iltihap olabilir: sabunsuz ılık suyla yıkayın, doktora gösterin, çiş yaparken ağlıyor ya da ateşi varsa aynı gün gidin. Torbada ağrısız, yumuşak sıvı birikmesi (hidrosel) çoğunlukla 1–2 yaşına
kadar geçer; büyüyüp küçülüyorsa ya da 2 yaşında sürüyorsa ameliyat gerekebilir. Pipi kilolu çocukta karın altındaki yağa gömülü olduğu için küçük görünebilir; emin değilseniz muayenede sorun, çocuğun yanında bunu konuşmayın.

## meme-tomurcugu-sertligi
anahtar: meme\w*[a-z ]{0,15}(sert|kitle|yumru|sis)\w*[a-z ]{0,10}
baglam: kizi|oglu|cocu|yas|bebe
haric: hamile|gebe|emzir|\bsut|annem|\besim|emer|emiyor
kaynak: genel bilgi
Ergenliğin başında, kızlarda 8 yaşından sonra meme ucunun altında düğme gibi, dokununca acıyan sertlik meme tomurcuğudur; bir yanda önce başlaması olağandır, ezilmez, ameliyat edilmez. 8 yaşından önce çıkarsa erken ergenlik yönünden çocuk doktoruna gidilir. Erkeklerde ergenlikte benzer sertlik çoğunlukla 1–2 yılda geçer.
Yenidoğanda iki cinste de annenin hormonlarından meme şişebilir, sıkılmaz. Kızarık, sıcak, çok ağrılı ya da akıntılı meme, ateş ve hızla büyüyen kitle aynı gün gösterilir. Çocuğunuza bunun hastalık değil büyüme belirtisi olabileceğini anlatın.

## tukurme-ve-ciglik
anahtar: (cocu|oglu|kizi)\w*[a-z ]{0,20}tukur(uyor|me)\w*[a-z ]{0,10}|cigli[kg]\w*[a-z ]{0,15}
baglam: cocu|oglu|kizi|yas|bebe
haric: hamile|gebe|gece|uyku|ilac|surup|surub|yemegi|balgam|kan
kaynak: AAP; genel bilgi
Tükürme ve çığlık küçük çocukta ses ve tepki denemesidir; büyük tepki vermek, gülmek ya da bağırmak pekiştirir. Yüz ifadenizi değiştirmeden, göz hizasında kısa söyleyin: tükürmenin yalnız lavaboya, yüksek sesin dışarıda olduğunu anlatın; sonra dikkatini başka işe çevirin. Birlikte silmesini isteyin. Sakin sesle konuşunca
hemen ilgilenin ve övün. Açlık, yorgunluk ve kalabalıktan önce davranın. Kızgınsa duygusunu adlandırmasına yardım edin. Konuşması gecikmişse derdini böyle anlatıyor olabilir; çığlık ağrı, uyku ya da işitme sorunuyla birlikteyse doktora danışın.

## tekrarlayan-davranislar
anahtar: sira(ya|li)\w* diz\w*[a-z ]{0,10}|kendi etrafinda don\w*[a-z ]{0,10}|done done\w*[a-z ]{0,10}|takintili\w*[a-z ]{0,10}|(hep|israrla) ayni (oyunca|sey|kitab)\w*[a-z ]{0,15}
baglam: cocu|oglu|kizi|yas|bebe
haric: hamile|gebe|\besim
kaynak: CDC
2–4 yaşında oyuncak dizmek, dönmek, hep aynı kitabı ya da bardağı istemek yaygındır; yineleme güven verir ve öğretir. Çocuk size bakıyor, gösteriyor, taklit ediyor, sizinle oynuyor ve konuşması ilerliyorsa çoğunlukla sorun değildir. Oyununa katılıp küçük değişiklikler ekleyin, düzenini birden bozmayın. Bunların yanında adına
bakmama, işaret etmeme, göz temasının az olması, sözcük kaybı ya da düzen bozulunca uzun süre yatışmama varsa otizm açısından değerlendirme gerekir: çocuk doktoruna ya da çocuk psikiyatrisine beklemeden başvurun, erken destek önemlidir.

## duyusal-hassasiyet
anahtar: (ses|gurultu|etiket|kumas|corap|dokun|koku|isi[kg])\w*[a-z ]{0,15}(rahatsiz|hassas|kula[kg]\w* kapat|dayanam)\w*[a-z ]{0,15}|kula[kg]\w* kapat(iyor|ma)\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas|bebe
haric: hamile|gebe|agri|hoparlor
kaynak: genel bilgi
Bazı çocuklar elektrikli süpürge, etiket, dikişli çorap ya da kalabalıktan başkalarından çok rahatsız olur; bu nazlanma değildir. Etiketi kesin, yumuşak ve dikişsiz giysi alın, gürültüden önce haber verin, gerekirse kulaklık takın, sessiz bir köşe yapın. Zorla alıştırmayın, küçük adımlarla ve onun kontrolünde deneyin; hamur, kum ve
sallanma gibi oyunlar rahatlatır. Çoğunda büyüdükçe azalır. Giyinmeyi, yemeyi, okulu engelliyorsa ya da göz teması ve konuşma sorunu eşlik ediyorsa çocuk doktoruna danışın. Birden başlayan kulak kapatma kulak ağrısından olabilir.

## anne-babayi-yatakta-gordu
anahtar: (bizi|anne|baba|yatakta|iliski)\w*[a-z ]{0,20}(gordu|yakaladi|girdi)\w*[a-z ]{0,10}
baglam: cocu[a-z ]{0,30}(yatakta|iliski)|(yatakta|iliski)[a-z ]{0,30}|cinsel
haric: hamile|gebe|bebe[kg]imi|ruya|televizyon
kaynak: genel bilgi
Bağırmadan örtünün ve sakin bir sesle odasına gitmesini, birazdan geleceğinizi söyleyin. Sonra yanına gidip ne gördüğünü ve ne düşündüğünü sorun; küçük çocuk çoğunlukla kavga ettiğinizi sanır. Kısa ve yalın anlatın: anne babanın birbirine sevgisini gösterdiğini, bunun yetişkinlere özel olduğunu ve kimsenin canının yanmadığını söyleyin.
Kızmayın, utandırmayın, ayrıntıya girmeyin. Bundan sonra kapıyı kilitleyin ve odaya girerken kapı çalma kuralı koyun. Tek bir olay ruhsal zarar vermez. Oyununda sürekli yineliyor ya da çok kaygılıysa uzmana danışın.

## oyuncak-cinsiyeti
anahtar: (oglum|erkek)\w*[a-z ]{0,15}(bebekle oyn|kiz oyunca|barbie|etek|oje|pembe)\w*[a-z ]{0,15}|(kizim|kiz)\w*[a-z ]{0,15}(araba\w* oyn|erkek oyunca|erkek gibi)\w*[a-z ]{0,10}|kiz oyunca[kg]\w*[a-z ]{0,10}
haric: hamile|gebe
kaynak: AAP; genel bilgi
Oyuncağın cinsiyeti yoktur. Erkek çocuğun bebekle, mutfak setiyle oynaması; kız çocuğun araba ve topla oynaması gelişimi destekler: bebek bakım ve şefkati, blok ve top hareket ve düşünmeyi güçlendirir. 2–6 yaşta giysi ve rol denemek olağandır, cinsel yönelimini belirlemez. Alay etmeyin, elinden almayın, utandırmayın; çevreden gelen sözlere
"bizde her oyuncakla oynanır" gibi kısa yanıt verin. Farklı oyuncaklar sunup seçimi ona bırakın. Çocuk bu konuda çok mutsuzsa ya da alay ediliyorsa bir çocuk ruh sağlığı uzmanı size yol gösterebilir.

## bebek-nereden-gelir
anahtar: nereden gel(dig|dim|di|ir)\w*[a-z ]{0,15}|bebek(ler)? nasil (dogar|olur|geldi)\w*[a-z ]{0,10}|karnina nasil gir\w*
baglam: cocu|oglu|kizi|soruyor|sordu|anlat
haric: hamileyim|gebeyim
kaynak: AAP
Önce ne bildiğini sorun, yalnızca sorduğu kadarına kısa ve doğru yanıt verin. 3–4 yaşa: bebeğin annenin karnındaki rahim denen özel yerde büyüdüğünü ve hazır olunca doğduğunu söylemek yeter. 5–6 yaşa: bebeğin anneden gelen yumurtayla babadan gelen tohumun birleşmesinden oluştuğunu anlatabilirsiniz. Leylek öyküsü ve "ayıp, sorma" demek merakı
bitirmez, başka yerden öğrenmesine yol açar. Beden bölümlerinin gerçek adlarını kullanın. Bilmiyorsanız sonra yanıtlayacağınızı söyleyip sözünüzü tutun. Yaşına uygun kitaplar işinizi kolaylaştırır.

## soz-dinlemiyor-ve-cok-soru
anahtar: (beni |soz\w* |lafimi )?dinlemiyor\w*[a-z ]{0,10}|soz dinle\w*[a-z ]{0,10}|(surekli|hep|cok) (neden|soru|konusuyor)\w*[a-z ]{0,15}|bebek gibi konus\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|\besim|kocam|muzik|patron
kaynak: AAP; genel bilgi
Uzaktan seslenmek yerine yanına gidin, göz hizasına inin, adını söyleyip tek ve kısa bir istek söyleyin: "Ayakkabını giy." 5 saniye bekleyin, yaptığında hemen teşekkür edin. Soru gibi değil, yalın söyleyin; iki seçenek verin, oyunu bitirmeden önce 5 dakika haber verin. Aynı kuralı her seferinde uygulayın. "Neden" soruları 3–5 yaşta zihnin
geliştiğini gösterir: kısa yanıtlayın, "sence neden?" diye sorun. Bebeksi konuşma yeni kardeş ya da değişiklik döneminde sıktır, normal sesle yanıt verin. Arkadan seslenince de duymuyorsa işitme testi yaptırın.

## evde-konusup-okulda-susan
anahtar: (okul|kres|disari|yabanci)\w*[a-z ]{0,20}(konusmuyor|hic konusm|susuyor)\w*[a-z ,]{0,20}|secici konusm\w*|selektif mutizm\w*
baglam: cocu|oglu|kizi|yas|mutizm|konusm
haric: hamile|gebe
kaynak: NHS
Evde rahat konuşup okulda ya da yabancıların yanında aylarca hiç konuşmayan çocukta seçici konuşmazlık olabilir. İnat ya da utangaçlık değildir, konuşma kaygısıdır; çocuk konuşmak ister ama donup kalır. Konuşmaya zorlamayın, rüşvet vermeyin, herkesin içinde "hadi söyle" demeyin. Başıyla, işaretle ya da fısıltıyla katılmasına izin verilsin; öğretmeniyle
birlikte plan yapın, okul boşken orada onunla oynayın, bir arkadaşıyla başlayın. Okula yeni başlayanda ilk ay sessizlik olağandır. Bir aydan uzun sürüyorsa çocuk psikiyatrisine başvurun, erken tedavi çok işe yarar.

## cocukta-uzuntu-ve-kaygi
anahtar: (cocu|oglu|kizi)\w*[a-z ]{0,25}(depresyon|mutsuz|uzgun|icine kapan|kaygili|endiseli|hicbir seyden zevk)\w*[a-z ]{0,15}|cocu[kg]ta depresyon\w*
haric: hamileyim|gebeyim|lohusa|dogum sonra
uyari: Çocuk ölmekten ya da kendine zarar vermekten söz ederse yalnız bırakmayın, hemen 112'yi arayın.
kaynak: AAP; NHS
Çocuklar üzüntüyü huysuzluk, öfke, karın ve baş ağrısı, uyku ve iştah değişikliği ya da oyundan uzaklaşmayla gösterebilir. Yanına oturun, ne gördüğünüzü yumuşakça söyleyip dinleyin; "üzülecek ne var" demeyin, hemen çözmeye çalışmayın. Uyku, yemek, açık hava ve birlikte oyun düzenini koruyun, ekranı azaltın. Taşınma, ayrılık, zorbalık gibi bir neden arayın,
öğretmeniyle konuşun. İki haftadan uzun sürüyor, okulunu, uykusunu, arkadaşlığını bozuyor ya da kendini değersiz buluyorsa çocuk psikiyatrisine başvurun. Bu sizin başarısızlığınız değildir ve tedavi edilir.

## kendine-vurma
anahtar: kendi(ne|ni|sine|sini)\w*[a-z ]{0,10}(vuruyor|vurma|isir(iyor|ma)|tirmal|yumru[kg])\w*[a-z ]{0,10}|kafasini vuruyor\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|bebe|yas|aylik
haric: hamile|gebe|\besim|yere at
kaynak: AAP; genel bilgi
1–3 yaşında çocuk kızınca, yorulunca ya da kendini anlatamayınca başına vurabilir, elini ısırabilir; çoğunlukla geçicidir ve ciddi zarar vermez. Sakin kalın, elini yumuşakça tutun ya da araya yastık koyun, kısa söyleyin, sonra ısırabileceği bir diş kaşıyıcı ya da vurabileceği bir minder verin. Büyük tepki göstermeyin, isteğini bu yüzden yerine getirmeyin.
Sakinken duygu sözcükleri ve işaretler öğretin. Kulak ve diş ağrısı da yapabilir. İz bırakıyor, her gün oluyor, 4 yaşından sonra sürüyor ya da konuşma ve göz teması sorunu varsa doktora gidin.

## sevmiyorum-diyen-cocuk
anahtar: (nefret ed|senden nefret|seni sevmiyorum|kotu annesin|baska anne)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas|dedi
haric: hamile|gebe|\besim|kocam|kaynan|kayinval
kaynak: genel bilgi
Küçük çocuk "seni sevmiyorum" derken çoğunlukla o anki kızgınlığını anlatır; sevgisinin bittiğini göstermez. Kırılsanız da aynı sözle karşılık vermeyin, sevginizi geri çekmeyin, uzun ders vermeyin. Kızdığını gördüğünüzü ve onu yine de sevdiğinizi kısa bir cümleyle söyleyin, kuralınızdan vazgeçmeyin. Sakinleşince neye kızdığını konuşun, kızgınlığını kırmadan
söylemenin yolunu gösterin. Siz de kızınca aynı dili kullanın. Bu sözler her gün, öfke ve içe kapanmayla sürüyorsa ya da evde korktuğu bir şey varsa bir çocuk ruh sağlığı uzmanıyla görüşün.

## zorbalik-yapan-cocuk
anahtar: (cocu|oglu|kizi)\w*[a-z ]{0,20}(zorbalik yap|zorba|arkadasin\w* (vur|it|dov|alay)|arkadaslarin\w* (vur|it|dov|alay)|hile)\w*[a-z ]{0,15}
haric: hamile|gebe|ugruyor|yapiyorlar|yapiliyor
kaynak: AAP; UNICEF
Savunmaya geçmeden dinleyin, olanı öğretmeninden de öğrenin. Çocuğa kötü olduğunu değil, davranışının yanlış ve karşısındakini incittiğini söyleyin; ne hissetmiş olabileceğini düşündürün ve özür dileyip onarmasını isteyin. Vurmak ve aşağılamakla cezalandırmak zorbalığı öğretir. Ne zaman olduğuna bakın: ilgi, kıskançlık, kendisinin zorbalığa uğraması ya da evde
gördüğü davranış olabilir. İyi davrandığında fark edin, öfkelenince uzaklaşmayı oynayarak çalışın. Oyunda hile 5–6 yaşta sıktır, kuralı sakince hatırlatın. Sürüyorsa okulla ve çocuk ruh sağlığı uzmanıyla çalışın.

## disarida-huysuzluk-ve-kaybolma
anahtar: (misafirli[kg]|restoran|lokanta|market|avm|park)\w*[a-z ]{0,20}(huysuz|durmuyor|kaybol|kosu|uslu)\w*[a-z ]{0,20}|kaybol(ma|ursa|du)\w*[a-z ]{0,15}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|telefon|kopegim|sac\w* kaybol
kaynak: AAP; genel bilgi
Tok ve uykusunu almış götürün, gitmeden ne yapacağınızı ve iki kuralı söyleyin, küçük bir görev ve oyuncak verin, kısa kalın; taşkınlaşınca dışarı çıkıp sakinleştirin. Kaybolmaya karşı parlak giysi giydirin, telefonunuzu bileğine ya da cebine yazın, adınızı ve numaranızı ezberletin, o gün fotoğrafını çekin. Çocuğa kaybolursa olduğu yerde durmasını, görevliye ya da
çocuklu bir aileye söylemesini, kimseyle dışarı çıkmamasını öğretin. Kaybolduysa hemen adını yüksek sesle bağırın, görevliye haber verin, kapıları tutturun ve birkaç dakikada bulunmazsa 112'yi arayın.

## beden-guvenligi-ve-yabancilar
anahtar: (iyi|kotu|guvenli) dokunus\w*[a-z ]{0,20}|yabanci\w*[a-z ]{0,20}(ne ogret|karsi|sekersiz|git)\w*[a-z ]{0,15}|mahrem\w*[a-z ]{0,15}|ozel bolge\w*[a-z ]{0,20}(ogret|anlat)\w*
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|dil ogren
kaynak: NSPCC; AAP
3–4 yaşından başlayarak banyo ve giyinme sırasında sakin anlatın: mayonun kapattığı yerler özeldir, sağlık ve temizlik için dışında kimse bakamaz, dokunamaz, fotoğraf çekemez. Beden bölümlerinin gerçek adlarını öğretin. Kimseyi öpmek zorunda olmadığını, istemediğinde "hayır" deyip uzaklaşabileceğini söyleyin. Üzen sır olmaz: birinin sakla dediği şeyi size
anlatmasını, hiç kızmayacağınızı bilsin. Tehlike çoğunlukla yabancı değil tanıdıktır; "yabancıyla konuşma" yetmez. Kimin onu alabileceğini belirleyin, bir parola koyun. Korkutmadan, kısa kısa yineleyin.

## istismar-suphesi
anahtar: istismar\w*[a-z ]{0,20}|(biri|birisi|amca|dayi|komsu|ogretmen)\w*[a-z ]{0,20}(elled|dokundu|dokunmus)\w*[a-z ]{0,10}|taciz\w*[a-z ]{0,15}
baglam: cocu|oglu|kizi|yas|bebe
haric: is ?yeri|patron
uyari: Çocuk tehlikedeyse 112'yi, bildirmek ve danışmak için ALO 183'ü hemen arayın.
kaynak: Aile ve Sosyal Hizmetler Bakanlığı; NSPCC
Önce çocuğu o kişiden uzak tutun ve onunla yüzleşmeyin. Çocuğun yanında sakin durun; ona inandığınızı ve suçun onda olmadığını siz söyleyin. Tekrar tekrar sormayın, ayrıntı istemeyin; kendi anlattığını onun sözcükleriyle yazın, görüşmeyi uzmanlar yapar. Yakın zamanda olduysa çocuğu yıkamadan ve
giysisini değiştirmeden hastaneye ya da polise gidin. Açıklanamayan morluk, cinsel bölgede ağrı ya da kanama, yaşına uymayan cinsel davranış, birinden birden korkma uyarıcı olabilir ama tek başına kanıt değildir. Bildirmek için emin olmanız gerekmez. Sonrasında çocuk ruh sağlığı desteği alın, siz de yalnız kalmayın.

## yangin-trafik-ve-numara
anahtar: yangin\w*[a-z ]{0,20}(ogret|yapmali|anlat|ne yap|cocu)\w*[a-z ]{0,10}|trafik kural\w*[a-z ]{0,15}|karsidan karsiya\w*[a-z ]{0,15}|telefon numara\w*[a-z ]{0,15}ogren\w*
baglam: cocu|oglu|kizi|yas|ogret
haric: hamile|gebe|ceza|ehliyet
kaynak: AAP; genel bilgi
Yangında çocuğa saklanmamasını, eğilerek dışarı çıkmasını, oyuncak için dönmemesini ve giysisi tutuşursa durup yere yatıp yuvarlanmasını oyunla öğretin; evde buluşma noktası belirleyin, duman dedektörü takın, kibriti kaldırın. Yolda 10 yaşına kadar elinden tutun: çocuk hızı ve uzaklığı iyi kestiremez. Durma, iki yöne bakma, yeşil insan ışığında sürücüyle göz göze gelerek geçme
kuralını her seferinde birlikte yapın; top peşinden yola koşulmayacağını çalışın. 4–5 yaşında adını, adresini, telefonunuzu ve 112'yi şarkı yaparak ezberletebilirsiniz; 112'nin oyun olmadığını anlatın.

## harclik-ve-hediye
anahtar: (harcli[kg]|\bpara (ver|biriktir|istiyor)|hediye bekle|hediye ist)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|bebe[kg]e hediye|\besim|kocam
kaynak: genel bilgi
Çocuk 5–6 yaşında az miktarda haftalık harçlıkla parayı öğrenmeye başlayabilir: aynı gün verin, bir bölümünü kumbaraya, bir bölümünü istediğine ayırsın; yanlış harcarsa hafta sonuna kadar beklesin, hemen tamamlamayın. Harçlığı ceza yapmayın, evin ortak işleri için para vermeyin. Her çıkışta hediye beklemesini önlemek için gitmeden ne alınacağını söyleyin, isteklerini bir listeye
yazın, birkaç gün sonra yeniden bakın. "Paramız yok" yerine neye harcamayı seçtiğinizi anlatın. Hediye yerine birlikte geçirilen zaman sunun. Aile büyükleriyle sınırı önceden konuşun.

## arkadas-edinme
anahtar: arkadas\w*[a-z ]{0,10}(yok|edinem|bulam|istemiyor)\w*[a-z ]{0,15}|(oyun )?arkadas\w* (ol|edin)\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|vuruyor|zorba|kiz arkadas|erkek arkadas
kaynak: AAP; genel bilgi
3 yaşından önce çocuklar yan yana oynar, gerçek arkadaşlık 4–5 yaşta gelişir; bir iki iyi arkadaş yeter, sayısı önemli değildir. Aynı çocukla sık ve kısa buluşma ayarlayın, 1–2 saat, yapılandırılmış bir oyunla; siz yakında olun ama yönetmeyin. Evde oyuna katılma, sıra bekleme ve paylaşma cümlelerini oynayarak çalışın. Çekingen çocuğu itmeyin, ısınması için erken gidin. Öğretmenine
kiminle oynadığını sorun. Yalnız kalmaktan mutluysa zorlamayın. Hep dışlanıyor, okula gitmek istemiyor, başkalarının duygusunu hiç anlamıyor ya da mutsuzsa bir uzmana danışın.

## oyuncak-silah-ve-siddetli-oyun
anahtar: (oyunca[kg] )?(silah|tabanca|kilic)\w*[a-z ]{0,20}|siddet\w*[a-z ]{0,15}(oyun|film|video)\w*[a-z ]{0,15}|(kahraman|super ?man|orumcek adam)\w*[a-z ]{0,15}(taklid|atla|gibi)\w*
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|\besim|kocam|babasi\w* silah|gercek silah
kaynak: AAP; genel bilgi
Çubuktan kılıç yapıp savaş oyunu oynamak küçük çocuklarda yaygındır ve tek başına saldırgan yapmaz; oyuncak silah almak zorunda değilsiniz. Kurallar koyun: canı yanan olursa oyun durur, yüze doğrultulmaz, istemeyen oynamaz. Şiddet içeren video ve bilgisayar oyunları ise farklıdır, küçük çocukta korku ve saldırganlığı artırabilir; yaş sınırına uyun, birlikte izleyin.
Kahramanların uçmasının gerçek olmadığını, pencereden ve yüksekten atlanmayacağını açıkça söyleyin. Evde gerçek silah varsa boş, kilitli ve mermisi ayrı yerde olmalı; çocuk bulursa dokunmadan size haber vermeyi bilmelidir.

## video-ve-youtube
anahtar: \b(youtube|tiktok|video)\w*[a-z ]{0,25}|(telefon|ekran|tablet)\w*[a-z ]{0,10}(bagimli|kopam|elinden dus)\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|bebe|yas|aylik
haric: hamile|gebe|kanal ac|para kazan|dugun|paylas
kaynak: AAP; DSÖ
18 aydan küçüklere görüntülü görüşme dışında ekran önerilmez; 2–5 yaşta günde en çok 1 saat, birlikte ve seçilmiş içerik uygundur. Kısa videoların kendiliğinden ardı ardına gelmesi bırakmayı zorlaştırır: otomatik oynatmayı kapatın, çocuk profili açın, içeriği önceden indirin, telefonu eline bırakmayın. Başlamadan süreyi söyleyin, bitince ne yapacağınızı hazırlayın. Yemekte,
yatak odasında ve uykudan önceki bir saatte ekran olmasın; siz de telefonu kaldırın. Kısınca birkaç gün öfkelenmesi beklenir, kararlı kalın. Konuşması gecikiyor, uykusu ve oyunu bozuluyorsa doktora danışın.

## spor-ve-kurslar
anahtar: (hangi )?spor\w*[a-z ]{0,20}(kac yas|basla|uygun|kurs|yapmali)?\w*|(bale|jimnasti[kg]|futbol|karate|basketbol|muzik aleti|piyano|gitar|satranc|\bkurs)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|emzir|yuzme|dogumdan sonra|mac kac
kaynak: AAP
3–5 yaşta en iyi spor serbest oyundur: koşmak, tırmanmak, top, dans; günde en az 3 saat hareket yeter. Kurallı takım sporlarına çoğu çocuk 6 yaş civarında hazır olur. Bale ve jimnastik gibi kurslar küçükler için oyun biçiminde ve kısa olmalı, zorlayıcı esnetme yapılmamalıdır. Tek spora erken yaşta yüklenmek sakatlık ve bıkkınlık yapar, haftada en az 1–2 gün dinlensin. Çalgıya çoğu
çocuk 5–7 yaşta başlayabilir, öncesinde şarkı ve ritim yeter; satranç da 5–6 yaşta oyunla öğrenilir. Birkaç deneme dersi alın, istemiyorsa zorlamayın. Boş zamanı da kalsın.

## ikinci-dil
anahtar: (ikinci|yabanci) dil\w*[a-z ]{0,20}|ingilizce\w*[a-z ]{0,20}(ogren|basla|ogret|kac yas)?\w*
baglam: ne zaman|cocu|oglu|kizi|yas|bebe|aylik
haric: hamile|gebe|cevir|odev
kaynak: AAP; genel bilgi
İkinci dil doğumdan başlayarak öğrenilebilir, konuşmayı geciktirmez ve kafa karıştırmaz; çocuğun başta dilleri karıştırması olağandır. En etkili yol, o dili iyi konuşan birinin her gün onunla oynayıp konuşmasıdır. Evde kimse bilmiyorsa ana dilinizi zengin konuşmak daha değerlidir; haftada birkaç saatlik kurs ve şarkılar tanışıklık sağlar, akıcı konuşma beklenmez. Video tek başına küçük
çocuğa dil öğretmez. Ana dilinden utandırmayın, onu da sürdürün. İki dildeki sözcükleri birlikte sayılır: 2 yaşında iki dilde toplam 50 sözcüğü yoksa bunu iki dile bağlamayın, doktora danışın.

## disleksi-ve-ustun-yetenek
anahtar: disleksi\w*[a-z ]{0,20}|harf\w*[a-z ]{0,15}ters\w*[a-z ]{0,10}|sag\w*[a-z ]{0,5}sol\w*[a-z ]{0,10}karistir\w*|ogrenme (guclu|bozuklu)\w*[a-z ]{0,10}|ustun (zeka|yetenek)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas|disleksi|ustun
haric: hamile|gebe
kaynak: NHS
Harfleri ters yazmak ve sağını solunu karıştırmak okulun ilk iki yılında sıktır, tek başına disleksi değildir. Geç konuşma, tekerleme ve kafiyeyi öğrenememe, harf seslerini unutma, zekâsına göre çok yavaş okuma ve ailede öykü varsa değerlendirme gerekir; tanı çoğunlukla 7–8 yaşta konur. Tembellik değildir. Önce görme ve işitmeye baktırın, sonra okulun rehberlik servisi, RAM
ya da çocuk psikiyatrisine başvurun. Üstün yetenekte erken ve zengin konuşma, güçlü bellek, yoğun merak görülür; internet testleri güvenilir değildir, RAM değerlendirir. İkisi aynı çocukta da olabilir.

## odev-ve-okul-korkusu
anahtar: odev\w*[a-z ]{0,20}|okul (kork|fobi)\w*[a-z ]{0,10}|okula gitmek istem\w*[a-z ]{0,10}|ozel okul\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas|okul korku
haric: hamile|gebe|universite|matemati[kg] soru|yap bana|odevimi|carpi|matemati[kg]|yardim et|\bcoz
kaynak: genel bilgi
Okula gitmek istemeyen çocuk çoğunlukla ayrılmaktan, bir arkadaşından, öğretmenden ya da başaramamaktan çekinir; sabah karın ağrısı buna eşlik edebilir, tatilde geçer. Neyin zor geldiğini sakin sorun, öğretmenle aynı gün konuşun. Hasta değilse evde tutmak korkuyu büyütür: kısa vedalaşın, tam saatinde alın, birkaç gün daha kısa kalmasını okulla ayarlayın. Ödevde aynı saat ve sessiz bir
yer seçin, 10–15 dakikada bir ara verin, onun yerine yapmayın, çabasını övün. İki haftadan uzun sürüyor, zorbalık ya da öğrenme güçlüğü varsa çocuk psikiyatrisine başvurun.

## evlat-edinmeyi-anlatmak
anahtar: evlat edin\w*[a-z ]{0,25}(soyle|anlat|ogren|bil)\w*[a-z ]{0,10}|evlatli[kg]\w*[a-z ]{0,20}|koruyucu aile\w*[a-z ]{0,20}
haric: emzir|hamile|gebe
kaynak: AAP; genel bilgi
Evlat edinildiğini çocuk sizden ve erken duymalıdır: 2–4 yaşından başlayarak, "bizim ailemiz seni böyle buldu" diye başlayan sıcak bir aile öyküsüyle anlatın, büyüdükçe ayrıntı ekleyin. Geç yaşta başkasından öğrenmek güveni sarsar. Onu doğuran kişiyi kötülemeyin, "seçilmiş" ya da "kurtarılmış" gibi ağır yük bindirmeyin; bunun onun yaptığı bir şeyden olmadığını söyleyin. Fotoğraf ve belgelerden
bir anı kutusu yapın. Soruları yıllar içinde yeniden gelir, üzülebilir ve kızabilir, dinleyin. Koruyucu ailede kalan çocuğa da ne kadar kalacağını dürüstçe anlatın. İl müdürlüğünün uzmanlarından destek isteyin.

## uzaktaki-ya-da-hasta-ebeveyn
anahtar: (babas|annes|baban|annen|ebeveyn)\w*[a-z ]{0,20}(hapis|cezaev|asker|yurt ?disi|uzakta|hasta|kanser|hastanede)\w*[a-z ]{0,25}|(annem|babam|dedes|anneannes|babaannes)\w*[a-z ]{0,10}(kanser|cok hasta)\w*[a-z ]{0,25}
baglam: cocu|oglu|kizi|yas|anlat|soyle
haric: hamile|gebe|vize
kaynak: genel bilgi
Çocuklar bir şeylerin ters gittiğini sezer; söylenmeyince suçu kendinde arar. Yaşına uygun, kısa ve doğru söyleyin, yalan uydurmayın. Hastalıkta hastalığın adını, bulaşmadığını, onun yüzünden olmadığını ve ona kimin bakacağını anlatın; tutamayacağınız söz vermeyin. Cezaevinde olan ebeveyn için büyüklerin de yanlış yapabildiğini ve bunun sonucunu yaşadığını söyleyin, onu kötülemeyin. Uzakta olanla
düzenli görüntülü konuşma, takvimde gün sayma, resim gönderme ve sesiyle kaydedilmiş masal bağı korur. Günlük düzeni sürdürün, öğretmenine haber verin. Uyku ve davranış haftalarca bozulursa uzman desteği alın.

## evcil-hayvan-olumu
anahtar: (kedi|kope[kg]|kus|balig|hayvan|hamster)\w*[a-z ]{0,10}(oldu|olmus|kaybettik|olumu)\b[a-z ]{0,20}
baglam: evcil hayvan|cocu|oglu|kizi|yas|anlat|uzul
haric: hamile|gebe|hasta oldu|ne oldu|isir
kaynak: AAP
Doğruyu yalın söyleyin: hayvanınızın öldüğünü, bedeninin artık çalışmadığını ve geri gelmeyeceğini anlatın. "Uyudu" ve "kaçtı" demeyin; uykudan korkabilir ya da beklemeyi sürdürür. Üzülmesine ve ağlamasına izin verin, sizin de üzüldüğünüzü görsün. Ölümün çocuğun yaptığı bir şeyden olmadığını ona anlatın. Birlikte gömmek, fotoğrafına bakmak, resim yapmak ya da çiçek dikmek vedalaşmaya yardım eder. Aynı soruyu günlerce
sorabilir, sabırla yanıtlayın. Hemen yenisini almayın, yası geçsin. Haftalarca yemiyor, uyuyamıyor ya da siz de öleceksiniz diye ayrılamıyorsa uzmana danışın.

## ozel-gereksinimli-cocuk
anahtar: ozel gereksinim\w*[a-z ]{0,25}|engelli cocu\w*[a-z ]{0,20}|(serebral palsi|beyin felci)\w*[a-z ]{0,20}|\bcozger\w*|isitme cihaz\w*[a-z ]{0,20}|\bram\b[a-z ]{0,20}(rapor|basvur)\w*
haric: serebral palsili|serebral palsi nedir|hamileyim|gebeyim|telefon ram|bellek
kaynak: NHS; genel bilgi
Tanıdan sonra şok, üzüntü ve öfke doğaldır; sizin suçunuz değildir. Tedaviye erken başlamak en önemli adımdır: serebral palside fizyoterapi, işitme kaybında cihazı uyanık olduğu her an takmak ve bol konuşmak gelişimi belirgin etkiler. Hastaneden özel gereksinim raporu (ÇÖZGER) alınır, sonra rehberlik araştırma merkezine (RAM) özel eğitim için başvurulur; adımları hastanenin sosyal hizmet birimine sorun.
Öteki çocuklarınıza durumu yalın anlatın, onlara da zaman ayırın, bakıcı rolü yüklemeyin. Aynı durumdaki ailelerle görüşün, nöbetleşe dinlenin. Siz tükenirseniz destek isteyin, ALO 183 de yol gösterir.

## cok-sakin-bebek
anahtar: (cok sakin|hic aglam|hic ses)\w*[a-z ]{0,20}
baglam: bebe|yenidogan|aylik|haftalik
haric: hamile|gebe
kaynak: genel bilgi
Bazı bebekler yaradılıştan sakindir; uyanıkken çevresine bakıyor, iyi emiyor, kilo alıyor, sesinize ve yüzünüze tepki veriyorsa bu bir sorun değildir. Sakin bebeği de siz başlatarak sık kucağa alın, konuşun, oynayın ve ilk haftalarda beslenme saatini kaçırmamak için uyandırın. Acıkınca bile ağlamıyor, zor uyanıyor, zayıf emiyor, gevşek duruyor, 3 aylıkken gülümsemiyor ya da sese tepki
vermiyorsa beklemeden doktora gösterin. Her zamankinden birden daha sessiz ve uyuşuk olan, ateşi çıkan ya da emmeyen bebek hastadır, hemen hastaneye götürün.

## agza-batan-cisim
anahtar: (agzi|bogazi|damag)\w*[a-z ]{0,15}(kalem|cubuk|dis fircasi|kasik|sis)\w*[a-z ]{0,15}(bat|sapla|gir)\w*[a-z ]{0,10}|(kalem|cubuk|dis fircasi)\w*[a-z ]{0,15}(agzin|bogazin|damag)\w*[a-z ]{0,15}(bat|sapla)\w*
baglam: bebe|cocu|oglu|kizi|yas
haric: hamile|gebe
uyari: Cisim saplı duruyorsa çıkarmayın; soluk güçlüğü, yutamama ya da durmayan kanamada hemen 112'yi arayın.
kaynak: genel bilgi
Ağzında kalem, çubuk ya da diş fırçasıyla düşen çocukta damaktaki delik küçük görünse de derin olabilir; belirtisi olmasa bile aynı gün hastaneye götürün. Çocuğu dik oturtun, öne eğin, kanı tükürsün. Yemek ve içecek vermeyin, ağzına parmak ya da bez sokmayın. Batan cismi yanınızda götürün, ucu kırıldıysa söyleyin.
Sonraki 2–3 gün boyun şişmesi, ateş, baş ağrısı, uyku hali, kolda bacakta güçsüzlük olursa hemen dönün. Ağzında cisimle yürümemeyi ve koşmamayı öğretin, dişlerini oturarak fırçalasın.

## bogulma-ilk-yardim
anahtar: (bogaz\w* (kac|takil)\w*|bogul\w*|heimlich)[a-z ]{0,25}(ilk yardim|ne yap|nasil)\w*[a-z ]{0,10}|(ilk yardim|heimlich)\w*[a-z ]{0,15}(bogul|bogaz)?\w*
haric: suda|deniz|havuz|yanik|elektrik|canta|hamile|gebe|kurs|sertifika
uyari: Güçlü öksürüyorsa vurmayın. Soluk alamıyor ya da morarıyorsa biri hemen 112'yi arasın; bayılırsa kalp masajına başlayın.
kaynak: NHS
Önce öksürüp öksüremediğine bakın: güçlü öksürüyorsa vurmayın, öksürmesini sağlayıp yanında kalın. Öksüremiyor, ağlayamıyor ya da ses çıkaramıyorsa hemen başlayın. 1 yaşından küçük bebekte: kolunuzun üstüne yüzüstü, başı aşağıda yatırıp kürek kemiklerinin arasına 5 kez vurun; çıkmazsa sırtüstü çevirip göğüs
kemiğinin ortasına iki parmakla 5 kez bastırın, karnına asla bastırmayın. 1 yaşından büyükte: öne eğip sırtına 5 kez vurun; çıkmazsa arkasından sarılıp göbeğin üstüne içeri ve yukarı 5 kez bastırın. Çıkana kadar sırayla sürdürün. Görmediğiniz cismi parmakla aramayın. Karna bası yapıldıysa sonra doktora gösterin.

## kalp-masaji
anahtar: (kalp masaj|suni solunum|temel yasam|\bcpr)\w*[a-z ]{0,20}
haric: film|dizi
uyari: Soluk almıyorsa hemen 112'yi arayın, telefonu hoparlöre alın. Bebekte soluğu ağzına ve burnuna birlikte üfleyin; ağzını, burnunu tıkamayın.
kaynak: NHS
Sırası şöyledir. Önce seslenip ayağına ya da omzuna dokunun, sonra en çok 10 saniye soluğuna bakın. Soluk yoksa sırtüstü sert yere yatırın, başını hafifçe geri itip çenesini kaldırın. Ardından 5 kez soluk üfleyin: bebekte kendi ağzınızla onun hem ağzına hem burnuna birden üfleyin, çocukta burnunu sıkıp ağzına üfleyin; göğsü
kalkmalı. Sonra göğsün ortasına 30 bası ve 2 soluk, durmadan yineleyin. Bası göğsün üçte biri kadar derin, saniyede yaklaşık 2 kez olur; bebekte iki parmak, çocukta tek elin ayası kullanılır. Yalnızsanız ve telefon yoksa 1 dakika uygulayıp arayın. Ambulans gelene kadar bırakmayın. İlk yardım kursunda uygulamalı öğrenin.

## suda-bogulma
anahtar: (suda|deniz\w*|havuz\w*|kuvet\w*)[a-z ]{0,15}bogul\w*[a-z ]{0,20}|su yut\w*[a-z ]{0,20}(oksur|nefes)\w*
haric: hamile|gebe
uyari: Suda tepkisiz kaldıysa, soluğu zorsa ya da sudan çıktıktan sonra sürekli öksürüyorsa hemen 112'yi arayın.
kaynak: Nationwide Children's Hospital; Cleveland Clinic
Kendinizi tehlikeye atmadan çocuğu sudan çıkarın. Soluk almıyorsa hemen 5 kurtarıcı solukla kalp masajına başlayın; karnına basıp su çıkarmaya çalışmayın. Soluyorsa yan yatırın, ıslak giysisini çıkarıp ısıtın. Sudan güçlükle çıkarılan her çocuk iyi görünse de hastanede izlenir, belirtiler ilk saatlerde başlayabilir: süren öksürük, hızlı soluma, kusma, alışılmadık
uyku hali. Küçük çocuk birkaç santim suda, sessizce boğulabilir: küvet, kova ve şişme havuz boşaltılır, suyun yanında kol boyu uzaklıkta durulur, havuz dört yanından çitle kapatılır.

## yanik-ilk-yardim
anahtar: yani[kg]\w*[a-z ]{0,20}(ilk yardim|ne yap|ne sur|dis macun|salca|yogurt)\w*[a-z ]{0,10}|haslan\w*[a-z ]{0,15}
haric: gunes|hamile|gebe
uyari: Yanığı 20 dakika serin akan su altında tutun. Yüz, el, genital bölge, avuçtan büyük ya da su toplayan yanıkta ve bebekte 112'yi arayın.
kaynak: NHS; British Red Cross
Yanığı hemen serin, buzlu olmayan akan suyun altında 20 dakika tutun; ilk 3 saat içinde yararlıdır. Bu sırada bezi, takıyı ve giysiyi çıkarın, deriye yapışanı bırakın, çocuğun geri kalanını sıcak tutun. Sonra üstüne streç film ya da temiz bezi gevşekçe koyun, sarmayın. Buz, diş macunu, yoğurt, salça, yağ ve pudra sürmeyin,
kabarcığı patlatmayın. Küçük, yalnız kızarık yanık evde izlenebilir; elektrik ve kimyasal yanıkta her zaman hastaneye gidilir. Önlemek için bebek kucağınızdayken sıcak içecek içmeyin, tencere saplarını içeri çevirin.

## elektrik-carpmasi
anahtar: elektrik carp\w*[a-z ]{0,25}|priz\w*[a-z ]{0,15}(ilk yardim|onlem|kapak)\w*
haric: fatura
uyari: Bayılma, yanık, düzensiz soluma varsa ya da yüksek akıma kapıldıysa hemen 112'yi arayın.
kaynak: genel bilgi
Çocuk hâlâ akıma bağlıysa çıplak elle dokunmayın: önce sigortayı indirin ya da fişi çekin; yapamıyorsanız kuru tahta ya da plastik bir sopayla kabloyu uzaklaştırın. Sonra soluğuna bakın, soluk yoksa kalp masajına başlayın. Yanığı akan suyla soğutun ama önce elektriğin kesildiğinden emin olun. Belirtisi olmasa da aynı gün doktora götürün: akım kalbi
ve içerideki dokuları etkileyebilir, ağız yanığı günler sonra kanayabilir. Evde kaçak akım rölesi olsun, prizlere kapak takın, yıpranmış kabloyu ve şarj aletini ortada bırakmayın.

## ilk-yardim-cantasi
anahtar: (ilk yardim|ecza) (canta|dolab|kutu)\w*[a-z ]{0,20}|evde (hangi|ne) ilac\w*[a-z ]{0,15}
haric: hamile|gebe|deprem
kaynak: genel bilgi
Evde şunlar yeter: steril gaz, sargı bezi, bant, yara bandı, serum fizyolojik, tek kullanımlık eldiven, küçük makas, cımbız, dijital ateş ölçer, soğutucu jel, streç film ve ölçülü ilaç enjektörü. Doktorunuzun önerdiği yaşa uygun ateş düşürücü ve ishal için ağız yoluyla sıvı tedavisi paketi bulunabilir. Kusturucu, aspirin, öksürük şurubu ve kalan antibiyotik çocuk için
tutulmaz. Çantayı kilitli ve yüksek yerde saklayın, altı ayda bir son kullanma tarihine bakın. Üstüne 112'yi, 114 Ulusal Zehir Danışma Merkezi'ni, aile hekiminizi, çocuğun kilosunu ve alerjilerini yazın.

## menenjit-belirtileri
anahtar: menenjit\w*[a-z ]{0,20}(belirti|nasil|bulas|anla)?\w*|bardak testi\w*
haric: \basi(si|yi|lar)?\b|hamile|gebe
uyari: Menenjitten şüpheleniyorsanız döküntü beklemeyin, hemen 112'yi arayın.
kaynak: NHS
Menenjit beyin zarının iltihabıdır, saatler içinde ağırlaşabilir. Belirtiler her sırayla çıkabilir: ateş, soğuk el ve ayaklar, kusma, şiddetli baş ağrısı, ense sertliği, ışıktan rahatsız olma, uyandırılamama, nöbet. Bebekte kabarık bıngıldak, tiz ağlama, emmeme ve gevşeklik görülür, ense sertliği olmayabilir. Mor-kırmızı lekelere cam bardak bastırın: solmuyorsa kan zehirlenmesi
olabilir. Her çocukta döküntü çıkmaz. Takvimdeki aşılar bazı türlerinden korur. Hastayla yakın temas ettiyseniz koruyucu ilaç gerekip gerekmediğini aynı gün doktora sorun.

## kawasaki-ve-uzayan-ates
anahtar: kawasaki\w*[a-z ]{0,20}|(5|bes|6|alti|7) gun\w*[a-z ]{0,15}ates\w*[a-z ]{0,10}|ates\w*[a-z ]{0,10}(5|bes|6|alti|7) gun\w*[a-z ]{0,10}
haric: hamile|gebe
uyari: 5 gün ve daha uzun süren ateşte çocuk aynı gün doktora götürülmelidir.
kaynak: NHS
Beş gündür süren ateş sıradan bir virüs de olabilir ama nedeni aranmalıdır. Kawasaki hastalığı çoğunlukla 5 yaşından küçüklerde görülür: uzun süren yüksek ateşle birlikte akıntısız kırmızı gözler, çatlak kırmızı dudak, çilek gibi dil, döküntü, şiş el ve ayaklar, boyunda beze olur; belirtiler aynı anda bulunmayabilir. Kalp damarlarını etkileyebildiği için ilk 10 gün içinde hastanede
tedavi gerekir. Hangi belirtinin hangi gün çıktığını yazın, fotoğrafını çekin. İdrar yolu enfeksiyonu ve zatürre de uzun ateş yapabilir.

## opucuk-hastaligi-ve-beta
anahtar: opucuk hastali\w*[a-z ]{0,20}|mononukleoz\w*|\bbeta\b[a-z ]{0,20}|streptokok\w*[a-z ]{0,15}
baglam: cocu|oglu|kizi|yas|opucuk|beta|bebe
haric: hamile|gebe|hcg|b grubu|surum|talasemi
uyari: Soluk almada ya da yutmada güçlük, salya akıtma veya sol üst karında ani şiddetli ağrı varsa hemen 112'yi arayın.
kaynak: genel bilgi
Beta (A grubu streptokok) bakteridir: birden ateş, boğaz ağrısı, boyunda beze olur, öksürük ve burun akıntısı pek olmaz. Boğaz testiyle anlaşılır, antibiyotik doktorun söylediği süre bitene kadar verilir; ilk 12–24 saatten sonra bulaşmaz, iyiyse kreşe dönebilir. Öpücük hastalığını virüs yapar: boğaz ağrısı, beze ve haftalar süren yorgunluk olur; antibiyotik işe yaramaz, bazı antibiyotikler
döküntü yapar. Dinlenme ve sıvı yeter. Dalak büyüyebildiği için 3–4 hafta çarpışmalı spor yapılmaz. Bardak ve kaşık paylaşmayın.

## mide-bagirsak-virusu
anahtar: (rota ?virus|noro ?virus|adeno ?virus)\w*[a-z ]{0,20}|mide\w* usut\w*[a-z ]{0,15}|kusma\w* ishal\w*[a-z ]{0,15}|ishal\w* kusma\w*[a-z ]{0,15}
haric: \basi(si|yi)?\b|hamile|gebe
kaynak: NHS
Kusma ve ishalin en sık nedeni bulaşıcı virüslerdir; "mide üşütmesi" soğuktan olmaz. Kusma çoğunlukla 1–2, ishal 5–7 günde geçer. Kustuktan 10 dakika sonra bir çay kaşığıyla başlayıp sık sık azar azar sıvı verin: emzirme ya da mama, ağızdan sıvı tedavisi paketi. Meyve suyu, gazlı içecek ve ishal kesici vermeyin. İştahı gelince yer. Ellerinizi sabunla yıkayın, alkollü jel norovirüste yetmez; son
belirtiden 48 saat sonra kreşe döner. 8 saat çiş yapmama, çökük göz, uyku hali, kanlı ishal, yeşil kusma varsa hemen, 6 aydan küçükse beklemeden doktora gidin.

## cocukta-covid
anahtar: (covid|korona)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|yas
haric: hamile|gebe|\basi(si|yi)?\b|emzir
kaynak: CDC; AAP
Çocuklarda covid çoğunlukla nezle ya da grip gibi geçer: ateş, öksürük, boğaz ağrısı, ishal, halsizlik. Dinlenme, sıvı ve ateş rahatlatma yeter, antibiyotik işe yaramaz. Ateşi düşüp belirtileri azalana kadar evde kalsın, birkaç gün daha büyükanne, büyükbaba, gebe ve yenidoğandan uzak dursun, odayı havalandırın. 3 aydan küçük bebek ateşlenirse hemen hastaneye gidilir. Zor ve hızlı soluma, morarma, sıvı alamama,
uyandırılamama acildir. İyileştikten 2–6 hafta sonra yeniden yüksek ateş, döküntü, kırmızı göz ve karın ağrısı çıkarsa aynı gün doktora götürün.

## losemi-endisesi
anahtar: losemi\w*[a-z ]{0,20}|kan kanseri\w*[a-z ]{0,15}|(cok|kendiliginden|sebepsiz) morar\w*[a-z ]{0,10}|kanser mi\b
baglam: cocu|oglu|kizi|yas|bebe
haric: hamile|gebe|dudak|nefes|annem|babam
kaynak: NHS; NICE
Çocuklarda lösemi nadirdir ve belirtileri sık görülen hastalıklara benzer; çoğu morluk oyundan, çoğu bacak ağrısı büyümedendir. Şunlar haftalar içinde birlikte ortaya çıkıyorsa birkaç gün içinde doktora gidip kan sayımı isteyin: solukluk ve halsizlik, nedensiz ya da sırt, karın gibi alışılmadık yerlerde morluk, sık burun kanaması, toplu iğne başı kırmızı noktalar, geçmeyen ateş, sık enfeksiyon, geceleri
uyandıran kemik ağrısı, topallama, büyüyen bezeler. Basit bir kan sayımı çoğunlukla yol gösterir. Yaygın kırmızı noktalar, durmayan kanama ya da ateşle birlikte aşırı halsizlik varsa aynı gün acile gidin.

## g6pd-bakla-hastaligi
anahtar: g6pd\w*[a-z ]{0,20}|faviz\w*[a-z ]{0,15}|bakla\w*[a-z ]{0,20}
haric: baklava|baklagil|hamile|gebe
uyari: Birden solukluk, sararma, çay ya da kola renginde idrar ve halsizlik olursa hemen hastaneye gidin.
kaynak: Royal Children's Hospital Melbourne; St. Jude
G6PD eksikliği (bakla hastalığı) kalıtsaldır, erkek çocuklarda daha sık belirti verir; kırmızı kan hücreleri bazı maddelerle birden yıkılır. Taze, kuru ya da un halinde bakla yenmez, falafelin içine de bakın; emziren anne de yemez. Naftalin ve kına kullanılmaz. Bazı antibiyotik, sıtma ilacı ve aspirin tehlikelidir: doktora ve eczacıya her seferinde söyleyin, bitkisel ürün vermeyin. Ateşli hastalık da atağı
başlatabilir. Tetikleyicilerden uzak duran çocuk sağlıklı yaşar. Çantasına ve okul dosyasına uyarı kartı koyun, listeyi hastanenizden isteyin.

## topuk-kani-hastaliklari
anahtar: fenilketonuri\w*[a-z ]{0,20}|\bpku\b|(dogustan |konjenital )hipotiroid\w*[a-z ]{0,15}|hipotiroid\w* (dogustan|bebe)\w*|kistik fibroz\w*[a-z ]{0,20}|biyotinidaz\w*[a-z ]{0,10}
haric: kistik fibro|hamileyim|gebeyim
kaynak: Sağlık Bakanlığı; genel bilgi
Topuk kanı taramasıyla bulunan hastalıkların çoğu erken tedaviyle iyi gider. Taramadan geri aranmak tanı değildir, ama söylenen gün mutlaka gidin. Doğuştan tiroid yetmezliğinde her gün tiroid ilacı verilir ve kan tahliliyle izlenir; ilk haftalarda başlanınca zekâ gelişimi korunur. Fenilketonüride proteini kısıtlı özel beslenme ve mama ömür boyu sürer. Kistik fibrozda göğüs fizyoterapisi, sindirim enzimi ve özel
merkez izlemi gerekir. Bunlar kimsenin suçu değildir. İlacı ve diyeti kendiliğinizden kesmeyin. Sonraki gebelikler için genetik danışma alın.

## hemofili
anahtar: hemofili\w*[a-z ]{0,20}|pihtilasma (bozuklu|sorun)\w*[a-z ]{0,15}
haric: hamileyim|gebeyim
uyari: Aspirin ve ibuprofen vermeyin. Başa darbe, durmayan kanama ya da birden şişen ağrılı eklemde hemen hastaneye gidin.
kaynak: genel bilgi
Hemofili, kanın geç pıhtılaştığı kalıtsal bir hastalıktır ve çoğunlukla erkek çocuklarda görülür. Küçük kesikler tehlikeli değildir, asıl sorun eklem ve kas içine kanamadır. Eksik pıhtılaşma maddesi düzenli verilerek kanamalar önlenir; çocuk kreşe gider ve yüzme gibi güvenli sporları yapar. Aspirin ve ibuprofen verilmez, kas içine iğne ve sünnet kan hastalıkları doktoru planlamadan yapılmaz; aşılar yapılır. Evde köşe koruyucu ve
dizlik kullanın, bilgi kartı taşıyın, öğretmenine anlatın. Annenin taşıyıcılığı ve sonraki gebelikler için genetik danışma alın.

## cocukta-epilepsi
anahtar: epilepsi\w*[a-z ]{0,25}|sara hasta\w*[a-z ]{0,15}
baglam: cocu|oglu|kizi|yas|bebe
haric: hamile|gebe|emzir
uyari: Nöbet 5 dakikayı geçerse, arka arkaya gelirse, soluğu düzelmezse ya da suda olduysa hemen 112'yi arayın.
kaynak: genel bilgi
Epilepside nöbetlerin çoğu ilaçla durur ve çocuk okula, spora katılır. İlacı her gün aynı saatte verin, nöbet geçmese de kesmeyin; ilacı birden bırakmak uzun nöbete yol açar. Kusarsa ya da doz unutulursa doktorunuza ne yapacağınızı önceden sorun. Uykusuzluk ve ateş nöbeti kolaylaştırır. Nöbette yan yatırın, başının altına yumuşak bir şey koyun, tutmayın, ağzına bir şey sokmayın, süresini ölçün, video çekin. Bir yetişkin
yanındayken yüzebilir ve banyo yapabilir, yalnızken yapmaz; yükseğe tırmanmaz. Öğretmenine nöbette ne yapılacağını yazılı verin.

## kulak-tupu
anahtar: kula[kg]\w* (tup|tupu)\w*[a-z ]{0,20}|kula[kg]\w*[a-z ]{0,10}(sivi (birik|var|topla)|tup)\w*[a-z ]{0,15}
haric: ^(?!.*tup).*sivi|hamile|gebe
kaynak: NHS
Orta kulakta sıvı birikmesi çocuklarda çok sıktır ve çoğu 3 ay içinde kendiliğinden geçer; antibiyotik ve burun ilacı işe yaramaz. Televizyonu açması, seslenince dönmemesi, konuşmasının gecikmesi işitmenin azaldığını düşündürür. Üç aydan uzun sürüp işitmeyi etkilerse zara küçük tüp takılır: kısa bir işlemdir, çoğunlukla aynı gün eve gidilir. Tüp 6–12 ayda kendiliğinden düşer. Yüzmeye doktorun izniyle başlanır, dalınmaz, sabunlu suyun
kaçması önlenir. Akıntı, ağrı ya da ateş olursa doktora gidin. Onunla yüz yüze ve yakından konuşun.

## nebulizator
anahtar: nebul\w*[a-z ]{0,20}|hava makine\w*[a-z ]{0,20}|buhar makinesi\w*[a-z ]{0,10}ilac\w*
baglam: bebe|cocu|oglu|kizi|yas|nebul
haric: hamile|gebe|oda
uyari: İlaca karşın zor soluyor, kaburga araları çekiliyor, morarıyor ya da konuşamıyorsa hemen 112'yi arayın.
kaynak: genel bilgi
Nebülizatör ilacı buhar gibi solutur; yalnız doktorun yazdığı ilaç ve serum fizyolojikle kullanılır, başkasının ilacı ya da bitkisel yağ konmaz. Çocuğu dik oturtun, maskeyi yüzüne tam oturtun; uzak tutulan ya da ağlarken verilen ilacın çoğu boşa gider. Sevdiği bir öykü ya da kısa çizgi filmle oyalayın. Genellikle 5–10 dakika sürer. Sonra yüzünü silin, ağzını çalkalatın ya da su içirin. Maskeyi ve hazneyi her kullanımdan sonra yıkayıp
havada kurutun, filtreyi zamanında değiştirin. Hazneli sprey de aynı işi görür, doktorunuza sorun.

## cocukta-carpinti-ve-bas-donmesi
anahtar: (kalp |kalbi\w* )?(carpinti|hizli (at|carp))\w*[a-z ]{0,15}|bas(i|im|inin)? don(uyor|me|du)\w*[a-z ]{0,15}|tansiyon\w*[a-z ]{0,15}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|lohusa|dogum yapt|annem|\besim|kocam
uyari: Bayılma, göğüs ağrısı, dudakta morarma ya da egzersiz sırasında bayılma varsa hemen 112'yi arayın.
kaynak: genel bilgi
Çocuğun kalbi yetişkinden hızlı atar; ateş, koşu, korku ve kafeinle daha da hızlanır, dinlenince yavaşlaması beklenir. Baş dönmesinin sık nedenleri susuzluk, açlık, birden ayağa kalkmak ve sıcaktır: oturtun ya da yatırıp ayaklarını kaldırın, su ve yiyecek verin. Otururken birden başlayıp birden biten, sayılamayacak kadar hızlı çarpıntıda, yineleyen ya da kulak çınlaması, kusma, dengesizlikle gelen baş dönmesinde doktora gidin.
Tansiyon 3 yaşından sonra kontrollerde uygun manşonla ölçülür, sonucu yaşa ve boya göre yorumlanır.

## gunduz-idrar-kacirma
anahtar: (gunduz|gun icinde)\w*[a-z ]{0,20}(kacir|altina|islat)\w*[a-z ]{0,10}|idrar\w* kacir\w*[a-z ]{0,10}|kulot\w* islak\w*
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|dogumdan|emzir
kaynak: NHS
4–5 yaşından sonra gündüz kaçırmanın en sık nedenleri çişi tutmak, kabızlık ve idrar yolu enfeksiyonudur. Çocuğu ayıplamayın, bez bağlamayın. İdrar tahlili yaptırın, kabızlığı tedavi edin: dolu bağırsak mesaneye basar. 2–3 saatte bir saatli tuvalet molası verin, ayakları desteklensin, bitince biraz bekleyip yeniden denesin. Gün içine yayılmış su verin, kola ve çayı kesin. Sürekli damlatma, zayıf akış, bacakta güçsüzlük, çok susama ya da
kuru kalırken yeniden başlayan kaçırma varsa beklemeden doktora gidin. Üç ayda düzelmezse çocuk nefrolojisi ya da ürolojisi bakar.

## koyu-renkli-idrar
anahtar: (idrar|cis)\w*[a-z ]{0,15}(kola|cay|koyu|kahverengi|kirmizi|pembe)\w*[a-z ]{0,15}
baglam: cocu|oglu|kizi|yas|bebe
haric: hamile|gebe|turuncu
uyari: Kola ya da çay renginde idrar, yüzde şişme veya az çişle birlikteyse aynı gün hastaneye gidin.
kaynak: AAP; National Kidney Foundation
Koyu sarı idrar çoğunlukla az su içmektendir, su verince açılır. Pancar, böğürtlen ve bazı ilaçlar pembe-kırmızı boyayabilir. Kola ya da çay rengi ise idrarda kan ya da kan yıkımı demek olabilir: boğaz enfeksiyonundan 1–3 hafta sonra böbrek iltihabı, bakla hastalığı, sarılık ve darbe akla gelir. Örneği temiz bir kapta götürün, son haftalardaki hastalıkları, ilaçları ve yediklerini söyleyin; idrar, kan ve tansiyon ölçümü gerekir. Çişte yanma ve
ateş idrar yolu enfeksiyonunu düşündürür. Yan ağrısı ve kusmayla gelen kan taş olabilir.

## cocukta-kalca-ve-diz-agrisi
anahtar: (kalca|\bdiz|uylu[kg])\w*[a-z ]{0,10}agri\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|gece iki|dogum
uyari: Ateşle birlikte kalça ya da diz ağrısı, üstüne hiç basamama veya eklemde şişlik ve kızarıklık acildir, hemen hastaneye gidin.
kaynak: NHS
3–10 yaşta birden başlayan kalça ağrısı ve topallamanın en sık nedeni, çoğunlukla bir virüsten sonra gelen geçici kalça iltihabıdır; dinlenmeyle 1–2 haftada geçer. Kalçadaki sorun dizde ağrı yapabilir, bu yüzden dizi ağrıyan çocuğun kalçasına da bakılır. Eklem mikrobu ve kalça başının beslenme bozukluğu benzer başladığı için evde geçmesini beklemeyin, bir gün içinde doktora gösterin. İki haftada düzelmezse, geçip yeniden başlarsa ya da sabah
tutukluğu varsa yeniden gidin. Ergenlikte kilolu çocuğun kalça ve diz ağrısı da bekletilmez.

## ciban-ve-dolama
anahtar: \bciban\w*[a-z ]{0,20}|\bdolama\b[a-z ]{0,20}|tirna\w*[a-z ]{0,15}(irin|iltihap)\w*[a-z ]{0,10}|irinli (sivilce|sis)\w*
baglam: cocu|oglu|kizi|yas|bebe|ciban|dolama
haric: hamile|gebe|sac\w* dolama|ip dolama
kaynak: AAP; KidsHealth
Çıban kıl kökünün, dolama tırnak kenarının bakteri enfeksiyonudur. Sıkmayın ve iğneyle delmeyin, mikrop yayılır. Günde birkaç kez 10–20 dakika ılık ıslak bez koyun ya da parmağı ılık suda bekletin; açılırsa temiz bezle örtün, ellerinizi yıkayın, havluyu ayırın. Doktor gerekirse boşaltır ya da antibiyotik verir. Yüzde, makat çevresinde ya da bebekte ise, 5 santimden büyükse, kızarıklık yayılıyor, ateş varsa ya da 2–3 günde düzelmiyorsa beklemeden
gidin. Tırnak etini koparmak ve parmak emmek dolamayı yineletir. Sık çıban çıkıyorsa söyleyin.

## ben-ve-nasir
anahtar: \bben(i|leri|ler)?\b (buyu|kana|koyul|sekil|leke|renk)\w*[a-z ]{0,15}|\bben lekesi\w*[a-z ]{0,15}|nasir\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas|bebe|ben|nasir
haric: hamile|gebe|dogum lekesi
kaynak: genel bilgi
Çocuklukta yeni benlerin çıkması ve var olanların bedenle birlikte yavaş büyümesi olağandır. Biçimi bozulan, kenarı düzensizleşen, birden çok renkli olan, hızla büyüyen, kaşınan ya da kanayan ben deri doktoruna gösterilir; doğuştan olan büyük benler düzenli izlenir. Yılda bir fotoğrafını çekmek değişimi gösterir; benleri güneşten koruyun, evde yakmaya çalışmayın. Nasır sürtünmeden olur: rahat, geniş burunlu ayakkabı ve pamuklu çorap yeter. Bastıkça acıyan, üstünde siyah
noktalar olan sertlik nasır değil siğil olabilir; asitli nasır bandı çocuğa doktora sorulmadan yapıştırılmaz.

## verem-temasi-ve-tenya
anahtar: (tuberkuloz|verem)\w*[a-z ]{0,25}|\bppd\b[a-z ]{0,10}|(tenya|serit)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas|bebe|temas|kaka
haric: \basi(si|yi|nin)?\b|hamile|gebe|bant|led
kaynak: Sağlık Bakanlığı; genel bilgi
Veremli biriyle aynı evde yaşayan ya da sık görüşen çocuk belirtisi olmasa da verem savaş dispanserine götürülür: deri testi, akciğer filmi ve gerekirse koruyucu ilaç ücretsizdir. İki haftadan uzun öksürük, kilo kaybı, gece terlemesi ve ateş varsa beklemeyin. İlaç aylarca, eksiksiz kullanılır. Tenya (şerit) ise az pişmiş etten bulaşır: kakada makarna ya da şerit parçası gibi, kıpırdayan beyaz parçalar görülür. Parçayı kapalı kapta doktora götürün, birkaç günde
ilaçla geçer. Eti içi pembe kalmayana dek pişirin, eller tuvaletten sonra yıkansın.

## cocukta-goz-kusurlari
anahtar: (astigmat|miyop|hipermetrop|renk kor)\w*[a-z ]{0,25}
haric: fiyat|marka|hamile|gebe|lazer
kaynak: genel bilgi
Astigmat, miyop ve hipermetrop gözlükle düzeltilir. Miyop uzağı, hipermetrop çoğunlukla yakını bulanık görür; astigmatta her uzaklık gölgeli olabilir. Küçük çocuk iyi görmediğini söylemez: gözünü kısar, yaklaşır, başı ağrır, çabuk sıkılır. 3 yaşında, okula başlarken ve belirti varsa göz doktoru damlalı muayene yapar. Gözlük gözü tembelleştirmez, verilen süre boyunca takılır. Günde 2 saat açık havada oynamak miyopun artışını yavaşlatır, yakına bakarken 20 dakikada bir uzağa baksın. Renk körlüğü çoğunlukla erkek
çocuklarda ve kalıtsaldır, tedavisi yoktur ama görmeyi azaltmaz; öğretmenine söyleyin, renkleri adıyla etiketleyin.

## kalkik-kulak-ve-ek-parmak
anahtar: kepce kula[kg]\w*[a-z ]{0,15}|kula[kg]\w*[a-z ]{0,10}(kepce|katlan|onunde (delik|et))\w*[a-z ]{0,15}|(fazla|alti|ek) parma[kg]\w*[a-z ]{0,10}|parma[kg]\w*[a-z ]{0,10}(fazla|yapisi[kg])\w*[a-z ]{0,10}
baglam: bebe|cocu|yenidogan|oglu|kizi
haric: hamile|gebe|deldir
kaynak: genel bilgi
Kepçe ya da katlanmış kulak işitmeyi etkilemez. İlk haftalarda kıkırdak yumuşak olduğundan doktorun takacağı kalıp biçimi düzeltebilir, bu yüzden beklemeden sorun; bantla kendiniz yapıştırmayın. İstenirse 5–6 yaşından sonra ameliyat yapılır. Kulağın önündeki iğne ucu kadar delik çoğunlukla zararsızdır, sıkılmaz; kızarır, şişer ya da akarsa doktora gidin, işitme testi de yaptırın. Fazla ya da bitişik parmak çoğunlukla tek başına ve aileden gelir; iple bağlanmaz, el
cerrahı uygun yaşta düzeltir. Ayakta iki parmağın bitişik olması yürümeyi etkilemez.

## kuyruk-sokumu-cukuru-ve-gogus-bicimi
anahtar: (popo|kuyru[kg] sokum|bel)\w*[a-z ]{0,15}(gamze|cukur|delik)\w*[a-z ]{0,10}|(gogs|gogus|kaburga)\w*[a-z ]{0,10}(cukur|cokuk|ciki[kg]|kunduraci)\w*[a-z ]{0,10}|bas\w* arka\w*[a-z ]{0,10}ciki(k|nti)\w*|kafasinda cikinti\w*
baglam: bebe|yenidogan|cocu|oglu|kizi|aylik
haric: hamile|gebe|nefes|bacag
kaynak: genel bilgi
Popo arasının üstündeki küçük, sığ ve dibi görünen çukur (gamze) bebeklerde sıktır, zararsızdır. Çukur derinse, 5 milimetreden genişse, makattan uzaktaysa, üstünde kıl tutamı, leke, et beni ya da yumru varsa ilk 3 ayda omurga ultrasonu istenir; akıntıda hemen gidin. Göğüs kemiğinin alt ucunun çıkıntılı görünmesi olağandır, büyüdükçe kapanır. Göğüs ortasının çukur olması çoğunlukla görünüm sorunudur, izlenir. Başın arkasındaki kemik çıkıntı da
olağandır. Göğüs yalnızca soluk alırken içe çekiliyorsa bu biçim değil soluk sıkıntısıdır, 112 aranır.

## yenidogan-k-vitamini-ve-goz-damlasi
anahtar: k vitamini\w*[a-z ]{0,20}|vitamin k\b[a-z ]{0,15}|goz damla\w*[a-z ]{0,10}(dogum|yenidogan)\w*|(dogumda|yenidogan)\w*[a-z ]{0,15}goz damla\w*
haric: hamileyim|gebeyim
kaynak: AAP; CDC
Bebekler K vitamini deposu az doğar ve anne sütünde de azdır; bu yüzden ilk aylarda beyin ya da bağırsak kanaması olabilir. Doğumda tek iğneyle verilen K vitamini bunu önler, yaşam boyu bir kez yapılır; kansere yol açtığı iddiası araştırmalarda doğrulanmamıştır. Bu iğneyi reddetmek kanama riskini çok artırır. Doğumda göze sürülen antibiyotikli damla ya da krem, doğum kanalından bulaşabilen mikropların görmeyi bozmasını önler, birkaç saat hafif kızarıklık yapabilir. Göbekten,
burundan ya da kakada kan gelen, kolay moraran yenidoğan hemen hastaneye götürülür.

## dis-jeli
anahtar: dis jel\w*[a-z ]{0,20}|dis\w*[a-z ]{0,15}(uyustur|jel sur|krem sur)\w*[a-z ]{0,10}
haric: beyazlat|hamile|gebe
kaynak: FDA
Diş çıkaran bebeğe uyuşturucu jel sürülmez. Benzokain içerenler 2 yaşından küçükte kanın oksijen taşımasını bozabilir, lidokain içerenler yutulunca nöbet ve kalp sorununa yol açabilir; yararı da çok kısadır. Bitkisel damla, rakı, karanfil yağı ve kehribar kolye de kullanılmaz. Temiz parmakla diş etini ovmak, buzdolabında soğutulmuş (dondurulmamış) diş kaşıyıcı ve soğuk ıslak bez yeterlidir. Diş çıkarma 38 derece ve üzeri ateş ya da ishal yapmaz, bunlar varsa başka
neden aranır. Jel sürdükten sonra bebek morarır, solarsa ya da uyuklarsa hemen 112'yi arayın.

## gebelikte-cinsel-yolla-bulasan
anahtar: \b(hiv|aids|frengi|sifiliz|klamidya|bel soguklugu|gonore|trikomon|hepatit c)\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: hepatit\w* c\b
kaynak: NHS
Gebeliğin ilk kontrolünde hepatit B, HIV ve frengi için kan testi yapılır; bu herkese uygulanır, kimseyi suçlamaz. HIV'li anne ilacını düzenli kullanırsa bebeğe geçme olasılığı yüzde 1'in altına iner; doğum ve beslenme planı uzmanla yapılır. Frengi antibiyotikle tedavi edilir, tedavisiz kalırsa düşük ve ölü doğuma yol açabilir, bu yüzden geciktirilmez. Klamidya ve bel soğukluğu da gebelikte güvenli antibiyotikle geçer; eş de aynı anda tedavi
olur, bitene kadar ilişkiye ara verilir. Sonucunuz gizlidir. Riskli temas olduysa testi yineletin.

## gebelikte-cmv-ve-listeria
anahtar: \bcmv\b[a-z ]{0,20}|sitomegalo\w*|listeri\w*[a-z ]{0,20}|(kres|cocuk)\w*[a-z ]{0,20}(calis|ogretmen)\w*[a-z ]{0,10}
baglam: gebe|hamile
haric: izin|istifa
kaynak: NHS
CMV, küçük çocukların tükürük ve idrarıyla bulaşan yaygın bir virüstür; gebelikte ilk kez geçirilirse bebeğin işitmesini etkileyebilir. Büyük çocuğunuz varsa ya da kreşte çalışıyorsanız: bez değiştirip burun sildikten sonra ellerinizi sabunla yıkayın, onun kaşığını ve artığını kullanmayın, dudaktan değil alından öpün. Rutin aşısı yoktur. Listeria ise çiğ süt, pastörize olmayan taze peynir ve soğuk hazır etten bulaşır; haftalar sonra ateş, kas ağrısı ve ishal
yapabilir. Gebelikte nedeni belli olmayan ateşte aynı gün doktora gidin ve yediklerinizi söyleyin.

## gebelikte-romatizma-ms-kalp
anahtar: \bms (hasta|var)\w*[a-z ]{0,15}|multipl skleroz\w*|lupus\w*[a-z ]{0,15}|romatizma\w*[a-z ]{0,20}|(kalp|bobrek) hasta\w*[a-z ]{0,15}|behcet\w*|fmf\b|ailevi akdeniz atesi\w*
baglam: gebe|hamile
haric: bobre\w* (hasta|yetmez)
kaynak: Lupus Foundation of America; genel bilgi
Süregelen hastalığı olan kadınların çoğu iyi bir planla sağlıklı bebek doğurur. En iyisi hastalık en az 6 aydır sakinken gebe kalmaktır. Şimdi gebeyseniz ilacınızı kendiliğinizden kesmeyin, ama hemen doktorunuzu arayın: metotreksat gibi bazıları bebeğe zarar verir ve önceden bırakılması gerekir, bazıları ise gebelikte sürdürülür. Hastalığınızı izleyen doktor ile kadın doğum doktoru birlikte çalışmalı; kalp ve böbrek hastalığında izlem donanımlı merkezde
yapılır. MS ve romatizma doğumdan sonraki aylarda alevlenebilir, yardımı önceden ayarlayın. Nefes darlığı, göğüs ağrısı ve ani şişlik acildir.

## gebelikte-agir-ruhsal-hastalik
anahtar: bipolar\w*[a-z ]{0,20}|sizofren\w*|\bokb\b|takinti\w*[a-z ]{0,20}|(yeme bozuklu|anoreks|bulimi)\w*[a-z ]{0,15}
baglam: gebe|hamile
uyari: Kendinize zarar verme düşüncesi, günlerce uyumama ya da olmayan şeyleri görüp duyma varsa hemen 112'yi arayın.
kaynak: NHS; genel bilgi
Bipolar bozukluk, takıntı, yeme bozukluğu gibi bir hastalıkla da sağlıklı gebelik geçirilebilir. İlacı birden kesmek hastalığı alevlendirir; valproat gibi bazıları ise bebeğe zarar verir. Bu yüzden hemen psikiyatri doktorunuzu arayıp ilacı birlikte düzenleyin ve kadın doğum doktorunuza da söyleyin. Bipolar bozuklukta doğumdan sonraki ilk haftalarda ağır atak riski yüksektir: uyku düzeni, ilaç ve kimin yanınızda olacağı doğumdan önce yazılı planlanır. Yeme
bozukluğunda kilo ve beslenme izlenir, kusma ve müshil kullanımını saklamayın.

## madde-birakma
anahtar: (uyusturucu|esrar|eroin|kokain|metamfetamin|bonzai|madde (bagimli|kullan))\w*[a-z ]{0,20}
baglam: gebe|hamile|emzir|anne|bebe
haric: cocu[kg]um|oglum
uyari: Bırakmak için ALO 191 gün boyu ücretsiz destek verir; alkol, eroin ya da hapı birden kesmeyin, hastanede bırakın.
kaynak: DSÖ
Gebelikte esrar dahil hiçbir uyuşturucu güvenli değildir: düşük, erken doğum, düşük kilo ve bebekte yoksunluk yapabilir. Bırakmak için hiçbir zaman geç değildir ve bunu söylemeniz tedavi içindir. Eroin, hap ya da alkol bağımlılığında kendi başınıza birden kesmeyin, yoksunluk size ve gebeliğe zarar verebilir; tedavi hastanede güvenli biçimde yapılır. Doktorunuza ne kullandığınızı açıkça anlatın. ALO 191 Uyuşturucu ile Mücadele Danışma Hattı gün boyu ücretsiz
destek verir. Kullandığınız günlerde emzirmeyin ve bebekle aynı yatakta yatmayın. Aşırı uyku, soluk yavaşlaması ya da nöbette 112 aranır.

## mide-kucultme-sonrasi-gebelik
anahtar: (mide kucult|tup mide|bariatrik|obezite ameliyat)\w*[a-z ]{0,30}
baglam: gebe|hamile|bebe|gebelik
kaynak: ACOG
Tüp mide ya da başka bir mide küçültme ameliyatından 12–18 ay sonra gebe kalmak önerilir, çünkü hızlı kilo kaybı döneminde bebek yeterince beslenemez. Bu dönemde hap iyi emilmeyebilir, korunma yöntemini doktorla seçin. Daha erken gebe kaldıysanız paniklemeyin, hemen haber verin. Gebelikte demir, folik asit, B12, D vitamini ve kalsiyum düzenli ölçülür, vitaminler kesilmez, protein önce yenir, az ve sık beslenilir. Şeker yükleme testi çarpıntı ve bayılma yapabilir, yerine başka
ölçüm istenir. Bebeğin büyümesi sık izlenir. Şiddetli karın ağrısı ve durmayan kusmada ameliyatınızı söyleyerek acile gidin.

## beta-hcg
anahtar: (beta ?)?hcg\w*[a-z ]{0,25}|kese\w*[a-z ]{0,15}(gorulm|gorunm|yok|bos)\w*[a-z ]{0,15}|(6|7|alti|yedi) hafta\w*[a-z ]{0,10}kalp atis\w* (yok|duyulm)\w*
haric: idrar kesesi|safra
uyari: Tek yanda karın ağrısı, omuz ağrısı, bayılma ya da çok kanama varsa hemen 112'yi arayın: dış gebelik olabilir.
kaynak: genel bilgi
Beta hCG'nin normal aralığı çok geniştir, tek sayıya bakarak gebeliğin nasıl gittiği söylenemez. Erken haftalarda çoğunlukla 48–72 saatte yaklaşık iki katına çıkması beklenir; yavaş artış ya da düşüş düşük veya dış gebelik olabilir ama sağlıklı gebeliklerin bir bölümünde de görülür. Vajinal ultrasonda kese yaklaşık 5., kalp atışı 6–7. haftada görülür; geç döllenmede hafta küçük çıkar. Bu yüzden kese ya da kalp atışı görülmediyse 7–10 gün sonra ultrason yinelenir,
tek bakışla karar verilmez. Testi aynı laboratuvarda yaptırın ve sonucu doktorunuzla değerlendirin.

## yerlesme-kanamasi
anahtar: yerlesme kanama\w*[a-z ]{0,20}|implantasyon\w*[a-z ]{0,20}
haric: dis implant
kaynak: genel bilgi
Yerleşme kanaması, döllenmeden yaklaşık 6–12 gün sonra, beklenen adet gününe yakın görülebilen, birkaç saat ile 2 gün süren çok hafif pembe ya da kahverengi lekelenmedir. Her gebelikte olmaz ve olması kesin gebelik göstermez; adet de lekelenmeyle başlayabilir. Adet gününüz geçince idrar testi yapın, negatifse ve adet gelmediyse birkaç gün sonra yineleyin. Testi pozitif olan bir kadında her kanama doktora bildirilir. Pedi dolduran kanama, tek yanlı ağrı ya da bayılma hissi
varsa hemen hastaneye gidin.

## tekrarlayan-dusuk
anahtar: (tekrarlayan|yineleyen|ust uste|(iki|uc|2|3) (kez|kere|defa))[a-z ]{0,10}dusu[kg]\w*[a-z ]{0,20}|dusu[kg]\w*[a-z ]{0,15}(neden olur|nedenleri|tekrar)\w*
kaynak: NHS; Tommy's
Düşüklerin çoğu bebeğin kromozomlarındaki rastlantısal bir hatadan olur; iş yapmak, üzülmek ya da ilişki düşüğe yol açmaz. İki ya da üç düşükten sonra araştırma yapılır: pıhtılaşmayı artıran antikorlar, tiroid ve şeker, rahmin biçimi, gerekirse düşük dokusunun ve çiftin genetik incelemesi. Birçok çiftte neden bulunmaz ve bu iyi habere yakındır: üç düşükten sonra bile çoğunluk sağlıklı bebek sahibi olur. Bulunan nedenin, örneğin antikorların, tedavisi vardır. Sigarayı bırakın,
folik asit alın. Yas tutmak hakkınızdır, yeni gebelikte erken ve sık kontrol isteyin.

## yumurta-dondurma-ve-donor
anahtar: yumurta (dondur|bagis|rezerv)\w*[a-z ]{0,20}|donor yumurta\w*[a-z ]{0,10}|(embriyo|preimplantasyon)\w*[a-z ]{0,15}(genetik|dondur)\w*[a-z ]{0,10}|genetik tanili tup\w*|\bamh\b[a-z ]{0,15}
haric: buzluk|tarif|kac kalori
kaynak: genel bilgi
Yumurta dondurma, kemoterapi görecek ya da yumurta sayısı azalan kadınlarda gebelik şansını saklamaya yarar; yaş küçükken yapılması başarıyı artırır ama gebelik garantisi vermez. AMH testi yalnız kalan yumurta sayısını gösterir, kaliteyi ve kendiliğinden gebe kalma şansını göstermez. Embriyoda genetik tanı, ailesinde bilinen kalıtsal hastalık olanlarda tüp bebekte uygulanır; sonucu gebelikte tanı testiyle doğrulamak önerilir. Kimlere hangi işlemin yapılabildiği yasayla
düzenlenir, bunu üremeye yardımcı tedavi merkezine sorun. İşlemi, şansı ve yan etkileri yazılı isteyin.

## dogum-topu-ve-hareket
anahtar: (dogum|pilates|egzersiz) topu\w*[a-z ]{0,20}|dogum\w*[a-z ]{0,10}(kolaylastir|hizlandir|cabuk)\w*[a-z ]{0,20}|hint yag\w*[a-z ]{0,15}|hurma\w* dogum\w*
baglam: dogum|hamile|gebe
haric: dogum sonra|sac|kirpi[kg]|kas
kaynak: DSÖ; Cochrane
Doğumu kendiliğinden başlatan kesin bir ev yöntemi yoktur. Doğum eylemi başlayınca ayakta durmak, yürümek, öne yaslanmak ve topta kalçayı yavaşça sallamak ağrıyı azaltır ve ilk evreyi ortalama bir saat kadar kısaltır. Son haftalarda sorunsuz gebelikte topta oturup leğeni çevirmek rahatlatır: ayaklar yerde, yanınızda biri, kaymaz zemin. Hurma yenebilir ama yararı az kanıtlıdır, gebelik şekeri olan sınırlar. Hint yağı ishal, kusma ve kasılma bozukluğu yapabilir, içilmez; meme
ucunu uyarmak da doktora sorulmadan yapılmaz. Plasentası aşağıda ya da riskli gebeler egzersizi önce sormalıdır.

## derin-dogum-yirtigi
anahtar: (perine|vajina|dogumda)\w*[a-z ]{0,15}yirti\w*[a-z ]{0,20}|(3|4|ucuncu|dorduncu)\.? ?derece\w*[a-z ]{0,10}(yirti|dikis)?\w*
baglam: dogum|dikis|yirti|lohusa|perine
haric: yanik|ates|kuzen|akraba
kaynak: RCOG; NHS
Üçüncü ve dördüncü derece yırtık makat kasına ulaşır; ameliyathanede dikilir ve kadınların çoğu bir yılda yakınmasız iyileşir. Antibiyotiği bitirin, dışkıyı yumuşatan ilacı doktorun söylediği gibi kullanın, su ve lifle kabızlığı önleyin, tuvalette ayaklarınızı tabureye koyun, bölgeyi ılık suyla yıkayın. Ağır kaldırmayın, ağrı azalınca Kegel egzersizine başlayın, pelvik taban fizyoterapisi ve 6–12. haftada kontrol isteyin. Gaz ya da kakayı tutamamak utanılacak bir şey
değildir, mutlaka söyleyin, tedavisi vardır. Kötü koku, ateş, artan ağrı ya da vajinadan kaka gelmesi hemen bildirilir. Sonraki doğumun biçimi birlikte konuşulur.

## dogumda-omuz-takilmasi-ve-kol-felci
anahtar: omuz takil\w*[a-z ]{0,20}|brakiyal\w*[a-z ]{0,20}|erb (felc|palsi)\w*|kopruc\w* kemi[kg]\w*[a-z ]{0,20}|dogum\w*[a-z ]{0,20}kol\w*[a-z ]{0,10}(oynatm|felc|zedelen)\w*
baglam: omuz takil|bebe|dogum|yenidogan
haric: dustu
kaynak: NHS
Zor doğumda omzun takılması boyundaki sinirleri gerebilir; bebek o kolunu az oynatır. Bebeklerin çoğu haftalar içinde, yaklaşık yüzde 85'i tam iyileşir. İlk günlerde kolu gövdesine yakın destekleyin, kolundan çekmeyin, giydirirken önce o kolu sokun, soyarken en son çıkarın. Fizyoterapist hareketleri gösterir, her gün yapmak eklemin sertleşmesini önler. Üç ayda dirseğini bükemiyorsa uzman merkeze gönderilir. Köprücük kemiği kırığı 2–3 haftada kendiliğinden kaynar, küçük
bir şişlik kalabilir, geçer. Bu sizin suçunuz değildir. Sonraki doğumu önceden doktorunuzla planlayın.

## dogumda-oksijensiz-kalma
anahtar: oksijensiz kal\w*[a-z ]{0,20}|mekonyum\w*[a-z ]{0,20}|dogunca aglamadi\w*[a-z ]{0,20}|bebe[kg] sogutma\w*|sogutma tedavi\w*
haric: mekonyum|hala|simdi
kaynak: NHS
Doğar doğmaz ağlamayan bebeklerin çoğu kurulama ve kısa solunum desteğiyle birkaç dakikada toparlanır ve sorunsuz büyür. Kakasını (mekonyum) suya yapan bebekler izlenir; akciğerine kaçtıysa oksijen gerekir. Uzun süre oksijensiz kalan bebekte ilk 6 saatte başlanan ve 3 gün süren soğutma tedavisi beyin hasarını azaltır; bu sırada dokunabilir, konuşabilir, süt sağabilirsiniz. Nasıl etkilendiği ilk günlerde kesin söylenemez, doktordan her gün bilgi isteyin. Taburcu olunca gelişim ve
sinir kontrollerini aksatmayın, erken fizyoterapi yarar sağlar. Bunu siz yapmadınız.

## yogun-bakimdaki-bebek
anahtar: (yogun bakim|kuvoz)\w*[a-z ]{0,30}|dusu[kg] dogum agirli\w*[a-z ]{0,20}
baglam: bebe|yenidogan|dogum|prematur
haric: hamileyim|gebeyim
kaynak: Bliss; UNICEF
Bebeğinizi bırakıp eve dönmek çok zordur, suçluluk ve kopukluk hissetmek olağandır. Yanında olmak ona iyi gelir: ellerinizi yıkayıp elinizi yavaşça başına ve ayaklarına koyun, alçak sesle konuşun, hemşireye ten tene teması sorun; cihaza bağlı bebeklerde de yapılabilir. Sütünüzü doğumdan sonraki ilk saatlerden başlayarak günde 8–10 kez sağın, çok az gelse bile değerlidir. Her gün aynı saatte doktorla görüşün, sorularınızı yazın, fotoğraf isteyin. Eşinizle nöbetleşin,
yemek yiyip uyuyun. Eve çıkmadan beslenme, ilaç, uyku ve acil belirtileri uygulayarak öğrenin. Üzüntü ağırlaşırsa destek isteyin.

## taburcu-olurken
anahtar: taburcu\w*[a-z ]{0,25}|hastaneden cik(arken|madan|is)\w*[a-z ]{0,20}
baglam: bebe|dogum|lohusa|yenidogan
haric: hamileyim|gebeyim
kaynak: DSÖ; genel bilgi
Eve çıkmadan şunları sorun ve yazın: bebek emerken tutuşu doğru mu, kaç kilo çıktı, topuk kanı, işitme taraması, hepatit B aşısı ve K vitamini yapıldı mı, sarılığına bakıldı mı, ilk kontrol hangi gün. Kendiniz için: kanama ne kadar olmalı, dikiş ya da yara bakımı, ağrı kesicinin adı, tansiyon kontrolü ve korunma. Gece aranacak numarayı alın. Oto koltuğunu önceden takın, bebek eve kucakta taşınmaz. İlk 48 saatte aile hekiminize haber verin. Bebek emmiyor, sararıyor, ateşli ya da
uyandırılamıyorsa; sizde çok kanama, ateş, şiddetli baş ağrısı varsa beklemeden dönün.

## gebelikte-zararsiz-yiyecekler
anahtar: \b(avokado|mantar|zeytin|uzum|limon|sakiz|patates|cips|kizartma|nohut|corek otu|turp|roka|nar|karpuz|incir|kayisi)\w*[a-z ]{0,20}|tuzlu\w*[a-z ]{0,15}|cok tuz\w*
baglam: gebe|hamile
haric: nargile|ayak mantar|vajina|akinti|kasinti|enfeksiyon
kaynak: NHS; genel bilgi
Gebelikte avokado, zeytin, üzüm, limonlu su, nohut, kuru meyve, iyi yıkanmış yeşillik ve markette satılan pişmiş mantar yenebilir; hiçbirinin normal miktarda düşük yaptığı gösterilmemiştir. Yabani mantar yenmez, mantar çiğ tüketilmez. Tuz bütünüyle kesilmez ama turşu, salamura, cips ve kızartma azaltılır: tuzlu ve yağlı yiyecek tansiyonu, şişliği ve mide yanmasını artırır. Gebelik şekeri varsa üzüm, incir ve kuru meyve küçük porsiyonla yenir. Çörek otu baharat olarak
kullanılabilir, yağı ve kapsülü doktora sorulmadan alınmaz. Sebze ve meyveyi bol suyla yıkayın.

## gebelikte-giyim-ve-oturus
anahtar: bacak bacak ustune\w*[a-z ]{0,10}|(nasil|hangi pozisyonda) otur\w*[a-z ]{0,10}|(dar|siki) (pantolon|giy|kot)\w*[a-z ]{0,10}|(gobek|karin|hamile) (bandi|kemer|korse)\w*[a-z ]{0,15}|pantolon\w*[a-z ]{0,10}
baglam: gebe|hamile
haric: emniyet
kaynak: genel bilgi
Bacak bacak üstüne atmak ya da oturmak bebeğe zarar vermez, ama uzun sürerse bacakta uyuşma, varis ve bel ağrısı yapar. Sırtı destekli, kalçaları dizlerden biraz yüksek, ayakları yerde oturun; yarım saatte bir kalkıp dolaşın. Karnı sıkan, iz bırakan pantolon ve çorap giymeyin; bol, pamuklu ve beli esnek giysi rahattır. Karnı alttan destekleyen gebe kemeri bel ve leğen ağrısında gündüz birkaç saat takılabilir, sıkmamalı ve yatarken çıkarılmalıdır. Zayıflatan korse gebelikte
kullanılmaz. Uzun oturmada bacakta tek yanlı ağrı ve şişlik olursa hemen hastaneye gidin.

## gebelikte-diz-ve-topuk-agrisi
anahtar: (\bdiz|topu[kg]|taban|ayak tabani)\w*[a-z ]{0,10}agri\w*[a-z ]{0,15}|topuk diken\w*
baglam: gebe|hamile
kaynak: genel bilgi
Gebelikte artan kilo, gevşeyen bağlar ve öne kayan ağırlık merkezi diz, topuk ve taban ağrısı yapar. Yumuşak tabanlı, bileği tutan, alçak topuklu ayakkabı giyin, evde de çıplak ayakla sert zeminde uzun durmayın; ayak uzayıp genişleyebilir, numaranızı yeniden ölçün. Sabah ilk basmadan önce ayağı kendinize çekip baldırı gerin, tabanı soğuk su şişesinde yuvarlayın, dinlenirken ayakları yükseltin. Yüzmek eklemi yormadan çalıştırır. Diz kilitleniyor, şişip ısınıyorsa doktora; tek baldırda ağrı,
şişlik ve kızarıklık varsa pıhtı kuşkusuyla hemen hastaneye gidin.

## bebek-karnimda-nasil-yasar
anahtar: (anne karninda|karnimda)\w*[a-z ]{0,20}(uyur|uyu|agla|ne yer|beslen|nefes al|tuvalet|cis yap|ters dondu|dondugu)\w*[a-z ]{0,15}
haric: azaldi|hissetm|hareket etm
kaynak: genel bilgi
Bebek anne karnında zamanının çoğunu 20–40, en çok 90 dakikalık uykularla geçirir; siz yürürken sallanıp uyur, uzanınca hareketi artar. Oksijeni ve besini plasentadan kordonla alır, akciğeriyle soluk almaz ama soluma hareketleri yapar. Suyu yutar ve çişini suya yapar; kaka çoğunlukla doğumdan sonra gelir. Yüzünü buruşturabilir, ses çıkaramaz. Hıçkırığı düzenli küçük vuruşlar olarak duyulur. Baş aşağı döndüğünü tekmelerin yukarıda, hıçkırığın aşağıda olmasından
tahmin edebilirsiniz, kesin yanıtı muayene ve ultrason verir. Hareketler her zamankinden azsa beklemeden hastaneye gidin.

## bebek-ilk-hareket
anahtar: bebe\w*[a-z ]{0,15}(ne zaman|kacinci hafta)\w*[a-z ]{0,10}(hareket|tekme|oynar|kipirda)\w*[a-z ]{0,10}|(ilk|hala) (hareket|tekme)\w*[a-z ]{0,20}
baglam: gebe|hamile|hafta|karn|tekme|ne zaman hareket
haric: azaldi|durdu|emekle|yuru|aylik
kaynak: ACOG; NHS
Bebeğin hareketi ilk gebelikte çoğunlukla 18–22, sonraki gebeliklerde 16–18. haftalarda hissedilir; başta kelebek kanadı, gaz kabarcığı ya da hafif dokunuş gibidir. Plasentası önde olanlar ve kilolu gebeler daha geç hisseder. 24. haftaya kadar hiç hissetmediyseniz doktorunuza gidin, kalp atışına bakılır. 28. haftadan sonra bebeğin kendi düzeni oluşur, bunu her gün tanıyın; doğum yaklaşınca hareket azalmaz, yalnızca biçimi değişir. Düzen bozulup azalırsa ertesi günü beklemeden hastaneye gidin.

## gebelikte-sac-tirnak-ve-solaryum
anahtar: (keratin|brezilya fonu|sac duzlestir|perma|protez tirna[kg]|kalici oje|solaryum|bronzlas|ipek kirpi[kg])\w*[a-z ]{0,20}
baglam: gebe|hamile|emzir
kaynak: genel bilgi
Keratin ve kimyasal saç düzleştirme gebelikte önerilmez: birçoğu ısıtılınca formaldehit gazı çıkarır, "içermez" yazanlarda da bulunabilir; fön yeterlidir. Protez tırnak ve kalıcı oje zararı gösterilmemiş olsa da kokusu mide bulandırır, alerji ve mantar yapabilir: yapılacaksa havalandırılan yerde ve seyrek olsun, doğuma giderken en az bir tırnak boyasız kalsın. Solaryuma girilmez: ısınmak bebeğe iyi gelmez, cilt lekeleri ve deri kanseri riski artar. İpek kirpik takılabilir, göz kızarırsa
çıkarılır. Emzirirken protez tırnak bebeği çizebilir, kısa tutulur.

## bebekte-hangi-besin-ne-zaman
anahtar: \b(brokoli|muz|elma|makarna|kofte|pilav|patates|havuc|kabak|bezelye|armut|seftali|kuru meyve|kuru kayisi|tereyag|balik corba|pirzola|nohut|avokado)\w*[a-z ]{0,20}
baglam: bebe|aylik|ek gida
haric: hamile|gebe|emzir|kac kalori|yaprak doken
kaynak: NHS; DSÖ
Bu besinlerin hepsi 6. aydan sonra verilebilir. Muz, avokado ve pişmiş patates, kabak, havuç, brokoli ezilir ya da parmak kalınlığında yumuşak çubuk yapılır. Elma ve havuç çiğ parça olarak verilmez, sert olduğu için boğabilir: rendeleyin ya da pişirin. Köfte iyi pişmiş, tuzsuz ve yumuşak olsun; makarna ve pilav iyi haşlansın. Nohut ezilir, kuru meyve ıslatılıp püre yapılır. Pirzola kemiği kıymık yapabilir, eti ayırıp verin. Yemeğe az zeytinyağı ya da tereyağı katılabilir. Tuz ve şeker eklemeyin, aynı
hafta içinde renkleri değiştirin, yemek yerken yanından ayrılmayın.

## gunluk-menu
anahtar: (gunluk|haftalik)? ?(menu|beslenme liste|yemek liste|beslenme plan|beslenme program)\w*[a-z ]{0,20}|(9|10|12|1 yas)\w*[a-z ]{0,15}(ne yer|ne yedir|menu)\w*
baglam: bebe|cocu|aylik|yas|oglu|kizi
haric: hamile|gebe|emzir|diyet
kaynak: DSÖ; NHS
9 aylık bebek için örnek gün: uyanınca emzirme, sabah yumurta ve ekmek içi, öğlen etli sebze yemeği, ikindi yoğurt ve meyve, akşam mercimek çorbası ya da makarna, aralarda ve gece istedikçe süt. 1 yaşında aile sofrasına oturur: 3 ana, 2 ara öğün, tuzsuz ayrılmış yemek, bardakla su. Her öğünde bir demirli besin (et, yumurta, baklagil), bir sebze ya da meyve, bir tahıl ve biraz yağ bulunsun. Miktarı çocuk belirler, siz neyi ve ne zaman sunacağınızı; doyunca başını çevirir. Yaşına göre birkaç kaşıkla
başlayın. Bir gün az yemesi önemli değildir, haftaya bakın.

## beslenme-cantasi-ve-atistirmalik
anahtar: (beslenme|yemek) (canta|kutu|saat)\w*[a-z ]{0,20}|(saglikli )?atistirma\w*[a-z ]{0,20}|ara ogun\w*[a-z ]{0,15}|gece\w*[a-z ]{0,10}yemek ist\w*[a-z ]{0,10}|tatli kriz\w*
baglam: cocu|oglu|kizi|yas|kres|okul
haric: hamile|gebe|bebe[kg]im\w* gece
uyari: Üzüm ve çeri domatesi uzunlamasına bölün; bütün kuruyemiş ve patlamış mısır 4–5 yaşından önce verilmez.
kaynak: AAP; genel bilgi
Beslenme çantasına dört şey koyun: bir protein (peynir, yumurta, köfte, yoğurt), bir tahıl (tam tahıllı ekmek, börek), bir meyve ya da sebze ve su. Üzüm ve çeri domatesi uzunlamasına bölün; bütün kuruyemiş ve patlamış mısır 4–5 yaşından önce verilmez. Yoğurt ve eti buz aküsüyle taşıyın. Okulda alerjili çocuk var mı sorun. Ara öğün yemekten 2 saat önce bitsin; paketli kek, meyve suyu ve cips yerine meyve, ayran, haşlanmış mısır verin. Gece yemek istiyorsa akşam yemeğini doyurucu yapın, yatmadan
önce süt ya da yoğurt verip dişlerini fırçalayın.

## cocuk-ve-oruc
anahtar: (oruc|sahur|iftar)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|emzir|kocam|\besim
kaynak: genel bilgi
Küçük çocukların oruç tutması sağlık açısından önerilmez: kan şekerleri çabuk düşer, susuz kalırlar, dikkatleri dağılır. Dinen de çocuk yükümlü değildir, bu konuyu Diyanet'e sorabilirsiniz. İstekliyse katılma duygusunu başka yolla verin: iftar sofrasını kurmak, öğlene kadar süren kısa "tekne orucu", iyilik takvimi. Ergenlikte isteyen sağlıklı çocuk sahura kalkarak deneyebilir; sınavda, sporda ve sıcakta tutmasın. Şeker hastalığı, böbrek hastalığı, epilepsi ve düzenli ilacı olan çocuk doktoruna sormadan tutmaz. Baş
dönmesi, titreme, az idrar ya da halsizlikte hemen su ve yemek verilir.

## hazimsizlik-ve-gegirme
anahtar: hazimsizli\w*[a-z ]{0,15}|gegir\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|bebe[kg]
kaynak: genel bilgi
Çocukta sık geğirme ve şişkinlik çoğunlukla hızlı yemek, konuşarak yemek, sakız, pipet ve gazlı içecekle yutulan havadan olur. Yavaş ve oturarak yesin, porsiyonu küçültün, kızartma ve gazlı içeceği kesin, yemekten sonra hemen yatırmayın. Kabızlık da karın ağrısı ve şişkinlik yapar. Süt ürünlerinden ya da buğdaydan sonra düzenli oluyorsa yediklerini iki hafta yazıp doktora gösterin, besini kendiniz bütünüyle kesmeyin. Mide ilacı doktora sorulmadan verilmez. Yutarken takılma, kilo kaybı, gece uyandıran ağrı, kanlı kusma ya da
siyah kaka varsa hemen gidin.

## ne-zaman-acile
anahtar: (acil(e|lik)? mi|acile (git|ne zaman)|aile hekimi mi|hangi (doktor|bolum|polikli))\w*[a-z ]{0,25}|\b114\b[a-z ]{0,20}|zehir danisma\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|bebe|yas|zehir|114
haric: hamile|gebe
uyari: 3 aydan küçükte ateş, kanlı ya da yeşil kusma, saatlerdir çiş yapmama, kırık ve büyük yanıkta acil servise gidin.
kaynak: Sağlık Bakanlığı; NHS
112: zor soluma, morarma, uyandırılamama, nöbet, durmayan kanama, solmayan mor leke, ağır darbe. Acil servis: 3 aydan küçükte ateş, saatlerdir çiş yapmama, kanlı ya da yeşil kusma, kırık ve büyük yanık, şiddetli karın ağrısı. 114 Ulusal Zehir Danışma Merkezi: ilaç, deterjan ya da bilinmeyen madde içilince; ücretsizdir, gün boyu açıktır, kusturmayın. Aile hekimi: nezle, hafif ateş, ishal, döküntü, aşı, büyüme izlemi; çoğu yakınma önce burada çözülür. Kararsızsanız ve çocuğun hali içinize sinmiyorsa götürmek doğrudur. Giderken
aşı kartını, ilaçları ve belirtilerin saatini alın.

## gebelikte-el-titremesi-ve-uyusma
anahtar: \bel(im|ler|lerim)?\w*[a-z ]{0,8}titr\w*[a-z ]{0,10}|(sol|sag) (kol|el)\w*[a-z ]{0,10}(uyus|karincalan)\w*[a-z ]{0,10}
baglam: gebe|hamile
uyari: Yüzde kayma, konuşma bozukluğu, tek yanlı güçsüzlük ya da göğüs ağrısı varsa hemen 112'yi arayın.
kaynak: genel bilgi
Gebelikte elde hafif titreme çoğunlukla açlık, kahve, yorgunluk ya da heyecandandır: oturun, bir şeyler yiyin, su için. Yedikten sonra geçmiyor, sık oluyor ya da çarpıntı ve terleme eşlik ediyorsa kan şekeri, tiroid ve kansızlık için doktora gidin. Ellerde, en çok gece olan uyuşma bilekteki sinirin sıkışmasındandır: bileği düz tutmak, elleri yastığa
yükseltmek ve atel rahatlatır. Kol üstüne yatınca olan uyuşma konum değiştirince geçer. Birden başlayan ve geçmeyen tek kol uyuşması olağan sayılmaz.

## karinda-tek-yanli-sertlik
anahtar: (karn|gobe[kg])\w*[a-z ]{0,15}(tek|bir|sag|sol)\w*[a-z ]{0,15}(sert|cikinti|sislik|yumru)\w*[a-z ]{0,10}
baglam: gebe|hamile
uyari: Karın sürekli tahta gibi sertse, ağrı ya da kanama varsa veya bebek az oynuyorsa hemen hastaneye gidin.
kaynak: genel bilgi
Karnın bir yanında ele gelen sertlik ya da çıkıntı çoğunlukla bebeğin sırtı, poposu ya da ayağıdır; bebek dönünce yer değiştirir. Karnın bütünüyle kısa süre sertleşip gevşemesi ise yalancı sancı olabilir: su içip yan yatın, çoğunlukla azalır. Bastırıp itmeyin. Sertlik düzenli aralıklarla geliyor, 37. haftadan önce saatte dört ya da daha çok
oluyorsa, belde ağrı ve baskı eşlik ediyorsa erken doğum olabilir, beklemeden arayın. Hep aynı yerde duran, ağrılı bir sertliği kontrolde gösterin.

## gebelikte-cilt-kurulugu-ve-degisimler
anahtar: (cild|dudag|dudak|cilt)\w*[a-z ]{0,10}(kuru|catl)\w*[a-z ]{0,10}|yuz\w*[a-z ]{0,8}kizar\w*[a-z ]{0,10}|(burn|aya[kg]|ses)\w*[a-z ]{0,8}(buyu|kalinlas)\w*[a-z ]{0,10}|sac\w*[a-z ]{0,8}yaglan\w*[a-z ]{0,10}
baglam: gebe|hamile
haric: ates|sicak bas
kaynak: genel bilgi
Gebelikte hormonlar ve artan kan miktarı bedeni değiştirir: yüz kolay kızarır, cilt ve dudaklar kurur, saç çabuk yağlanır, burun ve ayaklar biraz büyüyebilir, ses kalınlaşabilir. Çoğu doğumdan sonraki aylarda düzelir, ayak numarası kalıcı değişebilir. Kısa ve ılık duş alın, kokusuz nemlendirici sürün, bol su için, güneşten korunun, saçı yumuşak
şampuanla istediğiniz sıklıkta yıkayın. Yüzün ve ellerin birden şişmesi ise değişim değil gebelik zehirlenmesi işareti olabilir, aynı gün tansiyon ölçtürün. Avuç ve ayak tabanında şiddetli kaşıntı da bekletilmez.

## gebelikte-cinsellik-sorulari
anahtar: orgazm\w*[a-z ]{0,20}|masturbasyon\w*[a-z ]{0,10}|oral seks\w*[a-z ]{0,10}|kayganlastir\w*[a-z ]{0,10}|\besim\w* sogud\w*[a-z ]{0,10}
baglam: gebe|hamile
kaynak: NHS; Mayo Clinic
Sorunsuz gebelikte orgazm ve mastürbasyon güvenlidir; sonrasında karında kısa süren sertleşme olağandır, dinlenince geçer ve doğumu başlatmaz. Oral seks de yapılabilir, ama vajinaya hava üflenmez: nadiren damara hava kaçabilir. Kuruluk varsa su bazlı, kokusuz kayganlaştırıcı uygundur. İsteğin azalması ya da artması, eşten geçici olarak soğumak yaygındır; bunu
suçlamadan konuşun, sarılmak ve yakınlık da yeter. Kanama, su gelmesi, plasentanın aşağıda olması, erken doğum riski ya da eşte uçuk ve enfeksiyon varsa ara verilir. İstemediğinizde hayır deme hakkınız vardır.

## gebelikte-vajinal-bakim
anahtar: vajinal dus\w*[a-z ]{0,10}|tampon\w*[a-z ]{0,15}|(vajina|genital|intim)\w*[a-z ]{0,10}(yikama|temizli|sabun|jel)\w*[a-z ]{0,10}|gunluk ped\w*
baglam: gebe|hamile
haric: araba|kedi
kaynak: ACOG; genel bilgi
Gebelikte vajinanın içi yıkanmaz: vajinal duş yararlı bakterileri bozar, enfeksiyon ve erken doğum riskini artırabilir. Dış bölgeyi günde bir kez ılık suyla, isterseniz kokusuz ve sabunsuz bir temizleyiciyle önden arkaya yıkayıp kurulayın. Tampon kullanılmaz; akıntı için kokusuz ped takın, sık değiştirin. Pamuklu çamaşır giyin, parfümlü ped ve sprey
kullanmayın. Beyaz, kokusuz akıntının artması olağandır. Kötü koku, yeşil-sarı renk, kaşıntı ve yanma varsa ya da berrak sıvı sürekli sızıyorsa doktora gidin; su gelmesi olabilir.

## gebelikte-tuy-dokucu-ve-dis-beyazlatma
anahtar: tuy dokucu\w*[a-z ]{0,15}|dis\w* beyazlat\w*[a-z ]{0,15}
baglam: gebe|hamile|emzir
kaynak: MotherSafe
Tüy dökücü krem gebelikte kullanılabilir: hormonlar cildi duyarlı yaptığı için önce küçük bir yerde deneyin, süresini aşmayın, iyi havalanan yerde sürün, genital bölgenin iç kısmına ve tahriş olmuş cilde uygulamayın. Tıraş makinesi ve ağda da olur; karın büyüyünce ayna ya da yardım gerekir. Lazer doğum sonrasına bırakılır. Diş beyazlatmanın gebelikteki
güvenliği yeterince araştırılmadığı için doğumdan sonraya ertelenir; diş taşı temizliği ise güvenlidir ve önerilir. Karbonat ve limonla dişleri ovmak minesini aşındırır. Diş eti kanıyorsa diş hekimine gidin.

## gebelikte-diyet-ve-detoks
anahtar: detoks\w*[a-z ]{0,15}|keto\w*[a-z ]{0,15}|(kilo ver|zayifla|diyet)\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: gebelik sekeri|emzir|dogumdan sonra
kaynak: NHS
Gebelikte detoks yapılmaz ve kilo vermek için diyet uygulanmaz; ketojenik beslenme ve uzun açlık da uygun değildir. Bebeğe gereken karbonhidrat, folat, demir ve lif eksik kalabilir, uzun açlıkta artan ketonlar bebeğe geçer. Detoks çayları ishal ve su kaybı yapar, bazı bitkiler kasılmayı artırabilir; bedeni karaciğer ve böbrek zaten
temizler. Kilonuz fazlaysa hedefinizi doktorla belirleyin: şekerli içeceği kesmek, tabağın yarısını sebzeye ayırmak ve her gün yürümek yeter. İlk aylarda bulantıyla birkaç kilo vermek olabilir; içtiğinizi tutamıyor ve idrarınız azalıyorsa aynı gün başvurun.

## gebelikte-icecekler-ve-sirke
anahtar: (kefir|kombu|sirke|salgam|boza|limonata|ayran|meyve suyu|alkolsuz bira)\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: temizli|bebe[kg]im\w* ver
kaynak: MotherToBaby; genel bilgi
Pastörize sütten yapılmış kefir ve ayran gebelikte içilebilir. Kombu çayı mayalanırken alkol oluştuğu ve çoğu pastörize edilmediği için önerilmez; aynı nedenle bekletilmiş boza da içilmez. Sirke salatada kullanılabilir, ama elma sirkesini suyla içmenin kanıtlanmış yararı yoktur, mideyi yakar ve dişi aşındırır. Şalgam ve turşu suyu çok tuzludur, az içilir. Taze
sıkılmış meyve suyu evde iyi yıkanmış meyveden hemen içilecekse olur, günde bir küçük bardağı geçmesin; meyvenin kendisi daha iyidir. "Alkolsüz" biralarda az da olsa alkol kalabilir, etiketine bakın.

## gebelikte-gece-acikma-ve-tiksinme
anahtar: gece\w*[a-z ]{0,10}(acik|yemek)\w*[a-z ]{0,10}|(yemek|et|tavu[kg]|koku)\w*[a-z ]{0,10}tiksin\w*[a-z ]{0,10}|tiksin\w*[a-z ]{0,10}
baglam: gebe|hamile
kaynak: genel bilgi
Gebeliğin başında etten, tavuktan ya da kahveden tiksinmek çok yaygındır ve çoğunlukla ilk aylardan sonra azalır. Zorlamayın: proteini yumurta, yoğurt, peynir, mercimek ve kuruyemişten alın, eti soğuk ya da başka yemeğin içinde deneyin, demir için kan sayımına baktırın. Gece acıkmak da olağandır; akşam yemeğine protein ve tam tahıl ekleyin, yatmadan yoğurt ya da
bir avuç kuruyemiş yiyin, başucuna galeta koyun. Mide yanıyorsa yemekten hemen sonra yatmayın. Çok susama ve sık idrarla birlikte aşırı acıkma varsa şekerinizi ölçtürün. Kilo veriyorsanız doktora gidin.

## gebelikte-riskli-sporlar
anahtar: \b(dalis|tuplu|lunapark|at(a)? bin|kayak|motosiklet|motor|tenis|kosu|jogging|paten|kaykay|parasut|trambolin|crossfit|karate|basketbol|voleybol)\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: motorlu tasit vergi
kaynak: NHS
Gebelikte tüplü dalış yapılmaz, bebek vurgundan korunamaz. Dövüş ve çarpışmalı top sporları, ata binmek, kayak, paten, trambolin ve lunaparktaki hızlı aletler düşme, çarpma ve sert sarsıntı nedeniyle önerilmez. Motosiklette denge değişir ve kaza riski yüksektir, başka araç seçin. Gebelikten önce düzenli koşan ya da tenis oynayan kadın, sorunsuz gebelikte temposunu
düşürerek sürdürebilir; konuşabildiğiniz hızda kalın, susuz ve sıcakta yapmayın. Yeni başlayanlara yürüyüş ve yüzme uygundur. Karna darbe, düşme, kanama, su gelmesi, göğüs ağrısı ya da kasılmada durup hemen başvurun.

## gebelikte-gece-vardiyasi-ve-riskli-is
anahtar: gece vardiya\w*[a-z ]{0,15}|(kuafor|veteriner|hemsire|ciftci|temizlikci|fabrika|laboratuvar|tarla)\w*[a-z ]{0,20}|kursun (boya|kursun)\w*
baglam: gebe|hamile
haric: rontgen|izin|maas|tazminat
kaynak: CDC
İşyerine gebeliğinizi erken bildirin, risk değerlendirmesi isteyin. Sık gece vardiyası düşük ve erken doğum riskini biraz artırabilir, gündüze geçmeyi isteyin. Kuaförde boyayı eldivenle ve havalandırarak uygulayın. Sağlık çalışanı kanser ilacı, anestezi gazı ve ışından; veteriner ve çiftçi doğum yapan koyun-keçiden, kedi dışkısından ve tarım ilacından uzak durur. Tarım ilacı atılan
yere etiketindeki süre dolmadan girilmez, iş giysisi ayrı yıkanır. Eski kurşunlu boya kazınmaz. Uzun ayakta kalmaya oturarak ara verin. Baş dönmesi, kasılma ya da kimyasal teması olursa çıkıp doktorunuzu arayın.

## gebelikte-bocek-ilaci-ve-naftalin
anahtar: bocek ilac\w*[a-z ]{0,15}|ilaclama\w*[a-z ]{0,15}|naftalin\w*[a-z ]{0,15}|\b(oda kokusu|tutsu|mum|oda spreyi|koku makine)\w*[a-z ]{0,20}
baglam: gebe|hamile|bebe|emzir
haric: icti|yuttu|yedi|dogum gunu
kaynak: MotherToBaby; Pregnancy Birth and Baby
Gebelikte ve bebekli evde böcek ilacını siz hazırlayıp sıkmayın. Önce yiyeceği kapatmak, çatlakları tıkamak ve yapışkan tuzak kullanmak denenir; ilaçlama gerekirse başkası yapsın, etikette yazan süre boyunca evde durmayın, dönünce havalandırıp yüzeyleri silin. Bir kez kısa süre solumak çoğunlukla zarar vermez, yine de baş ağrısı, bulantı olursa temiz havaya çıkıp 114'ü arayın.
Naftalin kullanmayın, çok solunursa kan hücrelerine zarar verir, bakla hastalığı olanda tehlikelidir. Tütsü, mum ve oda spreyi havayı kirletir, bebeğin odasında yakılmaz; en iyisi pencereyi açmaktır.

## gaz-kokusu-ve-karbonmonoksit
anahtar: (dogal ?gaz|gaz) kok\w*[a-z ]{0,20}|karbon ?monoksit\w*[a-z ]{0,20}|(soba|kombi|sofben)\w*[a-z ]{0,20}(zehirlen|guvenli|onlem)\w*
uyari: Baş ağrısı, bulantı, sersemlik varsa ya da gaz kokuyorsa hemen dışarı çıkın, 112'yi ve gaz kaçağı için 187'yi arayın.
kaynak: genel bilgi
Gaz kokusu alınca ateş yakmayın, elektrik düğmesine ve zile dokunmayın, pencereyi açın, vanayı kapatın ve herkesi dışarı çıkarın; telefonu dışarıda kullanın. Karbonmonoksit ise kokusuzdur: soba, şofben, mangal ve bacadan sızar. Evde birkaç kişide birden baş ağrısı, bulantı, sersemlik olması uyarıcıdır. Gebede bebek anneden daha ağır etkilenir, belirti hafif olsa bile hastaneye gidilir.
Karbonmonoksit alarmı takın, bacayı her yıl temizletin, sobayı yatarken söndürün, şofbeni banyoya kurdurmayın, içeride mangal yakmayın.

## gebelikte-halk-inanislari
anahtar: \b(orgu|dikis|iplik)\w*[a-z ]{0,20}(kordon|dolan)?\w*|\b(cenaze|mezarlik|muska|ayna|\bresme? bak|benze(r|sin)|ay tutul|esik)\w*[a-z ]{0,25}|korkarsa|korktum\w*[a-z ]{0,10}bebe\w*
baglam: gebe|hamile
haric: sezaryen|epizyo|dogum korku
kaynak: genel bilgi
Örgü örmek, kolları kaldırmak ya da ipin altından geçmek kordonu dolamaz; kordon bebeğin hareketiyle dolanır ve çoğunlukla zararsızdır. Cenazeye gitmek, aynaya bakmak, birinin resmine bakmak ya da ay tutulması bebeği etkilemez, görünüşünü genler belirler. Birden korkmak bebeğe leke ya da hastalık yapmaz, birkaç dakikalık çarpıntı zararsızdır. İçinizi rahatlatan dua ve gelenekleri
sürdürebilirsiniz; sizi yormasın, ilaç ve doktor kontrolünün yerini almasın. Yutulan, vajinaya konan ya da cilde sürülen karışımlar ise zararlı olabilir, doktora sormadan kullanmayın.

## gebelikte-deprem-ve-afet
anahtar: \b(deprem\w*|sel|yangin\w*)\b[a-z ]{0,30}
baglam: gebe|hamile
uyari: Karna darbe, kanama, su gelmesi, düzenli kasılma ya da bebeğin az oynaması varsa hemen 112'yi arayın.
kaynak: AFAD; genel bilgi
Deprem korkusuyla çarpıntı ve titreme bebeğe zarar vermez; oturun, yavaş nefes alın, su için. Sarsıntıda sağlam bir masanın yanına yan yatıp ya da çömelip başınızı ve karnınızı koruyun, merdivene ve balkona koşmayın. Çantanıza ilaçlarınızı, gebelik dosyanızın fotoğrafını, su, atıştırmalık, ped, rahat ayakkabı, bebek bezi ve giysisini koyun. Toplanma alanında ağır kaldırmayın,
yan yatarak dinlenin, temiz su için, gebe olduğunuzu görevliye söyleyin. Kontrolünüzü en yakın sağlık noktasında sürdürün. Uykusuzluk ve sürekli tetikte olma haftalarca sürerse destek isteyin.

## gebeligi-duyurmak
anahtar: (hamileli|gebeli)\w*[a-z ]{0,20}(ne zaman )?(soyle|duyur|acikla|sakla)\w*[a-z ]{0,20}|(buyuk cocu|oglum|kizim)\w*[a-z ]{0,20}(hamileli|kardes gelece|kardesi olaca)\w*[a-z ]{0,20}
haric: kardesi
kaynak: AAP; genel bilgi
Gebeliği ne zaman duyuracağınız size kalmıştır. Birçok kişi düşük riskinin belirgin azaldığı 12. haftayı bekler; erken söylemek ise bir sorun olursa destek almanızı kolaylaştırır. İşyerine, iş riskliyse hemen bildirin. Büyük çocuğa karnınız belli olmaya başlayınca, başkasından duymadan söyleyin: karnınızda bir bebeğin büyüdüğünü ve onu hep seveceğinizi anlatın. Küçük çocuk için zamanı
mevsimle ya da doğum günüyle tarif edin. Kitap okuyun, bebeklik fotoğraflarına bakın, küçük hazırlıklara katın. Yatak ya da oda değişikliğini doğumdan aylar önce yapın. Kıskanması ve bebeksi davranması olağandır.

## bebek-odasi-ve-isim
anahtar: bebek odasi\w*[a-z ]{0,20}(hazir|ne zaman|boya|kur)\w*[a-z ]{0,10}|isim (sec|koy|bul)\w*[a-z ]{0,10}|ezan\w*[a-z ]{0,10}|ad koy\w*[a-z ]{0,10}
baglam: gebe|hamile|bebe|yenidogan
haric: site|marka|sirket|kopek|kedi
kaynak: AAP; genel bilgi
Odayı 7. ayın sonuna kadar bitirmek rahattır. Boyayı başkası yapsın, az kokulu su bazlı boya seçin, doğumdan en az birkaç hafta önce bitirip havalandırın. Beşiği pencere, perde ipi, kablo ve kaloriferden uzağa koyun; dolabı duvara sabitleyin. İlk 6 ay bebek sizinle aynı odada, kendi yatağında uyur, bu yüzden odası sonraya da kalabilir. İsim için acele etmeyin: yüksek sesle söyleyin,
soyadıyla deneyin, eşinizle ayrı listeler yapıp ortak olanlara bakın; son karar anne babanındır. Törende isim fısıldanırken ses alçak olsun, bebek yorulmasın, hasta olan yaklaşmasın.

## emzirmemeyi-secmek
anahtar: (emzirmek|emdirmek|emzirmeyi)\w*[a-z ]{0,10}(istemiyor|hic istem)\w*[a-z ]{0,10}|sut\w*[a-z ]{0,15}(durdur|gelmesin|kurut)\w*[a-z ]{0,15}
haric: bebe[kg]im\w* emm|gece emz
uyari: Memede kızarık, sıcak, sert bölge ya da ateş olursa aynı gün doktora gidin.
kaynak: NHS
Emzirmemek sizin kararınızdır; bebek uygun mamayla da sağlıklı büyür ve kucağınızda beslenince bağ kurulur. Kararınızı doğumdan önce ebenize söyleyin. Süt yine de 2–5. günde gelir: göğüsleri sıkmayan, destekli bir sütyen giyin, soğuk uygulama yapın, emzirmeye uygun ağrı kesiciyi sorun. Boşaltmak üretimi sürdürür, çok gerginse yalnızca rahatlayacak kadar elle sağın. Göğsü bağlamayın. Birkaç
günde yumuşar, sızıntı haftalarca sürebilir. Sütü kesen ilaç bazı kadınlara uygun değildir, tansiyonu olan doktora sormalıdır. Emziriyorduysanız birden değil, günler içinde azaltın. İlk günlerde fikriniz değişirse yeniden denenebilir.

## dogum-sonrasi-yakinlik
anahtar: (esim|kocam)\w*[a-z ]{0,10}(dokun|yaklas)\w*[a-z ]{0,20}|vajina\w*[a-z ]{0,10}(genis|gevse|bol)\w*[a-z ]{0,10}|(cinsel )?(istek|isteksiz)\w*[a-z ]{0,15}
baglam: dogum|lohusa|emzir
haric: hamile|gebe|vuruyor|zorla
kaynak: NHS; Tommy's
Doğumdan sonra dokunulmak istememek ve isteğin azalması çok yaygındır: uykusuzluk, emzirme hormonları, ağrı ve gün boyu bebeği taşımak etkilidir. Hazır olmadan başlamak zorunda değilsiniz, 6 hafta bir zorunluluk değil en erken zamandır. Eşinize bunun sevginizle ilgili olmadığını söyleyin; sarılmak, birlikte dinlenmek ve iş bölümü yakınlığı korur. Vajina doğumda esner, aylar içinde büyük
ölçüde toparlanır, Kegel egzersizi yardımcı olur. Emzirirken kuruluk için su bazlı kayganlaştırıcı kullanın, korunmayı unutmayın. Ağrı sürüyorsa bu olağan sayılmaz, doktora ya da pelvik taban fizyoterapistine gidin. Zorlanıyorsanız ALO 183'ü arayın.

## dogum-sonrasi-beden-sorulari
anahtar: dogum\w* sonra\w*[a-z ]{0,20}(leke|catlak|goz\w* boz|dis\w* curu|sac\w* boya|sac bakim|gogs\w* sark|gobe\w* sark)\w*[a-z ]{0,20}
haric: bebe[kg]im
kaynak: genel bilgi
Gebelikte koyulaşan lekeler ve karın çizgisi çoğunlukla 6–12 ayda solar, güneş koruyucu sürün. Çatlaklar bütünüyle silinmez ama kızarıklığı gidip incelir; pahalı krem gerekmez, nemlendirmek kaşıntıyı azaltır. Karın 6 haftada küçülmeye başlar, aylar sürer. Göğüsün biçimini emzirme değil, gebelik ve kilo değişimi etkiler. Saç boyatabilirsiniz, emzirmeye engel değildir. Bebek dişinizden kalsiyum
çalmaz; çürük, kusma ve atlanan fırçalamadandır, diş hekimine gidin. Görmedeki hafif değişim aylar içinde düzelir. Birden bulanık görme ve şiddetli baş ağrısı ise acildir, tansiyonunuzu ölçtürün.

## ise-donus-kararsizligi
anahtar: ise (don|basla)\w*[a-z ]{0,20}(istem|kork|sucluluk|hazir degil|uzul)\w*[a-z ]{0,15}|(calisan anne|evden calis)\w*[a-z ]{0,20}
baglam: dogum|bebe|cocu|anne
haric: hamile|gebe|sut|emzir
kaynak: AAP; genel bilgi
İşe dönerken üzülmek, suçluluk duymak ya da rahatlamak olağandır; çalışan annenin çocuğu da sizinle güvenli bağ kurar, belirleyici olan birlikteyken ilgili olmanızdır. Birkaç hafta önce bakıcıya ya da kreşe kısa sürelerle alıştırın, ilk iş gününü haftanın sonuna denk getirin. Sabah kısa ve hep aynı vedayı yapın, gizlice gitmeyin. Akşam ilk 15 dakikayı telefonsuz ona ayırın. Ev işini eşinizle
yazılı paylaşın. Evden çalışıyorsanız bebeğe başka biri bakmalı ya da işi uyku saatlerine bölmelisiniz; küçük çocuğu gözetimsiz bırakmayın. Haklarınızı işyerinizden öğrenin. Keyifsizlik iki haftayı aşarsa doktora danışın.

## yeni-anneye-ipuclari
anahtar: yeni anne\w*[a-z ]{0,25}|(sosyal hayat|arkadaslarim)\w*[a-z ]{0,15}(bitti|kalmadi)\w*|annem yok\w*[a-z ]{0,15}|(kimsem|yardim eden|destek) (yok|olan yok)\w*[a-z ]{0,10}
baglam: anne|bebe|dogum|lohusa
haric: hamile|gebe|maddi|para
kaynak: NHS; genel bilgi
İlk haftalarda üç iş yeter: bebeği beslemek, kendiniz yiyip içmek ve fırsat buldukça uyumak. Mükemmel ev ve mükemmel anne yoktur. Gece nöbetini bölüşün, tencere yemeği ve çamaşır gibi belirli bir iş isteyin. Anneniz ya da yakınınız yanınızda değilse aile sağlığı merkezindeki ebe ve hemşireyi arayın, komşuya haftada bir saat rica edin, belediyenin anne-bebek gruplarını sorun. Her gün
dışarı çıkıp yürümek ve başka bir anneyle konuşmak iyi gelir. Herkesin öğüdünü uygulamak zorunda değilsiniz, kafanız karışırsa doktorunuza sorun. İki haftadan uzun süren mutsuzlukta, umutsuzlukta ya da bebeğe zarar verme düşüncesinde hemen yardım isteyin.

## ikiz-bakimi
anahtar: (ikiz|ucuz)\w*[a-z ]{0,20}(bak|uyut|uyku|duzen|yetis|ayni anda|basa cik)\w*[a-z ]{0,15}|ucuzler\w*[a-z ]{0,15}
haric: ucuz (urun|bez|fiyat)|hamile|gebe
kaynak: NHS; Twins Trust
İki bebeği benzer saatte beslemek hayatı kolaylaştırır: biri uyanınca ötekini de yavaşça uyandırın. Emzirme, bez ve ilaçları bebeğin adıyla bir çizelgeye yazın. Aynı odada, ayrı yataklarda sırtüstü uyutun; küçükken yan yana aynı beşikte yatırılacaksa aralarına yastık ya da rulo konmaz, dönmeye başlayınca mutlaka ayrılır. Biri ağlayınca öteki çoğunlukla uyanmaz. İkisi birden ağlarsa daha sakin olanı güvenli
yere bırakıp ötekinden başlayın, ikisiyle konuşun. Her gün her biriyle ayrı birkaç dakika geçirin, karşılaştırmayın. İlk aylarda düzenli bir yardımcı ayarlayın, ikiz aileleriyle görüşün. Tükenme ve depresyon daha sıktır, erken söyleyin.

## buyuk-cocuga-zaman
anahtar: buyuk (cocu|oglu|kizi)\w*[a-z ]{0,20}(vakit|zaman|ilgi|ihmal)\w*[a-z ]{0,20}|(iki|uc|dort) cocu\w*[a-z ]{0,20}(bas et|yetis|bak)\w*[a-z ]{0,15}|kaliteli (zaman|vakit)\w*[a-z ]{0,10}
haric: hamile|gebe
kaynak: AAP; genel bilgi
Çocuk sayısı artınca her birine yetişememek suçluluk verir; önemli olan sürenin uzunluğu değil, düzenli ve bölünmeden olmasıdır. Her çocuğa günde 10–15 dakika verin: telefon yok, oyunu o seçer, siz yalnızca katılırsınız. Bebeği beslerken büyüğe kitap okuyun, yalnız o zaman çıkan bir oyuncak kutusu hazırlayın. Yaşına uygun iş verin ama küçüğe bakma görevi yüklemeyin. Sabah için akşamdan hazırlık yapın, evin iki üç kuralı
olsun, ev işinde eksik bırakmayı kabul edin. Haftada bir çocukları eşinizle bölüşüp ayrı ayrı çıkın. Sürekli bağırıyor ya da tükeniyorsanız yardım isteyin.

## bebegi-tutma-ve-tasima
anahtar: bebe\w*[a-z ]{0,10}(nasil )?(kucag\w* al|tut(ulur|mali|mam)|kaldir)\w*[a-z ]{0,10}|bas\w*[a-z ]{0,8}(nasil )?destekle\w*[a-z ]{0,10}|sirt\w* tasi\w*[a-z ]{0,10}|sirtimda\w*
baglam: bebe|yenidogan|aylik
haric: hamile|gebe|surekli kucak|sirti agri
kaynak: AAP
İlk 3–4 ay başını kendisi tutamaz: bir elinizi başının ve ensesinin, ötekini poposunun altına koyun, göğsünüze yaklaştırıp yavaşça kaldırın; bırakırken önce poposu, sonra başı değsin. Kollarından ya da koltuk altından başı desteksiz kaldırmayın, uykudayken bebekle koltukta oturmayın. Kucakta sıcak içecek taşımayın, merdivende bir eliniz boş kalsın. Kanguruda yüzü görünür, çenesi göğsünden ayrık, dizleri poposundan
yukarıda olsun. Sırtta taşımaya başını ve gövdesini iyi tutunca, yaklaşık 6. aydan sonra, uygun taşıyıcıyla başlanır. Boyun tutuşu 4. ayda hâlâ zayıfsa doktora gösterin.

## bebekle-konusma-ninni-masal
anahtar: bebe\w*[a-z ]{0,10}(nasil konus|ninni|masal|sarki|ne anlat)\w*[a-z ]{0,15}|ninni\w*[a-z ]{0,10}|ayna oyun\w*|bebe\w*[a-z ]{0,10}(ayna|kitab)\w*[a-z ]{0,10}
haric: hamile|gebe|karnim
kaynak: AAP; CDC
Bebeğiniz sesinizi doğduğu günden tanır, konuşmak dilinin ve bağınızın temelidir. Yaptığınız işi anlatın, tiz ve ezgili, ağır konuşun, ses çıkarınca durup yanıt verin, sanki sohbet ediyormuş gibi. Her gün birkaç dakika kitap gösterin: ilk aylarda siyah-beyaz resimler, 6. aydan sonra kalın sayfalı kitaplar; ağzına alması ve sayfa atlaması olağandır. Aynı ninniyi uykudan önce söylemek uykuya hazırlar, sesinizin güzel
olması gerekmez. Aynada yüzünü ve sizi göstermek, adını söylemek eğlendirir. Televizyon ve kayıt sizin sesinizin yerini tutmaz. 6 ayda sese dönmüyor, 9 ayda hece çıkarmıyorsa işitme testi isteyin.

## bebek-anneyi-tanir-mi
anahtar: (beni|annesini|babasini|bizi)\w*[a-z ]{0,10}(tani|bil|unut)\w*[a-z ]{0,15}
baglam: bebe|yenidogan|aylik
haric: hamile|gebe|\besim beni|telefon
kaynak: AAP
Bebek annesinin kokusunu ve sesini ilk günlerden tanır; yüzünü haftalar içinde ayırt eder, 2–3. ayda gülümser, 6–9. ayda yabancıdan ayırıp size uzanır. Gün boyu çalışan baba ya da anne unutulmaz: her gün aynı işi üstlenin, örneğin banyo ya da akşam rutini, kucaklayın, ten tene tutun, konuşun. Uzun ayrılıktan sonra yüzünü çevirmesi, ağlaması olağandır; zorlamayın, yanında oturup oynayın, birkaç günde alışır. Bir süre yalnız
birinizi istemesi ötekini sevmediğini göstermez. 3 ayda yüzünüze bakmıyor, 9 ayda tanıdıkla yabancıyı hiç ayırmıyorsa doktora danışın.

## kisa-gunduz-uykusu
anahtar: (30|40|20|yarim) ?(dakika|saat)\w*[a-z ]{0,15}(uyu|uyan)\w*[a-z ]{0,10}|kisa (uyku|uyu)\w*[a-z ]{0,10}|(sadece|yalniz)[a-z ]{0,10}(araba|puset|hareket)\w*[a-z ]{0,10}uyu\w*
baglam: bebe|aylik|cocu
haric: hamile|gebe
kaynak: AAP; genel bilgi
İlk 5–6 ayda 30–45 dakikalık gündüz uykuları olağandır, uyku döngüsü bu kadardır; çoğu bebekte 6. aydan sonra uzar. Yorgunluk belirtisinde (göz ovuşturma, dalgın bakış) hemen yatırın, odayı karartın, kısa bir rutin yapın. Uyanınca birkaç dakika bekleyin, yeniden dalabilir. Yalnız arabada uyuyan bebeği günde bir uykuda yatağına alıştırın, ötekilerde yardım edin; hareket durunca sırtüstü düz yatağa alın, oto koltuğunda
uzun uyutmayın. Uykuyu uzatmak için yatağa oyuncak, yastık koymayın. Toplam uykusu yaşına göre yeterli ve uyanınca keyifliyse sorun yoktur.

## gece-uyanip-oynama
anahtar: gece\w*[a-z0-9 ]{0,20}(uyanip|kalkip) (oyn|gul|konus)\w*[a-z ]{0,10}|gece\w*[a-z0-9 ]{0,20}(saatlerce|2 saat) (uyanik|uyumuyor)\w*
baglam: bebe|cocu|oglu|kizi|aylik|yas
haric: hamile|gebe
kaynak: genel bilgi
Gecenin ortasında uyanıp bir iki saat keyifle oynamak çoğunlukla gündüz uykusunun fazla ya da geç olmasından, erken yatmaktan veya yeni bir beceri öğrenmekten olur ve birkaç haftada geçer. Işığı açmayın, ekran göstermeyin, oyuna katılmayın; ağlamıyorsa kendi başına yatağında kalabilir. Ağlarsa kısa ve sıkıcı biçimde sakinleştirin. Gündüz uykusunu biraz kısaltıp son uykuyu öne alın, sabah hep aynı saatte uyandırın, gündüz bol ışık ve
hareket verin. Emekleme gibi becerileri gündüz çalıştırın. Gece kaşınıyor, horluyor, bacaklarını sürekli oynatıyor ya da halsizse doktora gidin.

## besikten-yataga
anahtar: besi[kg]\w*[a-z ]{0,20}(yatag|atla|tirman|cik|gec)\w*[a-z ]{0,15}|(buyuk|cocuk|kendi) yatag\w*[a-z ]{0,10}(ne zaman|gec)\w*[a-z ]{0,10}|korkulu[kg]\w*[a-z ]{0,10}carp\w*
haric: hamile|gebe
kaynak: AAP
Beşikten yatağa çoğu çocuk 2–3 yaşta geçer. Boyu 89 santime ulaşınca ya da korkuluğa bacağını atmaya başlayınca beklenmez, düşme riski vardır; o zamana kadar döşeği en alta indirin, içindeki oyuncak ve yastığı alın. Alçak yatak ya da yerde döşek kullanın, bir yanına korkuluk takın, dolabı duvara sabitleyin, pencereyi kilitleyin, odanın kapısına ve merdivene güvenlik kapısı koyun. Yatağı birlikte seçin, aynı uyku rutinini sürdürün, kalkınca
sakin biçimde geri götürün. Kardeş doğacaksa birkaç ay önce geçirin. Beşikte dönerken korkuluğa hafif çarpmak zararsızdır; yan koruyucu boğulmaya yol açabilir, takılmaz.

## hamak-ve-park-yatak
anahtar: hamak\w*[a-z ]{0,15}|(park yatak|portatif yatak|seyahat yatag|anne yani besik|besik takim)\w*[a-z ]{0,20}|\bdose[kg]\w*[a-z ]{0,15}
baglam: bebe|yenidogan|aylik|uyu|hamak
haric: kurulum|bahce|hamile|gebe|balkon hamak|kamp hamag
kaynak: AAP
Hamak ve salıncakta uyutulmaz: yüzeyi düz ve sert değildir, başı öne düşüp soluğu kapanabilir, bebek yuvarlanabilir. Dalmışsa sırtüstü düz yatağına alın. Park yatak, yalnız kendi ince döşeğiyle kullanılırsa uyku için uygundur; altına ek döşek ve yorgan konursa bebek araya sıkışabilir. Açılıp kilitlendiğini, yan ağının yırtık olmadığını, üreticinin kilo sınırını denetleyin. Anne yanı beşik, yetişkin yatağıyla arasında hiç boşluk kalmayacak
biçimde bağlanmalıdır. Hangi yatak olursa olsun yastık, yorgan, oyuncak ve yan koruyucu konmaz, çarşaf gergin olur. Yazlıkta ve misafirlikte de aynı kural geçerlidir.

## kum-deniz-ve-su-oyunu
anahtar: (\bkum(da|lu|u)?\b|kum havuz\w*|deniz suyu|su oyunu|legen\w* oyn)[a-z ]{0,20}(oyna|havuz|zarar|gir|kac)?\w*[a-z ]{0,10}
baglam: bebe|cocu|aylik|yas
haric: hamile|gebe|kumas|kumanda|goz|kumbara
kaynak: AAP; genel bilgi
Kum ve su oyunu duyuları geliştirir. Bebeği 6. aydan sonra gölgede, kısa süre, yanından ayrılmadan oynatın. Az kum yutması çoğunlukla zararsızdır, ağzını suyla silin; çok yuttuysa, kusuyor ya da karnı şişse doktora gidin. Kum havuzunu kullanılmayınca örtün: kedi dışkısı parazit taşır; sonra elleri yıkayın. Deniz suyu tuzludur, yutturmayın; çıkınca duş alın, ıslak bezini ve mayosunu değiştirin. Derin çukur kazıp içine girmesine izin vermeyin,
çökebilir. Bebek birkaç santim suda sessizce boğulabilir: leğen ve şişme havuzun başından bir an ayrılmayın, işiniz bitince boşaltın.

## dolap-karistirma-ve-merak
anahtar: (dolap|cekmece|cop)\w*[a-z ]{0,10}(ac|karistir|bosalt)\w*[a-z ]{0,10}|tehlikeli sey\w*[a-z ]{0,15}|cok merakli\w*[a-z ]{0,15}|koltu[kg]\w* (in|cik|tirman|atla)\w*[a-z ]{0,10}|her yere tirman\w*
baglam: bebe|cocu|oglu|kizi|yas|aylik
haric: tirman|hamile|gebe|oto
kaynak: AAP
Dolap açmak, boşaltmak ve tırmanmak öğrenme yoludur; bağırmak yerine evi ona uydurun. İlaç, deterjan, pil, çakmak, kesici alet kilitli ve yüksekte dursun, dolap kilidi takın. Alt çekmecelerden birini ona ayırın: tahta kaşık, plastik kap, kumaş. Şifonyer, kitaplık ve televizyonu duvara sabitleyin. Koltuktan inmeyi, ayakları önce ve yüzü size dönük geri geri kayarak öğretin. Güvenle tırmanacağı minder ve park zamanı verin. Tehlikede hemen yanına
gidip kısa ve ciddi "dur, sıcak" deyin, uzaklaştırıp başka şey verin. Küçük çocuk kuralı bilse de uyamaz, gözetim gerekir. Zehirli bir şey yuttuysa 114'ü arayın.

## yanak-kizarikligi-ve-goz-alti
anahtar: \byana[kg]\w*[a-z ]{0,10}(kirmizi|kizar|catla|al al)\w*[a-z ]{0,15}|goz alt\w*[a-z ]{0,10}(mor|siyah|torba|cok)\w*[a-z ]{0,10}|ense\w*[a-z ]{0,8}kizar\w*[a-z ]{0,10}
baglam: bebe|cocu|oglu|kizi|aylik|yas
haric: hamile|gebe|sis(ti|lik)|besinci
kaynak: genel bilgi
Yanak kızarıklığı çoğunlukla soğuk, rüzgâr, salya, sıcak ya da diş çıkarmadandır. Ilık suyla silip kurulayın, kokusuz yağlı bir nemlendirici sürün, soğukta çıkmadan önce yineleyin. Pul pul, kaşınan ve yineleyen kızarıklık egzama olabilir. Birden iki yanakta tokat yemiş gibi parlak kızarma virüstendir. Ensede kızarıklık isilikten ya da salya ve sütün katlanmada kalmasından olur, kuru tutun. Göz altındaki morluk ince deriden, yorgunluktan ya da burun
tıkanıklığı ve alerjidendir. Solukluk ve halsizlik varsa kan sayımı isteyin. Göz çevresi şiş, sıcak ve ağrılıysa ya da ateş varsa aynı gün, darbeden sonra morardıysa hemen gidin.

## bebek-sac-ve-ten-rengi
anahtar: sac\w*[a-z ]{0,10}(seyrek|cikmiyor|kecel|az\b|ince)\w*[a-z ]{0,10}|ten reng\w*[a-z ]{0,20}|kirpi[kg]\w*[a-z ]{0,15}(uza|az|dok)\w*[a-z ]{0,10}
baglam: bebe|yenidogan|aylik|cocu
haric: hamile|gebe|mor|sari\b|kafama
kaynak: genel bilgi
Bebeğin saçı ilk 6 ayda dökülür, bazısında 1–2 yaşına kadar seyrek kalır; kazıtmak, sarımsak ya da yağ sürmek gürleştirmez, saçın tipi genlerden gelir. Yattığı yerin saçı sürtünmeyle açılabilir, uyanıkken yüzüstü oynatın. Keçeleşen saçı ıslatıp az saç kremiyle, uçtan başlayarak geniş dişli tarakla açın. Ten rengi ilk haftalarda kırmızımsıdır, asıl renk ilk aylarda yerleşir, göz rengi bir yaşına kadar değişebilir. Kirpiğe sürme ve yağ sürülmez,
kurşun ve mikrop taşıyabilir. Deride sararma, morarma ya da belirgin solukluk renk değişimi değil hastalık işaretidir. 2 yaşında hiç saçı yoksa, saçsız yama ya da kepekli alan varsa doktora gösterin.

## kulaga-su-kacmasi
anahtar: kula[kg]\w*[a-z ]{0,10}su kac\w*[a-z ]{0,15}|kula[kg]\w* su (gir|kal)\w*[a-z ]{0,10}
haric: hamile|gebe|delik|tup
kaynak: genel bilgi
Banyoda kulağa biraz su kaçması zararsızdır: kulak zarı suyun içeri geçmesini önler, su birkaç dakikada kendiliğinden akar. Başını yana yatırıp havluyla dışını kurulayın; pamuklu çubuk, saç kurutma makinesinin sıcak havası, damla ya da alkol kullanmayın. Pamuk tıkamak gerekmez. Banyodan sonra kulağını çekiştirmesi çoğunlukla ıslaklıktandır. Kulağı tüplü ya da zarı delik çocukta su kaçırmamak için doktorun önerisine uyun. Yüzmeden sonra kulak
kepçesine dokununca ağrı, kaşıntı ve akıntı olursa dış kulak iltihabı olabilir, doktora gidin. Ateş ve geceleri artan ağrı da bekletilmez.

## goze-anne-sutu
anahtar: goz\w*[a-z ]{0,10}(anne )?sut\w*[a-z ]{0,15}|(cay|surme|papatya)\w*[a-z ]{0,8}goz\w*[a-z ]{0,10}|goz\w*[a-z ]{0,8}(cay|surme|papatya)\w*[a-z ]{0,10}
baglam: bebe|yenidogan|cocu|aylik
haric: hamile|gebe
uyari: İlk 4 haftada bol sarı-yeşil çapak ya da şiş, kızarık göz kapağı acildir, aynı gün hastaneye gidin.
kaynak: genel bilgi
Göze anne sütü damlatmak önerilmez: yararı kanıtlanmamıştır, mikrop taşıyabilir ve asıl hastalığın tedavisini geciktirir. Çay, papatya suyu ve sürme de konmaz; sürmede kurşun olabilir. Çapağı kaynatılıp ılıtılmış suya batırılmış temiz pamukla, burun yanından dışa doğru silin, her silişte ve her gözde yeni pamuk kullanın. Yaşaran ama kızarmayan gözde gözyaşı kanalı tıkalı olabilir, masajı doktorunuza sorun. İlk 4 haftada bol, sarı-yeşil çapak, kapakta
şişlik ya da kızarıklık acildir, aynı gün hastaneye gidin. Büyük bebekte kızarıklık, ışığa bakamama ve ağrı da doktora gösterilir.

## laringomalazi
anahtar: laringomalazi\w*[a-z ]{0,20}|(dogdugundan|dogustan)\w*[a-z ]{0,15}(hirilti|ses)\w*[a-z ]{0,10}|girtla[kg]\w*[a-z ]{0,10}(yumusak|gevse)\w*
baglam: bebe|yenidogan|aylik|laringo
haric: hamile|gebe
uyari: Soluk durması, morarma, göğsün içe çekilmesi ya da emememe olursa hemen 112'yi arayın.
kaynak: NHS; Cleveland Clinic
Laringomalazi gırtlağın yumuşak olmasından, nefes alırken çıkan ötme sesidir; bebeklerde gürültülü solumanın en sık nedenidir. İlk haftalarda başlar, 4–8. aylarda artabilir, çoğunlukla 18–20. ayda kendiliğinden geçer. Ağlarken, emerken ve sırtüstü yatarken belirginleşir. Dik tutarak, az ve sık emzirin, gazını çıkarın, uyanıkken yüzüstü oynatın; uykuda yine sırtüstü yatırın. Tanıyı kulak burun boğaz doktoru koyar, reflü varsa tedavi eder, az sayıda bebekte
küçük bir ameliyat gerekir. Kilosu düzenli ölçülmelidir: iyi kilo alamıyor, emerken sık duruyor ya da ağlaması kısıksa beklemeden gidin. Yeni başlayan ötme sesi ayrı bir durumdur ve acildir.

## giyinme-ve-bakim-direnci
anahtar: (mont|kiyafet|elbise|sapka|ayakkabi)\w*[a-z ]{0,10}(giymiyor|giymek istem|hep ayni|ayni)\w*[a-z ]{0,15}|(sac|tirna[kg])\w*[a-z ]{0,8}(yikat|kestir|tarat)m\w*[a-z ]{0,10}|ayni (kiyafet|elbise)\w*[a-z ]{0,10}|(ciplak|giyinmeden) (dolas|gez)\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas
haric: kestirmekten kork|hamile|gebe
kaynak: AAP; genel bilgi
Giyinmeye, saç yıkamaya ve tırnak kesmeye direnç 2–5 yaşta sıktır; denetimi isteme ve dokunma duyarlılığı rol oynar. Önceden haber verin, iki seçenek sunun, sırayı resimli kartla gösterin. Saçta su başına birden dökülmesin: vizör ya da havlu tutsun, geriye yaslansın, az şampuan kullanın. Tırnağı uykudayken ya da banyodan sonra kesin. Mont istemiyorsa yanınıza alın, üşüyünce giyer; araba koltuğunda zaten kalın mont giyilmez. Aynı giysiyi istiyorsa ikincisini
edinin. Evde çıplak dolaşmak küçük çocukta olağandır, konuk gelince giyinme kuralını sakin öğretin. Her giysi ve dokunuş büyük krize dönüşüyorsa çocuk doktoruna danışın.

## sabah-hazirlik-ve-toplama
anahtar: (sabah|hazirlan)\w*[a-z ]{0,20}(yavas|gec kal|oyalan|kriz)\w*[a-z ]{0,10}|yavas hareket\w*[a-z ]{0,10}|(oda|oyunca)\w*[a-z ]{0,10}topla\w*[a-z ]{0,10}|ev\w* duzen\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|toplam\b|toplanti
kaynak: genel bilgi
Küçük çocuk zamanı hissetmez, "acele et" sözü işe yaramaz. Giysiyi ve çantayı akşamdan hazırlayın, 15 dakika erken kalkın, sırayı dört resimle asın: tuvalet, giyin, yemek, diş. Ekran sabah açılmasın. Kum saati ya da şarkıyla yarış yapın, yetiştiğinde ne yaptığını söyleyerek övün. Toplamada "odanı topla" yerine tek iş verin: "Arabaları mavi kutuya koy." Resimli az sayıda kutu kullanın, oyuncağın yarısını kaldırın, yatmadan önce 5 dakika birlikte toplayın.
3 yaşındaki yardım ister, kendi başına toplaması 6–7 yaşı bulur. Yönergeleri hiç izleyemiyor, her yerde dağılıyorsa öğretmeniyle konuşup değerlendirme isteyin.

## mizmizlanma-ve-emir-verme
anahtar: mizmiz\w*[a-z ]{0,15}|emir ver\w*[a-z ]{0,10}|(tesekkur|ozur|lutfen)\w*[a-z ]{0,10}(etmiyor|dilemiyor|demiyor)\w*[a-z ]{0,10}|soz\w* kes(iyor|me)\w*[a-z ]{0,10}|yemekte konus\w*
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|\besim|patron
kaynak: AAP; genel bilgi
Mızmız sesle istenince yüzünüzü yumuşak tutup normal sesiyle yeniden istemesini söyleyin, söyleyince hemen ilgilenin; mızmızken vermek alışkanlığı güçlendirir. Açlık ve yorgunluğu önce giderin. Emir verirse doğru cümleyi siz söyleyip yinelemesini bekleyin. Teşekkür ve özür zorlamayla değil örnekle öğrenilir: siz ona ve başkalarına söyleyin; özür yerine önce onarmasını isteyin, buz getirmek ya da yeniden yapmak gibi. Sözünüzü kesiyorsa elini
kolunuza koyma işareti öğretin, siz de elini tutup "duydum" deyin, bir dakikada ona dönün. Bu beceriler 4–6 yaşta oturur. Kendi "lütfen"lerinizi eksik etmeyin.

## tek-basina-oynamama
anahtar: (tek|kendi) bas\w* (hic )?oyna\w*[a-z ]{0,10}|(hep|surekli)[a-z ]{0,10}(benimle|bizimle) oyna\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe
kaynak: AAP; genel bilgi
Küçük çocuğun tek başına oynamak istememesi olağandır; bu öğrenilen bir beceridir, süresi yavaş uzar: 2 yaşta 5, 3–4 yaşta 10–15 dakika olağandır. Önce 10 dakika birlikte oynayın, sonra yakınında bir işe geçip söz verdiğiniz sürede dönün; süreyi her gün biraz uzatın. Az sayıda, açık uçlu oyuncak bırakın: blok, hamur, hayvan figürü, mutfak kapları. Yaptığını bozmayın ve
sürekli yönlendirmeyin. Aç, uykulu ya da ekrandan yeni ayrılmışken beklemeyin. Kendi başına oynadığında bunu fark edip söyleyin. Sizinleyken de oyuna ve insanlara ilgi göstermiyorsa çocuk doktoruna danışın.

## parktan-ayrilma
anahtar: park\w*[a-z ]{0,10}(gelmi|ayrilm|cikm|gitmek istem|donm)\w*[a-z ]{0,10}|eve (gelmek|donmek) istem\w*[a-z ]{0,10}|gecis\w* zor\w*
baglam: cocu|oglu|kizi|yas|park
haric: hamile|gebe|\besim|kocam|otopark
kaynak: AAP; genel bilgi
Eğlenceli bir şeyi bırakmak küçük çocuk için gerçekten zordur. Gitmeden kaç kez kayacağınızı konuşun, 10 ve 2 dakika kala haber verin, son hareketi o seçsin: "Son kayma mı, son sallanma mı?" Sonra tartışmaya girmeden yürüyün. Duygusunu söyleyin, kararınızı değiştirmeyin: kalmak istediğini anladığınızı ama yemek zamanı olduğunu belirtin. Evde onu bekleyen küçük bir işi hatırlatın, yolda taş sayma oyunu yapın. Ağlarsa kucaklayıp sakince götürün; "seni burada
bırakırım" demek terk edilme korkusu yaratır, yola koşmaya da yol açar. Kolay geldiğinde fark edip teşekkür edin. Aç ve yorgun saate bırakmayın.

## kemer-takmama
anahtar: (kemer|oto koltu)\w*[a-z ]{0,15}(takmiyor|istemiyor|cozuyor|cikariyor|oturmuyor|reddediyor)\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas|bebe|araba
haric: hamile|gebe|\besim|kocam
uyari: Yolda kemerini çözerse güvenli yerde sağa çekip durun, yeniden bağlamadan sürmeyin; çocuğu kucağa almayın.
kaynak: AAP
Kemer tartışılmaz tek kuraldır: herkes takmadan araba yürümez, siz de takın. Kızmadan, kısa söyleyin ve bekleyin. Bağlamadan önce haber verin, tokayı o kapatsın, yalnız arabada verilen bir oyuncak ya da şarkı olsun. Yolda çözerse güvenli bir yerde sağa çekip durun, yeniden bağlayıp öyle sürün; kucağa almak ve oturmasına izin vermek asla olmaz. Kemerin acıtıp acıtmadığına, montunun kalın olup olmadığına, koltuğun küçülüp küçülmediğine bakın: kayış köprücük kemiğinde bir parmak
boşlukla durur, göğüs tokası koltuk altı hizasındadır. Uzun yolda en geç iki saatte bir mola verin. Taktığı her yolculukta övün.

## sakarlik-ve-hareket-becerisi
anahtar: \bsakar\w*[a-z ]{0,20}|surekli dus(uyor|er)\w*[a-z ]{0,10}|(ziplaya|topu tuta|makas\w* kullana|yapboz\w* yapa|merdiven\w* cika)m\w*[a-z ]{0,15}|boyama\w*[a-z ]{0,10}tasir\w*[a-z ]{0,10}|yasitlarindan (geri|geride)\w*
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|bas\w* carp
uyari: Kazandığı bir beceriyi yitiren, birden dengesi bozulan ya da sabahları kusan çocuk aynı gün doktora götürülmelidir.
kaynak: CDC; AAP
Okul öncesinde sık takılmak ve eşya devirmek çoğunlukla olağandır, beceriler yaşla oturur. Çoğu çocuk 2,5–3 yaşta iki ayakla zıplar, 3 yaşta basit yapboz yapar, 4 yaşta büyük topu çoğu kez yakalar ve küt uçlu makasla kesmeye başlar, 5 yaşta tek ayakta zıplar. Çizginin dışına taşmak 5–6 yaşa kadar olağandır. Hamur, park, top ve boncuk dizme beceriyi geliştirir; onun yerine yapmayın, acele ettirmeyin. Ayakkabısı, gözü ve ayak basışına baktırın. 3 yaşta yerinde zıplayamıyor, merdiveni desteksiz çıkamıyor, yaşıtlarından belirgin çok düşüyor, düğme ve kaşıkta çok
zorlanıyorsa çocuk doktoru değerlendirsin; fizyoterapi ve ergoterapi işe yarar.

## bebegi-sikan-kardes
anahtar: (kardes|bebe)\w*[a-z ]{0,20}(sikiyor|sikistir|cok sik|isirdi|cimdik|itti)\w*[a-z ]{0,15}|(cocu|oglu|kizi)\w*[a-z ]{0,10}kardesin\w* (isir|vur|it|cimdik)\w*[a-z ]{0,10}
baglam: kardes|abla|agabey|abi|cocugum bebe|oglum bebe|kizim bebe
haric: hamile|gebe|gaz sik
kaynak: AAP
Küçük çocuk sevgisini ayarlayamaz, sıkması ve ısırması kötülükten değildir; yine de bebekle bir an bile yalnız bırakılmaz. Araya girip elini yumuşakça tutun, nasıl dokunacağını gösterin: ayağını okşamak, elinin tersiyle sevmek, şarkı söylemek. Bebeği ancak koltukta oturup siz desteklerken kucağına verin. Yumuşak dokunduğunda hemen övün; "ona dokunma" diye sürekli uyarmak öfkeyi artırır. Isırdıysa önce bebeğe bakın, yarayı yıkayın, sonra kısa ve kararlı konuşun. Gücünü atacağı
minder ve oyun verin, her gün onunla baş başa kalın. Deri delindiyse, bebek başından darbe aldıysa ya da durmadan ağlıyorsa doktora gidin.

## olumlu-disiplin
anahtar: olumlu disiplin\w*[a-z ]{0,15}|pozitif disiplin\w*[a-z ]{0,15}|disiplin\w*[a-z ]{0,20}|helikopter\w*[a-z ]{0,15}|(simart|cok koru)\w*[a-z ]{0,15}(muyum|korku|ebeveyn)?\w*
baglam: cocu|oglu|kizi|yas|disiplin|helikopter|ebeveyn
haric: butce|sorusturma|hamile|gebe|is yeri|okul disiplin kurul
kaynak: AAP
Olumlu disiplin izin vermek değil, sevgiyle sınır koymaktır. Dört adımı vardır: iyi davranışı gördüğünüz an söyleyerek övün, az sayıda açık kural koyun, tehlikesiz küçük yaramazlığı görmezden gelin, sonucu davranışla bağlayın: suyu döken siler, fırlatılan oyuncak kaldırılır. Vurmak ve aşağılamak korkutur, öğretmez. Kızgınken bir dakika uzaklaşıp yeniden başlayın. Aşırı koruyan (helikopter) ebeveyn çocuğun deneme ve hata yapma fırsatını azaltır: yaşına uygun işi kendisi
yapsın, küçük düş kırıklığını hemen çözmeyin, yanında olun. Eşinizle aynı kuralda anlaşın. Sevmek ve kucaklamak şımartmaz. Baş edemiyorsanız ebeveyn destek programı isteyin.

## bagirma-pismanligi
anahtar: (cocu|oglu|kizi)\w*[a-z ]{0,20}(bagir)(iyorum|dim|maktan)\w*[a-z ]{0,20}|bagirdigim icin\w*|soz ver\w*[a-z ]{0,10}tutma\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|\besim|kocam
kaynak: AAP
Her ebeveyn bazen bağırır; ilişkiyi belirleyen sonrasında onarmanızdır. Sakinleşince yanına gidin, göz hizasına inin, çocuğa bağırmanızın onun suçu olmadığını ve üzgün olduğunuzu söyleyin; "ama sen de" diye eklemeyin, sonra bir dahaki sefere ne yapacağınızı anlatın. Tetikleyicinizi tanıyın: açlık, gecikme, uykusuzluk. Sesiniz yükselince durup üç uzun nefes verin, güvenliyse yan odaya geçin, fısıldayarak konuşmayı deneyin. Tutamayacağınız sözü vermeyin, tutamadıysanız
nedenini söyleyip yeni bir zaman verin. Her gün bağırıyor, vurmaktan korkuyor ya da sonra saatlerce ağlıyorsanız tükenmiş ya da depresyonda olabilirsiniz, doktorunuza anlatın.

## iki-evde-yasamak
anahtar: iki ev\w*[a-z ]{0,20}|(bosan|ayril)\w*[a-z, ]{0,35}(babasinda|annesinde|gorus|kalma|baba\w* git|hafta sonu|duzen)\w*[a-z ]{0,10}|baba\w* (gorus|gitmek istem)\w*[a-z ]{0,15}
baglam: cocu|oglu|kizi|yas|bebe
haric: hamile|gebe|dava|nafaka|velayet|avukat
kaynak: Raising Children Network; Zero to Three
Çocuğu en çok ayrılık değil, süren kavga yıpratır. Yemek, uyku ve ekran kurallarını iki evde benzer tutun; her evde yatağı, diş fırçası, birkaç giysisi olsun, sevdiği oyuncak onunla gidip gelsin. Resimli takvimde nerede kalacağını gösterin. Teslimi kısa ve sakin yapın, tartışmayı mesajla ve çocuk yokken yürütün. Ona haber taşıtmayın, öteki evi sorgulamayın, öbür ebeveyni kötülemeyin. Küçük çocukta görüşmeler sık ve kısa olursa daha iyidir. Dönünce huysuzluk bir iki gün olağandır.
Gitmek istemiyorsa nedenini sakin dinleyin. Korku, yara izi ya da şiddet anlatımı varsa göndermeden ALO 183'ü arayın. Hukuki konuları avukata sorun.

## farkliliklari-ve-inanci-anlatmak
anahtar: (engelli|farkli|down)\w*[a-z ]{0,20}(nasil anlat|soru|gosteri|dik dik)\w*[a-z ]{0,10}|farklilik\w*[a-z ]{0,20}|\bdua\b[a-z ]{0,20}|cevre bilinci\w*|(bayram|el op)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|kac gun|ne zaman bayram|mesaj
kaynak: AAP; genel bilgi
Çocuk tekerlekli sandalyedeki birini işaret edip yüksek sesle sorabilir; susturmak ayıp bir şey olduğunu düşündürür. Kısa ve doğal söyleyin: bacakları yürümesine yardım etmediği için sandalye kullandığını, onun da oynamayı sevdiğini anlatın, selam vermesini gösterin. Ortak yönleri konuşun, farklı çocukların olduğu kitaplar okuyun. İnanç, dua ve bayram gelenekleri de korkutarak değil, birlikte yaparak öğrenilir; yakarışını ve sorularını hoş karşılayın. El öpmek ve sarılmak istemiyorsa zorlamayın, el
sallayabilir. Doğa sevgisi için birlikte bitki dikin, musluğu kapatın, çöpü ayırın. Bilmediğinizde birlikte araştıracağınızı söyleyin.

## cocukla-otel-ve-kamp
anahtar: \b(otel|yazlik|tatil evi|kamp|cadir|gezi)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|yas|bebe|aylik
haric: hamile|gebe|rezervasyon|fiyat|\boner(ir|in)?\b
kaynak: AAP; CDC
Otele girince odayı çocuğun göz hizasından gezin: balkon kapısını kilitleyin, sandalyeyi korkuluktan uzaklaştırın, minibar, ısıtıcı, ilaç ve çöpü kaldırın, prizleri kapatın, sıcak suyu deneyin. Havuza açılan kapı kilitli olsun, su kenarında nöbetçi yetişkin belirleyin. Bebek yatağının kendi döşeğiyle sağlam kurulduğuna bakın. Kampta gece ısı düşer, kat kat giydirin ama uyku tulumunda başı kapanmasın; ateşin çevresine sınır çizin, çadırda ocak ve mangal yakmayın, karbonmonoksit öldürür. İçme
suyunu şişeden verin, kene için gün sonunda kulak arkası, ense ve kasığa bakın. Yanınıza ilaçları, güneş kremini ve en yakın hastanenin adresini alın.

## kendi-kendine-konusma-ve-tek-konu
anahtar: kendi kendine konus\w*[a-z ]{0,10}|ayni soru\w*[a-z ]{0,10}|(dinozor|araba|tren|uzay)\w* (takinti|duskun|tutku)\w*
baglam: cocu|oglu|kizi|yas
haric: hamile|gebe|\besim
kaynak: genel bilgi
Oyunda kendi kendine yüksek sesle konuşmak 3–7 yaşta olağandır; çocuk düşüncesini böyle düzenler, hastalık değildir, susturmayın. Aynı soruyu yinelemesi güven aramak ya da yanıtı pekiştirmek içindir: kısa yanıtlayın, sonra yanıtı ondan isteyin. Dinozor, araba ya da uzay gibi tek konuya düşkünlük de sıktır ve öğrenmeyi besler; o konunun kitabını okuyun,
sayı saymayı ve resim yapmayı onunla çalışın. Başkalarıyla hiç ilgilenmiyor, konuşması yalnız ezberlediği sözlerden oluşuyor, kazandığı sözcükleri yitiriyor ya da korkutucu sesler duyduğunu söylüyorsa çocuk doktoruna danışın.

## gebelik-haftasi-4-7
anahtar: (?<![\d.,–-])(7|6|5|4|3|2|1)\.? ?hafta\w*[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*((gebeligin|hamileligin|su an) )?(?<![\d.,–-])(7|6|5|4|3|2|1)\.? ?hafta\w*[ ,]*(hamilelik|gebelik)?\W*$
anahtar: (gebeli[kg]|hamileli[kg])\w* (?<![\d.,–-])(7|6|5|4|3|2|1)\.? ?hafta\w*[a-z ]{0,20}
anahtar: (gebeli[kg]|hamileli[kg])\w* (\b1\.?|birinci|ilk) ay\w*[a-z ]{0,20}|(?<![\d.,])\b(1|bir) aylik (hamile|gebe)\w*[ ,]*((neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}|\W*$)
anahtar: (gebeli[kg]|hamileli[kg])\w* (\b2\.?|ikinci) ay\w*[a-z ]{0,20}|(?<![\d.,])\b(2|iki) aylik (hamile|gebe)\w*[ ,]*((neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}|\W*$)
haric: haftalik bebegim|dogdu|dogum\w* sonra|lohusa|kanama|sezaryen|ates|\basi|uyku|haftalik (bebe|oglu|kizi)
kaynak: NHS
4–7. haftalarda bebek çok küçüktür: 4. haftada haşhaş tanesi, 5–6. haftada mercimek, 7. haftada yaklaşık 1 santim. Adet gecikir, test pozitifleşir; beyni ve omuriliği hızla oluşur, kalbi 6. hafta civarında atmaya başlar, ultrasonda çoğunlukla 6–7. haftada görülür. Sizde yorgunluk, göğüs duyarlılığı, sık idrar, kokulara duyarlılık ve bulantı başlayabilir; hiç belirti olmaması da olağandır.
Folik asit alın, sigara ve alkolü bırakın, kullandığınız ilaçları doktora sorun, ilk kontrol için randevu alın. Tek yanlı şiddetli karın ağrısı, omuz ağrısı, bayılma ya da kanama olursa hemen başvurun.

## gebelik-haftasi-8-11
anahtar: (?<![\d.,–-])(11|10|9|8)\.? ?hafta\w*[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*((gebeligin|hamileligin|su an) )?(?<![\d.,–-])(11|10|9|8)\.? ?hafta\w*[ ,]*(hamilelik|gebelik)?\W*$
anahtar: (gebeli[kg]|hamileli[kg])\w* (?<![\d.,–-])(11|10|9|8)\.? ?hafta\w*[a-z ]{0,20}
anahtar: (gebeli[kg]|hamileli[kg])\w* (\b3\.?|ucuncu) ay\w*[a-z ]{0,20}|(?<![\d.,])\b(3|uc) aylik (hamile|gebe)\w*[ ,]*((neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}|\W*$)
haric: haftalik bebegim|dogdu|dogum\w* sonra|lohusa|kanama|sezaryen|ates|\basi|uyku|haftalik (bebe|oglu|kizi)
kaynak: NHS
8. haftada bebek yaklaşık 1,6 santimdir (ahududu kadar), 11. haftada 4 santime ulaşır. Kolları, bacakları, yüzü ve bütün ana organları oluşur, parmakları ayrılır; kıpırdar ama hissedilmez. Bulantı ve yorgunluk çoğunlukla 9. hafta civarında en yoğundur, ruh hali dalgalanabilir. Az ve sık yiyin, su için, dinlenin. İlk kontrolde kan ve idrar tahlili, kan grubu,
tansiyon ve ultrason yapılır. 11–14. haftada yapılan ikili test ve ense kalınlığı ölçümü için şimdiden randevu alın. İçtiğinizi tutamıyorsanız, kanama ya da şiddetli ağrı varsa hemen başvurun.

## gebelik-haftasi-12-15
anahtar: (?<![\d.,–-])(15|14|13|12)\.? ?hafta\w*[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*((gebeligin|hamileligin|su an) )?(?<![\d.,–-])(15|14|13|12)\.? ?hafta\w*[ ,]*(hamilelik|gebelik)?\W*$
anahtar: (gebeli[kg]|hamileli[kg])\w* (?<![\d.,–-])(15|14|13|12)\.? ?hafta\w*[a-z ]{0,20}
anahtar: (gebeli[kg]|hamileli[kg])\w* (\b4\.?|dorduncu) ay\w*[a-z ]{0,20}|(?<![\d.,])\b(4|dort) aylik (hamile|gebe)\w*[ ,]*((neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}|\W*$)
haric: haftalik bebegim|dogdu|dogum\w* sonra|lohusa|kanama|sezaryen|ates|\basi|uyku|haftalik (bebe|oglu|kizi)
kaynak: NHS
12. haftada bebek 5–6 santimdir (erik kadar), organları yerindedir ve bundan sonra büyüyüp olgunlaşır; 13. haftada 7 santimi geçer. Düşük riski belirgin azalır. Bulantı çoğunlukla hafifler, gücünüz artar, karın belirmeye başlar; ani kalkınca baş dönebilir. 11–14. haftada ikili test ve ense ölçümü yapılır. Diş kontrolüne gidin, hafif egzersize başlayın, demir ve D vitamini desteğini doktorunuza sorun.
Bol giysi ve destekli sütyen rahattır. Kanama, ateş, idrarda yanma ya da şiddetli karın ağrısı olursa beklemeyin.

## gebelik-haftasi-16-19
anahtar: (?<![\d.,–-])(19|18|17|16)\.? ?hafta\w*[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*((gebeligin|hamileligin|su an) )?(?<![\d.,–-])(19|18|17|16)\.? ?hafta\w*[ ,]*(hamilelik|gebelik)?\W*$
anahtar: (gebeli[kg]|hamileli[kg])\w* (?<![\d.,–-])(19|18|17|16)\.? ?hafta\w*[a-z ]{0,20}
anahtar: (gebeli[kg]|hamileli[kg])\w* (\b5\.?|besinci) ay\w*[a-z ]{0,20}|(?<![\d.,])\b(5|bes) aylik (hamile|gebe)\w*[ ,]*((neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}|\W*$)
haric: haftalik bebegim|dogdu|dogum\w* sonra|lohusa|kanama|sezaryen|ates|\basi|uyku
kaynak: NHS; ACOG
16. haftada bebek yaklaşık 11–12 santimdir (avokado kadar); yüzünü buruşturur, parmak izleri oluşur, işitmesi gelişmeye başlar. Kıpırtısını ilk gebelikte çoğunlukla 18–22, sonrakilerde 16–18. haftada hissedersiniz: kabarcık ya da kanat çırpması gibidir. Karnın yanlarında kısa süreli batma, burun tıkanıklığı ve bel ağrısı olabilir. Dörtlü test 16–20. haftada istenebilir, ayrıntılı ultrason 18–22. hafta için
planlanır. Yan yatmaya alışın, yürüyün, su için. Düzenli kasılma, kanama ya da su gibi akıntı olursa hemen başvurun.

## gebelik-haftasi-20-23
anahtar: (?<![\d.,–-])(23|22|21|20)\.? ?hafta\w*[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*((gebeligin|hamileligin|su an) )?(?<![\d.,–-])(23|22|21|20)\.? ?hafta\w*[ ,]*(hamilelik|gebelik)?\W*$
anahtar: (gebeli[kg]|hamileli[kg])\w* (?<![\d.,–-])(23|22|21|20)\.? ?hafta\w*[a-z ]{0,20}
anahtar: (gebeli[kg]|hamileli[kg])\w* (\b6\.?|altinci) ay\w*[a-z ]{0,20}|(?<![\d.,])\b(6|alti) aylik (hamile|gebe)\w*[ ,]*((neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}|\W*$)
haric: haftalik bebegim|dogdu|dogum\w* sonra|lohusa|kanama|sezaryen|ates|\basi|uyku
kaynak: NHS
Yolun yarısındasınız. 20. haftada bebek baştan topuğa yaklaşık 25 santimdir; uyur, uyanır, yutar, sesleri duymaya başlar. Hareketleri giderek belirginleşir, eşiniz de elini koyunca hissedebilir. Ayrıntılı ultrason 18–22. haftada yapılır, organlar tek tek incelenir. Mide yanması, bacak krampı, göbeğin dışarı çıkması ve ciltte koyu çizgi olağandır. Boğmaca ve tetanos aşılarını doktorunuza sorun,
doğuma hazırlık kursuna yazılın. 24. haftaya kadar hiç hareket hissetmezseniz, kanama ya da düzenli ağrı olursa başvurun.

## gebelik-haftasi-24-27
anahtar: (?<![\d.,–-])(27|26|25|24)\.? ?hafta\w*[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*((gebeligin|hamileligin|su an) )?(?<![\d.,–-])(27|26|25|24)\.? ?hafta\w*[ ,]*(hamilelik|gebelik)?\W*$
anahtar: (gebeli[kg]|hamileli[kg])\w* (?<![\d.,–-])(27|26|25|24)\.? ?hafta\w*[a-z ]{0,20}
anahtar: (gebeli[kg]|hamileli[kg])\w* (\b7\.?|yedinci) ay\w*[a-z ]{0,20}|(?<![\d.,])\b(7|yedi) aylik (hamile|gebe)\w*[ ,]*((neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}|\W*$)
haric: haftalik bebegim|dogdu|dogum\w* sonra|lohusa|kanama|sezaryen|ates|\basi|uyku
kaynak: NHS
24–27. haftalar altıncı ayın sonu ile yedinci aydır. 24. haftada bebek yaklaşık 30 santim ve yarım kilodan biraz fazladır; akciğerleri olgunlaşmaya başlar, sesinize tepki verir, 26–27. haftada gözlerini açar. Hareketleri artık düzenli olarak hissedersiniz. Gebelik şekeri testi 24–28. haftalarda yapılır, kansızlığa yeniden bakılır; kan uyuşmazlığı varsa 28. hafta iğnesi planlanır. Bel ağrısı, şişkinlik, kabızlık ve ara sıra gelip geçen yalancı sancılar olabilir. Uzun ayakta kalmayın, yan
yatın. Şiddetli baş ağrısı, görme bozukluğu, yüz ve ellerde ani şişme ya da saatte dörtten çok kasılma olursa hemen gidin.

## gebelik-haftasi-28-31
anahtar: (?<![\d.,–-])(31|30|29|28)\.? ?hafta\w*[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*((gebeligin|hamileligin|su an) )?(?<![\d.,–-])(31|30|29|28)\.? ?hafta\w*[ ,]*(hamilelik|gebelik)?\W*$
anahtar: (gebeli[kg]|hamileli[kg])\w* (?<![\d.,–-])(31|30|29|28)\.? ?hafta\w*[a-z ]{0,20}
anahtar: (gebeli[kg]|hamileli[kg])\w* (\b8\.?|sekizinci) ay\w*[a-z ]{0,20}|(?<![\d.,])\b(8|sekiz) aylik (hamile|gebe)\w*[ ,]*((neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}|\W*$)
haric: haftalik bebegim|dogdu|dogum\w* sonra|lohusa|kanama|sezaryen|ates|\basi|uyku
kaynak: NHS
28. haftada bebek yaklaşık 37 santim ve 1 kilodur; yağ biriktirir, uyku düzeni oluşur, gözlerini açıp kapatır. Artık kendi hareket düzenini tanıyın: azalırsa ertesi günü beklemeden hastaneye gidin. Bu haftadan sonra yan yatarak uyuyun. Kontrolde tansiyon, idrar, rahim ölçümü yapılır; kan uyuşmazlığında iğne uygulanır. Nefes darlığı, mide yanması, uykusuzluk ve sık idrar artar. Doğum korkusu ve soruları ebenizle konuşun, oto koltuğu ve
beşik gibi ihtiyaçları alın. Kanama, su gelmesi, düzenli kasılma, şiddetli baş ağrısı ya da görme bozukluğu acildir.

## gebelik-haftasi-32-35
anahtar: (?<![\d.,–-])(35|34|33|32)\.? ?hafta\w*[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*((gebeligin|hamileligin|su an) )?(?<![\d.,–-])(35|34|33|32)\.? ?hafta\w*[ ,]*(hamilelik|gebelik)?\W*$
anahtar: (gebeli[kg]|hamileli[kg])\w* (?<![\d.,–-])(35|34|33|32)\.? ?hafta\w*[a-z ]{0,20}
haric: haftalik bebegim|dogdu|dogum\w* sonra|lohusa|kanama|sezaryen|ates|\basi|uyku
kaynak: NHS
32. haftada bebek yaklaşık 42 santim ve 1,7–2 kilodur; biçimi tamdır, kilo alır ve akciğerleri olgunlaşır. Çoğu bebek 36. haftaya kadar başını aşağı çevirir. Hareketinin biçimi değişebilir ama sayısı azalmamalıdır. Hastane çantasını, yol planını, doğumda yanınızda kimin olacağını ve evdeki çocuğa kimin bakacağını hazırlayın. Yalancı sancı, bel ve leğen ağrısı, ayak şişliği olağandır; ayaklarınızı yükseltin, yüzün, dinlenin. 37. haftadan önce düzenli sancı, su
gelmesi, kanama ya da bel ağrısıyla baskı hissi olursa hemen hastaneye gidin.

## gebelik-haftasi-36-38
anahtar: (?<![\d.,–-])(38|37|36)\.? ?hafta\w*[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*((gebeligin|hamileligin|su an) )?(?<![\d.,–-])(38|37|36)\.? ?hafta\w*[ ,]*(hamilelik|gebelik)?\W*$
anahtar: (gebeli[kg]|hamileli[kg])\w* (?<![\d.,–-])(38|37|36)\.? ?hafta\w*[a-z ]{0,20}
anahtar: (gebeli[kg]|hamileli[kg])\w* (\b9\.?|dokuzuncu) ay\w*[a-z ]{0,20}|(?<![\d.,])\b(9|dokuz) aylik (hamile|gebe)\w*[ ,]*((neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}|\W*$)
haric: haftalik bebegim|dogdu|dogum\w* sonra|lohusa|kanama|sezaryen|ates|\basi|uyku
kaynak: NHS
36. haftada bebek yaklaşık 47 santim ve 2,6 kilodur, 37. haftadan sonra doğum zamanında sayılır. Başı leğene inerse nefes almak kolaylaşır, baskı ve sık idrar artar. Bebeğin duruşuna bakılır; ters duruyorsa döndürme ya da sezaryen konuşulur. Kontroller sıklaşır. Çantanız kapının yanında olsun, telefonunuz şarjlı kalsın. Nişan gelmesi, düzensiz sertleşme ve akıntının artması olağandır. Sancılar 5 dakikada bir, 1 dakika sürüyor ve bu bir saattir
devam ediyorsa, suyunuz geldiyse, kanama varsa ya da bebek az oynuyorsa hastaneye gidin.

## gebelik-haftasi-39-42
anahtar: (?<![\d.,–-])(42|41|40|39)\.? ?hafta\w*[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*((gebeligin|hamileligin|su an) )?(?<![\d.,–-])(42|41|40|39)\.? ?hafta\w*[ ,]*(hamilelik|gebelik)?\W*$
anahtar: (gebeli[kg]|hamileli[kg])\w* (?<![\d.,–-])(42|41|40|39)\.? ?hafta\w*[a-z ]{0,20}
haric: haftalik bebegim|dogdu|dogum\w* sonra|lohusa|kanama|sezaryen|ates|\basi|uyku
kaynak: NHS
40. haftada bebek ortalama 50 santim ve 3–3,5 kilodur; bebeklerin pek azı tam gününde doğar, 42. haftaya kadar beklenebilir. Bebeğin kalp atışı ve suyu sık izlenir; 41. haftadan sonra doğumun başlatılması konuşulur. Dinlenin, kısa yürüyün, az ve sık yiyin, yalnız kalmayın. Hareketler doğum yaklaşınca azalmaz: azalırsa hemen gidin. Sancılar 5 dakikada bir geliyorsa, su geldiyse ya da kanama varsa yola çıkın; suyun yeşil ya da kahverengi olması acildir.
Hint yağı ve bitkisel karışım kullanmayın. Beklemenin sıkıntılı olması çok doğaldır.

## ilk-uc-ay
anahtar: (ilk|1\.?|birinci) (uc|3) ay\w*[a-z ]{0,25}|(ilk|birinci|1\.?) (trimester|donem)\w*[a-z ]{0,20}
baglam: gebe|hamile|trimester|dikkat et
haric: bebe[kg]im|dogumdan sonra|lohusa|aylik bebe
kaynak: NHS; Sağlık Bakanlığı
Gebeliğin ilk üç ayında bebeğin organları oluşur. Yapılacaklar: 12. haftanın sonuna kadar folik asit, ilk 14 hafta içinde ilk kontrol, kan ve idrar tahlilleri, 11–14. haftada ikili test. Sigara, alkol, çiğ et ve pastörize olmayan süt bırakılır, kafein azaltılır; sürekli kullandığınız ilacı kesmeden doktora sorun, röntgen çekilecekse gebe olduğunuzu söyleyin. Bulantı ve yorgunluk olağandır, dinlenin. Sorunsuz gebelikte çalışmak, yürümek ve cinsel ilişki
serbesttir. Kanama, şiddetli karın ağrısı, 38 derece ve üzeri ateş ya da içtiğini tutamama olursa beklemeden başvurun.

## ikinci-uc-ay
anahtar: (ikinci|2\.?|orta) (uc ay|3 ay|trimester|donem)\w*[a-z ]{0,20}
baglam: gebe|hamile|trimester
kaynak: NHS; Sağlık Bakanlığı
İkinci üç ay (13–27. haftalar) çoğu kadının en rahat dönemidir: bulantı azalır, karın büyür, 16–22. haftalarda bebeğin hareketi hissedilir. Yapılacaklar: 18–22. haftada ayrıntılı ultrason, 24–28. haftada şeker testi, demir ve D vitamini desteği, tetanos ve boğmaca aşısı için doktora danışma, diş kontrolü. Yolculuk için en uygun zamandır. Haftanın çoğu günü yarım saat yürüyün ya da yüzün. Mide yanması, kramp, varis ve bel ağrısı başlayabilir.
Kanama, su gelmesi, düzenli kasılma, şiddetli baş ağrısı ya da görme bozukluğunda hemen gidin.

## son-uc-ay
anahtar: (son|ucuncu|3\.?) (uc|3) ay\w*[a-z ]{0,25}|(son|ucuncu|3\.?) (trimester|donem)\w*[a-z ]{0,20}|son (ay|hafta)\w*[a-z ]{0,20}(belirti|dikkat|neler|ne yap)\w*
baglam: gebe|hamile|trimester|dogum|dikkat et
kaynak: NHS; Sağlık Bakanlığı
Son üç ayda (28. haftadan sonra) kontroller sıklaşır, tansiyon ve idrar her seferinde ölçülür. Her gün bebeğin hareket düzenini izleyin, yan yatın, uzun ayakta kalmayın. Yapılacaklar: doğum tercihlerini doktorla konuşmak, emzirmeyi ve doğumun başlama işaretlerini öğrenmek, 35. haftaya kadar hastane çantasını, oto koltuğunu ve yol planını hazırlamak. Sık idrar, uykusuzluk, ayak şişliği ve düzensiz sertleşme olağandır. Şiddetli baş ağrısı, görme bozukluğu, yüzde
şişme, kanama, su gelmesi, ateş ya da az oynayan bebek acildir, hemen hastaneye gidin.

## gebelik-haftasi-hesaplama
anahtar: (kac|kacinci) hafta\w*[a-z ]{0,20}(hesap|oldugu|bilir|anla|hamile\w* nasil)\w*[a-z ]{0,10}|(dogum tarih|dogum gun)\w*[a-z ]{0,15}hesap\w*[a-z ]{0,10}|gebelik hesapla\w*|son adet tarih\w*[a-z ]{0,20}
kaynak: ACOG
Gebelik haftası döllenmeden değil, son adetinizin ilk gününden başlayarak sayılır; bu yüzden testin pozitif çıktığı gün çoğunlukla 4–5 haftalıksınızdır. Tahmini doğum günü için son adetin ilk gününe 280 gün eklenir: kısaca 7 gün ekleyip 3 ay geri gidin. Adetleriniz düzensizse, tarihi bilmiyorsanız ya da emzirirken gebe kaldıysanız en doğru sonucu ilk üç ayda yapılan ultrason verir ve tarih buna göre düzeltilir. Tüp bebekte transfer günü esas alınır. Bu tarih
kesin değildir, bebeklerin çok azı o gün doğar. Haftanızı uygulamadaki profile yazarsanız cevaplar ona göre verilir.

## bebek-haftasindan-farkli
anahtar: (bir|iki|uc|1|2|3|4) hafta\w* (geride|geri|kucuk|ileride|ileri|buyuk)\w*[a-z ]{0,15}|haftasindan (buyuk|ileri|geri)\w*[a-z ]{0,10}
baglam: gebe|hamile|bebe|hafta
kaynak: NHS
İlk üç ayda bebeğin adet tarihine göre küçük çıkması çoğunlukla geç yumurtlamadandır; haftanız ultrasona göre düzeltilir, bebek 1–2 hafta sonraki ölçümde beklendiği gibi büyüyorsa sorun yoktur. Bu düzeltme bir kez yapılır, sonra değiştirilmez. Son aylarda bir iki haftalık fark ise ölçüm yanılmasından ya da bebeğin yapısından olabilir: tek ölçüm yetmez, 2–3 hafta sonra yinelenir, kordon kan akımı ve suyu ölçülür. Büyük çıkarsa gebelik şekerine
bakılır. Doktorunuza farkın hangi ölçüde olduğunu ve ne zaman yineleneceğini sorun. Bebeğin hareketleri azalırsa beklemeden gidin.

## belirti-olmamasi-ve-gecmesi
anahtar: (hic )?belirti\w*[a-z ]{0,12}(yok|gecti|kayboldu|azaldi|bitti)\w*[a-z ]{0,10}|(bulanti|gogus)\w*[a-z ]{0,15}(birden )?(gecti|kesildi|bitti|kayboldu)\w*[a-z ]{0,10}
baglam: gebe|hamile|bulanti
haric: erken dogum|ates
kaynak: Miscarriage Association; NHS
Belirtisiz gebelik olağandır; bulantısı hiç olmayan kadınlar da sağlıklı bebek doğurur. Belirtiler gün gün artıp azalabilir, çoğunlukla 9. haftadan sonra hafifler ve 12–16. haftada kaybolur. Bulantının ya da göğüs duyarlılığının birden geçmesi tek başına düşük belirtisi değildir. Yine de içiniz rahat değilse doktorunuzu arayıp ultrasonda kalp atışına baktırabilirsiniz, bu gereksiz bir istek sayılmaz. Asıl uyarıcı olanlar kanama, adet sancısından güçlü karın ağrısı ve
ateştir; bunlarda beklemeyin. 20. haftadan sonra ise belirtilere değil bebeğin hareketlerine bakılır.

## yeni-hamile-ilk-adimlar
anahtar: hamile kaldim\w*[a-z ]{0,20}(ilk|ne yap)\w*[a-z ]{0,15}|(^\W*((gebelik|hamilelik) )?test\w* pozitif|yeni hamile|hamile oldugumu ogren)\w*[a-z ]{0,25}|(doktora|kontrole)\w*[a-z ]{0,10}ilk (ne zaman|gitm)\w*[a-z ]{0,10}|ilk (kontrol|muayene)\w*[a-z ]{0,20}
baglam: gebe|hamile|pozitif|doktora ilk
haric: antibiyotik|ilac|bebe[kg]im
kaynak: Sağlık Bakanlığı; NHS
Tebrikler. İlk iki adım: bu hafta doktordan ya da aile hekiminizden randevu alın ve bugün folik aside başlayın. Sigara ve alkolü bırakın, kullandığınız ilaçları kendiliğinden kesmeden doktora sorun, son adetinizin ilk gününü yazın. 6–8. haftada gidilince kese ve kalp atışı çoğunlukla görülür, ilk 14 hafta içinde mutlaka bir kontrol yapılmalıdır. İlk muayenede hastalıklar, tansiyon, kilo, kan grubu, kan ve idrar tahlili, ultrason yer alır; sorularınızı
yazıp götürün. Diyabet, tansiyon, tiroid, epilepsi ya da önceki dış gebelikte beklemeden haber verin. Kanama ve şiddetli ağrıda hemen gidin.

## gebelikte-vitamin-ve-mineral
anahtar: hangi vitamin\w*[a-z ]{0,20}|(multi)?vitamin\w*[a-z ]{0,15}(al|kullan|ic|gerek)\w*[a-z ]{0,10}|magnezyum\w*[a-z ]{0,20}|kalsiyum\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: \bmg\b|kac tane|\bdoz
kaynak: Sağlık Bakanlığı; DSÖ
Gebelikte herkese önerilen destek azdır: ilk 12 hafta folik asit, dördüncü aydan sonra demir ve 12. haftadan sonra D vitamini; Sağlık Bakanlığı bunları aile hekimliğinden ücretsiz verir. Kalsiyum günde 3 porsiyon süt, yoğurt, peynirle çoğunlukla karşılanır, alamayanlara ve gebelik zehirlenmesi riski olanlara destek verilebilir. Magnezyum bacak krampı için bazen yazılır, ama yararı kesin değildir ve ishal yapabilir. B12 et ve süt yemeyenlerde gerekir. A vitamini
içeren ürünler ve balık karaciğeri yağı kullanılmaz. Demir ile kalsiyumu ayrı saatlerde alın. Birden çok vitamin hapını üst üste kullanmayın, miktarı doktor belirler.

## gebelikte-sac-kesme-ve-tatil
anahtar: sac\w* kes(tir|il|me|sem)\w*[a-z ]{0,15}|tatil\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: tatil gunu|resmi tatil
kaynak: NHS; genel bilgi
Gebelikte saç kestirmek bebeğe hiçbir biçimde zarar vermez, ömrünü ya da aklını etkilemez; bu bir inanıştır. Tatil için en rahat dönem 14–28. haftalardır. Gitmeden doktorunuza sorun, dosyanızın fotoğrafını ve en yakın hastanenin adresini alın. Sıcakta öğle güneşinden kaçının, şapka ve güneş kremi kullanın, bol su için. Denizde ve temiz havuzda yüzebilirsiniz; jakuzi, sauna, su kaydırağı ve dalıştan uzak durun. Yolda iki saatte bir kalkıp yürüyün, kemerinizi
karnın altından takın. Açık büfede bekleyen yemek ve salatadan kaçının. Kanama, kasılma, ateş ya da su gelmesi olursa hemen gidin.

## ultrasonda-ne-gorulur
anahtar: ultrason\w*[a-z ]{0,20}(ne gorul|neler gorul|ne zaman|kac kez|kac kere|kacinci|ne anlas)\w*[a-z ]{0,15}
baglam: gebe|hamile|bebe|hafta|ultrason
haric: cinsiyet|kalca|ayrintili|detayli|boyutlu|zarar
kaynak: ACOG; genel bilgi
İlk ultrasonda (6–8. hafta) kesenin rahimde olduğu, kalp atışı, bebek sayısı ve hafta görülür. 11–14. haftada ense kalınlığı ölçülür, 18–22. haftada organlar ayrıntılı incelenir, cinsiyet çoğunlukla 16. haftadan sonra güvenle söylenir. Son aylarda büyüme, bebeğin duruşu, suyu ve plasentanın yeri izlenir. Sorunsuz gebelikte en az bu birkaç inceleme yeterlidir, her ay yapılması şart değildir; doktorunuz gerekirse artırır. Ultrason ışın içermez. Her hastalığı
gösteremez ve kiloyu yaklaşık tahmin eder. Raporda anlamadığınız sözcüğü internette aramadan önce doktorunuza sorun.

## bebek-1-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((bir|1)\.? ?ay(lik|da|i|in|inda|indaki)?|(1|2|3|4|5|6)\.? ?haftalik(?= bebe))\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((bir|1)\.? ?ay(lik|da|i|in|inda|indaki)?|(1|2|3|4|5|6)\.? ?haftalik(?= bebe))\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((bir|1)\.? ?ay(lik|da|i|in|inda|indaki)?|(1|2|3|4|5|6)\.? ?haftalik(?= bebe))\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC; AAP
İlk ayda bebek günün çoğunu uyuyarak geçirir, 2–3 saatte bir beslenir. Yüzünüze 20–30 santimden bakar, sesinizi ve kokunuzu tanır, yüksek sese irkilir, yüzüstüyken başını kısa süre kaldırıp yana çevirebilir. Elleri çoğunlukla yumruktur, kol bacak hareketleri istemsizdir. İhtiyacı kucak, süt, uyku ve sesinizdir: ten tene tutun, yüz yüze konuşun, uyanıkken kısa süre yüzüstü yatırın. Akşam huysuzluğu bu ay artar. Emmiyor, zor uyanıyor, yüksek sese
hiç tepki vermiyor, çok gevşek ya da kaskatıysa, doğum kilosuna 3 haftada dönmediyse doktora gidin. 38 derece ve üzeri ateş acildir.

## bebek-2-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((iki|2)\.? ?ay(lik|da|i|in|inda|indaki)?|(7|8|9|10)\.? ?haftalik(?= bebe))\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((iki|2)\.? ?ay(lik|da|i|in|inda|indaki)?|(7|8|9|10)\.? ?haftalik(?= bebe))\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((iki|2)\.? ?ay(lik|da|i|in|inda|indaki)?|(7|8|9|10)\.? ?haftalik(?= bebe))\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC
2 aylık bebeklerin çoğu yüzünüze bakar, siz konuşunca ya da gülünce gülümser, ağlama dışında "aa, uu" gibi sesler çıkarır, yüksek sese tepki verir, hareketinizi gözüyle izler, kucağa alınca sakinleşir. Yüzüstüyken başını kaldırır, iki kolunu ve bacağını oynatır, ellerini kısa süre açar. Yüzüne yaklaşıp konuşun, çıkardığı sesi yineleyip yanıtını bekleyin, şarkı söyleyin, günde birkaç kez karın üstü oynatın. Ağlama 6–8. haftada en yoğundur, sonra azalır. İlk
karma aşıları bu ayda yapılır. Yüzünüze hiç bakmıyor, sese irkilmiyor ya da başını hiç kaldırmıyorsa kontrolde söyleyin.

## bebek-3-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((uc|3)\.? ?ay(lik|da|i|in|inda|indaki)?|(11|12|13|14)\.? ?haftalik(?= bebe))\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((uc|3)\.? ?ay(lik|da|i|in|inda|indaki)?|(11|12|13|14)\.? ?haftalik(?= bebe))\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((uc|3)\.? ?ay(lik|da|i|in|inda|indaki)?|(11|12|13|14)\.? ?haftalik(?= bebe))\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC; AAP
3 aylık bebek size bol gülümser, "agu" diye sesler çıkarır, yüzünüzü ve hareketli nesneyi izler. Ellerini inceler, ağzına götürür, eline verileni kısa süre tutar. Yüzüstüyken başını ve göğsünü kaldırır, kucakta başı daha sağlam durur. Gece uykusu uzayabilir, kolik çoğunlukla bu ayda geçer, tükürüğü artar. Kontrast resimler, çıngırak ve ayna gösterin; sesini taklit edin, karın üstü oyunu artırın. Dönmeye başlayabileceği için yatakta ve alt değiştirme masasında yalnız bırakmayın. Hiç
gülümsemiyor, gözüyle izlemiyor, ellerini açmıyor ya da başını kaldıramıyorsa doktora gösterin.

## bebek-4-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((dort|4)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((dort|4)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((dort|4)\.? ?ay(lik|da|i|in|inda|indaki)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC
4 aylık bebeklerin çoğu dikkatinizi çekmek için gülümser, kıkırdar, "oo, aa" diye sohbet eder, sesinize döner. Başını desteksiz tutar, eline verilen oyuncağı kavrar, oyuncağa kolunu sallar, ellerini ağzına götürür, yüzüstüyken dirseklerine dayanır. Bazıları dönmeye başlar. Uykusu bu ayda bozulabilir, geçicidir. Uzanabileceği oyuncaklar koyun, yüzünüzü saklayıp gösterin, birlikte kitaba bakın. Oturtmaya ve yürüteç kullanmaya acele etmeyin, ek gıda için henüz erkendir. Başını tutamıyor, ses çıkarmıyor,
nesneyi ağzına götürmüyor ya da bacaklarını sert zemine bastırınca hiç itmiyorsa doktora gösterin.

## bebek-5-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((bes|5)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((bes|5)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((bes|5)\.? ?ay(lik|da|i|in|inda|indaki)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC; AAP
5 aylık bebek oyuncağa uzanıp iki eliyle tutar, ağzına götürür, bir elinden ötekine geçirmeye çalışır. Yüzüstünden sırtüstüne dönebilir, destekle kısa süre oturur, ayaklarını yakalar. Kahkaha atar, çığlık ve dudak titretme gibi sesler dener, tanıdığını ayırır, adını duyunca bazen döner. Yere battaniye serip serbest bırakın, farklı dokuda güvenli nesneler verin, ne yaptığınızı anlatın. Döndüğü için yüksek yerde bir an bile yalnız kalmamalı. Sofranızı merakla izler ama ek gıdaya 6. ayda
başlanır. Nesneye uzanmıyor, hiç gülmüyor, bir yanını az kullanıyor ya da başı düşüyorsa doktora gösterin.

## bebek-6-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((alti|6)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((alti|6)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((alti|6)\.? ?ay(lik|da|i|in|inda|indaki)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC
6 aylık bebeklerin çoğu tanıdıklarını bilir, güler, sizinle sırayla ses çıkarır, aynaya bakmayı sever. İstediği oyuncağa uzanıp alır, her şeyi ağzına götürür, yüzüstünden sırtüstüne döner, yüzüstüyken kollarını düz uzatıp göğsünü kaldırır, ellerine dayanarak oturur. Ek gıdaya bu ayda başlanır: demirden zengin besinler, bardakla su. Ce-ee oynayın, adını söyleyin, küp ve kaşık verin, yerde bol zaman geçirtin. Priz, kablo ve küçük parçalara karşı evi hazırlayın. Aşıları ve kontrolü yaptırın. Hiç dönmüyor, uzanmıyor, ses
çıkarmıyor, size sevgi göstermiyor ya da çok sert veya gevşekse doktora gösterin.

## bebek-7-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((yedi|7)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((yedi|7)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((yedi|7)\.? ?ay(lik|da|i|in|inda|indaki)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC; AAP
7 aylık bebek desteksiz oturmaya başlar, oturduğu yerden uzanır, oyuncağı bir elinden ötekine geçirir, yere vurup ses çıkarır. "Ba-ba, da-da" gibi heceler söyler, adına döner, sesinizin tonundan kızgınlığı anlar. Karnında sürünebilir ya da kendi çevresinde döner. Yabancıdan çekinmeye başlayabilir. Düşen oyuncağı birlikte arayın, el çırpın, yumuşak pütürlü yemeklere geçin, kaşığı tutmasına izin verin. Minder arasında oturtun, yanından ayrılmayın. İlk dişler çıkabilir, çıkmaması da olağandır. Oturur gibi bile
durmuyor, seslere dönmüyor, iki elini birlikte kullanmıyorsa kontrolü beklemeden gösterin.

## bebek-8-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((sekiz|8)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((sekiz|8)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((sekiz|8)\.? ?ay(lik|da|i|in|inda|indaki)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC; AAP
8 aylık bebek rahat oturur, çoğu sürünür ya da emeklemeye hazırlanır, bazıları tutununca ayakta durur. Küçük şeyleri parmaklarıyla tarayarak alır, nesneleri birbirine vurur, sakladığınız oyuncağı arar. Hece dizileri çıkarır, el uzatıp kucak ister, siz gidince ağlayabilir. Gece yeniden uyanması bu kaygıdan olabilir. Kapaklı kutular, tencere ve top verin, "nerede?" oyunu oynayın, parmak gıdaları deneyin. Merdivene kapı takın, dolapları sabitleyin, yerdeki küçük parçaları toplayın. Oturamıyor, ses çıkarmıyor, adına hiç
bakmıyor ya da bir yanını sürüklüyorsa doktora gösterin.

## bebek-9-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((dokuz|9)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((dokuz|9)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((dokuz|9)\.? ?ay(lik|da|i|in|inda|indaki)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC; Sağlık Bakanlığı
9 aylık bebeklerin çoğu desteksiz oturur, kendi başına oturur duruma gelir, nesneyi elden ele geçirir, yiyeceği parmaklarıyla önüne çeker, iki şeyi birbirine vurur. Adına bakar, "mamama, bababa" der, kucak için kollarını kaldırır, ce-ee'ye güler, yabancıdan çekinir, siz gidince tepki verir, düşen nesneyi arar. Emekleme yaşı değişir, bazıları hiç emeklemez. Birlikte kitap gösterin, el sallayın, güvenli bir alanda tutunup kalkmasına izin verin. Bu ay kansızlık için kan sayımı yapılır, kızamık aşısını aile hekiminize sorun. Desteksiz
oturamıyor, hece çıkarmıyor, adına bakmıyor, bacaklarına hiç basmıyorsa doktora gidin.

## bebek-10-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((10|on)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((10|on)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((10|on)\.? ?ay(lik|da|i|in|inda|indaki)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC; AAP
10 aylık bebek emekler, tutunup ayağa kalkar, kimi mobilyaya tutunarak sıralar. Başparmağı ve işaret parmağıyla küçük parçayı almaya başlar, nesneyi kutuya koyup çıkarır, el sallar, alkışı taklit eder. "Hayır"ı tonundan anlar, istediğine bakar ya da uzanır. Ayrılık kaygısı artabilir: giderken kısa ve hep aynı vedayı yapın. Parmak gıdalar verin, bardaktan içirin, top yuvarlayın, nesnelerin adını söyleyin. Alçak masa kenarlarını, sıcak içeceği, pencere ve balkonu yeniden gözden geçirin. Yürüteç almayın. Oturamıyor, hiçbir yolla yer
değiştirmiyor ya da ses ve bakışla karşılık vermiyorsa doktora gösterin.

## bebek-11-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((on bir|11)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((on bir|11)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((on bir|11)\.? ?ay(lik|da|i|in|inda|indaki)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC; AAP
11 aylık bebek mobilyaya tutunup yürür, birkaç saniye desteksiz durabilir, eğilip oyuncak alır. Parmağıyla göstermeye başlar, basit sözleri anlar: "ver", "gel", "nerede top?" Bir iki anlamlı sözcük söyleyebilir, söylememesi de olağandır. Sevdiği oyunu yineletir, yemeği elleriyle yer, kaşığa ilgi duyar. Gösterdiği şeyin adını söyleyin, itilen sağlam bir oyuncak verin, çıplak ayak dolaştırın, resimli kitap okuyun. Hayır demek yerine dikkatini başka şeye çekin. Aile sofrasına tuzsuz ayrılmış yemekle katın. Ayakta destekle bile duramıyor,
hiç jest yapmıyor, sese dönmüyorsa 1 yaş kontrolünü beklemeden gösterin.

## bebek-12-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((on iki|12)\.? ?ay(lik|da|i|in|inda|indaki)?|(bir|1)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((on iki|12)\.? ?ay(lik|da|i|in|inda|indaki)?|(bir|1)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((on iki|12)\.? ?ay(lik|da|i|in|inda|indaki)?|(bir|1)\.? ?yas(inda|indaki|ina|i)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC; AAP
1 yaşındaki çocukların çoğu el sallar, anneye ya da babaya "anne, baba" der, "hayır"ı anlar, saklanan nesneyi bulur, kutuya bir şey koyar. Tutunarak kalkar ve yürür, küçük parçayı baş ve işaret parmağıyla alır, siz tutunca açık bardaktan içer. Kendi başına yürümek 9–18 ay arasında başlar, henüz yürümemesi sorun değildir. Artık aile sofrasına oturur, inek sütü içebilir, bal verilebilir, biberon bırakılır. Aşıları, diş hekimini ve kontrolü aksatmayın. Gösterdiği şeyi adlandırın, basit iş verin, bol kitap okuyun. Tutunarak bile
duramıyor, hiç hece ve jest yok, saklananı aramıyor ya da bir beceriyi yitirdiyse doktora gidin.

## cocuk-15-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((13|14|15|16)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((13|14|15|16)\.? ?ay(lik|da|i|in|inda|indaki)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((13|14|15|16)\.? ?ay(lik|da|i|in|inda|indaki)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC
15 aylık çocukların çoğu birkaç adım atar, iki küpü üst üste koyar, elleriyle yer, isteğini parmağıyla gösterir, sevdiği şeyi size getirip gösterir, sarılıp öper, sevinince alkışlar. "Anne, baba" dışında bir iki sözcük söylemeyi dener, "bana ver" gibi basit isteği hareketinizle birlikte anlar, telefon ve kitap gibi nesneleri amacına uygun kullanır. İtip çekilen oyuncak, kalın boya kalemi, şekil kutusu verin; söylediği yarım sözcüğü tamamlayın. İnat ve ısırma başlayabilir, kısa ve sakin sınır koyun. Hiç sözcük yoksa, göstermiyorsa ya da
18 aya yaklaşırken adım atmıyorsa kontrolde söyleyin.

## cocuk-18-aylik
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((17|18|19|20|21)\.? ?ay(lik|da|i|in|inda|indaki)?|(bir bucuk|1\.5|1,5)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((17|18|19|20|21)\.? ?ay(lik|da|i|in|inda|indaki)?|(bir bucuk|1\.5|1,5)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((17|18|19|20|21)\.? ?ay(lik|da|i|in|inda|indaki)?|(bir bucuk|1\.5|1,5)\.? ?yas(inda|indaki|ina|i)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC
18 aylık çocukların çoğu tek başına yürür, koltuğa tırmanıp iner, karalama yapar, bardaktan içer, kaşığı dener. "Anne, baba" dışında en az üç sözcük söyler, hareketle göstermeden verilen tek basamaklı isteği yapar, ilginç bulduğu şeyi parmağıyla gösterir, sizi süpürürken taklit eder, giyinirken kolunu uzatır. Birlikte basit işler yapın, seçenek sunun, kitapta "köpek nerede?" diye sorun. Öfke nöbetleri bu yaşta başlar. Dişini siz fırçalayın, ekranı açmayın. Yürümüyor, hiç sözcüğü yok, göstermiyor, size bakıp paylaşmıyor ya da
kazandığı beceriyi yitirdiyse beklemeden doktora gidin; otizm taraması da bu yaşta yapılır.

## cocuk-2-yas
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((22|23|24|25|26)\.? ?ay(lik|da|i|in|inda|indaki)?|(iki|2)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((22|23|24|25|26)\.? ?ay(lik|da|i|in|inda|indaki)?|(iki|2)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((22|23|24|25|26)\.? ?ay(lik|da|i|in|inda|indaki)?|(iki|2)\.? ?yas(inda|indaki|ina|i)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC
2 yaşındaki çocukların çoğu koşar, topa vurur, desteksiz ya da tutunarak birkaç basamak çıkar, kaşıkla yer. İki sözcüğü birleştirir ("su ver"), kitapta sorduğunuzu gösterir, en az iki beden bölümünü gösterir, üzülen birini fark edip yüzüne bakar, birden çok oyuncağı birlikte kullanır. "Benim" ve "hayır" yaşıdır, paylaşmayı henüz bilmez. Günde 11–14 saat uyur. Seçenek verin, birlikte hamur ve blok oynayın, söylediğini bir sözcük ekleyerek yineleyin. Tuvalete hazır olma işaretlerini izleyin. İki sözcüğü birleştirmiyor, basit isteği anlamıyor,
dengesi bozuk yürüyor, taklit etmiyorsa doktora gidin.

## cocuk-2-bucuk-yas
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((28|29|30|31|32)\.? ?ay(lik|da|i|in|inda|indaki)?|(iki bucuk|2\.5|2,5)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((28|29|30|31|32)\.? ?ay(lik|da|i|in|inda|indaki)?|(iki bucuk|2\.5|2,5)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((28|29|30|31|32)\.? ?ay(lik|da|i|in|inda|indaki)?|(iki bucuk|2\.5|2,5)\.? ?yas(inda|indaki|ina|i)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC
2,5 yaşındaki çocukların çoğu iki ayağıyla zıplar, yaklaşık 50 sözcük kullanır, iki ve daha çok sözcüğü eylemle birleştirir, "ben" der, resimdekini adlandırır. Tencereye blok koyup yemek yapar gibi oynar, kapı kolunu ve kavanoz kapağını çevirir, bazı giysisini çıkarır, kitabın sayfalarını tek tek çevirir, en az bir rengi tanır. Başka çocukların yanında, bazen onlarla oynar. İki basamaklı istekler verin, rol oyunu oynayın, seçim yaptırın. Tuvalet eğitimi çoğu çocukta bu dönemde başlar. Sözcükleri birleştirmiyor, sık düşüyor, oyuncakla
yalnız sıralayıp oynuyor ya da göz teması kurmuyorsa değerlendirme isteyin.

## cocuk-3-yas
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((36)\.? ?ay(lik|da|i|in|inda|indaki)?|(uc|3)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((36)\.? ?ay(lik|da|i|in|inda|indaki)?|(uc|3)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((36)\.? ?ay(lik|da|i|in|inda|indaki)?|(uc|3)\.? ?yas(inda|indaki|ina|i)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC
3 yaşındaki çocukların çoğu üç sözcüklü cümle kurar, "kim, ne, nerede, neden" diye sorar, adını söyler, konuşmasının çoğunu yabancılar anlar. Gösterince daire çizer, boncuk dizer, çatal kullanır, bazı giysilerini kendi giyer. Siz yanından ayrılınca ağlasa da 10 dakika içinde sakinleşir, başka çocukları fark edip oyununa katılır, uyarınca sıcak sobaya dokunmaz. Hayal oyunu, makas ve boya sunun, sorularını kısa yanıtlayın, küçük sorumluluk verin. Korkular ve hayali arkadaş olağandır. Göz muayenesi bu yaşta önerilir. Konuşması anlaşılmıyor, basit
yönergeyi anlamıyor, rol oyunu oynamıyor, çok salya akıtıyor ya da sık düşüyorsa doktora gidin.

## cocuk-4-yas
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((dort|4)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((dort|4)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((dort|4)\.? ?yas(inda|indaki|ina|i)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC
4 yaşındaki çocukların çoğu dört ve daha çok sözcüklü cümleyle konuşur, gününden bir olayı anlatır, şarkı ve masaldan sözler söyler, birkaç rengi bilir. Büyük topu çoğu kez yakalar, düğme açar, kalemi parmaklarıyla tutar, üç ve daha çok parçalı insan resmi çizer. Oyunda başka biri olur, arkadaşıyla oynamak ister, üzüleni avutur, yüksekten atlamak gibi tehlikeden kaçınır. Kuralı basit oyunlar oynayın, öykünün devamını ona sordurun, seçim ve küçük iş verin. Abartılı öykü ve uydurma bu yaşta olağandır. Yönergeyi izlemiyor, kendini
anlatamıyor, başka çocuklarla hiç ilgilenmiyor ya da beceri yitirdiyse değerlendirme isteyin.

## cocuk-5-yas
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((bes|5)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((bes|5)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((bes|5)\.? ?yas(inda|indaki|ina|i)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: CDC
5 yaşındaki çocukların çoğu oyunda kurala uyar ve sıra bekler, en az iki olaylı bir öykü anlatır, karşılıklı sohbeti sürdürür, basit uyakları tanır. 10'a kadar sayar, 1–5 arası rakamları bilir, dün ve yarın sözcüklerini kullanır, bir işe 5–10 dakika dikkat verir, adının bazı harflerini yazar. Tek ayağıyla zıplar, bazı düğmeleri ilikler, sofrada küçük iş yapar. Kutu oyunu, bisiklet, kesip yapıştırma iyi gelir; harf öğretmek için zorlamayın. Okula başlamadan göz, işitme, diş ve aşı kontrolü yaptırın. Ailesinden hiç
ayrılamıyor, konuşması anlaşılmıyor, aşırı korkak ya da saldırgansa uzmana danışın.

## cocuk-6-yas
anahtar: (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((alti|6)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(\b(bebe|cocu|oglu|kizi|kiz|erkek|gelisim|hamile|gebe|anne|beni|bizi|simdi|artik|su an)\w*[ ,]*){0,4}(neler|ne yap(ar|abil|mali|iyor)|ne kadar gelis|(hangi|ne) oyun|nasil (gorun|gelis|ol(ur|mali))|gelisim|gelisme|dikkat|belirti|ozelli[kg]|beceri|oyun|ne (olur|hisse)|beslenme ve)\w*[a-z ]{0,12}
anahtar: ^\W*(?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((alti|6)\.? ?yas(inda|indaki|ina|i)?)\b[ ,]*(bebek|cocuk)\W*$
anahtar: (gelisim|neler yap)\w*[a-z ]{0,10} (?<![\d.,–-])\b(?<!on )(?<!bucuk )(?<!ilk )(?<!son )((alti|6)\.? ?yas(inda|indaki|ina|i)?)\b
haric: hamile|gebe|karnim|anne karn|kontrol|\basi\b|\btest|beslen|menu|yemek|uyku|kilo|\bek gida|boyu|konus
kaynak: AAP; genel bilgi
6 yaşındaki çocuk akıcı konuşur, okumayı ve yazmayı öğrenmeye başlar, kurallı oyun oynar, arkadaşlık önem kazanır. Süt dişleri düşmeye, kalıcı azılar çıkmaya başlar; yeni azıları iyi fırçalamak ve hekime sormak gerekir. Günde 9–12 saat uyku, en az bir saat hareketli oyun ister, ekran sınırlı olmalıdır. Kendi giyinir, çantasını hazırlamayı öğrenir, sorumluluktan hoşlanır, yenilince üzülür. Harfleri ters yazması ilk iki yıl olağandır. Her gün birlikte okuyun, çabasını övün, okulda neyin hoşuna gittiğini sorun. Okumada belirgin zorlanma, yerinde
duramama, okula gitmeme ya da tahtayı görememe varsa öğretmeni ve doktoruyla konuşun.

## kilo-ve-boy-ortalamasi
anahtar: (kac|ne kadar) (kilo|kg|cm|santim|boy)\w*[a-z ]{0,15}|\d+ (kilo|kg)\w*[a-z ]{0,10}(normal|az mi|cok mu|fazla mi|iyi mi)|boy(u|unun)? (kac|ne kadar|normal|kisa mi|uzun mu|uzama)\w*[a-z ]{0,10}|(boy|kilo)\w* (ve|ile)? ?(boy|kilo)\w*[a-z ]{0,15}
baglam: aylik|yas|bebe|cocu|oglu|kizi
haric: hamile|gebe|karnim|hafta|dogum kilo|kilo (al|ver)|ikiz|\bmama\b|valiz|bavul|\bkoltu
kaynak: DSÖ; genel bilgi
Her çocuk için tek doğru kilo ya da boy yoktur, sağlıklı çocuklar geniş bir aralıktadır. Dünya Sağlık Örgütü ortalamaları: 6 ayda kız 7,3 kilo 66 santim, erkek 7,9 kilo 68 santim; 1 yaşta kız 8,9 kilo 74 santim, erkek 9,6 kilo 76 santim; 2 yaşta kız 11,5 kilo 86 santim, erkek 12,2 kilo 88 santim; 5 yaşta 18 kilo, 109–110 santim. 1 yaşındaki sağlıklı erkek çocuk 7,8 ile 11,8 kilo arasında olabilir. Önemli olan kendi eğrisinde düzenli ilerlemesidir; anne babanın boyu da etkiler. Aile hekiminde ölçtürüp eğriye işaretletin. Kilosu durduysa ya da eğrisi belirgin düştüyse doktora gidin.

## mental-atak-haftalari
anahtar: ata[kg]\w* hafta\w*[a-z ]{0,15}|hafta\w* ata[kg]\w*|(mental|zihinsel) (sicrama|atak|gelisim atag)\w*[a-z ]{0,15}|\batakta\w*[a-z ]{0,10}|wonder week\w*|(sicrama|atak) (donem|hafta)\w*[a-z ]{0,10}
baglam: bebe|aylik|hafta|mental|zihinsel
haric: ates|havale|panik|astim|epilep
kaynak: arka plan: Wonder Weeks üzerine değerlendirmeler; genel bilgi
"Atak haftaları", bebeklerin belirli haftalarda zihinsel sıçrama yaşayıp huysuzlaştığını söyleyen bir kitaptan gelir. Sonraki araştırmalar bu takvimi doğrulamamıştır: her bebek kendi zamanında gelişir, huysuzluğu haftaya bağlamak şart değildir. Yeni bir beceri öğrenirken uykunun ve huyun birkaç gün bozulması ise gerçekten görülebilir. Böyle günlerde bol kucak, sık emzirme, sakin oda ve erken yatırmak
yardımcı olur. "Ataktadır" deyip belirtiyi geçiştirmeyin: ateş, emmeme, susturulamayan ağlama, kusma ya da halsizlik varsa doktora gidin.

## aksam-huysuzlugu
anahtar: (aksam|gece)\w*[a-z ]{0,20}(huysuz|agl|susm|sakinles)\w*[a-z ]{0,10}|cadi saat\w*|(huysuz|agl)\w*[a-z ]{0,15}aksam\w*
baglam: bebe|aylik|haftalik|yenidogan|oglu|kizi
haric: yasinda|uykuda|uyan|kabus|teror|hamile
kaynak: AAP; genel bilgi
Sağlıklı bebeklerin çoğu ilk aylarda akşam saatlerinde nedensiz huysuzlaşır; 2. haftada başlar, 6–8. haftada en yoğundur, 3–4. ayda geçer. Günün yorgunluğu ve uyarısı birikir, süt akışı akşam yavaşlayabilir. Işığı kısın, sesi azaltın, ten tene ya da askıda taşıyın, sık emzirin, ılık banyo ve hafif sallama deneyin; hepsini birden değil birer birer yapın. Akşam yemeğini önceden hazırlayın ve bebeği sırayla tutun. Dayanamadığınızda bebeği beşiğine
sırtüstü bırakıp birkaç dakika uzaklaşın, asla sarsmayın. Ateş, yeşil kusma, emmeme ya da hiç susmayan tiz ağlama varsa hemen gidin.

## bebekle-evde-ilk-gunler
anahtar: (ilk|birinci) (hafta|gun|gece)\w*|eve (gel|geldik|gecti)\w*[a-z ]{0,20}
baglam: bebe\w*[a-z ]{0,20}(eve|evde|ilk|dogdu)|ilk[a-z ]{0,20}bebe|yenidogan
haric: hamile|gebe|kres|okul|ek gida|kanama|tatil|kilo|sarar|sarili|gobe|kaka|\bsut
uyari: Emmeyen ya da uyandırılamayan bebek, 38 derece ve üzeri ateş ve morarma acildir, hemen hastaneye gidin.
kaynak: AAP; NHS
Evdeki ilk günlerde iş azdır: emzirmek, altını değiştirmek, uyutmak, dinlenmek. Bebek 24 saatte 8–12 kez emer, gerekirse uyandırılır; 5. günden sonra günde en az 6 ıslak bez beklenir. Kendi yatağında sırtüstü, odanızda uyur. Göbeği kuru tutun, ziyaretçiyi sınırlayın, gelen elini yıkasın ve hasta olan gelmesin. İlk gece sık uyanması ve kucak istemesi olağandır. İlk hafta içinde kontrolü ve topuk kanını yaptırın. Ev işini başkasına bırakın. Emmiyor, uyandırılamıyor,
sararması artıyorsa bekletmeyin; 38 derece ve üzeri ateş ve morarma acildir. Sizde bol kanama ya da ateş olursa da hemen gidin.

## gelisim-kiyaslama
anahtar: (gelisim\w*|konus\w*|yuru\w*)?[a-z ]{0,15}(geride|geri kal|gec kal|yavas (gelis|ogren))\w*[a-z ]{0,20}|(komsu|kuzen|arkadas|yasit|akran|baska)\w*[a-z ]{0,25}(yuruyor|konusuyor|yapiyor|benimki)\w*[a-z ]{0,20}|(kiyasl|karsilastir)\w*[a-z ]{0,15}
baglam: bebe|cocu|oglu|kizi|benimki
haric: hamile|hafta geri|gebe|kirk|basma|ek gida|hayali|zorba|geriden gel|kendimi|kardes|\bakran zorba
kaynak: CDC
Aynı yaştaki iki sağlıklı bebekten biri 10, öteki 16 aylıkken yürüyebilir; aralık geniştir ve erken yapan daha zeki olmaz. Erken doğan bebeğin yaşı 2 yaşına kadar doğması beklenen tarihe göre hesaplanır. Komşunun çocuğuyla değil, bebeğin geçen ayki haliyle karşılaştırın: yeni beceri ekleniyorsa yolundadır. Yerde serbest oyun, konuşmak ve kitap okumak en iyi destektir. Yine de içiniz rahat değilse "bekle geçer" ile yetinmeyin, aile hekiminden gelişim değerlendirmesi isteyin;
erken destek işe yarar. Bebek kazandığı bir beceriyi yitirdiyse ya da birkaç alanda birden geri görünüyorsa beklemeden gidin.

## bebek-ve-cocuk-kontrolleri
anahtar: (kirkinci|40|15|on besinci)\.? gun\w*[a-z ]{0,15}(kontrol|muayene)\w*|\d+\.? ?(ay|yas)\w*[a-z ]{0,10}(kontrol|izlem|muayene|test)\w*[a-z ]{0,20}|okul\w*[a-z ]{0,15}(once|baslama)\w*[a-z ]{0,20}(kontrol|muayene|saglik)\w*|goz muayene\w*[a-z ]{0,15}(ne zaman|kacinci)|(kalca|kalca ultrason)\w*[a-z ]{0,10}ne zaman
haric: hamile|gebe|\basi|topuk
kaynak: Sağlık Bakanlığı; AAP
Her kontrolde boy, kilo, baş çevresi ve gelişime bakılır, aşılar yapılır. Önemli duraklar: ilk hafta topuk kanı ve işitme testi, 0–3 ayda kırmızı refle ile göz kontrolü, 4–6. haftada kalça ultrasonu, 40. gün civarında kilo, baş çevresi, kalça ve göbek muayenesi; 6. ayda ek gıda ve diş, 9. ayda kansızlık için kan sayımı, 18 ay ve 2 yaşta konuşma, davranış ve otizm taraması, 3–4 yaşta görme taraması. Okula başlamadan göz, işitme, diş ve eksik aşılara bakılır. İlk diş hekimi ziyareti 1 yaşına kadar yapılmalıdır. Sorularınızı yazıp
aşı kartını götürün. Gününü aile hekiminiz belirler; hasta değil diye atlamayın.

## surekli-meme-isteyen-bebek
anahtar: (surekli|hep|devamli|her an)\w* (meme|em(mek|iyor|iyo))\w*[a-z ]{0,15}|meme\w*[a-z ]{0,15}(birakmiyor|ayrilmiyor|yapisik|emzik gibi)\w*
baglam: bebe|aylik|haftalik|oglu|kizi|meme
haric: hamile|memeden kes
kaynak: AAP; WIC
Bebeğin memeyi sık istemesi, hatta emzik gibi kullanması yaygındır ve zararlı değildir; sütün yetmediğini de göstermez. Bebek acıktığı için emer, ama yakınlık, uyku ve rahatlama için de emer; ilk haftalarda günde 8–12 kez, akşamları art arda emmesi olağandır. Yutma sesi duyuluyor, günde en az 6 ıslak bez var ve kilo alıyorsa süt yetiyordur, mama eklemek gerekmez. Yutmadan uzun süre dudağında tutuyorsa tutuşunu düzeltin, memeye hafif bastırarak akışı artırın, öteki memeye geçin. 1 yaşından büyükse önce yemek, su ve oyun önerip sıkıldığı
için istemesini azaltabilirsiniz. Islak bez azalır, kilo durur ya da hep uykulu olursa doktora gidin.

## mama-yemeyen-bebek
anahtar: (mama|ek gida|corba|pure|yogurt)\w* (yemiyo|yemek istemiyo|tukur|agzin)\w*[a-z ]{0,20}|agzini (acmiyor|kapatiyor)\w*[a-z ]{0,15}|kasi[kg]\w*[a-z ]{0,20}(redd|istemiyor|itiyor|kapat)\w*
baglam: bebe|aylik|oglu|kizi|mama|kasik
kaynak: NHS; AAP
Ek gıdanın ilk haftalarında bebeğin bir iki kaşık yemesi yeterlidir; asıl besini 1 yaşına kadar süttür. Tükürmesi tadı ve kıvamı öğrenmesidir, sevmediğini göstermez: aynı yiyeceği 10–15 kez, zorlamadan yeniden sunun. Uykulu ya da çok aç değilken, dik oturarak ve sizinle birlikte yesin; eline yumuşak parça ve kaşık verin, kirletmesine izin verin. Başını çevirince öğünü bitirin, ekranla ya da kovalayarak yedirmeyin. Ağızda yara, diş ağrısı ve soğuk algınlığı da iştahı birkaç gün keser.
Hiçbir katıyı 8–9. aya kadar almıyor, her lokmada öğürüyor, öksürüyor ya da kilo almıyorsa doktora gidin.

## bebek-pirti-ve-karin-sesi
anahtar: osur\w*[a-z ]{0,15}|\bpirt\w*[a-z ]{0,15}|(karni|karnindan|midesi|bagirsa[kg])\w*[a-z ]{0,20}(gurul|gurul gurul|ses)\w*[a-z ]{0,10}|gurulda\w*[a-z ]{0,10}
baglam: bebe|aylik|yenidogan|oglu|kizi|cocu
haric: hamile|gebe|karnimda|duy
kaynak: genel bilgi
Bebeklerin sık gaz çıkarması ve karnının guruldaması olağandır: emerken hava yutarlar, bağırsakları yeni çalışmaya başlamıştır. Gazın çıkması iyidir, kokması da hastalık değildir. Emzirirken memeyi iyi kavramasına bakın, arada ve sonunda dik tutup sırtını sıvazlayın, bacaklarını bisiklet çevirir gibi oynatın, uyanıkken karnının üstünde yatırın. Emziren annenin her besini kesmesi gerekmez; ek gıdada baklagil ve lahana gazı artırabilir. Karın sert ve şişse, kaka hiç gelmiyor, yeşil kusuyor,
kakada kan var ya da bacaklarını çekerek aralıklı şiddetli ağlıyorsa hemen doktora gidin.

## sut-burundan-gelmesi
anahtar: burnu\w*[a-z ]{0,15}(sut|mama|kus)\w*[a-z ]{0,15}|(sut|mama|kusmu[kg])\w*[a-z ]{0,15}burnu\w*[a-z ]{0,15}|(peynir|yogurt|kesik|kesilmis|pihti)\w* (gibi|sut)[a-z ]{0,15}(kus|cikar)\w*|kus\w*[a-z ]{0,15}(peynir|yogurt|pihti|kesik)\w*
baglam: bebe|aylik|yenidogan|oglu|kizi|sut
haric: anne sutu\w* (damla|sur)|hamile|yemek|tarif
kaynak: Mayo Clinic; genel bilgi
Burun ile boğaz birbirine bağlıdır; süt çıkarırken bir kısmının burundan gelmesi çoğunlukla zararsızdır. Peynir gibi topaklı gelmesi de sütün mide asidiyle karışmış olmasıdır, sütünüzün bozuk olduğunu göstermez. Hemen dik ya da yan tutun, burnunu ve ağzını yumuşak bezle silin, öksürmesine izin verin; sonra kısa ara verin. Beslerken başı yüksekte olsun, sık gazını çıkarın, sonra yarım saat dik tutun, ama yine sırtüstü uyutun. Her beslenmede burnundan geliyor, emerken boğulur gibi öksürüyor ya da
kilo almıyorsa damağına baktırın. Yeşil, kanlı ya da fışkırır gibi kusma acildir.

## su-icerken-oksurme
anahtar: su\w* (ic|icin)\w*[a-z ]{0,15}(oksur|genz|bogul|tikan)\w*[a-z ]{0,10}|(genzine|soluk borusu)\w*[a-z ]{0,15}(kac|git)\w*
baglam: bebe|aylik|cocu|oglu|kizi|yas
haric: hamile
kaynak: genel bilgi
Bardaktan ya da biberondan su içmeyi yeni öğrenen bebeğin ara sıra öksürmesi olağandır: su hızlı akar, öksürük de soluk yolunu korur. Öksürürken sırtına vurmayın, su vermeyin, dik tutup bekleyin. Küçük açık bardakta az su koyun, başını geriye atmadan bir iki yudum içirin, oturarak ve sakinken verin; hızlı akan biberon ucunu değiştirin. 6 aydan küçük bebeğe zaten su verilmez. Her içişte öksürüyor, sesi ıslak ve hırıltılı çıkıyor, sık zatürre geçiriyor ya da morarıyorsa yutma muayenesi gerekir,
doktora gidin. Öksüremiyor, ses çıkaramıyor ya da morarıyorsa hemen 112'yi arayın.

## yemegini-bitirmeyen-cocuk
anahtar: (yeme[kg]|taba[kg]|porsiyon)\w*[a-z ]{0,10}(bitirmiyor|bitirme|yarim birak|birakiyor)\w*[a-z ]{0,15}|taba[kg]\w* bitir\w*
baglam: cocu|oglu|kizi|yas|bebe|taba[kg]
haric: hamile
kaynak: AAP; NHS
Tabağını bitirmesi gerekmez. Çocuk ne kadar yiyeceğini açlığına göre ayarlar; bitirmeye zorlamak bu duyguyu bozar, yemeği kavgaya çevirir ve ileride fazla kiloya yol açabilir. Küçük porsiyon koyun, isterse yeniden verin: her besinden yaşı kadar yemek kaşığı iyi bir başlangıçtır. Öğün 20–30 dakika sürsün, "doydum" deyince sofradan kalksın, iki öğün arasında sütü ve atıştırmalığı sınırlayın. Tatlıyı ödül yapmayın. Bir öğüne değil haftanın tümüne bakın. Kilo kaybı, halsizlik, yutarken ağrı ya da çok az
besin kabul etme varsa doktora gidin.

## istah-acici
anahtar: istah\w*[a-z ]{0,10}(ac|surub|artir|ilac)\w*[a-z ]{0,15}|kilo (alsin|aldir|almasi icin)\w*[a-z ]{0,20}|(kilo|istah) (yapan|artiran|aldiran)\w*[a-z ]{0,15}
baglam: bebe|cocu|oglu|kizi|yas|aylik|istah
haric: hamile|emzir
uyari: İştah şurubu, vitamin ya da bitkisel karışımı doktora sormadan çocuğa vermeyin.
kaynak: arka plan: siproheptadin üzerine çalışmalar; genel bilgi
Sağlıklı büyüyen çocuğa iştah açıcı gerekmez. İştah şuruplarının bir bölümü uyku ve huysuzluk yapan ilaçlardır, yalnızca doktor belirli hastalıklarda yazar; bitkisel karışımların içeriği de belirsizdir. Önce nedene bakılır: demir eksikliği, kabızlık, çok süt ve meyve suyu, sık atıştırma, sofrada baskı. Öğün saatlerini düzenleyin, sütü günde 2 bardakla sınırlayın, açık havada oynatın. Kilo alması gerekiyorsa miktarı değil enerjiyi artırın: yemeğe zeytinyağı, yumurta, peynir, tahin, avokado, yoğurda ezilmiş
fındık ekleyin. Kilosu eğrisinden düşüyorsa kan sayımı ve muayene isteyin.

## hep-hasta-olan-cocuk
anahtar: (hep|surekli|sik sik|cok sik|ikide bir|devamli) (hasta|hastalan|nezle|grip)\w*[a-z ]{0,15}|(kres|okul)\w*[a-z ]{0,20}hasta(laniyor|lanip|liktan|lik kap)\w*[a-z ]{0,10}
baglam: bebe|cocu|oglu|kizi|yas|kres
haric: hamile|\bbu ilac|bagisiklik guclen
kaynak: AAP; genel bilgi
Küçük çocuk yılda 6–8, kreşe giden 10–12 kez soğuk algınlığı geçirebilir; kışın biri bitmeden öteki başladığı için hep hasta gibi görünür. Çoğu virüstür, bağışıklığın zayıf olduğunu göstermez ve antibiyotik gerektirmez; ikinci üçüncü yılda azalır. El yıkamak, eksiksiz aşı ve grip aşısı, evde sigara içilmemesi, uyku, açık hava ve oda havalandırmak en çok işe yarar. Bağışıklık şurupları gerekmez. Yılda iki ya da daha çok zatürre, sık ve cerahatli kulak iltihabı, kilo almama, ağızda geçmeyen pamukçuk ya da hastaneye
yatıran enfeksiyonlar varsa bağışıklık incelemesi için doktora gidin.

## asi-sonrasi-bebek
anahtar: \basi\w*[a-z ]{0,12}(sonra|oldu|yapildi|oldugun)\w*[a-z ]{0,20}(uyu|agl|susm|huysuz|emmi|yemi|ates|sis|kizar|sert|halsiz|kus|normal|ne yap|dikkat)\w*[a-z ]{0,15}|\basi yeri\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi|aylik|yas|\basi
haric: hamile|gebe|emzir
uyari: 3 saatten uzun durmayan ağlama, çok gevşeklik ya da zor uyanmada hemen hastaneye gidin; solunum sıkıntısında 112'yi arayın.
kaynak: CDC; NHS
Aşıdan sonra bir iki gün daha çok uyumak, huysuzluk, az emme, hafif ateş ve aşı yerinde kızarıklık, şişlik, sertlik olağandır; bağışıklığın çalıştığını gösterir. Sık emzirin, kucağınızda tutun, bol giydirmeyin, aşı yerine serin ıslak bez koyun, ovmayın ve kolonya sürmeyin. Küçük sertlik birkaç hafta kalabilir. Kızamık içeren aşıdan 7–12 gün sonra ateş ve hafif döküntü çıkabilir. Ateş düşürücüyü aşıdan önce vermeyin, gerekirse doktora sorun. 39 derece ve üzeri ateş, 3 aydan küçük bebekte
38 derece, iki günden uzun süren ateş ya da büyüyen kızarıklık varsa doktora gidin.

## kucakta-ve-uykuya-direnen-bebek
anahtar: uyku(ya|yla|suna) (diren|savas|karsi)\w*[a-z ]{0,15}|uykusu (var|geldi)[a-z ]{0,15}(uyumuyor|uyumak istemiyor)\w*|(cok|asiri) yorgun\w*[a-z ]{0,15}uyumuyor\w*|uyanik kalma sure\w*[a-z ]{0,10}|uyku isaret\w*
baglam: bebe|aylik|oglu|kizi|cocu|uyku
haric: hamile|egitim
kaynak: AAP; genel bilgi
Uykuya direnen bebek çoğunlukla ya fazla yorulmuştur ya da daha uykusu gelmemiştir. Uyanık kalabildiği süre yaşla uzar: ilk 2 ayda yaklaşık 1 saat, 3–4. ayda 1,5–2 saat, 6. ayda 2–3 saat, 1 yaşta 3–5 saat. Gözünü ovması, dalması, esnemesi ilk işarettir; ağlamayı beklemeden yatırın. Her gün aynı kısa sırayı izleyin: alt değiştirme, pijama, ninni, loş oda. Yarım saatte uyumadıysa kaldırın, biraz sakince oynayın, sonra yeniden yatırın. Yeni beceri, diş ve ayrılık kaygısı da birkaç hafta direnç yapabilir.
Yatınca hep ağlıyor, horluyor ya da ateşi varsa doktora gösterin.

## bebegim-benimle-ilgileniyor-mu
anahtar: (bana|bize) (anne|baba) dem(iyor|edi)\w*[a-z ]{0,15}|(anne|baba) (yerine|degil)[a-z ]{0,15}(diyor|soyluyor)\w*|once baba de\w*|bana (anne|baba)[a-z, ]{0,30}
baglam: bebe|cocu|oglu|kizi|yas|aylik
haric: hamile|evlat edin|uvey
kaynak: CDC
"Anne" ya da "baba" demesi sizi ne kadar sevdiğini göstermez. Bebekler 6–9. ayda bu heceleri anlamını bilmeden yineler, bilerek söylemesi çoğunlukla 1 yaş civarındadır; "ba" ve "da" sesleri daha kolay olduğu için önce baba demesi yaygındır. Kendinizden söz ederken "anne geldi, anne veriyor" deyin, fotoğrafta gösterin, söylediği her sesi yanıtlayın ama yinelemesi için zorlamayın. Size bakması, kucağınızda yatışması ve sizi araması bağın asıl işaretidir. 15–16. ayda hiç sözcük yok, adına bakmıyor
ve parmağıyla göstermiyorsa doktordan değerlendirme isteyin.

## hellp-sendromu
anahtar: \bhellp\w*[a-z ]{0,20}
uyari: Sağ üst karın ya da mide ağrısı, şiddetli baş ağrısı, görme bozukluğu ya da kanamada hemen hastaneye gidin.
kaynak: RCOG; arka plan: karaciğer hastalıkları derlemeleri
HELLP sendromu gebelik zehirlenmesinin ağır biçimidir: alyuvarlar parçalanır, karaciğer değerleri yükselir, trombosit
düşer. Çoğunlukla son üç ayda, bazen doğumdan sonraki ilk günlerde görülür; tansiyon her zaman yüksek olmayabilir.
Belirtileri grip ya da mide rahatsızlığı sanılabilir: halsizlik, bulantı, kusma, kaburga altında ağrı. Tanı kan
tahliliyle konur, hastanede izlenir. Asıl tedavi bebeği doğurtmaktır, çoğu kadın doğumdan sonraki günlerde düzelir.
Sonraki gebelikte yineleyebileceği için erken haber verin.

## plasenta-dekolmani
anahtar: (dekolman|plasenta\w*[a-z ]{0,15}(erken )?ayril|es\w* erken ayril)\w*[a-z ]{0,20}
haric: gorme|retina|goz
uyari: Kanama, geçmeyen karın ya da bel ağrısı, sertleşip gevşemeyen karın ya da azalan bebek hareketinde hemen hastaneye gidin.
kaynak: Mayo Clinic; Better Health Channel
Dekolman, plasentanın bebek doğmadan rahimden ayrılmasıdır; bebeğin oksijenini azaltır ve acildir. Kanama görülebilir,
ama kan içeride kaldığında hiç görülmeyebilir. Yüksek tansiyon, karna darbe ya da düşme, sigara ve önceki dekolman
riski artırır. Ayrılan plasenta yerine yapıştırılamaz: küçük ve durağansa hastanede yakından izlenir, ilerlerse ya da
bebek etkilenirse hemen doğurtulur. Sigarayı bırakmak, tansiyonu izletmek ve kemeri karnın altından takmak riski
azaltır.

## vasa-previa
anahtar: vasa pr(a)?evia\w*[a-z ]{0,20}
uyari: Vasa previa tanınız varsa su gelmesi, kanama ya da sancıda hemen 112'yi arayın.
kaynak: RCOG
Vasa previa, bebeğin damarlarının korumasız biçimde rahim ağzının yakınından geçmesidir; çok nadirdir. Su gelince ya da
doğum başlayınca bu damarlar yırtılabilir ve bebek hızla kan kaybeder. Önceden bilinirse sonuç çok iyidir: yakın izlem
yapılır, su gelmeden planlı sezaryen yapılır, doktorunuz hastanede yatmanızı isteyebilir. Tüp bebek, ikiz gebelik ve
aşağı yerleşmiş plasentada daha sık görülür. Cinsel ilişki ve vajinal muayene konusunda doktorunuza sorun.

## plasenta-yapismasi
anahtar: (plasenta )?(akreta|accreta|inkreta|perkreta)\w*[a-z ]{0,20}|plasenta\w*[a-z ]{0,15}yapis\w*[a-z ]{0,20}
kaynak: RCOG; NHS
Plasenta akreta, plasentanın rahim duvarına fazla derin yapışmasıdır; doğumda kendiliğinden ayrılmaz ve ağır kanama
yapabilir. En çok önceki sezaryeni olan ve plasentası aşağıda yerleşen kadınlarda görülür. Kuşkulanılırsa ultrason,
bazen MR yapılır. Doğum, kan ve deneyimli ekip bulunan büyük bir hastanede, çoğunlukla beklenen günden önce sezaryenle
planlanır; bazen rahmin alınması gerekir. Doktorunuza doğumun nerede ve ne zaman yapılacağını, kan hazırlığını sorun.
Kanama olursa beklemeden gidin.

## serklaj-ve-peser
anahtar: (serklaj|rahim agz\w*[a-z ]{0,10}dikis|\bpeser)\w*[a-z ]{0,20}
uyari: Su gelmesi, kanama, ateş ya da düzenli kasılma olursa hemen hastaneye gidin.
kaynak: ACOG; genel bilgi
Serklaj, erken açılma riski olan rahim ağzına atılan destek dikişidir; çoğunlukla 12–24. haftalarda, kısa bir
anesteziyle yapılır. Daha önce ağrısız geç düşük ya da çok erken doğum yaşayanlara ve rahim ağzı kısalanlara önerilir.
Peser ise vajinaya yerleştirilen silikon halkadır, akıntıyı artırabilir. İşlemden sonra birkaç gün lekelenme ve hafif
kramp olabilir. İlişki, iş ve ağır kaldırma için doktorunuza sorun; tam yatak istirahati çoğu kadına önerilmez. Dikiş
36–37. hafta civarında alınır.

## akciger-gelistirici-igne
anahtar: (akciger\w*[a-z ]{0,25}(igne|gelis|olgun)|kortizon\w* igne|celestone|betametazon)\w*[a-z ]{0,20}
baglam: gebe|hamile|hafta|bebe
haric: astim|oksur
kaynak: ACOG; DSÖ
Akciğer geliştirici iğne, erken doğum beklendiğinde anneye yapılan kortizondur. Bebeğe yararı büyüktür: akciğerini
hızla olgunlaştırır, solunum sıkıntısını, beyin kanamasını ve bebek ölümünü azaltır. Tek kür bebek için de anne
için de güvenli kabul edilir. Çoğunlukla 24–34. haftalar arasında, bir iki gün içinde yapılır. Annenin şekerini
birkaç gün yükseltebilir: diyabetiniz varsa söyleyin. Her gebeye gerekmez, yalnızca erken doğum beklenince yapılır.
Bebeğin hareketleri azalırsa iğneye bağlamayın, hemen bildirin.

## tek-umbilikal-arter
anahtar: (tek (umbilikal|gobek)|umbilikal arter|kordon\w*[a-z ]{0,15}(tek|iki) damar|kordon\w* (2|iki) damar)\w*[a-z ]{0,20}
kaynak: arka plan: tek umbilikal arter çalışmaları
Göbek kordonunda olağan olarak üç damar vardır: iki atardamar, bir toplardamar. Kordonda iki damar olması,
atardamarlardan birinin gelişmediğini gösterir; buna tek umbilikal arter denir. Ayrıntılı ultrasonda başka bir bulgu
yoksa bebeklerin çoğu sağlıklı doğar. Yine de bir bölümü anne karnında yavaş büyüyebilir, bu yüzden son üç ayda büyüme
ultrasonu yapılır; kalp ve böbreklere de bakılır. Başka bulgu varsa genetik danışma önerilebilir. Doktorunuza "başka
bulgu var mı, büyümesine ne zaman bakılacak" diye sorun.

## spina-bifida
anahtar: (spina bifida|omurga\w* acik|noral tup|meningomyelosel)\w*[a-z ]{0,20}
kaynak: NHS; CDC
Spina bifida, bebeğin omurgasının gebeliğin ilk ayında tam kapanmamasıdır. Etkisi açıklığın yerine ve büyüklüğüne göre
çok değişir: bacak güçsüzlüğü, idrar ve kaka denetiminde zorluk, beyinde su toplanması olabilir. Ultrasonda görülünce
perinatoloji uzmanı, çocuk beyin cerrahı ve genetik uzmanıyla görüşülür; doğumdan sonra, bazı merkezlerde anne karnında
ameliyat yapılabilir. Annenin suçu değildir. Folik asit riski belirgin azaltır; sonraki gebelikte daha yüksek miktar
gerekir, bunu gebe kalmadan önce doktor yazar.

## bebekte-hidrosefali
anahtar: (hidrosefali|beyninde su|beyin\w* su top|ventrikul\w*[a-z ]{0,10}genis|ventrikulomegali)\w*[a-z ]{0,20}
uyari: Bebekte hızla büyüyen baş, kabarık bıngıldak, sürekli kusma ya da aşağı kayan gözlerde hemen hastaneye gidin.
kaynak: NHS; genel bilgi
Hidrosefali, beyin boşluklarında sıvının artmasıdır. Anne karnında hafif genişlik bulunursa bir bölümü değişmeden kalır
ya da kaybolur; birkaç haftada bir ultrason, bazen MR, enfeksiyon ve genetik testi istenir. Belirgin olanlarda doğum
yeri beyin cerrahisi olan bir hastane seçilir. Doğumdan sonra sıvıyı karına boşaltan ince bir boru (şant) takılabilir;
şantlı çocukta ateş, kusma ve uyku hâli acildir. Gelişim nedenine göre değişir, erken fizik tedavi yardım eder. Kesin
beklentiyi perinatoloji uzmanına sorun.

## karin-duvari-acikligi
anahtar: (gastrosizis|gastrosiz|omfalosel|bagirsa\w* disar)\w*[a-z ]{0,20}
haric: kaka
kaynak: NHS; genel bilgi
Gastroşizis de omfalosel de doğumdan sonra ameliyatla onarılır. Gastroşiziste bağırsaklar göbeğin yanındaki açıklıktan
dışarıdadır; birkaç gün içinde yerine konur, çoğunlukla tek başına görülür ve bebeklerin büyük çoğunluğu iyi gelişir.
Omfaloselde organlar göbek kordonunun içinde bir zarla örtülüdür; küçükse tek ameliyatla, büyükse aşama aşama
kapatılır. Omfaloselde kalp ve genetik incelemesi de gerekir, gidiş buna bağlıdır. Doğum, çocuk cerrahisi ve yenidoğan
yoğun bakımı olan hastanede planlanır. Bebek ilk haftalarda damardan beslenebilir; anne sütünü sağıp saklayın.

## diyafram-fitigi
anahtar: diyafram\w*[a-z ]{0,6}(fiti|hernis)\w*[a-z ]{0,20}
kaynak: NHS; genel bilgi
Bebekte diyafram fıtığı, karın ile göğüs arasındaki kasta açıklık olması ve karın organlarının göğse geçmesidir;
akciğerlerin büyümesini engelleyebilir. Ultrasonda görülünce perinatoloji merkezine gidilir, akciğer büyüklüğü ölçülür,
kalp ve genetik incelemesi yapılır. Doğum mutlaka yenidoğan yoğun bakımı ve çocuk cerrahisi olan büyük bir hastanede
olmalıdır. Bebek doğunca solunumu desteklenir, durumu dengelenince ameliyat edilir. Sonuç akciğerin gelişimine göre
değişir; kendi bebeğinizin beklentisini uzmana sorun.

## fetal-ekokardiyografi
anahtar: (fetal eko|bebe\w* kalp (eko|ultrason)|kalp ultrason)\w*[a-z ]{0,20}
baglam: gebe|hamile|fetal|bebe
kaynak: ACOG; genel bilgi
Fetal ekokardiyografi, bebeğin kalbine anne karnından yapılan ayrıntılı ultrasondur. Ağrısızdır, ışın içermez, 30–45
dakika sürebilir ve çoğunlukla 18–24. haftalarda yapılır. Her gebeye gerekmez; ailede doğuştan kalp hastalığı, annede
diyabet ya da lupus, bazı ilaçlar, tüp bebek, tek yumurta ikizi, kalın ense ya da ayrıntılı ultrasonda kuşku varsa
istenir. İstenmesi bebekte sorun bulunduğu anlamına gelmez. Küçük delikler doğumdan önce görülmeyebilir. Bir sorun
bulunursa doğum çocuk kalp merkezi olan hastanede planlanır.

## ikizden-ikize-transfuzyon
anahtar: (ikiz\w* ikiz\w*|transfuzyon|\bttts)\w*[a-z ]{0,20}
baglam: ikiz|ttts
haric: kan ver
uyari: Karnınız hızla büyür, gerilir, nefesiniz daralır ya da bebekler az oynarsa aynı gün hastaneye gidin.
kaynak: arka plan: ikizden ikize transfüzyon derlemeleri
İkizden ikize transfüzyon, aynı plasentayı paylaşan ikizlerin yüzde 10–15'inde görülür: damar bağlantıları yüzünden bir
bebeğe fazla, ötekine az kan gider. Çoğunlukla 16–26. haftalarda ortaya çıkar; bu yüzden tek plasentalı ikizlere 16.
haftadan sonra iki haftada bir ultrason yapılır. Hafifse izlenir. İlerlerse özel merkezlerde plasentadaki damarlar
lazerle kapatılır, bu tedavi bebeklerin yaşama şansını belirgin artırır. İkizlerinizin tek plasentalı olup olmadığını
öğrenin ve kontrolleri aksatmayın.

## kaybolan-ikiz
anahtar: (ikiz\w* (biri|teki)|biri(si|nin)?[a-z ]{0,20}(kaybol|kalp atisi (yok|durdu)))\w*[a-z ]{0,20}|kaybolan ikiz\w*[a-z ]{0,20}
baglam: ikiz
haric: dogdu|emmi|daha
kaynak: arka plan: kaybolan ikiz derlemeleri
İkizlerden birinin ilk üç ayda gelişmeyip kaybolması sık görülür: ikiz gebeliklerin yaklaşık yüzde 15–35'inde olur ve
çoğunun nedeni bilinmez. Doku çoğunlukla kendiliğinden emilir, hafif lekelenme olabilir. İlk aylarda olduğunda öteki
bebek çoğunlukla sağlıklı büyür; kayıp daha geç haftada olursa ya da ikizler aynı plasentayı paylaşıyorsa yakın izlem
gerekir. Kan testi (NIPT ve ikili test) sonucu etkilenebilir, durumu laboratuvara bildirin. Bir bebeğe sevinirken
ötekine üzülmek çok doğaldır, yasınıza yer verin.

## rahim-agzi-polipi
anahtar: (polip|rahim agz\w* yara)\w*[a-z ]{0,20}
baglam: gebe|hamile|rahim
haric: burun|bagirsak
kaynak: NHS; genel bilgi
Rahim ağzındaki polip çoğunlukla iyi huylu, küçük bir et parçasıdır; gebelikte kolay kanar, özellikle ilişkiden ya da
muayeneden sonra lekelenme yapabilir. Bebeğe zarar vermez. Doktor görerek tanı koyar; küçükse doğuma kadar izlenir, çok
kanıyor ya da kuşkulu görünüyorsa alınır. "Rahim ağzında yara" denen kızarıklık da gebelikte hormonla oluşur ve
çoğunlukla tedavi gerektirmez. Smear zamanı geldiyse gebelikte alınabilir. Kanamanın nedenini kendiniz polipe
bağlamayın: her kanamayı doktora bildirin, ped dolduran kanamada hemen gidin.

## bartholin-kisti
anahtar: (bart(h)?olin|vajina\w*[a-z ]{0,20}(sislik|kist|yumru|bezesi)|dudagi\w* sis)\w*[a-z ]{0,20}
baglam: bartholin|vajina|gebe|hamile|lohusa
haric: agzim|yuz
kaynak: NHS
Bartholin kisti, vajina girişinin yanındaki bezin tıkanıp şişmesidir; çoğunlukla ağrısız, nohut ile ceviz arası bir
yumrudur. Günde birkaç kez 10 dakika ılık oturma banyosu ve bol pamuklu çamaşır çoğunda yeter. Sıkmayın, delmeyin.
Hızla büyür, çok ağrır, kızarır ya da ateş yaparsa apse olmuştur; doktor küçük bir kesiyle boşaltır, gebelikte de
yapılabilir. Çoğunlukla normal doğuma engel olmaz. Yeni çıkan ya da büyüyen her şişliği gösterin; varis ve başka
nedenler de benzer görünebilir.

## gebelikte-genital-ucuk
anahtar: (genital|vajina\w*|asagi\w* bolge\w*)[a-z ]{0,15}(ucu[kg]|herpes|kabarci)\w*[a-z ]{0,20}
baglam: gebe|hamile|genital
uyari: Doğum başladığında genital uçuk, yanma ya da batma varsa hastaneye gider gitmez söyleyin.
kaynak: ACOG; NHS
Gebelikte genital uçuk doktora mutlaka söylenmelidir. Uçuğu gebelikten önce de geçirenlerde bebeğe bulaşma riski
düşüktür, çünkü koruyucu antikor bebeğe geçer. İlk kez son üç ayda çıkarsa risk yüksektir. Uçuk ilacı gebelikte
kullanılabilir; çoğunlukla 36. haftadan sonra yinelemeyi önlemek için de yazılır. Doğum anında yara varsa sezaryen
önerilir, yoksa normal doğum yapılabilir. Yara varken ilişkiye girmeyin, eşinizde uçuk varsa son üç ayda ağızdan
temastan da kaçının. Yaraya dokununca elinizi yıkayın.

## gebelikte-trombosit-dusuklugu
anahtar: trombosit\w*[a-z ]{0,20}|pihtilasma hucre\w*[a-z ]{0,20}
baglam: gebe|hamile|lohusa
uyari: Diş eti ve burun kanaması, kendiliğinden morluk ya da nokta nokta kırmızılık olursa aynı gün hastaneye gidin.
kaynak: ACOG
Gebelikte trombosit sayısı biraz düşer; en sık neden zararsız "gebelik trombositopenisi"dir, son aylarda görülür ve
doğumdan sonra düzelir. Sayı çoğunlukla 100 binin üzerinde kalır, anneye ve bebeğe zarar vermez, yalnızca kan sayımı
yinelenir. Daha belirgin düşüklükte bağışıklık hastalığı ya da gebelik zehirlenmesi araştırılır, hematoloji uzmanı
görür. Sayı çok düşükse epidural yapılamayabilir, bu yüzden doğumdan önce anesteziyle görüşün. Doktora sormadan aspirin
ve ağrı kesici almayın.

## gebelikte-astim
anahtar: astim\w*[a-z ]{0,20}
baglam: gebe|hamile
uyari: Nefesiniz daralıp fısfıs yetmiyorsa ya da konuşurken cümleyi tamamlayamıyorsanız hemen 112'yi arayın.
kaynak: NHS; ACOG
Gebelikte astım ilaçlarını bırakmayın: fısfısların çoğu gebelikte güvenle kullanılır, asıl risk atak sırasında bebeğin
oksijensiz kalmasıdır. Kadınların bir bölümünde astım aynı kalır, bir bölümünde kötüleşir ya da düzelir. İlaçlarınızı
ve kullanım biçimini ilk kontrolde gözden geçirtin, fısfısı yanınızda taşıyın. Sigara dumanı, toz, küf ve yoğun kokudan
uzak durun, grip aşısı olun, reflünüz varsa tedavi ettirin. Gece öksürüğü ya da kurtarıcı fısfısa sık başvurmak
tedavinin yetmediğini gösterir, doktora gidin. Doğumda ve emzirirken de sürdürülür.

## gebelikte-epilepsi
anahtar: (epilepsi|sara hasta|nobet ilac)\w*[a-z ]{0,20}
baglam: gebe|hamile
uyari: Epilepsi ilacını kendiliğinizden kesmeyin; nöbet geçirirseniz yakınlarınız hemen 112'yi arasın.
kaynak: NHS; ACOG
Epilepsili kadınların çoğu sağlıklı bebek doğurur. Gebe kaldıysanız ilacınızı almayı sürdürün ve bu hafta nöroloji ve
kadın doğum doktorunuzu arayın: ilacı ansızın bırakmak en büyük tehlikedir, nöbet anneye ve bebeğe zarar verir. Bazı
ilaçlar, özellikle valproat, bebekte doğumsal sorun riskini artırır; değişikliği yalnızca nöroloji uzmanı yapar. Daha
yüksek folik asit gerekebilir, bunu da doktor yazar. İlaç düzeyi gebelikte düşebileceği için kan ölçümü yinelenir.
Uykusuz kalmayın, ilacı kusarsanız doktorunuzu arayın. Emzirmek çoğunlukla olanaklıdır.

## gebelikte-apandisit
anahtar: (apandisit|apandis)\w*[a-z ]{0,20}
baglam: gebe|hamile
uyari: Artan karın ağrısı, ateş, kusma ya da iştahsızlık birlikteyse yemeden içmeden hemen hastaneye gidin.
kaynak: arka plan: gebelikte apandisit derlemeleri
Gebelikte apandisit olabilir ve gecikmesi tehlikelidir. Rahim büyüdükçe apandis yukarı itildiği için ağrı sağ alt
yerine sağ yanda ya da kaburga altında duyulabilir; bulantı ve kasılma gebelik yakınması sanılabilir. Ağrı saatler
içinde artar, yürürken ve öksürürken batar. Tanı muayene, kan tahlili, ultrason ve gerekirse MR ile konur. Tedavisi
ameliyattır, çoğunlukla kapalı yöntemle yapılır ve gebelik sürer; patlamış apandisitin bebeğe riski ameliyattan çok
daha fazladır. Ağrı kesiciyle beklemeyin.

## gebelikte-hepatit-c
anahtar: hepatit\w* c\b\w*[a-z ]{0,20}|\bhcv\w*[a-z ]{0,20}
kaynak: CDC
Hepatit C'li anneden bebeğe bulaşma yaklaşık yüzde 5–6'dır; annede HIV de varsa artar. Bulaşmayı önleyen bir aşı ya da
iğne yoktur, yalnızca bu nedenle sezaryen gerekmez. Gebelikte virüs miktarı ve karaciğer ölçülür, hepatit A ve B aşısı
sorulur; ilaç tedavisi çoğunlukla doğumdan sonraya bırakılır ve hastaların çoğunu iyileştirir. Emzirebilirsiniz, meme
ucu çatlayıp kanıyorsa iyileşene kadar o memeden sağıp dökün. Bebeğin testi zamanını çocuk doktoru belirler. Diş
fırçası, jilet ve iğne paylaşmayın. Çocuklarınızı sarılarak bulaştırmazsınız.

## gebelikte-kene-isirigi
anahtar: \bkene\w*[a-z ]{0,20}
baglam: gebe|hamile
uyari: Kene ısırığından sonra ateş, baş ağrısı, kas ağrısı ya da kanama olursa hemen hastaneye gidin ve keneyi söyleyin.
kaynak: ECDC; DSÖ
Gebeyken kene yapışırsa ezmeden, üzerine kolonya, yağ ya da sigara tutmadan en kısa sürede çıkarılmalıdır; en doğrusu
en yakın sağlık kuruluşunda çıkarttırmaktır. Uzaksanız eldiven ve ince uçlu cımbızla deriye en yakın yerden tutup düz
çekin, sonra sabunla yıkayın. Tarihi yazın ve en az 10 gün ateşinizi izleyin: Kırım Kongo kanamalı ateşi Türkiye'de
görülür. Kene hastalık taşımıyorsa bebeğe zarar vermez. Kırda açık renk uzun pantolon giyin, paçaları çoraba sokun,
dönünce tüm bedeninize baktırın.

## gebelikte-ameliyat
anahtar: ameliyat\w*[a-z ]{0,20}|narkoz\w*[a-z ]{0,20}|genel anestezi\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: sezaryen|onceki|daha once|gecir|bebe\w* ameliyat
kaynak: ACOG; MSD Manual
Gebelikte gerekli ameliyat ertelenmez; estetik gibi bekleyebilecek olanlar doğumdan sonraya bırakılır. Zamanı
seçilebiliyorsa en uygun dönem ikinci üç aydır: düşük ve erken doğum olasılığı daha azdır. Bugün kullanılan anestezi
ilaçlarının bebekte sakatlık yaptığı gösterilmemiştir, olanaklıysa bölgesel uyuşturma yeğlenir. Cerraha, anestezi
uzmanına ve kadın doğum doktoruna haftanızı mutlaka söyleyin; ameliyat öncesi ve sonrası bebeğin kalp atışına bakılır,
pıhtıya karşı önlem alınır. Sonrasında kasılma, kanama ya da su gelmesi olursa hemen bildirin.

## gebelikte-mr
anahtar: \b(mr|emar|manyetik rezonans)\b\w*[a-z ]{0,20}
baglam: gebe|hamile|emzir
kaynak: ACOG
Gebelikte MR çekilebilir: X ışını içermez ve bebeğe zarar verdiği gösterilmemiştir. Gerekliyse ilk üç ayda da çekilir.
Damardan verilen gadolinyumlu ilaç ise gebelikte ancak çok gerekliyse kullanılır, bu yüzden gebe olduğunuzu ya da
olabileceğinizi baştan söyleyin. Çekim gürültülüdür, kulaklık isteyin; son aylarda sırtüstü yatmak baş döndürürse hafif
yan yatmayı isteyin. Üzerinizdeki metalleri çıkarın, kalp pili ve protezi bildirin. Emzirirken ilaçlı MR'dan sonra bile
emzirmeye ara vermek çoğunlukla gerekmez.

## gebelikte-bagirsak-iltihabi
anahtar: (crohn|ulseratif kolit|\bkolit|irritabl|huzursuz bagirsak|\bibs\b)\w*[a-z ]{0,20}
baglam: gebe|hamile|emzir
kaynak: NHS; genel bilgi
Crohn hastalığı ve ülseratif kolitte gebe kalmak için en iyi zaman hastalığın en az 3–6 aydır sakin olduğu dönemdir; o
zaman gebelik çoğunlukla sorunsuz geçer. İlacı kendiniz kesmeyin: alevlenme bebeğe ilaçların çoğundan daha zararlıdır.
Metotreksat ise gebelikten aylar önce bırakılır. Folik asit ve demir için doktorunuza sorun. Doğum biçimini makat
çevresindeki hastalık belirler. Huzursuz bağırsakta ise az ve sık yemek, su ve yürüyüş yeter. Kanlı ishal, ateş, kilo
kaybı ya da şiddetli karın ağrısında hemen gidin.

## gebelikte-bobrek-hastaligi
anahtar: bobre[kg]\w*[a-z ]{0,12}(hasta|yetmez|nakl|tek\b)\w*[a-z ]{0,20}|tek bobre\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: bebe[kg]\w* bobre|bebe\w*[a-z ]{0,15}bobre
kaynak: NHS; genel bilgi
Böbrek hastalığı olan kadın gebe kalabilir, ama gebelikten önce nefroloji ve perinatoloji uzmanıyla konuşmalıdır. Hafif
hastalıkta sonuç çoğunlukla iyidir; ilerlemiş hastalıkta gebelik zehirlenmesi, erken doğum ve böbreğin kötüleşmesi
olasılığı artar. Bazı tansiyon ilaçları (ACE engelleyiciler gibi) bebeğe zararlıdır, değiştirilir. Tansiyon, kreatinin
ve idrar proteini sık izlenir. Tek böbreği sağlam çalışan kadınlar çoğunlukla sorunsuz gebelik geçirir. Ağrı kesici
kullanmayın. Yüzde şişme, baş ağrısı, idrarın azalması ya da yan ağrısıyla ateşte hemen gidin.

## gebelikte-karaciger-yaglanmasi
anahtar: karaciger\w*[a-z ]{0,20}(yag|enzim|deger|yuksel)\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: ciger ye
uyari: Son üç ayda kusma, sağ üst karın ağrısı, sararma ya da uyku hâli olursa hemen hastaneye gidin.
kaynak: arka plan: gebelikte karaciğer hastalıkları derlemeleri
Gebelikten önce olan basit karaciğer yağlanması yaygındır; gebelik şekeri ve yüksek tansiyon olasılığını artırır,
dengeli beslenme ve yürüyüşle izlenir. Gebeliğin akut yağlı karaciğeri ise bambaşkadır: çok nadir ama çok ağırdır, son
üç ayda başlar ve bebeğin hemen doğurtulmasını gerektirir. Karaciğer enzimlerinin yükselmesi ayrıca gebelik kolestazı,
gebelik zehirlenmesi, hepatit ya da ilaçtan olabilir; nedeni mutlaka araştırılır. İlaç, bitkisel ürün ve kapsül
kullanıyorsanız söyleyin, bir bölümü karaciğere zararlıdır.

## gebelik-kolestazi
anahtar: (kolestaz|safra asit)\w*[a-z ]{0,20}
uyari: Bebeğin hareketleri azalırsa ertesi günü beklemeden hemen hastaneye gidin.
kaynak: RCOG
Gebelik kolestazı, safra akışının yavaşlayıp safra asitlerinin kanda yükselmesidir. Çoğunlukla son üç ayda, avuç içi ve
ayak tabanında başlayan, gece artan, döküntüsüz kaşıntı yapar. Anneye kalıcı zarar vermez, ama safra asidi çok
yükselirse bebek için risk artar. Kan tahlili düzenli yinelenir; doğumun zamanı safra asidi düzeyine göre çoğunlukla
35–40. haftalar arasında planlanır. Serin duş, ince giysi ve doktorun yazacağı ilaç kaşıntıyı hafifletir. Doğumdan
sonra birkaç haftada geçer, sonraki gebelikte yineleyebilir. İdrar koyulaşır, göz sararırsa bildirin.

## gebelikte-pihti
anahtar: (pihti|emboli|tromboz|\bdvt\b)\w*[a-z ]{0,20}
baglam: gebe|hamile|lohusa|dogum
haric: pihtilasma hucre|parca|lohusalikta pihti|igne
uyari: Tek bacakta şişme, ağrı ya da kızarıklıkta hemen hastaneye gidin; ani nefes darlığı ya da göğüs ağrısında 112'yi arayın.
kaynak: NHS; RCOG
Gebelikte ve doğumdan sonraki 6 haftada kan daha kolay pıhtılaşır; yine de pıhtı gebelerin yalnızca binde bir ikisinde
görülür. Çoğu sol bacakta olur. Önceki pıhtı, fazla kilo, sezaryen, uzun hareketsizlik, ikiz gebelik, 35 yaş üstü ve
sigara riski artırır; riskliyseniz kan sulandırıcı iğne önerilebilir, bu iğne plasentadan geçmez. Uzun yolda iki saatte
bir yürüyün, bol su için, bacak bacak üstüne atmayın, yatakta ayak bileğinizi oynatın. Tedavi bebeğe zarar vermeden
yapılır.

## erken-dogum-oykusu
anahtar: (erken dog\w*|premature)[a-z ]{0,20}(tekrar|yine|onceki|sonra)\w*[a-z ]{0,20}|(onceki|ilk) (gebeli|hamileli|dogum)\w*[a-z ]{0,15}erken dog\w*[a-z ]{0,20}
kaynak: ACOG
Bir kez erken doğum yapanda yineleme olasılığı artar, ama sonraki gebeliklerin çoğu zamanında doğumla biter. Yeni
gebeliğe başlamadan ya da ilk haftalarda doktorunuza önceki doğumun haftasını ve nedenini anlatın. 16–24. haftalar
arasında rahim ağzı uzunluğu vajinal ultrasonla izlenir; kısalırsa progesteron ya da dikiş önerilebilir. İki gebelik
arasında en az 18 ay bırakmak, sigarayı kesmek, idrar yolu ve vajina enfeksiyonunu tedavi ettirmek riski azaltır. Tam
yatak istirahati yararlı bulunmamıştır. Düzenli sancı, bel baskısı ya da su gelmesinde hemen gidin.

## preeklampsi-oykusu
anahtar: (preeklampsi|gebelik zehirlenmesi|zehirlenmesi)\w*[a-z ]{0,20}(tekrar|yine|onceki|oldum|gecir)\w*[a-z ]{0,20}|onceki[a-z ]{0,20}(preeklampsi|zehirlenme)\w*[a-z ]{0,20}
haric: gida|besin|yemek
kaynak: ACOG; NHS
Önceki gebeliğinde preeklampsi geçiren kadınların yaklaşık altıda birinde yineler; ilki erken haftalarda başladıysa
olasılık daha yüksektir. Gebe kalınca hemen haber verin: 12. haftadan itibaren düşük doz aspirin riski azaltır, bunu
doktor başlatır. Gebelik öncesinde tansiyon, kilo ve böbrek değerleriniz ölçülsün. Gebelikte evde tansiyon ölçün,
kontroller sık yapılır. Baş ağrısı, görme bozukluğu, kaburga altı ağrısı ve ani şişmede hemen gidin. Preeklampsi
ileride tansiyon ve kalp hastalığı riskini artırır; her yıl tansiyonunuza baktırın.

## gebelikte-aspirin
anahtar: (aspirin|coraspin|ecopirin|baby ?prin)\w*[a-z ]{0,20}
baglam: gebe|hamile
kaynak: ACOG; NHS
Gebelikte düşük doz aspirin, gebelik zehirlenmesi riski yüksek olanlara doktor tarafından yazılır: önceki preeklampsi,
kronik tansiyon, diyabet, böbrek hastalığı, lupus, ikiz gebelik gibi. Çoğunlukla 12. haftadan sonra başlanır, son
haftalarda doktorun söylediği zamanda bırakılır. Bu miktar bebeğe zarar vermez. Ağrı ya da ateş için normal aspirin ise
gebelikte kullanılmaz. Kendiniz başlamayın ve yazıldıysa kendiniz kesmeyin. Mide ülseri, kanama hastalığı ya da aspirin
alerjiniz varsa söyleyin. Kanama ya da siyah kaka olursa hemen başvurun.

## progesteron-destegi
anahtar: progesteron\w*[a-z ]{0,20}|(fitil|hap)\w*[a-z ]{0,15}dusuk onle\w*[a-z ]{0,20}
baglam: gebe|hamile|dusuk|progesteron
kaynak: ACOG; NHS
Progesteron gebeliği destekleyen hormondur. Tüp bebek sonrasında, daha önce düşük yapıp bu gebelikte kanaması olanlarda
ve rahim ağzı kısa olanlarda erken doğumu azaltmak için fitil, jel, hap ya da iğne olarak yazılır. Her gebeye gerekmez,
hiç düşük yaşamamış kadında yararı gösterilmemiştir. Bebekte sakatlık yapması beklenmez. Uyku hâli, göğüs gerginliği,
vajinada beyaz akıntı ya da yağlı kalıntı yapabilir. Ne zaman bırakılacağını doktor söyler, birden kendiniz kesmeyin.
Bir kullanımı unutursanız çift almak yerine doktora ya da eczacıya sorun. Kanama artarsa başvurun.

## gebelikte-dokuntu-pupp
anahtar: (\bpupp|catla\w*[a-z ]{0,20}(kasin|kabar|dokuntu)|(karnim|gobe)\w*[a-z ]{0,20}(kabarci|dokuntu|kizarik)|kasintili\w* (kabar|dokuntu))\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: meme|gogus
kaynak: NHS; genel bilgi
Son üç ayda çatlakların içinde başlayan, göbeği çoğunlukla koruyan, uyluklara yayılan çok kaşıntılı kırmızı
kabarıklıklara PUPP denir. İlk gebelikte ve ikizlerde sıktır, bebeğe zarar vermez, doğumdan sonra birkaç haftada iz
bırakmadan geçer. Serin duş, parfümsüz nemlendirici, pamuklu giysi rahatlatır; doktor gebelikte kullanılabilen krem ya
da alerji ilacı yazabilir. Göbeğin içinden başlayan, su dolu kabarcıklı döküntü başka bir hastalık olabilir, gösterin.
Döküntüsüz, avuç içi ve tabanda kaşıntı ise karaciğer testi gerektirir, bekletmeyin.

## gebelikte-bagirsak-paraziti
anahtar: (parazit|kil kurdu|solucan|kurt dus)\w*[a-z ]{0,20}
baglam: gebe|hamile
kaynak: CDC; genel bilgi
Gebelikte kıl kurdu ve çoğu bağırsak paraziti bebeğe geçmez ve acil değildir. İlaç gerekip gerekmediğine doktor karar
verir; ilk üç ayda çoğunlukla ilaçsız temizlik önlemleri yeğlenir, sonra güvenli seçenekler kullanılabilir. Eczaneden
kendiniz parazit ilacı, sarımsak kürü ya da bitkisel karışım almayın. Tırnakları kısa kesin, sabah duş alın, iç
çamaşırı ve çarşafı sık ve sıcak yıkayın, tuvaletten sonra ellerinizi fırçalayın; evdeki herkes aynısını yapsın.
Kansızlık, kilo kaybı, kanlı ishal ya da şiddetli karın ağrısı varsa dışkı tahlili için başvurun.

## gebelikte-yuksek-rakim
anahtar: (rakim|yuksek yer|yayla|dagda|dag evi)\w*[a-z ]{0,20}
baglam: gebe|hamile
kaynak: ACOG; genel bilgi
Sorunsuz gebelikte 2.500 metreye kadar olan yerlere, yaylalara kısa süreli gitmek çoğunlukla güvenlidir. İlk bir iki
gün dinlenin, bol su için, ağır yürüyüş yapmayın; baş ağrısı ve nefes darlığı olursa aşağı inin. Daha yüksek yerlere
çıkmak ve orada spor yapmak önerilmez. Kansızlık, yüksek tansiyon, kalp ya da akciğer hastalığı, büyümesi yavaş bebek
ya da plasenta sorunu varsa önce doktorunuza sorun. Yola çıkmadan en yakın hastaneyi öğrenin. Kaynatılmamış süt ve taze
peynirden, kene için otların arasından kaçının.

## gebelikte-burun-spreyi
anahtar: burun (sprey|damla|acici|fis)\w*[a-z ]{0,20}|deniz suyu sprey\w*[a-z ]{0,20}
baglam: gebe|hamile
kaynak: NHS
Gebelikte burun tıkanıklığında ilk seçenek tuzlu su (serum fizyolojik ya da deniz suyu) spreyidir; istediğiniz sıklıkta
kullanabilirsiniz. Burun açan ilaçlı spreyler damarları büzer: doktora sormadan kullanmayın, hele tansiyonunuz
yüksekse. Birkaç günden uzun kullanılırsa tıkanıklığı artırıp alışkanlık yapar. Kortizonlu burun spreylerinin bir
bölümü alerjide doktor önerisiyle kullanılabilir. Başınızı yüksekte tutun, odayı nemlendirin, ılık duş alın. Hap
biçimindeki soğuk algınlığı ilaçlarından kaçının. Ateş, sarı-yeşil akıntı ve yüz ağrısı varsa muayene olun.

## gebelikte-oksuruk-surubu
anahtar: (oksuruk|sogu[kg] algin|grip) (surub|ilac|hap|pastil)\w*[a-z ]{0,20}|pastil\w*[a-z ]{0,20}
baglam: gebe|hamile
kaynak: NHS
Gebelikte öksürük şurubunu ve soğuk algınlığı ilacını kendiniz seçmeyin: çoğunda birden çok etken madde, burun açıcı,
alkol ya da bitkisel karışım bulunur. Önce ılık su, ballı limonlu ılık içecek, tuzlu suyla gargara, buharlı banyo ve
başı yüksekte yatmak denenir. Boğaz pastilini de eczacıya sorup alın, sürekli kullanmayın. Hangi ilacın uygun olduğunu
haftanızı söyleyerek doktora sorun. Üç haftayı geçen öksürük, nefes darlığı, göğüs ağrısı, kanlı balgam ya da 38 derece
ve üzeri ateşte muayene olun.

## gebelikte-alerji-ilaci
anahtar: (alerji|antihistamin|saman nezle)\w*[a-z ]{0,15}(ilac|hap|igne|surub|nezle|ne yap|oldu|var)\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: bebe|cocu
kaynak: NHS; ACOG
Gebelikte saman nezlesi ve alerji için güvenle kullanılan ilaçlar vardır; hangisinin uygun olduğunu doktorunuz seçer,
evdeki ilaca kendiniz başlamayın. İlaçsız da rahatlayabilirsiniz: burnu tuzlu suyla yıkamak, polen saatlerinde
pencereyi kapalı tutmak, dışarıdan gelince duş almak, yatak örtülerini sıcak suda yıkamak, sigara dumanından kaçınmak.
Alerji aşısına önceden başladıysanız çoğunlukla sürdürülür, gebelikte yeni başlanmaz. Alerji astımınızı artırıyorsa
tedaviyi aksatmayın. Dudak ve dil şişmesi, nefes darlığı ya da yaygın kurdeşen acildir, 112'yi arayın.

## gebelikte-mide-ilaci
anahtar: (mide (ilac|hap|surub|koruyucu)|gaviscon|antiasit|karbonat|rennie|talcid)\w*[a-z ]{0,20}
baglam: gebe|hamile
kaynak: NHS
Gebelikte mide yanmasında önce az ve sık yemek, yatmadan 3 saat önce yemeyi bırakmak, yastığı yükseltmek ve yağlı,
acılı yemeği azaltmak denenir. Yetmezse aljinat ya da kalsiyum içeren mide şurupları çoğunlukla ilk seçenektir; asit
azaltan hapları gerekirse doktor yazar. Karbonatlı su içmeyin: çok sodyum içerir, tansiyonu ve şişliği artırabilir.
Mide ilacını demir hapından en az 2 saat ayrı alın. Kaburga altında şiddetli ağrı, baş ağrısı, kanlı kusma ya da siyah
kaka mide yanması sayılmaz, hemen gidin.

## bilmeden-ilac-kullanma
anahtar: (bilmeden|farkinda olmadan|haberim yok|ogrenmeden)[a-z ]{0,25}(ilac|antibiyoti|hap|agri kesici|roaccutane|asi)\w*[a-z ]{0,20}|(ilac|antibiyoti|hap)\w*[a-z ]{0,20}(bilmeden|farkinda olmadan)\w*[a-z ]{0,20}
baglam: gebe|hamile
kaynak: NHS; genel bilgi
Gebe olduğunuzu bilmeden aldığınız ilaç çoğu zaman bebeğe zarar vermez. Adet gecikmesinden önceki ilk iki haftada bebek
ya hiç etkilenmez ya da gebelik tutunmaz; organların oluştuğu 5–10. haftalar daha duyarlıdır. İlacın adını, ne zaman ve
kaç gün aldığınızı yazıp doktorunuza gösterin, telaşla gebeliği sonlandırma kararı vermeyin. İzotretinoin (sivilce
ilacı), bazı epilepsi, tansiyon ve kan sulandırıcı ilaçlar gerçekten risklidir; bunları alıyorsanız aynı gün arayın.
Sürekli ilacınızı sormadan kesmeyin. Bundan sonra her ilacı önce sorun.

## gebelikte-nikotin-ve-elektronik-sigara
anahtar: (nikotin|elektronik sigara|\be sigara|\bpuf\b|buharli sigara|isitilan tutun|nargile)\w*[a-z ]{0,20}
baglam: gebe|hamile|emzir
kaynak: NHS; CDC
Gebelikte elektronik sigara ve nargile güvenli değildir: elektronik sigarada nikotin ve başka maddeler vardır, nargile
dumanı sigaradan çok karbonmonoksit verir. En iyisi hepsini bırakmaktır; ALO 171 Sigara Bırakma Hattı ücretsiz destek
verir. Kendi başınıza bırakamıyorsanız doktor nikotin bandı ya da sakızını değerlendirebilir; bunlar sigara içmeyi
sürdürmekten daha az zararlıdır, ama yalnız doktor önerisiyle kullanılır. Bırakma hapları gebelikte önerilmez. Hangi
haftada bırakırsanız bırakın bebeğin kilosu ve oksijeni için yararlıdır. Evde kimse içmesin.

## gebelikte-maden-suyu
anahtar: (maden su|\bsoda\b|mineralli su|gazli su)\w*[a-z ]{0,20}
baglam: gebe|hamile|emzir
kaynak: genel bilgi
Gebelikte sade maden suyu içilebilir; kalsiyum ve magnezyum içerir, bulantı ve hazımsızlıkta rahatlatabilir. Günde bir
iki şişe çoğu kadın için yeterlidir, asıl içeceğiniz su olsun. Etiketine bakıp sodyumu düşük olanı seçin; tansiyonunuz
yüksekse, böbrek hastalığınız ya da belirgin şişliğiniz varsa doktorunuza sorun. Gazı mide yanmasını ve şişkinliği
artırırsa bırakın. Meyveli olanların çoğu şeker içerir, gebelik şekerinde içmeyin. Karbonatla evde yapılan soda
önerilmez. Şişelenmiş ve kapağı kapalı olanı alın.

## gebelikte-mayonez-ve-yumurta
anahtar: (mayonez|rafadan|az pismis yumurta|cig yumurta|kayisi kivam|tiramisu|pose yumurta|yumurta\w*[a-z ]{0,15}(ye|pis))\w*[a-z ]{0,20}
baglam: gebe|hamile
kaynak: NHS; CDC
Gebelikte çiğ, rafadan ve kayısı kıvamı yumurta yenmez, çünkü salmonella olabilir. Sarısı ve beyazı katılaşana kadar
pişmiş yumurta ise yenir; protein ve kolin için çok değerlidir. Market rafındaki kapalı mayonez pastörize yumurtayla
yapılır, yenebilir. Ev yapımı mayonez, çiğ yumurtalı tiramisu, mus ve kek hamurundan kaçının; lokantada sosun nasıl
yapıldığını sorun. Yumurtayı buzdolabında saklayın, kırık olanı kullanmayın, dokununca ellerinizi yıkayın. Bir kez
rafadan yediyseniz telaşlanmayın; ateş, ishal ya da kusma başlarsa doktora gidin.

## gebelikte-peynir
anahtar: (kuflu|rokfor|taze|beyaz|lor|tulum|koy|keci|krem|labne|hellim|kasar)\w* peynir\w*[a-z ]{0,20}|peynir\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: aserm
kaynak: NHS; CDC
Gebelikte pastörize sütten yapılmış beyaz peynir, kaşar, lor, labne, krem peynir ve hellim yenebilir; protein ve
kalsiyum sağlar. Çiğ sütten yapılan köy peyniri ve etiketinde pastörize yazmayan taze peynirden kaçının: listeria ve
brusella taşıyabilir. Rokfor gibi küflü yumuşak peynirler ancak iyice, kaynayana kadar pişirilirse yenir. Peyniri
kapalı ambalajda alın, buzdolabında saklayın. Tuzluysa suda bekletin. Çiğ süt peyniri yediyseniz telaşlanmayın; izleyen
haftalarda ateş, kas ağrısı ya da ishal olursa doktora yediğinizi söyleyerek başvurun.

## gebelikte-dondurma-ve-tatli
anahtar: (dondurma|cikolata|tatli|baklava|sutlac|pasta)\w*[a-z ]{0,15}(ye|zarar|olur|isti)\w*[a-z ]{0,20}|(dondurma|cikolata)\w*[a-z ]{0,20}
baglam: gebe|hamile
haric: aserm|cinsiyet|kabak
kaynak: NHS; genel bilgi
Gebelikte pastörize sütle yapılmış ambalajlı dondurma yenebilir; açıkta satılan, eriyip yeniden donmuş ve makineden
çıkan yumuşak dondurmada temizlik belirsizdir, güvenilir yer seçin. Çikolata da az miktarda yenir, içindeki kafeini
günlük hesaba katın. Tatlının bebeğe doğrudan zararı yoktur, ama fazla kilo ve gebelik şekeri olasılığını artırır: her
gün yerine arada, küçük porsiyon ve yemekten hemen sonra yiyin. Sütlü tatlı ve meyve iyi seçenektir. Çiğ yumurtalı
pastadan kaçının. Gebelik şekeriniz varsa diyetisyeninize sorun.

## gebelikte-ananas-ve-papaya
anahtar: (ananas|papaya|tropikal meyve)\w*[a-z ]{0,20}
baglam: gebe|hamile
kaynak: genel bilgi
Gebelikte ananas yenebilir: normal porsiyonun düşük ya da erken doğum yaptığı gösterilmemiştir. İçindeki bromelain daha
çok sapındadır ve miktarı çok azdır; doğumu başlatması da beklenmez. Çok yenirse ekşiliği ağzı ve mideyi yakabilir,
ishal yapabilir. Olgun papaya da yenebilir, ham (yeşil) papaya ise kasılma yapabileceği için önerilmez. Bütün meyveleri
akan suda iyi yıkayıp soyun, kesilmiş hazır meyve almayın. Ananas özü içeren hapları kullanmayın. Yedikten sonra
dudakta şişme ya da döküntü olursa alerji olabilir, doktora başvurun.

## ahududu-yapragi-cayi
anahtar: ahududu yapra\w*[a-z ]{0,20}|frambuaz yapra\w*[a-z ]{0,20}
kaynak: genel bilgi
Ahududu yaprağı çayının doğumu kolaylaştırdığı söylenir, ama bunu gösteren sağlam kanıt yoktur ve güvenliği de iyi
araştırılmamıştır. Rahimde kasılmayı artırabileceği düşünüldüğü için ilk aylarda içilmez; son haftalarda da ancak
doktorunuza ya da ebenize sorarak içilmelidir. Önceki sezaryen, erken doğum öyküsü, kanama, ikiz gebelik ya da yüksek
tansiyon varsa hiç kullanmayın. Açıkta satılan bitkilerin karışık ve kirli olabileceğini unutmayın. Meyvesi ise güvenle
yenir. Doğuma hazırlık için yürümek, perine masajı ve nefes çalışması daha güvenlidir.

## gebelikte-sut-et-yiyememe
anahtar: (sut|yogurt|et|tavuk|yumurta) (sevmi|yiyemi|icemi|midem kaldir|kokusu)\w*[a-z ]{0,20}
baglam: gebe|hamile
kaynak: NHS; genel bilgi
Gebelikte süt ya da et canınız istemiyorsa kendinizi zorlamayın, yerine geçecek besin vardır. Süt yerine yoğurt, ayran,
kefir, peynir, sütlaç; bunlar da olmuyorsa kalsiyum eklenmiş bitkisel süt, susam ve yeşil yapraklı sebze. Et yerine
yumurta, mercimek, nohut, kuru fasulye, iyi pişmiş balık; yanında limon ya da biber demirin emilimini artırır. Et
kokusu rahatsız ediyorsa başkası pişirsin, soğuk ya da çorbada deneyin. İlk aylardaki tiksinme çoğunlukla geçer.
Aylarca hiç yiyemiyorsanız demir, B12 ve kalsiyum için doktorunuza sorun.

## sezaryen-sonrasi-normal-dogum
anahtar: (ssvd|vbac|sezaryen\w* sonra\w* normal|sezaryen\w*[a-z ]{0,20}(sonra|oldum)[a-z ]{0,20}normal dog|ikinci\w*[a-z ]{0,15}normal dog)\w*[a-z ]{0,20}
kaynak: RCOG; FIGO
Bir kez alttan enine kesiyle sezaryen olan kadınların çoğu normal doğumu deneyebilir. Deneyen her 100 kadının yaklaşık
60–75'i normal doğurur, ötekilerde yeniden sezaryen yapılır. En önemli risk dikişin açılmasıdır: yaklaşık 200 doğumda
bir görülür, bu yüzden acil sezaryen yapılabilen hastanede ve sürekli izlemle denenir. Dikey kesi, rahim yırtılması
öyküsü ya da plasentanın yolu kapatması varsa önerilmez. Önceki ameliyat notunuzu alın, erken haftalarda doktorunuzla
konuşun. Sancıyla birlikte geçmeyen karın ağrısında hemen haber verin.

## sezaryen-yara-bakimi
anahtar: (sezaryen|ameliyat)\w*[a-z ]{0,20}(yara|dikis|iz|kesi)\w*[a-z ]{0,25}|dikis\w*[a-z ]{0,20}(akinti|acildi|kokuyor|iltihap)\w*[a-z ]{0,20}
baglam: sezaryen|dogum
haric: kac kere|kac kez
uyari: Yarada artan kızarıklık, akıntı, kötü koku, açılma ya da ateş olursa aynı gün hastaneye gidin.
kaynak: NHS
Sezaryen yarasını her gün suyla yıkayıp temiz havluyla hafifçe bastırarak kurulayın; krem, pudra ve antiseptik
sürmeyin. Karnınız sarkıyorsa kıvrımı kuru tutun, bol ve yüksek belli pamuklu çamaşır giyin. Dikiş kendiliğinden
erimiyorsa 5–7. günde alınır. Öksürürken ve kalkarken yaraya yastıkla bastırın. 6 hafta bebeğinizden ağır bir şey
kaldırmayın. İz çevresinde aylarca süren uyuşukluk, kaşıntı ve çekilme olağandır, tam iyileşince ize hafif masaj
yapılabilir. Yıllar sonra adet zamanı ağrıyan sertlik olursa doktora gösterin.

## sezaryen-sonrasi-gaz-yurume-yemek
anahtar: sezaryen\w*[a-z ]{0,20}(gaz|yuru|ayaga|ne ye|yemek|kabiz|beslen)\w*[a-z ]{0,20}
haric: emzir
kaynak: NHS
Sezaryenden sonra ilk saatlerde, çoğunlukla 6–12 saat içinde birinin yardımıyla ayağa kalkılır; erken yürümek hem gazı
çıkarır hem pıhtıyı önler. Doktor izin verince su, çorba, yoğurt ve hafif yemekle başlanır, gaz çıkana kadar beklemek
çoğunlukla gerekmez. Yatakta dizlerinizi sağa sola çevirin, ayak bileklerinizi oynatın, az ve sık yiyin; ilk günler
baklagil, lahana ve gazlı içeceği azaltın. Omuz ağrısı da gazdan olabilir. Kabızlığa karşı su, kayısı ve lif alın.
Karın gerilip sertleşir, kusma olur ya da hiç gaz çıkmazsa bildirin.

## kac-kez-sezaryen
anahtar: kac (kere|kez|defa|tane)[a-z ]{0,12}sezaryen\w*[a-z ]{0,20}|(ucuncu|dorduncu|besinci|3|4|5)\.? sezaryen\w*[a-z ]{0,20}|sezaryen\w*[a-z ]{0,15}(kac (kere|kez|cocuk)|sinir)\w*[a-z ]{0,20}
kaynak: RCOG; ACOG
Kaç kez sezaryen olunabileceğinin kesin bir sınırı yoktur, ama her ameliyatla risk artar: karın içinde yapışıklık,
kanama, mesane yaralanması ve plasentanın eski dikişe yapışması. Bu artış özellikle üçüncü sezaryenden sonra
belirgindir. Yeni gebelik düşünüyorsanız önceki ameliyat notunu doktora gösterin, yapışıklık ve dikiş yerini konuşun;
iki doğum arasında en az 18 ay bırakın. Gebelikte plasentanın yerine erken baktırın ve kan bulunan bir hastanede doğum
planlayın. Bir sezaryenden sonra normal doğum da bir seçenek olabilir.

## sezaryende-anestezi-ve-hazirlik
anahtar: sezaryen\w*[a-z ]{0,15}(anestezi|narkoz|spinal|uyut|ac kal|once|hazirlik|nasil yapil)\w*[a-z ]{0,20}|(anestezi|narkoz)\w*[a-z ]{0,15}sezaryen\w*[a-z ]{0,20}
kaynak: NHS; ACOG
Planlı sezaryenin çoğu belden uyuşturmayla yapılır: uyanık olursunuz, ağrı duymazsınız, çekiştirme hissedersiniz ve
bebeğinizi hemen görürsünüz. Genel anestezi acil durumlarda ya da belden uyuşturma yapılamadığında kullanılır; bebek
hızla çıkarıldığı için çoğunlukla zarar görmez. Ameliyattan 6–8 saat önce yemek kesilir, berrak suya ne zamana kadar
izin verildiğini hastane söyler. Takı, oje ve protezi çıkarın, kendiniz tıraş olmayın. Alerjinizi, ilaçlarınızı ve kan
sulandırıcıyı bildirin. Ameliyat yaklaşık 45 dakika, bebeğin çıkması 5–10 dakika sürer.

## epidural-yan-etki
anahtar: epidural\w*[a-z ]{0,15}(yan etki|zarar|risk|felc|tehlike|bel agri|sakat)\w*[a-z ]{0,20}
kaynak: ACOG; NHS
Epiduralin sık görülen etkileri geçicidir: tansiyon düşmesi, titreme, kaşıntı, bacaklarda ağırlık, idrarı yapamama ve
bazen ateş. Yaklaşık yüzde birinde günlerce süren, otururken artan baş ağrısı olur, tedavisi vardır. Kalıcı sinir
hasarı çok nadirdir, uzun süren bel ağrısı yaptığı da gösterilmemiştir. Bebeğe geçen miktar çok azdır. Sezaryen
olasılığını artırmaz, itme süresini biraz uzatabilir. Kan sulandırıcı, düşük trombosit ya da belde enfeksiyon varsa
yapılamayabilir. Sonrasında bacakta süren güçsüzlük, uyuşma, ateşle bel ağrısı olursa hemen bildirin.

## epizyotomi
anahtar: (epizyotomi|epizyo|dogum\w* kesi|kesi (yapil|atil|sart))\w*[a-z ]{0,20}
haric: sezaryen
kaynak: DSÖ; NHS
Epizyotomi, bebek çıkarken vajina girişine yapılan küçük kesidir ve her doğumda gerekmez; Dünya Sağlık Örgütü rutin
yapılmasını önermez. Bebeğin hızla çıkması gerektiğinde ya da vakum, forseps kullanılırken yapılabilir, uyuşturularak
kesilir ve kendiliğinden eriyen dikişle kapatılır. İsteğinizi doğum planına yazın ve önceden konuşun. 34. haftadan
sonra perine masajı, doğumda ılık kompres ve yavaş itmek yırtık olasılığını azaltır. Kesi yeri 2–4 haftada iyileşir.
Artan ağrı, kötü koku, akıntı ya da ateş olursa hastaneye gösterin.

## dogumda-yeme-icme
anahtar: dogum\w*[a-z ]{0,15}(ye(yip|mek|nir|sem)|ic(ebil|mek|ilir)|su ic|ac mi|bir sey)\w*[a-z ]{0,20}|sanci\w*[a-z ]{0,12}(yemek|yiyebil|ne ye|su ic|bir sey)\w*[a-z ]{0,20}
haric: dogumdan sonra|dogum sonra|sonrasi|kolay
kaynak: DSÖ; NHS
Sorunsuz ilerleyen normal doğumda su ve berrak içecek içebilir, canınız isterse hafif bir şey yiyebilirsiniz: tost,
muz, çorba, yoğurt, hurma. Evdeki erken sancılarda yemek güç verir. Doğum hızlanınca iştah çoğunlukla azalır, o zaman
yudum yudum su içmek yeter. Yağlı ve ağır yemek kusturabilir. Epidural takıldıysa, sezaryen olasılığı yüksekse ya da
ilaç veriliyorsa ekip yemeyi kesmenizi isteyebilir; hastanenizin kuralını önceden sorun. İki saatte bir idrara çıkın.
Kusuyor, ağzınız kuruyor ya da çok halsizseniz söyleyin, damardan sıvı verilebilir.

## dogum-pozisyonlari
anahtar: (dogum\w*[a-z ]{0,15}(pozisyon|comel|ayakta|yan yat)|comelerek dog)\w*[a-z ]{0,20}
haric: emzir|sonra
kaynak: DSÖ; NHS
Doğumda tek doğru duruş yoktur; dik durmak, çömelmek, dört ayak üzerinde ya da yan yatmak sırtüstü yatmaktan çoğunlukla
daha rahattır. Dik duruşta yer çekimi yardım eder, leğen kemiği biraz daha açılır. Bel ağrısında dört ayak, yorgunlukta
yan yatış iyi gelir; yan yatış yırtığı da azaltabilir. Sancıda yürüyün, topun üzerinde sallanın, eşinize yaslanın,
yarım saatte bir duruş değiştirin. Epidural varsa yatakta yan dönerek sürdürün. Bebeğin kalp atışı izleniyorsa ebeye
hangi duruşların uygun olduğunu sorun. İsteğinizi doğum planına yazın.

## cati-darligi
anahtar: \bcati\w*[a-z ]{0,10}(dar|muayene|uygun)\w*[a-z ]{0,20}|(legen|kalca)\w* dar\w*[a-z ]{0,20}|bas\w* catiya\w*[a-z ]{0,20}
baglam: dogum|gebe|hamile|cati|bebe
haric: ev|akan|tamir|kalca cik
kaynak: ACOG; genel bilgi
"Çatı darlığı" leğen kemiğinin bebeğin başına göre dar olmasıdır ve doğumdan önce kesin anlaşılamaz. Muayene, boy, ayak
numarası ya da film buna güvenilir yanıt vermez; doğumda leğen eklemleri gevşer, bebeğin başı da biçim alır. Bu yüzden
çoğunlukla en iyi sınama doğumun kendisidir: sancılar güçlü olduğu halde saatlerce açılma ya da ilerleme olmazsa
sezaryene karar verilir. Geçirilmiş leğen kırığı ya da belirgin iskelet hastalığı varsa önceden planlanır. İri bebek
tahmini de tek başına kesin neden değildir. Dik durmak ve hareket etmek yardımcı olur.

## dogumda-kaka-yapma
anahtar: (dogum\w*|ikin\w*)[a-z ]{0,15}kaka\w*[a-z ]{0,10}(yap|kac|gel)\w*[a-z ]{0,20}
haric: bebe\w* kaka|sonra
kaynak: genel bilgi
Doğumda ıkınırken biraz kaka yapmak çok yaygındır ve utanılacak bir şey değildir: bebeğin başı bağırsağa bastırır ve
itmek için aynı kaslar kullanılır. Ebeler bunu her gün görür, sessizce siler geçer; hatta doğru yere ittiğinizi
gösterir. Kakanızı tutmaya çalışmak itmeyi zorlaştırır. Lavman yapılması gerekmez, Dünya Sağlık Örgütü rutin lavmanı
önermez. Sancılar başlayınca tuvalete gitmek yeterlidir. Eşinizin görmesinden çekiniyorsanız başınızın yanında
durmasını isteyin. Kuvvetli kaka hissi doğumun çok yaklaştığını gösterebilir, hemen ebeye haber verin.

## dogum-sonrasi-kanama
anahtar: (atoni|dogum\w*[a-z ]{0,10}(sonra|asir)\w*[a-z ]{0,12}(kanama\w* (neden|risk|dur|cok|asiri)|kan kayb)|rahim toparla)\w*[a-z ]{0,20}
haric: adet
uyari: Saatte bir pedi dolduran kanama, iri pıhtı, baş dönmesi ya da çarpıntıda hemen 112'yi arayın.
kaynak: DSÖ; NHS
Doğum sonrası ağır kanama en çok rahmin yeterince kasılmamasından (atoni) olur; kalan plasenta parçası, yırtık ve
pıhtılaşma bozukluğu öteki nedenlerdir. Çoğu ilk 24 saatte görülür, ama 6 haftaya kadar olabilir. Korunmak için bebek
doğar doğmaz rahmi kasan iğne yapılır, rahim üstten yoklanır, erken emzirme önerilir. İkiz, iri bebek, uzun doğum,
önceki kanama ve kansızlık riski artırır; önceden söylerseniz kan ve ekip hazırlanır. Kanama olursa ilaç, masaj, balon,
gerekirse ameliyatla durdurulur. Sonrasında kan sayımınıza baktırın.

## plasenta-yeme-ve-lotus-dogum
anahtar: plasenta\w*[a-z ]{0,10}(ye(mek|nir|me)|kapsul|gom|sakla|eve)\w*[a-z ]{0,20}|lotus\w*[a-z ]{0,20}
haric: yemek borusu
kaynak: CDC; genel bilgi
Plasentayı yemek ya da kapsül olarak kullanmak önerilmez: sütü artırdığı veya depresyonu önlediği gösterilmemiştir,
bebekte ağır enfeksiyona yol açan örnek bildirilmiştir. Lotus doğum, yani kordonu kesmeden plasentayı bebeğe bağlı
bırakmak da önerilmez; dolaşımı duran plasenta hızla mikrop üretir. İstenen yarar kordonu 1–3 dakika geç kesmekle
güvenle sağlanır. Plasentayı gömmek isteyen aile hastaneye önceden sormalıdır, çoğunlukla tıbbi atık sayılır. Bebekte
ateş, emmeme ya da göbek çevresinde kızarıklık olursa hemen doktora gidin.

## evde-dogum
anahtar: evde dog(um|ur|ma)\w*[a-z ]{0,20}|dogum\w* evde\w*[a-z ]{0,20}
haric: hastaneye yetis|dogumdan sonra|sonrasi
kaynak: Sağlık Bakanlığı; genel bilgi
Evde planlı doğum Türkiye'de önerilmez: ağır kanama, kordon sarkması ya da bebeğin soluk almaması dakikalar içinde
ameliyathane, kan ve yenidoğan ekibi gerektirebilir. Bunlar sorunsuz gebelikte de önceden bilinemez. Ev rahatlığını
hastaneye taşıyabilirsiniz: loş ışık, kendi yastığınız, müzik, tek kişilik oda, serbest hareket, ten tene temas ve anne
dostu hastane seçimi. İsteklerinizi doğum planına yazın, ebeyle önceden tanışın. Sancılar erken dönemdeyken evde kalmak
zaten olağandır. Doğum beklenmedik biçimde evde başlarsa hemen 112'yi arayın.

## doula
anahtar: \bdoula\w*[a-z ]{0,20}|dogum destekci\w*[a-z ]{0,20}
kaynak: DSÖ; ACOG
Doula, doğum sırasında ve öncesinde duygusal ve bedensel destek veren kişidir: nefes, duruş, masaj ve
cesaretlendirmeyle yanınızda olur. Sağlık görevlisi değildir; muayene yapmaz, bebeği doğurtmaz, ilaç vermez, tıbbi
karar almaz. Doğumda sürekli destek alan kadınların doğumu biraz daha kısa sürer, sezaryen ve ağrı kesici gereksinimi
azalır. Aynı desteği eş, anne ya da ebe de verebilir. Tutmayı düşünüyorsanız eğitimini, deneyimini, hangi günler
ulaşılabildiğini sorun ve hastanenizin odaya kaç kişi aldığını öğrenin. Doktorunuzla çelişen öneri verirse doktorunuza
danışın.

## bebegin-mekonyum-yapmasi
anahtar: mekonyum\w*[a-z ]{0,20}|(bebe\w*|anne karn\w*)[a-z ]{0,20}(suyuna |icinde |karnimda )?kaka\w*[a-z ]{0,20}|su\w* yesil gel\w*[a-z ]{0,20}
baglam: mekonyum|karn|su\w* yesil|suyuna
haric: ilk kaka
uyari: Suyunuz yeşil ya da kahverengi geldiyse beklemeden hastaneye gidin.
kaynak: ACOG; NHS
Bebek bazen doğmadan ilk kakasını (mekonyum) suya yapar; en çok günü geçen gebeliklerde görülür, su yeşil ya da
kahverengi olur. Çoğu bebek bundan etkilenmez. Az bir bölümü bu suyu akciğerine çeker ve doğunca solunum desteği
gerekebilir; bu yüzden kalp atışı yakından izlenir ve doğumda yenidoğan ekibi hazır bulunur. Bebek canlı ve ağlıyorsa
özel bir işlem yapılmaz. Doğumdan sonra hızlı soluma, inleme ya da morarma izlenir. Yoğun bakıma alınan bebeklerin çoğu
birkaç günde düzelir.

## membran-siyirma-ve-balon
anahtar: (membran\w*[a-z ]{0,8}(siyir|suyur)|membran sweep|zar siyir|(rahim agz\w*|dogum\w*|indu\w*|foley)[a-z ]{0,15}balon|sonda\w* dogum)\w*[a-z ]{0,20}
kaynak: NHS; ACOG
Zar sıyırma, doğum zamanı gelince doktorun muayenede bebeğin zarını rahim ağzından parmakla ayırmasıdır; çoğunlukla
39–41. haftalarda önerilir. Birkaç gün içinde sancıların başlama olasılığını artırır, rahatsız edebilir, sonra hafif
kanama ve kramp olabilir. Balon ise rahim ağzına yerleştirilip suyla şişirilir, saatler içinde ağzı yumuşatıp açar;
ilaç içermediği için sezaryenlilerde de yeğlenebilir. İkisi de isteğinize bağlıdır, önceden sorun. Sonrasında su
gelirse, ped dolduran kanama, ateş ya da bebeğin az oynaması olursa hemen hastaneye gidin.

## arka-yuz-gelis
anahtar: (posterior|yuzu yukari|yuzu karnima|sirti sirtima|arkadan gelis|oksiput)\w*[a-z ]{0,20}
baglam: bebe|dogum|gebe|hamile|gelis
haric: plasenta|duvar|uyu
kaynak: NHS; genel bilgi
Bebeğin başı aşağıda ama yüzü karnınıza dönükse buna arka duruş denir. Yaygındır; bebeklerin çoğu doğum sırasında
kendiliğinden döner ve normal doğar. Sancı belde yoğunlaşabilir, doğum biraz uzayabilir. Dört ayak üzerinde durmak, öne
eğilmek, topa sarılmak, yan yatmak ve bele sıcak uygulama ya da bastırarak masaj rahatlatır; bu duruşların bebeği kesin
döndürdüğü gösterilmemiştir. Epidural bir seçenektir. Bebek dönmezse ve doğum ilerlemezse elle çevirme, vakum ya da
sezaryen gerekebilir. Gebelikte bu bulgu için telaşlanmayın.

## dogumda-kalp-atisi-dusmesi
anahtar: kalp atis\w*[a-z ]{0,15}(dus|yavasla|bozul)\w*[a-z ]{0,20}|fetal (distres|sikinti)\w*[a-z ]{0,20}|bebe\w* sikintida\w*[a-z ]{0,20}
baglam: dogum|sanci|bebe|gebe|hamile
haric: benim|oturunca
uyari: Hastanedeyken bu uyarı verildiyse ekibin yönlendirmesine uyun; evdeyseniz ve bebek az oynuyorsa hemen hastaneye gidin.
kaynak: ACOG; NHS
Doğumda bebeğin kalp atışının sancıyla kısa süre yavaşlayıp toparlaması çok yaygındır; çoğunlukla başın ya da kordonun
sıkışmasındandır. Ekip önce sizi yan yatırır, sıvı verir, suni sancıyı azaltır ya da keser. Atış uzun süre düşük kalır,
sık yineler ve düzelmezse bebeğin oksijeni azalıyor olabilir: o zaman vakumla ya da acil sezaryenle hızla doğurtulur.
Kararın hızlı alınması korkutucu olabilir; doğumdan sonra ne olduğunu doktorunuzdan ayrıntılı dinlemek hakkınızdır.
Böyle doğan bebeklerin çoğu sağlıklıdır.

## hipnoz-dogum
anahtar: (hipno\w*|bilincli) dogum\w*[a-z ]{0,20}|dogum\w* hipnoz\w*[a-z ]{0,20}|hipnobirth\w*[a-z ]{0,20}
kaynak: genel bilgi
Hipnoz doğum, gevşeme, nefes, zihinde canlandırma ve olumlu cümlelerle doğum korkusunu azaltmayı öğreten bir hazırlık
yöntemidir; bilinci kaybetmek değildir. Korkuyu hafifletip kendinizi daha hazır hissettirebilir, bazı kadınlarda ağrı
kesici gereksinimini azaltabilir; doğumu ağrısız yapacağının güvencesi yoktur. Çoğunlukla 25–30. haftalarda başlanır,
evde her gün kısa alıştırma gerekir. Eğitimi ebe, doktor ya da psikolog olan birinden alın. Epidural ya da sezaryen
gerekirse başarısız sayılmazsınız, nefes yine işinize yarar. Ağır ruhsal hastalık varsa önce doktorunuza sorun.

## hastane-secimi-ve-dogum-fotografi
anahtar: hastane\w*[a-z ]{0,15}(sec|nasil bul|hangi|arastir)\w*[a-z ]{0,20}|dogum\w*[a-z ]{0,10}(fotograf|kamera|video cek)\w*[a-z ]{0,20}
baglam: dogum|gebe|hamile
haric: canta
kaynak: Sağlık Bakanlığı; genel bilgi
Hastane seçerken evinize uzaklığını, 24 saat kadın doğum, anestezi ve çocuk doktoru bulunup bulunmadığını, yenidoğan
yoğun bakımını ve kan bankasını sorun; riskli gebelikte bunlar şarttır. Sezaryen oranını, doğumda yanınızda birinin
kalıp kalamayacağını, serbest hareket ve epidural olanağını, bebeğin sizinle aynı odada kalmasını öğrenin. "Bebek
dostu" ve "anne dostu" unvanı iyi işarettir. 30. hafta civarında gidip görün. Fotoğraf ya da video için hastaneden ve
ekipten önceden izin alın; ameliyathanede çekim kısıtlanabilir, flaş kullanılmaz.

## normal-mi-sezaryen-mi
anahtar: normal dogum (ve|ile|veya|ya da) sezaryen\w*[a-z ]{0,20}|normal (dogum )?m[iu]\w*[a-z ]{0,10}sezaryen\w*[a-z ]{0,20}|sezaryen m[iu]\w*[a-z ]{0,10}normal\w*[a-z ]{0,20}|(normal dogum|sezaryen)\w*[a-z ]{0,20}(hangisi|daha iyi|avantaj|fark|tercih)\w*[a-z ]{0,20}
haric: sonra
kaynak: DSÖ; ACOG
Tıbbi bir neden yoksa normal doğum çoğu anne ve bebek için daha güvenlidir: iyileşme hızlıdır, kanama ve enfeksiyon
azdır, bebek daha az solunum sorunu yaşar, sonraki gebeliklerde plasenta sorunu artmaz. Sezaryen ise plasentanın yolu
kapatması, ters duruş, sıkıntıdaki bebek ve ilerlemeyen doğumda yaşam kurtarır; yırtık ve idrar kaçırma daha az, ama
ameliyat riski, uzun iyileşme ve yapışıklık vardır. Korku nedeniyle sezaryen istiyorsanız önce ağrı kesme seçeneklerini
ve korkunuzu konuşun. Planlı sezaryen tıbbi neden yoksa 39. haftadan önce yapılmaz.

## dogum-sonrasi-kilo-verme
anahtar: (dogum\w*|lohusa\w*|bebek\w*)[a-z ]{0,15}sonra\w*[a-z ]{0,20}(kilo\w*[a-z ]{0,12}(ver|kal|git|gid)|zayifla|diyet)\w*[a-z ]{0,20}|(hamilelik|gebelik|dogum) kilo\w*[a-z ]{0,10}(ver|kal|git)\w*[a-z ]{0,20}
haric: bebe[kg]im\w* kilo|gebeyim|hamileyim
kaynak: NHS; ACOG
Doğum kilolarının verilmesi çoğunlukla 6–12 ay sürer; ilk 6 hafta diyet yapılmaz, beden iyileşir. Sonra haftada yarım
kilo kadar vermek emzirirken de güvenlidir ve sütü azaltmaz. Öğün atlamayın: tabağın yarısı sebze, yanında et, yumurta
ya da baklagil, tam tahıl ve yoğurt olsun; şekerli içecek ve lohusa şerbetini azaltın. Bebekle her gün yürüyün, karın
egzersizine doktor izniyle başlayın. Çok düşük kalorili diyet, zayıflama hapı ve çaylardan uzak durun. Hiç kilo
veremiyor, üşüyor, çok halsizseniz ya da saçınız dökülüyorsa tiroidinize baktırın.

## dogum-sonrasi-gobek
anahtar: (dogum\w*[a-z ]{0,10}(sonra|yap)\w*[a-z ]{0,15}(gobe|karnim|karin)|gobe\w*[a-z ]{0,10}(eri|gitmi|sark)|hala hamile gibi)\w*[a-z ]{0,20}|hamile gibi gorun\w*[a-z ]{0,20}
baglam: dogum|lohusa|sezaryen|hala hamile
haric: bebe\w* gobe|gobek dus|kordon|agri
kaynak: NHS; genel bilgi
Doğumdan sonra karnın büyük görünmesi olağandır: rahmin eski boyutuna inmesi 6 hafta, karın kaslarının ve derinin
toparlanması aylar sürer. Emzirmek rahmi küçültür. İlk haftalarda nefesle karnı içeri çekme ve pelvik taban egzersizi,
6. haftadan sonra doktor izniyle yürüyüş ve kademeli karın çalışması yapılır; mekik ile hemen başlamayın. Korse kısa
süre destek verir ama yağı eritmez, sıkarsa zararlıdır. Karnın ortasında parmak giren boşluk ya da kalkarken çıkan
tümsek kas ayrılmasıdır, fizyoterapiste gösterin. Karın ağrısı ve ateş varsa hemen gidin.

## dogum-sonrasi-tiroid
anahtar: (dogum\w*|lohusa\w*)[a-z ]{0,15}(sonra\w*)?[a-z ]{0,10}(tiroid|guatr|tiroidit)\w*[a-z ]{0,20}
kaynak: ACOG; genel bilgi
Doğumdan sonraki ilk yılda her 20 kadından yaklaşık birinde tiroid iltihabı görülür. Önce birkaç hafta çarpıntı,
sinirlilik, terleme ve kilo kaybı; sonra halsizlik, üşüme, kabızlık, saç dökülmesi ve çökkünlük olabilir. Belirtiler
lohusalık yorgunluğu ya da depresyon sanılıp atlanabilir, basit bir kan tahliliyle anlaşılır. Çoğu bir yıl içinde
düzelir, bazılarında tiroid tembelliği kalıcı olur ve ilaç gerekir; ilaçla emzirilebilir. Tip 1 diyabet, önceki tiroid
hastalığı ya da tiroid antikoru varsa doğumdan 3 ve 6 ay sonra baktırın.

## dogum-sonrasi-psikoz
anahtar: (psikoz|lohusa\w* deli|(dogum|lohusa)\w*[a-z ]{0,20}(hayal gor|ses duy|gercek disi|sacmal))\w*[a-z ]{0,20}
uyari: Hemen 112'yi arayın ya da acile götürün; anneyi ve bebeği bir an bile yalnız bırakmayın.
kaynak: NHS; HSE
Doğum sonrası psikoz nadirdir (binde bir iki) ama acildir. Çoğunlukla doğumdan sonraki ilk iki haftada, birden başlar:
olmayan sesler duyma ya da görüntüler görme, gerçek dışı inançlar, hiç uyumadan aşırı hareketlilik, çok hızlı konuşma,
şaşkınlık, hızla değişen ruh hâli. Anne hasta olduğunu fark etmeyebilir, bu yüzden yardımı yakınları çağırmalıdır.
Lohusalık hüznünden farklıdır ve bekleyerek geçmez. Hastanede tedavi edilir, kadınların çoğu tam iyileşir. Bipolar
bozukluğu ya da önceki psikozu olanlar gebelikte doktoruyla plan yapmalıdır.

## babada-depresyon
anahtar: (baba\w*|esim\w*|kocam\w*)[a-z ]{0,25}(depresyon|cokkun|mutsuz|icine kapan|ice kapan)\w*[a-z ]{0,20}
baglam: dogum|bebe|baba|cocu
haric: gebe|hamile|babam ol|kaybet
kaynak: AAP; genel bilgi
Babalarda da doğumdan sonra depresyon görülür: yaklaşık her 10 babadan biri, en çok bebeğin 3–6. aylarında. Üzüntüden
çok öfke, içine kapanma, işe ya da telefona kaçma, uykusuzluk, içkiye yönelme ve bebekle ilgilenmeme biçiminde ortaya
çıkabilir. Annenin depresyonu, uykusuzluk ve para kaygısı olasılığı artırır. Suçlamadan konuşun, uykuyu paylaşın,
bebekle baş başa küçük bir işi ona bırakın, arkadaş ve aile desteği alın. İki haftadan uzun sürerse aile hekimine ya da
psikiyatriste birlikte gidin. Kendine zarar verme sözü varsa hemen 112'yi arayın.

## emzirirken-ertesi-gun-hapi
anahtar: ertesi gun\w* hap\w*[a-z ]{0,20}|acil (korunma|dogum kontrol)\w*[a-z ]{0,20}|korunmasiz iliski\w*[a-z ]{0,20}
kaynak: NHS
Korunmasız ilişkiden sonra ertesi gün hapı ne kadar erken alınırsa o kadar etkilidir, bekletmeden eczacıya ya da
doktora sorun. Emziren anne levonorgestrel içeren hapı doğumdan 21 gün sonra kullanabilir ve emzirmeyi sürdürebilir.
Ulipristal içeren haptan sonra süreyi doktora sorun. En etkili acil yöntem, 5 gün içinde takılan bakırlı spiraldir;
doğumdan 28 gün sonra takılabilir. Doğumdan sonraki ilk 3 haftada çoğunlukla gerekmez. Haptan sonra adet kayabilir; 3
hafta sonra gebelik testi yapın. Düzenli korunma yerine geçmez, uygun yöntemi konuşun.

## tup-baglatma-ve-vazektomi
anahtar: tup\w* bagla\w*[a-z ]{0,20}|vazektomi\w*[a-z ]{0,20}|kanal\w* bagla\w*[a-z ]{0,20}|kalici korunma\w*[a-z ]{0,20}
haric: sut kanal
kaynak: ACOG; NHS
Tüp bağlatma ve vazektomi kalıcı korunma yöntemleridir, yalnız başka çocuk istemediğinden emin olanlar için uygundur;
geri döndürme ameliyatı her zaman başarılı olmaz. Tüp bağlatma sezaryen sırasında ya da kapalı ameliyatla yapılır;
adeti, hormonu ve sütü etkilemez. Vazektomi erkekte lokal uyuşturmayla yapılan daha basit bir işlemdir; ilişkiyi ve
erkekliği etkilemez, tahlilde sperm kalmadığı görülene kadar, yaklaşık 3 ay başka yöntemle korunulur. Kararı doğum
anının telaşında değil, önceden eşinizle verin. Uzun süreli ama geri dönüşlü seçenekler olarak spiral ve implantı da
sorun.

## lohusayken-banyo
anahtar: (lohusa\w*|dogum\w*[a-z ]{0,8}sonra\w*|sezaryen\w*[a-z ]{0,8}sonra\w*)[a-z ]{0,15}(banyo|dus|yikan|kuvet|deniz|havuz)\w*[a-z ]{0,20}
haric: bebe[kg]im|bebeg
kaynak: NHS; genel bilgi
Doğumdan sonra kendinizi iyi hissedince, çoğunlukla ilk gün ayakta duş alabilirsiniz; lohusanın 40 gün yıkanmaması
gerektiği doğru değildir, temizlik enfeksiyonu azaltır. İlk duşta başınız dönebilir, yanınızda biri olsun ve kapıyı
kilitlemeyin. Su ılık olsun, dikişe sabun sürmeyin, akan suyla yıkayıp kurulayın. Sezaryende duş çoğunlukla ertesi gün
ya da pansuman açılınca serbesttir. Küvete, havuza ve denize kanama bitip yara iyileşene kadar, yaklaşık 4–6 hafta
girmeyin. Vajina içini yıkamayın. Kötü kokulu akıntı, ateş ya da yarada kızarıklıkta doktora gidin.

## emzirirken-aci-ve-cig-kofte
anahtar: emzir\w*[a-z ]{0,15}(\baci|cig kofte|baharat|sarimsak|sogan|lahana|bakla|tursu)\w*[a-z ]{0,20}
haric: meme|agri|acim|acir|aci cek
kaynak: NHS; genel bilgi
Emzirirken acı, baharat, soğan ve sarımsak yiyebilirsiniz; sütün tadı biraz değişir, bu bebeği yeni tatlara alıştırır.
Belirli bir yiyecekten sonra bebek her seferinde huysuzlanıyorsa birkaç gün kesip yeniden deneyin, baştan yasak
koymayın. Etsiz çiğ köfte emzirirken yenebilir; etli çiğ köftede çiğ etten size hastalık bulaşabilir, yemeyin. Kuru
baklagil ve lahana sizin gazınızı artırır, bebeğe gaz olarak geçmez. Bebekte kanlı kaka, yaygın egzama ya da sürekli
kusma varsa besini kendiniz kesip durmak yerine doktora gidin.

## emzirirken-meme-goruntuleme
anahtar: emzir\w*[a-z ]{0,15}(mamografi|meme ultrason|biyopsi|meme kanser|kanser)\w*[a-z ]{0,20}|(mamografi|meme ultrason)\w*[a-z ]{0,20}
baglam: emzir|gebe|hamile|lohusa|sut|dogum
kaynak: ACOG; genel bilgi
Emzirirken meme ultrasonu, mamografi ve gerekirse biyopsi yapılabilir; hiçbiri sütü bozmaz ve emzirmeyi kesmeyi
gerektirmez. Çekimden hemen önce emzirmek ya da sağmak memeyi boşaltır, görüntü netleşir ve ağrı azalır. Emzirirken ele
gelen kitlelerin çoğu dolgunluk, tıkalı kanal ya da süt kistidir. Yine de iki haftada küçülmeyen, sert ve oynamayan
kitle, deride portakal kabuğu görünümü, yeni içe çekilen meme ucu, kanlı akıntı ya da tedaviyle geçmeyen kızarıklık
mutlaka görüntülenmelidir. "Süttendir" diye ertelemeyin.

## silikon-meme-ucu
anahtar: (silikon|gogus ucu kalkan|meme ucu (kalkan|koruyucu|siperi)|meme kalkan|kalkan)\w*[a-z ]{0,15}
baglam: emzir|meme|gogus|bebe
haric: emzik|kase|protez|ameliyat
kaynak: La Leche League; NHS
Silikon meme ucu, bebek memeyi kavrayamadığında, meme ucu düz ya da çok yaralıyken geçici olarak kullanılır. Önce
tutuşu düzelttirin; çoğu sorun onsuz çözülür. Kullanacaksanız emzirme danışmanıyla doğru boyu seçin, ılık suyla ıslatıp
takın, her kullanımdan sonra yıkayın, ucunu kesmeyin. Bebek sütü daha az alabileceği için kilosunu ve ıslak bezleri
izleyin, gerekirse emzirdikten sonra sağın. Bırakırken önce onunla başlayıp süt inince çıkarın, uykulu ve sakinken ten
tene deneyin; birkaç gün ile birkaç hafta sürebilir. Kilo almıyorsa doktora gidin.

## tek-memeyi-emen-bebek
anahtar: (tek|bir|sag|sol) (meme|gog)\w*[a-z ]{0,15}(em|istemi|redd|tercih|almi)\w*[a-z ]{0,20}|sadece (bir|tek|sag|sol) meme\w*[a-z ]{0,20}
baglam: bebe|emzir|emiyor|oglu|kizi
haric: agri|kitle|sislik|iki meme
kaynak: La Leche League; genel bilgi
Bebeğin bir memeyi sevmesi yaygındır: akışı, meme ucunun biçimi, tutuş ya da boynunun bir yana rahat dönmesi neden
olabilir. Sevmediği memeyi önce ve uykuluyken verin, sevdiği memedeki duruşunu bozmadan öteki yana kaydırın, sütü biraz
sağıp akıtarak başlatın. Almadığında o memeyi sağın, yoksa süt azalır. Tek memeyle de yeterince beslenebilir, kilosu
iyiyse sorun yoktur; iki memenin boyu bir süre farklı kalır. Başını hep aynı yana çeviriyorsa boynuna baktırın. Daha
önce emdiği memeyi birden reddederse ve kitle varsa doktora gidin.

## anne-sutu-bankasi
anahtar: sut\w* banka\w*[a-z ]{0,20}|dono\w* sut\w*[a-z ]{0,20}|sut bagis\w*[a-z ]{0,20}
kaynak: DSÖ; genel bilgi
Süt bankası, bağışlanan anne sütünü bağışçıyı kan testinden geçirip pastörize ederek özellikle çok erken doğan
bebeklere veren kuruluştur. Türkiye'de süt kardeşliği duyarlılığı nedeniyle yaygın bir uygulama değildir; hastanenize
sorun. İnternetten ya da tanıdıktan süt almak önerilmez: hepatit B, HIV, ilaç kalıntısı ve bozulma olasılığı vardır,
evde kaynatmak yeterli güvence vermez. Erken doğan bebeğiniz için en iyisi kendi sütünüzdür, ilk saatlerden sonra 2–3
saatte bir sağın. Süt yetmiyorsa doktorunuzun önerdiği mama güvenlidir.

## emerken-aglayan-bebek
anahtar: (emerken|emzirirken|memede)[a-z ]{0,15}(agl|huysuz|geri cek|birakip|yay gibi|tekme)\w*[a-z ]{0,20}|meme\w*[a-z ]{0,15}(agliyor|birakip agl)\w*[a-z ]{0,20}
baglam: bebe|oglu|kizi|meme
haric: esim|ben agl
kaynak: NHS; La Leche League
Emerken ağlayan bebekte önce süt akışına bakın: çok hızlıysa öksürür ve geri çekilir, yavaşsa çekiştirip kızar. Hızlı
akışta arkaya yaslanarak emzirin, ilk akıntıyı beze alın; yavaşsa memeye hafif bastırın ve öteki memeye geçin. Arada
gazını çıkarın, sakin ve loş yerde, çok acıkmadan emzirin. Burun tıkanıklığı, kulak ağrısı, diş, ağızda pamukçuk ve
reflü de neden olabilir. 3–4. ayda çevreye ilgisi arttığı için bırakıp dönmesi olağandır. Her beslenmede sırtını
gererek ağlıyor, kilo almıyor, kanlı kaka ya da ateşi varsa doktora gidin.

## sutu-yeniden-getirme
anahtar: (relaktasyon|sut\w*[a-z ]{0,15}(geri getir|yeniden gel|tekrar gel|geri gel)|yeniden emzir|tekrar emzir)\w*[a-z ]{0,20}
haric: kus|cikar
kaynak: La Leche League; DSÖ
Kesilen süt çoğu kadında yeniden getirilebilir; ne kadar kısa süre geçtiyse o kadar kolaydır. Bebeği günde 8–12 kez,
gece de dahil, memeye koyun, bol ten tene tutun, emmediği her sefer iki memeyi sağın. Meme ucuna ince boruyla mama
verilen destek düzeneği bebeği memede tutar. Mamayı birden kesmeyin, kilo ve ıslak beze bakarak yavaş azaltın. İlk
artış 1–2 haftada görülebilir, bazı anneler tam, bazıları kısmi süte ulaşır; ikisi de değerlidir. İlaç ve bitkisel
ürünü doktora sormadan kullanmayın. Bir emzirme danışmanıyla ilerleyin.

## pilor-darligi
anahtar: (pilor|mide cikis\w* dar)\w*[a-z ]{0,20}
uyari: Fışkırır gibi yineleyen kusmada, az ıslak bezde ya da halsizlikte beklemeden hastaneye gidin.
kaynak: Mayo Clinic; GOSH
Pilor darlığı, mide çıkışındaki kasın kalınlaşıp sütün geçişini kapatmasıdır. Çoğunlukla 2–6 haftalıkken başlar, 3
aydan sonra çok seyrektir, erkeklerde daha sıktır. Bebek beslendikten sonra fışkırır gibi kusar, kustuktan hemen sonra
yine acıkır; günler içinde kötüleşir, kilo kaybeder, bezi az ıslanır. Kusmuk süt rengindedir, yeşil değildir. Tanı
ultrasonla konur. Önce damardan sıvı verilir, sonra küçük bir ameliyat yapılır; bebekler çoğunlukla bir iki günde
beslenmeye başlar ve tam iyileşir. Alerji ya da reflü diye mama değiştirerek zaman yitirmeyin.

## bagirsak-dugumlenmesi
anahtar: (invajinasyon|invaginasyon|bagirsa\w* (dugum|ic ice|gec))\w*[a-z ]{0,20}
haric: alt islat
uyari: Aralıklı şiddetli ağlama, yeşil kusma, kanlı kaka ya da soluk ve gevşek bebek acildir, hemen hastaneye gidin.
kaynak: NHS; Mayo Clinic
İnvajinasyon, bağırsağın bir bölümünün yanındaki bölüme girmesidir; en sık 3 ay ile 3 yaş arasında görülür. Çocuk 15–20
dakikada bir bacaklarını karnına çekerek çığlık çığlığa ağlar, arada düzelmiş görünür; kusar, solar, halsizleşir. Çilek
jölesi gibi kanlı kaka geç bir belirtidir, onu beklemeyin. Tanı ultrasonla konur. Çoğu, ameliyatsız olarak makattan
hava ya da sıvı verilerek düzeltilir; gecikirse bağırsak zarar görür ve ameliyat gerekir. Düzeldikten sonra ilk
günlerde yineleyebilir. Yola çıkarken yiyecek ve içecek vermeyin.

## hirschsprung
anahtar: (hirs(ch)?sprung|hirsprung|dogustan megakolon)\w*[a-z ]{0,20}|ilk kaka\w*[a-z ]{0,20}(yapmadi|gec)\w*[a-z ]{0,20}
uyari: Yenidoğan ilk 48 saatte kaka yapmadıysa, karnı şişse ya da yeşil kusuyorsa hemen hastaneye gidin.
kaynak: AAFP; MSD Manual
Hirschsprung hastalığında kalın bağırsağın son bölümünde sinir hücreleri yoktur, kaka ilerleyemez. Sağlıklı bebeklerin
hemen hepsi ilk kakasını 48 saat içinde yapar; gecikme en önemli ipucudur. Daha hafif olanlar aylar sonra, makata bir
şey değmeden gelmeyen inatçı kabızlık, şiş karın ve az kilo alımıyla anlaşılır. Film ve bağırsaktan alınan küçük
parçayla tanı konur, ameliyatla sinirsiz bölüm çıkarılır; çocukların çoğu sonra kaka denetimi kazanır. Bu hastalığı
olan çocukta ateş, kötü kokulu ishal ve şiş karın ağır enfeksiyon belirtisidir, acildir.

## safra-yolu-tikanikligi
anahtar: (safra (yolu|kanal)\w*|biliyer atrezi|bilier atrezi)\w*[a-z ]{0,20}
baglam: bebe|yenidogan|atrezi|aylik
haric: hamile|gebe
uyari: Bebeğin kakası beyaz, gri ya da macun rengindeyse aynı gün hastaneye gidin.
kaynak: arka plan: safra yolu atrezisi derlemeleri
Safra yolu tıkanıklığı (biliyer atrezi) bebeğin safrasının bağırsağa akamamasıdır; ilk haftalarda fark edilmesi çok
önemlidir. Belirtileri iki haftadan uzun süren sarılık, beyaz ya da kil rengi kaka ve bezi boyayan koyu idrardır; bebek
ilk günlerde sağlıklı görünebilir. Uzayan sarılıkta kanda "direkt bilirubin" bakılır. Safra akışını sağlayan ameliyat
en iyi sonucu ilk 60 gün içinde verir, gecikirse karaciğer nakli gerekebilir. Bezdeki kakanın fotoğrafını çekip doktora
gösterin. "Anne sütü sarılığıdır" diyerek tahlilsiz beklemeyin.

## kistik-fibrozis
anahtar: kistik fibro\w*[a-z ]{0,20}
kaynak: CDC; genel bilgi
Kistik fibrozis kalıtsal bir hastalıktır: akciğer ve pankreas salgıları koyulaşır. Topuk kanında kuşku çıkarsa kesin
tanı ter testiyle konur; kuşkulu sonuç hastalık demek değildir, ama çağrılınca hemen gidin. Belirtileri tuzlu ter,
geçmeyen öksürük, sık akciğer enfeksiyonu, yağlı ve kötü kokulu bol kaka, iyi yediği halde kilo almamadır. Tedavide
solunum fizyoterapisi, enzim, yüksek kalorili beslenme, vitamin ve antibiyotik kullanılır; yeni ilaçlar uygun
hastalarda gidişi çok değiştirmiştir. Özel merkezde izlenir. Yeni gebelik düşünüyorsanız genetik danışma alın.

## dogustan-tiroid-yetmezligi
anahtar: (dogustan|konjenital|bebe\w*|yenidogan\w*|topuk kan\w*)[a-z ]{0,15}(tiroid|hipotiroid|\btsh)\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: Sağlık Bakanlığı; genel bilgi
Doğuştan tiroid yetmezliği topuk kanıyla yakalanır ve erken tedaviyle çocuk tamamen olağan gelişir. Tedavisizse zekâ
geriliği yapabilir; bu yüzden "topuk kanı yinelensin" denince ertelemeyin, aynı gün gidin. Bebek çoğunlukla sağlıklı
görünür; bazen uzayan sarılık, uyku hâli, zor emme, kabızlık, kalın ses ve göbek fıtığı olur. Hormon hapı ezilip az
anne sütüyle, her gün aynı saatte verilir; soya, demir ve kalsiyumla birlikte verilmez. Doz kan tahliline göre
ayarlanır, doktor söylemeden kesilmez. Bir bölümünde 3 yaşından sonra gerekip gerekmediği yeniden denenir.

## kafa-kemikleri-erken-kapanma
anahtar: (kraniosinostoz|kraniyosinostoz|(bingilda[kg]|kafa|kafatasi)\w*[a-z ]{0,20}erken kapan)\w*[a-z ]{0,20}
kaynak: NHS; genel bilgi
Bıngıldağın erken kapanması tek başına hastalık değildir: ön bıngıldak 9–18 ay arasında, bazı sağlıklı bebeklerde daha
erken kapanır. Önemli olan başın büyümeyi sürdürmesi ve biçimidir. Kraniosinostozda kafa kemiklerinin arasındaki
dikişler erken kaynar; baş uzun, dar, üçgen ya da çarpık büyür, dikiş boyunca sert sırt ele gelir. Yatmaya bağlı
düzleşmeden farklı olarak kendiliğinden düzelmez. Baş çevresini her ay ölçtürün. Kuşkuda beyin cerrahı muayene eder;
gerekirse ameliyat çoğunlukla ilk yıl içinde yapılır, bu yüzden geciktirmeyin.

## hipospadias
anahtar: (hipospadias|peygamber sunnet|(idrar|cis) delig\w*[a-z ]{0,20}(asagi|altta|yanlis))\w*[a-z ]{0,20}
kaynak: NHS; AAP
Hipospadias (halk arasında peygamber sünneti) idrar deliğinin penisin ucunda değil altında olmasıdır. Bu bebekler
sünnet edilmemelidir, çünkü sünnet derisi onarım ameliyatında kullanılır; doğumdan sonra sünnet planlıyorsanız önce
çocuk ürolojisine gösterin. Delik uca yakın ve penis düzse ameliyat gerekmeyebilir. Ameliyat çoğunlukla 6–18 ay
arasında yapılır, amaç ayakta düzgün işemek ve ileride sorunsuz cinsel yaşamdır. İki testis de torbada ele gelmiyorsa
hormon incelemesi gerekir. Yakın akrabada olması olasılığı artırır. Bebek hiç işeyemiyorsa hemen hastaneye gidin.

## labial-yapisiklik
anahtar: (labial (fuzyon|yapis)|(kiz\w*|duda[kg]\w*|vajina\w*)[a-z ]{0,25}(yapis|kapali))\w*[a-z ]{0,20}
baglam: kiz|labial|bebe
haric: agz|goz|hamile|gebe
kaynak: NHS; genel bilgi
Küçük kızlarda iç dudakların yapışması sıktır, en çok 3 ay ile 3 yaş arasında görülür; östrojenin azlığından ve
tahrişten olur. İşemesi rahatsa ve yakınması yoksa tedavi gerekmez, çoğunlukla ergenliğe kadar kendiliğinden açılır.
Elle açmaya çalışmayın: acıtır ve yeniden, daha kalın yapışır. Alt bezini sık değiştirin, ılık suyla önden arkaya
yıkayın, sabun ve ıslak mendili azaltın. İdrarı damlıyor, işerken zorlanıyor, sık idrar yolu enfeksiyonu geçiriyorsa
doktor krem yazabilir. Vajina açıklığını hiç göremiyorsanız doğru tanı için gösterin.

## gobek-fitigi
anahtar: gobe\w*[a-z ]{0,15}(fiti|sis|cik|disar|firla)\w*[a-z ]{0,20}
baglam: bebe|aylik|oglu|kizi|cocu|yenidogan
haric: hamile|gebe|karnimda|akinti|kordon
uyari: Göbekteki şişlik sertleşir, morarır, içeri itilmez ve bebek kusar ya da çok ağlarsa hemen hastaneye gidin.
kaynak: NHS
Göbek fıtığı, göbek halkasının tam kapanmamasından olur; bebek ağlayınca ya da ıkınınca yumuşak bir şişlik çıkar,
sakinleşince iner. Ağrı yapmaz ve çoğu 2, en geç 4–5 yaşına kadar kendiliğinden kapanır. Üzerine para, bant ya da kemer
bağlamayın: kapanmayı hızlandırmaz, deriyi yaralar. Ağlatmamaya çalışmanız da gerekmez. 4–5 yaşında sürüyorsa ya da
açıklık çok genişse küçük bir ameliyat konuşulur. Kasıktaki şişlik ise farklıdır, kasık fıtığı kendiliğinden geçmez ve
beklemeden doktora gösterilir.

## yenidoganda-seker-dusuklugu
anahtar: (sekeri|kan sekeri|seker)\w* (dus|olc)\w*[a-z ]{0,20}|hipoglisemi\w*[a-z ]{0,20}
baglam: bebe|yenidogan|dogdu
haric: hamile|gebe|aylik|yukleme
uyari: Bebek uyandırılamıyor, gevşek, titriyor ya da emmiyorsa hemen ekibe haber verin, evdeyseniz hastaneye gidin.
kaynak: AAP; NHS
Yenidoğanda ilk saatlerde kan şekerinin biraz düşmesi olağandır ve çoğunlukla emmekle düzelir. Annesi diyabetli olan,
çok iri ya da küçük doğan ve erken doğan bebeklerde risk yüksektir; bu yüzden topuktan şekeri ölçülür. En iyi korunma
ilk bir saatte ten tene temas ve emzirmek, sonra 2–3 saatte bir beslemektir. Düşük kalırsa sağılmış süt, şekerli jel ya
da mama, gerekirse damardan şeker verilir. Çoğu bir iki günde geçer ve kalıcı etki bırakmaz. Mama gerekmesi emzirmenin
bittiği anlamına gelmez, süt sağmayı sürdürün.

## yenidogan-enfeksiyonu
anahtar: (sepsis|yenidogan enfeksiyon|kan\w* (mikrop|enfeksiyon))\w*[a-z ]{0,20}
baglam: bebe|yenidogan|sepsis
haric: hamile|gebe|\basi
uyari: İlk 3 ayda 38 derece ateş, soğuk ve gevşek beden, emmeme, inleme ya da morarma acildir, hemen hastaneye gidin.
kaynak: NHS; DSÖ
Yenidoğan enfeksiyonu (sepsis) mikrobun kana karışmasıdır, hızlı ilerler ama erken tedaviyle çoğu bebek iyileşir.
Belirtileri silik olabilir: emmek istememe, çok uyuma, zayıf ağlama, hızlı soluma, sararma, ateş ya da tersine beden
soğukluğu. Kan ve bazen bel suyu alınır, sonuç beklenmeden damardan antibiyotik başlanır, tahlil temiz çıkarsa kesilir.
Annenin suyunun uzun süre önce gelmesi, doğumda ateş, erken doğum ve B grubu streptokok riski artırır. Eve gelince el
yıkamak, hasta ziyaretçiyi almamak ve göbeği kuru tutmak korur.

## rsv-korunma
anahtar: \brsv\w*[a-z ]{0,20}|nirsevimab\w*[a-z ]{0,20}|palivizumab\w*[a-z ]{0,20}
kaynak: CDC; NHS
RSV, küçük bebeklerde bronşiolit ve zatürre yapan virüstür; en ağır ilk 6 ayda geçer. İki korunma yolu vardır:
gebeliğin son aylarında anneye yapılan RSV aşısı ya da bebeğe RSV mevsiminden önce yapılan hazır antikor iğnesi. İkisi
de hastaneye yatışı belirgin azaltır; Türkiye'de kimlere ve hangi koşullarda yapıldığını doktorunuza sorun. Çok erken
doğan, kalp ve akciğer hastası bebeklere öncelik verilir. Herkes elini yıkasın, öksüren bebeğe yaklaşmasın, evde sigara
içilmesin. Hızlı soluma, göğüs çekilmesi, emmeme ya da morarma olursa hemen 112'yi arayın.

## goz-yasi-kanali
anahtar: goz\w* ?yas\w*[a-z ]{0,10}kanal\w*[a-z ]{0,20}|goz\w*[a-z ]{0,15}(surekli|hep) (yasar|sulan)\w*[a-z ]{0,20}|gozu (yasariyor|sulaniyor)\w*[a-z ]{0,20}
baglam: bebe|aylik|yenidogan|kanal|oglu|kizi
kaynak: NHS
Göz yaşı kanalı tıkanıklığı bebeklerde çok sıktır: göz sulanır, sabah çapaklı kalkar ama akı beyazdır. Her 10 bebekten
yaklaşık 9'unda ilk yıl içinde kendiliğinden açılır. Çapağı temiz pamuk ve kaynatılıp soğutulmuş suyla içten dışa
silin. Doktorunuzun gösterdiği biçimde, temiz parmakla burun kökünün yanına günde birkaç kez hafif bastırarak masaj
yapabilirsiniz. Antibiyotikli damla ancak iltihap varsa kullanılır. 1 yaşını geçerse kanal kısa bir işlemle açılır. Göz
akı kızarırsa, burun kökü şişip kızarırsa, ışıktan kaçar ya da gözü büyük görünürse hemen göz doktoruna gidin.

## beyaz-gozbebegi
anahtar: (goz\s?bebe\w*|goz\w*|fotograf\w*)[a-z ]{0,25}(beyaz|sari) (gorun|parli|parla|yansi|leke)\w*[a-z ]{0,20}|(lokokori|retinoblastom|katarakt)\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi|fotograf|goz
haric: hamile|gebe
uyari: Gözbebeği beyaz görünüyorsa birkaç gün içinde çocuk göz doktoruna gösterin, kontrol gününü beklemeyin.
kaynak: AAFP; Cleveland Clinic
Flaşlı fotoğrafta gözün kırmızı değil beyaz parlaması çoğunlukla açıdan olur, ama ciddi bir göz hastalığının ilk
belirtisi de olabilir; bu yüzden göz doktoru mutlaka bakmalıdır. Aranan hastalıklar doğuştan katarakt ve göz içi
tümörüdür (retinoblastom); ikisi de erken yakalanırsa çok daha iyi tedavi edilir. Göz damlayla büyütülüp göz dibine
bakılır, ağrısızdır. Yeni başlayan şaşılık, ışığa bakmama ve gözü takip etmeme de aynı muayeneyi gerektirir. Ailede
çocukluk çağı göz tümörü varsa doktora söyleyin. Fotoğrafı yanınızda götürün.

## infantil-spazm
anahtar: (infantil spazm|west sendrom)\w*[a-z ]{0,20}|(bebe\w*)[a-z ]{0,30}(ust uste|arka arkaya|seri)[a-z ]{0,15}(irkil|one dogru|kapan|bukul)\w*[a-z ]{0,20}
uyari: Üst üste gelen irkilme ya da öne kapanma nöbetlerinde video çekin ve aynı gün hastaneye gidin.
kaynak: AAP; Cleveland Clinic
İnfantil spazm, bebeklikte görülen ağır bir epilepsi türüdür; çoğunlukla 3–12 ay arasında başlar. Bebek birkaç saniye
arayla, küme hâlinde birden öne kapanır, başını düşürür ya da kollarını açar; en çok uykudan uyanınca olur. Gaz sancısı
ya da irkilme sanılabilir. Farkı, art arda ve aynı biçimde yinelemesi, bebeğin gülmesinin ve becerilerinin azalmasıdır.
Uyku ve uyanıklık EEG'siyle tanı konur, tedaviye günler içinde başlamak zihinsel gelişimi korur. Tek bir irkilme ya da
sesle sıçrama ise ilk aylarda olağandır. Kuşkunuz varsa videoyu nöroloğa gösterin.

## serebral-palsi
anahtar: (serebral palsi|beyin felci|spastik)\w*[a-z ]{0,20}
haric: tanisi kondu|kabul
kaynak: CDC; NHS
Serebral palsi, gelişmekte olan beynin zarar görmesiyle hareket ve duruşun etkilenmesidir; ilerleyici değildir, ama
etkisi çocuktan çocuğa çok değişir. Erken doğum, çok düşük kilo, oksijensizlik ve enfeksiyon riski artırır, çoğunda
neden doğumdan öncedir. İpuçları: 4 ayda başını tutamama, ellerin sürekli yumruk kalması, 1 yaşından önce hep aynı eli
kullanma, bacakların makas gibi çaprazlanması, çok sert ya da çok gevşek kas. Kesin tanıyı beklemeden fizik tedavi
başlar, erken başlamak en çok ilk iki yılda yararlıdır. Birçok çocuk yürür ve okula gider. Çocuk nöroloğuna gidin.

## fpies
anahtar: \bfpies\w*[a-z ]{0,20}|besin\w* (protein|kaynakli) enterokolit\w*[a-z ]{0,20}
uyari: Yineleyen kusmayla solukluk, gevşeklik ya da uyku hâli olursa hemen 112'yi arayın.
kaynak: AAAAI; genel bilgi
FPIES, belirli bir besine bağırsağın verdiği gecikmiş alerjik tepkidir. Besinden 1–4 saat sonra art arda şiddetli
kusma, ardından solukluk ve halsizlik, bazen ishal olur; döküntü ve şişme görülmez, bu yüzden mide virüsü sanılır. En
sık inek sütü, soya, pirinç, yulaf, yumurta ve balıkla olur. Aynı besinden sonra iki kez yinelediyse o besini kesip
çocuk alerji doktoruna gidin; deri ve kan testi çoğunlukla olumsuz çıkar, öyküyle tanı konur. Besini evde yeniden
denemeyin. Çocukların çoğu 3–5 yaşa kadar atlatır. Yanınızda acil durumda yapılacakları yazan bir kâğıt taşıyın.

## bebekte-apne
anahtar: (apne|nefes\w* (alma\w* )?(unut|dur|kesil))\w*[a-z ]{0,20}
baglam: bebe|yenidogan|premature|uyku|cocu
haric: hamile|gebe|agla|katil|horla|hickir
uyari: Nefesi 20 saniyeden uzun durur, morarır ya da gevşerse hemen 112'yi arayın, soluk almıyorsa kalp masajına başlayın.
kaynak: AAP; NHS
Yenidoğanda 5–10 saniyelik soluk araları, sonra hızlı soluma görülebilir; renk değişmiyorsa olağandır. Apne ise nefesin
20 saniyeden uzun ya da morarma, solukluk ve kalp yavaşlamasıyla durmasıdır. Erken doğan bebeklerde beynin solunum
merkezi olgunlaşmadığı için sıktır, hastanede izlenir ve ilaçla desteklenir; çoğu 36–40. haftaya denk gelen yaşta
geçer. Evde bir kez bile nefesi durup rengi değişen bebek, düzelmiş olsa da aynı gün muayene edilmelidir. Sırtüstü ve
sert yatakta yatırın, sigaradan koruyun. Evde kullanılan monitör ani ölümü önlemez.

## bebek-basinda-sislik
anahtar: (kafa\w*|bas\w*|ense\w*)[a-z ]{0,15}(sislik|yumru|beze|sis\b)\w*[a-z ]{0,20}
baglam: bebe|yenidogan|aylik|cocu|oglu|kizi
haric: hamile|gebe|dustu|carpti|vurdu|bogaz
kaynak: AAP; genel bilgi
Yenidoğanın başındaki şişlik çoğunlukla doğumdandır: hamur gibi yaygın olan birkaç günde iner; bir kemiğin üzerinde
sınırlı kalan kan toplanması birkaç haftada, bazen sertleşerek geçer. Bastırmayın, iğneyle boşalttırmayın. Kan
toplanması olan bebekte sarılık artabilir, rengine dikkat edin. Ensede ve kulak arkasında nohut kadar, oynayan küçük
bezeler de olağandır. Düşme ya da çarpma sonrası çıkan yumuşak, büyüyen şişlik, özellikle 1 yaşından küçükse aynı gün
hastanede görülmelidir. Kabarık bıngıldak, kusma, uyku hâli ya da büyüyen, kızaran şişlik acildir.

## disi-cikmayan-bebek
anahtar: (dis\w* (cikma(di|mis)|yok|gec cik)|(hala|henuz)[a-z ]{0,10}dis\w*[a-z ]{0,10}(yok|cikma))\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi|\byas|aylik
haric: hamile|gebe
kaynak: AAP; AAPD
İlk diş çoğunlukla 6–10 ay arasında çıkar, ama 12–14 aya kadar beklemek olağandır; ailede geç çıkaran varsa daha
sıktır. Dişsiz bebek de diş etiyle yumuşak yiyecekleri ezebilir, pütürlüye geçmeyi geciktirmeyin. Kalsiyum ya da
vitamin vermek dişi çıkarmaz; D vitaminini olağan biçimde sürdürün. Diş etini kesmek ya da ovmak gerekmez. 18 aya kadar
hiç diş çıkmadıysa diş hekimine gösterin; tiroid, D vitamini eksikliği ve doğuştan diş eksikliği araştırılır. Boyu kısa
kalıyor, bıngıldağı kapanmıyor ya da saçı ve terlemesi çok azsa daha erken doktora gidin.

## ust-dudak-bagi-ve-ayrik-dis
anahtar: (dudak bag|ust duda[kg]\w* bag|frenulum)\w*[a-z ]{0,20}|dis\w*[a-z ]{0,10}(ayrik|aralik|bosluk|seyrek)\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi|dudak bag
haric: hamile|gebe
kaynak: AAP; AAPD
Üst dudak bağı her bebekte vardır ve kalın görünmesi çoğunlukla sorun değildir; emmeyi bozduğuna ilişkin kanıt
zayıftır, yalnız görünüşü için kestirmeyin. Süt dişlerinin aralıklı olması da iyidir: arkadan gelen büyük kalıcı
dişlere yer bırakır. İki ön diş arasındaki boşluk çoğu çocukta kalıcı köpek dişleri çıkınca, 11–12 yaşta kapanır; bağ
kesilecekse karar o zamana bırakılır. Dişler arasına yemek sıkışıyorsa diş ipi kullanın. Emerken ağrı ve az kilo alımı
varsa önce emzirme danışmanına, dişte renk değişikliği varsa diş hekimine gidin.

## ailevi-akdeniz-atesi
anahtar: (ailevi akdeniz|akdeniz ates|\bfmf\b|kolsisin|colchicum)\w*[a-z ]{0,20}
kaynak: ACR; genel bilgi
FMF (ailevi Akdeniz ateşi) tanısı alan çocuk düzenli ilaçla okula gider, oynar ve olağan bir yaşam sürer. Hastalık
Türkiye'de sıktır ve kalıtsaldır: 1–3 gün süren ateş, karın, göğüs ya da eklem ağrısı nöbetleri yapar, arada çocuk
iyidir. Kolşisin her gün kullanılır; nöbetleri önler, böbreği korur ve çocuk iyi görünse de kesilmez. Yılda en az iki
kez kan ve idrar tahlili yapılır, çocuğu romatoloji ya da nefroloji izler. Öğretmenine nöbetleri anlatın. Kardeşleri
için doktora sorun. Her zamankinden farklı ya da geçmeyen karın ağrısında yeniden muayene ettirin.

## pfapa
anahtar: (\bpfapa|(her ay|duzenli araliklarla|ayda bir)[a-z ]{0,20}ates)\w*[a-z ]{0,20}|ates\w*[a-z ]{0,20}(her ay|ayda bir|tekrarliyor|duzenli)\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi|\byas|pfapa
haric: hamile|gebe
kaynak: arka plan: PFAPA derlemeleri; MSD Manual
PFAPA, 3–6 gün süren yüksek ateşin yaklaşık 3–4 haftada bir, neredeyse takvim gibi yinelemesidir. Ateşe boğaz iltihabı,
ağızda aft ve boyunda beze eşlik eder; mikrop bulunmaz, antibiyotik işe yaramaz, arada çocuk sağlıklıdır ve iyi büyür.
Çoğunlukla 5 yaşından önce başlar, 10 yaşına kadar kendiliğinden geçer, kalıcı zarar bırakmaz. Doktor nöbet başında tek
doz kortizon yazabilir. Ateşli günleri, süresini ve belirtileri takvime yazın. Karın, göğüs, eklem ağrısı ya da döküntü
varsa ailevi Akdeniz ateşi araştırılır. Kilo kaybı ya da uzayan ateşte beklemeyin.

## romatizmal-ates
anahtar: (romatizmal ates|akut romatizma|akut eklem romatizma|kalp romatizma)\w*[a-z ]{0,20}
haric: hamile|gebe
uyari: Beta tedavisinden haftalar sonra eklem şişmesi, nefes darlığı ya da istemsiz hareket olursa aynı gün doktora gidin.
kaynak: DSÖ; AHA
Romatizmal ateş, tedavi edilmemiş beta mikrobu boğaz iltihabından 2–4 hafta sonra bağışıklığın kalbe, ekleme ve beyne
saldırmasıdır; en çok 5–15 yaşta görülür. Gezici eklem ağrısı ve şişmesi, ateş, çarpıntı, halsizlik, deride halka
biçimli döküntü, istemsiz sıçrama hareketleri yapar. En önemlisi kalp kapağında kalıcı hasar bırakabilmesidir. Beta
kanıtlanınca yazılan antibiyotiği tam süre bitirmek hastalığı önler. Geçirmiş çocuğa yinelemeyi önlemek için yıllarca
düzenli penisilin iğnesi yapılır, aksatılmaz. Yalnız ASO yüksekliği hastalık demek değildir, tek başına tedavi edilmez.

## henoch-schonlein
anahtar: (henoch|schonlein|iga vaskulit)\w*[a-z ]{0,20}|baca[kg]\w*[a-z ]{0,20}(mor|kirmizi) (nokta|leke|dokuntu)\w*[a-z ]{0,20}
haric: hamile|gebe|varis
uyari: Şiddetli karın ağrısı, kanlı kaka, kusma ya da testiste ağrı olursa hemen hastaneye gidin.
kaynak: arka plan: Henoch-Schönlein izlem çalışmaları
Henoch-Schönlein purpurası, çoğunlukla soğuk algınlığından sonra küçük damarların iltihaplanmasıdır; en çok 3–10 yaşta
görülür. Bacaklarda ve kalçada basınca solmayan mor kabarıklıklar, diz ve bilek ağrısı, karın ağrısı yapar. Çoğu 4–6
haftada kendiliğinden geçer, yineleyebilir. En önemli konu böbrektir: belirti olmasa bile idrar ve tansiyona ilk
aylarda sık, en az 6 ay boyunca bakılmalıdır; döküntü geçti diye kontrolü bırakmayın. Dinlenmek ve doktorun yazdığı
ağrı kesici yeterlidir. Ateşle birlikte hızla yayılan, basınca solmayan mor döküntü ise menenjit belirtisi olabilir:
112'yi arayın.

## cocukta-trombosit-dusuklugu
anahtar: (\bitp\b|trombosit)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas|itp
haric: hamile|gebe
uyari: Başını çarparsa, durmayan kanama ya da şiddetli baş ağrısı olursa hemen hastaneye gidin.
kaynak: KidsHealth; genel bilgi
Çocukta en sık trombosit düşüklüğü nedeni ITP'dir: çoğunlukla bir virüsten sonra bağışıklık trombositleri yok eder.
Birden çok morluk, toplu iğne başı gibi kırmızı noktalar, burun ve diş eti kanaması olur, çocuk bunun dışında iyidir.
Çoğunda birkaç ay içinde, genellikle 6 ayda kendiliğinden düzelir; kanaması azsa yalnız izlenir, gerekirse ilaç
verilir. Bu sürede bisiklet, trambolin ve temas sporu yaptırmayın, ibuprofen ve aspirin vermeyin, yumuşak diş fırçası
kullanın. İğne ve aşıdan önce doktora haber verin. Halsizlik, ateş, solukluk ya da kemik ağrısı da varsa beklemeden
muayene ettirin.

## nefrotik-sendrom
anahtar: (nefrotik|idrar\w*[a-z ]{0,10}kopuk|goz\w*[a-z ]{0,12}(sisiyor|sis kalk|cevresi sis|sis uyan))\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|nefrotik
haric: hamile|gebe
uyari: Göz çevresi birkaç sabah üst üste şişse idrar tahlili yaptırın; ateş, karın ağrısı ya da nefes darlığında hemen hastaneye gidin.
kaynak: NIDDK; NHS
Nefrotik sendromda böbrekten idrara çok protein kaçar. En sık belirti sabah göz çevresinde, gün içinde bacak ve karında
şişmedir; alerji sanılabilir. İdrar köpüklü ve az olur, kilo hızla artar. Basit bir idrar tahliliyle anlaşılır.
Çocukların çoğu kortizona iyi yanıt verir ve böbreği bozulmaz; ancak hastalık sık yineler, ailelere evde idrar
çubuğuyla protein bakmak öğretilir. Tuzu azaltın, ilacı doktor söylemeden kesmeyin. Enfeksiyona yatkın olurlar: canlı
aşıları doktora sorun, suçiçekli biriyle temas ederse aynı gün arayın.

## bobrek-reflusu
anahtar: (vezikoureteral|vezikouretral|bobre[kg]\w* (reflu|kacak|geri kac)|idrar\w* bobre\w* (kac|geri)|\bvur hastal)\w*[a-z ]{0,20}
haric: hamile|gebe
uyari: Reflüsü olan çocukta nedeni belli olmayan ateşte aynı gün idrar tahlili yaptırın.
kaynak: NIDDK; genel bilgi
Böbrek reflüsü, idrarın mesaneden böbreğe geri kaçmasıdır. Hafif olanı çoğunlukla çocuk büyüdükçe kendiliğinden geçer.
Evde yapılacaklar: 2–3 saatte bir tuvalete götürün, bol su içirin, kabızlığı önleyin, önden arkaya silin. Amaç idrar
yolu enfeksiyonunu önleyip böbreği korumaktır; doktor bunun için koruyucu antibiyotik yazabilir. İleri derecede ya da
sık yineleyen enfeksiyonda endoskopik iğne ya da ameliyat yapılır. Kontrollerde büyüme, tansiyon ve böbrek filmi
izlenir, bunları aksatmayın.

## cocukta-bobrek-tasi
anahtar: bobre\w* (tas|kum)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas|aylik
haric: hamile|gebe|bizim ailede
uyari: Ateşle birlikte yan ağrısı, idrar yapamama ya da durmayan kusma olursa hemen hastaneye gidin.
kaynak: arka plan: çocuklarda böbrek taşı; genel bilgi
Çocukta böbrek taşı Türkiye'de seyrek değildir. Büyük çocukta yan ağrısı, kanlı idrar ve kusma; bebekte huzursuzluk,
idrar yolu enfeksiyonu ya da bezde pembe iz görülür. Ultrasonla bulunur. Kum ve küçük taşlar çoğunlukla bol sıvıyla
düşer. Çocukta neden mutlaka araştırılır: idrar ve kan tahlili, düşen taşın incelenmesi. Gün boyu su içirin, tuzu ve
hazır gıdayı azaltın, kalsiyumlu besini kesmeyin; D vitaminini fazla vermeyin, ama kendiniz de bırakmayın. Bitkisel taş
düşürücü kullanmayın. Büyük taşlar dışarıdan kırılır ya da ince aletlerle alınır.

## cocukta-apandisit
anahtar: (apandis|apandisit)\w*[a-z ]{0,20}
haric: hamile|gebe
uyari: Artan karın ağrısı, kusma ve ateş birlikteyse yiyecek ve ağrı kesici vermeden hemen hastaneye gidin.
kaynak: NHS
Apandisitte ağrı çoğunlukla göbek çevresinde başlar, saatler içinde sağ alt karına yerleşir ve sürekli artar. Çocuk
iştahını yitirir, kusar, hafif ateşlenir; yürürken öne eğilir, zıplamak ve arabada sarsılmak ağrıtır. 5 yaşından
küçüklerde belirtiler silik olur, apandis daha hızlı patlar, bu yüzden bekletmeyin. Ağrının birden geçip çocuğun
kötüleşmesi patlamayı düşündürür. Karnına sıcak su torbası koymayın, müshil vermeyin. Muayene, kan ve ultrasonla tanı
konur; ameliyat edilir, patlamamışsa birkaç günde eve dönülür. Gaz ağrısı ise gelip geçer ve oyunu bozmaz.

## cocukta-gastrit-helikobakter
anahtar: (gastrit|helikobakter|helicobacter|ulser|h pylori)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe
uyari: Kanlı ya da kahve telvesi gibi kusma, siyah kaka ya da kilo kaybında hemen doktora gidin.
kaynak: genel bilgi
Helikobakter mide mikrobu Türkiye'de çocuklarda sıktır ve çoğunda hiç yakınma yapmaz; bu yüzden her karın ağrısında
test yapılmaz, bulununca da her çocuk tedavi edilmez. Üst karın ağrısı, geceleri uyandıran ağrı, bulantı ve çabuk doyma
varsa doktor inceler; gerekirse endoskopiyle bakılır. Tedavi edilecekse antibiyotikler tam süre kullanılmalı, sonra yok
olduğu denetlenmelidir. Ortak çatal ve bardak kullanmayın, çiğneyip vermeyin, elleri yıkayın. Asitli içecek, baharat ve
aç kalmak yakınmayı artırabilir. İbuprofen gibi ilaçlar mideyi bozabilir, sormadan vermeyin.

## cocukta-hepatit-a
anahtar: (hepatit\w* a\b|bulasici sarilik)\w*[a-z ]{0,20}
haric: hamile|gebe
uyari: Aşısız çocuk temas ettiyse bekletmeden aile hekimine gidin; uyku hâli, kanama ya da durmayan kusmada hemen hastaneye gidin.
kaynak: DSÖ; Sağlık Bakanlığı
Hepatit A, kirli el, su ve yiyecekle bulaşan sarılıktır. Aşısı takvimde 18 ve 24. aydadır, iki dozu tam olan çocuk büyük
ölçüde korunur. Aşısız çocuk hasta biriyle temas ettiyse iki hafta içinde aşı yapılabilir, bekletmeden aile hekimine
gidin. Küçük çocukta çoğunlukla grip gibi geçer; büyükte halsizlik, bulantı, karın ağrısı, koyu idrar ve sararma yapar.
Birkaç haftada iyileşir, süregen hastalığa dönmez. Hasta çocuğa doktora sormadan parasetamol dahil ilaç vermeyin,
sararmadan sonra bir hafta okula göndermeyin. Ellerini sabunla yıkatın.

## cocukta-kene
anahtar: \bkene\w*[a-z ]{0,20}
haric: hamile|gebe|kenetle|kenevir
uyari: Kene ısırığından sonraki 10 günde ateş, halsizlik, baş ağrısı ya da kanama olursa hemen hastaneye gidin.
kaynak: ECDC; DSÖ
Çocuğunuzda kene görürseniz ezmeyin, koparmayın, üzerine kolonya, gaz yağı ya da ateş tutmayın. En iyisi en yakın
sağlık kuruluşunda çıkarttırmaktır. Hemen ulaşamıyorsanız eldivenle, ince uçlu cımbızla deriye en yakın yerden tutup
bükmeden düz çekin; sonra yeri sabunla yıkayın, ellerinizi temizleyin, keneyi elle öldürmeyin. Ağız parçası kalırsa
kazımayın, gösterin. Tarihi yazın ve en az 10 gün ateşine bakın. Kırdan dönünce saç dibi, kulak arkası, koltuk altı ve
kasıklara bakın; açık renk uzun giysi giydirin, paçayı çoraba sokun.

## yara-ve-tetanos
anahtar: (tetanos|pasli)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|yara|bebe|pasli
haric: hamile|gebe
uyari: Derin, kirli ya da ısırık yarasında veya durmayan kanamada hemen acile gidin, aşı kartını götürün.
kaynak: CDC; Sağlık Bakanlığı
Aşıları tam olan çocukta küçük ve temiz yarada tetanos aşısı çoğunlukla gerekmez. Derin, topraklı, paslı ya da ısırıkla
olmuş yarada son aşının üzerinden 5 yıldan, temiz yarada 10 yıldan çok geçtiyse ek doz yapılır. Aşısı eksikse ya da
bilinmiyorsa aşıyla birlikte koruyucu serum da gerekebilir. Aşı kartıyla mümkünse aynı gün, en geç iki gün içinde
başvurun. Yarayı bol akan su ve sabunla 5 dakika yıkayın, bastırarak kanamayı durdurun, temiz bezle kapatın; toz, kahve
ya da diş macunu koymayın.

## rota-asisi
anahtar: \brota\w*[a-z ]{0,15}
baglam: \basi|bebe|aylik|zorunlu|rota
haric: hamile
kaynak: CDC; DSÖ
Rota aşısı ağızdan damlatılır ve bebeği ağır kusma ve ishalden korur. İlk dozu 6. haftadan sonra, en geç 15. haftaya
girmeden verilmelidir; bütün dozlar 8. aya kadar biter, geç kalınırsa sonradan başlanmaz. Markasına göre 2 ya da 3
dozdur. Türkiye'de takvimde olup olmadığını ve ücretini aile hekiminize sorun, erken karar verin. Hafif ishal ve
huysuzluk yapabilir. Daha önce bağırsak düğümlenmesi geçiren ya da ağır bağışıklık yetmezliği olan bebeğe yapılmaz.
Sonraki bir haftada bacaklarını çekerek ağlama, kusma ya da kanlı kaka olursa hemen gidin. Bezini değiştirince
ellerinizi yıkayın.

## meningokok-asisi
anahtar: (meningokok|menenjit asi|menenjit igne)\w*[a-z ]{0,20}
haric: hamile
kaynak: DSÖ; CDC
Meningokok aşısı zorunlu değildir ama önerilir: seyrek görülen, saatler içinde ağırlaşabilen menenjit ve kan
enfeksiyonuna karşı korur. İki tür vardır, ACWY ve B; birbirinin yerine geçmez. Bebeklikten başlayarak yapılabilir, doz
sayısını ve takvimini çocuk doktoru belirler. Ücretsiz olup olmadığını aile hekiminize sorun. Dalağı olmayan, bağışıklığı
zayıf çocuklara ve hac, umre yolcularına özellikle önerilir. B aşısından sonra ateş daha sıktır, önceden doktora sorun.
Aşılı çocukta bile ateşle basınca solmayan döküntü acildir.

## hpv-asisi
anahtar: \bhpv\w*[a-z ]{0,20}|rahim agzi kanser\w* asi\w*[a-z ]{0,20}
baglam: cocu|kizi|oglu|\byas|\basi|zorunlu
haric: hamile|gebe|emzir
kaynak: CDC; DSÖ
HPV aşısı, rahim ağzı kanserinin ve genital siğilin başlıca nedeni olan virüse karşı korur; en yararlı olduğu dönem
9–14 yaştır, çünkü virüsle karşılaşmadan önce yapılır. Bu yaşta çoğunlukla 2 doz yeterlidir, 15 yaşından sonra
başlanırsa 3 doz gerekir. Erkek çocuklara da yapılır. Kısırlık yapmaz, cinselliği erken başlatmaz. Kolda ağrı ve hafif
ateş olabilir; aşıdan sonra 15 dakika oturtun, çünkü ergenler iğneden sonra bayılabilir. Türkiye'de ücretsiz uygulanıp
uygulanmadığını aile hekiminize sorun. Aşılı kadınlar da ileride smear taramasını sürdürmelidir.

## cocukta-grip-asisi
anahtar: grip asi\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas|aylik
haric: hamile|gebe|emzir
kaynak: CDC; DSÖ
Grip aşısı 6 aylıktan büyük çocuklara her yıl yapılabilir; en uygun zaman ekim ve kasım aylarıdır, ama kış boyunca da
olur. 9 yaşından küçük çocuk ilk kez aşılanıyorsa en az 4 hafta arayla 2 doz gerekir. Astım, kalp, böbrek hastalığı,
diyabet ve bağışıklık sorunu olan çocuklar için özellikle önemlidir. Aşı grip yapmaz; kolda ağrı ve bir gün hafif ateş
görülebilir. Yumurta alerjisi çoğunlukla engel değildir, doktora söyleyin. 6 aydan küçük bebeğe yapılmaz, onu korumanın
yolu evdeki büyüklerin ve gebeyken annenin aşılanmasıdır. Soğuk algınlığından korumaz.

## asili-cocukta-hastalik
anahtar: (\basi\w*[a-z ]{0,15}rag|\basili (cocu|bebe|oglum|kizim)\w*[a-z ]{0,15}(sucicegi|kizamik|kabakulak|hasta|yakalan))\w*[a-z ]{0,20}
haric: hamile|gebe|otizm|emzir
kaynak: CDC
Aşılı çocuk da nadiren hastalanabilir, ama hastalık çoğunlukla çok daha hafif geçer. Tek doz suçiçeği aşısı ağır
hastalığı büyük ölçüde önler; aşılıda birkaç kabarcık, az ateş görülebilir, yine de kabuklanana kadar bulaşıcıdır. İki
doz kızamık aşısı 100 çocuktan yaklaşık 97'sini korur. Hastalıkla karşılaşan aşısız çocuğa ilk 3 gün içinde kızamık,
3–5 gün içinde suçiçeği aşısı yapılması hastalığı önleyebilir; aynı gün aile hekimini arayın. "Hastalığı geçirip
bağışıklansın" diye çocuğu hastaya götürmeyin. Gebe ve yenidoğanla teması kesin, doktora gitmeden telefonla haber
verin.

## asi-gecikmesi
anahtar: \basi\w*[a-z ]{0,20}(gecik|kacir|atla|unut|eksik|gec kal|yaptirma)\w*[a-z ]{0,20}|(gecik|kacir|atla|unut|eksik)\w*[a-z ]{0,10} asi\w*[a-z ]{0,20}
haric: hamile|gebe|emzir|kira|otizm
kaynak: CDC; Sağlık Bakanlığı
Aşı geciktiyse baştan başlamak gerekmez, kaldığı yerden sürdürülür; yapılmış dozlar geçerlidir. En kısa sürede aile
hekiminize gidin, eksikler için yeni bir takvim yapılır ve birkaç aşı aynı gün, ayrı yerlerden güvenle uygulanabilir.
Birkaç günlük gecikme sorun değildir, ama bebek o sürede boğmaca ve kızamık gibi hastalıklara açık kalır. Rota aşısında
üst yaş sınırı vardır, beklemez. Kart kaybolduysa e-Nabız ve aile hekimliği kaydına bakılır. Aşı konusunda
kararsızsanız çekindiğiniz noktayı doktora açıkça sorun; ertelemek riski azaltmaz, artırır.

## asi-ve-otizm
anahtar: \basi\w*[a-z ]{0,20}(otizm|zarar|civa|kisir|aluminyum|yan etki|tehlike|guvenli)\w*[a-z ]{0,20}|otizm\w*[a-z ]{0,15}\basi\w*[a-z ]{0,20}
haric: hamile|gebe|emzir
kaynak: CDC; DSÖ
Aşılar otizm yapmaz: milyonlarca çocukla yapılan çalışmalarda aşılı ve aşısız çocuklarda otizm oranı aynı bulunmuştur.
Bu söylentiyi başlatan çalışma sahte veri nedeniyle geri çekilmiş, yazarının hekimlik yetkisi alınmıştır. Belirtilerin
aşı yaşında, 12–18 ayda fark edilmesi rastlantıdır. Aşı kısırlık yapmaz; içindeki alüminyum miktarı besinlerle
alınandan azdır. Sık yan etkiler hafif ateş, kolda ya da bacakta şişlik ve huysuzluktur; ağır alerji yaklaşık milyonda
birdir ve bu yüzden aşıdan sonra 15–30 dakika beklenir. Aşısız kalmanın riski çok daha büyüktür. Kaygınızı aile
hekiminizle konuşun.

## hastayken-asi
anahtar: (hasta\w*|nezle|ates\w*|ishal|antibiyotik\w*|oksur\w*)[a-z ]{0,20}(ken|olan|iken|varken)?[a-z ]{0,12}\basi\w* (yap|ol|vur|gun)\w*[a-z ]{0,20}|\basi gun\w*[a-z ]{0,15}(hasta|ates|nezle)\w*[a-z ]{0,20}
haric: hamile|gebe|emzir|sonra
kaynak: CDC
Hafif nezle, öksürük, ishal ya da ateşsiz soğuk algınlığı aşıya engel değildir; antibiyotik kullanmak da çoğunlukla
engel olmaz. 38 derecenin üzerinde ateş varsa ya da çocuk belirgin hastaysa birkaç gün ertelenir, iyileşince hemen
yapılır. Aşıdan önceki muayenede son günlerdeki hastalığı, kullandığı ilacı, önceki aşıdaki tepkiyi ve alerjisini
söyleyin. Uzun süre kortizon kullanan ya da bağışıklığı zayıf çocukta canlı aşılar için doktora sorulur. Erken doğan
bebeklerin aşıları doğum tarihine göre, zamanında yapılır. Aşı sonrası ateş, aşının hastalığı artırdığını göstermez.

## verem-asisi-izi
anahtar: (verem asi|\bbcg)\w*[a-z ]{0,20}|(asi (yeri|iz)|kol\w*)[a-z ]{0,20}(iltihap|irin|cerahat|akinti)\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: DSÖ; Sağlık Bakanlığı
Verem (BCG) aşısı 2. ayın sonunda sol omuza yapılır. 2–6 hafta sonra kızarık bir sertlik, ardından irinli küçük bir
yara ve kabuk oluşur; 2–3 ayda kendiliğinden iyileşip iz bırakır. Bu beklenen seyirdir. Sıkmayın, krem, antiseptik ya
da antibiyotik sürmeyin, bant yapıştırmayın; gevşek pamuklu giydirin, banyo yaptırabilirsiniz, ovmadan kurulayın. İz
kalmaması aşının tutmadığını göstermez, yeniden yapılması çoğunlukla gerekmez. Koltuk altında cevizden büyük, kızaran
ya da akan beze, giderek genişleyen yara ya da ateş olursa aile hekimine gösterin.

## adrenalin-kalemi
anahtar: (adrenalin|epipen|penepin|oto ?enjektor)\w*[a-z ]{0,20}
haric: hamile|gebe
uyari: Ağır alerjide önce kalemi hemen uygulayın, sonra 112'yi arayın; belirtiler geçse de hastaneye gidin.
kaynak: AAAAI; NHS
Adrenalin kalemi ağır alerjide hayat kurtarır, geç kalmak kullanmaktan daha tehlikelidir. Nefes darlığı, ses kısılması,
dil şişmesi, bayılacak gibi olma ya da döküntüyle birlikte kusma varsa uyluğun dış yanına, gerekirse giysinin üstünden
bastırılır, 3–10 saniye tutulur. Çocuğu yatırıp bacaklarını yükseltin, nefesi darsa oturtun, birden ayağa kaldırmayın.
5–15 dakikada düzelmezse ikinci kalem kullanılır. Alerji şurubu yerine geçmez. İki kalem hep çocuğun yanında olsun,
okul ve bakıcı deneme kalemiyle öğrensin, son kullanma tarihini takvime yazın, arabada bırakmayın.

## polen-alerjisi
anahtar: (polen|saman nezle|bahar alerji|mevsimsel alerji|alerjik (nezle|rinit))\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: NHS; AAP
Polen alerjisinde ateş olmadan haftalarca hapşırma, sulu burun akıntısı, burun ve göz kaşıntısı görülür; soğuk
algınlığı 1–2 haftada biter. Polen yoğun saatlerde pencereyi ve araba camını kapatın, dışarıdan gelince üstünü
değiştirip yüzünü ve saçını yıkayın, çamaşırı içeride kurutun, güneş gözlüğü ve şapka taktırın. Burnunu tuzlu suyla
yıkayın. Yetmezse doktor alerji şurubu ve burun spreyi yazar; mevsimden önce başlamak daha etkilidir. Uyku yapan eski
ilaçları kendiniz vermeyin. Öksürük, hışıltı ya da koşunca nefes darlığı da varsa astım araştırılır.

## ev-tozu-alerjisi
anahtar: (ev tozu|akar|mite)\w*[a-z ]{0,20}|toz\w* alerji\w*[a-z ]{0,20}
baglam: alerji|\bakar|ev tozu
haric: hamile|gebe|su\b
kaynak: NHS
Ev tozu akarı alerjisinde yıl boyu sabahları hapşırma, burun tıkanıklığı ve kaşıntı olur. En önemli yer yataktır:
çarşaf ve kılıfları haftada bir 60 derecede yıkayın, yatak ve yastığa akar geçirmez kılıf takın, yün yorgan ve
battaniyeyi kaldırın. Peluş oyuncağı azaltın, kalanı 60 derecede yıkayın ya da bir gün dondurucuda tutun. Yatak
odasından halıyı ve kalın perdeyi çıkarın, nemli bezle toz alın, HEPA filtreli süpürge kullanın, süpürürken çocuk odada
olmasın. Odayı havalandırın, nem yüzde 50'yi geçmesin. Yakınması sürüyorsa alerji doktoruna gidin.

## kuruyemis-alerjisi
anahtar: (fistik|findik|ceviz|susam|kuruyemis)\w* alerji\w*[a-z ]{0,20}
haric: hamile|gebe
uyari: Yedikten sonra nefes darlığı, dil şişmesi ya da döküntüyle kusma olursa adrenalin uygulayın ve 112'yi arayın.
kaynak: NIH; AAAAI
Kuruyemiş ve susam alerjisi ağır tepki yapabilir ve çoğunlukla kalıcıdır; bu yüzden tanıyı alerji doktoru koymalıdır.
Bir türe alerjisi olan çocuk ötekilere de alerjik olabilir, hangilerini yiyebileceği testle belirlenir; evde denemeyin.
Etiketi her alışta yeniden okuyun: çikolata, bisküvi, tahin, humus, simit ve pesto gizli kaynak olabilir. Adrenalin
kalemini hep yanında taşıyın, okula yazılı acil planı verin, paylaşılan yiyecek yememeyi öğretin. Alerjisi olmayan
bebeklere ise ezilmiş kuruyemişi 6. aydan sonra düzenli vermek alerjiyi azaltır; ağır egzaması varsa önce doktora
sorun.

## ilac-alerjisi
anahtar: (penisilin|antibiyotik|ilac)\w* alerji\w*[a-z ]{0,20}|(antibiyotik|ilac)\w*[a-z ]{0,20}(dokuntu|kizarik|kabar)\w*[a-z ]{0,20}
haric: hamile|gebe
uyari: Sonraki dozu vermeden doktoru arayın; nefes darlığı, yüzde şişme, soyulan ya da ağızda yara yapan döküntüde hemen 112'yi arayın.
kaynak: AAAAI; CDC
Bir sonraki dozu vermeden doktoru arayın ve aynı gün gösterin. Antibiyotik alırken çıkan döküntü çoğunlukla hastalığın
virüsündendir, ama alerji de olabilir; ayrımı doktor yapar. Döküntünün fotoğrafını çekin; ilacın adını, kaçıncı günde ve
dozdan ne kadar sonra çıktığını yazın. İlk bir saatte çıkan, yer değiştiren kaşıntılı kabarıklık gerçek alerjiyi
düşündürür. "Penisilin alerjisi var" denen çocukların çoğunda testle alerji bulunmaz, alerji doktorunda denetlettirin.
Kesinleşen alerjiyi her sağlık görevlisine bildirin.

## alerji-testi
anahtar: alerji\w* (test|panel|tahlil)\w*[a-z ]{0,20}|(ige|provokasyon)\w* test\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: AAAAI; AAP
Alerji testi her yaşta, bebekte de yapılabilir; ama yakınması olmayan çocuğa tarama amacıyla önerilmez. Test yalnızca
duyarlılığı gösterir: olumlu çıkan besini çocuk sorunsuz yiyorsa kesmek gerekmez, gereksiz diyet beslenmesini bozar ve
gerçek alerji yaratabilir. Kesin tanı öykü ve gerekirse hastanede yapılan yedirme testidir, bunu evde denemeyin. Deri
testinden önce alerji şurubu çoğunlukla birkaç gün kesilir, kaç gün olduğunu sorun. Kan testi ilaçtan etkilenmez. Saç,
biyorezonans ve IgG "intolerans" panelleri güvenilir değildir. Yediklerini ve belirtileri yazıp götürün.

## hayvan-alerjisi
anahtar: (kedi|kopek|hayvan|tuy)\w* alerji\w*[a-z ]{0,20}|alerji\w*[a-z ]{0,20}(kedi|kopek)\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: AAAAI; genel bilgi
Hayvanı hemen vermeniz gerekmez: önce alerjiyi testle doğrulatın ve doktorla konuşun. Belirtiler hafifse evde şunlar
yapılır: yatak odasına sokmayın, kumaş kaplı eşya ve halıyı azaltın, HEPA filtre kullanın, hayvanı haftada bir yıkayın,
dokununca el yıkatın. Belirtiler bunlara ve ilaca karşın sürüyorsa ya da astımı varsa en etkili çözüm hayvana yeni bir
yuva bulmaktır; alerjen evde aylarca kalabilir. Alerji tüyden değil, deri ve tükürükteki proteinden olur; "alerji
yapmayan" cins yoktur. Nefes darlığı ve hışıltı varsa bekletmeden muayene ettirin.

## cocukta-sedef
anahtar: (sedef|psoriazis)\w*[a-z ]{0,20}
haric: hamile|gebe|dugme
kaynak: NHS; genel bilgi
Sedef, deri hücrelerinin hızlı yenilenmesinden olan, bulaşıcı olmayan süregen bir hastalıktır. Dirsek, diz ve saçlı
deride kalın gümüş rengi kabuklu kırmızı alanlar yapar; bebekte bez bölgesinde parlak, sınırlı kızarıklık olabilir.
Boğaz iltihabından sonra birden damla damla çıkan türü çoğunlukla aylar içinde geçer, beta araştırılır. Kabuğu
koparmayın, her gün yağlı nemlendirici sürün, ılık kısa banyo yaptırın; ölçülü güneş yarar. İlaçlı kremi doktor yazar,
kortizonu birden kesmeyin. Eklemi ağrıyıp şişiyorsa söyleyin. Çocuğa bulaşmadığını ve suçu olmadığını anlatın, okuluna
da bilgi verin.

## gul-hastaligi
anahtar: (gul hastal|pityriasis|pitriyazis|madalyon hastal)\w*[a-z ]{0,20}
kaynak: NHS; genel bilgi
Gül hastalığı (pityriasis rosea) önce gövdede madalyon gibi tek bir pullu leke, 1–2 hafta sonra sırtta çam ağacı
biçiminde dizilen küçük pembe lekelerle ortaya çıkar. Bir virüsle ilişkili olduğu düşünülür, ama evde ve okulda kolay
bulaşmaz; okula gidebilir. Çoğunlukla 6–10 haftada iz bırakmadan kendiliğinden geçer. Ilık kısa duş, sabunsuz
temizleyici ve nemlendirici kaşıntıyı azaltır; sıcak su artırır. Çok kaşınıyorsa doktor krem ya da şurup yazar. İlk
leke mantara benzer, kesin tanı için bir kez gösterin. Gebelikte çıkarsa beklemeden doktora haber verin.

## dudak-kenari-yarasi
anahtar: (dudak|agiz)\w* (kenar|kose)\w*[a-z ]{0,20}|perles\w*[a-z ]{0,20}|duda[kg]\w*[a-z ]{0,10}(catla|kuru|soyul)\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi|\byas|perles|yara
haric: hamile|gebe
kaynak: NHS; genel bilgi
Ağız kenarındaki çatlak ve yara çocuklarda en çok tükürüğün birikmesinden olur: emzik, parmak emme, dudak yalama ve
salya deriyi ıslatır, üstüne mantar ya da bakteri eklenir. Bölgeyi suyla nazikçe silip kurulayın, günde birkaç kez
vazelin sürün, dudağını yalamasın diye yanında renksiz nemlendirici bulundurun. Emziği yıkayın, ekşi ve tuzlu yiyeceği
birkaç gün azaltın. Bir haftada geçmezse, sarı kabuk yaparsa ya da yayılırsa doktor uygun kremi yazar. Sık yineliyorsa
demir ve B vitamini eksikliğine baktırın. Kümelenmiş su dolu kabarcıklar uçuktur, bebekten uzak tutun.

## tirnak-batmasi
anahtar: tirna\w*[a-z ]{0,15}(bat|gomul|iltihap|irin)\w*[a-z ]{0,20}
haric: hamile|gebe|cam
kaynak: NHS; genel bilgi
Tırnak batmasında ayağı günde 2–3 kez 10–15 dakika ılık tuzlu suda bekletip iyice kurulayın, geniş burunlu ayakkabı ve
pamuklu çorap giydirin. Tırnağı düz kesin, köşeleri yuvarlamayın ve derin almayın; batan yeri evde makasla oymayın.
Bebeklerde tırnaklar yumuşak olduğu için kenar kızarıklığı sıktır, çoğu ılık su ve gevşek patikle geçer. İrin, artan
şişlik, yürürken ağrı ya da kızarıklığın yayılması varsa doktora gidin; gerekirse tırnağın kenarı uyuşturularak alınır.
Diyabeti ya da bağışıklık sorunu olan çocukta hiç beklemeyin.

## cocukta-migren
anahtar: migren\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|emzir
uyari: Birden başlayan en şiddetli ağrı, ateşle ense sertliği, bilinç bulanıklığı ya da güçsüzlükte hemen 112'yi arayın.
kaynak: AAP; NHS
Çocuklarda da migren olur; ağrı çoğunlukla alnın iki yanındadır, zonklar, bulantı yapar, ışık ve sesten rahatsız eder,
uyuyunca geçer. Birkaç saat sürebilir. Atak başlarken karanlık ve sessiz odada yatırın, alnına serin bez koyun, su
için; doktorun yazdığı ilaç erken verilirse daha iyi etki eder. Ayda birkaç günden çok ağrı kesici ağrıyı artırır. Uyku
düzeni, kahvaltı, su, hareket ve az ekran atakları azaltır; ağrı günlüğü tutun. Gece uyandıran, sabah kusturan, giderek
artan ya da görme ve denge bozukluğu yapan ağrıda geciktirmeden doktora gidin.

## beyin-sarsintisi
anahtar: (beyin sarsinti|sarsinti gecir|kafa travma)\w*[a-z ]{0,20}
haric: hamile|gebe
uyari: Bayılma, yineleyen kusma, artan baş ağrısı, uyandırılamama, nöbet ya da güçsüzlükte hemen 112'yi arayın.
kaynak: CDC
Beyin sarsıntısında ilk 1–2 gün dinlenmek, sonra günlük yaşama adım adım dönmek önerilir; çocukların çoğu birkaç gün
içinde okula dönebilir ve uzun süre karanlık odada yatmak iyileşmeyi geciktirir. Baş ağrısı, sersemlik, unutkanlık,
huysuzluk ve uyku değişikliği çoğunlukla 2–4 haftada geçer. Belirtiler saatler sonra da çıkabilir, ilk gece yakınında
olun. Ekranı ilk günlerde azaltın, ağrı artarsa etkinliğe ara verin. Spora aynı gün dönmez; belirtisiz olunca doktor
onayıyla aşamalı başlar, çünkü ikinci darbe daha tehlikelidir. Okula ve antrenöre haber verin.

## goz-tembelligi
anahtar: (goz\w* tembel|ambliyopi|goz\w* kapama|kapama tedavi)\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: AAO; NHS
Göz tembelliği, bir gözün az kullanılması nedeniyle beynin o gözden net görmeyi öğrenememesidir. Çocuk çoğunlukla fark
etmez, çünkü öteki göz iyi görür; bu yüzden 3–4 yaşta görme taraması şarttır. Nedeni şaşılık, iki göz arasındaki numara
farkı ya da kapak düşüklüğü olabilir. Tedavi gözlük ve sağlam gözün günde belirli saatlerde kapatılmasıdır; en etkili
dönem 7 yaşından öncedir, sonra da yarar görülebilir. Bandı oyun, çizim ve kitap sırasında takın, takvime çıkartma
yapıştırın, okuluna haber verin. Kendiliğinden bırakmayın. Süreyi göz doktoru ayarlar.

## sasilik-ameliyati
anahtar: sasi\w*[a-z ]{0,15}(ameliyat|tedavi|duzel)\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: AAO; NHS
Şaşılıkta önce gözlük ve göz tembelliği tedavisi yapılır; bazı kaymalar yalnız gözlükle düzelir. Ameliyat, göz
kaslarının yerini ayarlar, genel anesteziyle yaklaşık bir saat sürer ve çocuk çoğunlukla aynı gün eve döner. Doğuştan
belirgin kaymada çoğunlukla ilk iki yaşta, ötekilerde göz tembelliği düzeldikten sonra yapılır. Sonrasında gözde 2–3
hafta kızarıklık ve batma olur, damla kullanılır; yüzmek ve kum oyunu birkaç hafta yasaktır. Bazı çocuklarda ikinci
ameliyat gerekir, gözlük sürer. İlk 4 aydan sonra süren ya da birden başlayan kaymayı bekletmeden gösterin.

## kulakta-sivi
anahtar: (kula[kg]\w*[a-z ]{0,10}siv|seroz otit|efuzyonlu)\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: NHS; AAP
Orta kulakta sıvı, çoğunlukla nezle ya da kulak iltihabından sonra kalır; ağrı ve ateş yapmaz, ama çocuk az duyabilir:
televizyonu açar, seslenince dönmez, okulda dalgın görünür. Antibiyotik ve soğuk algınlığı ilacı işe yaramaz. Çoğunda 3
ay içinde kendiliğinden geçer, bu sürede işitmesi izlenir. Yüzüne bakarak, yakından ve yavaş konuşun, öğretmenine
söyleyin, evde sigara içirmeyin. 3 aydan uzun sürer, işitme ya da konuşma etkilenirse kulak burun boğaz doktoru tüp
takmayı, geniz etini almayı önerebilir. Uçakta ağrı olabilir, inişte bir şey içirin.

## cocukta-isitme-kaybi
anahtar: (isitme (kaybi|cihaz)|duymuyor gibi|az duyuyor|iyi duymuyor|koklear|biyonik kulak)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas|isitme|koklear
haric: hamile|gebe
kaynak: CDC; NHS
İşitme kaybında zaman çok değerlidir: yenidoğan taramasından kalan bebekte kesin test 3. aya, cihaz ve eğitim 6. aya
kadar başlamalıdır; böylece konuşma yaşıtlarına yakın gelişebilir. Tarama geçilse de sonradan kayıp olabilir. Sese
dönmeme, 9 ayda hece çıkarmama, televizyonu çok açma, sözcükleri yanlış anlama ve geç konuşma işarettir; yaşa uygun,
ağrısız işitme testi her yaşta yapılır. Cihaz uyanık olduğu sürece takılır, pil düğme pildir, yutmaya karşı kilitli
olsun. İleri kayıpta koklear implant konuşulur. Birden gelişen kayıpta aynı gün hastaneye gidin.

## bademcik-geniz-eti-ameliyati
anahtar: (bademci\w*|geniz et\w*)[a-z ]{0,20}(ameliyat|al(in|dir)|sonras)\w*[a-z ]{0,20}
haric: hamile|gebe
uyari: Ağızdan ya da burundan taze kan gelir, kan kusar ya da su içemezse saat kaç olursa olsun hemen acile gidin.
kaynak: NHS
Bademcik ve geniz eti ameliyatı en çok uykuda nefes durması ve yılda çok sık yineleyen bademcik iltihabında yapılır.
Kısa sürer, çocuk çoğunlukla aynı gün ya da ertesi gün eve döner. Boğaz ağrısı iki haftaya kadar sürer, 3–7. günlerde
artar; kulak ağrısı da yapar. Ağrı kesiciyi doktorun yazdığı saatlerde verin, bol su içirin, normal yemeğe erken
dönsün; çiğnemek iyileşmeyi hızlandırır. Boğazda beyaz-sarı tabaka ve ağız kokusu iyileşmenin parçasıdır. Yaklaşık iki
hafta okul, spor ve kalabalıktan uzak tutun; kanama riski bu süre boyunca vardır.

## sunnet-sonrasi-bakim
anahtar: sunnet\w*[a-z ]{0,15}(sonra|bakim|yara|pansuman|sis|iyiles|banyo)\w*[a-z ]{0,20}
haric: hamile|gebe
uyari: Durmayan kanama, 8–12 saat idrar yapamama, ateş ya da yayılan kızarıklıkta hemen hastaneye gidin.
kaynak: NHS; AAP
Sünnetten sonra birkaç gün şişlik, morluk ve sarımsı tabaka görülebilir; sarı tabaka iltihap değildir, silmeyin.
Doktorun önerdiği kremi ya da vazelini her bez değiştirmede bolca sürün ki yara beze yapışmasın; büyük çocuğa gevşek iç
çamaşırı ya da entari giydirin. Bez ve pansuman yapışırsa ılık suyla ıslatıp çözün. Ne zaman banyo yapacağını cerraha
sorun. Ağrı kesiciyi yalnız yazıldığı kadar verin. Küçük kan lekesi olağandır; damlayan kanamada temiz bezle 5 dakika
sürekli bastırın. Bisiklet ve top oyununa iki hafta ara verin. Çoğu 7–10 günde iyileşir.

## cocukta-kirik
anahtar: (kiril|kirik|catla\w* kemik)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|kol|bacak|kemik|bebe
haric: hamile|gebe|dis|kalp|kalb|oyuncak|bardak|tirnak|guven
uyari: Biçimi bozuk, kemiği görünen, parmakları soğuk ya da mor kol ve bacakta kıpırdatmadan 112'yi arayın.
kaynak: NHS; AAP
Kırıktan kuşkulanıyorsanız kolu ya da bacağı bulduğunuz konumda karton, dergi ya da yastıkla destekleyip sabitleyin,
düzeltmeye çalışmayın. Üzerine bezle sarılı buzu 15 dakika koyun, yüzük ve saati çıkarın, ameliyat gerekebileceği için
yiyecek ve içecek vermeyin. Şişlik, dokununca belirli bir noktada ağrı, basamama ve kolunu kullanmama kırığı
düşündürür; parmağını oynatabilmesi kırık olmadığını göstermez. Kırıkçıya, çıkıkçıya götürmeyin: kalıcı sakatlık
olabilir. Yürümeyen bebekte ya da nedeni açıklanamayan kırıkta ayrıntılı inceleme gerekir. Çocuk kemikleri çoğunlukla
3–6 haftada kaynar.

## perthes
anahtar: (perthes|kalca kemik\w* erime)\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: NHS; genel bilgi
Perthes hastalığında kalça kemiğinin başına bir süre yeterli kan gitmez; kemik yumuşar, sonra yıllar içinde yeniden
oluşur. En çok 4–8 yaş arası erkek çocuklarda görülür. Haftalardır süren topallama, kasık, uyluk ya da dizde ağrı
yapar; dize vuran ağrı kalçayı gizleyebilir. Film ve bazen MR ile anlaşılır. Küçük yaşta sonuç çoğunlukla iyidir:
zıplama ve koşu sınırlanır, yüzme ve germe önerilir, bazılarında alçı ya da ameliyat gerekir. Çocuk ortopedisi düzenli
izler. Bir haftadan uzun topallama gösterilmelidir; ateşle birlikte hiç basamayan çocuk aynı gün acile gitmelidir.

## rasitizm
anahtar: (rasitizm|kemik yumusa)\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: AAFP; RCH
Raşitizm, D vitamini ya da kalsiyum eksikliğinde çocuk kemiğinin yumuşamasıdır; en çok 6–18 ayda görülür. El
bileklerinde kalınlaşma, bacaklarda eğrilik, geç yürüme, kapanmayan geniş bıngıldak, göğüste boncuk gibi çıkıntı,
terleme ve geç diş çıkması ipuçlarıdır. Kan tahlili ve el bileği filmiyle tanı konur, uygun tedaviyle çoğu düzelir.
Korunmak kolaydır: doğumdan başlayarak her gün D vitamini verin, 1 yaşından sonra yeterli süt ve yoğurt, her gün açık
hava. Yüksek dozlu ampulü kendiniz vermeyin, zehirlenme yapabilir. Düzelmeyenlerde kalıtsal nedenler araştırılır.

## buyume-hormonu
anahtar: (buyume hormon|boy uzatma igne|hormon igne)\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: genel bilgi
Büyüme hormonu yalnızca eksikliği kanıtlanan ya da belirli hastalıkları olan çocuklara verilir; sağlıklı kısa çocuğu
uzatmak için kullanılmaz. Kuşkulandıran, boyun yaşıtlarına göre çok kısa olması kadar yılda 4–5 santimden az
uzamasıdır; bu yüzden 6 ayda bir aynı yerde ölçün. Doktor anne baba boyuna, kemik yaşına, tiroide, çölyağa ve gerekirse
hormon uyarı testine bakar. Tedavi yıllarca, her akşam küçük bir iğneyle sürer ve ne kadar erken başlarsa o kadar
yararlıdır. Boy uzatan hap, takviye ve internet ürünleri işe yaramaz. Çocuk endokrin doktoruna gidin.

## uyurgezerlik
anahtar: (uyurgezer|uyku\w*da\w* (yuru|gez|dolas))\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: AAP; NHS
Uyurgezerlik 4–12 yaşta sıktır, uykunun ilk saatlerinde olur ve çoğu ergenlikte kendiliğinden geçer; ruhsal hastalık
belirtisi değildir. Uyandırmak tehlikeli değildir, ama şaşırıp korkabilir: sakin sesle yatağına yönlendirin, sabah alay
etmeyin, hatırlamaz. En önemlisi güvenlik: dış kapıyı ve pencereyi kilitleyin, merdivene kapı koyun, ranzada üstte
yatırmayın, yerdeki oyuncağı toplayın. Uykusuzluk, ateş ve düzensiz saat artırır; erken yatırın. Her gece aynı saatte
oluyorsa 15 dakika önce hafifçe uyandırmak yardımcı olabilir. Kasılma, yaralanma, horlama ya da gündüz uyuklama varsa
doktora gidin.

## kabus-goren-cocuk
anahtar: (kabus|kotu ruya|korkulu ruya)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|bebe
haric: hamile|gebe
kaynak: AAP
Kâbus gecenin ikinci yarısında görülür; çocuk uyanır, korkar, rüyasını hatırlar ve sizi ister. Gece teröründe ise
uyanmaz ve sabah hatırlamaz. Yanına gidin, sarılın, güvende olduğunu söyleyin, ışığı loş açın ve kendi yatağında
yanında biraz oturun. Rüyayı o an uzun uzun konuşmayın; gündüz resmini çizip mutlu bir son bulabilirsiniz. Yatmadan
önce ekranı ve korkulu öyküyü kesin, uykuyu düzenli tutun, sevdiği oyuncağı yanına verin. Haftada birkaç kez sürüyor,
uyumaktan korkuyor ya da kötü bir olaydan sonra başladıysa çocuk psikoloğuna danışın.

## zehirli-bitki-ve-mantar
anahtar: (zehirli|yabani) (bitki|mantar|ot|cicek)\w*[a-z ]{0,20}|(zakkum|salon bitki|ev bitki|difenbahya)\w*[a-z ]{0,20}|mantar yedi\w*[a-z ]{0,20}
haric: yedirilir|verilir|ayak|sac
uyari: Çocuk bilinmeyen bitki ya da mantar yediyse belirti beklemeden 114 Zehir Danışma'yı, durumu kötüyse 112'yi arayın.
kaynak: UZEM; genel bilgi
Bitki ya da mantar yiyen çocuğu kusturmayın, süt ya da yoğurt vermeyin; ağzındakini çıkarın, ağzını suyla silin.
Bitkinin kendisini ya da fotoğrafını, yediği miktarı ve saati not edip hastaneye götürün. Yabani mantar en
tehlikelisidir: belirtiler 6–24 saat sonra başlasa bile karaciğeri bozabilir, pişirmek zehrini yok etmez; çocuğa hiç
yedirmeyin. Zakkum, difenbahya, hint yağı tohumu ve zambak soğanı evde ve bahçede risklidir. Saksıları ulaşamayacağı
yere koyun, adını bilmediğiniz bitkiyi eve almayın. Ağız yanması ve salya olursa da arayın.

## soguk-isirigi
anahtar: (soguk isir|donma tehlike|\bdonuk (el|parmak|burun)|parma[kg]\w*[a-z ]{0,10}dondu|hipotermi)\w*[a-z ]{0,20}
baglam: cocu|bebe|oglu|kizi|parmak|soguk
haric: hamile|gebe|buzlu|dondurulmus
uyari: Uyuşuk, sert ve beyaz deri, durmayan titreme, uyku hâli ya da konuşma bozukluğunda hemen 112'yi arayın.
kaynak: NHS; CDC
Soğuk ısırığında çocuğu sıcak bir yere alın, ıslak giysilerini çıkarın, kuru battaniyeye sarın ve ılık içecek verin.
Etkilenen el ya da ayağı 37–39 derecelik ılık suda, yaklaşık yarım saat ısıtın; ovmayın, kar sürmeyin, soba, saç
kurutma makinesi ya da sıcak su torbası tutmayın, çünkü hissetmeden yanar. Yeniden donma olasılığı varsa ısıtmayı
hastaneye bırakın. Kabarcığı patlatmayın. Soğukta kat kat giydirin, şapka, eldiven ve kuru çorap takın, 20–30 dakikada
bir içeri alın. Kırmızılaşan, sızlayan deri erken uyarıdır, hemen içeri girin.

## dis-macunu-ve-fissur-ortucu
anahtar: (fissur|dis vernik|flor\w* (vernik|uygula)|dis macun\w*[a-z ]{0,10}yut)\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: AAPD; ADA
Fissür örtücü, azı dişlerinin çiğneme yüzündeki derin çizgileri kapatan koruyucu tabakadır; ağrısızdır, iğne
gerektirmez ve o yüzdeki çürüğü belirgin azaltır. En uygun zaman ilk kalıcı azıların çıktığı 6–7 ve ikincilerin çıktığı
12 yaş civarıdır. Florürlü vernik yılda 2–4 kez diş hekiminde sürülür. Evde florürlü macunu 3 yaşına kadar pirinç
tanesi, 3–6 yaşta bezelye kadar sıkın; bu kadarının yutulması zarar vermez. Çocuk tüpün çoğunu yediyse 114 Zehir
Danışma'yı arayın. Macunu ulaşamayacağı yerde saklayın, 7–8 yaşına kadar siz fırçalayın.

## cocukta-dis-apsesi
anahtar: dis\w*[a-z ]{0,15}(apse|iltihap|sivilce|agri)\w*[a-z ]{0,20}|dis eti\w*[a-z ]{0,10}(sis|sivilce|kabar)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|bebe
haric: hamile|gebe|cikar
uyari: Yüzde yayılan şişlik, ateş, ağzı açamama, yutma ya da nefes güçlüğünde hemen hastaneye gidin.
kaynak: AAPD; NHS
Süt dişi de apse yapar ve "nasılsa düşecek" diye bekletilmez: iltihap alttaki kalıcı dişe ve yüze yayılabilir. Diş
etinde sivilce gibi şişlik, çiğnerken ağrı, gece uyandıran zonklama, kötü tat ve yanakta şişme belirtisidir. Bir iki
gün içinde diş hekimine gidin; kanal tedavisi ya da çekim yapılır, yalnız antibiyotik nedeni gidermez. Gidene kadar
ılık tuzlu suyla çalkalatın, yüze dışarıdan soğuk uygulayın, sıcak koymayın. Dişe aspirin, kolonya ya da rakı sürmeyin,
yakar. Ağrı kesiciyi doktora sorun. Çekilen süt dişinin yerine yer tutucu gerekip gerekmediğini öğrenin.

## disci-korkusu
anahtar: (disci|dis hekim|dis doktor)\w*[a-z ]{0,20}(kork|gitmek iste|agl)\w*[a-z ]{0,20}|(kork\w*)[a-z ]{0,10}(disci|dis hekim)\w*[a-z ]{0,20}
haric: hamile|gebe
kaynak: AAPD
Dişçi korkusunu azaltmanın en iyi yolu ağrı olmadan, 1 yaşından başlayarak tanışma ziyaretleridir. Önce evde koltukta
oturup ağız açma ve diş sayma oyunu oynayın, kitabını okuyun. "Hiç acımayacak", "iğne yapmayacaklar" demeyin;
"dişlerine bakıp sayacak" gibi yalın sözler kullanın ve dişçiyi ceza olarak anmayın. Sabah, tok ve dinlenmişken gidin,
sevdiği oyuncağı alın, durmak istediğinde kaldıracağı bir el işareti belirleyin. Çocuk diş hekimi (pedodontist) seçin.
Çok korkan ya da çok işlemi olan çocukta gülme gazı veya genel anestezi güvenli koşullarda konuşulabilir. Tedaviyi
ertelemek ağrıyı büyütür.

## cocukta-mr-ve-anestezi
anahtar: \b(mr|emar|tomografi)\b[a-z ]{0,25}|(anestezi|narkoz)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas
haric: hamile|gebe|sezaryen|epidural
kaynak: AAP; genel bilgi
MR ışın içermez ama gürültülüdür ve 20–60 dakika kıpırdamadan yatmayı gerektirir; küçük çocuklara bu yüzden uyutucu
ilaç ya da anestezi verilir. Kısa ve tek bir anestezinin gelişimi bozduğu gösterilmemiştir. Hastanenin verdiği açlık
süresine tam uyun: çoğunlukla katı yiyecek ve mama 6, anne sütü 4, su 1–2 saat önce kesilir. Nezle, ateş, öksürük varsa
önceden arayın, ertelenebilir; alerjisini, horlamasını ve ailede anestezi sorununu söyleyin. Tomografi ışın içerir,
gerekliyse çekilir. Evde MR sesi dinletip yatma oyunu oynayın. Sonrasında bir gün yakından gözleyin.

## gulerken-cis-kacirma
anahtar: (gulerken|oksururken|ziplarken|gulunce)[a-z ]{0,20}(cis|idrar|altina|kacir)\w*[a-z ]{0,20}|(cis|idrar)\w*[a-z ]{0,15}(gulerken|gulunce)\w*[a-z ]{0,20}
baglam: cocu|kizi|oglu|\byas
haric: hamile|gebe|lohusa|dogum
kaynak: genel bilgi
Gülerken birden çişini kaçırma en çok 5–12 yaş arası kızlarda görülür; çocuk isteyerek yapmaz ve tutamaz. Çoğu
büyüdükçe azalır. Azarlamayın, yanında yedek çamaşır bulundurun. Gülme olasılığı olan oyundan önce tuvalete gönderin,
gün içinde 2–3 saatte bir işetin, acele ettirmeden tam boşaltmasını sağlayın, ayakları yere değsin. Kabızlığı tedavi
edin, gazlı ve kafeinli içecekleri azaltın. Pelvik taban çalışması ve biofeedback yardımcı olur, gerekirse çocuk
ürolojisi ilaç verir. Yanma, sık idrar, sürekli damlama, bacakta güçsüzlük ya da çok su içme varsa idrar tahlili
yaptırın.

## cocukta-kolesterol-ve-tansiyon
anahtar: (kolesterol|hipertansiyon|tansiyon\w* (yuksek|cik|kac))\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|lohusa
kaynak: AAP
Çocukta yüksek tansiyon ve kolesterol çoğunlukla belirti vermez, ölçerek anlaşılır. 3 yaşından sonra kontrollerde
tansiyona, 9–11 yaşta bir kez kolesterole baktırın; fazla kilo, diyabet, böbrek hastalığı ya da ailede genç yaşta kalp
krizi varsa daha erken. Tansiyon çocuk manşetiyle, dinlenmişken ölçülür ve yaşa, boya göre yorumlanır; evdeki erişkin
aletinin sonucu yanıltır. Tuzu, paketli gıdayı ve şekerli içeceği azaltın, günde bir saat hareket ettirin. Ailede
kalıtsal kolesterol yüksekliği varsa ilaç gerekebilir. Şiddetli baş ağrısı, görme bozukluğu ya da nöbetle birlikte
yüksekse acildir.

## cocukta-tiroid
anahtar: (tiroid|guatr|hipotiroid|hasimoto)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|dogum|bebe
kaynak: genel bilgi
Çocuklarda tiroid az çalışırsa uzaması yavaşlar, halsizlik, üşüme, kabızlık, kuru cilt, kilo artışı ve okul başarısında
düşme olur; en sık neden Haşimoto hastalığıdır. Çok çalışırsa çarpıntı, terleme, sinirlilik, titreme, kilo kaybı ve
gözlerde belirginleşme görülür. Boynun önünde şişlik de gösterilmelidir. Basit bir kan tahliliyle anlaşılır. Az
çalışmada hormon hapı sabah aç karnına, düzenli verilir; doz büyümeye göre ayarlanır, kendiliğinden kesilmez. Hafif TSH
yüksekliği bazen yalnız izlenir. İyotlu tuz kullanın, iyot damlası ve deniz yosunu hapı vermeyin. Çocuk endokrin
doktoru izler.

## ice-basma-ve-parmak-ucu
anahtar: (ice (bas|donuk)|parmak uc\w*[a-z ]{0,8}(bas|yuru)|aya[kg]\w* ice)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|bebe|ayak|ice bas
haric: hamile|gebe
kaynak: AAOS; NHS
Küçük çocukların içe basması çok yaygındır; ayak, kaval ya da uyluk kemiğinin dönüklüğünden olur ve çoğunda 8 yaşına
kadar kendiliğinden düzelir. Özel ayakkabı, tabanlık ve atel yararlı bulunmamıştır. W biçiminde oturmaktansa bağdaş
kurmasını özendirin, bol koşup oynasın. Parmak ucunda yürümek de yeni yürüyende olağandır; 2–3 yaşından sonra
sürüyorsa, topuğu yere hiç değmiyorsa, sonradan başladıysa ya da konuşma gecikmesi varsa muayene gerekir. Yalnız bir
ayakta olan dönüklük, ağrı, topallama, sık düşme ve giderek artan bozukluk için çocuk ortopedisine gidin.

## halsiz-ve-cabuk-yorulan-cocuk
anahtar: (halsiz|cabuk yorul|enerjisi yok|surekli yorgun|hep yorgun|cok uyuyor)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|\bbebe[kg]im|ates
uyari: Uyandırılması zor, soluk, hızlı soluyan ya da çok su içip çok işeyen halsiz çocuğu hemen hastaneye götürün.
kaynak: AAP; genel bilgi
Halsiz ve çabuk yorulan çocukta önce uykuya bakın: okul öncesi çocuk 10–13, okul çocuğu 9–12 saat uyumalıdır; horlama
uykunun niteliğini bozar. Yeni geçirilen virüsten sonra yorgunluk birkaç hafta sürebilir. En sık tıbbi neden demir
eksikliğidir; tiroid, çölyak, enfeksiyon, kalp hastalığı ve üzüntü de araştırılır. İki haftadan uzun sürüyorsa kan
sayımı için doktora gidin. Oyundan geri kalması, koşarken yaşıtlarından erken durması, dudağının morarması ya da
bayılması kalp incelemesi gerektirir. Kilo kaybı, uzayan ateş, kemik ağrısı ve morluk varsa beklemeyin.

## cocukta-morluk
anahtar: (morlu[kg]|morar(iyor|mis|tilar)|ciltte mor)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bacak
haric: hamile|gebe|dudak|nefes|agla|tirna|el(i|leri)\b|ayak|goz alt|goz cevre
uyari: Ateşle birlikte basınca solmayan mor noktalar çıkarsa hemen 112'yi arayın.
kaynak: NHS; AAP
Yürüyen ve koşan çocuğun kaval kemiği, dizi, alnı gibi çıkıntılı yerlerindeki birkaç morluk oyun sırasında olur ve 1–2
haftada renk değiştirip geçer. Sırt, karın, kalça, kulak, boyun ve yüzde açıklanamayan morluklar, çok sayıda ya da
küçük çarpmayla çıkan büyük morluklar kan sayımı ve pıhtılaşma testi gerektirir. Burun ve diş eti kanaması, toplu iğne
başı gibi noktalar, halsizlik, ateş ya da kilo kaybı eşlik ediyorsa aynı gün gidin. Yürümeyen bebekte görülen her
morluk doktora gösterilmelidir. Bakıcı ya da kreşte olduysa nasıl oluştuğunu sakince sorun.

## cocukta-titreme-ve-uyusma
anahtar: (el\w* titr|titreme|uyus(uk|ma|uyor)|karincalan)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|\bbebe|ates|emzir
uyari: Yüzde ya da bir yanda güçsüzlük, konuşma bozukluğu, bilinç değişikliği ya da kasılmada hemen 112'yi arayın.
kaynak: genel bilgi
Çocukta heyecan, açlık, yorgunluk, soğuk ve astım fısfısı ellerde kısa süreli ince titreme yapabilir; yedirip
dinlendirince geçer. Aynı duruşta uzun oturmak ayakta geçici uyuşma yapar. Yazı yazarken ya da bardak tutarken aylardır
süren titreme ailesel olabilir, muayeneyle ayrılır. Hızlı solumayla birlikte ağız çevresinde ve ellerde karıncalanma
çoğunlukla kaygıdandır: yavaş nefes aldırın. Sürekli, giderek artan, tek yanda olan, denge ve yazı bozulmasıyla görülen
titreme ya da yineleyen uyuşmada tiroid, B12, kalsiyum ve sinir sistemi incelemesi için doktora gidin.

## kulak-temizligi
anahtar: kula[kg]\w* (cubu|temiz|kir|mum)\w*[a-z ]{0,20}
haric: hamile|gebe|del
kaynak: AAP; AAO-HNS
Kulağın içini temizlemek gerekmez: kulak kiri kanalı korur ve çene hareketiyle kendiliğinden dışarı çıkar. Kulak çubuğu
kiri derine iter, zarı delebilir; kulak mumu yakmak ise yanık yapar. Yalnız dışını ıslak bezle silin, banyodan sonra
kurulayın. Kir kanalı tıkar, az duyma, dolgunluk ya da ağrı yaparsa doktor yumuşatıcı damla verir, sonra yıkayarak ya
da aletle temizler; zar delik ya da tüplüyse damla ve su kullanılmaz. Çocuğunuza da kulağına küçük bir şey sokmamayı
öğretin. Kanama, kötü kokulu akıntı, ateş ya da birden duyma kaybında gecikmeden gidin.

## sumkurme-ve-burun-aspiratoru
anahtar: (sumkur|burun (aspirator|pompa|cek)|aspirator|geniz akinti|genzine ak)\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi|\byas|aspirator|sumkur|geniz
haric: hamile|gebe
kaynak: AAP; NHS
Bebek sümküremez; beslenmeden ve uykudan önce burnunu serum fizyolojikle ıslatıp yumuşak uçlu aspiratörle nazikçe
çekin. Günde 3–4 kezden çok yapmayın, burnu şişirip kanatabilir; ucu derine sokmayın, her seferinde yıkayın. Sümkürme
çoğunlukla 2–3 yaşta öğrenilir: önce ağızla mum üfler gibi, sonra burundan peçeteyi uçurma oyunu oynayın. Bir deliği
kapatıp ötekinden yavaşça sümkürsün. Geniz akıntısı gece öksürüğü yapar; başını hafif yükseltmek (1 yaşından sonra) ve
bol su yardımcı olur. 10 günden uzun, koyu ve kötü kokulu tek taraflı akıntıda doktora gidin.

## gece-kuru-oksuruk
anahtar: (kuru oksur|gece\w*[a-z ]{0,15}oksur|oksur\w*[a-z ]{0,15}gece|gecmeyen oksur|haftalardir oksur)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|bebe|gece
haric: hamile|gebe|havla
uyari: Hızlı ya da zor soluma, göğüs çekilmesi, morarma ya da birden boğulur gibi başlayan öksürükte hemen 112'yi arayın.
kaynak: AAP; NHS
Gece öksürüğünün en sık nedeni nezle sonrası geniz akıntısıdır ve öksürük 2–3 hafta sürebilir. 1 yaşından büyükse
yatmadan önce verilen az miktarda bal öksürüğü azaltabilir; 1 yaşından küçüğe bal verilmez. Ilık su içirin, burnunu
serum fizyolojikle açın, odayı havalandırın, sigara dumanından uzak tutun. Öksürük şurubu 6 yaşından küçükte önerilmez.
4 haftayı geçen, koşunca ya da gülünce artan kuru öksürük astımı; yemekten sonra artan reflüyü düşündürür. Boyunda
kızarıp kusturan nöbetler boğmaca olabilir. Oyuncakla oynarken başladıysa yabancı cisim aranmalıdır.

## ates-dusurucu-secimi
anahtar: (donusumlu|parasetamol|ibuprofen|calpol|dolven|parol|fitil mi|surup mu|ates dusurucu fitil)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas|aylik|ates|fitil|donusum
haric: hamile|gebe|emzir
kaynak: AAP; NHS
Ateş düşürücünün amacı dereceyi değil çocuğun rahatsızlığını azaltmaktır; oynayan, su içen çocuğa vermek şart değildir.
Parasetamol ve ibuprofenden birini seçip kiloya göre doktorun söylediği miktarı verin. İkisini dönüşümlü kullanmak
rutin önerilmez, karıştırıp fazla vermeye yol açar; gerekiyorsa saatlerini doktorla planlayın ve yazın. İbuprofen 3
aydan küçüğe, susuz kalmış, suçiçekli ya da böbrek hastası çocuğa verilmez. Fitil kusan çocukta işe yarar, şurupla aynı
etken maddeyse birlikte verilmez. Aspirin hiç verilmez. 3 aydan küçük bebekte 38 derece ateşte ilaç vermeden hemen
hastaneye gidin.

## ates-olcer-secimi
anahtar: (ates olcer|termometre|derece\w* (hangi|nasil)|atesi (nasil|nereden) olc)\w*[a-z ]{0,20}
haric: hamile|gebe|firin|oda
kaynak: AAP; NHS
Evde en kullanışlısı ucu esnek dijital termometredir. 3 aydan küçükte en doğru ölçüm makattandır; doktorunuz
gösterdiyse ucunu yağlayıp en çok 1–2 santim sokun, yoksa koltuk altından ölçüp yüksekse sağlık kuruluşunda doğrulatın.
Kulak ölçeri 6 aydan sonra güvenilirdir, ucu kanala tam oturmalıdır. Alından temassız ölçüm çabuktur ama yanılabilir,
terliyken yineleyin. Koltuk altı yaklaşık yarım derece düşük gösterir. Elle dokunarak karar vermeyin. Cıvalı cam
termometre kullanmayın; kırılırsa elle toplamayın, süpürmeyin, odayı havalandırıp çocuğu çıkarın. Yemek ve banyodan
sonra 20 dakika bekleyin.

## kortizonlu-ilaclar
anahtar: (kortizon|kortikosteroid|steroid)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|krem|surup|aylik|\byas
haric: hamile|gebe|akciger
uyari: Uzun süre kullanılan kortizonlu şurubu birden kesmeyin, azaltmayı doktorunuza sorun.
kaynak: AAD; NHS
Kortizonlu krem doktorun söylediği yere, söylenen süre ince tabaka sürülürse güvenlidir; korkup yarım bırakmak egzamayı
uzatır. Güçlü kremler yüz, göz kapağı ve bez bölgesine sorulmadan sürülmez, başkasına yazılan krem kullanılmaz. Uzun
süre gereksiz kullanım deriyi inceltir. Krup ve astım atağında verilen birkaç günlük kortizon şurubu boyu ya da
bağışıklığı kalıcı etkilemez; iştah, huysuzluk ve uykusuzluk yapabilir, sabah tok karnına verin. Astım fısfısındaki
miktar çok azdır, sonra ağzını çalkalatın. Haftalarca kortizon kullanan çocukta canlı aşı ve suçiçeği temasını doktora
bildirin.

## ilac-saklama-ve-suresi
anahtar: (son kullanma|tarihi gec\w* ilac|ilac\w* (sakla|buzdolab|acildiktan)|(eski|artan|yarim kalan) (ilac|antibiyoti|surub)|baskasinin ilac)\w*[a-z ]{0,20}
haric: hamile|gebe|mama|sut
kaynak: FDA; genel bilgi
Son kullanma tarihi geçen ilacı çocuğa vermeyin; etkisi azalmış, bozulmuş olabilir. Sulandırılan antibiyotik şurubu
çoğunlukla 7–14 gün dayanır, açılış tarihini şişeye yazın, buzdolabı gerekip gerekmediğini kutudan okuyun. Artan
antibiyotiği saklamayın ve kardeşine vermeyin; göz damlası açıldıktan yaklaşık bir ay sonra atılır. İlaçları serin,
kuru, yüksek ve kilitli dolapta, kendi kutusunda tutun; banyo ve mutfak uygun değildir. Şeker diye tanıtmayın.
Fazlasını lavaboya dökmek yerine eczaneye ya da belediyenin toplama noktasına verin. Tarihi geçmiş ilacı yanlışlıkla
verdiyseniz 114'e sorun.

## cocukta-takviye-ve-bitkisel-surup
anahtar: (bitkisel (surup|karisim)|propolis|kara murver|ekinezya|cinko|c vitamin|omega ?3?|vitamin (sakiz|surub|hap)|multivitamin|protein tozu)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas|aylik|surup|murver
haric: hamile|gebe|emzir|istah|zayif
kaynak: AAP; genel bilgi
Dengeli yiyen sağlıklı çocuğa vitamin, omega, çinko ya da bağışıklık şurubu gerekmez; hastalanmayı önlediği güvenilir
biçimde gösterilmemiştir. D vitamini ve doktorun yazdığı demir bunun dışındadır. Bitkisel şurup ilaç gibi denetlenmez:
içeriği değişebilir, alerji ve ilaç etkileşimi yapabilir. Propolis ve arı ürünleri alerjili çocukta ağır tepkiye yol
açabilir, bal içerenler 1 yaşından küçüğe verilmez. Vitamin sakızı şeker sanılıp çok yenirse zehirler, saklayın.
Protein tozu sağlıklı çocuğa önerilmez. Seçici yiyen ya da özel beslenen çocuk için neyin eksik olduğunu önce tahlille
doktor belirlesin.

## demir-ilaci-ve-b12
anahtar: (demir (ilac|damla|surub|hap)|b12|b 12)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas|aylik|disi
haric: hamile|gebe
kaynak: AAP; Sağlık Bakanlığı
Demir ilacını yemekten yarım saat önce ya da iki saat sonra, süt ve yoğurtla değil suyla ya da C vitaminli meyveyle
verin. Dişin arkasına, yanağa doğru damlatıp sonra su içirin ya da dişini silin: dişte geçici boyanma yapabilir,
fırçalamayla ve diş hekiminde temizlenir. Kaka siyah-yeşil olur, kabızlık yapabilir; bu beklenir. Değer düzelse de depo
dolana kadar, çoğunlukla 3 ay sürdürülür. Kilitli yerde saklayın, fazlası zehirler. B12 et, yumurta ve sütte bulunur;
vegan annenin emzirdiği bebekte eksiklik halsizlik ve gelişim geriliği yapar, kan tahliliyle bakılıp tedavi edilir.

## pembe-turuncu-idrar
anahtar: (pembe|turuncu|kiremit|tugla)\w*[a-z ]{0,12}(idrar|cis|bez|leke|iz)\w*[a-z ]{0,20}|(idrar|cis|bez)\w*[a-z ]{0,15}(pembe|turuncu|kiremit)\w*[a-z ]{0,20}
baglam: bebe|yenidogan|aylik|oglu|kizi|cocu
haric: hamile|gebe
kaynak: AAP; NHS
İlk günlerde bezde görülen kiremit ya da turuncu pembe toz gibi leke çoğunlukla ürat kristalidir ve bebeğin daha çok
süte gereksinimi olduğunu gösterir. Günde 8–12 kez emzirin, tutuşu gözden geçirin, ıslak bezleri sayın; 5. günden sonra
günde en az 6 ıslak bez olmalı ve leke geçmelidir. Kız bebekte ilk hafta görülen az kanlı akıntı hormondandır. Leke 5.
günden sonra sürüyorsa, bez az ıslanıyorsa, bebek çok uyuyor ya da sararıyorsa aynı gün gidin. Büyük çocukta pancar ve
bazı ilaçlar idrarı boyar; kırmızı ya da kahverengi idrarda tahlil yaptırın.

## kiz-cocukta-akinti
anahtar: (kiz\w*[a-z ]{0,20}(akinti|vajina|kasiniyor)|vajina\w*[a-z ]{0,15}(akinti|kizar))\w*[a-z ]{0,20}
baglam: kiz\w* cocu|kizim|yasinda|aylik
haric: hamile|gebe|hafta|burun|kulak
kaynak: NHS; genel bilgi
Ergenlikten önce kızlarda akıntı ve kızarıklığın en sık nedeni tahriştir: köpüklü banyo, sabun, ıslak mayo, dar giysi
ve tam silinmeme. 10 dakika ılık sade suda oturtun, sabun kullanmayın, kurulayın, bol pamuklu çamaşır giydirin, önden
arkaya silmeyi öğretin. Kıl kurdu da gece kaşıntı yapar. Mantar bu yaşta seyrektir, kendiniz mantar kremi sürmeyin.
Kötü kokulu, kanlı ya da yeşil akıntıda içeride tuvalet kâğıdı ya da küçük cisim olabilir, doktora gidin. Ağrı, korku
ya da biri tarafından dokunulduğuna ilişkin söz varsa suçlamadan dinleyin ve aynı gün hastaneye başvurun.

## ilk-adet-ve-kiza-anlatmak
anahtar: (ilk adet|adet\w*[a-z ]{0,20}(anlat|kizim|acikla)|(kizim\w*|kiz cocu\w*)[a-z ]{0,20}adet)\w*[a-z ]{0,20}
baglam: kiz|anlat
haric: hamile|gebe|dogum|emzir|lohusa
kaynak: AAP; UNICEF
İlk adet çoğunlukla 10–15 yaş arasında, meme gelişmesinden yaklaşık 2 yıl sonra görülür. Kızınıza 8–9 yaşından
başlayarak, olmadan önce anlatın: "Bedenin büyüyor, her ay birkaç gün biraz kan gelir, bu hastalık değil." Pedi nasıl
kullanacağını gösterin, çantasına ped ve yedek çamaşır koyun, kime söyleyeceğini konuşun. Banyo yapabilir, spora ve
okula gidebilir. İlk 2 yıl düzensiz olabilir. 8 yaşından önce adet ya da meme gelişmesi, 15 yaşında hiç olmaması,
saatte bir ped dolduran ya da 7 günden uzun kanama, okula gidemeyecek kadar ağrı varsa doktora gidin.

## bebekte-ter-kokusu
anahtar: (ter\w*[a-z ]{0,6}kok|kotu kok|eksi kok)\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi|\byas
haric: hamile|gebe|agz|kaka|goz|gobe|kulak|akinti|dogum|lohusa|meme
uyari: Kızda 8, erkekte 9 yaşından önce yetişkin gibi ter kokusu, kıllanma ya da meme gelişmesi varsa çocuk doktoruna gidin.
kaynak: AAP; genel bilgi
Çocuklarda yetişkin gibi ter kokusu olağan olarak kızda 8, erkekte 9 yaşından sonra başlar. Daha erken başladıysa erken
ergenlik belirtisi olabilir, çocuk doktoruna gösterin. Her gün duş, temiz pamuklu giysi ve gerekirse hafif deodorant
kokuyu azaltır. Bebekte ise kıvrımlarda kalan süt ve ter ekşi kokabilir: boyun, koltuk altı ve kasığı ılık suyla silip
kurulayın, ince giydirin. Akçaağaç şurubu, küf ya da ter ayağı gibi alışılmadık kalıcı koku, emmeme ve uyku hâliyle
birlikteyse aynı gün hastaneye gidin.

## nane-yagi-ve-buhar
anahtar: (vicks|viks|mentol|okaliptus|nane yag|buhar (yap|tedavi|ver)|tutsu|soganli oda|sogan koy)\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi|\byas|aylik
haric: hamile|gebe
kaynak: AAP; NHS
Mentollü merhem, nane ve okaliptüs yağı 2 yaşından küçük çocuğa sürülmez, koklatılmaz: solunumu daraltıp nöbete yol
açabilir; büyük çocukta da burun içine ve yüzüne sürmeyin, yutarsa zehirlidir. Kaynar su buharına tutmak önerilmez,
çünkü en sık sonucu haşlanmadır. Yerine burnuna serum fizyolojik damlatın, sıcak duşun açık olduğu buharlı banyoda
kucağınızda birkaç dakika oturun, odayı serin ve hafif nemli tutun, sık emzirin. Soğan koymak zararsız ama etkisizdir.
Hızlı soluma, göğsün çekilmesi, emmeme ya da morarma varsa evde yöntem denemeden hastaneye gidin.

## bebege-ispanak
anahtar: (ispana[kg]|pazi|yesil yaprakli|semizotu)\w*[a-z ]{0,20}
baglam: bebe|cocu|aylik|oglu|kizi|\byas|ek gida
haric: hamile|gebe|sevmi
kaynak: AAP; EFSA
Ispanak ve pazıyı bebeğe 6. aydan sonra az miktarda, başka sebzeyle karıştırarak verebilirsiniz; ilk aylarda her gün
ana sebze yapmayın, çünkü nitratı yüksektir. Taze alın, iyi yıkayın, pişirme suyunu dökün, pişince bekletmeden yedirin.
Pişmiş ıspanağı oda sıcaklığında tutmayın ve yeniden ısıtmayın; hemen dondurup bir kez ısıtabilirsiniz. İshalli bebeğe
birkaç gün vermeyin. Demiri vardır ama az emilir: et, limon ya da biberle birlikte verin, demir için yalnız ona
güvenmeyin. Yedikten sonra dudakları ve teni morarırsa hemen 112'yi arayın.

## bebege-kirmizi-et-ve-ciger
anahtar: (kirmizi et|\bkiyma|dana|kuzu et|\bciger|tavuk|hindi|sakatat)\w*[a-z ]{0,20}|\bet (ver|suy|ne zaman|yedir|nasil)\w*[a-z ]{0,20}
baglam: bebe|aylik|ek gida|oglu|kizi|cocu
haric: hamile|gebe|akciger|ciger hasta|cig kofte|yemiyor
kaynak: DSÖ; AAP
Kırmızı et bebeğe ek gıdanın başında, 6. aydan itibaren verilebilir; demir ve çinkonun en iyi kaynağıdır. Yağsız
kıymayı iyice, içi pembe kalmayacak biçimde pişirip sebzeyle ezin; dişi olmasa da yumuşak köfte ve lif lif didilmiş et
yiyebilir. Günde bir kez küçük bir miktar yeter. Etin suyu değil kendisi yararlıdır. Tavuk ve hindi de olur. Karaciğer
A vitamini açısından çok zengindir: haftada birden çok ve büyük porsiyon vermeyin, tam pişirin. Sucuk ve sosis et
yerine geçmez. Büyük, sert et parçası boğulma yapar, lifine ters ince doğrayın.

## bebege-balik
anahtar: (\bbali[kg]\w*|somon|hamsi|levrek|ton bali)[a-z ]{0,20}
baglam: bebe|aylik|ek gida|oglu|kizi|cocu
haric: hamile|gebe|balik ya[gn]|akvaryum
kaynak: AAP; NHS
Balık 6. aydan sonra bebeğe verilebilir, geciktirmek alerjiyi önlemez. Haftada bir iki kez, kılçığını parmağınızla tek
tek yoklayıp ayıkladıktan sonra tam pişmiş olarak yedirin; fırın, buğulama ya da haşlama uygundur. Somon, hamsi, levrek
ve alabalık iyi seçimdir. Kılıç, köpek balığı, büyük ton gibi cıvası yüksek balıkları vermeyin. İlk kez evde, gündüz,
az miktarda deneyin ve iki saat gözleyin. Çiğ, füme ve tuzlu konserve balık çocuğa uygun değildir. Yoğurtla birlikte
yemesi zehirlemez, zehirleyen bayat balıktır. Kurdeşen, kusma ya da nefes darlığı olursa hemen başvurun.

## bebege-tarhana-ve-corba
anahtar: (tarhana|corba|bulamac|muhallebi|irmik)\w*[a-z ]{0,20}
baglam: bebe|aylik|ek gida
haric: hamile|gebe|dondur|sakla|iskembe
kaynak: AAP; genel bilgi
Tarhana çorbası 8. aydan sonra az miktarda verilebilir, ama içindekilere dikkat edin: buğday, yoğurt ve domates içerir,
hazır olanı çok tuzludur. Bebeğe ayrı, tuzsuz tarhana hazırlayın; daha önce buğday ve yoğurt yemiş olsun. Sulu çorba
karnı doldurur ama enerjisi azdır: içine et, mercimek, sebze ve biraz zeytinyağı koyup koyulaştırın, kaşıktan akmayacak
kıvamda verin. Hazır çorba, bulyon ve et suyu tableti kullanmayın. Muhallebi ve irmiği şekersiz, meyveyle tatlandırarak
yapın, tek öğün yerine geçirmeyin. Zamanla süzmeyi bırakıp pütürlü verin ki çiğnemeyi öğrensin.

## bebege-peynir-ve-kefir
anahtar: (peynir|lor\b|kefir|ayran|labne|kaymak)\w*[a-z ]{0,20}
baglam: bebe|aylik|ek gida|cocu|\byas
haric: hamile|gebe|emzir|kus|gibi
kaynak: NHS; Sağlık Bakanlığı
Pastörize sütten yapılmış lor, labne ve tuzu alınmış beyaz peynir 6–8. aydan sonra bebeğe verilebilir. Beyaz peyniri
bir gece suda bekletip suyunu değiştirin, ezip yumurta ya da sebzeyle karıştırın. Sade kefir ve ayran az miktarda
denenebilir, ama 1 yaşına kadar anne sütünün ya da mamanın yerine geçmez; ayranı tuzsuz yapın. Çiğ süt peyniri, köy
peyniri ve küflü peynir vermeyin: brusella ve listeria bulaşabilir. Küp peynir boğulma yapabilir, ince rendeleyin. İnek
sütü alerjisi olan bebek keçi ve koyun peynirini de çoğunlukla yiyemez. Kurdeşen, kusma ya da kanlı kaka olursa kesip
doktora gidin.

## bebege-zeytin-ve-ekmek
anahtar: (zeytin(?!ya)|ekme[kg]|simit|pogaca|\btost|galeta|grissini)\w*[a-z ]{0,20}
baglam: bebe|aylik|ek gida
haric: hamile|gebe|emzir
kaynak: NHS; AAP
Ekmek 6–7. aydan sonra verilebilir: içi yumuşak ve ıslak lokma hâlinde ağza yapışıp boğabilir, bu yüzden hafif kızartıp
parmak kalınlığında şerit yapın, üzerine ezilmiş avokado ya da peynir sürün. Tuzsuz ya da az tuzlu ekmeği seçin; tam
tahıllıyı azar azar verin. Simit ve poğaça tuzlu, susam da alerjendir, tahinle ezilmiş olarak önce denensin. Zeytini
tuzu gidene kadar suda bekletin, çekirdeğini çıkarın ve 1 yaşına kadar ince kıyarak az verin; bütün zeytin 4–5 yaşına
kadar boğulma nedenidir. Yerken oturur olsun, yanından ayrılmayın. Çölyak olan ailede buğdayı doktora sorarak başlayın.

## bebege-karpuz-ve-uzum
anahtar: (karpuz|kavun|uzum|kiraz|erik|seftali|kayisi)\w*[a-z ]{0,20}
baglam: bebe|aylik|ek gida|cocu|\byas
haric: hamile|gebe|emzir|kizamik
uyari: Üzüm, kiraz ve zeytini hiçbir zaman bütün vermeyin; boyuna dörde bölün.
kaynak: AAP; NHS
Karpuz ve kavun 6–8. aydan sonra, çekirdekleri tümüyle ayıklanıp yumuşak şeritler hâlinde verilebilir. Suyu boldur, çok
yerse kakası yumuşar ve öteki yemeklere iştahı azalır. Üzüm en tehlikeli meyvelerdendir: kaygandır, soluk borusunu tam
tıkar. Kabuğunu soyun, çekirdeğini çıkarın ve boyuna dörde bölün; bu kuralı 5 yaşına kadar sürdürün. Kiraz, erik ve
kayısının çekirdeğini çıkarıp ezin ya da küçük doğrayın. Meyveyi akan suda yıkayın, kesilmiş açıkta beklemişi vermeyin.
Kuru üzüm ve kayısıyı ıslatıp ezin, sonra dişlerini silin. Yürürken ve arabada yedirmeyin.

## bebege-incir-ve-hurma
anahtar: (\bincir|hurma|kuru meyve|kuru uzum)\w*[a-z ]{0,20}
baglam: bebe|aylik|ek gida|cocu
haric: hamile|gebe|emzir|dogum
kaynak: NHS; genel bilgi
İncir ve hurma 6–8. aydan sonra az miktarda, yumuşatılıp ezilerek verilebilir; tatlandırıcı olarak yoğurda ya da yulafa
karıştırılabilir. Hurmanın çekirdeğini ve zarını çıkarın, ılık suda bekletin. Lifi çoktur: kabızlığa iyi gelir, fazlası
ishal yapar. Şekeri yoğun ve yapışkandır, dişleri çürütür; ara öğün diye elinde tutturmayın, yemekle birlikte verip
dişlerini fırçalayın. Kuru incirde küf zehri olabileceğinden lekeli ve acı olanı atın, ambalajlısını alın. Taze incir
ağız çevresini kızartabilir. Kuru meyvenin bütününü 4 yaşına kadar vermeyin, boğulma yapabilir.

## bebege-mantar
anahtar: \bmantar\w*[a-z ]{0,20}
baglam: bebe|aylik|ek gida|yedir|cocu
haric: hamile|gebe|ayak|sac|agz|pamukcu|yabani|zehir|pisik|krem|enfeksiyon|tirnak
kaynak: genel bilgi
Marketten alınan kültür mantarı bebeğe 8–10. aydan sonra, iyi pişirilip çok ince doğranarak az miktarda verilebilir;
lastik gibi olduğu için iri parçası boğazına takılabilir. Çiğ mantar yedirmeyin. Taze, lekesiz olanı alın, aynı gün
pişirin, artanı buzdolabında en çok bir gün saklayın. Kırdan toplanan yabani mantarı çocuğa hiç vermeyin: deneyimli
toplayıcılar da yanılır, pişirmek zehri yok etmez ve karaciğeri bozar. Bilinmeyen mantar yediyse belirti beklemeden 114
Zehir Danışma'yı arayın. İlk kez denerken başka yeni besinle birlikte vermeyin, gaz ve ishal yaparsa birkaç ay sonra
yeniden deneyin.

## bebege-cikolata-ve-kakao
anahtar: (cikolata|kakao)\w*[a-z ]{0,20}
baglam: bebe|cocu|aylik|\byas|oglu|kizi
haric: hamile|gebe|emzir|kaka(sinda|si)?\b
kaynak: AAP; DSÖ
Çikolata ve kakaolu ürün 2 yaşına kadar önerilmez: şekeri çoktur, tatlıya alıştırır, dişleri çürütür, süt ve fındık
alerjeni içerir, az da olsa kafein vardır. 2 yaşından sonra arada, küçük parça, yemekten hemen sonra verin ve ardından
dişini fırçalayın; akşam vermeyin. Kakaolu sütü her gün içirmeyin. Tanıdıkların vermemesi için baştan kibarca söyleyin.
Çikolata ödül ya da susturma aracı olmasın. İçinde bütün fındık bulunanı 4–5 yaşına kadar vermeyin. Bebeğiniz bir parça
yediyse telaşlanmayın, zarar vermez; yüzünde şişme, kurdeşen ya da nefes darlığı olursa hemen başvurun.

## bebege-islenmis-et
anahtar: (sosis|salam|sucuk|pastirma|jambon|nugget|hazir kofte)\w*[a-z ]{0,20}
baglam: bebe|cocu|aylik|\byas|oglu|kizi
haric: hamile|gebe|emzir
kaynak: DSÖ; AAP
Sosis, salam, sucuk ve pastırma bebeğe verilmez, çocukta da olabildiğince az olmalıdır: tuzu, doymuş yağı ve nitriti
yüksektir, sık yenmesi ileride kanser riskini artırır. Ayrıca yuvarlak kesilen sosis küçük çocukta en sık boğulma
nedenlerindendir. Kahvaltıda yerine yumurta, peynir, tahin, ezilmiş nohut ya da evde yapılmış küçük köfte koyun. Büyük
çocuk arada yiyecekse iyice pişirin, boyuna dörde bölüp küçük doğrayın ve yanında sebze verin. "Katkısız" ya da
"çocuklar için" yazması tuzunun az olduğunu göstermez, etiketine bakın. Nugget ve hazır köfte yerine ev köftesi
dondurabilirsiniz.

## bebege-biskuvi
anahtar: (biskuvi|kraker|bebe biskuvi|kurabiye|gofret)\w*[a-z ]{0,20}
baglam: bebe|cocu|aylik|\byas|oglu|kizi
haric: hamile|gebe|emzir
kaynak: DSÖ; NHS
Bebek bisküvisi gerekli bir besin değildir: çoğu şeker, nişasta ve yağdır, demir ve proteini azdır. Biberona ya da süte
bisküvi katmak uyutmaz, fazla kilo ve diş çürüğü yapar, boğulma riski vardır. 1 yaşına kadar vermeyin, sonra arada
verecekseniz şekersiz olanı seçin ve elindeyken otursun; ağızda eriyen türü bile boğazına takılabilir. Yerine yumuşak
meyve şeridi, haşlanmış havuç, yoğurt, evde muz ve yulafla yapılmış şekersiz kurabiye verin. Bisküviyi susturmak için
kullanmayın. Buğday, süt ve yumurta içerebileceği için alerjisi olan bebekte etiketini okuyun.

## bebege-tatli-ve-seker
anahtar: (tatli\w* (yap|ver|tarif)|dogum gunu pasta|seker\w* (ver|ne zaman)|lolipop|sekerleme|\bjole|jelibon|sakiz)\w*[a-z ]{0,20}
baglam: bebe|cocu|aylik|\byas|oglu|kizi
haric: hamile|gebe|emzir|kan seker|yapis|saci|yuttu
kaynak: DSÖ; AAP
2 yaşına kadar bebeğe eklenmiş şeker, şekerleme ve tatlı verilmemesi önerilir. Doğum gününde muzlu, yumurtalı, şekersiz
pankek ya da yoğurt ve meyveyle süslenmiş kek yapabilirsiniz. Büyük çocukta tatlıyı yasaklamak yerine haftada bir iki
gün, yemekten sonra, küçük porsiyon verin ve dişini fırçalatın. Sert şeker, lolipop, jelibon ve sakız 5 yaşından
küçükte boğulma nedenidir; küçük kaplarda satılan jöleler çocuklarda ölüme yol açmıştır, vermeyin. Sakızı ancak
yutmamayı öğrenince, şekersiz olanından verin; yutulan bir sakız kakayla çıkar. Ödül olarak şeker yerine birlikte oyun
ya da çıkartma kullanın.

## ogun-duzeni
anahtar: (yemek saat|ogun\w*[a-z ]{0,10}(duzen|saat|ara)|kac ogun|yemek duzen)\w*[a-z ]{0,20}
baglam: bebe|cocu|aylik|\byas|oglu|kizi|ek gida
haric: hamile|gebe|oruc|emzir
kaynak: DSÖ; NHS
Ek gıdaya günde 1 öğünle başlanır, 6–8 ayda 2–3 öğün, 9–12 ayda 3 öğün ve 1–2 ara öğün olur; süt arada sürer. 1
yaşından sonra 3 ana, 2 ara öğün yeterlidir. Öğünler arasında 2–3 saat bırakın ve aralarda yalnız su verin: elinde
sürekli bisküvi ya da süt olan çocuk sofrada acıkmaz. Aile sofrasına aynı saatlerde birlikte oturun, 20–30 dakikada
bitirin, yemediyse bir sonraki öğüne kadar bekleyin. Yeni besini sabah ya da öğle deneyin. Aşırı uykulu ve yorgunken
yedirmeyin. Saatler esnek olabilir, sıranın aynı olması önemlidir. Kilo almıyorsa ya da her öğün savaşa dönüyorsa
doktora danışın.

## gizli-ya-da-hizli-yeme
anahtar: (gizli\w*|sakla\w*|hizli|cok hizli|tikinarak)[a-z ]{0,15}(yiyor|yemek ye|yeme|atistir)\w*[a-z ]{0,20}|yemek sakl\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|sut|emzir
kaynak: AAP
Gizli yeme çoğunlukla sıkı yasaklardan, utanmadan ya da üzüntüden kaynaklanır; suçüstü yapıp azarlamak artırır. Sakince
konuşun: "Acıktığında bana söyleyebilirsin." Düzenli 3 öğün ve 2 ara öğün verin, sevdiği yiyeceği tamamen yasaklamak
yerine belirli günlerde birlikte yiyin, evde kilitli dolap yerine az bulundurun. Bedeni ve kilosuyla ilgili yorum
yapmayın. Hızlı yiyen çocuğa küçük tabak, küçük lokma, arada su ve sohbet yardımcı olur, ekranı kapatın. Çok kısa
sürede denetimsiz çok yeme, kusma, kilo saplantısı ya da hiç doymama varsa çocuk doktoruna ve psikoloğuna gidin.

## okul-kantini
anahtar: (kantin|okul\w* (yemek|ne yesin))\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|okul
haric: hamile|gebe
kaynak: Sağlık Bakanlığı; AAP
Kantin için çocuğunuzla önceden anlaşın: hangi gün, ne alabileceğini birlikte belirleyin, harçlığı ona göre verin. Süt,
ayran, meyve, tost ve kuruyemiş iyi seçenektir; gazlı ve enerji içeceği, cips, şekerleme ve sosisli ürün her gün olmaz.
Sabah kahvaltı yapan ve çantasında sevdiği bir ara öğün olan çocuk kantine daha az yönelir. Okulun yiyecek listesini
sorun, uygunsuz ürünü veli toplantısında dile getirin. Arkadaşları alırken dışlanmasın diye haftada bir gün serbest
bırakabilirsiniz. Alerjisi varsa kantine ve öğretmene yazılı bildirin. Yiyecekleri iyi ve kötü diye değil, her gün ve
arada diye ayırın.

## su-icmeyen-cocuk
anahtar: su\b[a-z ]{0,10}(icmiyor|icmek istem|sevmiyor|icir(emiyor|mek))\w*[a-z ]{0,20}|(yeterince|az) su ic\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas|aylik
haric: hamile|gebe|emzir|kork
uyari: 8 saat idrar yapmama, ağız kuruluğu, çökük göz ya da uyku hâli varsa hemen hastaneye gidin.
kaynak: AAP; NHS
Su içmeyen çocuğa sık sık, az az sunun: kendi seçtiği bardak, pipet, buz ya da içinde meyve dilimi ilgisini çeker.
Sofrada, oyundan önce ve sonra, tuvaletten sonra içmeyi alışkanlık yapın, siz de yanında için. Meyve suyu, gazlı içecek
ve gün boyu süt verirseniz suya yönelmez. Yaklaşık olarak 1–3 yaşta günde 3–4, okul öncesinde 5 bardak toplam sıvı
yeterlidir; çorba, yoğurt, karpuz ve salatalık da sayılır. Açık renkli ve sık idrar yeterli içtiğini gösterir. 6 aydan
küçük bebeğe su verilmez. Birden çok fazla su içmeye başlayan, gece işeyen çocukta ise şekere baktırın.

## mama-sandalyesi
anahtar: mama sandalye\w*[a-z ]{0,20}
kaynak: AAP; NHS
Mama sandalyesi, bebek desteksiz oturmaya yaklaşınca, çoğunlukla 6. ayda kullanılır. Geniş tabanlı, devrilmeyen, bacak
arası engeli ve beş noktalı kemeri olanı seçin; her seferinde kemerini bağlayın, tepsi tek başına tutmaz. Ayaklarının
altında destek olması dik oturup güvenle yutmasını kolaylaştırır. Masadan ve duvardan uzak durun ki ayağıyla itip
devirmesin; yanından ayrılmayın, sıcak tencere ve masa örtüsünü uzak tutun. Masaya takılan sandalyeyi cam ya da oynak
masada kullanmayın. Bir öğünde 20–30 dakikadan uzun oturtmayın. Oturamayan bebeği yarı yatık besleyip katı vermeyin.
Kemeri çözerek ayağa kalkıyorsa öğünü bitirin.

## besik-kenar-koruyucu
anahtar: (kenar\w* (koruyucu|yastik)|besik (koruma|yastik|kenar|kilif)|yan koruma|uyku (yuva|pozisyon|yastig)|babynest)\w*[a-z ]{0,20}
baglam: bebe|besik|uyku
haric: hamile|gebe|pencere
kaynak: AAP
Beşiğe kenar koruyucu, yastıklı yan, uyku yuvası ve sabitleyici koymayın: bebek yüzünü dayayıp nefessiz kalabilir, ipi
boynuna dolanabilir, büyüyünce üstüne basıp düşer. File türü de önerilmez. Bebeğin kolunun parmaklık arasına girmesi ya
da başını hafif vurması ciddi zarar vermez; parmaklık aralığı 6 santimden az olmalıdır. Güvenli beşikte yalnızca sert
yatak ve gergin çarşaf bulunur: yastık, yorgan, peluş oyuncak yoktur. Uyku yuvası uyanıkken, yanınızdayken
kullanılabilir. Üşümemesi için uyku tulumu giydirin. Bebek ayakta durmaya başlayınca yatağın tabanını indirin,
tırmanınca alçak yatağa geçin.

## yastik-ve-yorgan-yasi
anahtar: (yasti[kg]|yorgan)\w*[a-z ]{0,20}(ne zaman|kac|kullan|ver|yat|baslan)\w*[a-z ]{0,20}
baglam: bebe|cocu|aylik|\byas|oglu|kizi
haric: hamile|gebe|emzirme yasti|emzir
kaynak: AAP; NHS
Yastık ve yorgan en az 1 yaşına kadar verilmez, çoğu çocuk 2 yaşına kadar gereksinim duymaz; erken verilirse yüzünü
kapatıp nefesini kesebilir. Bebeği düz, sert yatakta sırtüstü, uyku tulumuyla yatırın. 2 yaşından sonra başlayacaksanız
ince, sert, küçük bir çocuk yastığı ve hafif bir battaniye seçin; kuş tüyü, kalın ve ağır yorgan kullanmayın. Baş
yassılığı için satılan ortası delik yastıklar da önerilmez. Reflü ya da nezle için başın altına yastık koymayın, yatağı
eğmeyin. Ağırlıklı battaniye çocuğa doktora sorulmadan verilmez. Çocuk yastığı itiyorsa zorlamayın, düz yatmak boynuna
zarar vermez.

## ana-kucaginda-uyku
anahtar: (ana kucagi|salincak|oto koltu\w*|pusette)[a-z ]{0,20}(uyu|yat|uyku)\w*[a-z ]{0,20}|(uyu|uyku)\w*[a-z ]{0,15}(ana kucagi|salincakta|pusette)\w*[a-z ]{0,20}
baglam: bebe|aylik|yenidogan
haric: hamile|gebe
kaynak: AAP
Bebek ana kucağında, salıncakta ya da oto koltuğunda uyuyakalırsa en kısa sürede sırtüstü, düz ve sert yatağına alın.
Yarı oturur duruşta başı öne düşüp soluk yolunu daraltabilir; ilk 4 ayda bu risk en yüksektir. Ana kucağını masa,
koltuk ve tezgâh üstüne koymayın, kemerini hep takın, uyanıkken günde kısa sürelerle kullanın. Arabada oto koltuğunda
uyuması olağandır: kemeri tam bağlı olsun, iki saatte bir mola verin, eve gelince koltuktan çıkarın. Düz yatağa konunca
uyanıyorsa önce yatağı elinizle ısıtın, ayaklarından başlayarak yavaşça bırakın, elinizi göğsünde bir süre tutun.

## gece-lambasi
anahtar: (gece (lamba|isi[gk])|isi[gk]\w* (acik|kapali)|karanlikta (uyu|yat)|los isik)\w*[a-z ]{0,20}
haric: hamile|gebe|kork
kaynak: AAP; genel bilgi
Bebeğin uyumak için gece lambasına gereksinimi yoktur; karanlık, melatonin salgısını ve gece gündüz ayrımını destekler.
Gece bakımında yolunuzu görecek kadar loş, sarı ya da kırmızı tonlu bir ışık yeterlidir; beyaz ve mavi ışık uykuyu
dağıtır. Lambayı beşikten uzağa, kablosu en az bir metre ötede olacak biçimde koyun, ısınan ya da küçük pili çıkan
modeli almayın. Karanlık korkusu 2–3 yaştan sonra başlar; o zaman loş bir ışık ya da aralık kapı işe yarar. Sabah
perdeleri açıp gün ışığı aldırmak gece uykusunu düzenler. Gece lambasının miyop yaptığı kanıtlanmamıştır.

## oyun-halisi-ve-ev-ici-ayak
anahtar: (oyun (hali|mati|minder)|yer mati|(corap|patik|ciplak ayak|yalin ayak))\w*[a-z ]{0,20}
haric: hamile|gebe|sepet|varis|\besim|emboli|marka|fiyat
kaynak: AAP; genel bilgi
Bebek için en iyi oyun yeri temiz, düz ve çok yumuşak olmayan bir zemindir; oyun halısı ya da battaniye yeterlidir.
Keskin kokulu köpük matı havalandırmadan kullanmayın, parça koparabilen yapboz matı ısıran bebeğe vermeyin, halıda
uyuyakalırsa yatağına alın. Yürümeyi öğrenirken evde çıplak ayak en iyisidir: ayak kaslarını ve dengeyi geliştirir.
Soğuksa altı kaydırmaz çorap giydirin, kaygan çorapla parkede dolaştırmayın. Ayağın üşümesi nezle ya da karın ağrısı
yapmaz. Çorabın sıkı lastiği ve parmağa dolanan ipliği denetleyin. Ayakkabı dışarıda gerekir; esnek ve parmak ucunda
bir parmak boşluğu olanı seçin.

## bez-tasirma
anahtar: (bez\w*[a-z ]{0,15}(tasir|sizdir|tas(iyor|ti)|akitiyor)|bez\w* (beden|numara)|gece\w* bez)\w*[a-z ]{0,20}
baglam: bebe|bez|oglu|kizi|aylik
haric: hamile|gebe|masa
kaynak: genel bilgi
Bez taşıyorsa çoğunlukla bedeni küçülmüştür ya da yanlış takılmıştır: kilo aralığına bakın, bacaktaki lastikleri dışarı
çıkarın, beli iki parmak girecek kadar kapatın, erkek bebekte penisi aşağı yöneltin. Gece için bir büyük beden ya da
gece bezi kullanın, yatmadan hemen önce değiştirin. Gece yalnız çişliyse ve pişiği yoksa uyuyan bebeği uyandırmayın;
kakalıysa değiştirin. Gündüz 2–3 saatte bir ve her kakadan hemen sonra değiştirilir. Bel ve bacakta kızarık iz varsa
bez dardır. Sırttan taşan sulu kaka günde çok sayıda ve yeni başladıysa ishal olabilir. Bez birden kuru kalmaya
başlarsa doktora gidin.

## bebek-kiyafeti
anahtar: (kiyafet|zibin|tulum|giysi)\w*[a-z ]{0,20}(beden|kac|al|sec|mevsim|gerek)\w*[a-z ]{0,20}
baglam: bebe|yenidogan|aylik|dogum
haric: hamile\w* giy|hamile kiyafet|uyku tulum|oto kolt
kaynak: genel bilgi
Yenidoğan için çok giysi almayın, bebek ilk ayda bir beden büyür: 6–8 badi, 5–6 tulum, birkaç çorap, bir iki şapka ve
mevsime uygun bir dış giysi yeter. Çoğunu 1–3 ay bedeninde alın, sonraki bedenleri doğacağı mevsime göre düşünün. Önden
açılan ya da zarf yakalı pamuklular gece kolaylık sağlar. İp, kurdele, gevşek düğme ve boncuklu olanları almayın,
boynuna dolanır ya da yutar. Yeni giysiyi giydirmeden önce parfümsüz deterjanla yıkayıp iyi durulayın. İkinci el giysi
güvenle kullanılır. Evde kural: sizden bir kat fazla, ensesi terli değilse uygundur.

## bebekle-kisin-disari
anahtar: (kis\w*|soguk\w*|kar\w* hava|yagmur\w*)[a-z ]{0,20}(disari|gezme|park|cik)\w*[a-z ]{0,20}|soguk hava\w*[a-z ]{0,20}
baglam: bebe|cocu|aylik|\byas|oglu|kizi
haric: hamile|gebe|kira|yayla
kaynak: AAP; NHS
Bebeği kışın da her gün kısa süre dışarı çıkarabilirsiniz; soğuk hava hasta etmez, kapalı ve kalabalık yer virüs
bulaştırır. Kat kat giydirin: pamuklu badi, kazak, rüzgâr geçirmez tulum, şapka, eldiven; sizden bir kat fazla
yeterlidir. Sıcaklığını elinden değil ensesinden anlayın. Sıfırın altında ve rüzgârlı havada 15–20 dakikayı geçmeyin,
eksi 10'un altında çıkmayın. Yüzünü atkıyla kapatmayın, pusetin üstünü naylonla tamamen örtmeyin. Oto koltuğunda mont
çıkarılır, üzerine battaniye örtülür. İçeri girince fazla giysiyi hemen alın. Solgun, uyuşuk ya da titreyen bebeği
ısıtıp doktora gösterin.

## bebekle-klima
anahtar: (klima|vantilator|esinti|cereyan)\w*[a-z ]{0,20}
baglam: bebe|cocu|aylik|\byas|oglu|kizi|yenidogan
haric: hamile|gebe|carp
kaynak: AAP; genel bilgi
Klima ve vantilatör bebekli odada kullanılabilir, aşırı sıcak bebek için daha tehlikelidir. Klimayı 24–26 derecede
tutun, havası doğrudan yatağa gelmesin, filtresini mevsim başında ve ayda bir temizletin, günde birkaç kez odayı
havalandırın. Klimalı odada ince uzun kollu pamuklu giydirin ve ensesinden denetleyin. Sıcaktan çok soğuk odaya birden
sokmayın, arabayı binmeden önce havalandırın. Vantilatörü yüksek yere, tavana ya da duvara dönük koyun, parmaklarını
sokamayacağı uzaklıkta olsun. Hava burnu kurutursa serum fizyolojik kullanın. Cereyan tek başına hastalık yapmaz. Sıcak
günlerde bebeği daha sık emzirin.

## banyoda-aglayan-bebek
anahtar: (banyo\w*|dus\w*|yikan\w*|sac\w* yika\w*)[a-z ]{0,20}(agl|kork|istemi|sevmi|nefret)\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi|\byas|aylik
haric: hamile|gebe|dusuyor|dusuk
kaynak: AAP
Banyoda ağlayan bebek çoğunlukla üşüyordur, açtır ya da birden suya girmek onu ürkütmüştür. Odayı ısıtın, suyu
dirseğinizle deneyin (yaklaşık 37 derece), önce ayaklarını, sonra bedenini yavaşça sokun, ıslak bir bezi göğsüne örtün.
Aç ya da uykuluyken değil sakin olduğu saatte, 5 dakika yıkayın; onunla birlikte küvete girmek de işe yarar. Saç
yıkamada alnına kuru havlu tutturun, tavandaki bir çıkartmaya baktırın, suyu arkadan dökün. Büyük çocukta gider
deliğinden ve gözüne sabun kaçmasından korku yaygındır, oyuncağını yıkatın. Birkaç gün silerek temizlemek sorun
değildir. Bebeği suda bir an bile yalnız bırakmayın.

## gurultulu-esya-korkusu
anahtar: (supurge|sac kurutma|blender|matkap|palyaco|maske|asansor|robot|yuksek ses|sifon)\w*[a-z ]{0,20}(kork|agl|urk)\w*[a-z ]{0,20}|(kork|urk)\w*[a-z ]{0,20}(supurge|palyaco|asansor|yuksek ses|sifon)\w*[a-z ]{0,20}
haric: hamile|gebe|\besim|kocam|tup bebek
kaynak: AAP
Süpürge, saç kurutma makinesi, sifon ve palyaço korkusu 6 aydan 4 yaşa kadar çok yaygındır; birden gelen ses ya da
alışılmadık yüz tehlike gibi algılanır. Gülmeyin, "korkacak bir şey yok" demek yerine kucağınıza alın ve adını koyun:
"Sesi yüksek, seni ürküttü." Alet kapalıyken dokunsun, uzaktan bir an çalıştırın, düğmeye kendisi bassın, her gün biraz
yaklaşın. Süpürmeyi önceden haber verin ya da başkasıyla başka odadayken yapın. Asansörde elini tutup katları birlikte
sayın. Maskeli kişiye zorla yaklaştırmayın. Her sese kulağını kapıyor, günlük yaşamı bozuluyor ya da gerileme varsa
doktora danışın.

## igne-korkusu
anahtar: \b(igne|kan alma|kan ver|asi)\w*[a-z ]{0,20}(kork|agl|istemi)\w*[a-z ]{0,20}|kork\w*[a-z ]{0,10}\b(igne|asi)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|bebe
haric: hamile|gebe|sonra
kaynak: AAP; CDC
İğneden korkan çocuğa kısa süre önce, dürüstçe söyleyin: "Kısa bir batma olacak, ben yanındayım." "Acımayacak" demeyin,
iğneyle korkutmayın. Yatırmak yerine kucağınızda dik oturtup sarılın. Bebekte emzirmek ve şekerli su değil anne sütü,
küçükte baloncuk ve video, büyükte derin nefes, öksürmek ya da kolunu sıkmak ağrıyı azaltır. Bakmak isteyip
istemediğini, hangi kolu olacağını ona seçtirin. Uyuşturucu kremi önceden doktora sorabilirsiniz. Bittiğinde ağladığı
için utandırmayın, dayandığı için övün, küçük bir güzel iş yapın. Bayılıyorsa yatarak yapılmasını isteyin. Korkusu
tedavisini engelliyorsa çocuk psikoloğu yardımcı olur.

## kardes-gelecegini-soylemek
anahtar: kardes\w*[a-z ]{0,15}(ola|gel|dog|soyle|haz|anlat|bekli)\w*[a-z ]{0,20}|(kardes haber|ikinci bebe\w* (soyle|anlat|hazir))\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|kardes
haric: kiskan|kavga|ayni oda|yas fark
kaynak: AAP; genel bilgi
Kardeş haberini karnınız belirginleşince, çoğunlukla 12. haftadan sonra ve başkasından duymadan siz verin. Küçük çocuk
zamanı bilmez: "Yazın, havalar ısınınca doğacak" gibi anlatın. Kısa ve gerçekçi olun: önce çok uyuyacak, ağlayacak,
hemen oyun oynayamayacak. Kendi bebeklik fotoğraflarını gösterin, isim ve giysi seçiminde küçük bir iş verin, bebeğin
sevgisini paylaşmayacağını yinelemek yerine her gün onunla 10 dakika baş başa kalın. Oda değişimi, kreş ve tuvalet
eğitimini doğumdan en az 2–3 ay önce ya da sonra yapın. Doğumda kimde kalacağını önceden anlatın. İlk görüşmede
kucağınız ona boş olsun.

## hastaligi-cocuga-anlatmak
anahtar: (hastaligi\w*|hasta oldu\w*|kanser\w*|ameliyat ola\w*|hastaneye yat\w*)[a-z ]{0,25}(anlat|soyle|acikla)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi
haric: hamile|gebe
kaynak: AAP; genel bilgi
Hastalığınızı çocuğunuzdan gizlemeyin: bir şey olduğunu sezer ve daha kötüsünü düşünür. Yaşına uygun, kısa ve doğru
sözler kullanın: hastalığın adını söyleyin, "karnım ağrıyor" gibi belirsiz bırakmayın. Üç şeyi mutlaka anlatın: bu
senin suçun değil, bulaşmaz (öyleyse), sana hep biri bakacak. Günlük düzeninde neyin değişeceğini, kimin okuldan
alacağını söyleyin. "Kesinlikle iyileşeceğim" yerine "Doktorlar tedavi ediyor, yeni bir şey olursa sana söyleyeceğim"
deyin. Saç dökülmesi gibi görünür değişiklikleri önceden haber verin. Soru sormasına izin verin, öğretmenine bilgi
verin. Uyku, yemek ya da okul bozulursa psikolog desteği alın.

## telefon-ve-sosyal-medya-yasi
anahtar: (telefon\w*[a-z ]{0,20}\b(al(inir|ali|may|sam|ayim|alim)|kac yas|ne zaman|sahibi)|sosyal medya\w*[a-z ]{0,15}(yas|ac|kullan|hesap)|(instagram|tiktok|whatsapp)\w*[a-z ]{0,15}(yas|hesap|ac|kullan))\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|esim|kocam|anneler
kaynak: AAP
Telefon için doğru yaş çocuğun gereksinimine ve sorumluluğuna bağlıdır; ilkokulda çoğunlukla gerekmez, ulaşmak için
yalnız arama yapan telefon ya da saat yeterlidir. Sosyal medya hesapları için uygulamaların alt sınırı 13 yaştır, daha
geç başlamak uyku ve ruh sağlığı için daha iyidir. Alırken yazılı anlaşma yapın: gece yatak odasında durmaz, yemekte ve
derste kullanılmaz, şifresini siz de bilirsiniz, yeni uygulama birlikte yüklenir. Tanımadığıyla konuşmamayı, fotoğraf
ve adres paylaşmamayı, rahatsız olunca size söylemeyi öğretin; söylediğinde telefonu elinden almayın. Siz de aynı
kurala uyun. Uykusu, notu ya da neşesi bozulursa ara verin.

## bilgisayar-oyunlari
anahtar: (bilgisayar oyun|video oyun|oyun konsol|playstation|roblox|minecraft|online oyun|tablette oyun|oyun bagimli)\w*[a-z ]{0,20}
haric: hamile|gebe|\besim|kocam|hangi bilgisayar|oner
kaynak: AAP; DSÖ
Bilgisayar oyununda önemli olan yaşa uygunluk, süre ve denetimdir. PEGI yaş işaretine bakın, oyunu önce siz deneyin ve
arada birlikte oynayın. Okul öncesinde toplam ekran bir saati geçmesin; okul çocuğunda ödev, uyku, hareket ve aile
yemeğinden sonra belirli bir süre verin. Bitişi saate göre değil bölüm sonuna göre kararlaştırın, 10 dakika önce haber
verin. Yazışmayı kapatın, kart bilgisini kaydetmeyin, oyundaki satın almaları kilitleyin. Konsolu yatak odasına
koymayın. Oyun uğruna uyumuyor, okulu ve arkadaşlarını bırakıyor, yalan söylüyor ya da engellenince saldırganlaşıyorsa
çocuk psikiyatristine danışın.

## ev-isine-yardim
anahtar: (ev is\w*|sorumlulu\w*|gorev)\w*[a-z ]{0,20}(yardim|ver|yap|kac yas)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|esim|kocam|baba|lohusa|dogum
kaynak: AAP
Çocuklar 2–3 yaşından başlayarak ev işine katılabilir; bu beceri, özgüven ve aileye ait olma duygusu kazandırır. 2–3
yaş: oyuncağı kutuya, kirliyi sepete atmak. 4–5 yaş: masaya kaşık koymak, çiçek sulamak, yatağını düzeltmek. 6–8 yaş:
sofrayı toplamak, çöp torbasını bağlamak, çantasını hazırlamak. 9 yaş ve sonrası: bulaşık yerleştirmek, basit yiyecek
hazırlamak. Bir iş seçin, önce birlikte yapın, resimli liste asın. Kusursuz olmasını beklemeyin, arkasından yeniden
yapmayın. Para yerine teşekkür edin. İşi ceza olarak vermeyin, kız erkek ayırmayın. Sıcak, kesici ve kimyasal maddeli
işler küçüklere verilmez.

## misafirlik-ve-lokanta
anahtar: (misafirli[kg]|misafir\w* (gel|git)|lokanta|restoran|kafe\w*)\w*[a-z ]{0,25}(cocu|yaramaz|dur|otur|agl|huysuz|nasil)\w*[a-z ]{0,20}|(cocu|oglu|kizi|bebe)\w*[a-z ]{0,25}(misafirli[kg]|lokanta|restoran|kafede)\w*[a-z ]{0,20}
haric: hamile|gebe|oner|hangi rest|emzir|en iyi
kaynak: AAP; genel bilgi
Misafirlikte ve lokantada çocuk aç, uykulu ve sıkılmış olmasın: uyku saatini gözetin, evden ara öğün verin, küçük bir
çantada boya, çıkartma, kitap ve sessiz bir oyuncak taşıyın. Yola çıkmadan iki üç kural söyleyin: oturarak yiyeceğiz,
içeride koşmayacağız, bir şey istersen kulağıma söyle. Erken saatte, çocuklu ailelere uygun yere gidin, yiyeceğini
hemen söyleyin, süreyi kısa tutun. Huysuzlanınca yemeği bekletip birlikte dışarı çıkıp sakinleşin. Güzel davrandığı anı
hemen övün. Sıcak içecek ve masa örtüsünü önünden çekin. Zorla öptürmeyin, el sallaması yeter. Gittiğiniz evde ilaç,
pil ve merdivene bakın.

## sabah-uyanamayan-cocuk
anahtar: sabah\w*[a-z ]{0,15}(kalkm|uyanm|uyandir|zor (kalk|uyan))\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|okul
haric: hamile|gebe|erken
kaynak: AAP
Sabah zor kalkan çocuk çoğunlukla az uyuyordur: 3–5 yaş 10–13, 6–12 yaş 9–12, ergen 8–10 saat uyumalıdır. Yatış saatini
birkaç günde bir 15 dakika erkene alın, hafta sonu en çok bir saat geç kalksın, yatmadan bir saat önce ekranı kapatın.
Akşamdan çantasını ve giysisini hazırlatın. Sabah perdeyi açın, yumuşak sesle ve müzikle uyandırın, bağırmak yerine 10
dakika önceden başlayın. Büyük çocuk kendi çalar saatini kursun. Yeterli uyuduğu halde kalkamıyor, horluyor, gündüz
uyukluyor ya da karnı yalnız okul sabahları ağrıyorsa uyku sorunu, kansızlık ve okul kaygısı için doktora gidin.

## ogretmenini-sevmeyen-cocuk
anahtar: ogretmen\w*[a-z ]{0,20}(sevmi|kork|kiz|bagir|sikayet|kotu)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|ogretmen
haric: hamile|gebe
kaynak: genel bilgi
Önce ne olduğunu suçlamadan dinleyin: "Bugün sınıfta seni üzen ne oldu?" Belirli bir olay, zorlandığı bir ders ya da
arkadaşlık sorunu olabilir. Duygusunu kabul edin ama öğretmeni çocuğun yanında kötülemeyin. Birkaç gün not alın, sonra
öğretmenle baş başa, işbirliği diliyle görüşün: "Evde şunu anlatıyor, siz ne gözlüyorsunuz?" Küçük bir hedef belirleyip
iki hafta sonra yeniden konuşun. Gerekirse rehber öğretmenden ve müdürden destek isteyin. Vurma, aşağılama, tuvalete
izin vermeme ya da dokunma anlatıyorsa inandığınızı söyleyin, yazılı bildirin ve gerekirse ALO 183'ü arayın. Karın
ağrısı ve okula gitmeme sürerse psikoloğa danışın.

## okulun-ilk-gunu
anahtar: (okul\w*|anaokul\w*|birinci sinif\w*)[a-z ]{0,15}(ilk gun|alis|uyum|hazirla|baslayacak|basliyor)\w*[a-z ]{0,20}|ilk gun\w*[a-z ]{0,10}okul\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|okul|\byas
haric: hamile|gebe|saglik kontrol|muayene|olgunlu
kaynak: AAP; genel bilgi
Okulun ilk gününden önce binayı, sınıfı ve tuvaleti birlikte gezin, iki hafta önceden uyku saatini ayarlayın, çantasını
kendisi hazırlasın. Tuvaletini söyleme, beslenme kutusunu ve montunu açma gibi işleri evde çalışın. Neler olacağını
sırasıyla anlatın: "Oynayacaksınız, yemek yiyeceksiniz, sonra ben alacağım." Vedayı kısa ve neşeli yapın, gizlice
kaçmayın, söylediğiniz saatte orada olun. Ağlaması ilk 2–4 haftada olağandır, çoğu çocuk siz gidince sakinleşir. Akşam
sorguya çekmeyin, "Bugün en komik ne oldu?" diye sorun ve erken yatırın. Bir aydan uzun sürerse, kusma ve panik olursa
öğretmen ve uzmanla konuşun.

## derste-soz-almayan-cocuk
anahtar: (parmak kaldir|soz alm|derste konusm|sinifta (cekin|konusm|sessiz))\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|sinif
haric: hamile|gebe
kaynak: genel bilgi
Sınıfta parmak kaldırmayan çocuk çoğunlukla yanlış yapmaktan ya da gülünmekten çekinir, bilmediğini göstermez. "Neden
konuşmuyorsun?" diye sıkıştırmayın, başkalarına utangaç diye tanıtmayın. Evde küçük alıştırmalar yapın: sofrada bir şey
anlatması, markette kendi sorması, telefonda büyükannesiyle konuşması. Yarın derste söyleyebileceği tek bir cümleyi
birlikte hazırlayın. Öğretmenden önce küçük grupta ya da bildiği konuda söz vermesini isteyin. Yanlış yaptığınız anları
siz de gülerek anlatın. Evde rahat konuşup okulda bir aydan uzun süre hiç konuşmuyorsa seçici konuşmazlık olabilir;
işitme ya da konuşma güçlüğü de araştırılsın, uzmana gidin.

## sikayetci-cocuk
anahtar: (sikayet ed|sikayetci|ispiyon|laf tasi|dedikodu)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|ogretmen\w* sikayet
kaynak: AAP; genel bilgi
Küçük çocuklar 3–7 yaşta kuralları yeni öğrendiği için sık şikâyet eder; amacı çoğunlukla adaleti sağlamak ya da
ilginizi çekmektir. İki durumu ayırmayı öğretin: birinin canı yanıyor, korkuyor ya da tehlikedeyse hemen büyüğe
söylenir; yalnız başını derde sokmak içinse önce kendisi çözmeyi dener. "Seni dinledim. Kardeşine ne söyleyebilirsin?"
diye sorun, her seferinde hakem olmayın. Şikâyet ettiği çocuğu hemen cezalandırmayın. "Ispiyoncu" demeyin: zorbalık,
kötü dokunma ya da sır saklatma gibi durumları da söylemez olur. Kendi başına çözdüğünde övün. Sürekli dışlandığını
anlatıyorsa öğretmeniyle konuşun.

## kiskanc-cocuk
anahtar: kiskan\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|bebe
haric: hamile|gebe|esim|kocam|sikiyor|sikan
kaynak: AAP
Kıskançlık her yaşta olağan bir duygudur; ayıplamak yerine adını koyun: "Onunla ilgilenince kendini unutulmuş
hissettin." Duyguya izin verin, vurmaya vermeyin. Kardeşi ya da arkadaşıyla karşılaştırmayın, "ablasın, idare et"
demeyin. Her gün 10–15 dakika telefonsuz, yalnız ona ait zaman ayırın ve ne yapacağınızı o seçsin. Eşit değil
gereksinimine göre davrandığınızı anlatın. Annesiyle babası sarılınca araya giren çocuğu kucağa katın. Arkadaşının
oyuncağını isteyen çocuğa beklemeyi ve sırayı öğretin. Güzel paylaştığı anı fark edip söyleyin. Bebeğe zarar veriyor,
içine kapanıyor ya da gerileme haftalarca sürüyorsa psikoloğa danışın.

## hassas-cocuk
anahtar: (cok hassas|cok duygusal|alingan|her seye agl|hemen agl|cabuk agl)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|\bbebe[kg]im
kaynak: AAP; genel bilgi
Her şeye çabuk ağlayan çocuk çoğunlukla duyguyu güçlü yaşayan ve henüz sözle anlatamayan bir çocuktur; bu bir zayıflık
değildir. "Ağlayacak ne var", "erkekler ağlamaz" demeyin. Önce yanına inin ve duygusunu söyleyin, sakinleşince çözümü
birlikte bulun. Yavaş nefes alma, sarılacağı bir oyuncak, sessiz bir köşe öğretin. Değişiklikleri önceden haber verin,
günü çok doldurmayın, uykusunu ve öğünlerini düzenli tutun. Gözyaşıyla kural değişmesin, ama azarlanmasın da. Başa
çıktığı anı övün. Haftalarca süren üzüntü, uyku ve iştah bozulması, sevdiği oyundan vazgeçme ya da okuldan kaçınma
varsa uzmana gidin.

## mukemmeliyetci-cocuk
anahtar: (mukemmeliyetci|hata yapmak\w* (kork|istem)|yirtip at|silip silip|yanlis yapinca)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|anne ol|anneyim
kaynak: genel bilgi
Yanlış yapınca resmini yırtan, başlamaktan kaçınan çocuğun sorunu tembellik değil hata korkusudur. Sonucu ve zekâyı
değil çabayı ve yöntemi övün: "Üç yol denedin." Kendi hatalarınızı yüksek sesle, sakince anlatın: "Yemeği yaktım, bir
daha süre tutacağım." Bilerek dağınık işler yapın: parmak boyası, hamur, karalama. İşi küçük adımlara bölün, bir süre
koyup "yeterince iyi" olunca bıraktırın, eksiğini siz tamamlamayın. Not ve kardeş kıyaslaması yapmayın. Ağlayınca önce
duygusunu dinleyin. Ödevi saatlerce sürüyor, uykusu bozuluyor, karnı ağrıyor ya da sürekli silip yeniden yazıyorsa
çocuk psikoloğuna danışın.

## risk-alan-cocuk
anahtar: (tehlikeli\w* (sey|hareket|oyun)|risk al|tirman(iyor|mak)|korkusuz|her yere cik|yuksekten atl)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|aylik
haric: hamile|gebe
kaynak: AAP
Tırmanmak ve yüksekten atlamak küçük çocuğun bedenini tanımasının yoludur; hepsini yasaklamak yerine güvenli yerde
yapmasını sağlayın. Yumuşak zeminli park, alçak minder, denge taşı sunun, bir kol boyu yakınında durun. "Dikkat et!"
yerine belirli söyleyin: "Ayağını nereye koyacaksın?" Kesin sınırları kısa tutun: pencere, balkon, yol, ocak ve su
kenarı pazarlık konusu değildir. Dolapları ve televizyonu duvara sabitleyin, pencereye kilit takın, sandalyeleri camdan
uzaklaştırın. Çocuğun sınırı anlaması 4–5 yaşı bulur, o zamana kadar gözetim gerekir. Hiç acı ve tehlike duymuyor
gibiyse, sık yaralanıyorsa ya da hep hareketliyse doktora danışın.

## yolda-kacan-cocuk
anahtar: (kac\w*|elimi birak|elini vermi|yola (firl|kos|atl))[a-z ]{0,20}(yol|cadde|sokak|park|avm|market|elimi)\w*[a-z ]{0,20}|(yolda|sokakta|caddede|avm\w*)[a-z ]{0,20}(kaciyor|kosuyor|elimi|elini)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|okuldan
kaynak: AAP
Yolda kaçan çocukta söz yetmez, elini tutmak zorunludur: 8–10 yaşına kadar çocuklar arabanın hızını ve uzaklığını doğru
kestiremez. Kural tek ve değişmez olsun: "Yolda el tutulur ya da pusete binilir." Seçeneği siz sunun, kaçarsa sakince
hemen pusete oturtun. Kalabalıkta bilek bağı ya da sırt çantalı kayış kullanmak ayıp değildir. Evde "dur" oyunu
oynayın: müzik durunca donar, durduğunda övün. Kaldırımda siz yol tarafında yürüyün, park etmiş araçların arasından
geçmeyin, otoparkta kucağınıza alın. Parlak renk giydirin, üzerine telefonunuzu yazın. Koşmasına uygun kapalı bir
alanda her gün enerjisini atsın.

## atesle-oynayan-cocuk
anahtar: (atesle oyn|cakmak|kibrit|yangin cikar)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe|\d+ derece
kaynak: AAP; genel bilgi
Ateşe merak 3–7 yaşta olağandır ama en hızlı ölüme götüren oyundur. Çakmak ve kibriti kilitli, yüksek yere koyun,
çocuğun önünde çakmakla şaka yapmayın. Sakince anlatın: ateş oyuncak değildir, bulursan dokunma ve büyüğe getir.
Getirdiğinde kızmayın, övün. Merakını güvenli giderin: mumu yanınızda üflesin, yemek pişirirken uzaktan izlesin. Her
katta duman dedektörü bulundurun, yangında saklanmamayı, eğilerek çıkmayı ve 112'yi aramayı öğretin; giysisi tutuşursa
durup yere yatıp yuvarlansın. Gizlice, yineleyerek ya da kızınca yakıyorsa, hayvana ve eşyaya zarar veriyorsa
geciktirmeden çocuk psikiyatristine gidin.

## arabada-cocuk-guvenligi
anahtar: (cocuk kilid|araba cam|arabada\w*[a-z ]{0,20}(birak|yalniz|unut|beklet)|arac\w*[a-z ]{0,10}(birak|unut))\w*[a-z ]{0,20}
haric: hamile|gebe
uyari: Araçta kilitli kalan çocuk için hemen 112'yi arayın; baygın ya da çok sıcaksa camı kırıp çıkarın.
kaynak: AAP; NHTSA
Çocuğu arabada bir dakika bile yalnız bırakmayın: ılık havada bile içerisi 10 dakikada yaklaşık 10 derece ısınır, camı
aralamak yetmez ve çocuğun bedeni erişkinden 3–5 kat hızlı ısınır. Unutmamak için çantanızı ya da telefonunuzu arka
koltuğa koyun, kreşle "gelmediyse beni arayın" diye anlaşın, inince arka kapıyı her zaman açıp bakın. Arabayı evde de
kilitleyin, anahtarı saklayın; oyun oynarken içeride kalan çocuklar vardır. Arka kapıların çocuk kilidini ve cam
kilidini açık tutun, camı kapatmadan elini ve başını denetleyin. Kayıp çocuğu ararken önce suya, sonra araba içine ve
bagaja bakın.

## su-ve-havuz-guvenligi
anahtar: (havuz|kuyu|golet|deniz kenar)\w*[a-z ]{0,20}(guven|cocu|onlem|tehlike|kenar)\w*[a-z ]{0,20}|(havuzda|bahce\w* havuz)\w*[a-z ]{0,10}
baglam: cocu|oglu|kizi|\byas|bebe|guven
haric: hamile|gebe|kac(ti|mis|masi)|bebekle yuz|bezi
uyari: Suda hareketsiz çocuğu çıkarın, soluk almıyorsa hemen kalp masajı ve solunuma başlayın, 112'yi aratın.
kaynak: AAP; DSÖ
Boğulma sessiz ve hızlıdır: küçük çocuk 3–5 santim suda, bir iki dakikada boğulabilir. Suyun yanında bir yetişkin
yalnız çocuğa baksın, telefonla ve sohbetle ilgilenmesin, küçüklere kol boyu yakın dursun. Havuzun dört yanı en az 120
santim yüksek, kendiliğinden kapanan kilitli kapılı çitle çevrilsin. Kolluk ve simit can kurtarmaz, onaylı can yeleği
giydirin. Şişme havuzu, kovayı ve leğeni kullanınca boşaltıp ters çevirin; kuyuyu kilitli kapakla örtün. Yüzme dersi 1
yaşından, çoğu çocukta 4 yaşından sonra yararlıdır ama gözetimin yerini tutmaz. Suyun gider deliğinden uzak tutun, ilk
yardım öğrenin.

## mobilya-devrilmesi
anahtar: (devril|televizyon\w*[a-z ]{0,10}(dus|sabit)|dolab\w*[a-z ]{0,10}(sabit|dus|dev)|sifonyer|duvara sabit)\w*[a-z ]{0,20}
haric: hamile|gebe
uyari: Üzerine dolap ya da televizyon düşen çocuğu iyi görünse de hemen hastaneye götürün.
kaynak: AAP; CPSC
Dolap, şifonyer, kitaplık ve televizyon tırmanan çocuğun üzerine devrilip dakikalar içinde ölümcül olabilir; hepsini
duvara L demiri ya da kayışla sabitleyin. Bu, depreme karşı da korur. Televizyonu alçak, sağlam bir ünitenin arkasına
itip kayışla bağlayın ya da duvara asın, kumandayı ve oyuncağı üstüne koymayın. Ağır eşyayı alt çekmeceye yerleştirin,
çekmecelere kilit takın ki basamak olmasın. Çocuk odasındaki beşiği dolap ve pencereden uzağa koyun. Ocağın
devrilmesini önleyen aparat taktırın. Kiracıysanız da ev sahibinden izin alıp sabitleyin; büyükanne evini de
denetleyin. Vidaları yılda bir sıkın.

## pil-ve-miknatis
anahtar: (dugme pil|\bpil(i|ler|leri)?\b|miknatis)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|guven|dugme|miknatis
haric: hamile|gebe|isitme
uyari: Düğme pil ya da mıknatıs yutulduysa belirti beklemeden hemen acile gidin; kusturmayın.
kaynak: AAP; UZEM
Düğme pil yutulunca yemek borusuna takılıp iki saat içinde yanık ve delinme yapabilir; birden çok mıknatıs ise
bağırsağı birbirine yapıştırıp deler. Evdeki pilli eşyayı gözden geçirin: kumanda, tartı, termometre, müzikli kart,
ışıklı ayakkabı, mum, işitme cihazı. Pil yuvası vidalı olmayanı bantlayın, yedek pilleri kilitli dolapta tutun, bitmiş
pili hemen bantlayıp atık kutusuna götürün. Küçük, güçlü mıknatıslı oyuncakları ve takıları eve almayın. Buruna ya da
kulağa kaçan pil de saatler içinde zarar verir. Salya akıtma, yutamama, göğüs ağrısı ve öksürük gördüğünüzde yutmuş
olabileceğini düşünün.

## mutfak-guvenligi
anahtar: mutfa\w*[a-z ]{0,20}(guven|tehlike|kaza|onlem|cocu|yan)\w*[a-z ]{0,20}|(ocak|firin|caydanlik|sicak su)\w*[a-z ]{0,15}(guven|onlem|tehlike)\w*[a-z ]{0,20}
baglam: cocu|bebe|oglu|kizi|\byas|guven
haric: hamile|gebe|dokuldu|yandi
kaynak: AAP
Küçük çocukların yanıklarının çoğu mutfakta, sıcak çay ve su dökülmesiyle olur. Kucağınızda çocuk varken sıcak içecek
içmeyin, yemek pişirmeyin. Tencereyi arka gözlerde, sapı içe dönük pişirin, masa örtüsü sermeyin, çaydanlığı ve çay
makinesini kenardan uzak tutun, kablosunu sarkıtmayın. Ocağın çevresinde bir metrelik "girilmez" alan belirleyin, fırın
kapağına kilit takın. Bıçak, çöp poşeti, deterjan ve bulaşık tabletini kilitli yere koyun; deterjanı su şişesine
boşaltmayın. Biberonu mikrodalgada ısıtmayın. Küçük çocuğa hamur yoğurma gibi soğuk işler verin. Yanıkta 20 dakika akan
ılığa yakın serin su tutun.

## park-guvenligi
anahtar: (park\w*|kaydirak|salincak|tirmanma)\w*[a-z ]{0,15}(guven|dikkat|dus|kaza|kay)\w*[a-z ]{0,20}|kaydirak\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas|guven
haric: hamile|gebe|gitmek istem|eve|ayril|uyu|araba
kaynak: AAP
Parkta zemine bakın: kum, kauçuk ya da talaş düşmeyi yumuşatır, beton ve toprak yumuşatmaz. Çocuğu kaydıraktan
kucağınızda kaydırmayın: ayağı takılınca bacağı kırılabilir; oturarak, tek başına, ayakları önde kaysın. Kaskı, atkıyı,
kapüşon ipini ve boyunluğu çıkarın, tırmanırken takılıp boğabilir. Yazın metal ve plastik kaydırağı elinizle deneyin,
birkaç saniyede yakabilir. Salıncağın önünden ve arkasından geçmemeyi öğretin, bebeği kemerli salıncağa oturtun. 5
yaşından küçükleri büyüklerin aletine çıkarmayın. Cam, izmarit ve şırınga için yere göz atın; şırınga batarsa yarayı
yıkayıp hemen hastaneye gidin. Telefonsuz izleyin.

## scooter-ve-paten
anahtar: (scooter|skuter|paten|kaykay|hoverboard)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|kac|scooter|paten
haric: hamile|gebe
kaynak: AAP
Üç tekerlekli scooter yaklaşık 3 yaşından, iki tekerleklisi 5–6 yaşından sonra, büyük gözetiminde kullanılabilir;
kaykay 6, paten 5 yaşından önce önerilmez. Her binişte kask takılmalı, dirseklik, dizlik ve özellikle patende bileklik
kullanılmalıdır. Kask kaşın iki parmak üstünde düz durur, çene kayışına bir parmak girer, düşme geçirmişse yenilenir.
Trafiğe kapalı, düz ve kuru yerde binilsin; yokuş, gece ve kulaklık olmaz. Elektrikli scooter çocuklar için uygun
değildir, Türkiye'de alt yaş sınırı vardır ve iki kişi binilmez. Başını çarparsa kusma, uyku hâli ve baş ağrısı için
bir gün gözleyin.

## bisiklet-koltugu-ve-motosiklet
anahtar: (bisiklet koltu|bisiklet\w* (arka|on)|bisiklet\w*[a-z ]{0,10}tasi|motosiklet|motor\w*[a-z ]{0,10}(bin|gotur|tasi)|\bmotorla)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas|aylik|bisiklet koltu
haric: hamile|gebe|motor beceri|motor gelis
kaynak: AAP
Bebeği bisiklette 1 yaşından önce taşımayın: boyun kasları kaskı ve sarsıntıyı kaldıramaz. Sonra, desteksiz oturuyorsa,
kiloya uygun, kemerli, ayak korumalı koltukta ve kaskla taşınabilir; düz ve araçsız yolda gidin, bisiklet dururken
çocuğu üstünde bırakmayın. Bebeği sırtınızda ya da kanguruda taşıyarak binmeyin. Motosiklet çocuk için güvenli
değildir: çocuk koltuğu yoktur, çarpışmada korunamaz; ayağı basamağa değmeyen ve sıkı tutunamayan çocuk kesinlikle
bindirilmez, öne oturtulmaz. Zorunluysanız toplu taşıma ya da araba arayın. Büyük çocukta da tam kask, eldiven ve
kapalı giysi olmadan kısa yol için bile binilmez.

## mum-ve-kutlama-guvenligi
anahtar: (yilbasi|\bmum(u|lar|a)?\b|havai fisek|maytap|\bbalon)\w*[a-z ]{0,20}
baglam: cocu|bebe|oglu|kizi|\byas|guven|yilbasi
haric: hamile|gebe|tatil|rahim|dogum\w* balon|kulak
kaynak: AAP; genel bilgi
Mumu çocuğun ulaşamayacağı, perdeden uzak yerde yakın ve odadan çıkarken söndürün; pilli mumda düğme pil yuvası vidalı
olsun. Yılbaşı ağacını duvara bağlayın, cam süsü ve küçük parçaları üst dallara asın, ışıkları uyurken kapatın. Balon,
küçük çocuklarda en ölümcül oyuncaklardandır: patlayan parçası soluk borusunu tümüyle kapatır. 8 yaşından küçüğe
şişirtmeyin, patlayan parçaları hemen toplayın, uçan balonu ve ipini yatakta bırakmayın. Maytap ve havai fişek 1.000
derecenin üzerinde yanar, çocuğun eline vermeyin. Kalabalık kutlamada yüksek sesten koruyun, hoparlörden uzak durun ve
uyku saatini çok kaydırmayın.

## cocuk-makyaj-oje-kina
anahtar: (makyaj|\boje|\bruj|\bkina|gecici dovme|sac boya|kuafor|parfum)\w*[a-z ]{0,20}
baglam: cocu|kizim|oglu|bebe|yas\w*|aylik
haric: hamile|gebe|emzir|dogum yap
kaynak: AAP; AAD
Oyun makyajı ve oje arada, kısa süre için olabilir, ama çocuğun derisi incedir: yetişkin ürünü, parfüm ve kalıcı oje
kullanmayın. Su bazlı, çocuklar için üretilmiş olanı seçin, havalandırılan yerde sürün, eli ağzında olan küçük çocuğa
hiç sürmeyin, uyumadan silin; asetonu kilitleyin. Doğal kırmızı kına büyük çocukta çoğunlukla sorunsuzdur, bakla
hastalığı (G6PD) olan çocukta ve bebekte kullanılmaz. Siyah kına ve sahilde yapılan geçici dövme PPD içerir: yanık, iz
ve ömür boyu alerji yapabilir. Saç boyası ergenlikten önce önerilmez. Kaşıntı, kabarcık ya da gözde kızarıklık olursa
yıkayıp doktora gidin.

## anne-tukenmisligi
anahtar: (tuken(mis|di)|tahammul\w* kalma|dayanamiyorum|biktim|sabrim kalma|kendime zaman|nefes alam\w* evde)\w*[a-z ]{0,20}
baglam: anne|bebe|cocu|oglu|kizi|emzir|kendime
haric: hamile|gebe|sut\w* tuken|esimden
uyari: Kendinize ya da çocuğunuza zarar verme düşüncesi varsa hemen 112'yi arayın.
kaynak: APA; genel bilgi
Tükenmek kötü anne olduğunuzu değil, uzun süredir gücünüzden çok verdiğinizi gösterir. Bugün tek bir yükü indirin: bir
işi yapmayın, bir işi başkasına verin. Yardımı belirli isteyin: "Salı öğleden sonra iki saat onunla kal." Haftada en az
iki kez, kısa da olsa bebeksiz bir saatiniz olsun; duş, yürüyüş, arkadaş, uyku. Mola bencillik değildir, çocuk da
dinlenmiş anneden yararlanır. Öfke yükselince çocuğu güvenli yere bırakıp beş dakika uzaklaşın. Yalnızsanız aile
hekimine, belediyenin aile danışma merkezine başvurun. İki haftadan uzun süren çökkünlük, uyuyamama, hiçbir şeyden zevk
almama varsa depresyon için muayene olun.

## yeterince-iyi-anne
anahtar: (mukemmel anne|kotu anne|yetersiz (anne|hissed)|iyi (bir )?anne (degil|miyim|olam)|anne\w* olarak yetersiz)\w*[a-z ]{0,20}
haric: hamile|gebe|sut
kaynak: genel bilgi
Bebeğin mükemmel anneye değil, çoğu zaman yanında olan, yanılınca onaran bir anneye gereksinimi vardır. Araştırmalar
güvenli bağ için her an doğru yanıt vermenin gerekmediğini gösterir: yanlış anlamak ve yeniden denemek ilişkinin
parçasıdır. Sesinizi yükselttiyseniz sakinleşince özür dileyin, bu da öğreticidir. Kendinize arkadaşınıza konuşur gibi
konuşun, iyi giden bir anı yazın. "Hep, hiç" diye başlayan düşünceleri fark edin. Dağınık ev, mama vermek ya da işe
dönmek kötü annelik değildir. Yetersizlik duygusu her gün sürüyor, uykunuzu bozuyor ya da bebeğe yaklaşmanızı
zorlaştırıyorsa doğum sonrası depresyon için doktora başvurun.

## sosyal-medyada-anneler
anahtar: sosyal medya\w*[a-z ]{0,20}(anne|bebek|goruyorum|kiyas|mutlu)\w*[a-z ]{0,20}|\b(instagram|influencer)[a-z' ]{0,20}(anne|bebe)\w*[a-z ]{0,20}
haric: hesap ac|yasi
kaynak: genel bilgi
Sosyal medyada gördüğünüz, seçilmiş ve düzenlenmiş birkaç saniyedir; ağlayan bebek, dağınık mutfak ve uykusuz gece
çoğunlukla gösterilmez. Baktıktan sonra kendinizi kötü hissettiren hesapları sessize alın, gece emzirirken yerine müzik
ya da sesli kitap açın. Beslenme, ilaç ve uyku önerilerini uygulamadan önce kaynağına bakın: ürün satan ve kesin
konuşan hesaplara güvenmeyin, doktorunuza sorun. Gerçek yaşamda konuşabileceğiniz bir iki anne bulun: park, mahalle,
aile sağlığı merkezi grubu. Bebeğinizin fotoğrafını paylaşmak zorunda değilsiniz. Kıyaslama her gün moralinizi bozuyor
ve üzüntü iki haftayı geçiyorsa doktora başvurun.

## anne-olunca-arkadaslar
anahtar: arkadas\w*[a-z ]{0,20}(uzaklas|kalma|aramiyor|koptu|yok oldu|gorusem)\w*[a-z ]{0,20}
baglam: anne|bebe|dogum|cocu\w* ol
haric: cocu\w* arkadas|oglumun|kizimin
kaynak: genel bilgi
Anne olunca arkadaşlıkların değişmesi çok yaygındır ve sizin suçunuz değildir: saatler, konular ve enerji değişir.
Arkadaşlarınız çoğunlukla rahatsız etmekten çekinir; "Çok yorgunum ama seni özledim, salı parkta yarım saat yürüyelim
mi?" gibi kısa ve belirli bir çağrı yapın. Uzun buluşma yerine sesli mesaj ve kısa telefon da bağı korur. Görüşünce
yalnız bebeği değil onun yaşamını da sorun. Yeni anneler için park, kütüphane, doğuma hazırlık grubu ve belediye oyun
saatleri iyi yerlerdir. Bazı ilişkiler sönebilir, üzülmek doğaldır. Haftalarca kimseyle görüşmek istemiyor, sürekli
ağlıyorsanız doktora başvurun.

## esle-iletisim
anahtar: (esim\w*|kocam\w*)[a-z ]{0,20}(iletisim|konusam|anlasam|uzaklas|kavga|telefon|ilgisiz|anlamiyor|soguk)\w*[a-z ]{0,20}
baglam: bebe|cocu|dogum|anne|telefon|ilgisiz|anlamiyor
haric: hamileyim|gebeyim|vur|dov|siddet|tehdit|korkuyorum
kaynak: genel bilgi
Bebekten sonra eşler arasında gerginlik artması çok yaygındır; en büyük nedenler uykusuzluk ve paylaşılmayan görünmez
iştir. Sakin bir zamanda, yorgunken değil, "sen hiç" yerine "ben" diye başlayın: "Akşam tek başıma kalınca bunalıyorum,
8 ile 9 arası sen alır mısın?" İşleri yazıp kime ait olduğunu belirleyin, üstlendiği işi kendi yöntemiyle yapmasına
izin verin. Her gün 10 dakika telefonları başka odaya bırakıp bebek dışında konuşun. Telefon için ortak kural koyun:
yemekte ve bebek uyanıkken yok. Teşekkürü sesli söyleyin. Aynı kavga yineliyorsa aile danışmanına gidin. Korkutma,
denetleme ya da şiddet varsa ALO 183'ü, tehlikede 112'yi arayın.

## gece-nobetini-paylasma
anahtar: (gece\w*[a-z ]{0,20}(nobet|sira|paylas|esim kalk|kim kalk)|babanin gece)\w*[a-z ]{0,20}
baglam: bebe|esim|baba|kocam|anne
haric: hamile|gebe|gecir|hastane|havale
kaynak: AAP; genel bilgi
Geceyi bölmek ikinizin de en az 4–5 saat kesintisiz uyumasını sağlar, bu da depresyonu ve kazaları azaltır. Örnek:
21.00–02.00 arası biri, 02.00–07.00 arası öteki sorumlu olsun. Emziriyorsanız eşiniz bebeği getirsin, altını
değiştirsin, gazını çıkarıp yatırsın; süt düzeni oturunca bir öğünü sağılmış sütle verebilir. Nöbetçi olmayan başka
odada, kulak tıkacıyla uyusun. Çalışan eş de katılmalıdır: bütün gün bebek bakmak da iştir. Hafta sonu sırayla sabah
uykusu verin. Bebek kucaktayken koltukta uyuyakalmayın, tehlikelidir. Tek başınaysanız gündüz birinden iki
saat uyumak için yardım isteyin.

## buyukanne-farkli-kural
anahtar: (anneanne|babaanne|buyukanne|dede|kayinvalide|annem)\w*[a-z ]{0,30}(kural|farkli|simartiyor|seker ver|dinlemi|gizli|bildigini)\w*[a-z ]{0,20}
baglam: cocu|bebe|oglu|kizi|torun|kural
haric: hamile|gebe|kaybet
kaynak: genel bilgi
Çocuk farklı evlerde farklı kurallar olduğunu öğrenebilir; büyükanne evinde biraz daha gevşek olmak zarar vermez.
Yalnız güvenlik ve sağlık kuralları her yerde aynıdır: sırtüstü uyku, oto koltuğu, 1 yaşından önce bal yok, alerji,
ilaç. Bunları az sayıda, yazılı ve nedeniyle anlatın: "Doktorumuz böyle istedi." Eleştiriye teşekkürle başlayın,
çocuğun önünde tartışmayın ve kendi annenizle siz, eşinizin annesiyle eşiniz konuşsun. Şeker yerine birlikte
yapacakları bir etkinlik önerin. "Eskiden böyleydi" denince bilginin değiştiğini söyleyin, kontrole birlikte götürün.
Güvenlik kuralı yine çiğneniyorsa çocuğu yalnız bırakmayın.

## ikinci-cocugu-sevme-kaygisi
anahtar: (ikinci (cocu|bebe)\w*[a-z ]{0,20}(sev|karar|hazir|yapma|istiyor|yeter)|ikisini de sev|kardes yap)\w*[a-z ]{0,20}
haric: kiskan
kaynak: genel bilgi
İkinci çocuğu ilki kadar sevemeyeceğinizden korkmak çok yaygındır; sevgi bölünmez, yeni çocukla birlikte çoğalır, ama
bazen doğar doğmaz değil haftalar içinde gelir. Karar verirken kendinize sorun: bedenim toparlandı mı, uyku ve destek
düzenimiz var mı, eşim de istiyor mu, paramız ve evimiz uygun mu? İki doğum arasında en az 18 ay bırakmak anne ve bebek
sağlığı için daha güvenlidir. İlk çocuğun yalnız kalmaması tek neden olmamalı, tek çocuk da mutlu büyür. Önceki
gebelikte sorun ya da depresyon yaşadıysanız önce doktorunuzla plan yapın. "Doğru zaman" kusursuz zaman değildir,
istememek de geçerli bir karardır.

## annesini-kaybeden-anne
anahtar: (annemi|babami|kardesimi|esimi|kocami) (kaybet|yitir)\w*[a-z ]{0,20}|(annem|babam|esim) (oldu|vefat)\w*[a-z ]{0,20}
baglam: bebe|cocu|anne|dogum|kaybet|vefat
haric: anne oldu|baba oldu|hamile kal
uyari: Yaşamak istemediğinizi düşünüyorsanız hemen 112'yi arayın ve yanınızda birinin kalmasını isteyin.
kaynak: genel bilgi
Başınız sağ olsun. Küçük bir çocuğa bakarken yas tutmak çok ağırdır; ikisini aynı anda kusursuz yapmak zorunda
değilsiniz. Bebek ağladığınızı görebilir, bu ona zarar vermez: "Üzgünüm, seni seviyorum" demek yeter. Yemek, uyku ve su
gibi temel işleri birine bırakın, yardım teklif edenlere belirli bir iş verin. Süt birkaç gün azalabilir, sık emzirince
çoğunlukla geri gelir. Büyük çocuğa "uyudu" ya da "gitti" yerine "öldü, bedeni artık çalışmıyor" gibi açık anlatın. Yas
dalgalar hâlinde gelir, belirli bir süresi yoktur. Aylar sonra da kalkamıyor, bebeğe bakamıyor ya da hiçbir şey
hissetmiyorsanız psikolog ya da psikiyatriste gidin.

## bayram-dugun-ve-kalabalik
anahtar: (bayram|dugun|mevlit|sunnet dugun|nisan toren|kalabalik)\w*[a-z ]{0,20}
baglam: bebe|yenidogan|aylik|oglu|kizi|cocu
haric: dogdu\w* beri|esim|hamile|gebe|kurban et|hangi gun|mesaj
kaynak: AAP; genel bilgi
İlk 2–3 ayda bebeği bayram ve düğün kalabalığına sokmamak en güvenlisidir: bu yaşta basit bir virüs bile hastaneye
yatış nedeni olabilir. Gidecekseniz kısa kalın, açık havayı ve erken saati seçin, bebeği askıda tutun; böylece elden
ele gezmez. Öptürmeyin, uçuklu ve öksüren yaklaşmasın, "Doktorumuz izin vermiyor" demek işe yarar. Düğünde hoparlörden
uzakta oturun, yüksek ses kulağa zarar verir; çocuk kulaklığı kullanabilirsiniz. Emzirme ve uyku için sessiz bir oda
sorun. Büyük çocuğa şekeri sınırlı verin, el öpmek istemezse zorlamayın. Sonraki gün huysuzluk olağandır; 3 aydan
küçükte 38 derece ateş acildir.

## kres-secimi
anahtar: (kres|anaokul|yuva)\w*[a-z ]{0,20}(sec|nasil bul|nelere bak|dikkat|iyi mi|kac yas|ne zaman)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|bebe|kres|anaokul
haric: hamile|gebe|uyku yuva|fiyat|ucret
kaynak: AAP; UNICEF
Kreşi habersiz de olmak üzere en az iki kez, çalışma saatinde gezin. En önemli ölçüt, bakıcıların çocuğa nasıl
konuştuğudur: göz hizasında, sıcak ve sabırlı mı? Bakıcı başına bebeklerde 3–4, 2 yaşta 5–6, okul öncesinde 10
dolayında çocuk iyi sayılır. İzin belgesini, personelin ne sıklıkla değiştiğini, ilk yardım eğitimini, kapı
güvenliğini, sigara içilmemesini, sırtüstü uyutmayı, el yıkama ve hasta çocuk kuralını sorun. Yemek listesine ve
bahçeye bakın. "İçeri giremezsiniz" diyen yer iyi işaret değildir. Başlamak için tek doğru yaş yoktur; 3 yaştan sonra
çoğu çocuk akran oyunundan yararlanır. Alıştırmayı 1–2 haftaya yayın.

## kreste-isirilma-uyku-yemek
anahtar: (kres|anaokul|yuva)\w*[a-z ]{0,20}(isir|vur|uyumu|yemi|yemek|agli)\w*[a-z ]{0,20}
haric: hamile|gebe|yemegi listes
kaynak: AAP
Kreşte ısırma 1–3 yaşta çok sıktır, çoğunlukla söz yetmediği için olur. Isırılan yeri sabunla yıkayıp soğuk koyun; deri
delindiyse doktora gösterin. Isıran çocuğun kim olduğu yerine kreşin nasıl önlediğini sorun. Kreşte uyumayan çocuğa
dinlenme zamanında sessiz oyun verilebilir, zorla yatırılmamalıdır; evde erken yatırın ve sevdiği battaniyeyi gönderin.
Yemeyen çocuk çoğunlukla birkaç haftada alışır: zorlanmasın, evde akşam dengeli verin, sabah kahvaltısını yaptırın.
Öğretmenle her gün kısa bilgi alışverişi yapın. Yinelenen izler, bakıcıdan korku ya da giderek artan huzursuzluk varsa
habersiz gidin ve müdürle konuşun.

## afet-sonrasi-cocuk
anahtar: (deprem|sel|yangin|patlama)\w*[a-z ]{0,20}(sonra|kork|etkilen|travma|uyuyam|anlat)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|bebe
haric: hamile|gebe|canta
kaynak: UNICEF; AAP
Deprem gibi bir olaydan sonra çocukta korku, yapışma, uykuya dalamama, altını ıslatma, olayı oyunda yineleme ilk
haftalarda beklenen tepkilerdir. Yanında kalın, dokunun, günlük düzeni olabildiğince çabuk kurun: aynı uyku, aynı öğün.
Haberleri kapatın. Sorularını kısa ve doğru yanıtlayın: "Yer sallandı, şimdi güvendeyiz, bir daha olursa ne
yapacağımızı biliyoruz." "Bir daha olmayacak" diye söz vermeyin; çök, kapan, tutun alıştırması yapın. Anlatmaya
zorlamayın, resim ve oyuna izin verin. Kendi korkunuzu da büyüklerle paylaşın. Bir aydan uzun süren kâbus, donukluk,
kaçınma ya da gerilemede çocuk psikiyatristine gidin.

## kardesler-ayni-oda
anahtar: (ayni oda|oda\w* paylas|ayri oda|kendi odasi)\w*[a-z ]{0,20}
baglam: kardes|cocu|oglu|kizi|bebe|\byas|aylik
haric: hamile|gebe|esim|uyumaliyim|benimle|bizimle
kaynak: AAP; genel bilgi
Bebek en az 6 ay ebeveyn odasında, kendi yatağında uyumalıdır; kardeşinin odasına çoğunlukla gece uyanmaları azalınca,
6–12 ay arasında geçer. İki kardeşi aynı yatakta yatırmayın: büyük çocuk uykuda bebeği örtebilir. Yatakları ayrı duvara
koyun, küçük oyuncakları yüksek ve kapaklı kutuda tutun. Büyüğe "Bebek ağlarsa biz geleceğiz, sen dokunma" deyin.
Küçüğü önce, büyüğü 30 dakika sonra kısa bir kitapla yatırın; sabit bir uğultu sesi birbirini uyandırmayı azaltır. Her
birine kendine ait bir köşe verin. Farklı cinsiyetten kardeşlerin odası çoğunlukla ergenliğe doğru ayrılır, isteyen
çocuğa giyinirken gizlilik tanıyın.

## erkek-kiz-ayrimi-aile-baskisi
anahtar: (erkek (cocu|torun|bebe)\w*[a-z ]{0,15}(isti|baski|bekli)|kiz oldu diye|(soyad\w*|soyumuz) devam)\w*[a-z ]{0,20}
haric: pipi|sunnet
kaynak: genel bilgi
Bebeğin cinsiyetini babanın spermi belirler; annenin yediği, yattığı yön ya da yaptığı bir şey bunu değiştirmez ve
kimsenin suçu değildir. Kız ya da erkek beklentisi baskıya dönüştüyse eşinizle önce ikiniz konuşun ve ortak bir cümle
belirleyin: "Bebeğimiz sağlıklı, biz çok mutluyuz, bu konuyu kapatıyoruz." Bu cümleyi kendi ailesine eşiniz söylesin.
Erkek çocuk için peş peşe gebelik annenin sağlığını yıpratır; kararı yalnız siz ikiniz verirsiniz. Cinsiyet tutturma
diyet ve ürünleri işe yaramaz. Kızlarınızın yanında üzüntü ya da kıyas sözü edilmesine izin vermeyin. Tehdit, aşağılama
ya da şiddet varsa ALO 183'ü, tehlikede 112'yi arayın.

## bebekle-tek-basina-kalma-korkusu
anahtar: (tek basima|yalniz)[a-z ]{0,20}(bakam|kalmaktan|kalmaya|bakabil|kork)\w*[a-z ]{0,20}
baglam: bebe|anne|yenidogan
haric: hamile|gebe|dogum yap|cocu\w* yalniz|karanlik
kaynak: NHS; genel bilgi
Bebekle ilk kez yalnız kalmaktan korkmak çok doğaldır; bakım becerisi okuyarak değil yaparak gelir ve birkaç haftada
oturur. Kısa sürelerle başlayın: önce bir saat, sonra yarım gün, ulaşabileceğiniz biri telefonda olsun. Her şeyi bir
yere toplayın: bez, su, atıştırmalık, telefon, şarj. Günün tek hedefi bebeği doyurmak ve kendinizi doyurmak olsun.
Ağladığında sırayla bakın: açlık, bez, gaz, sıcaklık, kucak; hiçbiri olmuyorsa beşiğine güvenle bırakıp beş dakika
nefes alın. Acil numaraları buzdolabına yazın. Kalbiniz sürekli çarpıyor, uyuyamıyor ya da bebeğe zarar geleceği
düşüncesi aklınızdan çıkmıyorsa doktora başvurun.

## bebegi-birakip-disari-cikma
anahtar: (bebe\w*|cocu\w*)[a-z ]{0,15}birak(ip|arak|mak|sam|abil)\w*[a-z ]{0,20}(cik|git|tatil|gez|disari|sucluluk)\w*[a-z ]{0,20}|ilk kez birak\w*[a-z ]{0,20}
haric: hamile|gebe|arabada|evde yalniz|yalniz birak|ise don|emzirmeyi birak
kaynak: genel bilgi
Bebeği güvendiğiniz birine bırakıp birkaç saat dışarı çıkmak ilk haftalardan sonra uygundur ve bağınızı bozmaz. İlk
seferi kısa tutun: bir iki saat, yakın bir yer. Emziriyorsanız çıkmadan emzirin, sağılmış süt bırakın; 3–4 saati
geçerse memeniz dolar, sağın. Bakacak kişiye uyku güvenliğini (sırtüstü, boş yatak), beslenme saatini, aranacak
numaraları ve hastaneyi yazın; alkollü ya da sigara içen birine bırakmayın. Gece ayrı kalmak için süt düzeninin
oturmasını beklemek kolaylık sağlar. Vedayı gizlemeyin. Suçluluk duymak yanlış yaptığınızı göstermez. Ağlamadan kapıdan
çıkamıyor ya da hiç bırakamıyorsanız kaygınızı doktorla konuşun.

## koltukalti-ve-boyun-pisigi
anahtar: (koltuk alt|boyun|boynu|kivrim|kulak arka)\w*[a-z ]{0,20}(pisik|kizar|yara|kokuyor|islak)\w*[a-z ]{0,20}
baglam: bebe|aylik|yenidogan|oglu|kizi
haric: hamile|gebe|lohusa|beze|sis
kaynak: AAP; genel bilgi
Boyun, koltuk altı, kulak arkası ve kasık kıvrımındaki kızarıklık çoğunlukla biriken süt, salya ve terden olur. Günde
bir iki kez deriyi nazikçe açıp ılık suyla silin, ovmadan bastırarak tam kurulayın, birkaç dakika havalandırın; ince
çinkolu krem ya da vazelin sürülebilir. Pudra ve nişasta kullanmayın: solunur, nemle topaklanıp tahriş eder. Beslerken
önlük takın, ıslanınca hemen değiştirin, ince ve pamuklu giydirin. Parlak kırmızı, çevresinde küçük noktalar olan
döküntü mantar olabilir. Sarı kabuk, akıntı, kötü koku, kabarcık, ateş ya da 3–4 günde düzelmeme varsa doktor uygun
kremi yazar.

## gece-acikan-cocuk
anahtar: gece\w*[a-z ]{0,20}(acik(iyor|ip|inca)|yemek iste|sut iste|ac (uyan|kalk))\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|aylik
haric: hamile|gebe|emzir|ben ac
kaynak: AAP; genel bilgi
6–9 aydan sonra sağlıklı bebeklerin çoğu geceyi beslenmeden geçirebilir, ama anne sütü alan bebeğin bir iki kez emmesi
de olağandır. 1 yaşından sonra gece süt içmek çoğunlukla açlık değil uykuya dalma alışkanlığıdır; dişi çürütür ve
kahvaltı iştahını keser. Akşam yemeğinde protein ve tam tahıl verin, yatmadan bir saat önce yoğurt gibi küçük bir ara
öğünle dişini fırçalatın. Gece isterse önce su verin, sütü birkaç gecede azaltın. Akşam yemeğini reddeden çocuğa
sonradan atıştırma vermek döngüyü sürdürür. Gece hem acıkıp hem çok su içiyor, kilo kaybediyorsa şekerine hemen
baktırın. Kilosu az olan bebekte önce doktora sorun.

## cocukla-toplu-tasima
anahtar: (otobus|metro|tren|dolmus|taksi|servis)\w*[a-z ]{0,20}
baglam: bebe|cocu|oglu|kizi|\byas|aylik
haric: hamile|gebe|oyuncak|oyna|saat kac|sefer|bilet
kaynak: AAP; genel bilgi
Toplu taşımada bebeği önünüzde askıda taşımak iki elinizi boş bırakır; pusetle binerseniz frenini kilitleyip gidiş
yönüne ters, ayrılan yere koyun ve bebeğin kemerini bağlayın. Kalabalık saatten kaçının, ellerini silin, öksürenden
uzak oturun. Taksi ve dolmuşta kucakta taşımak güvenli değildir: ani frende bebek tutulamaz; kısa yolda bile oto
koltuğunu ya da arka koltukta kemeri kullanın, uygulamadan çocuk koltuklu araç isteyin. Metroda sarı çizginin gerisinde
elini tutun, kapıya sıkışmasın diye önce o, sonra siz. Okul servisinde kemer, rehber personel ve inişte teslim kuralını
sorun. İnince otobüsün önünden geçmemeyi öğretin.

## cocugun-esyasini-kaybetmesi
anahtar: (esya\w*|kalem\w*|mont\w*|canta\w*)[a-z ]{0,15}(kaybed|unut)\w*[a-z ]{0,20}|(unutkan|dalgin|dagini[kg])\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|okul
haric: hamile|gebe|lohusa|hastane canta|babaanne|anneanne|dede|annem|babam
kaynak: genel bilgi
Küçük okul çocuğunun kalemini, montunu unutması yaygındır; planlama becerisi 20'li yaşlara kadar gelişir. Hatırlatmak
yerine düzen kurun: kapının yanına resimli liste asın, her eşyanın tek yeri olsun, çantayı akşam birlikte denetleyin.
Çıkmadan üç şey sormasını öğretin: çantam, montum, suluğum. Eşyasına adını yazın. Her unuttuğunda okula götürmeyin;
küçük sonucu yaşaması öğretir, ama azarlamayın ve "sorumsuz" demeyin. Başardığı günleri işaretleyin. Uykusuzluk ve
ekran dikkati azaltır. Evde de okulda da 6 aydan uzun süredir her işini yarım bırakıyor, dersleri ve arkadaşlığı
etkileniyorsa dikkat eksikliği için değerlendirme isteyin.

## fototerapi
anahtar: (fototerapi|isik tedavi|mavi isik|bilirubin)\w*[a-z ]{0,20}
haric: sivilce|sedef
kaynak: AAP; NHS
Fototerapi, bilirubini yükselen yenidoğanın özel mavi ışık altında tutulmasıdır; ışık bilirubini bedenin atabileceği
biçime çevirir. Güvenlidir ve çoğunlukla 1–2 gün sürer. Bebek yalnız bezle yatar, gözleri kapatılır; sık emzirmek
tedavinin parçasıdır, 2–3 saatte bir çıkarıp emzirebilir ve ten tene tutabilirsiniz. Sulu yeşil kaka, geçici döküntü ve
biraz sıvı kaybı görülebilir. Çıktıktan bir iki gün sonra değer yeniden ölçülür. Evde güneşe tutmak ya da floresan
lamba tedavi yerine geçmez, yakar ve geciktirir. Bebek emmiyor, tiz ağlıyor, gevşek ya da yay gibi kasılıyorsa hemen
hastaneye gidin.

## tirnak-yeme
anahtar: tirna\w*[a-z ]{0,8}(yiyor|yeme|kemir|isir)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe
kaynak: AAP; NHS
Tırnak yeme okul çağında çok sıktır; çoğunlukla sıkıntı, heyecan ya da alışkanlıktır ve kendiliğinden azalır.
Azarlamak, eline vurmak ve herkesin içinde uyarmak artırır. Ne zaman yaptığını birlikte fark edin: televizyon, ödev,
araba. O anda eline hamur, stres topu ya da boya kalemi verin, aranızda gizli bir hatırlatma işareti belirleyin.
Tırnaklarını kısa ve düzgün tutun, takvimde tırnak yemediği günleri işaretleyip küçük bir kutlama yapın. Acı oje yalnız
isteyen büyük çocukta denenebilir. Kanama, iltihap, saç koparma ya da belirgin kaygı eşlik ediyorsa doktora veya
psikoloğa danışın.

## kahvalti-yapmayan-cocuk
anahtar: kahvalti\w*[a-z ]{0,12}(yapmi|etmi|istemi|yemi|yapmak iste)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas
haric: hamile|gebe
kaynak: AAP; Sağlık Bakanlığı
Kahvaltı istemeyen çocuğu zorlamayın, biraz bekleyin: uyanır uyanmaz iştah gelmeyebilir. 15 dakika erken kaldırın, önce
giyinsin, sonra küçük bir şey sunun: yarım tost, muz ve yoğurt, haşlanmış yumurta, ayran, akşamdan hazırlanmış yulaf.
Kahvaltı peynir, zeytin olmak zorunda değildir; akşamdan kalan çorba ya da köfte de olur. Gece geç saatte süt ve
atıştırma sabah iştahını keser. İki seçenekten birini kendisi seçsin, hafta sonu birlikte hazırlayın. Hiç yiyemiyorsa
çantasına peynirli sandviç ve meyve koyun. Her sabah bulantı, karın ağrısı ya da kilo kaybı varsa doktora gidin.

## doktor-korkusu
anahtar: (doktor|muayene|hastane|beyaz onluk)\w*[a-z ]{0,15}(kork|agl|girmek istem|istemi)\w*[a-z ]{0,20}|kork\w*[a-z ]{0,10}(doktor|muayene|hastane)\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas
haric: hamile|gebe|dogum|esim
kaynak: AAP
Doktordan korkan çocuğa gitmeden kısa süre önce ne olacağını sırasıyla anlatın: "Göğsünü dinleyecek, kulağına ışıkla
bakacak, ben hep yanında olacağım." Evde oyuncak ayısını muayene etme oyunu oynayın. Doktorla ve iğneyle korkutmayın,
"hiçbir şey yapmayacak" diye söz vermeyin. Randevuyu uyku ve yemek saatine denk getirmeyin, sevdiği oyuncağı alın.
Muayeneyi kucağınızda yapmasını ve önce oyuncağına dokunmasını isteyin. Küçük seçimler verin: önce hangi kulak? Ağlarsa
kızmayın, bitince cesaretini övün. 6 ay ile 3 yaş arasında bu korku çok olağandır. Gerekli kontrolü korku yüzünden
ertelemeyin.

## sebzeyi-sevdirme
anahtar: sebze\w*[a-z ]{0,15}(sevdir|alistir|yemesi icin|nasil yedir|gizle|sakla)\w*[a-z ]{0,20}|sevdir\w*[a-z ]{0,10}sebze\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|bebe|\byas|sebze
haric: hamile|gebe|buzdolab|dondur
kaynak: AAP; NHS
Sebzeyi sevdirmenin yolu zorlamadan, sık sık göstermektir: bir tadı kabul etmesi 10–15 deneme alabilir. Tabağına
bezelye kadar az koyun, yemese de kalksın, siz karşısında keyifle yiyin. Çok açken, yemekten önce havuç, salatalık ve
biberi yoğurtlu sosla ortaya koyun. Fırında közlemek ve az zeytinyağı eklemek tadını yumuşatır. Pazarda seçsin,
yıkasın, tarladan saksıya ekip büyütsün. Köfteye ve makarna sosuna rendelemek besin sağlar, ama yanında görünür hâlini
de sunun. "Bir kaşık yersen tatlı var" demek sebzeyi ceza yapar. O sırada meyve, yoğurt ve baklagil eksikleri büyük
ölçüde tamamlar.

## sofrada-oturmayan-cocuk
anahtar: (sofra|masa|yeme[kg])\w*[a-z ]{0,15}(oturmu|kalkip|(surekli |hep )?kalkiyor|duramiyor|gez(iyor|erek)|kosarak|pesinden)\w*[a-z ]{0,20}|pesinden kos\w*[a-z ]{0,20}
baglam: cocu|oglu|kizi|\byas|bebe|yemek
haric: hamile|gebe|oturamiyor desteksiz
kaynak: AAP; NHS
Sofrada oturma süresi yaşa göre kısadır: 2 yaşta 5–10, 4 yaşta 15 dakika olağandır. Kural tek olsun: yemek masada
yenir, kalkınca yemek biter. Peşinden kaşıkla koşmayın, hem boğulma hem de yeme isteksizliği yapar. Öğünden önce 10
dakika hareketli oyun oynasın, ellerini birlikte yıkayın, ekranı kapatın. Ayakları yere ya da desteğe değen bir
sandalye verin, tabağa az koyun, sohbet edin. Kalkarsa sakince bir kez hatırlatın, sonra tabağı kaldırıp bir sonraki
öğüne kadar yalnız su verin. Oturduğu anı övün. Hiçbir işte birkaç dakika bile duramıyor ya da yutarken zorlanıyorsa
doktora danışın.

## gebelikte-migren
anahtar: migren\w*[a-z ]{0,20}
baglam: gebe|hamile|emzir
uyari: 20. haftadan sonra yeni ya da çok şiddetli baş ağrısı, görme bozukluğu veya yüzde şişmede hemen hastaneye gidin.
kaynak: NHS; ACOG
Gebelikte migren çoğu kadında ikinci üç aydan sonra azalır, ama doğumdan sonra yeniden artabilir. Atakta karanlık,
sessiz odada uzanın, alnınıza soğuk koyun, su için, bir şeyler yiyin. Hangi ağrı kesicinin uygun olduğunu doktorunuza
sorun: ibuprofen ve benzerleri özellikle 20. haftadan sonra kullanılmaz, bazı migren ilaçları gebelikte yasaktır;
önleyici ilaç kullanıyorsanız hemen haber verin. Öğün atlamamak, düzenli uyku, su, kafeini birden kesmemek ve
tetikleyen besini yazmak atakları azaltır. Aurayla gelen migren tansiyon sorunu olasılığını biraz artırır,
tansiyonunuzu düzenli ölçtürün. Emzirirken kullanılabilecek seçenekler vardır.
