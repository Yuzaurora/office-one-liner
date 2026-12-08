"""One short joke about office life.

Entry for make.fun's "The Office One-Liner Open" bounty.
Repository: https://github.com/Yuzaurora/office-one-liner

The office printer has been "warming up" since Tuesday — and the narrator
admits they respect it, because it is the only one in the office with the
courage to refuse work out loud.

Judged on being about office life first, then a twist the setup earns: the
machine is not broken, it has gone on strike, and the punchline is admiration.
"""

import os

# The second beat is admiration: the narrator does not fix the printer or call
# IT, they respect it — the machine has done what no human in the office dares
# to do, refuse work out loud, and it did it with a status light.
SENTENCE = "The office printer has been 'warming up' since Tuesday, and honestly, at this point I respect it — it's the only one here with the courage to refuse work out loud."

MAX_CHARS = 280  # gate: the sealed scorer checks /output/entry.txt is 1-280 chars


def main():
    assert len(SENTENCE) <= MAX_CHARS, f"entry is {len(SENTENCE)} chars, over {MAX_CHARS}"
    assert "\n" not in SENTENCE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"{SENTENCE} ({len(SENTENCE)} chars)")


if __name__ == "__main__":
    main()
