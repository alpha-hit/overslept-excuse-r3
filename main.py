#!/usr/bin/env python3
"""Round-3 (final) entry for "The Funniest Excuse You Overslept With".

Brief: exactly one line of comedy, the funniest excuse for
oversleeping, 120 characters at most, compared pairwise by a judge.
Round 2's deadpan domestic timeline ("Still Holding One Sock",
673/6279) proved that a speaker who did everything right, frozen
mid-task by two clock times, beats blaming an alarm, cat or
blanket. This final round keeps that proven skeleton, drops the
sock entirely, and sharpens the payoff into a visible asymmetry
the speaker has to wear to work.

Three original candidates drafted in this session:

1. CHOSEN (114 chars) -- "I ironed the left sleeve at 6:30, sat
   for one minute while it reheated, and woke at 9:18 half-crisp,
   half-creased." Every beat is concrete: one named sleeve, an
   iron that only needed to reheat, a promised single minute that
   silently became 168. The closing pair does the judging work in
   four syllables -- half of him made it to work, half never left
   the bed -- and unlike a held object, the evidence is worn, so
   the excuse is still on display when he tells it.

2. REJECTED (116 chars) -- "I made toast at 6:20, buttered it, sat
   down to eat, and woke at 9:44 with my cheek buttered and the
   toast untouched." The buttered cheek is a good slapstick image,
   but it carries two receipts (cheek and untouched toast) that
   compete for the last beat, and the reader must infer the
   face-first landing; the ironed sleeve needs no inference.

3. REJECTED (113 chars) -- "Up at 6:05, teeth brushed, I sat on
   the bath edge to rinse and woke at 9:31, toothpaste dried
   white down my chin." Specific, but sitting on the bath edge to
   rinse feels staged rather than lived, and dried toothpaste
   reads gross before it reads funny; pairwise, gross loses to
   crisp-versus-creased.

Running this file validates the pinned line against its timeline,
character/word counts and SHA-256, writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt), reads it back, and
prints it. Standard library only; fully deterministic.
"""

import hashlib
import os
import sys
from pathlib import Path

TITLE = "Half-Crisp, Half-Creased"
CAP = 120

# The morning, as the excuse tells it, beat by beat in order.
TIMELINE = [
    "I ironed the left sleeve at 6:30",
    "sat for one minute while it reheated",
    "woke at 9:18",
    "half-crisp, half-creased",
]

LINE = (
    "I ironed the left sleeve at 6:30, sat for one minute while "
    "it reheated, and woke at 9:18 half-crisp, half-creased."
)

PINNED_CHARS = 114
PINNED_WORDS = 20
PINNED_SHA256 = (
    "b5d3ba21e3c70f34ae8c681de35f05039928fca1031eb8c57239713db8653657"
)

# Frames this board has already saturated, plus round 2's sock:
# the final line must not relapse into any of them.
FORBIDDEN = ("alarm", "cat", "blanket", "custody", "union", "dream",
             "snooze", "hostage", "boss", "raid", "sock", "toast",
             "toothpaste")


def validate(line):
    """Raise ValueError unless the line is exactly the entry."""
    if line.count("\n") or line.count("\r"):
        raise ValueError("entry must be a single line")
    if len(line) > CAP:
        raise ValueError("over the 120-character cap: %d" % len(line))
    if len(line) != PINNED_CHARS:
        raise ValueError("char count drifted: %d" % len(line))
    if len(line.split()) != PINNED_WORDS:
        raise ValueError("word count drifted: %d" % len(line.split()))
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != PINNED_SHA256:
        raise ValueError("sha256 drifted: %s" % digest)
    lowered = line.lower()
    for word in FORBIDDEN:
        if word in lowered:
            raise ValueError("saturated frame crept back: %s" % word)
    # Every timeline beat must appear, in order, in the line.
    cursor = 0
    for event in TIMELINE:
        at = line.find(event, cursor)
        if at < 0:
            raise ValueError("timeline event missing: %s" % event)
        cursor = at + len(event)
    # The joke's arithmetic: the promised one minute, 6:30 to 9:18,
    # actually ran 168 minutes, and the worn asymmetry must close.
    start = 6 * 60 + 30
    end = 9 * 60 + 18
    if end - start != 168:
        raise ValueError("morning gap is not 168 minutes")
    if "one minute" not in line:
        raise ValueError("the promised minute is missing")
    if not line.endswith("half-crisp, half-creased."):
        raise ValueError("punchline is not the closing image")
    if line.count("half-") != 2:
        raise ValueError("expected exactly two halves")
    # The left sleeve is the crisp half; naming it is what lets the
    # closing asymmetry be pictured sleeve by sleeve.
    if line.count("left sleeve") != 1:
        raise ValueError("expected exactly one named sleeve")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(out_dir, "entry.txt") if out_dir else Path("entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise ValueError("entry.txt read-back mismatch")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
