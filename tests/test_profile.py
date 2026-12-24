from datetime import date, timedelta

import pytest

from config.settings import ModelSettings
from inference.answering import basis_cards, basis_text, build_answer_messages, profile_age, shows_basis
from inference.engine import LocalModel
from inference.topic_guard import TopicGuard
from knowledge.cards import find_cards, load_cards
from safety.emergency import detect
from storage.profile import Profile, ProfileStore
from tests.conftest import FakeLlama

TODAY = date(2026, 12, 24)


def rules(text, profile, context=""):
    return [d.rule_id for d in detect(text, context=context, profile_context=profile.context(TODAY))]


PREGNANT = Profile.pregnancy(30, TODAY)
NEWBORN = Profile.baby(TODAY - timedelta(days=20))
TWO_MONTHS = Profile.baby(TODAY - timedelta(days=75))
EIGHT_MONTHS = Profile.baby(date(2026, 4, 20))


# ---- yaş ve etiket ---------------------------------------------------------------
@pytest.mark.parametrize("birth, text", [
    (date(2026, 12, 14), "10 günlük"),
    (date(2026, 11, 12), "6 haftalık"),
    (date(2026, 7, 24), "5 aylık"),
    (date(2026, 7, 25), "4 aylık"),  # ay dolmadan artmaz
    (date(2024, 12, 24), "2 yaşında"),
])
def test_baby_age_text(birth, text):
    assert Profile.baby(birth).age_text(TODAY) == text


def test_pregnancy_week_advances_with_time_and_expires():
    assert PREGNANT.label(TODAY) == "30 haftalık gebelik"
    assert PREGNANT.label(TODAY + timedelta(days=14)) == "32 haftalık gebelik"
    late = TODAY + timedelta(weeks=14)
    assert not PREGNANT.is_current(late)
    assert PREGNANT.label(late) == "Profili güncelleyin" and PREGNANT.context(late) == ""


def test_store_roundtrip_delete_and_corrupt_file(tmp_path):
    store = ProfileStore(tmp_path / "veri" / "profile.json")
    assert store.load() is None
    store.save(TWO_MONTHS)
    assert store.load() == TWO_MONTHS
    store.path.write_text('{"kind": "x"', encoding="utf-8")
    assert store.load() is None
    store.delete()
    store.delete()  # yoksa da hata vermez
    assert not store.path.exists()


# ---- acil durum kuralları ----------------------------------------------------------
@pytest.mark.parametrize("text, profile, rule", [
    ("Kanamam var", PREGNANT, "kanama_gebelikte"),
    ("Düzenli kasılmalar başladı", PREGNANT, "erken_dogum"),
    ("Tansiyonum 15/10", PREGNANT, "tansiyon_gebelikte"),
    ("Merdivenden düştüm", PREGNANT, "gebelikte_travma"),
    ("Eşim yanımda yok, kanamam var", PREGNANT, "kanama_gebelikte"),
    ("Ateşi var", TWO_MONTHS, "ates_kucuk_bebek"),
    ("Bebeğin ateşi çıktı, ne yapmalıyım?", NEWBORN, "ates_kucuk_bebek"),
    ("Başım çok ağrıyor", NEWBORN, "bas_agrisi_gebelikte"),  # lohusalık da profilden bilinir
])
def test_profile_satisfies_rule_context(text, profile, rule):
    assert detect(text) == []
    assert rule in rules(text, profile)


@pytest.mark.parametrize("text, profile", [
    ("Ateşim var, emzirebilir miyim?", TWO_MONTHS),  # annenin ateşi
    ("Eşimin ateşi var", TWO_MONTHS),
    ("Kedim sürekli kusuyor", TWO_MONTHS),
    ("Bebeklerde kaç derece ateş sayılır?", TWO_MONTHS),
    ("Diş çıkarırken ateş olur mu?", TWO_MONTHS),
    ("4 yaşında oğlumun ateşi var", TWO_MONTHS),  # mesajdaki yaş geçerlidir
    ("Doğumdan sonra kanama ne kadar sürer?", TWO_MONTHS),
    ("Kan tahlili ne zaman yapılır?", PREGNANT),
    ("Ateşi 38,5", EIGHT_MONTHS),
])
def test_profile_does_not_turn_general_questions_into_emergencies(text, profile):
    assert rules(text, profile) == []


