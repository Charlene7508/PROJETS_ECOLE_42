*This activity has been created as part of the 42 curriculum by chlepain and ebeullac.*

# A MAZE ING

```text
                   __  __            ______ ______       _____ _   _   _____
     /\            |  \/  |     /\   |___  /|  ____|     |_   _| \ | | / ____|
    /  \           | \  / |    /  \     / / | |__          | | |  \| || |  __
   / /\ \          | |\/| |   / /\ \   / /  |  __|         | | | . ` || | |_ |
  / ____ \         | |  | |  / ____ \ / /__ | |____       _| |_| |\  || |__| |
 /_/    \_         |_|  |_| /_/    \_\_____||______|     |_____|_| \_| \_____|
                                                              _( (~\
       _ _                        /                          ( \> > \
   -/~/ / ~\                     :;                \       _  > /(~\/
  || | | /\ ;\                   |l      _____     |;     ( \/ /   /
  _\\)\)\)/ ;;;                  `8o __-~     ~\   d|      \   \  //
 ///(())(__/~;;\                  "88p;.  -. _\_;.oP        (_._/ /
(((__   __ \\   \                  `>,% (\  (\./)8"         ;:'  i
)))--`.'-- (( ;,8 \               ,;%%%:  ./V^^^V'          ;.   ;.
((\   |   /)) .,88  `: ..,,;;;;,-::::::'_::\   ||\         ;[8:   ;
 )|  ~-~  |(|(888; ..``'::::8888oooooo.  :\`^^^/,,~--._    |88::| |
  \ -===- /|  \8;; ``:.      oo.8888888888:`((( o.ooo8888Oo;:;:'  |
 |_~-___-~_|   `-\.   `        `o`88888888b` )) 888b88888P""'     ;
  ;~~~~;~~         "`--_`.       b`888888888;(.,"888b888"  ..::;-'
   ;      ;              ~"-....  b`8888888:::::.`8888. .:;;;''
      ;    ;                 `:::. `:::OOO:::::::.`OO' ;;;''
 :       ;                     `.      "``::::::''    .'
    ;                           `.   \_              /
  ;       ;                       +:   ~~--  `:'  -';
                                   `:         : .::/
      ;                            ;;+_  :::. :..;;;
```

Self-explanatory, no?

---

## Description

`a_maze_ing` is a Python maze generator.

It can generate mazes from a configuration file, using different algorithms and output options.

---

## Instruction

```bash
git clone <repo-url>
cd a_maze_ing

python3 -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate

make install
```

`make install` builds and installs the `mazegen` package (from `pyproject.toml` and the
`mazegen/` sources) along with its dependencies (`pydantic`, etc.) into the active environment.

