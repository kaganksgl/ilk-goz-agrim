"""Bebek / gebelik profilini girme, değiştirme ve silme penceresi."""

from __future__ import annotations

from datetime import date

from PySide6.QtCore import QDate
from PySide6.QtWidgets import (
    QDateEdit,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QLabel,
    QPushButton,
    QRadioButton,
    QSpinBox,
    QVBoxLayout,
)

from storage.profile import BABY, MAX_CHILD_YEARS, MAX_WEEK, PREGNANCY, Profile

PRIVACY_NOTE = (
    "İsteğe bağlıdır. Yalnızca bu tarih, yalnızca bu bilgisayarda saklanır; cevapları ve acil durum uyarılarını "
    "yaşa göre ayarlamak için kullanılır. İstediğiniz zaman silebilirsiniz."
)


class ProfileDialog(QDialog):
    def __init__(self, profile: Profile | None, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Bebek ve gebelik profili")
        self.setMinimumWidth(440)
        self._original = profile
        self.delete_requested = False
        today = date.today()

        self.pregnancy_radio = QRadioButton("Hamileyim")
        self.baby_radio = QRadioButton("Bebeğim ya da çocuğum var")
        self.week_spin = QSpinBox()
        self.week_spin.setRange(1, MAX_WEEK)
        self.week_spin.setSuffix(". hafta")
        self.week_spin.setValue(12)
        self.week_spin.setAccessibleName("Gebelik haftası")
        self.birth_edit = QDateEdit()
        self.birth_edit.setCalendarPopup(True)
        self.birth_edit.setDisplayFormat("dd.MM.yyyy")
        self.birth_edit.setDateRange(QDate(today.year - MAX_CHILD_YEARS, today.month, 1), QDate(today.year, today.month, today.day))
        self.birth_edit.setDate(QDate(today.year, today.month, today.day))
        self.birth_edit.setAccessibleName("Doğum tarihi")

        if profile is not None and profile.kind == BABY:
            self.birth_edit.setDate(QDate(profile.start.year, profile.start.month, profile.start.day))
        elif profile is not None:
            self.week_spin.setValue(profile.week())
        is_baby = profile is not None and profile.kind == BABY
        self.baby_radio.setChecked(is_baby)
        self.pregnancy_radio.setChecked(not is_baby)

        form = QFormLayout()
        self.week_label, self.birth_label = QLabel("Kaçıncı haftadasınız?"), QLabel("Doğum tarihi:")
        form.addRow(self.week_label, self.week_spin)
        form.addRow(self.birth_label, self.birth_edit)
        self.baby_radio.toggled.connect(self._update_fields)

        note = QLabel(PRIVACY_NOTE)
        note.setWordWrap(True)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.button(QDialogButtonBox.Ok).setText("Kaydet")
        buttons.button(QDialogButtonBox.Cancel).setText("Vazgeç")
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        self.delete_button = QPushButton("Profili sil", self, objectName="dangerButton")
        self.delete_button.hide()  # yalnızca kayıtlı profil varsa düğme satırına eklenir ve görünür
        self.delete_button.clicked.connect(self._on_delete)
        if profile is not None:
            buttons.addButton(self.delete_button, QDialogButtonBox.ResetRole)

        layout = QVBoxLayout(self)
        layout.setSpacing(10)
        layout.addWidget(self.pregnancy_radio)
        layout.addWidget(self.baby_radio)
        layout.addLayout(form)
        layout.addWidget(note)
        layout.addWidget(buttons)
        self._update_fields()

    def _update_fields(self) -> None:
        baby = self.baby_radio.isChecked()
        for widget in (self.week_label, self.week_spin):
            widget.setVisible(not baby)
        for widget in (self.birth_label, self.birth_edit):
            widget.setVisible(baby)

    def _on_delete(self) -> None:
        self.delete_requested = True
        self.accept()

    def result_profile(self) -> Profile | None:
        if self.delete_requested:
            return None
        if self.baby_radio.isChecked():
            d = self.birth_edit.date()
            return Profile.baby(date(d.year(), d.month(), d.day()))
        old = self._original
        if old is not None and old.kind == PREGNANCY and old.week() == self.week_spin.value():
            return old  # hafta değişmediyse hafta içindeki gün de korunur
        return Profile.pregnancy(self.week_spin.value())
