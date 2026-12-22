import pytest
from att import add_num,sub_num,mul_num,div_num

def test_add_num():
    assert add_num(1,2) == 3

def test_sub_num():
    assert sub_num(1,2) == 1

def test_mul_num():
    assert mul_num(1,2) == 2

def test_div_num():
    assert div_num(1,2) == 0.5
def add_num(a,b):
    return a + b

def sub_num(a,b):
    return abs(a - b)

def mul_num(a,b):
    return a*b

def div_num(a,b):
    return a/b