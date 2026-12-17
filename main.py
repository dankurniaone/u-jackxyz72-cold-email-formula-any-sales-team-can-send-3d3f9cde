import os

TEXT = """SUBJECT (pick one): [Company]'s [trigger] / quick idea for [metric] / [Name], one fix for [pain]

Hi [Name] — saw [specific trigger: launch, hire, review, new location]. Teams at that stage usually hit [pain] within [timeframe], and it quietly costs [metric: hours, replies, margin].

We help [peer type] fix that by [one concrete mechanism], without [thing they dread: new headcount, a rip-and-replace, another dashboard]. [Peer company] cut [pain] by [number] in [days].

Worth a look? I can send a 3-minute teardown of [their page/process] showing exactly where [pain] leaks, or we do 15 minutes Thursday and I bring the fixes. Reply "send" or "call" — either works.

[Your name]
P.S. Wrong person? Point me to whoever owns [metric] and I'll owe you one.

FOLLOW-UP (day 3): [Name], floating this up with the teardown half-done. One finding already: [specific observation]. Want the other two, or should I close the loop?"""

assert 1 <= len(TEXT) <= 1000, len(TEXT)
assert TEXT.strip() == TEXT and "  " not in TEXT

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
