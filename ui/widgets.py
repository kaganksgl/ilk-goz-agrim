"""Sohbet ekranında kullanılan küçük bileşenler."""

from __future__ import annotations

from PySide6.QtCore import QPoint, QRect, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QKeyEvent
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QLayout, QPlainTextEdit, QPushButton, QSizePolicy, QVBoxLayout, QWidget

from inference.text_fixes import clean_answer
from safety.emergency import EMERGENCY_NUMBER, NOTICE_FOOTNOTE, NOTICE_HEADLINE, PRIVATE_FOOTNOTE, Notice

ACCESSIBLE_ROLE_NAMES = {
    "user": "Sizin mesajınız",
    "assistant": "Asistan cevabı",
    "warning": "Konu uyarısı",
    "error": "Hata",
    "emergency": "Acil durum uyarısı",
}


def safe_markdown(text: str) -> str:
    """Model çıktısını Markdown olarak gösterilebilir hale getirir.

    Qt'nin Markdown okuyucusu satır içi HTML'i yorumlar ve resim sözdizimiyle yerel dosya
    yükleyebilir. Model çıktısı güvenilir olmadığından HTML karakterleri kaçışlanır ve
    resimler sıradan metne çevrilir; kalın, liste, başlık gibi biçimler korunur.
    """
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return text.replace("![", "!\\[")


class ScrollContent(QWidget):
    """Kaydırma alanının içeriği; yüksekliği yalnızca gerçek genişlikteki satır sayısından hesaplanır.

    Satır kaydıran etiketlerin en küçük yüksekliği, etiket çok darmış gibi hesaplanır. Kaydırma alanı bunu alt sınır
    sayınca her mesajda son balonun altında boşluk birikiyor, birkaç sorudan sonra "en alta inmek" cevabı ekranın
    dışında bırakıyordu (8 soruda ~900 piksel; 24.12.2026).
    """

    def minimumSizeHint(self) -> QSize:  # noqa: N802
        return QSize(super().minimumSizeHint().width(), 0)


class FlowLayout(QLayout):
    """Öğeleri yan yana dizer, sığmayanı alt satıra indirir; satırları ortalar."""

    def __init__(self, spacing: int = 6):
        super().__init__()
        self._items: list = []
        self._gap = spacing

    def addItem(self, item) -> None:  # noqa: N802 (Qt adı)
        self._items.append(item)

    def count(self) -> int:
        return len(self._items)

    def itemAt(self, index: int):  # noqa: N802
        return self._items[index] if 0 <= index < len(self._items) else None

    def takeAt(self, index: int):  # noqa: N802
        return self._items.pop(index) if 0 <= index < len(self._items) else None

    def expandingDirections(self):  # noqa: N802
        return Qt.Orientation(0)

    def hasHeightForWidth(self) -> bool:  # noqa: N802
        return True

    def heightForWidth(self, width: int) -> int:  # noqa: N802
        return self._arrange(QRect(0, 0, width, 0), move=False)

    def sizeHint(self) -> QSize:  # noqa: N802
        return self.minimumSize()

    def minimumSize(self) -> QSize:  # noqa: N802
        size = QSize()
        for item in self._visible():
            size = size.expandedTo(item.minimumSize())
        return size

    def setGeometry(self, rect: QRect) -> None:  # noqa: N802
        super().setGeometry(rect)
        self._arrange(rect, move=True)

    def _visible(self) -> list:
        return [item for item in self._items if not item.isEmpty()]

    def _arrange(self, rect: QRect, move: bool) -> int:
        rows: list[list] = [[]]
        used = 0
        for item in self._visible():
            width = item.sizeHint().width()
            if rows[-1] and used + width > rect.width():
                rows.append([])
                used = 0
            rows[-1].append(item)
            used += width + self._gap
        y = rect.y()
        for row in rows:
            height = max((item.sizeHint().height() for item in row), default=0)
            x = rect.x() + max(0, rect.width() - sum(i.sizeHint().width() for i in row) - self._gap * (len(row) - 1)) // 2
            for item in row:
                if move:
                    item.setGeometry(QRect(QPoint(x, y), item.sizeHint()))
                x += item.sizeHint().width() + self._gap
            y += height + self._gap
        return y - self._gap - rect.y()


class ChatInput(QPlainTextEdit):
    """Enter gönderir, Shift+Enter yeni satır ekler."""

    submitted = Signal()

    def keyPressEvent(self, event: QKeyEvent) -> None:
        if event.key() in (Qt.Key_Return, Qt.Key_Enter) and not (event.modifiers() & Qt.ShiftModifier):
            self.submitted.emit()
            return
        super().keyPressEvent(event)


