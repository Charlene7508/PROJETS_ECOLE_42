def has_open_3x3_space(maze: list[list[dict[str, bool]]]) -> bool:
    """Returns True if the maze contains a fully open 3x3 area."""

    height = len(maze)
    width = len(maze[0]) if height > 0 else 0

    if height < 3 or width < 3:
        return False

    for start_row in range(height - 2):
        for start_col in range(width - 2):
            open_block = True
            for row in range(start_row, start_row + 3):
                for col in range(start_col, start_col + 2):
                    if maze[row][col]["E"] is True:
                        open_block = False
            for row in range(start_row, start_row + 2):
                for col in range(start_col, start_col + 3):
                    if maze[row][col]["S"] is True:
                        open_block = False

            if open_block:
                return True

    return False


def check_open_spaces(maze: list[list[dict[str, bool]]]) -> None:
    """Prints whether the maze respects the max open-space rule."""

    if has_open_3x3_space(maze):
        print("Not Good")
    else:
        print("Good")
