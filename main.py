"""make.fun entry: The Solana One-Liner Open.

Writes one line of copy that pitches Solana to someone who has never
used the network to /output/entry.txt: a single line of at most 200
characters. Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. On-subject: the network itself, not a coin, a price or a return --
   sending money on Solana, what the network does for a non-user.
2. Concreteness: a dinner bill split with a friend abroad, the waiter
   bringing the change, the tip -- a scene with a built-in timer.
3. Originality: two turns in one scene -- the waiter's timing, then
   "no bank ever sat at the table" (the bank as an unwanted dinner
   guest).
4. Repeatability: both turns are quotable aloud ("before the waiter
   brings the change", "no bank ever sat at the table").
5. Plain reading: every word is in a non-crypto reader's vocabulary --
   no SOL, token, price, blockchain, TPS or validator.
"""

import os
import sys

LINE = "Split the dinner bill with a friend in another country on Solana and the money arrives before the waiter brings the change \u2014 for less than the tip, and no bank ever sat at the table."

MAX_CHARS = 200

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        sys.stderr.write("entry length %d outside 1-%d\n" % (len(LINE), MAX_CHARS))
        return 1
    if not LINE.strip():
        sys.stderr.write("entry is only whitespace\n")
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        sys.stderr.write("entry must be exactly one sentence\n")
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, ENTRY_FILENAME), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
