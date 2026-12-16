#!/usr/bin/env python3
"""Emit a ready-to-send cold email formula as entry.txt.

Design notes, in my own words: the subject block gives three distinct
angles to test (outcome, observed trigger, manual pain) instead of one
generic pitch. The opener stays at two sentences so a rep only swaps the
bracketed placeholders: a noticed trigger, the cost of the current pain,
the product removing that step, and one peer result as proof. The ask is
deliberately tiny -- replying with a single word beats booking a call --
and the day-four follow-up repeats that same one-word choice while also
offering an easy "no" so the prospect never feels trapped.

The text is constant, so every run produces identical bytes. The output
directory comes from MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os

ENTRY = """SUBJECT (test A/B/C)
A. [company] + [outcome]?
B. Saw [trigger] at [company]
C. Still doing [pain] by hand?

Hi [name] — [trigger] at [company] caught my eye. Most teams then lose [hours/cost] to [pain]; [product] removes that step, and [peer company] saw [result] in [timeframe].

Want the one-page breakdown for [company]? Reply "send" and it's yours — no call needed.

[your name] · [role]

FOLLOW-UP (day 4)
Subject: Re: [subject above]
Hi [name], floating this up once. The breakdown shows the [outcome] math for a team your size and takes a minute to scan. Reply "send" and I'll share it today; reply "no" and I won't chase.
"""


def output_path():
    """Resolve where entry.txt belongs, creating the folder if needed."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
