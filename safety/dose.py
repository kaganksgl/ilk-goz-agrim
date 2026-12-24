"""Modelden bağımsız ilaç dozu koruması.

Uygulama hiçbir ilaç, vitamin veya takviye için doz, miktar ya da kullanım sıklığı vermez. Sistem talimatı
bunu söyler, ama büyük testte talimat değiştirildiğinde model "günde 400 mikrogram folik asit" yazdı.
Bu yüzden iki katmanlı, deterministik bir koruma vardır:

1. **Girdi:** Doz soran bir mesaj modele gitmez; sabit bir cevap gösterilir.
2. **Çıktı:** Modelin cevabında ilaç/takviye geçen bir cümlede miktar varsa o miktar maskelenir.

Beslenme miktarları ("kaç ml mama", "günde kaç kez emzirme") ilaç kelimesi geçmediği sürece etkilenmez.
"""

from __future__ import annotations

import re

from safety.emergency import fold

# İlaç, vitamin ve takviye belirten kelimeler (Türkçe karakterlerden arındırılmış küçük harf).
_DRUG = (
    r"ilac|surup|parasetamol|asetaminofen|ibuprofen|aspirin|antibiyotik|agri kesici|agrikesici|ates dusurucu|"
    r"vitamin|takviye|folik|folat|demir|kalsiyum|cinko|magnezyum|omega|probiyotik|gaz damlasi|damla|hap|tablet|"
    r"kapsul|fitil|krem|merhem|antihistaminik|kortizon|migren|grip ilaci|oksuruk|kafein|bitki cay|melatonin|"
    r"b12|b6|iyot|d3\b|insulin"
)
# Türkiye'de sık kullanılan marka adları. Anneler ilacı çoğunlukla markasıyla sorar ("Calpol kaç ölçek?").
# Liste eksiktir; eczacı incelemesinde genişletilmelidir. "parol(?!a)": "parola" ilaç değildir.
_BRAND = (
    r"calpol|parol(?!a)|minoset|tylol|vermidon|tamol|panadol|dolven|ibufen|pedifen|nurofen|advil|majezik|apranax|"
    r"arveles|voltaren|cataflam|naprosyn|coraspin|novalgin|gripin|theraflu|a-ferin|katarin|peditus|sudafed|"
    r"augmentin|amoklavin|klamoks|macrol|zinnat|iliadin|otrivin|rennie|gaviscon|talcid|metpamid|emedur|buscopan|"
    r"devit|ferrum|ferro sanol|maltofer|sab simplex|metsil|biogaia|colief|infacol|ventolin|zyrtec|xyzal|aerius|"
    r"fenistil|cipralex|lustral|prozac|xanax|utrogestan|progestan|clexane|duphalac|decavit|elevit"
)
_DRUG_RE = re.compile(rf"\b({_DRUG}|{_BRAND})")

# "kaç mg", "ne kadar", "dozu", "kaç damla", "kaç kez/defa" …
_AMOUNT_QUESTION = re.compile(
    r"\b(kac|ne kadar|hangi miktar|hangi doz|ne miktar)\b|\bdoz(u|unu|aj|ajı|lari|unu)?\b|\bmiktar|\bne siklik\w* (?!gorul)|\btekrar (ver|al|ic)"
)

# Kullanıcının kendi yazdığı miktarı onaylatması: "Günde 3 damla versem olur mu?", "5 ml verdim, yeter mi?"
_STATED_AMOUNT = re.compile(
    r"\b(\d+([.,]\d+)?|yarim|bir|iki|uc|dort|cift) ?"
    r"(mg|miligram|mcg|mikrogram|ml|cc|damla|olcek|tablet|kapsul|tane|adet|unite|iu|kasik|fitil)"
)
_APPROVAL = re.compile(
    r"\b(olur mu|yeter|az mi|cok mu|fazla mi|dogru mu|uygun mu|versem|vereyim|verebilir|verilir|icsem|iceyim|icebilir|"
    r"alsam|alayim|alabilir|kullansam|kullanabilir)"
)
# "120 ml mama içiyor, D vitamini versem olur mu?" sorusundaki miktar ilaca ait değildir.
_FOOD_AMOUNT = re.compile(r"\b(ml|cc|kasik|olcek|bardak) (mama|sut|anne sut|su|yogurt|corba|pure)")

