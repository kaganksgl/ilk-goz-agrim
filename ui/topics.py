"""Karşılama ekranındaki konu başlıkları ve örnek sorular.

Buradaki her soru bir bilgi kartıyla eşleşir (testle denetlenir); böylece uygulamanın kendi önerdiği bir soru
hiçbir zaman modelin doğrulanmamış genel bilgisiyle cevaplanmaz.
"""

from __future__ import annotations

from storage.profile import PREGNANCY, Profile

FOR_YOU = "Sizin için"

TOPICS: dict[str, list[str]] = {
    "Gebelik": [
        "Hamilelikte hangi testler ne zaman yapılır?",
        "Hamilelikte hangi yiyeceklerden kaçınmalıyım?",
        "Hamilelikte kahve içebilir miyim?",
        "Hamilelikte hangi tarafa yatmak daha iyi?",
    ],
    "Doğum ve lohusalık": [
        "Doğumun başladığını nasıl anlarım?",
        "Epidural nedir, zararı var mı?",
        "Lohusalık kaç gün sürer?",
        "Doğumdan sonra sürekli ağlıyorum, normal mi?",
    ],
    "Emzirme": [
        "Yenidoğan günde kaç kez emzirilir?",
        "Sütümü artırmak için ne yapabilirim?",
        "Sağılmış süt buzdolabında kaç gün saklanır?",
        "Bebek emerken meme ucum acıyor, neden olabilir?",
    ],
    "Beslenme": [
        "Ek gıdaya ne zaman başlanır?",
        "Bebeğe bal ne zaman verilebilir?",
        "Bebeğe yumurta ne zaman verilir?",
        "Bebeğe ne zaman su verilir?",
    ],
    "Uyku": [
        "Yenidoğan bir bebek günde kaç saat uyur?",
        "Bebeğimi hangi pozisyonda uyutmalıyım?",
        "Uyku eğitimi ne zaman başlar?",
        "Bebeğim ağlayınca nasıl sakinleştiririm?",
    ],
    "Bakım": [
        "Göbek kordonu ne zaman düşer?",
        "Yenidoğan ne sıklıkla banyo yaptırılır?",
        "Pişik için ne yapabilirim?",
        "Bebeklerde kaç derece ateş sayılır?",
    ],
    "Gelişim": [
        "Bebekler kaç aylıkken emeklemeye başlar?",
        "Bebekler ne zaman gülümser?",
        "Çocuklar ne zaman konuşmaya başlar?",
        "Tuvalet eğitimine ne zaman başlanır?",
    ],
}

# (bu haftaya kadar, sorular)
_PREGNANCY_STAGES: list[tuple[int, list[str]]] = [
    (13, ["Hamilelikte bulantı ne zaman geçer?", "Folik asit neden önemlidir?",
          "Hamilelikte hangi yiyeceklerden kaçınmalıyım?", "Bebeğin kalp atışı ne zaman duyulur?"]),
    (27, ["Bebek hareketleri ne zaman hissedilir?", "Hamilelikte hangi testler ne zaman yapılır?",
          "Hamilelikte kaç kilo almam normal?", "Hamilelikte spor yapabilir miyim?"]),
    (99, ["Doğumun başladığını nasıl anlarım?", "Hamilelikte hangi tarafa yatmak daha iyi?",
          "Hamilelikte ayaklarımın şişmesi normal mi?", "Epidural nedir, zararı var mı?"]),
]
# (bu aydan önce, sorular)
_BABY_STAGES: list[tuple[int, list[str]]] = [
    (3, ["Yenidoğan günde kaç kez emzirilir?", "Göbek kordonu ne zaman düşer?",
         "Bebeğimi hangi pozisyonda uyutmalıyım?", "Bebeğim ağlayınca nasıl sakinleştiririm?"]),
    (6, ["Ek gıdaya ne zaman başlanır?", "Bebekler ne zaman döner?",
         "Bebeğimin aşıları ne zaman yapılır?", "Uyku eğitimi ne zaman başlar?"]),
    (12, ["Bebekler kaç aylıkken emeklemeye başlar?", "Bebeğe hangi yiyecekler boğulma riski taşır?",
          "Bebeğe bal ne zaman verilebilir?", "Diş çıkarırken ne yapabilirim?"]),
    (24, ["Bebekler ne zaman yürür?", "İnek sütü ne zaman verilir?",
          "Çocuklar ne zaman konuşmaya başlar?", "Evi bebek için nasıl güvenli hale getiririm?"]),
    (999, ["Tuvalet eğitimine ne zaman başlanır?", "Öfke nöbetiyle nasıl başa çıkarım?",
           "Çocuğum günde ne kadar ekrana bakabilir?", "Kardeş kıskançlığıyla nasıl başa çıkarım?"]),
]


def questions_for(profile: Profile) -> list[str]:
    """Profildeki haftaya ya da yaşa uygun dört soru."""
    if profile.kind == PREGNANCY:
        return next(q for limit, q in _PREGNANCY_STAGES if profile.week() <= limit)
    return next(q for limit, q in _BABY_STAGES if profile.months() < limit)
