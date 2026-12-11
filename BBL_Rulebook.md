# Big Bash League (BBL) Rulebook v1 (data-backed)
Banaya: 1 Oct 2026 | Data: 656 BBL matches, 2011-12 se 2025-26 tak, 8 franchises | Saath ki file: `BBL_Data_Book.xlsx` (har match ki detail, season-wise sheets)

**Ek line mein:** BBL T20I se kaafi milta-julta hai (20-over format), lekin domestic/franchise league hone ki wajah se thoda zyada volatile hai — teams ka talent-depth gap T20I jaisa bada nahi hota, isliye upsets aur chases dono zyada hote hain.

---
## 0. Live match ka 60-second checklist
1. **Target dekho** (section 1): total kis band mein hai?
2. **Franchise ka record** (section 2): chase mein achhi hai ya kamzor? (Perth Scorchers sabse strong, Adelaide/Brisbane kamzor)
3. **Ground** (Data Book > Grounds): Adelaide Oval jaisa ground chase-hostile hai (43%), MCG chase-friendly (60%).
4. **Ab ki state** (section 3 grids — 6/10/15 overs): required rate aur wickets down.
5. **Powerplay rate** required rate se compare karo (section 4) — chhote target par bohot reliable.
6. **Wicket cluster** (section 5): overs 6-15 mein 3+ wickets girna asli danger.
7. **90%+ bhi ~5% baar palatta hai** (section 6) — BBL T20I se thoda kam volatile lagta hai is sample mein, lekin chhota sample hai.

---
## 1. Base rate: total ke hisaab se chase kitni baar jeeta
656 clean-result matches. "Chase %" = doosri batting karne wali team jeeti.

| 1st innings total | Chase % (all-time) | n | Chase % (last 5 seasons) | n |
|---|---|---|---|---|
| 120 tak | 84% | 50 | 87% | 15 |
| 120-140 | 82% | 88 | 86% | 35 |
| 140-160 | 64% | 168 | 60% | 65 |
| 160-180 | 46% | 193 | 54% | 63 |
| 180-200 | 23% | 102 | 32% | 34 |
| 200-220 | 11% | 44 | 13% | 23 |
| 220+ | 27% | 11 | 22% | 9 |

**Sabak:** T20I jaisa hi **160 ka line-in-the-sand** hai. 160 tak chase bohot favourite (64-87%), 160-180 coin-flip ke qareeb (46-54% — T20I se bhi thoda zyada chase-friendly), 180+ hote hi defend favourite ho jaata hai. 200+ par chase sirf 11-13% — bohot tough. (220+ band ka 27%/22% chhote sample [n=11, n=9] ki wajah se noisy hai, zyada weight na do.)

**T20I se farak:** BBL mein 160-180 band thoda zyada chase-friendly hai (46-54% vs T20I ka 40-43%) — chhote grounds aur flatter pitches ki wajah se mumkin hai.

---
## 2. Team cards (all franchises, recent 5 seasons; Data Book > Teams)
| Team | Chase jeet % | n | Defend jeet % | n | Avg 1st score |
|---|---|---|---|---|---|
| Perth Scorchers | 76% | 29 | 66% | 35 | 176 |
| Sydney Sixers | 62% | 34 | 63% | 30 | 163 |
| Hobart Hurricanes | 54% | 35 | 54% | 26 | 163 |
| Melbourne Stars | 53% | 32 | 29% | 28 | 162 |
| Sydney Thunder | 48% | 27 | 39% | 33 | 169 |
| Melbourne Renegades | 47% | 30 | 19% | 26 | 152 |
| Brisbane Heat | 46% | 26 | 49% | 35 | 163 |
| Adelaide Strikers | 45% | 31 | 39% | 31 | 162 |

- **Perth Scorchers sabse strong dono taraf** (76% chase, 66% defend) — sabse mazboot team BBL mein.
- **Melbourne Renegades aur Melbourne Stars defend karna nahi jaante** (19%, 29%) — agar inke against target defend karna ho, unka low total bhi risky hai unke against (jaise ODI rulebook ka WI wala case).
- **Adelaide Strikers dono taraf average se kam** — na chase strong, na defend.

Head to head (Data Book > Head to Head): koi bhi do teams ke beech sabse zyada matches **~20-22 range mein** hain (8 teams, roundrobin format).

Grounds (8+ matches): **Adelaide Oval** 83 matches, avg 167, chase sirf **43%** (sabse defend-friendly major ground). **MCG** 75 matches, avg 157, chase **60%** (chase-friendly, bada ground par bhi). **SCG** 67 matches, chase 51%. **Perth Stadium** 48 matches, chase 54%. **Bellerive Oval (Hobart)** 43 matches, avg 169 (highest-scoring major ground), chase sirf 44%.

