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
