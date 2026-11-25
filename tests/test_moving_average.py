import random
import pytest
from num_series.moving_average import simple_moving_average as sma, centered_moving_average as cma, exponential_moving_average as ema, benchmark_moving_average


class TestSimpleMovingAverage:
    @pytest.mark.parametrize('data,w,expected', [([1,2,3],3,[2]),([1,2,3,4,5],3,[2,3,4]),([1,2.5,-3,4],1,[1,2.5,-3,4]),([-2,0,2,4],2,[-1,1,3]),([5]*10,3,[5]*8)])
    def test_sma(self, data,w,expected):
        assert sma(data,w) == pytest.approx(expected)

    def test_matches_naive(self):
        rng = random.Random(0)
        data = [rng.uniform(-10,10) for _ in range(50)]
        for w in (1,2,7,50):
            expected = [sum(data[i:i+w])/w for i in range(len(data)-w+1)]
            assert sma(data,w) == pytest.approx(expected)

    @pytest.mark.parametrize('w',range(1,11))
    def test_output_length(self, w):
        assert len(sma(list(range(10)),w)) == 11-w

    @pytest.mark.parametrize('w',[0,-1,1.5,True,5])
    def test_bad_window(self, w):
        with pytest.raises(ValueError):
            sma([1,2,3],w)

    def test_empty_sma(self):
        with pytest.raises(ValueError):
            sma([],1)

class TestCenteredMovingAverage:
    def test_cma(self):
        assert cma([1,2,3,4,5],3) == [2,3,4]
        with pytest.raises(ValueError, match='нечётное'):
            cma([1,2,3,4],2)

class TestExponentialMovingAverage:
    def test_ema(self):
        assert ema([1,2,3],.5) == pytest.approx([1,1.5,2.25])
        assert ema([1,5,-2,3],1) == [1,5,-2,3]

    @pytest.mark.parametrize('alpha',[0,-.2,1.5])
    def test_bad_alpha(self, alpha):
        with pytest.raises(ValueError):
            ema([1,2,3],alpha)

    def test_empty_ema(self):
        with pytest.raises(ValueError):
            ema([], .5)

class TestBenchmarkMovingAverage:
    def test_benchmark(self):
        result = benchmark_moving_average(list(range(100)),5,10)
        assert set(result) == {'list','deque'}
        assert all(x >= 0 for x in result.values())
        with pytest.raises(ValueError):
            benchmark_moving_average([1,2],5,5)
