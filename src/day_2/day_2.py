from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass

from utils.files import read_file_to_string

WAYPOINTS_PATTERN = "roygbv"


@dataclass
class InstructionStep:
    distance: int
    char: str


def get_distance(program: str) -> int:
    distance = 0
    for char in program:
        pointer = (distance + 1) % (len(WAYPOINTS_PATTERN))
        section_to_travel = WAYPOINTS_PATTERN[pointer:]
        if char in section_to_travel:
            distance += get_section_distance(char, section_to_travel)
        else:
            distance += len(section_to_travel) + get_section_distance(
                char, WAYPOINTS_PATTERN
            )
    return distance


def get_section_distance(char: str, section_to_travel: str) -> int:
    distance = 0
    for section_char in section_to_travel:
        distance += 1
        if char == section_char:
            break
    return distance


def get_furthest_distance(program: str) -> int:
    distance = 0
    instructions = list(program)
    while instructions:
        pointer = (distance) % (len(WAYPOINTS_PATTERN))
        instruction_step = get_furthest_step(WAYPOINTS_PATTERN[pointer], instructions)
        furthest_distance = instruction_step.distance
        distance += furthest_distance
        instructions.remove(instruction_step.char)
    return distance


def get_furthest_step(char: str, program: list[str]) -> InstructionStep:
    distances = defaultdict(int)
    for pattern_char in WAYPOINTS_PATTERN:
        if pattern_char not in program:
            continue
        distances[pattern_char] = get_distance_between_characters(char, pattern_char)
    max_char = max(distances, key=lambda key: distances[key])
    return InstructionStep(distances[max_char], max_char)


def get_distance_between_characters(start_char: str, end_char):
    pointer = WAYPOINTS_PATTERN.index(start_char) + 1
    section_to_travel = WAYPOINTS_PATTERN[pointer:]
    if end_char in section_to_travel:
        distance = get_section_distance(end_char, section_to_travel)
    else:
        distance = len(section_to_travel) + get_section_distance(
            end_char, WAYPOINTS_PATTERN
        )
    return distance


if __name__ == "__main__":
    input_data = read_file_to_string("input.txt")
    print("Distance travelled", get_distance(input_data))
    print("Furthest distance", get_furthest_distance(input_data))
