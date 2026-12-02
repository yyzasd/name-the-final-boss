#!/usr/bin/env python3
"""Name the Final Boss — make.fun bounty entry.

The task: invent ONE original final-boss name (1-3 words) and write it,
alone, to /output/entry.txt. A judge model compares entries two at a time
on how epic the name sounds spoken aloud, how memorable it is, and how
well it fits the last encounter of a game.

Candidate names drafted and weighed:
  - "The Hollow King"      — evocative, but generic; heard it before.
  - "The God-Eater"        — punchy and memorable, but reads as a title,
                             not a name; no proper noun to attach to.
  - "The Last Sovereign"   — elegant, "Last" fits the final encounter,
                             but too courtly, not monstrous enough.
  - "Vorthak the Unending" — strong consonants, but "Unending" is a
                             mouthful and the name feels derivative.
  - "Oblivion's Maw"       — visceral, but more a place than a boss.
  - "Kronvath the Undying" — an invented proper name (original, ownable)
                             plus the epithet "the Undying": a being that
                             cannot die is the ultimate final encounter.
                             Hard K / TH consonants land when spoken aloud,
                             three words, 21 characters, and it follows the
                             classic boss-title pattern (Name, epithet).

Refinement: add the comma — "Kronvath, the Undying". The comma is the
boss-title-card pause ("Malenia, Blade of Miquella"): spoken aloud it
forces a beat before the epithet lands, which is exactly what makes a
final-boss introduction feel epic. Still 3 words, 22 characters, well
inside the 1-60 character gate.

Pick: "Kronvath, the Undying".
"""

import os

ENTRY = "Kronvath, the Undying"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
