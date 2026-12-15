# planted.md: the patterns I designed into the synthetic world

**Tuath Remit is fictitious. All rows are synthetic.** This file lists every rule in
`generate.py` that makes one group, period or case type different from another.
It was committed **before any analysis** (check the commit date against `analysis/`).

If a finding in my insight register is just one of these rules coming back out, I label it
**planted**. If it comes from two or more rules acting together, and no single line below
says it, I label it **emergent**.

Words used below:
- **Shift**: day = 08:00 to 15:59, evening = 16:00 to 23:59, night = 00:00 to 07:59 (Irish time).
- **Scam and fraud reports**: `final_case_type` is `scam_report` or `unauthorised_payment`.
- **Freeze clock**: minutes from the report arriving (`created_at`) to the freeze being logged on the transfer.

| # | Rule (plain words) | Where in generate.py | Numbers |
|---|---|---|---|
| P1 | Contact volume grows over the year, but the number of agents does not. | `day_w` | +30% from Dec 2025 to Nov 2026, straight line |
| P2 | At night, more contacts come from the Philippines corridor (many senders are care workers on night shifts). | `corridor` loop | PH weight x2 at night |
| P3 | The customer's language depends on the corridor. | `LANG_MIX` | BR: 78% Portuguese; IN: 45% Hindi; PH: 60% Tagalog; NG: 15% Yoruba; the rest English |
| P4 | Queue length at arrival grows with contacts in that hour per agent on shift; the wait for a first reply grows with queue per agent. | `queue`, `first_resp` | queue ~ Poisson(10 x arrivals in the hour / agents); first reply = queue x 25 / agents x noise (lognormal sd 0.35) + 1 to 4 min |
| P5 | The translation engine gives each non-English message a confidence score. It is lower for some languages, and 0.05 lower for scam and fraud text. | `MT_MEAN`, `conf` | mean: Portuguese 0.85, Hindi 0.79, Tagalog 0.77, Yoruba 0.64; Beta spread (kappa 25) |
| P6 | A non-English contact is read by a native speaker only if one picks it up; the chance grows with the share of speakers of that language on shift. Otherwise it is machine translated. | `p_native`, `route` | p = min(0.85, 2 x speakers on shift / agents on shift) |
| P7 | An agent reading a machine translation may doubt it and pass it to a native speaker (override). They do this more when confidence is low and **less when the queue is long**. | `p_override` | p = clip(1.4 x (0.95 - confidence), 0, 0.7) x exp(-queue / 15) |
| P8 | A machine-translated report that is not overridden can be misread as the wrong case type. The chance rises sharply as confidence falls. English and native-speaker reads have a small human error rate. | `p_mis` | MT: 0.02 + 0.9 / (1 + exp((confidence - 0.61) / 0.05)); English 2%; native 2.5% |
| P9 | Handling time after pick-up differs by route. A misread report sits in the wrong queue until someone notices, and this delay is longer when the queue is long. | `handle_med`, `mis_delay` | handling medians: English 14, native 13, MT 16 min (lognormal sd 0.4); misread delay median 150 min x (1 + queue / 20), lognormal sd 0.6 |
| P10 | Staffing: 40 agents with a home shift and fixed languages. Each works 5 days in 7. | `ROSTER`, `days_off` | day 16 (Portuguese 4, Hindi 2, Tagalog 1, Yoruba 1); evening 18 (4, 3, 2, 1); night 6 (1, 1, 1, 0) |
| P11 | Any agent can be absent on a given shift. | absence line | 8% chance |
| P12 | After an override, a native speaker on shift takes about 25 minutes to pick it up. If no speaker of that language is on shift, the report waits for the start of the next shift that has one, plus about 20 minutes. | `ov_wait` | lognormal medians 25 and 20 min, sd 0.4 |
| P13 | Amount lost in a scam or fraud report. | `amount` | lognormal, median 1,000 euro, sd 1.4 |
| P14 | Money leaves to the recipient after a payout delay that depends on the corridor. 35% of reports come in after the money has already been paid out. A report is "frozen in time" only if the freeze clock is shorter than the payout delay. | `PAYOUT_MED`, `already_out` | payout medians: BR 40, PH 60, IN 150, NG 300 min (lognormal sd 0.9) |
| P15 | Customers send more follow-up messages the longer they wait. | `chasers` | Poisson(freeze minutes / 60), max 15 |

Things I did **not** plant (so if they show up, they are emergent or noise):
- No rule says night is worse for any one language.
- No rule says overrides make the freeze slower or faster overall.
- No rule links the corridor to the freeze clock directly.
- No rule sets the money lost per language or per shift.
- No rule makes native-speaker handling look slower or faster in the overall average.

The base mixes (corridor shares, case types, channel) and the anchors are in `data/data_card.md`.
