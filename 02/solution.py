from argparse import ArgumentParser
from pathlib import Path
from typing import Final
from collections import Counter


POSITIONS: Final[dict[str, int]] = {char: pos for pos, char in enumerate('roygbv')}
NUM_POSITIONS: Final[int] = len(POSITIONS)


def load_instructions(p: Path) -> list[int]:
    """load instructions and translate from letters to positions"""
    instr = []
    with args.file.open('r') as f:
        for letter in f.read().strip():
            instr.append(POSITIONS[letter])
    return instr


def dist(start: int, end: int) -> int:
    if end > start:
        return end - start
    else:
        return NUM_POSITIONS - start + end


def part_1() -> None:
    """Part 1:  walk forward, tracking travel"""
    instr = load_instructions(args.file)
    traveled = 0
    cur = 0
    for nxt in instr:
        traveled += dist(cur, nxt)
        cur = nxt
    print(f'Part 1: {traveled}')


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument("file", type=Path, help="Required input file path")
    args = parser.parse_args()

    part_1()

    # part 2: rearrange for maximum distance
    # longest distance is to self, then to the prev position
    instr = load_instructions(args.file)

    # map from position to num visits to that position
    visits = Counter(instr)
    visits[0] += 1  # account for the initial position
    print(f'{visits=}')

    traveled = 0

    # first, count up travel from each position to the same position
    for position, count in visits.items():
        traveled += (count - 1) * NUM_POSITIONS
        print(f'{position=},{count=},{traveled=}')

    # then, count up travel from each position to the farthest next position
    cur = 0
    for nxt in reversed(range(1, NUM_POSITIONS)):
        if nxt in visits:
            traveled += dist(cur, nxt)
            print(f'{cur=},{nxt=},{traveled=}')
            cur = nxt

    print(f'Part 2: {traveled}')









    # </solution>

