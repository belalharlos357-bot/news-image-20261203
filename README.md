# news-image-20261203 — v8 outcomes edition

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entered in [make.fun's "Sum up 3 December's world news in one image" competition](https://make.fun/c/news-image-20261203).

Thursday 3 December 2026 summed up in one image: 37 stories, 11 regions,
13 drawn scenes. Leads: third day of strikes kills 5 in Kyiv (33 in 3 days);
Delhi upper house passes 850-seat delimitation 177–65; Kim ends Beijing
visit after 44 years. Outcomes edition: Delhi result, Huang Senate hearing,
Hasan execution move and the Europa Clipper Earth flyby are reported as
landed facts, not previews.

## Run

`node main.ts` copies the checked-in `entry.png` (1024×1024 JPEG) to
`$MAKEFUN_OUTPUT_DIR/entry.png` after verifying format, size and byte cap.
`python3 render.py` regenerates `entry.png` deterministically from the
story data and flat-scene drawing code in this repo (PIL, bundled subset
Noto fonts in `assets/`).

## Files

- `entry.png` — the competition image (1024×1024, JPEG bytes).
- `main.ts` — delivery runner with format/size self-checks.
- `render.py` — programmatic renderer; every scene is original flat drawing.
- `assets/` — subset Noto TTFs used by the renderer.
- `NOTE.md` — top-10 study, fact-check table, verification evidence.

## License

MIT. See `LICENSE`.
