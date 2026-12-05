from argparse import ArgumentParser
from pathlib import Path


if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument("file", type=Path, help="Required input file path")
    args = parser.parse_args()

    # <solution>

    # load instructions and translate from letters to positions
    positions = {char: pos for pos, char in enumerate('roygbv')}
    instr = []
    with args.file.open('r') as f:
        for letter in f.read().strip():
            instr.append(positions[letter])

    # walk forward, tracking travel
    traveled = 0
    cur = 0
    for nxt in instr:
        if nxt > cur:
            travel = nxt - cur
        else:
            travel = len(positions) - cur + nxt
        traveled += travel
        cur = nxt
        print((travel, traveled))

    print(traveled)




    # </solution>

