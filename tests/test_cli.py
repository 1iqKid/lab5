import subprocess
import sys
import os
from pathlib import Path
import pytest
ROOT=Path(__file__).resolve().parent.parent

def run_cli(*args):
    return subprocess.run([sys.executable,str(ROOT/'main.py'),*args],capture_output=True,text=True,encoding='utf-8',env={**os.environ,'PYTHONIOENCODING':'utf-8'},cwd=ROOT,timeout=30)


class TestCLI:
    @pytest.mark.parametrize('kind',['integer','random','sine','trend'])
    def test_kinds(self, kind):
        r=run_cli('--kind',kind,'--n','20','--window','3')
        assert r.returncode==0,r.stderr
        assert 'Среднее' in r.stdout and 'SMA' in r.stdout

    def test_defaults(self):
        assert run_cli().returncode==0

    @pytest.mark.parametrize('args,code',[(('--kind','foo'),2),(('--n','-5'),1),(('--window','0'),1),(('--alpha','2'),1)])
    def test_invalid_flags(self, args,code):
        r=run_cli(*args)
        assert r.returncode==code
        if code==1:
            assert 'Ошибка' in r.stderr

    def test_benchmark(self):
        r=run_cli('--n','50','--window','5','--benchmark')
        assert r.returncode==0 and 'list' in r.stdout and 'deque' in r.stdout

    def test_variant5_output(self, tmp_path):
        path=tmp_path/'known.txt'
        path.write_text('-2\n0\n2\n4\n',encoding='utf-8')
        r=run_cli('--load',str(path),'--window','2')
        assert r.returncode==0,r.stderr
        for expected in ('Отрицательные: 1','Нулевые: 1','Положительные: 2'):
            assert expected in r.stdout

class TestCLIIO:
    def test_save_load(self, tmp_path):
        path=tmp_path/'series.json'
        assert run_cli('--kind','sine','--n','10','--save',str(path)).returncode==0
        assert path.exists()
        assert run_cli('--load',str(path),'--window','3').returncode==0

    def test_missing(self, tmp_path):
        assert run_cli('--load',str(tmp_path/'missing.json')).returncode==1
