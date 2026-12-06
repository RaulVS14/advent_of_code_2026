import pytest

from day_6.day_6 import (
    Coordinate,
    format_data,
    get_candidates,
    get_coordinates,
    get_distances_from_coordinates,
    get_distances_from_point,
    get_grid_center,
    manhattan_distance,
)


class TestDay6:
    @pytest.fixture
    def formatted_data(self):
        return {
            "1": {"3", "6", "4"},
            "2": {"5", "9"},
            "3": {"8", "1"},
            "4": {"1", "9"},
            "5": {"6", "7", "2"},
            "6": {"8", "1", "5", "9"},
            "7": {"8", "5"},
            "8": {"6", "3", "7"},
            "9": {"6", "4", "2"},
        }

    def test_format_data(self, formatted_data):
        input_data = [
            "7 - 8",
            "6 - 9, 8",
            "1 - 4, 6",
            "5 - 7, 6, 2",
            "9 - 2, 4",
            "3 - 1",
            "8 - 3",
        ]
        assert format_data(input_data) == formatted_data

    def test_get_grid_center(self, formatted_data):
        assert get_grid_center(formatted_data) == "6"

    def test_get_candidates(self):
        candidates = get_candidates(1, Coordinate(0, 0))
        assert candidates == {
            Coordinate(x=-1, y=0),
            Coordinate(x=1, y=0),
            Coordinate(x=0, y=-1),
            Coordinate(x=0, y=1),
        }

    def test_get_distances_from_point(self, formatted_data):
        distances = get_distances_from_point(formatted_data, "1")

        assert distances == {
            "1": 0,
            "2": 3,
            "3": 1,
            "4": 1,
            "5": 2,
            "6": 1,
            "7": 3,
            "8": 2,
            "9": 2,
        }

    def test_get_manhattan_distance(self):
        distance = manhattan_distance(Coordinate(0, 0), Coordinate(4, 5))
        assert distance == 9

    def test_get_light_distances(self, formatted_data):
        given_coordinates = {
            "1": Coordinate(11, 20),
            "2": Coordinate(10, 22),
            "3": Coordinate(12, 20),
        }
        distances = get_distances_from_coordinates(formatted_data, given_coordinates)
        assert distances["1"]["1"] == 0
        assert distances["1"]["2"] == 3
        assert distances["1"]["3"] == 1

    def test_get_coordinates(self, formatted_data):
        given_coordinates = {
            "1": Coordinate(11, 20),
            "2": Coordinate(10, 22),
            "3": Coordinate(12, 20),
        }
        distances = get_distances_from_coordinates(formatted_data, given_coordinates)
        coordinates = get_coordinates(formatted_data, distances, given_coordinates)
        coordinate = coordinates["7"].pop()
        assert coordinate.x == 12
        assert coordinate.y == 22
