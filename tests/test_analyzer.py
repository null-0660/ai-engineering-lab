from pathlib import Path

import pytest

from notesight.analyzer import analyze, extract_headings, tokenize, top_keywords
from notesight.report import run

SAMPLE = (
    "# RAG\n\n## Поиск\nПоиск находит фрагменты. Фрагменты попадают в контекст.\n"
    "## Модель\nМодель пишет ответ по фрагментам."
)


def test_tokenize_lowercases():
    assert tokenize("Модель ПИШЕТ") == ["модель", "пишет"]


def test_headings():
    assert extract_headings(SAMPLE) == ["RAG", "Поиск", "Модель"]


def test_keywords_skip_stopwords():
    words = tokenize("фрагменты и фрагменты в контекст")
    assert top_keywords(words)[0] == ("фрагменты", 2)


def test_analyze_report():
    r = analyze(SAMPLE)
    assert r.title == "RAG"
    assert r.words > 5
    assert r.questions


def test_empty_note_fails():
    with pytest.raises(ValueError):
        analyze("   ")


def test_run_creates_files(tmp_path: Path):
    notes = tmp_path / "notes"
    notes.mkdir()
    (notes / "a.md").write_text(SAMPLE, encoding="utf-8")
    run(notes, tmp_path / "out")
    assert (tmp_path / "out" / "report.html").exists()
    assert (tmp_path / "out" / "report.json").exists()
