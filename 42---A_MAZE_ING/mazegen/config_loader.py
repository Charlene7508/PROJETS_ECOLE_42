import sys
from pathlib import Path
from typing import Annotated
import pydantic as p
from annotated_types import Ge, Gt
from dotenv import dotenv_values
from pydantic_core import InitErrorDetails, PydanticCustomError


class Config(p.BaseModel):
    """Aggregate all the configurations values.

    REQUIRED ATTR:
    WIDTH -- int, sets the width of the Maze (must be a positive)
    HEIGHT -- int, sets the height of the Maze (must be a positive)
    ENTRY -- tuple(int, int), initialize entry location as (x, y)
    EXIT -- tuple(int, int), initialize exit location as (x, y)
    OUTPUT_FILE -- str, path to the file used to output the maze
    PERFECT -- bool, self-explanatory(True/False)

    OPTIONNAL ATTR:
    SEED -- int, freezes the 'randomness' of the generation

    It performs the classic checks on input.
    """
    model_config = p.ConfigDict(
        validate_default=True,
        extra="forbid",
        use_enum_values=True,
    )

    # Required
    WIDTH: Annotated[int, Gt(0)]
    HEIGHT: Annotated[int, Gt(0)]
    ENTRY: tuple[Annotated[int, Ge(0)], Annotated[int, Ge(0)]]
    EXIT: tuple[Annotated[int, Ge(0)], Annotated[int, Ge(0)]]
    OUTPUT_FILE: str
    PERFECT: bool

    # Optional
    SEED: int | None = None

    @p.field_validator("ENTRY", "EXIT", mode="before")
    @classmethod
    def parse_coord(
        cls, v: str | tuple[int, int]
    ) -> tuple[int, int]:
        """Ensures ENTRY and EXIT are well formatted (x, y), and cast them."""
        if isinstance(v, str):
            try:
                x, y = v.split(",")
                return int(x.strip()), int(y.strip())
            except ValueError:
                raise ValueError("coordinate must be formatted as 'x,y'")
        return v

    @p.model_validator(mode="after")
    def validate_coords_inside_grid(self) -> "Config":
        """Ensures ENTRY and EXIT are within the grid [0, lim[ and distinct."""
        errors = []

        for name, (x, y) in {"ENTRY": self.ENTRY, "EXIT": self.EXIT}.items():
            if x >= self.WIDTH or y >= self.HEIGHT:
                errors.append(
                    InitErrorDetails(
                        type=PydanticCustomError(
                            "outside_grid",
                            f"{name} must be inside grid "
                            f"(height={self.HEIGHT}, width={self.WIDTH})",
                            {"value": (x, y)},
                        ),
                        loc=(name,),
                        input=(x, y),
                    )
                )

        if self.ENTRY == self.EXIT:
            errors.append(
                InitErrorDetails(
                    type=PydanticCustomError(
                        "same_entry_exit",
                        "ENTRY and EXIT must be different "
                        f"(both are {self.ENTRY})",
                        {"value": self.ENTRY},
                    ),
                    loc=("EXIT",),
                    input=self.EXIT,
                )
            )

        if errors:
            raise p.ValidationError.from_exception_data(
                title="Config validation failed",
                line_errors=errors,
            )

        return self

    def show(self) -> list[str]:
        """Shows all valid non-null configurations"""
        result = []

        fields = [
            "WIDTH",
            "HEIGHT",
            "ENTRY",
            "EXIT",
            "OUTPUT_FILE",
            "PERFECT",
            "SEED"
        ]

        for field in fields:
            value = getattr(self, field)

            if value is not None:
                result.append(f"{field}={value}")

        return result


def check_config(path_config: str) -> Config | None:
    """Actual function checking the inputs from config file.

    Raise appropriate errors if:
        - File not found
        - Erroneous values
        - Missing configurations values

    Checks all the data before returning an error.
    """

    path = Path(path_config)

    if not path.is_file():
        print(f"Config file not found: {path_config}")
        return None

    try:
        config = Config.model_validate(dotenv_values(path))
        return config

    except p.ValidationError as err:
        for my_err in err.errors(include_url=False):
            loc = ".".join(str(x) for x in my_err["loc"])
            print(
                f"Caught --> '{loc}' "
                f"({my_err['type']}) "
                f"{my_err['msg']}: "
                f"'{my_err.get('input')}'"
            )
        return None


if __name__ == "__main__":
    if len(sys.argv) == 2:
        check_config(sys.argv[1])
    elif len(sys.argv) > 2:
        print("elio, tu as trop d arguments la...")
    else:
        print("elio, tu as oublie le fichier de config")
