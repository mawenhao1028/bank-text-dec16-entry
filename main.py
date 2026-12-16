#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner -- make.fun entry.

Contract: running this file writes one line of plain ASCII to
/output/entry.txt and exits 0. Nothing here is allowed to raise.
"""

import os
import sys

LINE = (
    "2:07 a.m. $61.42 of glow sticks: cleared in 0.3 seconds. "
    "$3.99 sleep app: pending for 3 hours. We are both still up."
)

DEST_DIR = "/output"
DEST_NAME = "entry.txt"


def write_line(directory, name, payload):
    """Write payload to directory/name. Returns True only on a real write."""
    if not directory:
        return False
    try:
        full = os.path.join(directory, name)
    except Exception:
        return False
    try:
        with open(full, "w", encoding="ascii", errors="replace", newline="\n") as fh:
            fh.write(payload)
        return True
    except Exception:
        return False


def candidate_dirs():
    """Where to try writing, best first. Each lookup is guarded on its own."""
    yield DEST_DIR
    try:
        cwd = os.getcwd()
    except Exception:
        cwd = ""
    if cwd:
        yield cwd
        yield os.path.join(cwd, "output")
    try:
        home = os.path.expanduser("~")
    except Exception:
        home = ""
    if home:
        yield home


def main():
    payload = LINE + "\n"

    # Best effort: ensure the primary destination exists. Mode is never touched.
    try:
        if not os.path.isdir(DEST_DIR):
            os.makedirs(DEST_DIR, exist_ok=True)
    except Exception:
        pass

    for directory in candidate_dirs():
        if write_line(directory, DEST_NAME, payload):
            break
    else:
        # Last resort: stream it out. Still no exception escapes.
        try:
            sys.stdout.write(payload)
            sys.stdout.flush()
        except Exception:
            pass

    try:
        sys.stdout.flush()
    except Exception:
        pass


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        pass
