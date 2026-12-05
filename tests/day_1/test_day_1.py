import pytest

from day_1.day_1 import get_three_common


class TestDay1:
    @pytest.fixture
    def data(self):
        return [
            57,
            57,
            55,
            57,
            76,
            78,
            57,
            45,
            43,
            78,
            43,
            76,
            43,
            78,
            57,
            45,
            57,
            76,
            43,
            43,
            76,
        ]

    def test_top_3(self, data):
        result = get_three_common(data)
        assert result == [57, 43, 76]

    def test_least_3(self, data):
        result = get_three_common(data, False)
        assert result == [55, 45, 78]
