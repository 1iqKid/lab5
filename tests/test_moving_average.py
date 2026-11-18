import pytest
from num_series.moving_average import (
    simple_moving_average, centered_moving_average, exponential_moving_average
)


def test_sma():
    assert simple_moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]


def test_centered_ma():
    assert centered_moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]


def test_ema():
    assert exponential_moving_average([1, 2, 3], 0.5) == [1.0, 1.5, 2.25]


def test_invalid_window_and_alpha():
    with pytest.raises(ValueError):
        simple_moving_average([1, 2], 3)
    with pytest.raises(ValueError):
        exponential_moving_average([1, 2], 0)
