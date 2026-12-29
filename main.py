"""Write the keys' one-sentence excuse to entry.txt.

Candidate selection (see build-log.md for all eleven drafts, scored against
the winner pattern): the winning line was the only draft carrying every
proven element at once -- the owner's exact quoted phrase ("you're in
charge"), the keys' price and physical limit (£4, no hands), a second actor
who has already acted irreversibly (Marta already paid the locksmith £90),
an exact time (7:42), and a closing of three words. Drafts missing the
paid consequence or the quote scored lower and were cut.
"""

import os
import sys

ENTRY = (
    "You said \"you're in charge\" at 7:42 to £4 keys with no hands, "
    "so Marta already paid the locksmith £90—management regrets everything."
)


def validate(text):
    """Gate guard: 1-200 chars, non-blank, one line, one sentence."""
    if not text.strip():
        return False
    if not 1 <= len(text) <= 200:
        return False
    if "\n" in text or "\r" in text:
        return False
    if text != text.strip():
        return False
    if not text.endswith("."):
        return False
    # Exactly one sentence terminator in total: the final period. A second
    # ".", "!" or "?" anywhere would spill into a second sentence.
    if sum(text.count(mark) for mark in ".!?") != 1:
        return False
    return True


def main():
    if not validate(ENTRY):
        print("entry violates the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
