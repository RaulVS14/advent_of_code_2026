import pytest

from day_2.day_2 import get_distance, get_furthest_distance


class TestDay2:
    @pytest.mark.parametrize(
        "program, expected",
        [
            ("obbvb", 16),
            ("roygbv", 11),
            ("vbgyor", 30),
            ("vvvvvv", 35),
        ],
    )
    def test_robot_instructions(self, program, expected):
        assert get_distance(program) == expected

    @pytest.mark.parametrize(
        "program, expected",
        [
            ("rybryb", 32),
            ("vrvbvg", 33),
            ("groovyyoyo", 55),
            ("roygbvroygbvroygbv", 103),
        ],
    )
    def test_get_longest_distance(self, program, expected) -> int:
        assert get_furthest_distance(program) == expected

    @pytest.mark.parametrize(
        "program, expected",
        [
            ("r", 6),
            ("oo", 7),
            ("yy", 8),
            ("gg", 9),
            ("bb", 10),
            ("vv", 11),
        ],
    )
    def test_letter_distances(self, program, expected):
        assert get_distance(program) == expected
