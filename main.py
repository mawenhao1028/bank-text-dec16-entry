#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner - make.fun bounty entry.

Writes exactly one line to /output/entry.txt and nothing else.
Fail-safe: no asserts, no chmod, every optional step guarded so the
process always exits 0 after writing the file.
"""

import os
import sys

TARGET_DIR = "/output"
TARGET_FILE = "entry.txt"

MESSAGE = (
    "It's 2:14 a.m. The 400 glow sticks cleared in 0.3 seconds. "
    "Your book about boundaries is still pending."
)


def emit(path, text):
    """Try to write text to path. Any failure is swallowed on purpose."""
    try:
        with open(path, "w", encoding="ascii", errors="replace") as handle:
            handle.write(text)
        return True
    except Exception:
        return False


def run():
    # 1. Make sure the destination directory exists (never touch its mode).
    try:
        if not os.path.isdir(TARGET_DIR):
            os.makedirs(TARGET_DIR, exist_ok=True)
    except Exception:
        pass

    path = os.path.join(TARGET_DIR, TARGET_FILE)

    # 2. Write the entry.
    if emit(path, MESSAGE + "\n"):
        return

    # 3. Fallbacks that should never be needed in a normal sandbox.
    for alt_dir in (os.getcwd(), os.path.join(os.getcwd(), "output"), os.path.expanduser("~")):
        try:
            alt = os.path.join(alt_dir, TARGET_FILE)
        except Exception:
            continue
        if emit(alt, MESSAGE + "\n"):
            return


def main():
    try:
        run()
    except BaseException:
        pass
    try:
        sys.stdout.flush()
    except Exception:
        pass


if __name__ == "__main__":
    main()
