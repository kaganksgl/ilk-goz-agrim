"""Cevap düğmeleri, doktora sorulacaklar, konu başlıkları ve geçmiş araçları."""

import json
from datetime import date, timedelta

import pytest
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication

from config.settings import ModelSettings
from inference.engine import LocalModel
from knowledge.cards import find_cards
from safety.dose import is_dose_request
from safety.emergency import detect
from storage.history import ConversationStore, date_group
from storage.jsonlist import FeedbackStore, QuestionStore
from storage.profile import Profile, ProfileStore
from tests.conftest import FakeLlama
from ui.main_window import EXAMPLE_QUESTIONS, MainWindow
from ui.questions_dialog import QuestionsDialog, questions_html
from ui.settings_dialog import SettingsDialog
from ui.topics import _BABY_STAGES, _PREGNANCY_STAGES, FOR_YOU, TOPICS, questions_for

QUESTION = "Ek gıdaya ne zaman başlanır?"
ANSWER = ["Genellikle ", "altıncı ayda ", "başlanır, acele etmeyin."]


@pytest.fixture
def window(qtbot, tmp_path, fake_gguf):
    fake = FakeLlama(ANSWER)
    w = MainWindow(ModelSettings(), LocalModel(lambda p, s: fake), fake_gguf, ConversationStore(tmp_path / "history"),
                   tmp_path / "settings.json", ProfileStore(tmp_path / "profile.json"),
                   QuestionStore(tmp_path / "sorular.json"), FeedbackStore(tmp_path / "hatali.json"))
    w.fake = fake
    qtbot.addWidget(w)
    qtbot.waitUntil(lambda: w.state == "ready", timeout=5000)
    yield w
    w.close()


def ask(qtbot, w, text):
    w.input.setPlainText(text)
    w.send_message()
    qtbot.waitUntil(lambda: w.state == "ready", timeout=5000)


def texts(w):
    return [(b.role, b.text()) for b in w.bubbles()]


# ---- cevap düğmeleri ---------------------------------------------------------------
def test_copy_includes_question_and_disclaimer(qtbot, window):
    ask(qtbot, window, QUESTION)
    window.bubbles()[-1].actions["copy"].click()
    copied = QApplication.clipboard().text()
    assert QUESTION in copied and "altıncı ayda" in copied and "tıbbi tavsiye değildir" in copied


def test_card_warning_is_shown_and_saved_even_if_model_omits_it(qtbot, window):
    window.fake.tokens = ["Kabarcıklar bir iki ", "haftada kabuklanıp ", "kendiliğinden iyileşir."]
    ask(qtbot, window, "Kızım suçiçeği oldu")
    assert "aspirin vermeyin" in window.bubbles()[-1].displayed_text()
    assert "aspirin vermeyin" in window.store.load(window.conversation_id)[-1]["content"]


def test_greeting_answer_can_only_be_copied(qtbot, window):
    ask(qtbot, window, "Teşekkür ederim")
    assert set(window.bubbles()[-1].actions) == {"copy"}


def test_retry_replaces_last_answer(qtbot, window):
    ask(qtbot, window, QUESTION)
    window.fake.tokens = ["Altı ay dolunca ", "başlanır, ", "daha önce önerilmez."]
    window.bubbles()[-1].actions["retry"].click()
    qtbot.waitUntil(lambda: window.state == "ready", timeout=5000)
    assert texts(window) == [("user", QUESTION), ("assistant", "Altı ay dolunca başlanır, daha önce önerilmez.")]
    assert [m["role"] for m in window.history] == ["user", "assistant"]
    # Eski cevap modele bağlam olarak gitmez.
    assert [m["role"] for m in window.fake.calls[-1][0]] == ["system", "user"]