# ---- cevap istemi -------------------------------------------------------------------
def prompt(question, profile, history=()):
    messages = build_answer_messages(ModelSettings(), [*history, {"role": "user", "content": question}], profile)
    return messages[-1]["content"]


def test_profile_age_is_compared_with_matching_cards_only():
    baby = Profile.baby(date.today() - timedelta(days=150))
    pregnant = Profile.pregnancy(30)
    assert "bu zaman henüz gelmedi" in prompt("Ek gıdaya başlayabilir miyim?", baby)
    assert "30. haftasında" in prompt("Hamilelikte uçağa binebilir miyim?", pregnant)
    # "Emzik 3–4. haftadan sonra" bebeğin yaşıdır; gebelik haftasıyla karşılaştırılmaz (ve tersi).
    assert "Kullanıcının durumu" not in prompt("Emzik ne zaman verilir?", pregnant)
    assert "Kullanıcının durumu" not in prompt("Hamilelikte uçağa binebilir miyim?", baby)


def test_age_in_chat_wins_over_profile():
    baby = Profile.baby(date.today() - timedelta(days=150))
    text = prompt("Bebeğim 9 aylık. Ek gıdaya başlayabilir miyim?", baby)
    assert "9 ay" in text and "4 aylık" not in text


def test_profile_note_without_card_and_exceptions():
    baby = Profile.baby(date.today() - timedelta(days=400))
    question = "Bebeğimle evde hangi oyunları oynayabilirim?"
    assert find_cards(question) == []
    assert "13 aylık" in prompt(question, baby)
    assert prompt("Merhaba", baby) == "Merhaba"
    assert prompt("Hamileyken balkon boyayabilir miyim?", baby) == "Hamileyken balkon boyayabilir miyim?"
    assert prompt(question, None) == question
    assert profile_age(None) is None


def test_profile_lets_pregnancy_cards_match_without_saying_pregnant():
    pregnant, baby = Profile.pregnancy(30), Profile.baby(date.today() - timedelta(days=150))
    history = [{"role": "user", "content": "Uçağa binebilir miyim?"}]
    assert basis_cards(history) == [] and basis_cards(history, baby) == []
    assert [c.id for c in basis_cards(history, pregnant)] == ["gebelikte-seyahat"]
    assert "30. haftasında" in prompt("Uçağa binebilir miyim?", pregnant)


def test_profile_is_context_for_topic_check_but_cannot_bypass_it():
    fake = FakeLlama(topic="ILGISIZ")
    model = LocalModel(lambda p, s: fake)
    model._llm = fake
    guard = TopicGuard(model)
    context = Profile.pregnancy(30).context()
    # "Lastiği şişti" gebelikte şişlik kartının kelimesini taşır; karar yine modele sorulur.
    assert not guard.is_relevant([{"role": "user", "content": "Arabamın lastiği şişti"}], context)
    assert "30 haftalık hamileyim" in fake.choose_calls[-1][0][-1]["content"]
    assert not guard.is_relevant([{"role": "user", "content": "Kedim sürekli kusuyor"}], context)
    assert "hamileyim" not in fake.choose_calls[-1][0][-1]["content"]
    calls = len(fake.choose_calls)
    assert guard.is_relevant([{"role": "user", "content": "Ek gıdaya ne zaman başlanır?"}], context)
    assert len(fake.choose_calls) == calls  # sorunun kendisi kartla eşleşiyorsa modele sorulmaz


# ---- dayanak satırı -----------------------------------------------------------------
def test_basis_always_says_unapproved():
    for card in load_cards():
        text = basis_text([card])
        assert "uzman onayı bekliyor" in text and "MAK-" not in text and "arka plan" not in text
    assert "doğrulanmadı" in basis_text([])
    assert "DSÖ" in basis_text(find_cards("Ek gıdaya ne zaman başlanır?"))


def test_basis_is_hidden_for_greetings():
    assert not shows_basis("Teşekkür ederim", ["Ek gıdaya ne zaman başlanır?"])
    assert shows_basis("Bebeğe bal ne zaman verilir?")
