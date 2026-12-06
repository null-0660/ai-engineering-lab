"""Сборка HTML-отчёта по папке конспектов."""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path

from notesight.analyzer import NoteReport, analyze


def build_html(reports: list[NoteReport]) -> str:
    """Возвращает HTML-страницу со сводкой по всем конспектам."""
    total_words = sum(r.words for r in reports)
    total_minutes = round(sum(r.reading_minutes for r in reports), 1)
    cards = []
    for r in reports:
        kw = ", ".join(f"{html.escape(w)} ({n})" for w, n in r.keywords)
        qs = "".join(f"<li>{html.escape(q)}</li>" for q in r.questions)
        cards.append(
            f"<section><h2>{html.escape(r.title)}</h2>"
            f"<p><b>Слов:</b> {r.words} · <b>Чтение:</b> {r.reading_minutes} мин · "
            f"<b>Разделов:</b> {len(r.headings)}</p>"
            f"<p><b>Ключевые слова:</b> {kw}</p>"
            f"<h3>Вопросы для самопроверки</h3><ol>{qs}</ol></section>"
        )
    return (
        "<!DOCTYPE html><html lang='ru'><head><meta charset='utf-8'>"
        "<title>NoteSight — отчёт по конспектам</title>"
        "<style>body{font-family:sans-serif;max-width:860px;margin:40px auto;padding:0 16px}"
        "section{border:1px solid #ccc;border-radius:8px;padding:16px;margin:16px 0}</style>"
        "</head><body><h1>NoteSight: отчёт по конспектам</h1>"
        f"<p>Конспектов: {len(reports)} · Всего слов: {total_words} · "
        f"Время повторения: {total_minutes} мин</p>" + "".join(cards) + "</body></html>"
    )


def run(notes_dir: Path, out_dir: Path) -> list[NoteReport]:
    """Анализирует все .md в notes_dir и пишет report.html и report.json в out_dir."""
    files = sorted(notes_dir.glob("*.md"))
    if not files:
        raise FileNotFoundError(f"В {notes_dir} нет .md файлов")
    reports = [analyze(f.read_text(encoding="utf-8"), title=f.stem) for f in files]
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "report.html").write_text(build_html(reports), encoding="utf-8")
    data = [r.__dict__ for r in reports]
    (out_dir / "report.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    for r in reports:
        print(f"[OK] {r.title}: {r.words} слов, {r.reading_minutes} мин, {len(r.questions)} вопросов")
    return reports


def main() -> None:
    parser = argparse.ArgumentParser(description="NoteSight: отчёт по конспектам")
    parser.add_argument("--notes", default="notes", help="папка с .md конспектами")
    parser.add_argument("--out", default="output", help="папка для отчёта")
    args = parser.parse_args()
    run(Path(args.notes), Path(args.out))


if __name__ == "__main__":
    main()
