import pytest

from calculator.operations import (
    add,
    subtract,
    multiply,
    divide
)


# Basic tests

def test_add():
    assert add(10, 5) == 15


def test_subtract():
    assert subtract(10, 5) == 5


def test_multiply():
    assert multiply(10, 5) == 50


def test_divide():
    assert divide(10, 5) == 2


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)


# Edge case tests

def test_add_negative_numbers():
    assert add(-5, -3) == -8


def test_add_zero():
    assert add(10, 0) == 10


def test_multiply_by_zero():
    assert multiply(10, 0) == 0


def test_divide_negative_numbers():
    assert divide(-10, 2) == -5


def test_subtract_negative_numbers():
    assert subtract(10, -5) == 15