import time
from collections import deque
from typing import List, Sequence

def check_window(window: int, n: int) -> None:
    if n == 0:
        raise ValueError("Ряд пуст: расчёт скользящей средней невозможен")
    if not isinstance(window, int) or isinstance(window, bool) or window < 1:
        raise ValueError("window должен быть положительным целым числом")
    if window > n:
        raise ValueError(f"window ({window}) больше длины ряда ({n})")

def simple_moving_average(data: Sequence[float], window: int) -> List[float]:
    """SMA через бегущую сумму, O(n)."""
    check_window(window, len(data))
    running = sum(data[:window])
    result = [running / window]
    for i in range(window, len(data)):
        running += data[i] - data[i - window]
        result.append(running / window)
    return result

def centered_moving_average(data: Sequence[float], window: int) -> List[float]:
    """Центрированная MA: окно нечётное."""
    check_window(window, len(data))
    if window % 2 == 0:
        raise ValueError("Центрированное MA требует нечётное окно")
    return simple_moving_average(data, window)

def exponential_moving_average(data: Sequence[float], alpha: float) -> List[float]:
    """EMA по рекурсивной формуле."""
    if not data:
        raise ValueError("Ряд пуст: расчёт скользящей средней невозможен")
    if not (0 < alpha <= 1):
        raise ValueError(f"alpha должен быть в (0, 1], получено: {alpha}")
    result = [float(data[0])]
    for x in data[1:]:
        result.append(alpha * x + (1 - alpha) * result[-1])
    return result


def simple_moving_average_deque(data: Sequence[float], window: int) -> List[float]:
    """SMA с использованием deque (двусторонней очереди)."""
    check_window(window, len(data))
    result = []
    d = deque()
    running_sum = 0.0
    for x in data:
        d.append(x)
        running_sum += x
        if len(d) > window:
            running_sum -= d.popleft()
        if len(d) == window:
            result.append(running_sum / window)
    return result

def benchmark_moving_average(data: Sequence[float], window: int, repeats: int = 1000) -> dict:
    """Среднее время выполнения SMA для list и deque, в секундах."""
    check_window(window, len(data))
    if not isinstance(repeats, int) or isinstance(repeats, bool) or repeats < 1:
        raise ValueError("repeats должно быть положительным целым числом")
    t0 = time.perf_counter()
    for _ in range(repeats):
        simple_moving_average(data, window)
    t_list = (time.perf_counter() - t0) / repeats
    t0 = time.perf_counter()
    for _ in range(repeats):
        simple_moving_average_deque(data, window)
    t_deque = (time.perf_counter() - t0) / repeats
    return {"list": t_list, "deque": t_deque}
