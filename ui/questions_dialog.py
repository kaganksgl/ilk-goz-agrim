"""Doktora sorulacaklar listesi: ekleme, silme, yazdırma ve PDF olarak kaydetme."""

from __future__ import annotations

from datetime import date
from html import escape
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QTextDocument
from PySide6.QtPrintSupport import QPrintDialog, QPrinter
from PySide6.QtWidgets import (
    QCheckBox,
    QDialog,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
)

from storage.jsonlist import QuestionStore


def questions_html(items: list[dict], profile_label: str = "", with_answers: bool = False, today: date | None = None) -> str:
    """Yazdırılacak sayfa. Metinler kaçışlanır; her sorunun altında not almak için boşluk kalır."""
    head = (today or date.today()).strftime("%d.%m.%Y") + (f" · {profile_label}" if profile_label else "")
    parts = [f"<h2>Doktora soracaklarım</h2><p>{escape(head)}</p>"]
    for number, item in enumerate(items, 1):
        parts.append(f"<p><b>{number}. {escape(item.get('question', ''))}</b></p>")
        if with_answers and item.get("answer"):
            parts.append(f"<p>Uygulamanın cevabı (yapay zekâ, doğrulanmadı): {escape(item['answer'])}</p>")
        parts.append("<p>Notlarım:</p><p>&nbsp;</p><p>&nbsp;</p>")
    return "".join(parts)


class QuestionsDialog(QDialog):
    def __init__(self, store: QuestionStore, profile_label: str = "", parent=None):
        super().__init__(parent)
        self.store = store
        self.profile_label = profile_label
        self.setWindowTitle("Doktora soracaklarım")
        self.setMinimumSize(520, 440)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Yeni bir soru yazın…")
        self.input.setAccessibleName("Doktora sorulacak yeni soru")
        self.input.returnPressed.connect(self.add_typed)
        self.add_button = QPushButton("Ekle", objectName="secondaryButton")
        self.add_button.setAutoDefault(False)
        self.add_button.clicked.connect(self.add_typed)
        top = QHBoxLayout()
        top.addWidget(self.input, 1)
        top.addWidget(self.add_button)

        self.list = QListWidget(objectName="questionList")
        self.list.setAccessibleName("Doktora sorulacak sorular")
        self.list.setWordWrap(True)
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.list.setResizeMode(QListWidget.Adjust)
        self.list.currentItemChanged.connect(lambda *_: self._update_buttons())
        self.empty_label = QLabel("Liste boş. Bir cevabın altındaki “Doktora sor” düğmesiyle de soru ekleyebilirsiniz.")
        self.empty_label.setWordWrap(True)

        self.answers_check = QCheckBox("Çıktıya uygulamanın cevaplarını da ekle")
        self.remove_button = QPushButton("Seçileni sil", objectName="dangerButton")
        self.clear_button = QPushButton("Tümünü sil", objectName="dangerButton")
        self.pdf_button = QPushButton("PDF kaydet…", objectName="secondaryButton")
        self.print_button = QPushButton("Yazdır…", objectName="secondaryButton")
        bottom = QHBoxLayout()
        for button, slot in ((self.remove_button, self.remove_selected), (self.clear_button, self.clear_all),
                             (self.pdf_button, self.choose_pdf), (self.print_button, self.print_list)):
            button.setAutoDefault(False)
            button.clicked.connect(slot)
            if button is self.pdf_button:
                bottom.addStretch(1)
            bottom.addWidget(button)

        layout = QVBoxLayout(self)
        layout.addLayout(top)
        layout.addWidget(self.empty_label)
        layout.addWidget(self.list, 1)
        layout.addWidget(self.answers_check)
        layout.addLayout(bottom)
        self.refresh()

    def refresh(self) -> None:
        self.list.clear()
        for item in self.store.load():
            row = QListWidgetItem(item.get("question", ""))
            row.setData(Qt.UserRole, item.get("id"))
            self.list.addItem(row)
        self._update_buttons()

    def _update_buttons(self) -> None:
        filled = self.list.count() > 0
        self.empty_label.setVisible(not filled)
        self.list.setVisible(filled)
        self.remove_button.setEnabled(self.list.currentItem() is not None)
        for button in (self.clear_button, self.pdf_button, self.print_button):
            button.setEnabled(filled)

    def add_typed(self) -> None:
        if self.input.text().strip():
            self.store.add(self.input.text())
            self.input.clear()
            self.refresh()

    def remove_selected(self) -> None:
        if self.list.currentItem() is not None:
            self.store.remove(self.list.currentItem().data(Qt.UserRole))
            self.refresh()

    def confirm(self, title: str, text: str) -> bool:
        return QMessageBox.question(self, title, text) == QMessageBox.Yes

    def clear_all(self) -> None:
        if self.confirm("Tümünü sil", "Listedeki bütün sorular kalıcı olarak silinsin mi?"):
            self.store.clear()
            self.refresh()

    def _document(self) -> QTextDocument:
        document = QTextDocument(self)
        document.setHtml(questions_html(self.store.load(), self.profile_label, self.answers_check.isChecked()))
        return document

    def print_list(self) -> None:
        printer = QPrinter(QPrinter.HighResolution)
        if QPrintDialog(printer, self).exec():
            self._document().print_(printer)

    def choose_pdf(self) -> None:
        path, _ = QFileDialog.getSaveFileName(self, "PDF kaydet", "doktora-soracaklarim.pdf", "PDF (*.pdf)")
        if path:
            self.save_pdf(Path(path))

    def save_pdf(self, path: Path) -> None:
        printer = QPrinter(QPrinter.HighResolution)
        printer.setOutputFormat(QPrinter.PdfFormat)
        printer.setOutputFileName(str(path))
        self._document().print_(printer)
        if not path.exists():
            QMessageBox.warning(self, "PDF kaydedilemedi", "Dosya yazılamadı. Başka bir klasör seçmeyi deneyin.")
