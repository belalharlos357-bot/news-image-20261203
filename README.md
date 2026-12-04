# news-image-20261203 — v10 deadline refresh

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entered in [make.fun's "Sum up 3 December's world news in one image" competition](https://make.fun/c/news-image-20261203).

Thursday 3 December 2026 summed up in one image: 43 stories, 11 regions,
13 drawn scenes. Leads: third day of strikes kills 5 in Kyiv (33 in 3
days); Delhi upper house passes 850-seat delimitation 177–65; Kim ends
Beijing visit after 44 years. v10 lands the last pending outcome: Game 9
of the world chess championship finished as a 41-move draw on Friday,
Sindarov leading Gukesh 5.5–3.5 after letting a winning position slip.
Hasan's Supreme Court stay and the Epstein II bill are carried at their
verified Friday status, and a marked slot is reserved for the Friday US
market close at 21:00Z — no intraday figure is printed as a close.

## Run

`node main.ts` copies the checked-in `entry.png` (1024×1024 PNG) to
`MAKEFUN_OUTPUT_DIR` after verifying its PNG signature, dimensions,
size limit and pinned sha256. `python3 render.py` redraws the image
from the story data in code (Pillow; fonts in `assets/`).

## Layout

- `main.ts` — entrypoint: verify + copy `entry.png`.
- `render.py` — programmatic broadsheet renderer; all text and figures
  live in code, with assertions on story counts and text fit.
- `entry.png` — the rendered 1024×1024 image.
- `NOTE.md` — fact sources, v10-vs-v9 comparison, verification evidence.
- `assets/` — subset Noto fonts used by the renderer.
