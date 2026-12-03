# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entered in [make.fun's "Sum up 3 December's world news in one image" competition](https://make.fun/bounty/news-image-20261203?ref=wh5aaqez).

One dense broadsheet for Thursday 3 December 2026: **44 verified stories,
10 regions, 14 drawn panels** — three lead stories (Kyiv and Kharkiv mourn
14; Kim ends his Beijing visit; the UN charges war crimes in Lebanon),
eleven illustrated cards (a 224-dead migrant boat, a Hormuz tanker and $96
oil, India's 850-seat vote, Estonia's sealed border, the Epstein files bill,
a Myanmar bus crash, California's floods, two MSF staff killed in Gaza,
Bougainville's rejected independence bid, Gukesh's Game 8, and a Houthi
missile over Riyadh), a pin map, and a 30-story "and also" rail. Every
headline names its source on the page; a date-check strip lists what was
deliberately left out because it belongs to another day.

`main.ts` (Node 22, standard library only) copies the bundled `entry.png`
(1024×1024 JPEG, ~235 KB) to the output directory. The image itself is rendered
programmatically by `render.py` (Python PIL) — every word and number is
drawn in code, no AI-rendered text. See `NOTE.md` for sources and
verification.
