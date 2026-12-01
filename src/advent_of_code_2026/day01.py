from collections import Counter
from functools import reduce
from operator import mul
from typing import Iterable


def solution(input: Iterable[int], n: int) -> int:
    return reduce(mul, [x[0] for x in Counter(input).most_common(n)])


def main() -> None:
    print("Hello from advent-of-code-2026!")
