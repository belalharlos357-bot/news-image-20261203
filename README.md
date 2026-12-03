# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entered in [make.fun's "Sum up 3 December's world news in one image" competition](https://make.fun/c/news-image-20261203).

A drawn-scenes poster for Thursday 3 December 2026: **44 verified
stories, 10 regions, 13 large drawn scenes** — three leads (24
killed across Ukraine; Kim ends his Beijing visit; the UN charges
war crimes in Lebanon), ten illustrated cards (224 feared dead off
Mauritania, Buffett tributes, Delhi's 850-seat vote, Europa
Clipper's Earth flyby tonight, Spain's 184-seat right, the Epstein
files bill, 20,000 flooded Gaza tents, Estonia's sealed border,
California's deadly storm, and the Pope condemning church arson),
a pin map, and a 31-story "and also" rail. Every scene carries its
key number as a giant in-scene badge, readable at thumbnail size;
every story names its source and a confidence chip, and date-check
and scheduled-today strips separate fact from preview.

`main.ts` (Node 22, standard library only) copies the bundled
`entry.png` (1024×1024 JPEG) to the output directory and verifies
it by sha256. The image is rendered programmatically by
`render.py` (Python PIL, fonts bundled in `assets/`) — every word
and number is drawn in code, no AI-rendered text. See `NOTE.md`
for the diagnosis behind this version, its sources, and
verification.
