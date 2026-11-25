import random
import pytest
from num_series.moving_average import simple_moving_average as sma, centered_moving_average as cma, exponential_moving_average as ema
from num_series.deque_average import simple_moving_average_deque as dsma, centered_moving_average_deque as dcma, exponential_moving_average_deque as dema


class TestDequeMovingAverage:
    @pytest.mark.parametrize('w',[1,2,3,7,25,200])
    def test_sma_matches_list(self, w):
        rng = random.Random(42)
        data = [rng.uniform(-100,100) for _ in range(200)]
        assert dsma(data,w) == pytest.approx(sma(data,w))

    @pytest.mark.parametrize('w',[1,3,5,11])
    def test_cma_matches_list(self, w):
        rng = random.Random(7)
        data = [rng.uniform(-50,50) for _ in range(60)]
        assert dcma(data,w) == pytest.approx(cma(data,w))

    @pytest.mark.parametrize('alpha',[.1,.3,.7,1])
    def test_ema_matches_list(self, alpha):
        rng = random.Random(13)
        data = [rng.uniform(-10,10) for _ in range(80)]
        assert dema(data,alpha) == pytest.approx(ema(data,alpha))

    @pytest.mark.parametrize('w,expected',[(1,[-2,0,2,4]),(2,[-1,1,3]),(3,[0,2])])
    def test_variant_edges(self, w,expected):
        assert dsma([-2,0,2,4],w) == expected
        assert sma([-2,0,2,4],w) == expected

    def test_errors(self):
        with pytest.raises(ValueError,match='нечётн'):
            dcma([1,2,3,4],2)
        with pytest.raises(ValueError,match='пуст'):
            dsma([],3)
        with pytest.raises(ValueError,match='больше длины'):
            dsma([1,2],5)
        with pytest.raises(ValueError):
            dema([1,2,3],0)
