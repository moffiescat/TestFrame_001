import pytest
from common.calculator import Calculator

@pytest.fixture(scope = "module")
def calc():
    calculator = Calculator()
    yield calculator

def test_add(calc):
    assert calc.add(1, 2) == 3  # 断言：预期结果是3
    assert calc.add(-1, -1) == -2
    assert calc.add(0, 0) == 0

# 测试减法
def test_subtract(calc):
    assert calc.subtract(5, 3) == 2
    assert calc.subtract(3, 5) == -2

# 测试乘法
def test_multiply(calc):
    assert calc.multiply(2, 3) == 6
    assert calc.multiply(0, 100) == 0

def test_divide(calc):
    assert calc.divide(6,3) == 2
    assert calc.divide(5,2) == 2.5
    with pytest.raises(ValueError,match="除数不能为0"):
        calc.divide(10,0)