import pytest

def divide(x, y):
    # y が 0 の場合に ZeroDivisionError を発生させる
    if y == 0:
        raise ZeroDivisionError("division by zero")
    return x / y

def test_divide_by_zero():
    # divide(4, 0) を呼び出すと ZeroDivisionError が発生することをテスト
    with pytest.raises(ZeroDivisionError):
        result = divide(4, 0)