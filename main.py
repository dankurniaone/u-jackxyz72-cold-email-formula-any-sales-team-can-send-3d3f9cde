#!/usr/bin/env python3
"""Cold email formula entry: writes the formula text to entry.txt."""
import os

ENTRY = """SUBJECTS (pick one)
1. [Trigger] at [Company] — worth a look?
2. [Peer company] cut [pain] by [X%] — how?
3. Quick question on [workflow], [Name]?

OPENER + PITCH
Hi [Name] — saw [trigger: new hire / launch / expansion] at [Company].
Teams at that stage usually lose [X hours or $] a week to [pain].
[Product] fixes that by [mechanism, six words max]; [peer company]
got [specific result] in [timeframe].

CALL TO ACTION
Open to a 15-minute teardown of how [Company] would use it? If not,
reply "no" and I'll close the loop — no hard feelings.

FOLLOW-UP (send day 3, same thread)
[Name], floating this up. Want the 2-minute breakdown instead of a
call? A simple yes/no works. If the timing is off, tell me when to
check back and I'll disappear until then.

FILL BEFORE SENDING: one real trigger, one quantified pain, one peer
result. If you can't name all three, don't send it yet.
P.S. Happy to send the [peer] numbers first if a call is too much."""


def main():
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside gate 1-1000"
    assert ENTRY.strip(), "entry is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
