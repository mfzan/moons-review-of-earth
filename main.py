#!/usr/bin/env python3
"""The Moon's Review of Earth — make.fun entry.

Writes one line, in the Moon's voice, reviewing Earth after four billion
years of watching it, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when
set). The program is fully deterministic: the same line on every run, no
randomness, no network access, no input files, standard library only.

The line itself is the entry. It leans on three things only the Moon could
say: the tides it has spent four billion years pulling, the species that
started staring back at it, and Earth's lights blinking on below — framed
as a tired reviewer's one complaint, that humanity calls the blinking
lights "progress". The sting is in the last word: after all that time,
this is what Earth has to show for itself.
"""

import os
import sys

# The Moon's review: 123 characters, inside the 1-140 gate (verified by
# len() on the exact string, not estimated).
LINE = (
    "Four billion years pulling your tides, and all you've learned is to "
    "stare back at me and call the blinking lights progress."
)

LIMIT = 140


def check_line(text):
    """Refuse to write anything the gate would reject."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")
    if any(ord(c) < 0x20 for c in text):
        raise ValueError("entry holds a control character")
    if len(text) > LIMIT:
        raise ValueError("entry is %d chars, over the %d cap" % (len(text), LIMIT))


def write_entry():
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Create the directory only when it is missing; never chmod it — in the
    # grader it is root-owned and only writable, so chmod there fails.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    # The grader collects outputs as another user, so the file must be
    # world-readable no matter what umask the process runs under.
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != LINE:
        raise ValueError("entry.txt on disk is not the entry line")
    check_line(on_disk)
    print("wrote %d chars to %s" % (len(LINE), path))


if __name__ == "__main__":
    try:
        write_entry()
    except ValueError as err:
        print("error: %s" % err, file=sys.stderr)
        sys.exit(1)
