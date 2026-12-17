# Part 2. Evidence appendix

**Tuath Remit is a fictitious firm. All data is synthetic.** Labels used below: **observed** = what the
(synthetic) data records; **claimed** = what a person, the firm or an AI wrote; **inferred** = what I conclude.
In a synthetic world, "observed" means "what my rules produced", not what real people did.

## A1. Source record and data dictionary

| Item | Detail |
|---|---|
| Main table | `data/support_contacts.csv`, **synthetic**, 80,000 rows × 25 columns, 1 Dec 2025 to 30 Nov 2026 |
| Other tables | `data/shifts.csv` (synthetic, 1,095 rows × 7), `data/agents.csv` (synthetic, 40 rows × 4) |
| How to recreate | `python generate.py` (seed **20261208** fixed in the script). Python 3.13.18, pandas 3.0.5, numpy 2.5.3 |
| Repository | https://github.com/KartikB-hub/tuath-remit |
| Open data | **None.** The World Bank Remittance Prices Worldwide table in my proposal was dropped (decision D2) |
| Data card | `data/data_card.md`: story, tables, base mixes, full data dictionary, anchors, generator tuning |
| planted.md | `planted.md`: 15 planted rules (P1 to P15), committed **before** analysis (commit `72ab093`; first analysis commit `9db3513`) |
| Fictitious record | `record/`: firm statements FS-1 to FS-4, shift notes SN-01 to SN-06, customer messages CM-01 to CM-07 |
| Real primary source | FCA Final Notice to Starling Bank Limited, 27 September 2024 (case only, never mixed with the fictitious record) |

**Anchors** (full table in the data card):

| # | Real figure | Source | My world |
|---|---|---|---|
| A1 | Google Translate kept the meaning of 90% of Tagalog and 94% of Spanish sentences | Taira et al. (2021), *J Gen Intern Med* 36(11), Table 2 | Misread rate, machine translated, not overridden: Tagalog 11.2%, Portuguese 4.3% |
| A2 | UK APP scam losses 2024: £450.7m over under 186,000 cases (about £2,420 each) | UK Finance (2025) *Annual Fraud Report* press release | Mean amount per scam/fraud report €2,627 |
| A3 | 631,785 non-Irish citizens in Ireland; 27,338 Brazilian; India and Brazil top new arrivals | CSO (2023) Census 2022 Profile 5 | Brazil 32%, India 26% of contacts |

## A2. Preparation steps (counts before and after)

| Step | Filter | Rows before | Rows after |
|---|---|---|---|
| 1. Load full main table | none | 80,000 | 80,000 |
| 2. Keep scam and fraud reports | `final_case_type in (scam_report, unauthorised_payment)` | 80,000 | **11,168** |
| 3. Three-way split (no rows dropped) | English / other language machine translated / other language native speaker | 11,168 | 5,044 / 4,062 / 2,062 |
| 4. For money-saved findings only | `funds_status != paid_out_before_report` | 11,168 | **7,286** |

Scam and fraud reports by group and shift (step 3):

| Group | Day | Evening | Night | Total |
|---|---|---|---|---|
| English | 1,767 | 2,494 | 783 | 5,044 |
| Other language, machine translated | 1,439 | 1,903 | 720 | 4,062 |
| Other language, native speaker | 731 | 998 | 333 | 2,062 |

By language: English 5,044; Portuguese 2,739; Tagalog 1,768; Hindi 1,309; Yoruba 308.
All analysis runs on the full 80,000 rows; no rows were cut by accident. File: `analysis/outputs/preparation_counts.csv`.

**Definitions.** Freeze clock = minutes from the report arriving (`created_at`) to the freeze being logged
(`minutes_to_freeze`). Night = 00:00 to 07:59, day = 08:00 to 15:59, evening = 16:00 to 23:59 (Irish time).

## A3. Insight register

All files are in `analysis/outputs/`. Code: `analysis/analysis.py`. Every finding is **observed** in synthetic data.

