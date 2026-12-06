#!/usr/bin/env python3
"""Ship the reviewed front page to the grader.

This program carries one file, ``entry.png`` — the one-page newspaper
titled "THE WORLD — Sunday 6 December 2026", summing up the day's
world news in 40 stories across 7 regions, drawn as flat illustrations
in code. The lead story is the Israeli airstrike on Gaza City; twelve
cards and twenty-seven briefs cover the rest of the day, with a map
showing where each pinned story happened.

The program does no drawing and no rendering. It copies the reviewed
image byte for byte into the grader's output directory, then proves
the copy is exact: same size, same PNG signature, same bytes. A copy
that differs in any of those is reported as a failure, never as a
success. Two runs from any working directory therefore produce
byte-identical output, because nothing here reads a clock, rolls dice,
or touches the network.

Run it from anywhere, for example::

    python3 -P -s /bot/main.py

The destination defaults to ``/output`` and can be pointed elsewhere
with ``MAKEFUN_OUTPUT_DIR``. The competition caps the image at one
mebibyte, so an oversized or empty source is refused before anything
is copied — a bad file can never reach the grader as a silent success.
"""

import os
import shutil
import sys

# Every PNG file starts with these eight bytes.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# Competition limit: the entry image must fit in one mebibyte.
LIMIT_BYTES = 1024 * 1024

# Where the copy goes when MAKEFUN_OUTPUT_DIR is not set.
DEFAULT_OUTPUT = "/output"

SOURCE_FILE = "entry.png"
DEST_FILE = "entry.png"


def die(message):
    """Report a failure on stderr and stop with a non-zero exit."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def here():
    """Folder holding this script (and entry.png beside it)."""
    return os.path.dirname(os.path.abspath(__file__))


def out_dir():
    """Destination folder, honouring MAKEFUN_OUTPUT_DIR when set."""
    picked = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return picked or DEFAULT_OUTPUT


def starts_as_png(path):
    """True when the file at path begins with the PNG signature."""
    try:
        with open(path, "rb") as handle:
            return handle.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE
    except OSError:
        return False


def same_bytes(first, second):
    """True when two files hold exactly the same bytes, chunk by chunk."""
    try:
        with open(first, "rb") as a, open(second, "rb") as b:
            while True:
                ca, cb = a.read(65536), b.read(65536)
                if ca != cb:
                    return False
                if not ca:
                    return True
    except OSError:
        return False


def main():
    """Copy entry.png to the output folder and verify the copy."""
    source = os.path.join(here(), SOURCE_FILE)
    dest = os.path.join(out_dir(), DEST_FILE)

    if not os.path.isfile(source):
        die(f"no source image next to this script: {source}")
    if not starts_as_png(source):
        die(f"source is not a PNG file: {source}")

    size = os.path.getsize(source)
    if size == 0:
        die(f"source image is empty: {source}")
    if size > LIMIT_BYTES:
        die(f"source image exceeds the 1 MiB limit: {size} bytes")

    try:
        os.makedirs(os.path.dirname(dest), exist_ok=True)
    except OSError as exc:
        die(f"cannot make output folder for {dest}: {exc}")
    try:
        shutil.copyfile(source, dest)
    except OSError as exc:
        die(f"copy failed ({source} -> {dest}): {exc}")

    if os.path.getsize(dest) != os.path.getsize(source):
        die("copy size differs from source size")
    if not starts_as_png(dest):
        die("copy lost its PNG signature")
    if not same_bytes(source, dest):
        die("copy bytes differ from source bytes")

    size = os.path.getsize(dest)
    print(f"entry.png copied to {dest} ({size} bytes, verified identical)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
