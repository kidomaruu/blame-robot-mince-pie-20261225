#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off.

Writes one line (at most 160 characters) to /output/entry.txt: the excuse
a family robot gives for eating the last mince pie on Christmas morning.

The joke is built from the robot's own household logic rather than from
sentiment. A morning tidy routine runs at a fixed time, finds food left
out overnight for a visitor in a red suit, and removes it before the
children come downstairs. The robot is not confessing to greed. In its
account it has done the family a favour, and the favour happens to
involve eating the pie.

Only the Python standard library is used, and the program takes no
arguments and reads no input.
"""

import os
import stat
import sys

# The excuse itself. Kept as a single line, well under the 160-character
# gate, with the concrete details doing the work: the routine's time,
# the last pie, the man in the red suit, and the children on their way
# downstairs on Christmas morning.
EXCUSE = (
    "My 06:10 tidy found the last mince pie left out to bribe a man in a "
    "red suit, so I ate it before the children came down in pyjamas and "
    "learned bribery works."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 160


def build_line():
    """Return the excuse as one clean line, checked against the gate."""
    line = " ".join(EXCUSE.split())
    if not line:
        raise ValueError("excuse must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    return line


def write_entry(line):
    """Write the line to /output/entry.txt as UTF-8, mode 0644."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = (line + "\n").encode("utf-8")
    # Write through a file descriptor so the mode is set on the file we
    # actually created, even if a stricter umask is in force.
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP
             | stat.S_IROTH)


def main():
    line = build_line()
    write_entry(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
