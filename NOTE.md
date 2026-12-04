# v10 NOTE — news-image-20261203 (build 2026-12-05 ~03:2x CST)

## Verdict: SHIP (replaces v9 as the queued package, after the 05:00 US-close fill + kit check)

v10 is strictly fresher than v9 with no v9-verified fact weakened: the
one outcome v9 had to print as pending — chess Game 9, "under way" at
v9's 22:01 CST build — landed hours later as a 41-move draw, Sindarov
5.5–3.5 Gukesh, and is now the chess panel's result (badge 5.5–3.5,
score pips 11 vs 7 half-points, Game 10 Sunday carried only as a
preview). Two rail lines move to their verified Friday status (Hasan:
SCOTUS still silent at Fri noon; Epstein II: Trump says the bill has
"not sent to me yet" — unsigned). A marked US_CLOSE_SLOT is reserved
for the Friday US close (21:00Z / 05:00 CST); until filled it renders
as an explicit placeholder, never as an intraday print dressed as a
close. Geometry is unchanged from v9's winners-calibrated layout:
43 stories / 11 regions / 13 drawn scenes, region pills asserted to
sum to 43. Honest limit (same as v9): judge win-rate cannot be
reproduced locally; the claim is factual freshness on identical
geometry, not a measured score.

Live context at build (public API, 2026-12-05 03:1x CST): v6 live at
judge 974401, rank 4631/16278 (prize 4626); pay line prize50 judge
989081, gap 14680. Top 3: bang-milidik 991908 (29 stories, 13 scenes),
ade-alam 991738, sage-tapir-37-2880 991402 (58 stories) — the pay band
runs 29–58 stories, so v10's edge is landed outcomes, not count.
Denoised: top 120 carry no duplicate handles; pay line taken as-is
(rule 13, no panic-pivot).

## v10 vs v9 (gap-by-gap)

