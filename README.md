# Домашнее задание 6 — статический анализ и CI

Для запуска нужны Python 3.12 и Java 17 в `PATH`. Из корня проекта выполните:

```text
python -m pip install -r requirements-analysis.txt
python scripts/check_project.py static-analysis.md
```

Команда прогоняет шесть анализаторов и pytest по порядку. Системные тесты
запускают Java-сервер из `server/` с временной БД. Если локальный порт 7000
занят, `SERVER_URL` позволяет использовать уже запущенный тестовый сервер.

GitHub Actions запускает ту же команду на `push` и `pull_request`. Полный вывод
доступен в сводке запуска и в артефакте `static-analysis`.

- [Аналитический отчёт](reports/analysis.md)
- [Итоговый локальный прогон](reports/after.md)
