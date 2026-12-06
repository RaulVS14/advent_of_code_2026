from collections import defaultdict, deque
from dataclasses import dataclass

from utils.files import read_file_to_string_list


@dataclass(frozen=True)
class Coordinate:
    x: int
    y: int


def format_data(data: list[str]) -> dict[str, set[str]]:
    result = defaultdict(set)
    for line in data:
        key, raw_connections = line.split("-")
        key = key.strip()
        connections = {el_id.strip() for el_id in raw_connections.split(",")}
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


def get_distances_from_coordinates(
    data: dict[str, set[str]], positioning_coordinates: dict[str, Coordinate]
) -> dict[str, dict[str, int]]:
    result = {}
    for point in positioning_coordinates:
        distances = get_distances_from_point(data, point)
        result[point] = distances
    return result


def get_distances_from_point(
    data: dict[str, set[str]], light_id: str
) -> dict[str, int]:
    queue = deque([light_id])
    visited = {light_id: 0}
    while queue:
        el = queue.popleft()
        for neighbor in data[el]:
            if neighbor not in visited:
                visited[neighbor] = visited[el] + 1
                queue.append(neighbor)
    return visited


def get_coordinates(
    data: dict[str, set[str]],
    distances: dict[str, dict[str, int]],
    initial_coordinates: dict[str, Coordinate],
) -> dict[str, set[Coordinate]]:
    coordinates = {coord: {initial_coordinates[coord]} for coord in initial_coordinates}
    for light in data:
        if light in coordinates:
            continue
        candidates: set[Coordinate] = set()
        generated = False
        for distance in distances:
            point_distance = distances[distance]
            matching_initial_coordinate = initial_coordinates[distance]
            light_distance = point_distance[light]
            if not generated:
                candidates = get_candidates(light_distance, matching_initial_coordinate)
                generated = True
            else:
                candidates = filter_candidates(
                    candidates, matching_initial_coordinate, light_distance
                )

        coordinates[light] = candidates
    return coordinates


def get_candidates(light_distance, coordinate: Coordinate) -> set[Coordinate]:
    result = set()
    for x in range(coordinate.x - light_distance, coordinate.x + light_distance + 1):
        remaining_distance = light_distance - abs(x - coordinate.x)
        for y in [coordinate.y - remaining_distance, coordinate.y + remaining_distance]:
            candidate = Coordinate(x, y)
            result.add(candidate)
    return result


def manhattan_distance(coordinate1, coordinate2):
    return abs(coordinate1.x - coordinate2.x) + abs(coordinate1.y - coordinate2.y)


def filter_candidates(
    candidates: set[Coordinate],
    reference_coordinate: Coordinate,
    required_distance: int,
) -> set[Coordinate]:
    return {
        candidate
        for candidate in candidates
        if manhattan_distance(reference_coordinate, candidate) == required_distance
    }


def get_improved_coordinates(
    coords_to_update: dict[str, set[Coordinate]], data: dict[str, set[str]]
) -> dict[str, set[Coordinate]]:
    resolved = {
        light: candidates
        for light, candidates in coords_to_update.items()
        if len(candidates) == 1
    }

    unresolved: dict[str, set[Coordinate]] = {
        light: candidates
        for light, candidates in coords_to_update.items()
        if len(candidates) > 1
    }
    is_changed = True
    while unresolved and is_changed:
        is_changed = False
        for light, candidates in list(unresolved.items()):
            candidates = get_candidates_based_on_neighbours(
                candidates, data, light, resolved
            )
            if len(candidates) == 0:
                raise ValueError(f"No candidates - {light}")
            if len(candidates) == 1:
                resolved[light] = candidates
                is_changed = True
                del unresolved[light]

    return resolved


def get_candidates_based_on_neighbours(
    candidates: set[Coordinate],
    data: dict[str, set[str]],
    light: str,
    resolved: dict[str, set[Coordinate]],
) -> set[Coordinate]:
    neighbors = data[light]
    candidates = set(candidates)

    for neighbor in neighbors:
        if neighbor not in resolved:
            continue
        neighbor_distance_coord = list(resolved[neighbor])[0]
        candidates = set(
            filter(
                lambda el: manhattan_distance(el, neighbor_distance_coord) == 1,
                candidates,
            )
        )
    return candidates


if __name__ == "__main__":
    input_data = read_file_to_string_list("./input.txt")
    formatted = format_data(input_data)
    grid_center = get_grid_center(formatted)
    print("grid center", grid_center)
    given_coordinates = {
        "1": Coordinate(47, 30),
        "2": Coordinate(29, 59),
        "3": Coordinate(56, 35),
    }
    dist = get_distances_from_coordinates(formatted, given_coordinates)
    light_coordinates = get_coordinates(formatted, dist, given_coordinates)
    light_coordinates = get_improved_coordinates(light_coordinates, formatted)
    light = "2026"
    coordinates = light_coordinates[light].pop()
    print(f"{light} coordinates:", coordinates.x, ",", coordinates.y)
