# SUBMISSION — навигация для преподавателя

- **Репозиторий:** [https://github.com/null-0660/ai-engineering-lab](https://github.com/null-0660/ai-engineering-lab)
- **Quality CI:** вкладка Actions → workflow «Quality CI» — [успешный запуск](https://github.com/null-0660/ai-engineering-lab/actions/runs/48094792804)
- **Project CI:** вкладка Actions → workflow «Project CI» — [успешный запуск](https://github.com/null-0660/ai-engineering-lab/actions/runs/48094792490)
- **Результат Project CI:** в успешном запуске Project CI внизу страницы раздел *Artifacts* → `notesight-report` (внутри `report.html` и `report.json`). Краткая сводка — в *Summary* запуска.

Связь с workflow: артефакт создаётся шагом «Analyze notes and build report» и загружается шагом «Upload report artifact».
