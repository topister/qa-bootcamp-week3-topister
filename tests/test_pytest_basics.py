from pytest_basics import get_weather, add, divide, is_prime
import pytest
def test_get_weather():
    assert get_weather(-5) == "Freezing"
    assert get_weather(10) == "Cold"
    assert get_weather(25) == "Warm"
    assert get_weather(35) == "Hot"

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_divide():
        with pytest.raises(ValueError, match="Cannot divide by zero"):

            divide(10, 0)


@pytest.mark.parametrize("num, expected", [
    (2, True),
    (3, True),
    (4, False),
    (5, True),
    (6, False),
])
def test_is_prime(num, expected):
    assert is_prime(num) == expected
    