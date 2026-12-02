from enum import IntEnum


class Waypoint(IntEnum):
    RED = 0
    ORANGE = 1
    YELLOW = 2
    GREEN = 3
    BLUE = 4
    VIOLET = 5


def distance(start: Waypoint, end: Waypoint):
    return 1 + (5 + end - start) % 6
