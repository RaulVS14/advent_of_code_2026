def read_file_to_integer_list(filename: str) -> list[int]:
    result = []
    with open(filename) as f:
        for line in f:
            line = line.strip()
            result.append(int(line))
    return result


def read_file_to_string_list(filename: str) -> list[str]:
    result = []
    with open(filename) as f:
        for line in f:
            line = line.strip()
            result.append(line)
    return result


def read_file_to_string_matrix(filename: str) -> list[list[str]]:
    result = []
    with open(filename) as f:
        for line in f:
            result.append(list(line.strip()))
    return result


def read_file_to_string(filename: str) -> str:
    result = ""
    with open(filename) as f:
        for line in f:
            result += line.strip()
    return result
