import pytest
from num_series.io_json import save_series_json, load_series_json


class TestSaveAndLoadJSON:
    def test_roundtrip(self, tmp_path):
        path = tmp_path/'subdir'/'series.json'
        original = [1,2.5,-3.75,4]
        save_series_json(original,path,meta={'kind':'sine','seed':42})
        assert path.exists()
        data,meta = load_series_json(path,with_meta=True)
        assert data == pytest.approx(original)
        assert meta['kind']=='sine' and meta['seed']==42 and meta['n']==4 and 'created' in meta

    def test_bare(self, tmp_path):
        path = tmp_path/'bare.json'
        path.write_text('[10,20.5,-5]',encoding='utf-8')
        assert load_series_json(path,with_meta=True)==([10,20.5,-5],{})

    @pytest.mark.parametrize('data,match',[([], 'пуст'),([1,'two',3],'не является числом'),([1,True,3],'не является числом'),([None],'не является числом')])
    def test_invalid_save(self, tmp_path,data,match):
        with pytest.raises(ValueError,match=match):
            save_series_json(data,tmp_path/'bad.json')

    @pytest.mark.parametrize('content,match',[('{not valid json','корректным JSON'),('{"meta":{}}',"нет поля 'data'"),('{"data":[]}','пуст')])
    def test_invalid_load(self, tmp_path,content,match):
        path=tmp_path/'bad.json'
        path.write_text(content,encoding='utf-8')
        with pytest.raises(ValueError,match=match):
            load_series_json(path)

    def test_missing(self, tmp_path):
        with pytest.raises(ValueError,match='не найден'):
            load_series_json(tmp_path/'missing.json')
