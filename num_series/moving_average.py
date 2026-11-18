from typing import Sequence, List
def check_window(window: int, n: int) -> None:
    if isinstance(window, bool) or not isinstance(window, int) or window < 1:
        raise ValueError('window должно быть целым числом не меньше 1')
    if window > n:
        raise ValueError(' window не может быть больше длины ряда')
def simple_moving_average(
        data: Sequence[float],
        window: int
) -> List[float]:
    check_window(window, len(data))
    running = sum(data[:window])
    result = [running / window]
    for i in range (window, len (data)):
        running += data[i] - data[i - window]
        result.append(running / window)
    return result
def centered_moving_average(
        data: Sequence[float],
        window: int
) -> List[float]:
    check_window(window, len(data))
    if window % 2 == 0:
        raise ValueError("для центрированной средней окно должно быть нечетным")
    return simple_moving_average(data, window)
def exponental_moving_average(
        data: Sequence[float],
        alpha: float
) -> List[float]:
    if len(data) == 0:
        raise ValueError("ряд пуст: ЕМА вычислить невозможно")
    if (
        not isinstance(alpha, (int, float))
        or isinstance(alpha, bool)
        or not 0 < alpha <= 1
    ):
        raise ValueError('alpha должно удовлетворять условию 0 < alpha <= 1')
    result = [float(data[0])]
    for value in data[1:]:
        result.append(
            alpha * value + (1 - alpha) * result[-1]
        )
    return result