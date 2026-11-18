# Лабораторная работа 5
## Разработка модульного приложения «Алгоритмическая обработка числовых рядов»

### Назначение
Приложение формирует числовые ряды, рассчитывает статистические показатели и выполняет сглаживание методами SMA, центрированной скользящей средней и EMA. Поддерживаются загрузка JSON/TXT/CSV и сохранение в JSON/CSV.

### Структура
```text
num_series_app/
├── num_series/
│   ├── __init__.py
│   ├── generator.py
│   ├── stats.py
│   ├── moving_average.py
│   ├── io_json.py
│   └── io_file.py
├── tests/
│   ├── __init__.py
│   ├── test_generator.py
│   ├── test_stats.py
│   ├── test_moving_average.py
│   └── test_cli.py
├── conftest.py
├── pytest.ini
├── run_self_tests.py
├── main.py
└── README.md
```

### Запуск
Требуется Python 3.9 или новее. Внешние библиотеки для работы приложения не нужны.

```bash
python main.py --kind sine --n 20 --window 3 --alpha 0.3 --seed 7
```

Тип ряда: `random`, `sine` или `trend`.

### Загрузка и сохранение
```bash
python main.py --kind random --n 50 --save data/random.json
python main.py --load data/random.json --window 5
python main.py --load data/series.csv --window 5
python main.py --kind trend --n 30 --export out.csv
```

При использовании `--load` параметры `--kind`, `--n` и `--seed` не используются.

### Проверка
Если установлен pytest:
```bash
python -m pytest -v
```
Без pytest:
```bash
python run_self_tests.py
```

### Реализованные функции
- Генерация случайного, синусоидального и линейного рядов.
- Среднее арифметическое, медиана, размах и сводная статистика.
- SMA через бегущую сумму за O(n), центрированная MA с нечётным окном, EMA.
- Чтение JSON/TXT/CSV, сохранение JSON и экспорт CSV.
- Проверка входных данных и обработка ошибок.
