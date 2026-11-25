from typing import Dict, Sequence

def _ensure_not_empty(data: Sequence[float]) -> None:
    if not data:
        raise ValueError("Ряд пуст: расчёт статистики невозможен")

def mean(data: Sequence[float]) -> float:
    """Среднее арифметическое."""
    _ensure_not_empty(data)
    return sum(data) / len(data)

def median(data: Sequence[float]) -> float:
    """Медиана (устойчива к выбросам)."""
    _ensure_not_empty(data)
    s = sorted(data)
    k = len(s) // 2
    if len(s) % 2:
        return float(s[k])
    return (s[k - 1] + s[k]) / 2.0

def spread(data: Sequence[float]) -> float:
    """Размах ряда: max - min."""
    _ensure_not_empty(data)
    return float(max(data) - min(data))

# Индивидуальное задание — вариант 5.
def sign_counts(data: Sequence[float]) -> Dict[str, int]:
    _ensure_not_empty(data)
    counts = {"negative": 0, "zero": 0, "positive": 0}
    for x in data:
        if x < 0:
            counts["negative"] += 1
        elif x == 0:
            counts["zero"] += 1
        else:
            counts["positive"] += 1
    return counts

def summarize(data: Sequence[float]) -> Dict[str, float]:
    """Сводный отчёт и дополнительный показатель варианта 5."""
    _ensure_not_empty(data)
    return {
        "count": len(data),
        "mean": mean(data),
        "median": median(data),
        "spread": spread(data),
        "min": float(min(data)),
        "max": float(max(data)),
        **sign_counts(data),
    }