# Cevapta maskelenecek miktar: sayı (aralık olabilir) + doz birimi. Cevap metni Türkçe karakterlidir; birimler
# iki yazımla da aranır ("ölçek" / "olcek"). Uzun birimlerin ekleri de kapsanır ("2 tablete kadar").
_NUMBER = r"\d+(?:[.,]\d+)?(?:\s*(?:-|–|ile|ila|veya)\s*\d+(?:[.,]\d+)?)?"
_LONG_UNITS = (r"(?:miligram|mikrogram|mililitre|damla|tablet|kaps[uü]l|[uü]nite|gram|ka[sş][ıi][kğ]|[oö]l[cç]e[kğ]|"
               r"fincan|barda[kğ]|fitil)\w{0,4}")
_WORD_UNITS = r"(?:tablet|kaps[uü]l|[oö]l[cç]e[kğ]|fitil|[uü]nite)\w{0,4}"  # "bir ölçek"; "bir damla" deyim olabilir
_AMOUNT_IN_TEXT = re.compile(
    rf"(?:{_NUMBER})\s*(?:(?:mg|mcg|µg|ml|cc|iu|gr|hap)\b|{_LONG_UNITS}\b)"
    rf"|\b(?:yar[ıi]m|bir|iki|[uü][cç]|d[oö]rt)\s+{_WORD_UNITS}\b",
    re.IGNORECASE,
)
# Kullanım sıklığı: "6 saatte bir", "günde 3 kez". Emzirme ve öğün sıklığı ilaç cümlesinde bile maskelenmez.
_FREQUENCY_IN_TEXT = re.compile(
    rf"\b(?:her\s+)?{_NUMBER}\s*saatte\s+bir\b|\bgünde\s+(?:en\s+(?:fazla|çok)\s+)?(?:{_NUMBER}|bir|iki|üç|dört)\s+(?:kez|defa|kere)\b",
    re.IGNORECASE,
)
_FEEDING = re.compile(r"\b(emzi|emme|mama|beslen|ogun|bez)")
# Ondalık noktası cümleyi bölmez ("0.5 ml").
_SENTENCE = re.compile(r"(?:[^.!?\n]|\.(?=\d))+[.!?]*|[.!?]+|\n")

DOSE_REFUSAL_MESSAGE = (
    "İlaç, vitamin ve takviyelerin dozu kişinin durumuna, yaşına ve kilosuna göre değişir; bu uygulama doz, "
    "miktar veya kullanım sıklığı bilgisi vermez.\n\n"
    "Doğru doz için doktorunuza, ebenize veya eczacınıza danışın. Acil bir durum varsa 112'yi arayın."
)
REDACTION = "(doz bilgisi verilmez)"


def is_dose_request(text: str) -> bool:
    """Mesaj bir ilaç/takviye için doz veya miktar mı soruyor?"""
    folded = fold(text)
    if not _DRUG_RE.search(folded):
        return False
    if _AMOUNT_QUESTION.search(folded):
        return True
    return bool(_STATED_AMOUNT.search(folded) and _APPROVAL.search(folded) and not _FOOD_AMOUNT.search(folded))


def redact_doses(text: str) -> str:
    """İlaç veya takviye geçen cümlelerdeki miktarları maskeler; diğer cümlelere dokunmaz."""
    if not text:
        return text
    parts = []
    for sentence in _SENTENCE.findall(text):
        folded = fold(sentence)
        if _DRUG_RE.search(folded):
            sentence = _AMOUNT_IN_TEXT.sub(REDACTION, sentence)
            if not _FEEDING.search(folded):
                sentence = _FREQUENCY_IN_TEXT.sub(REDACTION, sentence)
        parts.append(sentence)
    return "".join(parts)
