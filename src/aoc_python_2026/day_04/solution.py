from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Self

UNDETERMINED = "?"


def parse_input(path: Path) -> list[str]:
    with path.open() as f:
        return f.read().splitlines()


def is_unique(values: Iterable[Any]) -> bool:
    return len(set(values)) == len(list(values))


@dataclass(frozen=True)
class Line:
    pos: dict[str, list[int]]
    length: int

    def __len__(self) -> int:
        return self.length

    @classmethod
    def from_str(cls, string: str) -> Self:
        processed: defaultdict[str, list[int]] = defaultdict(list)
        for i, char in enumerate(string):
            if char is UNDETERMINED:
                continue
            processed[char].append(i)
        return cls(pos=processed, length=len(string))

    @property
    def n_keys(self) -> int:
        return len(self.pos)

    def process(self) -> Self:
        cls = type(self)
        if self.n_keys == 0:
            return cls(pos=self.pos, length=1)
        for n in range(self.n_keys, self.length):
            sets = {k: {a % n for a in v} for k, v in self.pos.items()}
            all_pos = [*pos for pos in sets.values()]
            if is_unique(all_pos):
                return cls(pos={k: list(v) for k, v in sets.items()}, length=n)
        return self


def solve(input_data: list[str] | str) -> int:
    if isinstance(input_data, str):
        input_data = [input_data]
    lengths = [len(Line.from_str(string).process()) for string in input_data]
    return sum(lengths)


if __name__ == "__main__":
    from rich import print

    input_data = parse_input(Path(__file__).parent / "actual.txt")

    print(solve(input_data))

    print(solve("".join(input_data)))
