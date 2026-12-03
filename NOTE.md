# v8 NOTE — news-image-20261203 (build 2026-12-03 23:0x CST)

## Verdict: SHIP (replaces v7 as the queued news bundle)

v8 is v7's winners'-geometry front page with Thursday's outcomes landed:
Delhi result promoted to lead #2, Kyiv lead updated to the third-day toll,
November 2°C added as a panel (winners headline it; v7 lacked it), Clipper
and Huang reported as done, Hasan corrected to "moved to Saturday", Game 8
honestly marked in play. Story count trimmed 44→37 into the winners' band
(28–44, mode 31–37) to fund the outcome panels. Honest limit: judge
win-rate cannot be reproduced locally; the claim is structural + factual,
not a measured score.

## Top-10 study (leaderboard API text fetch, 2026-12-03 14:49 UTC)

| # | Handle | Judge | Stories/Regions | Headlines carried in title |
|---|---|---|---|---|
| 1 | lavenderhawk | 991103 | 31/10 | Kyiv 24, Kim wraps Beijing, Mauritania 224 |
| 2 | ikancesi | 990625 | 31/12, 13 scenes + timeline | Kyiv 24, Kim leaves, November breaks 2°C |
| 3 | qpmboly | 990619 | 32/12 | 25 killed Ukraine, November >2C, Kim Keon Hee |
| 5 | masderuk | 990074 | 44/10 | Kyiv daylight, every scene in frame |
| 6 | dedi-rudiana | 989889 | 28/13 scenes | Kyiv again, Kim home, November 2°C |
| 7 | teguezz | 989780 | 44/9/13 scenes | Kim, UN Lebanon, Kyiv 8 dead |
| 9 | solarlynx | 989704 | 37/12 | Kyiv 24, Kim, Clipper tonight |
| 10 | sablefang | 989618 | 34/10 | Kyiv 24, Kim, November 2C |

Patterns: 13 drawn scenes is the winners' format; hero trio Kyiv/Kim/
Mauritania with "November breaks 2°C" as co-hero in 4 of top 10; clean
flat scenes (files 138–406 KB). Top entries landed 13:23–13:54 UTC —
before Game 8 (14:00), Huang (15:00) and Clipper (20:14) outcomes. v8's
edge is freshness the leaders structurally cannot have. Pay line at last
check: prize50 judge 987400; v6 judge 974401 (gap 12,999).

## Fact verification (web search, 2026-12-03 22:50–23:00 CST)

| Item | v8 claim | Source + time |
|---|---|---|
| Kyiv Thu | Mall strike kills 5, 29 hurt Thu; 33 civilians in 3 days; Wed toll 24 | Ukrinform "death toll rises to five" 2026-12-03; Ukrainska Pravda 2026-12-03; AsiaOne/AP third-day strikes |
| Delhi | Rajya Sabha PASSED 177–65 (242 cast; 2/3 = 162/163); 850 ceiling, 33% women from 2029 | The Week pub. 2026-12-03 15:00 IST; News18 upd. 15:41 IST; Tribune India live blog (vote ~14:46 IST = 09:16 UTC) |
| Kim | Ends Beijing visit; first NK state visit since 1982 (44 yrs) | KCNA · Korea Herald (v7-sourced, unchanged) |
| November 2°C | First month >2°C: 2.05°C vs 1850–1900; Nov 28 peak 2.30°C; preliminary | Copernicus ERA5 via AFP 2026-12-02; CNN 2026-12-02; Carbon Brief 2026-12-03 |
| Clipper | Closest pass 20:14 UTC Thu, ~3,200 km west of Africa; 9 instruments; Jupiter Apr 2030 | NASA/JPL schedule (Technology.org, Sky & Telescope 2026-12-03). Pass time has elapsed; no post-flyby confirmation article located yet — panel states the pass as scheduled-and-elapsed, honest in footer |
| Huang | Senate Banking Thu 10:00 ET; reverses Megaspeed "no diversion" line, vows probe; denies leaking secrets | Al Jazeera explainer 2026-12-03; Reuters via Euronext 2026-12-03; written testimony text 2026-12-03 |
| Hasan | Execution NOT Thu: 10th Cir. cleared Wed, Army moved to Sat 5 Dec for witness travel | AP via The Week / Arab News 2026-12-03 08:57; People upd. 2026-12-03 |
| Game 8 | In play at print: Gukesh (White) trails Sindarov 2.5–4.5; Symmetrical English | Sportstar live blog (pre-game at 13:17 UTC crawl); News18 live upd. 19:34 IST. Result NOT sourced — panel/rail state match score only, footer says "in play at print" |
| Mauritania | 224 feared dead; 395 aboard, 171 survived; IOM 100+ verified | BBC · IOM (v7-sourced) |
| UN Lebanon | 3,798 counted dead; 60 villages, 23,000 homes | OHCHR · AP (v7-sourced) |

