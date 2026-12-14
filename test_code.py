
import pytest

from main import bubble_sort, sum_of_squares

//testing commit
@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([3, 1, 2, 1], [1, 1, 2, 3]),
        ([-5, 0, -2, 4], [-5, -2, 0, 4]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ([0, 4, -3], 25),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
