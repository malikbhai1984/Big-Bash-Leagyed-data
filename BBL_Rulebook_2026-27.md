# BBL 2026–27 Season Rulebook / Databook Guide

## Purpose
Keep a verifiable match-by-match record for BBL|16 (2026–27), then derive season-specific team, venue, innings, chase/defend, toss, powerplay, middle overs, death overs, player and result insights from completed matches only.

## Ground truth and venue correction
The season opener Melbourne Renegades vs Perth Scorchers on 12 December 2026 is officially scheduled at MA Chidambaram Stadium, Chennai, India. This is a special historic BBL opener outside Australia; the remainder of the season fixtures are in Australia. Therefore, Chennai is not an erroneous listing and Australia-ground stats should not be used as Chepauk venue stats. Sources:
- Cricket Australia / cricket.com.au schedule announcement: https://www.cricket.com.au/news/4534480/bbl16-big-bash-league-season-schedule-fixture-announced-dates-chennai-christmas-eve-canberra-melbourne-sydney-perth
- Melbourne Renegades official announcement: https://www.melbournerenegades.com.au/news/4533148/renegades-to-host-bbl16-opener-in-chennai-india

## Data file
Season data is intended for `BBL_Data_Book_2026-27.csv` (CSV, spreadsheet-compatible). Each row = one completed match. The column headers include match identity, venue/country, toss, innings scores, winner/margin, XI, phase scoring, sources and verification timestamp. Fill with confirmed scorecard facts only. If a statistic is unavailable, leave blank—not guessed or dummy-filled.

## Rules for building statistics
1. Include only completed matches; exclude abandoned/no-result from win-rate denominators (record them, but mark result appropriately).
2. Keep exact sample count (n), season range and statistic definition next to each percentage.
3. Keep separate buckets for Australia venues and Chennai/Chepauk; never mix venue contexts without labeling.
4. Update team cards after every completed match: wins/losses, batting-first wins, chase wins, defend wins, average first innings, average chase, powerplay and phase averages.
5. H2H records update from verified scorecards; recent H2H gets context, not over-weighting when n is small.
6. Rulebook insights are evidence-based; no certainty claims. Do not claim 85%+ confidence unless a calibrated model and adequate sample justify it.
7. For each match, capture source URL(s), scorecard, date/time checked, and note corrections.
8. Append post-match review: pre-match pick, result, prediction calibration (if probability available), what signals were right/wrong, and proposed rule only if supported by repeated data.
9. Recalculate aggregates from raw match rows; don't manually hardcode counts without audit trail.
10. User-requested ongoing workflow: when the user says “update databook” / “post-match update,” verify completed match scorecard, append row, recalculate relevant summaries and add justified Rulebook observations. This chat cannot silently monitor and commit future matches without an enabled scheduled workflow.

## Season-opening fixture (pre-match record; not a completed match)
- Date: 12 Dec 2026
- Fixture: Melbourne Renegades vs Perth Scorchers
- Venue: MA Chidambaram Stadium, Chennai, India (neutral venue)
- Match status: Scheduled / pending result
- Prediction before toss: Perth Scorchers lean; moderate confidence only, subject to toss and confirmed XIs.
- Do not enter the prediction as a match result. Add scorecard row after match finishes.

## Update log
- 2026-12-11: Created season-specific data structure and data-quality rules. Opener venue verified as Chennai, India from Cricket Australia and Melbourne Renegades official announcement.

## First 40 fixtures supplied by user — preliminary shortlist (11 Dec 2026)
This is an early screening only, not final betting advice. It is based on the prior Rulebook team-card aggregates currently visible in `BBL_Rulebook.md` (recent-five-season win rates), not a full match-by-match recalculation of the XLSX/ZIP archives, and no 2026–27 match results have yet been observed. Re-evaluate after squads, XI, toss, pitch/weather and market odds.

### Potential stronger-side fixtures (still not “pakki”)
- Match 1 Renegades vs Scorchers — lean Perth Scorchers (neutral Chennai venue makes uncertainty higher).
- Match 7 Scorchers vs Hurricanes — lean Perth.
- Match 9 Sixers vs Renegades — lean Sydney Sixers.
- Match 13 Scorchers vs Stars — lean Perth.
- Match 17 Scorchers vs Thunder — lean Perth.
- Match 22 Sixers vs Strikers — lean Sydney Sixers.
- Match 24 Scorchers vs Heat — lean Perth.
- Match 28 Heat vs Scorchers — lean Perth.
- Match 30 Sixers vs Scorchers — balanced top-tier matchup; avoid declaring one-sided.
- Match 34 Scorchers vs Renegades — lean Perth.
- Match 36 Sixers vs Thunder — lean Sixers, confirm current squad form.
- Match 37 Strikers vs Scorchers — lean Perth, Adelaide venue adjustment needed.
- Match 39 Hurricanes vs Sixers — lean Sixers, but Hobart venue could tighten it.

### Potential one-sided profiles (only if market/XI corroborates)
- Perth Scorchers over teams with weaker prior Rulebook recent-five-season team-card rates: matches 7, 13, 17, 24, 28, 34, 37. Match 30 against Sixers is specifically NOT tagged one-sided.
- Sydney Sixers against Renegades (9), Strikers (22), Thunder (36) may be a relative-strength edge, but not a “sure win”.
- Fixture 1 Scorchers lean should be marked lower confidence because it is in Chennai, not an Australian BBL home venue.

### High-variance / “jackpot-style” fixtures
“Jackpot match” means a multi-match accumulator is difficult and variance is high; it does not mean a match reliably yields a jackpot. Provisional high-uncertainty fixtures from team-strength parity, unusual venue or rivalry/derby context:
- Match 1 Renegades–Scorchers: unusual Chennai neutral venue; avoid assuming historical Australian ground advantage.
- Match 3 Thunder–Strikers; Match 4 Hurricanes–Heat; Match 5 Stars–Strikers; Match 6 Thunder–Sixers; Match 8 Stars–Heat.
- Match 10 Strikers–Thunder; Match 15 Heat–Strikers; Match 16 Hurricanes–Stars; Match 18 Strikers–Stars.
- Match 20 Heat–Hurricanes; Match 21 Thunder–Scorchers (Scorchers edge but Thunder can be competitive); Match 23 Stars–Renegades Melbourne derby.
- Match 25 Hurricanes–Thunder; Match 27 Stars–Sixers; Match 29 Hurricanes–Strikers; Match 32 Thunder–Stars.
- Match 35 Stars–Hurricanes; Match 38 Renegades–Stars Melbourne derby; Match 40 Heat–Thunder.

### Jackpot payout calculation policy
Do not invent “kitne paisay ka jackpot” without bookmaker odds, number of selections, stake, and payout rules. For a simple accumulator: gross return = stake × product of decimal odds (before deductions/void rules); net profit = gross return − stake. Actual jackpot/bonus is operator-specific and can have caps, tax, boost conditions, minimum odds, and settlement rules. High combined odds mean low probability; don't call it guaranteed or recommend chasing losses. If user supplies odds and stake, calculate arithmetic return and clearly label it theoretical.

### Schedule status and data retention
The CSV now has the 40 fixtures supplied by the user as scheduled rows; scorecard fields are intentionally blank until verified completed results. This seasonal CSV supplements—not replaces—the existing historical `BBL_Data_Book.xlsx`, archive ZIP, and prior-year `BBL_Rulebook.md`. Keep historical source data intact and use it as the prior baseline.