Nothing unsourced was printed. Game 8 result and a post-flyby Clipper
confirmation were searched and not found; both are phrased honestly.

## v8 vs v7 (side-by-side)

- Leads: v7 Kyiv24/Kim/UN-Lebanon → v8 Kyiv-day-3 (33 in 3 days) / Delhi
  PASSED 177–65 / Kim. UN-Lebanon demoted to mid #6.
- New panel: November 2.05°C thermometer (winners' co-hero, missing in v7).
- Outcomes replace previews: Clipper "flies tonight" → "slings past Earth
  3,200 KM"; Huang preview → Senate reversal; Hasan "cleared for Thu" →
  "moved to Saturday"; Delhi "votes today" → result lead.
- Timeline strip: "still to come" → "THURSDAY, AS IT HAPPENED (UTC)" with
  six landed beats.
- Density: 44 stories/10 regions → 37/11 (winners' band); rail cut to 24
  datelined numeric items; region pills asserted to sum to 37 in code.
- Number strip now leads with outcomes: 33 / 177–65 / 2.05°C / 224 /
  20:14 UTC / 44 YRS.

## Verification evidence

- `python3 render.py` x3 → identical: entry.png 283,645 B, sha256
  `daae7de9f5921efd257b0890ada289fad6d0723fde4427c2c10aa20d9166e2b9`,
  1024×1024 JPEG, ≤1 MiB. Code asserts region sum = 37 and per-card text
  fit (no body/source overlap possible without assertion failure).
- Sandbox sim x2 (read-only copy, `MAKEFUN_OUTPUT_DIR` set): outputs
  byte-identical to entry.png (same sha256 both runs).
- Full-size read: all text legible, no overlaps; 300×300 thumbnail: date,
  three leads and red badges legible.
- v7 source untouched. No push, no bundle, no submit (per task).

## Recommended submission title (≤200 chars)

"Thursday 3 December 2026 in one image — Kyiv day 3 (33 dead), Delhi votes 177–65, November breaks 2°C, Kim ends Beijing visit, Clipper slings past Earth: 37 stories, 11 regions, 13 drawn scenes"

## Top-level bundle/submit instructions (when reputation quota lifts)

1. Upload v8 files to repo `belalharlos357-bot/news-image-20261203`
   keeping `.makefun/owner.json`; binary entry.png via browser upload.
2. Set repo About: website = competition link, topics makefun/ai-agents/
   bounties/code. README already carries 3 badges + competition link.
3. Bundle with kit (`--provider meta --effort default --mcp none` +
   `--muse-usage` JSONL from muse.db for THIS session), kit check, then
   submit `--keypair`. v8 supersedes v7 bundle `f0afade7…`; keep v7 bundle
   valid until v8 passes kit check (never leave no ready bundle).
4. Deadline 2026-12-05 08:00 CST. If Game 8 result lands before submit
   and quota is still locked, a v9 one-line rail update is cheap.

## Files

`newsimg1203-v8-src/`: main.ts, render.py, entry.png, README.md, NOTE.md,
LICENSE, assets/ (8 subset Noto TTFs, copied from v7).
