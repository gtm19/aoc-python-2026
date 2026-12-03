from collections.abc import Generator
from itertools import cycle
from pathlib import Path
from typing import Any


def parse_input(path: Path) -> str:
    with path.open() as f:
        return f.read().strip()


COLOURS = "oygbvr"


def rearrange_str(command: str) -> str:
    return "".join(sorted(command, key=lambda x: COLOURS.index(x), reverse=True))


def waypoints() -> Generator[str, Any, None]:
    yield from cycle(COLOURS)


def solve(command: str, rearrange: bool = False) -> int:
    if rearrange:
        command = rearrange_str(command)
    steps = list(command)
    travelled = 0

    wp = waypoints()

    while steps:
        next_step = steps.pop(0)

        for v in wp:
            travelled += 1
            if v == next_step:
                break

    return travelled


if __name__ == "__main__":
    from rich import print

    current_dir = Path(__file__).parent
    path = current_dir / "actual.txt"
    values = parse_input(path)

    print("Part 1:")
    print(solve(command=values))

    print("Part 2:")
    print(solve(command=values, rearrange=True))
