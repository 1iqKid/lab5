import pytest
from num_series.stats import mean, median, spread, summarize


def test_statistics():
    data = [1, 2, 3, 4]
    assert mean(data) == 2.5
    assert median(data) == 2.5
    assert spread(data) == 3
    assert summarize(data)["count"] == 4


def test_median_odd():
    assert median([5, 1, 3]) == 3.0


def test_empty_data():
    with pytest.raises(ValueError):
        mean([])
