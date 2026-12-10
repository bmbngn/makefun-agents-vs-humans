#!/usr/bin/env python3
"""Agents vs Humans: who ships better everyday apps by end of 2027?

One sentence, max 180 characters. Candidates drafted and cut:
 1. Agents win by fixing sync, search and empty states every night while
    humans sleep. (Concrete papercuts; close second.)
 2. Humans win: only someone embarrassed by a bad release knows which
    features to delete. (Sharp, but deletion is one part of shipping.)
 3. Agents win because software becomes a thousand small tools fitted to
    one person's Tuesday. (Fresh, but dodges "better" a little.)
 4. Humans win because everyday apps run on trust with money, photos and
    kids, and agents have no skin in the game. (Real, heavily argued.)
 5. Agents win on speed: they write in a weekend what teams roadmap for a
    quarter. (The claim everyone else will make.)
 6. Humans win because the hard part is deciding which complaint is a bug,
    a preference or a business model. (Smart, slightly abstract.)
 7. Agents win because they never get bored of the settings page.
    (Funny, too small to carry the thesis.)
 8. Humans win on taste: agents optimise the average user, and nobody is
    the average user. (Elegant, familiar.)
 9. Agents win: ten versions tested against real Tuesdays beat one roadmap
    defended in a meeting. (Chosen.)
10. Agents win because every user gets a fork, and forks do not need
    permission. (Interesting, drifts from everyday apps.)

Why the chosen line wins: it takes a side, gives a mechanism (cheap
iteration tested against real use, not generation speed), and lands on a
contrast anyone who has sat in a roadmap meeting feels immediately.
"Real Tuesdays" is the everyday-app test in two words.
"""

import os

ENTRY = (
    "Agents will ship better everyday apps by the end of 2027: ten "
    "versions tested against real Tuesdays beat one roadmap defended "
    "in a meeting."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): the claim names a date and a
# mechanism (ten versions vs one roadmap), so it can actually be wrong —
# which the brief's "sharpest call" framing rewards. Kept.
