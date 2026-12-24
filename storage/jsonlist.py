"""Yerel, atomik yazılan küçük JSON listeleri (doktora sorulacaklar, hatalı işaretlenen cevaplar)."""

from __future__ import annotations

import json
import logging
import uuid
from datetime import datetime
from pathlib import Path

log = logging.getLogger(__name__)


class JsonListStore:
    def __init__(self, path: Path):
        self.path = Path(path)

    def load(self) -> list[dict]:
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return []
        except (OSError, ValueError) as exc:
            log.warning("%s okunamadı: %s", self.path.name, exc)
            return []
        return [item for item in raw if isinstance(item, dict)] if isinstance(raw, list) else []

    def _write(self, items: list[dict]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        # Okunamayan bir dosyanın üzerine yazılmaz; kullanıcı elle kurtarabilsin diye kenara alınır.
        if self.path.exists():
            try:
                json.loads(self.path.read_text(encoding="utf-8"))
            except ValueError:
                self.path.replace(self.path.with_suffix(".bozuk"))
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(self.path)

    def append(self, **fields) -> dict:
        item = {"id": uuid.uuid4().hex[:12], "added": datetime.now().isoformat(timespec="seconds"), **fields}
        self._write([*self.load(), item])
        return item

    def remove(self, item_id: str) -> None:
        self._write([item for item in self.load() if item.get("id") != item_id])

    def clear(self) -> None:
        self.path.unlink(missing_ok=True)


class QuestionStore(JsonListStore):
    """Doktora sorulacaklar: {id, added, question, answer}."""

    def add(self, question: str, answer: str = "") -> bool:
        """Soruyu ekler; aynı soru zaten listedeyse eklemez ve False döner."""
        question = " ".join(question.split())
        if not question or any(item.get("question") == question for item in self.load()):
            return False
        self.append(question=question, answer=answer)
        return True


class FeedbackStore(JsonListStore):
    """Hatalı işaretlenen cevaplar: {id, added, question, answer, cards, reason, note, version}."""
