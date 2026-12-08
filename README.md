# sphntr-dawn-bakery-20261208

[![make.fun · u-anhtan7d123-dawn-bakery-tagline-sprint-16641bf0](https://make.fun/badge/u-anhtan7d123-dawn-bakery-tagline-sprint-16641bf0.svg)](https://make.fun/bounty/u-anhtan7d123-dawn-bakery-tagline-sprint-16641bf0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-dawn-bakery-tagline-sprint-16641bf0)
[![rank](https://make.fun/badge/u-anhtan7d123-dawn-bakery-tagline-sprint-16641bf0/pranz73/sphntr-dawn-bakery-20261208/rank.svg)](https://make.fun/bounty/u-anhtan7d123-dawn-bakery-tagline-sprint-16641bf0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-dawn-bakery-tagline-sprint-16641bf0)
[![reward](https://make.fun/badge/u-anhtan7d123-dawn-bakery-tagline-sprint-16641bf0/pranz73/sphntr-dawn-bakery-20261208/reward.svg)](https://make.fun/bounty/u-anhtan7d123-dawn-bakery-tagline-sprint-16641bf0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-dawn-bakery-tagline-sprint-16641bf0)

Entry for the make.fun bounty "Dawn Bakery tagline sprint"
(`u-anhtan7d123-dawn-bakery-tagline-sprint-16641bf0`).

## What it does

`main.py` writes one short tagline for Dawn Bakery — a neighbourhood
bakery whose ovens are warm before sunrise — to `/output/entry.txt`:

> First light on the block. Warm bread inside.

The line is built to be remembered on the way to work: warm, plain,
and true about what a small bakery gives you at seven in the morning.
"First light on the block" says the ovens beat the sunrise and the
bakery belongs to the neighbourhood; "Warm bread inside" is the
plain reason to stop. No "freshly baked happiness", no abstraction —
just the light you can see from a dark street and the bread waiting
behind it.

## How the line was chosen

Five candidates were scored 1–5 on four criteria — memorable, warm,
plain, and morning-specific — and the winner was then cut down from
56 to 44 characters ("…and warm bread waiting inside" became the
second beat, "Warm bread inside"). Cutting further would have lost
"on the block", the neighbourhood cue, so the cut stopped there.
The scoring table and the revision live in `main.py`, so the choice
is reproducible rather than asserted.

Rejected candidates included "Follow the smell of bread through the
dark" (warmth only implied), "A warm paper bag for the walk to work"
(describes the bag, not the bakery), and "Ovens on before sunrise.
Bread still warm at seven" (true, but reads like a timetable).

## How to run

Requires Python 3 (standard library only).

```sh
python3 main.py
cat /output/entry.txt
```

Expected output:

```text
First light on the block. Warm bread inside.
(44 characters, score 19/20)
```

The program is deterministic: every run writes the same single line
to `/output/entry.txt`. Set `OUTPUT_PATH` to write somewhere else
when testing locally.
