#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

One sentence, at most 200 characters, spoken by the bus itself.
Winner of an 8-variant blind tournament (TOURNAMENT.md), 3-0,
that steered clear of the field's saturated pigeon-in-the-mirror,
ringing-bell, fare-box, bakery-truck, tuna-passenger and generic
timetable premises: this bus mistook the waiting rider for part
of the bus-stop poster beside them, and it does not stop for
advertising. Final sentence: 142 characters.

Output contract (harness program/v1): the sentence goes to
entry.txt inside $MAKEFUN_OUTPUT_DIR, falling back to
$OUTPUT_DIR, then /output, written fresh with mode 0644 so the
grader can read it regardless of umask. It is also printed.
Standard library only, no network, no input, deterministic.
"""

import os
import re
import sys
from pathlib import Path

EXCUSE = (
    "You stood as still as the grinning poster man beside you, "
    "soup and all, so I took you both for advertising, and I do "
    "not stop for advertising."
)

MAX_CHARS = 200
FORBIDDEN = re.compile(r"https?://|www\.|@\w", re.IGNORECASE)


def validate(sentence: str) -> None:
    """Raise ValueError unless sentence obeys every format rule."""
    if sentence != sentence.strip() or not sentence:
        raise ValueError("entry must be non-empty with no surrounding space")
    if any(ord(char) < 32 or ord(char) == 127 for char in sentence):
        raise ValueError("entry must be exactly one printable line")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(sentence)} chars, limit is {MAX_CHARS}"
        )
    if (
        not sentence.endswith(".")
        or sentence.count(".") != 1
        or "!" in sentence
        or "?" in sentence
    ):
        raise ValueError("entry must be exactly one sentence")
    if FORBIDDEN.search(sentence):
        raise ValueError("entry must not contain links or handles")


def resolve_output_dir(env: dict) -> Path:
    """MAKEFUN_OUTPUT_DIR wins, then OUTPUT_DIR, then /output."""
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = env.get(key, "").strip()
        if chosen:
            return Path(chosen).expanduser()
    return Path("/output")


def main() -> int:
    try:
        validate(EXCUSE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    destination = resolve_output_dir(os.environ)
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
