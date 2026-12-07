#!/usr/bin/env python3
"""One Line Only: write the excuse line to /output/entry.txt.

The contest gate wants UTF-8 text of 1 to 120 characters, not only white space.
The line is the whole entry: a program that writes one sentence and prints it.
"""
import os
import pathlib

LINE = "I was late because I spent 25 minutes choosing a shirt that said I was on time."
CAP = 120


def build_line() -> str:
    """The excuse, kept as one sentence so the gate reads exactly what is judged."""
    return LINE.strip()


def write_entry(text: str) -> None:
    """Write the line to the output directory the harness collects from."""
    # The harness collects entry.txt from the output directory it names.
    for target in [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"]:
        if not target:
            continue
        folder = pathlib.Path(target)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
        return
    raise SystemExit("no writable output directory")


def main() -> None:
    line = build_line()
    if not (1 <= len(line) <= CAP):
        raise SystemExit(f"the line must be 1 to {CAP} characters, not {len(line)}")
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