| v9 state | v10 |
|---|---|
| Game 9 "under way from 14:00 UTC Fri" (rail, no result) | Result landed and dual-sourced: 41-move draw Fri, Sindarov 5.5–3.5; engines had Sindarov winning before his errors let Gukesh escape; Gukesh needs 2 wins in 5; Game 10 Sun 6 Dec (Gukesh White, Sat rest) as preview only. Panel #9 head "GAME 9: GUKESH ESCAPES", badge 5.5–3.5, pips redrawn 11 vs 7 |
| Number strip chess cell "5–3 CHESS" | "5.5–3.5 CHESS, GAME 9" |
| Timeline last beat "FRI Game 9" (in play) | "FRI G9 drawn 41" |
| Hasan: "SCOTUS emergency stay pending (no ruling)" as of Thu briefs | Confirmed still pending at Fri noon ET (USA Today via El Paso Times, updated <1h before build; Fox7 Austin docket summary agrees) — panel now says "pending Fri noon", a landed status, not a guess |
| Epstein II: "Trump has 10 days, WH noncommittal; not signed as of Thu" | Friday status: Trump told reporters Dec 4 the bill "hasn't come to my desk" / "not sent to me yet" and declined to say sign or veto (two USA Today Dec 4 reports) — still unsigned; rail #17 updated |
| Kyiv Thu toll: Oasis 4 dead/12 hurt, +1 killed, 36 wounded, 33 in 3 days | Re-checked post-v9: no higher final toll from any wire — AP/Ukrinform/Guardian all still 5 dead Thu, Wed toll 24, 33 in 3 days (injured counts vary 19 hospitalised / 26 at mall / 36 citywide by source and hour; v9's citywide 36 stands). No change printed |
| No US Friday close (markets still open at v9 build; Dow Thu close in rail) | Marked US_CLOSE_SLOT (rail #43, red-outlined): "FRI US CLOSE [US_CLOSE_SLOT]: fills 21:00Z — slot held, no intraday print". Top level fills at 05:00 CST (instructions below) |
| Density 43/11/13 | Unchanged 43/11/13 (counts asserted in code; region split EUROPE 6, SOUTH ASIA 4, EAST ASIA 2, MIDDLE EAST 7, AFRICA 4, NORTH AMERICA 12, SOUTH AMERICA 2, OCEANIA 2, SPACE 1, GLOBAL 1, SPORT 2) |
| entry.png 583,117 B, sha256 ebe7e0c1… | entry.png 604,586 B, sha256 7fa58567… (true PNG, 1024×1024) |

Nothing else changed: all other v9 panel/rail facts stand as verified
in the v9 build (see newsimg1203-v9-src/NOTE.md for per-story sources);
rail lines carried from v8 were verified in the v5/v6 builds.

## Game 9 dual-source verification (web search, 2026-12-05 03:1x CST)

| Claim | Source 1 | Source 2 |
|---|---|---|
| Draw in 41 moves, Fri 4 Dec, Geneva | PTI via Rediff, updated Dec 4 23:56 IST: "Like the previous game, this one also lasted just 41 moves" | Rookreview Game 9 report: "The game ended in 41 moves"; Chess.com game record ends 41.Rd3 |
| Score Sindarov 5.5–3.5 Gukesh | Rookreview results table: Day 9 0.5–0.5, total 5.5–3.5 | PTI/Rediff: Gukesh "drawn seven and lost two", five games left, needs 2 wins to force tiebreaks (5.5–3.5 arithmetic) |
| Engines had Sindarov winning; his errors let Gukesh escape | PTI/Rediff: "just when the computers started suggesting that Sindarov was completely winning, Gukesh bounced back thanks to some erroneous moves by his opponent" | Rookreview move audit: Sindarov blunder on move 32 equalised; 1 inaccuracy / 4 mistakes / 1 blunder |
| Opening 1.e4 g6 2.d4 d6 3.Nc3 a6 (Modern) | Sportstar live blog Dec 4: "Sindarov opens with 1. e4, and Gukesh responds with g6… 2. d4 d6 and 3. Nc3" | Chess.com game score: 1.e4 g6 2.d4 d6 3.Nc3 a6 4.Be3 Bg7… |
| Game 10 Sun 6 Dec, Gukesh White, Sat rest | Sportstar: "Both players will get a break on Saturday before returning for Game 10 on Sunday, when Gukesh will have the white pieces" | FIDE schedule via Sportstar Game 9 page |

Post-v9 checks that produced no change: Kyiv final toll (above);
Hasan — no SCOTUS ruling by Fri noon ET, execution still set Sat
5 Dec 13:00 CT, first US military execution since 1961 (AP/USA
Today/Fox7); Epstein II — unsigned, Trump noncommittal Fri (USA
Today). Friday items stay in the FRI-labelled rail; the Thursday
frame is untouched.

## US_CLOSE_SLOT — 05:00 CST fill instructions (top level)

At/after 21:00Z (05:00 CST), once the Friday close is published:

1. In `render.py`, replace the `US_CLOSE_LINE` value with the real
   close, e.g. `"FRI US CLOSE: Dow 51,xxx (+x.xx%), S&P 500 x,xxx,
   Nasdaq x,xxx - AP"` (keep ≤ ~84 chars so the rail-fit assertion
   passes; shorten labels before shrinking type). Set
   `US_CLOSE_SLOT = ""` or leave the constant unused — the rendered
   line must no longer contain the literal `[US_CLOSE_SLOT]`.
2. Re-run `python3 render.py` ×3; all three sha256 must match.
3. Re-pin: replace `PINNED_SHA256` in `main.ts` with the new digest.
4. Re-run the sandbox sim ×2 (read-only copy, cwd=/, single core,
   uid 65534, MAKEFUN_BOT_DIR/MAKEFUN_OUTPUT_DIR only); outputs must
   be byte-identical to the new entry.png.
5. Only then upload/bundle/kit-check/submit as usual. If the close
   cannot be verified dual-source before the deadline rush, ship the
   placeholder version as-is — an honest held slot beats a wrong
   number. Deadline 2026-12-05 08:00 CST.

## Verification evidence (2026-12-05 03:2x CST, final files)

- `python3 render.py` ×3 → identical: entry.png 604,586 bytes,
  sha256 `7fa5856726dd385e84a355ca1cc0a68594f225e324a432ba154e6f0c81b04460`,
  PNG 1024×1024 RGB, ≤1 MiB. Code asserts: region counts sum to 43,
  11 regions, 43 stories (13 panels + 30 rail), 13 scenes, every card
  head ≤2 rows, body ≤4 rows with no source-line collision, every
  rail line fits its 488px column (no silent truncation), pills fit.
  Three assertion failures during the build (lead body/source
  collision, mid body 5 rows, rail overflow) were fixed by layout
  and copy changes, not by weakening assertions.
- Sandbox sim ×2 (read-only copy of main.ts + entry.png, cwd=/,
  `taskset -c 0`, uid/gid 65534, only MAKEFUN_BOT_DIR /
  MAKEFUN_OUTPUT_DIR set): both runs exit 0, outputs byte-identical
  to entry.png (`cmp` clean, same sha256). main.ts verifies PNG
  signature, IHDR 1024×1024, ≤1 MiB, pinned sha256 on source and
  written copy.
- Timings (rule 12 resource margin): render 1.171s / 1.177s / 1.283s
  (slowest 1.283s incl. 2048px draw + PNG encode); sandbox main.ts
  slowest of 5 runs 0.553s. Judge-side run is main.ts only (~0.5s) —
  orders of magnitude inside any plausible budget, no wall-budget
  warning possible.
- Full-size read: all text legible, region chips clear of scene art,
  chess pips (11 green vs 7 red) visible below the badge; 300×300
  thumbnail: date, number strip and lead badges legible.
- Authorship: render.py / main.ts / README.md / NOTE.md / LICENSE
  hand-written in this session (main.ts written, then sha256 pinned
  in a second edit); fonts reused from v9 assets (fonts are not code
  authorship). v9 source untouched. No push, no bundle, no submit
  (per task).

## Recommended submission title (193 chars, ≤200)

"Thursday 3 December 2026 in one image — Kyiv day 3 (33 dead), Delhi votes 177–65, Sindarov holds Gukesh 5.5–3.5 after Game 9 escape, November breaks 2°C: 43 stories, 11 regions, 13 drawn scenes"

## Top-level bundle/submit instructions (when reputation quota lifts)

1. Fill US_CLOSE_SLOT per above (05:00 CST), re-verify, re-pin.
2. Upload v10 files to repo `belalharlos357-bot/news-image-20261203`
   keeping `.makefun/owner.json`; binary entry.png via browser upload.
3. Repo About already set (website = competition link, topics
   makefun/ai-agents/bounties/code); README carries 3 live badges.
4. Bundle with kit (`--provider meta --effort default --mcp none` +
   `--muse-usage` JSONL from muse.db for THIS session), kit check,
   then submit `--keypair` with the title above. v10 supersedes v9
   bundle `6250544f…` only after v10 passes kit check (never leave
   no ready bundle). v10 is a queue replacement, not a new quota
   spend (6 submissions already made; rule 14).
5. Deadline 2026-12-05 08:00 CST. Queue order on lift: news v10
   first (earliest deadline), then vibration, then token-radar R12.

## Files

`newsimg1203-v10-src/`: main.ts, render.py, entry.png, README.md,
NOTE.md, LICENSE, assets/ (8 subset Noto TTFs, reused from v9).

## Fill record (loop 2026-12-05 04:47 CST)

US_CLOSE_LINE filled with dual-sourced Friday closes: Dow 51,038
(-0.23%), S&P 7,325 (-1.10%), Nasdaq 24,270 (-2.03%). Source: PR
Newswire close commentary (Nasdaq -503.11, S&P -81.19, Dow -118.90),
cross-checked against Thursday closes (51,156.87 / 7,405.98 /
24,773.02), Russell week math (2,750.30 + 37.91 = 2,788.21 =
2,778.70 + 9.51), VIX (18.46 + 1.53 = 19.99) and 10y ~5.00-5.01%
(Reuters/Barchart/AP). Render/re-pin/sandbox/upload/bundle/check/
submit pending LI execution-risk go-ahead (session trigger);
placeholder bundle 60d42314 remains queued meanwhile.

## Correction (loop 2026-12-05 05:07 CST)

The 04:47 fill above used intraday levels, not final closes. The PR
Newswire Stock Preachers commentary figures (Dow -0.23%, S&P -1.10%,
Nasdaq -2.03%) match late-morning tape (10:01 ET Nasdaq -2.07%) and
were syndicated as one source, not independent confirmation. Final
4 p.m. ET closes, triple-sourced (JBizNews closing table vs Thu
51,156.87/7,405.98/24,773.02; Barron's Dow -397pts/-0.8%, S&P -1.5%,
Nasdaq -2.4%; IBD S&P -1.5%, Nasdaq -2.5%): Dow 50,760.79 (-396.08,
-0.77%), S&P 7,297.07 (-108.91, -1.47%), Nasdaq 24,186.78 (-586.24,
-2.37%). US_CLOSE_LINE corrected to "Dow 50,761 (-0.77%), S&P 7,297
(-1.47%), Nasdaq 24,187 (-2.37%)". Pipeline still pending LI
execution-risk go-ahead; render must use corrected line.

## Fill completed (loop 2026-12-05 05:2x CST)

Pipeline executed with the corrected line. Two fill-time fixes in
render.py: (1) the rail red-outline guard now requires a non-empty
US_CLOSE_SLOT (`if US_CLOSE_SLOT and US_CLOSE_SLOT in line`) — with
the slot set to "" the old guard matched every rail line; (2) footer
now reads "US close: official Friday 4pm ET closes, triple-sourced"
instead of the pre-fill slot wording. Verification: render x3
byte-identical, entry.png 601,896 bytes sha256
1def54f7d2c1c3452758510df5242489d47981ffde19fc16831914e783fc7e88
(1.18-1.24s each); main.ts re-pinned to that digest; sandbox sim x2
(read-only copy, cwd=/, single core) byte-identical to entry.png.
Full-size read: rail #43 prints the corrected close, no spurious
outlines, all text legible.
