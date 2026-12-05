import re
from collections import deque
from math import floor

from utils.files import read_file_to_string


def get_amounts_for_steps(buttons: list[str], steps: int = 3):
    current_states = {0}
    for _ in range(steps):
        next_states = set()
        for state in current_states:
            for button in buttons:
                result = get_action_result(button, state)
                next_states.add(result)
        current_states = next_states
    return sum(current_states)


def get_amounts_for_steps_unlimited(buttons: list[str]):
    queue = deque([0])
    visited = {0}
    while queue:
        state = queue.popleft()
        for button in buttons:
            result = prevent_overflow(button, state)
            if result not in visited:
                visited.add(result)
                queue.append(result)
    return sum(visited)


def prevent_overflow(button, state):
    result = get_action_result(button, state)
    if len(str(result)) > 4:
        return state
    return result


def get_instructions_value(actions: str, start_value: int = 0) -> int:
    button_actions = re.findall(r"(\[[a-z0-9\*\/\-\>]*\])", actions)
    result = start_value
    for action in button_actions:
        result = get_action_result(action, result)
    return result


def get_action_result(button: str, display_value: int) -> int:
    if value := re.match(r"^\[(\d)\]$", button):
        if display_value == 0:
            return int(value.group(1))
        else:
            return int(f"{display_value}{value.group(1)}")
    if value := re.match(r"^\[\*(\d)\]$", button):
        return display_value * int(value.group(1))
    if value := re.match(r"^\[\/(\d)\]$", button):
        return floor(display_value / int(value.group(1)))
    if value := re.match(r"^\[(\d)\-\>(\d)\]$", button):
        return int(f"{display_value}".replace(value.group(1), value.group(2)))
    if re.match(r"^\[oct\]$", button):
        return int(get_octal_value(display_value))
    if re.match(r"^\[bksp\]$", button):
        if len(str(display_value)) == 1 or display_value == 0:
            return 0
        return int(str(display_value)[:-1])
    raise NotImplementedError("Unknown button")


def get_octal_value(value: int) -> str:
    if value == 0:
        return "0"
    result = ""
    number = value
    while number > 0:
        remainder = number % 8
        number = int(number / 8)
        result = str(remainder) + result
    return result


if __name__ == "__main__":
    input_data = read_file_to_string("./input.txt")
    available_buttons = input_data.split(" ")
    total = get_amounts_for_steps(available_buttons)
    print("Total:", total)
    total_unlimited = get_amounts_for_steps_unlimited(available_buttons)
    print("Total unlimited:", total_unlimited)
