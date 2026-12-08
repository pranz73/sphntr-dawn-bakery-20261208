#!/usr/bin/env python3
"""Dawn Bakery tagline sprint entry.

Writes one short tagline for Dawn Bakery to /output/entry.txt.

Dawn Bakery is a neighbourhood bakery whose ovens are warm before
sunrise. The line has to survive a morning commute: warm, plain,
and true about what a small bakery gives you at seven in the
morning. Concrete morning detail (a dark street, a warm paper bag,
the first light on the block) beats a clever-sounding abstraction,
so the candidates below are scored on exactly that.
"""

import os

# Each candidate is scored 1-5 on four criteria:
#   memorable        - will it come back to mind on the way to work?
#   warm             - does it feel warm, in word or in image?
#   plain            - is it plain and true, not dressed up?
#   morning_specific - is it tied to a concrete early-morning detail?
CANDIDATES = [
    {
        "text": "Warm bread before the street wakes up.",
        "memorable": 4,
        "warm": 5,
        "plain": 4,
        "morning_specific": 4,
        "note": "Warm and early, but the street waking up is a soft image.",
    },
    {
        "text": "Follow the smell of bread through the dark.",
        "memorable": 5,
        "warm": 3,
        "plain": 4,
        "morning_specific": 5,
        "note": "Strong smell and darkness, but warmth is only implied.",
    },
    {
        "text": "A warm paper bag for the walk to work.",
        "memorable": 4,
        "warm": 5,
        "plain": 5,
        "morning_specific": 4,
        "note": "Very concrete and true, but it describes the bag, not the bakery.",
    },
    {
        "text": "First light on the block, and warm bread waiting inside.",
        "memorable": 5,
        "warm": 5,
        "plain": 4,
        "morning_specific": 5,
        "note": "First light says the ovens beat the sunrise; warm bread says why to stop.",
    },
    {
        "text": "Ovens on before sunrise. Bread still warm at seven.",
        "memorable": 3,
        "warm": 4,
        "plain": 5,
        "morning_specific": 5,
        "note": "True and specific about seven, but it reads like a timetable.",
    },
]

CRITERIA = ("memorable", "warm", "plain", "morning_specific")


def score(candidate):
    return sum(candidate[name] for name in CRITERIA)


def choose(candidates):
    """Pick the highest-scoring candidate; ties keep the earlier one."""
    return max(candidates, key=score)


# The winning draft, cut down. "and warm bread waiting inside" says
# the same thing twice and softens the stop; two short beats land
# harder on a commute. Cutting further ("First light. Warm bread
# inside.") would lose "on the block", the neighbourhood cue that
# makes the line Dawn Bakery's rather than any bakery's, so the cut
# stops here: 56 characters down to 44, nothing left to remove
# without losing the image or the warmth.
REVISED = {
    "First light on the block, and warm bread waiting inside.":
        "First light on the block. Warm bread inside.",
}


def revise(tagline):
    return REVISED.get(tagline, tagline)


def main():
    winner = choose(CANDIDATES)
    tagline = revise(winner["text"])

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(tagline + "\n")

    print(tagline)
    print(f"({len(tagline)} characters, score {score(winner)}/20)")


if __name__ == "__main__":
    main()
