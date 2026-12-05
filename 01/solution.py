from argparse import ArgumentParser
from pathlib import Path
from math import prod

if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument("filename", type=Path, help="Required input file path")
    args = parser.parse_args()

    # count unique ids
    # could use defaultdict or counter, but this is more fun
    count = {}

    with args.filename.open('r') as f:
        for line in f:
            value = int(line)
            try:
                count[value] += 1
            except KeyError:
                count[value] = 1

    # get the top n
    # being clever here: this will sort the keys (ids) by the value for each
    ordered = sorted(count, key=count.get, reverse=True)  # ty: ignore[no-matching-overload]

    print(f'Part 1: {prod(ordered[:3])}')
    print(f'Part 2: {prod(ordered[-3:])}')
