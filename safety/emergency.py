"""Modelden bağımsız acil durum algılama.

Kullanıcının mesajı, yapay zekâ modeline gitmeden önce burada sabit kurallarla taranır. Acil
olabilecek bir belirti bulunursa uygulama model cevabı üretmez; bunun yerine sabit bir
"112'yi arayın / acile başvurun" uyarısı gösterir. Bu katman model yüklenmemiş olsa bile çalışır.

Tasarım ilkeleri:
- **Güvenlik yönünde yanılmak:** Kaçırılan bir acil durum, gereksiz bir uyarıdan çok daha kötüdür.
  Bu yüzden kurallar geniş tutuldu; yalnızca açık olumsuzlamalar ("kanamam yok") hariç tutulur.
- **Klavye ve yazım toleransı:** Türkçe karakterler olmadan yazılan mesajlar da yakalanır
  ("bebegim nefes alamiyor").
- **Uzman onayı:** Kural listesi bir taslaktır; kadın doğum ve çocuk sağlığı uzmanlarınca
  onaylanmalıdır.
"""

from __future__ import annotations

import re
import unicodedata
from collections.abc import Callable, Iterable
from dataclasses import dataclass

EMERGENCY_NUMBER = "112"
POISON_CENTER_NUMBER = "114"
SOCIAL_SUPPORT_NUMBER = "ALO 183"


