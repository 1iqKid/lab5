"""Автономная самопроверка без pytest."""
import random
import traceback
from tempfile import TemporaryDirectory
from pathlib import Path
from num_series import *
from main import export_series_csv
from num_series.generator import _validate_n
_CHECKS = []

def check(name):
    """Декоратор регистрирует функцию проверки."""
    def wrap(fn):
        _CHECKS.append((name, fn))
        return fn
    return wrap

def _approx(a, b, eps=1e-9):
    if isinstance(a, list):
        return len(a) == len(b) and all(_approx(x,y,eps) for x,y in zip(a,b))
    return abs(a-b) <= eps

def _raises(fn, exc_type=ValueError):
    try:
        fn()
    except exc_type:
        return True
    return False

@check('mean: базовые случаи')
def check_mean():
    assert _approx(mean([1,2,3]),2) and _approx(mean([1,2,3,4]),2.5)

@check('mean: пустой ряд')
def check_empty():
    assert _raises(lambda: mean([]))

@check('median: чётность и выбросы')
def check_median():
    assert median([3,1,2]) == 2 and median([1,2,3,4]) == 2.5
    assert median([1,2,3,4,1000]) == 3

@check('spread и summarize')
def check_summary():
    assert spread([-5,5]) == 10
    assert summarize([1,2,3,4,5]) == dict(count=5,mean=3,median=3,spread=4,min=1,max=5,negative=0,zero=0,positive=5)

@check('SMA: сравнение с наивной формулой')
def check_sma():
    assert simple_moving_average([1,2,3,4,5],3) == [2,3,4]
    rng=random.Random(0)
    data=[rng.uniform(-10,10) for _ in range(50)]
    w=7
    assert _approx(simple_moving_average(data,w),[sum(data[i:i+w])/w for i in range(len(data)-w+1)])

@check('SMA deque: совпадение с list')
def check_deque():
    data=integer_series(60)
    assert _approx(simple_moving_average_deque(data,5),simple_moving_average(data,5))

@check('SMA/CMA/EMA: ошибки')
def check_errors():
    assert _raises(lambda: simple_moving_average([1,2,3],0))
    assert _raises(lambda: simple_moving_average([1,2],5))
    assert _raises(lambda: centered_moving_average([1,2,3,4],2))
    assert _raises(lambda: exponential_moving_average([1,2],0))
    assert _raises(lambda: exponential_moving_average([1,2],1.5))

@check('Генераторы: seed и валидация n')
def check_generators():
    for fn in (random_series,sine_series,trend_series,integer_series):
        assert fn(10,seed=42)==fn(10,seed=42)
    for bad in (-1,0,3.5,'abc',None,[5]):
        assert _raises(lambda: _validate_n(bad))

@check('Вариант 5: тип, диапазон и длина')
def check_variant():
    data=integer_series()
    assert len(data)==2000 and all(type(x) is int and -50<=x<=50 for x in data)

@check('Вариант 5: подсчёт знаков')
def check_signs():
    assert sign_counts([-2,0,2,4])==dict(negative=1,zero=1,positive=2)
    assert sign_counts([-1,-2])==dict(negative=2,zero=0,positive=0)
    assert sign_counts([0,0])==dict(negative=0,zero=2,positive=0)

@check('Вариант 5: k=1 и k=2')
def check_edges():
    for fn in (simple_moving_average,simple_moving_average_deque):
        assert fn([-2,0,2,4],1)==[-2,0,2,4]
        assert fn([-2,0,2,4],2)==[-1,1,3]

@check('JSON и CSV: запись и чтение')
def check_io():
    with TemporaryDirectory() as folder:
        j=Path(folder)/'series.json'
        c=Path(folder)/'series.csv'
        save_series_json([-2,0,2,4],j)
        export_series_csv(c,[-2,0,2,4])
        assert load_series_auto(j)==load_series_auto(c)==[-2,0,2,4]

def main():
    passed=0
    for name,fn in _CHECKS:
        try:
            fn()
        except Exception:
            print('FAIL',name)
            traceback.print_exc()
        else:
            passed+=1
            print('OK',name)
    failed=len(_CHECKS)-passed
    print(f'Итог: {passed}/{len(_CHECKS)} прошло, {failed} упало.')
    return 1 if failed else 0

if __name__=='__main__':
    raise SystemExit(main())
