"""Hatalı bir cevabı yalnızca bu bilgisayara kaydetme penceresi."""

from __future__ import annotations

from PySide6.QtWidgets import QComboBox, QDialog, QDialogButtonBox, QLabel, QLineEdit, QVBoxLayout

REASONS = ["Bilgi yanlış", "Bilgi eksik", "Soruyu cevaplamadı", "Anlaşılmıyor", "Diğer"]


class FeedbackDialog(QDialog):
    def __init__(self, question: str, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Bu cevap hatalı")
        self.setMinimumWidth(420)
        asked = QLabel(f"Soru: {question}")
        asked.setWordWrap(True)
        self.reason = QComboBox()
        self.reason.addItems(REASONS)
        self.reason.setAccessibleName("Sorun nedir?")
        self.note = QLineEdit()
        self.note.setPlaceholderText("İsteğe bağlı: doğrusu neydi?")
        self.note.setAccessibleName("Açıklama")
        info = QLabel(
            "Soru, cevap ve notunuz yalnızca bu bilgisayara kaydedilir; hiçbir yere gönderilmez. "
            "Geliştiriciyle paylaşmak isterseniz Ayarlar'dan dışa aktarabilirsiniz."
        )
        info.setWordWrap(True)
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.button(QDialogButtonBox.Ok).setText("Kaydet")
        buttons.button(QDialogButtonBox.Cancel).setText("Vazgeç")
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout = QVBoxLayout(self)
        layout.setSpacing(10)
        for widget in (asked, self.reason, self.note, info, buttons):
            layout.addWidget(widget)

    def result_fields(self) -> dict:
        return {"reason": self.reason.currentText(), "note": self.note.text().strip()}
