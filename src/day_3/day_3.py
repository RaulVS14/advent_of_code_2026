from utils.files import read_file_to_string_matrix


def count_squares(matrix: list[list[str]]) -> int:
    rows = len(matrix)
    cols = len(matrix[0])
    # Create set of all the coordinates where we have "#" value
    positions = {
        (row, col)
        for row in range(len(matrix))
        for col in range(len(matrix[0]))
        if matrix[row][col] == "#"
    }
    count = 0
    for row_1, col_1 in positions:
        for row2 in range(row_1 + 1, rows):
            # shape is square so we can calculate col_2 coordinate from rows
            col_2 = col_1 + (row2 - row_1)
            if col_2 >= cols:
                # out of bounds
                break
            # check 3 other coordinates for initial coordinate
            if (
                (row_1, col_2) in positions
                and (row2, col_1) in positions
                and (row2, col_2) in positions
            ):
                count += 1
    return count


def count_squares_with_rotation(matrix: list[list[str]]) -> int:
    rows = len(matrix)
    cols = len(matrix[0])
    positions = {
        (row, col)
        for row in range(rows)
        for col in range(cols)
        if matrix[row][col] == "#"
    }
    squares = set()
    for row_1, col_1 in positions:
        for row_2, col_2 in positions:
            row_difference = row_2 - row_1
            column_difference = col_2 - col_1

            if row_difference == 0 and column_difference == 0:
                continue

            # Rotate the vector 90 degrees
            rotated_row_difference = -column_difference
            rotated_column_difference = row_difference

            third_corner = (
                row_1 + rotated_row_difference,
                col_1 + rotated_column_difference,
            )

            fourth_corner = (
                row_2 + rotated_row_difference,
                col_2 + rotated_column_difference,
            )

            if third_corner not in positions or fourth_corner not in positions:
                continue

            square = frozenset(
                {
                    (row_1, col_1),
                    (row_2, col_2),
                    third_corner,
                    fourth_corner,
                }
            )

            squares.add(square)
    return len(squares)


if __name__ == "__main__":
    input_data = read_file_to_string_matrix("./input.txt")
    print("Regular squares:", count_squares(input_data))
    print("Rotated squares:", count_squares_with_rotation(input_data))
