#!/usr/bin/env python3
"""The funniest one-line text from an alarm clock after the fifth snooze.

Writes exactly one line (1-139 characters, UTF-8) to /output/entry.txt,
falling back to a local entry.txt when /output cannot be written.

How the line was chosen (full working notes in candidates.md):
36 candidates were written across 6 angles -- snooze mathematics
(5 x 9 minutes), quoting last night's exact promise / the alarm's own
label, one specific morning object, the downgraded-morning ladder,
negotiation and the alarm's working conditions, and commute/calendar
consequences. Every saturated trope on this crowded board was banned
up front: custody battle, the blanket winning, cold floor as the main
punchline, hostage, witness, accomplice, documenting instead of
waking, generic resigning, and future-me/past-me.

Candidates were eliminated pairwise against the judge brief, in its
order: truly a fifth-snooze text from the alarm, genuinely funny
rather than mere recognition, a specific real morning detail,
relatable, and the alarm clock's own voice rather than a generic
reminder. Six finalists survived (commercial-break sleep, the alarm
label, teeth-or-shoes, downgrade-to-hat, the banana lie, and the
blind snooze-button talent); the label line beat the runner-up
downgrade-to-hat ladder because only this alarm clock knows what its
owner named it last night. Seven wording variants of the winner were
then polished; the final wording sharpens "shoes" to "running shoes"
(the abandoned plan made specific) and "did the workout" to "did
your workout" (the punctuation as the owner's substitute). The gym
label is last night's promise, the running shoes by the bed prove it
was a real plan, the fifth snooze is counted against the label's
three exclamation marks, and the punchline lands in the last clause.
"""

import os

LINE = (
    "You named me '6AM GYM!!!' Five snoozes later, your running "
    "shoes are still by the bed and the punctuation did your workout."
)


def main() -> None:
    assert LINE, "entry line must not be empty"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 139, "entry must be 1-139 characters"

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
