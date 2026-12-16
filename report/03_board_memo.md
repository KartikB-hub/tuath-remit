# Part 4. Board memo

**To:** The Board, Tuath Remit (fictitious firm) · **From:** Head of Financial Crime · **Date:** 17 December 2026
**Evidence:** synthetic data, 80,000 contacts, 1 Dec 2025 to 30 Nov 2026 · Decision view: https://kartikb-hub.github.io/tuath-remit/app.html

**Approve: from 1 February 2027, scam and fraud reports in Tagalog, Hindi, Portuguese and Yoruba with a translation confidence below 0.75 go straight to an agent who speaks the language, on all three shifts, with on-call night cover for Tagalog and Yoruba: about 51 reports and 26 native-speaker hours a week.**

## Why

Reports read through
machine translation take a median of **59 minutes** to freeze; reports read by a native speaker take **45**, the same as
English (47). At night it is 127 against 99. The cause is misreading: one in eight machine-translated reports is filed as
the wrong problem ("transfer delay"), and those cases cause three quarters of the extra delay. Below a confidence of
0.75, 28% are misread; above it, 3%. Our dashboard shows one median of 50 minutes and hides all of this.

## Three actions

| # | What | Owner | First 30 days |
|---|---|---|---|
| 1 | Route scam and fraud reports below 0.75 confidence to a native speaker; set up a paid on-call rota for Tagalog and Yoruba at night (about 9 reports a week), and an interpreter line for Yoruba until we hire | Head of Financial Crime with the Support Operations Manager | Switch the rule on for day and evening in week 2; sign the on-call and interpreter contracts; brief all 40 agents on why |
| 2 | Audit the translation engine every month: misread rate by language and confidence band, and the reversing test below | Financial Crime Analytics Lead | Publish the first audit using November's data; agree the alert level |
| 3 | Make language skill visible and fair: language leads for each language check every customer-facing translation, including the new concern form; count native-speaker reads in workload | People and Culture Lead | Name four language leads; review rota so the same one or two bilingual agents do not carry every night |

## What to measure instead

Keep freeze time, but **beside** two new measures: (1) **misreads caught before the wrong queue** (share of
non-English scam reports filed correctly the first time), and (2) **share of reports frozen before payout, per corridor**.
Freeze time alone fails because it rewards speed on the wrong case and punishes the agent who doubts the machine:
agents who asked a colleague looked 22 to 52 minutes slower, depending on the shift. The new pair cannot be gamed by trusting the machine, because a
fast misread lowers the first measure and lost money lowers the second. Showing it per corridor stops one average from
hiding Brazil and the Philippines, where money leaves within an hour.

## A request I changed

The evening team lead asked: *"please send every message that is not in English to a native speaker, all case types,
all shifts"* (shift note SN-03, fictitious). I have not approved that: it would mean roughly 43,000 contacts a year, far
beyond our 40 agents, and most of those contacts (fees, transfer status) do no harm if they are a few minutes slower.
The need behind it, that the team stops guessing on the cases that matter, is still served: the cases with real loss
(scam and fraud) and real doubt (low confidence) go to a person, and the score decides, not the tired agent.

## Main risk

**Night cover fails.** If no speaker is reachable at night, a report sent to "a native speaker" waits for the morning, which
is slower than a machine reading: today, overrides at night take 161 minutes against 109. The rule must therefore fall back
to the on-call speaker, then to the interpreter line, and never to an empty queue. We will track night cases separately from day one.

## What would reverse this

If reports read by a native speaker are **no faster** than machine-translated ones once queue length is held equal,
I will recommend withdrawing the rule. Today they are faster in all 12 shift and queue groups (by 7 to 24 minutes). The
monthly audit (action 2) re-runs this test.

## Limits

The evidence is a synthetic world built on my rules; action 2 checks the same numbers in real data, including the assumed 30 minutes per report.
