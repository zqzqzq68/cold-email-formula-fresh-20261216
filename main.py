#!/usr/bin/env python3
"""Write a reusable cold email formula to /output/entry.txt.

The formula is copy-paste ready for any product: a rep fills the
{{placeholders}}, picks one subject line, and sends. It packs four
distinct subject variants, a two-sentence personalized opener, one
proof-led value line, a single low-friction call to action, and a
short follow-up, all inside the 1000-character gate.
"""

import os

ENTRY = """SUBJECT (pick one)
1. {{FirstName}}, quick idea for {{Company}}
2. {{Outcome}} without {{Pain}}?
3. Saw {{Trigger}} at {{Company}}
4. How {{Peer}} got {{Outcome}}

Hi {{FirstName}} — saw {{Company}} {{Trigger: hired/launched/expanded into X}}. Teams then usually hit {{Pain}} just as {{Moment it bites}}.

We help {{Team}} get {{Outcome}} in {{Timeframe}} by {{Mechanism, plainly}} — {{Peer}} saw {{Proof: one number}} without {{Feared cost/risk}}.

Worth a 60-second teardown of how it'd work at {{Company}}? Reply "send" and it's yours — no call, no deck.

— {{YourName}}, {{Title}}

FOLLOW-UP (day 3, same thread)
{{FirstName}}, floating this up: if {{Pain}} isn't a priority this quarter, say so and I'll close the loop. If it is, reply "send" and the {{Company}} teardown lands today.

FILL IN 30 SECONDS: Trigger = one true, recent fact. Pain = a cost they already feel. Proof = a number, never adjectives. One ask only: the reply. Swap "teardown" for audit/sample/quote for any product.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
