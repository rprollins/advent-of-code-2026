import pytest

from advent_of_code_2026.day01 import main, solution


@pytest.fixture()
def input_list():
    return [1, 1, 2, 3, 4, 4, 4, 5, 6, 7, 7, 8, 9]


def test_main():
    assert main() is None


@pytest.mark.parametrize("n,result", [(1, 4), (2, 4), (3, 28)])
def test_solution(input_list, n, result):
    assert solution(input_list, n) == result
