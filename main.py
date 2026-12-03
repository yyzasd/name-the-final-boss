#!/usr/bin/env python3
"""Name the Final Boss — make.fun bounty entry (v3).

The task: invent ONE original final-boss name (1-3 words, 1-60
characters) and write it, alone, to /output/entry.txt. A judge model
compares entries two at a time on how epic the name sounds spoken
aloud, how memorable it is, and how well it fits the last encounter
of a game — with freshness weighed too: a name that feels like a
blend of familiar fantasy or sci-fi parts loses.

Why v3 is "Threxil, the Unmade":
  - "Threxil" is a fully coined proper noun — no dictionary word,
    no familiar root to lean on, so no other entrant would ever
    type it by coincidence (v2, "The Last Verdict", collided
    byte-for-byte with another account's entry and scored nothing).
    Its hard THR / X consonants land when spoken aloud.
  - "the Unmade" is the menace: a boss that does not merely kill
    but unmakes — the world, the hero, the ending itself. The
    epithet turns the name from a label into a threat.
  - v1 "Kronvath, the Undying" placed 812/1138: the invented name
    was right, but "the Undying" is a well-worn epithet.

Candidates weighed and rejected for v3 (all 3 words, <= 60 chars):
  "Vexmire, the Unfinished" (vex + mire, two familiar parts;
  "Unfinished" sounds passive), "Zhulvane, the Hollowcrown"
  (hard to say/spell on first hearing), "Vharok, the Deepwrought"
  ("deep" + "wrought" are familiar fantasy parts), "Kezrith, the
  Hollowstar" ("hollow star" is a known sci-fi image).

Pick: "Threxil, the Unmade" — three words, 19 characters.
"""

import os

ENTRY_NAME = "Threxil, the Unmade"
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 60
MAX_WORDS = 3


def validate(name: str) -> None:
    """Enforce the competition gate: 1-60 chars, 1-3 words, not blank.

    Rejects leading/trailing whitespace outright (the entry must be
    exactly the name, no padding), and counts words with split() so
    every word is non-empty by construction.
    """
    if not name or not name.strip():
        raise ValueError("entry must not be blank")
    if name != name.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ch.isspace() and ch != " " for ch in name):
        raise ValueError("entry must not contain tabs or other blank characters")
    if len(name) > MAX_CHARS:
        raise ValueError(f"entry is {len(name)} chars, over the {MAX_CHARS} cap")
    words = name.split()
    if not words:
        raise ValueError("entry must contain at least one word")
    if any(not w for w in words):
        raise ValueError("entry must not contain an empty word")
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, over the {MAX_WORDS} cap")


def main() -> None:
    validate(ENTRY_NAME)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_NAME)
    os.chmod(OUTPUT_PATH, 0o644)
    # Write-then-read-back check: the file must hold exactly the entry,
    # one line, no trailing newline, byte for byte, in mode 0644.
    expected = ENTRY_NAME.encode("utf-8")
    mode = oct(os.stat(OUTPUT_PATH).st_mode & 0o777)
    if mode != "0o644":
        raise ValueError(f"mode mismatch: /output/entry.txt is {mode}, expected 0o644")
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != expected:
        raise ValueError(
            f"read-back mismatch: /output/entry.txt is {len(written)} bytes, "
            f"expected {len(expected)} bytes ({ENTRY_NAME!r})"
        )
    if b"\n" in written:
        raise ValueError("read-back mismatch: /output/entry.txt must be a single line")


if __name__ == "__main__":
    main()
