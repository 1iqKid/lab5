import pytest
from num_series.stats import mean, median, spread, summarize, sign_counts


class TestMean:
    @pytest.mark.parametrize('data,expected', [([1],1),([1,2,3],2),([1,2,3,4],2.5),([-5,5],0),([0,0,0],0),([.1,.2,.3],.2)])
    def test_mean(self, data, expected):
        assert mean(data) == pytest.approx(expected)

class TestMedian:
    @pytest.mark.parametrize('data,expected', [([1],1),([1,2,3],2),([3,1,2],2),([1,2,3,4],2.5),([4,1,3,2],2.5),([-3,-1,-2],-2),([0]*4,0),([1,2,3,4,1000],3)])
    def test_median(self, data, expected):
        assert median(data) == pytest.approx(expected)

class TestSpread:
    @pytest.mark.parametrize('data,expected', [([5],0),([1,2,3],2),([-10,10],20),([0]*3,0)])
    def test_spread(self, data, expected):
        assert spread(data) == expected

class TestSummarize:
    def test_summarize(self):
        assert summarize([1,2,3,4,5]) == dict(count=5,mean=3,median=3,spread=4,min=1,max=5,negative=0,zero=0,positive=5)

    @pytest.mark.parametrize('func', [mean, median, spread, summarize, sign_counts])
    def test_empty(self, func):
        with pytest.raises(ValueError, match='пуст'):
            func([])

class TestVariant5:
    @pytest.mark.parametrize('data,expected', [([-2,0,2,4],(1,1,2)),([-5,-1,-3],(3,0,0)),([0,0,0],(0,3,0)),([1,2,3],(0,0,3))])
    def test_sign_counts(self, data, expected):
        assert sign_counts(data) == dict(zip(('negative','zero','positive'), expected))
