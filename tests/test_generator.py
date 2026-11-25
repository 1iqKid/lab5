import pytest
from num_series.generator import _validate_n, integer_series, random_series, sine_series, trend_series


class TestValidateN:
    @pytest.mark.parametrize('n', [1, 5, 100, 1000, 3.0])
    def test_valid_n(self, n):
        _validate_n(n)

    @pytest.mark.parametrize('n', [0, -1, -100, 3.5, -0.1, 1.0000001, '5', 'abc', None, [5], {'n': 5}, True])
    def test_invalid_n(self, n):
        with pytest.raises(ValueError, match='положительным целым'):
            _validate_n(n)

    def test_cause(self):
        with pytest.raises(ValueError) as err:
            _validate_n('abc')
        assert "'abc'" in str(err.value) and 'причина' in str(err.value)
        assert err.value.__cause__ is not None

class TestRandomSeries:
    def test_random_bounds(self):
        assert all(-5 <= x <= 5 for x in random_series(100, -5, 5, seed=0))
        assert random_series(20, seed=1) != random_series(20, seed=2)
        with pytest.raises(ValueError, match='low должно быть меньше high'):
            random_series(5, 10, 5)
        with pytest.raises(ValueError):
            random_series(0)

class TestSineSeries:
    def test_sine(self):
        assert sine_series(20, seed=1) == sine_series(20, seed=999)
        assert all(abs(x) <= 2 + 1e-9 for x in sine_series(100, amplitude=2))
        assert sine_series(30, noise=.5, seed=7) == sine_series(30, noise=.5, seed=7)

class TestTrendSeries:
    def test_trend(self):
        assert trend_series(5, step=2) == [0, 2, 4, 6, 8]
        assert trend_series(10, noise=.5, seed=3) == trend_series(10, noise=.5, seed=3)

class TestVariant5:
    def test_variant5_generator(self):
        data = integer_series()
        assert len(data) == 2000
        assert all(type(x) is int and -50 <= x <= 50 for x in data)
        assert data == integer_series(seed=42)
        assert data != integer_series(seed=43)

    @pytest.mark.parametrize('generator', [integer_series, random_series, sine_series, trend_series])
    def test_length_and_seed(self, generator):
        assert len(generator(20, seed=42)) == 20
        assert generator(20, seed=42) == generator(20, seed=42)
