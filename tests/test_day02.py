import pytest

from advent_of_code_2026.day02 import distance, Waypoint


@pytest.mark.parametrize(
    "start,distances",
    [
        (Waypoint.RED, [6, 1, 2, 3, 4, 5]),
        (Waypoint.ORANGE, [5, 6, 1, 2, 3, 4]),
        (Waypoint.YELLOW, [4, 5, 6, 1, 2, 3]),
        (Waypoint.GREEN, [3, 4, 5, 6, 1, 2]),
        (Waypoint.BLUE, [2, 3, 4, 5, 6, 1, 2]),
        (Waypoint.VIOLET, [1, 2, 3, 4, 5, 6]),
    ],
)
def test_distance(start, distances):
    assert distance(start, Waypoint.RED) == distances[0]
    assert distance(start, Waypoint.ORANGE) == distances[1]
    assert distance(start, Waypoint.YELLOW) == distances[2]
    assert distance(start, Waypoint.GREEN) == distances[3]
    assert distance(start, Waypoint.BLUE) == distances[4]
    assert distance(start, Waypoint.VIOLET) == distances[5]
