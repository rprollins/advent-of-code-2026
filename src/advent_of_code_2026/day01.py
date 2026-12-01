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


def main() -> None:
    print("Hello from advent-of-code-2026!")
