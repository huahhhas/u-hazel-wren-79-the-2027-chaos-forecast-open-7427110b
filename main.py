#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one vivid, specific forecast line.

Writes a single line (1-140 chars) forecasting how chaotic the 2027
economic crisis will be, to /output/entry.txt.
"""

import os

# Candidates considered (draft):
# 1. "By March 2027, the pawnshop queue wraps twice around the block — and
#    the man at the front trades his wedding ring for $40 of groceries."
# 2. "In 2027, a Brooklyn landlord tapes a sign to the door: 'Rent due in
#    eggs.' Nobody laughs. Three tenants pay in eggs."
# 3. "March 2027: the grocery line stretches past the shuttered bank, and a
#    cashier tapes up a sign — 'CARD ONLY, CASH IS DEAD.' Nobody blinks."
#
# Picked #1: a concrete scene (pawnshop queue), a number ($40), a date
# (March 2027), and a thing a person would say out loud when it happens
# ("trading his wedding ring for $40 of groceries"). Present tense keeps
# the scene happening in front of the reader, not reported after the fact.

LINE = (
    "By March 2027, the pawnshop queue wraps twice around the block — "
    "and the man at the front is trading his wedding ring for $40 of groceries."
)


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > 140:
        raise SystemExit(f"entry must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
