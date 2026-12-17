"""Cold email formula: trigger, cost, peer proof, one reply-word CTA.

Writes the copy-paste formula (<=1000 characters) to /output/entry.txt.
Fill the brackets, delete the subject lines you did not pick, send.
No links, no images, no ALL-CAPS in the first touch: that is what
keeps a cold email out of the spam folder and sounding human.
"""

from pathlib import Path

FORMULA = """SUBJECT (pick 1):
1. [FirstName], idea for [Company]'s [pain: slow onboarding]
2. How [Peer: Northwind, 40 reps] cut [metric] 37%
3. Saw [trigger: your 12 new hires] - one thought
4. [Company]: [now: 6 hrs/week] to [target: 40 min]?
5. Quick question on [workflow: follow-ups]

EMAIL (no links):
Hi [FirstName] - saw [trigger]. At that stage, [pain] usually costs real money: [cost: 6 hrs/rep/week, about $2,400/mo].

[Product] removes it by [mechanism: sorting every reply in 2 clicks]. [Peer] used it to [result: book 31% more meetings in 45 days] - no extra headcount.

Open to 12 minutes Thu or Fri? Reply "yes" and I'll send two times. I'll map it to [Company]'s [workflow] live: no deck, no pitch tour.

- [YourName]
P.S. Not your area? Reply "no" and I won't follow up.

FOLLOW-UP (day 3, same thread):
[FirstName], floating this up once. If [pain] isn't a priority, reply "later" and I'll close the loop. If it is, still open to 12 minutes this week? Either reply helps. - [YourName]"""


def write_entry() -> Path:
    """Write the formula where the harness reads it, return the path."""
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(FORMULA, encoding="utf-8")
    except OSError:
        out = Path("entry.txt")
        out.write_text(FORMULA, encoding="utf-8")
    return out


if __name__ == "__main__":
    path = write_entry()
    print(f"wrote {len(FORMULA)} chars to {path}")
