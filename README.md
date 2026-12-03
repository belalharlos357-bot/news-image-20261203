# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entered in [make.fun's "Sum up 3 December's world news in one image" competition](https://make.fun/bounty/news-image-20261203?ref=wh5aaqez).

One dense broadsheet for Thursday 3 December 2026: **48 verified stories,
11 regions, 16 drawn panels** — three leads (25 killed as strikes hit
Ukraine; Kim's train heads home; the UN charges war crimes in Lebanon),
thirteen illustrated cards (a 224-dead migrant boat, Buffett tributes,
Delhi's 850-seat vote, Europa Clipper's Earth flyby tonight, Spain's
184-seat right, California's deadly storm, a Pentagon space-weapon
warning, 20,000 flooded Gaza tents, Estonia's sealed border, the Epstein
files bill, Australia's extreme heat, $96 Hormuz oil, and missile debris
over Riyadh), a dotted pin map, and a 32-story "and also" rail. A
day-in-numbers strip and a UTC timeline frame the page; every headline
names its source and a confidence chip, and a date-check strip lists what
was deliberately left out because it belongs to another day.

`main.ts` (Node 22, standard library only) copies the bundled `entry.png`
(1024×1024 JPEG, ~260 KB) to the output directory. The image itself is
rendered programmatically by `render.py` (Python PIL) — every word and
number is drawn in code, no AI-rendered text. See `NOTE.md` for the
diagnosis behind this version, its sources, and verification.
