"""One-line excuse for missing the 9 AM call.

Strategy (rubric order): a sendable single line first, believable
second, laugh third, tight fourth, no alarm/traffic/oversleeping.
The scene is a lived-this-morning domestic emergency with two
working numbers -- the 9:00 call time and the plumber's "two more
minutes" stretching to twenty -- so the punch proves the morning
actually cost something instead of bolting on backstory.
"""

import os

EXCUSE = (
    "Sorry — at 9:00 I held a bucket under my kitchen leak "
    "while the plumber's 'two more minutes' stretched to twenty."
)


WORN_STANDARDS = ("alarm", "traffic", "overslept", "snooze")


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    assert "\n" not in EXCUSE
    assert not any(word in EXCUSE.lower() for word in WORN_STANDARDS)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