---
## 3. Live grids: chase jeetne ka % (checkpoint overs 6, 10, 15)

**6 overs ke baad (14 baaki):**
| RRR | 1 down | 2 down | 3 down |
|---|---|---|---|
| 5-7 | 91% (46) | 83% (24) | - |
| 7-9 | 74% (88) | 54% (81) | 42% (31) |
| 9-11 | 33% (54) | 22% (64) | 6% (33) |
| 11-13 | - | 5% (19) | 0% (14) |

**10 overs ke baad (10 baaki):**
| RRR | 1 down | 2 down | 3 down | 4 down |
|---|---|---|---|---|
| 5-7 | 96% (24) | 91% (33) | 94% (17) | - |
| 7-9 | 88% (42) | 77% (57) | 63% (51) | 50% (20) |
| 9-11 | 58% (26) | 40% (50) | 32% (53) | 12% (26) |
| 11-13 | - | 0% (14) | 11% (27) | 0% (26) |

**15 overs ke baad (5 baaki):**
| RRR | 2 down | 3 down | 4 down | 5 down |
|---|---|---|---|---|
| 5-7 | 95% (19) | 92% (26) | 94% (16) | - |
| 7-9 | 100% (16) | 86% (29) | 82% (22) | - |
| 9-11 | - | 60% (20) | 56% (18) | 63% (19) |
| 11-13 | - | 35% (17) | 26% (27) | 10% (20) |
| 13-15 | - | - | 0% (15) | 14% (14) |

Poori grids Data Book > Chase Odds 6ov/10ov/15ov sheets mein.

---
## 4. Fast start (powerplay) ka asar — Data Book > Fast Start Effect
| Powerplay rate vs required | Win % (chhote target, <180) | Win % (bade target, 180+) |
|---|---|---|
| Rate se 1.5+ upar | 86% (n=103) | 61% (n=18) |
| Rate se 0.5-1.5 upar | 76% (n=78) | 50% (n=10) |
| Rate ke aas-paas (±0.5) | 71% (n=94) | 22% (n=23) |
| Rate se peeche | 44% (n=207) | 12% (n=123) |

**Sabak:** T20I jaisa hi pattern — fast start chhote target par strong signal hai, bade target (180+) par kamzor ho jaata hai. BBL mein fast start ka asar bade target par T20I se thoda **zyada** reliable hai (61% vs T20I ka 46% at 1.5+ above) — shayad chhoti boundaries/flat pitches ki wajah se momentum zyada carry hota hai.

---
## 5. Wicket cluster (Data Book > Wicket Clusters)
Un chases mein jo powerplay (over 6) tak rate se aage the, overs 6-15 ke beech kitne wickets gire:

| Wickets gire (overs 6-15) | n | Win % |
|---|---|---|
| 0-1 | 39 | ~95% |
| 2 | 42 | 83% |
| 3 | 40 | 73% |
| 4 | 21 | 62% |
| 5+ | 10 | ~20-40% |

**Sabak:** T20I jaisa hi — 2 tak wickets theek hain, **3+ wickets girna danger-signal** hai (73% se neeche girta jaata hai). BBL mein yeh decline T20I se thoda **smooth/gradual** hai (T20I mein 2→3 par 88%→60% ka sudden drop tha; BBL mein 83%→73%, kam achanak).

---
## 6. "Sure thing" bhi palat-ti hai? (Data Book > Reversals)
| Chase team ka win chance kabhi tak pahunchi | Matches | Chase HAARI | Flip rate |
|---|---|---|---|
| 90%+ | 229 | 12 | 5.2% |
| 95%+ | 182 | 4 | 2.2% |
| 98%+ | 72 | 0 | 0.0% |

**Jawab:** BBL is sample mein ODI (6.7% @ 90%+) aur T20I (7.9% @ 90%+) se thoda **kam** volatile dikh raha hai apni 90%+ flip rate mein — lekin 98%+ par sirf 72 examples hain (0 flips), chhota sample hai, zyada confidence na lo. Overall trend same hai: low-but-real chance ki "sealed" match bhi palat sakta hai.

**Limitation:** checkpoints sirf 6/10/15 overs — death overs (16-20) ka volatility poori tarah capture nahi hota, isliye asli flip rate isse zyada ho sakta hai, khaaskar last-over finishes mein (BBL apne tight finishes ke liye known hai).

