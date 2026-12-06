from collections import defaultdict, deque

from utils.files import read_file_to_string_list


def format_data(data: list[str]):
    result = defaultdict(set)
    for line in data:
        key, raw_connections = line.split("-")
        key = key.strip()
        connections = [el_id.strip() for el_id in raw_connections.split(",")]
        for val in connections:
            result[val].add(key)
            result[key].add(val)
    return result


def get_grid_center(data: dict[str, set[str]]) -> str:
    light_grid_edges = list(filter(lambda el: len(data[el]) < 4, data))
    queue = deque(light_grid_edges)
    visited = {light_grid_edge: 0 for light_grid_edge in light_grid_edges}
    while queue:
        el = queue.popleft()
        for neighbor in data[el]:
            if neighbor not in visited:
                visited[neighbor] = visited[el] + 1
                queue.append(neighbor)
    max_distance = max(visited, key=lambda key: visited[key])
    is_unique = list(filter(lambda key: visited[key] == visited[max_distance], visited))
    if not is_unique:
        raise ValueError("Inconsistent graph")
    return max_distance


if __name__ == "__main__":
    input_data = read_file_to_string_list("./input.txt")
    formatted = format_data(input_data)
    print(get_grid_center(formatted))
