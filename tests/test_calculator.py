
import pytest

from calculator.operations import add, divide, multiply, subtract


def test_add() -> None:
    assert add(10, 5) == 15


def test_subtract() -> None:
    assert subtract(10, 5) == 5


def test_multiply() -> None:
    assert multiply(10, 5) == 50


def test_divide() -> None:
    assert divide(10, 5) == 2


def test_divide_by_zero() -> None:
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)


def test_add_negative_numbers() -> None:
    assert add(-10, -5) == -15


def test_subtract_negative_numbers() -> None:
    assert subtract(-10, -5) == -5


def test_multiply_negative_numbers() -> None:
    assert multiply(-10, -5) == 50


def test_divide_negative_numbers() -> None:
    assert divide(-10, 5) == -2


def test_add_zero() -> None:
    assert add(10, 0) == 10


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (1, 2, 3),
        (5, 5, 10),
        (-1, 1, 0),
        (100, 200, 300),
        (0, 0, 0),
    ],
)
def test_add_parametrized(a: int, b: int, expected: int) -> None:
    assert add(a, b) == expected


@pytest.fixture(scope="module")
def sample_numbers() -> tuple[int, int]:
    return 20, 10


def test_add_with_fixture(sample_numbers: tuple[int, int]) -> None:
    a, b = sample_numbers
    assert add(a, b) == 30


def test_subtract_with_fixture(sample_numbers: tuple[int, int]) -> None:
    a, b = sample_numbers
    assert subtract(a, b) == 10


def test_multiply_with_fixture(sample_numbers: tuple[int, int]) -> None:
    a, b = sample_numbers
    assert multiply(a, b) == 200


def test_divide_with_fixture(sample_numbers: tuple[int, int]) -> None:
    a, b = sample_numbers
    assert divide(a, b) == 2
