from mazegen.config_loader import Config
from mazegen.maze_tester import has_open_3x3_space
import random


class MazeGenerator():
    """Generate, solve and export a maze from a validated Config.

    Carves a spanning tree over the grid with a randomized depth-first
    search (recursive backtracker), leaving a "42" pattern of fully
    closed cells untouched. When ``config.PERFECT`` is False, a small
    fraction of extra inner walls are broken (without ever introducing
    a forbidden 3x3 open area) to turn the perfect maze into an
    imperfect one.
    """

    dirs = [
        (-1, 0, "N", "S"),
        (1, 0, "S", "N"),
        (0, 1, "E", "W"),
        (0, -1, "W", "E")
    ]

    def __init__(self, config: Config) -> None:
        """Store the configuration and prepare an empty maze state."""
        self.config: Config = config
        self.maze: list[list[dict[str, bool]]] = []
        self.solution: str = ""
        self.pattern: list[tuple[int, int]] = []
        self.seed: random.Random = random.Random(self.config.SEED)

    def init_grid(self) -> list[list[dict[str, bool]]]:
        """Initialize a fully closed grid"""
        return [[
            {"N": True, "E": True, "S": True, "W": True}
            for _ in range(self.config.WIDTH)]
            for _ in range(self.config.HEIGHT)]

    def within_bound(self, loca: tuple[int, int]) -> bool:
        """Check if a row and column are within the grid."""
        return 0 <= loca[0] < self.config.HEIGHT \
            and 0 <= loca[1] < self.config.WIDTH

    @staticmethod
    def unpack_loc(loc: tuple[int, int]) -> tuple[int, int]:
        """Convert an input (x, y) coordinate to a grid (row, col)."""
        x, y = loc
        return y, x

    def get_unvisited_neighbors(
            self,
            row: int,
            col: int,
            visited: set[tuple[int, int]]) -> list[tuple[int, int, str, str]]:
        """returns list of unvisited nei of curr cell"""

        neighbors = []
        for drow, dcol, curr, nei in self.dirs:
            next_row = row + drow
            next_col = col + dcol

            if (self.within_bound((next_row, next_col))
                and (next_row, next_col) not in visited
                and (next_row, next_col) not in self.pattern
                    and sum(self.maze[next_row][next_col].values()) > 1):
                neighbors.append((next_row, next_col, curr, nei))

        return neighbors

    def link_all_cells(self) -> list[list[dict[str, bool]]]:
        """links all cells of a grid from a starting cell"""
        start = self.unpack_loc(self.config.ENTRY)

        stack = [start]
        visited = {start}
        while stack:
            row, col = stack[-1]

            neighbors = self.get_unvisited_neighbors(
                row, col, visited)

            if neighbors:
                next_row, next_col, curr, nei = self.seed.choice(neighbors)

                self.maze[row][col][curr] = False
                self.maze[next_row][next_col][nei] = False
                visited.add((next_row, next_col))
                stack.append((next_row, next_col))
            else:
                stack.pop()

        if self.config.PERFECT is False:
            self.maze = self.imperfector(visited)

        return self.maze

    def imperfector(
            self, visited: set[tuple[int, int]]
            ) -> list[list[dict[str, bool]]]:
        """If PERFECT is false, breaks about 5% of inner walls.

        Candidate walls are collected once, then shuffled and applied one
        by one, skipping any break that would create a forbidden 3x3 open
        area. This guarantees termination even when few (or no) walls are
        eligible, instead of retrying random picks forever.
        """
        nb_r = len(self.maze)
        nb_c = len(self.maze[0])
        nb_wall = max(len(visited) * 5 // 100, 1)

        candidates = []
        for r, c in visited:
            if (r, c) in self.pattern or sum(self.maze[r][c].values()) <= 2:
                continue
            for dr, dc, cu, ne in self.dirs:
                nr, nc = r + dr, c + dc
                if (0 < nr < nb_r and 0 < nc < nb_c
                        and (nr, nc) not in self.pattern
                        and self.maze[r][c][cu] is True):
                    candidates.append((r, c, nr, nc, cu, ne))

        self.seed.shuffle(candidates)

        count = 0
        for r, c, nr, nc, cu, ne in candidates:
            if count >= nb_wall:
                break
            if self.maze[r][c][cu] is not True:
                continue

            self.maze[r][c][cu] = False
            self.maze[nr][nc][ne] = False

            if has_open_3x3_space(self.maze):
                self.maze[r][c][cu] = True
                self.maze[nr][nc][ne] = True
                continue

            count += 1

        return self.maze

    def calc_pattern_loca(self) -> list[tuple[int, int]]:
        """returns smallest 42 pattern feasible, centered on grid"""
        nb_row = self.config.HEIGHT
        nb_col = self.config.WIDTH
        if nb_row < 6 or nb_col < 8:
            print("Error: Grid size is too small for the great 42 pattern.")
            return []
        center = (nb_row//2, nb_col//2 - 3)
        start = (center[0] - 2, center[1] - 1)

        for c, r in [self.config.ENTRY, self.config.EXIT]:
            while (r in range(start[0], start[0] + 5)
                    and 0 < start[0] < nb_row - 5):
                start = (start[0] + 1, start[1])
            while (c in range(start[1], start[1] + 7)
                    and 0 < start[1] < nb_col - 7):
                start = (start[0], start[1] + 1)

        res = (
            (start[0], start[1]), (start[0], start[1] + 6),
            (start[0] + 1, start[1]), (start[0] + 1, start[1] + 6),
            (start[0] + 2, start[1]), (start[0] + 2, start[1] + 6),
            (start[0] + 2, start[1] + 1), (start[0] + 2, start[1] + 5),
            (start[0] + 2, start[1] + 2), (start[0] + 2, start[1] + 4),
            (start[0] + 3, start[1] + 2), (start[0] + 3, start[1] + 4),
            (start[0] + 4, start[1] + 2), (start[0] + 4, start[1] + 4),
            (start[0], start[1] + 4), (start[0] + 4, start[1] + 5),
            (start[0], start[1] + 5), (start[0] + 4, start[1] + 6),
        )
        return list(res)

    def gen_dfs(self) -> list[list[dict[str, bool]]]:
        """ Generates a Maze using randomized depth-first search"""
        self.maze = self.init_grid()

        self.pattern = self.calc_pattern_loca()

        self.maze = self.link_all_cells()

        return self.maze

    def get_open_neighbors(
            self, row: int, col: int) -> list[tuple[int, int, str]]:
        """Return all reachable neighboring cells from the current cell."""
        neighbors = []

        for drow, dcol, direction, opposite in self.dirs:
            next_row = row + drow
            next_col = col + dcol

            if (
                self.within_bound((next_row, next_col))
                and self.maze[row][col][direction] is False
                and self.maze[next_row][next_col][opposite] is False
            ):
                neighbors.append((next_row, next_col, direction))

        return neighbors

    def solve_maze(self) -> str:
        """Solve a perfect maze and return directions from ENTRY to EXIT."""
        start = self.unpack_loc(self.config.ENTRY)
        end = self.unpack_loc(self.config.EXIT)

        stack = [(start[0], start[1], "")]
        visited: set[tuple[int, int]] = set()

        while stack:
            row, col, path = stack.pop()

            if (row, col) == end:
                return path

            if (row, col) in visited:
                continue

            visited.add((row, col))

            for next_row, next_col, direction in self.get_open_neighbors(
                    row, col):
                if (next_row, next_col) not in visited:
                    stack.append((next_row, next_col, path + direction))
        return ""

    def generate(self) -> tuple[list[list[dict[str, bool]]], str]:
        """Create a maze and compute the matching solution."""
        self.maze = self.gen_dfs()
        self.solution = self.solve_maze()

        return self.maze, self.solution
