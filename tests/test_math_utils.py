from src.math_utils import multiply
import pytest

@pytest.mark.parametrize("a, b, expected", [
    (2,2,4),
    (3,5,15),
    (-3,5,-15),
    (-3, -5,15)
]   )
def test_multiply(a: int, b: int, expected: int):
    assert multiply(a, b) == expected, "фунцция отработала неправильно"