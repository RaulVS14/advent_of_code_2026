import pytest

from day_5.day_5 import (
    get_action_result,
    get_amounts_for_steps,
    get_amounts_for_steps_unlimited,
    get_instructions_value,
    get_octal_value,
)


class TestDay5:
    @pytest.mark.parametrize(
        ("instructions", "expected"),
        [
            ("", 0),
            ("[9][oct][bksp]", 1),
            ("[9][/2][/2]", 2),
            ("[9][/2]", 4),
            ("[9][oct][/2]", 5),
            ("[9][*9][bksp]", 8),
            ("[9]", 9),
            ("[9][oct]", 11),
            ("[9][oct][oct]", 13),
            ("[9][/2][*9]", 36),
            ("[9][*9][/2]", 40),
            ("[9][9][/2]", 49),
            ("[9][*9]", 81),
            ("[9][*9][1->9]", 89),
            ("[9][9]", 99),
            ("[9][oct][9]", 119),
            ("[9][*9][oct]", 121),
            ("[9][9][oct]", 143),
            ("[9][*9][*9]", 729),
            ("[9][*9][9]", 819),
            ("[9][9][*9]", 891),
            ("[9][9][9]", 999),
        ],
    )
    def test_instructions(self, instructions: str, expected: int) -> None:
        assert get_instructions_value(instructions) == expected

    @pytest.mark.parametrize(
        "button, display, value",
        [
            ("[1]", 0, 1),
            ("[1]", 1, 11),
            ("[*1]", 1, 1),
            ("[*1]", 0, 0),
            ("[/2]", 4, 2),
            ("[/4]", 9, 2),
            ("[4->9]", 444, 999),
            ("[4->9]", 0, 0),
            ("[oct]", 123, 173),
            ("[oct]", 173, 255),
            ("[bksp]", 173, 17),
            ("[bksp]", 17, 1),
            ("[bksp]", 1, 0),
            ("[bksp]", 0, 0),
        ],
    )
    def test_get_action(self, button: str, display: int, value: int) -> None:
        assert get_action_result(button, display) == value

    def test_get_octal_value(self):
        assert get_octal_value(123) == "173"

    def test_get_amounts_for_steps(self):
        raw_buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"
        buttons = raw_buttons.split(" ")
        assert get_amounts_for_steps(buttons) == 4268

    def test_get_amounts_for_steps_unlimited(self):
        raw_buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"
        buttons = raw_buttons.split(" ")
        assert get_amounts_for_steps_unlimited(buttons) == 35332647
