from __future__ import annotations

from collections import defaultdict
from functools import reduce

from utils.files import read_file_to_integer_list


def get_three_common(data: list[int], is_most: bool = True) -> list[int]:
    counts: dict[int, int] = defaultdict(int)
    for item in data:
        counts[item] += 1
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=is_most)
    ids = [item[0] for item in sorted_counts[:3]]
    return ids


if __name__ == "__main__":
    input_data = read_file_to_integer_list("input.txt")
    top_three = get_three_common(input_data)
    result = reduce(lambda x, y: x * y, top_three, 1)
    print("Top most common result:", result)
    last_three = get_three_common(input_data, False)
    result = reduce(lambda x, y: x * y, last_three, 1)
    print("Top least common result:", result)
