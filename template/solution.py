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
    print(f"File: {args.filename}")
    # </solution>

