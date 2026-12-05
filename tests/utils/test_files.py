from pathlib import Path

from utils.files import (
    read_file_to_integer_list,
    read_file_to_string,
    read_file_to_string_list,
    read_file_to_string_matrix,
)


def test_read_file_to_integer_list(tmp_path: Path) -> None:
    file = tmp_path / "numbers.txt"
    file.write_text("1\n2\n3\n")

    result = read_file_to_integer_list(str(file))

    assert result == [1, 2, 3]


def test_read_file_to_string_list(tmp_path: Path) -> None:
    file = tmp_path / "strings.txt"
    file.write_text("hello\nworld\n")

    result = read_file_to_string_list(str(file))

    assert result == ["hello", "world"]


def test_read_file_to_string_matrix(tmp_path: Path) -> None:
    file = tmp_path / "matrix.txt"
    file.write_text("abc\ndef\n")

    result = read_file_to_string_matrix(str(file))

    assert result == [["a", "b", "c"], ["d", "e", "f"]]


def test_read_file_to_string(tmp_path: Path) -> None:
    file = tmp_path / "content.txt"
    file.write_text("hello\nworld\n")

    result = read_file_to_string(str(file))

    assert result == "helloworld"


def test_read_empty_file(tmp_path: Path) -> None:
    file = tmp_path / "empty.txt"
    file.write_text("")

    assert read_file_to_integer_list(str(file)) == []
    assert read_file_to_string_list(str(file)) == []
    assert read_file_to_string_matrix(str(file)) == []
    assert read_file_to_string(str(file)) == ""
