import pytest

from advent_of_code_2026.day02 import (
    distance,
    main,
    maximum_distance,
    waypoints_from_file,
    Robot,
    Waypoint,
)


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


test_cases = [
    (
        [
            Waypoint.ORANGE,
            Waypoint.BLUE,
            Waypoint.BLUE,
            Waypoint.VIOLET,
            Waypoint.BLUE,
        ],
        16,
        25,
    ),
    (
        [
            Waypoint.RED,
            Waypoint.ORANGE,
            Waypoint.YELLOW,
            Waypoint.GREEN,
            Waypoint.BLUE,
            Waypoint.VIOLET,
        ],
        11,
        31,
    ),
    (
        [
            Waypoint.VIOLET,
            Waypoint.BLUE,
            Waypoint.GREEN,
            Waypoint.YELLOW,
            Waypoint.ORANGE,
            Waypoint.RED,
        ],
        30,
        31,
    ),
    (
        [
            Waypoint.VIOLET,
            Waypoint.VIOLET,
            Waypoint.VIOLET,
            Waypoint.VIOLET,
            Waypoint.VIOLET,
            Waypoint.VIOLET,
        ],
        35,
        35,
    ),
]


@pytest.mark.parametrize("waypoints,distance", [(c[0], c[1]) for c in test_cases])
def test_move_robot(waypoints, distance):
    robot = Robot()
    for w in waypoints:
        robot.move(w)
    assert robot.waypoint == waypoints[-1]
    assert robot.distance == distance


@pytest.mark.parametrize("waypoints,distance", [(c[0], c[2]) for c in test_cases])
def test_maximum_distance(waypoints, distance):
    assert maximum_distance(waypoints) == distance


@pytest.fixture
def input_file(tmp_path):
    filepath = tmp_path / "input.txt"
    with open(filepath, "w") as fs:
        fs.write("obbvb\n")
    return filepath


def test_waypoints_from_file(input_file):
    assert list(waypoints_from_file(input_file)) == [
        Waypoint.ORANGE,
        Waypoint.BLUE,
        Waypoint.BLUE,
        Waypoint.VIOLET,
        Waypoint.BLUE,
    ]


def test_main(input_file, monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["day02", str(input_file)])
    exit_code = main()
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == "16\n25\n"