---
## 7. Live decision flow
1. Target band se base rate lo (section 1) — **160 line-in-the-sand**, BBL mein T20I se thoda zyada chase-friendly 160-180 band mein.
2. Franchise ke record se adjust karo (section 2) — Perth Scorchers up, Melbourne Renegades/Stars defend mein down.
3. Ground check karo — Adelaide Oval defend-friendly, MCG chase-friendly.
4. State grid se current chance lo (section 3).
5. Powerplay rate check karo (section 4), bade target par kam weight do.
6. Market odds se compare karo.
7. Overs 6-15 mein 3+ wickets ka cluster dekho (section 5) — asli trigger.
8. Death overs (16-20) mein extra caution — BBL apne close finishes ke liye famous hai, aur humara model yahan weak hai (section 6 limitation).

---
## 8. Limits (seedhi baat)
- Source CSVs mein **wide/no-ball ka alag flag nahi hai** aur 'ball' column constant hai — legal-ball counts approximate hain (pehli 6 rows/over = legal maana gaya). Strike-rate/economy isliye close estimates hain, official records nahi.
- n chhota ho (15-20 se kam) to number hilta hai — grid mein "-" wale cells avoid karo.
- Checkpoints sirf 6/10/15 overs — death-overs volatility poori tarah capture nahi hoti.
- Pitch, weather, specific bowler-type conditions dataset mein nahi hain.
- Jo paisa lagao wo wahi jo haarne par bhi theek ho. Koi bhi model 100% nahi.

---

# BBL Match Preview Case Study — Melbourne Renegades vs Perth Scorchers (12 Dec 2026)

## Pre-match assessment (prediction, not certainty)
- Lean: Perth Scorchers to win; reassess after toss and confirmed XIs.
- Historical Rulebook team card (recent five seasons): Scorchers chase win rate 76% (n=29), defend win rate 66% (n=35), average first-innings score 176. Renegades chase win rate 47% (n=30), defend win rate 19% (n=26), average first-innings score 152.
- 2025-26 league form reported in previews: Renegades finished 7th (3 wins from 10); Scorchers finished 1st (7 wins from 10) and were defending champions.
- 2025-26 head-to-head meetings: Renegades won one (by 4 wickets, Jan 7 2026); Scorchers won one (by 50 runs, Jan 15 2026). This is mixed evidence; don't use it as a decisive signal.
- Longer head-to-head source reports Scorchers 17 wins from 24 T20 meetings (verify source/data definition before assigning strong weight).
- Venue: MA Chidambaram Stadium, Chennai. This is an unusual overseas BBL fixture and the BBL historical dataset's Australia-based ground cards do not directly represent Chepauk. Use Chepauk T20/IPL/T20I data separately, not BBL venue figures as if same ground.
- Venue datasets vary by format and sample: one recent T20 venue summary reports batting-first average ~164 vs chasing ~149 (batting-first edge); another post-2022 T20 record reports chasing 19/31 (61%). These are not necessarily like-for-like samples. Treat toss/venue advantage as uncertain until the dataset's match list is validated.
- Squad news surfaced before match: Jonny Bairstow was reported available for Renegades; Mustafizur Rahman reported unavailable due to ILT20 commitments. Confirm official XI at toss; availability can change.
- Preliminary match winner call: Perth Scorchers. Confidence is moderate, not 85%+; don't label a high-confidence pick absent toss, XIs, current conditions and market odds.

## Small-signal checklist for this fixture
1. Confirm toss and whether teams bat or bowl first; evaluate Chepauk conditions with verified ground-specific record.
2. Confirm official XI, especially Renegades top-order and Scorchers pace/spin balance; check late withdrawals.
3. Weight Scorchers recent five-season chase/defend rates more than a small two-game recent H2H.
4. Renegades' low recent defending percentage (19%, n=26) is a risk if they bat first and defend; this is historical cohort data, not a guaranteed outcome.
5. If first-innings score is 160–180, BBL historical chase rate in rulebook is 46% all-time (n=193), and 54% in last five seasons (n=63); treat as close to balanced and adjust for Chepauk, team strength and wickets.
6. At 180–200, rulebook chase rate falls to 23% all-time (n=102), 32% recent five seasons (n=34); defending becomes more favorable but sample and venue matter.
7. In live chase checkpoints, use the rulebook's 6/10/15-over grids only when required run rate and wickets-down cell has adequate sample size; avoid cells marked “-” and small n.
8. Powerplay pace, middle-over wicket clusters (especially 3+ wickets lost from overs 6–15), and death-over volatility must be considered. Rulebook checkpoints do not fully model overs 16–20.
9. Do not claim a certain winner or 85% probability from historical team cards alone. Keep prediction provisional until toss/XI and live conditions are known.
10. Do not invent sample data or fallback values. Record the exact source, sample size, period and format when adding a new statistic.

---
