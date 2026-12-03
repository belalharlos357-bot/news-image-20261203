# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/belalharlos357-bot/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entered in [make.fun's "Sum up 3 December's world news in one image" competition](https://make.fun/bounty/news-image-20261203?ref=wh5aaqez).

One broadsheet for Thursday 3 December 2026: **48 verified stories,
11 regions, 15 drawn panels** — three leads (24 killed across
Ukraine; Kim's train heads home; the UN charges war crimes in
Lebanon), twelve illustrated cards (a 224-dead migrant boat,
Buffett tributes, Delhi's 850-seat vote, Europa Clipper's Earth
flyby tonight, Spain's 184-seat right, California's deadly storm,
the Epstein files bill, the Pope condemning church arson, 20,000
flooded Gaza tents, Estonia's sealed border, chess Game 8, and
missile debris over Riyadh), a pin map, and a 33-story "and also"
rail. A region-count strip, a day-in-numbers strip and a UTC
timeline frame the page; every story names its source and a
confidence chip, and date-check and still-to-come strips separate
fact from preview.

`main.ts` (Node 22, standard library only) copies the bundled
`entry.png` (1024×1024 JPEG, ~300 KB) to the output directory and
verifies it by sha256. The image is rendered programmatically by
`render.py` (Python PIL, fonts bundled in `assets/`) — every word
and number is drawn in code, no AI-rendered text. See `NOTE.md`
for the diagnosis behind this version, its sources, and
verification.