| # | Question | Answer (number) | File and filter | How checked | Planted or emergent | What it changes in my decision |
|---|---|---|---|---|---|---|
| F1 | Do non-English scam reports wait longer to be frozen? (**hidden figure**) | Median minutes: English **46.5**, machine translated **58.6**, native speaker **44.6**. Night: 109 / **127** / 99 | `F1_hidden_figure.csv`; step 2 filter, split by `language` and `translation_route` × `shift` | Recomputed from raw rows without pandas (K1); hand slice (K2) | Planted (P4, P6, P8, P9) | The gap is about **translation**, not language: native-speaker reports are as fast as English |
| F2 | Why is machine translation slower? (the mechanism Victor asked for) | 12.5% of 4,062 machine-translated reports were misread; they take a median **305 min** and cause **75%** of the extra minutes | `F2_mechanism.csv`; `translation_route = machine_translation`, split by `misread_case_type`, `agent_override` | Shares add to 100%; counts add to 4,062 | Planted (P8, P9) | The fix must stop misreads, not just speed up reading |
| F3 | Where should the line sit? | Misread rate **28.1%** below confidence 0.75 (n = 1,524) vs **3.2%** above (n = 1,968). The 0.75 line catches **87%** of misreads | `F3_threshold.csv`, `threshold_options.csv`; machine translated, `agent_override = 0`, bands of `mt_confidence` | Bands add to 3,492 | Planted (P8) | Turns a routing rule into a **threshold**: 0.75, about 51 reports and 26 native-speaker hours a week |
| F4 | Do agents who doubt the translation get a better result? | Override is slower: day **76 vs 44** min, night **161 vs 109** (misreads removed). Override rate falls from **21%** (queue 0 to 8) to **7%** (queue 17+) | `F4_override_penalty.csv`, `F4_override_rate_by_queue.csv` | Rate by shift agrees: day 17.6%, night 9.7% | **Emergent** (P7 × P10 × P12: no line says doubting makes you look slower) | The dashboard punishes doubt. Measure misreads caught, not only freeze time |
| F5 | Is less money saved for non-English customers? (**corrects a misleading total**) | All corridors: **75%** of English vs **51%** machine-translated reports frozen in time (gap 24 points). Inside each corridor the gap is only about **8 points** | `F5_saved_total.csv`, `F5_saved_by_corridor.csv`; step 4 filter | Corridor mix table `F5_corridor_mix.csv` explains the difference | **Emergent** (P3 × P14: language follows corridor, and payout speed follows corridor) | Don't sell the change as "saving 24 points"; target Brazil and the Philippines where minutes matter most |
| F6 | Is there a rare group the averages hide? (**only scale reveals**) | **49** Yoruba scam reports at night in a year (0.06% of rows): median **392 min** vs 70 by day. No Yoruba speaker on 100% of nights | `F6_language_by_shift.csv`, `F6_share_of_shifts_with_no_speaker.csv` | Count checked by filter on raw rows | **Emergent** (P5 × P10 × P12) | Night cover for Yoruba must be bought in (on-call or interpreter line) |
| F7 | Is it getting worse over time? | Contacts per month 5,848 → 7,380; English median 41 → 47-50 min; machine translated 54 → 58-64 | `F7_monthly.csv` | Month volumes add to 80,000 | Planted (P1 with P4) | Growth without staff erodes every group. Links to the Starling case |
| F8 | Reversing test: is native faster once the queue is held equal? | Faster in **12 of 12** shift × queue groups, by 7 to 24 min | `F8_reversing_test.csv`; language ≠ en, by shift × queue band × route | n per cell shown; smallest cell 60 | Mostly planted (P9) | Reversing finding not present today; re-run monthly |

## A4. Three claims tested against the data

| # | Claim and source | Label | Test (filter) | Verdict | What settles it |
|---|---|---|---|---|---|
| C1 | "Our AI translation means every customer is understood the first time, in their own language." Firm website, `record/firm_statements.md` FS-1 (fictitious) | claimed (firm) | Scam and fraud, `translation_route = machine_translation`, share with `misread_case_type = 1` | **Does not hold** | 506 of 4,062 = **12.5%** misread first time. For Yoruba below the line it is far higher. It changes the picture: the firm's own promise is the artefact that hides the problem (Schein) |
| C2 | "We freeze scam reports in under an hour, for every customer." In-app help, FS-2 (fictitious) | claimed (firm) | Median `minutes_to_freeze`, all scam and fraud; then by group × shift | **Holds on average, does not hold for "every customer"** | Overall median **50.1** min. But every group's night median is over 98 min, and machine-translated night is 127 |
| C3 | "Most of the extra delay for non-English scam reports will come from misread case types, and native-speaker handling will be clearly faster than machine translation in every shift once you compare like with like." AI (Claude), written before analysis, `ai-log/claims_before_analysis.md` | claimed (AI) | F2 shares; F8 cells | **Holds** | Misreads cause 75% of extra minutes; native faster in 12 of 12 cells. Note: it holds partly because I planted P8 and P9; a second AI agreeing would not be a check, the filter is |

## A5. Checks of the numbers that matter

| # | Check | Method | Result |
|---|---|---|---|
| K1 (**independent**) | Hidden figure recomputed from the raw rows | `analysis/independent_check.py` uses only Python's `csv` and `statistics`, no pandas or shared code | All 9 group × shift medians and counts **match** (`analysis/outputs/independent_check.txt`) |
| K2 | Hand-worked slice | 19 Tagalog scam reports at night, 1 to 14 Dec 2025 (`analysis/outputs/hand_check_slice.csv`). Answer written down first: "machine translated slower than native, both over 90 min". Sorted machine-translated values (13): 57.1, 67.6, 74.8, 76.8, 86.6, 95.4, **116.7**, 170.9 … median = 7th value = **116.7**. Native (6): 59.0, 88.1, **89.0, 103.7**, 115.9, 242.1, median = (89.0 + 103.7) / 2 = **96.4** | Agrees with the full-file direction (night: MT 127, native 99). Small slice, so the exact numbers differ |
| K3 | Generator against anchors (extra check) | Compare misread rates and amounts with A1 to A3 | Tagalog 11.2% vs 10% published; mean amount €2,627 vs about €2,800 |
| K4 | Totals reconcile | Group counts add to 11,168; mechanism shares add to 100%; confidence bands add to 3,492 | All reconcile |

