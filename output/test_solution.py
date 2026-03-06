import pytest
from solution import fibonacci


# ✅ 正常场景
def test_fibonacci_normal():
    assert fibonacci(2) == 1
    assert fibonacci(3) == 2
    assert fibonacci(4) == 3
    assert fibonacci(5) == 5
    assert fibonacci(6) == 8
    assert fibonacci(10) == 55

# ✅ 边界场景
def test_fibonacci_boundary():
    assert fibonacci(0) == 0   # 最小值
    assert fibonacci(1) == 1   # 第二小值
    assert fibonacci(20) == 6765  # 较大值

# ✅ 异常场景
def test_fibonacci_negative():
    with pytest.raises(ValueError):
        fibonacci(-1)

def test_fibonacci_invalid_type():
    with pytest.raises(TypeError):
        fibonacci(1.5)
    with pytest.raises(TypeError):
        fibonacci("5")
