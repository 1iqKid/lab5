import math
import random
from typing import List, Optional

def _validate_n(n: int) -> None:
    """Проверка, что n — положительное целое число."""
    try:
        is_positive_int = (n > 0) and (int(n) == n) and not isinstance(n, bool)
    except (TypeError, ValueError, OverflowError) as err:
        raise ValueError(
            f"n должно быть положительным целым числом "
            f"(получено: {n!r}; причина: {err})"
        ) from err
    if not is_positive_int:
        raise ValueError(f"n должно быть положительным целым числом (получено: {n!r})")

def random_series(n: int, low: float = -100.0, high: float = 100.0,
                  seed: Optional[int] = None) -> List[float]:
    """Ряд из n равномерно распределённых случайных чисел на [low, high]."""
    _validate_n(n)
    if low >= high:
        raise ValueError(f"low должно быть меньше high (получено: {low} >= {high})")
    rng = random.Random(seed)
    return [rng.uniform(low, high) for _ in range(int(n))]

def sine_series(n: int, amplitude: float = 1.0, frequency: float = 1.0,
                noise: float = 0.0, seed: Optional[int] = None) -> List[float]:
    """Синусоидальный ряд с аддитивным шумом."""
    _validate_n(n)
    rng = random.Random(seed)
    return [
        amplitude * math.sin(2 * math.pi * frequency * i / n)
        + (rng.uniform(-noise, noise) if noise else 0.0)
        for i in range(int(n))
    ]

def trend_series(n: int, start: float = 0.0, step: float = 1.0,
                 noise: float = 0.0, seed: Optional[int] = None) -> List[float]:
    """Линейный тренд."""
    _validate_n(n)
    rng = random.Random(seed)
    return [
        start + step * i + (rng.uniform(-noise, noise) if noise else 0.0)
        for i in range(int(n))
    ]

# Индивидуальное задание — вариант 5.
def integer_series(n: int = 2000, seed: Optional[int] = 42) -> List[int]:
    """Ряд целых чисел из randint(-50, 50)."""
    _validate_n(n)
    rng = random.Random(seed)
    return [rng.randint(-50, 50) for _ in range(int(n))]
