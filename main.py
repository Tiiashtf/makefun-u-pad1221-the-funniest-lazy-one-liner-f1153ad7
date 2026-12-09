#!/usr/bin/env python3
"""Pick the funniest lazy one-liner and write it to /output/entry.txt.

The program holds a small pool of original candidate lines, each rated by
hand on the three things a one-liner lives or dies by: how hard the twist
lands at the end, how fresh the image is, and how likably lazy the voice
sounds. It then scores every candidate, penalising length past a tight
one-liner and stock phrases that have been heard a hundred times, and
writes the winner. One line, at most 200 characters.
"""

import os
from pathlib import Path

# Each candidate: (line, twist, freshness, voice) with ratings 0..5.
# Twist = the punchline reframes the setup; freshness = the image is not
# a stock joke; voice = it sounds like a genuinely lazy person, not a
# try-hard quip.
CANDIDATES = [
    ("I'm so lazy, I sat down to work and the chair filed for custody.", 5, 5, 5),
    ("My couch supports me unconditionally, which is why I haven't stood up since Tuesday.", 4, 4, 5),
    ("I'm so lazy, I let the microwave finish beeping and reconsider its choices before I stand up.", 4, 4, 4),
    ("I'm so lazy, even my shadow takes shortcuts.", 3, 3, 4),
    ("I've mastered doing nothing: my smartwatch just asked if I'm still alive.", 4, 3, 4),
    ("My ambition has been buffering at 99% since 2019.", 3, 3, 4),
    ("I bought a planner to get organised; it's still in the bag, organising itself.", 3, 4, 4),
    ("My bed and I are in a committed relationship; my alarm clock is just jealous.", 3, 2, 4),
    ("I don't chase my dreams; they know where I live and can come to me.", 3, 3, 5),
]

# Phrases so worn out they cost a line its freshness on sight.
CLICHES = ("energy-saving mode", "procrastinat", "snooze button", "spirit animal")

MAX_CHARS = 200
TIGHT_CHARS = 80  # past this, every extra character must earn its place


def score(line: str, twist: int, freshness: int, voice: int) -> float:
    """Weighted laugh score: twist first, then freshness, then voice."""
    points = twist * 3.0 + freshness * 2.0 + voice * 1.5
    points -= max(0, len(line) - TIGHT_CHARS) * 0.05
    lowered = line.lower()
    points -= sum(2.0 for phrase in CLICHES if phrase in lowered)
    if "lazy" in lowered or "doing nothing" in lowered:
        points += 1.0  # the subject must be unmistakable
    return points


def best_line() -> str:
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (score(*c), -len(c[0])),
        reverse=True,
    )
    for line, *_ in ranked:
        if 1 <= len(line) <= MAX_CHARS and "\n" not in line:
            return line
    raise ValueError("no candidate fits the one-line gate")


def main() -> None:
    line = best_line()
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