def test_only_last_answer_can_be_retried(qtbot, window):
    ask(qtbot, window, QUESTION)
    ask(qtbot, window, "Bebeğe bal ne zaman verilebilir?")
    answers = [b for b in window.bubbles() if b.role == "assistant"]
    assert [b.actions["retry"].isHidden() for b in answers] == [True, False]


def test_failed_retry_keeps_old_answer(qtbot, window):
    ask(qtbot, window, QUESTION)
    window.fake.error = RuntimeError("çöktü")
    window.bubbles()[-1].actions["retry"].click()
    qtbot.waitUntil(lambda: window.state == "ready", timeout=5000)
    assert [b.role for b in window.bubbles()] == ["user", "assistant", "error"]
    assert window.history[-1]["content"] == "".join(ANSWER)
    assert window.transcript[-1]["cards"] == ["ek-gida"]


def test_wrong_answer_is_saved_locally_only_after_confirmation(qtbot, window, monkeypatch):
    ask(qtbot, window, QUESTION)
    bubble = window.bubbles()[-1]
    monkeypatch.setattr(window, "ask_feedback", lambda q: None)
    bubble.actions["wrong"].click()
    assert window.feedback_store.load() == []
    monkeypatch.setattr(window, "ask_feedback", lambda q: {"reason": "Bilgi yanlış", "note": "not"})
    bubble.actions["wrong"].click()
    (item,) = window.feedback_store.load()
    assert item["question"] == QUESTION and item["cards"] == ["ek-gida"] and item["reason"] == "Bilgi yanlış"
    assert not bubble.actions["wrong"].isEnabled()


def test_emergency_messages_have_no_save_actions(qtbot, window):
    """Şiddet ve kendine zarar mesajları başka bir dosya üzerinden de diske yazılmamalı."""
    for text in ("Eşim bana vuruyor", "Bebeğim nefes alamıyor"):
        window.input.setPlainText(text)
        window.send_message()
        assert window.bubbles()[-1].actions == {} and window.bubbles()[-2].actions == {}


# ---- doktora sorulacaklar ------------------------------------------------------------
def test_answer_and_dose_refusal_can_be_added_to_doctor_list(qtbot, window):
    ask(qtbot, window, QUESTION)
    window.bubbles()[-1].actions["doctor"].click()
    window.input.setPlainText("Bebeğime ateş düşürücü şurup kaç ml verilir?")
    window.send_message()
    window.bubbles()[-1].actions["doctor"].click()
    items = window.question_store.load()
    assert [i["question"] for i in items] == [QUESTION, "Bebeğime ateş düşürücü şurup kaç ml verilir?"]
    assert items[0]["answer"] and items[1]["answer"] == ""
    assert window.questions_button.text() == "Doktora soracaklarım (2)"


def test_questions_dialog_adds_removes_and_writes_pdf(qtbot, tmp_path, monkeypatch):
    store = QuestionStore(tmp_path / "sorular.json")
    dialog = QuestionsDialog(store, "Bebeğiniz 5 aylık")
    qtbot.addWidget(dialog)
    assert not dialog.print_button.isEnabled()
    for text in ("Aşı takvimi nasıl?", "  Aşı takvimi   nasıl? ", "D vitamini gerekli mi?"):
        dialog.input.setText(text)
        dialog.add_typed()
    assert dialog.list.count() == 2  # aynı soru iki kez eklenmez
    dialog.save_pdf(tmp_path / "liste.pdf")
    assert (tmp_path / "liste.pdf").read_bytes().startswith(b"%PDF")
    dialog.list.setCurrentRow(0)
    dialog.remove_selected()
    assert [i["question"] for i in store.load()] == ["D vitamini gerekli mi?"]
    monkeypatch.setattr(dialog, "confirm", lambda *a: True)
    dialog.clear_all()
    assert store.load() == [] and not store.path.exists()


