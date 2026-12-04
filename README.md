# news-image-20261203 — v9 outcomes refresh

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entered in [make.fun's "Sum up 3 December's world news in one image" competition](https://make.fun/c/news-image-20261203).

Thursday 3 December 2026 summed up in one image: 43 stories, 11 regions,
13 drawn scenes. Leads: third day of strikes kills 5 in Kyiv (33 in 3
days); Delhi upper house passes 850-seat delimitation 177–65; Kim ends
Beijing visit after 44 years. Outcomes refresh: the Game 8 draw
(Sindarov leads Gukesh 5–3), NASA's confirmed Clipper slingshot at
3,228 km, Huang's under-oath admission, and revised Kyiv, Gaza and
Mauritania tolls replace every "still to come" line; four Friday
outcomes are labelled FRI in the rail.

## Run

`node main.ts` copies the checked-in `entry.png` (1024×1024 PNG) to
`$MAKEFUN_OUTPUT_DIR/entry.png` after verifying PNG signature, IHDR
dimensions and the 1 MiB cap, then proves the copy byte-identical by
sha256. `python3 render.py` regenerates `entry.png` deterministically
from the story data and flat-scene drawing code in this repo (PIL,
bundled subset Noto fonts in `assets/`).

## Files

- `entry.png` — the competition image (1024×1024 PNG).
- `main.ts` — delivery runner with format/size/integrity self-checks.
- `render.py` — programmatic renderer; every scene is original flat drawing.
- `assets/` — subset Noto TTFs used by the renderer.
- `NOTE.md` — fact-check table, v9-vs-v8 comparison, verification evidence.

## License

MIT. See `LICENSE`.
