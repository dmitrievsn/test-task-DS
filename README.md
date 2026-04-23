# DataFrame Reporter

Python-проект для получения краткой статистики по столбцам `pandas DataFrame`.

## Что делает программа

Программа принимает `DataFrame`, проходит по всем его столбцам, определяет тип данных и считает сводную статистику.  
Итоговый отчет можно сохранить в одном из форматов:
- `markdown`
- `html`
- `xlsx`

## Какие статистики считаются

В зависимости от типа столбца могут быть рассчитаны:
- тип столбца
- количество строк
- количество и процент пропусков
- число уникальных значений
- minimum / maximum
- mean / median / mode
- процент нулевых значений
- variance / standard deviation
- interquartile range
- coefficient of variation

## Пример входных данных

В `main.py` в качестве примера используется датасет **Iris**.

## Структура проекта

- `app/` — основная логика проекта
  - `app/__init__.py` — экспорт основных классов
  - `app/summary.py` — расчет статистик по столбцам DataFrame
  - `app/writer.py` — сохранение отчета в `markdown`, `html` или `xlsx`

- `tests/` — тесты проекта
  - `tests/test_summary.py` — тесты для проверки работы summarizer

- `iris_report.html` — HTML-отчет со сводной статистикой
- `iris_report.md` — Markdown-отчет со сводной статистикой
- `iris_report.xlsx` — Excel-отчет со сводной статистикой
- `main.py` — точка входа для запуска программы на датасете Iris
- `README.md` — краткое описание проекта и инструкция по запуску
- `requirements.txt` — зависимости проекта
- `.gitignore` — список файлов и папок, которые не нужно добавлять в репозиторий
- `Test Task Python.pdf` — файл с условием задания

## Как запустить

Из корня проекта:

```bash
pip install -r requirements.txt
```

Сформировать HTML-отчет:

```bash
python main.py --output-type html --out iris_report.html
```

Сформировать Markdown-отчет:

```bash
python main.py --output-type markdown --out iris_report.md
```

Сформировать Excel-отчет:

```bash
python main.py --output-type xlsx --out iris_report.xlsx
```

## Как запустить тесты

```bash
pytest
```

## Результат

После запуска программа создает отчет со сводной статистикой по всем столбцам входного DataFrame в выбранном формате.