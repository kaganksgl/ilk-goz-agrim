"""Konuşma geçmişinin yalnızca yerel diskte saklanması."""

from __future__ import annotations

import json
import re
import uuid
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path

from safety.emergency import fold

_ID_RE = re.compile(r"^[A-Za-z0-9_-]+$")
_TITLE_LEN = 48


@dataclass(frozen=True)
class ConversationInfo:
    id: str
    title: str
    updated_at: str  # ISO 8601, yerel saat


def make_title(messages: list[dict[str, str]]) -> str:
    first = next((m["content"] for m in messages if m.get("role") == "user"), "")
    first = " ".join(first.split())
    if not first:
        return "Yeni sohbet"
    return first if len(first) <= _TITLE_LEN else first[: _TITLE_LEN - 1].rstrip() + "…"


def date_group(updated_at: str, today: date | None = None) -> str:
    """Geçmiş listesindeki tarih başlığı."""
    today = today or date.today()
    try:
        day = datetime.fromisoformat(updated_at).date()
    except ValueError:
        return "Daha eski"
    if day >= today:
        return "Bugün"
    if day == today - timedelta(days=1):
        return "Dün"
    return "Son 7 gün" if day > today - timedelta(days=7) else "Daha eski"


class ConversationStore:
    def __init__(self, directory: Path):
        self.directory = Path(directory)

    @staticmethod
    def new_id() -> str:
        return datetime.now().strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:8]

    def _path(self, conversation_id: str) -> Path:
        if not _ID_RE.match(conversation_id):
            raise ValueError(f"Geçersiz konuşma kimliği: {conversation_id!r}")
        return self.directory / f"{conversation_id}.json"

    def save(self, conversation_id: str, messages: list[dict[str, str]]) -> Path:
        path = self._path(conversation_id)
        self.directory.mkdir(parents=True, exist_ok=True)
        custom = self._custom_title(path)
        payload = {
            "id": conversation_id,
            "title": custom or make_title(messages),
            **({"custom_title": custom} if custom else {}),
            "updated_at": datetime.now().isoformat(timespec="seconds"),
            "messages": messages,
        }
        self._write(path, payload)
        return path

    @staticmethod
    def _write(path: Path, payload: dict) -> None:
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(path)

    @staticmethod
    def _custom_title(path: Path) -> str:
        """Kullanıcının verdiği ad; sohbet sürdükçe yeniden kaydedilirken korunur."""
        try:
            return str(json.loads(path.read_text(encoding="utf-8")).get("custom_title", ""))
        except (OSError, ValueError, AttributeError):
            return ""

    def rename(self, conversation_id: str, title: str) -> None:
        """Boş ad, ilk mesajdan üretilen başlığa döner. Güncelleme tarihi (listedeki sıra) değişmez."""
        path = self._path(conversation_id)
        payload = json.loads(path.read_text(encoding="utf-8"))
        title = " ".join(title.split())[:_TITLE_LEN]
        payload.pop("custom_title", None)
        if title:
            payload["custom_title"] = title
        payload["title"] = title or make_title(payload.get("messages", []))
        self._write(path, payload)

    def load(self, conversation_id: str) -> list[dict[str, str]]:
        data = json.loads(self._path(conversation_id).read_text(encoding="utf-8"))
        return list(data.get("messages", []))

    def list_ids(self) -> list[str]:
        if not self.directory.is_dir():
            return []
        return sorted(p.stem for p in self.directory.glob("*.json"))

    def list_conversations(self, query: str = "") -> list[ConversationInfo]:
        """En son güncellenen en başta olacak şekilde; okunamayan dosyalar atlanır.

        `query`: başlıkta ya da mesajlarda geçen kelimeler (hepsi geçmeli; Türkçe karakter ve büyük harf önemsiz).
        """
        words = fold(query).split()
        items = []
        for conversation_id in self.list_ids():
            try:
                data = json.loads(self._path(conversation_id).read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            messages = data.get("messages", [])
            if words:
                text = fold(" ".join([str(data.get("title", "")), *(str(m.get("content", "")) for m in messages)]))
                if not all(word in text for word in words):
                    continue
            items.append(
                ConversationInfo(
                    id=conversation_id,
                    title=data.get("title") or make_title(messages),
                    updated_at=data.get("updated_at", ""),
                )
            )
        return sorted(items, key=lambda c: (c.updated_at, c.id), reverse=True)

    def delete(self, conversation_id: str) -> None:
        self._path(conversation_id).unlink(missing_ok=True)

    def delete_all(self) -> int:
        ids = self.list_ids()
        for conversation_id in ids:
            self.delete(conversation_id)
        return len(ids)
