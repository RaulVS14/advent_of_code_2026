import pytest

from day_4.day_4 import (
    find_minimal_sequence_length,
    get_total_instruction_count,
    is_valid_sequence_length,
)


class TestDay4:
    @pytest.mark.parametrize(
        "input_data,expected",
        [
            ("rgbrgbrgbr", 3),
            ("?rv", 2),
            ("o??v???y", 5),
            ("??bg?v??", 4),
            ("??b?????", 1),
            ("???", 1),
            (
                "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r",
                16,
            ),
        ],
    )
    def test_instruction_count(self, input_data, expected):
        assert find_minimal_sequence_length(input_data) == expected

    def test_total_instruction_count(self):
        input_data = [
            "rgbrgbrgbr",
            "?rv",
            "??bg?v??",
            "o??v???y",
            "??b?????",
            "???",
        ]
        assert get_total_instruction_count(input_data) == 16

    @pytest.mark.parametrize(
        "input_data,sequence_length",
        [
            ("rgbrgbrgbr", 3),
            ("?rv", 2),
            ("o??v???y", 5),
            ("??bg?v??", 4),
            ("??b?????", 1),
            ("???", 1),
        ],
    )
    def test_is_valid_sequence_length(self, input_data, sequence_length):
        result = is_valid_sequence_length(input_data, sequence_length)
        assert result
