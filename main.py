#!/usr/bin/env python3
"""Name the Final Boss v2 — "The Last Verdict" — make.fun bounty entry.

The task: invent ONE original final-boss name (1-3 words) and write it,
alone, to /output/entry.txt. Judging is blind pairwise comparison by a
judge model (z-ai/glm-5.3-flash), scored in this order: an original
1-3 word name, epic when spoken aloud, memorable, fitting the final
encounter of a game, and not stitched together from common fantasy or
sci-fi name parts.

The v2 concept: finality + judgment. "Verdict" is a sentence handed
down at the end — a gavel falling, a judgment that cannot be appealed.
"The Last Verdict" is the being that stands at the end of the game and
reads out the final judgment. No invented fantasy root, no -vath /
-thak / -mor suffix, nothing a player has heard a hundred times before:
two plain English words, "Last" and "Verdict", combined into a name
that only makes sense as the last thing you face.

Why v1 lost: "Kronvath, the Undying" finished round 1 at rank 812/1138.
"Kronvath" is Kronos + -vath, the kind of patchwork any fantasy name
generator produces, and "the Undying" is a generic epithet. It lost on
freshness and memorability — a judge hearing it in a pair against a
cleaner name has nothing to hold on to. v2 drops the invented proper
name entirely and bets on the opposite: a name built from ordinary
words whose combination is unmistakable, easy to say, and impossible
to confuse with another boss.

Spoken aloud, "The Last Verdict" lands in three beats — the, last,
verdict — each word heavier than the one before, like a sentence being
read out before the fight begins. Three words, 16 characters, inside
the 1-60 character gate.

Pick: "The Last Verdict".
"""

import os

ENTRY = "The Last Verdict"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