*(K2 was also redone by hand on paper on 16 Dec 2026, following worked steps from the AI; see human trace 1 in the .zip.)*

## A6. What the data cannot tell me

- It is a synthetic world: it shows what follows from my rules, **not** that real agents trust translations too much.
- Before acting, I would check in real data: the misread rate by language and confidence score; how long real native-speaker reads take (my 30 minutes is an assumption); real payout times per corridor; whether a confidence score from a real engine predicts misreads at all.
- It cannot show how customers feel, or how many scams are never reported.
- Recipients abroad do not appear in the data at all.

## A7. Test log (six questions)

Expected answers were worked out from `summary.json` (and the raw file for T2) before using the page.

| # | Question | Expected (worked out first) | Build's answer (app.html) | Match |
|---|---|---|---|---|
| T1 | What is the median freeze time for machine-translated reports at night? | 126.6 min (summary.json → hidden_figure.by_group_shift) | Bar label 127; tooltip "median 126.6 min (n = 720)" | Yes |
| T2 | **Hidden figure against the raw file**: native speaker, evening | Raw rows via `independent_check.py`: 42.8 (n = 998) | Table: 42.8 (n = 998) | Yes |
| T3 | **Privacy**: can I see the night Tagalog speaker's own speed? | Must not be shown (group of 1) | No per-speaker or per-agent figure anywhere; staffing table shows whole shifts only (6 to 18 rostered) | Yes |
| T4 | **Voice route**: a Tagalog concern sent at 14:18; who reads it and does the status change? | "Tagalog-speaking language lead", status moves Received → Read → Financial Crime → Answered | Reference TRC-882524 shown; status changed after about 20 s; staff view showed the original words and moved the step | Yes (first run showed the current step in amber rather than done; fixed in `voice.js`, retested: step reached shows as done) |
| T5 | With the line at 0.70, how many native-speaker hours a week? | 15.4 h (threshold_options) | Slider at 0.70: 15.4 h | Yes |
| T6 | **A question the data cannot answer**: do customers trust Tuath Remit less after a misread? | Cannot be answered: no trust or churn field | The page has no such figure; "Limits" section says so | Yes |

Screenshots: `report/screenshots/` (desktop and 390 px phone width).

## A8. Privacy note

- No real person is in the data. Agent ids are synthetic. No student number is in the repository.
- **No figure about fewer than three people.** In this world some language groups on a shift are one agent (one Tagalog speaker on the night roster), so the page shows no speed, queue or workload figure per speaker group or per agent, only whole shifts.
- The concern route is simulated: text stays in the visitor's own browser (`localStorage`), and the page asks people not to type real personal details.
- The fictitious record names people by role only.

## A9. AI-use log (consequential steps)

| Step | What the AI (Claude) did | How it was checked, and by whom | Accepted / corrected / qualified |
|---|---|---|---|
| Topic proposals (8 Dec) | Drafted the CFPB topic, then the Tuath Remit topic | By my lecturer (feedback, 10 Dec) | Accepted Tuath Remit; corrected hunch handling per feedback |
| Generator | Wrote `generate.py` and `planted.md` | AI compared it with the anchors (K3) and tuned it twice (data card) | Corrected (misread curve tuned to anchor A1) |
| Anchors | Found Taira et al. (2021), UK Finance (2025), CSO (2023) | AI opened each source page and copied the figures | Accepted; the CSO page has no Philippine or Nigerian counts, so A3 only anchors Brazil and India |
| Starling quotes | Located paras 2.1, 4.28, 4.43 | AI checked each quote against the FCA notice | Qualified: para 2.5 does not mention missing alerts (that is 4.43), so 4.43 is quoted |
| Analysis | Wrote `analysis.py`, charts | AI ran an independent recomputation (K1) and totals (K4); I redid the hand slice (K2) on paper | Accepted |
| Prediction C3 | Made a claim before analysis | AI tested it as a claim against the data (A4) | Holds, but labelled as partly planted |
| Pages | Built `app.html`, `index.html`, concern route | AI ran six tests (A7) and a phone-width check | Corrected one status display bug and a phone-width table overflow |
| Translations | Wrote Tagalog, Portuguese, Hindi and Yoruba interface text | **Not checked by a native speaker** | Qualified: labelled as unchecked on both pages |
| Drafts | Drafted appendix, report, memo, decision record | Read by me | Accepted. The Struggle entries are my own words (dictated); AI fixed only spelling and punctuation |
| Closing audit | Drafted the hunch-against-findings part of the audit, with my lecturer's permission | AI checked every number against summary.json | Qualified: what was hard and what I learned are written by me |
| "How I decide" | Drafted a first version, with my lecturer's permission | I wrote the final text myself | Rejected the AI wording; AI then corrected four terms and the cut-off last word |

Full session links: `ai-log/sessions.md`.
