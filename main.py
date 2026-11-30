#!/usr/bin/env python3
"""The Funniest Gym Excuse — entry program.

Writes a single line to /output/entry.txt: the funniest excuse for
skipping the gym today, chosen against the judge's brief.

Candidate lines weighed against the judge's criteria (plainly an excuse
for skipping the gym today; unexpected turn with the payoff landing on
the last few words; sounds like a real person; one specific vivid
detail; every word doing work):

  - "I'm skipping the gym today — I already did leg day carrying all
    twelve grocery bags in one trip, because I'm not making two."
    Concrete scene (twelve grocery bags, one trip), the twist reframes
    the grocery run as leg day, and the payoff — "because I'm not
    making two" — lands on the last words. Grounded, specific, and
    something a real person would actually say.
  - "Can't go to the gym today — my trainer said rest days build
    muscle, so I've decided to build muscle professionally."
    A clean twist, but the payoff is a wordplay rather than a scene,
    and "build muscle professionally" is a claim anyone could write.
  - "Skipping the gym today — my smartwatch just gave me a trophy for
    standing up, and I don't want to peak this early in the week."
    Vivid detail (the trophy), but the joke leans on the gadget rather
    than on the excuse itself.

The grocery-bags line wins: the most specific scene, the clearest
turn, and the payoff lands last. Verified: 124 characters (126 bytes
UTF-8, the em dash is 2 bytes), one line, inside the gate's 1–200
character window, and byte-identical output across two runs from a
different working directory.
"""

from pathlib import Path

LINE = (
    "I'm skipping the gym today — I already did leg day carrying all "
    "twelve grocery bags in one trip, because I'm not making two."
)


def main() -> None:
    # The harness fixes the output location: /output/entry.txt.
    # Resolve nothing from the working directory.
    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # Exactly one line, no trailing newline: the file is the line itself.
    out_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
