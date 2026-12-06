# SUBMISSION — навигация для преподавателя

- **Репозиторий:** [ссылка на репозиторий]
- **Quality CI:** вкладка Actions → workflow «Quality CI» — [ссылка на успешный запуск]
- **Project CI:** вкладка Actions → workflow «Project CI» — [ссылка на успешный запуск]
- **Результат Project CI:** в успешном запуске Project CI внизу страницы раздел *Artifacts* → `notesight-report` (внутри `report.html` и `report.json`). Краткая сводка — в *Summary* запуска.

Связь с workflow: артефакт создаётся шагом «Analyze notes and build report» и загружается шагом «Upload report artifact».
