"""Анализ конспектов: объём, время чтения, ключевые слова, вопросы для самопроверки."""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass, field

STOP_WORDS = {
    "и", "в", "во", "на", "с", "со", "по", "к", "ко", "о", "об", "от", "до", "из", "за",
    "что", "это", "как", "а", "но", "или", "не", "ни", "для", "же", "то", "так", "его",
    "её", "их", "он", "она", "они", "мы", "вы", "я", "ты", "у", "при", "все", "всё",
    "есть", "быть", "был", "была", "были", "если", "чтобы", "который", "которая",
    "которые", "когда", "где", "также", "тоже", "можно", "нужно", "the", "a", "an",
    "of", "to", "in", "and", "is", "for", "on", "with",
}
WORD_RE = re.compile(r"[A-Za-zА-Яа-яЁё][A-Za-zА-Яа-яЁё\-]+")
WORDS_PER_MINUTE = 180


@dataclass
class NoteReport:
    title: str
    words: int
    headings: list[str]
    reading_minutes: float
    keywords: list[tuple[str, int]]
    questions: list[str] = field(default_factory=list)


def tokenize(text: str) -> list[str]:
    """Разбивает текст на слова в нижнем регистре."""
    return [w.lower() for w in WORD_RE.findall(text)]


def extract_headings(text: str) -> list[str]:
    """Возвращает заголовки markdown (строки, начинающиеся с #)."""
    return [line.lstrip("#").strip() for line in text.splitlines() if line.startswith("#")]


def top_keywords(words: list[str], limit: int = 7) -> list[tuple[str, int]]:
    """Самые частые слова без стоп-слов и коротких слов."""
    counter = Counter(w for w in words if w not in STOP_WORDS and len(w) > 3)
    return counter.most_common(limit)


def make_questions(headings: list[str], keywords: list[tuple[str, int]]) -> list[str]:
    """Генерирует вопросы для самопроверки по заголовкам и ключевым словам."""
    questions = [f"Объясните своими словами: «{h}»." for h in headings[1:4]]
    questions += [f"Что означает термин «{word}» и где он встречается?" for word, _ in keywords[:3]]
    return questions


def analyze(text: str, title: str = "Без названия") -> NoteReport:
    """Строит отчёт по одному конспекту."""
    if not text.strip():
        raise ValueError("Конспект пустой")
    words = tokenize(text)
    headings = extract_headings(text)
    keywords = top_keywords(words)
    return NoteReport(
        title=headings[0] if headings else title,
        words=len(words),
        headings=headings,
        reading_minutes=round(len(words) / WORDS_PER_MINUTE, 1),
        keywords=keywords,
        questions=make_questions(headings, keywords),
    )