def test_printed_page_escapes_text_and_labels_ai_answers():
    items = [{"question": "<b>x</b>?", "answer": "cevap"}]
    page = questions_html(items, "30 haftalık gebelik", False, date(2026, 12, 24))
    assert "&lt;b&gt;x" in page and "24.12.2026" in page and "30 haftalık gebelik" in page and "cevap" not in page
    assert "doğrulanmadı" in questions_html(items, with_answers=True)


def test_corrupt_list_file_is_kept_aside(tmp_path):
    store = QuestionStore(tmp_path / "sorular.json")
    store.path.write_text("{bozuk", encoding="utf-8")
    assert store.load() == []
    store.add("Yeni soru")
    assert (tmp_path / "sorular.bozuk").read_text(encoding="utf-8") == "{bozuk"
    assert len(store.load()) == 1


# ---- konu başlıkları -----------------------------------------------------------------
ALL_QUESTIONS = sorted({q for group in [*TOPICS.values(), *(s for _, s in _PREGNANCY_STAGES + _BABY_STAGES)] for q in group})


@pytest.mark.parametrize("question", ALL_QUESTIONS)
def test_suggested_questions_are_answered_from_a_card(question):
    assert find_cards(question) and detect(question) == [] and not is_dose_request(question)


def test_every_suggestion_group_has_four_questions():
    assert {len(q) for q in [*TOPICS.values(), *(s for _, s in _PREGNANCY_STAGES + _BABY_STAGES)]} == {4}


def test_suggestions_follow_profile():
    today = date.today()
    assert "Hamilelikte bulantı ne zaman geçer?" in questions_for(Profile.pregnancy(8))
    assert "Doğumun başladığını nasıl anlarım?" in questions_for(Profile.pregnancy(36))
    assert "Ek gıdaya ne zaman başlanır?" in questions_for(Profile.baby(today - timedelta(days=140)))
    assert "Tuvalet eğitimine ne zaman başlanır?" in questions_for(Profile.baby(today - timedelta(days=900)))


def test_topic_buttons_change_questions(qtbot, window):
    assert [b.text() for b in window.example_buttons] == EXAMPLE_QUESTIONS
    assert window.topic_buttons[FOR_YOU].isHidden()
    window.topic_buttons["Emzirme"].click()
    assert [b.text() for b in window.example_buttons] == TOPICS["Emzirme"]
    assert [n for n, b in window.topic_buttons.items() if b.isChecked()] == ["Emzirme"]
    window.set_profile(Profile.pregnancy(36))
    assert window.topic_buttons[FOR_YOU].isChecked() and not window.topic_buttons[FOR_YOU].isHidden()
    window.example_buttons[0].click()
    qtbot.waitUntil(lambda: window.state == "ready", timeout=5000)
    assert window.bubbles()[0].text() == "Doğumun başladığını nasıl anlarım?"


# ---- geçmiş ----------------------------------------------------------------------------
def test_mother_crying_after_birth_gets_her_own_card():
    assert find_cards("Doğumdan sonra sürekli ağlıyorum, normal mi?")[0].id == "dogum-sonrasi-huzun"
    assert find_cards("Bebeğim sürekli ağlıyor")[0].id == "aglayan-bebek"


def test_search_matches_messages_without_turkish_characters(tmp_path):
    store = ConversationStore(tmp_path)
    store.save("a", [{"role": "user", "content": "Ek gıdaya ne zaman başlanır?"}, {"role": "assistant", "content": "Yoğurt ile"}])
    store.save("b", [{"role": "user", "content": "Uyku düzeni"}])
    assert [c.id for c in store.list_conversations("YOGURT gida")] == ["a"]
    assert store.list_conversations("yok") == []
    assert len(store.list_conversations("  ")) == 2


def test_rename_survives_new_messages_and_can_be_reset(tmp_path):
    store = ConversationStore(tmp_path)
    messages = [{"role": "user", "content": "İlk soru"}]
    store.save("a", messages)
    before = store.list_conversations()[0].updated_at
    store.rename("a", "  Aşı   notları ")
    store.save("a", messages + [{"role": "assistant", "content": "x"}])
    assert store.list_conversations()[0].title == "Aşı notları"
    store.rename("a", "")
    assert store.list_conversations()[0].title == "İlk soru"
    assert before


