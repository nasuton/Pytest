import pytest

# テスト対象の関数
def is_even(n: int) -> bool:
    # 偶数かどうかを判定
    return (n % 2) == 0

# 複数の入力値と期待値をパラメータとして与える
@pytest.mark.parametrize("val, result", [
    (2, True),
    (3, False),
    (0, True),
    (-1, False),
])

def test_is_even(val, result):
    assert is_even(val) == result