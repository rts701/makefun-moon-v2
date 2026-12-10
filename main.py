#!/usr/bin/env python3
"""make.fun entry: the Moon's one-line review of Earth.

The program carries one line — the Moon, after four billion years of
pulling Earth's tides, giving its verdict on what it got in return —
from this file to entry.txt, where the harness reads it.
"""
import os
from pathlib import Path

# The line: four billion years of tide-pulling, repaid with a flag, a golf
# ball, and a species that still howls at the Moon.
LINE = "Four billion years pulling your tides, and my thanks is a flag, a golf ball, and a species that still howls at me."


def write_line(text, folder):
    """Save the line as folder/entry.txt with mode 0644."""
    # The bounty gate: one line, 1-140 characters, nothing but the line.
    assert 1 <= len(text) <= 140, "line must be 1-140 characters"
    assert text.strip(), "line must not be whitespace only"
    assert "\n" not in text, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    # The harness points MAKEFUN_OUTPUT_DIR at /output; without it, the
    # line still lands in /output/entry.txt when run by hand.
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_line(LINE, out_folder)


if __name__ == "__main__":
    main()
