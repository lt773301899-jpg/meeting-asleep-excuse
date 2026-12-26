#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Falling Asleep in a Meeting.

make.fun bounty entry: "The Funniest One-Line Excuse for Falling Asleep in a Meeting"
(https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)

Running this writes the excuse to /output/entry.txt and prints it:
exactly one sentence, 160 characters or fewer.
"""

import os

EXCUSE = (
    "Sorry, I wasn't asleep, I was just buffering \u2014 this meeting has "
    "been loading for forty minutes and my brain finally timed out."
)

if __name__ == "__main__":
    if not 1 <= len(EXCUSE) <= 160:
        raise SystemExit("excuse must be 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)