Note: `a_maze_ing.py` also imports the local `output/` package, which is not installed by pip —
it must be run from the repository root (see [Usage](#usage) below).

---

## Building the wheel package

The `mazegen-1.0.0-py3-none-any.whl` (and `mazegen-1.0.0.tar.gz`) file committed at the root of
this repository is a pre-built distribution of the reusable `mazegen` module, generated from
`pyproject.toml` and the `mazegen/` source folder.

If you ever need to rebuild it (e.g., after changing the `mazegen` module), regenerate it with
the standard Python `build` frontend:

```bash
python3 -m pip install --upgrade build
python3 -m build --outdir .
```

This reads `pyproject.toml`, builds the package from the `mazegen/` sources, and writes both
`mazegen-1.0.0-py3-none-any.whl` and `mazegen-1.0.0.tar.gz` at the repository root (`--outdir .`).
Bump the `version` field in `pyproject.toml` first if the change should produce a new version.

---

## Usage

Run the program with a configuration file:

```bash
python3 a_maze_ing.py config.txt
```

Then have fun.

---

## Configuration file format

The configuration file is a plain text file with one `KEY=VALUE` pair per line.
Lines starting with `#` are comments and are ignored.

Mandatory keys:

| Key           | Description                          | Example            |
| ------------- | ------------------------------------- | ------------------- |
| `WIDTH`       | Maze width (number of cells)          | `WIDTH=20`           |
| `HEIGHT`      | Maze height (number of cells)         | `HEIGHT=15`          |
| `ENTRY`       | Entry coordinates `(x,y)`             | `ENTRY=0,0`          |
| `EXIT`        | Exit coordinates `(x,y)`, must differ from `ENTRY` | `EXIT=19,14` |
| `OUTPUT_FILE` | Path of the generated maze output file | `OUTPUT_FILE=maze.txt` |
| `PERFECT`     | Whether the maze has a unique path between `ENTRY` and `EXIT` | `PERFECT=True` |

Optional keys:

| Key            | Description                                                   | Example            |
| -------------- | --------------------------------------------------------------- | ------------------- |
| `SEED`         | Freezes the randomness of the generation for reproducibility    | `SEED=42`            |
| `DISPLAY_MODE` | `DARK`, `CLASSIC` or `fUnKY` — reserved for a future rendering theme, not yet wired to the display | `DISPLAY_MODE=DARK` |
| `ALGO`         | `PRIM`, `KRUSKAL`, `SPANN_TREE` or `PERSO` — reserved for a future choice of generation algorithm; the generator currently always uses the randomized DFS algorithm described below | `ALGO=PERSO` |

Example (see [config.txt](config.txt)):

```text
WIDTH=20
HEIGHT=30
ENTRY=0,0
EXIT=19,9
OUTPUT_FILE=maze.txt
PERFECT=True
### OPTIONNAL
#SEED=42
```

---

## Maze generation algorithm

The maze is carved with a **randomized depth-first search** (a.k.a. recursive
backtracker): starting from `ENTRY`, we repeatedly move to a random unvisited
neighboring cell, knocking down the wall between the two cells, and backtrack
when a cell has no unvisited neighbor left. Cells belonging to the "42"
pattern are never offered as neighbors, so they stay fully walled.

We chose this algorithm because:

* it naturally produces a **spanning tree** of the grid, which by
  construction is a perfect maze (exactly one path between any two cells) —
  no extra cycle-detection logic is needed;
* a spanning tree can never contain a fully open 3x3 block (that would
  require a redundant connection, i.e. a cycle), so the "no corridor wider
  than 2 cells" rule is satisfied for free;
* it is simple to implement iteratively with a stack, and easy to reason
  about when excluding the "42" pattern cells from the carve.

When `PERFECT=False`, `MazeGenerator.imperfector()` runs afterwards and
randomly breaks about 5% of the remaining inner walls (each candidate wall
is rejected if breaking it would create a forbidden 3x3 open area), turning
the perfect maze into an imperfect one with a few loops.

---

## Reusable module (`mazegen`)

The maze generation logic lives entirely in the `mazegen` package (built as
`mazegen-1.0.0-py3-none-any.whl`, see [Building the wheel package](#building-the-wheel-package)
above) and can be reused in another project independently of `a_maze_ing.py`.

```python
from mazegen import MazeGenerator
from mazegen.config_loader import Config

# Custom parameters: size, entry/exit, and a seed for reproducibility.
config = Config(
    WIDTH=20,
    HEIGHT=15,
    ENTRY=(0, 0),
    EXIT=(19, 14),
    OUTPUT_FILE="maze.txt",   # unused by the generator itself
    PERFECT=True,
    SEED=42,
)

generator = MazeGenerator(config)
maze, solution = generator.generate()

# maze: list[list[dict[str, bool]]], one {"N", "E", "S", "W": bool} dict per
# cell (True = wall closed), indexed as maze[row][col].
print(maze[0][0])

# solution: shortest path from ENTRY to EXIT as a string of "N"/"E"/"S"/"W".
print(solution)

# generator.pattern holds the (row, col) coordinates of the "42" pattern
# cells, which are always fully closed.
print(generator.pattern)
```

`Config` (in `mazegen.config_loader`) performs all the validation described
in [Configuration file format](#configuration-file-format) above, whether it
is built from a `KEY=VALUE` file via `check_config(path)` or, as shown here,
directly from keyword arguments.

---

## Team & project management

### Roles
 
The project was split into two complementary poles, connected by a small set of
agreed interfaces so both members could work in parallel.
 
**Ebeullac — Engine (maze generation):**
 
- Reading and validation of the configuration file (`Config` class)
- `MazeGenerator` class: internal structure, generation algorithm, seed handling
- "42" pattern insertion and maze validity rules
- Path solver (entry to exit)
- Reusable `mazegen` package (build and packaging)

**Chlepain — Outputs & UX:**
 
- Hexadecimal encoding of the walls and output file writing
- Terminal display (full walls, colors, 3 palettes)
- Interactive menu (regenerate, show/hide path, change colors, quit)
- Graphical display using the MiniLibX (MLX), with custom images
- Main entry point `a_maze_ing.py` (orchestration, global error handling)
- `Makefile`, `.gitignore`, lint configuration

### Shared interfaces (agreed conventions)
 
- Internal maze structure: `grid[y][x]`, each cell is
  `{"N": bool, "E": bool, "S": bool, "W": bool}`, with `True = closed wall`.
- Entry/exit coordinates use the `(x, y)` format (x = column, y = row).
- The configuration is returned already cast (numbers, tuples).
- The solution path is a string of `N/E/S/W` letters.

### Planning & evolution

**Initial plan (9 days):**
 
- **2 days** — Understanding the subject, designing the project skeleton
  (file structure and shared interfaces), and splitting the work between the
  two poles.
- **6 days** — Development, each member working in parallel on their own pole
  (Engine / Outputs & UX) against the agreed interfaces.
- **1 day** — Integration: merging both parts, fixing bugs, and running tests.

**How it evolved:** The project was carried out remotely, with each member
working from their own environment. Freezing the shared interfaces early on
allowed both poles to progress in parallel without blocking each other, which
worked well. Integration and synchronization, however, would likely have been
faster in person: some interface details (coordinate order, return formats)
were easier to align through direct discussion than asynchronously.
 
### Tools used
 
Git/GitHub (feature branches + pull requests), a shared task list, and AI
(see the "Use of AI" section below) as a learning assistant.
 


---

## Resources

### 1. Loading `.txt` values into `os.environ` and creating a `Config` class

| Source                                                                                        | Notes                                                  | Accessed               |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------ | ---------------------- |
| [OpenPython article](https://openpython.org/articles/python-environment-variables-os-environ) | Very clear explanation of Python environment variables | 01/07/2026 by ebeullac |

---

### 2. Understanding the `pydantic` module

| Source                                                                                       | Notes                           | Accessed               |
| -------------------------------------------------------------------------------------------- | ------------------------------- | ---------------------- |
| [Pydantic official documentation](https://pydantic.dev/docs/)                                | Official documentation          | 01/07/2026 by ebeullac |
| [Medium article by Shreyansh Jain](https://medium.com/@sj.shreyanshjain2002/c0ba7b3e2508)    | Helped clarify practical usage  | 02/07/2026 by ebeullac |
| [StackOverflow answer by Marco Tambasco](https://stackoverflow.com/questions/73968566)       | Answer from Oct 9, 2025         | 03/07/2026 by ebeullac |
| [StackOverflow answer by Chris](https://stackoverflow.com/questions/71905671)                | Answer from Apr 25, 2022        | 03/07/2026 by ebeullac |
| [GitHub discussion example by JKFSOM](https://github.com/pydantic/pydantic/discussions/7470) | Example from Sep 18, 2023       | 03/07/2026 by ebeullac |
| [Medium article by Kishan Babariya](https://medium.com/@kishanbabariya101/e454773a9ba6)      | Helped with additional examples | 03/07/2026 by ebeullac |

---

### 3. Information about Prim and DFS algorithms

| Source                                                                                                                             | Notes                                   | Accessed               |
| ---------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ---------------------- |
| [Prim's algorithm explanation](https://www.studysmarter.fr/resumes/mathematiques/mathematiques-decisionnelles/algorithme-de-prim/) | General explanation of Prim's algorithm | 03/07/2026 by ebeullac |
| [Depth-first search in 4 minutes, by Michael Sambol](https://www.youtube.com/watch?v=Urx87-NMm6c)                                  | Short video explanation of DFS          | 04/07/2026 by ebeullac |
| [Pathfinding for Indie Games, by Not Full Stack](https://www.youtube.com/shorts/jImGzF1WDM0)                                       | Short video about pathfinding concepts  | 05/07/2026 by ebeullac |

---

### 4. Understanding .whl extensions
| Source                                                                                                                             | Notes                                   | Accessed               |
| ---------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ---------------------- |
| [SetupTool Documentation](https://setuptools.pypa.io/en/latest/userguide/pyproject_config.html) | Official documentation of the Lib | 07/07/2026 by ebeullac |
| [Building a .whl project](https://medium.com/@jonathan_b/building-a-python-wheel-with-pyproject-toml-bbab842e989a) | Medium page by Blakely | 07/07/2026 by ebeullac |
| [Packaging your project](https://packaging.python.org/en/latest/guides/distributing-packages-using-setuptools/) | Official Python Documentation | 07/07/2026 by ebeullac |

---

### 5. Hexadecimal encoding and bitwise walls
 
| Source | Notes | Accessed |
| ------ | ----- | -------- |
| [Python `format()` documentation](https://docs.python.org/3/library/functions.html#format) | Formatting an integer as an uppercase hexadecimal digit | 04/07/2026 by chlepain |
| [Bitwise operations in Python](https://docs.python.org/3/reference/expressions.html#binary-bitwise-operations) | Understanding how each wall maps to a bit | 04/07/2026 by chlepain |
 
---
 
### 6. Terminal colors (ANSI escape codes)
 
| Source | Notes | Accessed |
| ------ | ----- | -------- |
| [ANSI escape codes reference](https://en.wikipedia.org/wiki/ANSI_escape_code) | Coloring text and blocks in the terminal | 05/07/2026 by chlepain |
 
---
 


## AI Disclaimer

As you may have guessed by now: yes, we used AI during this project.

However, the code itself was written by us.

In short, both ChatGPT and Claude contributed in limited ways.

We used the personal versions of both LLMs available in July 2026:

* Claude helped us define the work split, which was then reviewed and validated by humans.
* ChatGPT was useful for:

  * interpreting error messages;
  * understanding some Pydantic-related issues;
  * shortening URLs;
  * spreading positivity;
  * giving us some strength, ykyk.

The final implementation, decisions, debugging, and validation were done by the project authors.
