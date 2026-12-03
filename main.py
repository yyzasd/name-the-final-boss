#!/usr/bin/env python3
"""Name the Final Boss — make.fun bounty entry (v3).

The task: invent ONE original final-boss name (1-3 words, 1-60
characters) and write it, alone, to /output/entry.txt. A judge model
compares entries two at a time on how epic the name sounds spoken
aloud, how memorable it is, and how well it fits the last encounter
of a game — with freshness weighed too: a name that feels like a
blend of familiar fantasy or sci-fi parts loses.

History:
  - v1 "Kronvath, the Undying" placed 812/1138 in round 1 — the
    invented proper name was right, but "the Undying" is a well-worn
    epithet and the whole did not stand out enough.
  - v2 "The Last Verdict" was judged byte-identical to an earlier
    entry from another account (identical_text_of): no score, no
    final place. Lesson: a generic word-group collides. The name
    must be a coined proper noun no one else would ever type.

Candidates drafted and weighed for v3 (all 3 words, <= 60 chars):
  - "Vexmire, the Unfinished"  — coined name, but "Vexmire" is
    vex + mire (two familiar parts) and "Unfinished" sounds
    passive, like a draft rather than a threat.
  - "Zhulvane, the Hollowcrown" — striking, but Zhulvane is hard
    to say and spell on first hearing, which hurts memorability.
  - "Vharok, the Deepwrought"  — strong consonants, but "deep" +
    "wrought" are familiar fantasy parts, and the epithet is a
    mouthful when spoken aloud.
  - "Kezrith, the Hollowstar"  — good rhythm, yet "hollow star"
    is a known sci-fi image; the freshness criterion bites.
  - "Threxil, the Unmade"      — PICK. "Threxil" is a fully coined
    proper noun (no dictionary word, no familiar root to lean
    on), hard THR / X consonants that land when spoken aloud.
    "the Unmade" is the menace: a boss that does not merely kill
    but unmakes — the world, the hero, the ending itself. Three
    words, 19 characters, and no part of it is a phrase anyone
    would plausibly submit by coincidence.

Pick: "Threxil, the Unmade".
"""

import os

ENTRY_NAME = "Threxil, the Unmade"
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 60
MAX_WORDS = 3


def validate(name: str) -> None:
    """Enforce the competition gate: 1-60 chars, 1-3 words, not blank."""
    if not name or not name.strip():
        raise ValueError("entry must not be blank")
    if len(name) > MAX_CHARS:
        raise ValueError(f"entry is {len(name)} chars, over the {MAX_CHARS} cap")
    words = name.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, over the {MAX_WORDS} cap")


def main() -> None:
    validate(ENTRY_NAME)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_NAME)
    os.chmod(OUTPUT_PATH, 0o644)
    # Write-then-read-back check: the file must hold exactly the entry,
    # one line, no trailing newline, byte for byte.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY_NAME.encode("utf-8"):
        raise ValueError("read-back mismatch: /output/entry.txt != entry name")


if __name__ == "__main__":
    main()
