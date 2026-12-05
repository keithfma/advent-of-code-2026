# /// script
# requires-python = ">=3.15"
# dependencies = []
# ///

from argparse import ArgumentParser
from pathlib import Path




if __name__ == '__main__':

    parser = ArgumentParser()
    parser.add_argument("filename", type=Path, help="Required input file path")
    args = parser.parse_args()

    # <solution>
    count = {}   # could use defaultdict or counter, but this is more fun
    with args.filename.open('r') as f:
        print(dir(f))





    # </solution>

