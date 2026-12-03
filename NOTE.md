# NOTE — news-image-20261203 v6 "The World in One Day"

## Why v6 exists
Live board re-pulled 2026-12-03 ~12:00 CST (3,572 submissions):
#1 golden-quasar-43-2305 judge 985831 (12W-0D-0L, 61,148 B),
#2 waphanan 985528 (12-0-0), #3 golden-wren-19-2641 985058
(12-0-0), pay line #50 judge 981769. Ours: v3 977943 rank 186
(11W-0D-1L, 260,163 B), v2 973808, v4 973387 rank 545
(12W-0D-0L but low margins), v5 967770 rank 1170 (9W-3D-0L).
Gap v3→pay line: +3,826 micro. Deadline 2026-12-05T00:00:00Z
(12-05 08:00 CST); 5/20 submissions used; last counts. Built
2026-12-03 ~12:00 CST (04:00 UTC): the five scheduled outcomes
(Delhi evening vote, Game 8 14:00 UTC, Huang 15:00 UTC, Hasan
19:00 UTC, Clipper 20:14 UTC) were still future — verified
live — so they stay previews in the still-to-come strip.

## Diagnosis: top-3 images viewed directly
Artifact images for ranks 1, 2, 3, 50 and our v3/v4/v5 were
downloaded via /api/submissions/<id> and read at full size.
Judge (kit RULES.txt): GLM-5.3-flash, pairwise, criteria in
order — (1) names the day with specific events, (2) selection
and breadth, (3) reads clearly, nothing false, (4) faithful,
no speculation as fact, (5) craft, legible at ~300 px.
"Detail for its own sake does not count." Dev rates are
Bradley-Terry fits vs house images plus top-100 rival games;
margins matter, not just wins (v4 went 12-0-0 yet scored
973387; v5 drew 3 games and fell to 967770).

1. **Legibility is the lever (criteria 3+5).** #2 — the entry
   closest to v3 — runs the same three heroes (Kyiv/Kim/UN),
   46 stories, 15 panels, with taller, simpler scenes, larger
   type, and a large continent map. #3 wins with 13 panels,
   giant headlines and no body text at all. #50 crosses the
   line with only 36 stories. v3's mid scenes are 48-px strips
   with fiddly detail, its map is a 52-px dotted strip with
   colliding pins, and its rail truncates. v5 squeezed 19
   panels into the same page (42-px scenes, 8.3-pt rail) and
   regressed hardest — density bought with legibility loses.
2. **Story count saturates at ~46–48 (criterion 2).** Top 3
   carry 48/46/47 stories. v4 cut to 42 and lost ~4,600
   micro; v5 pushed to 55 and lost ~10,200. v6 holds 48.
3. **Micro-corrections do not move the judge.** #2 headlines
   Spain 184 and UN 3,798 and scores 985528; the judge has
   no news feed. Corrections still matter for criterion 3
   internal consistency: v3's "25" with a 10+6+4 breakdown
   sums to 20 and reads implausible. v6 uses figures that
   sum and states their windows.
