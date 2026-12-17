import os

ENTRY = """THE 1-OR-2 COLD EMAIL (6 blanks, 90 seconds to send)
Blanks: [Name] [trigger] [leak] [peer] [result] [product]

Subjects (pick 1):
1. [Name], 1 or 2?
2. How [peer] cut [leak]?
3. Quick one on [leak]

Hi [Name],
Saw [trigger: "you opened a second warehouse in March"]. Teams at that stage usually leak money on [leak: "manual invoice chasing"], often 6+ hrs a week of it.
[Peer: "Northwind, 40 staff"] fixed that with [product] and got [result: "paid 11 days faster within 60 days"]. No new headcount, no rip-and-replace.
Reply 1 and I'll send the 3-step breakdown they used. Reply 2 and I'll close the loop. Either answer helps.
[Your name]

Follow-up (day 3, same thread):
[Name], still 1 or 2? 1 is the breakdown, a 2-minute read. 2 closes it. If [leak] isn't yours to fix, who owns it?

Rules: one trigger you can point to, one number you can prove. Delete any line you can't back up. If a sentence fits every prospect, cut it.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
