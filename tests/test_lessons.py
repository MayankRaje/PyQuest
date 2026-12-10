import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"game"))
import pytest
from engine import run, ChallengeError
from lessons import LESSONS, check, choice_code

@pytest.mark.parametrize("i",range(5))
def test_solution(i):
    assert check(i,LESSONS[i].solution)[0]
@pytest.mark.parametrize("i",range(5))
def test_starter(i):
    assert not check(i,LESSONS[i].starter)[0]
@pytest.mark.parametrize("i",range(5))
def test_guided(i):
    assert sum(check(i,choice_code(i,c))[0] for c in LESSONS[i].choices)==1
@pytest.mark.parametrize("code",["import os","open('secret')","__import__('os')","while True: pass","print((1).__class__)","for i in range(999):\n    print(i)","if False:\n    import os","print('x'*100000)","for i in range(20):\n    for j in range(20):\n        print(i)"])
def test_rejected(code):
    with pytest.raises(ChallengeError):run(code)
def test_hardcoded():
    assert not check(1,"print(5)")[0]
    assert not check(2,'has_key = True\nif has_key:\n    print("Open")')[0]
    assert not check(3,'print("Jump")\nprint("Jump")\nprint("Jump")')[0]
