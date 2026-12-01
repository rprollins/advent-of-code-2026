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


def solution(input: Iterable[int], n: int) -> int:
    return reduce(mul, [x[0] for x in Counter(input).most_common(n)])


def main() -> int:
    parser = ArgumentParser()
    parser.add_argument("n", type=int)
    parser.add_argument("file", type=Path)

    args = parser.parse_args()

    numbers = inputs_from_file(args.file)
    result = solution(numbers, args.n)

    print(result)
    return 0
