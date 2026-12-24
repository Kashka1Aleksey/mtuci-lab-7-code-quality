import pytest

from calculations import (
    calculate_average,
    count_positive,
    find_max,
)


def test_calculate_average():
    assert calculate_average([10, 20, 30]) == 20
    assert calculate_average([2, 4, 6, 8]) == 5


def test_find_max():
    assert find_max([-10, -5, -20]) == -5
    assert find_max([1, 5, 3, 9]) == 9


def test_count_positive():
    assert count_positive([-1, 0, 1]) == 1
    assert count_positive([2, 4, 6]) == 3


def test_calculate_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])