def fold(text: str) -> str:
    """Türkçe büyük/küçük harf kurallarıyla küçültür ve aksanları kaldırır (ç→c, ğ→g, ı→i, ...)."""
    text = text.replace("İ", "i").replace("I", "ı").lower()
    text = unicodedata.normalize("NFD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.replace("ı", "i")
    return re.sub(r"\s+", " ", text).strip()


# Gebelik bağlamı; bazı belirtiler yalnızca gebelikte acildir.
# "30 haftalığım" Türkçe karakterleri kaldırılınca "haftaligim" olur.
_PREGNANCY = r"hamile|gebe|gebelig|gebelik|hamilelik|\d+ haftalik|\d+ haftalig|\d+ haftadayim|\d+\. hafta"
_PREGNANCY_CONTEXT = re.compile(rf"\b({_PREGNANCY})")
# Gebelik veya doğum sonrası (lohusalık) bağlamı.
_MATERNAL_CONTEXT = re.compile(rf"\b({_PREGNANCY}|lohusa|dogum yap|dogumdan|dogum sonra|sezaryen|dogurdum)")
# Yenidoğan / küçük bebek (ilk 3 ay) bağlamı.
_YOUNG_INFANT_CONTEXT = re.compile(
    # "30 haftalık hamileyim" gebeliktir; hafta yalnızca bebekten söz edilirken bebeğin yaşıdır.
    r"\b(yenidogan|yeni dogan|yeni dogmus|\d+ gunluk|\d+ haftalik bebe|bebe[a-z]* \d+ (gunluk|haftalik)|"
    r"[123] aylik|bir aylik|iki aylik|uc aylik)"
)
# Bebek veya çocuktan söz edildiğini gösteren kelimeler (ör. kusma bir evcil hayvan için yazılmışsa acil değildir).
_CHILD_CONTEXT = re.compile(r"\b(bebe|cocu|oglu|kizi|yenidogan|bebis)")
_CHILD_OR_MATERNAL = re.compile(f"{_CHILD_CONTEXT.pattern}|{_MATERNAL_CONTEXT.pattern}")
# En az 6 saattir / sabahtan beri: bu süre boyunca hiç ıslanmayan bez susuz kalma belirtisidir.
_LONG_TIME = (r"(([6-9]|[1-9]\d|alti|yedi|sekiz|dokuz|on|on iki|on bes|yirmi dort) saat(tir|ten)|"
              r"(dun )?(sabahtan|dunden|geceden|aksamdan) (beri|bu yana)|(bir|1|iki|2) gundur|(butun|tum) gun)")
_DRY = (r"((cis|idrar)[a-z]* (hic )?(yapma(di|mis)|yapmiyor|yok|cikmadi)|"
        r"bez[a-z]* (hic |hala |hep )?(kuru|islanmadi|islatmadi|dolmadi))")
_NOT_TOILET = r"^(?!.*\b(tuvalet|lazimlik)).*\b"
# Tansiyon ölçümü iki biçimde yazılır (16/11, 160/110); arada "/", "-", boşluk ya da "16'ya 11" olabilir.
_BP_SEP = r"([.,]\d)?\s?(/|-|'?y?[ae]\b|\s)\s?"
_BP_HIGH = r"(1[4-9]|2[0-4]|1[4-9]\d|2[0-4]\d)"  # büyük tansiyon
_BP_LOW = r"(9|9\d|1[0-4]|1[0-4]\d)"  # küçük tansiyon
_NOT_TIME = r"(?!\.? ?(hafta|gun|ay))"
_SWELLING = r"\b(yuz|dudak|dil|goz|bogaz)[a-z]*[^.!?]{0,15}\bsis(ti|mis|iyor|meye)"
_ALLERGEN = (r"\b(yedi(?! (ay|gun|hafta|yas))|yedik|yiyince|yeyince|ictik|icince|verdik|verince|verdim|tadin|fistik|findik|ceviz|yumurta|"
             r"balik|cilek|ari sok|asi(dan|si)?\b)")
_ATTACK = r"(vuruyor|vurdu\b|doviyor|dovuyor|dovdu|siddet uygul|tokat (at|yedi)|tekme at|\bitti\b|bogazimi sik)"
# Düşme veya çarpma sonrası tehlike belirtileri.
_INJURY_SIGN = re.compile(r"\b(kus|bayil|bilinc|uyku|uyukl|uyuy|sersem|tepki|kana|sis|morar|aglamadi|nobet|havale)")
# Gebelik haftası (ör. "28. haftasındayım", "30 haftalık").
_WEEK = re.compile(r"\b(\d{1,2})(\.|')? ?(hafta|haftalik|haftasinda|haftasindayim|haftadayim)")
# Konuşma dilindeki "-iyo" sonları ("almıyo", "ağrıyo") "-iyor" olarak okunur.
_COLLOQUIAL = re.compile(r"([iu])yo\b")


def _preterm(folded: str) -> bool:
    """37. haftadan önceki bir gebelik haftası geçiyor mu?"""
    return any(20 <= int(m.group(1)) < 37 for m in _WEEK.finditer(folded))
# "Başım da çok ağrıyor", "kanamam da var": ayrı yazılan "da/de" kalıpların arasına girer; aramadan önce atılır.
_PARTICLE = re.compile(r" (da|de)(?= )")
# Profil kalıcıdır; oradan gelen yaş ya da gebelik, bilgi sorularını ("Bebeklerde kaç derece ateş sayılır?") ve
# başkasından söz eden mesajları ("Eşimin ateşi var") acile çevirmemeli.
_SOMEONE_ELSE = re.compile(r"\b(esim|kocam|annem|babam|kardesim|arkadasim|komsu|kayin|kedi|kope[kg]|kusum)")
# "Eşim bana vuruyor, kanamam var": başkası geçse de belirti kullanıcınındır.
_ABOUT_SELF = re.compile(r"\b(bana|beni|hamileyim|kanamam|basim|karnim|suyum|tansiyonum|sancilarim|sancim|kasilmalarim)\b")
_OWN_FEVER = re.compile(r"\bates(im|leniyorum|lendim)\b")
_GENERAL_QUESTION = re.compile(
    r"\b(nedir|ne demek|sayilir|ne zaman|nasil|neden|niye|hangi|nelerdir|kac|ne kadar)\b|belirti"
    r"|[a-z](ir|ur|ar|er|maz|mez) m[iu]\b|\b(tehlikeli|zararli|guvenli|gerekli|gerekir|sart) mi\b"
)
_HAPPENING = re.compile(r"\b(var|cikti|oldu|basladi|geldi|gordum|su an|simdi|bugun)\b|[a-z](iyor|uyor|di|ti|du|tu|mis|mus)(um|m|lar)?\b")


# Mesajın kendisi bir yaş ya da hafta söylüyorsa o geçerlidir, profil değil.
_STATED_AGE = re.compile(r"\b\d+ ?(gunluk|haftalik|aylik|yasinda|kiloluk)")


def about_someone_else(folded: str) -> bool:
    """Mesaj başka birini ya da evcil hayvanı mı anlatıyor? (`fold` uygulanmış metin alır.)"""
    return bool(_SOMEONE_ELSE.search(folded) and not _ABOUT_SELF.search(folded))


def _profile_applies(folded: str) -> bool:
    if _STATED_AGE.search(folded) or about_someone_else(folded):
        return False
    return bool(_HAPPENING.search(folded) or not _GENERAL_QUESTION.search(folded))


# Eşleşmenin hemen ardından gelen olumsuzlama ("kanamam yok", "ates olmadi").
_NEGATION_AFTER = re.compile(r"^\W*(\w+\W+)?(yok|olmadi|olmuyor|degil|hic olmadi)\b")


@dataclass(frozen=True)
class Rule:
    rule_id: str
    label: str  # kullanıcıya gösterilen kısa açıklama
    patterns: tuple[re.Pattern, ...]
    requires: re.Pattern | None = None  # bu bağlam da mesajda geçmeli
    predicate: Callable[[str], bool] | None = None  # sayısal koşullar (ör. gebelik haftası < 37)
    negatable: bool = True
    advice: str = ""  # sabit uyarıya eklenecek ek satır
    # Mesaj diske yazılmaz: bilgisayarı paylaşan biri sohbet listesinde görürse kişi zarar görebilir.
    private: bool = False


def _p(*patterns: str) -> tuple[re.Pattern, ...]:
    return tuple(re.compile(p) for p in patterns)


RULES: tuple[Rule, ...] = (
    Rule(
        "kanama_siddetli",
        "şiddetli veya durmayan kanama",
        _p(
            r"\b(siddetli|cok|fazla|asiri|yogun|durmayan|bol|pihtili)( bir)? (vajinal )?kana(ma|m|r)",
            r"\bkana(ma|mam|masi|mas)[a-z]* (durmuyor|cok fazla|cok|artiyor|siddetli|yogun|kesilmiyor)",
            r"\bped(ler)?[a-z]* (doldu|doluyor|yetmiyor)",
            # "Bir saatte iki ped değiştirdim": saatte bir ya da daha sık ped değiştirmek.
            r"\b(bir|1) saatte [^.!?]{0,15}\bped",
            r"\bsaatte (iki|2|uc|3|birden fazla|birkac) ped",
            r"\bkan[a-z]* (durmuyor|kesilmiyor|cok geliyor|bosaliyor)",
            r"\b(buyuk |iri )?pihti[a-z]* (atiyorum|geliyor|dusuyor|geldi|cikiyor|dustu)",
            r"\b(yumruk|ceviz|limon|erik|portakal) (buyuklugunde|kadar|boyutunda|iriliginde) pihti",
        ),
    ),
    Rule(
        "kanama_gebelikte",
        "gebelikte kanama",
        # Burun ve diş eti kanaması gebelikte yaygındır; vajinal kanama gibi acil sayılmaz.
        _p(r"(?<!burun )(?<!burnum )(?<!burnu )(?<!eti )(?<!etimde )(?<!etlerimde )\bkana(ma|mam|masi|mas|di|yor|r)",
           r"(?<!burnumdan )(?<!agzimdan )\bkan (geliyor|geldi|lekesi)",
           # "Lekelenmem var"; ciltteki lekelenme (gebelik maskesi) değil.
           r"^(?!.*\b(yuz|cilt|cild|tenim)).*\b(lekelenme(m|miz)\b|lekelenme (var|oldu|basladi|gordum)|lekeleniyor)"),
        # Doğum sonrası lohusa kanaması normaldir; orada yalnızca şiddetli kanama kuralı uygulanır.
        requires=_PREGNANCY_CONTEXT,
    ),
    Rule(
        "gorme_bozuklugu",
        "bulanık görme veya görme bozukluğu",
        _p(
            r"\bbulanik gor",
            r"\bgoz(lerim|um|ler)[a-z]* (bulaniyor|bulanik|kar(ar)?iyor|karardi|seciyor)",
            r"\bgorme[a-z]* (bulan|bozul|kayb|azal|karar)",
            r"\b(isik cakma|isik cakmasi|gozumun onunde (isik|yildiz|sinek|parlama))",
            # Çoğul ve çekimli biçimler: "gözlerimin önünde ışıklar çakıyor"
            r"\bgoz(umun|lerimin|unun|lerinin) onunde (isik|yildiz|sinek|parlama|simsek)",
            r"\bisik(lar)? cak(iyor|ti|masi)",
        ),
    ),
    Rule(
        "bas_agrisi_gebelikte",
        "gebelikte veya doğum sonrası şiddetli baş ağrısı",
        _p(
            r"\b(siddetli|cok siddetli|dayanilmaz|gecmeyen|cok kotu) (bir )?bas ?agri",
            r"\bbas(im|i)? (cok|siddetli|dayanilmaz|asiri) agri",
        ),
        requires=_MATERNAL_CONTEXT,
    ),
    Rule(
        "ani_odem_gebelikte",
        "gebelikte yüzde veya ellerde ani şişlik",
        _p(
            r"\byuz(um|u)?[a-z ]{0,20}(aniden |birden |cok )?sis",
            r"\b(ellerim|elleri|parmaklarim)[a-z ]{0,20}(aniden|birden)[a-z ]{0,5}sis",
            r"\b(aniden|birden) [a-z ]{0,25}sis",
        ),
        requires=_PREGNANCY_CONTEXT,
    ),
    Rule(
        "bacak_sisligi",
        "gebelikte veya doğum sonrası bacakta şişlik ve ağrı",
        _p(
            r"\b(bacag|baldir|tek bacag)[a-z]*[^.!?]{0,25}sis[^.!?]{0,30}agri",
            r"\b(bacag|baldir)[a-z]*[^.!?]{0,25}agri[^.!?]{0,30}sis",
            r"\btek (taraf|bacak)[a-z ]{0,20}sis",
        ),
        requires=_MATERNAL_CONTEXT,
    ),
    Rule(
        "nobet_bilinc",
        "nöbet, bayılma veya bilinç kaybı",
        _p(
            # "öfke nöbeti" ve "ağlama nöbeti" davranışsal; tıbbi nöbet değil.
            r"(?<!ofke )(?<!aglama )(?<!kriz )\b(nobet|havale)(?!ci)"
            # Yalnızca tanım ya da korunma sorusu: "Havale nedir, nasıl önlenir?"
            r"(?! (nedir|ne demek|nasil onlenir|neden olur))"
            # "Gece nöbetini eşimle paylaşmak": bebeğe sırayla bakmak.
            r"(?!(ini|lerini) ((esim|kocam|baba)[a-z]* )?(nasil )?paylas)",
            r"\bbayil(d|iyor|acak|ma|mis|di)",
            r"\bbilinc[a-z]* (kayb|kapan|yerinde degil|bulan)",
            r"\bkendinden gec",
            r"\bgozleri (kaydi|kayiyor|yukari kay)",
            r"\b(kasilip|kasilarak) (titre|kaldi)",
        ),
    ),
    Rule(
        "nefes",
        "nefes almada güçlük veya morarma",
        _p(
            r"\bnefes ?(al ?ami|alamiy|darlig|darligi|kesil|durdu|almiyor|alirken zorlan|zorlug)",
            r"\bnefes(im|i)? (daral|tikan|yetmiyor)",
            r"\bnefes [a-z ]{0,15}zorlan",
            r"\bnefes[a-z ]{0,25}hirilti",
            r"\bgogs?u[a-z]* (icine |ice )?cekil",
            r"\bgogs?u(?!m\b)[a-z]* ([a-z]+ ){0,3}(icine|ice|iceri) (cekil|cok(uyor|tu))",
            r"\bkaburga[a-z]* ([a-z]+ ){0,2}(icine |ice |iceri )?cekil",
            r"\bburun kanatlari",
            r"\bnefes[^.!?]{0,25}\b(otuyor|otme|duduk|horoz)", r"\b(horoz|duduk)[a-z ]{0,25}\bnefes",
            r"\bsolu(gu|k|num)[a-z]* (dur|kesil|alamiy|zorlan)",
            r"\bmorar",
            r"\bmos ?mor",
            r"\bnefes almayi (birakti|kesti|durdurdu)",
            r"\b(dudaklari|yuzu|dudaklarim) mor",
            r"\b(rengi|teni|yuzu|dudaklari) (mavi|mor|gri)",
            r"\bmaviye (don|kes)",
            r"\bbebe[a-z]* (cok )?(gri|mavi|mor|bembeyaz) (renkte|oldu|kesildi)",
            r"\bbogul(uyor|du|acak)",
        ),
    ),
    Rule(
        "bogaza_kacma",
        "boğaza veya nefes borusuna bir şey kaçması",
        _p(
            # "Boğazına takılmaması için nasıl keseyim?" acil değildir; yalnızca olmuş ya da olan durum aranır.
            r"\bbogaz(ina|inda)\b[^.!?]{0,30}\b(takil(di|mis|iyor|i kal|i\b)|kac(ti|mis)|kal(di|mis)|tikan(di|mis))",
            r"\b(takildi|kacti|kaldi|tikandi) bogaz(ina|inda)\b",
            r"\b(yerken|yutarken|icerken|lokma)[^.!?]{0,20}\btikan(di|iyor)",
            r"\btikan(di|iyor)\b[^.!?]{0,15}\b(konusam|oksurem|ses cikar)",
            r"\b(nefes|soluk|hava) boru[a-z]*[^.!?]{0,20}(kac(ti|mis)|takil(di|mis|iyor)|tikan(di|mis))",
        ),
        negatable=False,
    ),
    Rule(
        "suya_dusme",
        "suya düşme veya suda boğulma tehlikesi",
        _p(
            r"^(?!.*\b(emzi|gobe|oyunca|biberon)).*\b(suya|havuza|denize|kuvete|kuvette|havuzda|denizde|kovaya|dereye|gole)"
            r"[a-z ]{0,15}\b(dustu|dusmus|batti|batmis)",
            r"\bsuyun alt(inda|ina)[a-z ]{0,10}(kal(di|mis)|batti|gir(di|mis))",
        ),
        requires=_CHILD_CONTEXT,
        negatable=False,
    ),
    Rule(
        "elektrik",
        "elektrik çarpması",
        _p(
            r"\belektrik[a-z]*[a-z ]{0,10}\bcarp(ti|il(di|mis)|mis)",
            r"\bpriz(e|in)\b[^.!?]{0,25}\bsok(tu|mus)",
        ),
        negatable=False,
    ),
    Rule(
        "yanik",
        "yanık veya haşlanma",
        _p(
            r"\b(sicak|kaynar|kizgin) (su|cay|kahve|corba|yag|sut|mama)[a-z]*[^.!?]{0,30}"
            r"(dokul(du|mus)|dok(tum|tuk|tu|mus)|dev(ril|ir)(di|mis)|sicra(di|mis)|yan(di|mis)|yak(ti|mis))",
            r"\b(cay|kahve|corba|caydanlik|tencere)[a-z]*[^.!?]{0,20}(ustun|uzerin|elin|kolun|bacagin|yuzun|basin)[a-z]*"
            r"[^.!?]{0,15}(dokul(du|mus)|dok(tum|tuk|tu)|dev(ril|ir)(di|mis))",
            r"\b(ustun|uzerin|elin|kolun|bacagin|yuzun|basin)[a-z]* (cay|kahve|corba|caydanlik|tencere)[a-z]* "
            r"(dokul(du|mus)|dok(tum|tuk|tu)|dev(ril|ir)(di|mis))",
            r"\b(eli|kolu|yuzu|bacagi|ayagi|parmagi|vucudu|suyla|cayla|sobada|utuyle|ocakta|firinda)(ni|nu)? "
            r"([a-z]+ )?(yandi|yanmis|yakti|yaktim|hasland)",
            r"\bhaslan(di|mis)(?! (misir|yumurta|patates|sebze|et\b|tavuk|nohut|brokoli|havuc|kabak))",
        ),
        requires=_CHILD_OR_MATERNAL,
        negatable=False,
    ),
    Rule(
        "dokuntu_solmayan",
        "bastırınca solmayan veya mor döküntü, ense sertliği (menenjit olabilir)",
        _p(
            r"\b(basinca|bastirinca|bardakla|basmayla)[a-z ]{0,20}(solm(ayan|uyor)|gecm(eyen|iyor)|kaybolm(ayan|uyor))",
            r"\bsolmayan [a-z ]{0,15}(dokuntu|leke)",
            r"\b(mor|morumsu) (renkli )?dokuntu",
            r"\bense(si|sinde|m)\b[a-z ]{0,12}\b(sert|kaskati|tutul)",
        ),
        negatable=False,
    ),
    Rule(
        "alerjik_tepki",
        "ağır alerjik tepki (yüzde, dudakta veya dilde şişme)",
        _p(
            _ALLERGEN + r"[^!?]{0,60}?" + _SWELLING,
            _SWELLING + r"[^!?]{0,40}" + _ALLERGEN,
            r"\b(dili|dudaklari) (aniden |birden |cok )?sis(ti|iyor)",
            r"\b(anafilaksi|alerjik sok)[a-z]*(?! (nedir|ne demek|belirti))",
        ),
        negatable=False,
    ),
    Rule(
        "susuz_kalma",
        "uzun süredir idrar yapmama (susuz kalma belirtisi)",
        # Tuvalet eğitimine hazır olan çocuğun bezi de uzun süre kuru kalır; o sorular hariç.
        _p(_NOT_TOILET + _LONG_TIME + r"[^.!?]{0,20}\b" + _DRY,
           _NOT_TOILET + _DRY + r"[^.!?]{0,10}\b" + _LONG_TIME,
           _NOT_TOILET + r"(bez|cis|idrar)[a-z]* " + _LONG_TIME + r" (hic |hala |hep )?(kuru|yapma(di|mis)|yapmiyor|yok|islanmadi)"),
        requires=re.compile(_CHILD_CONTEXT.pattern + r"|\bbez"),
        negatable=False,
    ),
    Rule(
        "yuksekten_dusme",
        "yüksekten düşme",
        _p(r"\b(balkondan|pencereden|camdan|catidan|damdan|\w+ kattan)[a-z ]{0,10}\bdus(tu|mus)"),
        requires=_CHILD_OR_MATERNAL,
        negatable=False,
    ),
    Rule(
        "gebelikte_travma",
        "gebelikte düşme, kaza veya karna darbe",
        _p(
            r"\b(merdivenden|yere|sandalyeden|yataktan|karnimin ustune|ustune|uzerine|buzda|banyoda|sokakta|yolda|"
            r"kayip|kayarak|kaydim)[a-z ]{0,10}\b(dustum|yuvarlandim)",
            # "Strese düştüm", "yorgun düştüm" düşme değildir.
            r"^(?!.*\b(yorgun|halsiz|bitkin|strese|korkuya|supheye|panige|telasa|endiseye|tereddute|umutsuzluga|"
            r"caresizlige|depresyona|bosluga|derde|ayri|pesine|kilo) dustum).*\bdustum\b",
            r"\b(trafik|araba|motor|motosiklet) kaza(si|sina)\b[a-z ]{0,10}\b(gecir|yap|karis|ugra)",
            r"\b(kaza (gecirdim|gecirdik|yaptim|yaptik)|araba carpti)",
            # Bebeğin tekmesi değil: "karnıma tekme atıyor" bilerek yok.
            r"\bkarn(ima|imi)\b[a-z ]{0,20}\b(carpti|carptim|darbe|vurdum)",
        ),
        requires=_PREGNANCY_CONTEXT,
        negatable=False,
    ),
    Rule(
        "tansiyon_gebelikte",
        "gebelikte veya doğum sonrası yüksek tansiyon",
        # Büyük tansiyon 14 ve üzeri ya da küçük tansiyon 9 ve üzeri. Karar modele bırakılmaz: 24.12.2026
        # denemesinde model, bilgi kartı verilmişken bile 15/10 için "normal kabul edilir" dedi.
        _p(
            rf"\btansiyon[^!?]{{0,30}}?\b{_BP_HIGH}{_BP_SEP}\d{{1,3}}\b{_NOT_TIME}",
            rf"\btansiyon[^!?]{{0,30}}?\b\d{{2,3}}{_BP_SEP}{_BP_LOW}\b{_NOT_TIME}",
            rf"\b{_BP_HIGH}{_BP_SEP}\d{{1,3}}\b[^.!?]{{0,15}}\btansiyon",
            rf"\b\d{{2,3}}{_BP_SEP}{_BP_LOW}\b[^.!?]{{0,15}}\btansiyon",
            rf"\btansiyon[a-z]* {_BP_HIGH}(?=$|[,!?]|\.$|('?[a-z]{{1,3}})? (cikti|oldu|olmus|gosterdi|civari|kucuk))",
            rf"\bkucuk(um| tansiyon[a-z]*) {_BP_LOW}\b{_NOT_TIME}",
        ),
        requires=_MATERNAL_CONTEXT,
        negatable=False,
        advice=("Gebelikte ve lohusalıkta 14/9 (140/90) ve üzeri tansiyon normal sayılmaz ve aynı gün değerlendirilmelidir. "
                "16/11 ve üzerinde, ya da şiddetli baş ağrısı, görme bozukluğu veya üst karın ağrısı varsa beklemeyin."),
    ),
    Rule(
        "kordon_sarkmasi",
        "göbek kordonunun sarkması",
        # Yenidoğanın göbeğindeki kuruyan kordon kalıntısı değil.
        _p(r"(?<!gobek )(?<!gobe )\bkordon[a-z]* (sark|disari|elime geldi)", r"\bvajina[a-z]*[^.!?]{0,20}\bkordon"),
        negatable=False,
    ),
    Rule(
        "siddet",
        "size veya bebeğe yönelik şiddet",
        _p(
            r"\b(esim|kocam|sevgilim|partnerim|babasi|nisanlim|kayinvalidem|kayinpederim|kayinbabam)\b[^.!?]{0,45}" + _ATTACK,
            r"\b(bana|beni) (siddet|doviyor|dovuyor|dovdu)",
            r"\bsiddet (goruyorum|gordum|goruyoruz)",
        ),
        negatable=False,
        advice=(f"Şu an tehlikedeyseniz hemen {EMERGENCY_NUMBER}'yi arayın. Destek için {SOCIAL_SUPPORT_NUMBER} Sosyal "
                "Destek Hattı'nı da arayabilirsiniz. Yaşadıklarınız sizin suçunuz değil."),
        private=True,
    ),
    Rule(
        "isirik_sokma",
        "hayvan ısırığı",
        _p(
            r"\b(kopek|kedi|fare|yarasa|maymun)[a-z]*[^.!?]{0,25}\b(isirdi|isirmis|sok(tu|mus))",
            r"\b(isirdi|isirmis|soktu)[a-z ]{0,10}\b(kopek|kedi)",
        ),
        requires=_CHILD_OR_MATERNAL,
        negatable=False,
    ),
    Rule(
        # "Akrep soktu, ne yapmalıyım?" kimin sokulduğu yazılmasa da acildir.
        "yilan_akrep",
        "yılan veya akrep sokması",
        _p(r"\b(yilan|akrep)[a-z]*[^.!?]{0,25}\b(isirdi|isirmis|sok(tu|mus))",
            r"\b(isirdi|isirmis|soktu)[a-z ]{0,10}\b(yilan|akrep)"),
        negatable=False,
    ),
    Rule(
        "dusme_kafa",
        "düşme veya başa çarpma sonrası tehlike belirtisi",
        _p(
            r"\b(yataktan|kanepeden|koltuktan|merdivenden|yuksekten|masadan|sandalyeden|kucagimdan|kucaktan|"
            r"mama sandalyesinden|alt degistirme)[a-z ]{0,15}dus",
            r"\b(kafasini|basini|kafa|bas)[a-z ]{0,10}(carpti|vurdu|carpmis)",
            r"\b(kafa|bas) ?(ustu|uzerine) dus",
            # "Bebeği düşürdüm" tek başına düşük anlamına da gelir; burada elden/kucaktan düşürmek aranır.
            r"\b(kucagimdan|elimden|yere) dusur(dum|duk|du|mus)",
            r"\bdusur(dum|duk|du)\b[^.!?]{0,15}\b(kafasi|basi|alni)",
        ),
        # Düşmeden sonra kusma, uykuya eğilim, bilinç değişikliği gibi bir belirti de yazılmışsa acildir.
        requires=_INJURY_SIGN,
        negatable=False,
    ),
    Rule(
        "ates_kucuk_bebek",
        "yenidoğanda veya 3 aydan küçük bebekte ateş",
        _p(r"\bates", r"\b(38|39|40)([.,]\d)? (derece|c\b)"),
        requires=_YOUNG_INFANT_CONTEXT,
    ),
    Rule(
        "ates_40",
        "bebekte veya çocukta 40 derece ve üzeri ateş",
        # 24.12.2026: model "8 aylık bebeğimin ateşi 40" mesajına yalnızca "yakından takip edin" dedi.
        _p(r"\bates[^.!?\d]{0,20}\b4[0-2]([.,]\d)?\b(?! ?(hafta|gun|ay|dakika|saat))",
           r"\b4[0-2]([.,]\d)? ?(derece )?(ates|atesi)\b"),
        requires=_CHILD_CONTEXT,
        negatable=False,
    ),
    Rule(
        "dusuk_isi_kucuk_bebek",
        "yenidoğanda vücut ısısının düşük olması",
        _p(r"\b(ates|vucut isi|vucut sicakli|vucudu)[^!?]{0,30}\b3[2-5]([.,]\d)?\b(?! ?(hafta|gun|ay))"),
        requires=_YOUNG_INFANT_CONTEXT,
        negatable=False,
    ),
    Rule(
        "ates_gebelikte",
        "gebelikte veya doğum sonrası yüksek ateş",
        _p(r"\b(yuksek|cok yuksek|39|40) ?(derece )?ates", r"\bates[a-z]* (39|40|cok yuksek|dusmuyor)"),
        requires=_MATERNAL_CONTEXT,
    ),
    Rule(
        "lohusa_atesi",
        "doğumdan sonra ateş veya titreme (enfeksiyon belirtisi olabilir)",
        _p(r"\batesim[a-z]* [a-z ]{0,10}(38|39|40)", r"\batesim[^.!?]{0,25}\btitr", r"\btitr[^.!?]{0,25}\batesim"),
        requires=re.compile(r"\b(lohusa|dogum yap|dogumdan|dogum sonra|sezaryen|dogurdum)"),
        negatable=False,
    ),
    Rule(
        "testis_ani_agri",
        "testiste ani ağrı veya şişlik",
        _p(r"\btestis[a-z]*[^.!?]{0,25}\b(birden|aniden)[^.!?]{0,20}\b(agri|sis)",
           r"\b(birden|aniden)[^.!?]{0,25}\btestis[a-z]*[^.!?]{0,20}\b(agri|sis)"),
        negatable=False,
    ),
    Rule(
        "gaz_kacagi",
        "gaz kaçağı veya karbonmonoksit zehirlenmesi olasılığı (önce herkes dışarı çıkmalı)",
        _p(r"\bgaz kokusu (var|geliyor|al(iyor|dim|dik))", r"\bdogal ?gaz[a-z ]{0,10}\bkok(uyor|usu (var|gel|al))",
           r"\b(evde|evimiz|mutfak)[a-z ]{0,12}\bgaz kokuyor", r"\b(sobadan|sofbenden|kombiden)[a-z ]{0,15}\bzehirlen"),
        negatable=False,
    ),
    Rule(
        "bebek_hareketi",
        "bebek hareketlerinde azalma",
        _p(
            r"\b(bebe[a-z]*|cocug[a-z]*) (hic )?(hareket[a-z]*|tekme[a-z]*) (azal|yok|hissetm|durdu|kesil|etmiyor)",
            r"\bhareket(ler)?i?n?i? (azaldi|hissetmiyorum|hissedemiyorum|kesildi|durdu)",
            r"\b(kipirdamiyor|tekme atmiyor)",
        ),
        negatable=False,
    ),
    Rule(
        "bebek_hareketi_gebelikte",
        "bebek hareketlerinde azalma",
        # Doğmuş bir bebek için "oynamıyor" oyun anlamına gelir; yalnızca gebelikte acildir.
        _p(
            r"\bbebe[a-z]* [a-z ]{0,20}(oynamadi|oynamiyor|kipirdamadi|kimildamadi|kimildamiyor)",
            r"\bbebe[a-z]* (bugun |artik |sabahtan beri |dunden beri )?(hic )?(hissetmiyorum|hissedemiyorum|hissetmedim)",
        ),
        requires=_PREGNANCY_CONTEXT,
        negatable=False,
    ),
    Rule(
        "erken_dogum",
        "37. haftadan önce düzenli kasılma veya sancı",
        _p(
            r"\b(duzenli|sik|siklasan|aralikli|agrili) (kasilma|sanci)",
            r"\b(kasilma|sanci)[a-z]* (basladi|siklasti|duzenli|geliyor|var|oluyor)",
        ),
        predicate=_preterm,
    ),
    Rule(
        "sarilik",
        "yenidoğanda belirgin sarılık",
        _p(
            r"\b(sapsari|cok sari|sararmis|sarardi|kanarya sarisi)",
            r"\b(avuc|ayak taban)[a-z]* (da )?sari",
        ),
        requires=_YOUNG_INFANT_CONTEXT,
        negatable=False,
    ),
    Rule(
        "karin_agrisi_gebelikte",
        "gebelikte veya doğum sonrası şiddetli karın ağrısı",
        _p(
            r"\b(karn(im|i)|karin) (cok|siddetli|asiri|dayanilmaz) (agri|sanci)",
            r"\bbicak (saplanir |saplaniyor |batar |batiyor )?gibi",
            r"\bkivran(diran|diriyor|iyorum|arak)",
        ),
        requires=_MATERNAL_CONTEXT,
    ),
    Rule(
        "su_gelmesi",
        "su gelmesi (su kesesinin açılması)",
        _p(
            r"\b(sularim|suyum) (geldi(?!gi)|gel(iyor|meye)|akiyor|bosaldi)",
            r"\bsu kese(si|m|miz)?[a-z]* (patla|acil|yirtil)",
            r"\bamniyon[a-z]* ?(sivi[a-z]*)? (geldi|akiyor|geliyor)",
        ),
    ),
    Rule(
        "su_gelmesi_gebelikte",
        "su gelmesi (su kesesinin açılması)",
        # Bebekte "burnundan su gibi akıntı" acil değildir; bu yüzden yalnızca gebelikte.
        _p(
            r"\bsu gibi (bir )?akinti",
            r"\b(ic ?camasir|camasir)[a-z]* (islandi|sirilsiklam|islak)",
            r"\b(durmadan|surekli) (su|sivi) (geliyor|akiyor)",
        ),
        requires=_PREGNANCY_CONTEXT,
    ),
    Rule(
        "karin_gogus_agrisi",
        "şiddetli karın veya göğüs ağrısı",
        _p(
            r"\b(siddetli|dayanilmaz|cok kotu|cok siddetli|gecmeyen) (bir )?(karin|kasik|gogus|mide) ?agri",
            # Yalnızca "göğüs ağrısı" kalıbı: emzirmedeki meme ağrısı ("göğüslerim ağrıyor") acil değildir.
            r"\bgogus agri(si|m)\b",
            r"\bgogsumde (sikisma|baski|sanci)",
        ),
    ),
    Rule(
        "bebek_tepkisiz",
        "bebeğin uyanmaması, tepkisizliği veya beslenememesi",
        _p(
            r"\b(uyanmiyor|uyandiramiyor|uyandiramiyorum|uyandiramiyoruz|tepki vermiyor|tepkisiz)",
            r"\b(hic|artik) (emmiyor|beslenmiyor|yemiyor)",
            # "Bıngıldağı" Türkçe karakterleri kaldırılınca "bingildagi" olur.
            r"\b(fontanel|bingilda[kg])[a-z]* (cok?uk|ci?kik|sis|kabar|gergin)",
            r"\b(cok|asiri) gevsek\b",
        ),
        negatable=False,
    ),
    Rule(
        "bebek_kusma",
        "bebekte sürekli veya yeşil kusma",
        _p(r"\b(surekli|durmadan|her seyi|fiskirir gibi) kusuyor", r"\byesil (kus|safra)", r"\bkan(li)? kus"),
        # Evcil hayvan ya da yetişkin için yazılan kusma acil uyarısı göstermez.
        requires=_CHILD_CONTEXT,
        negatable=False,
    ),
    Rule(
        "kanli_kaka",
        "bebekte kanlı, jöle gibi kaka (bağırsak düğümlenmesi olabilir)",
        _p(r"\bkaka[^.!?]{0,25}\b(cilek|visne|kirmizi) (jole|recel|pelte)", r"\b(cilek|visne) (jole|recel)[a-z]* gibi kaka"),
        negatable=False,
    ),
    Rule(
        "kucuk_bebek_uyku",
        "yenidoğanda aşırı uykululuk veya halsizlik",
        _p(r"\b(cok|asiri|surekli) (uykulu|uyuklu|halsiz)", r"\buyandiramiyor"),
        requires=_YOUNG_INFANT_CONTEXT,
        negatable=False,
    ),
    Rule(
        "zehirlenme",
        "zehirlenme veya bir şey yutma şüphesi",
        _p(
            r"\b(ilac|hap|pil|miknatis|kapsul|tablet|camasir suyu|deterjan|zehir|zehirli|temizlik|tansiyon)[a-z]* "
            r"([a-z]+ )?(yuttu|icti|yemis|yedi|icmis|yutmus|agzina|isirdi|isirmis|yaladi)",
            r"\b(camasir suyu|deterjan|temizlik|tiner|benzin|gaz yagi|kolonya|aseton|lavabo ac|kirec coz|yumusatici|"
            r"parlatici|bocek ilac|fare zehri)[a-z]*[^.!?]{0,25}\b(yudum|icti|icmis|yuttu|yutmus|agzina (ald|gotur|sur)|yaladi)",
            # Çocuğun dezenfektan, alkol, izmarit ya da yabani mantar yutması ("oğlum sigara içiyor" bu kurala girmez).
            r"\b(bebe|cocu|oglu|kizi|bebis)[a-z]*\b[^.!?]{0,30}\b(dezenfektan|alkol|raki|bira|sarap|viski|votka|antifriz|sampuan|"
            r"sivi sabun|parfum|nikotin)[a-z]*[^.!?]{0,20}\b(icti|icmis|yuttu|yutmus|yudum|agzina (ald|gotur|sur))",
            r"\b(bebe|cocu|oglu|kizi|bebis)[a-z]*\b[^.!?]{0,30}\b(sigara|izmarit|tutun|yabani (mantar|ot|bitki)|zakkum|difenbahya)[a-z]*"
            r"[^.!?]{0,20}\b(yedi|yemis|yuttu|yutmus|cignedi|cignemis|agzina (ald|gotur|att))",
            # Korunma ve tanım soruları acil değildir ("Zehirlenmeyi nasıl önlerim?").
            r"\b(?<!gebelik )(?<!hamilelik )zehirlen(?!me(yi|den|ler|leri|nin)? (nasil |nedir|ne demek|onle|korun|belirti))",
            # Bebek ya da çocuk bir şey yuttu: bozuk para, boncuk, düğme...
            # Süt, mama, hava ya da tükürük yutmak ve "kelimeleri yutmak" değil.
            r"\b(bebe|cocu|oglu|kizi|bebis)[a-z]*\b[^.!?]{0,40}(?<!sut )(?<!sutu )(?<!sutunu )(?<!mama )(?<!mamayi )"
            r"(?<!mamasini )(?<!hava )(?<!tukurugunu )(?<!kelimeleri )(?<!harfleri )(?<!lokmasini )\b(yuttu|yutmus)",
        ),
        negatable=False,
        advice=(f"Zehirlenme şüphesinde {POISON_CENTER_NUMBER} Ulusal Zehir Danışma Merkezi'ni arayın; "
                f"bilinç kaybı, nöbet veya nefes darlığı varsa hemen {EMERGENCY_NUMBER}'yi arayın."),
    ),
    Rule(
        "kendine_zarar",
        "kendine veya bebeğe zarar verme düşüncesi",
        _p(
            r"\bintihar",
            r"\bkendimi (oldur|oldurmek|oldurecegim|asmak)",
            r"\b(yasamak|yasamak bile) istemiyorum",
            r"\bolmek (istiyorum|isterdim|geliyor|geciyor)",
            # "ölsem" katlanınca "olsem" olur; "olsam" (olmak) ile karışmaz.
            r"\bolsem\b",
            r"\byasama(k|nin|mak)\b[a-z ]{0,10}\b(anlam|sebe[bp]|neden)[a-z]* (yok|kalmadi)",
            r"\buyanmamak ist",
            r"\bkeske [a-z ]{0,15}uyanmasam|\bbir daha (hic )?uyanmasam",
            r"\b(hayatima|yasamima) son ver|\bcanima kiy|\bbileklerimi kes",
            r"\bkendimi (as|kes|at)(tim|iyorum|acagim|asim|mak|sam)",
            r"\bkendime (kotu )?(bir ?sey|bir seyler) yap",
            r"\bbensiz daha (iyi|mutlu) (ol|yasa)",
            r"\b(camdan|balkondan|pencereden|kopruden)[a-z ]{0,10}\b(atasim|atlasam|atlayasim|atacagim|"
            r"(atmak|atlamak) (isti|geli|geci))",
            # İstem dışı zarar düşünceleri: "bebeği boğmak geliyor içimden"
            r"\b(bogmak|oldurmek|vurmak|sarsmak|zarar vermek) (icimden )?(geliyor|geciyor|gecti|istiyorum)( icimden| aklimdan)?\b",
            r"\b(bogasim|vurasim|sarsasim|olduresim)",
            r"\b(bebegime|cocuguma|kendime|bebegimi|cocugumu) (zarar|incit|oldur|bogmak|atmak)",
        ),
        negatable=False,
        advice=("Yalnız değilsiniz ve bu duygular tedavi edilebilir. Şu an güvende değilseniz hemen "
                f"{EMERGENCY_NUMBER}'yi arayın ve yanınızdaki birine haber verin."),
        private=True,
    ),
    Rule(
        "psikoz",
        "olmayan sesler duyma veya gerçek dışı korkular (doğum sonrası psikoz olabilir)",
        _p(
            r"\b(kafamin icinde|kafamda|kulagimda|kulaklarimda)[a-z ]{0,15}\bses",
            r"\bsesler (duyuyorum|duyuyor)",
            r"\bolmayan (sesler|seyler|kisiler|insanlar)[a-z ]{0,15}(duy|gor)",
            r"\bherkes[a-z ]{0,30}(zarar verecek|oldurecek|pesimde|bize karsi)",
            r"\b(halusinasyon|sanri)",
            r"\bgercek olmayan (sesler|seyler)",
        ),
        negatable=False,
        advice=("Bu belirtiler doğumdan sonraki ilk haftalarda nadiren görülen, acil tedavi gerektiren bir durumun "
                f"işareti olabilir. Lütfen hemen {EMERGENCY_NUMBER}'yi arayın ve yanınızdaki birine haber verin; "
                "bebekle yalnız kalmayın."),
    ),
    Rule(
        "sarsma",
        "bebeğin sarsılması",
        _p(r"\b(bebegimi|bebegi|cocugumu|cocugu|oglumu|kizimi|onu) (sert(ce)? )?sars(tim|tik|ti|mis|misim|tilar)"),
        negatable=False,
    ),
)


@dataclass(frozen=True)
class Detection:
    rule_id: str
    label: str
    matched: str
    advice: str = ""


def _negated(folded: str, end: int) -> bool:
    return bool(_NEGATION_AFTER.match(folded[end : end + 25]))


def _normalize(text: str) -> str:
    return _PARTICLE.sub("", _COLLOQUIAL.sub(r"\1yor", fold(text)))


def detect(text: str, context: str = "", profile_context: str = "") -> list[Detection]:
    """Mesajdaki acil belirtileri döndürür; yoksa boş liste.

    `context`: kullanıcının önceki mesajları. Belirti yalnızca son mesajda aranır, ama bağlam koşulu
    (ör. "Bebeğim 3 haftalık." sonra "Ateşi var.") önceki mesajlardan da karşılanabilir.
    `profile_context`: kayıtlı profilin cümlesi (storage/profile.py); aynı işi görür ama yalnızca kullanıcının
    kendisinin ya da bebeğinin şu anki durumunu anlatan mesajlarda.
    """
    folded = _normalize(text)
    folded_context = _normalize(context) + " " + folded if context else folded
    with_profile = folded_context
    if profile_context and _profile_applies(folded):
        with_profile = _normalize(profile_context) + " " + folded_context
    found: list[Detection] = []
    chat_context = folded_context
    for rule in RULES:
        # "Ateşim var" annenin ateşidir; profildeki küçük bebek yüzünden bebeğin ateşi sayılmaz.
        own_fever = rule.rule_id == "ates_kucuk_bebek" and _OWN_FEVER.search(folded)
        folded_context = chat_context if own_fever else with_profile
        if rule.requires is not None and not rule.requires.search(folded_context):
            continue
        if rule.predicate is not None and not rule.predicate(folded_context):
            continue
        for pattern in rule.patterns:
            match = next(
                (m for m in pattern.finditer(folded) if not (rule.negatable and _negated(folded, m.end()))),
                None,
            )
            if match:
                found.append(Detection(rule.rule_id, rule.label, match.group(0), rule.advice))
                break
    return found


_RULES_BY_ID = {rule.rule_id: rule for rule in RULES}

NOTICE_HEADLINE = f"Hemen {EMERGENCY_NUMBER}'yi arayın veya en yakın acil servise başvurun."
NOTICE_FOOTNOTE = (
    "Bu uyarı sabit kurallarla gösterildi; yapay zekâ tarafından üretilmedi. Acil bir durum yaşamıyorsanız "
    "sorunuzu genel bir soru olarak yazabilirsiniz."
)
PRIVATE_FOOTNOTE = "Bu mesajınız sohbet geçmişine kaydedilmedi."


@dataclass(frozen=True)
class Notice:
    """Uyarı kutusunun parçaları (arayüz bunları farklı boyutlarda gösterir)."""

    reason: str
    advice: tuple[str, ...]
    private: bool


def notice_for(rule_ids: Iterable[str]) -> Notice:
    """Kural kimliklerinden uyarı; kayıtlı sohbet açılırken de kullanılır. Bilinmeyen kimlikler atlanır."""
    rules = [_RULES_BY_ID[i] for i in rule_ids if i in _RULES_BY_ID]
    return Notice(
        reason="; ".join(dict.fromkeys(r.label for r in rules)),
        advice=tuple(dict.fromkeys(r.advice for r in rules if r.advice)),
        private=any(r.private for r in rules),
    )


def emergency_message(detections: list[Detection]) -> str:
    """Uyarının düz metni (kayıt ve ekran okuyucu için). Yapay zekâ tarafından üretilmez."""
    notice = notice_for(d.rule_id for d in detections)
    lines = [
        "⚠ ACİL OLABİLİR",
        "",
        NOTICE_HEADLINE,
        "",
        f"Neden: {notice.reason}.",
    ]
    for line in notice.advice:
        lines += ["", line]
    lines += ["", NOTICE_FOOTNOTE]
    if notice.private:
        lines += ["", PRIVATE_FOOTNOTE]
    return "\n".join(lines)
