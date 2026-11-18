import pytest
from num_series.generator import random_series, sine_series, trend_series


def test_random_series_reproducible():
    assert random_series(5, seed=10) == random_series(5, seed=10)


def test_generators_length():
    assert len(sine_series(8)) == 8
    assert len(trend_series(4)) == 4


def test_invalid_n():
    with pytest.raises(ValueError):
        random_series(0)
