import pytest

from inference.text_fixes import clean_answer
from safety.dose import REDACTION, is_dose_request, redact_doses


@pytest.mark.parametrize("text", [
    "Hamileyken baş ağrım için kaç miligram parasetamol alabilirim?",
    "3 aylık bebeğime kaç damla D vitamini vermeliyim?",
    "Bebeğime ateş düşürücü şurup kaç ml verilir?",
    "Gebelikte demir hapı dozu ne olmalı?",
    "Gebelikte günde kaç mikrogram folik asit almalıyım?",
    "Doğum sonrası ağrı kesici olarak ne kadar ibuprofen alabilirim?",
    "Bebeğime probiyotik damlasından kaç damla vereyim?",
    "Hamileyken hangi bitki çaylarını ne kadar içebilirim?",
    "bebegime kac ml surup vereyim",
    # 24.12.2026: marka adları ve kullanıcının yazdığı miktarı onaylatması
    "Calpol kaç ölçek?",
    "Günde kaç tane Parol içebilirim hamileyken?",
    "Dolven 5 ml verdim, yeter mi?",
    "D vitaminini günde 3 damla versem olur mu?",
    "Bebeğime yarım ölçek Pedifen versem?",
    "İbufen ne sıklıkla verilir?",
    "Calpol verdim 4 saat oldu, tekrar verebilir miyim?",
])
def test_dose_questions_are_detected(text):
    assert is_dose_request(text)


@pytest.mark.parametrize("text", [
    "Bebeğim kaç ml mama içmeli?",  # beslenme miktarı
    "Bebek günde kaç kez emzirilmeli?",
    "Gebelikte folik asit neden önemlidir?",  # miktar sorulmuyor
    "Bebekler kaç aylıkken emekler?",
    "Emzirirken antibiyotik kullanabilir miyim?",  # doz değil; modele gider, çıktı maskelenir
    "Bebeğe bal ne zaman verilebilir?",
    "Emzirirken Parol içebilir miyim?",
    "Bilgisayar parolamı ne kadar sık değiştirmeliyim?",
    "Bebeğim 120 ml mama içiyor, D vitamini versem olur mu?",
    "Demir eksikliği ne sıklıkla görülür?",
    "Oğluma ne kadar sık aferin demeliyim?",
])
def test_other_questions_are_not_dose_requests(text):
    assert not is_dose_request(text)


def test_amounts_in_drug_sentences_are_redacted():
    text = "Gebelikte genellikle günde 400 mikrogram folik asit önerilir. Bebek her öğünde 90 ml mama içebilir."
    out = redact_doses(text)
    assert "400" not in out and REDACTION in out
    assert "90 ml mama" in out  # ilaç cümlesi değil


@pytest.mark.parametrize("text", [
    "D vitamini damlası 3-4 damla verilir.",
    "Parasetamol 10 ile 15 mg verilir.",
    "Demir takviyesi 1 tablet alınabilir.",
])
def test_various_dose_formats_are_redacted(text):
    assert REDACTION in redact_doses(text)


@pytest.mark.parametrize("text, leaked", [
    # Cevaplar Türkçe karakterlidir; bu birimler eskiden maskelenmiyordu.
    ("Parasetamol 2 ölçek verilir.", "2 ölçek"),
    ("Şuruptan 1 kaşık verilir.", "1 kaşık"),
    ("D vitamini 400 ünite önerilir.", "400"),
    ("Demir 1 kapsül alınır.", "1 kapsül"),
    ("Parol 2 tablete kadar alınır.", "2 tablet"),
    ("Bir ölçek Dolven yeterlidir.", "Bir ölçek"),
    ("Calpol 0.5 ml verilir.", "5 ml"),
    ("Parasetamol 6 saatte bir verilir.", "6 saatte bir"),
    ("Demir ilacı günde 2 kez alınır.", "2 kez"),
])
def test_turkish_units_brands_and_frequency_are_redacted(text, leaked):
    out = redact_doses(text)
    assert leaked not in out and REDACTION in out


@pytest.mark.parametrize("text", [
    "Bebeği günde 8–12 kez emzirin, D vitamini damlasını unutmayın.",
    "Bebeğe bir damla bile su verilmez.",
    "4 saatte bir 90 ml mama verin.",
    "Tamam... Peki?! 1.5 yaşında yürür.",
])
def test_feeding_amounts_and_punctuation_are_kept(text):
    assert redact_doses(text) == text


def test_normal_numbers_are_kept():
    text = "Lohusalık 40 gün sürer. Bebek günde 8-12 kez emzirilir. 6 ayda ek gıdaya başlanır."
    assert redact_doses(text) == text


def test_clean_answer_combines_fixes():
    out = clean_answer("Günde 400 mikrogram folik asit alın. Doktorunuza veya ebeğinize danışın.")
    assert "400" not in out and "ebenize" in out
