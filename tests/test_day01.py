import pytest

from advent_of_code_2026.day01 import (
    inputs_from_file,
    main,
    solution_least_common,
    solution_most_common,
)


@pytest.fixture()
def input_list():
    return [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 5]


@pytest.fixture()
def input_file(tmp_path, input_list):
    filepath = tmp_path / "input.txt"
    with open(filepath, "w") as fs:
        fs.writelines(f"{n}\n" for n in input_list)
    return filepath


@pytest.mark.parametrize("order, result", [("most_common", 60), ("least_common", 6)])
def test_main(order, result, input_file, monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["day01", order, str(3), str(input_file)])
    exit_code = main()
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == f"{result}\n"


@pytest.mark.parametrize("n,result", [(1, 5), (2, 20), (3, 60)])
def test_solution_most_common(input_list, n, result):
    assert solution_most_common(input_list, n) == result


@pytest.mark.parametrize("n,result", [(1, 1), (2, 2), (3, 6)])
def test_solution_least_common(input_list, n, result):
    assert solution_least_common(input_list, n) == result


def test_inputs(input_file, input_list):
    assert list(inputs_from_file(input_file)) == input_list