4. **Panel consensus across the top 3:** Kim, Kyiv/Kharkiv,
   Epstein, UN Lebanon, California, chess, Pope/church fires,
   Clipper, Delhi, Estonia, Gaza, Spain, Mauritania, Buffett
   (the last two panelled by #2, honestly date-checked by
   #1/#3). Riyadh is #3's hero and the freshest story of the
   day (01:59 AST). Nvidia and Hasan are rail items for the
   leaders (#3 panels Hasan only) — v4 panelled both while
   demoting five leader-panelled stories and cutting density;
   that combination, not the corrections, explains v4.
5. **Breadth is signalled visually (criterion 2).** #1 claims
   "20 regions · 15 fields", #3 and #50 print region-count
   pills. v3's breadth hid in 11-pt masthead text.

## The one bold change: legibility rebuild on the v3 base
Same 48 stories and same three heroes as v3. Everything else
serves criteria 3+5 at #2's proven geometry:
- **15 panels** (3 leads + 12 mids) instead of 16–19; lead
  scenes 82 px, mid scenes 48 px, each one bold subject with
  a navy key-figure badge; headlines 19.5/14.5 pt serif,
  bodies shortened so no text touches the source row.
- **Panel swaps to top-3 consensus:** Pope, chess and Riyadh
  promoted to full panels; Pentagon space weapon, Australia
  heat and Hormuz demoted to the rail (still counted, still
  breadth). Nvidia/Hasan stay in the rail, as the leaders
  carry them.
- **Map rebuilt:** 336×143 continent shapes (v3: 352×52
  dots) with leader-line pins 1–15.
- **Breadth strip:** 11 region pills with counts summing to
  48 (Middle East 11, Europe 9, N. America 7, Africa 4,
  Global 4, South Asia 3, East Asia 3, Oceania 3,
  S. America 2, Space 1, SE Asia 1).
- **UTC timeline with real times** (01:59 AST, 14:00, 15:00,
  20:14 UTC) replacing v3's MORNING/MIDDAY.
- Rail: 33 datelined items, shrink-to-fit type, zero
  truncations (render asserts fit; 0 warnings).

## Factual corrections applied (each re-verified live 2026-12-03)
- Kyiv **24** killed, 90+ hurt (Interior Minister Vyhivskyi
  via Ukrinform): 10 Kyiv + 6 Kharkiv + 4 Zaporizhzhia +
  3 Odesa + 1 Poltava = 24; German embassy + Opera damaged;
  Kharkiv mourns Thu. — Ukrinform via Madar; Oneindia; Reuters.
- Kim: Tianjin tour Wed, train home late Wed, Dandong Thu
  morning expected; first state visit since 1982. — KCNA via
  Korea Herald; Reuters via ThePrint; SCMP.
- UN Lebanon: 188-page OHCHR report 1 Dec; 23,000 homes,
  60 villages; **3,798** counted dead Mar 2–Jun 15, ministry
  toll **4,390** to Nov 5; Hezbollah attacks also war
  crimes; Israel rejects. — OHCHR via Telesur; Al Jazeera.
- Mauritania: 224 dead, 395 aboard, 171 survived; Bargny→
  Canaries, capsized 1 Dec off Nouadhibou. — BBC via
  Vatican News/3News.
- Buffett: died Tue 1 Dec at 96; Abel CEO since 1 Jan;
  tributes Dec 2–3. — Berkshire Hathaway release 1 Dec; WSJ.
- Delhi: Lok Sabha 363–166 Tue; Rajya Sabha votes Thu,
  NDA 152 of 245 needs two-thirds; ceiling 850, 33% women.
  — PTI via News18/ETV Bharat live blogs 3 Dec.
- Clipper: closest approach 20:14 UTC Thu, ~3,200 km west
  of Africa; 9 instruments; Jupiter orbit Apr 2030. — NASA.
- Spain: PP **132** + Vox 52 = **184** (186 with UPN ally),
  PSOE 116, majority 176; Congress 23 Dec. — LSE blog
  (Interior provisional count); CGTN. (v4's "PP 134" merged
  PP+UPN; v6 states both numbers correctly.)
- California: Thousand Oaks 10.11 in; 72-year-old presumed
  dead at Lake Sherwood; search→recovery Wed. — AP/NWS.
- Epstein: House 419–4, Senate unanimous Wed; to Trump's
  desk. — AP/Reuters (v3-verified, leader-consistent).
- Pope: Leo XIV Wed audience calls Taybeh/Aboud/Chariton
  attacks racist; IDF arrested 13, razed 6 outposts. —
  AP via AAP; Pillar Catholic.
- Gaza: storm flooded ≥20,000 tents; baby died of cold
  (MSF); hospital ER shut. — Al Jazeera; MSF (v3-verified).
- Estonia: road crossings shut 6+ months from 1 Dec. —
  AP/ERR (v3-verified).
- Chess: Sindarov leads 4.5–2.5; Game 7 drew in 48 moves;
  Game 8 Thu 14:00 UTC, Geneva. — FIDE via Chess.com.
- Riyadh: 01:59 AST, Houthi cruise missile destroyed,
  debris on Olaya tower, 4 injured. — Reuters; Civil Defence.
Rail 16–48 each carry their source on the page (Reuters, AP,
NHTSA, WHO, ABS, BoM, OUP, SAPS, SANA, Xinhua, Hindu,
Ukrinform, WaPo, FIDE-class wires); items carried from v4/v5
were verified live in those builds (see their NOTEs), and
attributed claims (Starlink dispute, 850-drone claim dropped
for space) are phrased as claims, never as fact.

## Verification evidence
- Full-size read: no clipped/overlapping text (3 render
  iterations: lead/mid body-source collisions, footer
  overflow, 5 rail overflows found and fixed; crops of
  leads, Delhi card and bottom strip inspected).
- 300×300 thumbnail read vs v3: date, pills, number strip
  and lead headlines legible; scenes bolder than v3's.
- Gate: JPEG bytes (ffd8ff) in entry.png, 1024×1024,
  301,736 bytes (< 1 MiB), sha256
  59191fc3d9a57ba5ef5e8a82b402d833aecf15f0b17ca93a503155709bc82866.
  PIL verify passes. Re-running render.py reproduces the
  identical sha256.
- Sandbox simulation ×2: read-only bot copy, cwd=/,
  taskset -c 0, MAKEFUN_OUTPUT_DIR set — exit 0 both runs
  (0.24 s), outputs byte-identical to each other and to
  entry.png (sha256 above); no gate warnings. main.ts is
  synchronous, offline, resolves via import.meta.dirname,
  self-verifies by sha256. Fonts bundled subset in assets/;
  render.py falls back to system Noto if assets/ is absent.
- main.ts and render.py written fresh for v6 in this
  session (new geometry, data-driven cards), not copied
  from v3/v5.

## Verdict: SHIP
v6 holds v3's proven selection (48 stories, same heroes)
and rebuilds exactly the axis the top 3 beat v3 on —
legibility: 15 taller bold panels, larger type, a real map,
visible breadth counts, zero truncations — while fixing
v3's internal inconsistency (24 with a summing breakdown)
and promoting the three leader-panelled stories v3 buried
(Pope, chess, Riyadh). It avoids both diagnosed regressions:
no density cut (v4) and no density-at-legibility's-cost
(v5). Honest caveat: dev rates are noisy pairwise fits and
the final heat re-judges afresh; v6's case is structural —
it matches #2's winning geometry with fresher panels and
cleaner figures. A Dec-4 v7 with tonight's five outcomes
remains possible before the 12-05 08:00 CST close. SHIP.

## Files
- entry.png — v6 image (1024×1024 JPEG, 301,736 B,
  sha256 59191fc3…82866).
- main.ts — delivers entry.png (sync runner, sha256 check).
- render.py — programmatic renderer (PIL, 2048² → 1024²).
- assets/ — 8 subset Noto TTFs (~276 KB total).
- README.md (3 live badges) / LICENSE (MIT, SPDX) / NOTE.md.

## Recommended submission title
Thursday 3 December 2026: 48 stories, 11 regions — 24 killed across Ukraine; Kim heads home; Clipper flies by Earth tonight

## For the top level (bundle/submit)
- Build+verify only per brief: no repo created/pushed, no
  bundle, no submission by this builder.
- To submit: upload main.ts, render.py, entry.png,
  README.md, LICENSE, NOTE.md and assets/*.ttf to the
  existing repo (keep .makefun/owner.json), confirm About
  website + topics, bundle with this session's muse usage
  (--muse-usage), kit check, submit with --keypair.
  Binary entry.png via browser upload, not push-files.
