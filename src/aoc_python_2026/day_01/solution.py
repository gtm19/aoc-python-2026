from collections import Counter
from math import prod
from pathlib import Path


def parse_input(path: Path) -> tuple[int, ...]:
    with path.open() as f:
        return tuple(map(int, f.read().splitlines()))


def solve(values: tuple[int, ...], n: int = 3, reverse: bool = True) -> int:
    counter = Counter(values)
    sorted_keys = sorted(counter.items(), key=lambda item: item[1], reverse=reverse)

    return prod(v[0] for v in sorted_keys[:n])


if __name__ == "__main__":
    from rich import print

    current_dir = Path(__file__).parent
    path = current_dir / "actual.txt"
    values = parse_input(path)

    print("Part 1:")
    print(solve(values=values))

    print("Part 2:")
    print(solve(values=values, reverse=False))
