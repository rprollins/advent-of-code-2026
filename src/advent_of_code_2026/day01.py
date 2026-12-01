from argparse import ArgumentParser
from collections import Counter
from functools import reduce
from operator import mul
from pathlib import Path
from typing import Iterable


def inputs_from_file(filepath: Path) -> Iterable[int]:
    with open(filepath, "r") as fs:
        for line in fs.readlines():
            yield int(line)


def _solution(input: Iterable[int], n: int, reverse: bool) -> int:
    counter = Counter(input)
    most_common = [
        x for x, _ in sorted(counter.items(), key=lambda x: x[1], reverse=reverse)
    ]
    return reduce(mul, most_common[:n])


def solution_most_common(input: Iterable[int], n: int) -> int:
    return _solution(input, n, reverse=True)


def solution_least_common(input: Iterable[int], n: int) -> int:
    return _solution(input, n, reverse=False)


def main() -> int:
    parser = ArgumentParser()
    parser.add_argument("order", choices=["most_common", "least_common"])
    parser.add_argument("n", type=int)
    parser.add_argument("file", type=Path)

    args = parser.parse_args()

    numbers = inputs_from_file(args.file)
    if args.order == "most_common":
        result = solution_most_common(numbers, args.n)
    if args.order == "least_common":
        result = solution_least_common(numbers, args.n)

    print(result)
    return 0
