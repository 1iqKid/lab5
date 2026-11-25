import pytest
from num_series.io_file import load_series_txt,load_series_csv,load_series_auto
from main import export_series_csv
from num_series.io_json import save_series_json


class TestLoadSeriesTxt:
    def test_txt(self, tmp_path):
        p=tmp_path/'data.txt'
        p.write_text('# комментарий\n\n1.5\n-2\n3.25\n',encoding='utf-8')
        assert load_series_txt(p)==[1.5,-2,3.25]

    def test_bad_txt(self, tmp_path):
        p=tmp_path/'bad.txt'
        p.write_text('1\n2\nabc\n',encoding='utf-8')
        with pytest.raises(ValueError,match=':3:'):
            load_series_txt(p)

    def test_empty_txt(self, tmp_path):
        p=tmp_path/'empty.txt'
        p.write_text('# комментарий\n\n',encoding='utf-8')
        with pytest.raises(ValueError,match='не содержит чисел'):
            load_series_txt(p)

class TestLoadSeriesCsv:
    def test_csv(self, tmp_path):
        p=tmp_path/'data.csv'
        p.write_text('value1,value2\n1.0, 2.5\n3.0; 4.5\n',encoding='utf-8')
        assert load_series_csv(p)==[1,2.5,3,4.5]

    def test_bad_csv(self, tmp_path):
        p=tmp_path/'bad.csv'
        p.write_text('1,2\n3,oops\n',encoding='utf-8')
        with pytest.raises(ValueError,match=':2:'):
            load_series_csv(p)

    def test_missing_csv(self, tmp_path):
        with pytest.raises(ValueError,match='не найден'):
            load_series_csv(tmp_path/'absent.csv')

    def test_export_roundtrip(self, tmp_path):
        p=tmp_path/'nested'/'series.csv'
        export_series_csv(p,[-2,0,2,4])
        assert load_series_csv(p)==[-2,0,2,4]

class TestLoadSeriesAuto:
    def test_auto(self, tmp_path):
        j,t,c=[tmp_path/f's.{ext}' for ext in ('json','txt','csv')]
        save_series_json([1,2],j)
        t.write_text('3\n4\n',encoding='utf-8')
        c.write_text('5,6\n',encoding='utf-8')
        assert [load_series_auto(p) for p in (j,t,c)]==[[1,2],[3,4],[5,6]]
