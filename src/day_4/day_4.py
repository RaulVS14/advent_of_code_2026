from __future__ import annotations

from utils.files import read_file_to_string, read_file_to_string_list

BARCODE_COLOURS = "roygbv"
DAMAGE_BARCODE_CHAR = "?"


def get_instruction_count(instruction: str):
    unique_characters = list(set(instruction))
    unique_legible_characters = list(
        filter(lambda char: char != DAMAGE_BARCODE_CHAR, unique_characters)
    )
    if len(unique_characters) == 1:
        return 1
    if len(unique_legible_characters) == 1:
        return 1
    return find_minimal_sequence_length(instruction)


def find_minimal_sequence_length(instructions: str):
    sequence_length = 1
    while sequence_length < len(instructions):
        # 1. if exceed length then the result is the instructions length
        # 2. check if valid sequence was found
        if is_valid_sequence_length(instructions, sequence_length):
            break
        sequence_length += 1
    return sequence_length


def is_valid_sequence_length(instructions: str, sequence_length: int) -> bool:
    is_valid = True
    # 1. loop through sections in the instructions
    #   [0, 1], [2,3], [4] - for instruction length 5 and sequence_length 2
    # 2. loop through section elements if they match the first part
    # 3. question marks are default match
    index_map = {}
    for idx in range(len(instructions)):
        char = instructions[idx]
        if char == DAMAGE_BARCODE_CHAR:
            continue

        folded_index = idx % sequence_length

        if folded_index not in index_map:
            index_map[folded_index] = char
            continue

        folded_index_char = index_map[folded_index]

        if folded_index_char != char:
            is_valid = False
            break
    return is_valid


def get_total_instruction_count(input_data: list[str]):
    total_instruction_count = 0
    for instruction in input_data:
        total_instruction_count += get_instruction_count(instruction)
    return total_instruction_count


if __name__ == "__main__":
    string_list = read_file_to_string_list("./input.txt")
    print("Barcodes per line:", get_total_instruction_count(string_list))
    long_string = read_file_to_string("./input.txt")
    print("Whole file as a barcode:", get_instruction_count(long_string))
