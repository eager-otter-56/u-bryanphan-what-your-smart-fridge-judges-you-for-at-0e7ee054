#!/usr/bin/env python3
"""Smart-fridge group-chat line for the fourth 2 AM door opening."""

import argparse
import os

ENTRY = (
    "Fourth visit tonight: you have inspected the same cheese four times, "
    "and it has filed a restraining order."
)


def output_path(cli_output):
    """Resolve where entry.txt goes.

    --output may name the file itself or a directory to put it in.
    Otherwise MAKEFUN_OUTPUT_DIR names the directory, and failing
    both, the grader's default /output is used.
    """
    if cli_output:
        if cli_output.endswith(".txt"):
            return cli_output
        return os.path.join(cli_output, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default=None, help="accepted, unused")
    parser.add_argument("--output", default=None, help="output file or directory")
    args = parser.parse_args()

    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(f"entry is {len(ENTRY)} chars, outside the 1-180 gate")

    path = output_path(args.output)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file is exactly the 106-character line.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
