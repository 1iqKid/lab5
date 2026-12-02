# Лабораторная 5.2 — вариант 5

## Запуск
Откройте папку проекта в VS Code. `python main.py --n 20 --window 2`.
По умолчанию: 2000 целых чисел randint(-50, 50), окно 10, seed 42, alpha 0.3.

## Объяснение кода
- `generator.py`: `_validate_n` проверяет длину; `random.Random(seed)` создаёт локальный генератор; `integer_series` реализует вариант 5. `int(n)` при range нужен для принятого в методичке случая 3.0.
- `stats.py`: `mean` делит сумму на длину; `median` сортирует и выбирает середину; `spread` вычитает минимум из максимума; `sign_counts` считает три категории знаков; `summarize` собирает словарь.
- `moving_average.py`: `check_window` проверяет границы; `running` хранит сумму окна; при сдвиге прибавляется новый и вычитается старый элемент. CMA допускает только нечётное окно. EMA использует предыдущий результат и alpha.
- `io_json.py`: `json.dump` и `json.load` записывают и читают ряд и метаданные. `io_file.py`: TXT пропускает комментарии, CSV разбивает строку регулярным выражением. Дополнительно распознаётся экспортированный заголовок i,value, чтобы индексы не попадали в ряд.
- `main.py`: build_parser разбирает CLI; obtain_series выбирает источник; затем сохранение, анализ и вывод. ValueError переводится в сообщение и код 1.

## Проверки
`python -m pip install pytest` → `python -m pytest`. Без pytest: `python run_self_tests.py`.
`assert` проверяет результат, `pytest.approx` сравнивает float с допуском, `pytest.raises` проверяет исключения, `parametrize` запускает несколько наборов, `tmp_path` изолирует файлы, `subprocess` проверяет CLI.

Краевые случаи: `python main.py --n 10 --window 1` и `python main.py --n 10 --window 2`.

## ЛР 5.1
`python main.py --n 1000 --window 10 --benchmark`. Отдельный deque_average.py использует deque(maxlen=window), а moving_average.py — popleft и два отдельных замера perf_counter по 1000 повторов.

## ЛР 5.2
Семь модулей tests проверяют генераторы, статистику, SMA/CMA/EMA, deque, JSON, TXT/CSV и CLI. run_self_tests.py регистрирует проверки декоратором @check.
