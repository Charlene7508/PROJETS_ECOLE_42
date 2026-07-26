import sys
from mazegen import MazeGenerator
from mazegen.config_loader import check_config
# from mazegen.maze_tester import check_open_spaces
from output.display import Grid
from output.encoder import write_maze_file
from output.menu import menu


def main(config_path: str) -> None:
    """Generate, validate, solve, export, and display a maze."""
    try:
        config = check_config(config_path)
        if config is None:
            return

        my_gen = MazeGenerator(config)

        def generate() -> tuple[Grid, str, list[tuple[int, int]]]:
            """Create a maze and compute the matching solution."""
            maze, solution = my_gen.generate()

            write_maze_file(
                maze,
                config.ENTRY,
                config.EXIT,
                solution,
                config.OUTPUT_FILE,
            )
            return maze, solution, my_gen.pattern

        menu(
            generate,
            config.ENTRY,
            config.EXIT,
        )

    except Exception as e:
        print(f"Error: {e.__class__.__name__}: {e}")
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py <config_file>")
        sys.exit(1)

    main(sys.argv[1])
