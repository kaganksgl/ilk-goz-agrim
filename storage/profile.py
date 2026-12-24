"""İsteğe bağlı bebek / gebelik profili: yalnızca bir tarih, yalnızca bu bilgisayarda.

Yaş ya da gebelik haftası kaydedilmez; başlangıç tarihi kaydedilir ve değer her kullanımda bugüne göre
hesaplanır. Böylece profil zamanla kendiliğinden ilerler.
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

log = logging.getLogger(__name__)

PREGNANCY = "gebelik"
BABY = "bebek"
MAX_WEEK = 42  # bundan sonra doğum olmuştur; profil güncellenene kadar cevaplarda kullanılmaz
MAX_CHILD_YEARS = 6
POSTPARTUM_DAYS = 42


@dataclass(frozen=True)
class Profile:
    kind: str  # PREGNANCY | BABY
    start: date  # gebelikte 0. haftanın ilk günü, bebekte doğum tarihi

    @classmethod
    def pregnancy(cls, week: int, today: date | None = None) -> "Profile":
        return cls(PREGNANCY, (today or date.today()) - timedelta(weeks=week))

    @classmethod
    def baby(cls, birth: date) -> "Profile":
        return cls(BABY, birth)

    def days(self, today: date | None = None) -> int:
        return ((today or date.today()) - self.start).days

    def week(self, today: date | None = None) -> int:
        return self.days(today) // 7

    def months(self, today: date | None = None) -> int:
        """Dolan ay sayısı (takvime göre)."""
        today = today or date.today()
        months = (today.year - self.start.year) * 12 + today.month - self.start.month
        return months - (today.day < self.start.day)

    def is_current(self, today: date | None = None) -> bool:
        days = self.days(today)
        limit = MAX_WEEK * 7 + 6 if self.kind == PREGNANCY else MAX_CHILD_YEARS * 366
        return 0 <= days <= limit

    def age_text(self, today: date | None = None) -> str:
        """Bebeğin yaşı: "10 günlük", "6 haftalık", "5 aylık", "2 yaşında"."""
        days, months = self.days(today), self.months(today)
        if days < 14:
            return f"{days} günlük"
        if days < 84:
            return f"{days // 7} haftalık"
        if months < 24:
            return f"{months} aylık"
        return f"{months // 12} yaşında"

    def label(self, today: date | None = None) -> str:
        """Üst çubukta görünen kısa metin."""
        if not self.is_current(today):
            return "Profili güncelleyin"
        if self.kind == PREGNANCY:
            return f"{self.week(today)} haftalık gebelik"
        return f"Bebeğiniz {self.age_text(today)}" if self.months(today) < 24 else f"Çocuğunuz {self.age_text(today)}"

    def context(self, today: date | None = None) -> str:
        """Acil durum kurallarının bağlam koşulları için, kullanıcı yazmış gibi bir cümle."""
        if not self.is_current(today):
            return ""
        if self.kind == PREGNANCY:
            return f"{self.week(today)} haftalık hamileyim."
        # "10 haftalık" kurallarda gebelik haftası da sayılır; küçük bebeğin yaşı bu yüzden gün olarak yazılır.
        age = f"{self.days(today)} günlük" if self.months(today) < 3 else self.age_text(today)
        text = f"Bebeğim {age}."
        return text + " Lohusayım." if self.days(today) <= POSTPARTUM_DAYS else text


class ProfileStore:
    def __init__(self, path: Path):
        self.path = Path(path)

    def load(self) -> Profile | None:
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
            profile = Profile(raw["kind"], date.fromisoformat(raw["start"]))
        except FileNotFoundError:
            return None
        except (OSError, ValueError, KeyError, TypeError) as exc:
            log.warning("Profil okunamadı, yok sayılıyor: %s", exc)
            return None
        return profile if profile.kind in (PREGNANCY, BABY) else None

    def save(self, profile: Profile) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps({"kind": profile.kind, "start": profile.start.isoformat()}), encoding="utf-8")
        tmp.replace(self.path)

    def delete(self) -> None:
        self.path.unlink(missing_ok=True)
