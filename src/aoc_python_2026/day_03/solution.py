from pathlib import Path

SYMBOL = "#"


def parse_input(path: Path) -> list[str]:
    with path.open() as f:
        return f.read().splitlines()


def locations(input: list[str]) -> set[tuple[int, int]]:
    return {
        (x, y)
        for x, row in enumerate(input)
        for y, val in enumerate(row)
        if val == SYMBOL
    }


def solve(locations: set[tuple[int, int]], rotate: bool = False) -> int:
    pts = sorted(locations)
    squares = 0
    for i, (x1, y1) in enumerate(pts):
        for x2, y2 in pts[i + 1 :]:
            a, b = x2 - x1, y2 - y1
            if a <= 0 or b < 0:
                continue
            if not rotate and b > 0:  # b > 0 means not a horizontal square
                continue

            if (x1 - b, y1 + a) in locations and (x2 - b, y2 + a) in locations:
                squares += 1
    return squares


if __name__ == "__main__":
    from rich import print

    current_dir = Path(__file__).parent
    path = current_dir / "actual.txt"
    values = parse_input(path)

    print("Part 1:")
    print(solve(locations(values)))

    print("Part 2:")
    print(solve(locations(values), rotate=True))