@pytest.mark.parametrize("stamp, group", [
    ("2026-12-24T09:00:00", "Bugün"), ("2026-12-23T23:59:00", "Dün"), ("2026-12-18T10:00:00", "Son 7 gün"),
    ("2026-12-17T10:00:00", "Daha eski"), ("", "Daha eski"),
])
def test_date_groups(stamp, group):
    assert date_group(stamp, date(2026, 12, 24)) == group


def test_groups_search_and_rename_in_sidebar(qtbot, window, monkeypatch):
    ask(qtbot, window, QUESTION)
    old = window.store.directory / "eski.json"
    old.write_text(json.dumps({"id": "eski", "title": "Uyku düzeni", "updated_at": "2020-01-01T10:00:00",
                               "messages": [{"role": "user", "content": "Uyku düzeni"}]}), encoding="utf-8")
    window.refresh_conversation_list()
    view = window.conversation_list
    assert [view.item(i).text() for i in range(view.count())] == ["Bugün", QUESTION, "Daha eski", "Uyku düzeni"]
    assert view.item(0).flags() == Qt.NoItemFlags

    window.search.setText("uyku")
    assert [view.item(i).text() for i in range(view.count())] == ["Uyku düzeni"]  # tek grupta başlık yok
    view.setCurrentRow(0)
    monkeypatch.setattr(window, "ask_title", lambda current: "Gece notları")
    window.rename_button.click()
    assert view.item(0).text() == "Gece notları"
    window.search.setText("olmayan kelime")
    assert view.count() == 0 and "eşleşen sohbet yok" in window.history_note.text()
    assert not window.delete_button.isEnabled()


def test_reopened_conversation_has_answer_actions(qtbot, window):
    ask(qtbot, window, QUESTION)
    first = window.conversation_id
    window.new_conversation()
    window.open_conversation(first)
    assert set(window.bubbles()[-1].actions) == {"copy", "retry", "doctor", "wrong"}


# ---- görünüm -----------------------------------------------------------------------------
def test_last_answer_is_visible_after_many_messages(qtbot, window):
    """Hata: son balonun altında her mesajda büyüyen bir boşluk vardı; görünüm inince cevap ekran dışında kalıyordu."""
    window.resize(900, 600)
    window.show()
    for question in TOPICS["Beslenme"] * 2:
        ask(qtbot, window, question)
    qtbot.wait(50)
    last, inner = window.bubbles()[-1], window.scroll.widget()
    assert inner.height() - (last.y() + last.height()) < 30
    bar = window.scroll.verticalScrollBar()
    assert bar.value() == bar.maximum() > 0


# ---- ayarlar ------------------------------------------------------------------------------
def test_settings_exports_and_clears_feedback(qtbot, tmp_path, monkeypatch):
    store = FeedbackStore(tmp_path / "hatali.json")
    store.append(question="s", answer="c", cards=[], reason="Diğer", note="")
    dialog = SettingsDialog(ModelSettings(), None, None, 0, feedback=store)
    qtbot.addWidget(dialog)
    assert dialog.feedback_label.text().startswith("1 ")
    shown = []
    monkeypatch.setattr("ui.settings_dialog.QMessageBox.information", lambda *a: shown.append(a[-1]))
    dialog.export_feedback(tmp_path / "disa.json")
    assert json.loads((tmp_path / "disa.json").read_text(encoding="utf-8"))[0]["question"] == "s"
    assert "gözden geçirin" in shown[0]
    monkeypatch.setattr(dialog, "confirm", lambda *a: True)
    dialog.clear_feedback_button.click()
    assert store.load() == [] and not dialog.export_button.isEnabled()