class MessageBubble(QFrame):
    def __init__(self, role: str, text: str = ""):
        super().__init__()
        self.role = role
        self._raw = ""
        self.setProperty("role", role)
        self.label = QLabel()
        self.label.setObjectName("bubbleText")
        # Yalnızca asistan cevapları biçimlendirilir; diğer her şey düz metindir.
        self.label.setTextFormat(Qt.MarkdownText if role == "assistant" else Qt.PlainText)
        self.label.setOpenExternalLinks(False)
        self.label.setWordWrap(True)
        self.label.setTextInteractionFlags(Qt.TextSelectableByMouse | Qt.TextSelectableByKeyboard)
        self.label.setAccessibleName(ACCESSIBLE_ROLE_NAMES.get(role, "Bilgi"))
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 8, 12, 8)
        layout.addWidget(self.label)
        self.basis_label: QLabel | None = None
        self.actions: dict[str, QPushButton] = {}
        self._action_row: QHBoxLayout | None = None
        self.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Minimum)
        self.set_text(text)

    def text(self) -> str:
        """Ham metin (Markdown işaretleri dahil)."""
        return self._raw

    def displayed_text(self) -> str:
        return self.label.text()

    def set_text(self, text: str) -> None:
        self._raw = text
        # Asistan cevabındaki bilinen yazım hataları düzeltilir ve ilaç/takviye miktarları maskelenir; her
        # çizimde uygulandığı için akış sırasında da geçerlidir.
        self.label.setText(safe_markdown(clean_answer(text)) if self.role == "assistant" else text)

    def append(self, text: str) -> None:
        self.set_text(self._raw + text)

    def set_basis(self, text: str) -> None:
        """Cevabın neye dayandığını balonun altında küçük bir satırla gösterir."""
        if self.basis_label is None:
            self.basis_label = QLabel(objectName="basisText")
            self.basis_label.setTextFormat(Qt.PlainText)
            self.basis_label.setWordWrap(True)
            self.basis_label.setAccessibleName("Cevabın dayanağı")
            self.layout().addWidget(self.basis_label)
        self.basis_label.setText(text)

    def add_action(self, key: str, label: str, tooltip: str, slot) -> QPushButton:
        """Mesajın altına küçük bir düğme ekler (kopyala, yeniden sor…)."""
        if self._action_row is None:
            self._action_row = QHBoxLayout()
            self._action_row.setSpacing(4)
            self._action_row.addStretch(1)
            self.layout().addLayout(self._action_row)
        button = QPushButton(label, objectName="actionButton")
        button.setToolTip(tooltip)
        button.setAccessibleName(tooltip)
        button.clicked.connect(lambda _checked=False: slot())
        self._action_row.insertWidget(self._action_row.count() - 1, button)
        self.actions[key] = button
        return button

    def mark_done(self, key: str, label: str) -> None:
        """Düğmeyi "Eklendi" gibi bir sonuca çevirir ve kapatır."""
        self.actions[key].setText(label)
        self.actions[key].setEnabled(False)


class EmergencyBubble(MessageBubble):
    """Acil durum uyarısı: panik anında okunacak tek şey numara ve ne yapılacağıdır; gerisi küçüktür."""

    def __init__(self, text: str, notice: Notice):
        super().__init__("emergency", text)
        self.label.hide()  # düz metin kopyası: kayıt ve testler için `text()` ile okunur
        number = QLabel(EMERGENCY_NUMBER, objectName="emergencyNumber")
        number.setAccessibleName(f"Acil çağrı numarası {EMERGENCY_NUMBER}")
        column = QVBoxLayout()
        column.setSpacing(6)
        lines = [("emergencyHeadline", NOTICE_HEADLINE), ("emergencyBody", f"Neden: {notice.reason}.")]
        lines += [("emergencyBody", line) for line in notice.advice]
        lines.append(("emergencyNote", NOTICE_FOOTNOTE + (f" {PRIVATE_FOOTNOTE}" if notice.private else "")))
        for name, line in lines:
            label = QLabel(line, objectName=name)
            label.setTextFormat(Qt.PlainText)
            label.setWordWrap(True)
            label.setTextInteractionFlags(Qt.TextSelectableByMouse | Qt.TextSelectableByKeyboard)
            column.addWidget(label)
        row = QHBoxLayout()
        row.setSpacing(18)
        row.addWidget(number, 0, Qt.AlignTop)
        row.addLayout(column, 1)
        self.layout().setContentsMargins(18, 14, 18, 14)
        self.layout().addLayout(row)


class ThinkingIndicator(QFrame):
    """Soru gönderildikten ilk kelimeye kadar sohbetin içinde görünen bekleme satırı."""

    SLOW_AFTER_MS = 8000

    def __init__(self, text: str):
        super().__init__()
        self.setProperty("role", "assistant")
        self.label = QLabel(objectName="thinkingText")
        self.label.setAccessibleName("Bekleme durumu")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 8, 12, 8)
        layout.addWidget(self.label)
        self._text, self._slow, self._dots = text, "", 0
        self._timer = QTimer(self, interval=450)
        self._timer.timeout.connect(self._tick)
        self._timer.start()
        QTimer.singleShot(self.SLOW_AFTER_MS, self, self._mark_slow)
        self._render()

    def set_text(self, text: str) -> None:
        self._text = text
        self._render()

    def _mark_slow(self) -> None:
        self._slow = "\nBilgisayarınızın hızına göre biraz sürebilir."
        self._render()

    def _tick(self) -> None:
        self._dots = (self._dots + 1) % 4
        self._render()

    def _render(self) -> None:
        dots = "." * self._dots
        self.label.setText(f"{self._text}{dots:<3}{self._slow}")
