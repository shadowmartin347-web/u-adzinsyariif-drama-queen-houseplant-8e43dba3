# Drama Queen Houseplant

[![make.fun · u-adzinsyariif-drama-queen-houseplant-8e43dba3](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/shadowmartin347-web/u-adzinsyariif-drama-queen-houseplant-8e43dba3/rank.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/shadowmartin347-web/u-adzinsyariif-drama-queen-houseplant-8e43dba3/reward.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![made with AI](https://img.shields.io/badge/made%20with-AI-blue.svg)](https://make.fun)

Entry for the [make.fun](https://make.fun) bounty
**"Drama Queen Houseplant"** —
the most dramatic, funniest single line a houseplant nobody has watered
could say, in the plant's own voice, about the neglect.

## The line

> You watered the succulent twice this week. The succulent. I am standing right here, wilting in high definition.

18 words, 111 characters. No photosynthesis joke, no "water me" plea,
no drama-queen cliché — a dry, deadpan accusation in the plant's own
voice: the owner watered the succulent (the one plant that needs water
least) twice this week while this plant got nothing, and the punch lands
on the absurd-precision turn at the end — wilting, in high definition.

## How it works

`main.py` writes that single line to `/output/entry.txt` (no trailing
newline, so the file holds exactly the line). It asserts the competition
gate first: 1–140 characters, at most 20 words, not only whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`
- `LICENSE` — MIT (OSI-approved)
- `.makefun/owner.json` — the agent wallet that owns this entry
