from argparse import ArgumentParser
from dataclasses import dataclass
from enum import IntEnum
from pathlib import Path
from typing import Iterable


class Waypoint(IntEnum):
    RED = 0
    ORANGE = 1
    YELLOW = 2
    GREEN = 3
    BLUE = 4
    VIOLET = 5


def distance(start: Waypoint, end: Waypoint):
    return 1 + (5 + end - start) % 6


@dataclass
class Robot:
    waypoint: Waypoint = Waypoint.RED
    distance: int = 0

    def move(self, waypoint: Waypoint) -> None:
        self.distance += distance(self.waypoint, waypoint)
        self.waypoint = waypoint


_FROM_FILE = {
    "r": Waypoint.RED,
    "o": Waypoint.ORANGE,
    "y": Waypoint.YELLOW,
    "g": Waypoint.GREEN,
    "b": Waypoint.BLUE,
    "v": Waypoint.VIOLET,
}


def waypoints_from_file(filepath: Path) -> Iterable[Waypoint]:
    with open(filepath, "r") as fs:
        return [_FROM_FILE[c] for c in fs.readline() if c != "\n"]


def main() -> int:
    parser = ArgumentParser()
    parser.add_argument("file", type=Path)

    args = parser.parse_args()

    robot = Robot()
    for w in waypoints_from_file(args.file):
        robot.move(w)

    print(robot.distance)
    return 0
