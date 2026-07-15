#学习 @pytest.mark.parametrize 的用法
import pytest

'''test_data =[
    ("重庆市","500000","渝"),
    ("北京市","110000","京"),
    ("天津市","210000","津")]
'''
test_data = [
    (1,2,3),
    (4,5,9),
    (-2,6,4)
]
@pytest.mark.parametrize(
    "a,b,c",test_data,ids=["add1","add2","add3"])
def test_print(a,b,c):
    assert a +b == c