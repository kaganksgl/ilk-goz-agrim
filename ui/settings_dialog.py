"""Kullanıcının değiştirebileceği ayarlar.

Konu denetimi ve üretim parametreleri bilinçli olarak burada yer almaz; bunlar güvenlik ve
kalite ayarlarıdır ve config/ altında yönetilir.
"""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
)

from config.settings import APP_VERSION, MODEL_NAME, ModelSettings
from storage.jsonlist import FeedbackStore
from ui.style import FONT_SCALES
from ui.theme import THEME_CHOICES


def nearest_scale_name(scale: float) -> str:
    return min(FONT_SCALES, key=lambda name: abs(FONT_SCALES[name] - scale))


class SettingsDialog(QDialog):
    def __init__(
        self,
        settings: ModelSettings,
        model_path: str | None,
        data_dir: Path | None,
        conversation_count: int,
        parent=None,
        feedback: FeedbackStore | None = None,
    ):
        super().__init__(parent)
        self.setWindowTitle("Ayarlar")
        self.setMinimumWidth(460)
        self._settings = settings
        self.delete_all_requested = False
        self._feedback = feedback

        form = QFormLayout()
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(list(THEME_CHOICES))
        self.theme_combo.setCurrentText(next((k for k, v in THEME_CHOICES.items() if v == settings.theme), "Sistem"))
        self.theme_combo.setAccessibleName("Tema")
        self.theme_combo.setToolTip("Sistem: Windows'un açık/koyu ayarını izler")
        form.addRow("Tema:", self.theme_combo)

        self.font_combo = QComboBox()
        self.font_combo.addItems(list(FONT_SCALES))
        self.font_combo.setCurrentText(nearest_scale_name(settings.font_scale))
        self.font_combo.setAccessibleName("Metin boyutu")
        form.addRow("Metin boyutu:", self.font_combo)

        self.history_check = QCheckBox("Sohbetleri bu bilgisayara kaydet")
        self.history_check.setChecked(settings.save_history)
        form.addRow("Geçmiş:", self.history_check)

        self.delete_all_button = QPushButton(f"Kayıtlı tüm sohbetleri sil ({conversation_count})")
        self.delete_all_button.setObjectName("dangerButton")
        self.delete_all_button.setEnabled(conversation_count > 0)
        self.delete_all_button.clicked.connect(self._on_delete_all)
        form.addRow("", self.delete_all_button)

        if feedback is not None:
            self.feedback_label = QLabel()
            self.export_button = QPushButton("Dışa aktar…")
            self.export_button.clicked.connect(self._choose_export)
            self.clear_feedback_button = QPushButton("Sil", objectName="dangerButton")
            self.clear_feedback_button.clicked.connect(self._clear_feedback)
            row = QHBoxLayout()
            row.addWidget(self.feedback_label, 1)
            row.addWidget(self.export_button)
            row.addWidget(self.clear_feedback_button)
            form.addRow("Hatalı cevaplar:", row)
            self._refresh_feedback()

        model_label = QLabel(f"{MODEL_NAME} ({Path(model_path).name})" if model_path else "Model yüklenmedi")
        model_label.setToolTip(model_path or "")
        model_label.setWordWrap(True)
        form.addRow("Model:", model_label)
        form.addRow("Sürüm:", QLabel(f"{APP_VERSION} (demo)"))
        if data_dir is not None:
            data_label = QLabel(str(data_dir))
            data_label.setWordWrap(True)
            form.addRow("Veri klasörü:", data_label)

        note = QLabel(
            "Tüm veriler yalnızca bu bilgisayarda tutulur. Uygulama internete veri göndermez."
        )
        note.setWordWrap(True)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.button(QDialogButtonBox.Ok).setText("Kaydet")
        buttons.button(QDialogButtonBox.Cancel).setText("Vazgeç")
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(note)
        layout.addWidget(buttons)

    def confirm(self, title: str, text: str) -> bool:
        return QMessageBox.question(self, title, text) == QMessageBox.Yes

    def _refresh_feedback(self) -> None:
        count = len(self._feedback.load())
        self.feedback_label.setText(f"{count} işaretlenmiş cevap")
        self.export_button.setEnabled(count > 0)
        self.clear_feedback_button.setEnabled(count > 0)

    def _choose_export(self) -> None:
        path, _ = QFileDialog.getSaveFileName(self, "Dışa aktar", "hatali-cevaplar.json", "JSON (*.json)")
        if path:
            self.export_feedback(Path(path))

    def export_feedback(self, path: Path) -> None:
        """Dosya sorduğunuz soruları içerir; paylaşmadan önce okunabilsin diye düz JSON olarak yazılır."""
        try:
            path.write_text(json.dumps(self._feedback.load(), ensure_ascii=False, indent=2), encoding="utf-8")
        except OSError as exc:
            QMessageBox.warning(self, "Dışa aktarılamadı", f"Dosya yazılamadı: {exc}")
            return
        QMessageBox.information(self, "Dışa aktarıldı", "Dosyada sorduğunuz sorular da var; paylaşmadan önce gözden geçirin.")

    def _clear_feedback(self) -> None:
        if self.confirm("Hatalı cevapları sil", "İşaretlenen cevapların kaydı kalıcı olarak silinsin mi?"):
            self._feedback.clear()
            self._refresh_feedback()

    def _on_delete_all(self) -> None:
        if self.confirm("Tüm sohbetleri sil", "Kayıtlı tüm sohbetler kalıcı olarak silinsin mi?"):
            self.delete_all_requested = True
            self.delete_all_button.setEnabled(False)
            self.delete_all_button.setText("Kaydettiğinizde tüm sohbetler silinecek")

    def result_settings(self) -> ModelSettings:
        return replace(
            self._settings,
            font_scale=FONT_SCALES[self.font_combo.currentText()],
            theme=THEME_CHOICES[self.theme_combo.currentText()],
            save_history=self.history_check.isChecked(),
        )
